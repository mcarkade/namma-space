# Retrain to 7,000 steps (1 November)

`run.py --images ~/namma/photos/home --id home_photos --name "Our home" --camera-height 1.4 --redo train --steps 7000`. Frames, SfM and alignment were reused (640/640 placed, 0.931 px). Training started fresh from the SfM points.

| | |
|---|---|
| Training | 7,000 steps, healthy throughout (39% visible near the end); about 5 min |
| Gaussians | 1,221,255 trained; 655,271 kept in the export |
| Held-out (80 views), neutral | PSNR 15.76, SSIM 0.758, LPIPS 0.671 |
| Held-out, affine colour-corrected | PSNR 17.26, SSIM 0.779, LPIPS 0.657 |
| Walkable map | 93.8 m2 in 4 layers, floor 13 cm from the expected camera height minus 1.4 m |
| scene.spz | 13.3 MB (limit 80 MB) |
| Total | 6 min |

PSNR is well below the 24 to 28 expected for indoor capture. Four nav layers for one floor suggest false floors. Not yet checked in the viewer.

The scene, comparisons and this metrics file are zipped on Drive as `home_photos_scene_7k.zip`. The scene itself is not committed.
