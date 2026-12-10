# Phone session (OnePlus 15R, at the hostel)

When: tests 1–3 on Fri 11 Dec evening, because they decide how Saturday's recapture is filmed; the AR walk after Saturday's recapture is built (`MASTER.md` A and E). The file name keeps the old date.

Goal: settle the four things only the real phone can settle before the 16 Dec capture.
1. Does the capture app's video match the stock camera closely enough to film with it?
2. Are its pose logs whole, in time with the video, and right in metres?
3. Does the gimbal upset tracking?
4. Do AR directions hold on real floors, at corridor ends and up the stairs?

Each test has a pass mark. Write down the numbers, not impressions. About 2.5 hours. The laptop runs the checks between tests.

What the emulator already showed (9 Dec):
- The app's pose CSV has the format the pipeline reads.
- WebXR AR runs with marks, chevrons, a realign and arrival upstairs.

The emulator cannot record ARCore video: its software encoder times out. So everything about the MP4 is untested until test 1 on the real phone.

## Before the session (Claude)

- APK: `capture_app/app/build/outputs/apk/debug/app-debug.apk` (built 6 Dec from the current source).
- Hostel scene with all 40 POIs: `viewer/public/scenes/hostel29-diag` (from the `scenes-hostel-diag` release, checksums verified). It is git-ignored.
- Take checker: `pipeline/takecheck.py <folder>`. It reads each take's video and pose log and reports:
  - the video's resolution, fps and length;
  - pose rate, tracking %, metres walked and the start-to-end gap;
  - each take's path drawn from above (`<take>_path.png`).

## Setup (15 min)

1. Enable USB debugging and accept the prompt. Install the app:
   ```powershell
   $adb = "$env:LOCALAPPDATA\Android\Sdk\platform-tools\adb.exe"
   & $adb install -r capture_app\app\build\outputs\apk\debug\app-debug.apk
   ```
2. Phone settings: airplane mode with Wi-Fi off, Do Not Disturb, brightness fixed, battery saver off, at least 20 GB free.
3. Tape crosses on the floor:
   - **A** and **B**, exactly 10.00 m apart, along the first-floor corridor centre line (taped);
   - **S1** at the bottom and **S2** at the top of the stairs.
4. Pull command for later: `& $adb pull /sdcard/Android/data/org.nammaspace.capture/files/captures/ .\captures_13dec`

## Test 1: video quality, app against stock camera (25 min)

Film the same 15 m stretch, which includes one turn, three times on the gimbal at walking pace:
- `T1_app`: the capture app;
- `T1_stock1080`: the stock camera at 1080p 30 fps;
- `T1_stock4k`: the stock camera at 4K 30 fps.

For the stock camera: stabilisation (EIS) off if the setting exists, HDR off, 1x lens, focus locked.

Claude compares:
- resolution and fps (ARCore picks the app's; the emulator offered 1920×1080 CPU image, GPU 640×480);
- sharpness per frame, using the same measure the frame picker uses;
- exposure flicker;
- the frames side by side.

**Pass:** the app records at least 1920×1080, at 30 fps, and its median sharpness is at least 80% of `T1_stock1080`. If it fails, the fallback is the stock camera for quality and no poses. If only 4K is clearly sharper, record that: the decision is then poses against sharpness.

## Test 2: pose log against the tape (20 min)

1. `T2_line`: start at A, stand still 3 s, walk to B, stand 3 s, walk back to A, stand 3 s. Gimbal, 0.5 m/s.
2. `T2_hand`: the same walk handheld.

Check: `python pipeline/takecheck.py captures_13dec --tape T2_line=20 --tape T2_hand=20`

**Pass:**
- the walked length is within 3% of 20 m;
- the start-to-end gap is under 0.3 m;
- the phone tracks at least 95% of the take;
- the pose log spans the video's length within 1 s;
- no tracking jumps.

The gimbal must not be worse than handheld. The pose rate should be about 30 per second.

## Test 3: time sync, video against pose log (10 min)

`T3_sync`: stand still for 5 s facing a doorway, then turn sharply 90° to the right, hold 3 s, turn back.

Claude finds the turn in the video (the frames jump) and in the pose log (the heading jumps).

**Pass:** they line up within 0.1 s. If the offset is larger and the same on every take, it becomes a constant in `arcore.py`. If it varies from take to take, the check aligns each take by itself.

## Test 4: a full corridor take, as on the 16th (15 min)

`R01_FF_Corridor`: the long first-floor corridor out and back, following the SOP draft. Include the R01 lobby turn at 43 s, done the new way: wide, slow, never facing the blank wall.

Check: takecheck. Then Claude maps it on Sharanga with the ARCore check and pairs.

**Pass:**
- tracked at least 95%;
- the path closes within 0.5 m at the start marker;
- the map passes the fold check and the ARCore check.

## Test 5: AR directions in the hostel (45 min)

Serve the viewer over USB:
1. Run `cd viewer; npm run dev` on the laptop.
2. Run `& $adb reverse tcp:5173 tcp:5173`.
3. In the phone's Chrome, open `http://localhost:5173/?scene=hostel29-diag`. localhost counts as secure, so WebXR is allowed.
4. Once the scene has loaded, unplug the cable. Everything the AR walk needs is already in memory.

1. **Align at the corridor.** Tap **I'm here** at a named place, then **Mark** a second place about 6 m away.
   - **Pass:** the marks are accepted, and the chevrons lie on the real floor along the corridor.
2. **Drift at the far end.** Walk about 20 m to the corridor end without realigning. Measure with the tape how far the chevron line is from the corridor centre, sideways and along the corridor.
   - **Pass:** under 0.5 m.
3. **Shiny floor.** Check that the hit-test ring finds the polished corridor floor, then the common-room floor.
4. **Stairs.**
   - Route to a second-floor room.
   - The card must say stairs, the floor must change at the top, and the chevrons must continue on the second floor.
   - Realign at S2 if they are off, and note by how much.
   - **Pass:** you arrive at the right door.
5. **Ten minutes in AR.** Note the battery drop, whether the phone gets hot, and whether the frame rate falls (the chevrons stutter).
6. **Screen.** Check whether the card covers too much of the view in portrait.

Record 2–3 short screen recordings of the best runs for the pitch. Use the phone's own recorder; Claude cannot record it.

## Test 6: endurance and storage (background)

During tests 4 and 5, note:
- MB per minute of app video;
- phone temperature after 15 min of recording;
- any dropped-frame or ARCore warnings on screen.

**Pass:** 15 min of continuous recording with no stop. Storage is enough for 2 h of takes on the 16th.

## After the session

Pull `captures_13dec` to the laptop and tell Claude. Claude then:
- runs takecheck and the time-sync and quality comparisons;
- maps `R01_FF_Corridor` on Sharanga with the ARCore check;
- writes the results into `experiments.md`;
- updates the SOP and `arcore.py` (time offset, thresholds) to match what the phone actually does.
