"""Stage 2: recover camera poses and a sparse point cloud with COLMAP, then undistort.

Matching has two parts:
  * sequential: each frame against its next 15 frames (plus quadratic jumps),
    which follows the walk;
  * loop closure: every Nth frame (a keyframe) against every other keyframe,
    so a room seen again later in the walk is tied back to its first visit and
    drift does not build up. This needs no vocabulary-tree download.
The global mapper then solves all poses at once. The largest model is
undistorted to PINHOLE cameras in <work>/scene for training.
"""
import argparse
import time
from pathlib import Path

import pycolmap

from common import colmap, log, remove, run, write_json

IMAGE_EXT = {".jpg", ".jpeg", ".png"}


def write_loop_pairs(names, every, min_gap, path):
    keys = range(0, len(names), every)
    pairs = [f"{names[i]} {names[j]}" for i in keys for j in keys if j - i > min_gap]
    path.write_text("\n".join(pairs) + "\n", encoding="utf-8")
    return len(keys), len(pairs)


def largest_model(sparse_dir):
    best, best_n = None, -1
    for d in sorted(p for p in sparse_dir.iterdir() if p.is_dir()):
        n = pycolmap.Reconstruction(d).num_reg_images()
        if n > best_n:
            best, best_n = d, n
    if best is None:
        raise SystemExit("COLMAP did not reconstruct anything. Check that the frames overlap and are sharp.")
    return best, best_n


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--images", type=Path, required=True, help="folder of frames, sorted by name in filming order")
    ap.add_argument("--work", type=Path, required=True, help="working folder for the database, models and logs")
    ap.add_argument("--overlap", type=int, default=15, help="sequential neighbours matched per frame (default 15)")
    ap.add_argument("--loop-every", type=int, default=15, help="keyframe spacing for loop closure (default 15)")
    ap.add_argument("--max-features", type=int, default=8192)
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

    log("Sequential matching")
    run([c, "sequential_matcher", "--database_path", db, "--SequentialMatching.overlap", args.overlap], logf)

    nk, npairs = write_loop_pairs(names, args.loop_every, args.overlap, w / "loop_pairs.txt")
    if npairs:
        log(f"Loop-closure matching: {nk} keyframes, {npairs} pairs")
        run([c, "matches_importer", "--database_path", db, "--match_list_path", w / "loop_pairs.txt",
             "--match_type", "pairs"], logf)

    log("Calibrating the camera from the matches")
    run([c, "view_graph_calibrator", "--database_path", db], logf)

    log("Global mapping")
    sparse = w / "sparse"
    sparse.mkdir()
    run([c, "global_mapper", "--database_path", db, "--image_path", args.images, "--output_path", sparse], logf)
    model, n_reg = largest_model(sparse)
    rec = pycolmap.Reconstruction(model)

    log("Undistorting to PINHOLE cameras")
    run([c, "image_undistorter", "--image_path", args.images, "--input_path", model,
         "--output_path", w / "scene", "--output_type", "COLMAP"], logf)

    registered = {im.name for im in rec.images.values()}
    missing = [n for n in names if n not in registered]
    report = {
        "images": len(names), "registered": n_reg, "registered_fraction": round(n_reg / len(names), 4),
        "models": len([p for p in sparse.iterdir() if p.is_dir()]),
        "points": rec.num_points3D(),
        "mean_reprojection_error_px": round(rec.compute_mean_reprojection_error(), 3),
        "mean_track_length": round(rec.compute_mean_track_length(), 2),
        "unregistered": missing, "minutes": round((time.time() - t0) / 60, 1),
    }
    write_json(w / "sfm_report.json", report)
    log(f"Registered {n_reg}/{len(names)} images ({100 * n_reg / len(names):.1f}%), "
        f"{report['points']} points, reprojection error {report['mean_reprojection_error_px']} px, "
        f"{report['minutes']} min")
    if report["models"] > 1:
        log(f"WARNING: the walk split into {report['models']} separate pieces; only the largest is used.")


if __name__ == "__main__":
    main()
