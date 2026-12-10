# Places from the floor plan

The organizers give a rough floor plan with basic dimensions and the place names; "teams must construct the actual floor plan that their model accepts as input themselves". The jury asks how places are detected, labelled and placed. Our answer: the plan goes in, the places come out on the model by themselves, checked reachable, and a person only confirms.

## Flow on 16 Dec

1. **While the crew films:** one person builds `plan.json` from the organizers' plan in the plan editor (`viewer/plan.html`): a photo of each floor's plan, the scale from one given dimension (two clicks and the metres), the corridors and open areas traced, stairs, lifts, taped markers, and each place clicked with its name from the list. About 15–20 min per floor.
2. **After the build, or inside it:** `pipeline/places.py --scene <scene dir> --plan plan.json` fits each floor's plan to the model and writes `pois.json` and `plan_fit.json` in seconds. `run.py --plan` runs it after export. It never stops a build (`AGENTS.md` rule 1): a floor it cannot fit is reported and left for hand tagging.
3. **In the viewer:** the plan is drawn under the floor map from `plan_fit.json`; a person checks the places and drags any that are off with the existing place editor.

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
- If two pins share an entrance and need finer placement, measure a marker at that entrance. Set `role: "door"` on its plan marker and set each pin's `door_marker` to the marker ID. The pipeline shifts those pins together by the marker's offset after the floor fit. The marker does not enter the floor fit.

## The model side

- `manifest.json`: floors with their heights `y`; `nav` gives the grid (`nav.bin`: Int16 millimetre heights per cell and layer, -32768 blocked; origin, 0.05 m cells, width, depth, layers).
- Top view: x to the right, z down, y up (as the minimap draws it), so a plan that is not mirrored maps by rotation, uniform scale and shift.
- `markers.json` (optional, from the marker-position work in `MASTER.md` C): `{"M3": {"floor": 0, "position": [x, y, z]}}`.

## The fit, per floor

- **Markers** (two or more matched): least-squares similarity (Umeyama). Residual per marker in the report.
- **Area fit** (no markers): the plan's walkable shapes against the model's walkable cells on that floor. Rotation, scale (from `metres_per_unit`, searched over ×0.75–1.33) and shift by cross-correlation; scored by overlap (IoU). Stairs break symmetry: a plan's stairs must land near the model's stairs. Best and runner-up are reported; if they score nearly the same but put places metres apart, the floor is flagged ambiguous.
- **Both:** markers set the transform; the area overlap is reported as a check.
- **Placing:** each place's `door` (or `at`) goes through the transform and snaps to the nearest walkable cell on that floor within `--snap-max` (default 2.5 m); the place sits on the floor there, as hand-tagged places do. Farther than that it is placed unsnapped and flagged.

## Outputs

- `pois.json` in the viewer's format. Places from the plan get ids from their names; hand-tagged places with other ids are kept; a plan place replaces one with the same id. Aliases: the plan's, plus the bare number for numbered rooms.
- `plan_fit.json`: per floor the method, the transform (plan units to model x, z), overlap and runner-up, marker residuals, and per place the snap distance and whether it was flagged; the plan image path for the overlay.

## Proof on the hostel

The hostel has a rough plan already: Siddhant's hand sketches (`team/floorplan_1xx.png`, `team/floorplan_2xx.png`; names and sides in `team/floorplan.json`), drawn not to scale, much like a rough plan. The hostel scene `hostel29-diag` has 40 places tagged by hand, the ground truth. Measures: the share of places at the right door (nearest hand-tagged place has the same id), median and 90th percentile error in metres; with the area fit alone, with two markers, and with the scale given 20% off.

Run `python pipeline/eval_places.py` with the ignored `hostel29-diag` scene in `viewer/public/scenes/`. The script reads the scene and prints the results. `test/plan/hostel_plan.json` uses an estimated 3.5 m per typical room bay to set the scale along the corridor. It restores the taped 1.98 m corridor width across the sketch and includes the two common rooms visible in the nav grid.

| Prior / fit | Right door | Median error, m | P90 error, m |
|---|---:|---:|---:|
| Area alone | 35/40 (87.5%) | 0.916 | 1.453 |
| Two end markers per floor | 36/40 (90.0%) | 0.306 | 0.758 |
| Two end markers per floor (anchors excluded) | 32/36 (88.9%) | 0.341 | 0.788 |
| Area, scale +20% | 35/40 (87.5%) | 1.005 | 1.517 |
| Area, scale -20% | 21/40 (52.5%) | 1.511 | 3.152 |
| Area + shared-entrance markers | 38/40 (95.0%) | 0.819 | 1.453 |
| Area + shared-entrance markers (anchors excluded) | 34/36 (94.4%) | 0.916 | 1.453 |
| Two end markers + shared-entrance markers | 40/40 (100.0%) | 0.215 | 0.685 |
| Two end markers + shared-entrance markers (anchors excluded) | 32/32 (100.0%) | 0.260 | 0.717 |

Both floors were ambiguous with the nominal area fit. All four misses with two end markers were washroom pins landing closer to their water-cooler tags, about 0.25–0.35 m away at the same entrance. The refinement uses one extra marker at each washroom door to shift the two pins together. The evaluation simulates all markers with hand-tagged locations. The rows that exclude anchors still score the water-cooler pins and all other locations that supplied no marker.
