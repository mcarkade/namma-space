"""Set the height between storeys, re-solving only the stairs.

On the 27 Nov hostel video the stairs were dark, scale drifted along them, and the first floor came
out too low: its floor sat under the ground floor's ceiling. Each floor on its own is right, so
this keeps every floor frame where it is (the upper storey moved up as a whole) and lets bundle
adjustment re-solve the stairs between them:

  1. the camera planes give the current floor-to-floor height (the phone is held at the same height
     on every floor); the upper storey's floor frames and the points only they see move up by
     --floor-to-floor minus that;
  2. stairs frames, and points seen from the stairs, start lifted in proportion to their height
     between the two floors, so the adjustment starts near the answer;
  3. one bundle adjustment with every floor frame held fixed re-solves the stairs frames and all
     points they see. Intrinsics are held fixed.

Works on an aligned scene (align.py: metres, +Y up) and rewrites its sparse model in place.

    python pipeline/stairs_fix.py --scene work/runs/hostel2/sfm/scene --frames-json work/runs/hostel2/frames.json \
        --floor-to-floor 2.95
"""
import argparse
from pathlib import Path

import numpy as np
import pycolmap

from common import log, read_json, write_json
from folders import parse


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--scene", type=Path, required=True)
    ap.add_argument("--frames-json", type=Path, required=True)
    ap.add_argument("--floor-to-floor", type=float, required=True, help="measured height between the floors (m)")
    ap.add_argument("--iterations", type=int, default=100)
    args = ap.parse_args()

    rec = pycolmap.Reconstruction(args.scene / "sparse")
    folder = {f["name"]: f.get("folder") for f in read_json(args.frames_json)["frames"]}
    kind = {n: parse(f) for n, f in folder.items() if f}
    ims = {im.image_id: im for im in rec.images.values() if im.has_pose and im.name in kind}
    floor_of = {i: kind[im.name][1] for i, im in ims.items() if kind[im.name][0] == "floor"}
    stairs = {i for i, im in ims.items() if kind[im.name][0] == "stairs"}
    floors = sorted(set(floor_of.values()))
    if floors != [1, 2]:
        raise SystemExit("stairs_fix.py handles two storeys (floor1, floor2).")
    centre = {i: im.projection_center() for i, im in ims.items()}
    cam = {k: float(np.median([centre[i][1] for i, f in floor_of.items() if f == k])) for k in floors}
    now = cam[2] - cam[1]
    lift = args.floor_to_floor - now
    log(f"Camera planes {cam[1]:.3f} and {cam[2]:.3f} m: floor-to-floor now {now:.3f} m, wanted "
        f"{args.floor_to_floor:.3f} m; upper storey moves up {lift:+.3f} m")

    def share(y):
        """Fraction of the lift at height y (camera height of floor 1 -> 0, of floor 2 -> 1)."""
        return float(np.clip((y - cam[1]) / now, 0.0, 1.0))

    def move_frame(i, dy):
        fr = rec.frame(ims[i].frame_id)
        R = fr.rig_from_world.rotation.matrix()
        c = -R.T @ fr.rig_from_world.translation
        c = c + np.array([0.0, dy, 0.0])
        fr.rig_from_world = pycolmap.Rigid3d(fr.rig_from_world.rotation, -R @ c)

    upper = {i for i, f in floor_of.items() if f == 2}
    moved = {i: 0.0 for i in ims}
    for i in upper:
        moved[i] = lift
    for i in stairs:
        moved[i] = lift * share(centre[i][1])
    for i, dy in moved.items():
        if dy:
            move_frame(i, dy)
    for pid in rec.point3D_ids():          # each point moves as the frames that see it, on average
        p = rec.point3D(pid)
        dy = np.mean([moved.get(e.image_id, 0.0) for e in p.track.elements])
        if dy:
            p.xyz = p.xyz + np.array([0.0, dy, 0.0])

    # Adjust: stairs frames free; floor frames that see stairs points held fixed; intrinsics fixed.
    stair_points = {pid for pid in rec.point3D_ids()
                    if any(e.image_id in stairs for e in rec.point3D(pid).track.elements)}
    anchors = {e.image_id for pid in stair_points for e in rec.point3D(pid).track.elements} - stairs
    config = pycolmap.BundleAdjustmentConfig()
    for i in stairs | anchors:
        config.add_image(i)
    for i in anchors:
        config.set_constant_rig_from_world_pose(ims[i].frame_id)
    for cid in rec.cameras:
        config.set_constant_cam_intrinsics(cid)
    before = rec.compute_mean_reprojection_error()
    options = pycolmap.BundleAdjustmentOptions()
    options.refine_focal_length = options.refine_extra_params = options.refine_principal_point = False
    options.ceres.solver_options.max_num_iterations = args.iterations
    log(f"Adjusting {len(stairs)} stairs frames against {len(anchors)} fixed floor frames, "
        f"{len(stair_points)} points; mean reprojection error before {before:.3f} px")
    summary = pycolmap.create_default_bundle_adjuster(options, config, rec).solve()
    after = rec.compute_mean_reprojection_error()
    log(f"Mean reprojection error after {after:.3f} px")
    rec.write(args.scene / "sparse")
    write_json(args.scene / "stairs_fix.json", {
        "camera_planes_m": cam, "floor_to_floor_before_m": now, "floor_to_floor_m": args.floor_to_floor,
        "lift_m": lift, "stairs_frames": len(stairs), "fixed_frames": len(anchors),
        "reprojection_px_before": before, "reprojection_px_after": after})


if __name__ == "__main__":
    main()
