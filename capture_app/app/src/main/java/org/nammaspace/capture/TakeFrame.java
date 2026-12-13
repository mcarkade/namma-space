package org.nammaspace.capture;

import com.google.ar.core.Anchor;
import com.google.ar.core.Pose;
import com.google.ar.core.Session;
import com.google.ar.core.TrackingState;
import com.google.ar.core.exceptions.NotTrackingException;
import com.google.ar.core.exceptions.ResourceExhaustedException;

/** Keep one nearby reference. ARCore can change both world poses on every update. */
final class TakeFrame {
    private Anchor anchor;
    private Pose takeFromAnchor = Pose.IDENTITY;

    Pose cameraPose(Session session, Pose worldFromCamera) {
        try {
            if (anchor == null) {
                // Retain gravity as +Y even when the camera starts tilted.
                anchor = session.createAnchor(worldFromCamera.extractTranslation());
            }
            if (anchor.getTrackingState() != TrackingState.TRACKING) {
                return null;
            }
            Pose worldFromAnchor = anchor.getPose();
            Pose local = worldFromAnchor.inverse().compose(worldFromCamera);
            Pose result = takeFromAnchor.compose(local);
            // Hand off within one frame, before reaching ARCore's recommended 8 m radius.
            if (local.tx() * local.tx() + local.ty() * local.ty() + local.tz() * local.tz() > 36f) {
                Anchor next = session.createAnchor(worldFromCamera.extractTranslation());
                if (next.getTrackingState() == TrackingState.TRACKING) {
                    takeFromAnchor = takeFromAnchor.compose(worldFromAnchor.inverse().compose(next.getPose()));
                    anchor.detach();
                    anchor = next;
                } else {
                    next.detach();
                }
            }
            return result;
        } catch (NotTrackingException | ResourceExhaustedException e) {
            return null;
        }
    }

    void detach() {
        if (anchor != null) {
            anchor.detach();
        }
    }
}
