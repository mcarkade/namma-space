# Recover the existing 56% reconstruction

The first recovery attempt has now finished and failed: see `recovery_result/`. Its export contains zero splats. The current diagnosis, tested code fixes and fresh 5,000-step verification command are in [trainer_diagnosis.md](trainer_diagnosis.md). Do not rerun the old completed output below and mistake its stage markers for a successful scene.

## Decision

Train and inspect the largest existing piece before re-filming or rerunning camera recovery. This is a partial-building candidate, not a passed capture. The report is available and has been read; waiting for another Git push is unnecessary.

The report records 4,701 of 8,325 frames in the largest piece, 11 pieces overall, 65,975 sparse points, mean reprojection error 0.761 pixels and mean track length 22.05. The log confirms that **1,567 undistorted images were already written** into `home2_check/sfm/scene/`. Reusing them avoids repeating the 120.3-minute SfM stage. These images came from the 960-pixel check, so this is a lower-resolution recovery candidate.

The 3,624 names called `unregistered` mean outside the largest piece. This old report does not contain membership of the other pieces. It cannot tell us how many of those frames failed everywhere versus reconstructed separately. The check flags long spans in clips 10 through 19, many covering approximately a whole clip. Clip 19 is about 60 seconds in the log, but only its first 30 seconds are flagged, so the earlier summary that all of clips 10 through 19 failed was too broad. Read the saved sparse models to distinguish the pieces. A low reprojection error on the retained piece does not establish full-building coverage, correct scale or a usable viewer.

## Run on Siddhant's laptop

If a full training run is already active, let it finish and send its output; do not launch a second job. Otherwise use the saved check directly. Keep the original videos and `home2_check` unchanged.

First update the existing `ubuntu` checkout with `main`, preserving any local edits. Run from `~/namma/namma-space` after resolving any local changes normally:

```bash
git fetch origin
git merge origin/main
```

Reprint the corrected diagnostic from the saved models, without running frames or SfM:

```bash
RECOVER_PY=~/namma/work/env/bin/python
$RECOVER_PY -c 'import sys; from pathlib import Path; sys.path.insert(0,"pipeline"); from run import check_report; check_report(Path(sys.argv[1]))' ../work/runs/home2_check
```

Copy only the already-undistorted scene and its stage marker into a new run. Alignment rewrites its input model, so use a real copy, not hard links. This block refuses to overwrite an existing recovery run and checks projected free disk space before copying:

```bash
(
  set -eu
  CHECK=../work/runs/home2_check
  RECOVERY=../work/runs/home2_recovery
  test -d "$CHECK/sfm/scene/images"
  test -d "$CHECK/sfm/scene/sparse"
  test -f "$CHECK/sfm/sfm_report.json"
  if [ -e "$RECOVERY" ]; then
    echo "Recovery folder already exists. Inspect it, then use the resume command below."
    exit 1
  fi
  scene_kib=$(du -sk "$CHECK/sfm/scene" | awk '{print $1}')
  free_kib=$(df -Pk ../work | awk 'NR==2 {print $4}')
  needed_kib=$((scene_kib + 14 * 1024 * 1024))
  test "$free_kib" -ge "$needed_kib" || {
    echo "Need room for the scene copy, 4 GiB working headroom and 10 GiB remaining free."
    exit 1
  }
  mkdir -p "$RECOVERY/sfm"
  cp -a "$CHECK/sfm/scene" "$RECOVERY/sfm/scene"
  cp "$CHECK/frames.json" "$RECOVERY/frames.json"
  cp "$CHECK/sfm/sfm_report.json" "$RECOVERY/sfm/sfm_report.json"
)
```

Start or resume the remaining stages:

```bash
RECOVER_PY=~/namma/work/env/bin/python
$RECOVER_PY pipeline/run.py \
  --images ../work/runs/home2_check/frames \
  --work ../work/runs/home2_recovery \
  --id home2_partial --name "Building - partial capture" \
  --steps 30000 --cap-max 1500000 --data-factor 1
```

The log must say `sfm: already done`. There is no frames stage with `--images`. Alignment, training, navigation and export then run, reusing the fixed trainer. Do not add `--redo frames` or `--redo sfm`. The existing 56% coverage failure stays a failure; this command does not change the acceptance gate.

When finished, send `viewer/public/scenes/home2_partial/` first. It contains the SPZ, nav, manifest and tour. Also send the recovery log, alignment, metrics, comparison images and nav preview. Abhinav will inspect the scene before replacing the public classroom. No portal submission or public repository/sharing change is authorized by this note.

## If training must run on Abhinav's laptop

The four uploaded report files are insufficient. Share these saved inputs privately, without waiting for another reconstruction:

- `home2_check/sfm/scene/` including its images and sparse camera model, for training;
- `home2_check/sfm/sparse/` containing all 11 pieces, for the corrected joining diagnostic;
- `home2_check/frames.json` and `home2_check/sfm/sfm_report.json`.

The original videos and COLMAP database are not needed merely to train the retained piece. They are needed for different matching/reconstruction experiments. Keep all originals on the capture laptop.

## Current limit

Only the four report files are confirmed available in this checkout. There is no `home2_check` dataset or trained `home2_partial` export here, and no linked remote laptop. Connected Drive search did not locate the shared refilm dataset; that is an access/discovery limit, not proof that the files do not exist on Siddhant's laptop or elsewhere.

Next action is to run the saved model there, or transfer the inputs listed above. Decide about joining/re-filming after inspecting the actual recovered scene and the corrected piece report. Do not commission another full capture solely from the 56% figure.
