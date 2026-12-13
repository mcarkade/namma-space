package org.nammaspace.capture;

import static org.junit.Assert.*;

import com.google.ar.core.Anchor;
import com.google.ar.core.Pose;
import com.google.ar.core.Session;
import com.google.ar.core.TrackingState;
import org.junit.Test;

public class TakeFrameTest {
    private static class Reference extends Anchor {
        Pose pose;
        TrackingState state = TrackingState.TRACKING;

        @Override public Pose getPose() { return pose; }
        @Override public TrackingState getTrackingState() { return state; }
        @Override public void detach() { state = TrackingState.STOPPED; }
    }

    private static class Walk extends Session {
        Reference current;

        @Override public Anchor createAnchor(Pose pose) {
            current = new Reference();
            current.pose = pose;
            return current;
        }
    }

    private static void samePose(Pose expected, Pose actual) {
        assertArrayEquals(expected.getTranslation(), actual.getTranslation(), .0001f);
        assertArrayEquals(expected.getZAxis(), actual.getZAxis(), .0001f);
        assertArrayEquals(expected.getYAxis(), actual.getYAxis(), .0001f);
    }

    @Test public void worldUpdatesCancelButCameraMotionSurvives() {
        TakeFrame frame = new TakeFrame();
        Walk walk = new Walk();
        Pose tilt = Pose.makeRotation(.5f, 0, 0, .8660254f);
        Pose world = Pose.makeTranslation(-1.35f, -1.85f, -.49f);
        samePose(tilt, frame.cameraPose(walk, world.compose(tilt)));
        Reference start = walk.current;
        Pose correction = Pose.makeTranslation(.564f, -.012f, .643f)
                .compose(Pose.makeRotation(0, .5f, 0, .8660254f));
        world = correction.compose(world);
        start.pose = correction.compose(start.pose);
        samePose(tilt, frame.cameraPose(walk, world.compose(tilt)));
        Pose stairs = Pose.makeTranslation(7, 1, 0).compose(tilt);
        samePose(stairs, frame.cameraPose(walk, world.compose(stairs)));
        assertEquals(TrackingState.STOPPED, start.state);
        walk.current.state = TrackingState.PAUSED;
        assertNull(frame.cameraPose(walk, world.compose(stairs)));
        walk.current.state = TrackingState.TRACKING;
        samePose(stairs, frame.cameraPose(walk, world.compose(stairs)));
        Pose jump = Pose.makeTranslation(.856f, 0, 0).compose(stairs);
        samePose(jump, frame.cameraPose(walk, world.compose(jump)));
        frame.detach();
        assertEquals(TrackingState.STOPPED, walk.current.state);
    }
}
