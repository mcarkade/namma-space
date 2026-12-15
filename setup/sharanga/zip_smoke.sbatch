#!/usr/bin/env bash
#SBATCH --job-name=namma_zip
#SBATCH --gres=gpu:1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=4
#SBATCH --mem=96G
#SBATCH --time=00:30:00
#SBATCH --output=%x.%j.out
set -euo pipefail
# Submit from the directory with the archive, run_zip.sh and a prepared NAMMA_SIF.
: "${NAMMA_SIF:?Set NAMMA_SIF to the prebuilt image}"
test -s "$NAMMA_SIF"
sha256sum -c SHA256SUMS
# Prepare the sample ZIP with setup/prepare_venue.py. The clean archive contains no recordings.
bash run_zip.sh "$1" "$SLURM_JOB_ID" --id sample --name Sample --steps 7000
cd "$SLURM_JOB_ID/namma_space/output"
python3 - <<'PY'
from pathlib import Path
import json

run = Path("work/sample")
scene = Path("site/scenes/sample")
report = json.loads((run / "report.json").read_text())
print("Frames", report["frames_placed"], "minutes", report["minutes"], "problems", report["problems"])
files = ["manifest.json", "tour.json", "nav.bin", "storey1.spz"]
for file in files:
    published = (scene / file).read_bytes()
    if not published or published != (run / "stage/public/scenes/sample" / file).read_bytes():
        raise SystemExit(f"Missing or stale {file}")
metrics = json.loads((run / "train/metrics.json").read_text())["storeys"]
if not metrics or not all("merged_neutral_psnr" in row for row in metrics.values()):
    raise SystemExit("Merged model was not scored")
if not report["published"] or report["problems"] or not Path("site/index.html").is_file():
    raise SystemExit("Review the published sample and report")
print("Verified fresh sample, merged scores and exported site")
PY
