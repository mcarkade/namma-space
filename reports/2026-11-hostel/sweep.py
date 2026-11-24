import sys, json, numpy as np, torch, contextlib, io
from pathlib import Path
from types import SimpleNamespace
sys.path.insert(0, "/root/namma/namma-space/pipeline")
import train, storeys
from plyfile import PlyData
from common import read_json
run = Path("/root/namma/work/runs/hostel"); dev = "cuda"
st, stairs = storeys.walk(run); level, wells = storeys.levels(run, st, stairs)
folder_of = {f["name"]: f["folder"] for f in read_json(run / "frames.json")["frames"]}
V = {k: PlyData.read(str(run / f"storey{k}/train/point_cloud.ply"))["vertex"].data for k in (1, 2)}
P = {k: (V[k]["x"].astype(np.float64), V[k]["y"].astype(np.float64), V[k]["z"].astype(np.float64)) for k in (1, 2)}
well = {k: np.zeros(len(V[k]), bool) for k in (1, 2)}
for lower, eqs, _ in wells:
    for k in (1, 2):
        well[k] |= storeys.inside(eqs, P[k][0], P[k][2], storeys.STAIRWELL_MARGIN)
half = (level[1] + level[2]) / 2
def tosplats(v):
    col = lambda names: torch.from_numpy(np.stack([v[n] for n in names], 1).astype(np.float32)).to(dev)
    return {"means": col("xyz"), "quats": col([f"rot_{i}" for i in range(4)]), "scales": col([f"scale_{i}" for i in range(3)]),
            "opacities": col(["opacity"])[:, 0], "sh0": col([f"f_dc_{i}" for i in range(3)])[:, None],
            "shN": col([f"f_rest_{i}" for i in range(45)]).reshape(-1, 3, 15).transpose(1, 2).contiguous()}
scenes = {k: train.Scene(run / f"storey{k}/scene", 1) for k in (1, 2)}
args = SimpleNamespace(lpips="off", out=Path("/tmp/seam"), sh_interval=1000, save_comparisons=0, data_factor=1)
Path("/tmp/seam").mkdir(exist_ok=True)
L2 = level[2]
for U in (-0.12, 0.0, 0.08, 0.16, 0.3):
    for L in (-0.3, -0.12, 0.0):
        y1, y2 = P[1][1], P[2][1]
        k1 = np.where(well[1], y1 < half, y1 < L2 + U)
        k2 = np.where(well[2], y2 >= half, y2 >= L2 + L)
        merged = tosplats(np.concatenate([V[1][k1], V[2][k2]]))
        res = []
        for k in (1, 2):
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                m = train.evaluate(scenes[k], merged, args, 30000, dev)
            by = {}
            for e in m["views"]:
                by.setdefault("floor" if folder_of[e["name"]].startswith("floor") else "stairs", []).append(e["neutral"]["psnr"])
            res.append(f"s{k}: all {m['neutral']['psnr']:.2f} floor {np.mean(by['floor']):.2f} stairs {np.mean(by['stairs']):.2f}")
        print(f"storey1 up to floor2{U:+.2f}  storey2 from floor2{L:+.2f}  |  " + "  |  ".join(res), flush=True)
