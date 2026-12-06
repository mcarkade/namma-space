"""How far apart two mapping runs put the same frames, in metres.

Loads each run's scaled model (sfm/scene/sparse), fits one similarity transform from run B onto run A
over the frames both placed (Umeyama), and reports the leftover distance per frame: median, 95th
percentile and max, overall and per video. Also recomputes the mean reprojection error with a guard,
since one bad point can blow up pycolmap's mean.
  python compare_runs.py RUNS_DIR cpu2 cpu3 [cpu1 ...]   (every later run is compared with the first)
"""
import json
import sys
from pathlib import Path

import numpy as np
import pycolmap


def load(run_dir):
    s = run_dir / "sfm" / "scene" / "sparse"
    s = s / "0" if (s / "0").exists() else s
    rec = pycolmap.Reconstruction(str(s))
    centres = {im.name: np.asarray(im.projection_center()) for im in rec.images.values()}
    return rec, centres


def umeyama(src, dst):
    mu_s, mu_d = src.mean(0), dst.mean(0)
    a, b = src - mu_s, dst - mu_d
    u, d, vt = np.linalg.svd(b.T @ a / len(src))
    s = np.eye(3)
    if np.linalg.det(u) * np.linalg.det(vt) < 0:
        s[2, 2] = -1
    r = u @ s @ vt
    c = np.trace(np.diag(d) @ s) / a.var(0).sum()
    return c, r, mu_d - c * r @ mu_s


def reprojection(rec):
    errs = np.array([p.error for p in rec.points3D.values()])
    finite = errs[np.isfinite(errs)]
    return {"points": len(errs), "non_finite": int(len(errs) - len(finite)),
            "over_100px": int((finite > 100).sum()),
            "median_px": round(float(np.median(finite)), 3),
            "mean_px_below_100": round(float(finite[finite <= 100].mean()), 3),
            "max_px": float(finite.max())}


def video_of(name):
    return name.split("_")[0]


def stats(d):
    return {"median_m": round(float(np.median(d)), 3), "p95_m": round(float(np.percentile(d, 95)), 3),
            "max_m": round(float(d.max()), 3)}


def main():
    root, names = Path(sys.argv[1]), sys.argv[2:]
    recs = {n: load(root / n) for n in names}
    out = {"reprojection": {n: reprojection(recs[n][0]) for n in names}, "pairs": {}}
    ref = recs[names[0]][1]
    for n in names[1:]:
        other = recs[n][1]
        common = sorted(set(ref) & set(other))
        a = np.array([ref[k] for k in common])
        b = np.array([other[k] for k in common])
        c, r, t = umeyama(b, a)
        d = np.linalg.norm(a - (c * (r @ b.T).T + t), axis=1)
        per_video = {}
        for v in sorted({video_of(k) for k in common}):
            m = np.array([video_of(k) == v for k in common])
            per_video[v] = stats(d[m])
        out["pairs"][f"{names[0]}~{n}"] = {"common_frames": len(common), "fitted_scale": round(float(c), 4),
                                           **stats(d), "frames_over_0.5m": int((d > 0.5).sum()),
                                           "per_video": per_video}
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
