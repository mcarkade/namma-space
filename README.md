# Namma Space

Phone video in, photoreal walkable 3D building out. Team mcarkade, Techfest IIT Bombay 2026.

One person films the space with a phone, following a one-page procedure. One command turns the video into a 3D Gaussian-splat scene and a walkable map. Visitors explore it in first person in any desktop browser: no install, WASD and mouse, with walls, stairs, floors and a minimap.

## Quick start

**Ubuntu with an NVIDIA GPU** (the reconstruction machine; we use an RTX 5090):

```bash
bash setup/ubuntu.sh                         # once: builds COLMAP and gsplat for this GPU, Python env, viewer
../work/env/bin/python pipeline/run.py ~/capture/IMG_0001.MOV --id home --name "Our home"
cd viewer && npm run dev                     # open http://127.0.0.1:5173/?scene=home
```

**Try it on the sample data** in `test/` (a short clip from our capture) before filming your own:

```bash
../work/env/bin/python pipeline/run.py test/sample_clip.mp4 --id sample --name "Sample" --steps 7000
```

**On site**, check each clip right after filming it, then all clips together before leaving:

```bash
../work/env/bin/python pipeline/run.py ~/capture/IMG_0001.MOV --id floor1 --check
../work/env/bin/python pipeline/run.py ~/capture/*.MOV --id home --check
```

It lists, by clip and time, any part that is blurred or could not be placed, so that part can be filmed again on the spot.

## How to film

Follow [docs/capture_sop.html](docs/capture_sop.html) (a two-page PDF is in the submission folder). In short: 4K 60 fps on the 1× lens, exposure locked on a typical view. Walk slowly at chest height, stay at least 1 m from whatever fills the view, and turn only while stepping. Go round each room twice, look through each doorway before and after crossing it, take the stairs slowly, film one clip per floor, and finish where you started.

## Pipeline

`pipeline/run.py` runs the stages in order. Each stage writes to `work/runs/<id>/` and is skipped next time if it has finished, so an interrupted run carries on where it stopped (`--redo STAGE` reruns a stage and everything after it).

| Stage | File | What it does |
|---|---|---|
| frames | `frames.py` | Decodes each video once and keeps the sharpest frame in every 1/6 s window, tone-mapping HDR if present. Reports any stretch that is still blurred. |
| sfm | `sfm.py` | COLMAP: GPU SIFT features, sequential matching along the walk, loop closure by image retrieval, camera self-calibration, then the global mapper. Undistorts every second placed frame (at most 2,000) to pinhole cameras for training. |
| align | `align.py` | Puts the model in metres with +Y up and the floor at 0. Up comes from the camera orientations and is refined by a floor-plane fit. Storeys are found under the camera path, walls are lined up with the axes, and scale comes from an assumed 1.30 m camera height (`--camera-height`). |
| train | `train.py` | gsplat 3D Gaussian splatting: MCMC densification, anti-aliased rasterisation, SH degree 3, and a bilateral grid that absorbs exposure and white-balance changes. Every 8th frame is held out and scored with PSNR, SSIM and LPIPS. |
| nav | `nav.py` | Builds the walkable map: per-storey 5 cm height grids grown from the walked path over floor splats, stopping at walls and furniture. Kept within 3 m of the path, so reflections and windows cannot spread it far. |
| export | `export.py` | Writes `scene.spz` (Spark's compressed format, clipped to a box around the walkable map, kept under 80 MB so the whole site fits one 100 MB upload), `nav.bin` and `manifest.json` into `viewer/public/scenes/<id>/`. |

## Viewer

`viewer/` is a static site (three.js + Spark, built with Vite). `npm run build` writes `viewer/dist/`, which any static host can serve (we use Vercel). See [viewer/README.md](viewer/README.md) for controls, URL options and the scene format.

## Repository layout

```
docs/       capture procedure and figures
pipeline/   reconstruction stages and run.py
setup/      environment setup
test/       sample input data (a short capture clip)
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

Methods: 3D Gaussian Splatting (Kerbl et al., SIGGRAPH 2023); 3DGS as MCMC (Kheradmand et al., NeurIPS 2024); bilateral grids for appearance (Wang et al., 2024); the Crété-Roffet no-reference blur metric (2007).
