# Namma Space Capture

Records an ARCore MP4 and a separate camera-pose log for each take. Use an ARCore-supported Android phone running Android 10 or newer with Google Play Services for AR installed.

## Build and install

From `capture_app/` in PowerShell, with Android Studio and SDK Platform 36 installed:

```powershell
$env:JAVA_HOME = 'C:\Program Files\Android\Android Studio\jbr'
$env:ANDROID_HOME = "$env:LOCALAPPDATA\Android\Sdk"
.\gradlew.bat assembleDebug
$adb = "$env:ANDROID_HOME\platform-tools\adb.exe"
& $adb install -r .\app\build\outputs\apk\debug\app-debug.apk
```

Enable USB debugging and accept the phone's USB authorization prompt. If adb lists multiple devices, add `-s SERIAL` before the adb command.

## Record and pull a take

1. Open **Namma Space Capture**, read **ARCore terms and privacy**, tap **Continue** and allow camera access. Reopen the notice with **ARCore info** between takes. Use a name such as `R01_FF_Corridor` or `R03_Stairs_GF-FF`. Record the return separately as `R04_Stairs_FF-GF`. Use `StairsB` for both directions on a second staircase. Use adjacent floors and a fresh number for each take.
2. Leave **Autofocus** off for fixed focus, or turn it on before recording. Move sideways facing a detailed surface, return to the start and wait for green **TRACKING**. Tap **Record**. Red means tracking is unavailable. Amber **Check path** means a position jump was detected. Finish the take and run the checker before leaving.
3. While recording, stand where the place should appear on the map and face its door or sign. Wait for green **TRACKING**. Tap **Mark place** or press a volume key. Test whether the gimbal sends a volume key before relying on it. Check that the count goes up by one. A second press on the same frame or a press while tracking is lost is ignored.
4. Tap **Stop** and wait for **Saved** before pulling the files. Leaving the app also ends and saves the current take.

```powershell
& $adb pull /sdcard/Android/data/org.nammaspace.capture/files/captures/ ..\..\captures\app-batch-01
```

Pull to a fresh folder before uninstalling the app or clearing its data. Keep every take's files together. From the repository root, check an app batch with `python pipeline/takecheck.py ../captures/app-batch-01 --decode`. See the [phone session](../team/phone_session_13dec.md) for the camera comparison, tape and clock tests.

## Reuse a take name

Between recordings, tap **Takes → name → Archive**. The app moves the video and logs together, fills in the freed name and waits for you to tap **Record**. Entering a duplicate name opens the same menu. To keep both in the capture list, tap **Cancel** and change the number.

Archive keeps the files on the phone. Copy them separately before clearing app data or uninstalling. **Delete…** permanently removes the selected take after a second confirmation.

```powershell
& $adb pull /sdcard/Android/data/org.nammaspace.capture/files/archive/ ..\..\captures\app-archive-01
```

## Files and limits

- `<take>.mp4` is the ARCore recording dataset. ARCore controls exposure and decides video resolution and cadence. The app chooses the largest rear GPU texture among 30 fps configurations, preferring 1920 × 1080 when tied, and displays the GPU texture and CPU image sizes.
- `<take>_poses.csv` has one row per distinct, nonzero frame timestamp. Use only TRACKING rows. Translation is in metres, the camera quaternion is in x/y/z/w order and intrinsics are in pixels. The camera looks down −Z. The 14 Dec recorder expresses poses relative to a nearby [ARCore anchor](https://developers.google.com/ar/reference/java/com/google/ar/core/Pose) with +Y up at the start. It changes anchors beyond 6 m using both poses from the same frame. The final columns `raw_tx,raw_ty,raw_tz` keep the original position for comparison. If the anchor is unavailable the row is PAUSED and the local pose is a placeholder.
- `<take>_marks.csv` is created on the first mark. Each row has the latest recorded `timestamp_ns` and a `mark_number` starting at 1.
- `<take>_meta.json` records the device, Android and ARCore versions, camera config, focus mode, UTC start and stop times, stop reason, mark count, and save status.

`fx..height` describe the CPU image and `tex_fx..tex_height` the GPU texture. Both matched the 1920×1080 main track on the OnePlus 15R. Use timestamps to pair frames. Distance includes jitter and drift. If the anchored path jumps above 3 m/s, the pipeline ignores that take's phone positions for matching and map checks. Video and mark timestamps remain available.

Adapted from Google's [ARCore Recording and Playback sample](https://github.com/google-ar/arcore-android-sdk/tree/v1.57.0/samples/recording_playback_java), under the [Apache 2.0 licence](LICENSE).
