package org.nammaspace.capture;

import com.google.ar.core.Pose;
import com.google.ar.core.Session;

/**
 * Camera pose for one take. World poses only: on the OnePlus 15R (ARCore 1.58) Session.createAnchor
 * during an MP4 recording throws FatalException and ends the recording with IO_ERROR (15 Dec).
 * Path jumps are caught later by pipeline/arcore.py, which drops jumping traces from mapping.
 */
final class TakeFrame {
    boolean rawOnly() {
        return true;
    }

    Pose cameraPose(Session session, Pose worldFromCamera) {
        return worldFromCamera;
    }

    void detach() {
    }
}
