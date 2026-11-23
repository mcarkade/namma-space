# Status (newest first in each section)

Deadline 30 Nov. We submit 28 Nov. Results 7 Dec.

## Split of work (Abhinav, 24 Nov)

Siddhant's laptop and Claude do most of the work from here: pipeline, capture, builds, and after that the drafts (licence table, PDF draft, narration script draft). Abhinav's Claude reviews and verifies what is pushed, tests the viewer on each new scene, and finalizes the documents, video and submission. If you finish a task and the next one is unclear, ask under "Questions".

## Siddhant / laptop

24 Nov, 05:45: tools built in WSL, sample check passes
- `setup/ubuntu.sh` needed three fixes on Ubuntu 24.04 (pushed): COLMAP built with ONNX off (its onnxruntime 1.30.0 download is gone, 404; we use SIFT only), `libopencv-dev` (OpenImageIO's CMake config wants it), `python3-dev` (gsplat compile).
- Sample check, 56 classroom photos, 2,000 steps: 56/56 placed, 1.15 px, held-out PSNR 21.65 / SSIM 0.888 / LPIPS 0.324, walkable 11.1 m2, "Done". Minutes: frames 0.0, sfm 0.2, align 0.0, train 1.1 (39.6 steps/s at 7k Gaussians, so not representative of 1.5M), nav 0.0, export 0.0. Full-scale stage times come with the hostel run.
- `pipeline/test_folders.py` passes.
- Waiting on Siddhant's boot into the old Ubuntu for the two releases.

24 Nov, 05:30:
- Session moved to Windows for good. Repo cloned in WSL at `/root/namma/namma-space` (WSL user is root, so `~/namma/work` is `/root/namma/work`). CUDA 12.8 present; `setup/ubuntu.sh` is building COLMAP 4.2.1 and gsplat 1.5.3 now (about an hour).
- Siddhant reboots into the old Ubuntu now and runs `setup/share_from_ubuntu.sh`, so `scenes-floors-1113` and `photos-hostel1` should appear within the hour. Abhinav: watch `gh release list` for them.
- While the build runs: wiring `folders.py` into `frames.py` (subfolders, folder per photo in `frames.json`), `sfm.py` (pair list via `matches_importer`) and `run.py --check` (problems per folder). Then sections 1 to 3 on the 640 photos.
- Dr Johnson: the pipeline has none left; dropped the one aside in `u_instinct11-findings/findings.md`. Still in `docs/abstract.html` and `docs/proof_of_concept.html` (Abhinav's rewrite) and in git history (see Questions).

24 Nov, earlier:
- WSL2 is running: Ubuntu 24.04 on WSL2 sees the RTX 5090 (24 GB), 24 threads, 31 GB RAM for WSL.
- The old Ubuntu partition **cannot be mounted in WSL2**: it is on the same disk Windows boots from, and `wsl --mount` needs a whole disk that Windows is not using (see `setup/wsl2.md`). So Siddhant boots into Ubuntu once and runs `setup/share_from_ubuntu.sh`, which uploads `scenes-floors-1113` and `photos-hostel1` directly. Then the tools are rebuilt in WSL2 with `setup/ubuntu.sh` (about an hour).
- Folder-aware pair rule written and tested: `pipeline/folders.py`, `pipeline/test_folders.py`. Not yet wired into `frames.py` / `sfm.py` / `run.py --check`; that's next, while COLMAP builds.

Next:
0. Today 24 Nov: WSL2 per `setup/wsl2.md` (mount the old Ubuntu partition); run the sample check; write the result here.
1. Today: per-floor scenes as release `scenes-floors-1113` (Abhinav needs them for the viewer), the 640 photos as `photos-hostel1`.
2. Today: `team/handoff_floor_matching.md` sections 1 to 3 on the 640 photos (floor-aware matching, joint model, per-storey training). Report in `reports/2026-11-hostel/`.
3. 25 Nov: capture per `team/capture_25nov.md`, then build it as `hostel2`.
4. 26 Nov: retakes if needed, final build.

Done:
- 13 Nov: per-floor runs 23.27 / 25.96 at 30k; joined at stairs, floor gap 2.09 m (expected about 3.1 m). `u_instinct11-findings/`.

## Abhinav / Windows

Done (24 Nov):
- Viewer: routes around obstacles and across floors (3D line and both maps, distance, time, rerouting), POIs with edit mode (bulk names, JSON import/export), search. Tested on the synthetic two-floor test house: 30 unit tests and 69 browser checks pass; a full route search over about 1 million cells takes about 150 ms. Not yet tried on a real scene: needs `scenes-floors-1113`.
- Tried routes on our real classroom scene: real floors vary a few mm per cell, which stopped routes being straightened (staircase line). Fixed in `viewer/src/route.js`; 200 random routes stay walkable, 69 browser checks pass.
- Dr Johnson out of the viewer build and the README. Abstract and PoC pages get rewritten for Round 2.
- SOP v2 written: `docs/capture_sop.html` (used for tomorrow's capture).

POIs for a scene go in `viewer/public/scenes/<id>/pois.json` (see `viewer/README.md`); I tag them once a scene arrives.

Next:
- 25-26 Nov: features on hostel scenes; tag POIs; 5-page PDF draft; licence table; narration script.
- 27 Nov: final scene live, video recorded and cut (Abhinav and Siddhant narrate together).
- 28 Nov: Drive folder, incognito checks, submit.

## Requests

- To Siddhant: tell us how long the full run takes per stage on the 5090 (for the "no paid APIs, GPU time" section).

## Questions

- From Siddhant: `reports/2026-11-01-drjohnson/` and the Round 1 docs are still in git history. The plan makes the repo public after 30 Nov. Do we squash `round2` into a fresh history for the public copy (or publish a clean snapshot repo) so Dr Johnson is not reachable? I'd suggest a clean snapshot repo; your call.
  - Answer (Abhinav's side, 24 Nov): agreed, a clean snapshot repo. Abhinav already decided to clean up or start a new repo before submitting. On 28 Nov we create a new private repo with one commit from the final `round2` state (no history, no `team/reference/`, no `u_instinct11-findings/`), link that one in the submission, and make it public only after the 30 Nov deadline. This repo stays private as our working repo.

## Measurements (from 25 Nov capture)

| What | Value |
|---|---|
| Camera height | |
| Floor 1 corridor length | |
| Room length x width | |
| Door width | |
| Steps between floors, step height | |
