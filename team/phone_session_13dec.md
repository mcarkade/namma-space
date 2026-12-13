# OnePlus 15R at the hostel, 14 December

Abhinav films. Siddhant logs the results and checks each copy. Do tests 1 to 3 before the hostel recapture. The walk in a new building is a separate rehearsal, date open. Allow about 2½ hours for the tests, plus the recapture and its map checks.

## Set up

1. Bring the [marker sheets](print/markers-M1-M12.pdf) and [capture card](print/capture-card.pdf) Siddhant prints at 100%. Check one black square measures 16.9 cm. Tape M1 and M2 flat on the first-floor corridor centre line, centres exactly 10.00 m apart. Mark both stair landings. Measure lens height and how far the lens sits ahead of your feet when holding the gimbal normally.
2. Charge the phone and gimbal. Start with 20 GB free for the tests. Install or update Google Play Services for AR while online. Enable USB debugging, connect the phone and accept the prompt. Use the signed rehearsal APK on Abhinav’s laptop. On a fresh checkout, follow the [recorder build instructions](../capture_app/README.md#build-and-install) instead of installing from Deliverables. In PowerShell from the repository root on Abhinav’s laptop, run

   ```powershell
   $adb = "$env:LOCALAPPDATA\Android\Sdk\platform-tools\adb.exe"
   $py = '..\work\.venv\Scripts\python.exe'
   & $adb devices
   & $adb install -r '..\Deliverables\NammaCapture-anchor-14dec-debug.apk'
   & $py -c 'import numpy, PIL, cv2'
   Get-Command ffmpeg, ffprobe
   $session = '..\captures\14dec\field-tests'
   $src = '/sdcard/Android/data/org.nammaspace.capture/files/captures'
   New-Item -ItemType Directory -Force -Path "$session\quality","$session\line","$session\sync","$session\incoming"
   ```

   If several devices appear, select the OnePlus with `$env:ANDROID_SERIAL = 'SERIAL'`. Keep the 12 Dec APK as a backup. Use fresh take numbers. R96 and R97 already exist on the phone.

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

Record `R94_FF_Line` on the gimbal. Stand over M1 for 3 seconds, walk to M2 at 0.5 m/s, hold 3 seconds, turn and return to M1. Face the original direction and hold 3 seconds. Keep the lens over each endpoint during turns as closely as possible. Film both sheets on approach. Repeat handheld as `R95_FF_Hand`.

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

The checker compares image changes to heading speed at 30 Hz. Positive lag means the image turns later. Require both estimates within ±0.1 s and zero **anchored** jumps. The raw count shows what the older recorder would have seen on those frames. Repeat any unclear test. If tracking or sync still fails, use stock, log names by hand and keep the failed takes. Do not apply a guessed offset.

## 4. Recapture the hostel

Follow the [capture SOP](sop_round3_draft.md) with the chosen camera. Start with `R01_FF_Corridor`. At the lobby turn that folded in the old recording, stay wide and keep the doorway in view. Return to the start marker facing the same way. Start or end a second accepted take at M2. A loop back to M1 captures only one stand, even if you passed M2. Check the copy immediately. For app footage require ≥95% tracking and closure under 0.5 m on this loop. Check every floor and stair join before leaving. Confirm the fold and phone-motion results on the mapped build when available. Copy all originals and the survey the same day.

## 5. Walk with AR

Use the private hostel copy on Abhinav's laptop. In another PowerShell at the repo root run `python -m http.server 5173 --bind 127.0.0.1 --directory "../Deliverables/Round 3 rehearsal/hostel"`. In the original shell run `& $adb reverse tcp:5173 tcp:5173`. Open `http://localhost:5173/?scene=hostel29-diag-grid2` in Chrome on the phone. Wait for **Ready to explore** before tapping Start. Check both floors and the place list while connected. Unplug for walking and reconnect to reload if needed.

1. Choose a room upstairs and **Walk with AR**. Stand at a named place, confirm the name and tap **I'm here**. Aim the ring at the floor at another named place about 6 m away and tap **Mark**. Confirm the arrows lie on the floor.
2. Walk about 20 m without realigning. At a third named spot tap **Check**, select the matching place and aim at its floor point. Record horizontal offset before correcting alignment and compare it with the tape. Target under 0.5 m. Try the ring on polished corridor and common-room floors.
3. Follow the stairs with a spotter. Check the floor changes and the arrows continue to the right door. Record any correction at the top using **Realign** at a named place. Try **Realign** then **Start over** and recover the route.
4. After 10 minutes record battery drop, heat, stutter and portrait readability. Save two or three short screen recordings for the pitch.

## 6. Check endurance and storage

Time one continuous 15-minute recording with the chosen camera, either during recapture or as a separate test outside the build. Log any stop, warning or overheating. Divide file size in MB by minutes, multiply by 120 for two hours and allow extra space for retries. Compare with the phone's free storage before travel.

Record the filenames, results, chosen settings, camera offset, marker errors after mapping and any failed tests in the session notes. Use these measurements to revise the venue SOP.
