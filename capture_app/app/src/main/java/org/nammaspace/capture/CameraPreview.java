/*
 * Copyright 2017 Google LLC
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

import android.opengl.GLES11Ext;
import android.opengl.GLES20;
import com.google.ar.core.Coordinates2d;
import com.google.ar.core.Frame;
import java.nio.ByteBuffer;
import java.nio.ByteOrder;
import java.nio.FloatBuffer;

/** Camera-only adaptation of the Recording and Playback sample's BackgroundRenderer. */
final class CameraPreview {
    private static final int TEXTURE_TARGET = GLES11Ext.GL_TEXTURE_EXTERNAL_OES;
    private static final String VERTEX_SHADER =
            "attribute vec2 position; attribute vec2 texCoord; varying vec2 uv;"
            + "void main() { gl_Position = vec4(position, 0.0, 1.0); uv = texCoord; }";
    private static final String FRAGMENT_SHADER =
            "#extension GL_OES_EGL_image_external : require\n"
            + "precision mediump float; uniform samplerExternalOES camera; varying vec2 uv;"
            + "void main() { gl_FragColor = texture2D(camera, uv); }";

    private final FloatBuffer positions = floatBuffer(8);
    private final FloatBuffer textureCoordinates = floatBuffer(8);
    private int program;
    private int positionLocation;
    private int coordinateLocation;
    private int samplerLocation;
    private boolean hasCoordinates;
    int textureId;

    CameraPreview() {
        positions.put(new float[] {-1, -1, 1, -1, -1, 1, 1, 1}).rewind();
    }

    void createOnGlThread() {
        hasCoordinates = false;
        int[] textures = new int[1];
        GLES20.glGenTextures(1, textures, 0);
        textureId = textures[0];
        GLES20.glBindTexture(TEXTURE_TARGET, textureId);
        GLES20.glTexParameteri(TEXTURE_TARGET, GLES20.GL_TEXTURE_WRAP_S, GLES20.GL_CLAMP_TO_EDGE);
        GLES20.glTexParameteri(TEXTURE_TARGET, GLES20.GL_TEXTURE_WRAP_T, GLES20.GL_CLAMP_TO_EDGE);
        GLES20.glTexParameteri(TEXTURE_TARGET, GLES20.GL_TEXTURE_MIN_FILTER, GLES20.GL_LINEAR);
        GLES20.glTexParameteri(TEXTURE_TARGET, GLES20.GL_TEXTURE_MAG_FILTER, GLES20.GL_LINEAR);

        int vertex = compile(GLES20.GL_VERTEX_SHADER, VERTEX_SHADER);
        int fragment = compile(GLES20.GL_FRAGMENT_SHADER, FRAGMENT_SHADER);
        program = GLES20.glCreateProgram();
        GLES20.glAttachShader(program, vertex);
        GLES20.glAttachShader(program, fragment);
        GLES20.glLinkProgram(program);
        GLES20.glDeleteShader(vertex);
        GLES20.glDeleteShader(fragment);
        int[] linked = new int[1];
        GLES20.glGetProgramiv(program, GLES20.GL_LINK_STATUS, linked, 0);
        if (linked[0] == 0) {
            throw new IllegalStateException(GLES20.glGetProgramInfoLog(program));
        }
        positionLocation = GLES20.glGetAttribLocation(program, "position");
        coordinateLocation = GLES20.glGetAttribLocation(program, "texCoord");
        samplerLocation = GLES20.glGetUniformLocation(program, "camera");
    }

    void draw(Frame frame) {
        if (frame.getTimestamp() == 0) {
            return;
        }
        if (!hasCoordinates || frame.hasDisplayGeometryChanged()) {
            positions.rewind();
            textureCoordinates.rewind();
            frame.transformCoordinates2d(Coordinates2d.OPENGL_NORMALIZED_DEVICE_COORDINATES,
                    positions, Coordinates2d.TEXTURE_NORMALIZED, textureCoordinates);
            hasCoordinates = true;
        }

        positions.rewind();
        textureCoordinates.rewind();
        GLES20.glUseProgram(program);
        GLES20.glActiveTexture(GLES20.GL_TEXTURE0);
        GLES20.glBindTexture(TEXTURE_TARGET, textureId);
        GLES20.glUniform1i(samplerLocation, 0);
        GLES20.glVertexAttribPointer(positionLocation, 2, GLES20.GL_FLOAT, false, 0, positions);
        GLES20.glVertexAttribPointer(coordinateLocation, 2, GLES20.GL_FLOAT, false, 0, textureCoordinates);
        GLES20.glEnableVertexAttribArray(positionLocation);
        GLES20.glEnableVertexAttribArray(coordinateLocation);
        GLES20.glDrawArrays(GLES20.GL_TRIANGLE_STRIP, 0, 4);
        GLES20.glDisableVertexAttribArray(positionLocation);
        GLES20.glDisableVertexAttribArray(coordinateLocation);
    }

    private static int compile(int type, String source) {
        int shader = GLES20.glCreateShader(type);
        GLES20.glShaderSource(shader, source);
        GLES20.glCompileShader(shader);
        int[] compiled = new int[1];
        GLES20.glGetShaderiv(shader, GLES20.GL_COMPILE_STATUS, compiled, 0);
        if (compiled[0] == 0) {
            throw new IllegalStateException(GLES20.glGetShaderInfoLog(shader));
        }
        return shader;
    }

    private static FloatBuffer floatBuffer(int count) {
        return ByteBuffer.allocateDirect(count * Float.BYTES)
                .order(ByteOrder.nativeOrder()).asFloatBuffer();
    }
}
