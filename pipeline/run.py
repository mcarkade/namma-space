"""Namma Space: phone video in, walkable web scene out.

    python pipeline/run.py VIDEO [VIDEO ...] --id home --name "Our home"
    python pipeline/run.py --images FOLDER --id room --name "Test room"
    python pipeline/run.py VIDEO ... --check     # quick on-site check, camera poses only

Stages: frames -> sfm -> align -> train -> nav -> export. Each stage writes its
results under --work (default work/runs/<id>) and is skipped next time if its
output exists, so an interrupted run carries on where it stopped. Different
clips or --fps start again from frames. --redo STAGE reruns that stage and
everything after it.

--check stops after camera poses at low resolution and reports the parts of
the capture (clip and time, or photo names) that are blurry or could not be
placed, so they can be captured again before leaving the site.
"""
import argparse
import sys
import time
from pathlib import Path

from common import REPO, WORK, log, read_json, remove, run, video_inputs

PY = sys.executable
HERE = Path(__file__).resolve().parent
STAGES = ["frames", "sfm", "align", "train", "nav", "export"]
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
    log(f"{name} took {(time.time() - t) / 60:.1f} min")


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


def check_report(work):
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
    ap.add_argument("--camera-height", type=float, default=1.30)
    ap.add_argument("--mapper", choices=("global", "incremental", "storeys"),
                    help="COLMAP mapper: 'storeys' for videos named by floor (incremental per storey, joined on "
                         "the stairs), 'incremental' otherwise. The global mapper folds straight corridor walks.")
    ap.add_argument("--map-every", type=int, default=2, help="with --mapper storeys: map every Nth frame (default 2)")
    args = ap.parse_args()
    if not args.videos and not args.images:
        ap.error("give capture videos or --images")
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
    if not args.mapper:
        from folders import video_folder
        named = {video_folder(Path(p).stem) for p, _ in video_inputs(sources)} if not args.images else set()
        floors = {f for f in named if f and f.startswith("floor")}
        args.mapper = "storeys" if len(floors) >= 2 else "incremental"
        log(f"Mapper: {args.mapper}")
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
        check_report(w)
        return

    scene = w / "sfm" / "scene"
    align_cmd = ["align", "--scene", scene, "--camera-height", args.camera_height, "--frames-json", old]
    stage("align", args, scene / "alignment.json", align_cmd)
    train = w / "train"
    train_cmd = ["train", "--scene", scene, "--out", train, "--steps", args.steps,
                 "--cap-max", args.cap_max, "--data-factor", args.data_factor, "--lpips", "download"]
    if args.patch_size is not None:
        train_cmd += ["--patch-size", args.patch_size]
    if args.ran or args.redo in STAGES[:STAGES.index("train") + 1]:
        remove(train)   # an earlier stage changed, so old training output no longer matches
    elif (train / "checkpoint.pt").exists() and not (train / "point_cloud.ply").exists():
        train_cmd += ["--resume", train / "checkpoint.pt"]
    stage("train", args, train / "point_cloud.ply", train_cmd)
    stage("nav", args, w / "nav" / "nav.json",
          ["nav", "--splats", train / "point_cloud.ply", "--scene", scene, "--out", w / "nav"])
    stage("export", args, REPO / "viewer" / "public" / "scenes" / args.id / "manifest.json",
          ["export", "--splats", train / "point_cloud.ply", "--scene", scene, "--nav", w / "nav",
           "--id", args.id, "--name", args.name or args.id])
    metrics = train / "metrics.json"
    if metrics.exists():
        log(f"Held-out quality: {read_json(metrics)}")
    log(f"Done in {(time.time() - t0) / 60:.0f} min. Open the viewer with ?scene={args.id}")


if __name__ == "__main__":
    main()
