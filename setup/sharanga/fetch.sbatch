#!/bin/bash
#SBATCH --job-name=namma_fetch
#SBATCH --partition=compute
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=4
#SBATCH --mem=8G
#SBATCH --time=03:00:00
#SBATCH --output=%x.%j.out
# Download the public raw_capture Drive folder (resumes partial files).
set -uo pipefail
N="${NAMMA_HPC:-/scratch/abhisheks/abhinavpullelascratch/namma}"
cd "$N/data"
for i in 1 2 3 4 5; do
  "$N/tools/bin/gdown" -q -c --folder "${FOLDER:-https://drive.google.com/drive/folders/1SKRa2wCJ3PvXS8tdEgnRav0dScAy_NDc}" -O raw_capture && break
  sleep 30
done
ls -la raw_capture
