# Namma Space: one model of both hostel floors (RTX 5090, updated 24 Nov)

Hand this to Claude Code on the RTX 5090 laptop (Windows, see `setup/windows.md`). Rules: no AI attribution in commits or files, nothing public, never commit photos, scenes or checkpoints. Work on the shared branch `round2` (see `team/README.md`); code changes and short reports are fine to commit there.

This replaces the 11 Nov version. It builds on `u_instinct11-findings/findings.md`: per-floor quality is good (23.27 and 25.96), but the joined floors sit 2.09 m apart where about 3.1 m is expected.

## Why

The two floors are nearly identical, and so are their stair landings. Any matching that lets a photo of one floor meet a photo of the other folds the building. Joining two finished models at the stairs avoids that, but the floor-to-floor height then depends on a fit over 42 photos.

Round 2 needs one building with both floors at their real heights and a route between them by the stairs. So: solve the cameras once for the whole building, with matching that only crosses floors through the stairs; then train one storey at a time in that shared frame.

## 1. Folders and matching

`--images` may hold subfolders, one per part of the walk, named in the order walked:

```
hostel/
  floor1/      photos on floor 1
  stairs1-2/   walked UP: starts 2 m before the bottom step on floor 1, ends 2 m past the top step on floor 2
  floor2/      photos on floor 2
  stairs2-1/   walked DOWN: starts on floor 2, ends on floor 1
```

A flat folder with no subfolders must behave exactly as today.

Pair rule:
- every photo with every other photo in its own folder;
- a stairs folder `stairsA-B`: its first half (by file order) with every photo of `floorA`, its second half with every photo of `floorB`;
- two stairs folders between the same two floors (`stairs1-2` and `stairs2-1`): every photo with every photo;
- nothing else. Floors are never matched with each other, and stairs between different floor pairs are never matched with each other.

Build the pair list and feed it to COLMAP with `matches_importer` (`sfm.py` already does this for loop pairs). Record each photo's folder in `frames.json`.

One model. Try the global mapper first, then the incremental mapper; say in the report which was used and why.

`run.py --check` with folders reports problems per folder: "floor2: photos 40 to 52 could not be placed".

Keep the code small and in the style of the pipeline. Add a short test for the pair rule: a flat folder gives all pairs; folders give the pairs above and no floor-to-floor pair.

## 2. Run it on the 640 photos

Sort them using the walk in the findings:

| Folder | Photos |
|---|---|
| `floor1/` | 1-195 and 576-640 |
| `stairs1-2/` | 196-240 |
| `floor2/` | 241-535 |
| `stairs2-1/` | 536-575 |

Look at the photos around each boundary and move the cut if the list is a few photos off. Run frames, sfm and align under the id `hostel`.

Stop here and check the geometry before training (section 4). If the building folds, or the floor-to-floor height is more than 5% from the measured value, report it and do not tune around it.

## 3. Train one storey at a time, then merge

From the one aligned model:
- storey 1: photos in `floor1/` plus both stairs folders;
- storey 2: photos in `floor2/` plus both stairs folders;
- each with the normal settings, 1.5M Gaussians, 30k steps.

Merge with the cut from `join_merge.py`: just under floor 2's slab, and at the half-landing inside the stairwell. No transform is needed, because both storeys are already in the same frame. Then `nav.py` and `export.py` on the merged scene.

If this proves awkward to wire into `run.py` in a day, a short script next to it is fine. Report the per-storey held-out scores and say how the stair seam looks when walked.

## 4. Measurements (someone at the hostel)

- corridor length on floor 1, wall to wall;
- width of one room door;
- floor-to-floor height: count the steps between the floors and measure the rise of one step.

Compare all three with the `hostel` model and put both columns in the report. If the scale is off, say what camera height would make it right.

## Done when

| Check | Target |
|---|---|
| Placed | at least 95% of each folder, one model |
| Storeys found by `align` | 2 |
| Floor-to-floor height | within 5% of measured |
| Corridor length, door width | within 3% of tape |
| Camera-height spread within each storey | under 0.15 m |
| Held-out PSNR at 30k, each storey | at least 23.3 and 26.0 (the per-floor results) |
| Training | finishes 30k steps without collapse |
| Walkable map | the stairs connect the storeys; no false floors |
| Viewer | you can walk from floor 1 up the stairs to floor 2 in `?scene=hostel`, by hand, the whole way |

Fallback, if the joint model cannot meet the geometry checks: keep the per-floor models joined at the stairs, and say what limits it.

## Send back

Commit to `round2` under `reports/2026-11-hostel/`:
- `report.md`: the table above with actual values, global against incremental mapper, tape against model, minutes per stage, and anything that failed;
- a top-down and a side-view picture of the camera path coloured by folder, each under 1 MB.

As release assets (see `team/README.md`), not git:
- today: release `scenes-floors-1113`, zips of the two per-floor scenes already built (their `viewer/public/scenes/<id>/` folders), so the viewer work can use them;
- when ready: release `scenes-hostel-v1`, a zip of `viewer/public/scenes/hostel/`.

Keep the run folders on the laptop.

## Timing

Today (24 Nov): first set up Windows (`setup/windows.md`) and run the sample check. Bring the 640 photos and the per-floor scenes over from the Ubuntu install. Share the per-floor scenes as release `scenes-floors-1113` and the 640 photos as `photos-hostel1`. Then sections 1 to 3 on the 640 photos. This does not need the new capture: the 640 photos are the test.

25 Nov: the new capture (`team/capture_25nov.md`) arrives in the same folder layout, about 1,000 photos with rooms. Run `--check` per folder at the hostel, then the same commands under the id `hostel2`.

Write what you did and what is next into `team/STATUS.md` every time you stop.
