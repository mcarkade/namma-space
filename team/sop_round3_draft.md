# Round 3 capture SOP

[Print the three-page field guide](print/round3-field-guide.pdf) · [Phone tests](phone_session_13dec.md) · [Runbook and commands](runbook_16dec.md)

**Abhinav films. Siddhant logs the walk and checks copies.** The goal is a connected walk through every requested room, entrance and floor. Use the route below as a starting point. Adapt it to the actual plan, access and instructions.

## 1. Pack and choose the camera

Bring the phone, charged gimbal, tape measure, pen, laptop, USB cable and SSD. Check phone storage against the measured recording rate. Use the [tested camera](phone_session_13dec.md), landscape, rear 1×, one resolution and frame rate. Clean the lens. Keep it at a steady chest height. If app tracking or image quality fails, use the stock camera and log times.

## 2. Survey one floor

Choose **two fixed points per floor** you can find on the plan. Use an exact tile joint by a named door, or a threshold corner you can stand on safely. Printed sheets are optional. Use a small tape cross only where permitted.

- M1 and M3 are **stair approaches** on the lower and upper floors. Stand about 3–5 m from the stairs where space allows. Choose M2 and M4 near the opposite ends with room to turn. Photograph each reference and note which way to face.
- In the [survey](measurements_template.json), record names by floor, camera height, forward lens offset, corridor and door widths and distances between points in cm. Keep a third landmark and a separate length for checks.
- Mark the same IDs on the plan and in the [log](capture_log.csv). Use each as a start or end. The still frames at the ends locate these points. No button press is needed for M1–M4.

## 3. Record a connected walk

**Stairs in the middle, as at the hostel.** Start at M1 on the shorter side. Walk to the near end, turn wide, retrace past M1 and the stairs, then continue to M2. Keep recording through the turn. Return from M2 to M1 in the next clip. Repeat upstairs from M3. Measure the straight distance between references, excluding the detour.

**Stairs at one end.** Cover the approach, then walk straight to the far reference and back. For a junction, film each branch out and back through the same junction. On a single floor omit the stair clips. Follow the actual plan and permitted areas.

For this two-floor example, film **six takes**. Type the name without the extension in the app. For stock video keep the original, log its filename and give the working copy the listed name. FF and SF mean first and second floors.

| Take | Start → end | What to film |
|---|---|---|
| `R01_FF_Corridor` | M1 → near end → M2 | Turn before the wall. Pass the stairs and continue to the far end. |
| `R02_FF_CorridorBack` | M2 → M1 | Restart facing the same view. Turn slowly and return on the other side. |
| `R03_Stairs_FF-SF` | M1 → M3 | Repeat the lower approach, climb once and walk into the upper corridor. |
| `R04_SF_Corridor` | M3 → near end → M4 | Cover both arms of the upper corridor. Include signs and rooms. |
| `R05_SF_CorridorBack` | M4 → M3 | Return on the other side. Cover missed views. |
| `R06_Stairs_SF-FF` | M3 → M1 | Descend the same stairs and finish at the original lower reference. |

**At every stop:** hold still for 3 seconds, stop and wait for Saved. Stay in place. Start the next take at the same height facing the same landmark. Hold for 3 seconds, then turn gradually. Include several metres of the same textured corridor on both sides of each join. If you moved away, return to a filmed stretch and repeat it before continuing. Matching uses shared image detail. The filename only tells the software which floors can connect.

**Rooms:** corridor → through the door → circle inside looking inward → show the floor and doorway → back through the same door → continue along the corridor. For a separate room take, start and end several metres into the already filmed corridor. A branch can loop back to a known junction. No need to close every loop.

**Mark destinations.** Prioritize requested places, similar doors and one clearly signed example. Show the doorway from two angles. Stand on the corridor side where a visitor should stop. Face the sign, wait for green tracking, tap **Mark place** once, check the count rose by one and hold another second. Use the gimbal button only if tested. Log the take, floor, mark number and name. With stock video or a missed tap, write the elapsed video time instead.

**Opposite doors.** Mark one on the way out and the other on the return. Move close to each entrance. Turning in place puts both pins near the same spot. For two names sharing one entrance, mark once and log both names. Keep filming if a mark is missed. We can place it by hand.

**Coverage:** walk about 0.5 m/s. Keep a textured edge visible. Turn wide over 3–4 seconds per quarter turn. Angle across the corridor on the return. Add short, overlapping passes only for missed walls, shiny floors, ceiling edges or views blocked by people. Check the footage before moving on.

## 4. Join adjacent floors

Count risers on each flight separately. Enter the actual counts in `flights` and the sum in `steps`. Measure several risers, tread depth, width and intermediate landing height. Note the middle landing on the sketch.

Use the same line, height and landmarks both ways. Pause 2 seconds at the middle landing. Keep the approaches and both halves similar in duration. Face the same landmark at each corresponding endpoint for 3–5 seconds. Keep one accepted section per direction per staircase. For another staircase use `StairsB` both ways. For another floor repeat the pattern one level at a time. A lift ride cannot join the floors.

## One continuous recording

For a single take, use `R00_FF_Walk` and follow the same route without stopping. **Hold for 6 seconds at each change of section.** Siddhant notes the elapsed time halfway through each hold. Do not pause the phone recording or skip the walk between places. If a time is missing, review the original before packing.

Keep the original video and its app files intact. Before the ZIP, put a reviewed `R00_FF_Walk_sections.csv` next to the video. Copy the [example CSV](sections_example.csv) and replace these seconds with the real times.

```csv
start_s,take
0,R01_FF_Corridor
80,R02_FF_CorridorBack
155,R03_Stairs_FF-SF
205,R04_SF_Corridor
290,R05_SF_CorridorBack
370,R06_Stairs_SF-FF
```

Start at 0. Each row runs until the next start, and the last runs to the end. Log one row per section with the matching take name, endpoints, original filename and original mark numbers. Use distinct take names across the batch. The pipeline groups frames without cutting or re-encoding the video. It cannot infer arbitrary floors or recover views you skipped. Check a continuous walk immediately after stopping. Separate clips let you check sooner and repeat less.

## 5. Check before leaving each floor

1. Keep two copies of the originals, pose, mark and metadata files, survey, plan and log. Keep camera tests and rejected clips outside the build. Preserve the same stem for each set of files.
2. Follow the [field commands](runbook_16dec.md#check-commands-on-the-5090). Run `takecheck.py --decode` (add `--stock` for stock footage) and `namma.sh … --check`. For separate clips check each floor, then both corridors and their stairs together. For a continuous file check the full recording with its section list.
3. Inspect the reported times, missing areas, stair joins, sign readability and mark count. Recopy bad transfers. Refilm actual gaps now with a fresh ID and shared views. Verify section boundaries before handover.
