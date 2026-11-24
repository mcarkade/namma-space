import sys, numpy as np, torch, contextlib, io, pycolmap
from pathlib import Path
from types import SimpleNamespace
from scipy.spatial import ConvexHull
sys.path.insert(0, "/root/namma/namma-space/pipeline")
import train, storeys
from plyfile import PlyData
from common import read_json
run = Path("/root/namma/work/runs/hostel"); dev = "cuda"
st, stairs = storeys.walk(run); level, _ = storeys.levels(run, st, stairs)
fr = read_json(run / "frames.json")["frames"]; folder_of = {f["name"]: f["folder"] for f in fr}
rec = pycolmap.Reconstruction(str(run / "sfm/scene/sparse")); C = {im.name: im.projection_center() for im in rec.images.values()}
V = {k: PlyData.read(str(run / f"storey{k}/train/point_cloud.ply"))["vertex"].data for k in (1, 2)}
P = {k: (V[k]["x"].astype(np.float64), V[k]["y"].astype(np.float64), V[k]["z"].astype(np.float64)) for k in (1, 2)}
floor_cam = {k: np.median([C[n][1] for n in st[k] if n in C]) for k in (1, 2)}
cam_xz = {k: np.array([C[n][[0, 2]] for n in st[k] if n in C]) for k in (1, 2)}
def wells(flight_only, margin):
    out = {k: np.zeros(len(V[k]), bool) for k in (1, 2)}
    for f, (a, b, names) in stairs.items():
        pts = np.array([C[n] for n in names if n in C])
        if flight_only:
            pts = pts[(pts[:, 1] > floor_cam[1] + 0.3) & (pts[:, 1] < floor_cam[2] - 0.3)]
        eqs = ConvexHull(pts[:, [0, 2]]).equations
        for k in (1, 2):
            out[k] |= storeys.inside(eqs, P[k][0], P[k][2], margin)
    return out
half = (level[1] + level[2]) / 2
def tosplats(v):
    col = lambda names: torch.from_numpy(np.stack([v[n] for n in names], 1).astype(np.float32)).to(dev)
    return {"means": col("xyz"), "quats": col([f"rot_{i}" for i in range(4)]), "scales": col([f"scale_{i}" for i in range(3)]),
            "opacities": col(["opacity"])[:, 0], "sh0": col([f"f_dc_{i}" for i in range(3)])[:, None],
            "shN": col([f"f_rest_{i}" for i in range(45)]).reshape(-1, 3, 15).transpose(1, 2).contiguous()}
scenes = {k: train.Scene(run / f"storey{k}/scene", 1) for k in (1, 2)}
Path("/tmp/seam").mkdir(exist_ok=True)
args = SimpleNamespace(lpips="off", out=Path("/tmp/seam"), sh_interval=1000, save_comparisons=0, data_factor=1)
def score(k1, k2, label):
    merged = tosplats(np.concatenate([V[1][k1], V[2][k2]]))
    res = []
    for k in (1, 2):
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            m = train.evaluate(scenes[k], merged, args, 30000, dev)
        by = {}
        for e in m["views"]:
            by.setdefault("floor" if folder_of[e["name"]].startswith("floor") else "stairs", []).append(e["neutral"]["psnr"])
        res.append(f"s{k}: all {m['neutral']['psnr']:.2f} floor {np.mean(by['floor']):.2f} stairs {np.mean(by['stairs']):.2f}")
    print(f"{label:38s} | " + "  |  ".join(res), flush=True)
L2 = level[2]; y1, y2 = P[1][1], P[2][1]
# floor cameras inside the current wells?
for fo, mg in ((False, 1.2), (True, 0.6)):
    for f, (a, b, names) in stairs.items():
        pts = np.array([C[n] for n in names if n in C])
        if fo: pts = pts[(pts[:, 1] > floor_cam[1] + 0.3) & (pts[:, 1] < floor_cam[2] - 0.3)]
        eqs = ConvexHull(pts[:, [0, 2]]).equations
        for k in (1, 2):
            print(f"  wells flight_only={fo} margin={mg} {f}: {storeys.inside(eqs, cam_xz[k][:, 0], cam_xz[k][:, 1], mg).sum()} of {len(cam_xz[k])} floor{k} cameras inside")
score(y1 < L2, y2 >= L2 - 0.12, "no wells")
for fo, mg in ((False, 1.2), (False, 0.6), (True, 0.6), (True, 0.3)):
    w = wells(fo, mg)
    score(np.where(w[1], y1 < half, y1 < L2), np.where(w[2], y2 >= half, y2 >= L2 - 0.12), f"wells flight_only={fo} margin={mg}")
# storeys alone for reference, and union (no cut at all)
score(np.ones(len(y1), bool), np.zeros(len(y2), bool), "storey 1 only, full")
score(np.zeros(len(y1), bool), np.ones(len(y2), bool), "storey 2 only, full")
