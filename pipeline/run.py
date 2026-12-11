"""Namma Space: phone video in, walkable web scene out.

    python pipeline/run.py raw_capture/R*.MOV --measurements measurements.json --id office --name "Office"
    python pipeline/run.py raw_capture/R*.MOV --id office --check     # quick on-site check, camera poses only

Videos are named by floor: R<nn>_<floor>_<Room> and R<nn>_Stairs[letter]_<from>-<to> (see folders.py). The
measurements file is the taped survey. The floor-to-floor height sets the scale; a single floor takes it
from the taped camera height. The file also names the floors. Each floor is trained on its own and the
walkable map is built over all of them.

Stages: frames -> sfm -> align -> scale -> train -> nav -> export, then the walkcheck, the scale checks
against taped lengths (checks.py) and report.json in the run folder. Each stage writes its results under
--work (default work/runs/<id>) and is skipped next time if its output exists, so an interrupted run
carries on where it stopped. Different clips or --fps start again from frames. --redo STAGE reruns that
stage and everything after it.

Gates. Before training: the floors must come out at the taped spacing, no camera path may jump
(foldcheck.py) or move differently from the phone's own tracking where the capture app recorded it
(arcore.py), and enough frames must be placed (95% of all, 90% of each video group). A map that fails
the first two is matched and mapped again, up to --map-tries attempts in all (map_attempts.json records
them). Before publishing: the export goes to
<work>/stage/public/scenes/<id>, and is copied into the viewer only if the walker reaches 95% of the filmed
path and the landing height is within 10% of the tape. --publish-anyway overrides the placement and
publishing gates, builds the last map when every mapping attempt was rejected, and trains a failed floor
once more with lighter settings, so a final build always ends with a scene; report.json lists every
problem either way.

Exit codes: 2 wrong arguments or an incomplete survey, 3 floors mapped at different sizes, 4 a camera
path jumps (3 and 4 only after every mapping attempt), 5 --check found parts to film again, 6 too few
frames placed, 7 the finished scene failed its checks and was not published, otherwise the failing
stage's own code.

--check stops after camera poses at low resolution and reports the parts of the capture (clip and time)
that are blurry, could not be placed or jump, so they can be filmed again before leaving the site.

--plan plan.json places the named destinations after export, in the published scene. Fit problems
are listed in report.json, and the scene stays available for hand tagging.
--detect-places also suggests places from mapped frames; --names names.txt supplies organizer names, one per line.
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
    if not args.measurements:
        ap.error("--measurements (the taped survey) is needed")
    meas = read_json(args.measurements)
    names = {f"floor{floor_number(k)}" for k in meas.get("floor_names") or {}}
    if missing := [f for f in args.floors if f not in names]:
        ap.error(f"floor_names in {args.measurements} has no name for {', '.join(missing)}")
    if len(args.floors) < 2 and not meas.get("camera_height_cm"):
        ap.error(f"one floor has no floor-to-floor height: add the taped camera_height_cm to {args.measurements}")


def check_paths(w, scene, frames_json):
    """Stop before training if a camera path jumps or disagrees with the phone's tracking."""
    run([PY, HERE / "foldcheck.py", "--scene", scene, "--frames-json", frames_json,
         "--out", w / "path_check.json"], w / "pipeline.log")
    run([PY, HERE / "arcore.py", "--scene", scene, "--frames-json", frames_json,
         "--out", w / "arcore_check.json"], w / "pipeline.log")


MAP_REJECTED = {3: "the floors came out at different sizes", 4: "a camera path jumps or disagrees with the phone"}
PLACED_MIN = 0.95        # of all frames; 97.8% on the hostel map (every CPU run alike), 98.9% with GPU matching
PLACED_PART_MIN = 0.90   # of each video group's frames; the hostel's weakest, floor3, placed 95.7%
PATH_REACHED_MIN = 0.95  # of the filmed path within 0.7 m of floor the walker reaches; 100% in every shipped scene
LANDING_ERROR_MAX = 10   # % against the taped riser x steps; the strong independent check of the scale


def expected_minutes(frames_json, map_tries):
    """Rough build time, scaled from the hostel build on one H100 with 12 CPU cores (`STATUS.md`): 5,920
    frames on two floors, matching 39 min, mapping 220 min with both storeys at once (CPU-bound, so it
    follows the largest storey), training about 40 min a floor, one floor after another."""
    from folders import parse
    frames = read_json(frames_json)["frames"]
    storey = {}
    for f in frames:
        k = parse(f["folder"])
        for n in ([k[1]] if k[0] == "floor" else k[1:]):
            storey[n] = storey.get(n, 0) + 1
    floors = {parse(f["folder"])[1] for f in frames if f["folder"].startswith("floor")}
    match = 39 * len(frames) / 5920
    mapping = 220 * max(storey.values()) / 3300
    once = 5 + match + mapping + 40 * len(floors) + 10
    return once, once + (map_tries - 1) * (match + mapping)


def how(attempt):
    return "first mapping" if attempt == 1 else "matching and mapping again"


def placement_problems(w):
    """Frames left out of the map are parts of the building missing from the scene. The count depends on
    the capture, not on chance (it was the same in all four CPU runs), so this does not map again."""
    sfm = read_json(w / "sfm" / "sfm_report.json")
    frames = read_json(w / "frames.json")
    lost = set(sfm["unregistered"])
    problems = []
    if sfm["registered_fraction"] < PLACED_MIN:
        problems.append(f"placed {100 * sfm['registered_fraction']:.1f}% of frames (at least {100 * PLACED_MIN:.0f}% needed)")
    if sfm["models"] > 1:
        problems.append(f"the map broke into {sfm['models']} pieces")
    groups = {}
    for f in frames["frames"]:
        g = groups.setdefault(f.get("folder") or "?", [0, 0])
        g[0] += f["name"] not in lost
        g[1] += 1
    for folder, (placed, n) in sorted(groups.items()):
        if placed < PLACED_PART_MIN * n:
            problems.append(f"{folder}: placed {placed} of {n} frames (at least {100 * PLACED_PART_MIN:.0f}% needed)")
    return problems


def acceptance_problems(walk, checks):
    """The exported scene must let a visitor walk where the capture walked, at the taped scale."""
    problems = []
    path = walk.get("filmed_path")
    if not path:
        problems.append("the walkcheck found no filmed path (tour.json) to check")
    elif path["fraction"] < PATH_REACHED_MIN:
        problems.append(f"the walker reaches {100 * path['fraction']:.1f}% of the filmed path (at least "
                        f"{100 * PATH_REACHED_MIN:.0f}% needed); unreached points: {path['missed'][:5]}")
    for s in walk.get("stairs_takes") or []:
        if not s["connected"]:
            problems.append(f"take {s['take']} ({s['from']} to {s['to']}): a walker cannot follow these stairs from "
                            f"{s['start']} to {s['end']}, so routes go by other stairs")
    for c in checks:
        if c["what"].startswith("landing above") and c.get("gate", True) and abs(c["error_pct"]) > LANDING_ERROR_MAX:
            problems.append(f"{c['what']}: {c['error_pct']:+.1f}% against the tape (at most {LANDING_ERROR_MAX}%)")
    return problems


def publish(staged, out, scene_id, name):
    """Copy the checked scene into the viewer. Files the export does not make (pois.json) stay."""
    out.mkdir(parents=True, exist_ok=True)
    for f in staged.iterdir():
        if f.is_file() and f.name != "suggestions.json":
            shutil.copyfile(f, out / f.name)
    made = {f.name for f in staged.glob("*.spz")}
    for stale in out.glob("*.spz"):
        if stale.name not in made:
            stale.unlink()
    index_path = out.parent / "index.json"
    index = read_json(index_path) if index_path.exists() else []
    write_json(index_path, [{"id": scene_id, "name": name}] + [s for s in index if s["id"] != scene_id])
    log(f"Published to {out}")


def place_from_plan(scene, plan, measurements, mark_anchors=None):
    try:
        from places import place_scene

        # Resumed exports may predate the manifest's floor codes.
        names = read_json(measurements).get("floor_names", {})
        return place_scene(scene, plan, floor_names=names, mark_anchors=mark_anchors)
    except (Exception, SystemExit) as exc:
        log(f"! places: {exc}")
        return {"floors": [], "problems": [str(exc)]}


def capture_places(args, work, poses, staged, published):
    report = {"marks": [], "problems": []}
    problems = report["problems"]
    marks = []
    try:
        from marks import Settings, collect_marks

        settings = Settings()
        marks = collect_marks(staged, poses, work / "frames.json", args.names, settings, problems)
    except (Exception, SystemExit) as exc:
        problems.append(f"Could not read capture marks: {exc}")

    fit = {"floors": [], "problems": []}
    if args.plan:
        anchors = [m for m in marks if "name" in m] if marks else None
        fit = place_from_plan(published, args.plan, args.measurements, anchors)
    if marks:
        try:
            from marks import name_from_plan, write_places
            from places import save_json

            if fit["floors"] and (published / "pois.json").exists():
                name_from_plan(marks, read_json(published / "pois.json"), fit, settings)
            suggestion_path = staged / "suggestions.json"
            detections = read_json(suggestion_path) if suggestion_path.exists() else []
            suggestions = []
            write_places(published, suggestions, marks, fit)
            if suggestions:
                save_json(suggestion_path, suggestions + detections)
        except (Exception, SystemExit) as exc:
            problems.append(f"Could not publish capture marks: {exc}")
    report["marks"] = [{k: v for k, v in mark.items() if k != "thumbnail"} for mark in marks]
    for p in problems:
        log(f"! {p}")
    return report, [f"Plan places: {p}" for p in fit["problems"]]


def suggest_places(args, work, poses, scene):
    result_path = work / "detection_report.json"
    try:
        (scene / "suggestions.json").unlink(missing_ok=True)
        if not args.detect_places:
            return {"problems": []}
        result_path.unlink(missing_ok=True)
        cmd = [PY, HERE / "detect_places.py", "--scene", scene, "--poses", poses,
               "--frames-json", work / "frames.json", "--report", result_path]
        if args.names:
            cmd += ["--names", args.names]
        run(cmd, work / "pipeline.log")
        return read_json(result_path)
    except (Exception, SystemExit) as exc:
        problem = f"Place detection could not finish ({exc}). See pipeline.log."
        log(f"! {problem}")
        return {"problems": [problem]}


def publish_suggestions(staged, published):
    try:
        source = staged / "suggestions.json"
        target = published / source.name
        if source.exists():
            shutil.copyfile(source, target)
        else:
            target.unlink(missing_ok=True)
    except OSError as exc:
        problem = f"Could not publish place suggestions: {exc}"
        log(f"! {problem}")
        return [problem]
    return []


def map_until_clean(args, w, sfm_cmd, align_cmd, scale_cmd, frames_json):
    """Scale the map and check it; if a guard rejects it, match and map again from the frames.

    Mapping is not repeatable, but a fold mostly lives in the matches. On the hostel capture, fresh
    matching gave a clean map in 3 of 6 runs; remapping a folded run's saved matches gave one in 1 of 4
    (three remaps of fresh1's matches repeated its folds exactly, 8 Dec). Matching is about 35 min of a
    5 h attempt on a GPU, so reusing it saves little. Every attempt is recorded in map_attempts.json,
    and the rejected ones' reports are kept in map_attempts/<n>/."""
    scene = w / "sfm" / "scene"
    rematch = [c for c in sfm_cmd if c != "--reuse-matches"]
    tries = []
    for attempt in range(1, args.map_tries + 1):
        if attempt > 1:
            args.ran = True   # every later stage runs again on the new map
            stage("sfm", args, w / "sfm" / "sfm_report.json", rematch)
            stage("align", args, scene / "alignment.json", align_cmd)
        try:
            stage("scale", args, scene / "scale.json", scale_cmd)
            check_paths(w, scene, frames_json)
        except SystemExit as e:
            if e.code not in MAP_REJECTED:
                raise
            keep = w / "map_attempts" / str(attempt)
            keep.mkdir(parents=True, exist_ok=True)
            for f in [w / "sfm" / "sfm_report.json"] + ([w / "path_check.json", w / "arcore_check.json"] if e.code == 4 else []):
                if f.exists():
                    shutil.copy(f, keep / f.name)
            tries.append({"attempt": attempt, "how": how(attempt), "rejected": MAP_REJECTED[e.code], "exit": e.code})
            write_json(w / "map_attempts.json", tries)
            if attempt == args.map_tries:
                # The final build cannot film again, so it always goes on with the last map. Floors at
                # different sizes (3) are scaled anyway from the taped floor heights; report.json says so.
                if args.publish_anyway:
                    log(f"All {args.map_tries} mapping attempts were rejected; --publish-anyway: building the last one.")
                    if e.code == 3:
                        stage("scale", args, scene / "scale.json", [*scale_cmd, "--keep-anyway"])
                        try:
                            check_paths(w, scene, frames_json)
                        except SystemExit as e2:
                            if e2.code != 4:
                                raise
                    return tries
                log(f"All {args.map_tries} mapping attempts were rejected. Film the parts named above again, "
                    f"or raise --map-tries.")
                raise
            log(f"Mapping attempt {attempt} rejected: {MAP_REJECTED[e.code]}. {how(attempt + 1).capitalize()}.")
            continue
        tries.append({"attempt": attempt, "how": how(attempt), "rejected": None})
        write_json(w / "map_attempts.json", tries)
        return tries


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
        try:
            run(cmd, w / "pipeline.log")
        except SystemExit:
            if not args.publish_anyway:
                raise
            # The final build must end with a scene. Out of GPU memory or RAM on an unknown machine, or a
            # collapsed run: once more with half the Gaussians and half-size images.
            log(f"Training {scene.parent.name} failed; trying once more with half the Gaussians and half-size images.")
            remove(out)
            run([PY, HERE / "train.py", "--scene", scene, "--out", out, *lighter(train_args)], w / "pipeline.log")
            LIGHTER.append(scene.parent.name)
        MINUTES[f"train {scene.parent.name}"] = (time.time() - s) / 60
    run([PY, HERE / "storeys.py", "merge", "--run", w], w / "pipeline.log")
    try:
        run([PY, HERE / "storeys.py", "eval", "--run", w], w / "pipeline.log")
    except SystemExit:
        # Only a score of the merged model; the scene is already complete, so the build goes on.
        log("Could not score the merged model on the held-out views; continuing without that score.")
        NOTES.append("the merged model was not scored on the held-out views (storeys.py eval failed; see pipeline.log)")
    MINUTES["train"] = (time.time() - t) / 60
    log(f"train took {MINUTES['train']:.1f} min")


LIGHTER = []   # storeys trained again with lighter settings, for report.json
NOTES = []     # problems for report.json that do not stop publishing


def lighter(train_args):
    a = list(train_args)
    i, j = a.index("--cap-max") + 1, a.index("--data-factor") + 1
    a[i], a[j] = a[i] // 2, a[j] * 2
    return a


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
                  + (". Refilm the stair takes between these floors with better lighting." if bad else ""))
            problems += bad
    return problems


def check_report(work, floor_to_floor=None):
    frames = read_json(work / "frames.json")
    sfm = read_json(work / "sfm" / "sfm_report.json")
    by_name = {f["name"]: f for f in frames["frames"]}
    others = sfm["other_pieces"]
    elsewhere = {n for piece in others for n in piece}
    def where(clip, a, b):
        return f"clip {clip} {fmt(a)}-{fmt(b)}"
    print("\n================ ON-SITE CHECK ================")
    print(f"Placed {sfm['registered']} of {sfm['images']} frames ({100 * sfm['registered_fraction']:.0f}%) in the main model.")
    problems = 0
    folders = {}
    for f in frames["frames"]:
        if f.get("folder"):
            folders.setdefault(f["folder"], []).append(f["name"])
    lost = set(sfm["unregistered"])
    for folder, names in folders.items():   # each part of the walk must be placed on its own merits
        placed = sum(n not in lost for n in names)
        flag = "!" if placed < 0.95 * len(names) else " "
        print(f"{flag} {folder}: placed {placed} of {len(names)} frames")
        problems += flag == "!"
    if sfm["models"] > 1:
        print(f"! The capture broke into {sfm['models']} pieces that do not connect.")
        problems += 1
    for i, piece in enumerate(others, 2):
        parts = ", ".join(where(c, a, b) for c, a, b in spans(piece, by_name))
        print(f"! Piece {i} ({len(piece)} frames: {parts}) is not joined to the main model. "
              f"Capture a slow, overlapping join from it into an area of the main model.")
    for clip, a, b in spans([n for n in sfm["unregistered"] if n not in elsewhere], by_name):
        if b - a >= 1.0:
            print(f"! {where(clip, a, b)}: could not be placed. Film that area again, slower.")
            problems += 1
    for clip, a, b in frames["blurry_spans"]:
        print(f"! {where(clip, a, b)}: blurry. Retake steadier.")
        problems += 1
    if folders and (work / "sfm" / "scene" / "alignment.json").exists():
        problems += shape_report(work, folders, floor_to_floor)
    if (work / "sfm" / "scene" / "alignment.json").exists():
        from foldcheck import check
        for p in check(work / "sfm" / "scene", work / "frames.json")[1]:
            print(f"! clip {p['clip']} {fmt(p['from_s'])}-{fmt(p['to_s'])}: the camera path jumps {p['metres']} m, so part of "
                  f"the walk is placed wrongly. Film that area again, with a slow turn and more overlap.")
            problems += 1
    good = sfm["registered_fraction"] >= PLACED_MIN and sfm["models"] == 1 and not problems
    print("RESULT:", "GOOD - safe to leave." if good else "RE-FILM the parts listed above.")
    print("===============================================\n")
    return good


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("videos", nargs="+", type=Path, help="capture videos in filming order, or a folder of them")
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
    ap.add_argument("--train-max", type=int, default=0,
                    help="most frames kept for training across all floors (default 0: no cap, every frame at the "
                         "training rate). Training holds the floor's frames in RAM (about 8 MB each at 1080p) and "
                         "stops at the start if they do not fit; then thin them with this or use --data-factor")
    ap.add_argument("--data-factor", type=int, default=1, help="training image downscale")
    ap.add_argument("--patch-size", type=int, help="training crop size; 0 forces full images (default: crops only on <=8 GB GPUs)")
    ap.add_argument("--reuse-matches", action="store_true", help="when camera poses run again (--redo sfm), keep the saved "
                    "features and matches and only map again. Mapping is not repeatable, so this can turn out differently")
    ap.add_argument("--grid", action=argparse.BooleanOptionalAction, default=True,
                    help="correct brightness and colour differences between frames during training (default on). "
                         "Without it, a stretch filmed twice at different exposures comes out smeared")
    ap.add_argument("--map-tries", type=int, default=3, help="mapping attempts: when the floors come out at "
                    "different sizes or a camera path jumps, match and map again, up to this many times in all "
                    "(default 3)")
    ap.add_argument("--publish-anyway", action="store_true", help="train and publish even when too few frames "
                    "were placed or the finished scene fails its checks (report.json still lists the problems)")
    ap.add_argument("--map-every", type=int, help="map every Nth frame, then place the rest (default 1, and 4 for --check)")
    ap.add_argument("--floor-to-floor", type=float, help="measured height between floors (m); --check compares the model with it")
    ap.add_argument("--measurements", type=Path, help="taped survey (measurements.json): floor-to-floor heights, floor "
                                                      "names and, for a single floor, the camera height")
    ap.add_argument("--plan", type=Path, help="optional floor plan used to place named destinations after export")
    ap.add_argument("--names", type=Path, help="organizer place names for capture marks and video detection, one per line")
    ap.add_argument("--detect-places", action="store_true", help="suggest places from mapped frames (objects and "
                    "sign text) for review in the place editor; worth it where the venue has readable signs")
    ap.add_argument("--people", action="store_true", help="mask people out of feature matching and training "
                    "(people.py; needs torch and torchvision). After changing it, rerun with --redo sfm")
    args = ap.parse_args()
    from folders import video_folder
    named = {Path(p): video_folder(Path(p).stem) for p, _ in video_inputs(args.videos)}
    if unnamed := [p.name for p, f in named.items() if not f]:
        ap.error("name every video R<nn>_<floor>_<Room> or R<nn>_Stairs[letter]_<from>-<to>, with <from> and <to> "
                 f"adjacent floors: {', '.join(unnamed)}")
    args.floors = sorted({f for f in named.values() if f.startswith("floor")})
    if not args.check:
        check_survey(ap, args)
    args.ran = False
    args.work = args.work or WORK / "runs" / (args.id + ("_check" if args.check else ""))
    args.work.mkdir(parents=True, exist_ok=True)
    w = args.work
    t0 = time.time()

    images = w / "frames"
    # The check samples as densely as the full run, at half the resolution, so it finds the same breaks.
    width = 960 if args.check else 1920
    old = w / "frames.json"
    o = read_json(old) if old.exists() and not args.redo else None
    if o and [o["videos"], o["fps"], o["width"], o["dense"]] != [video_inputs(args.videos), args.fps, width, args.dense or []]:
        log("The capture or settings differ from the last run here, so starting again from frames.")
        args.redo = "frames"
    dense = [x for d in args.dense or [] for x in ("--dense", d)]
    stage("frames", args, old, ["frames", *args.videos, "--out", images, "--fps", args.fps, "--width", width, *dense])
    args.map_every = args.map_every or (4 if args.check else 1)
    if not args.check:
        once, worst = expected_minutes(old, args.map_tries)
        log(f"Expected time: about {once / 60:.1f} h on an H100-class GPU with 12 or more CPU cores, up to "
            f"{worst / 60:.1f} h if every mapping attempt is needed (scaled from the hostel build).")
    sfm_cmd = ["sfm", "--images", images, "--work", w / "sfm", "--map-every", args.map_every, "--frames-json", old]
    sfm_cmd += (["--max-features", 4096] if args.check else
                ["--train-every", max(1, round(args.fps / TRAIN_FPS)), "--train-max", args.train_max])
    sfm_cmd += ["--reuse-matches"] if args.reuse_matches else []
    if args.people:
        masks = w / "masks"
        if not (masks / "people.json").exists() or forced(args, "sfm"):
            log("=== people (person masks) ===")
            run([PY, HERE / "people.py", "detect", "--images", images, "--out", masks], w / "pipeline.log")
        sfm_cmd += ["--masks", masks]
    stage("sfm", args, w / "sfm" / "sfm_report.json", sfm_cmd)
    scene = w / "sfm" / "scene"
    # Until the survey sets the scale, poses need only be roughly metric.
    align_cmd = ["align", "--scene", scene, "--camera-height", PROVISIONAL_HEIGHT, "--frames-json", old,
                 "--levels-from-cameras"]
    stage("align", args, scene / "alignment.json", align_cmd)
    if args.check:
        if not check_report(w, args.floor_to_floor):
            raise SystemExit(5)
        return
    train_args = ["--steps", args.steps, "--cap-max", args.cap_max, "--data-factor", args.data_factor, "--lpips", "off"]
    if args.patch_size is not None:
        train_args += ["--patch-size", args.patch_size]
    if args.grid:
        train_args.append("--grid")
    train = w / "train"
    scale_cmd = ["scale", "--scene", scene, "--frames-json", old, "--measurements", args.measurements.resolve()]
    attempts = map_until_clean(args, w, sfm_cmd, align_cmd, scale_cmd, old)
    if problems := placement_problems(w):
        for p in problems:
            log(f"! {p}")
        if not args.publish_anyway:
            log("Stopping before training. Run with --check to see which parts to film again, or add "
                "--publish-anyway to build what was placed.")
            raise SystemExit(6)
    train_floors(args, w, train_args)
    splats = ["--storey-splats", *[d / "point_cloud.ply" for d in storey_dirs(w, "train")]]
    stage("nav", args, w / "nav" / "nav.json",
          ["nav", "--splats", train / "point_cloud.ply", "--scene", scene, "--out", w / "nav"])
    # Export into the run folder; the viewer gets the scene only after it passes the checks below.
    staged = w / "stage" / "public" / "scenes" / args.id
    stage("export", args, staged / "manifest.json",
          ["export", *splats, "--scene", scene, "--nav", w / "nav", "--id", args.id, "--name", args.name or args.id,
           "--viewer", w / "stage"])

    walk = walkcheck(staged, w / "walkcheck.json")
    # Scale error against the taped lengths that did not set the scale.
    run([PY, HERE / "checks.py", "--run", w, "--measurements", args.measurements.resolve()], w / "pipeline.log")
    sfm = read_json(w / "sfm" / "sfm_report.json")
    checks = read_json(w / "checks.json")["checks"]
    rejected = placement_problems(w) + acceptance_problems(walk, checks)
    if spread := read_json(scene / "scale.json").get("floors_disagree_pct"):
        rejected.append(f"the floors came out at different sizes (camera heights differ by {spread}%); "
                        "built from the last mapping attempt")
    rejected += [f"{s}: training failed and ran again with half the Gaussians and half-size images" for s in LIGHTER]
    detection = suggest_places(args, w, scene, staged)
    report = {
        "command": " ".join(sys.argv),
        "inputs": [{"file": Path(p).name, "bytes": n} for p, n in video_inputs(args.videos)],
        "hardware": hardware(),
        "minutes": {k: round(v, 1) for k, v in MINUTES.items()},
        "frames_placed": {"placed": sfm["registered"], "of": sfm["images"]},
        "map_attempts": attempts,
        "scale": read_json(scene / "scale.json"),
        "scale_error": checks,
        "held_out": {d.parent.name: read_json(d / "metrics.json")["neutral"] for d in storey_dirs(w, "train")},
        "walkcheck": {f["name"]: {k: f[k] for k in ("walkable_m2", "body_fits_m2", "walker_reach_m2")}
                      for f in walk["floors"]},
        "walkcheck_stuck_on_floors_m2": walk.get("stuck_on_floors_m2"),
        "filmed_path_reached": walk.get("filmed_path"),
        "place_detection": detection,
        "problems": [*rejected, *NOTES, *detection["problems"]],
        "published": not rejected or args.publish_anyway,
    }
    write_json(w / "report.json", report)
    for f, r in report["walkcheck"].items():
        log(f"walkcheck {f}: walker reaches {r['walker_reach_m2']} m2 of {r['walkable_m2']} m2 walkable")
    for p in rejected:
        log(f"! {p}")
    log(f"Report: {w / 'report.json'}")
    if rejected and not args.publish_anyway:
        log(f"Not published: the scene failed the checks above. It is in {staged}; --publish-anyway publishes it.")
        raise SystemExit(7)
    published = REPO / "viewer" / "public" / "scenes" / args.id
    publish(staged, published, args.id, args.name or args.id)
    marks, plan_problems = capture_places(args, w, scene, staged, published)
    report["place_marks"] = marks
    report["problems"].extend([*marks["problems"], *plan_problems, *publish_suggestions(staged, published)])
    try:
        write_json(w / "report.json", report)
    except OSError as exc:
        log(f"! Could not update report.json: {exc}")
    log(f"Done in {(time.time() - t0) / 60:.0f} min. Open the viewer with ?scene={args.id}")

if __name__ == "__main__":
    main()
