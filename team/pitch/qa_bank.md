# Namma Space | Technical questions, 17 December

Five minutes of questions follow the ten-minute pitch ([script](pitch_outline.md)). The jury asked about capture and tough areas, reconstruction and design choices, how places are found and placed, walkability and routing, and scale and deployment cost. On-site WebXR is a bonus of up to 10%.

**How to answer.** Short answer first, in your own words, about 20 seconds. Then point at the evidence: a backup slide (11–14), the viewer on laptop A, or a file on laptop B. Stop unless the jury asks for more. The topic lead answers; the other person finds the evidence.

**Rules for numbers.** Quote only numbers in this file, and name the run, the machine and the denominator. The **first H100 hall run** and the **5090 corridor run** are reference runs: their numbers are on the slides and stay true whatever model the viewer shows. Numbers for the shown hall model come only from [Internal · final hall model](#internal--final-hall-model). Call every simulation a simulation. Hostel figures are earlier tests.

Evidence paths below are relative to the Review16 working folder.

## Evidence at a glance

### Reference runs (backup slide 12)

| | First hall run | Rebuilt corridor |
|---|---|---|
| Machine | H100 | RTX 5090 laptop GPU |
| Frames placed | 2,215 of 2,215 | 2,924 of 2,924, four overlapping cuts |
| Sparse points · mean reprojection | 626,025 · 0.553 px | 455,132 · 0.481 px |
| Path check | no jumps | no jumps |
| Held-out views · PSNR · SSIM | 139 · 25.42 dB · 0.885 | 183 · 25.48 dB · 0.925 |
| Mapping · training | 150.7 · 22.1 min | 95.2 · 50.6 min |
| Total | 2 h 56 min 53 s | about 148 min |
| Source | `models/hallA/reports/report.json` | corridor run report, [experiments](../experiments.md) |

**Rejected corridor run 01** (5090): placed 2,807 of 2,831 frames (99.2%), 0.482 px, and failed the path check with six jumps. The largest: two frames at **29.175 s and 29.650 s** of the passage clip, placed **21.48 m apart**. It produced a duplicate 3011 that the router could reach. Times are from the placed frames; the path report rounds them to 29.4 and 29.6 s.

### Hall level and scale (backup slide 11)

One correction, ×0.9669 = 7.00 m plan ÷ 7.24 m observed between the first and eighth riser, on both aisles. Applied once. Source: `locations/hallLevel-review/metrics.json`.

| Tape check | Tape | 3D, corrected | Difference |
|---|---:|---:|---:|
| Stage rise (median floor-to-deck heights) | 43 cm | 43.3 cm | +0.3 cm (+0.8%) |
| 3011 frame width, including trim | 120 cm | 119.4 cm | −0.6 cm (−0.5%) |
| 3011 frame height | 227 cm | 227.4 cm | +0.4 cm (+0.2%) |
| Pillar grey face | 113 cm | 114.5 cm | +1.5 cm (+1.3%) |
| Pillar projection | 52 cm | 53.7 cm | +1.7 cm (+3.4%) |

- Before correction the same five read 2.9 to 6.9% large.
- Door width: median of six frame measurements, spread 118.9–121.4 cm; height from two frames, the only two with the header fully in view.
- Plan cross-checks, not tape: total aisle rise 99.5 / 98.2 cm against 100 cm drawn (entrance / far aisle). Mean step 12.4 / 12.3 cm against 12 cm by hand and 12.5 cm drawn.
- The 7 m span is the calibration, so it isn't evidence. Single hand-tape readings, correlated nearby frames and a coarse plan mean the spread is not an error bound.

### Navigation (backup slide 13)

| Check | Result | Source |
|---|---|---|
| Hall routes | 90 / 90 ordered pairs among 10 places, 540 simulated guided walks, 0 failures | `places/routes-newsac-hall`, run on `combined13` |
| Corridor routes | 306 / 306 ordered pairs among 18 places, 1,836 simulated guided walks, 0 failures | `places/routes-newsac-outer`, run on `combined13` |
| Hall detour | Back row · entrance aisle → Back row · far aisle **25.84 m**, 18.41 m more than straight across (≈ 7.4 m). Straight line blocked by the walkable map | hall routes log, `bundles/combined08/detour-desktop/visit.json` |
| Lift 1 → 3011 | 22.54 m, no detour | `actual-routes.json` |
| Two-scene walk | Lift 1 → Back row · far aisle in one search via **Enter auditorium**, then back out to Lift 1, at desktop and phone-size layouts, no errors | `bundles/combined18/walk-desktop`, `walk-phone` |
| Door prompt | Dismissed with Esc, then F crossed; destination kept | browser test |
| Manual override | W mid-walk, G resumed, arrived | `combined08/detour-desktop/visit.json` |
| Blocked probes | Hall 11 of 11 stopped: both seat blocks, front seats, stage, stage stairs, monitor, both pillars, both back doors, 3011. Corridor 12 of 12 stopped, including both locked double doors and the wooden box | `motion_proof.json`, `actual-routes.json` |
| Software tests | 88 unit, 147 browser end-to-end, 33 simulated AR checks passed | viewer test run |
| Physical | **None.** No one has walked these routes with the app in the building | |

### AR

**Not measured on site.** In simulation: align at Lift 1 and Tech Room 5456, 9.92 m apart; tracking loss and resume; a **23 cm offset injected in simulation** shows at Door 1396 before correction; arrival at 3011. Rerun and passed on the final bundle. Source: `bundles/combined18/test-ar/data.json`.

## 1. Capture and tough areas · Abhinav leads

**How did you capture it?**
> One stock phone camera, 0.6× lens only, 1080p30 landscape, HDR off, held level at 1.40 m. Under 40 minutes for both areas. We taped the camera height, door, stage and pillar and photographed the posted plan and signs first.

**What was hard?**
> Three things. The hall is raked, so there's no single floor to level and scale from. The corridor has plain turns where walls look alike, and our first corridor map jumped 21.5 m between frames half a second apart. And the doors at the top of the lobby stairs were locked, so the only way in was side door 3011.

**What did you film besides the walk?**
> Separate takes of the ceiling, the stage and across the seat rows, the approach to 3011, and a brief crossing through it. We couldn't hold the door open for a continuous walk-through.

**Did you use anything besides your own phone video?**
> Yes. The current hall build also uses 301 calibrated pictures from a second camera, from footage the organisers shared, and we used supplementary venue imagery where it improved coverage. The corridor and the reference hall run use our phone video only.

**Why 0.6× and no LiDAR or app?**
> The wide lens keeps landmarks in frame through turns, and one lens means one calibration. Stock video works on any phone. The cost: no phone-motion log to cross-check the map, so we check the camera path ourselves.

**Could someone repeat it?**
> The SOP is a sequence of steps: start at a recognisable point, two overlapping passes, move round corners instead of pivoting, film the reverse view on plain walls, separate ceiling pass, check files before leaving.

## 2. Reconstruction and design choices · Siddhant leads

**What does the pipeline do?**
> Selects sharp frames, about six per second and ten through turns. COLMAP matches, triangulates and refines cameras and points. We level and scale, check the camera path in time order, train Gaussian splats with gsplat, export a compressed SPZ, and build a separate walking grid.

**99% placed. Isn't that enough?**
> No. Our first corridor map placed 99.2% and put two frames less than half a second apart 21.48 m apart. That created a second copy of 3011 the router could reach. So we check the path in filming order and landmarks against footage, and we discarded it. Four overlapping cuts then placed 2,924 of 2,924 with no jumps.

**How did you level the raked hall?**
> A single plane through the whole walk tilts 6.54° because the camera climbs. We fitted only 453 camera positions on the level front aisle, then scaled from the plan's 7 m riser span. Backup slide 11 shows the five tape checks.

**Is the model edited?**
> Yes, and we say how. We removed splats lying inside measured surface footprints, mostly haze above the carpet, treads and near lamps. We projected photographs onto measured floors, steps, doors, signs, the evacuation plan and parts of the ceiling. Above the lobby counter no frame looked up, so we removed the unseen splats above 3 m and closed that area with a flat cap coloured from them; it is a stand-in, not the real ceiling. The two side stairs off the lobby lead only to locked doors and were filmed in one quick pass, so the dotted line ends at their foot; we removed only splats in the air the phone itself passed through. These edits change appearance only. The walking grid is separate and was reviewed by hand. The training scores on slide 12 are for the raw splats, before edits.

**Why splats and not a mesh?**
> They reproduce glossy floors and fine detail from video and run in a browser. We haven't run a matched mesh comparison on this venue.

**How good is the image quality?**
> On the first hall run, 139 held-out views scored 25.42 dB PSNR and 0.885 SSIM; the corridor 25.48 dB and 0.925 on 183. The hall you see is a longer retrain: 323 held-out views at 25.09 dB and 0.883. Held-out frames sit near the filmed path, so we also render 57 fixed camera positions in the edited viewer and compare them with the real frames, and we walk the rows by eye. Different scenes and splits, so don't rank the numbers against each other.

**How fast is the viewer?**
> On this laptop's RTX 4050 at 1080p, about 140 frames per second in the hall and 144 in the corridor, offline. The hall is ready in about 11 seconds, the corridor in 3. The browser loads only the scene you're in, and the viewer reduces detail on weaker GPUs.

**Where does it look wrong?**
> Fine detail softens under the seats and around the lights, and splats smear when you step well off the filmed path. Show it live: move sideways at a door edge.

## 3. Places · Siddhant leads

**How were destinations found and placed?**
> An operator read the signs on site and placed each stop on the exported scene. Door numbers come from the building; "Back row · far aisle" and "Back row · entrance aisle" are our descriptive names. Each stop has aliases, such as "back row right".

**Is any of it automatic?**
> The pipeline has an optional sign reader and object detector that suggest candidates. Automatic sign reading was off for this build, so every venue pin was placed by hand. The organisers allow human labelling.

**How do you know a pin is right?**
> Three checks per stop: it stands on supported floor, Go there lands nearest to that stop, and the arrival view matches a photograph of the spot. The label can sit on the feature, such as a door sign, while the destination is where your feet go.

**How many?**
> 28. In the corridor and lobby, 18: Lift 1, Lift 2, the staircase by the lifts, three toilets, Tech Room, Conference Hall, Door 1396, the 3011 entrance, the reception desk, the evacuation plan, four fire points and extinguishers, the dust bins and the lobby windows. In the hall, 10: Exit to corridor, Stage steps, Front row, both aisles, both back-row landings, both emergency exits and the fire extinguisher.

**Why the fire points and the evacuation plan?**
> A visitor in an unfamiliar building needs the nearest exit and extinguisher more than a seat. Each one has a photo, aliases such as "fire hose" or "exit", and a route from every other place in its scene.

**Why no individual seats?**
> We placed the landings and zones we filmed and checked. We don't claim seat-level navigation.

## 4. Walkability and routing · Abhinav leads

**How does the scene become walkable?**
> A 5 cm grid. Each cell can hold several floor heights, which handles the raked hall. A move is allowed only with support and headroom for an 11 cm body radius and at most 30 cm up or down. An operator reviewed the exclusions.

**Why restrict the hall?**
> The reviewed hall grid covers 27.1 m² of aisles, front and landings, all within 0.62 m of a filmed camera position; 16 of 2,215 camera centres were excluded. We'd rather have a smaller area we filmed than route someone along a seat row. A folding seat can block a row.

**How is the route chosen?**
> A\* with eight neighbours; climb counts in the distance. Within 1 m of a wall the cost rises to `1 + 2((1 − d)/1)²`: three times at the wall, 1.5× at 0.5 m. So routes keep to the middle of the aisle rather than the shortest line. Code: `viewer/src/route.js`, `nav.js`.

**Is the detour real?**
> Between the two back-row landings: 7.4 m straight, through fixed seats; 25.84 m down one aisle, across the front and up the other. On the map you see both lines; in 3D you see the seats in the way.

**Is Guide me a recording?**
> No. It walks the planned route under the same collision rules. W takes over, G resumes. Arrival on a landing checks height too, so standing below it in plan view doesn't count.

**How do you cross between the two scenes?**
> A checked pin on each side of 3011. At the door you choose Enter auditorium and the hall opens facing in, with the destination kept. If the prompt was dismissed, F crosses. It works both ways. We don't draw a route through the doorway itself.

**What if a corridor is closed?**
> We closed a stretch of the corridor in a private test copy and the router went round it from Lift 1 to 3011, 36.30 m instead of 22.54 m. Closures aren't in the shown build; a caretaker would add them. The route can't know about a door blocked after filming.

**What do 42 routes and 252 walks actually prove?**
- Every ordered trip among the 7 hall stops reached its goal, with 6 simulated walks each. On the 14 aisle trips the walk stayed within 0.28 m of the route and no step exceeded 13 cm.
- Each aisle climbed and descended at 20, 30 and 60 updates per second; 95th-percentile deviation 0.13–0.16 m.
- 4,620 arrival checks with height: none wrong, none missed.

> Software on our map only. It proves the map and controller agree, not that the real floor matches.

## 5. Scale and cost · Siddhant leads, Abhinav for growth

**What did this cost?**
> The first hall run took 2 h 56 min on one H100. At E2E Networks' listed ₹379.05 per H100 hour, consulted 16 December, that's about ₹1,117 of GPU time. We used university compute, so we didn't pay it. It excludes the corridor, retries, labour, storage and hosting.

**What's the bottleneck?**
> Mapping: 150.7 of 177 minutes on the first hall run. Training was 22. Hard turns and overlaps drive mapping time more than floor area does.

**How does it grow to a campus?**
> One checked area at a time, linked at measured doors, lifts and stair landings. Search a directory, route between links, solve the local leg on the grid. Areas build on separate machines; our hall and corridor did. The viewer can fetch the next area near a door. Outdoor routing between buildings is a proposal, not built.

**What happens when the venue changes?**
> A renamed or moved destination is a pin edit. A changed area means refilming and rebuilding that area, then retesting every affected route. Version it and test before replacing the working build.

**Can someone rerun your build?**
> The archive reruns the automatic stages: frames, mapping, path check, training, export and the automatic grid. Our manual work is separate: the level stretch, the plan scale correction, splat removal, photo projections, the reviewed grid and the pins. Those are review files applied after the build, not produced by the generic ZIP.

**Can this be used commercially?**
> Not as is. COLMAP's GPU SIFT is licensed for education, research and non-profit use. A commercial build needs a licence or a different extractor, retimed and revalidated. Venue permissions and an access-rule update process too.

## 6. On-site AR · Abhinav leads

**Does AR work?**
> It's built, the phone layout passes browser tests, and the OnePlus has opened the AR camera. Tracking loss, resume and a known offset pass in simulation. We have no on-site accuracy measurement, so we don't claim one.

**How does alignment work?**
> Stand at Lift 1 and mark the centre of the right lift's sill; walk to Tech Room 5456 and mark where its door centre meets the floor. Those two marks, 9.9 m apart, set direction and position. We reject pairs under 3 m apart, more than 12% off the model spacing, or with a height mismatch over 40 cm. At Door 1396 you mark again and see the offset before anything is corrected; then follow the arrows to 3011. The route replans if you're more than 1.2 m off it. Code: `ar-math.js`, `ar.js`.

**What breaks it?**
> Two wrong marks with similar spacing still pass. Plain walls can pause tracking; the app keeps your alignment and asks you to aim at a door frame or sign. At 3011, exit AR, cross and align again inside. The hall landings sit about 1 m up, beyond the 40 cm height tolerance, so align on the level front.

If a physical walk was measured before the slot, give only: the two marks, the offset at 1396 before correction, any loss or restart, and whether it arrived at 3011.

## Hard questions

**"Your 1 cm accuracy is cherry-picked."**
> Three of five checks are within 1 cm; the pillar face is 1.5 cm out and the projection 1.7 cm (3.4%). These are local checks with a hand tape, not an accuracy bound for the whole room, and they say nothing about AR tracking.

**"Door width 119.4 vs 120: does that mean a wheelchair fits?"**
> No. It's the frame including trim, not clear width. We make no step-free or accessibility claim.

**"How much of this is human?"**
> Automatic: frame selection, mapping, path check, training, export, the automatic grid. Human: filming and taping, choosing the level stretch and the plan span, splat removal regions, photo projections, the grid review, naming and placing all 28 places, and checking 3011 from both sides.

**"Why two scenes instead of one?"**
> We couldn't hold 3011 open for a continuous view, and a solve that joins weakly at a doorway is exactly how we got the duplicate door. Two checked scenes and a checked link beat one ambiguous one.

**"What did you build yourselves?"**
> The capture procedure, frame selection and path checks, levelling stepped floors, recovering seat views, door checks and scene links, the walkable grid, routing, the browser controls and two-point AR alignment. COLMAP and PyCOLMAP solve cameras; PyTorch and gsplat train; SPZ, Three.js and Spark render; WebXR tracks. Compute support from Sharanga, BITS Pilani, Hyderabad Campus. Backup slide 14.

## Say instead

Older notes contained statements that are now wrong. Use the right column.

| Don't say | Say |
|---|---|
| The model is unedited, or byte-identical to the training output | We removed splats in measured surface footprints and projected photographs on measured surfaces |
| Textures and images are only our own photos | Our phone footage, plus organiser-shared second-camera footage and supplementary venue imagery |
| We didn't use V08 | V08 provided the stage, ceiling and seat-row views in the current hall build |
| We never filmed through the door | We recorded a brief crossing but couldn't hold the door open, so we kept two scenes linked at 3011 |
| The bad corridor map made two copies of 3011 about 11 m apart | Its largest jump put frames 0.5 s apart 21.48 m apart, and it produced a duplicate 3011 |
| The walkable area is automatic | A 5 cm grid reviewed by hand |
| The ZIP reproduces our scene | The ZIP reruns the automatic stages; manual review is separate |
| AR works on site, or any drift figure | Simulated only; 23 cm was injected in simulation |
| ₹1,117 is what we paid, or what a venue costs | Illustrative GPU time for one run at a listed rate |

Also never claim seat-level navigation, step-free access, revenue or guaranteed results. Never name other teams.

## Internal · final hall model

Not for the jury unless asked which model is shown. Chosen at 03:10 on 17 December.

| | **Shown · 5090 hall 03** | Previous · H100 hall 03 |
|---|---|---|
| Model | `hall03-5090`, viewer `hall-18preview`, bundle `combined13` | `hall03-hpc`, viewer `hall-17preview` |
| Camera input | 2,583 views: the reference run's 2,215 phone views + 368 V08 stage, overhead and seat-row views; 709,507 sparse points | 2,884 views, including 301 second-camera pictures |
| Training | RTX 5090 laptop, 72,000 steps, up to 2.8 M splats, 163 min | H100, 23,000 steps, about 33 min |
| Held-out (own split) | 323 views (every 8th) · **25.09 dB · 0.883** (colour-fitted 29.00 · 0.897, evaluation only) | 361 views · 24.37 dB · 0.870 |
| Same 57 positions in the edited viewer vs the real frames · PSNR · SSIM | aisles **23.98 · 0.850**, stage 20.69 · 0.697, rows **22.74 · 0.835** | aisles 23.57 · 0.838, stage 20.00 · 0.688, rows 21.45 · 0.811 |
| Splats exported · in viewer | 2,018,332 · **1,832,040** after the reviewed removals (186,292) | 1,817,338 · 1,661,842 |
| SPZ in bundle | 47.1 MB, SHA-256 `e8a553f6855665ba…` | |
| Grid | `e21083e8d5d3e73f`, unchanged | same |

- The two held-out scores use different splits, so they don't rank the models. The 57 fixed positions are the like-for-like comparison: the shown model wins in all three groups.
- The 5090 model trained in the same frame as the reviewed one (alignment check: scale 1.000, median offset 9 mm), so every reviewed removal carried over unchanged.
- **Bundle checks on `combined13`:** two-scene walk at desktop and phone layouts passed; AR simulation passed; routes 90/90 hall and 306/306 corridor. Still to do on laptops A and B: detour 25.84 m ☐ W then G ☐ Esc then F ☐.
- **Final bundle `combined18`** (in `Deliverables/Round 3 Final/New SAC`, 05:00): same hall as `combined13`; corridor Outer 02 with the reviewed cleanup, plus 656 splats removed on the two side-stair landings along the phone's own path and 481 floaters inside the capped lobby coffer (600,368 → 599,231), and the walkway trimmed by 187 path points so it stops at the foot of those stairs. The viewer hides walkway dashes that a wall stands between. Places, grid and routes unchanged. Two-scene walk passed at desktop and phone layouts; AR simulation passed; viewer unit tests 88/88, browser e2e 147/147.
- **Ceiling "spear" in the hall** is the real stage lighting bar seen end-on. Removing it cost the side views their spotlights, so it stays.
- **Load and frame rate,** Abhinav's laptop (RTX 4050 laptop GPU, Chrome, 1920×1080, offline kit, `viewer/tools/perf.mjs`, 12 s walk): hall 140 fps average, p95 7.1 ms, ready in 11.5 s, 1.58 M splats drawn of 1.83 M; corridor 144 fps, ready in 2.8 s.
- **If asked "which model is this?":** "Trained on Siddhant's laptop GPU for 72,000 steps from 2,583 views, the phone walk plus the stage and overhead clips. It uses the same reviewed walking grid."
