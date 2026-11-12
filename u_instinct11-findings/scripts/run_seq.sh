#!/usr/bin/env bash
set -u
cd ~/namma/namma-space
R=~/namma/work/runs; PY=~/namma/work/env/bin/python
echo "== sfm (sequential) $(date +%T)"
$PY pipeline/sfm.py --images $R/home_seq/frames --work $R/home_seq/sfm || { echo "SFM FAILED"; exit 1; }
echo "== run.py $(date +%T)"
$PY pipeline/run.py --images ~/namma/photos/home --id home_seq --name "Home (sequential)" --work $R/home_seq --camera-height 1.4 --steps 7000 || { echo "RUN FAILED"; exit 1; }
echo "ALL DONE $(date +%T)"
