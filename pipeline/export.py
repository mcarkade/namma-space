"""Stage 6: package a trained scene for the web viewer.

Writes <viewer>/public/scenes/<id>/ with scene.spz, nav.bin and manifest.json,
and adds the scene to index.json. Splats far outside the walkable area (sky
seen through windows, floaters) are clipped. The free Vercel plan accepts at
most 100 MB per upload for the whole site, so if the scene is over 80 MB its
colour detail (spherical-harmonic degree) is reduced until it fits.
"""
import argparse
import json
import shutil
import subprocess
from pathlib import Path

from common import REPO, log, read_json, write_json

LIMIT = 80 * 1024 * 1024
FLOOR_NAMES = ["Ground floor", "First floor", "Second floor", "Third floor", "Fourth floor"]


def to_spz(ply, out, max_sh, clip):
    node = shutil.which("node")
    if not node:
        raise SystemExit("Node.js is needed for the SPZ export. Install Node 20 or newer.")
    res = subprocess.run([node, str(REPO / "pipeline" / "spz.mjs"), str(ply), str(out), str(max_sh),
                          ",".join(f"{v:.3f}" for v in clip)], capture_output=True, text=True)
    if res.returncode != 0:
        raise SystemExit(f"SPZ export failed:\n{res.stderr[-2000:]}")
    return json.loads(res.stdout.strip().splitlines()[-1])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--splats", type=Path, required=True, help="trained point_cloud.ply")
    ap.add_argument("--scene", type=Path, required=True, help="aligned scene folder with alignment.json")
    ap.add_argument("--nav", type=Path, required=True, help="folder with nav.bin and nav.json")
    ap.add_argument("--id", required=True, help="short scene id used in the URL, for example home")
    ap.add_argument("--name", required=True, help="scene name shown in the viewer")
    ap.add_argument("--viewer", type=Path, default=REPO / "viewer")
    ap.add_argument("--margin", type=float, default=1.5, help="metres kept around the walkable area")
    args = ap.parse_args()

    align = read_json(args.scene / "alignment.json")
    nav = read_json(args.nav / "nav.json")
    out = args.viewer / "public" / "scenes" / args.id
    out.mkdir(parents=True, exist_ok=True)

    x0, z0 = nav["origin"]
    x1, z1 = x0 + nav["width"] * nav["cell"], z0 + nav["depth"] * nav["cell"]
    top = max(f["y"] for f in align["floors"]) if align["floors"] else 0.0
    m = args.margin
    clip = [x0 - m, -m, z0 - m, x1 + m, top + 3.5 + m, z1 + m]

    for sh in (3, 2, 1, 0):
        info = to_spz(args.splats, out / "scene.spz", sh, clip)
        log(f"scene.spz with SH degree {sh}: {info['bytes'] / 2**20:.1f} MB, {info['clipped']} splats clipped")
        if info["bytes"] <= LIMIT:
            break
    else:
        raise SystemExit("Even without colour detail the scene is over 80 MB. Train with a lower --cap-max.")

    shutil.copyfile(args.nav / "nav.bin", out / "nav.bin")
    floors = [{"name": FLOOR_NAMES[i] if i < len(FLOOR_NAMES) else f"Floor {i}", "y": f["y"]}
              for i, f in enumerate(align["floors"])]
    manifest = {
        "name": args.name,
        "splat": "scene.spz",
        "splatQuaternion": [0, 0, 0, 1],
        "units": "metres", "up": "+y",
        "eyeHeight": align["camera_height_m"],
        "spawn": align["spawn"],
        "floors": floors,
        "nav": nav,
        "bounds": {"min": clip[:3], "max": clip[3:]},
    }
    write_json(out / "manifest.json", manifest)

    index_path = args.viewer / "public" / "scenes" / "index.json"
    index = read_json(index_path) if index_path.exists() else []
    index = [s for s in index if s["id"] != args.id]
    index.insert(0, {"id": args.id, "name": args.name})
    write_json(index_path, index)
    log(f"Exported to {out}")


if __name__ == "__main__":
    main()
