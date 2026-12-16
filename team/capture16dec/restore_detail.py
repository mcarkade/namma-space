"""Rebuild a separate undistorted training scene from the numeric hall pack and local originals."""

import argparse
from collections import Counter, defaultdict
import hashlib
import io
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import zipfile

import cv2 as cv
import numpy as np
import pycolmap as pc

V08 = "de9d18309fb912c5c80eb69c8bf147777aee297a45c8a43565394b4cad6aa076"
SHARED = "56e9370b752b6ab79b8fb431ac0335fc3961f1a5c95b47ce9981a1f50c777579"
CLOCK = {"v08": 90000, "shared": 600}


def verify(path, expected):
    with path.open("rb") as stream:
        sha = hashlib.sha256()
        for block in iter(lambda: stream.read(2**20), b""):
            sha.update(block)
    if sha.hexdigest() != expected:
        raise ValueError(f"Unexpected SHA-256 at {path}: {sha.hexdigest()}")


def maps(raw, frame):
    fx, fy, cx, cy, *dist = raw
    src = np.array([[fx, 0, cx - .5], [0, fy, cy - .5], [0, 0, 1.]])
    fx, fy, cx, cy = [frame[k] for k in ("fx", "fy", "cx", "cy")]
    dst = np.array([[fx, 0, cx - .5], [0, fy, cy - .5], [0, 0, 1.]])
    return cv.initUndistortRectifyMap(src, np.asarray(dist), None, dst,
                                      (frame["width"], frame["height"]), cv.CV_16SC2)


def decode(path, rows, target, raw):
    rows = sorted(rows, key=lambda f: f["pts"])
    times = [f["pts"] for f in rows]
    if len(set(times)) != len(times) or any(type(n) != int or n < 0 for n in times):
        raise ValueError("Duplicate or invalid presentation timestamp")
    xs, ys = maps(raw, rows[0])
    start = max(0, times[0] / CLOCK[rows[0]["source"]] - 1)
    def select_pts(seq):
        # Keep FFmpeg's expression tree shallow even for several hundred selected frames.
        if len(seq) <= 12:
            return "(" + "+".join(f"eq(pts,{n})" for n in seq) + ")"
        mid = len(seq) // 2
        return f"({select_pts(seq[:mid])}+{select_pts(seq[mid:])})"

    select = select_pts(times)
    # Seek close to this pass but preserve the original integer source timestamps.
    vf = f"select='{select}',scale=1920:1080:flags=lanczos,format=bgr24"
    cmd = ["ffmpeg", "-nostdin", "-v", "error", "-threads", "4", "-ss", f"{start:.6f}",
           "-copyts", "-i", str(path), "-an", "-map", "0:v:0", "-filter_threads", "2",
           "-vf", vf, "-frames:v", str(len(rows)), "-fps_mode", "passthrough", "-f", "rawvideo", "pipe:1"]
    with subprocess.Popen(cmd, stdout=subprocess.PIPE) as ff:
        try:
            for shot in rows:
                buf = ff.stdout.read(1920 * 1080 * 3)
                if len(buf) != 1920 * 1080 * 3:
                    raise ValueError(f"Source did not yield all selected frames. First missing {shot['name']}")
                im = np.frombuffer(buf, np.uint8).reshape(1080, 1920, 3)
                photo = cv.remap(im, xs, ys, cv.INTER_CUBIC)
                if not cv.imwrite(str(target / shot["name"]), photo, [cv.IMWRITE_JPEG_QUALITY, 96]):
                    raise OSError(shot["name"])
        except BaseException:
            ff.kill()
            raise
        if ff.wait():
            raise RuntimeError(f"FFmpeg failed on {path}")
    print(f"{path.name}: rectified {len(rows)} selected views", flush=True)


def write_scene(path, shots, xyz, rgb):
    rec = pc.Reconstruction()
    cameras = {}
    for i, frame in enumerate(shots, 1):
        key = int(frame["camera"])
        params = np.array([frame[k] for k in ("fx", "fy", "cx", "cy")])
        if key not in cameras:
            camera = pc.Camera(camera_id=key, model="PINHOLE", width=frame["width"],
                               height=frame["height"], params=params)
            rec.add_camera_with_trivial_rig(camera)
            cameras[key] = camera
        c = cameras[key]
        if (c.width, c.height) != (frame["width"], frame["height"]) or not np.allclose(c.params, params, atol=.001):
            raise ValueError(f"Calibration differs on {frame['name']}")
        rot, trans = np.array(frame["R"]), np.array(frame["t"])
        if not np.allclose(rot.T @ rot, np.eye(3), atol=1e-6) or np.linalg.det(rot) < 0 or not np.isfinite(trans).all():
            raise ValueError(f"Invalid pose for {frame['name']}")
        pose = pc.Rigid3d(pc.Rotation3d(rot), trans)
        rec.add_image_with_trivial_frame(pc.Image(image_id=i, camera_id=key, name=frame["name"]), pose)
    if xyz.shape != rgb.shape or xyz.shape[1] != 3 or not np.isfinite(xyz).all():
        raise ValueError("Invalid initial points")
    # Training only consumes the calibrated cameras, colours and positions. This is not a new SfM solve.
    track = pc.Track()
    for p, color in zip(xyz.astype(np.float64), rgb):
        rec.add_point3D(p, track, color)
    path.mkdir()
    rec.write(str(path))
    loaded = pc.Reconstruction(str(path))
    if not loaded.is_valid() or loaded.num_reg_images() != len(shots) or loaded.num_points3D() != len(xyz):
        raise RuntimeError("Incomplete numeric scene")
    print(loaded.summary(), flush=True)


def read_pack(path, checksum):
    verify(path, checksum)
    with zipfile.ZipFile(path) as z:
        if sorted(z.namelist()) != ["cameras.json", "rgb.npy", "xyz.npy"]:
            raise ValueError("Wrong pack contents")
        meta = json.loads(z.read("cameras.json"))
        xyz = np.load(io.BytesIO(z.read("xyz.npy")), allow_pickle=False)
        rgb = np.load(io.BytesIO(z.read("rgb.npy")), allow_pickle=False)
    if meta["version"] != 1:
        raise ValueError("Unexpected geometry version")
    return meta, xyz, rgb


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--pack", type=Path, required=True)
    p.add_argument("--sha256", required=True)
    p.add_argument("--edges", type=Path, help="Numeric seat detail from the eight independent row solves")
    p.add_argument("--images", type=Path, required=True, help="Hall 02 undistorted images")
    p.add_argument("--v08", type=Path, required=True)
    p.add_argument("--shared", type=Path, help="Optional original IMG_2685.MOV")
    p.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    cv.setNumThreads(2)
    if args.out.exists():
        raise SystemExit(f"Choose a new output directory. {args.out} is in use.")
    meta, xyz, rgb = read_pack(args.pack, args.sha256)
    verify(args.v08, V08)
    if args.shared:
        verify(args.shared, SHARED)
    if args.edges:
        edge, points, colours = read_pack(args.edges, "1a02033d8d14c3f5188f48d2326a009e5b81c27a5821fc6d1a5ff1ac324761cd")
        meta["views"].extend(edge["views"])
        meta["groups"]["extra"] = {"views": len(edge["views"]), "points": len(points)}
        xyz = np.concatenate([xyz, points])
        rgb = np.concatenate([rgb, colours])
    rows = [f for f in meta["views"] if args.shared or f["source"] != "shared"]
    names = {f["name"] for f in rows}
    if len(names) != len(rows) or any(not re.fullmatch(r"[\w-]+\.jpg", n) for n in names):
        raise ValueError("Duplicate or invalid image names")
    base = [f for f in rows if f["source"] == "base"]
    if len(base) != 2215 or not all((args.images / f["name"]).is_file() for f in base):
        raise ValueError("Use the 2,215 rectified Hall 02 frames")
    output = args.out / "images"
    output.mkdir(parents=True)
    for f in base:
        src = args.images / f["name"]
        try:
            os.link(src, output / f["name"])
        except OSError:
            shutil.copyfile(src, output / f["name"])
    batches = defaultdict(list)
    for f in rows:
        if f["source"] != "base":
            batches[f["source"], f["group"] if f["source"] == "shared" else 3].append(f)
    for (source, _), batch in sorted(batches.items()):
        path = args.v08 if source == "v08" else args.shared
        decode(path, batch, output, meta["cameras"][str(batch[0]["camera"])])
    if {i.name for i in output.iterdir()} != names:
        raise RuntimeError("Unexpected frame set")
    write_scene(args.out / "sparse", rows, xyz, rgb)
    summary = dict(views=len(rows), sources=Counter(f["source"] for f in rows), points=len(xyz),
                   rows=meta["groups"], geometry_sha256=args.sha256)
    (args.out / "selection.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf8")
    print(json.dumps(summary), flush=True)


if __name__ == "__main__":
    main()
