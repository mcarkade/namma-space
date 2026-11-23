"""Side view (x against height y) of an .npz made by export_model.py. usage: side_view.py MODEL.npz OUT.png TITLE"""
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

d = np.load(sys.argv[1]); c = d["centres"]
if "--unaligned" in sys.argv:
    # Same guess as plot_model.py: least-spread direction of the camera centres becomes "up".
    mean = c.mean(0); _, _, vt = np.linalg.svd(c - mean, full_matrices=False)
    c = (c - mean) @ np.stack([vt[0], vt[2], vt[1]]).T
fig, ax = plt.subplots(figsize=(10, 3.6), dpi=100)
sc = ax.scatter(c[:, 0], c[:, 1], c=np.arange(len(c)), cmap="turbo", s=12)
fig.colorbar(sc, ax=ax, label="photo order (0 = first)")
unit = "model units" if "--unaligned" in sys.argv else "m"
ax.set_xlabel(f"x ({unit})"); ax.set_ylabel(f"camera height y ({unit})")
ax.set_aspect("equal"); ax.grid(True, linewidth=0.3)
ax.set_title(sys.argv[3])
fig.tight_layout(); fig.savefig(sys.argv[2]); print("saved", sys.argv[2])
