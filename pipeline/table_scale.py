"""Scale check from a regulation table tennis table in the model.

No tape measurement was taken on 27 Nov, but the GF common room has an open table tennis table, and
its size is fixed by the rules (ITTF Handbook, rule 2.1): playing surface 2.74 x 1.525 m, 76 cm above
the floor, with a 2 cm white line along every edge. So the blue part of the top is 2.70 x 1.485 m.

The aligned model (align.py, any --camera-height) is searched for blue points on a horizontal surface
between knee and hip height. The largest such patch is the table top. Its long side, short side and
height above the floor are measured robustly (2nd to 98th percentile along its own axes). Each gives
a scale factor; the camera height that makes the model metric is the current one times their median.

    python pipeline/table_scale.py --scene work/runs/hostel2/sfm/scene
"""
import argparse
from pathlib import Path

import numpy as np
import pycolmap

from common import log, read_json, write_json

BLUE_LONG, BLUE_SHORT, TOP_HEIGHT = 2.70, 1.485, 0.76   # m: blue area inside the 2 cm white lines; top above floor


def blue(rgb):
    r, g, b = (rgb[:, i].astype(int) for i in range(3))
    return (b > r + 35) & (b > g + 10) & (b > 70)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--scene", type=Path, required=True, help="aligned scene folder (sparse/ and alignment.json)")
    ap.add_argument("--level", type=float, default=0.0, help="floor height of the storey with the table (m, default 0)")
    ap.add_argument("--out", type=Path, help="where to write the result (default <scene>/table_scale.json)")
    args = ap.parse_args()

    align = read_json(args.scene / "alignment.json")
    rec = pycolmap.Reconstruction(args.scene / "sparse")
    pts = np.array([p.xyz for p in rec.points3D.values()])
    rgb = np.array([p.color for p in rec.points3D.values()])
    y = pts[:, 1] - args.level
    cand = blue(rgb) & (y > 0.45) & (y < 1.2)
    if cand.sum() < 200:
        raise SystemExit(f"Only {cand.sum()} blue points at table height; no table found.")

    # The top is the densest horizontal layer of blue points.
    hist, edges = np.histogram(y[cand], bins=np.arange(0.45, 1.2, 0.01))
    peak = edges[np.argmax(hist)] + 0.005
    layer = cand & (np.abs(y - peak) < 0.03)

    # Largest connected patch in plan (grid of 5 cm cells, 8-connected).
    from scipy import ndimage
    xz = pts[layer][:, [0, 2]]
    lo = xz.min(0)
    cells = np.floor((xz - lo) / 0.05).astype(int)
    grid = np.zeros(cells.max(0) + 1, bool)
    grid[cells[:, 0], cells[:, 1]] = True
    grid = ndimage.binary_closing(grid, iterations=2)
    lab, n = ndimage.label(grid, structure=np.ones((3, 3)))
    sizes = ndimage.sum(grid, lab, range(1, n + 1))
    best = 1 + int(np.argmax(sizes))
    top = xz[lab[cells[:, 0], cells[:, 1]] == best]

    # Sides along the patch's own axes, robust to stray points.
    c = top - top.mean(0)
    axes = np.linalg.svd(c, full_matrices=False)[2]
    proj = c @ axes.T
    span = np.percentile(proj, 98, axis=0) - np.percentile(proj, 2, axis=0)
    # 2-98% of a uniform spread covers 96% of the side.
    long_m, short_m = sorted(span / 0.96, reverse=True)
    top_y = float(np.median(y[layer][lab[cells[:, 0], cells[:, 1]] == best]))

    k = {"long": BLUE_LONG / long_m, "short": BLUE_SHORT / short_m, "height": TOP_HEIGHT / top_y}
    factor = float(np.median(list(k.values())))
    result = {
        "points_on_top": int(len(top)),
        "measured_m": {"long": round(long_m, 3), "short": round(short_m, 3), "height": round(top_y, 3)},
        "rule_m": {"long": BLUE_LONG, "short": BLUE_SHORT, "height": TOP_HEIGHT},
        "factor_each": {s: round(v, 4) for s, v in k.items()},
        "factor": round(factor, 4),
        "spread_percent": round(100 * (max(k.values()) - min(k.values())) / factor, 1),
        "camera_height_used_m": align["camera_height_m"],
        "camera_height_from_table_m": round(align["camera_height_m"] * factor, 3),
        "centre_xz": [round(float(v), 2) for v in top.mean(0)],
    }
    write_json(args.out or args.scene / "table_scale.json", result)
    log(f"Table top: {long_m:.3f} x {short_m:.3f} m at {top_y:.3f} m ({len(top)} points); rule: "
        f"{BLUE_LONG} x {BLUE_SHORT} at {TOP_HEIGHT}. Scale factor {factor:.4f} "
        f"(long {k['long']:.4f}, short {k['short']:.4f}, height {k['height']:.4f}); "
        f"camera height {result['camera_height_from_table_m']} m")


if __name__ == "__main__":
    main()
