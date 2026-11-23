# Namma Space: re-film and full run (31 October)

Hand this to Claude Code on the Ubuntu laptop. The rules in `5090_handoff.md` still apply: no AI attribution, nothing public, no videos, frames or scenes committed, push to `ubuntu`.

## What changed and why

Your report was right about the capture, and it led to three fixes.

1. **Pipeline (pushed to `main`).** Frames were sampled at 3 per second, too sparse for a walk with turns. On your 40 s sample (from 345 s), only 56 of 120 frames were placed. At 5 or 8 per second with the new matching, 97 to 98% are placed. The one remaining break is a door close-up, which no setting can bridge.
   - `run.py` now samples 6 frames per second for camera poses. It trains on every second placed frame, at most 2,000, so training memory stays as before.
   - `sfm.py` now does loop closure by image retrieval with COLMAP's vocabulary tree, instead of keyframe pairs. The tree is downloaded once to `work/cache/colmap/`, and `setup/ubuntu.sh` does this. If the download fails behind the proxy, fetch the URL in `pipeline/common.py` (`VOCAB_TREE_URL`) by hand into that folder.
   - `--check` now samples at the same rate as the full run, at 960 px, so it finds the same breaks.
2. **Training fix (`train.py`).** Your empty scene (Gaussians spread ±450 m, median opacity 0) was also a training bug, not only the poses. The MCMC position noise in gsplat is tuned for a scene shrunk to about 1 unit; our scene stays in metres, so the noise grew with the square of the scene size and threw Gaussians away. On the clean classroom section it reproduced exactly (positions in the thousands, empty export) and is gone after the fix. Pull before the full run.
3. **Capture procedure (`docs/capture_sop.html`).** It now has rules for the failures in your footage:
   - stay at least 1 m from whatever fills the view;
   - look through each doorway before and after crossing it;
   - turn only while stepping;
   - film one clip per floor at 60 fps;
   - lock exposure on a typical view, not a white wall.

## Steps

```bash
cd ~/namma/namma-space && git checkout ubuntu && git pull origin main
PY=~/namma/work/env/bin/python
(cd pipeline && $PY -c "from common import vocab_tree; print(vocab_tree())")   # must print a path
```

1. **Film** following `docs/capture_sop.html`. Cover two floors joined by stairs, with the corridors and several rooms on each floor. Film one clip per floor, 4K at 60 fps (check that Auto FPS is off).
2. **Check on site**, before leaving: `$PY pipeline/run.py ~/capture2/* --id home2 --check`. Re-film any listed span as a new clip that starts in a covered area, and check again, until it prints GOOD. Send the ON-SITE CHECK block to Abhinav as soon as it prints.
3. **Full run:** `$PY pipeline/run.py ~/capture2/* --id home2 --name "<building name>"`.
4. Apply the acceptance checks in section 5 of `5090_handoff.md`. Also open the viewer (`?scene=home2`) and walk every room and the stairs.
5. **Send back** as in section 6 of `5090_handoff.md`, using `home2`. The scene folder `viewer/public/scenes/home2/` matters most; upload it first. Add the timings and acceptance numbers to a new `reports/<date>-refilm/report.md` and push it to `ubuntu`.

If the check still fails after a careful re-film, send the check block, `sfm/sfm_report.json` and the clips. Do not start a full run on footage that fails the check.
