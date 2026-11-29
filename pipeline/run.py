"""Namma Space: phone video in, walkable web scene out.

    python pipeline/run.py VIDEO [VIDEO ...] --id home --name "Our home"
    python pipeline/run.py --images FOLDER --id room --name "Test room"
    python pipeline/run.py VIDEO ... --check     # quick on-site check, camera poses only

A capture filmed floor by floor (videos named R<nn>_<floor>_<Room>, R<nn>_Stairs_<from>-<to>) takes
--measurements, the taped survey: the floor-to-floor height sets the scale and the file names the
floors. Each floor is then trained on its own and the walkable map is built over all of them:

    python pipeline/run.py raw_capture/R*.MOV --measurements measurements.json --id hostel --name "Hostel"

Stages: frames -> sfm -> align -> scale -> train -> nav -> export, then the walkcheck, the scale
checks against taped lengths (checks.py) and report.json in the run folder. Each stage writes its
results under --work (default work/runs/<id>) and is skipped next time if its
output exists, so an interrupted run carries on where it stopped. Different
clips or --fps start again from frames. --redo STAGE reruns that stage and
everything after it.

--check stops after camera poses at low resolution and reports the parts of
the capture (clip and time, or photo names) that are blurry or could not be
placed, so they can be captured again before leaving the site.
"""
import argparse
import json
import platform
import shutil
import subprocess
import sys
import time
from pathlib import Path

from common import REPO, WORK, log, read_json, remove, run, video_inputs, write_json

PY = sys.executable
HERE = Path(__file__).resolve().parent
STAGES = ["frames", "sfm", "align", "scale", "train", "nav", "export"]
MINUTES = {}   # stage -> minutes, for report.json
PROVISIONAL_HEIGHT = 1.30   # m; only the starting scale, replaced by the survey
TRAIN_FPS = 3.0   # frames per second of video kept for training; poses use more so neighbours overlap


def stage(name, args, done, cmd):
    """Run a stage unless its output exists. Once a stage runs, every later stage runs too."""
    forced = args.ran or (args.redo and STAGES.index(name) >= STAGES.index(args.redo))
    if done.exists() and not forced:
        log(f"{name}: already done ({done})")
        return
    args.ran = True
    log(f"=== {name} ===")
    t = time.time()
    run([PY, HERE / f"{cmd[0]}.py", *cmd[1:]], args.work / "pipeline.log")
    MINUTES[name] = MINUTES.get(name, 0) + (time.time() - t) / 60
    log(f"{name} took {(time.time() - t) / 60:.1f} min")


def forced(args, name):
    return args.ran or (args.redo and STAGES.index(name) >= STAGES.index(args.redo))


def check_survey(ap, args):
    """Refuse a capture the survey cannot scale, before hours of processing. No height is assumed."""
    from folders import floor_number
    meas = read_json(args.measurements) if args.measurements else {}
    if args.floors and not args.measurements:
        ap.error("videos named by floor need --measurements (the taped survey)")
    names = {f"floor{floor_number(k)}" for k in meas.get("floor_names") or {}}
    if missing := [f for f in args.floors if f not in names]:
        ap.error(f"floor_names in {args.measurements} has no name for {', '.join(missing)}")
    if len(args.floors) < 2:
        taped = meas.get("camera_height_cm")
        if args.floors and not taped:
            ap.error(f"one floor has no floor-to-floor height: add the taped camera_height_cm to {args.measurements}")
        args.camera_height = args.camera_height or (taped / 100 if taped else None)
        if not args.camera_height:
            ap.error("the scale needs the taped camera height: camera_height_cm in --measurements, or --camera-height")


def check_paths(args, w, scene, frames_json):
    """Stop before training if a camera path jumps (photos have no path to check)."""
    if not args.images:
        run([PY, HERE / "foldcheck.py", "--scene", scene, "--frames-json", frames_json,
             "--out", w / "path_check.json"], w / "pipeline.log")


def train_floors(args, w, train_args):
    """One Gaussian model per floor (each with the stairs that touch it), merged for the walkable map."""
    merged = w / "train" / "point_cloud.ply"
    if merged.exists() and not forced(args, "train"):
        log(f"train: already done ({merged})")
        return
    if forced(args, "train"):
        for d in [w / "train", *w.glob("storey*")]:
            remove(d)
    args.ran = True
    t = time.time()
    log("=== train (one model per floor) ===")
    run([PY, HERE / "storeys.py", "split", "--run", w], w / "pipeline.log")
    for scene in storey_dirs(w, "scene"):
        out = scene.parent / "train"
        cmd = [PY, HERE / "train.py", "--scene", scene, "--out", out, *train_args]
        if (out / "point_cloud.ply").exists():
            continue
        if (out / "checkpoint.pt").exists():
            cmd += ["--resume", out / "checkpoint.pt"]
        s = time.time()
        run(cmd, w / "pipeline.log")
        MINUTES[f"train {scene.parent.name}"] = (time.time() - s) / 60
    run([PY, HERE / "storeys.py", "merge", "--run", w], w / "pipeline.log")
    run([PY, HERE / "storeys.py", "eval", "--run", w], w / "pipeline.log")
    MINUTES["train"] = (time.time() - t) / 60
    log(f"train took {MINUTES['train']:.1f} min")


def storey_dirs(w, sub):
    return sorted((d / sub for d in w.glob("storey*") if (d / sub).exists()), key=lambda p: int(p.parent.name[6:]))


def walkcheck(scene_dir, out):
    """The viewer's own collision code walks the exported map from the spawn point."""
    node = shutil.which("node")
    if not node:
        raise SystemExit("node is needed for the walkcheck")
    subprocess.run([node, str(HERE / "walkcheck.mjs"), str(scene_dir), str(out)], check=True,
                   stdout=subprocess.DEVNULL)
    return read_json(out)


def hardware():
    gpu = subprocess.run(["nvidia-smi", "--query-gpu=name,memory.total", "--format=csv,noheader"],
                         capture_output=True, text=True).stdout.strip() if shutil.which("nvidia-smi") else "none"
    return {"gpu": gpu, "cpu": platform.processor() or platform.machine(), "python": platform.python_version()}


def fmt(t):
    return f"{int(t // 60)}:{t % 60:04.1f}"


def spans(names, by_name):
    """Frame names -> [clip, start, end] stretches, splitting where frames are more than 3 s apart."""
    out, cur = [], None
    for clip, t in sorted((by_name[n]["clip"], by_name[n]["time"]) for n in names if n in by_name):
        if cur and cur[0] == clip and t - cur[2] <= 3.0:
            cur[2] = t
        else:
            if cur:
                out.append(cur)
            cur = [clip, t, t]
    return out + [cur] if cur else out


def shape_report(work, folders, floor_to_floor):
    """Placed is not the same as right: a dark stairwell can be placed at the wrong height. Each stairs
    video must start and end at the camera height of the floors it joins, next to that floor's own
    frames, and the floors must be as far apart as measured. Returns the number of problems."""
    import numpy as np
    import pycolmap
    from folders import parse
    rec = pycolmap.Reconstruction(work / "sfm" / "scene" / "sparse")
    centre = {im.name: im.projection_center() for im in rec.images.values() if im.has_pose}
    plane, floor_xz = {}, {}
    for folder, names in folders.items():
        kind = parse(folder)
        pts = np.array([centre[n] for n in names if n in centre])
        if kind[0] == "floor" and len(pts):
            plane[kind[1]] = float(np.median(pts[:, 1]))
            floor_xz[kind[1]] = pts[:, [0, 2]]
    problems = 0
    for folder, names in folders.items():
        kind = parse(folder)
        if kind[0] != "stairs" or kind[1] not in plane or kind[2] not in plane:
            continue
        placed = [n for n in sorted(names) if n in centre]
        for end, floor, part in (("start", kind[1], placed[:8]), ("end", kind[2], placed[-8:])):
            if not part:
                continue
            p = np.median(np.array([centre[n] for n in part]), axis=0)
            dy = p[1] - plane[floor]
            dxz = float(np.min(np.linalg.norm(floor_xz[floor] - p[[0, 2]], axis=1)))
            bad = abs(dy) > 0.3 or dxz > 1.5
            print(f"{'!' if bad else ' '} {folder} {end}: {dy:+.2f} m from floor{floor}'s camera height, "
                  f"{dxz:.1f} m from its nearest frame" + (". Film this stairs video again, lit and slow." if bad else ""))
            problems += bad
    if floor_to_floor and len(plane) >= 2:
        k = sorted(plane)
        for a, b in zip(k, k[1:]):
            got = plane[b] - plane[a]
            bad = abs(got / floor_to_floor - 1) > 0.10
            print(f"{'!' if bad else ' '} floor{a} to floor{b}: {got:.2f} m in the model against {floor_to_floor:.2f} m "
                  f"measured ({100 * (got / floor_to_floor - 1):+.0f}%)"
                  + (". The stairs are not tied down: film both stairs videos again, lit." if bad else ""))
            problems += bad
    return problems


def check_report(work, floor_to_floor=None):
    frames = read_json(work / "frames.json")
    sfm = read_json(work / "sfm" / "sfm_report.json")
    by_name = {f["name"]: f for f in frames["frames"]}
    if "other_pieces" in sfm:
        others = sfm["other_pieces"]
    else:   # report from before pieces were recorded: read them from the models
        from sfm import pieces
        others = [names for _, names in pieces(work / "sfm" / "sparse")[1:]]
    elsewhere = {n for piece in others for n in piece}
    if frames.get("photos"):
        source = {f["time"]: (f"{f['folder']}: " if f.get("folder") else "") + f["source"] for f in frames["frames"]}

        def where(clip, a, b):
            if a == b:
                return f"photo {source[a]}"
            last = source[b].split(": ")[-1]
            return f"photos {source[a]} to {last}"
        unit, again, min_span = "photos", "Take those photos again, with more overlap.", 0
    else:
        def where(clip, a, b):
            return f"clip {clip} {fmt(a)}-{fmt(b)}"
        unit, again, min_span = "frames", "Film that area again, slower.", 1.0
    print("\n================ ON-SITE CHECK ================")
    print(f"Placed {sfm['registered']} of {sfm['images']} {unit} ({100 * sfm['registered_fraction']:.0f}%) in the main model.")
    problems = 0
    folders = {}
    for f in frames["frames"]:
        if f.get("folder"):
            folders.setdefault(f["folder"], []).append(f["name"])
    lost = set(sfm["unregistered"])
    for folder, names in folders.items():   # each part of the walk must be placed on its own merits
        placed = sum(n not in lost for n in names)
        flag = "!" if placed < 0.95 * len(names) else " "
        print(f"{flag} {folder}: placed {placed} of {len(names)} {unit}")
        problems += flag == "!"
    if sfm["models"] > 1:
        print(f"! The capture broke into {sfm['models']} pieces that do not connect.")
        problems += 1
    for i, piece in enumerate(others, 2):
        parts = ", ".join(where(c, a, b) for c, a, b in spans(piece, by_name))
        print(f"! Piece {i} ({len(piece)} {unit}: {parts}) is not joined to the main model. "
              f"Capture a slow, overlapping join from it into an area of the main model.")
    for clip, a, b in spans([n for n in sfm["unregistered"] if n not in elsewhere], by_name):
        if b - a >= min_span:
            print(f"! {where(clip, a, b)}: could not be placed. {again}")
            problems += 1
    for clip, a, b in frames["blurry_spans"]:
        print(f"! {where(clip, a, b)}: blurry. Retake steadier.")
        problems += 1
    if folders and (work / "sfm" / "scene" / "alignment.json").exists():
        problems += shape_report(work, folders, floor_to_floor)
    if not frames.get("photos") and (work / "sfm" / "scene" / "alignment.json").exists():
        from foldcheck import check
        for p in check(work / "sfm" / "scene", work / "frames.json")[1]:
            print(f"! clip {p['clip']} {fmt(p['from_s'])}-{fmt(p['to_s'])}: the camera path jumps {p['metres']} m, so part of "
                  f"the walk is placed wrongly. Film that area again, with a slow turn and more overlap.")
            problems += 1
    ok = sfm["registered_fraction"] >= 0.95 and sfm["models"] == 1
    print("RESULT:", "GOOD - safe to leave." if ok and not problems else "RE-FILM the parts listed above.")
    print("===============================================\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("videos", nargs="*", type=Path, help="capture videos in filming order, or a folder of them")
    ap.add_argument("--images", type=Path, help="use a folder of photos instead of videos")
    ap.add_argument("--id", required=True, help="short scene id, used in the viewer URL")
    ap.add_argument("--name", help="scene name shown in the viewer")
    ap.add_argument("--work", type=Path, help="working folder (default work/runs/<id>)")
    ap.add_argument("--check", action="store_true", help="quick on-site check only")
    ap.add_argument("--redo", choices=STAGES, help="rerun this stage and the ones after it")
    ap.add_argument("--fps", type=float, default=6.0, help="frames per second of video used for camera poses")
    ap.add_argument("--dense", action="append", metavar="VIDEO=START-END@FPS",
                    help="a stretch of one video sampled at a higher rate (see frames.py); repeatable")
    ap.add_argument("--steps", type=int, default=30000)
    ap.add_argument("--cap-max", type=int, default=1500000, help="Gaussian budget (1.5M for 24 GB, 400k for 6 GB)")
    ap.add_argument("--data-factor", type=int, default=1, help="training image downscale")
    ap.add_argument("--patch-size", type=int, help="training crop size; 0 forces full images (default: crops only on <=8 GB GPUs)")
    ap.add_argument("--camera-height", type=float, help="measured height of the lens above the floor (m); the scale of a "
                    "capture without stairs (default: camera_height_cm in --measurements)")
    ap.add_argument("--mapper", choices=("global", "incremental", "storeys"),
                    help="COLMAP mapper: 'storeys' for videos named by floor (incremental per storey, joined on "
                         "the stairs), 'incremental' otherwise. The global mapper folds straight corridor walks.")
    ap.add_argument("--map-every", type=int, help="with incremental mapping: map every Nth frame, then place the "
                                                   "rest (default 1 for the storeys mapper, 2 otherwise, 4 for --check)")
    ap.add_argument("--floor-to-floor", type=float, help="measured height between floors (m); --check compares the model with it")
    ap.add_argument("--measurements", type=Path, help="taped survey (measurements.json): floor-to-floor heights, floor "
                                                      "names and, for a single floor, the camera height")
    args = ap.parse_args()
    if not args.videos and not args.images:
        ap.error("give capture videos or --images")
    if args.videos:
        from folders import video_folder
        named = {video_folder(Path(p).stem) for p, _ in video_inputs(args.videos)}
        args.floors = sorted(f for f in named if f and f.startswith("floor"))
        args.mapper = args.mapper or ("storeys" if len(args.floors) >= 2 else "incremental")
        if not args.check:
            check_survey(ap, args)
    else:
        args.floors, args.mapper = [], args.mapper or "incremental"
    # Until the survey sets the scale, poses need only be roughly metric.
    args.camera_height = args.camera_height or PROVISIONAL_HEIGHT
    args.ran = False
    args.work = args.work or WORK / "runs" / (args.id + ("_check" if args.check else ""))
    args.work.mkdir(parents=True, exist_ok=True)
    w = args.work
    t0 = time.time()

    sources = [args.images] if args.images else args.videos
    images = w / "frames"
    # The check samples as densely as the full run, at half the resolution, so it finds the same breaks.
    width = 960 if args.check else 1920
    old = w / "frames.json"
    o = read_json(old) if old.exists() and not args.redo else None
    # Runs made before clip sizes were recorded list plain paths; those are not compared.
    if o and o["videos"] and isinstance(o["videos"][0], list):
        if [o["videos"], o["fps"], o["width"], o.get("dense", [])] != [video_inputs(sources), args.fps, width, args.dense or []]:
            log("The capture or settings differ from the last run here, so starting again from frames.")
            args.redo = "frames"
    dense = [x for d in args.dense or [] for x in ("--dense", d)]
    stage("frames", args, old, ["frames", *sources, "--out", images, "--fps", args.fps, "--width", width, *dense])
    log(f"Mapper: {args.mapper}")
    # Every frame for the storeys mapper: mapping every 2nd frame joined the second-floor corridor at the
    # wrong size in 2 of 3 runs on the 29 Nov capture; every frame mapped it cleanly (30 Nov).
    args.map_every = args.map_every or (4 if args.check else 1 if args.mapper == "storeys" else 2)
    sfm_cmd = ["sfm", "--images", images, "--work", w / "sfm", "--mapper", args.mapper, "--map-every", args.map_every]
    sfm_cmd += ["--frames-json", old]   # frames in floor/stairs folders follow the folder rule
    if args.check:
        sfm_cmd += ["--max-features", 4096]
    elif args.images:
        # Exhaustive matching gives more points at a lower reprojection error than sequential matching
        # for photo sets of a few hundred. The quick check keeps the faster sequential matching.
        sfm_cmd += ["--exhaustive"]
    else:
        sfm_cmd += ["--train-every", max(1, round(args.fps / TRAIN_FPS))]
    stage("sfm", args, w / "sfm" / "sfm_report.json", sfm_cmd)
    if args.check:
        if args.videos:   # metres and floor levels, for the shape and path checks
            stage("align", args, w / "sfm" / "scene" / "alignment.json",
                  ["align", "--scene", w / "sfm" / "scene", "--camera-height", args.camera_height, "--frames-json", old,
                   *(["--levels-from-cameras"] if args.mapper == "storeys" else [])])
        check_report(w, args.floor_to_floor)
        return

    scene = w / "sfm" / "scene"
    align_cmd = ["align", "--scene", scene, "--camera-height", args.camera_height, "--frames-json", old]
    if args.mapper == "storeys":
        align_cmd += ["--levels-from-cameras"]
    stage("align", args, scene / "alignment.json", align_cmd)
    train_args = ["--steps", args.steps, "--cap-max", args.cap_max, "--data-factor", args.data_factor, "--lpips", "download"]
    if args.patch_size is not None:
        train_args += ["--patch-size", args.patch_size]
    train = w / "train"
    if args.floors:   # videos named by floor
        stage("scale", args, scene / "scale.json",
              ["scale", "--scene", scene, "--frames-json", old, "--measurements", args.measurements.resolve()])
    if args.mapper == "storeys":
        check_paths(args, w, scene, old)
        train_floors(args, w, train_args)
        splats = ["--storey-splats", *[d / "point_cloud.ply" for d in storey_dirs(w, "train")]]
    else:
        check_paths(args, w, scene, old)
        train_cmd = ["train", "--scene", scene, "--out", train, *train_args]
        if args.ran or args.redo in STAGES[:STAGES.index("train") + 1]:
            remove(train)   # an earlier stage changed, so old training output no longer matches
        elif (train / "checkpoint.pt").exists() and not (train / "point_cloud.ply").exists():
            train_cmd += ["--resume", train / "checkpoint.pt"]
        stage("train", args, train / "point_cloud.ply", train_cmd)
        splats = ["--splats", train / "point_cloud.ply"]
    stage("nav", args, w / "nav" / "nav.json",
          ["nav", "--splats", train / "point_cloud.ply", "--scene", scene, "--out", w / "nav"])
    out = REPO / "viewer" / "public" / "scenes" / args.id
    stage("export", args, out / "manifest.json",
          ["export", *splats, "--scene", scene, "--nav", w / "nav", "--id", args.id, "--name", args.name or args.id])

    walk = walkcheck(out, w / "walkcheck.json")
    if args.floors:   # scale error against the taped lengths that did not set the scale
        run([PY, HERE / "checks.py", "--run", w, "--measurements", args.measurements.resolve()], w / "pipeline.log")
    sfm = read_json(w / "sfm" / "sfm_report.json")
    report = {
        "command": " ".join(sys.argv),
        "inputs": [{"file": Path(p).name, "bytes": n} for p, n in video_inputs(sources)],
        "hardware": hardware(),
        "minutes": {k: round(v, 1) for k, v in MINUTES.items()},
        "frames_placed": {"placed": sfm["registered"], "of": sfm["images"]},
        "scale": read_json(scene / "scale.json") if (scene / "scale.json").exists() else None,
        "scale_error": read_json(w / "checks.json")["checks"] if (w / "checks.json").exists() else None,
        "held_out": {d.parent.name: read_json(d / "metrics.json").get("neutral")
                     for d in storey_dirs(w, "train")} or read_json(train / "metrics.json").get("neutral"),
        "walkcheck": {f["name"]: {k: f[k] for k in ("walkable_m2", "body_fits_m2", "walker_reach_m2")}
                      for f in walk["floors"]},
        "walkcheck_stuck_on_floors_m2": walk.get("stuck_on_floors_m2"),
    }
    write_json(w / "report.json", report)
    for f, r in report["walkcheck"].items():
        log(f"walkcheck {f}: walker reaches {r['walker_reach_m2']} m2 of {r['walkable_m2']} m2 walkable")
    log(f"Report: {w / 'report.json'}")
    log(f"Done in {(time.time() - t0) / 60:.0f} min. Open the viewer with ?scene={args.id}")

if __name__ == "__main__":
    main()
