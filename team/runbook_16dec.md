# Namma Space · Field runbook

[Printable field guide](print/round3-field-guide.pdf) · [Recording sequence](sop_round3_draft.md#3-record-a-connected-walk) · [One continuous recording](sop_round3_draft.md#one-continuous-recording)

**Abhinav** films and leads the demo. **Siddhant** measures, logs, checks copies and runs the 5090. Swap when needed.

## 1. Today · Monday 14 December

1. **Choose the camera.** Read the [SOP](sop_round3_draft.md) together. Choose two exact landmarks per floor. Printed sheets are optional. The updated app is installed. Run [phone tests 1–3](phone_session_13dec.md) for image quality, shutter, 10 m out and back with and without the gimbal, and two turn tests. Tap **Mark place** unless the shutter adds one mark per press. Use stock video and log places by hand if tracking or quality fails.
2. **Recapture the hostel.** Follow the [floor routine](#floor-routine). Keep tests separate. If volunteers are available, repeat an empty stretch with people crossing to test masking.
3. **Start the [full build](#handover-and-build)** from the [latest ZIP](#before-travel). Leave the 5090 plugged in and awake. Logs save automatically. Use Sharanga for extra tests if available.
4. **Walk the [existing hostel in AR](phone_session_13dec.md#5-walk-with-ar)** while it builds. Measure drift, test both stair directions and save two or three clips. Log heat, battery and storage.

## 2. Tomorrow · Tuesday 15 December, before 3 pm IST

- **Siddhant** checks the model against tape, earlier views and [route results](#after-export). Record elapsed time, retries and masking. Retest changes. Run the final ZIP offline in a fresh folder. Copy the ZIP, checksums, launcher, image and verified site to the SSD.
- **Abhinav** completes the [visual review](#visual-review). Both rehearse twice and practise questions. Try an unfamiliar building if time and access allow.
- **Both** pack IDs, passes, confirmations, coordinator details, laptops, OnePlus, DJI, SSD, USB and HDMI adapters, chargers, power bank, hotspot, tape, measure and pen. Check physical disk space and phone capacity.

## 3. IIT Bombay · 16–17 December

**Wednesday 16** · Follow the on-site instructions for access, filming, delivery, processing and re-entry. Leave time for retakes, one mapping retry and review.

1. Walk the assigned area. Photograph the plan where permitted. Note restricted areas, official names by floor, stairs and three AR points. Find a route with a blocked shortcut.
2. Follow the [floor routine](#floor-routine). Abhinav reviews the accepted footage, survey, log and outgoing files before handover.
3. Plan for the organizers to run the main build on their GPU. Siddhant prepares the [ZIP and launcher](#handover-and-build) and runs a 5090 backup where allowed.
4. [Check the returned site](#after-export), do the [phone walk](#phone-walk) if allowed and repeat the [visual review](#visual-review). Save reports, clips and the build timeline. Use measured venue results in the pitch.

**Thursday 17** · Check slot, projector, power, scaling, keyboard and offline reload. Rehearse the route. Both should cover capture, reconstruction, places, navigation and scaling. Allow 10 minutes live and 5 for questions.

### Floor routine

- **Survey.** Fill the [template](measurements_template.json) in cm. Measure lens height and offset, widths, risers, tread depth and intermediate landing height. Enter actual `flights` counts and total `steps`. Hold back one length for validation.
- **Film.** Follow the [out and back route](sop_round3_draft.md#3-record-a-connected-walk). Use each reference as a section endpoint. Keep the same view across a restart. At each entrance show the sign or object from two positions, mark the arrival once and log its name. With stock video log the time.
- **Stairs.** Mark foot, middle landing and top. Film up and down separately on the same line. Match each endpoint and landmark for 3–5 seconds. Include several metres of corridor. Give each staircase its own letter in both directions.
- **Check before leaving.** [Check each floor](#check-commands-on-the-5090), then both corridors with their joining stairs. Recopy bad transfers. Refilm gaps or broken joins with fresh numbers. Keep two copies of originals, sidecars, survey, plan and log.

### Visual review

Abhinav checks the rehearsal before travel and the venue version before sharing. Keep the repo private.

- [ ] Laptop offline, fresh browser profile. Check load time, frame rate, WASD, mouse, Escape, resume, settings, tour, rooms, turns, shiny surfaces and stairs.
- [ ] Search by floor and name. Test labels, jumps, waypoints, detours, **Guide me**, takeover, rerouting and [applicable extras](../viewer/README.md#optional-venue-features).
- [ ] Phone in portrait. Check marks, gestures, alignment, drift, stairs, recovery and arrival.
- [ ] Read all PDF pages and slides. Watch recordings with sound. Test the backup laptop. Review privacy and approve the exact files before submission or public release.

## Command reference · Siddhant

### Before travel

<details>
<summary>Pack a committed revision and test an offline launch</summary>

Start in the repository root in Linux or WSL Bash on the 5090. Use a fresh kit folder for each revision, then reuse that tested extraction on site. Build while dependencies are available. Check [licences and notices](../docs/licences.md). Include an image with `--image FILE` only when allowed. Otherwise use the tested local image. Keep its ID or checksum.

```bash
export REPO="$PWD"
export KIT="$HOME/namma-$(git rev-parse --short HEAD)"
mkdir -p "$KIT"
bash setup/make_handover.sh "$KIT/code.zip"
cp setup/run_zip.sh "$KIT/"
docker image inspect namma-space --format '{{.Id}}'
```

Disconnect the network for the rehearsal. This sample tests launch. Use the hostel for stairs.

```bash
cd "$KIT"
sha256sum code.zip run_zip.sh > SHA256SUMS
sha256sum -c SHA256SUMS
bash run_zip.sh code.zip "$KIT/smoke" test/sample test/sample/measurements.json --id sample --name Sample --steps 7000
cd "$KIT/smoke/namma_space"
cat output/work/sample/report.json
bash namma.sh --serve
```

Open `http://localhost:8080/?scene=sample`. Stop the server with Ctrl+C. In new shells restore `REPO`, `KIT`, `DAY` and `FIELD` to their original paths.

</details>

### Check commands on the 5090

<details>
<summary>Set up each visit, copy takes, check one floor or a join, and trace the plan</summary>

In Bash use a fresh `DAY` per visit. Change `14dec` to `16dec` on site. Include the visit date in batch IDs if reusing the smoke extraction.

```bash
export DAY="$HOME/namma-14dec"
export FIELD="$DAY/field"
mkdir -p "$FIELD"/{incoming,checks,videos,plan} "$DAY"/{evidence,handover}
cp -n "$REPO/team/measurements_template.json" "$FIELD/measurements.json"
cp -n "$REPO/team/capture_log.csv" "$FIELD/capture_log.csv"
```

For app takes use Windows PowerShell. For stock video copy the originals over USB.

```powershell
$adb = "$env:LOCALAPPDATA\Android\Sdk\platform-tools\adb.exe"
$incoming = Join-Path (Get-Location) ('incoming-' + (Get-Date -Format yyyyMMdd-HHmmss))
& $adb pull /sdcard/Android/data/org.nammaspace.capture/files/captures/ $incoming
```

Transfer originals to `$FIELD/incoming`. In Bash choose a fresh ID for each batch. Copy the selected videos and matching `_poses.csv`, `_meta.json` and any `_marks.csv` or reviewed `_sections.csv` directly into `$BATCH`.

```bash
cd "$KIT/smoke/namma_space"
ID=14dec-ff01
BATCH="$FIELD/checks/$ID"
mkdir "$BATCH"
```

For a single recording, verify the [section times](sop_round3_draft.md#one-continuous-recording) first. Keep the same file set in the checked batch and the accepted videos. Run both commands. For stock footage add `--stock` to the first.

```bash
python pipeline/takecheck.py "$BATCH" --decode
bash namma.sh "$BATCH" "$FIELD/measurements.json" --check --id "$ID"
```

Check marks, paths, blur, missing frames and stair separation at the reported times. Log both verdicts. Copy only accepted sets into `$FIELD/videos` with no subfolders.

While Abhinav films, serve the [plan editor](plan_places.md) in another terminal.

```bash
python3 -m http.server 5173 --bind 127.0.0.1 --directory "$KIT/smoke/namma_space/viewer/dist"
```

Open `http://localhost:5173/plan.html`. Set scale, trace each floor, mark staircases and move names to doors. To read labels from a photo, use the tested RapidOCR environment in the extracted folder. This example uses the ground floor.

```bash
python pipeline/plan_read.py "$FIELD/plan/plan_GF.jpg" --floor GF --names "$FIELD/measurements.json" --output "$FIELD/plan/GF-draft.json"
```

Import the draft if used. Save the reviewed plan as `$FIELD/plan/plan.json` alongside its source images.

</details>

### Handover and build

<details>
<summary>Pack accepted inputs, start the build and recover an interrupted run</summary>

The packer includes original videos, matching logs and section files, survey and optional plan JSON. It leaves plan images local. Review the log and retain a private original. Check the transfer size against the announced instructions.

```bash
cd "$DAY/handover"
python3 "$REPO/setup/prepare_venue.py" "$KIT/code.zip" "$FIELD" venue.zip
cp "$KIT/run_zip.sh" .
sha256sum venue.zip run_zip.sh > SHA256SUMS
sha256sum -c SHA256SUMS
```

Use a fresh destination for each new build. Give the operator the same launch line with their destination. Replace the example name for the hostel. Omit `--plan input/plan/plan.json` if no plan was packed. People masking runs automatically. Check the report for failures. Use `--no-people` for a deliberate fallback. For the rehearsal add `--detect-places` to test sign and object detection. At the venue keep it if the image and runtime allow. The rehearsal command below includes all three. Omit the detection flag if the host cannot run it.

```bash
bash run_zip.sh venue.zip "$DAY/build" --id venue --name "Techfest venue" --map-tries 2 --plan input/plan/plan.json --detect-places
```

Record the start time. If interrupted, inspect `$DAY/build/namma_space/output/namma.log`. From `$DAY/build/namma_space` resume with `bash namma.sh` and the original flags. Keep the existing extraction. Back up edited pins before rerunning. For a replaced clip with unchanged size and time add `--redo frames`.

If a floor fails, check disk, memory and the smaller training retry. Keep verified connected areas and disclose missing sections. Show isolated floors separately. Never route across a missing join.

</details>

### After export

<details>
<summary>Verify the returned site, correct pins and check routes</summary>

Use the actual returned extraction and matching report. The example uses the local backup path. Preserve a clean copy first.

```bash
cd "$DAY/build/namma_space"
export SITE="$PWD/output/site" RUN="$PWD/output/work/venue"
export SCENE="$SITE/scenes/venue"
cat "$RUN/report.json"
```

Check `place_detection` and `place_marks` in the report. Save one real example with the source view, proposed name, corrected entrance and route. Distinguish video detections from plan labels and manual taps. Check publication, floors, stair joins, independent tape lengths, markers and warnings. A published scene can still have disconnected floors. If the plan arrived late or needs a permitted local image overlay, run `python pipeline/places.py --scene "$SCENE" --plan "$FIELD/plan/plan.json"` **before manual edits**. Check `plan_fit.json`.

Run `bash namma.sh --serve` and open `http://localhost:8080/?scene=venue&edit=1`. Press **T**. Review suggestions, **Still to place** and every door by floor. Export the reviewed `pois.json` and replace the file in `$SCENE`. Browser edits alone stay on that device. Stop the server with Ctrl+C.

```bash
python pipeline/acceptance.py "$SCENE" --run "$RUN" > "$DAY/evidence/acceptance.json"
cat "$DAY/evidence/acceptance.json"
cp "$RUN/report.json" "$DAY/evidence/"
```

Resolve reported issues and repeat. Check every reachable floor, both directions of each staircase and a real obstruction from `routes.examples.detours`. Preserve the verified site separately from the working copy. Keep suggestion thumbnails out of the visitor copy.

</details>

### Phone walk

<details>
<summary>Open the venue in Android Chrome over USB</summary>

From the verified extraction run `bash namma.sh --serve`. Forward the port from Windows PowerShell on the USB host.

```powershell
& "$env:LOCALAPPDATA\Android\Sdk\platform-tools\adb.exe" reverse tcp:8080 tcp:8080
```

Open `http://localhost:8080/?scene=venue`. Wait for **Ready to explore** and check all floors before unplugging. Choose **Walk with AR**. Align at two visible named points on one floor about 6 m apart. Tap **Check** at a third point before realigning. With a spotter verify both stair directions and arrival at the correct door. Record drift and recovery. If alignment fails, keep desktop navigation live and label any backup recording by place and date.

</details>
