"""Check capture-app takes before leaving the venue: is each video whole, did the phone keep tracking, does
the pose log cover the video, and does the walk have the right shape? Draws each take's path from above.

    python pipeline/takecheck.py captures/            # every <take>.mp4 with its <take>_poses.csv
    python pipeline/takecheck.py captures/ --tape R01_FF_Corridor=12.4   # walked metres to compare, per take

Writes takecheck.json and <take>_path.png beside the takes. Exit 1 if any take should be filmed again.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

import folders
from arcore import poses_csv
from common import VIDEO_EXT, ffprobe, natural_key

MIN_TRACKED = 0.90   # of the take's pose rows
MAX_SPAN_GAP = 1.0   # s between the pose log's span and the video's duration
MAX_SPEED = 3.0      # m/s between tracked rows: faster is a tracking jump, not walking
TAPE_TOLERANCE = 0.03
MIN_STAIRS_RISE = 1.5       # m: one flight between floors is about 3 m
MAX_STAIRS_OVERSHOOT = 1.0  # m past the end height: more is going up and coming back


def probe(video):
    out = subprocess.run([ffprobe(), "-v", "error", "-show_streams", "-show_format", "-of", "json", str(video)],
                         capture_output=True, text=True)
    if out.returncode:
        return None
    info = json.loads(out.stdout)
    v = [s for s in info.get("streams", []) if s.get("codec_type") == "video"]
    if not v:
        return None
    best = max(v, key=lambda s: int(s.get("width", 0)) * int(s.get("height", 0)))
    num, den = (best.get("avg_frame_rate") or "0/1").split("/")
    return {"width": int(best["width"]), "height": int(best["height"]), "fps": round(float(num) / float(den or 1), 2),
            "frames": int(best.get("nb_frames") or 0), "duration_s": round(float(info["format"].get("duration") or 0), 2),
            "video_streams": len(v), "streams": len(info.get("streams", []))}


def read_all(path):
    import csv
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    t = np.array([int(r["timestamp_ns"]) for r in rows], float) / 1e9
    ok = np.array([r["tracking_state"] == "TRACKING" for r in rows])
    c = np.array([[float(r[k]) for k in ("tx", "ty", "tz")] for r in rows]).reshape(-1, 3)
    reasons = {}
    for r in rows:
        if r["tracking_state"] != "TRACKING":
            reasons[r["failure_reason"]] = reasons.get(r["failure_reason"], 0) + 1
    return t - (t[0] if len(t) else 0), ok, c, reasons


def draw(path_png, c, ok):
    from PIL import Image, ImageDraw
    size, pad = 800, 30
    xz = c[:, [0, 2]]
    lo, hi = xz.min(0), xz.max(0)
    span = max(float((hi - lo).max()), 1.0)
    px = lambda p: (pad + (p[0] - lo[0]) / span * (size - 2 * pad), pad + (p[1] - lo[1]) / span * (size - 2 * pad))
    im = Image.new("RGB", (size, size), "white")
    d = ImageDraw.Draw(im)
    for i in range(len(xz) - 1):
        d.line([px(xz[i]), px(xz[i + 1])], fill=(0, 140, 70) if ok[i] and ok[i + 1] else (220, 40, 40), width=3)
    d.ellipse([px(xz[0])[0] - 6, px(xz[0])[1] - 6, px(xz[0])[0] + 6, px(xz[0])[1] + 6], outline="blue", width=3)
    d.text((10, size - 20), f"{span:.1f} m across; green tracked, red lost, blue circle = start", fill="black")
    im.save(path_png)


def name_problem(stem):
    """The pipeline places a take by its name alone; a name it cannot place would be left out of the build."""
    if folders.video_folder(stem) is None:
        return (f"the pipeline cannot place '{stem}': name floors R<nn>_<floor>_<Room> (R01_FF_Corridor) and "
                "stairs R<nn>_Stairs[letter]_<from>-<to> between adjacent floors (R03_Stairs_FF-SF or "
                "R05_StairsB_FF-SF), floor codes GF FF SF TF <n>F B<n>")
    return None


def duplicate_stairs(stems):
    """{stem: problem} for each later take of a staircase direction already filmed; the build keeps one."""
    first, out = {}, {}
    for s in stems:
        f = folders.video_folder(s)
        if f and f.startswith("stairs"):
            if f in first:
                out[s] = f"same staircase and direction as {first[f]}: keep one of the two takes"
            first.setdefault(f, s)
    return out


def stairs_problems(stem, heights):
    """A stairs take must climb (or descend) once, from the first floor in its name to the second: the pipeline
    gives its first half to the first floor and its second half to the second, so a take that goes up and comes
    back down would tie the lower floor's frames to the upper floor."""
    folder = folders.video_folder(stem)
    if not folder or len(heights) < 2:
        return []
    kind = folders.parse(folder)
    if kind[0] != "stairs":
        return []
    _, a, b = kind
    rise = float(heights[-1] - heights[0])
    up = b > a
    if abs(rise) < MIN_STAIRS_RISE:
        return [f"starts and ends {abs(rise):.1f} m apart in height: film each direction of the stairs as its own take"]
    if (rise > 0) != up:
        return [f"goes {'down' if rise < 0 else 'up'} {abs(rise):.1f} m but the name says {'up' if up else 'down'}: swap the floor codes"]
    overshoot = float((heights.max() - heights[-1]) if up else (heights[-1] - heights.min()))
    if overshoot > MAX_STAIRS_OVERSHOOT:
        return [f"turns back {overshoot:.1f} m before the end: film each direction of the stairs as its own take"]
    return []


def check(video, tape=None):
    take = {"take": video.stem}
    problems = [p for p in [name_problem(video.stem)] if p]
    info = probe(video)
    take["video"] = info
    if not info or info["duration_s"] <= 0:
        problems.append("the video is missing, empty or unreadable")
    pcsv = poses_csv(video)
    if not pcsv.exists():
        problems.append(f"no {pcsv.name}")
        return take | {"problems": problems}
    t, ok, c, reasons = read_all(pcsv)
    if len(t) < 2:
        return take | {"problems": problems + ["the pose log is empty"]}
    tracked = float(ok.mean())
    tc = c[ok]
    steps = np.linalg.norm(np.diff(tc, axis=0), axis=1)
    dts = np.diff(t[ok])
    jumps = int(((steps / np.maximum(dts, 1e-3)) > MAX_SPEED).sum())
    walked = float(steps.sum())
    take.update(pose_rows=len(t), pose_rate_hz=round((len(t) - 1) / t[-1], 1) if t[-1] else 0,
                pose_span_s=round(float(t[-1]), 2), tracked=round(tracked, 3), lost_reasons=reasons,
                walked_m=round(walked, 2), start_to_end_m=round(float(np.linalg.norm(tc[-1] - tc[0])), 2) if len(tc) else None,
                height_range_m=round(float(np.ptp(tc[:, 1])), 2) if len(tc) else None, tracking_jumps=jumps)
    if tracked < MIN_TRACKED:
        problems.append(f"the phone tracked only {100 * tracked:.0f}% of the take ({reasons})")
    if jumps:
        problems.append(f"{jumps} tracking jumps faster than {MAX_SPEED} m/s")
    if info and abs(info["duration_s"] - t[-1]) > MAX_SPAN_GAP:
        problems.append(f"the pose log spans {t[-1]:.1f} s but the video is {info['duration_s']:.1f} s")
    problems += stairs_problems(video.stem, tc[:, 1])
    if tape and abs(walked / tape - 1) > TAPE_TOLERANCE:
        problems.append(f"the phone walked {walked:.2f} m against {tape:.2f} m on the tape ({100 * (walked / tape - 1):+.1f}%)")
    if len(tc) > 1:
        draw(video.with_name(video.stem + "_path.png"), c, ok)
    return take | {"problems": problems}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder", type=Path)
    ap.add_argument("--tape", action="append", default=[], metavar="TAKE=METRES",
                    help="metres walked along a taped line in that take")
    args = ap.parse_args()
    tape = {k: float(v) for k, v in (a.split("=", 1) for a in args.tape)}
    videos = sorted((p for p in args.folder.iterdir() if p.suffix.lower() in VIDEO_EXT), key=natural_key)
    if not videos:
        sys.exit(f"No videos in {args.folder}")
    takes = [check(v, tape.get(v.stem)) for v in videos]
    dup = duplicate_stairs([v.stem for v in videos])
    for k in takes:
        if k["take"] in dup:
            k["problems"].append(dup[k["take"]])
    (args.folder / "takecheck.json").write_text(json.dumps(takes, indent=1), encoding="utf-8")
    bad = 0
    for k in takes:
        v = k.get("video") or {}
        line = (f"{k['take']}: {v.get('width')}x{v.get('height')} {v.get('fps')} fps {v.get('duration_s')} s; "
                f"poses {k.get('pose_rate_hz')} Hz, tracked {100 * k.get('tracked', 0):.0f}%, walked {k.get('walked_m')} m, "
                f"start-to-end {k.get('start_to_end_m')} m")
        print(line)
        for p in k["problems"]:
            print("   FILM AGAIN:", p)
        bad += bool(k["problems"])
    print(f"{len(takes) - bad} of {len(takes)} takes fine")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
