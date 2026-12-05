#!/bin/bash
#SBATCH --job-name=namma_frames
#SBATCH --partition=compute
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=8
#SBATCH --mem=32G
#SBATCH --time=02:00:00
#SBATCH --output=%x.%j.out
# Extract frames once, exactly as run.py does for a full build (6 fps, 1920 px wide), for the mapping tests.
set -euo pipefail
N="${NAMMA_HPC:-/scratch/abhisheks/abhinavpullelascratch/namma}"
rm -rf "$N/frames"
mkdir -p "$N/frames"
export NAMMA_WORK="$N/work"
apptainer exec --bind "$N" "$N/namma.sif" /opt/venv/bin/python "$N/repo/pipeline/frames.py" \
  "$N/data/raw_capture"/R0*.MOV --out "$N/frames/frames" --fps 6 --width 1920
ls "$N/frames/frames" | wc -l
