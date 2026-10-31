# Empty recovery export: diagnosis and bounded verification

## What failed

`recovery_result/` records a finished 30,000-step run whose geometry is unusable. Its PLY positions span millions of scene units, median opacity is zero, navigation accepts zero Gaussians, and the SPZ contains zero splats. Neutral held-out PSNR is 14.07. This is not a deployable result. The navigation area generated from the camera path is not evidence of reconstructed floors or walls.

The retained model's reported reprojection error does not prove that all poses are correct. The failed run also does not establish a CUDA hardware defect. Both claims need separate evidence.

## Confirmed code defects

1. Full-frame training applied opacity and size penalties to every Gaussian, including those outside the current camera view. The earlier visibility fix covered crops only. A full image of a corridor or room still cannot see the rest of a building. Adam kept applying the global opacity penalty without image evidence from those other regions.
2. The exporter accepted and published a zero-splat SPZ as a successful stage. Its previous size gate only checked that the file was small enough.

The first defect was reproduced using the real training loop and gsplat rasterizer, with one cluster in view and another outside the camera frustum. After 100 steps, the unseen cluster's opacity fell from 0.5 to 0.03557085. With visibility-based penalties for full frames as well as crops, it stays at 0.5. Empty visibility sets contribute zero regularization instead of NaN. Existing Adam momentum can still update a previously visible Gaussian; the test isolates the unwanted gradient applied to never-seen geometry.

This proves the visibility defect. It does not establish that this defect alone caused every symptom in the remote building run, or that the new code can already reconstruct the whole building. Million-unit drift still needs to be checked on the actual saved scene.

The exporter now reads the SPZ's retained point count and fails if it is zero, before writing the output or publishing its manifest/index. A real Spark regression verifies that a fully clipped export fails without replacing a previously valid SPZ. No thresholds were weakened to accept the failed scene.

## Local verification

- Four CUDA regression scenarios pass: full frames, crops, memory recomputation and an empty camera view. They execute the actual renderer, optimizers, training loop and checkpoint save. Command: `python -m unittest pipeline.test_train_visibility -v`.
- The real encoder's empty-export regression passes. Command: `node --test pipeline/test_spz.mjs`.
- A fresh 2,000-step classroom run completed with full frames, data factor 2 and the 30,000-step schedule. It produced 14,985 Gaussians; neutral held-out PSNR 23.5803 and SSIM 0.9041 over 14 views. LPIPS was disabled for this short check. Comparison renders were inspected. Export retained 10,169 splats. Working evidence is at `../work/scratch/visibility_photo_smoke/` on Abhinav's laptop. Retire that smoke output after verification on the building scene; retain the test results and this note.
- This is an early photographic smoke check on the RTX 4050, not a new 30,000-step acceptance result, an RTX 5090 test, or validation of the failed building dataset. The working public classroom was not replaced.

## Next action on the RTX 5090

Keep `home2_check`, the aligned `home2_recovery/sfm/scene`, and the failed training output unchanged. The failed checkpoint is diagnostic evidence; do not resume it as the candidate for this fix. Do not repeat SfM or re-film for this experiment.

Update the existing checkout with `main`, preserving any local edits. Then run the regressions using the existing environment. A skipped CUDA test is not a pass.

```bash
cd ~/namma/namma-space
git fetch origin
git merge origin/main
VERIFY_PY=~/namma/work/env/bin/python
$VERIFY_PY -m unittest pipeline.test_train_visibility -v
node --test pipeline/test_spz.mjs
```

If both commands pass, start a fresh 5,000-step diagnostic with the same images, full-frame resolution, Gaussian cap, seed and 30k schedule as the failed run. Change only the visibility behavior in the updated trainer. `--steps 5000` stops for inspection; it does not compress the training schedule.

```bash
$VERIFY_PY pipeline/train.py \
  --scene ../work/runs/home2_recovery/sfm/scene \
  --out ../work/runs/home2_recovery/train_visible \
  --steps 5000 --schedule-steps 30000 --cap-max 1500000 \
  --data-factor 1 --patch-size 0 --seed 42 \
  --checkpoint-every 1000 --lpips download
```

Do not use an already occupied output directory for a fresh run. At 5,000 steps, send the metrics and comparison images, the training CSV, PLY position percentiles/extents, scale percentiles and opacity percentiles/counts. Compare geometry with the aligned camera bounds. Finite loss alone is insufficient: if geometry again escapes by orders of magnitude, opacity collapses or renders remain smears, stop and send the evidence instead of spending another 30,000 steps.

Only if geometry stays compact and the images show an actual improving reconstruction, resume the **new** checkpoint with the same command, changing `--steps 5000` to `--steps 30000` and adding:

```bash
--resume ../work/runs/home2_recovery/train_visible/checkpoint.pt
```

Build a candidate map/export from `train_visible/point_cloud.ply` only after that run has been inspected. Do not let the old `run.py` training sentinel select the failed `train/point_cloud.ply`. Use explicit `nav.py` and `export.py` arguments for the new PLY, with a separate candidate scene ID, and send the real scene privately before any website replacement.

If this diagnostic still collapses, the next useful transfer is the roughly 360 MB aligned scene folder, including its images and sparse model, so the same failing data can be tested on the other GPU. Do not transfer the original videos merely to test the trainer. A full hardware/scene diagnosis and a complete building walkthrough remain open.
