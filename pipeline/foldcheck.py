"""Stop a map in which a camera path jumps: the sign of a stretch of the walk placed on the wrong place.

A corridor that looks the same from both ends can be mapped with the walk back laid over the walk out.
Every floor can still have the right height and every stretch can be smooth, so only the joins show it.
In each video, for each pair of consecutive placed frames (positions in metres):
  * jump: the camera moves more than 1 m, or faster than MAX_SPEED across a longer gap without poses;
  * backwards: across a gap without poses the camera moves more than 2 m against the direction it looks
    in both before and after the gap, however long the gap is.
A fold whose two ends happen to meet (a long gap that closes mid-corridor) leaves no jump and is not found.
Writes path_check.json and exits with code 4 if anything is found.

    python pipeline/foldcheck.py --scene work/runs/hostel/sfm/scene --frames-json work/runs/hostel/frames.json \
        --out work/runs/hostel/path_check.json
"""
import argparse
import sys
from pathlib import Path

import numpy as np

from common import log, read_json, write_json

MAX_STEP = 1.0    # m between consecutive placed frames
MAX_SPEED = 1.5   # m/s across a gap without poses; a filming walk is slower than 1 m/s
GAP = 1.0         # s without poses that counts as a gap
BACKWARDS = 2.0   # m against the heading across a gap
FOLDED = 4        # exit code


def problems(t, pos, look):
    """Jumps in one video: times (s), camera centres (m) and viewing directions, in time order."""
    out = []
    for i in range(len(t) - 1):
        dt, move = t[i + 1] - t[i], pos[i + 1] - pos[i]
        step = float(np.linalg.norm(move))
        kind = None
        if step > max(MAX_STEP, MAX_SPEED * dt):
            kind = "jump"
        elif dt > GAP and step > BACKWARDS:
            # The frames next to a gap are often part of a turn, so headings come from a little further off.
            before, after = look[(t >= t[i] - 4) & (t <= t[i] - 1)], look[(t >= t[i + 1] + 1) & (t <= t[i + 1] + 4)]
            if len(before) and len(after):
                b, a = before.mean(0), after.mean(0)
                b, a = b / (np.linalg.norm(b) + 1e-9), a / (np.linalg.norm(a) + 1e-9)
                if b @ a > 0.7 and move @ b / step < -0.5:
                    kind = "backwards"
        if kind:
            out.append({"kind": kind, "from_s": round(float(t[i]), 1), "to_s": round(float(t[i + 1]), 1),
                        "metres": round(step, 2)})
    return out


def check(scene, frames_json):
    """(number of videos, problems) of the poses in scene/sparse."""
    import pycolmap
    meta = read_json(frames_json)
    by = {f["name"]: f for f in meta["frames"]}
    clips = {}
    for im in pycolmap.Reconstruction(scene / "sparse").images.values():
        if im.has_pose and im.name in by:
            pose = im.cam_from_world() if callable(im.cam_from_world) else im.cam_from_world
            clips.setdefault(by[im.name]["clip"], []).append(
                (by[im.name]["time"], *im.projection_center(), *pose.rotation.matrix()[2]))
    found = []
    for clip in sorted(clips):
        d = np.array(sorted(clips[clip]))
        v = meta["videos"][clip - 1]
        video = Path(v[0] if isinstance(v, list) else v).name
        found += [{"video": video, "clip": clip, **p} for p in problems(d[:, 0], d[:, 1:4], d[:, 4:7])]
    return len(clips), found


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--scene", type=Path, required=True)
    ap.add_argument("--frames-json", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    videos, found = check(args.scene, args.frames_json)
    for p in found:
        log(f"{p['video']}: {p['kind']} of {p['metres']} m from {p['from_s']} s to {p['to_s']} s")
    write_json(args.out, {"videos": videos, "problems": found})
    if found:
        log("The camera path jumps, so part of the walk is placed wrongly. Not training on this map.")
        sys.exit(FOLDED)
    log(f"Camera paths of {videos} videos have no jumps")


if __name__ == "__main__":
    main()
