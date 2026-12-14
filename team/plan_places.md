# Places from the floor plan

The organizers give a rough floor plan, basic dimensions and the place names. They ask teams to construct the floor plan their model accepts and allow human labelling. We read the labels on their image, confirm the names and doors in the plan editor, and use recorded reference points to fit the plan to the walkable model. Hand tagging on the model remains available if the fit fails.

## Flow on 16 Dec

1. **While one of us films, the other** logs the landmarks and builds `plan.json` in the plan editor (`/plan.html`). Load one photo per floor. Set the scale using two clicks and a given distance. Trace corridors and open areas, and mark stairs, lifts and reference points. Import the OCR draft using the steps below. Check each pin against the plan and drag it to its door where needed. Click any missing places by hand. Download `plan.json` after tracing and review.
2. **After the build, or inside it:** `pipeline/places.py --scene <scene dir> --plan plan.json` fits each floor's plan to the model and writes `pois.json` and `plan_fit.json` in seconds. `run.py --plan` runs it after export. It never stops a build (`AGENTS.md` rule 1): a floor it cannot fit is reported and left for hand tagging.
3. **In the viewer:** the plan is drawn under the floor map from `plan_fit.json`; a person checks the places and drags any that are off with the existing place editor.

## Record the names and markers

Add these optional fields to `measurements.json`. Replace the examples with what you measured. Add marker distances to the existing `lengths` list.

```json
{
  "place_names": {"FF": ["Lab 101", "Lift"], "SF": ["Studio 101", "Lift"]},
  "hold_offset_cm": 30,
  "lengths": [{"id": "L7", "floor": "FF", "what": "M1 to M2", "markers": ["M1", "M2"], "cm": 1000}]
}
```

The build writes the official names and zero-based scene floor indices to `place_names.json`. Each sign, object query and capture mark uses its floor's list. A separate `--names names.txt` overrides that matching with one list shared by every floor. Use the survey if two floors share room numbers.

Measure the horizontal distance from the chosen floor point under your feet to the point under the camera, looking straight ahead. Record it as `hold_offset_cm`. Use 0 only for a camera directly over the cross. Name every marker once across the building. Stand facing forward on the point for three seconds at both ends. Save `capture_log.csv` beside `measurements.json`. Use one row per take. Leave unknown markers blank. Printed sheets are optional. For a [continuous recording](sop_round3_draft.md#one-continuous-recording), log one row per section and use its logical take name. Place marks keep their original numbers and times.

```csv
take,floor,area,start_marker,end_marker,original_file,pose_file,notes,verdict
R01_FF_Corridor,FF,Corridor,M1,M2,R01_FF_Corridor.mp4,,,keep
R02_Stairs_FF-SF,FF-SF,Stairs,M2,M3,R02_Stairs_FF-SF.mp4,,,keep
```

Only accepted videos go in the build. A short take ID like `R01` must identify exactly one file. Give a retake a new number. The build uses the first and last two seconds of each clip, projects camera heading onto the floor and subtracts the hold offset. Each stand needs mapped frames spanning at least 0.4 s at the expected level. A position more than 20 cm from the median triggers review, both within a stand and across repeated stands. These initial thresholds need rehearsal. The build writes usable positions to the scene's `markers.json`. Check `report.json` under `markers` for missing positions and differences from the tape. Differences above 3% raise a warning.

To compare the printed sheets after the rehearsal, use the matching aligned model and its images. Replace `$SCENE` and `$RUN` with the scene and run directories.

```sh
python pipeline/markers.py --scene "$SCENE" --poses "$RUN/sfm/scene" --measurements field/measurements.json --out sheets.json
```

The command projects the four corners of each M1 to M12 square onto the floor, checks its sides against the printed 16.9 cm, and requires two consistent views. Compare `sheets.json` and the build report against the same tape. The sheet comparison leaves the scene untouched. If a sheet position wins, copy its entry from the report's `markers` object into the scene's `markers.json` and rerun the fit. A rerun replaces automatic standstill entries and keeps manual and sheet entries.

If the logged stands fail, place temporary pins on visible crosses in the viewer. Copy each pin's `floor` and `position` into the dictionary below, then remove the temporary pins. With fewer than two reliable anchors, review every door on that floor and place any missing pins by hand. Two fitted markers can have zero residual even when their IDs are reversed. Verify a third landmark before accepting the floor.

## If wings have to be built separately

Prefer a filmed connection. When that fails, give each wing a separate scene ID. Use one scaled plan of their common floor. Log at least three known markers per wing on the same drawing. Use the correct floor code in this example.

```bash
python pipeline/site_map.py --plan field/plan/plan.json --floor GF --out site-map.json output/site/scenes/west output/site/scenes/east
```

The command writes a PNG of the mapped floor areas and a JSON report. Two markers at least 3 m apart set the pose. A third at least 0.5 m off their line checks it. Review any missing check, scale disagreement over 3% or position error over 0.5 m. These are team checks. The drawing never fills in a missing corridor. Use a [verified exit link](../viewer/README.md#optional-venue-features) only after walking the connection.

## Read the labels offline

Before the venue day, install the CPU reader on the laptop. The container recipe already installs it with both ONNX models.

```sh
python -m pip install rapidocr==3.10.1 "onnxruntime>=1.20,<2" opencv-python-headless Pillow
```

From the repo root, run the reader on the exact image you will open in the editor. You can also supply a text file with one name per line for that floor.

```sh
python pipeline/plan_read.py plan_FF.jpg --floor FF --names field/measurements.json --output plan_FF_draft.json
```

Open `/plan.html` in the local viewer. For a development checkout, start it with `npm run dev` in `viewer/`. Add the floor, load `plan_FF.jpg`, click **Read places from the plan**, then choose `plan_FF_draft.json`. The editor adds draft pins to that floor and shows the missing names and unmatched text. Existing pins and traces stay in place. If the reader fails, paste the official names into the editor and click the doors as usual.

The reader tries four rotations and keeps the one with the best name evidence. It increases contrast, groups nearby words, checks names without case or spacing, and allows common OCR confusions. A bare room number can match a unique name in the list. If the two best names are too close, the label is left for review. With `--names` omitted, the text itself becomes the draft names, so plan notes can appear among the suggestions. The reader leaves the scale blank. Set it from a given distance in the editor.

## plan.json

Plan coordinates are in plan units (image pixels), x to the right and y down, as in the image.

```json
{
  "version": 1,
  "floors": [
    {
      "floor": "FF",
      "image": "plan_FF.jpg",
      "metres_per_unit": 0.0331,
      "walkable": [
        {"kind": "corridor", "points": [[400, 60], [400, 1180]], "width_m": 2.0},
        {"kind": "area", "points": [[120, 550], [340, 550], [340, 820], [120, 820]]}
      ],
      "stairs": [{"id": "A", "at": [670, 680], "to": ["SF"]}],
      "lifts": [{"id": "L1", "at": [0, 0]}],
      "markers": [{"id": "M3", "at": [400, 300]}],
      "places": [
        {"name": "VK 165", "category": "room", "aliases": ["165"], "at": [330, 100], "door": [395, 100]}
      ]
    }
  ]
}
```

- `floor` is the survey's floor code (`floor_names` in `measurements.json` gives the shown name).
- `image` is optional, relative to `plan.json`, and only used for the overlay.
- `door` is where the place opens onto a walkable area; without it `at` is used.
- `category` is one of the viewer's: room, zone, item, facility.
- An OCR draft includes `image_size`, `missing_names`, `unmatched_labels` and the read text for each pin. The editor uses those fields for import and review. The finished `plan.json` only contains the plan fields above.
- If two pins share an entrance and need finer placement, measure a marker at that entrance. Set `role: "door"` on its plan marker and set each pin's `door_marker` to the marker ID. The pipeline shifts those pins together by the marker's offset after the floor fit. The marker does not enter the floor fit.

## The model side

- `manifest.json`: floors with their heights `y`; `nav` gives the grid (`nav.bin`: Int16 millimetre heights per cell and layer, -32768 blocked; origin, 0.05 m cells, width, depth, layers).
- Top view: x to the right, z down, y up (as the minimap draws it), so a plan that is not mirrored maps by rotation, uniform scale and shift.
- A manual `markers.json` entry looks like `{"M3": {"floor": 0, "position": [1.8, 0, 4.6]}}` in model metres.

## The fit, per floor

- With at least two matched floor markers, the fit uses their positions alone. With fewer, uniquely named sign marks can supply anchors. The fit uses least squares (Umeyama) and reports the residual for each marker. A residual over 0.9 m flags the whole floor. Repeated names and sign marks more than 0.9 m from a matching plan pin go to the editor for review.
- **Area fit** (no markers): the plan's walkable shapes against the model's walkable cells on that floor. Rotation, scale (from `metres_per_unit`, searched over ×0.75–1.33) and shift by cross-correlation; scored by overlap (IoU). Stairs break symmetry: a plan's stairs must land near the model's stairs. Best and runner-up are reported; if they score nearly the same but put places metres apart, the floor is flagged ambiguous.
- **Both:** markers set the transform; the area overlap is reported as a check.
- **Placing:** each place's `door` (or `at`) is first moved onto the corridor it opens onto (rough plans draw corridors wider than they are), then goes through the transform and snaps to the nearest walkable cell on that floor within `--snap-max` (default 2.5 m); the place sits on the floor there, as hand-tagged places do. Farther than that it is placed unsnapped and flagged.

## Outputs

- `pois.json` in the viewer's format. Places from the plan get ids from their names; hand-tagged places with other ids are kept; a plan place replaces one with the same id. Aliases: the plan's, plus the bare number for numbered rooms.
- `plan_fit.json`: per floor the method, the transform (plan units to model x, z), overlap and runner-up, marker residuals, and per place the snap distance and whether it was flagged; the plan image path for the overlay.

## Proof on the hostel

The hostel has a rough plan already: Siddhant's hand sketches (`team/floorplan_1xx.png`, `team/floorplan_2xx.png`; names and sides in `team/floorplan.json`), drawn not to scale, much like a rough plan. The hostel scene `hostel29-diag` has 40 places tagged by hand, the ground truth. Measures: the share of places at the right door (nearest hand-tagged place has the same id), median and 90th percentile error in metres; with the area fit alone, with two markers, and with the scale given 20% off.

Run `python pipeline/eval_places.py` with the ignored `hostel29-diag` scene in `viewer/public/scenes/`. `test/plan/hostel_plan.json` was made in the plan editor from the two sketches, as a person would on site: doors clicked where the sketch draws them, the corridor traced with its taped 1.98 m width, the common rooms as areas, scale from an estimated 3.5 m room bay. The sketch draws the corridor about 7 m wide; the fit moves each door onto the corridor it opens onto (`onto_walkable`), keeping its place along the corridor and its side.

Measured 10 Dec (markers simulated from the hand tags; real ones need the marker-position work):

| Fit | Right door | Median error, m | P90 error, m |
|---|---:|---:|---:|
| Plan shape alone (no markers) | 13/40 | 2.33 | 3.91 |
| Two markers per floor, at the corridor ends | 36/40 | 0.31 | 0.64 |
| The same, scoring only places without a marker | 32/36 | 0.34 | 0.68 |
| End markers plus one at each washroom door | 40/40 | 0.22 | 0.52 |

With markers the scale comes from the markers, so a wrong plan scale only changes how wide the corridor is taken to be. With markers, all four misses are a washroom and its water cooler swapped at the same doorway, 0.25–0.35 m apart; the right entrance either way. The plan shape alone fails on this sketch: its common rooms are drawn detached from the corridor and the corridor is symmetric, so both floors are flagged "two plausible alignments" rather than trusted. On a to-scale plan the shape fit should do better; untested.

### What the reader got right

Run `python pipeline/eval_plan_read.py <scratch-dir>` with Tesseract and English tessdata installed to repeat the comparison. It generates the printed fixtures. The first is rotated by 90°. The second has perspective skew, lighting variation, blur and JPEG compression. Timings for one pass through each image were measured on the i7-13620H laptop in Ubuntu 24.04 under WSL. RapidOCR used two ONNX threads. Tesseract 5.3.4 used English sparse-text mode and horizontal and vertical wall removal. Both tried four rotations.

“Read” counts recognizable text at the annotated label position after case, spacing and common OCR-confusion normalization. “Matched” counts the correct official name at that position, including names recovered by fuzzy matching. The roster includes four water coolers that are drawn as green lines on the numbered sketches. The unnumbered sketch was tested against the 2xx roster and has repeated generic labels. The generated plans include one roster name absent from the image.

| Plan | RapidOCR read | RapidOCR matched | RapidOCR time | Tesseract read | Tesseract matched | Tesseract time |
|---|---:|---:|---:|---:|---:|---:|
| 1xx numbered sketch | 17/18 | 17/20 | 12.78 s | 3/18 | 5/20 | 2.05 s |
| 2xx numbered sketch | 16/18 | 16/20 | 13.64 s | 3/18 | 3/20 | 2.46 s |
| Unnumbered sketch | 0/18 | 0/20 | 9.57 s | 0/18 | 0/20 | 1.56 s |
| Printed, rotated | 8/8 | 8/9 | 4.51 s | 7/8 | 7/9 | 0.98 s |
| Printed, simulated photo | 7/8 | 8/9 | 5.60 s | 2/8 | 2/9 | 2.05 s |

Both engines made zero false matches under the location check. RapidOCR matched 49 of 78 roster entries across the five images. Tesseract matched 17. RapidOCR still read some words on the unnumbered sketch, but did not fully transcribe any of the 18 labels there. These measurements cover five fixtures. Text from the organizers' plan has yet to be tested.

Run `python pipeline/eval_places.py --read-places` for the hostel comparison. The variant keeps the traced shapes, scale and two simulated end markers per floor. OCR supplies all the place coordinates, using the centres of the read labels. `--read-plan-output <path>` saves the variant. Error percentiles cover fitted places. Missing places count against the full roster.

| Two end markers per floor | Right door / fitted | Right door / roster | Median error, m | P90 error, m |
|---|---:|---:|---:|---:|
| Hand-clicked doors | 36/40 | 36/40 | 0.306 | 0.642 |
| Hand-clicked doors, anchors excluded | 32/36 | 32/36 | 0.341 | 0.677 |
| Unedited OCR label centres | 28/33 | 28/40 | 0.292 | 0.929 |
| Unedited OCR label centres, anchors excluded | 24/29 | 24/36 | 0.361 | 1.002 |

Seven hostel places need hand clicks after OCR, including both stair labels and all four water coolers. Five fitted pins failed the right-door check before review.

**So on 16 Dec:** tape at least two of our markers per floor at spots that are easy to find on the plan (corridor ends, junctions, the foot of each staircase), log them, and click the same spots in the plan editor. The scale comes from a dimension the organizers give, never a guess.
