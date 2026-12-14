# Namma Space | Five-minute technical Q&A

Both presenters should be able to take any question. Practise a 20-second answer first. Keep the method and the evidence ready if the jury asks for more. In rehearsal, switch speakers halfway through an explanation and have the second person show the proof.

For a question about IIT Bombay, open the evidence for the [live demo](pitch_outline.md) and answer for that exact export. Identify the location, device or machine, count and denominator. If a measurement is missing, say so. The figures below belong to **earlier tests**. They cannot establish venue performance.

## 1. How did you capture the venue?

### Could another two-person team repeat this?

One person films. The other traces the plan, records landmarks, logs each take and checks copies while there is time to repeat them. We walk the floor first, mark doors and difficult turns, measure the camera height and stair rise, then work through connected rooms and corridors. Show a take from the log and the matching dimensions on the survey.

### What camera and sensors were necessary?

The hostel reconstruction used eight iPhone 13 videos at 4K and 29.97 fps across two floors, with a tape survey and no LiDAR or logged phone poses. For the venue, read the actual recording mode from the capture log. A gimbal helps steady the image. Stock video works without a pose log, but then we lose the phone motion comparison for that take.

### Why film the same corridor several times?

Moving sideways lets us see how nearby and distant features shift relative to each other. That helps estimate depth. Opposite directions reveal occluded surfaces. Angled passes cover walls and door frames. A downward pass sees a glossy floor less obliquely, reducing the risk of reconstructing reflections below it. Too many passes increase processing time.

### What happens at a blank turn, doorway or dark stairwell?

Slow down, turn wide and keep a door edge, sign or floor pattern visible. Carry the view through the doorway and look back into the corridor to connect the room. Check the light before filming stairs. If a take loses detail, inspect the suspect seconds and repeat the join with overlap while access lasts.

### Why capture the stairs twice?

The matcher treats the first half of a directional stair sequence as the starting floor and the second as the ending floor. We film up and down separately with corridor overlap at each end. A round trip in one clip would confuse that assignment. A second staircase needs its own identifier so the two links stay distinct.

### What if people block the view?

Film off-peak if allowed and return for an overlapping pass. Every build runs Mask R-CNN to mark people so matching and training can ignore those regions. It cannot recover a surface hidden in every view. In the earlier CPU test, 9 of 296 frames had a false detection. That test tells us nothing about how often we miss people in a crowd.

### How do you decide when to leave?

Compare the sketch and official list with playback. Run the take checker on each copy and inspect tracking if present. The quick mapping check identifies clips and times to revisit. A good quick map still leaves full-resolution matching, scale, training and route checks to do. Give a real decision from the capture log and mention any inaccessible area.

Sources include the [capture procedure](../sop_round3_draft.md), [venue runbook](../runbook_16dec.md), [stair matching rules](../../pipeline/folders.py), [take checks](../../pipeline/takecheck.py) and [experiment log](../experiments.md), opening notes and experiment 09.

## 2. How do you reconstruct and check the scene?

### What does the pipeline do automatically?

It chooses sharp frames, estimates cameras and sparse 3D points, levels and scales the map, trains a splat model per floor, builds the walking grid and exports the scene. People film and measure the space, prepare the plan and review destinations. Show the inputs and the resulting view of the same doorway.

### How do pictures give you 3D positions?

By default the sampler keeps the sharpest frame in each of six windows per second. COLMAP matches SIFT features between overlapping views. With enough camera motion, the rays through a matched feature constrain its 3D position. Incremental mapping adds views. Bundle adjustment refines camera parameters and points together to reduce the distance between observed and projected image features.

### Why separate the floors?

Identical doors can match across storeys. We restrict which frames may match, map each floor with its adjoining stair clips and merge using shared stair frames. A final joint refinement ties the cameras together. A weak join can still leave separate pieces. If part of the venue is disconnected, identify exactly which areas the live scene covers.

### Why distrust a map that places nearly every frame?

One hostel run placed 5,858 of 5,920 frames with 0.90 pixel median reprojection error. The camera path still jumped 43.7 m at a turn. The wrong corridor looked plausible in the pictures. Plotting the cameras in filming order exposed motion that the person filming could never have made.

### How do you detect and recover from a fold?

The path check flags jumps over 1 m between close frames and speeds over 1 m/s across long gaps. It can discard up to three isolated bad frames when their neighbours agree. A whole stretch folded back onto itself needs fresh matching. In one old six-run series, three maps were clean, two folded and one bent. Reusing matches from failed maps gave one clean remap in four. These are trials on one capture.

### Does the phone supply your camera poses?

COLMAP solves the poses. When usable phone logs exist, we can propose matches at revisited locations and compare displacement over 2, 5 and 15 seconds. The tolerance is 30 cm plus 6% of distance walked. Fitted scale disagreement over 5% also triggers a warning or rejection. Check the per-take report for skipped logs.

On 19 hostel maps this comparison accepted eight labelled sound and flagged eleven labelled faulty. We simulated the phone log from the same reference map used for comparison. It demonstrates the check on those cases. Real tracking drift and timing need independent phone evidence.

### Where do metres come from?

Images alone leave scale unknown. For connected floors, we assume a consistent camera hold and fit one uniform scale to the gaps between median camera heights using taped floor rises. At the hostel, 20 rises times 15 cm gave 3.00 m. A single floor uses measured camera height above the floor. A uniform scale preserves stair proportions.

### How accurate is it away from the scale reference?

Show a length that did not set scale. Signed error is 100 times the difference between model and tape, divided by tape length. On the hostel grid2 build the two approximate corridor widths differed by −4.0% and −1.5%. The landing differed by +0.4% but shared the riser reference. The stair-width estimate was 31.7% narrow. A single good measurement cannot establish building-wide accuracy.

### What does Gaussian splatting learn?

We start small 3D Gaussians at sparse points. The trainer projects them into the known views and adjusts position, shape, opacity and view-dependent colour to reduce image differences. Its MCMC strategy adds noise and reallocates Gaussians under a budget. The bilateral grid learns a per-image colour correction during training. The viewer draws the resulting scene without those per-image corrections.

### Why splats instead of a mesh or NeRF?

We can compress these explicit Gaussians into SPZ files and draw them in the browser using Spark with Three.js. A mesh would give explicit surfaces if we could reconstruct them reliably. A conventional NeRF samples a learned field along viewing rays. We have no matched comparison on this venue. We use separate geometry for walking.

### Why train one model per floor?

Each floor has its own detail budget and includes the stairs that meet it. In an older photo experiment, on 25 shared first-floor test views the separate model scored 25.23 dB versus 22.59 dB for joint training. The second floor had no shared test views in that comparison. We combine the floors for navigation.

### What does the image score tell you?

PSNR measures pixel agreement against held-out images. On hostel grid2, raw scores were 24.49 and 24.27 dB across the two floors. After colour matching they were 27.06 and 26.77 dB on 141 and 143 test views respectively. Every eighth frame was held out with nearby frames still in training and poses already solved. The raw score is the more direct colour comparison.

### Why does the view smear away from the filmed path?

Different arrangements of splats can reproduce the same training views. Moving sideways exposes poorly constrained surfaces and stray opacity, sometimes called floaters. On the live scene, compare a capture viewpoint and an offset view of the same door. A held-out frame close to the path cannot establish quality around an unseen corner.

### Can an exported scene have failed checks?

Yes. A normal full `namma.sh` run can continue with the last map after rejected attempts. Scale and path failures trigger fresh matching, with up to three attempts by default. Low placement or split pieces are separate warnings. A failed floor training run gets one lighter retry. A missing input, machine failure or unusable reconstruction can still prevent export.

Read `map_attempts` and `problems` in `report.json`, then inspect the path, survey and walk checks. Full-build checks cover 95% frame placement overall, 90% per group, 95% filmed-path reach, stair connectivity and 10% tolerance on applicable landing checks. The field check and strict test mode can stop on failure. Review the selected output before demonstrating it.

For the algorithm, see [frame sampling](../../pipeline/frames.py), [mapping](../../pipeline/sfm.py), [scale](../../pipeline/scale.py), [fold checks](../../pipeline/foldcheck.py), [motion checks](../../pipeline/arcore.py), [training](../../pipeline/train.py), the [launcher](../../namma.sh) and the [pipeline](../../pipeline/run.py). [Experiments](../experiments.md) 03 to 05 cover simulated tracking and folds, 19 and 22 to 23 cover dimensions and image quality, and 62 covers joint training.

## 3. How do you detect, label and place points of interest?

### Where do the names and coordinates come from?

The organisers provide names on site and allow human labelling. A name tells us what to look for. Its position comes from a place marked while filming, a door traced on our plan, a detection in mapped views or a manual placement in the scene. Show one actual record, who confirmed its name and how you verified the correct floor and door.

### How do you make a rough plan usable?

We trace walkable areas and doors, set scale from a known length and pair landmarks on the plan with the model. At least two distinct pairs can fit rotation, translation and uniform scale for each floor. A unique named capture mark can supply a pair. Without enough pairs, the code compares area shapes. Similar corridors may give two plausible fits, which need review.

### What happens when you press Mark place?

With the recorder's timestamp log, the pipeline looks up the camera's mapped position near the tap, estimates the floor under the operator and finds a nearby walkable point. The operator should stand where a visitor should arrive. Sign recognition can supply the name. A unique nearby reliable plan entry can help if the sign is unreadable. Inspect unnamed suggestions by thumbnail and check the report for missed marks.

### Can you detect a place nobody marked?

With the optional models installed and frame detection enabled, optical character recognition reads signs and OWLv2 looks for objects. Camera poses turn image locations into viewing rays. Agreeing views can locate a candidate in 3D. The standard video detector needs at least two views from different positions. A timestamped tap is a separate, human-assisted method. Review each suggestion against the room and official list. Quote results only if this stage ran.

### How good is automatic placement?

In the hostel sketch test, matching the closest hand-tagged destination gave 13 of 40 correct from shape alone. With two simulated end markers per floor and hand-clicked doors, it gave 36 of 40, with median error 0.31 m. Excluding the four anchors left 32 of 36. The misses swapped washrooms and water coolers at shared doors.

With those same simulated markers and unedited text-label centres, the reader fitted 33 places, 28 correct out of the full 40. These figures measure the plan experiment against existing tags. They cannot establish physical marker detection or frame detector accuracy.

### How do you prove the destination list is complete?

Check every official name against a confirmed floor, door and final pin. Resolve duplicates, misplaced pins and missing places in the editor, export `pois.json` and reopen it in a clean profile. Report the original list size, automatically correct placements before edits, corrections and final verified count separately. Extra alignment pins can change the route denominator. A reachable pin can still be at the wrong door.

See [organiser answers 5, 9 and 12](../reference/rules_and_organizer_answers.md), the [plan tests](../plan_places.md), [plan fit](../../pipeline/places.py), [capture marks](../../pipeline/marks.py), [frame suggestions](../../pipeline/detect_places.py) and [place editor](../../viewer/README.md).

## 4. How do you make walking and routing work?

### How does a rendered scene become walkable?

Start with likely foot positions under the camera path. Grow to nearby cells with floor support and little opacity between ankle and head height. Fill small enclosed gaps under checks for obstructions. Each cell can store multiple heights in millimetres, so a stair and the floor below can occupy the same spot in plan. The walker chooses a reachable surface near its current height.

### Why use a grid? How fine is it?

A 5 cm cell gives about 40 cells across a 2 m corridor before clearance. Halving cell width roughly quadruples horizontal cells for a fixed footprint. The default virtual walker has an 11 cm radius and can step up or down 30 cm. These are collision settings. We would need measured clearances, slopes and verified step-free links to assess accessibility.

### How does A* choose between two routes?

The search keeps a priority queue ordered by cost so far plus a lower bound on remaining cost. It looks at eight neighbours, checks clearance and includes height change in distance. The estimate combines the shortest unobstructed diagonal and straight grid moves with remaining elevation. Ignoring walls and their extra cost makes it optimistic.

Within roughly 1 m of a wall the cost increases quadratically. At half the range the cell weight is 1.5. Each move uses the average of its endpoint weights. The route can therefore take a longer line to avoid brushing a corner. We simplify clear, near-level stretches within a cost tolerance and keep stair changes. We do not promise the shortest physical distance.

### How do you prove that a detour is necessary?

Trace the straight line on the map, show where a wall or obstacle blocks it in 3D and follow the alternative. Use a checked example from the route report if available. Inspect the actual obstruction because a false blocked cell can also produce a detour. The rendered model and the walking grid come from the same capture.

### What if a staircase fails or a place is cut off?

Stair heights connect floors in the same grid. Inspect each stair take separately because another working staircase can hide a bad one in the route count. For a disconnected target, the viewer can stop at the closest reachable spot or report no path. A partial route counts as a failure to reach the door.

### What does the all-pairs number prove?

For N positioned pins the checker tries N × (N − 1) directed trips. It checks the floor and standing position of each pin, requires the exact goal and samples segments for clearance and correct end height. The older hostel test reached all 1,560 ordered pairs among 40 pins, including 800 across floors. That is a software check. A physical walk checks the real doorway, obstacle and stair.

For this venue read `reached`, `pairs`, `crossFloorPairs` and `failures` from the final run. Cross-floor pairs count attempts. Subtract cross-floor failures before reporting successful crossings. With fewer than two pins there is no pair test.

### Is Guide me a prerecorded walk?

The filmed path is separate. Search by name, alias, floor or category, then choose Directions to route from your current position. Guide me turns and walks along that route under the usual collision rules. Move or turn to take over. Go there jumps to a place and provides no evidence of a traversable route.

### How does the phone know where it is?

WebXR tracks motion relative to the session. Stand at one known place and tap **I'm here**. Aim at a second known floor point and tap **Mark**. Both coordinate systems already have metres and an up direction. We solve the horizontal turn and translation, transform phone positions into the map and transform the route back to draw floor chevrons.

### What if the alignment is wrong?

The model points must be at least 3 m apart. A span mismatch over 12% fails the fit. Two wrong places with similar spacing can still pass. A longer baseline reduces heading error from a small pointing error. An upward-facing hit at least 40 cm below the phone can still be a table. Confirm the actual floor point.

### What happens when you drift, turn around or climb stairs?

The overlay points back towards the route. More than 1.2 m off route triggers replanning with at least 1.5 seconds between attempts. The viewer estimates foot height from the phone and looks for a nearby walking surface. Tracking loss interrupts guidance. One-point realignment corrects translation. Restart with two points if heading is wrong. The route uses the saved map and cannot see a newly blocked door.

### Have you walked this on a real phone?

The recorded baseline is a scripted desktop flow with simulated tracking and an Android 13 emulator running WebXR. The 0 to 6 cm fit was at virtual alignment marks. It says nothing about physical walking drift. Only claim a phone walk with its device, location, start, end, independent checks and any tracking loss. Supported ARCore Android phones running Chrome are the target. If immersive AR is unavailable, keep the desktop or touch route.

See the [grid builder](../../pipeline/nav.py), [walker](../../viewer/src/nav.js), [router](../../viewer/src/route.js), [route checker](../../viewer/tools/check_routes.mjs), [guide](../../viewer/src/guide.js), [alignment](../../viewer/src/ar-math.js) and [AR session](../../viewer/src/ar.js). The [experiment log](../experiments.md) records the hostel routes in experiment 15. The [test log](../STATUS.md) records the emulator session.

## 5. What would deployment at larger scale take?

### What scales today and what becomes expensive?

Mapping jobs for different floors can overlap on the CPU. The merged map still needs joint refinement. The training loop processes floors in sequence, then builds one walking grid. The viewer opens the starting floor first and loads others in the background. A jump waits for the destination floor. Memory use still grows with the full building. More destinations increase all-pairs test work quadratically. Doubling area alone tells us little about frames, room density or difficult joins.

### How fast is the viewer?

On an older hosted hostel build, Chrome at 1600 × 900 on an RTX 4050 laptop reached the display cap at 140 to 144 fps and took 11 to 16 seconds to show the first view on home Wi-Fi. A preloaded local demo measures neither cold download time nor phone performance. For a new claim give the device, browser, resolution, network and load state.

### Can the organisers reproduce the build without you?

The hand-over uses a Bash launcher, named videos, a survey, the built viewer and a compatible Linux NVIDIA environment. A prepared Apptainer or Docker image avoids downloading the build dependencies on site. Check the runtime, drivers, models and disk on the intended machine. The viewer can then run as a local static site.

An earlier extracted ZIP completed the 40-second sample on an H100 in 7 min 10 s with a prepared image. The 11 December H200 hostel run placed 5,857 of 5,920 frames and trained both floors, then stopped during merged evaluation at 111 minutes without exporting a scene. The scoring fix landed in `506d48e`. On resume, a landing measured 132.5 cm against 150 cm and the strict build withheld publication. The 12 December GPU rehearsal unpacked the one-room sample ZIP, scored the merged model and verified the export in 5 min 3 s on an H200 with a prebuilt image. Quote the complete venue time only after checking the published site.

### How much would a building cost?

Measure crew time from first access through verification, including permission delays, survey, capture, repeats, place review and physical walks. Two people working for an hour use two person-hours. Add billable machine hours including retries, storage, delivery and maintenance at documented rates. Keep wall time separate from GPU use. Report rates per floor or per 100 m² only with a measured denominator and comparable layouts.

### How would you connect a campus or a tower?

Each building can be a separate scene. Surveyed markers place wings on one plan. A verified exit opens the next scene at its real entrance. Lift routes guide each walking leg and wait for confirmation between floors. We tested those transitions in example scenes. Continuous outdoor routing would require a campus path network, permission rules and checks at every boundary.

### What changes when a room moves or a site is private?

A rename can use a new pin export. A changed corridor needs fresh overlapping footage, a rebuilt scene and another check of connected routes before release. We have no demonstrated guarantee that every other floor can remain untouched. Agree access and retention with the venue. Restrict raw footage, omit sensitive areas, review people and signs in the export and obtain permission before publishing. Training masks leave the original recordings intact.

### Why would a ride operator or venue want this?

A passenger can reach the campus gate and still miss the right entrance or room. A pilot could hand over from a ride's drop-off to directions inside the building. Compare correct entrance choices, time to destination and arrivals without help against existing signs. Measure failed alignments separately. This is a proposed pilot without a ride-app integration.

### What did your team build and what came from libraries?

Our work connects the capture procedure, floor-aware matching, scale and path checks, recovery, place fitting, walkable grid, browser controls, routing and AR alignment. COLMAP solves camera geometry, gsplat trains the scene and Three.js with Spark renders it. Credit the libraries and models in the actual package. Use the [licence record](../../docs/licences.md) for specific terms and unresolved weight permissions.

See the [hand-over script](../../setup/make_handover.sh), [runtime selection](../../namma.sh), [floor scheduling](../../pipeline/sfm.py), [training loop](../../pipeline/run.py) and [viewer loading](../../viewer/src/main.js). [Experiments](../experiments.md) 02 and 29 record the ZIP and browser trials.
