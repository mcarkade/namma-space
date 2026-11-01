# End-to-end test on a public house dataset (1 November)

Input: the 263 photos of the Deep Blending "Dr Johnson" house (several rooms; Hedman et al. 2018), images only, 1332 x 876. Command, on an RTX 4050 laptop GPU (6 GB):

```
python pipeline/run.py --images drjohnson/images --id drjohnson --name "Dr Johnson house" --cap-max 1000000 --patch-size 0
```

## Results

| | Ours | Published 3DGS |
|---|---|---|
| Photos placed, models | 262 of 263, one model | - |
| Held-out PSNR / SSIM (every 8th photo, 33 views) | 28.55 / 0.884 | 28.77 / 0.899 |
| Gaussians | 1.0 million (6 GB GPU) | about 2.7 million (676 MB) |
| Time | 52 min training on the RTX 4050 | - |
| Scene | 21.9 MB SPZ, 946,522 splats; walkable map 27.6 m2 | - |
| Browser (RTX 4050 laptop, 1280 x 720) | 144 fps; walk, wall sliding, map, pause, phone layout and tour checks pass | - |

LPIPS (AlexNet) 0.189. Published 3DGS reports VGG LPIPS, so the two are not comparable.

`heldout_view.jpg`: held-out photo, our render, our render with its colours fitted to the photo. `viewer.jpg`: the scene in the browser viewer.

## What this run found

The first attempt collapsed: the share of Gaussians above opacity 0.05 fell from 84% to 2% by step 2,600. A few photos had been placed 80 to 180 units from a house about 8 units across. The trainer sets its position learning rate from the camera spread, so it was about 35 times too high. `sfm.py` now removes cameras far from all others (third-nearest camera more than 20 times the median distance away; healthy captures stay under 5). With exhaustive matching, this run had no such cameras, and 72% of Gaussians stayed visible at step 2,700.

Exhaustive matching against sequential matching on the same 263 photos: both placed 262. Exhaustive gave 54k points at 0.58 px reprojection error, sequential 34k at 0.92 px, with six misplaced cameras.

A bilateral grid (a per-photo colour correction learned during training) lowered the quality the viewer shows: after 7,000 steps at half resolution, held-out PSNR was 24.35 with it and 27.62 without. With the grid on, the full run scored 26.60 / 0.871; it is now off by default (`--grid` turns it on).

The incremental COLMAP mapper crashed on this Windows build (exit 0xC0000409) and was not used.

Not tested here: our own capture procedure (the dataset was photographed by others), stairs, and the RTX 5090.
