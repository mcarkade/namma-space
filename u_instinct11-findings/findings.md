# u_instinct11's findings: the hostel capture after the diagnosis (11 November)

These follow `reports/2026-11-home-diagnosis/` on the `ubuntu` branch. All runs used the 640 photos in `NammaPhotoCapture` (001 to 640, in filming order) on the RTX 5090 laptop. Held-out quality is the pipeline's own: 80 views, every 8th photo by name. The run folders, scenes and scripts are on the laptop, not in git.

## Summary

The capture covers two floors with the same layout. The whole-building runs fold the two floors onto one level, which is why quality stayed around PSNR 16. Reconstructing each floor on its own fixes most of it. At 30,000 steps, floor A reaches 23.27 and floor B 25.96 (27.25 with colour correction; Dr Johnson gets 28.55 with the same code). The two floors were then joined into one walkable scene, but the gap between them is too small (2.09 m), and the true scale still needs a tape measurement.

## 1. Training on the incremental layout did not fix quality

Training used the incremental-mapper layout from the diagnosis (638 of 640 photos placed) with the same 7,000-step settings.

| | existing (global) | sequential | incremental |
|---|---|---|---|
| Held-out PSNR / SSIM / LPIPS | 15.76 / 0.758 / 0.671 | 19.30 / 0.797 / 0.605 | 16.06 / 0.770 / 0.667 |
| Scale to metres | 1.581 | 0.900 | 1.768 |
| Nav | 4 layers, 93.8 m2 | 4 layers, 40.6 m2 | 4 layers, 77.3 m2 |

The incremental layout is flat and continuous, but it trains no better than the global one. So the diagnosis theory that a few misplaced photos were poisoning training was not supported. Picture: `inc_aligned_topdown.png`.

## 2. The capture is two floors, and the models stack them

The walk, from the capture sketch (top views of both floors and a side view) and a contact sheet of every 20th photo:

| Photos | Where |
|---|---|
| 1-24 | Floor A corridor (doors on one side) |
| 25-195 | Floor A common room (table-tennis table, benches) |
| 196-240 | Stairs up: flight, half-landing with a window (about 214-222), flight, floor B landing |
| 241-280 | Floor B corridor |
| 281-450 | Floor B common room (benches, no table) |
| 451-535 | Floor B corridor (metal grille door around 481-501) |
| 536-575 | Stairs down, same stairwell |
| 576-640 | Floor A corridor back to the start |

The two floors share a layout but not their furniture: only floor A's common room has the table-tennis table.

Median camera height per stretch, in each aligned model:

| Stretch | existing | sequential | incremental |
|---|---|---|---|
| Floor A common room (25-195) | 1.40 m | 0.81 m | 1.37 m |
| Floor B common room (281-450) | 1.45 m | 2.31 m | 1.44 m |

In the existing and incremental models, both common rooms sit at the same height and the same place: the second floor is stacked on the first. That is the "loop around a block" in the diagnosis pictures, and it explains why alignment found one floor. The sequential model separates them, but by only 1.5 m. Training on a stacked model paints two different rooms onto the same surfaces.

## 3. Reconstructing each floor separately

The photo sets were split at the stairs, with the stair photos in both sets so the floors can be joined afterwards:

- Floor A: photos 1-226 and 540-640 (327 photos)
- Floor B: photos 206-560 (355 photos)

Each set ran the normal pipeline (exhaustive matching, global mapper, align at 1.4 m camera height).

| | floor A, 7k | floor A, 30k | floor B, 7k | floor B, 30k |
|---|---|---|---|---|
| Placed | 327/327 | | 355/355 | |
| Reprojection error | 0.805 px | | 0.871 px | |
| Held-out PSNR | 20.47 | **23.27** | 22.94 | **25.96** |
| SSIM / LPIPS | 0.808 / 0.568 | 0.851 / 0.428 | 0.840 / 0.529 | 0.880 / 0.394 |
| PSNR with colour correction | 21.45 | 24.66 | 23.84 | 27.25 |
| Visible at the end | 49.4% | 52.8% | 50.6% | 56.5% |
| Nav | 3 layers, 78.8 m2 | 2 layers, 81.0 m2 | 3 layers, 68.6 m2 | 3 layers, 73.2 m2 |

The 640-photo run collapsed at 30,000 steps; both floors trained cleanly at that length. Floor B has no jumps between consecutive photos (largest step 0.79 m). Floor A's one large step (40 m) is between photos 226 and 540, which are not neighbours in the walk. Floor A is still about 40 m long, so its scale is unconfirmed. Pictures: `fa_topdown.png`, `fb_topdown.png`.

## 4. Joining the floors into one scene

1. The 42 stair photos in both sets (206-226 and 540-560) give a yaw, scale and shift that puts floor B into floor A's frame. Scale is 1.044, median error 0.13 m, worst 0.36 m, and the two stair passages agree in height to within 0.04 m.
2. Floor B's splats were moved into floor A's frame: positions, sizes, orientations, and the view-dependent colour rotated to match. The colour rotation was checked against gsplat's own basis, with an error of 3e-7.
3. Each floor keeps its own side of a cut just under floor B's floor. Inside the stairwell the cut is at the half-landing, so each flight comes from the floor that photographed it.
4. Walkable map and export ran on the merged splats.

Result:
- 2.37 M splats (1.01 M from A, 1.36 M from B); after export, 1.66 M at full colour detail and 39.4 MB.
- Walkable area 101.8 m2 in 3 layers, and the stairs connect the floors.
- Floors at y = 0 and y = 2.09 m.
- The scene loads in the viewer and the corridor reads correctly. Only the first part of the tour was watched; the stairs were not walked by hand. Picture: `joined_nav_preview.png`.

Known problems:
- **The floors are too close together.** The stairs in the model rise about 2.1 m, but both floors' rooms are about 2.8 m tall (99th percentile of sparse points), so the real floor-to-floor height is probably about 3.1 m. The 2.09 m was kept so the stair path connects; as a result, floor A's ceiling above about 2 m is cut off.
- **Scale is assumed** from the 1.4 m camera height. The long corridor comes out about 45 m. One tape measurement (a room, a corridor or the floor-to-floor height) would settle it.
- The quality of the merged scene was not measured. The per-floor numbers are the evidence; the stair seam is the most likely visible defect.

## Next

- Measure one room, one corridor and the floor-to-floor height (or count the stair steps) to fix both the scale and the 2.09 m gap.
- For future captures of repeated floors, reconstruct per floor and join at the stairs, rather than solving the whole building in one go. Take extra photos on the stairs and landings, since they are the only link between floors.

## Scripts

`scripts/` holds the helpers used above. They expect the laptop layout (`~/namma/namma-space`, `~/namma/work/runs`, photos in `~/Downloads/NammaPhotoCapture`) and the pipeline's Python environment; the plots used a separate venv with matplotlib.

| Script | Does |
|---|---|
| `export_model.py` | COLMAP model to an .npz of camera centres, view directions and points |
| `plot_model.py`, `side_view.py` | top-down picture, height histogram and stats; side view |
| `seg.py` | camera height and position per stretch of the walk |
| `sheet.py` | numbered contact sheet of photos (output stays local: it contains the photos) |
| `prep_inc.py` | turns an existing COLMAP model into a run folder the pipeline can align and train |
| `run_seq.sh`, `run_floors.sh`, `run_floors_full.sh` | the sequential run and the two per-floor runs (7k, then 30k) |
| `join_fit.py`, `join_prof.py`, `join_ceil.py` | floor B to floor A transform from shared photos; stair height profile; room floor and ceiling heights |
| `join_merge.py` | merges the two trained floors into one scene folder, then `pipeline/nav.py` and `pipeline/export.py` run on it |
