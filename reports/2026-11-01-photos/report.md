# Photo run on the RTX 5090 (1 November): poses pass, training collapses

Input: 640 iPhone photos (4032x3024, all one orientation), `run.py --images ~/namma/photos/home --id home_photos --camera-height 1.4`, on `ubuntu` merged with `main` at b26223d.

| Stage | Result | Time |
|---|---|---|
| frames | 640 of 640 photos kept, none left out | 1.8 min |
| sfm (exhaustive) | 640/640 registered, 1 model, 53,798 points, 0.931 px, track length 6.15; no cameras removed as outliers | 16.0 min |
| align | scale 1.5813, up refined 7.5 deg, yaw 1.5 deg, 1 floor | 0.0 min |
| train | stopped: "Training collapsed at step 13,200: only 1.2% of Gaussians are visible" | about 13.5 min |

Camera poses pass the acceptance check (>= 0.95 registered, 1 model, < 1 px).

Visible fraction during training (full trend in `training_visible_trend.txt`): 64% at step 900, 44 to 53% while Gaussians grew, about 22% once the 1.5M cap was reached at step 7,900, then 19.7% (10,900), 15.6% (11,900), 7.9% (12,400), 2.8% (12,900), 1.2% (13,200). The loss spiked to 0.56 and 0.68 at steps 11,400 and 11,900, just before the fall. Peak GPU memory rose from 2.7 to 6.5 GiB during the collapse.

Stopped as the instructions say. Not retried; the trainer suggests a lower `--opacity-reg` (currently 0.001). The run folder `work/runs/home_photos` is kept, including `train/checkpoint.pt`.
