"""Top-down picture and camera-height histogram from an .npz made by export_model.py, plus a stats JSON.

usage: plot_model.py MODEL.npz OUT_PREFIX TITLE [--yup]
x against z when the model is aligned (+Y up). Pass --yup=0 for an unaligned model: the vertical axis is
then guessed as the smallest-variance direction of the camera centres.
"""
import json
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

data = np.load(sys.argv[1])
prefix, title = sys.argv[2], sys.argv[3]
c, v, pts = data["centres"], data["views"], data["points"]
aligned = "--unaligned" not in sys.argv
if not aligned:
    # Rotate so the least-spread camera direction becomes "up" (y); only the path shape is judged.
    mean = c.mean(0)
    _, _, vt = np.linalg.svd(c - mean, full_matrices=False)
    basis = np.stack([vt[0], vt[2], vt[1]])  # x, y (up), z
    c, v, pts = (c - mean) @ basis.T, v @ basis.T, (pts - mean) @ basis.T
x, y, z = c[:, 0], c[:, 1], c[:, 2]
step = np.linalg.norm(np.diff(c, axis=0), axis=1)
stats = {
    "title": title, "cameras": len(c), "points": len(pts),
    "x_range_m": [float(x.min()), float(x.max())], "z_range_m": [float(z.min()), float(z.max())],
    "y_range_m": [float(y.min()), float(y.max())],
    "camera_height_mean_m": float(y.mean()), "camera_height_std_m": float(y.std()),
    "consecutive_step_median_m": float(np.median(step)), "consecutive_step_p99_m": float(np.quantile(step, 0.99)),
    "consecutive_step_max_m": float(step.max()), "steps_over_2m": int((step > 2).sum()),
    "reprojection_error_px": float(data["error"]),
}

fig, ax = plt.subplots(figsize=(9, 9), dpi=100)
margin = 2.0
inside = (pts[:, 0] > x.min() - margin) & (pts[:, 0] < x.max() + margin) & (pts[:, 2] > z.min() - margin) & (pts[:, 2] < z.max() + margin)
stats["points_outside_view"] = int((~inside).sum())
sub = pts[inside][:: max(1, int(inside.sum()) // 40000)]
ax.scatter(sub[:, 0], sub[:, 2], s=0.6, c="#c8c8c8", linewidths=0, zorder=1)
dx, dz = v[:, 0], v[:, 2]
norm = np.maximum(np.hypot(dx, dz), 1e-6)
ax.quiver(x, z, dx / norm, dz / norm, angles="xy", scale_units="xy", scale=2.5, width=0.002, color="#444", zorder=2)
sc = ax.scatter(x, z, c=np.arange(len(c)), cmap="turbo", s=14, zorder=3)
fig.colorbar(sc, ax=ax, shrink=0.7, label="photo order (0 = first)")
lo_x, hi_x = np.floor(x.min() - margin), np.ceil(x.max() + margin)
lo_z, hi_z = np.floor(z.min() - margin), np.ceil(z.max() + margin)
ax.set_xlim(lo_x, hi_x)
ax.set_ylim(lo_z, hi_z)
ax.set_xticks(np.arange(lo_x, hi_x + 1, 1), minor=True)
ax.set_yticks(np.arange(lo_z, hi_z + 1, 1), minor=True)
ax.set_xticks(np.arange(np.ceil(lo_x / 5) * 5, hi_x + 1, 5))
ax.set_yticks(np.arange(np.ceil(lo_z / 5) * 5, hi_z + 1, 5))
ax.grid(True, which="minor", linewidth=0.25, color="#bbb")
ax.grid(True, which="major", linewidth=0.6, color="#777")
ax.tick_params(labelsize=7)
ax.set_aspect("equal")
ax.set_xlabel("x (m)" if aligned else "x (model units, unaligned)")
ax.set_ylabel("z (m)" if aligned else "z (model units, unaligned)")
ax.set_title(f"{title}: top-down, {len(c)} cameras, 1 grid square = 1 {'m' if aligned else 'unit'}")
fig.tight_layout()
fig.savefig(prefix + "_topdown.png")
plt.close(fig)

fig, ax = plt.subplots(figsize=(6, 3.5), dpi=100)
ax.hist(y, bins=40, color="#3b6fb6")
ax.set_xlabel("camera height y (m)" if aligned else "camera height (model units)")
ax.set_ylabel("photos")
ax.set_title(f"{title}: camera heights, std {y.std():.2f}")
fig.tight_layout()
fig.savefig(prefix + "_heights.png")
plt.close(fig)

json.dump(stats, open(prefix + "_stats.json", "w"), indent=2)
json.dump(stats, open(prefix + "_stats.json", "w"), indent=2)
print(json.dumps(stats))
