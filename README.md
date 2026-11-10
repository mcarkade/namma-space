# Namma Space

Phone photos in, photoreal walkable 3D building out. Team mcarkade, Techfest IIT Bombay 2026.

One person photographs the space with a phone, following a one-page procedure. One command turns the photos into a 3D Gaussian-splat scene and a walkable map. Visitors explore it in first person in any desktop browser: no install, WASD and mouse, with walls, stairs, floors and a minimap.

## Quick start

**Ubuntu with an NVIDIA GPU** (the reconstruction machine; we use an RTX 5090):

```bash
bash setup/ubuntu.sh                         # once: builds COLMAP and gsplat for this GPU, Python env, viewer
../work/env/bin/python pipeline/run.py --images ~/capture/home --id home --name "Our home" --camera-height 1.30
cd viewer && npm run dev                     # open http://127.0.0.1:5173/?scene=home
```

`--camera-height` is the measured height of the phone above the floor in metres; it sets the scale.

**Try it on the sample data** in `test/photos/` (56 photos of one classroom from our own capture) before photographing your own:

```bash
../work/env/bin/python pipeline/run.py --images test/photos --id sample --name "Sample" --steps 7000
```

**Rebuild the scene in the viewer**, the Dr Johnson house from the Deep Blending dataset (Hedman et al., 2018). Download [tandt_db.zip](https://repo-sam.inria.fr/fungraph/3d-gaussian-splatting/datasets/input/tandt_db.zip) (650 MB, linked from the [3D Gaussian Splatting repository](https://github.com/graphdeco-inria/gaussian-splatting#running)) and unzip it. Only the photos are used, not its camera poses:

```bash
../work/env/bin/python pipeline/run.py --images db/drjohnson/images --id drjohnson --name "Dr Johnson house"
```

Results and logs of our run are in `reports/2026-11-01-drjohnson/`.

**On site**, before leaving, check that every photo fits into one model (10 to 30 minutes on a laptop GPU):

```bash
../work/env/bin/python pipeline/run.py --images ~/capture/home --id home --check
```

It names any photo that is blurred or could not be placed, so that part can be photographed again on the spot. Video also works (`run.py CLIP.MOV ...`), but photos are the supported procedure.

## How to capture

Follow [docs/capture_sop.html](docs/capture_sop.html) (a one-page PDF is in the submission folder). In short: one lens (0.5×), landscape, JPEG; doors open and lights on. Stop, shoot, take one step: each photo shares about three quarters of the previous one. Go round each room twice (level, then tilted down), photograph through every doorway and look back, cover corridors both ways and stairs step by step, and finish where you started.

## Pipeline

`pipeline/run.py` runs the stages in order. Each stage writes to `work/runs/<id>/` and is skipped next time if it has finished, so an interrupted run carries on where it stopped (`--redo STAGE` reruns a stage and everything after it).

| Stage | File | What it does |
|---|---|---|
| frames | `frames.py` | Photos: copied upright at 1920 px in capture order, keeping the focal length, and scored for blur. Photos taken with another lens, zoom or orientation are left out and listed. Video: the sharpest frame in every 1/6 s window. |
| sfm | `sfm.py` | COLMAP: GPU SIFT features; photos are matched every one against every other (up to 1,000), video frames along the walk with loop closure by image retrieval. One shared self-calibrated camera, the global mapper, then cameras placed far from all others are removed. Placed images (at most 2,000) are undistorted to pinhole cameras for training. |
| align | `align.py` | Puts the model in metres with +Y up and the floor at 0. Up comes from the camera orientations and is refined by a floor-plane fit. Storeys are found under the camera path, walls are lined up with the axes, and scale comes from the measured camera height (`--camera-height`, default 1.30 m). |
| train | `train.py` | gsplat 3D Gaussian splatting: MCMC densification, anti-aliased rasterisation, SH degree 3. An optional bilateral grid (`--grid`) absorbs exposure changes; it is off because the viewer shows the uncorrected scene. Every 8th frame is held out and scored with PSNR, SSIM and LPIPS. |
| nav | `nav.py` | Builds the walkable map: per-storey 5 cm height grids grown from the walked path over floor splats, stopping at walls and furniture. Kept within 3 m of the path, so reflections and windows cannot spread it far. |
| export | `export.py` | Writes `scene.spz` (Spark's compressed format, clipped to a box around the walkable map, kept under 80 MB so the whole site fits one 100 MB upload), `nav.bin` and `manifest.json` into `viewer/public/scenes/<id>/`. |

## Viewer

`viewer/` is a static site (three.js + Spark, built with Vite). `npm run build` writes `viewer/dist/`, which any static host can serve (we use Vercel). See [viewer/README.md](viewer/README.md) for controls, URL options and the scene format.

## Repository layout

```
docs/       capture procedure and figures
pipeline/   reconstruction stages and run.py
setup/      environment setup
reports/    results and logs of test runs
test/       sample photos
viewer/     web viewer
```

Tools, environments and working data live in `../work/`, outside the repository.

## Credits

Built on open-source software. We thank the authors.

| Project | Use | Licence |
|---|---|---|
| [COLMAP](https://colmap.github.io) | camera poses and sparse reconstruction | BSD-3-Clause |
| [gsplat](https://github.com/nerfstudio-project/gsplat) | Gaussian-splat rasterisation and MCMC strategy; `train.py` and `bilagrid.py` adapt its examples | Apache-2.0 |
| [Spark](https://sparkjs.dev) | splat rendering in the browser and SPZ encoding | MIT |
| [three.js](https://threejs.org) | WebGL scene graph | MIT |
| [PyTorch](https://pytorch.org), NumPy, SciPy, OpenCV, pycolmap, plyfile, torchmetrics | training and processing | BSD / Apache / MIT |
| [FFmpeg](https://ffmpeg.org) | video decoding | LGPL / GPL |

Methods: 3D Gaussian Splatting (Kerbl et al., SIGGRAPH 2023); 3DGS as MCMC (Kheradmand et al., NeurIPS 2024); bilateral grids for appearance (Wang et al., 2024); the Crété-Roffet no-reference blur metric (2007). Data: the Dr Johnson scene of the Deep Blending dataset (Hedman et al., SIGGRAPH Asia 2018).
