#!/bin/bash
#SBATCH --job-name=namma_people
#SBATCH --partition=compute
#SBATCH --gres=none
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=32
#SBATCH --mem=64G
#SBATCH --time=04:00:00
#SBATCH --output=%x.%j.out
# Person masks (people.py) on CPU: installs CPU torch into $N/pydeps once, runs the unit checks, then
# masks every $EVERY'th frame of $FRAMES into $OUT. On frames known to have nobody in them this measures
# false detections and speed.
#   CODE=$N/dev/pipeline FRAMES=$N/frames/frames OUT=$N/people_hostel EVERY=20 sbatch people_check.sbatch
set -euo pipefail
N="${NAMMA_HPC:-/scratch/abhisheks/abhinavpullelascratch/namma}"
D="$N/pydeps"
X=(apptainer exec --bind "$N" "$N/namma.sif")
export TORCH_HOME="$N/cache/torch" PYTHONPATH="$D"
if [ ! -d "$D/torch" ]; then
  "${X[@]}" /opt/venv/bin/pip install --no-cache-dir --no-deps --target "$D" --index-url https://download.pytorch.org/whl/cpu torch torchvision
  "${X[@]}" /opt/venv/bin/pip install --no-cache-dir --no-deps --target "$D" filelock typing-extensions sympy mpmath networkx jinja2 markupsafe fsspec
fi
cd "$CODE"
"${X[@]}" /opt/venv/bin/python test_people.py
S="$N/tmp/people_sample"
rm -rf "$S" && mkdir -p "$S"
ls "$FRAMES" | grep -iE '\.(jpg|jpeg|png)$' | awk -v e="$EVERY" 'NR % e == 1' | while read -r f; do ln -s "$FRAMES/$f" "$S/$f"; done
echo "sample: $(ls "$S" | wc -l) frames"
"${X[@]}" /opt/venv/bin/python people.py detect --images "$S" --out "$OUT" --threads "$SLURM_CPUS_PER_TASK"
