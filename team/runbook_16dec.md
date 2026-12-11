# Namma Space venue runbook

IIT Bombay · Wed 16 Dec 2026 capture and build · Thu 17 Dec pitch

## Day card

- [ ] Get and photograph the plan. Get the dimensions, official place names, access times, and hand-over deadline. Choose the floor order.
- [ ] Tape at least two markers per floor. Measure camera height, stair rise, and control distances. Log each take.
- [ ] Abhinav films. Siddhant copies each floor to the 5090 and runs both checks. Refilm flagged stretches and verify the joins before leaving.
- [ ] Finish the plan. Hand over the tested ZIP, matching image, and checked inputs. Start the same build on the 5090 at hand-over.
- [ ] Check places and routes, serve the site locally, and record two venue AR walks if access and the phone allow.
- [ ] Put venue results in the deck and technical document. Save the walkthrough. On Thu, rehearse with HDMI and the phone offline.

## Start here on either laptop

Read `AGENTS.md`, [MASTER](MASTER.md) sections 2, 6 A/C/F/G/H, 7 and 8, and the [capture SOP](sop_round3_draft.md). The SOP is due to be finalised after the Sun 13 rehearsal. Bring that revision, the printed capture card, and the camera and frame settings that passed rehearsal. Keep them offline on both laptops.

Abhinav's Claude keeps the plan, survey, deadlines, and pitch evidence straight. Siddhant's Claude checks the actual copies on the 5090, tells Abhinav which clip and time to refilm, and watches the build. People handle filming, measurement, venue access, and submission. If a session loses internet, use the printed steps and exchange results in person or over USB. Test the hotspots, Tailscale SSH to the 5090, and Sharanga login from a hotspot before travel. Keep the capture phone free of hotspot duty during takes.

Use a venue folder on fast Linux storage on the 5090. Keep a second copy on the USB SSD. In Bash, set `DAY` to the absolute venue folder and `FIELD` to `$DAY/field`. Use the matching local paths on Abhinav's laptop.

| Path under the venue folder | Contents |
|---|---|
| `field/incoming/` | Original copies from the phone, including rejected takes. Keep the phone originals too. |
| `field/videos/` | Accepted videos and matching pose CSVs in one flat folder. |
| `field/checks/` | A separate snapshot and verdict for each floor or join check. |
| `field/measurements.json` | Tape survey and display names for the floors. |
| `field/names/<floor>.txt` | One official destination name per line, by survey floor code. |
| `field/plan/` | Plan photos, `plan.json`, marker layout, and sign photos. |
| `field/capture_log.csv` | Take ledger, including refilms and decisions. |
| `handover/` | Exact ZIP, image if separate, and the input list and run command. |
| `evidence/` | Deadlines, build logs and reports, scene choice, and recordings. |

Keep photos, video, scenes, and checkpoints outside Git.

### Assumptions to confirm at arrival

| Working assumption | If it changes |
|---|---|
| About three hours of capture. All H+ times below are relative to arrival, in IST. | Write down the actual cutoff. Reserve the last part of the slot for copies, joins, and refilms. If the slot shrinks, finish a connected route and its official places first. Record missed coverage. |
| Any building. Expect a rough plan, dimensions, and names. Multiple floors, rooms, crowds, and stairs are possible. | Sketch missing plan details and tape a reference dimension. Log observed signs while waiting for the names list. Use taped camera height for a single floor. If a wing or floor has no usable join, capture it as a separate scene where permitted. Keep lift rides out of the staircase set. |
| The organizer GPU supports NVIDIA compute capability 7.5 or newer, possibly with 24 GB. No SSH to their machines is expected. | Confirm their runtime, driver, disk and file limits at check-in. Provide the matching image. Start the 5090 build regardless. |
| A small code ZIP with the image beside it is allowed. Either machine's build can be shown. | Confirm submission rules and which export can be shown. If they require one archive, use the image-in-ZIP option. Give both runs the same delivered ZIP and footage. |
| One night for the build and one mapping retry. The pitch and AR slots are open until confirmed. | Work backwards from the actual pitch, leaving time for acceptance and recording. Use rehearsal timings to choose capture scope and frame settings. Move the AR walk to the first permitted slot after export. |
| No stage internet. Power, HDMI, rehearsal access, and AR re-entry need confirmation. | Bring the offline site, phone, deck, and clips even if Wi-Fi is offered. Test the actual display and USB setup. Use the recordings if re-entry is denied. |

## Wed 16, H+0 to H+1 · Survey, mark and start filming

| Abhinav | Siddhant |
|---|---|
| Get the organizers' plan, dimensions, and names. Confirm access, hand-over and AR times. Walk the route, agree capture order, and start filming. | Photograph each plan. Type the names by floor. Copy the survey template, tape and measure the first floor, and ready the plan editor and the 5090. |

1. Walk the proposed route. Identify the rooms, doors, landings, and corridors that have to join. Complete one floor at a time. Arrange the next floor's first corridor take so it can verify the stair join. If a crowd blocks an area, book a return within the capture slot.
2. Copy [the survey template](measurements_template.json) to `field/measurements.json`. Fill `floor_names` with the video codes and actual display names. Measure floor-to-lens `camera_height_cm` as held during filming. For each joined floor pair, enter several riser heights, steps, and tread. Log taped corridor, room, door, and marker distances against labels on the plan. Remove example entries and omit untaped lengths. Tag optional staircase width and flight checks by letter for B and later. `team/measurements_template.json:1–25`, `README.md:22–34`.
3. Check OnePlus, gimbal, charger and power banks, phone storage (SOP target 60 GB), 5090 power and disk, USB SSD and image, tape and laser measure, masking tape and pen, marker sheets, HDMI and USB-C cables, and printed cards. Use the camera mode that passed rehearsal. The draft uses landscape, main lens at 1×, 1080p30, locked focus and exposure, Do Not Disturb, and airplane mode. The launcher needs at least 40 GB free at `output/`. Check the underlying drive as well on WSL. `team/sop_round3_draft.md:7–19`, `namma.sh:60–74,117–118`, `README.md:14–20`.
4. Tape at least two well-separated numbered markers per floor at landmarks you can find on the plan. Use corridor ends and junctions. Mark each staircase at its foot and upper landing, and room doors as the SOP calls for. Tape printed sheets flat with permission. If tape is prohibited, photograph identifiable floor features and use those as references. Print M1–M12 on A4 at 100% before travel and measure one black square at 16.9 cm. `setup/make_markers.py:1–22`.

   ```bash
   python setup/make_markers.py Namma_markers_M1-M12_A4.pdf
   ```

5. Log each marker's ID, floor, exact spot, photo, and taped distances on the sketch. Mark those same points in the editor. Measure the rehearsed gimbal hold offset and note the camera heading at each endpoint. Keep IDs unique within a scene. Photograph enough detail to restore the exact points for AR. Remove the tape when the organizers require it. `team/MASTER.md` §6 C and §7 Fri 11.
6. Start `capture_log.csv` with `take,floor,area,start_marker,end_marker,original_file,pose_file,notes,verdict`. Add one row per attempt. For stairs record both floors, direction, and staircase letter. Keep rejected takes and their replacements in the log. `team/sop_round3_draft.md:64–80`.

## H+1 to H+2 · Finish floors, copy and check

| Abhinav | Siddhant |
|---|---|
| Film connected rooms, corridors, and stairs. Call out take and marker IDs. Stay available for refilms. | Tape and log markers first. Trace the plan while Abhinav films. At breaks, copy each finished take to the 5090. Run both checks and read back the filename, time, problem, and fix. |

Repeat for every floor, starting in the first hour as soon as its markers and survey are ready. Keep the last block for verifying joins and refilms.

1. Start and end at a logged marker and stand still for three seconds. Film the sheet as rehearsed. Walk slowly and follow the SOP's level, angled, low, and high passes. Make wide, slow turns with a door, floor edge, or tiles in view. If a passer-by crosses the take, keep moving if safe and review that stretch.
2. Join each room to its corridor **in the same take**. Start in a stretch covered by the corridor take, film the room to the SOP, and return through the door into the shared stretch. Keep several metres and visible details in common.
3. Film each direction of each staircase in its own take. Start on the named floor, overlap its corridor, follow the flight and landing slowly, and finish in the other corridor. Use names such as `R03_Stairs_GF-FF.mp4` and `R04_Stairs_FF-GF.mp4`. Use `StairsB` for a second staircase. Keep only one accepted take per staircase and direction. `team/sop_round3_draft.md:28–55`, `README.md:24–27`, `pipeline/takecheck.py:75–116`.
4. Copy originals and check file sizes and playback through the end. Rename each chosen pair with the same stem, such as `R01_GF_Corridor.mp4` and `R01_GF_Corridor_poses.csv`. Keep filmed order in the `R` numbers. Copy accepted files into `videos/`. Give a retake a fresh number and move the replaced pair outside the active input tree, including its subfolders. `pipeline/arcore.py:37–39`, `pipeline/common.py:52–68`, `namma.sh:52–56`.
5. After each floor is copied, check its flat snapshot of video and pose pairs. When the adjacent floor's first corridor take is ready, check a join snapshot containing both corridors and the stairs. Before hand-over, run the complete accepted set if time permits. Track the verdicts in the log. If the cutoff comes first, record which verdicts are pending.

For the capture app, use the rehearsed ADB pull on the 5090's Windows host. Set `$Incoming` to the absolute Windows path of `field/incoming/`. If using the stock camera, copy its MP4 or MOV directly over USB. `team/phone_session_13dec.md:28–39`, `team/sop_round3_draft.md:83–89`.

```powershell
$adb = "$env:LOCALAPPDATA\Android\Sdk\platform-tools\adb.exe"
& $adb pull /sdcard/Android/data/org.nammaspace.capture/files/captures/ $Incoming
```

### Check commands on the 5090

From the tested, unpacked ZIP root in WSL Bash, set `BATCH` to the snapshot path. Use a new `--id` for every check snapshot or revision. Run the second command in a separate terminal with NumPy, Pillow, and ffprobe installed, against the same copies.

```bash
bash namma.sh "$BATCH" "$FIELD/measurements.json" --check --id check-gf-01
python pipeline/takecheck.py "$BATCH"
```

`namma.sh:33–46,132–140`, `pipeline/run.py:463–469,514–548`, `README.md:45–51`, `pipeline/takecheck.py:15–19,29–41,157–184`. The quick map uses 960 px frames and maps every fourth sample by default. Treat 10–20 minutes as the launcher's estimate. For a known single floor pair, add `--floor-to-floor` followed by its taped rise in **metres**. The flag compares one height against every adjacent pair in the snapshot and uses a rough scale. Omit the flag for a snapshot with unequal rises. The full build checks tape scale, phone motion agreement, and walkability later. `namma.sh:7`, `pipeline/run.py:90–95,368–409,490–491,545–575`, `README.md:91`.

If a take has a fully taped walking line, add `--tape R01_GF_Corridor=12.4` to `takecheck.py`, using the actual take stem and total metres walked. The distance between corridor ends does not describe multiple passes. `pipeline/takecheck.py:119–154,157–167`.

| Verdict | Action |
|---|---|
| `takecheck` exit 0 | Check the path drawing, playback, and coverage. The reported video and pose checks passed. |
| `takecheck` exit 1 with `FILM AGAIN` | Correct bad names, reversed floor codes, or the video and CSV pairing and rerun. Keep only one duplicate stair direction. Recopy an unreadable transfer first. If the original is broken, or tracking drops below 90%, jumps faster than 3 m/s, or video and pose spans differ by over 1 s, refilm that take after checking light and tracking. Split stair round trips into two takes. Verify any tape mismatch over 3% against the actual walked line. |
| Missing pose CSV | For intentionally filmed stock video, log the expected warning, check playback and stair direction by hand, and use the mapping verdict. If the recording app was meant to supply poses, recopy the matching CSV or refilm. |
| Tool or malformed file error | Fix the input or missing tool, then rerun. Preserve the error and log manual checks while the crew is still on site. |
| `--check` exit 0, `GOOD - safe to leave.` | The quick map reports one piece, at least 95% of frames placed overall and per group, and no listed issues. Also check plan coverage and marker evidence. |
| `--check` exit 5, `RE-FILM` | Use the printed clips and times. Refilm blur with a steadier pass. Refilm unplaced spans or split pieces with slow overlap into the main map. For jumps, film a wider turn and keep details in view. For a bad stair end, fix lighting and shoot overlap on both floors. If only the rough height check failed, verify the tape and inspect the stair join before deciding. |
| Full strict build exit 6, or field check lists a split | On site, refilm the join into the main map and recheck. After hand-over, build what was placed with `--publish-anyway` and build the unjoined part as a separate scene if time allows. A strict full build can also exit 6 for too few frames placed. |

`pipeline/takecheck.py:21–26,75–154,164–184`, `pipeline/run.py:127–146,368–458,545–563`, `team/MASTER.md` §6 C. A normal full `namma.sh` run adds `--publish-anyway`. The quick field check still exits 5 for a failed verdict. Leave `NAMMA_STRICT=1` out of the overnight runs. `namma.sh:49–53`.

### Trace the plan while filming

With dependencies installed before travel, run `npm run dev` from `viewer/` and open `http://127.0.0.1:5173/plan.html`. For the pre-built editor, run `python3 -m http.server 5173 --directory viewer/dist` from the unpacked ZIP. `viewer/package.json:7–11`, `viewer/README.md:69–81`, `viewer/vite.config.js:32–39`, `namma.sh:26–30`.

1. Add each floor by its survey code and choose its plan photo or straight screenshot. In **Set scale**, click both ends of a dimension from the organizers and enter metres. Tape a span if the provided dimension is missing or unclear.
2. Trace corridor centrelines and widths, and polygons for open walkable areas. Mark stairs and the floors they lead to. Mark lifts where shown for plan reference. Mark the exact taped IDs. Keep a dimensioned sketch if the editor or photo fails.
3. If `pipeline/plan_read.py` and **Read places from the plan** are in the tested checkout, run the command below for each floor with its own photo, code, and names. Use the offline RapidOCR environment prepared before travel. Load the draft with **Read places from the plan** and move text-centred pins to their doors. If OCR fails or omits a name, use **Paste names** and place it by hand. Check against the official text list. `pipeline/plan_read.py:179–190,267–296`, `viewer/plan.html:45–49`, `viewer/src/plan-editor.js:498–532`.

   ```bash
   python pipeline/plan_read.py "$FIELD/plan/plan_GF.jpg" --floor GF --names "$FIELD/names/GF.txt" --output "$FIELD/plan/GF-draft.json"
   ```

4. Use **Download plan.json** after each floor. Keep the original-named images beside it and test **Open plan**. The browser draft can retain unplaced names outside the exported plan. Keep both laptops' copies current. `viewer/README.md:69–81`, `viewer/src/plan-editor.js:535–546`, `team/plan_places.md:7–9,38–42`.

## H+2 to hand-over · Finish joins and freeze the inputs

| Abhinav | Siddhant |
|---|---|
| Refilm flagged stretches. Review places and coverage, confirm hand-over instructions, and deliver the package. | Check replacements and joins. Verify the final input set against the log. Check the ZIP and image. Start the 5090 build at hand-over. |

1. Keep the last part of the capture slot for copies, checks, and refilms. If a check is pending at cutoff, record it and preserve the footage. After hand-over, refilming is closed. `AGENTS.md` rule 1.
2. Use the exact archive tested from an empty folder on Tue 15 if the rules match. If the format changes, rebuild from the last tested committed code in time for a fresh extraction and smoke run. The packager archives `HEAD` and runs `npm ci`. Build before going offline. For the small ZIP, keep the tested image beside it. For an image inside the ZIP, pass `--image` after the output path. `setup/make_handover.sh:4–17,24–41,44–51`, `README.md:14`.

   ```bash
   bash setup/make_handover.sh "$DAY/handover/namma_space.zip"
   ```

   If one file is required, choose the matching image below. Repeat `--image` in the same command only if both are needed and the size is allowed. Build the Docker archive before travel with `docker save namma-space | gzip > namma-image.tar.gz` after testing that image. An existing Docker `namma-space` tag takes precedence over the file. Check that the host uses the tested image. `setup/make_handover.sh:5–17,44–51`, `namma.sh:78–118`.

   ```bash
   bash setup/make_handover.sh "$DAY/handover/namma_space.zip" --image "$DAY/handover/namma-image.tar.gz"
   bash setup/make_handover.sh "$DAY/handover/namma_space.zip" --image "$DAY/handover/namma.sif"
   ```

3. Hand over by the **confirmed deadline**, as soon as the final copies and checks are ready. H+3 is the working target if the slot is three hours. Record the actual time and receipt. Give the organizers the ZIP, the matching image if separate, the accepted videos and pose CSVs, the survey, `plan.json` with its images, and the run sheet. Include any extra material they request and permit. Keep identical copies. Record file hashes or verify the copy before starting. List any open coverage issue on the run sheet.
4. Extract the same delivered ZIP into clean folders on both machines. Run from its `namma_space/` directory. Put a separate image beside `namma.sh` as `namma.sif` or `namma-image.tar.gz`. Copy the same inputs to `input/videos/`, `input/measurements.json`, and `input/plan/`. On the 5090 use the tested WSL2 Docker path. If needed set `NAMMA_RUNTIME=docker` there, or `NAMMA_RUNTIME=apptainer` on an Apptainer host. `setup/make_handover.sh:36–51`, `namma.sh:79–129`, `setup/wsl2.md:1–8`.
5. Put the rehearsed `--fps` and `--map-every` values in the run sheet and apply the same settings on both machines. With no override, the code samples 6 fps and maps every sample. The command below budgets one attempt plus one retry. Adjust the count to the confirmed deadline and rehearsal timings. If there is no usable plan yet, omit `--plan` and its path and fit it after export. `namma.sh:33–53,88–97`, `pipeline/run.py:105–120,463–497,514–528`.

   ```bash
   bash namma.sh input/videos input/measurements.json --id venue --name "Techfest venue" --plan input/plan/plan.json --map-tries 2
   ```

   If the tested ZIP includes frame suggestions, put the official names together in `input/names.txt`, one name per line, and add `--names input/names.txt`. If the scan would cost the time needed for acceptance, add `--skip-place-detection` and use the plan and place editor. Use these options only on a ZIP that includes them. If the rehearsal validated person masking and the footage needs it, use `--people`. A change to person masking on a resumed run needs `--redo sfm`. `namma.sh:40–43,98–106`, `pipeline/run.py:495–498,533–538`, `README.md:55–57`.

## First hour after hand-over · Start and watch both builds

| Abhinav | Siddhant |
|---|---|
| Confirm who is running the organizers' copy. Confirm AR re-entry and the stage setup. Save the plan, names, deck, and fallbacks offline. | Watch the 5090 preflight and frame extraction. Record start time, hardware, the printed estimate and the first stage log. Keep the laptop plugged in and awake. |

After frames, the pipeline prints first-attempt and worst-case build times. The estimate scales from a hostel run on an H100 with at least 12 CPU cores. The previous hostel reference was about 5.7 h with one attempt and 13.9 h with all three. Record the estimate and use actual 5090 stage times to update the finish time. Keep `output/namma.log` open and check `output/work/venue/pipeline.log` for the current stage. `pipeline/run.py:59–70,105–120,523–528`, `namma.sh:131–147`, `team/MASTER.md` §6 F.

## Each build hour until export · Recover failures

| Abhinav | Siddhant |
|---|---|
| Own organizer contact. Decide with Siddhant which run can finish in time. Prepare the deck, offline setup, and fallback clips. | Record the current stage each hour. Inspect `sfm/sfm_report.json`, `path_check.json`, `arcore_check.json`, and `map_attempts.json` when available. Save logs before a restart. |

Use the first healthy export that passes acceptance. Reserve time after export to check it and record the walkthrough. Let a healthy run continue while its finish still fits.

| Failure | Recovery |
|---|---|
| Organizer machine cannot run the ZIP | Check driver, GPU capability, usable disk, runtime and image filename. If permitted, switch to the matching supplied image for the other supported runtime. The 5090 runs in parallel. |
| 5090 GPU, disk, or runtime failure | Restore power, space, or runtime access, then resume. Ask for the organizer export through Abhinav. If the rehearsed Sharanga submission is ready, use the same ZIP, image and inputs there in the approved project scratch only. Read the cluster rules, submit only our job, cap it at 12 h, and leave the login node free of compute. Queues can take 6–8 h. |
| Decode fails or survey is refused | Recopy the original or use an accepted alternate with matching poses. If the source cannot decode, omit that clip from the active input set and record the gap. Correct survey errors from the tape notes. A single-floor subset needs its taped camera height. |
| Map folds or floor scales disagree | Let the configured fresh-matching retry run if time allows. Inspect the map attempts and scale checks. After rejected attempts, the normal full run tries to build the last map. If COLMAP placed nothing or there is no floor under the cameras, recover from the other run or a connected subset. |
| Exit 6 or missing map pieces | If strict mode stopped the build, rerun the input command with `--publish-anyway`. The ordinary launcher already sets it. For an unjoined wing or floor, build its accepted video and applicable survey as a separate scene. Use a separate ZIP extraction so the script cannot replace the chosen `output/site`. It can serve on a second port with `bash namma.sh --serve 8081`. |
| A floor fails training | Let the automatic retry halve the Gaussian cap and the image resolution. If it fails again, use the other machine or a separate run with lighter rehearsed settings or a priority subset. Supported training controls include `--cap-max`, `--data-factor`, and `--train-max`. |
| Build threatens the deadline | Keep the healthier run. If neither can finish, start a verified connected subset on a free host with the rehearsed smaller frame budget. Use a separate extraction and record input and flag changes. Keep working exports available. |
| Export or walk checks fail | Read `report.json`, `walkcheck.json`, and the stage log. Normal full builds can publish through placement and walk-check failures. Choose a route clear of the failed stretch or take the better export. If there is no usable site, pursue the second run or smaller export. |

To resume an interruption, repeat the same command in the same extraction. After a survey correction, append `--redo align`. Changed take paths, sizes, or sampling can restart frame extraction. If replacing a clip under the same name, append `--redo frames` because paths and sizes are used for cache checks. Run one build per extraction. Its site and log are shared. `README.md:51,59–71`, `pipeline/common.py:52–58`, `pipeline/run.py:59–74,230–328,463–497,514–523,554–622`, `namma.sh:26–30,49–53,62–129,131–147`, `team/MASTER.md` §3 and §8.

## First hour after export · Finish places and route acceptance

| Abhinav | Siddhant |
|---|---|
| Check the viewer against the plan and the names. Confirm doors, stairs, and AR alignment points. Choose a detour and a cross-floor route if present. | Fit the plan on the chosen site copy, run the route checker, and keep the reports. Serve the exact checked export. |

1. Use the team's `output/site` or copy the organizers' complete site into `output/site` in a separate ZIP extraction. Set `SITE` to the absolute path of that served directory and `SCENE` to `$SITE/scenes/venue`. Use the actual ID from `scenes/index.json` if different. Keep a copy before editing and keep the matching build report.
2. If marker localisation from the takes passed rehearsal and is in the tested build, verify that the scene's `markers.json` has the same IDs and model positions. The format is a dictionary by marker ID, with a zero-based `floor` and `position` in model `[x,y,z]` metres. If localisation is unavailable and the marks are visible, place temporary pins on those points in the editor, export the coordinates, and write them to `markers.json`. Use the actual marked floor positions. If you cannot place the markers reliably, treat the walkable-area fit as a draft, check all pins, and hand-place pins on ambiguous or failed floors. `team/plan_places.md:44–55,68–79`, `pipeline/places.py:356–419,482–503`.
3. If the launcher already ran `--plan`, review its result. If the plan arrived later or model markers improved, run the fit from the unpacked ZIP root in a Python environment with NumPy and SciPy. Inspect `plan_fit.json` for the fit method, ambiguity, marker residuals, snap distance, and problems even if the command exits normally. The fit writes `pois.json` and replaces matching IDs, so fit before hand edits. `README.md:53`, `pipeline/places.py:482–546`, `namma.sh:143–147`.

   ```bash
   python pipeline/places.py --scene "$SCENE" --plan "$FIELD/plan/plan.json"
   ```

4. If `pipeline/detect_places.py` and the suggestions editor are in the tested ZIP, check `output/work/venue/detection_report.json` and the served `suggestions.json`. Use only suggestions that match an observed place. If the chosen venue export has no suggestions and time allows, run detection separately in the rehearsed environment on the run that made that exact scene. Set `RUN` to its `output/work/venue` directory and combine the official names into `field/names/all.txt`, one per line. Use the prepared OCR models and object weights. Skip if the mapped frames, models, or time are unavailable. Keep the plan and manual places as the baseline. `pipeline/run.py:196–214`, `pipeline/detect_places.py:319–361,387–433`, `pipeline/sfm.py:8–13,334–338`, `viewer/src/main.js:83–87`, `viewer/src/navigation-ui.js:229–274`.

   ```bash
   python pipeline/detect_places.py --scene "$SCENE" --poses "$RUN/sfm/scene" --frames-json "$RUN/frames.json" --names "$FIELD/names/all.txt" --report "$DAY/evidence/detection_report.json"
   ```

5. Start the server from the chosen extraction. Open `http://127.0.0.1:8080/?scene=venue&edit=1`. Press **T** for **Edit places**. Review **Check** and any suggestions. Examine flagged pins on the map and in 3D, fix wrong or unsnapped pins, and add missing names. Place each pin at a reachable spot. **Export** the full `pois.json` to `$SCENE/pois.json`. Open the site in a clean browser profile to check the published pins because local edits can override them. `namma.sh:26–30,143–147`, `viewer/README.md:61–81`, `viewer/src/navigation-ui.js:216–274`.

   ```bash
   bash namma.sh --serve
   ```

6. Run the all-pairs checker on the served scene after saving the pins. It checks the `N × (N − 1)` ordered pairs of positioned POIs. Record reached, cross-floor pairs, and routes with a blocked or wrong-height sample. It reports the first failed segment per route and its reason. Exit 1 means failed routes or an input error. With fewer than two placed points, record that route pairs could not be tested. Compare checked pins to the official list and account for any temporary AR pins. `viewer/tools/check_routes.mjs:7–21,24–74`, `README.md:73–78`.

   ```bash
   node viewer/tools/check_routes.mjs "$SCENE" > "$DAY/evidence/routes.json"
   ```

7. Keep `report.json`, `walkcheck.json`, `checks.json`, `plan_fit.json`, `routes.json`, and the names reconciliation with the chosen export. Record path reach, stuck spots, stairs results, and tape comparison. In the viewer, test search and an obstacle detour. Walk every available staircase both ways and a cross-floor route if present. Record failures and skipped cases. `pipeline/run.py:574–622`, `pipeline/walkcheck.mjs:198–213`, `team/MASTER.md` §6 D.

## After local acceptance · Venue AR, deck and backup

| Abhinav | Siddhant |
|---|---|
| Confirm re-entry. Walk to two official places in AR. Approve the deck and any public deployment. | Set up the phone and serve the accepted site. Keep AR recordings, the desktop walkthrough, and evidence on both laptops. |

1. Reserve 45 minutes for AR on site if permitted. Prepare an ARCore Android phone with Chrome and USB debugging tested before travel. With the accepted site serving on port 8080, run the rehearsal's USB reverse setup with the venue port. On the phone open `http://localhost:8080/?scene=venue`. Localhost is a secure context for WebXR. A plain HTTP LAN address may load the site with no AR. Test load and reload offline over USB. Walk unplugged only if the real-phone rehearsal proved the page and route stay loaded. Keep the cable for reload. `namma.sh:26–30`, `team/phone_session_13dec.md:93–114`, `viewer/src/ar.js:33–37`.

   ```powershell
   $adb = "$env:LOCALAPPDATA\Android\Sdk\platform-tools\adb.exe"
   & $adb reverse tcp:8080 tcp:8080
   ```

2. Align at two checked named points at the recorded marker positions. Use the same floor and aim for about 6 m between them. If needed, add two named alignment pins for the AR run and keep their count separate. With a route active, tap **Walk with AR**, stand on the first named mark and tap **I'm here**, then point the ring at the second floor mark and tap **Mark**. If the fit is refused, verify the names and taped separation. AR checks the distance within 12%. `viewer/README.md:83–100`.
3. Walk to two official places and record the phone screen. Use a cross-floor route for one if stairs work. Check the right door, floor cue, chevrons, and drift. Realign if needed, then restart once to check recovery. Record device, routes, observed error, and skipped checks. If AR or access fails, use the actual venue clip if available, then the rehearsal clip labelled by building. A stage outside the scanned space cannot align to the venue. `team/MASTER.md` §6 E and §8.
4. Enter venue numbers in the deck and the **Venue results** table in `docs/technical_document.html`. Use actual capture and build times, floors, placed and total frames, scale error, verified and official POIs, route and cross-floor counts, and the fixes used. Label surveyed and walkable areas by their source. Tie figures to the reports in `evidence/`. Follow the jury order in MASTER. Cover SOP, reconstruction, POIs, navigation, and scalability. Update any older pitch material that assumes AR can align on stage or that a failed check always prevents export. `docs/technical_document.html:353–366`, `team/MASTER.md` §2, §6 I and §12.
5. Deploy publicly only if Abhinav approves, the venue allows it, and the approved hosting project is ready. Check that the exact site copy holds only the intended scene and approved assets. Check that people are masked in anything published. From the linked Vercel project, deploy and verify the URL with a clean browser. Keep the local site ready. `viewer/README.md:26–41`, `team/MASTER.md` §3.

   ```bash
   vercel deploy --prod "$SITE"
   ```

6. Record the finished venue walkthrough after editing the places. Show search, a detour, and a floor change if available. Save a local MP4 on both laptops and the USB SSD. Watch it in full with sound. Save local AR clips and label venue and rehearsal footage by location. If the live site fails, play the verified venue walkthrough. If the venue build never yields a usable export, identify the location of any older footage you show. `AGENTS.md` rule 8, `team/MASTER.md` §8.

## Thu 17 morning · Stage, rehearse and pitch

| Abhinav | Siddhant |
|---|---|
| Confirm the pitch slot. Present and drive the live desktop demo. Call the fallback if the viewer fails. | Set up HDMI, audio, local site, phone, and backup playback. Cover build and verification evidence during Q&A. |

1. Set up as soon as the stage opens. Plug in the laptop and check HDMI, scaling, sound, and controls on the actual display. Start `bash namma.sh --serve` from the chosen extraction. Open `http://127.0.0.1:8080/?scene=venue` and reload offline. Test the demo route. Pre-load the phone, test it in airplane mode, and leave its page open. Keep USB available if it needs to reload. `namma.sh:26–30,143–147`.
2. Rehearse the 10-minute pitch with the venue demo woven through the jury's five topics and practise the 5-minute Q&A. Test the starting place, search, stairs, and offline clips. Show the venue AR recording if the stage is outside the scanned space. If the live viewer fails, switch to the local walkthrough. `team/MASTER.md` §2, §6 E/I, §8.

## Verification status before venue day

- Repo evidence covers an extracted ZIP on the 40-second sample on Sharanga, hostel plan placement with simulated marker positions, and AR in an emulator. Check the latest records for the full ZIP test, 5090 Docker run from an empty folder, real-phone capture and AR, marker localisation, and frame budget before calling any of them passed. `team/MASTER.md` §4, §6 F, §7.
- The bundled test house reached 42 of 42 ordered routes, with 12 cross-floor pairs and zero blocked routes. The place-fit and frame-placement geometry checks passed. The optional OCR runtime tests were skipped in the local environment. The take checker read the sample clip and correctly reported its missing pose log.
- The runbook's commands and options were checked against their source or repo instructions. Venue-sized timing, organizer hardware, real camera and transfer behaviour, AR alignment, and the offline stage demo need venue evidence. Keep the results with the exact export.
