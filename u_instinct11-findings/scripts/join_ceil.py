import numpy as np, pycolmap
from pathlib import Path
R = Path.home() / "namma/work/runs"
for f, rng in (("A", (30, 190)), ("B", (290, 450))):
    rec = pycolmap.Reconstruction(R / f"home_floor{f}/sfm/scene/sparse")
    import json
    num = {x["name"]: int(x["source"][:3]) for x in json.load(open(R / f"home_floor{f}/frames.json"))["frames"]}
    cams = np.array([im.projection_center() for im in rec.images.values() if rng[0] <= num[im.name] <= rng[1]])
    lo, hi = cams[:, [0, 2]].min(0) - 1.5, cams[:, [0, 2]].max(0) + 1.5
    p = np.array([q.xyz for q in rec.points3D.values()])
    m = (p[:, 0] > lo[0]) & (p[:, 0] < hi[0]) & (p[:, 2] > lo[1]) & (p[:, 2] < hi[1])
    y = p[m, 1]
    h, e = np.histogram(y, bins=np.arange(-1.5, 5.01, 0.1))
    top = np.argsort(h)[::-1][:4]
    print(f"floor {f} room xz box {np.round(lo,1)}..{np.round(hi,1)}: {m.sum()} points; y percentiles 1/50/99:", np.round(np.percentile(y, [1, 50, 99]), 2),
          "| densest 10cm bins at y =", sorted(np.round(e[top] + 0.05, 2)), "| camera y median", round(float(np.median(cams[:, 1])), 2))
