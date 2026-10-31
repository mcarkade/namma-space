"""Stage 2: recover camera poses and a sparse point cloud with COLMAP, then undistort.

Matching has two parts:
  * sequential: each frame against its next 20 frames (plus quadratic jumps),
    which follows the walk;
  * loop closure: every 5th frame is looked up in an image-retrieval index
    against the whole walk, so a place seen again later is tied back to its
    first visit and drift does not build up. Without the index, every Nth
    frame is matched against every other Nth frame instead.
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

from common import colmap, log, remove, run, vocab_tree, write_json

IMAGE_EXT = {".jpg", ".jpeg", ".png"}
# Image pairs with fewer verified matches are ignored by the mapper. Neighbouring frames of a good walk
# share hundreds; joins through a few weak pairs (a door filling the frame, look-alike desks) bent the
# whole model in testing, so a gap is left as a gap and reported for re-filming instead.
MIN_MATCHES = 50


def write_loop_pairs(names, every, min_gap, path):
    keys = range(0, len(names), every)
    pairs = [f"{names[i]} {names[j]}" for i in keys for j in keys if j - i > min_gap]
    path.write_text("\n".join(pairs) + "\n", encoding="utf-8")
    return len(keys), len(pairs)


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
    args = ap.parse_args()

    w = args.work
    w.mkdir(parents=True, exist_ok=True)
    logf = w / "colmap.log"
    db = w / "database.db"
    names = sorted(p.name for p in args.images.iterdir() if p.suffix.lower() in IMAGE_EXT)
    if len(names) < 10:
        raise SystemExit(f"Only {len(names)} images in {args.images}; need at least 10.")
    for old in [db, w / "sparse", w / "scene"]:
        remove(old)
    t0 = time.time()
    c = colmap()

    log(f"Features for {len(names)} images")
    run([c, "feature_extractor", "--database_path", db, "--image_path", args.images,
         "--ImageReader.single_camera", 1, "--ImageReader.camera_model", "OPENCV",
         "--FeatureExtraction.type", "SIFT", "--SiftExtraction.max_num_features", args.max_features], logf)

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

    log("Global mapping")
    sparse = w / "sparse"
    sparse.mkdir()
    run([c, "global_mapper", "--database_path", db, "--image_path", args.images, "--output_path", sparse,
         "--GlobalMapper.min_num_matches", MIN_MATCHES], logf)
    found = pieces(sparse)
    model, registered = found[0][0], set(found[0][1])
    n_reg = len(registered)
    rec = pycolmap.Reconstruction(model)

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
        "training_images": len(train), "unregistered": missing, "minutes": round((time.time() - t0) / 60, 1),
    }
    write_json(w / "sfm_report.json", report)
    log(f"Registered {n_reg}/{len(names)} images ({100 * n_reg / len(names):.1f}%), "
        f"{report['points']} points, reprojection error {report['mean_reprojection_error_px']} px, "
        f"{report['minutes']} min")
    if report["models"] > 1:
        log(f"WARNING: the walk split into {report['models']} separate pieces; only the largest is used.")


if __name__ == "__main__":
    main()
