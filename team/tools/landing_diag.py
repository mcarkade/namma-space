"""Where a finished map puts each staircase's half-landing, measured three ways, and whether its two flights
have the same slope. For a landing-height check that fails (checks.py), this separates a map bent at the
stairs from a survey with the wrong risers per flight.

    python team/tools/landing_diag.py work/runs/hostel
"""
import sys
from pathlib import Path

import numpy as np
import pycolmap
from scipy.spatial import cKDTree

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from common import read_json

run = Path(sys.argv[1])
scene = run / "sfm" / "scene"
align = read_json(scene / "alignment.json")
level = {int(f["folder"][5:]): f["y"] for f in align["floors"]}
cam_h = align["camera_height_m"]
frames = read_json(run / "frames.json")
by = {f["name"]: f for f in frames["frames"]}
rec = pycolmap.Reconstruction(scene / "sparse")
pts = np.array([p.xyz for p in rec.points3D.values()])
pose = {im.name: im.projection_center() for im in rec.images.values() if im.has_pose and im.name in by}
a, b = sorted(level)
print(f"floors {level}, camera height {cam_h:.3f}, floor-to-floor {level[b] - level[a]:.3f}")

def surface_below(xz, y_cam, r=0.35):
    """Densest band of points below the camera within r of it in plan: the floor it stands on."""
    tree = cKDTree(pts[:, [0, 2]])
    idx = sorted(set(i for p in xz for i in tree.query_ball_point(p, r)))
    ys = pts[idx, 1]
    ys = ys[(ys < y_cam - 0.6) & (ys > y_cam - 2.2)]
    if len(ys) < 20:
        return None, len(ys)
    h, e = np.histogram(ys, bins=np.arange(ys.min(), ys.max() + 0.03, 0.03))
    i = int(np.argmax(h))
    return float(np.median(ys[(ys >= e[i] - 0.03) & (ys < e[i + 1] + 0.03)])), len(ys)

for folder in sorted({f["folder"] for f in by.values() if f.get("folder", "").startswith("stairs")}):
    fr = sorted((by[n]["time"], *pose[n]) for n in pose if by[n].get("folder") == folder)
    t, x, y, z = np.array(fr).T
    low, high = level[a] + cam_h + 0.3, level[b] + cam_h - 0.3
    best = None
    for i in range(len(t)):
        j = np.searchsorted(t, t[i] + 4.0)
        if j - i > 8 and low < np.median(y[i:j]) < high and (best is None or np.ptp(y[i:j]) < best[0]):
            best = (np.ptp(y[i:j]), i, j)
    _, i, j = best
    yc = float(np.median(y[i:j]))
    surf, n = surface_below(np.c_[x[i:j], z[i:j]], yc)
    print(f"{folder}: flat stretch {t[i]:.1f}-{t[j - 1]:.1f} s, camera {yc - level[a]:.3f} m above FF floor "
          f"-> check says landing {yc - cam_h - level[a]:.3f} m")
    if surf is not None:
        print(f"   point surface under it: {surf - level[a]:.3f} m above FF floor ({n} points); "
              f"camera {yc - surf:.3f} m above that surface")
    # camera height above the floor surface on each floor, from this clip's level ends
    for k in (a, b):
        on = np.abs(y - (level[k] + cam_h)) < 0.25
        if on.sum() > 10:
            s2, _ = surface_below(np.c_[x[on], z[on]], float(np.median(y[on])))
            if s2 is not None:
                print(f"   on floor{k} part: camera {np.median(y[on]) - s2:.3f} m above the surface under it "
                      f"(surface {s2 - level[k]:+.3f} m from floor level)")

print("\nflight slopes from the camera path (rise over horizontal walk), and where the storey halves meet")
for folder in sorted({f["folder"] for f in by.values() if f.get("folder", "").startswith("stairs")}):
    fr = sorted((by[n]["time"], *pose[n], by[n]["name"]) for n in pose if by[n].get("folder") == folder)
    t = np.array([r[0] for r in fr]); P = np.array([r[1:4] for r in fr])
    h = (P[:, 1] - level[a] - cam_h) / (level[b] - level[a])
    for name, lo, hi in (("lower flight", 0.08, 0.38), ("upper flight", 0.62, 0.92)):
        m = (h > lo) & (h < hi)
        if m.sum() < 5:
            print(f"{folder} {name}: too few frames"); continue
        q = P[m]
        horiz = float(np.linalg.norm(q[-1, [0, 2]] - q[0, [0, 2]]))
        rise = abs(q[-1, 1] - q[0, 1])
        print(f"{folder} {name}: rise {rise:.2f} m over {horiz:.2f} m walked, slope {rise / horiz:.2f}")
    n = len(t)
    print(f"{folder}: {n} placed frames, half split at t={t[n // 2]:.1f} s, height there {h[n // 2]:.2f} of the rise")
