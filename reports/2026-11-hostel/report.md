# Hostel, both floors in one model (RTX 5090 laptop, WSL2, 24 Nov)

640 photos from `photos-hostel1`, sorted into `floor1/` (photos 1-195 and 576-640, 260), `stairs1-2/` (196-240, 45), `floor2/` (241-535, 295) and `stairs2-1/` (536-575, 40). Run id `hostel`, camera height assumed 1.4 m. Every number below is in a file in this folder.

## Result in one paragraph

Folder matching fixes the geometry: all 640 photos in one model, two flat storeys 2.78 m apart, both stair walks on the same dog-leg (`walk_side.png`, `walk_topdown.png`). Training each storey alone gives the per-floor quality back on floor photos (23.29 and 26.21). Merging the two storeys with a height cut does not work for this building: it costs 4.7 and 5.3 dB on floor photos, and no cut height or stairwell rule I tried gets it back (`merge_tests.txt`). Training the whole building as one model (3M Gaussians) loses less (floor1 20.93, floor2 22.00) but is still below the storeys alone. The release ships the joint model as `hostel` and each storey as its own scene in the same frame, so the viewer can show the storey the walker is on.

## Done when

| Check | Target | Actual | |
|---|---|---|---|
| Placed | at least 95% of each folder, one model | 260/260, 45/45, 295/295, 40/40, one model (`sfm_report.json`, `walk.json`) | met |
| Storeys found by `align` | 2 | 2, at 0.0 and 2.781 m (`alignment.json`) | met |
| Floor-to-floor height | within 5% of measured | 2.781 m from the floor levels, 2.805 m from camera medians; tape on 25 Nov | open |
| Corridor length, door width | within 3% of tape | tape on 25 Nov | open |
| Camera-height spread within each storey | under 0.15 m | std 0.022 m on both floors; 10-90% range 0.061 m and 0.058 m (`walk.json`) | met |
| Held-out PSNR at 30k, each storey | at least 23.3 and 26.0 | storey alone: 23.18 and 25.70 on all held-out views; 23.29 and 26.21 on floor views only (`heldout_by_folder.json`). In the shipped joint model: floor1 20.93, floor2 22.00 (`joint_metrics.json`) | storeys alone: met on floor views; one model: not met |
| Training | 30k steps without collapse | both storeys and the joint run finished 30k steps | met |
| Walkable map | stairs connect the storeys; no false floors | from the spawn point a walker reaches both floors with the viewer's own collision (`NavGrid.move`, 0.2 m body): 53.6 and 56.5 m2 of floor; a body fits at 637 of the 640 photo positions (the other 3 within 15 cm); stuck on 0.72 m2 of first floor, all over the stairwell, none on a walked path. Raised false floors: 0.76 m2, at the stairwell (`walkcheck.json`, `tourwalk.json`) | met |
| Viewer | walk floor 1 to floor 2 by hand in `?scene=hostel` | Abhinav's side, 24 Nov: scripted walk from the entrance to the first floor, 36.7 m in 28 s, after a fix in `viewer/src/nav.js` (`team/STATUS.md`) | met |

## Mapper: global against incremental

Both on the same folder-matched database (102,441 pairs).

| | global (shipped) | incremental |
|---|---|---|
| Placed | 640/640 | 638/640 (photos 579 and 629 missing, `p_00578`, `p_00628`) |
| Points | 51,976 | 64,099 |
| Mean reprojection error | 0.839 px | 0.783 px |
| Storeys found | 2, at 0.0 and 2.781 m | 2, at 0.0 and 2.757 m |
| Floor-to-floor, camera medians | 2.805 m | 2.787 m |
| Shape | two flat storeys, one dog-leg | the same (`incremental/walk_side.png`) |
| Minutes | 6.5 | 10.5 (the joint training was using the machine) |

The two agree on the building to 2.4 cm in floor-to-floor height. Global is kept because it places every photo. The same two photos (579, 629) are the ones the incremental mapper dropped on the 11 Nov home run too.

For the record, `incremental_old_pairs/` is the incremental mapper on the first folder rule (stairs matched every-with-every) and the old align: still folded (floors 1.07 m apart by camera medians, stairs1-2 going down). That rule matched the floor 2 landing to the floor 1 landing; the rule in `pipeline/folders.py` now keeps each stair half with its own floor.

## Tape against model

| | Tape | Model |
|---|---|---|
| Floor-to-floor | to measure 25 Nov (count steps × rise of one) | 2.781 m |
| Corridor length, floor 1, wall to wall | to measure 25 Nov | to read off once the walls are picked |
| Door width | to measure 25 Nov | to read off |

Scale comes only from the assumed 1.4 m camera height. The model's numbers scale with it: if the phone was held at 1.55 m, floor-to-floor becomes 3.08 m. The tape decides it.

## Per storey, then merged

Each storey trained on its floor folder plus both stair folders, in the shared frame, 1.5M Gaussians, 30k steps, full resolution (`storeys.py split`, then `train.py`).

| | storey 1 | storey 2 |
|---|---|---|
| Training photos / held out | 301 / 44 | 332 / 48 |
| Held-out PSNR, all views | 23.18 | 25.70 |
| on floor views | 23.29 (34) | 26.21 (37) |
| on stairs views | 22.30 (5), 23.37 (5) | 23.43 (6), 24.62 (5) |
| Steps per second | 15.8 | 16.7 |
| Peak GPU memory | 2.7 GiB | 2.7 GiB |

Merge as planned: storey 1 below 12 cm under floor 2, storey 2 above; inside the stairwell (stair cameras' hull plus 1.2 m) cut at the half-landing. Held-out PSNR on floor views fell to 18.57 (storey 1) and 20.93 (storey 2) (`merged_metrics.json`, `merge_tests.txt`). Why:

- Each floor's photos see past their own slab: across the courtyard loop, down the stairwell, out of windows. Cutting storey 1 alone at the slab drops its floor views from 23.29 to 17.97; floor 2 views drop from 26.21 to 22.43 the same way. What they lose is replaced by the other storey's version, which was trained from the other floor and looks wrong from here.
- The slab in the model is thin: floor 1's ceiling Gaussians sit at 2.6 to 2.8 m and floor 2's floor at 2.6 to 3.0 m, so there is no clean plane between them. Moving the cut from 12 cm below to 30 cm above floor 2 changes floor views by under 1 dB.
- The stairwell area as planned contains up to 45 floor-1 and 66 floor-2 camera positions (the landings are corridor). Shrinking it to the flights only helps storey 1 (to 21.78) and not storey 2 (20.56).

Stairs-view scores of any model that contains both storeys are not clean: a held-out stairs photo of one storey is a training photo of the other.

## One model of the whole building

All 640 photos, 3M Gaussians, 30k steps (`joint_metrics.json`). Held-out PSNR 21.56 on 80 views: floor1 20.93 (33), floor2 22.00 (37), stairs 21.22 and 22.78. On the 25 floor-1 photos held out by both this run and storey 1, the joint model scores 22.59 against 25.23 (`joint_vs_storey.json`); no floor-2 photo is held out by both. 10.9 steps/s, 46 min, peak 4.6 GiB. Better than the merge on both floors, below the storeys alone. Not tried: a joint run with a larger cap, or a short joint fine-tune starting from the two storeys.

## What is released

`scenes-hostel-v3` (25 Nov, replaces v2), unzip into `viewer/public/scenes/`:
- `hostel`: the joint model, 41.3 MB SPZ, 1,682,815 splats after the export's opacity filter;
- `hostel-storeys`: each storey alone, `storey1.spz` and `storey2.spz` (23.9 and 25.5 MB), listed as `storeySplats` in the manifest, so the viewer shows the storey the walker is on. Made with `export.py --storey-splats`.

Both have the same frame, the same `nav.bin` (from the joint model) and the same `tour.json`. v3 differs from v2 only in `nav.bin` (blocked specks opened) and `tour.json` (lighter smoothing); the splats are the same files.

## Walking map

`pipeline/walkcheck.mjs` floods the exported map from the spawn point twice: from cell to cell within the step limits (as the router does), and with the viewer's own `NavGrid.move` (0.2 m body, sliding). A stuck spot is a place where the body fits, which the first fill reaches and the walker does not.

| | v1 nav | v2 nav | v3 nav |
|---|---|---|---|
| Ground floor: walkable / body fits / walker reaches, m2 | 80.6 / 43.8 / 47.0 | 87.4 / 47.2 / 50.9 | 87.6 / 49.4 / 53.6 |
| First floor, same | 84.9 / 47.7 / 51.1 | 93.6 / 50.3 / 54.7 | 93.8 / 52.5 / 56.5 |
| Stuck on a floor level, m2 | 0.13 | 0.15 | 0.72 |
| Stuck on raised patches between floors, m2 | 12.05 | 1.49 | 0.76 |
| Photo positions where a 0.2 m body fits (of 640) | 634, 1 more within 15 cm | 637, 3 within 15 cm | 637, 3 within 15 cm |

(`walkcheck_v1.json`, `walkcheck.json` for v3, `tourwalk.json`; v2's walk check was in the 24 Nov version of this report. "Body fits" is under the walkable area because a 0.2 m body keeps 0.2 m off every wall; the walker reaches a little more because sliding gets its centre into cells whose own centre is too close to a wall.)

What changed in `nav.py`:
1. v2: the v1 map had raised false floors 0.5-0.7 m above floor 1 (and about 0.4 m above floor 2) down the middle of the corridors, 12 m2 in all. The corridor floor is bare (no Gaussians at all from 0 to 1.4 m there), so the fill's rule "no floor evidence next to the path: keep the current height" carried one floater's height along the whole corridor as a second surface. That rule now applies only at a storey's floor level; stairs come from the walked path itself.
2. v2: a photo taken within 10 cm of a storey floor seeds that floor where its floor evidence is thin, rather than the densest surface up to 0.8 m higher.
3. v2: one-cell pits on stairs (a tread cell that reads the floor below, where Abhinav's walker stuck) are raised to the step around them: 85 cells. A cell counts only if 5 of its 8 neighbours and half of the 24 around it are more than 10 cm higher (test on Abhinav's stair-foot patch in `pipeline/test_nav_seeds.py`).
4. v3: open floor was dotted with blocked specks of one to a few 5 cm cells, each under a floater between ankle and head height: invisible posts the walker bumps into. Specks of up to 4 cells with flat walkable floor all around are now opened (189 cells). Bigger blocks, and specks touching a wall or a step, stay.

The stuck area on the first floor grew from 0.15 to 0.72 m2 in v3: patches of first floor over the stairwell (x 2.8 to 4.3, z -19 to -21, around the spot Abhinav found) that the cell fill reaches and a body cannot. No photo was taken there, so no visitor path goes through them.

### The hands-free tour (`?tour=1`)

`tour.json` is the photo path, smoothed. Following v2's tour with `NavGrid.move` as the viewer does, the walker jammed at doorways and turns and lost the path for good, ending 16.9 m from its end: the path was smoothed over 6 photos (photos are 0.46 m apart, median), which cuts the corners. v3 smooths positions over 2 photos (the view direction still over 9): a body fits on 97% of the tour points (75% before), the walker is never more than 0.77 m behind and ends 2 cm from the end (`tourwalk.json`, `browser_check.json`).

### In the browser (25 Nov, dev server, this laptop)

`?scene=hostel-storeys&debug=1` loads both storey models (49.4 MB) and starts at the spawn on the ground floor with storey model 1. Following the whole tour path with the viewer's own floor logic, the floor label changed exactly twice: to the first floor at foot height 1.96 m going up, back to the ground floor at 0.83 m coming down (`browser_check.json`). The browser pane here renders on the laptop's Intel integrated GPU: the viewer set itself to its low quality (render scale 0.75, 768 x 576 window) and showed about 31 fps. That is one reading in a small window, not the 1080p test; the frame rate test is still open (`browser_check.json`).

## Minutes per stage (`times.txt`)

| Stage | Minutes |
|---|---|
| frames | 1.9 |
| SfM (folder matching, global mapper) | 6.5 |
| align | 0.03 |
| split | 0.02 |
| train storey 1, storey 2 | 32.0, 30.4 |
| merge | 0.02 |
| nav + export | 0.2 |
| train whole building (3M) | 46.4 |
| nav + export (joint) | 0.2 |

## What failed on the way, and the fixes (all in `pipeline/`)

1. The first folder rule matched stair photos every-with-every; the floor 2 landing matched the floor 1 landing and the model folded (floor 2 nearly on top of floor 1; that run was overwritten, so no file). Now each half of a stairs folder belongs to its own floor (`folders.py`, `test_folders.py`).
2. `align` found one storey, then tilted the model 3.7 degrees, then measured floor 2's cameras down to floor 1. Up and the storey levels now come from the floor folders, each camera measured only to points its own folder sees (`align.py`).
3. The merge used camera medians for the levels (−0.04 and 2.77 m) while the manifest used align's (0 and 2.781 m); it now uses align's (`storeys.py`).
4. The merge itself: above. `storeys.py eval` now scores any merge on each storey's held-out views, so this is measurable next time.

## Not done / next

- Tape measurements and the two "open" rows: 25 Nov.
- Frame rate at 1080p (6 GB laptop GPU and integrated graphics), first-view time over the network.
- `hostel2` from the 25 Nov capture: same commands; train storeys and the joint model, compare on floor views as here; export `hostel2` (joint) and `hostel2-storeys` (`--storey-splats`); `walkcheck.mjs` on both.
