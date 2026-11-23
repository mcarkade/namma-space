# Namma Space: reconstruction on the RTX 5090 laptop

Hand this file to Claude Code on the Ubuntu laptop. It explains what to set up, what to run, how to judge the result and what to send back.

## Context

Team mcarkade is entering Techfest IIT Bombay 2026 "Namma Space": film a multi-room building with a phone and make it walkable in a browser (WASD + mouse, no install). Round 1 is due 31 October 2026. The code was written and tested on a Windows laptop (RTX 4050) with a 209-photo sample room. The full pipeline worked there: every photo placed by COLMAP, held-out PSNR 30.3 / SSIM 0.924 / LPIPS 0.075, and 140 fps in the viewer. Three things have never run: the Ubuntu setup script, a real phone walk-through and a multi-floor building. This laptop has to prove all three.

The repository is private: https://github.com/mcarkade/namma-space. Abhinav (the team lead) does the finishing work on his laptop: documents, the demo video and hosting on Vercel.

## Rules

- Never add `Co-Authored-By` lines or any AI attribution to commits, files or messages. Write commit messages as a person would.
- Do not make the repository, the Drive folder or any link public. Do not submit anything on the Techfest portal.
- Do not commit videos, frames, `.ply` files or exported scenes (`viewer/public/scenes/<id>/` is ignored on purpose). Never delete the original videos.
- Push code changes to a branch named `ubuntu`, not `main`, with one plain commit message per fix.
- Before any long run, check free disk space. A 15-minute capture needs about 40 GB free in the work folder.

## 1. Set up (once)

First accept the repository invitation sent to GitHub user `u-instinct11` (https://github.com/mcarkade/namma-space/invitations). The repository is private, so sign git in before cloning: install GitHub CLI (`sudo apt install gh`) and run `gh auth login`, choosing HTTPS.

```bash
mkdir -p ~/namma && cd ~/namma
git clone https://github.com/mcarkade/namma-space.git
cd namma-space && git checkout -b ubuntu
bash setup/ubuntu.sh
```

Everything is installed into `~/namma/work`, next to the repository. The script:

- builds COLMAP 4.2.1 with CUDA for this GPU;
- creates a Python 3.12 environment with uv, then installs torch 2.8.0 (CUDA 12.8) and builds gsplat 1.5.3 for compute capability 12.0;
- installs the viewer's npm packages.

The script has never run, so expect to fix it. Likely trouble spots:

- COLMAP dependencies, such as the Ceres or CGAL versions shipped with this Ubuntu release.
- `CMAKE_CUDA_ARCHITECTURES=120`, which needs CUDA 12.8 or newer.
- The gsplat CUDA build.
- ffmpeg lacking `zscale`. That filter is only used for HDR video.

Fix the script itself, so the next person can run it from scratch, and commit the fix.

It worked if the last lines print torch with `CUDA True` and the RTX 5090, then `gsplat 1.5.3`. Also run `cd viewer && npm test`: all 12 tests should pass.

## 2. Check the video that was already filmed

The capture has already been filmed. Copy the original clips into `~/capture/` without re-encoding them. Check them before any long run:

```bash
PY=~/namma/work/env/bin/python
for f in ~/capture/*; do ffprobe -v error -select_streams v:0 -show_entries stream=width,height,avg_frame_rate,color_transfer:format=duration -of compact "$f"; done
$PY pipeline/run.py ~/capture/* --id home --check            # a few minutes
```

Send Abhinav the ffprobe lines and the ON-SITE CHECK block straight away; text over chat is fine. A `color_transfer` of `arib-std-b67` or `smpte2084` means HDR video, which the frames stage tone-maps. That path has never been tested, so look at a few frames in `~/namma/work/runs/home_check/frames/` for washed-out or wrong colours. If the check reports parts that could not be placed and the building is still reachable, re-film those parts as new clips following `docs/capture_sop.html`.

## 3. Trial run on a 40-second sample

Cut the sample that the README promises, then run every stage on it. A bug costs minutes here and hours in the full run.

```bash
mkdir -p test && ffmpeg -i "$(ls ~/capture/* | head -1)" -t 40 -vf scale=1920:-2 -c:v libx264 -crf 20 -an test/sample_clip.mp4
$PY pipeline/run.py test/sample_clip.mp4 --id sample --name "Sample" --steps 7000     # about 10 minutes
cd viewer && npm run dev -- --port 5391    # open http://127.0.0.1:5391/?scene=sample
```

Keep `test/sample_clip.mp4` under 40 MB and commit it. Walk around in the viewer: you should start upright, the floor should be under your feet, and walls should stop you.

## 4. The full run

```bash
$PY pipeline/run.py ~/capture/* --id home --name "<building name>"
```

Clips must sort in filming order; the phone's IMG_xxxx names do. Stages resume after a crash. Use `--redo STAGE` to rerun one stage and everything after it. Outputs go to `~/namma/work/runs/home/`.

## 5. Acceptance checks

Record every number below in the report (step 6). Do not call a check passed without looking at the evidence.

| Check | Where to look | Pass |
|---|---|---|
| Camera poses | `runs/home/sfm/sfm_report.json` | `registered_fraction` ≥ 0.95, `models` = 1, mean reprojection error < 1 px |
| Alignment | `runs/home/sfm/scene/alignment.json`, then the viewer | Floor level under your feet, walls straight along the minimap axes, one entry in `floors` per storey actually filmed. The scale should look real: a door about 2 m tall, a room the size you remember. |
| Quality | `runs/home/train/metrics.json` and `train/comparisons/` | For indoor phone video, expect PSNR 24 to 28. Look at the comparison images for blur, floaters and colour shifts. |
| Walkable map | `runs/home/nav/nav_preview.png` | Covers every room walked, with no paths through walls, mirrors or windows, and stairs connecting the floors |
| Viewer | `?scene=home`, and `?scene=home&debug=1` for fps | You start upright inside the building, walls stop you, the minimap matches, stairs work, and it stays smooth (note the fps) |
| Size | `viewer/public/scenes/home/scene.spz` | Export keeps it at 80 MB or less (the Vercel free-plan limit) |

If a check fails, find the cause before changing settings. Things to try:

- **Poses:** re-film the reported span, or raise `--overlap` in `sfm.py`.
- **Map leaks or gaps:** rerun `nav.py` with a different `--obstacle-opacity` (default 1.5; lower blocks more), then `export.py`.
- **Out of GPU memory:** lower `--cap-max` (default 1.5 million).

Write down what failed, the cause and the fix.

## 6. Send back

Put these in a Google Drive folder shared only with Abhinav (cable or Drive, never WhatsApp):

1. `viewer/public/scenes/home/`, all three files.
2. From `~/namma/work/runs/home/`: `frames.json`, `pipeline.log`, `sfm/sfm_report.json`, `sfm/scene/alignment.json`, `nav/` (all), and from `train/`: `metrics.json`, `train_log.csv`, `cameras.json`, `config.json`, `comparisons/` and `point_cloud.ply`.
3. The original videos, as a backup.
4. A short `report.md` covering:
   - each acceptance-check number;
   - how long each stage took;
   - the GPU's peak memory;
   - what broke and how it was fixed;
   - anything that looks wrong in the viewer, with screenshots.

Push the `ubuntu` branch with the setup fixes and `test/sample_clip.mp4`.
