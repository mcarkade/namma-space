# Namma Space

Team mcarkade · IIT Bombay Techfest 2026

A visitor can look around a building, search for a place and follow directions to its entrance. The browser draws Gaussian splats for appearance and uses a separate height grid for walking, collision and routing. See [viewer controls](viewer/README.md).

## Run the handover

Use a fresh Linux folder. Allow at least 40 GB free for working files plus space for videos and images. Check physical disk space under WSL. Use a supported NVIDIA GPU (compute capability 7.5+, driver 570+ for CUDA 12.8) and either Apptainer/Singularity or Docker with NVIDIA Container Toolkit. The host needs Bash and Python 3. The ZIP includes the built viewer.

1. Extract the ZIP and enter `namma_space/`. If supplied separately, put `namma.sif` or `namma-image.tar.gz` beside `namma.sh`. Verify the checksums. An existing Docker tag `namma-space` takes precedence over an archive. Check the installed version or use a clean host. Without a local image the first build requires internet, time and sufficient privileges.
2. Prepare the inputs below. Use a unique ID per venue. The launcher reads a reviewed `input/plan/plan.json` if present.

```bash
bash namma.sh --id venue --name "Techfest venue"
bash namma.sh --serve
```

Open `http://localhost:8080/?scene=venue`. The server exposes the site on network interfaces. Use a trusted network. For a prefilled ZIP the operator can instead run `bash run_zip.sh venue.zip new-folder --id venue --name "Techfest venue"` with the separate launcher. To resume, enter the extracted folder and repeat the original `namma.sh` command.

**Installation check** from the extracted folder, before processing a venue

```bash
bash namma.sh test/sample test/sample/measurements.json --id sample --name Sample --steps 7000
```

This 40-second clip checks one room through export. Every full run replaces `output/site`. Keep a separate copy of any site with edited pins.

## Input

- Put only accepted landscape takes in `input/videos/`. Use `R01_GF_Corridor.mp4`, `R02_GF_Lab.mp4`, `R03_Stairs_GF-FF.mp4`, `R04_Stairs_FF-GF.mp4`. Film each direction and join both corridors. Use `StairsB` for a second staircase. Codes ascend from B2, B1, GF, FF, SF, TF to 4F and above. Adjacent floors must share stair views. A lift ride cannot join them.
- One continuous recording can span floors with a reviewed `<stem>_sections.csv` beside it. List `start_s,take` from zero in increasing seconds, using the same floor and staircase naming rules for each section. The final section runs to the end. For example, place a CSV named `R00_FF_Walk_sections.csv` beside `R00_FF_Walk.mp4`. After the header, use one line per section such as `0,R01_FF_Corridor`, `80,R02_Stairs_FF-SF` and `130,R03_SF_Corridor`. Replace the example times with your own. Run the field checks before packing. The default without this file is one take per video.
- Copy any recorded `_poses.csv`, `_marks.csv` and `_meta.json` beside the same video stem. In `input/capture_log.csv`, use the section name (otherwise the video stem) for each take. Stand IDs can refer to existing landmarks. Never mix rejected clips into the inputs.
- Copy `input/measurements_template.json` to `input/measurements.json`. Supply real `floor_names`, official `place_names` by floor and taped lengths in centimetres. Record the camera height even for multiple floors. It sets scale for a single floor. Multiple floors use mean riser height × step count for each stair connection. For a half-landing check include actual step counts in `flights`. Use `staircase` for B or later. Use `hold_offset_cm` for the horizontal distance from stand to lens. Delete unused examples.
- Use `/plan.html` to trace the supplied sketch. Optional offline OCR with the image's Python environment, `python pipeline/plan_read.py plan_GF.jpg --floor GF --names input/measurements.json`, drafts labels. Verify each door before exporting the plan. The build uses the survey names by default. `--detect-places` adds optional sign and object suggestions where the image has the weights. A person reviews the final destinations.

## Before leaving the venue

Run both checks on every batch and every stair join. Use a fresh ID for each batch. For the first command use Python with the project dependencies and FFmpeg. Add `--stock` only for intentional ordinary camera footage without tracking files.

```bash
python pipeline/takecheck.py input/videos --decode
bash namma.sh --check --id floor01
```

The quick map checks camera placement, separate from full training. Inspect missed areas and refilm while possible. A complete map can still have a bent corridor or an occluded doorway.

## Build and verify

The pipeline samples sharp frames, matches features with COLMAP, solves floors and joins them through stairs. It checks camera motion and scale, trains a model per retained floor, builds the walkable grid and exports compressed models, a manifest and tour. Masking is off by default. When people appear, set `"people_present": true` in the survey or pass `--people` to exclude detected people from matching and training. `--no-people` overrides the survey. Review privacy before sharing any footage or scene.

- Read `output/namma.log`, `output/checks/<id>/` and `output/work/<id>/report.json`. The full launcher attempts to publish usable results with warnings. An exit of zero alone says nothing about missing floors or quality. A failed run can leave an older site. `NAMMA_STRICT=1` or direct `pipeline/run.py` applies the stricter publication checks.
- Repeating a build resumes saved steps. Changes to inputs and settings can invalidate earlier steps. Use `--redo frames` if a clip was replaced with the same size and timestamp, or use a fresh work folder for an older release. `--redo sfm --reuse-matches` tries another map from unchanged matches. Back up edited destinations before rebuilding.
- Open the editor, reconcile names on each floor, check each arrival against the actual door and export `pois.json` to `output/site/scenes/venue/`. Browser-local edits alone will disappear on a different machine. On a machine with Python 3.10+ and Node 22, run

```bash
python pipeline/acceptance.py output/site/scenes/venue --run output/work/venue > acceptance.json
```

A nonzero status means review the report. It checks the served copy against staged files, build warnings, required pins, every ordered route and camera coverage. Inspect the suggested detours and stair routes in a fresh browser profile. Walk both ways, compare with independent tape measures and look for obstacles that were missed. This is separate from physical AR testing.

## Build from source

For a source checkout see [Ubuntu](setup/ubuntu.sh), [WSL2](setup/wsl2.md) and [Windows](setup/windows.md). Build the viewer with Node 22.12+ using `cd viewer && npm ci && npm test && npm run build`. The survey and log templates live under `team/` in source and `input/` in the ZIP.

From the repository root run `bash setup/make_handover.sh /path/to/namma.zip` for the committed code. Use `--working-tree` only for local rehearsals. Use `--image PATH` only when cleared for distribution. Test the exact extracted archive on the intended machine. The pipeline needs no paid inference API. See [component terms and open release questions](docs/licences.md).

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
