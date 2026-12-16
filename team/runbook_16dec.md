# Finale operations

Use the [prep and venue runbook](print/round3-runbook.pdf) with the [capture SOP](print/round3-sop.pdf). The two PDFs include the full procedure. Use this page to copy commands into Bash. Replace example names and verify the folder before running them.

## New SAC briefing · 16 December

**On-site update.** Abhinav confirmed that each team processes its own recordings and demonstrates the result live. There is no organiser GPU or file submission. Use Siddhant’s 5090. The ZIP stays with the team for repeat runs. This replaces the GPU handover instructions in the earlier PDFs.

Reporting opens **8:45 am**. Earlier arrivals get earlier slots. The organisers ask us to report before 2 pm. Head to New SAC opposite DSSE. The 15 December briefing used floor 2 for check-in and check-out and floor 3 for filming. Follow our slot card. The auditorium matters for reconstruction quality and the outer passages for navigation. Leave the reporting floor out of the recording unless assigned.

**Stay under 40 minutes for both areas combined.** Our [plan on page 2](print/round3-runbook.pdf#page=2) aims to finish by minute 37. Allow 3 minutes to check the camera and take measurements, 21 to cover the hall, 9 for the corridor and 4 for checking clips and any short repeat. Finish sooner if ready. Return to the reporting desk, then process elsewhere. Enter `3, auditorium` and `3, outer corridor` on import. A single uninterrupted clip on that floor just needs `3`. The recording limit does not set the processing budget.

## Before the slot

Use [kit a2ae5c1](https://github.com/mcarkade/namma-space/releases/tag/round3-kit-a2ae5c1). Its new phone viewer is the only product change from [3014ffc](https://github.com/mcarkade/namma-space/releases/tag/round3-kit-3014ffc), which ran the offline 5090 sample. Keep the latter intact as a fallback. Use the QR and instructions on [pages 1 and 5](print/round3-runbook.pdf#page=5) to try the short practice walk. Physical accuracy at New SAC requires a separate venue walk.

The clean kit contains `code.zip`, `run_zip.sh` and `SHA256SUMS`. It includes the built viewer and image recipes. Prepare Docker with NVIDIA Container Toolkit and the tested `namma-space` image, or set `NAMMA_SIF` to the absolute path of the tested Apptainer image. Confirm disk space and image ID. Ask Siddhant before any download or install on his laptop.

```bash
sha256sum -c SHA256SUMS
nvidia-smi
df -h .
docker image inspect namma-space --format '{{.Id}}'
python3 -m zipfile -e code.zip .
```

## Windows shortcut for stock footage

Put [Prepare recordings.cmd](tools/Prepare%20recordings.cmd) beside the three kit files. Drag the folder of original videos onto it. Use a laptop or SSD with room for two extra copies. Python 3.11 or later, NumPy, FFmpeg and FFprobe must be available on Windows. The script uses the same import, decode and packing steps as the commands below. It keeps previous attempts and uploads nothing.

Use the generated folder beside the recordings. It contains `venue.zip`, `run_zip.sh`, `venue.sha256`, the unmodified pipeline and the `field` folder. Verify with `sha256sum -c venue.sha256` in WSL. Run the GPU map check below against that field folder if time permits. Confirm coverage and names before training.

## Check commands on the 5090

Copy the ordinary videos directly to `incoming/`. A batch uses one lens. Enter a floor such as `0` or `1`, a staircase such as `0 1 B`, or `skip`. A person appearing in the accepted clips is the reason to turn on masking. The default is off. For a continuous multi-floor video type `multi` in the guide and enter each section time. See runbook page 3.

```bash
python3 namma_space/pipeline/ingest.py incoming --field field --guide
python3 namma_space/pipeline/takecheck.py field/videos --stock --decode
bash namma_space/namma.sh field/videos field/measurements.json --check --id visit
```

Use the correct Python environment with NumPy, OpenCV and FFmpeg. Use a different ID for the next batch. Check the combined set before packing. A damaged transfer needs a new copy. A missing view needs a connecting pass. A quick map can miss valid footage. Keep the originals.

## Local build

Include only the approved takes. The packer validates the survey. The launcher uses a reviewed `field/plan/plan.json` automatically when included. Retain plan images separately.

```bash
python3 namma_space/setup/prepare_venue.py code.zip field venue.zip
sha256sum venue.zip run_zip.sh > venue.sha256
sha256sum -c venue.sha256
bash run_zip.sh venue.zip build --id venue --name "Venue"
```

Run the last line on the 5090 with a fresh output folder. If the Windows shortcut already built and verified the archive, start with that line in the folder containing the ZIP and launcher. If the processing window is known, append `--budget-minutes` followed by the available processing time in minutes. The allowance protects training time when a usable map exists. Keep separate time for review and transfer. Use `--detect-places` only for suggestions. For a restart repeat `bash namma.sh --id venue --name "Venue"` in `build/namma_space` with the original options.

## After export

```bash
cd build/namma_space
python3 -m json.tool output/work/venue/report.json
bash namma.sh --serve
```

Inspect the selected attempt, floors, placement, stairs, people masks, scale and warnings. Open [Edit places](http://localhost:8080/?scene=venue&edit=1), press Start and T. Use Measure on the map to compare a long, level taped span. Select Done. Verify the walkable side of each entrance. Save, check in 3D and export the reviewed file. Put it at `output/site/scenes/venue/pois.json`. Keep a separate copy. Open the [visitor site](http://localhost:8080/?scene=venue) in a fresh browser. From another shell in the extraction with Node 22.12+ installed, run

```bash
python3 pipeline/acceptance.py output/site/scenes/venue --run output/work/venue > acceptance.json
```

## Visual review

Read the problems list. Verify search, a close pair of doors, a blocked shortcut, the correct floor, each staircase both ways, Guide me, manual takeover, pause and offline reload. Use the [phone test](print/round3-runbook.pdf#page=5). Confirm two real points on a level floor and measure the error at a third before any corrections. After tuning, rehearse the assigned venue twice on the evening of 16 December. On the 17th test the equipment actually provided. Keep a local copy of the approved site on both laptops.
