# Round 3 capture SOP (draft, 6 Dec; revised 9 Dec)

Draft for the hostel rehearsal recapture. It is finalised after the Round 3 instructions arrive, then adjusted on 16 Dec to the venue and the rough floor plan the organizers give.

Goal: every walkable metre seen from both directions, every wall, floor edge and ceiling edge seen at least once from close, and the stairs tied to both floors. Pausing broke the Round 2 corridor turns; walls and floor edges are where splats smear (Tron and Sunday Wasters break down less there because they filmed close to the walls).

## Kit

- OnePlus 15R on the gimbal (DJI Osmo Mobile 7, phone without its case), at least 60 GB free at the venue (20 GB is enough for the 13 Dec tests, which measure MB per minute), charged, plus a power bank. Gimbal in Follow mode with slow follow speed; tilt set by hand for the low and high passes.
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

One recording per corridor and per room, with all its passes in that one recording; several recordings per floor are fine. Start and end at a marker, standing still for 3 s at each end so the tracking settles. Walk slowly (about 0.5 m/s) and turn round instead of walking backwards. If someone walks through, keep going.

On one pass, stand at each place, face it so its door or sign fills the view, press **Mark place** (or the gimbal's volume button), and hold still for a second. Check that the mark count goes up. Mark stairs from the floor landing.

Per corridor, back and forth in lanes, side-stepping to the next lane at each end so the whole width is covered:
- **Lanes.** Corridor under about 2.2 m wide: two lanes, each about 0.5 m either side of the centre line. Wider corridors and halls: three or more lanes about 0.7 m apart, the outer ones about 1 m from the wall.
- **Pass 1 and 2, level.** Out on one lane facing forward, camera level at chest height; back on the next lane.
- **Pass 3 and 4, angled.** Out and back on the outer lanes, the camera turned 30–45° across the corridor towards the opposite wall, so each wall, door frame and skirting is seen at an angle from the far side (not from 30 cm away).
- **Pass 5, floor.** Camera tilted down about 35°, both directions if the floor is shiny or plain. This is what keeps the floor flat in the model: a shiny floor seen only at a shallow angle reflects the ceiling, and the reflection turns into dips and holes.
- **Pass 6, ceiling.** Camera tilted up about 20°, one direction.

The ends of the corridor, where each pass turns round, are where Round 2 maps folded. Make every turn-round wide and slow, as described below. More passes means more frames and a longer build; the weekend recapture measures how much longer.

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

Stairs: one recording per direction per staircase. Going up starts at the bottom marker on the lower floor and ends at the top marker on the upper floor (`R03_Stairs_FF-SF`); going down is a second recording the other way (`R04_Stairs_SF-FF`). Use `Stairs` or `StairsA` for the first staircase and `StairsB` for both directions on the second. Never go up and come back down in one recording: the pipeline gives the first half of a stairs take to the first floor in its name and the second half to the other, so a round trip would tie one floor's frames to the other floor. `takecheck.py` refuses such a take. Slow on the steps, look ahead, pause 2 s on each landing. Overlap a few metres of each floor's corridor at both ends.

## Before leaving the venue

1. Copy the recordings and their pose and mark CSVs to the laptop. Check each recording plays to the end.
2. Run `python pipeline/takecheck.py capture/` (tape lengths with `--tape TAKE=METRES`). It flags names the pipeline cannot place, stairs takes that do not go one way, short or broken videos, tracking loss, tracking jumps and pose logs that do not cover the video. It also draws each take's phone path from above, so a floor with an obviously wrong shape shows.
3. Check coverage on the sketch: every corridor done in every lane and both directions, every room, both stair directions as separate takes.
4. Refilm any gap now.

## Hand-over layout

Include the staircase letter in both the video and pose log names for a second staircase.
Keep each `_marks.csv` beside the video and `_poses.csv` with the same take name.

```
capture/                              names as the pipeline reads them (README.md, "Input")
  R01_FF_Corridor.mp4    R01_FF_Corridor_poses.csv    one recording per corridor or room
  R02_FF_CommonRoom.mp4  R02_FF_CommonRoom_poses.csv
  R03_Stairs_FF-SF.mp4   R03_Stairs_FF-SF_poses.csv   stairs going up
  R04_Stairs_SF-FF.mp4   R04_Stairs_SF-FF_poses.csv   stairs going down
  R05_SF_Corridor.mp4    R05_SF_Corridor_poses.csv
  R06_StairsB_FF-SF.mp4  R06_StairsB_FF-SF_poses.csv  second staircase going up
  R07_StairsB_SF-FF.mp4  R07_StairsB_SF-FF_poses.csv  second staircase going down
  measurements.json                   tape readings, camera height
  markers.json                        marker id, floor, position on the sketch, marker-to-marker lengths
  capture_log.csv                     take, floor, start and end marker, notes
  photos/                             POI signs, marker layout
```

## Phone motion data (ARCore)

ARCore tracks the phone from the camera and motion sensors (visual-inertial odometry): a position in metres and an orientation for every camera frame, with gravity known. No LiDAR is involved; the OnePlus has none.

The camera can only be used by one app at a time, so the video and the poses must come from the same recording. ARCore's Recording and Playback API records the camera stream with the motion sensor data in one MP4. The resolution is whatever camera configuration ARCore allows on the phone; it is unverified on the OnePlus 15R and may be below the 1920×1080 our pipeline uses now. A small Android app of our own, built from Google's open-source recording sample, writes the MP4 and a per-frame pose CSV (timestamp, position, orientation, tracking state). To build and test first: confirm the recorded resolution and image quality on the OnePlus 15R against its normal camera app, and check that the gimbal does not upset tracking.

Fallback if the recorded video is worse than the camera app's: film with the camera app as in Round 2 and skip the poses for that take.
