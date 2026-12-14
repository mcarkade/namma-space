package org.nammaspace.capture;

import android.content.Context;
import android.content.pm.PackageInfo;
import android.content.pm.PackageManager;
import android.os.Build;
import android.os.SystemClock;
import android.util.AtomicFile;
import android.util.Size;
import com.google.ar.core.Camera;
import com.google.ar.core.CameraConfig;
import com.google.ar.core.CameraIntrinsics;
import com.google.ar.core.Config;
import com.google.ar.core.Frame;
import com.google.ar.core.Pose;
import com.google.ar.core.Session;
import com.google.ar.core.TrackingState;
import java.io.BufferedWriter;
import java.io.File;
import java.io.FileOutputStream;
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.StandardOpenOption;
import java.time.Instant;
import org.json.JSONException;
import org.json.JSONObject;

/** Owns the CSV and metadata for one recording. All access is serialized by the activity. */
final class Take {
    private static final String HEADER = "timestamp_ns,tracking_state,failure_reason,"
            + "tx,ty,tz,qx,qy,qz,qw,fx,fy,cx,cy,width,height,"
            + "tex_fx,tex_fy,tex_cx,tex_cy,tex_width,tex_height,raw_tx,raw_ty,raw_tz";

    final String name;
    final File video;
    final long startedElapsedMs = SystemClock.elapsedRealtime();

    private final AtomicFile metadataFile;
    private final JSONObject metadata;
    private final BufferedWriter csv;
    private final File marksFile;
    private final TakeFrame reference = new TakeFrame();
    private final float[] translation = new float[3];
    private final float[] quaternion = new float[4];
    private final float[] focalLength = new float[2];
    private final float[] principalPoint = new float[2];
    private final int[] dimensions = new int[2];
    private final StringBuilder row = new StringBuilder(200);
    private long lastTimestamp;
    private long lastMarkTimestamp;
    private long rows;
    private int marks;
    private boolean previousTracked;
    private boolean referenceLost;
    private boolean jumped;
    private double distance;

    Take(Context context, File directory, String name, CameraConfig config, Config.FocusMode focus,
            long lastPreviewTimestamp) throws IOException, JSONException {
        this.name = name;
        lastTimestamp = lastPreviewTimestamp;
        video = new File(directory, name + ".mp4");
        File csvFile = new File(directory, name + "_poses.csv");
        marksFile = new File(directory, name + "_marks.csv");
        File jsonFile = new File(directory, name + "_meta.json");
        metadataFile = new AtomicFile(jsonFile);
        if (!SavedTakes.files(directory, name).isEmpty()) {
            throw new IOException("A take named " + name + " already exists.");
        }

        metadata = new JSONObject()
                .put("take", name)
                .put("device_manufacturer", Build.MANUFACTURER)
                .put("device_model", Build.MODEL)
                .put("android_version", Build.VERSION.RELEASE)
                .put("android_api_level", Build.VERSION.SDK_INT)
                .put("arcore_sdk_version", BuildConfig.ARCORE_SDK_VERSION)
                .put("arcore_runtime_version", arRuntimeVersion(context))
                .put("camera_config", new JSONObject()
                        .put("camera_id", config.getCameraId())
                        .put("facing", config.getFacingDirection().name())
                        .put("image_size", sizeJson(config.getImageSize()))
                        .put("texture_size", sizeJson(config.getTextureSize()))
                        .put("fps_min", config.getFpsRange().getLower())
                        .put("fps_max", config.getFpsRange().getUpper())
                        .put("depth_sensor_usage", config.getDepthSensorUsage().name())
                        .put("stereo_camera_usage", config.getStereoCameraUsage().name()))
                .put("focus_mode", focus.name())
                .put("pose_reference", "local_anchor")
                .put("start_wall_clock_utc", Instant.now().toString())
                .put("stop_wall_clock_utc", JSONObject.NULL)
                .put("mark_count", 0)
                .put("status", "recording");

        csv = Files.newBufferedWriter(csvFile.toPath(), StandardCharsets.UTF_8,
                StandardOpenOption.CREATE_NEW, StandardOpenOption.WRITE);
        try {
            csv.write(HEADER);
            csv.newLine();
            csv.flush();
            writeMetadata();
        } catch (IOException e) {
            try {
                csv.close();
            } catch (IOException closeError) {
                e.addSuppressed(closeError);
            }
            throw e;
        }
    }

    void writeFrame(Session session, Frame frame, Camera camera) throws IOException {
        long timestamp = frame.getTimestamp();
        if (timestamp <= lastTimestamp) {
            return;
        }

        TrackingState state = camera.getTrackingState();
        Pose raw = camera.getPose();
        Pose pose = state == TrackingState.TRACKING ? reference.cameraPose(session, raw) : null;
        referenceLost = state == TrackingState.TRACKING && pose == null;
        if (referenceLost) {
            state = TrackingState.PAUSED;
        }
        if (pose == null) {
            pose = Pose.IDENTITY;
        }
        float dx = pose.tx() - translation[0];
        float dy = pose.ty() - translation[1];
        float dz = pose.tz() - translation[2];
        boolean tracked = state == TrackingState.TRACKING;

        pose.getTranslation(translation, 0);
        pose.getRotationQuaternion(quaternion, 0);
        CameraIntrinsics intrinsics = camera.getImageIntrinsics();
        intrinsics.getFocalLength(focalLength, 0);
        intrinsics.getPrincipalPoint(principalPoint, 0);
        intrinsics.getImageDimensions(dimensions, 0);

        row.setLength(0);
        row.append(timestamp).append(',').append(state.name())
                .append(',').append(referenceLost ? "ANCHOR_UNAVAILABLE" : camera.getTrackingFailureReason().name());
        for (float value : translation) {
            row.append(',').append(value);
        }
        for (float value : quaternion) {
            row.append(',').append(value);
        }
        row.append(',').append(focalLength[0]).append(',').append(focalLength[1])
                .append(',').append(principalPoint[0]).append(',').append(principalPoint[1])
                .append(',').append(dimensions[0]).append(',').append(dimensions[1]);
        // Keep both sets of intrinsics until the phone's recorded video track is verified.
        CameraIntrinsics texture = camera.getTextureIntrinsics();
        texture.getFocalLength(focalLength, 0);
        texture.getPrincipalPoint(principalPoint, 0);
        texture.getImageDimensions(dimensions, 0);
        row.append(',').append(focalLength[0]).append(',').append(focalLength[1])
                .append(',').append(principalPoint[0]).append(',').append(principalPoint[1])
                .append(',').append(dimensions[0]).append(',').append(dimensions[1]);
        row.append(',').append(raw.tx()).append(',').append(raw.ty()).append(',').append(raw.tz());
        csv.write(row.toString());
        csv.newLine();
        rows++;
        if (tracked && previousTracked) {
            double step = Math.sqrt(dx * dx + dy * dy + dz * dz);
            distance += step;
            jumped |= step > 3.0 * (timestamp - lastTimestamp) / 1e9;
        }
        lastTimestamp = timestamp;
        previousTracked = tracked;
    }

    boolean referenceLost() {
        return referenceLost;
    }

    boolean jumped() {
        return jumped;
    }

    double distanceMeters() {
        return distance;
    }

    int markCount() {
        return marks;
    }

    boolean markPlace() throws IOException {
        if (!previousTracked || lastTimestamp == lastMarkTimestamp) {
            return false;
        }
        String header = marksFile.exists() ? "" : "timestamp_ns,mark_number\n";
        byte[] entry = (header + lastTimestamp + "," + (marks + 1) + "\n").getBytes(StandardCharsets.UTF_8);
        Files.write(marksFile.toPath(), entry, StandardOpenOption.CREATE, StandardOpenOption.APPEND);
        lastMarkTimestamp = lastTimestamp;
        marks++;
        return true;
    }

    /** Close flushes buffered rows. Even if it fails, record the error in the metadata. */
    String finish(String reason, String error) throws IOException, JSONException {
        if (rows == 0 && error == null) error = "No poses recorded. Restart the camera and retry.";
        try {
            reference.detach();
        } catch (RuntimeException e) {
            if (error == null) error = "Could not release the tracking reference.";
        }
        try {
            csv.close();
        } catch (IOException e) {
            String csvError = "CSV close failed: " + e.getMessage();
            error = error == null ? csvError : error + ". " + csvError;
        }
        metadata.put("stop_wall_clock_utc", Instant.now().toString())
                .put("status", error == null ? "saved" : "incomplete")
                .put("stop_reason", reason)
                .put("error", error == null ? JSONObject.NULL : error)
                .put("pose_reference", reference.rawOnly() ? "world" : "local_anchor")
                .put("pose_rows", rows)
                .put("mark_count", marks)
                .put("distance_m", distance);
        writeMetadata();
        return error;
    }

    private void writeMetadata() throws IOException {
        FileOutputStream stream = metadataFile.startWrite();
        try {
            stream.write((metadata.toString() + "\n").getBytes(StandardCharsets.UTF_8));
            metadataFile.finishWrite(stream);
        } catch (IOException e) {
            metadataFile.failWrite(stream);
            throw e;
        }
    }

    private static JSONObject sizeJson(Size size) throws JSONException {
        return new JSONObject().put("width", size.getWidth()).put("height", size.getHeight());
    }

    private static Object arRuntimeVersion(Context context) {
        try {
            PackageInfo info = context.getPackageManager().getPackageInfo("com.google.ar.core", 0);
            return new JSONObject().put("name", info.versionName).put("code", info.getLongVersionCode());
        } catch (PackageManager.NameNotFoundException | JSONException e) {
            return JSONObject.NULL;
        }
    }
}
