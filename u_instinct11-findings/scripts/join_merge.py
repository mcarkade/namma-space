"""Join floor A and floor B into one scene: B's splats and cameras go into A's frame, then each floor keeps its own side of a cut.

usage: join_merge.py OUT_RUN_DIR
Floor level of B in A's frame comes from the median camera heights; the cut sits just below B's floor, and inside the
stairwell footprint at the half-landing, so the stairs come from the floor that photographed each flight best.
"""
import json, sys
from pathlib import Path
import numpy as np, torch, pycolmap
from plyfile import PlyData, PlyElement
from scipy.spatial import ConvexHull
from scipy.spatial.transform import Rotation

exec(open(Path(__file__).with_name("join_fit.py")).read().split("s, Rm, t = fit4")[0].replace("print(", "(lambda *a: None)("))
f = np.load(Path(__file__).with_name("join_fit.npz")); s, Rm, t = float(f["s"]), f["R"], f["t"]
out = Path(sys.argv[1]); (out / "train").mkdir(parents=True, exist_ok=True); scene = out / "sfm" / "scene"; (scene / "sparse").mkdir(parents=True, exist_ok=True)
CAM_H = 1.4

# ---- camera positions in A's frame
def pose_in_a(n):
    if n in A and (n <= 226 or n >= 540):
        im = A[n]; return im.projection_center(), im.cam_from_world().rotation.matrix(), "A"
    im = B[n]; Rcw = im.cam_from_world().rotation.matrix() @ Rm.T
    return s * Rm @ im.projection_center() + t, Rcw, "B"
poses = {n: pose_in_a(n) for n in range(1, 641) if n in A or n in B}
ya = np.median([poses[n][0][1] for n in list(range(30, 190)) + list(range(580, 640))])
yb = np.median([poses[n][0][1] for n in range(250, 520)])
floorB = yb - CAM_H                       # B's floor in A's frame (A's floor is y = 0)
stair = np.array([poses[n][0] for n in list(range(206, 232)) + list(range(535, 561))])
landing = np.median([poses[n][0][1] for n in list(range(218, 225)) + list(range(547, 553))]) - CAM_H
hull = ConvexHull(stair[:, [0, 2]]); eq = hull.equations
print(f"floor A cam median {ya:.2f}, floor B level {floorB:.2f} m above floor A, landing {landing:.2f}, stairwell hull {hull.volume:.1f} m2")

def y_cut(x, z, margin=1.2):
    inside = (eq[:, 0][None] * x[:, None] + eq[:, 1][None] * z[:, None] + eq[:, 2][None]).max(1) <= margin
    return np.where(inside, landing, floorB - 0.12), inside

# ---- SH rotation matrix (exact, in gsplat's own basis)
from gsplat import spherical_harmonics
def basis(d):
    d = torch.tensor(d, dtype=torch.float32, device="cuda"); K = 16
    cols = []
    for k in range(K):
        c = torch.zeros(len(d), K, 3, device="cuda"); c[:, k, :] = 1
        cols.append(spherical_harmonics(3, d, c)[:, 0])
    return torch.stack(cols, 1).double().cpu().numpy()                    # (N, K)
rng = np.random.default_rng(0); D = rng.normal(size=(600, 3)); D /= np.linalg.norm(D, axis=1, keepdims=True)
Y = basis(D); Yr = basis(D @ Rm)                                         # Rm^T d for row vectors d is d @ Rm
M = np.linalg.pinv(Y) @ Yr                                                # new = M @ old coefficients
print("SH rotation fit error", np.abs(Y @ M - Yr).max())
assert np.abs(Y @ M - Yr).max() < 1e-3

# ---- splats
def read(path):
    v = PlyData.read(str(path))["vertex"].data; return v
va = read(R / "home_floorA/train/point_cloud.ply"); vb = read(R / "home_floorB/train/point_cloud.ply")
names = va.dtype.names
# transform B
xyz = np.stack([vb["x"], vb["y"], vb["z"]], 1).astype(np.float64)
xyz_b = (s * (Rm @ xyz.T)).T + t
q = np.stack([vb[f"rot_{i}"] for i in range(4)], 1).astype(np.float64)                       # wxyz
qr = Rotation.from_matrix(Rm).as_quat()                                                      # xyzw
rot = Rotation.from_quat(qr) * Rotation.from_quat(q[:, [1, 2, 3, 0]])
q2 = rot.as_quat()[:, [3, 0, 1, 2]]
sh = np.stack([vb["f_dc_0"], vb["f_dc_1"], vb["f_dc_2"]], 1)[:, None, :]                      # (N,1,3)
rest = np.stack([np.stack([vb[f"f_rest_{c * 15 + k}"] for k in range(15)], 1) for c in range(3)], 2)   # (N,15,3)
coef = np.concatenate([sh, rest], 1).astype(np.float64)
coef = np.einsum("jk,nkc->njc", M, coef)
vb2 = vb.copy()
for i, a in enumerate("xyz"): vb2[a] = xyz_b[:, i]
for i in range(4): vb2[f"rot_{i}"] = q2[:, i]
for i in range(3): vb2[f"scale_{i}"] = vb[f"scale_{i}"] + np.log(s)
for c in range(3):
    vb2[f"f_dc_{c}"] = coef[:, 0, c]
    for k in range(15): vb2[f"f_rest_{c * 15 + k}"] = coef[:, 1 + k, c]

ca, ia = y_cut(va["x"].astype(np.float64), va["z"].astype(np.float64))
cb, ib = y_cut(vb2["x"].astype(np.float64), vb2["z"].astype(np.float64))
keepA = va["y"] < ca; keepB = vb2["y"] >= cb
print(f"A keeps {keepA.sum():,} of {len(va):,}; B keeps {keepB.sum():,} of {len(vb2):,}")
merged = np.concatenate([va[keepA], vb2[keepB]])
PlyData([PlyElement.describe(merged, "vertex")], text=False, byte_order="<").write(str(out / "train" / "point_cloud.ply"))

# ---- scene: merged cameras (text model), alignment.json
(scene / "sparse").mkdir(exist_ok=True)
camA = next(iter(pycolmap.Reconstruction(R / "home_floorA/sfm/scene/sparse").cameras.values()))
(scene / "sparse" / "cameras.txt").write_text("1 PINHOLE %d %d %s\n" % (camA.width, camA.height, " ".join(f"{v:.6f}" for v in camA.params)))
lines = []
for i, n in enumerate(sorted(poses), 1):
    C, Rcw, _ = poses[n]; tv = -Rcw @ C; qq = Rotation.from_matrix(Rcw).as_quat()
    lines += [f"{i} {qq[3]} {qq[0]} {qq[1]} {qq[2]} {tv[0]} {tv[1]} {tv[2]} 1 p_{n:05d}.jpg", ""]
(scene / "sparse" / "images.txt").write_text("\n".join(lines) + "\n"); (scene / "sparse" / "points3D.txt").write_text("")
al = json.load(open(R / "home_floorA/sfm/scene/alignment.json"))
nA = sum(1 for n in poses if poses[n][2] == "A"); nB = len(poses) - nA
al["floors"] = [{"y": 0.0, "cameras": nA}, {"y": round(float(floorB), 3), "cameras": nB}]
pos = np.array([poses[n][0] for n in sorted(poses)])
al["bounds"] = {"min": np.round(pos.min(0) - 1, 3).tolist(), "max": np.round(pos.max(0) + 3, 3).tolist()}
al["joined"] = {"b_to_a_scale": s, "b_to_a_yaw_deg": float(np.degrees(np.arctan2(Rm[2, 0], Rm[0, 0]))), "b_to_a_translation": t.tolist(),
                "floor_b_level_m": float(floorB), "landing_m": float(landing)}
json.dump(al, open(scene / "alignment.json", "w"), indent=2)
rec = pycolmap.Reconstruction(scene / "sparse"); print("scene cameras readable:", len(rec.images))
