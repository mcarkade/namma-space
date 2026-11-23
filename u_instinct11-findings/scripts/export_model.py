"""Read a COLMAP model with pycolmap and save camera centres, viewing directions and points to an .npz.

usage: export_model.py MODEL_DIR OUT.npz
"""
import sys
import numpy as np
import pycolmap

model = pycolmap.Reconstruction(sys.argv[1])
images = sorted(model.images.values(), key=lambda im: im.name)
centres = np.array([im.projection_center() for im in images])
# Camera +Z (viewing direction) expressed in world coordinates.
views = np.array([im.cam_from_world().rotation.matrix().T @ np.array([0.0, 0.0, 1.0]) for im in images])
points = np.array([p.xyz for p in model.points3D.values()])
np.savez(sys.argv[2], centres=centres, views=views, points=points, names=np.array([im.name for im in images]),
         error=model.compute_mean_reprojection_error())
print(f"{len(images)} images, {len(points)} points -> {sys.argv[2]}")
