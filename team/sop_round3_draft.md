# Round 3 capture SOP

Use this draft for the hostel rehearsal. Record what works in the [phone session](phone_session_13dec.md). On 16 December use the tested settings and the [venue runbook](runbook_16dec.md) for hand-over and deadlines.

## 1. Pack and choose the camera

Abhinav films. Siddhant measures, logs, copies and checks. Swap roles during practice. Bring the OnePlus 15R, charged gimbal, power bank, USB cable and SSD, 5090 laptop and charger, tape or laser measure, masking tape, pen and printed markers M1 to M12. Check one black square measures 16.9 cm. Aim for at least 60 GB free on the phone at the venue and check against the measured recording rate.

Fit the phone without its case. Set slow Follow mode, landscape, Do Not Disturb and airplane mode. Restore Bluetooth for the gimbal if needed. Use the camera that passed the rehearsal.

- With Namma Space Capture, use the tested focus mode. Move sideways a few steps facing a detailed surface, return to the start and wait for green **TRACKING**. If **Check path** appears, finish the take and check it before moving on.
- With the stock camera, use the tested 1× setting, normally 1080p30. Turn off HDR, beauty and electronic stabilisation where possible. Lock focus, exposure and white balance where available. Log places by hand.

## 2. Survey one floor

1. Walk it once. Photograph the plan and signs. Mark corridors, rooms, stairs and the official place names on the sketch. Arrange a time to return to crowded areas.
2. With permission, tape numbered sheets flat at **at least two well-separated points per floor** that you can identify on the plan. Use corridor ends, junctions and staircase approaches. Add tape crosses at doorways and landings. Keep IDs unique across floors. If tape is prohibited, use identifiable floor details and photograph them.
3. **Use every plan marker as the start or end of at least one accepted take.** If a corridor goes M1 to M1, start the next room approach at M2. Passing over M2 halfway through a take does not log its position. Mark the exact centres on the plan. Measure between them. Measure floor to lens and how far the camera sits ahead of your feet. Record the usual heading at each endpoint. Photograph the layout before moving on.
4. Copy [the survey template](measurements_template.json) to `field/measurements.json`. Enter centimetres, floor names, `camera_height_cm`, `hold_offset_cm`, lengths and widths of corridors and rooms, door widths, step count, several riser heights and tread depth for each stair connection. Include marker IDs on measured lines. Remove unused examples. Keep official names by floor in `place_names`.
5. Start `field/capture_log.csv`. Add one row per attempt, including rejected takes. Use the full video stem for `take`. Record endpoint IDs, heading, mark number and place, interruptions and any replacement in the log.

   ```csv
   take,floor,area,start_marker,end_marker,original_file,pose_file,notes,verdict
   R01_FF_Corridor,FF,Corridor,M1,M1,R01_FF_Corridor.mp4,R01_FF_Corridor_poses.csv,Faced stairs at both ends,accepted
   ```

## 3. Record a connected walk

1. Give the take a fresh number. Start at the logged marker and stand still for 3 seconds. Walk forward at about 0.5 m/s. Film the full sheet on approach or departure with the floor edge in view.
2. Cover each corridor in lanes. Under 2.2 m wide, walk about 0.5 m either side of centre. In wider spaces use three or more lanes about 0.7 m apart, outer lanes about 1 m from the walls. Change lanes at each end.

   | Pass | Where to aim |
   |---|---|
   | 1 and 2 | Chest height, level, out on one lane and back on another. |
   | 3 and 4 | Outer lanes, 30° to 45° across towards the opposite wall. Show both walls, door frames and skirting. |
   | 5 | Tilt down about 35°. Repeat in reverse on plain or shiny floors. |
   | 6 | Tilt up about 20° for the ceiling edge. |

3. At every doorway, junction, landing and U-turn, keep a door frame, sign, floor tiles or distant corridor in view. Stay about 1 m off the inside wall where space permits. Take 3 to 4 seconds per quarter turn and 6 to 8 seconds per U-turn. Look back over the last 3 to 4 m for 2 to 3 seconds. If a blank wall fills the frame, tilt down to the floor edge. The hostel lobby, common-room doorway and stair landing all lost visual detail here.
4. Film each room **in the same take as its corridor approach and return**. For a separate room take, start several metres back on the recorded corridor. Enter through the door, circle the perimeter facing inwards, then turn slowly at the centre once level and once tilted down. Pass within 1 to 2 m of each important object. Leave through the same door and repeat the shared corridor stretch.
5. Once per place, stand where a visitor should arrive, face the door or sign, and hold still. With tracking active, press **Mark place** once or use the tested gimbal button. Check the count goes up by one. Hold for another second. Log the number and name. With the stock camera, log the name and time instead. Mark stairs from the floor landing. A place mark records a timestamp. The reconstruction supplies its position. The numbered floor sheets locate the plan.
6. If someone crosses, continue when safe. Note the time. Return for any blocked stretch while the crew is there. End at a logged marker, hold still for 3 seconds, stop and wait for **Saved**.

## 4. Join adjacent floors

1. Mark the foot, intermediate landing and top where permitted. Count risers on each flight separately. Enter the counts in `flights` and their sum in `steps`. Measure the intermediate landing height independently and log it.
2. Include several metres of corridor at both ends. Film up and down separately along the same line. At each floor use the same endpoint in both takes and face the same door or sign for 3 to 5 seconds.
3. Walk slowly, look ahead and pause for 2 seconds on the intermediate landing. Keep the halves similar in duration. **Stop on the other floor.** A lift ride cannot replace the stair footage.

| Example video | Walk |
|---|---|
| `R01_FF_Corridor.mp4` | First floor corridor |
| `R02_FF_CommonRoom.mp4` | Corridor into the common room and back |
| `R03_Stairs_FF-SF.mp4` | First staircase up |
| `R04_Stairs_SF-FF.mp4` | First staircase down |
| `R05_SF_Corridor.mp4` | Second floor corridor |
| `R06_StairsB_FF-SF.mp4` | Second staircase up |
| `R07_StairsB_SF-FF.mp4` | Second staircase down |

Use the actual filming order. `Stairs` and `StairsA` mean the same staircase. Use `StairsB` in both directions for the second one. Keep only one accepted take per staircase and direction. Floor codes include `B1`, `GF`, `FF`, `SF`, `TF` and `4F`. The display names come from the survey.

## 5. Check before leaving each floor

1. Copy originals into `field/incoming/`. Keep phone originals. Copy each batch into a fresh flat folder under `field/checks/`. For an app take include the MP4, `_poses.csv`, `_meta.json` and, if marked, `_marks.csv`. Every file must have the same stem before its suffix. Check sizes and playback through the end.
2. On the 5090, from the unpacked ZIP in WSL, use the [runbook's paths](runbook_16dec.md#check-commands-on-the-5090). Set `BATCH` to this copy. Run both commands while refilming is still possible. Change the check ID for each new batch.

   ```bash
   python pipeline/takecheck.py "$BATCH" --decode
   bash namma.sh "$BATCH" "$FIELD/measurements.json" --check --id check-ff-01
   ```

   For intentional stock video add `--stock` to the first command. Verify the direction and shape of its walk by hand. For an app take with a fully taped walking path, add `--tape R01_FF_Corridor=20` only if the total distance walked really was 20 m.
3. Compare each path drawing and mark count with the log. Check for lost tracking, jumps, turn failures, missing files, unreadable signs and blocked views. Recopy a bad transfer first. Correct naming errors consistently across the set and log. Refilm real gaps now with a new number.
4. As soon as the next corridor is ready, run both checks on a fresh batch containing both corridors and the connecting stairs. Trace every corridor, room and stair direction on the sketch. Log both verdicts. Keep accepted sets in `field/videos/`, the survey and log beside that folder, and plan and photos in `field/plan/`. Keep tests and rejected takes outside `videos/`, including its subfolders.
