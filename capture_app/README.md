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
2. Leave **Autofocus** off for fixed focus, or turn it on before recording. Wait for green **TRACKING**, then tap **Record**. Red text shows the current tracking state and failure reason. The app shows elapsed time, estimated travel distance and free storage.
3. While recording, stand where the place should appear on the map and face its door or sign. Wait for green **TRACKING**. Tap **Mark place** or press a volume key. Test whether the gimbal sends a volume key before relying on it. Check that the count goes up by one. A second press on the same frame or a press while tracking is lost is ignored.
4. Tap **Stop** and wait for **Saved** before pulling the files. Leaving the app also ends and saves the current take.

```powershell
& $adb pull /sdcard/Android/data/org.nammaspace.capture/files/captures/ ..\..\captures\app-batch-01
```

Pull to a fresh folder before uninstalling the app or clearing its data. Keep every take's files together. From the repository root, check an app batch with `python pipeline/takecheck.py ../captures/app-batch-01 --decode`. See the [phone session](../team/phone_session_13dec.md) for the camera comparison, tape and clock tests.

## Files and limits

- `<take>.mp4` is the ARCore recording dataset. ARCore controls exposure and decides video resolution and cadence. The app chooses the largest rear GPU texture among 30 fps configurations, preferring 1920 × 1080 when tied, and displays the GPU texture and CPU image sizes.
- `<take>_poses.csv` has one row per distinct, nonzero ARCore frame timestamp observed while recording. Its columns are `timestamp_ns,tracking_state,failure_reason,tx,ty,tz,qx,qy,qz,qw,fx,fy,cx,cy,width,height,tex_fx,tex_fy,tex_cx,tex_cy,tex_width,tex_height`. Translation is in metres, the physical camera quaternion is in x/y/z/w order, and intrinsics are in pixels. Use TRACKING rows for pose estimates. ARCore returns camera-to-world poses with the camera looking down −Z. Convert axes and invert the pose before using it as a COLMAP world-to-camera extrinsic.
- `<take>_marks.csv` is created on the first mark. Each row has the latest recorded `timestamp_ns` and a `mark_number` starting at 1.
- `<take>_meta.json` records the device, Android and ARCore versions, camera config, focus mode, UTC start and stop times, stop reason, mark count, and save status.

`fx..height` are ARCore's CPU image intrinsics; `tex_fx..tex_height` are the GPU texture's, which should match the MP4's main video track (unverified until a phone test). Verify frame timing and alignment before joining exported video frames to pose rows by index. Distance sums consecutive tracked translations, so drift and jitter affect it.

Adapted from Google's [ARCore Recording and Playback sample](https://github.com/google-ar/arcore-android-sdk/tree/v1.57.0/samples/recording_playback_java), under the [Apache 2.0 licence](LICENSE).
