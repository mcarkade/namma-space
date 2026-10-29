"""Shared helpers: tool lookup, logging, subprocess and JSON."""
import json
import os
import shutil
import stat
import subprocess
import sys
import time
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
# Default location of tools and models on the team laptops: a "work" folder next to the repository.
WORK = Path(os.environ.get("NAMMA_WORK", REPO.parent / "work"))
# Keep downloaded model weights (LPIPS) with the other tools instead of the user profile.
os.environ.setdefault("TORCH_HOME", str(WORK / "cache" / "torch"))


def find_tool(name, env_var, candidates=()):
    """Return a tool path from an environment variable, known locations, or PATH."""
    if os.environ.get(env_var):
        return os.environ[env_var]
    for c in candidates:
        if Path(c).exists():
            return str(c)
    found = shutil.which(name)
    if not found:
        sys.exit(f"Cannot find {name}. Install it or set {env_var} to its path.")
    return found


def colmap():
    return find_tool("colmap", "NAMMA_COLMAP", [WORK / "colmap" / "bin" / "colmap.exe", WORK / "colmap" / "bin" / "colmap"])


def ffmpeg():
    return find_tool("ffmpeg", "NAMMA_FFMPEG")


def ffprobe():
    return find_tool("ffprobe", "NAMMA_FFPROBE")


def model_dir():
    """Folder holding aliked-n16rot.onnx, aliked-n32.onnx and aliked-lightglue.onnx."""
    return Path(os.environ.get("NAMMA_MODELS", WORK / "colmap-models"))


def log(msg):
    print(f"[{time.strftime('%H:%M:%S')}] {msg}", flush=True)


def run(cmd, logfile=None):
    """Run a command, mirror its output to a log file, and stop the pipeline if it fails."""
    cmd = [str(c) for c in cmd]
    log(" ".join(Path(cmd[0]).name if i == 0 else c for i, c in enumerate(cmd)))
    with open(logfile, "a", encoding="utf-8") if logfile else open(os.devnull, "w") as f:
        p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, errors="replace")
        tail = []
        for line in p.stdout:
            f.write(line)
            if line.startswith("[") and line[1:3].isdigit():   # progress lines from our own stages
                print("    " + line.rstrip(), flush=True)
            tail = (tail + [line.rstrip()])[-30:]
        if p.wait() != 0:
            print("\n".join(tail))
            sys.exit(f"Command failed with exit code {p.returncode}: {Path(cmd[0]).name} {cmd[1] if len(cmd) > 1 else ''}")


def remove(path):
    """Delete a file or folder. Clears read-only flags (COLMAP leaves some on Windows) and retries
    briefly, because Windows can hold files open for a moment."""
    def writable_then_retry(func, p, _exc):
        os.chmod(p, stat.S_IWRITE)
        func(p)

    path = Path(path)
    for attempt in range(10):
        try:
            if path.is_dir():
                shutil.rmtree(path, onexc=writable_then_retry)
            elif path.exists():
                path.unlink()
            return
        except PermissionError:
            if attempt == 9:
                raise
            time.sleep(0.5)


def write_json(path, data):
    Path(path).write_text(json.dumps(data, indent=2), encoding="utf-8")


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))
