# New SAC · Siddhant’s laptop

## Outer 03 · 17 December, 03:55 IST

Hall 03 is in the viewer. Thank you. If the 5090 is still free, retrain the **corridor** for longer, as an optional candidate. The current demo does not depend on it.

1. Work in the **Outer 02 kit**. Keep its output and the uploaded `newsac-outer-02.zip` unchanged. No downloads or installs, and no new frames, matching, alignment or path checks.
2. From Outer 02's log, find the exact `pipeline/train.py` command and `--scene` folder that its train stage used. Run that same command fresh into a new folder `output/outer03/train`, changing only `--steps 60000 --schedule-steps 60000 --cap-max 2500000`. Keep `--grid`, the data factor and the held-out split as in Outer 02. Log to `output/outer03/training.log`.
3. Export with the same `pipeline/spz.mjs` call and crop box that Outer 02 used, to `output/outer03/storey1.spz`. Package `newsac-outer-03.zip` with the same layout as `newsac-hall-03.zip`: `scene/storey1.spz` and `reports/` (metrics, training log, export).
4. Report start time, every 10,000 steps, held-out scores, duration and the archive hash, as before. Upload only the archive to the **same private draft**, unpublished. If it can't finish by 07:30 IST, stop it, keep any checkpoint, and report.

## Hall 03 · 16 December, 23:48 IST

After sending hall 02, please start this separate high-detail run if the 5090 is available. This is the priority for the rest of the night. Keep the earlier results and the current map. The row cameras are already aligned to the reviewed hall coordinates. No new matching, levelling, scale estimate or path generation is needed.

1. In the **same extracted Hall 02 kit** (`namma_space`), fetch **only** these two additional numeric assets from draft `newsac-private-transfer-16dec`. They contain no photos, audio or footage. The helper checks the hashes.
   - `newsac-hall-detail-03.zip` (9,609,092 bytes)
   - `newsac-seat-edges-03.zip` (136,939 bytes)
2. Set `repo` to the latest private round2 checkout in WSL. Set `V08` to the original phone file. Only if already available and authorised, set `SHARED` to the original 6,615,147,356-byte IMG_2685.MOV. Leave it unset otherwise. Do not delay training to download it.
3. With the current Docker image and the existing 2,215 undistorted views in `output/work/newsac-hall/sfm/scene/images`, run this from the Hall 02 kit.

```bash
export V08=/path/to/VID20261216122444.mp4
# Optional, if already available
# export SHARED=/path/to/IMG_2685.MOV
bash "$repo/team/capture16dec/hall_detail.sh"
```

The script writes only under **output/hall03**. It checks and decodes 368 V08 images including 338 from all eight row crossings. Expect 2,583 views with one camera or 2,884 with two, and 709,507 initial points. This input is a calibrated training set with no observation tracks. Its empty reprojection summary is expected. Existing sparse maps retain their observations. The numeric seed includes geometry from the second lens in both cases.

Train fresh at full resolution for 72,000 steps with the same schedule, bilateral grid and a 2.8 million cap. If interrupted after a valid checkpoint, run just the training command inside the same kit with the same arguments plus `--resume output/hall03/train/checkpoint.pt` from this job. Then run the last export and package commands. Do not start a second training run on top of the first. Preserve any partial output and report the error if unsure.

4. Track progress as before. Please report the number of views, start time, every 5,000 steps, held-out scores, duration and the archive hash. Upload only `output/hall03/newsac-hall-03.zip` as a new asset in the **same private draft**. Leave it unpublished. The 3D file, selection, export and numeric training reports are sufficient. No images, recordings, weights or credentials. The receiving laptop supplies navigation, labels, the door link and image quality checks.

## After outer 02 · 16 December at 20:45 IST

Finish the four cuts, keep the export and upload `newsac-outer-02.zip` as planned. Check the **actual** side door on the pass from the lifts. In 01 the camera at V07 289 s was at the correct entrance opposite the box. The return at 327 s duplicated the same door beside the counter. The false door was reachable, too. On 02 compare R01 around 242 s against R03 around 2 s. The two cameras should see the same box and door from different positions.

**Next, run the high-detail auditorium on the 5090.** Abhinav approved unattended scene transfer through the private draft. Ask Siddhant before any other download or install. This job skips matching by reusing our fully adjusted hall model, with all 2,215 poses. Estimated storage beyond the existing kit is under 25 GB. Keep both outer runs. Use native WSL storage and the existing offline Docker image.

1. Check the private draft and fetch just `newsac-hall-map-01.zip` from `newsac-private-transfer-16dec`. It contains only numeric 3D points, camera geometry and reports. Size 242,278,154 bytes. SHA-256 `daaf79e1e5fcec5555c5052e6b38432c5b24b85226657b03192200945ab72eb4`.
2. Extract the verified 3014ffc or a2ae5c1 kit in a **new** folder. Set `repo` to the current private round2 checkout. From the new `namma_space` folder, copy the archive beside `namma.sh`. Use the original phone files, with audio intact, locally only. Copy `VID20261216121123.mp4` to `input/videos/R01_TF_Auditorium.mp4` and `VID20261216121527.mp4` to `input/videos/R02_TF_Walls.mp4`. No other videos. The helper checks both original hashes.
3. Run these commands from this new extraction. Use the same directory inside Docker. Set stride 1 if at least 28 GiB of RAM is available to Docker, 2 with 15–28 GiB, or 3 with 10–15 GiB. This changes how many pictures train the model. All 2,215 poses stay in the map.

```bash
set -euo pipefail
cp "$repo"/pipeline/*.py pipeline/
cp "$repo/team/capture16dec/hall.json" input/measurements.json
cp "$repo/team/capture16dec/restore_hall.py" .
stride=1
docker run --rm --network none --shm-size=2g -u "$(id -u):$(id -g)" \
  -e HOME=/tmp -v "$PWD:$PWD" -w "$PWD" namma-space \
  python restore_hall.py --stride "$stride"
NAMMA_RUNTIME=docker bash namma.sh --id newsac-hall --name "Auditorium" \
  --redo align --map-tries 1 --fps 6 --train-every "$stride" \
  --dense R01_TF_Auditorium=40-54@10 --dense R01_TF_Auditorium=120-134@10 \
  --dense R02_TF_Walls=38-49@10 --dense R02_TF_Walls=108-119@10 \
  --dense R02_TF_Walls=137-149@10 --grid --cap-max 2200000 \
  --steps 48000 --schedule-steps 48000 --max-spz-mb 95
```

4. Verify `frames: already done`, `sfm: already done`, level stretches used and no jumps. If it starts fresh feature extraction, stop only this fresh attempt and report. Check that the camera height and door size agree. If it runs short of RAM, preserve this run and report the available memory and step. Send the archive as `newsac-hall-02.zip`, with the same scene and numeric report layout as outer 01, plus the measured rate, time, warnings and hash. Leave the draft unpublished.

## After the first export · 16 December at 19:34 IST

Send the first export and measurements as described below. Keep it for comparison. **Then start a second outer build on the 5090** using the four cuts below. If an earlier two-cut run has already started, report that and let it finish. The first map has six jumps. In V07 the same turn at the fire cabinet breaks at 29 and 323 seconds, and the walk past the extinguisher breaks at 45 and 353 seconds. The middle of V07 covers all the destinations. V08 gives a second view down the passage with the ceiling in frame. Keep the clear reverse view of 3011 from V07. Skip the fast turn against the blank wall at 81–90 seconds in V08, the person at the counter and the door crossing.

Use a fresh extraction of the same 3014ffc kit on a drive with enough room. Leave the first output intact. Check free space, hashes and the folder permissions. Copy the same `outer.json` to `input/measurements.json`. Set `v7` and `v8` to the original paths of `VID20261216121822.mp4` and `VID20261216122444.mp4`. Run these commands from the new `namma_space` folder. Use the installed FFmpeg, including the existing container copy if needed. No downloads or installations.

```bash
mkdir -p input/videos
ffmpeg -nostdin -n -loglevel error -ss 47.28 -i "$v7" -t 274.45 -map 0:v:0 -c:v copy -an -sn -dn -map_metadata -1 -map_chapters -1 input/videos/R01_TF_Floor.mp4
ffmpeg -nostdin -n -loglevel error -ss 55.00 -i "$v8" -t 26.30 -map 0:v:0 -c:v copy -an -sn -dn -map_metadata -1 -map_chapters -1 input/videos/R02_TF_Ceiling.mp4
ffmpeg -nostdin -n -loglevel error -ss 325.4 -i "$v7" -t 23.90 -map 0:v:0 -c:v copy -an -sn -dn -map_metadata -1 -map_chapters -1 input/videos/R03_TF_Entrance.mp4
ffmpeg -nostdin -n -loglevel error -ss 108.9 -i "$v8" -t 15.55 -map 0:v:0 -c:v copy -an -sn -dn -map_metadata -1 -map_chapters -1 input/videos/R04_TF_Approach.mp4
NAMMA_RUNTIME=docker bash namma.sh --id newsac-outer --name "New SAC · Third floor" \
  --fps 6 --map-tries 1 --grid --steps 30000 --cap-max 1500000 \
  --dense R01_TF_Floor=7-37@10 --dense R01_TF_Floor=60-75@10 \
  --dense R01_TF_Floor=79-99@10 --dense R01_TF_Floor=158-190@10 \
  --dense R01_TF_Floor=198-254@10 --dense R02_TF_Ceiling=0-27@10 \
  --dense R03_TF_Entrance=0-25@10 --dense R04_TF_Approach=0-16@10
```

The cuts here were 274.65 s, 26.56 s, 24.14 s and 15.82 s including keyframes. Report the actual first frames, durations and warnings. If drive space is tight, tell us before changing or deleting any run. Report after mapping and again after training. Send the second archive as `newsac-outer-02.zip` to the same private draft. Keep raw media off GitHub. Check that the lift bank, side door 3011 and both staircases land in distinct, credible positions. Do not announce a clean map from the frame count alone.

## Start now · 16 December · 5090

Siddhant, the 27/27 transfer is confirmed. **Run the New SAC outer scene now** on the existing 5090 setup. Abhinav is handling the auditorium on Sharanga. This instruction replaces the earlier wait. Reply in [experiments.md](../experiments.md) at start, after mapping and after export, or immediately if blocked.

Use the installed image and the verified 3014ffc kit with the existing offline Docker setup. Ask Siddhant before any download or installation. Make one fresh extraction on the drive with space. Keep the verified originals intact. The WSL disk is on D, so check both host and Linux free space. Use the spare SSD if necessary. Avoid a second ZIP or a second simultaneous run. Leave at least 40 GiB free when starting the launcher. Do not delete earlier work.

1. From the kit folder, verify its hashes and extract `code.zip` into a new directory. Work in the extracted `namma_space`.
2. Copy just `D:\NewSAC\originals\VID20261216121822.mp4` (V07) into `input/videos/R01_TF_Passage.mp4`. If the transfer preserved subfolders, find it by basename. Confirm SHA-256 against [phone.csv](phone.csv). Use the real 140 cm capture height. This is one floor with two short rises to locked doors. Neither is a floor transition.
3. Copy [outer.json](outer.json) from this repo to `input/measurements.json`. Use the full build directly, with its normal warning reports. The extra sampling covers tight turns, plain doors and steps.

```bash
NAMMA_RUNTIME=docker bash namma.sh --id newsac-outer --name "New SAC · Third floor" \
  --fps 6 --map-tries 2 --budget-minutes 210 --grid --steps 30000 --cap-max 1500000 \
  --dense R01_TF_Passage=10-21@10 --dense R01_TF_Passage=55-84@10 \
  --dense R01_TF_Passage=108-122@10 --dense R01_TF_Passage=127-146@10 \
  --dense R01_TF_Passage=206-237@10 --dense R01_TF_Passage=249-300@10
```

4. Send the actual command, elapsed time, progress and free space to the team log. Report frames by take, separate components, jump times and any other warnings. Check the two lifts, the blue counter, the accessible side door by the wooden box, and the floor plan on the opposite wall. Verify that the map has a single consistent corridor and that the two stepped doors are distinct. A high placement count alone does not settle this.
### Return the outer scene to Abhinav

**After the current build, use the authorised [private draft](https://github.com/mcarkade/namma-space/releases/tag/untagged-777448c7b6a10ac4dbf1).** Keep the active run on 3014ffc. Leave the draft unpublished. This transfer replaces the earlier instruction to hold the export locally. Never use the shared competition Drive for it.

- From the existing build, make `newsac-outer-01.zip`. Include `scene/` with the contents of `output/site/scenes/newsac-outer/` (SPZ, nav.bin and JSON only). Add `reports/` with `report.json`, `frames.json`, `path_check.json`, `map_attempts.json`, `sfm/sfm_report.json`, `sfm/scene/{alignment,scale}.json`, `nav/nav.json` and `storey4/train/cameras.json` where available. Also copy `sfm/sparse/0/cameras.bin` as `reports/raw/cameras.bin` for the original lens calibration. The post-scale `storey4/train/cameras.json` should become `reports/cameras.json`. If the storey number differs, use the actual single storey. These are numeric calibration and pose data. They let us match filmed doorways to the walkable floor. Leave images, descriptors and footage out.
- Inspect the archive. No original media, audio, rendered images, source, weights, environment files or credentials. Report any warnings, even on a successful export. Supply the best usable export even with warnings. If no scene is produced, report the exact failure and clip times first.
- Confirm `gh api repos/mcarkade/namma-space/releases/484841463 --jq .draft` returns true, then upload **only** the reviewed ZIP as a draft asset. Use `gh release upload newsac-private-transfer-16dec newsac-outer-01.zip -R mcarkade/namma-space`. If the tag lookup fails, use the release upload URL from the ID via the authenticated GitHub CLI. Use a fresh suffix for any later revision. Never overwrite or publish. Log the file name, size and SHA-256 in [experiments.md](../experiments.md). We will fetch and verify the asset here.

## Transfer record

Use a new local folder outside Git. Keep the OnePlus unlocked in File Transfer mode. Copy the **27 originals** in [phone.csv](phone.csv) by USB. The two filename columns give the phone path and Abhinav’s working name. Either name passes verification. Keep the phone originals intact.

1. Copy V05 (121123), V07 (121822), V06 (121527) and V08 (122444) first. All four are in `DCIM/Camera`.
2. Finish the camera list for **10 videos and 11 photos**. Skip deleted files. Take only the names in the manifest.
3. Copy the six listed photos from `Android/media/com.whatsapp/WhatsApp/Media/WhatsApp Images`. They end in WA0011, WA0013, WA0018, WA0021, WA0024 and WA0026 with the `.jpeg` extension.
4. From the team repo root, run the read-only check below using an existing Python 3 installation. Replace the example folder with your local copy.

```powershell
python team/capture16dec/verify_phone.py "D:\NewSAC\originals"
```

The 27 files total **2,425,860,001 bytes**. Wait for **27/27** before telling Siddhant he can unplug. Recopy any MISSING or RECOPY files. The 12 additional reference files on Abhinav’s SSD are outside this phone transfer.
