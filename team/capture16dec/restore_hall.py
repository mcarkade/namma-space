"""Restore the verified hall cameras from the private draft and decode their exact source frames."""
import argparse
import hashlib
import json
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

import cv2
import numpy as np

sys.path.insert(0, str(Path.cwd() / "pipeline"))
from common import colmap, ffmpeg, video_inputs, write_json

MAP = "daaf79e1e5fcec5555c5052e6b38432c5b24b85226657b03192200945ab72eb4"
FOOTAGE = {
    "R01_TF_Auditorium.mp4": "03490a7aed983814e42d352d58307751d3c315d9afa1d47c7a749aa7590be89b",
    "R02_TF_Walls.mp4": "a5216ef253b7f08582c3ebf42b5965293fe422eabbdcf5690284433f5b86d339",
}


def verify(path, expected):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(2**20), b""):
            digest.update(chunk)
    if digest.hexdigest() != expected:
        raise SystemExit(f"Wrong file at {path}. Use the original and verify the transfer.")


def decode(path, rows, target):
    # Both takes used 10 fps through corners, with four candidates per window.
    ticks = {round(f["time"] * 40): f["name"] for f in rows}
    if len(ticks) != len(rows) or not ticks:
        raise SystemExit(f"Invalid capture clock for {path.name}")
    print(f"{path.name}: decoding {len(rows)} mapped frames", flush=True)
    filters = "setpts=PTS-STARTPTS,fps=40,scale=1920:1080:flags=lanczos,format=rgb24"
    cmd = [ffmpeg(), "-nostdin", "-v", "error", "-i", str(path), "-map", "0:v:0",
           "-vf", filters, "-f", "rawvideo", "-"]
    with subprocess.Popen(cmd, stdout=subprocess.PIPE) as proc:
        i = 0
        try:
            while data := proc.stdout.read(1920 * 1080 * 3):
                if i in ticks:
                    rgb = np.frombuffer(data, np.uint8).reshape(1080, 1920, 3)
                    out = target / ticks.pop(i)
                    if not cv2.imwrite(str(out), cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR),
                                       [cv2.IMWRITE_JPEG_QUALITY, 95]):
                        raise OSError(f"Could not save {out}")
                i += 1
        except BaseException:
            proc.kill()
            raise
        if proc.wait() or ticks:
            raise SystemExit(f"Incomplete decode of {path.name}, {len(ticks)} frames missing")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stride", type=int, choices=(1, 2, 3), default=1)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    args = parser.parse_args()
    root = args.root.resolve()
    work = root / "output/work/newsac-hall"
    archive = root / "newsac-hall-map-01.zip"
    if work.exists():
        raise SystemExit(f"Use an empty kit. Keep the existing work at {work}.")
    verify(archive, MAP)
    videos = root / "input/videos"
    inputs = video_inputs([videos])
    if [Path(v[0]).name for v in inputs] != list(FOOTAGE):
        raise SystemExit("Use only R01_TF_Auditorium.mp4 and R02_TF_Walls.mp4 in input/videos.")
    for name, digest in FOOTAGE.items():
        verify(videos / name, digest)
    raw = work / "sfm/sparse/0"
    raw.mkdir(parents=True)
    with zipfile.ZipFile(archive) as z:
        for stem in ("cameras", "images", "frames", "points3D", "rigs"):
            with z.open(f"scene/sparse/0/{stem}.bin") as src, (raw / f"{stem}.bin").open("xb") as dst:
                shutil.copyfileobj(src, dst, 2**20)
        meta = json.loads(z.read("reports/frames.json"))
        report = json.loads(z.read("reports/sfm_report.json"))
    meta["videos"] = inputs
    write_json(work / "frames.json", meta)
    frames = work / "frames"
    frames.mkdir()
    cv2.setNumThreads(3)
    for clip, name in enumerate(FOOTAGE, 1):
        decode(videos / name, [f for f in meta["frames"] if f["clip"] == clip], frames)
    names = sorted(f["name"] for f in meta["frames"])[::args.stride]
    listing = work / "sfm/train_list.txt"
    listing.write_text("\n".join(names) + "\n", encoding="utf8")
    scene = work / "sfm/scene"
    subprocess.run([colmap(), "image_undistorter", "--image_path", frames, "--input_path", raw,
                    "--output_path", scene, "--output_type", "COLMAP", "--image_list_path", listing,
                    "--num_threads", "6"], check=True)
    if not all((scene / "images" / name).stat().st_size > 0 for name in names):
        raise SystemExit("Missing training views.")
    report["training_images"] = len(names)
    write_json(work / "sfm/sfm_report.json", report)
    print(f"Restored all {report['registered']} camera poses and {len(names)} training inputs.")


if __name__ == "__main__":
    main()
