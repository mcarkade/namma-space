/*
 * Copyright 2021 Google LLC
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 *   http://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an "AS IS" BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 */
package org.nammaspace.capture;

import android.Manifest;
import android.app.Activity;
import android.app.AlertDialog;
import android.content.Intent;
import android.content.pm.PackageManager;
import android.graphics.Color;
import android.graphics.Insets;
import android.net.Uri;
import android.opengl.GLES20;
import android.opengl.GLSurfaceView;
import android.os.Build;
import android.os.Bundle;
import android.os.Handler;
import android.os.Looper;
import android.os.SystemClock;
import android.provider.Settings;
import android.text.Html;
import android.text.InputType;
import android.text.method.LinkMovementMethod;
import android.util.Log;
import android.util.Size;
import android.view.Display;
import android.view.HapticFeedbackConstants;
import android.view.KeyEvent;
import android.view.Surface;
import android.view.View;
import android.view.WindowInsets;
import android.view.WindowManager;
import android.view.inputmethod.InputMethodManager;
import android.widget.Button;
import android.widget.EditText;
import android.widget.LinearLayout;
import android.widget.Switch;
import android.widget.TextView;
import com.google.ar.core.ArCoreApk;
import com.google.ar.core.Camera;
import com.google.ar.core.CameraConfig;
import com.google.ar.core.CameraConfigFilter;
import com.google.ar.core.Config;
import com.google.ar.core.Frame;
import com.google.ar.core.RecordingConfig;
import com.google.ar.core.RecordingStatus;
import com.google.ar.core.Session;
import com.google.ar.core.TrackingFailureReason;
import com.google.ar.core.TrackingState;
import com.google.ar.core.exceptions.CameraNotAvailableException;
import com.google.ar.core.exceptions.RecordingFailedException;
import com.google.ar.core.exceptions.UnavailableException;
import java.io.File;
import java.io.IOException;
import java.nio.file.Files;
import java.util.Comparator;
import java.util.EnumSet;
import java.util.HashSet;
import java.util.List;
import java.util.Locale;
import java.util.Set;
import javax.microedition.khronos.egl.EGLConfig;
import javax.microedition.khronos.opengles.GL10;
import org.json.JSONException;

/** Capture-only adaptation of the ARCore Recording and Playback sample activity. */
public final class CaptureActivity extends Activity implements GLSurfaceView.Renderer {
    private static final String TAG = "NammaCapture";
    private static final int CAMERA_PERMISSION = 1;
    private static final String NOTICE_SEEN = "arcoreNoticeSeen";

    // GL updates, frame writes and recording/configuration changes share this lock.
    private final Object cameraLock = new Object();
    private final CameraPreview preview = new CameraPreview();
    private final Handler main = new Handler(Looper.getMainLooper());
    private final Set<Integer> capturedVolumeKeys = new HashSet<>();
    private final Runnable refresh = new Runnable() {
        @Override
        public void run() {
            refreshUi();
            main.postDelayed(this, 250);
        }
    };

    private GLSurfaceView surface;
    private TextView configText;
    private TextView trackingText;
    private TextView statsText;
    private TextView statusText;
    private EditText takeName;
    private Switch autofocus;
    private Button record;
    private Button arInfo;
    private Button savedTakes;
    private Button mark;
    private Button setup;
    private AlertDialog notice;
    private File captures;
    private boolean activityResumed;
    private boolean permissionAsked;
    private boolean installRequested;
    private boolean surfaceRunning;
    private Config.FocusMode focus = Config.FocusMode.FIXED;

    private Session session;
    private boolean sessionRunning;
    private boolean previewFailed;
    private Take take;
    private long latestTimestamp;
    private TrackingState tracking = TrackingState.PAUSED;
    private TrackingFailureReason failure = TrackingFailureReason.NONE;

    // Only the GL thread reads or updates these values.
    private int width;
    private int height;
    private int lastRotation = Surface.ROTATION_0;
    private boolean geometryChanged = true;
    private Session textureSession;

    @Override
    protected void onCreate(Bundle state) {
        super.onCreate(state);
        if (state != null) {
            permissionAsked = state.getBoolean("permissionAsked");
            installRequested = state.getBoolean("installRequested");
            if (state.getBoolean("autoFocus")) {
                focus = Config.FocusMode.AUTO;
            }
        }
        File external = getExternalFilesDir(null);
        if (external != null) {
            captures = new File(external, "captures");
            try {
                SavedTakes.migrateTempArchives(captures);
            } catch (IOException | SecurityException e) {
                Log.w(TAG, "Could not migrate old archives for USB backup", e);
            }
        }
        createUi(state == null ? "R01_FF_Corridor" : state.getString("takeName", "R01_FF_Corridor"));
    }

    @Override
    protected void onSaveInstanceState(Bundle state) {
        super.onSaveInstanceState(state);
        state.putBoolean("permissionAsked", permissionAsked);
        state.putBoolean("installRequested", installRequested);
        state.putBoolean("autoFocus", focus == Config.FocusMode.AUTO);
        state.putString("takeName", takeName.getText().toString());
    }

    @Override
    protected void onResume() {
        super.onResume();
        activityResumed = true;
        if (getPreferences(MODE_PRIVATE).getBoolean(NOTICE_SEEN, false)) {
            prepareCamera();
        } else if (notice == null) {
            showArNotice(true);
        }
        main.post(refresh);
    }

    private void showArNotice(boolean firstUse) {
        String message = "This application runs on "
                + "<a href=\"https://play.google.com/store/apps/details?id=com.google.ar.core\">"
                + "Google Play Services for AR (ARCore)</a>, which is provided by Google and governed by the "
                + "<a href=\"https://policies.google.com/privacy\">Google Privacy Policy</a>."
                + "<br><br>Use of ARCore is subject to the current "
                + "<a href=\"https://policies.google.com/terms\">Google Terms of Service</a> and Privacy Policy."
                + "<br><br>ARCore uses camera images and motion sensors to track the phone. "
                + "Namma Space Capture saves recordings, poses and place marks on this device.";
        notice = new AlertDialog.Builder(this)
                .setTitle("ARCore terms and privacy")
                .setMessage(Html.fromHtml(message, Html.FROM_HTML_MODE_COMPACT))
                .setPositiveButton(firstUse ? "Continue" : "Close", (dialog, which) -> {
                    if (firstUse) {
                        getPreferences(MODE_PRIVATE).edit().putBoolean(NOTICE_SEEN, true).apply();
                        prepareCamera();
                    }
                })
                .setOnCancelListener(dialog -> {
                    if (firstUse) finish();
                })
                .setOnDismissListener(dialog -> notice = null)
                .show();
        TextView body = notice.findViewById(android.R.id.message);
        body.setMovementMethod(LinkMovementMethod.getInstance());
    }

    private void prepareCamera() {
        if (!hasCameraPermission() && !permissionAsked) {
            permissionAsked = true;
            requestPermissions(new String[] {Manifest.permission.CAMERA}, CAMERA_PERMISSION);
        } else {
            startCamera();
        }
    }

    @Override
    protected void onPause() {
        activityResumed = false;
        capturedVolumeKeys.clear();
        main.removeCallbacks(refresh);
        pauseCamera("activity_paused");
        super.onPause();
    }

    @Override
    protected void onDestroy() {
        if (notice != null) notice.dismiss();
        closeSession();
        super.onDestroy();
    }

    @Override
    public void onRequestPermissionsResult(int code, String[] permissions, int[] results) {
        super.onRequestPermissionsResult(code, permissions, results);
        if (code == CAMERA_PERMISSION && activityResumed) {
            startCamera();
            refreshUi();
        }
    }

    private boolean hasCameraPermission() {
        return checkSelfPermission(Manifest.permission.CAMERA) == PackageManager.PERMISSION_GRANTED;
    }

    private void setupCamera() {
        if (!hasCameraPermission()) {
            if (permissionAsked && !shouldShowRequestPermissionRationale(Manifest.permission.CAMERA)) {
                startActivity(new Intent(Settings.ACTION_APPLICATION_DETAILS_SETTINGS,
                        Uri.parse("package:" + getPackageName())));
            } else {
                permissionAsked = true;
                requestPermissions(new String[] {Manifest.permission.CAMERA}, CAMERA_PERMISSION);
            }
            return;
        }
        pauseCamera("camera_restarted");
        closeSession();
        installRequested = false;
        startCamera();
        refreshUi();
    }

    private void startCamera() {
        if (!activityResumed || surfaceRunning) {
            return;
        }
        if (!hasCameraPermission()) {
            statusText.setText("Allow camera access to record a take.");
            return;
        }
        synchronized (cameraLock) {
            try {
                if (session == null) {
                    if (ArCoreApk.getInstance().requestInstall(this, !installRequested)
                            == ArCoreApk.InstallStatus.INSTALL_REQUESTED) {
                        installRequested = true;
                        statusText.setText("Install Google Play Services for AR to continue.");
                        return;
                    }
                    session = new Session(this);
                    session.setCameraConfig(chooseCameraConfig(session));
                    applyFocus(focus);
                    statusText.setText("");
                }
                session.resume();
                sessionRunning = true;
                previewFailed = false;
                latestTimestamp = 0;
                tracking = TrackingState.PAUSED;
                failure = TrackingFailureReason.NONE;
                showCameraConfig(session.getCameraConfig());
            } catch (UnavailableException | CameraNotAvailableException | RuntimeException e) {
                closeSession();
                showError("Could not start ARCore", e);
                return;
            }
        }
        surface.onResume();
        surfaceRunning = true;
    }

    private static CameraConfig chooseCameraConfig(Session session) {
        CameraConfigFilter filter = new CameraConfigFilter(session)
                .setFacingDirection(CameraConfig.FacingDirection.BACK)
                .setTargetFps(EnumSet.of(CameraConfig.TargetFps.TARGET_FPS_30));
        List<CameraConfig> candidates = session.getSupportedCameraConfigs(filter);
        if (candidates.isEmpty()) {
            filter.setTargetFps(EnumSet.allOf(CameraConfig.TargetFps.class));
            candidates = session.getSupportedCameraConfigs(filter);
        }
        Size fullHd = new Size(1920, 1080);
        return candidates.stream().max(Comparator
                .comparingLong((CameraConfig config) -> area(config.getTextureSize()))
                .thenComparing(config -> config.getTextureSize().equals(fullHd))
                .thenComparing(config -> config.getFpsRange().getUpper() == 30)
                .thenComparingLong(config -> area(config.getImageSize())))
                .orElseThrow(() -> new IllegalStateException("No rear ARCore camera configuration."));
    }

    private static long area(Size size) {
        return (long) size.getWidth() * size.getHeight();
    }

    private void showCameraConfig(CameraConfig config) {
        Size image = config.getImageSize();
        Size texture = config.getTextureSize();
        configText.setText(String.format(Locale.ROOT, "Image %d × %d   |   GPU %d × %d   |   %d–%d fps",
                image.getWidth(), image.getHeight(), texture.getWidth(), texture.getHeight(),
                config.getFpsRange().getLower(), config.getFpsRange().getUpper()));
    }

    private void changeFocus(boolean automatic) {
        Config.FocusMode requested = automatic ? Config.FocusMode.AUTO : Config.FocusMode.FIXED;
        if (requested == focus) {
            return;
        }
        synchronized (cameraLock) {
            try {
                if (session != null) {
                    applyFocus(requested);
                }
                focus = requested;
            } catch (RuntimeException e) {
                autofocus.setChecked(focus == Config.FocusMode.AUTO);
                showError("Could not change focus", e);
            }
        }
    }

    private void applyFocus(Config.FocusMode mode) {
        Config config = session.getConfig();
        config.setFocusMode(mode);
        config.setUpdateMode(Config.UpdateMode.BLOCKING);
        config.setPlaneFindingMode(Config.PlaneFindingMode.DISABLED);
        config.setLightEstimationMode(Config.LightEstimationMode.DISABLED);
        session.configure(config);
    }

    private void pauseCamera(String reason) {
        // Stop the GL thread before pausing the ARCore session, as in Google's sample.
        if (surfaceRunning) {
            surface.onPause();
            surfaceRunning = false;
        }
        synchronized (cameraLock) {
            stopTake(reason, null);
            if (sessionRunning) {
                session.pause();
                sessionRunning = false;
            }
        }
    }

    private void closeSession() {
        synchronized (cameraLock) {
            if (session != null) {
                session.close();
                session = null;
            }
            sessionRunning = false;
        }
    }

    private void recordOrStop() {
        synchronized (cameraLock) {
            if (take == null) {
                startTake();
            } else {
                stopTake("user_stop", null);
            }
        }
        refreshUi();
    }

    @Override
    public boolean dispatchKeyEvent(KeyEvent event) {
        int key = event.getKeyCode();
        if (key == KeyEvent.KEYCODE_VOLUME_UP || key == KeyEvent.KEYCODE_VOLUME_DOWN
                || key == KeyEvent.KEYCODE_VOLUME_MUTE) {
            if (event.getAction() == KeyEvent.ACTION_UP && capturedVolumeKeys.remove(key)) {
                return true;
            }
            boolean active;
            synchronized (cameraLock) {
                active = take != null;
            }
            if (active || capturedVolumeKeys.contains(key)) {
                if (event.getAction() == KeyEvent.ACTION_DOWN && event.getRepeatCount() == 0) {
                    capturedVolumeKeys.add(key);
                    markPlace();
                }
                return true;
            }
        }
        return super.dispatchKeyEvent(event);
    }

    private void markPlace() {
        synchronized (cameraLock) {
            if (take == null || previewFailed) {
                return;
            }
            try {
                if (!take.markPlace()) {
                    statusText.setText("Wait for a new green TRACKING frame, then mark again.");
                    return;
                }
                mark.performHapticFeedback(HapticFeedbackConstants.VIRTUAL_KEY);
                statusText.setText("Recording " + take.name);
            } catch (IOException e) {
                showError("Could not save place mark", e);
            }
        }
        refreshUi();
    }

    private void showTakes() {
        String[] names = SavedTakes.names(captures);
        AlertDialog.Builder dialog = new AlertDialog.Builder(this).setTitle("Saved takes")
                .setNegativeButton("Close", null);
        if (names.length == 0) {
            dialog.setMessage("No takes saved yet.");
        } else {
            dialog.setItems(names, (d, i) -> manageTake(names[i]));
        }
        dialog.show();
    }

    private void manageTake(String name) {
        List<File> files = SavedTakes.files(captures, name);
        long bytes = files.stream().mapToLong(File::length).sum();
        new AlertDialog.Builder(this).setTitle(name)
                .setMessage(String.format(Locale.ROOT, "%d files · %.1f MB\n\n", files.size(), bytes / 1e6)
                        + "Archive keeps this take on the phone and frees its name. "
                        + "To keep both takes in captures, cancel and edit the name.")
                .setNegativeButton("Cancel", null)
                .setPositiveButton("Archive", (d, i) -> clearTake(name, false))
                .setNeutralButton("Delete…", (d, i) -> new AlertDialog.Builder(this)
                        .setTitle("Delete " + name + "?")
                        .setMessage("Permanently delete this take’s video and logs from the phone? This cannot be undone.")
                        .setNegativeButton("Cancel", null)
                        .setPositiveButton("Delete", (confirm, button) -> clearTake(name, true)).show())
                .show();
    }

    private void clearTake(String name, boolean delete) {
        synchronized (cameraLock) {
            if (take != null) return;
            try {
                File archive = SavedTakes.archive(captures, name);
                if (delete) {
                    for (File file : SavedTakes.files(archive, name)) Files.delete(file.toPath());
                    Files.delete(archive.toPath());
                }
                takeName.setText(name);
                statusText.setText((delete ? "Deleted " : "Archived ") + name + ". Name available.");
            } catch (IOException | SecurityException e) {
                showError("Check captures and archive", e);
            }
        }
    }

    private void startTake() {
        if (!sessionRunning || previewFailed || latestTimestamp == 0) {
            return;
        }
        String name = takeName.getText().toString().trim();
        if (!TakeName.valid(name)) {
            statusText.setText("Use R01_FF_Corridor or adjacent floors like R03_StairsB_GF-FF.");
            return;
        }
        if (captures == null || (!captures.isDirectory() && !captures.mkdirs())) {
            statusText.setText("Could not open the captures folder.");
            return;
        }
        if (!SavedTakes.files(captures, name).isEmpty()) {
            manageTake(name);
            return;
        }
        if (tracking != TrackingState.TRACKING) {
            statusText.setText("Wait for green TRACKING before recording.");
            return;
        }

        try {
            take = new Take(this, captures, name, session.getCameraConfig(), focus, latestTimestamp);
            session.startRecording(new RecordingConfig(session)
                    .setMp4DatasetUri(Uri.fromFile(take.video))
                    .setAutoStopOnPause(true));
            if (session.getRecordingStatus() != RecordingStatus.OK) {
                stopTake("start_failed", "ARCore did not start recording.");
                return;
            }
            getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
            getSystemService(InputMethodManager.class).hideSoftInputFromWindow(takeName.getWindowToken(), 0);
            takeName.clearFocus();
            statusText.setText("Recording " + name);
        } catch (IOException | JSONException | RuntimeException e) {
            if (take != null) {
                stopTake("start_failed", message(e));
            } else {
                showError("Could not start take", e);
            }
        }
    }

    private void stopTake(String reason, String error) {
        if (take == null) {
            return;
        }
        Take finished = take;
        take = null;
        getWindow().clearFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        try {
            RecordingStatus recording = session.getRecordingStatus();
            if (recording == RecordingStatus.OK) {
                session.stopRecording();
                recording = session.getRecordingStatus();
            }
            if (recording != RecordingStatus.NONE) {
                error = appendError(error, "ARCore recording status " + recording);
            }
        } catch (RecordingFailedException | RuntimeException e) {
            Log.e(TAG, "Could not finalize MP4", e);
            error = appendError(error, "MP4 finalization failed: " + message(e));
        }
        if (finished.video.length() == 0) {
            error = appendError(error, "MP4 is missing or empty.");
        }
        try {
            error = finished.finish(reason, error);
        } catch (IOException | JSONException e) {
            Log.e(TAG, "Could not finalize take metadata", e);
            error = appendError(error, "Metadata update failed: " + message(e));
        }
        statusText.setText(error == null ? "Saved " + finished.name + (finished.jumped() ? " · Check path" : "")
                : "Take " + finished.name + " incomplete. " + error);
    }

    private static String appendError(String existing, String addition) {
        return existing == null ? addition : existing + " " + addition;
    }

    @Override
    public void onSurfaceCreated(GL10 gl, EGLConfig config) {
        GLES20.glClearColor(0, 0, 0, 1);
        textureSession = null;
        try {
            preview.createOnGlThread();
        } catch (RuntimeException e) {
            synchronized (cameraLock) {
                reportPreviewError(e);
            }
        }
    }

    @Override
    public void onSurfaceChanged(GL10 gl, int width, int height) {
        GLES20.glViewport(0, 0, width, height);
        this.width = width;
        this.height = height;
        geometryChanged = true;
    }

    @Override
    public void onDrawFrame(GL10 gl) {
        GLES20.glClear(GLES20.GL_COLOR_BUFFER_BIT);
        synchronized (cameraLock) {
            if (!sessionRunning || previewFailed || width == 0 || height == 0) {
                return;
            }
            try {
                if (textureSession != session) {
                    session.setCameraTextureName(preview.textureId);
                    textureSession = session;
                    geometryChanged = true;
                }
                Display display = surface.getDisplay();
                if (display != null) {
                    int rotation = display.getRotation();
                    if (geometryChanged || rotation != lastRotation) {
                        session.setDisplayGeometry(rotation, width, height);
                        lastRotation = rotation;
                        geometryChanged = false;
                    }
                }
                Frame frame = session.update();
                Camera camera = frame.getCamera();
                latestTimestamp = frame.getTimestamp();
                tracking = camera.getTrackingState();
                failure = camera.getTrackingFailureReason();
                if (take != null) {
                    if (session.getRecordingStatus() != RecordingStatus.OK) {
                        throw new IOException("ARCore stopped recording.");
                    }
                    take.writeFrame(session, frame, camera);
                }
                preview.draw(frame);
            } catch (CameraNotAvailableException | IOException | RuntimeException e) {
                reportPreviewError(e);
            }
        }
    }

    private void reportPreviewError(Exception e) {
        Log.e(TAG, "Camera update failed", e);
        previewFailed = true;
        main.post(() -> {
            synchronized (cameraLock) {
                if (take != null) {
                    stopTake("capture_error", message(e));
                } else {
                    showError("Capture interrupted", e);
                }
            }
            refreshUi();
        });
    }

    private void showError(String label, Exception e) {
        Log.e(TAG, label, e);
        statusText.setText(label + ". " + message(e));
    }

    private static String message(Exception e) {
        return e.getMessage() == null ? e.getClass().getSimpleName() : e.getMessage();
    }

    private void refreshUi() {
        boolean active;
        boolean ready;
        boolean needsSetup;
        long elapsedSeconds;
        double distance;
        int marks;
        TrackingState currentTracking;
        TrackingFailureReason currentFailure;
        boolean referenceLost;
        boolean jumped;
        synchronized (cameraLock) {
            active = take != null;
            ready = sessionRunning && !previewFailed && latestTimestamp != 0;
            needsSetup = !sessionRunning || previewFailed;
            elapsedSeconds = active ? (SystemClock.elapsedRealtime() - take.startedElapsedMs) / 1000 : 0;
            distance = active ? take.distanceMeters() : 0;
            marks = active ? take.markCount() : 0;
            currentTracking = ready ? tracking : TrackingState.PAUSED;
            currentFailure = ready ? failure : TrackingFailureReason.NONE;
            referenceLost = active && take.referenceLost();
            jumped = active && take.jumped();
        }
        boolean tracked = currentTracking == TrackingState.TRACKING && !referenceLost;
        String label = tracked ? "TRACKING" : currentTracking + " · " + currentFailure;
        if (referenceLost) label = "PAUSED · Waiting for reference";
        else if (tracked && jumped) label = "TRACKING · Check path";
        trackingText.setText(label);
        trackingText.setTextColor(!tracked ? 0xffff9393 : jumped ? 0xffffce73 : 0xff73e4a1);
        File storage = captures != null && captures.isDirectory() ? captures
                : captures == null ? null : captures.getParentFile();
        String free = storage == null ? "Storage unavailable"
                : String.format(Locale.ROOT, "%.2f GiB free", storage.getUsableSpace() / 1073741824.0);
        statsText.setText(String.format(Locale.ROOT, "%02d:%02d   |   %.2f m   |   %s%s",
                elapsedSeconds / 60, elapsedSeconds % 60, distance, free, active ? "   |   Marks " + marks : ""));
        record.setText(active ? "Stop" : "Record");
        record.setEnabled(active || ready);
        arInfo.setVisibility(active ? View.GONE : View.VISIBLE);
        savedTakes.setVisibility(active ? View.GONE : View.VISIBLE);
        mark.setVisibility(active ? View.VISIBLE : View.GONE);
        takeName.setEnabled(!active);
        autofocus.setEnabled(!active);
        setup.setText(hasCameraPermission() ? "Set up ARCore" : "Allow camera");
        setup.setVisibility(needsSetup ? View.VISIBLE : View.GONE);
    }

    private void createUi(String initialName) {
        LinearLayout root = new LinearLayout(this);
        root.setOrientation(LinearLayout.VERTICAL);
        root.setBackgroundColor(0xff141414);
        root.setFocusableInTouchMode(true);
        root.setOnApplyWindowInsetsListener((view, insets) -> {
            if (Build.VERSION.SDK_INT >= 30) {
                Insets padding = insets.getInsets(WindowInsets.Type.systemBars()
                        | WindowInsets.Type.displayCutout() | WindowInsets.Type.ime());
                view.setPadding(padding.left, padding.top, padding.right, padding.bottom);
            }
            return insets;
        });

        surface = new GLSurfaceView(this);
        surface.setEGLContextClientVersion(2);
        surface.setPreserveEGLContextOnPause(true);
        surface.setRenderer(this);
        root.addView(surface, new LinearLayout.LayoutParams(-1, 0, 1));

        LinearLayout controls = new LinearLayout(this);
        controls.setOrientation(LinearLayout.VERTICAL);
        controls.setPadding(dp(14), dp(6), dp(14), dp(6));
        root.addView(controls, new LinearLayout.LayoutParams(-1, -2));

        configText = addText(controls, "Waiting for camera configuration");
        trackingText = addText(controls, "");
        statsText = addText(controls, "");
        statusText = addText(controls, "");
        statusText.setAccessibilityLiveRegion(View.ACCESSIBILITY_LIVE_REGION_POLITE);

        takeName = new EditText(this);
        takeName.setSingleLine(true);
        takeName.setHint("Take name");
        takeName.setInputType(InputType.TYPE_CLASS_TEXT | InputType.TYPE_TEXT_FLAG_NO_SUGGESTIONS);
        takeName.setText(initialName);
        LinearLayout nameRow = new LinearLayout(this);
        nameRow.addView(takeName, new LinearLayout.LayoutParams(0, -2, 1));
        savedTakes = new Button(this);
        savedTakes.setText("Takes");
        savedTakes.setAllCaps(false);
        savedTakes.setOnClickListener(view -> showTakes());
        nameRow.addView(savedTakes, new LinearLayout.LayoutParams(-2, -2));
        controls.addView(nameRow, new LinearLayout.LayoutParams(-1, -2));

        LinearLayout actions = new LinearLayout(this);
        actions.setOrientation(LinearLayout.HORIZONTAL);
        controls.addView(actions, new LinearLayout.LayoutParams(-1, -2));
        autofocus = new Switch(this);
        autofocus.setText("Autofocus");
        autofocus.setChecked(focus == Config.FocusMode.AUTO);
        autofocus.setOnCheckedChangeListener((button, checked) -> changeFocus(checked));
        actions.addView(autofocus, new LinearLayout.LayoutParams(-2, -1));
        arInfo = new Button(this);
        arInfo.setAllCaps(false);
        arInfo.setText("ARCore info");
        arInfo.setOnClickListener(view -> showArNotice(false));
        actions.addView(arInfo, new LinearLayout.LayoutParams(-2, -2));
        record = new Button(this);
        record.setOnClickListener(view -> recordOrStop());
        actions.addView(record, new LinearLayout.LayoutParams(0, -2, 1));
        mark = new Button(this);
        mark.setText("Mark place");
        mark.setTextSize(18);
        mark.setMinHeight(dp(60));
        mark.setOnClickListener(view -> markPlace());
        controls.addView(mark, new LinearLayout.LayoutParams(-1, -2));
        setup = new Button(this);
        setup.setOnClickListener(view -> setupCamera());
        controls.addView(setup, new LinearLayout.LayoutParams(-1, -2));

        setContentView(root);
        root.requestFocus();
        refreshUi();
    }

    private TextView addText(LinearLayout parent, String text) {
        TextView view = new TextView(this);
        view.setTextSize(14);
        view.setText(text);
        parent.addView(view, new LinearLayout.LayoutParams(-1, -2));
        return view;
    }

    private int dp(int value) {
        return Math.round(value * getResources().getDisplayMetrics().density);
    }
}
