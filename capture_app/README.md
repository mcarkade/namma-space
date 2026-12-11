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

1. Open **Namma Space Capture** and allow camera access. Use a name such as `R01_FF_Corridor` or `R01_Stairs_GF-FF`. Names already on the device are reserved.
2. Leave **Autofocus** off for fixed focus, or turn it on before recording. Wait for green **TRACKING**, then tap **Record**. Red text shows the current tracking state and failure reason. The app shows elapsed time, estimated travel distance and free storage.
3. While recording, stand where the place should appear on the map and face its door or sign. Tap **Mark place** or press a volume key. A gimbal button that sends a volume key does the same. Check that the mark count goes up.
4. Tap **Stop** and wait for **Saved** before pulling the files. Leaving the app also ends and saves the current take.

```powershell
& $adb pull /sdcard/Android/data/org.nammaspace.capture/files/captures/ .\captures
```

Pull the files before uninstalling the app or clearing its data.

## Files and limits

- `<take>.mp4` is the ARCore recording dataset. ARCore controls exposure and decides video resolution and cadence. The app chooses the largest rear GPU texture among 30 fps configurations, preferring 1920 × 1080 when tied, and displays the GPU texture and CPU image sizes.
- `<take>_poses.csv` has one row per distinct, nonzero ARCore frame timestamp observed while recording. Its columns are `timestamp_ns,tracking_state,failure_reason,tx,ty,tz,qx,qy,qz,qw,fx,fy,cx,cy,width,height`. Translation is in metres, the physical camera quaternion is in x/y/z/w order, and CPU image intrinsics are in pixels. Use TRACKING rows for pose estimates. ARCore returns camera-to-world poses with the camera looking down −Z. Convert axes and invert the pose before using it as a COLMAP world-to-camera extrinsic.
- `<take>_marks.csv` is created on the first mark. Each row has the latest recorded `timestamp_ns` and a `mark_number` starting at 1.
- `<take>_meta.json` records the device, Android and ARCore versions, camera config, focus mode, UTC start and stop times, stop reason, mark count, and save status.

`fx..height` are ARCore's CPU image intrinsics; `tex_fx..tex_height` are the GPU texture's, which should match the MP4's main video track (unverified until a phone test). Verify frame timing and alignment before joining exported video frames to pose rows by index. Distance sums consecutive tracked translations, so drift and jitter affect it.

Adapted from Google's [ARCore Recording and Playback sample](https://github.com/google-ar/arcore-android-sdk/tree/v1.57.0/samples/recording_playback_java), under the [Apache 2.0 licence](LICENSE).
