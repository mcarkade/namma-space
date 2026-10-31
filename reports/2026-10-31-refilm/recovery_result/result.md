# Recovery run on the saved 56% reconstruction (home2_partial)

Followed `recovery.md`: reused `home2_check/sfm/scene` (log says `sfm: already done`), aligned, trained 30,000 steps, cap 1.5M, data factor 1, then nav and export.

| | |
|---|---|
| Training images / held-out | 1,371 / 196 |
| SfM points | 65,975 |
| Align | scale 1.067, yaw 29.5 deg, 1 floor |
| Train time | 18.6 min, peak 10.99 GiB allocated, 12.32 GiB reserved |
| Held-out PSNR / SSIM / LPIPS (neutral) | 14.07 / 0.785 / 0.570 |
| Held-out PSNR / SSIM / LPIPS (affine corrected) | 15.92 / 0.803 / 0.565 |
| nav | "0 Gaussians", walkable 63.3 m2 (from camera path only) |
| scene.spz | 0.0 MB (31 bytes): empty |

## The trainer diverged, not the data

Read from `train/point_cloud.ply` after training:

- 1,500,000 Gaussians, but only 0.17% have opacity above 0.5 and 0.48% above 0.05. Median opacity is 0.
- Position extent is 3.3e6 x 1.7e6 x 1.2e7 scene units, for a scene a few tens of units across.
- Scales run from 1e-10 to 3,276.
- No NaNs, and the logged loss stayed finite (about 0.05 to 0.10).

The earlier fragment run (415 frames) collapsed the same way. This input is much larger and better connected, so the footage is not the main cause. Scene LR scale was 19.22. Not yet isolated: whether this is the trainer on a large-scale scene (position noise, scale growth of zero-opacity Gaussians) or gsplat 1.5.3 on sm_120 / torch 2.8. The Windows RTX 4050 run on a small room trained fine, so a short run on that room here would separate the two.

Not done: no viewer check (the scene is empty), no further trainer changes.
