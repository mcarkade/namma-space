# Round 3 capture SOP (draft, 6 Dec)

Draft for the hostel rehearsal recapture. It is finalised after the Round 3 instructions arrive, then adjusted on 16 Dec to the venue and the rough floor plan the organizers give.

Goal: every walkable metre seen from both directions, every wall, floor edge and ceiling edge seen at least once from close, and the stairs tied to both floors. Pausing broke the Round 2 corridor turns; walls and floor edges are where splats smear (Tron and Sunday Wasters break down less there because they filmed close to the walls).

## Kit

- OnePlus 15R on the gimbal (DJI Osmo Mobile 7, phone without its case), at least 60 GB free, charged, plus a power bank. Gimbal in Follow mode with slow follow speed; tilt set by hand for the low and high passes.
- ARCore recorder app (see "Phone motion data" below): video and per-frame phone pose in one recording.
- Tape measure (5 m) and a long tape or laser measure for corridors.
- Masking tape and a marker pen for numbered floor markers.
- The organizers' rough floor plan, printed or on a second phone, to sketch on.

## Phone settings

- Main 1x camera, 1920×1080, 30 fps. No HDR, no beauty or night mode, no ultra-wide.
- Exposure and focus locked per floor once the light is checked; white balance fixed.
- Airplane mode and Do Not Disturb, so no call or notification interrupts a take.

## Before filming (about 15 min per floor)

1. Walk the floor once without filming. Sketch corridors, rooms, stairs and POIs on the rough plan and number them.
2. Put numbered floor markers (tape crosses) at: both ends of every corridor, every junction, the top and bottom of every stair flight, and each room door. They serve three uses: start and end points of takes, scale checks, and AR alignment points later.
3. Tape and write down: every corridor length, each room's length and width, door widths, every stair flight (steps × riser, tread), floor to floor, and the camera height on the gimbal. Measure marker-to-marker distances for the corridor-end markers.
4. Photograph each POI sign and the marker layout.

## Filming

One ARCore recording per floor. Start and end at the same marker, standing still for 3 s at the start and end so the tracking settles. Walk slowly (about 0.5 m/s), never stop mid-take. If someone walks through, keep going.

Per corridor, in this order:
1. **Centre pass out**: centre line, camera level at chest height, facing forward.
2. **Centre pass back**: the same corridor in the other direction.
3. **Wall passes** (corridors wider than about 2.5 m, and halls): one pass along each side, about 1 m from the wall, camera angled 30–45° across to the opposite wall.
4. **Low pass**: camera tilted down about 30°, covering the floor and skirting, both directions if time allows.
5. **High pass**: camera tilted up about 20°, covering the ceiling and the tops of the walls.

At turns and junctions: slow down, turn smoothly, look back over the last 3–4 m for 2–3 s, then carry on.

**Never let a plain wall fill the frame, above all while turning.** Every fold in the 6 Dec hostel maps came from 1–3 s where the camera swept past a blank wall from close up. This happened in four places: R01 at 43 s and 128 s, turning between the lobby and the long corridor; R07 at 86 s, going through the common-room door; and R05 at 38 s, on a stair landing. With nothing to match there, the mapper loses its place, and because both ends of a corridor look alike, it can attach the next stretch turned 180°. The same footage mapped clean on other runs, so these turns were borderline. Frames: `Deliverables/fold_spots/`.
- Turn wide, from the middle of the corridor or doorway and at least 1 m off the wall. Never hug the inside corner.
- Turn slowly: about 3–4 s for a quarter turn, 6–8 s for a U-turn.
- Keep something with detail in view throughout: a doorway, a sign, the floor tiles or the far end of the corridor. If a blank wall is unavoidable, angle the phone down so the floor edge stays in frame.
- The same applies to doorways, stair landings and corridor ends. The gimbal removes the blur, but not the blank wall.

Rooms:
1. Enter, walk the perimeter facing inward, about 1 m from the walls.
2. In the middle, turn slowly through 360° at chest height, then again tilted down.
3. Walk 1–2 m from each POI object so it comes out sharp.
4. Leave through the same door looking back into the corridor, so the room ties to the corridor.

Stairs: a separate recording that starts at the bottom marker on the lower floor and ends at the top marker on the upper floor, then comes back down. Slow on the steps, look ahead, pause 2 s on each landing. Overlap a few metres of each floor's corridor at both ends.

## Before leaving the venue

1. Copy the recordings to the laptop and check each one plays to the end.
2. Run `python pipeline/takecheck.py capture/` (tape lengths with `--tape TAKE=METRES`). It flags short or broken videos, tracking loss, tracking jumps and pose logs that do not cover the video. It also draws each take's phone path from above, so a floor with an obviously wrong shape shows.
3. Check coverage on the sketch: every corridor done in both directions, every room, both stair directions.
4. Refilm any gap now.

## Hand-over layout

```
capture/                              names as the pipeline reads them (README.md, "Input")
  R01_FF_Main.mp4   R01_FF_Main_poses.csv          one recording per floor
  R02_SF_Main.mp4   R02_SF_Main_poses.csv
  R03_Stairs_FF-SF.mp4  R03_Stairs_FF-SF_poses.csv stairs, one per direction
  measurements.json                   tape readings, camera height
  markers.json                        marker id, floor, position on the sketch, marker-to-marker lengths
  capture_log.csv                     take, floor, start and end marker, notes
  photos/                             POI signs, marker layout
```

## Phone motion data (ARCore)

ARCore tracks the phone from the camera and motion sensors (visual-inertial odometry): a position in metres and an orientation for every camera frame, with gravity known. No LiDAR is involved; the OnePlus has none.

The camera can only be used by one app at a time, so the video and the poses must come from the same recording. ARCore's Recording and Playback API records the camera stream with the motion sensor data in one MP4. The resolution is whatever camera configuration ARCore allows on the phone; it is unverified on the OnePlus 15R and may be below the 1920×1080 our pipeline uses now. A small Android app of our own, built from Google's open-source recording sample, writes the MP4 and a per-frame pose CSV (timestamp, position, orientation, tracking state). To build and test first: confirm the recorded resolution and image quality on the OnePlus 15R against its normal camera app, and check that the gimbal does not upset tracking.

Fallback if the recorded video is worse than the camera app's: film with the camera app as in Round 2 and skip the poses for that take.
