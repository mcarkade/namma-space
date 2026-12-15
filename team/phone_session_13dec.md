# OnePlus 15R · 15 December

Use the [stock camera comparison](runbook_16dec.md) and [physical AR walk](#5-walk-with-ar) today. Sections 1–4 below are optional recorder diagnostics from 14 December. The current recorder uses world poses. The old anchored APK failed on this phone.

## Set up

1. Find two repeatable floor points exactly 10.00 m apart for the line test. Call them T1 and T2. Tile joints work. Printed sheets are optional. Use the [field guide](print/round3-field-guide.pdf) for the separate hostel route.
2. Charge the phone and gimbal. Check storage, AR services and USB debugging. Keep the working 15 December installation. From the repository root in PowerShell set up the test folders.

   ```powershell
   $adb = "$env:LOCALAPPDATA\Android\Sdk\platform-tools\adb.exe"
   $py = '..\work\.venv\Scripts\python.exe'
   $session = '..\captures\15dec\field-tests'
   $src = '/sdcard/Android/data/org.nammaspace.capture/files/captures'
   New-Item -ItemType Directory -Force -Path "$session\quality","$session\line","$session\sync","$session\incoming"
   ```

3. Open Namma Space Capture while online. Read **ARCore terms and privacy**, check the links, tap **Continue** and allow camera access. Check that **ARCore info** reopens the notice between takes. Wait for green **TRACKING**. Use landscape, fixed focus first, Do Not Disturb, battery saver off and fixed screen brightness. After setup, use airplane mode. Re-enable Bluetooth if the gimbal needs it. Check **Saved** after each stop.
4. Before recording, move sideways a few steps in good light with a textured door in view. Return to the start and settle. A green light alone did not prevent position jumps in R96 and R97. If **Check path** appears, finish the take and run the checker. For each test, pull into a fresh destination and keep test files outside the recapture inputs.

## 1. Choose the camera

Walk the same 15 m, including a turn, at the same speed in the same light. Record `R91_FF_App` in the app. While stationary at a doorway, tap **Mark place** once and try the paired gimbal button once. Expect one increment per press. If the gimbal does nothing, double-marks or changes volume, use the screen. Note the expected count. The app controls focus mode. ARCore chooses exposure, resolution and cadence.

Repeat with the stock camera at 1080p30 and 4K30. Use 1×, HDR off, locked focus and exposure and electronic stabilisation off where available. Copy the stock videos over USB to `quality` as `R92_FF_Stock1080.mp4` and `R93_FF_Stock4K.mp4`. Preserve the original files.

```powershell
& $adb pull $src "$session\incoming\test1"
Copy-Item "$session\incoming\test1\R91_FF_App*" "$session\quality"
& $py pipeline/takecheck.py "$session\quality" --stock --decode
& $py pipeline/frames.py "$session\quality" --out "$session\review\frames" --width 1920 --fps 2
& $py -c 'import json,statistics,sys; d=json.load(open(sys.argv[1],encoding="utf-8")); print([(v[0],statistics.median(f["sharpness"] for f in d["frames"] if f["clip"]==i)) for i,v in enumerate(d["videos"],1)])' "$session\review\frames.json"
```

Check that the app line has poses and the expected mark count. The review compares the sharpest frames kept twice a second at up to 1920 px wide. Inspect the same doors, text and turn side by side for blur and exposure flicker. Keep the app if it gives at least 1920×1080 at nominal 30 fps and its median sharpness reaches 80% of stock 1080p. Record the 4K result too. If the app fails, choose stock for the recapture. Still test the app's pose log if it records.

## 2. Check the gimbal and the tape

Record `R94_FF_Line` on the gimbal. Stand over T1 for 3 seconds, walk to T2 at 0.5 m/s, hold 3 seconds, turn and return to T1. Face the original direction and hold 3 seconds. Keep the lens over each endpoint during turns as closely as possible. Repeat handheld as `R95_FF_Hand`.

```powershell
& $adb pull $src "$session\incoming\test2"
Copy-Item "$session\incoming\test2\R9[45]_FF_*" "$session\line"
& $py pipeline/takecheck.py "$session\line" --tape R94_FF_Line=20 --tape R95_FF_Hand=20
```

Require 19.4 to 20.6 m walked, closure under 0.30 m, at least 95% tracked, no jumps, no gaps over 1 second and pose duration within 1 second of the video. Look for roughly 30 poses/s. Compare both path drawings. Jitter and turning with the lens ahead of your feet add distance. Repeat a borderline result with the lens over the marks. If only handheld passes, repeat the quality test handheld.

## 3. Check the video clock

Record `R98_FF_Sync` and `R99_FF_Sync` while stationary. Face a textured doorway for 5 seconds, turn right 90° in about 1 second, hold for 3 seconds, turn back in 1 second and hold for 3 seconds. Keep the scene clear of moving people.

```powershell
& $adb pull $src "$session\incoming\test3"
Copy-Item "$session\incoming\test3\R9[89]_FF_Sync*" "$session\sync"
& $py pipeline/takecheck.py "$session\sync" --sync --decode
```

The checker compares image changes to heading speed at 30 Hz. Positive lag means the image turns later. Require both estimates within ±0.1 s and zero pose jumps. Repeat any unclear test. If tracking or sync still fails, use stock, log names by hand and keep the failed takes. Do not apply a guessed offset.

## 4. Recapture the hostel

Use the [six connected sections](sop_round3_draft.md#3-record-a-connected-walk) with the chosen camera. These use M1–M4, separate from the 10 m test points. For [one continuous video](sop_round3_draft.md#one-continuous-recording) record the boundary times. Keep the lobby doorway in view while turning. Check the full route before leaving. Only compare closure for a walk that actually returns to its start. Keep two copies of the originals and survey.

## 5. Walk with AR

Use the private hostel copy on Abhinav's laptop. From the repo root run `python -m http.server 5173 --bind 127.0.0.1 --directory "../Deliverables/Round 3 rehearsal/hostel"`. In another PowerShell run `& "$env:LOCALAPPDATA\Android\Sdk\platform-tools\adb.exe" reverse tcp:5173 tcp:5173`. Open `http://localhost:5173/?scene=hostel29-diag-grid2` in Chrome on the phone. Wait for **Ready to explore**, tap **Start** and check both floors. Keep USB connected until directions load. Reconnect before reloading.

1. Search for **VK 268** on the Second floor. Tap **Directions**, then **Walk with AR**. At **VK 165** on the First floor, select that name under **You are at**. Stand on its floor point, aim by your feet and tap **I'm here**.
2. Under **Point at**, select **VK 167** on the First floor, 6.65 m away in the map. Aim the ring at its floor point and tap **Mark**. Move closer if needed. If the spacing or height check fails, repeat both marks. Confirm the arrows lie on the floor before walking.
3. Walk to **Stairs** on the First floor, about 20 m from VK 165. Before correcting anything, tap **Check**, select **Stairs**, aim at its floor point and tap **Mark**. Record the horizontal offset and compare with tape. Target under 0.5 m. If tracking drops, stop and aim at the floor until directions return.
4. Use a spotter on the stairs. Once upstairs, verify **Second floor**. To correct a shift, tap **Realign** and mark **Stairs** on this floor. Record the correction. For a wrong heading or repeated height warning, tap **Start over** under **Realign** and repeat both marks upstairs. Use **Stairs** and **VK 271**. Check arrival at **VK 268** against the sign. Flag any arrival at **VK 269** across the corridor.
5. Walk back down with the spotter. Try the ring on polished corridor and common-room floors. After 10 minutes record battery drop, heat, stutter and portrait readability. Save two or three short screen recordings for the pitch.

## 6. Check endurance and storage

Time one continuous 15-minute recording with the chosen camera, either during recapture or as a separate test outside the build. Log any stop, warning or overheating. Divide file size in MB by minutes, multiply by 120 for two hours and allow extra space for retries. Compare with the phone's free storage before travel.

Record the filenames, results, chosen settings, camera offset, marker errors after mapping and any failed tests in the session notes. Use these measurements to revise the venue SOP.
