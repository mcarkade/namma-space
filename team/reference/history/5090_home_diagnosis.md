# Namma Space: find out why the home scene is wrong (RTX 5090, from 11 Nov)

Hand this to Claude Code on the Ubuntu laptop. Rules: no AI attribution in commits or files, nothing public, never commit photos, scenes or checkpoints. Commit only short reports, to `ubuntu`, under `reports/2026-11-home-diagnosis/`.

We qualified for Round 2. Before building Round 2 features, our own capture has to reconstruct as well as the Deep Blending house does.

## What we know

Run `home_photos` (640 iPhone photos, `~/namma/photos/home`, run folder `~/namma/work/runs/home_photos`):

- SfM looks fine on paper: 640/640 placed, one model, 0.93 px.
- The geometry is not: the model is about 40 m across (x from -37.9 to 2.1 m) for a home, camera heights have a standard deviation of 0.65 m, up was corrected by 7.5 degrees, and the walkable map has 4 layers in a single-storey home.
- Quality is bad on every view, not a few: held-out PSNR 6 to 22, median 16, over 80 views. Colour correction adds only 1.5 dB.
- The same code on Dr Johnson gives 28.55, with a training LR scale of 6.2 against 23.3 here.

Working theory: the camera layout is wrong. Exhaustive matching plus the global mapper can tie look-alike places together (same doors, tiles, cupboards) and fold or stretch the model while the reprojection error still looks low. Test this before touching training settings.

## Steps

Update first:

```bash
cd ~/namma/namma-space && git switch ubuntu && git fetch origin && git merge --no-edit origin/main
PY=~/namma/work/env/bin/python
```

### 1. Top-down picture of the existing run

Write a small script (keep it in `~/namma/work/scratch/`, not in the repo) that reads `~/namma/work/runs/home_photos/sfm/scene/sparse` with pycolmap. That model is already aligned: metres, +Y up.

Save one PNG, top-down (x against z):
- every camera centre as a dot coloured by photo order, with a short line for its viewing direction;
- the sparse points in light grey;
- a 1 m grid.

Also save a histogram of camera heights (y).

Then look at it and describe it in plain words. Does the camera path look like one walk through the home? Do rooms overlap each other, is part of the walk mirrored or far away, are there jumps between consecutive photos?

### 2. Same photos with sequential matching

This changes one thing only: how pairs are matched. Run it in a new folder so the old run stays intact.

```bash
R=~/namma/work/runs
mkdir -p $R/home_seq
ln -s $R/home_photos/frames $R/home_seq/frames
cp $R/home_photos/frames.json $R/home_seq/
$PY pipeline/sfm.py --images $R/home_seq/frames --work $R/home_seq/sfm
$PY pipeline/run.py --images ~/namma/photos/home --id home_seq --name "Home (sequential)" \
    --work $R/home_seq --camera-height 1.4 --steps 7000
```

`run.py` will skip frames and SfM because they already exist, then align, train 7,000 steps, build the map and export. Make the same two pictures from step 1 for `home_seq`.

If the vocab tree download fails, sfm.py falls back to fixed loop-closure pairs. That is fine; say which one ran.

### 3. If both layouts still look wrong

Try COLMAP's incremental mapper on the existing exhaustive database, poses only:

```bash
mkdir -p $R/home_inc
colmap mapper --database_path $R/home_photos/sfm/database.db \
    --image_path $R/home_photos/frames --output_path $R/home_inc
```

Use the same COLMAP binary the pipeline uses (`pipeline/common.py`, `colmap()`). That model is not aligned, so plot it in its own frame and judge only the shape of the path: one walk, no overlapping rooms.

## Send back

Commit to `ubuntu` under `reports/2026-11-home-diagnosis/`:
- `report.md`: a table with the existing run and `home_seq` side by side (placed, models, points, error, scale, camera-height spread, bounds, floors, nav layers, held-out PSNR/SSIM, minutes), and your plain description of each top-down picture;
- the top-down PNGs and height histograms, at most 1 MB each.

To Abhinav over WhatsApp or Drive, not git:
1. A zip of `~/namma/work/runs/home_photos` without `train/`, and the 640 photos, so he can check the alignment code on Windows.
2. Two distances measured with a tape in the home: one room's length wall to wall, and one doorway's width. Say which room and which door.
3. A rough floor-plan sketch on paper, photographed: rooms, doors, and where the walk started.

Keep both run folders on the laptop until Abhinav says they can go.
