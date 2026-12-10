#!/usr/bin/env bash
# Builds the hand-over ZIP for the organizers' machine: the committed pipeline, the image recipe, the built
# viewer and the two viewer packages the export needs, and namma.sh as the one entry point. Nothing from
# this machine (paths, caches, scenes, team notes) goes in. Needs git, node 20+ and python 3 (Linux or Git Bash).
#   bash setup/make_handover.sh [OUT.zip] [--image namma.sif|namma-image.tar.gz]
# --image packs a built image so the organizers' machine needs no internet: an Apptainer .sif (used as is), or a
# Docker image saved with `docker save namma-space | gzip > namma-image.tar.gz` (namma.sh loads it). Repeatable.
set -euo pipefail
REPO="$(cd "$(dirname "$0")/.." && pwd)"
OUT="$(realpath -m "${1:-$REPO/../handover/namma_space.zip}")"
IMAGES=()
shift || true
while [ $# -gt 0 ]; do
  case "$1" in
    --image|--sif) IMAGES+=("$(realpath "$2")"); shift 2 ;;
    *) echo "unknown option $1" >&2; exit 2 ;;
  esac
done
STAGE="$(mktemp -d)"
trap 'rm -rf "$STAGE"' EXIT
D="$STAGE/namma_space"
mkdir -p "$D"

git -C "$REPO" -c core.autocrlf=false archive HEAD namma.sh README.md requirements.txt pipeline setup viewer test docs/licences.md | tar -x -C "$D"
rm -rf "$D/setup/sharanga" "$D/setup/windows.md" "$D/setup/wsl2.md"

(cd "$D/viewer" && PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1 npm ci --no-audit --no-fund && npm run build)
# The export reads the encoder from these two packages; the rest of node_modules is build tooling.
mkdir "$STAGE/keep"
mv "$D/viewer/node_modules/@sparkjsdev" "$D/viewer/node_modules/three" "$STAGE/keep/"
rm -rf "$D/viewer/node_modules"; mkdir -p "$D/viewer/node_modules"
mv "$STAGE/keep/"* "$D/viewer/node_modules/"
# No scenes of ours: the built viewer and the publish folder start empty.
for s in "$D/viewer/dist/scenes" "$D/viewer/public/scenes"; do rm -rf "$s"; mkdir -p "$s"; echo "[]" > "$s/index.json"; done

mkdir -p "$D/input/videos"
cp "$REPO/team/measurements_template.json" "$D/input/measurements_template.json"
cat > "$D/input/README.txt" <<'EOF'
Put the capture videos in input/videos and the taped survey in input/measurements.json, then run: bash namma.sh
Video names give the floor: R01_FF_Corridor.mp4, R02_Stairs_FF-SF.mp4 (README.md, "Input").
Phone-tracking files from the capture app (R01_FF_Corridor_poses.csv) go beside their videos.
EOF
chmod +x "$D/namma.sh" "$D/setup/"*.sh
for img in "${IMAGES[@]:-}"; do
  case "$img" in
    "") ;;
    *.sif) cp "$img" "$D/namma.sif" ;;
    *.tar.gz) cp "$img" "$D/namma-image.tar.gz" ;;
    *) echo "--image takes a .sif or a .tar.gz: $img" >&2; exit 2 ;;
  esac
done

mkdir -p "$(dirname "$OUT")"; rm -f "$OUT"
# Python's zipfile rather than zip: it is on every machine, and it marks the scripts executable even on Windows.
PYTHON=$(for p in python3 python; do "$p" -c "" 2>/dev/null && { echo "$p"; break; }; done)   # not the Windows Store stub
"$PYTHON" - "$STAGE" "$OUT" <<'EOF'
import os, shutil, sys, zipfile
root, out = sys.argv[1:]
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, allowZip64=True) as z:
    for d, _, files in os.walk(root):
        for f in sorted(files):
            p = os.path.join(d, f)
            info = zipfile.ZipInfo.from_file(p, os.path.relpath(p, root).replace(os.sep, "/"))
            info.compress_type = zipfile.ZIP_STORED if f.endswith((".sif", ".spz", ".gz")) else zipfile.ZIP_DEFLATED
            info.external_attr = (0o100755 if f.endswith(".sh") else 0o100644) << 16
            with open(p, "rb") as src, z.open(info, "w", force_zip64=True) as dst:
                shutil.copyfileobj(src, dst, 1 << 20)
EOF
echo "Wrote $OUT ($(du -h "$OUT" | cut -f1)) from $(git -C "$REPO" rev-parse --short HEAD)"
