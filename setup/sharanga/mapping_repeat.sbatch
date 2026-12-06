#!/bin/bash
#SBATCH --job-name=namma_map
#SBATCH --partition=gpu_h100_4
#SBATCH --gres=gpu:1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=12
#SBATCH --mem=96G
#SBATCH --time=08:00:00
#SBATCH --output=%x.%j.out
# One partition per job (Sharanga refuses lists); override with -p gpu_a100_8 or gpu_v100_2. The H100 and H200 QOS cap a job at 12 CPUs (a 16-CPU request waits forever as QOSMaxCpuPerJobLimit).
# Mapping reliability test: the pipeline's own camera-pose stages, exactly as run.py calls them, on frames
# extracted once (frames.json is copied in). MODE=fresh extracts features and matches from scratch;
# MODE=reuse maps again from the database of run $SRC. Then level, scale from the taped floor-to-floor
# height, and the fold check.
#   RUN=fresh1 MODE=fresh sbatch repo/setup/sharanga/mapping_repeat.sbatch
#   RUN=reuse1 MODE=reuse SRC=fresh1 sbatch --dependency=afterok:<id> repo/setup/sharanga/mapping_repeat.sbatch
set -uo pipefail
N="${NAMMA_HPC:-/scratch/abhisheks/abhinavpullelascratch/namma}"
R="$N/runs/$RUN"
F="$N/frames"
mkdir -p "$R/sfm"
cp "$F/frames.json" "$R/frames.json"
export NAMMA_WORK="$N/work" NAMMA_VOCAB_TREE="$N/cache/colmap/vocab_tree_faiss_flickr100K_words256K.bin"
X=(apptainer exec --nv --bind "$N" "$N/namma.sif")
PY=(/opt/venv/bin/python)
P="$N/repo/pipeline"
{
  echo "run=$RUN mode=$MODE src=${SRC:-} host=$(hostname) start=$(date -Is)"
  nvidia-smi --query-gpu=name --format=csv,noheader
} > "$R/info.txt"
EXTRA=()
if [ "$MODE" = reuse ]; then
  cp "$N/runs/$SRC/sfm/database.db" "$R/sfm/database.db"
  EXTRA=(--reuse-matches)
fi
t0=$(date +%s)
"${X[@]}" "${PY[@]}" "$P/sfm.py" --images "$F/frames" --work "$R/sfm" --map-every 1 --frames-json "$R/frames.json" \
  --train-every 2 --train-max 2000 "${EXTRA[@]}"
echo "sfm_exit=$? sfm_seconds=$(( $(date +%s) - t0 ))" >> "$R/info.txt"
S="$R/sfm/scene"
"${X[@]}" "${PY[@]}" "$P/align.py" --scene "$S" --camera-height 1.30 --frames-json "$R/frames.json" --levels-from-cameras
echo "align_exit=$?" >> "$R/info.txt"
"${X[@]}" "${PY[@]}" "$P/scale.py" --scene "$S" --frames-json "$R/frames.json" --measurements "$N/measurements.json"
echo "scale_exit=$?" >> "$R/info.txt"
"${X[@]}" "${PY[@]}" "$P/foldcheck.py" --scene "$S" --frames-json "$R/frames.json" --out "$R/path_check.json"
echo "foldcheck_exit=$? end=$(date -Is)" >> "$R/info.txt"
