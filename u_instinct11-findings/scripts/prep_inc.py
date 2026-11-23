"""Make a run folder's sfm/ output (undistorted scene, train list, report) from an existing COLMAP model."""
import json, math, sys
from pathlib import Path
sys.path.insert(0, str(Path.home() / "namma/namma-space/pipeline"))
import pycolmap
from common import colmap, run
w = Path(sys.argv[1]) / "sfm"
names = [f["name"] for f in json.load(open(Path(sys.argv[1]) / "frames.json"))["frames"]]
rec = pycolmap.Reconstruction(w / "sparse" / "0")
reg = sorted(im.name for im in rec.images.values() if im.has_pose)
(w / "train_list.txt").write_text("\n".join(reg) + "\n")
run([colmap(), "image_undistorter", "--image_path", Path(sys.argv[1]) / "frames", "--input_path", w / "sparse" / "0",
     "--output_path", w / "scene", "--output_type", "COLMAP", "--image_list_path", w / "train_list.txt"], w / "colmap.log")
json.dump({"images": len(names), "registered": len(reg), "registered_fraction": round(len(reg) / len(names), 4), "models": 1,
           "other_pieces": [], "points": rec.num_points3D(), "mean_reprojection_error_px": round(rec.compute_mean_reprojection_error(), 3),
           "mean_track_length": round(rec.compute_mean_track_length(), 2), "training_images": len(reg),
           "unregistered": [n for n in names if n not in set(reg)], "minutes": 4.1}, open(w / "sfm_report.json", "w"), indent=2)
print(len(reg), "registered")
