# Namma Space: 5090 laptop report (30-31 Oct 2026)

## Verdict
Setup and pipeline run end to end on the RTX 5090. The captured footage does **not** produce a usable scene: only 22.7% of frames get camera poses, the walk splits into 38 pieces, and the model trained on the largest piece is degenerate. The building needs to be re-filmed. Nothing here is fit to host.

## Setup (branch `ubuntu`)
Ubuntu 24.04, RTX 5090 Laptop 24 GB, driver 595.91. torch 2.8.0+cu128 CUDA True, gsplat 1.5.3, COLMAP 4.2.1 built with CUDA, viewer `npm test` 12/12.
Fixes in `setup/ubuntu.sh`: install CUDA 12.8 toolkit if nvcc is missing; `UV_SYSTEM_CERTS=1` (TLS-inspecting proxy broke uv); longer uv timeout and retries. Merged `main` (align fix) into `ubuntu`.

## Video
`IMG_2462.MOV`: h264, 3840x2160, 600/19 fps (31.6), bt709 (SDR, so HDR tone-mapping not exercised), 609.55 s, single clip. The SOP asks for 60 fps.

## Acceptance checks (full run, `--id home`, whole clip, default settings)
| Check | Result | Pass? |
|---|---|---|
| Poses | registered 415/1829 = **0.2269**; models **38**; mean reprojection 0.757 px; 8,025 points, mean track 9.31 | FAIL (needs >=0.95 and 1 model); only reprojection passes |
| Alignment | 1 floor at y=0 (349 cameras), scale 0.684, yaw -4.5 deg; floor plane disagreed with camera estimate by 15 deg; camera-height spread 0.636 m | Not trustworthy: built from one fragment, could not be checked in the viewer |
| Quality (52 held-out views) | PSNR **13.95** (16.19 colour-corrected), SSIM 0.848 (0.861), LPIPS 0.452 (0.411) | FAIL (expect PSNR 24-28). Renders are blurry smears next to sharp ground truth |
| Walkable map | 13.2 m2, 3 layers, a single corridor outline only | FAIL (no rooms, no stairs) |
| Viewer | `scene.spz` holds almost nothing, nothing meaningful to walk | FAIL / not testable |
| Size | `scene.spz` 20 KB (<= 80 MB) | Passes only because the scene is empty |

## Why it fails
Training itself is degenerate: of 1.5 M Gaussians the median opacity is ~0 (99th percentile 0.003), only 4,075 exceed 0.01, and positions spread +/-450 m. Nav and export filter by opacity, so they saw 415 Gaussians and wrote an empty scene. This is a consequence of the poses, not a nav/export bug.
The poses fail because the walk has stretches COLMAP cannot match across (evidence: consecutive-frame inlier counts are in the hundreds, then drop to 0 at specific spots):
- the camera fills the frame with a door or a blank white wall;
- the view jumps from a corridor into a room with no overlapping frames;
- glossy wooden floor with glare and a bare projector wall;
- blown-out corridor frames (exposure not locked); fast turns; only 31.6 fps.
Tried and did NOT help on the 40 s samples (all 46-48% placed): sequential overlap 30 and 60 with denser loop closure, lower SIFT peak threshold (0.004, 0.002), COLMAP's incremental mapper instead of the global one. So the match graph itself is disconnected.
Samples: first 0-40 s: 57/120 placed (47.5%), 2 pieces, align refused (no floor). Second, from 345 s (tilted down): 56/120 (46.7%), 7 pieces, align refused.
Full-video `--check` (coarse 1 fps / 960 px): 67/610 (11%), 34 pieces.
Caveat: because the input poses are bad, this run does not show whether the Linux training stack is healthy (the Windows run reached PSNR 30.3 on good data). Confirm by training on a re-filmed capture.

## Timings (full run)
frames 1.1 min, sfm 3.5 min, align 0.0, train 38.2 min (30,000 steps, 13.7 steps/s average, 1.5 M Gaussians), nav and export under 1 s each. Total 43 min.
Peak GPU memory: 17.1 GiB allocated, 20.7 GiB reserved of 24 GiB.

## Re-film guidance
Follow docs/capture_sop.html. Specifically: film at 60 fps; lock exposure; walk slowly; never let a door or blank wall fill the frame; keep overlapping views through every doorway (pause and look both ways); avoid long looks at glossy floors; do corridor and stairs links explicitly; end where you started. Re-run `--check` on site and do not leave until it reports PLACED for the whole walk.

## Not done
Viewer walk-through and fps (nothing to walk), multi-floor and stairs check, HDR path, and a healthy-data check of the Linux training stack.
