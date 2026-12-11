# Namma Space

Phone video in, photoreal walkable 3D building out. Team mcarkade, Techfest IIT Bombay 2026.

One person films the space with a phone, following a short procedure, and tapes a few lengths. One command turns the videos and the tape measurements into 3D Gaussian-splat models and a walkable map. Visitors explore it in first person in any desktop browser: no install, WASD and mouse, with walls, stairs, floors and a minimap. They can search for a room or item and follow a walking route to it around obstacles and up stairs.

## One command on any Linux GPU machine

```bash
bash namma.sh VIDEOS_DIR measurements.json --id venue --name "Venue"  # or put them in input/ and run bash namma.sh
bash namma.sh --serve                                                 # the finished viewer on port 8080
```

`namma.sh` checks the machine (GPU, driver, disk), runs the whole pipeline in a container, and leaves the viewer and its scene in `output/site`, the run in `output/work/<id>` and the log in `output/namma.log`. The machine needs only the NVIDIA driver (570 or newer, a GPU of compute capability 7.5 or later) and Apptainer, Singularity or Docker with the NVIDIA toolkit. It uses `namma.sif` beside the script if present. Otherwise it builds the image from `setup/namma.def` (Apptainer) or `setup/Dockerfile` (Docker): about an hour, with internet. Both recipes run `setup/image.sh`. Running the same command again resumes. On a GPU with less than 20 GB, it lowers `--cap-max`. Any other `run.py` option can follow the two paths. `bash setup/make_handover.sh` builds the hand-over ZIP from the committed code.

## Prerequisites (without a container)

- Linux (Ubuntu 22.04 or 24.04, also inside WSL2) with an NVIDIA GPU. 24 GB of GPU memory is what we use; with less, lower `--cap-max` (for example 400000 on 6 GB). Windows works too: [setup/windows.md](setup/windows.md).
- `bash setup/ubuntu.sh`, once. It builds COLMAP 4.2.1 and gsplat 1.5.3, makes the Python 3.12 environment in `../work/env` and installs the viewer (Node 20 or newer).
- Disk: about 15 GB of working files for 15 to 20 minutes of video. Check the free space on the drive itself: under WSL2, `df` shows the limit of the virtual disk, not of the drive that holds it. Time on an RTX 5090 laptop for 15 minutes of two-floor video: two to three hours of camera poses, then about 25 minutes of training per floor.

## Input

1. **Videos**, landscape, one lens, one file per walk, in one folder:
   - `R<nn>_<floor>_<Room>`, for example `R01_GF_Corridor.mov`;
   - `R<nn>_Stairs_<from>-<to>`, one per direction per staircase, for example `R05_Stairs_GF-FF.mov`. Start and end it on the floors it joins. Use `Stairs` or `StairsA` for the first staircase and `StairsB`, `StairsC`, and so on for others.
   - Floor codes: `GF`, `FF`, `SF`, `TF`, then `4F`, `5F`, ...; basements `B1`, `B2`, .... Floors are joined only through stairs videos. Lift rides cannot join them.
2. **`measurements.json`**, the tape survey in centimetres. Start from [team/measurements_template.json](team/measurements_template.json):
   - `floor_names`: the name shown for each floor code used;
   - `stairs`: for each pair of floors, `riser_cm` (several risers) and `steps`. Mean riser x steps is the floor-to-floor height, and it sets the scale. For the optional `flights` and `width_cm` checks, give the measured `staircase` letter if it is B or later;
   - `camera_height_cm`: floor to lens with the phone held as when filming. **A single floor needs it, because its scale comes from nothing else.** With several floors it is only a check;
   - `lengths`: other taped lengths. An entry whose `what` contains "corridor width" is compared with the model.

3. **Phone tracking** (optional): the capture app (`capture_app/`) writes `<video>_poses.csv` beside each video. The pipeline then checks the map against the phone's own motion, and matches the frames the phone saw at the same place.
   If you mark places while filming, keep each `<video>_marks.csv` beside its video and pose log.

How to film: [docs/capture_sop.html](docs/capture_sop.html).

## Build

```bash
../work/env/bin/python pipeline/run.py raw_capture/R*.MOV --measurements measurements.json --id office --name "Office"
cd viewer && npm run dev        # http://127.0.0.1:5173/?scene=office
```

Run `--check` before leaving the site. It stops after low-resolution camera poses and names the parts to film again:

```bash
../work/env/bin/python pipeline/run.py raw_capture/R*.MOV --id office --check --floor-to-floor 3.0
```

A run that stops can be started again with the same command and carries on from the last finished stage. `--redo STAGE` repeats a stage and everything after it. **After changing `measurements.json`, use `--redo align`.** `--redo sfm --reuse-matches` maps again from the saved features and matches, which skips most of the time; mapping is not repeatable, so the result can differ.

Add `--plan plan.json` to either build command to place destinations from a [traced floor plan](team/plan_places.md). For an existing scene, run `python pipeline/places.py --scene viewer/public/scenes/office --plan plan.json`. The fit keeps existing places with different IDs and records its checks in `plan_fit.json`. A build still publishes if the plan cannot be fitted.

In the capture app, stand at the place, face its sign, and tap **Mark place** or press a volume key. The build uses the camera path and the walkable map to place the mark. Give it `--names names.txt` to read the sign against the official names. A clear match on a fitted plan can also supply the name. Named marks become places, and names read from signs help fit the plan. Open **Edit places → Suggested places** with `&edit=1` to name the rest from their thumbnails. Marks that lack a nearby camera pose or walkable spot are listed in `report.json`.

To prefill places, run `python pipeline/plan_read.py plan_FF.jpg --floor FF --names names_FF.txt`. Load the same image in `/plan.html`, then choose **Read places from the plan** and open `plan-draft.json`. Check the pins and click the missing names by hand. The [floor plan workflow](team/plan_places.md) has the one-time OCR install and the review steps.

Where the venue has readable signs, add `--detect-places` to also look for places in the mapped video frames, with `--names names.txt` holding the organizers' names, one per line. Open the scene with `&edit=1` and review **Suggested places** in **Edit places**. Accept adds a place to the editor. Export `pois.json` when the review is done. The build continues if detection fails and lists the errors in its report.

To rescan an exported scene, run `python pipeline/detect_places.py --scene viewer/public/scenes/office --poses ../work/runs/office/sfm/scene --frames-json ../work/runs/office/frames.json --names names.txt`. Use the aligned COLMAP folder from that scene's own build. Outside the container, point `--weights` at the local OWLv2 model folder from [the image recipe](setup/image.sh). The tool writes `suggestions.json` beside `pois.json`. Run `--help` for sampling and placement settings.

## Outputs

| Where | What |
|---|---|
| `viewer/public/scenes/<id>/` | the scene the viewer loads: `storey1.spz`, ... (one per floor), `nav.bin`, `manifest.json`, `tour.json` |
| `../work/runs/<id>/report.json` | command, inputs, hardware, minutes per stage, frames placed, scale, scale error, held-out quality, walkcheck |
| `../work/runs/<id>/path_check.json` | jumps found in the camera paths |
| `../work/runs/<id>/walkcheck.json` | how much of each floor the viewer's walker can reach |
| `../work/runs/<id>/checks.json` | taped lengths against the model (lengths that did not set the scale) |

If the floors come out at different sizes or a camera path jumps, the camera poses are wrong. Mapping is not repeatable, so the command matches and maps again from the frames, up to `--map-tries` attempts in all (default 3), and records each in `map_attempts.json`. If every attempt is rejected it stops before training and exits with 3 (floor sizes) or 4 (jump): film the named part again.

It also stops before training if fewer than 95% of all frames, or 90% of one video's group, were placed (exit 6). The finished scene is exported into the run folder (`stage/`) and copied into `viewer/public/scenes/<id>/` only if the viewer's walker reaches at least 95% of the filmed path and the landing height is within 10% of the tape; otherwise it exits with 7 and publishes nothing. `--publish-anyway` builds and publishes despite these two gates, and `report.json` lists the problems either way. `--check` exits with 5 when it says RE-FILM.

## Verify

1. The command prints `Done` and exits with 0.
2. `report.json`: `problems` empty; frames placed at least 95%; `filmed_path_reached` at least 95%; `scale_error` small for the lengths you taped.
3. Open the scene and walk each corridor both ways and every staircase.
4. Tests: `for t in folders foldcheck arcore ply nav_seeds map_retry gates; do ../work/env/bin/python pipeline/test_$t.py; done` and `cd viewer && npm test`.

**Sample:** `test/sample/` holds 40 seconds of one room and its survey (a single floor). It checks the installation from video to viewer:

```bash
../work/env/bin/python pipeline/run.py test/sample/R01_FF_CommonRoom.mp4 --measurements test/sample/measurements.json --id sample --name "Sample" --steps 7000
```

## Known limits

- Held-out quality scores every 8th frame. Its neighbours are in training, so the PSNR is optimistic; say so when quoting it. `train.py --holdout-gap 4` keeps the four views on each side out of training too, which gives a fairer score.
- A fold whose two ends happen to meet after a long stretch without poses leaves no jump and is not found.
- Camera poses are not repeatable bit for bit: two runs on the same videos can differ.
- `--check` uses a rough scale, so on shiny floors its floor-to-floor figure can read low.
- A skipped floor (GF and SF without FF) is not supported.

## Pipeline

`pipeline/run.py` runs the stages in order. Each stage writes to `work/runs/<id>/`.

| Stage | File | What it does |
|---|---|---|
| frames | `frames.py` | The sharpest frame in every 1/6 s window of each video. HDR is tone-mapped. |
| sfm | `sfm.py` | COLMAP: GPU SIFT features, matching along the walk with loop closure by image retrieval. Floors meet only through the stairs (`folders.py`). Each floor, with its stairs, is mapped incrementally, the floors are merged on the shared stairs frames and everything is adjusted together. Every second placed frame (3 per second of video) is undistorted for training; `--train-max` optionally thins them evenly to a cap (the Round 2 scene used 2,000). Training checks at the start that the floor's frames fit in RAM. |
| align | `align.py` | +Y up, walls along the axes, floor levels from the camera planes, a rough scale. |
| scale | `scale.py` | One uniform scale from the survey. y = 0 is the real floor surface, not its reflection. The floors' camera heights must agree within 10%. |
| (guard) | `foldcheck.py` | Stops before training if a camera path jumps. |
| (guard) | `arcore.py` | Where the capture app recorded the phone's tracking: stops before training if, over any 2, 5 or 15 s, the mapped camera moves differently from the phone (0.3 m plus 6% of the distance walked), or the map's scale is more than 5% off the phone's. The phone's heading is re-fitted around each window, so its slow drift does not count. |
| train | `train.py`, `storeys.py` | gsplat 3D Gaussian splatting, one model per floor: MCMC densification, anti-aliased rasterisation, SH degree 3. A per-frame colour correction (bilateral grid, used only in training; `--no-grid` turns it off) absorbs exposure changes between frames, so a stretch filmed twice comes out clean, not smeared. Every 8th frame is held out and scored. |
| nav | `nav.py` | The walkable map: per-storey 5 cm height grids grown from the walked path over floor splats, stopping at walls and furniture. |
| export | `export.py` | One `.spz` per floor, clipped to a box around the walkable map, plus the map and the manifest. |
| checks | `walkcheck.mjs`, `checks.py` | The viewer's own collision code walks the map; taped lengths are compared with the model. |

## Viewer

`viewer/` is a static site (three.js + Spark, built with Vite). `npm run build` writes `viewer/dist/`, which any static host can serve (we use Vercel). See [viewer/README.md](viewer/README.md) for controls, URL options and the scene format.

## Repository layout

```
docs/       capture procedure and figures
pipeline/   reconstruction stages and run.py
setup/      environment setup
reports/    results and logs of test runs
test/       sample video and its survey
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
| [PyTorch](https://pytorch.org), NumPy, SciPy, OpenCV, pycolmap, torchmetrics | training and processing | BSD / Apache / MIT |
| [FFmpeg](https://ffmpeg.org) | video decoding | GPL (Ubuntu build) |

Every tool with its version and licence: `docs/licences.md`.

Methods: 3D Gaussian Splatting (Kerbl et al., SIGGRAPH 2023); 3DGS as MCMC (Kheradmand et al., NeurIPS 2024); bilateral grids for appearance (Wang et al., 2024); the Crété-Roffet no-reference blur metric (2007). All scenes are from our own captures.
