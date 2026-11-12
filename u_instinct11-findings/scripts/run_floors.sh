#!/bin/bash
cd ~/namma/namma-space
R=~/namma/work/runs
for f in A B; do
  ~/namma/work/env/bin/python pipeline/run.py --images ~/namma/photos/floor$f --id home_floor$f --name "Home floor $f" \
    --work $R/home_floor$f --camera-height 1.4 --steps 7000 > ~/namma/work/home_floor$f.log 2>&1
done
