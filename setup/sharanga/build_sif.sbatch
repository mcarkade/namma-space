#!/bin/bash
#SBATCH --job-name=namma_build
#SBATCH --partition=compute
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=16
#SBATCH --mem=48G
#SBATCH --time=03:00:00
#SBATCH --output=%x.%j.out
# Builds the pipeline image on a CPU node. Run from the Sharanga work folder: sbatch repo/setup/sharanga/build_sif.sbatch
set -euo pipefail
N="${NAMMA_HPC:-/scratch/abhisheks/abhinavpullelascratch/namma}"
export APPTAINER_CACHEDIR="$N/cache/apptainer" APPTAINER_TMPDIR="$N/tmp" BUILD_JOBS=16
mkdir -p "$APPTAINER_CACHEDIR" "$APPTAINER_TMPDIR"
cd "$N/repo"
date
apptainer build --fakeroot --force "$N/namma.sif" setup/namma.def
date
ls -la "$N/namma.sif"
