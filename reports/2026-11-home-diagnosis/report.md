# Why the home scene is wrong: camera layout test (RTX 5090, 11 November)

Photo numbers below are the numbers in `NammaPhotoCapture` (001 to 640, filming order). COLMAP frame `p_00NNN` is photo NNN+1. Pictures were drawn from the saved COLMAP models with pycolmap and matplotlib; the scripts are in `~/namma/work/scratch/` on the laptop and are not in the repo.

## What the photos show

I looked at 12 of the 640 photos. This is not a house. It is a building with long corridors lined with near-identical doors, a hall with benches, and staircases (for example photos 200, 530 and 552). Long, repetitive, glossy-floored corridors are the case where look-alike places get tied together.

## Result in one paragraph

The camera layout is not stable: the matching strategy alone changes the model's scale by 1.75 times and its length by 1.7 times, and the exhaustive global model puts photos that matched each other 3 to 39 m apart. A tape measurement is needed to say which layout is true; I can not decide it from the photos. What the evidence does support: (1) the global model has gross jumps at two weak links (photos 579/580 with 0 matches, and 628/629), and (2) COLMAP's incremental mapper on the same database gives one continuous, flat, vertically closed path with those two photos left out. Nobody has trained on the incremental model yet, so whether that fixes quality is untested.

## Table

| | `home_photos`: exhaustive + global mapper (existing) | `home_seq`: sequential + vocab-tree loop closure | `home_inc`: incremental mapper on the exhaustive database |
|---|---|---|---|
| Placed | 640/640 | 640/640 | 638/640 (photos 579 and 629 missing) |
| Models | 1 | 1 | 1 |
| Points | 53,798 | 44,795 | 64,076 |
| Mean reprojection error | 0.931 px | 0.865 px | 0.784 px |
| Scale to metres (align) | 1.581 | 0.900 | not aligned |
| Camera-height spread (`alignment.json`) | 0.647 m | 0.675 m | not aligned |
| Std of camera-centre height (my plot) | 0.45 m | 0.72 m | 0.23 model units |
| Bounds from `alignment.json` (m) | x -37.9..2.1, y -0.7..3.2, z -10.0..3.1 | x -2.7..4.1, y -0.5..3.0, z -21.4..1.3 | not aligned |
| Longest side of the camera path | about 38 m | about 22 m | about 14 model units |
| Median step between consecutive photos | 0.44 m | 0.24 m | 0.245 units |
| Consecutive steps over 2 m (largest) | 5 (38.9 m) | 2 (21.4 m) | 3 over 2 units (2.5 units, about 10 times the median) |
| Floors | 1 | 1 | not aligned |
| Walkable map | 4 layers, 93.8 m2 | 4 layers, 40.6 m2 | not run |
| Held-out PSNR / SSIM (80 views, 7,000 steps) | 15.76 / 0.758 (per view 6.4 to 21.7, median 16.2) | 19.30 / 0.797 (per view 7.5 to 25.1, median 19.9) | not trained |
| Minutes | frames 1.8, SfM 16.0, train 5.4 | SfM 3.7, train 5.0 | mapper 4.1 (poses only) |

Notes:
- Loop closure in `home_seq` used the vocabulary tree (image retrieval); the download worked, the fixed-pair fallback did not run.
- The doc's numbers (about 40 m across, height spread 0.65) are the `alignment.json` values in the first column. My own numbers from camera centres are slightly smaller (x from -36.8 to 1.5 m, height std 0.45 m); both are in `home_photos_stats.json`.
- The `_m` fields in `home_inc_stats.json` are model units, not metres.
- The up direction for `home_inc` is a guess (the least-spread direction of the camera centres), so judge only the shape. Scale is arbitrary.

## What each picture shows

**`home_photos_topdown.png`, existing run.** Two parts. About 440 photos (25 to 460, in blue to yellow) walk a loop around a block roughly 9 m by 5 m, plus a side branch. About 130 other photos (1 to 24, 461 to 525 and 603 to 640) are strung out along one dead-straight line that is 38 m long and cuts through the block area. It does not read as one walk: the line is the same corridor walked several times, but it is stretched, and photos 629 to 640 sit 38 m away from photo 628. One photo floats alone in the middle. Five consecutive photos are placed 3.2, 6.1, 7.1, 8.9 and 38.9 m apart, when a normal step is 0.44 m. Four of those pairs have real matches (216, 162, 119 and 48 inlier matches, against about 291 for ordinary neighbours), so the matches and the placement disagree. Photos 579 and 580 have 0 matches: a true break in the match graph.

**`home_photos_side.png` and `_heights.png`.** Almost everything is at one level (1.4 to 2.0 m). There are two 2 m excursions that match the two staircases: down at photos 200 to 230, up at photos 552 to 579. The outliers in the histogram are those stairs.

**`home_seq_topdown.png`.** Much more believable: one long corridor running about 22 m, a loop around a central block about 2 m by 4 m, and a side branch. The corridor is walked several times along one line, nothing is mirrored. Remaining defects: the last 12 photos (629 to 640) are placed back at the start of the corridor, 21.4 m from photo 628 (47 matches), and photos 579 to 580 jump 4.9 m. The block is about 4 times narrower than in the existing run.

**`home_seq_side.png`.** Wrong vertically. The same loop is at 0.8 m for photos 25 to 200 and at 2.3 m for photos 301 to 460: the loop does not close. The corridor also climbs about 1.5 m over its 20 m length, which is a tilt (align corrected up by 5.0 degrees). Camera height spread is 0.675 m.

**`home_inc_topdown.png`.** The same shape as the existing run: a loop around a block, a long line, a side branch. The line passes just beside the loop instead of through it. It is one continuous path: no step is more than about 10 times the median. The two photos it dropped, 579 and 629, are exactly the two weak links where the other models jump.

**`home_inc_side.png`.** Flat. Both passes of the loop are at the same height, and the only vertical excursions are the two staircases. Three steps of 8 to 10 times the median remain (photos 239/240, 250/251, 551/552), all in the stair ranges; I did not check whether they are real fast movement.

## What this means

1. The working theory in the doc is partly supported. The layout depends on which image pairs are matched, so some poses are wrong in at least one model. In the exhaustive global model the wrong parts are specific, not general: a few weak links between photo runs.
2. The two models built from the exhaustive database (global and incremental) agree on the overall shape, and incremental removes the jumps. The sequential model disagrees with both on scale, loop width and vertical closure. Agreement is not proof: both share the same matches, and look-alike corridors could affect both the same way.
3. Quality is bad for the existing run, but the damage need not come from the whole layout: if even a few dozen photos are far out of place, they poison training. This is plausible, not tested.

## Not done / next

- Training on the incremental model: not done (it needs an aligned scene made from `home_inc`). It is the cleanest test of whether the layout is why PSNR is 16. About 15 minutes of work plus 5 minutes of training.
- Alignment on `home_inc` and the nav map: not done.
- The send-back items for Abhinav over Drive or WhatsApp: not done. They are the zip of `home_photos` without `train/`, the 640 photos, two tape measurements (one room length, one door width) and a photographed floor-plan sketch. The tape measurements and sketch need someone at the building. The tape measurements are what decides between the 38 m and 22 m layouts.
- Both run folders (`home_photos`, `home_seq`), `home_inc` and the pycolmap models are kept on the laptop.
