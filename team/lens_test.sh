#!/bin/bash
# Lens test: for each clip, the on-site check (frames placed), the blur score of the kept frames,
# and a full-resolution crop from the middle of the clip for a side-by-side look at detail.
# Usage: lens_test.sh OUT_DIR CLIP [CLIP ...]   (clip names become the labels)
set -e
export PATH=/root/namma/work/colmap/bin:$PATH
P=/root/namma/work/env/bin/python
OUT=$1; shift
mkdir -p $OUT
cd /root/namma/namma-space
printf "%-28s %8s %8s %10s %10s\n" clip placed total median_blur sharp_frac > $OUT/table.txt
for clip in "$@"; do
  name=$(basename "${clip%.*}")
  W=/root/namma/work/runs/lens_${name}_check
  rm -rf $W
  $P pipeline/run.py "$clip" --id lens_$name --check --fps 4 > $OUT/$name.log 2>&1 || true
  $P - "$W" "$name" >> $OUT/table.txt <<'PY'
import json, sys, numpy as np
w, name = sys.argv[1], sys.argv[2]
fr = json.load(open(f"{w}/frames.json"))["frames"]; s = json.load(open(f"{w}/sfm/sfm_report.json"))
blur = np.array([f["blur"] for f in fr])
print(f"{name:<28s} {s['registered']:8d} {s['images']:8d} {np.median(blur):10.3f} {np.mean(blur < 0.45):10.2f}")
PY
  dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$clip")
  mid=$(python3 -c "print($dur/2)")
  ffmpeg -v error -ss $mid -i "$clip" -frames:v 1 -y $OUT/${name}_full.png
  ffmpeg -v error -i $OUT/${name}_full.png -vf "crop=iw/3:ih/3:iw/3:ih/3,drawtext=text='$name':x=10:y=10:fontsize=28:fontcolor=yellow:box=1:boxcolor=black" -y $OUT/${name}_crop.png
done
ffmpeg -v error -y $(for c in "$@"; do n=$(basename "${c%.*}"); echo -i $OUT/${n}_crop.png; done) \
  -filter_complex "$(i=0; for c in "$@"; do echo -n "[$i:v]scale=1280:-2[v$i];"; i=$((i+1)); done; i=0; for c in "$@"; do echo -n "[v$i]"; i=$((i+1)); done; echo "hstack=inputs=$#")" $OUT/crops_side_by_side.png
cat $OUT/table.txt
