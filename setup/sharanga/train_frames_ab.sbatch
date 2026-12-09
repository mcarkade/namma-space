#!/bin/bash
#SBATCH --job-name=namma_trainab
#SBATCH --partition=gpu_h100_4
#SBATCH --gres=gpu:1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=12
#SBATCH --mem=96G
#SBATCH --time=06:00:00
#SBATCH --output=%x.%j.out
# Do more training frames make a better model? On the poses of run $SRC (default cpu2), undistort every
# second placed frame (the 3 fps training rate, no cap), split the floors, and train floor $STOREY
# (default 2) once per stride in $STRIDES (default "1 2 4"): every frame, every second, every fourth.
# All runs hold out the same views, with 4 views on each side kept out of training, so each score is for
# a place about 1.7 s of walking from the nearest training view of the same walk, and the scores compare.
#   SIF=namma2.sif sbatch repo2/setup/sharanga/train_frames_ab.sbatch
set -uo pipefail
N=/scratch/abhisheks/abhinavpullelascratch/namma
SRC="${SRC:-cpu2}"; STOREY="${STOREY:-2}"; STRIDES="${STRIDES:-1 2 4}"
R="$N/runs/trainab_$SRC"; SIF="$N/${SIF:-namma2.sif}"; P="$N/repo2/pipeline"
X=(apptainer exec --nv --bind "$N" "$SIF"); PY=(/opt/venv/bin/python)
export NAMMA_WORK="$N/work"
mkdir -p "$R/sfm"; cp "$N/runs/$SRC/frames.json" "$R/frames.json"
echo "src=$SRC storey=$STOREY strides=$STRIDES sif=$SIF host=$(hostname) start=$(date -Is)" > "$R/info.txt"
nvidia-smi --query-gpu=name --format=csv,noheader >> "$R/info.txt"
S="$R/sfm/scene"
if [ ! -f "$S/scale.json" ]; then
  rm -rf "$S"
  "${X[@]}" "${PY[@]}" - "$N/runs/$SRC/sfm/sparse/0" "$R/sfm/train_list.txt" <<'EOF'
import sys, pycolmap
rec = pycolmap.Reconstruction(sys.argv[1])
names = sorted(im.name for im in rec.images.values() if im.has_pose)[::2]
open(sys.argv[2], "w").write("\n".join(names) + "\n")
print(len(names), "frames to undistort")
EOF
  "${X[@]}" colmap image_undistorter --image_path "$N/frames/frames" --input_path "$N/runs/$SRC/sfm/sparse/0" \
    --output_path "$S" --output_type COLMAP --image_list_path "$R/sfm/train_list.txt" > "$R/undistort.log" 2>&1
  "${X[@]}" "${PY[@]}" "$P/align.py" --scene "$S" --camera-height 1.30 --frames-json "$R/frames.json" --levels-from-cameras
  "${X[@]}" "${PY[@]}" "$P/scale.py" --scene "$S" --frames-json "$R/frames.json" --measurements "$N/measurements.json" || exit 1
fi
[ -d "$R/storey$STOREY/scene" ] || "${X[@]}" "${PY[@]}" "$P/storeys.py" split --run "$R" || exit 1
for k in $STRIDES; do
  out="$R/storey$STOREY/train_stride$k"
  [ -f "$out/point_cloud.ply" ] && continue
  rm -rf "$out"; t0=$(date +%s)
  "${X[@]}" "${PY[@]}" "$P/train.py" --scene "$R/storey$STOREY/scene" --out "$out" --holdout-gap 4 --train-stride "$k" \
    > "$out.log" 2>&1
  echo "stride=$k exit=$? seconds=$(( $(date +%s) - t0 ))" >> "$R/info.txt"
done
echo "end=$(date -Is)" >> "$R/info.txt"
