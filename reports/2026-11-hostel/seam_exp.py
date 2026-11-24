import sys, json, numpy as np, torch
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
def keepmask(k, v):
    x, y, z = (v[a].astype(np.float64) for a in "xyz")
    m = y < storeys.cut(k, x, z, level, wells)
    if k - 1 in level: m &= y >= storeys.cut(k - 1, x, z, level, wells)
    return m
K = {k: keepmask(k, V[k]) for k in (1, 2)}
def tosplats(v):
    col = lambda names: torch.from_numpy(np.stack([v[n] for n in names], 1).astype(np.float32)).to(dev)
    return {"means": col("xyz"), "quats": col([f"rot_{i}" for i in range(4)]), "scales": col([f"scale_{i}" for i in range(3)]),
            "opacities": col(["opacity"])[:, 0], "sh0": col([f"f_dc_{i}" for i in range(3)])[:, None],
            "shN": col([f"f_rest_{i}" for i in range(45)]).reshape(-1, 3, 15).transpose(1, 2).contiguous()}
import contextlib, io
for k in (1, 2):
    o = 3 - k
    scene = train.Scene(run / f"storey{k}/scene", 1)
    args = SimpleNamespace(lpips="off", out=Path("/tmp/seam"), sh_interval=1000, save_comparisons=0, data_factor=1)
    Path("/tmp/seam").mkdir(exist_ok=True)
    cases = {"own full": V[k], "own cut": V[k][K[k]], "own full + other cut": np.concatenate([V[k], V[o][K[o]]]),
             "merged": np.concatenate([V[k][K[k]], V[o][K[o]]])}
    for name, v in cases.items():
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            m = train.evaluate(scene, tosplats(v), args, 30000, dev)
        by = {}
        for e in m["views"]:
            by.setdefault(folder_of[e["name"]], []).append(e["neutral"]["psnr"])
        print(f"storey {k} views, {name:22s}", "  ".join(f"{f} {np.mean(p):.2f}" for f, p in sorted(by.items())), flush=True)
# where does the other storey's kept part sit relative to own cameras?
