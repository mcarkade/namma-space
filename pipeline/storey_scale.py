"""Make the storeys of a merged model agree in scale, using the corridor width.

sfm.py --mapper storeys maps each storey on its own and joins them with model_merger on the frames
they share, which are the stairs. Each storey's model drifts on the half of the stairs that belongs
to the other floor, so the scale between storeys taken from the stairs can be wrong: on the 27 Nov
hostel video the first floor came out 0.77 times the ground floor. Corridors are the same width on
every floor, so:

  1. each storey model is aligned alone (align.py), which puts it in metres from the camera height;
  2. the corridor width is measured in each: wall-to-wall distance across the corridor from the
     sparse points between knee and head height, along the middle 80% of the corridor walk;
  3. storey k's camera-height scale is corrected by width(storey 1) / width(storey k), and its frames
     (its floor folder and its half of each stairs video) and the points only they see are scaled
     about the stairs landing in the merged model. Points seen from both sides are dropped.

    python pipeline/storey_scale.py --run work/runs/hostel2 --corridor 1=c01,c02 --corridor 2=c05

--corridor names, per storey, the clip prefixes of its corridor video(s) (c01 = the first video).
Writes <run>/sfm/sparse/0 from <run>/sfm/sparse_merged2 and <run>/storey_scale.json.
"""
import argparse
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np
import pycolmap

from common import log, read_json, write_json

HERE = Path(__file__).resolve().parent


def centres(rec, names):
    return {im.name: im.projection_center() for im in rec.images.values() if im.has_pose and im.name in names}


def units(rec_a, rec_b, names):
    """Median ratio of distances between the same frames in rec_a and rec_b."""
    ca, cb = centres(rec_a, names), centres(rec_b, names)
    common = sorted(set(ca) & set(cb))
    rng = np.random.default_rng(0)
    i, j = rng.integers(0, len(common), (2, 20000))
    keep = i != j
    a = np.array([ca[common[x]] for x in i[keep]]) - np.array([ca[common[x]] for x in j[keep]])
    b = np.array([cb[common[x]] for x in i[keep]]) - np.array([cb[common[x]] for x in j[keep]])
    return float(np.median(np.linalg.norm(a, axis=1) / np.maximum(np.linalg.norm(b, axis=1), 1e-9)))


def corridor_width(sparse, prefixes):
    """Wall-to-wall width (m) of an aligned storey model's corridor: the two densest point layers
    either side of the corridor cameras, 5 cm bins (2 cm bins split the wall layers on the 27 Nov
    capture and gave 2.38 m for a 1.75 m corridor), between 0.3 and 2.2 m above the floor."""
    rec = pycolmap.Reconstruction(sparse)
    ims = [im for im in rec.images.values() if im.has_pose and im.name[:3] in prefixes]
    xz = np.array([im.projection_center() for im in ims])[:, [0, 2]]
    ax = np.linalg.svd(xz - xz.mean(0), full_matrices=False)[2][0]
    side = np.array([-ax[1], ax[0]])
    P = np.array([p.xyz for p in rec.points3D.values()])
    q = P[(P[:, 1] > 0.3) & (P[:, 1] < 2.2)][:, [0, 2]]
    along, across = q @ ax, q @ side - np.median(xz @ side)
    lo, hi = np.percentile(xz @ ax, [10, 90])
    across = across[(along > lo) & (along < hi) & (np.abs(across) < 2.5)]
    h, e = np.histogram(across, bins=np.arange(-2.5, 2.501, 0.05))
    mid = len(h) // 2
    left = e[np.argmax(h[:mid])] + 0.025
    right = e[mid + np.argmax(h[mid:])] + 0.025
    return float(right - left)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--run", type=Path, required=True)
    ap.add_argument("--corridor", action="append", required=True, metavar="STOREY=PREFIX[,PREFIX]")
    ap.add_argument("--camera-height", type=float, default=1.30)
    args = ap.parse_args()
    run, sfm = args.run, args.run / "sfm"
    corridor = {int(k): v.split(",") for k, v in (c.split("=") for c in args.corridor)}
    frames = read_json(run / "frames.json")["frames"]
    by = {}
    for f in frames:
        by.setdefault(f.get("folder"), []).append(f["name"])

    metres, width, side = {}, {}, {}
    for k in sorted(corridor):
        tmp = run / f"storey_scale_tmp{k}"
        shutil.rmtree(tmp, ignore_errors=True)
        tmp.mkdir()
        shutil.copytree(sfm / f"sparse_storey{k}", tmp / "sparse")
        subprocess.run([sys.executable, HERE / "align.py", "--scene", tmp, "--camera-height", str(args.camera_height),
                        "--frames-json", run / "frames.json"], check=True)
        metres[k] = read_json(tmp / "alignment.json")["scale_to_metres"]
        width[k] = corridor_width(tmp / "sparse", corridor[k])
        names = set(by.get(f"floor{k}", []))
        for fo, members in by.items():
            if fo and fo.startswith("stairs"):
                a, b = (int(x) for x in fo[6:].split("-"))
                members = sorted(members)
                half = (len(members) + 1) // 2
                if a == k:
                    names.update(members[:half])
                if b == k:
                    names.update(members[half:])
        side[k] = names
        log(f"Storey {k}: {metres[k]:.4f} m per unit from the camera height; corridor {width[k]:.2f} m wide")

    merged = pycolmap.Reconstruction(sfm / "sparse_merged2")
    ref = min(corridor)
    g_ref = units(merged, pycolmap.Reconstruction(sfm / f"sparse_storey{ref}"), set(by.get(f"floor{ref}", [])))
    mids = []
    for fo, members in by.items():
        if fo and fo.startswith("stairs"):
            members = sorted(members)
            c = len(members) // 2
            mids += members[max(0, c - 8): c + 8]
    pivot = np.median(np.array(list(centres(merged, set(mids)).values())), axis=0)
    report = {"reference_storey": ref, "pivot": pivot.round(4).tolist(), "storeys": {}}
    for k in sorted(corridor):
        if k == ref:
            continue
        rel = width[ref] / width[k]
        g_k = units(merged, pycolmap.Reconstruction(sfm / f"sparse_storey{k}"), set(by.get(f"floor{k}", [])))
        f = metres[k] * rel * g_ref / metres[ref] / g_k
        ids = {im.image_id for im in merged.images.values() if im.name in side[k]}
        moved = 0
        for fr in merged.frames.values():
            if not fr.has_pose:
                continue
            ims = [merged.image(d.id) for d in fr.data_ids if d.sensor_id.type == pycolmap.SensorType.CAMERA]
            if ims and ims[0].image_id in ids:
                R = fr.rig_from_world.rotation.matrix()
                c = -R.T @ fr.rig_from_world.translation
                fr.rig_from_world = pycolmap.Rigid3d(fr.rig_from_world.rotation, -R @ (pivot + f * (c - pivot)))
                moved += 1
        scaled = dropped = 0
        for pid in list(merged.point3D_ids()):
            p = merged.point3D(pid)
            seen = {e.image_id for e in p.track.elements}
            if seen <= ids:
                p.xyz = pivot + f * (p.xyz - pivot)
                scaled += 1
            elif seen & ids and not seen <= ids and any(i not in ids for i in seen):
                merged.delete_point3D(pid)
                dropped += 1
        log(f"Storey {k}: corridor width ratio {rel:.3f}; rescaled by {f:.4f} about the landing "
            f"({moved} frames, {scaled} points; {dropped} points seen from both sides dropped)")
        report["storeys"][str(k)] = {"metres_per_unit": metres[k], "corridor_width_m": width[k],
                                     "width_ratio": rel, "rescale": f, "frames": moved}
    report["storeys"][str(ref)] = {"metres_per_unit": metres[ref], "corridor_width_m": width[ref]}
    out = sfm / "sparse" / "0"
    shutil.rmtree(sfm / "sparse", ignore_errors=True)
    out.mkdir(parents=True)
    merged.write(out)
    write_json(run / "storey_scale.json", report)
    for k in corridor:
        shutil.rmtree(run / f"storey_scale_tmp{k}", ignore_errors=True)


if __name__ == "__main__":
    main()
