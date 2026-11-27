"""Stage 2: recover camera poses and a sparse point cloud with COLMAP, then undistort.

Matching has two parts:
  * sequential: each frame against its next 20 frames (plus quadratic jumps),
    which follows the walk;
  * loop closure: every 5th frame is looked up in an image-retrieval index
    against the whole walk, so a place seen again later is tied back to its
    first visit and drift does not build up. Without the index, every Nth
    frame is matched against every other Nth frame instead.
Weak pairs are kept only between nearby frames of the same clip (see MIN_MATCHES).
The global mapper then solves all poses at once. Frames are sampled densely so
consecutive views overlap; training needs fewer, so only every --train-every
frame of the largest model (at most --train-max) is undistorted to PINHOLE
cameras in <work>/scene. All cameras stay in the model for alignment.
"""
import argparse
import math
import time
from pathlib import Path

import pycolmap

from common import colmap, log, read_json, remove, run, vocab_tree, write_json

IMAGE_EXT = {".jpg", ".jpeg", ".png"}
# Pairs of frames far apart in the walk need this many verified matches: joins through a few weak
# loop pairs (look-alike desks) bent the whole model in testing. Frames close together in the same clip
# are known to overlap, so a weaker link is kept there; past a blank wall neighbours can share only
# 15 to 40 matches, and dropping them split one walk into many pieces.
MIN_MATCHES = 50
MIN_NEIGHBOUR_MATCHES = 15
DARK_MEAN = 70   # mean lightness (0-255) under which a frame's features come from an equalised copy
PAIR = 2147483647   # COLMAP pair_id = image_id1 * PAIR + image_id2


def drop_weak_far_pairs(db_path, names, window):
    """Delete verified pairs with fewer than MIN_MATCHES matches unless the frames are within
    `window` of each other in the same clip (names are clip_index in filming order)."""
    import sqlite3
    order = {n: i for i, n in enumerate(names)}
    clip = {n: n.rsplit("_", 1)[0] for n in names}
    db = sqlite3.connect(db_path)
    name = dict(db.execute("SELECT image_id, name FROM images"))
    drop = []
    for pair_id, rows in db.execute("SELECT pair_id, rows FROM two_view_geometries WHERE rows > 0"):
        a, b = name[pair_id // PAIR], name[pair_id % PAIR]
        near = clip[a] == clip[b] and abs(order[a] - order[b]) <= window
        if rows < MIN_MATCHES and not near:
            drop.append((pair_id,))
    db.executemany("DELETE FROM two_view_geometries WHERE pair_id = ?", drop)
    db.commit()
    db.close()
    return len(drop)


def drop_disallowed_pairs(db_path, keep):
    """Delete verified pairs that keep(name_a, name_b) rejects (video frames sorted into floors)."""
    import sqlite3
    db = sqlite3.connect(db_path)
    name = dict(db.execute("SELECT image_id, name FROM images"))
    drop = [(pid,) for (pid,) in db.execute("SELECT pair_id FROM two_view_geometries WHERE rows > 0")
            if not keep(name[pid // PAIR], name[pid % PAIR])]
    db.executemany("DELETE FROM two_view_geometries WHERE pair_id = ?", drop)
    db.commit()
    db.close()
    return len(drop)


def write_loop_pairs(names, every, min_gap, path):
    keys = range(0, len(names), every)
    pairs = [f"{names[i]} {names[j]}" for i in keys for j in keys if j - i > min_gap]
    path.write_text("\n".join(pairs) + "\n", encoding="utf-8")
    return len(keys), len(pairs)


def drop_stray_cameras(rec, limit=20.0):
    """Deregister cameras far from every other camera: a capture is a walk, so each camera has others
    within a few steps. Distance to the third-nearest camera, over its median for the whole capture:
    healthy captures stay under 5; misplaced photos in testing were far above 20. Strays make the
    scene look hundreds of times larger, which sets the training rates far too high."""
    import numpy as np
    from scipy.spatial import cKDTree
    images = [im for im in rec.images.values() if im.has_pose]
    if len(images) < 10:
        return []
    centres = np.array([im.projection_center() for im in images])
    gap = cKDTree(centres).query(centres, k=4)[0][:, 3]
    stray = [im for im, g in zip(images, gap) if g > limit * np.median(gap)]
    for im in stray:
        rec.deregister_frame(im.frame_id)
    return sorted(im.name for im in stray)


def pieces(sparse_dir):
    """Every reconstructed piece as (folder, frame names), largest first."""
    found = [(d, sorted(im.name for im in pycolmap.Reconstruction(d).images.values()))
             for d in sorted(p for p in sparse_dir.iterdir() if p.is_dir())]
    if not found:
        raise SystemExit("COLMAP did not reconstruct anything. Check that the frames overlap and are sharp.")
    return sorted(found, key=lambda p: -len(p[1]))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--images", type=Path, required=True, help="folder of frames, sorted by name in filming order")
    ap.add_argument("--work", type=Path, required=True, help="working folder for the database, models and logs")
    ap.add_argument("--overlap", type=int, default=20, help="sequential neighbours matched per frame (default 20)")
    ap.add_argument("--loop-every", type=int, default=15, help="keyframe spacing for loop closure without the index (default 15)")
    ap.add_argument("--max-features", type=int, default=8192)
    ap.add_argument("--train-every", type=int, default=1, help="undistort every Nth placed frame for training (default 1)")
    ap.add_argument("--train-max", type=int, default=2000, help="most frames undistorted for training (default 2000)")
    ap.add_argument("--reuse-matches", action="store_true", help="map again from the existing database.db")
    ap.add_argument("--exhaustive", action="store_true",
                    help="match every image against every other (COLMAP's recommendation up to several hundred "
                         "images; used for photos up to 1,000)")
    ap.add_argument("--frames-json", type=Path,
                    help="frames.json; when its frames carry folders (floor1/, stairs1-2/, ...), photos are matched by the "
                         "folder rule in folders.py and video pairs it forbids are dropped, so identical floors "
                         "only meet through the stairs")
    ap.add_argument("--mapper", choices=("global", "incremental", "storeys"), default="global")
    ap.add_argument("--map-every", type=int, default=1,
                    help="incremental only: map every Nth frame, then register the rest against that model and "
                         "adjust once (default 1, all frames)")
    args = ap.parse_args()

    w = args.work
    w.mkdir(parents=True, exist_ok=True)
    logf = w / "colmap.log"
    db = w / "database.db"
    names = sorted(p.name for p in args.images.iterdir() if p.suffix.lower() in IMAGE_EXT)
    if len(names) < 10:
        raise SystemExit(f"Only {len(names)} images in {args.images}; need at least 10.")
    reuse = args.reuse_matches and db.exists()
    for old in ([] if reuse else [db]) + [w / "sparse", w / "scene"]:
        remove(old)
    t0 = time.time()
    c = colmap()
    if reuse:
        log("Reusing the features and matches in the existing database")
    else:
        match(c, db, args, names, w, logf)
    mapping(c, db, args, names, w, logf, t0)


def feature_images(images, names, out):
    """Folder the features are found in: the frames themselves, except dark ones (a stair landing at
    night), which get a contrast-equalised copy (CLAHE on lightness) so SIFT finds corners in the
    shadows. Only matching sees the copies; the mapper, undistortion and training use the frames."""
    import cv2
    remove(out)
    out.mkdir(parents=True)
    clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8, 8))
    dark = 0
    for n in names:
        src = images / n
        im = cv2.imread(str(src))
        lab = cv2.cvtColor(im, cv2.COLOR_BGR2LAB)
        if lab[..., 0].mean() < DARK_MEAN:
            lab[..., 0] = clahe.apply(lab[..., 0])
            cv2.imwrite(str(out / n), cv2.cvtColor(lab, cv2.COLOR_LAB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 95])
            dark += 1
        else:
            (out / n).symlink_to(src.resolve())
    return dark


def match(c, db, args, names, w, logf):
    feats = w / "feature_images"
    dark = feature_images(args.images, names, feats)
    log(f"Features for {len(names)} images ({dark} dark frames contrast-equalised for matching only)")
    run([c, "feature_extractor", "--database_path", db, "--image_path", feats,
         "--ImageReader.single_camera", 1, "--ImageReader.camera_model", "OPENCV",
         "--FeatureExtraction.type", "SIFT", "--SiftExtraction.max_num_features", args.max_features], logf)

    frames = read_json(args.frames_json) if args.frames_json else {"frames": []}
    folder_of = {f["name"]: f.get("folder") for f in frames["frames"]}
    if any(folder_of.values()) and frames.get("photos"):
        from folders import pairs
        listed = pairs(names, folder_of)
        (w / "folder_pairs.txt").write_text("".join(f"{a} {b}\n" for a, b in listed), encoding="utf-8")
        log(f"Folder matching: {len(listed)} pairs; floors meet only through the stairs")
        run([c, "matches_importer", "--database_path", db, "--match_list_path", w / "folder_pairs.txt",
             "--match_type", "pairs"], logf)
        return
    if args.exhaustive and len(names) <= 1000:   # pairs grow with the square of the count
        log("Exhaustive matching: every photo against every other")
        run([c, "exhaustive_matcher", "--database_path", db], logf)
        return
    sequential(c, db, args, names, w, logf)
    if any(folder_of.values()):
        from folders import STAIR_WINDOW, keeper
        # Photos are one per stair step; video at about one step a second has fps frames per step.
        window = round(STAIR_WINDOW * frames.get("fps", 1))
        log(f"Folder rule: dropped {drop_disallowed_pairs(db, keeper(names, folder_of, window))} pairs between "
            f"different floors; floors meet only through the stairs (stairs window {window} frames)")


def sequential(c, db, args, names, w, logf):
    tree = vocab_tree()
    seq = [c, "sequential_matcher", "--database_path", db, "--SequentialMatching.overlap", args.overlap]
    if tree:
        log("Sequential matching with loop closure by image retrieval")
        run(seq + ["--SequentialMatching.loop_detection", 1, "--SequentialMatching.loop_detection_period", 5,
                   "--SequentialMatching.loop_detection_num_images", 50, "--SequentialMatching.vocab_tree_path", tree], logf)
    else:
        log("Sequential matching")
        run(seq, logf)
        nk, npairs = write_loop_pairs(names, args.loop_every, args.overlap, w / "loop_pairs.txt")
        if npairs:
            log(f"Loop-closure matching: {nk} keyframes, {npairs} pairs")
            run([c, "matches_importer", "--database_path", db, "--match_list_path", w / "loop_pairs.txt",
                 "--match_type", "pairs"], logf)


def storey_mapping(c, db, args, names, w, logf, sparse):
    """Incremental mapping one storey at a time, storeys in parallel, then merged through the stairs.

    Video walks down long corridors defeat the global mapper: it places cameras from the directions
    between them, and on a straight walk those all point one way, so distance along the corridor is
    left free. On the 27 Nov hostel video it squashed one corridor leg to a quarter of the other and
    sent the stairs off in a loop. The incremental mapper places each frame against 3D points and
    keeps the shape, but its adjustments run on one core and grow with the model: 1,250 of 7,142
    frames took 75 minutes. So each storey (its floor folder plus every stairs folder touching it,
    so two storeys share the stairs frames) is mapped from every --map-every'th frame, all storeys at
    once; the other frames of the storey are then placed against that model; model_merger joins the
    storeys on the shared stairs frames, and one bundle adjustment settles everything."""
    from concurrent.futures import ThreadPoolExecutor
    from folders import parse
    frames = read_json(args.frames_json)["frames"]
    folder = {f["name"]: f.get("folder") for f in frames}
    floors = sorted({parse(f)[1] for f in folder.values() if f and parse(f)[0] == "floor"})
    if len(floors) < 2:
        raise SystemExit("--mapper storeys needs frames in at least two floor folders.")
    fast = ["--Mapper.min_num_matches", MIN_NEIGHBOUR_MATCHES, "--Mapper.ba_global_ignore_redundant_points3D", 1,
            "--Mapper.ba_global_frames_ratio", 1.3, "--Mapper.ba_global_points_ratio", 1.3,
            "--Mapper.ba_global_max_num_iterations", 30, "--Mapper.abs_pose_min_num_inliers", 15,
            "--Mapper.abs_pose_min_inlier_ratio", 0.15]

    def one(k):
        mine = [n for n in names if folder.get(n) and (
            parse(folder[n]) == ("floor", k) or (parse(folder[n])[0] == "stairs" and k in parse(folder[n])[1:]))]
        every = max(1, args.map_every)
        sub, full = w / f"storey{k}_map.txt", w / f"storey{k}_all.txt"
        sub.write_text("\n".join(mine[::every]) + "\n", encoding="utf-8")
        full.write_text("\n".join(mine) + "\n", encoding="utf-8")
        first, out = w / f"sparse_storey{k}_map", w / f"sparse_storey{k}"
        for d in (first, out):
            remove(d)
            d.mkdir()
        klog = w / f"colmap_storey{k}.log"
        log(f"Storey {k}: incremental mapping of {len(mine[::every])} of its {len(mine)} frames")
        run([c, "mapper", "--database_path", db, "--image_path", args.images, "--output_path", first,
             "--Mapper.image_list_path", sub, *fast], klog)
        base = pieces(first)[0]
        log(f"Storey {k}: mapped {len(base[1])} of {len(mine[::every])}; placing the other frames")
        run([c, "image_registrator", "--database_path", db, "--input_path", base[0], "--output_path", out,
             "--Mapper.image_list_path", full, "--Mapper.min_num_matches", MIN_NEIGHBOUR_MATCHES], klog)
        n = pycolmap.Reconstruction(out).num_reg_images()
        log(f"Storey {k}: placed {n} of {len(mine)} frames")
        return out

    with ThreadPoolExecutor(len(floors)) as pool:
        models = list(pool.map(one, floors))
    merged = models[0]
    for i, other in enumerate(models[1:], 2):
        out = w / f"sparse_merged{i}"
        remove(out)
        out.mkdir()
        log(f"Merging storey {i} into the model through the shared stairs frames")
        run([c, "model_merger", "--input_path1", merged, "--input_path2", other, "--output_path", out], logf)
        merged = out
    (sparse / "0").mkdir()
    log("Adjusting the merged model")
    run([c, "bundle_adjuster", "--input_path", merged, "--output_path", sparse / "0",
         "--BundleAdjustmentCeres.max_num_iterations", 30], logf)


def mapping(c, db, args, names, w, logf, t0):
    log(f"Dropped {drop_weak_far_pairs(db, names, args.overlap)} weak pairs between distant frames")
    sparse = w / "sparse"
    sparse.mkdir()
    if args.mapper == "global":
        log("Global mapping")
        run([c, "global_mapper", "--database_path", db, "--image_path", args.images, "--output_path", sparse,
             "--GlobalMapper.min_num_matches", MIN_NEIGHBOUR_MATCHES], logf)
    elif args.mapper == "storeys":
        storey_mapping(c, db, args, names, w, logf, sparse)
    else:
        # Global adjustments skip points already covered by others; GPU adjustment where Ceres has it.
        fast = ["--Mapper.ba_use_gpu", 1, "--Mapper.ba_global_ignore_redundant_points3D", 1]
        if args.map_every > 1:
            # Incremental adjustment grows faster than the frame count, and on 7,000 video frames it ran
            # for hours on one core. Every Nth frame still follows the walk; the others are then placed
            # against that model one by one (pose only) and everything is adjusted once.
            subset = w / "map_list.txt"
            subset.write_text("\n".join(names[::args.map_every]) + "\n", encoding="utf-8")
            first = w / "sparse_subset"
            remove(first)
            first.mkdir()
            log(f"Incremental mapping of every {args.map_every}th frame ({len(names[::args.map_every])})")
            run([c, "mapper", "--database_path", db, "--image_path", args.images, "--output_path", first,
                 "--Mapper.image_list_path", subset, "--Mapper.min_num_matches", MIN_NEIGHBOUR_MATCHES, *fast], logf)
            base = pieces(first)[0][0]
            reg = w / "sparse_registered"
            remove(reg)
            reg.mkdir()
            log("Registering the other frames against that model")
            run([c, "image_registrator", "--database_path", db, "--input_path", base, "--output_path", reg,
                 "--Mapper.min_num_matches", MIN_NEIGHBOUR_MATCHES], logf)
            (sparse / "0").mkdir()
            log("Adjusting all frames together")
            run([c, "bundle_adjuster", "--input_path", reg, "--output_path", sparse / "0",
                 "--BundleAdjustmentCeres.max_num_iterations", 50], logf)
        else:
            log("Incremental mapping")
            run([c, "mapper", "--database_path", db, "--image_path", args.images, "--output_path", sparse,
                 "--Mapper.min_num_matches", MIN_NEIGHBOUR_MATCHES, *fast], logf)
    found = pieces(sparse)
    model = found[0][0]
    rec = pycolmap.Reconstruction(model)
    stray = drop_stray_cameras(rec)
    if stray:
        rec.write(model)
        log(f"Removed {len(stray)} cameras placed far from all others: {', '.join(stray)}")
    registered = {im.name for im in rec.images.values() if im.has_pose}
    n_reg = len(registered)

    every = max(args.train_every, math.ceil(n_reg / args.train_max))
    train = sorted(registered)[::every]
    (w / "train_list.txt").write_text("\n".join(train) + "\n", encoding="utf-8")
    log(f"Undistorting {len(train)} frames (every {every}) to PINHOLE cameras for training")
    run([c, "image_undistorter", "--image_path", args.images, "--input_path", model,
         "--output_path", w / "scene", "--output_type", "COLMAP", "--image_list_path", w / "train_list.txt"], logf)

    missing = [n for n in names if n not in registered]
    report = {
        "images": len(names), "registered": n_reg, "registered_fraction": round(n_reg / len(names), 4),
        "models": len(found),
        "other_pieces": [p[1] for p in found[1:]],   # frames placed only in a smaller piece
        "points": rec.num_points3D(),
        "mean_reprojection_error_px": round(rec.compute_mean_reprojection_error(), 3),
        "mean_track_length": round(rec.compute_mean_track_length(), 2),
        "mapper": args.mapper, "training_images": len(train), "unregistered": missing, "minutes": round((time.time() - t0) / 60, 1),
    }
    write_json(w / "sfm_report.json", report)
    log(f"Registered {n_reg}/{len(names)} images ({100 * n_reg / len(names):.1f}%), "
        f"{report['points']} points, reprojection error {report['mean_reprojection_error_px']} px, "
        f"{report['minutes']} min")
    if report["models"] > 1:
        log(f"WARNING: the walk split into {report['models']} separate pieces; only the largest is used.")


if __name__ == "__main__":
    main()
