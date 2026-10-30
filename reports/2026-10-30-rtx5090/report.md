# Namma Space: 5090 laptop report (30 Oct 2026)

## Verdict
The pipeline and setup work. The footage `IMG_2462.MOV` does not reconstruct: **11% of frames placed (67/610), 34 separate pieces.** It needs re-filming. No full training or export was run (nothing to train on).

## Setup (done, on branch `ubuntu`)
- Ubuntu 24.04, RTX 5090 Laptop 24 GB, driver 595.91. Result: torch 2.8.0+cu128 CUDA True, gsplat 1.5.3, COLMAP 4.2.1, viewer `npm test` 12/12.
- Fixes to `setup/ubuntu.sh`: (1) install CUDA 12.8 toolkit from NVIDIA's repo (script previously exited without nvcc); (2) `UV_SYSTEM_CERTS=1` (TLS-inspecting proxy broke uv downloads); (3) `UV_HTTP_TIMEOUT`/`UV_HTTP_RETRIES` (a pypi.nvidia.com timeout killed the first attempt). COLMAP and gsplat built without changes.
- Merged `main` (align fix for tilted-up footage) into `ubuntu`.

## Video
`h264, 3840x2160, 600/19 fps (31.6), bt709 (SDR, HDR path not exercised), 609.55 s`. Single clip. Not 60 fps as the SOP asks.

## Full-video --check (after the pull)
Placed 67/610 (11%), 34 models, 1772 points, mean reprojection 0.479 px, 2m54s. See `full_check/on_site_check.txt`. Nothing from 0:00.5 to 3:57.8 placed; 5 blurry stretches.

## 40 s samples (full quality: 3 fps, 1920 px)
| Sample | Placed | Pieces | Align |
|---|---|---|---|
| first, 0-40 s (tilted up, corridor/ceilings) | 57/120 (47.5%) | 2 | "Could not find the floor" |
| second, from 345 s (tilted down, desks) | 56/120 (46.7%) | 7 | "Could not find the floor" |
Align refuses because the largest piece has too few sparse points (3.2k) for a floor fit. Not a code crash.

## Why frames are not placed (evidence)
Consecutive-frame matches are healthy (hundreds of inliers) then drop to ~0 at specific spots, splitting the walk:
- camera swings so a door or blank white wall fills the frame, or the view jumps from corridor into a room with no overlapping frames in between;
- glossy wooden floor with glare and a bare projector wall (second sample, frames 56-59, 70-78);
- blown-out white corridor frames (exposure not locked), fast turns.
Things tried that did NOT help (all ~46-48%): sequential overlap 30 and 60 with denser loop closure; SIFT peak threshold 0.004 and 0.002; COLMAP's incremental mapper instead of the global mapper. So the match graph is genuinely disconnected, not a tuning issue.

## Timings
frames 2.3 min (10 min 4K clip, check mode); sfm 0.6 min (check mode); 40 s sample frames+sfm ~0.4 min. Peak GPU memory not measured (no training run).

## Needed
Re-film following docs/capture_sop.html: slower, lock exposure, 60 fps, avoid filling the frame with a door or blank wall, keep overlapping views through doorways (pause and look both sides), avoid long looks at glossy floors, and do the corridor/stairs links explicitly.

## Not done
Training, nav map, export, viewer checks, size check: blocked on poses. Original video not copied to Drive (1.9 GB; it is in ~/capture and ~/Downloads).
