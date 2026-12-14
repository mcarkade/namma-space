# Venue runbook | 16–17 December

Abhinav films and drives the demo. Siddhant logs, checks copies and runs the 5090. Swap when useful. Keep one written timeline of venue access, capture, transfer, processing, corrections and deployment. Use local times. The organizers have not confirmed the slot length, hardware or final file format.

## Before travel

- Both carry student IDs, entry passes, finalist confirmations and the coordinator’s arrival arrangement. Check WhatsApp for the slot. Pack the tested OnePlus, DJI Osmo Mobile 7, chargers, power banks, tape, measure, pen, printed M1–M12, SSD, HDMI adapter, data cables and both laptops. Size phone storage from the measured recording rate with spare room for retakes.
- Keep a clean copy of the repo and [SOP](sop_round3_draft.md) offline. On the 5090 use Linux or WSL2. Verify the intended container, physical disk space, Python dependencies, FFmpeg, ffprobe and Node 22.12+. Check local viewer and phone access without Wi-Fi. Keep USB copying available.
- Run the commands below from the **repository root** in Bash, on the same Linux filesystem as the working files. Choose a new folder for every rehearsal. Keep field intake separate from accepted files.

```bash
export DAY="$HOME/namma-16dec"
export FIELD="$DAY/field"
mkdir -p "$FIELD/videos" "$FIELD/plan" "$DAY"/{incoming,batches,evidence,handover}
cp -n team/measurements_template.json "$FIELD/measurements.json"
cp -n team/capture_log.csv "$FIELD/capture_log.csv"
bash setup/make_handover.sh "$DAY/handover/code.zip"
cp setup/run_zip.sh "$DAY/handover/"
```

Package a committed revision before going offline. Include an image via `--image FILE` only if authorized and cleared. Otherwise use the tested preinstalled image or a permitted host-built image. Record the Docker image ID or SIF checksum. For a separate Apptainer image set `export NAMMA_SIF=/absolute/path/to/namma.sif`. Save a second copy of the exact archive on the SSD.

```bash
bash setup/run_zip.sh "$DAY/handover/code.zip" "$DAY/smoke" test/sample test/sample/measurements.json --id sample --name Sample --steps 7000
cd "$DAY/smoke/namma_space"
cat output/work/sample/report.json
bash namma.sh --serve
```

Open the sample, confirm it loads and inspect the report. Stop the server with Ctrl+C. Keep the smoke extraction intact. Return to the repository root for field work. A one-room run cannot validate stairs, overnight timing or venue quality.

## Visual review

Abhinav reviews the rehearsal build before leaving at 3 pm IST on 15 December. Repeat on the final venue build before sharing it. Use the latest organizer instructions and recheck anything changed on site.

- [ ] Start in a fresh browser profile on the presentation laptop. Walk every floor, room and stair both ways. Inspect turns, blank walls, reflective floors and the edges of the capture. Check loading, movement, mouse look, pause, resume, settings and the tour.
- [ ] Search, open labels, jump to a place, set a map waypoint, follow a detour and change floors. Test Guide me, manual takeover and rerouting. Review every destination against the plan and check the exported edits on the second laptop. Where offered, try the [lift, linked entrance, photo and QR code](../viewer/README.md#optional-venue-features).
- [ ] On the OnePlus, check recording, marks, portrait controls, map gestures and a real AR walk. Confirm alignment, drift, stairs, realignment and arrival.
- [ ] Read every page of each PDF and the pitch materials. Watch any demo recording in full with sound. Rehearse the live route, offline backup and exact ZIP launch.

## Arrival and capture | Wednesday 16

**Abhinav** confirms room boundaries, marker and camera permissions, filming around people, handover cutoff, re-entry after training, pitch arrangements and whether our build can be shown. **Siddhant** confirms GPU runtime, upload size, job launch, where the site and logs come back, and the time for a second attempt. Record the answers. Reserve time for refilming before leaving.

1. Photograph the supplied plan. Walk the venue once. Mark access restrictions, door names, every staircase and any crowded areas. Choose two separated visible places for AR and a third to check alignment. Reserve a return slot after export for a physical walk.
2. Follow the [capture SOP](sop_round3_draft.md). Fill in the survey before each floor. Record official names by floor, even repeats. Record total risers and the count per flight, widths, camera height and forward lens offset. Add marker pairs and measured distances. Hold back a separate distance for validation.
3. Film from a logged stand, hold still for three seconds and repeat at the end. Cover turns and floor edges. Carry a room take through the doorway and back into common corridor detail. Make each plan marker an endpoint of a kept take. Shoot each stair direction separately. Give the second staircase the letter B. Keep people out of frame if possible.
4. Copy each completed batch immediately. For the app, use PowerShell on the connected Windows laptop with a fresh destination.

```powershell
$adb = "$env:LOCALAPPDATA\Android\Sdk\platform-tools\adb.exe"
$incoming = Join-Path (Get-Location) ('incoming-' + (Get-Date -Format yyyyMMdd-HHmmss))
& $adb pull /sdcard/Android/data/org.nammaspace.capture/files/captures/ $incoming
```

Transfer just the relevant files into a new flat Linux batch folder. Keep the MP4, `_poses.csv`, `_marks.csv` and `_meta.json` together. For stock video copy the originals by USB and use `--stock` on takecheck. Keep original filenames in the log. A retake gets a new number. Move rejected copies out of all build input folders.

### Before leaving each floor

Siddhant runs both commands from the unpacked smoke folder. Use a new batch name each time. The quick check does not train. It has its own workspace under `output/checks`.

```bash
cd "$DAY/smoke/namma_space"
BATCH="$DAY/batches/ff01"
python pipeline/takecheck.py "$BATCH" --decode
bash namma.sh "$BATCH" "$FIELD/measurements.json" --check --id ff01
```

Check each result, even when the other succeeds. Inspect path drawings, saves, blur, signs, gaps and the named times on the original. Recopy a faulty transfer before refilming. If the stairs line says the two takes are apart, film both stairs takes again from the same marked spots. Two different staircases between the same floors need different letters (`StairsA`, `StairsB`). As soon as the next corridor is ready, check both corridors with their joining stair takes in another batch. A known single rise can be compared with `--floor-to-floor METRES`. Do not apply a single height to unequal floor pairs. Keep the final accepted files directly under `$FIELD/videos/`. Back up the originals.

While Abhinav films, Siddhant traces the plan at `http://localhost:5173/plan.html` with `python3 -m http.server 5173 --directory viewer/dist` in the extracted folder. Follow [place fitting](plan_places.md). Optional offline labels use the environment with RapidOCR.

```bash
python pipeline/plan_read.py "$FIELD/plan/plan_GF.jpg" --floor GF --names "$FIELD/measurements.json" --output "$FIELD/plan/GF-draft.json"
```

Import the draft, correct every door and missing name, and save the combined plan to `$FIELD/plan/plan.json`. Check every room and join against the sketch. Record all pending checks, missing access and retakes.

## Handover and build

Use the instructions confirmed on site. If they want one ZIP and an external Bash launcher, return to the **repository root**. The packer copies only the survey, log, optional plan and flat accepted video set with matching sidecars. Review the log for private details and rejected files before packing. Keep the team’s original log. Verify the final size against the agreed transfer method.

```bash
python setup/prepare_venue.py "$DAY/handover/code.zip" "$FIELD" "$DAY/handover/venue.zip"
cd "$DAY/handover"
sha256sum venue.zip run_zip.sh > SHA256SUMS
sha256sum -c SHA256SUMS
bash run_zip.sh venue.zip "$DAY/build" --id venue --name "Techfest venue" --map-tries 2 --plan input/plan/plan.json
```

Give the operator the same launch line with their fresh destination. Replace the display name. Omit the plan option if the plan is late. People masking is on by default; add `--no-people` only if it fails on the host. Use `--detect-places` only if needed, tested, cleared and available on the host. Keep the same inputs and options for the 5090 copy. Record the start time. Do not wait for a queue before starting the local run.

**Time decision.** Subtract upload, place review, AR access and a full offline rehearsal from the actual cutoff. Compare what remains with the first-attempt and retry estimates printed after frames. The old hostel estimate is 3.9 h for one attempt or 6.2 h for two on the reference configuration. It excludes queueing and optional passes. Replace this estimate with the measured hostel build time on the chosen hardware. Do not promise the same duration for CPU matching or a larger venue.

**Recovery.** Read `output/namma.log` in `$DAY/build/namma_space`. To resume, enter that folder and repeat the same command starting at `bash namma.sh --id venue ...`, with all original options. Do not unpack over a run. A new name list alone need not retrain. Back up edited pins before rerunning. A replaced clip with unchanged size and time needs `--redo frames`.

- Bad join or missing floor while on site → re-film the overlap and check again. After departure, keep a connected portion, use a separate ID for an isolated floor with measured lens height, and tell the jury what is missing. Never imply an unverified connection.
- Failed floor training → inspect the automatic smaller retry. Resolve disk, memory or runtime errors first. If no model is produced, use the last verified build and name its coverage.
- A quality warning can accompany a usable site. If the report says `published: false`, the visible site can be stale. Check the selected ID and timestamps. Never infer success from the scheduler alone.

## After export

Siddhant preserves a copy of the site and report. Abhinav checks every name and doorway. In Bash from the chosen extraction run

```bash
cd "$DAY/build/namma_space"
export SITE="$PWD/output/site" RUN="$PWD/output/work/venue"
export SCENE="$SITE/scenes/venue"
cat "$RUN/report.json"
bash namma.sh --serve
```

1. Verify the reported floors, camera placement, retained areas, landing, matched markers and independent tape distances. If fitting a late plan, run `python pipeline/places.py --scene "$SCENE" --plan "$FIELD/plan/plan.json"` before manual edits. Inspect `plan_fit.json`. Correct an ambiguous fit by hand.
2. Open `http://localhost:8080/?scene=venue&edit=1`, press **T**, review suggestions and **Still to place**, then verify every arrival position. **Export the reviewed list and replace the actual site’s `pois.json`.** A browser edit alone stays on that device.
3. In another shell with the same variables, or after stopping the server, save the checks.

```bash
python pipeline/acceptance.py "$SCENE" --run "$RUN" > "$DAY/evidence/acceptance.json"
cat "$DAY/evidence/acceptance.json"
cp "$RUN/report.json" "$DAY/evidence/"
```

Read every problem. Correct what you can and rerun. Choose a route from `routes.examples.detours` whose obstruction exists in reality. Try both stair directions and the return trip. Verify search, jump, manual walking, Guide me, labels, map waypoint, Escape and resume in a **fresh browser profile** on the second laptop. Back up the entire verified site. Do not rebuild it over the edited copy.

## Phone, evidence and pitch

Allow about 45 minutes on site after export if permitted. Start the accepted site on the USB host. From Windows PowerShell run `& $adb reverse tcp:8080 tcp:8080`. On the phone open `http://localhost:8080/?scene=venue`. A plain HTTP LAN address can load the page without enabling WebXR. Confirm a reload offline. Wait for **Ready to explore** before unplugging. Unplug only after verifying the loaded scene persists.

Align at two visible named points about 6 m apart. Use **Check** at a third named point and record drift before correcting it. With a spotter, test stairs, the correct floor, arrival and realignment. Save the actual venue recording. If the phone fails, keep the desktop live and identify any backup by venue and date.

Save the field log, plan, route report, tape comparisons, hardware, real elapsed time, failed checks and corrections. Use these in the [pitch](pitch/pitch_outline.md) and [Q&A](pitch/qa_bank.md). On Thursday 17 check HDMI, scaling, power, offline reload and the actual keyboard. Rehearse twice. End the demo before ten minutes and leave the site ready for five minutes of questions.
