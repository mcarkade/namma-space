#!/usr/bin/env bash
# Run from the Hall 02 kit with the originals and the two numeric assets alongside it.
set -euo pipefail
umask 077
root="$PWD"
src="$(cd "$(dirname "$0")" && pwd)"
images="$root/output/work/newsac-hall/sfm/scene/images"
result="$root/output/hall03"
test -f "$root/pipeline/train.py"
test -f "$root/viewer/node_modules/@sparkjsdev/spark/dist/spark.module.js"
test -d "$images"
test -n "${V08:-}" && test -f "$V08" || { echo 'Set V08 to the original VID20261216122444.mp4.'; exit 1; }
if test -e "$result"; then echo "Keep $result intact. Use the resume instructions if needed."; exit 1; fi
mkdir -p "$result"
cp "$src/restore_detail.py" "$result/"
args=(--rm --network none --shm-size=2g -u "$(id -u):$(id -g)" -e HOME=/tmp
      -e OMP_NUM_THREADS=6 -e OPENBLAS_NUM_THREADS=1 -v "$root:$root" -w "$root")
input=(-v "$(realpath "$V08"):/v08.mp4:ro")
extra=()
if test -n "${SHARED:-}"; then
    test -f "$SHARED"
    input+=(-v "$(realpath "$SHARED"):/extra.mov:ro")
    extra+=(--shared /extra.mov)
fi
docker run "${args[@]}" "${input[@]}" namma-space python -u "$result/restore_detail.py" \
  --pack newsac-hall-detail-03.zip --sha256 c24cf63e5612b1065bf6f727d4c44067aa0e4632bbe8839f4fbcf0357d2a8482 \
  --edges newsac-seat-edges-03.zip --images "$images" --v08 /v08.mp4 "${extra[@]}" --out "$result/scene"
docker run --gpus all "${args[@]}" namma-space python -u pipeline/train.py \
  --scene "$result/scene" --out "$result/train" --steps 72000 --schedule-steps 72000 \
  --cap-max 2800000 --grid --data-factor 1 --patch-size 0 --save-comparisons 0 --lpips off \
  2>&1 | tee "$result/training.log"
docker run "${args[@]}" namma-space node pipeline/spz.mjs \
  "$result/train/point_cloud.ply" "$result/storey1.spz" 3 '-12,-1.5,-2.5,8,6.5,11.5' | tee "$result/export.json"
python3 - "$result" <<'PY'
import hashlib
import json
from pathlib import Path
import sys
import zipfile
root = Path(sys.argv[1])
model = root / "storey1.spz"
stats = json.loads((root / "export.json").read_text().splitlines()[-1])
if model.stat().st_size != stats["bytes"] or stats["splats"] <= 0:
    raise RuntimeError("Check the SPZ export")
files = {"scene/storey1.spz": model,
         "reports/metrics.json": root / "train/metrics.json",
         "reports/train_log.csv": root / "train/train_log.csv",
         "reports/selection.json": root / "scene/selection.json",
         "reports/export.json": root / "export.json"}
archive = root / "newsac-hall-03.zip"
with zipfile.ZipFile(archive, "x", compression=zipfile.ZIP_DEFLATED) as package:
    for name, path in files.items():
        package.write(path, name)
print(archive, archive.stat().st_size, hashlib.sha256(archive.read_bytes()).hexdigest())
PY
