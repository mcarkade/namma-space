# Namma Space grand finale Q&A

mcarkade · Techfest, IIT Bombay · 17 December 2026 · Five-minute technical Q&A

Practise the weak spots first. Before the pitch, replace pending results only with figures from the rehearsal or the venue run. Keep the hostel, simulated tracking, emulator and physical-phone results clearly labelled.

Source: `team/reference/rules_and_organizer_answers.md`, Structure and Timeline; `team/round3_readiness.md`, Testing before we travel.

## Capture and SOP

### What exactly did you film for the hostel demo?
We used eight iPhone 13 clips totalling 16 minutes 27 seconds at 4K and about 30 frames per second. We filmed corridors, common rooms and the connecting stairs across two floors, with no LiDAR or recorded phone poses.

Source: `team/reference/finalists_survey_5dec.md`, mcarkade; `team/experiments.md`, capture summary.

### What do you do when you first enter an unfamiliar venue?
We walk it first and mark corridors, junctions, room doors, stairs and the supplied destinations on the rough plan. We tape dimensions and mark identifiable floor points so the person filming, the person checking scale and the person aligning AR all use the same spots.

Source: `team/sop_round3_draft.md`, Before filming; `team/round3_readiness.md`, Round 3 schedule and compute.

### Why change the camera setup for the finale?
The draft SOP uses the OnePlus 15R on a gimbal, main lens, 1080p at 30 fps, with exposure and focus locked per floor. We need to check whether the recorder app delivers that resolution and comparable footage on the phone during the hostel recapture on 12–13 December. If it does worse, we can use the normal camera and skip pose logging for that take.

Source: `team/sop_round3_draft.md`, Kit, Phone settings and Phone motion data; `team/round3_readiness.md`, Decisions (6 Dec, afternoon).

### Why film both ways and at different heights?
An out-and-back pass gives features from both directions. Side passes give the camera a different position, which helps recover depth, and low and high passes put the floor and ceiling in view. Inside a room we walk the perimeter and look back through the doorway so matching can tie the room to the corridor.

Source: `team/sop_round3_draft.md`, Filming; `team/reference/02_reconstruction_pipeline.md`, capture and reconstruction workflow.

### What is the most important change at turns?
Turn wide and keep a door, sign or floor edge visible throughout the turn. The failed hostel maps repeatedly broke where a blank wall filled the view. A gimbal reduces blur, while the framing rule keeps features visible for matching.

Source: `team/experiments.md`, 00; `team/sop_round3_draft.md`, Filming.

### How do stairs go into the capture?
We give each stair link two clips, one going up and one going down, because the pipeline gives the first half of a stairs clip to the floor it starts on and the second half to the floor it ends on. We also film a few metres of corridor at both ends so the stair clip shares recognisable views with both floors.

Source: `team/sop_round3_draft.md`, Filming and Hand-over layout; `pipeline/folders.py`, stair and floor grouping.

### How do you know when you can leave the site?
We play back each take, check both directions on the coverage sketch and inspect phone paths for gaps or jumps if we have them. The quick map can point us to a take worth refilming while we still have access. One hostel quick check placed only 77% of frames, whereas the full map placed 95.3% and still had a fold, so the full model gets its own checks.

Source: `team/sop_round3_draft.md`, Before leaving the venue; `team/experiments.md`, 45.

## Camera poses and mapping

### How do raw frames turn into camera poses?
We take the sharpest image in each sampling window, normally six per second for mapping. COLMAP finds SIFT features, matches nearby frames in filming order and looks for revisits by image retrieval. It estimates cameras and sparse points, then adjusts them together to reduce image reprojection error.

Source: `README.md`, Pipeline; `pipeline/run.py`, CLI and TRAIN_FPS; `pipeline/sfm.py`, match, sequential and storey_mapping.

### Why map each floor separately?
Different floors can have very similar doors, corridors and stair landings. We restrict cross-floor matches to the connecting stairs, map each floor with its stair clips, then merge on shared stair frames and refine the combined poses. In an earlier photo test, the old all-stair matching rule matched the wrong landings with over 100 inlier features.

Source: `pipeline/sfm.py`, storey_mapping; `pipeline/folders.py`, allowed pairs; `team/experiments.md`, 61.

### Why incremental COLMAP instead of a global mapper?
Incremental mapping adds views to a growing reconstruction, while a global solver estimates camera poses jointly from the match graph. On the older hostel photos the corrected global and incremental runs placed 640/640 and 638/640, respectively, and global was retained for that test. The video pipeline uses incremental mapping per floor and a shared adjustment after merging. A matched video comparison is still open.

Source: `team/reference/02_reconstruction_pipeline.md`, COLMAP and global mapping options; `team/experiments.md`, 61; `pipeline/sfm.py`, storey_mapping.

### What exactly is a fold?
In one hostel map, what should have been a U-turn became a jump of roughly 43 metres. COLMAP put the return pass on the same corridor rotated by 180 degrees, so the two ends blended into each other. We found it by comparing the timed camera path with the footage.

Source: `team/experiments.md`, 37; `team/STATUS.md`, lines 87–105.

### What does your fold check measure?
It compares positions in filming order within each clip. It flags steps over 1 metre between nearby frames, or speeds over 1 metre per second across longer gaps. It also flags jumps over 2 metres back against a similar heading across pose gaps. The thresholds came from failed hostel maps, and a fold that rejoins the path without a clear jump can still pass.

Source: `pipeline/foldcheck.py`, constants and problems; `team/experiments.md`, 35; `README.md`, Known limits.

### Can the fold check recover a bad frame?
It can remove up to three isolated misplaced frames per capture when their immediate neighbours agree, and it refuses adjacent outliers. In the denser-turn hostel run, removing one frame that jumped about 4 metres let the map pass. A folded stretch needs a new map.

Source: `pipeline/foldcheck.py`, isolated and drop_isolated; `team/experiments.md`, 17.

### Why can't we accept a map with high frame placement and low reprojection error?
Our failed H100 map placed 5,858 of 5,920 frames and had a median reprojection error of 0.90 pixels. It still jumped 43.7 metres at a corridor turn. Reprojection says how well the chosen matches fit the cameras, so plausible matches at the wrong end of a corridor can give a good score.

Source: `team/experiments.md`, 01 and 45; `pipeline/sfm.py`, mapping report.

### What does the ARCore motion check add?
When a clip has tracked phone poses, we compare its mapped and phone displacement over 2, 5 and 15 seconds. We refit heading around each window and flag a displacement mismatch over 30 centimetres plus 6% of the distance walked in that window, or fitted scale disagreement over 5%. A take needs at least half its frames matched to tracked phone poses to be checked. Agreement against taped marks on the OnePlus is pending for the hostel recapture.

Source: `pipeline/arcore.py`, constants, compare and check; `team/round3_readiness.md`, Testing before we travel.

### Are you feeding the ARCore poses straight into COLMAP?
We use phone poses to propose extra matching pairs at likely revisits, then COLMAP verifies them using image features. We also compare the solved path with the phone path before training. A pose prior inside the mapper was proposed for later if fresh runs still fold.

Source: `pipeline/arcore.py`, loop_pairs and check; `pipeline/sfm.py`, match; `team/FINAL_BUILD.md`, Plans.

### How repeatable was mapping from scratch?
On the old hostel footage, three of six fresh runs were clean, two folded and one came out bent. The two clean CPU runs agreed to 1.9 centimetres median and 11.8 centimetres at the worst frame after a similarity fit. These are differences between estimated camera paths, and the same saved matches have produced both a folded and a clean map.

Source: `team/experiments.md`, 00, 02 and 03.

### Why do you retry with fresh matching?
Remapping failed matches gave one clean result in four tries. Fresh matching gave three clean results in six tries on the same old capture. On the A100, features and matching took about 35 minutes of a roughly five-hour attempt, so saving the matches leaves most of the cost. The default is three total attempts for a rejected scale or path check, and each retry starts fresh matching.

Source: `team/experiments.md`, 00 and Open questions; `pipeline/run.py`, map_until_clean and CLI.

## Scale and metric accuracy

### How do you get metres from ordinary phone video?
Video geometry gives the shape up to an unknown scale. We level it using the camera planes, then use the taped stair rise to set one scale for the entire reconstruction. At the hostel, 20 rises at 15 centimetres gave 3.00 metres. On a single floor we need the taped lens height instead.

Source: `pipeline/align.py`, main; `pipeline/scale.py`, taped_spacing and main; `team/experiments.md`, 46.

### Why not just stretch the stairs?
We tried it and the landing ended up 30 to 50 centimetres above the expected foot points. The walker could not reach any of the upper floor in that build. Uniform scaling keeps the relative geometry between the stairs and the floors.

Source: `team/experiments.md`, 44; `pipeline/scale.py`, main.

### What errors did you actually measure?
The Round 2 checks reported +0.4% at the landing and −4.0% and −1.5% on the two corridor widths. The landing reference reused the riser that set scale, and the taped corridor width was approximate. These are local comparisons on the hostel scene, and they do not give a building-wide accuracy figure.

Source: `team/reference/finalists_survey_5dec.md`, mcarkade; `team/experiments.md`, 15, 46 and Open questions.

### Is a three-metre floor gap proof the model is accurate?
The three metres set the scale, and we separately estimate the visible floor surfaces. The folded H100 run still put those surfaces 2.964 metres apart against 3.000 metres taped. A close height checks only one part of the geometry.

Source: `pipeline/scale.py`, main; `team/experiments.md`, 01.

### Which measurements did you leave out of the headline?
The stair-width detector read 31.7% narrow on the selected geometry and may have picked up the railing. The 145 centimetre camera height was an estimate. We taped door sizes, but have yet to compare their exact sides with the model.

Source: `team/experiments.md`, 15, 31, 46 and Open questions; `team/STATUS.md`, late November measurements.

### What if the floors look right but came out at different sizes?
The scale stage finds the strongest band of points below each floor's cameras and compares the estimated lens heights. A spread above 10% rejects the map before training. With reflective floors we also check taped dimensions and look at the surfaces, because a reflection can fool a rough height estimate.

Source: `pipeline/scale.py`, floor_surface and main; `team/experiments.md`, 44 and 45; `README.md`, Known limits.

## Gaussian splatting training

### What does gsplat learn from the images?
We initialise small 3D Gaussians from COLMAP's sparse points. The trainer projects them into the known camera views and adjusts position, shape, opacity and colour to reproduce the frames. Anti-aliased rasterisation reduces sampling artefacts, and spherical harmonics allow colour to vary with viewing direction.

Source: `pipeline/train.py`, initialize, render and train; `README.md`, Pipeline.

### What does MCMC do here?
The gsplat MCMC strategy reallocates Gaussians during training, moves their positions with noise and grows their number up to a cap. We compensate the noise for metric scene scale. In a clean classroom trial the old scaling let the Gaussians spread enough to give an empty export, and the corrected scaling removed that failure in the same trial.

Source: `pipeline/train.py`, train and parse_args; `team/experiments.md`, 78.

### Why one splat model per floor?
Shared stair frames keep the floor models in the same coordinate system, while each model spends its budget on its own storey. On 25 shared held-out first-floor photos, the floor model scored 25.23 dB and the joint model 22.59 dB. That comparison covers one floor of the older photo test. We combine information from the storeys for the navigation grid.

Source: `team/experiments.md`, 58 and 59; `pipeline/storeys.py`, training sets and merge; `pipeline/run.py`, train and nav stages.

### What does the bilateral grid fix?
It learns a per-frame colour correction during training so that different exposures can share a common scene. The viewer renders the splats without that correction. On the hostel second floor the grid cleared a visible smear on one path view, but added faint wall tints elsewhere and lowered raw PSNR. We checked the exported views alongside the scores.

Source: `pipeline/train.py`, train and evaluate; `pipeline/bilagrid.py`, grid sampling; `team/experiments.md`, 18, 19 and 71.

### What PSNR did you get, and why is it optimistic?
On the Round 2 grid2 build, colour-matched PSNR was 27.06 dB on the first floor and 26.77 on the second. Raw PSNR was 24.49 and 24.27 dB. Testing every eighth image leaves close neighbours in training and uses already solved camera poses. We still need to hold out whole stretches and test views farther from the capture path.

Source: `team/experiments.md`, 18, 19 and Open questions; `pipeline/train.py`, Scene split, affine_correct and evaluate.

### Does adding frames or increasing the Gaussian cap solve quality?
In one first-floor trial, more frames and more steps gave 26.84 dB on the 71 common views, against 27.46 dB for the earlier run. We changed frame count and schedule together, so the recapture will compare frame counts at fixed steps. The 2.5 million cap also collapsed in some runs. The current pipeline keeps the placed images at the 3 fps training rate by default, subject to the memory check.

Source: `team/experiments.md`, 21, 22, 50 and Open questions; `pipeline/run.py`, TRAIN_FPS and CLI; `team/round3_readiness.md`, Testing before we travel.

### Why do views smear when I step away from the filmed path?
From the filming positions, several arrangements of splats can produce almost the same image. New angles expose surfaces that were hidden or only seen from one side, and poorly placed splats can show up as streaks or floaters. Getting views from different positions helps, and we still need a separate off-path evaluation.

Source: `docs/abstract.html`, Blur and floaters; `team/sop_round3_draft.md`, Filming; `team/experiments.md`, Open questions.

### What exactly is a floater and how do you deal with it?
A floater is a bit of reconstructed colour or opacity hanging where there is no real surface. It can look like haze or give the walker an invisible obstacle. Export clips splats away from the walked area, and the walking-grid code clears tiny isolated blocked patches only when they are surrounded by level walkable cells. Larger or ambiguous patches still need inspection.

Source: `docs/abstract.html`, Blur and floaters; `pipeline/export.py`, to_spz and clipping; `pipeline/nav.py`, fill_specks; `team/experiments.md`, 12.

## Walkable map and routing

### How do you get collision geometry out of splats?
We start from floor points underneath the walked camera path. We grow through 5 centimetre cells where there is floor support and little opacity between ankle and head height. This produces a separate grid the walker and the router can query.

Source: `pipeline/nav.py`, module overview, seed_heights and main; `viewer/README.md`, Scene contract.

### Why use several heights at the same horizontal position?
A cell can have a staircase above another floor at the same plan position. We store possible foot heights in millimetres and choose the surface nearest the current foot height within the step limit. Low headroom below a stair has to be blocked, or the walker may select the wrong surface.

Source: `pipeline/nav.py`, MAX_LAYERS and write-out; `viewer/src/nav.js`, NavGrid; `viewer/README.md`, Movement rules.

### How does the route go up stairs without cutting through walls?
A* uses neighbouring cells in the height grid and includes a penalty near walls. It checks body clearance, rejects invalid diagonals and only smooths a shortcut if it still clears the grid and preserves the stair height changes. The stair and landing cells link the floors in that same grid.

Source: `viewer/src/route.js`, Router and flatDistance; `viewer/src/route-worker.js`, worker search; `pipeline/nav.py`, path seeds and height layers.

### What does 1,560 out of 1,560 actually prove?
We checked every ordered pair of the 40 placed hostel destinations, including 800 cross-floor routes, with zero blocked samples under the route check. That measures reachability and body clearance in the exported grid. The viewer spot checks and walks on the stairs are separate evidence for whether the grid agrees with what we can see.

Source: `team/experiments.md`, 15 and 28; `viewer/tools/check_routes.mjs`, ordered pairs and clearance sampling; `viewer/README.md`, route validation.

### What happens if a destination is unreachable?
The router can return the closest reachable point and mark the route as partial. The directions panel distinguishes that from arriving, and tells you when there is no route to follow. A missing stair link or blocked doorway can therefore leave a labelled place unreachable.

Source: `viewer/src/route.js`, Router search and partial result; `viewer/src/wayfinding.js`, route status; `viewer/README.md`, Find and label places.

### Are the pins placed automatically?
We use the organiser's names and place the pins in the model, checking signs and the sketch against door order when signs are hard to read. The editor supports named places, aliases and an exported JSON list. The organisers allow human POI labelling.

Source: `team/experiments.md`, 28; `viewer/README.md`, Find and label places; `team/reference/rules_and_organizer_answers.md`, organiser answers 9 and 12.

### Does the whole mapped area work for walking?
Our Round 2 abstract reported about 205 square metres of mapped floor and 154 reachable from the start. The grid can contain isolated or narrowed areas, even when all tagged places are reachable. The walk check measures the reachable area and looks for patches the walker cannot enter.

Source: `team/reference/finalists_survey_5dec.md`, mcarkade; `team/experiments.md`, 12 and 28; `pipeline/walkcheck.mjs`, grid walk and reach.

### Would you route a wheelchair or use it for evacuation?
The present route check uses a pedestrian model and includes stairs. Step-free routing would need surveyed widths, slopes and lift connections. Evacuation would also require the venue's verified exits and live access rules, and we have no evacuation validation.

Source: `team/PRODUCT_SCOPE.md`, Verified connections and step-free routes; `viewer/README.md`, Movement rules; `team/reference/05_nav_poi_ar_forward.md`, stair and lift modelling.

## Viewer performance

### What do Three.js, Spark and SPZ each do?
Three.js manages the browser scene and camera. Spark decodes and renders the splats in WebGL2, and SPZ is the compressed format we ship. The floor grid is a separate file so route search can work on cells while the renderer draws the view.

Source: `viewer/README.md`, opening and Scene contract; `README.md`, Credits; `pipeline/spz.mjs`, encoding.

### What makes startup slower than walking once loaded?
The viewer downloads and initialises the floor files before you enter, so switching floors can show the next floor immediately. It displays the current storey's splats. This trades startup time and memory for a smoother stair transition. Active-floor loading and adjacent-floor preloading are still proposals.

Source: `viewer/src/main.js`, initial mesh loading and showStorey; `viewer/src/scene.js`, storey splats; `team/PRODUCT_SCOPE.md`, Startup and mobile reliability.

### What sizes do you send to the browser?
We export one clipped SPZ per storey, with a code limit of 80 MB per file. The Round 2 second-floor grid export was 20.7 MB. The scene also includes a manifest, the walkable grid and the filmed path.

Source: `pipeline/export.py`, LIMIT and main; `team/experiments.md`, 19; `viewer/README.md`, Scene contract.

### What performance have you proved on hardware?
The older hosted diag scene gave 140 to 144 frames per second at the display cap on an RTX 4050 laptop in Chrome, at 1600 by 900. It took 11 to 16 seconds to show the first view on home Wi-Fi. That is one recorded setup, and phone load time and sustained frame rate are still due in the phone rehearsal.

Source: `team/experiments.md`, 25; `team/round3_readiness.md`, Testing before we travel.

### How do you handle weaker phones?
The touch viewer has a left thumb joystick and drag to look, and starts phones at the low quality preset. That reduces the pixels it draws and the footprint of each splat. We still need to measure cold loading, frame rate and touch control on the actual phone during the rehearsal.

Source: `viewer/README.md`, Movement rules; `viewer/src/quality.js`, PRESETS and detectPreset; `team/round3_readiness.md`, Testing before we travel.

## AR navigation

### What happens when I tap Walk with AR?
On supported browsers we open a WebXR `immersive-ar` session and ask for `local-floor`, hit testing and a DOM overlay. `local-floor` gives a gravity-aligned tracking space with a floor-level origin. Hit testing gives candidate points in the room, and the overlay holds the controls and directions.

Source: `viewer/src/ar.js`, arSupported and start; `viewer/README.md`, AR directions.

### How does the first-time alignment work for someone arriving?
The viewer suggests a named place near where the 3D view stands. You confirm where you are standing, then aim at the floor at a second precise named spot on the same floor, ideally about 6 metres away. The app prefers a spot in sight and suggests one to walk to if needed.

Source: `viewer/README.md`, AR directions; `viewer/src/ar.js`, setPhase, feet and mark; `viewer/src/ar-places.js`, pointTarget.

### What's the maths behind the two marks?
Both coordinate systems already have metres and an up direction. We centre the two sets of marks and use the horizontal cross and dot products to solve yaw with `atan2`. Translation is the map centre minus the rotated phone centre, including the vertical offset. We transform the phone into the map for routing and use the inverse when drawing the arrows in the room.

Source: `viewer/src/ar-math.js`, align, toModel and toPhone; `viewer/src/ar.js`, setTransform and guide.

### What if the user marks the wrong places?
We reject map marks less than 3 metres apart or a phone-to-map span difference above 12%. A longer baseline makes the heading less sensitive to a bad tap. Two wrong marks can still pass if their spacing matches. A separately taped third point would give us an independent check, and that is not part of the current start flow.

Source: `viewer/src/ar-math.js`, checkMarks; `viewer/src/ar-places.js`, pointTarget; `team/reference/finalists_survey_5dec.md`, Strongest ideas to borrow.

### How do you tell a floor hit from a wall or table?
The reticle accepts an upward-facing hit at least 40 centimetres below the phone. That filters many wall hits, but a horizontal surface can still pass, so the user has to aim at the floor at the named mark. If there is no suitable hit, the mark button waits. Shiny floors still need the physical phone test.

Source: `viewer/src/ar.js`, updateHit, mark and markReady; `team/STATUS.md`, 6 Dec AR follow-up and 7 Dec emulator result.

### What AR have you actually demonstrated?
In desktop Chrome with simulated tracking, we tested wrong marks, recovery when starting in a wall cell, realignment and arrival upstairs. WebXR ran on an Android 13 emulator and showed floor chevrons after alignment. The reported alignment fit in the virtual room was 0 to 6 centimetres. The OnePlus walk, including drift and stairs, is still due in the phone rehearsal.

Source: `team/STATUS.md`, 6 Dec first AR version and 7 Dec emulator result; `viewer/README.md`, AR directions; `viewer/tools/ar_check.mjs`, scripted flow.

### How do you correct drift after starting?
One fresh floor mark at a known place updates translation and keeps the original heading. If the heading has drifted, we restart with two marks. We have no measured drift for the physical phone yet and will check it against taped marks at the far ends of the hostel corridors.

Source: `viewer/src/ar-math.js`, shiftTo; `viewer/src/ar.js`, mark and restart; `team/STATUS.md`, 6 Dec phone test plan.

### When does it replan?
The transformed phone position advances us along the existing route. We ask the same route planner for a new route when the user is more than 1.2 metres off it, with a 1.5-second minimum between attempts. If drift puts the estimated position inside a wall cell, the app looks for a walkable starting point within 1 metre. If planning fails, it can ask the user to realign.

Source: `viewer/src/ar.js`, constants, guide and plan; `viewer/README.md`, AR directions.

### How do the chevrons know you have gone upstairs?
We use the tracked phone height minus the estimated hand height and seek a nearby walkable surface at that elevation. The route uses the changing stair and landing heights, and the overlay calls out the next floor. Simulated tracking exercised an upstairs arrival, and the physical stair test remains due in the phone rehearsal.

Source: `viewer/src/ar.js`, guide and floorOf; `viewer/src/path.js`, nextCue; `team/STATUS.md`, 6 Dec first AR version and 7 Dec emulator result.

### Why Android Chrome, and what happens on an iPhone?
Our camera directions need a browser that offers WebXR immersive AR with the required features. Android Chrome on a supported ARCore phone is the target. iPhone Safari does not expose the immersive AR session this viewer uses, so the 3D route remains the fallback. Starting the session can also fail if required features or camera access are unavailable.

Source: `team/round3_readiness.md`, Decisions (5 Dec); `viewer/src/ar.js`, arSupported and start; `viewer/README.md`, AR directions.

## People in the venue

### What do you do when people walk through the shot?
We film off-peak if possible and use overlapping passes so a surface covered in one shot may be visible in another. With `--people`, Mask R-CNN produces person masks and expands them by about 1% of the frame width. COLMAP avoids features inside the masks, and the trainer ignores masked pixels after the masks are undistorted.

Source: `team/round3_readiness.md`, People in the captures; `pipeline/people.py`, detect, write_mask and undistort_masks; `pipeline/sfm.py`, mask inputs; `pipeline/train.py`, masked loss.

### Will masks give you a clean model of a crowded venue?
A mask removes a pixel from the training signal. If someone blocks the same surface in every useful view, there may be no background to recover. The planned rehearsal compares an empty take with takes containing people, with masks off and on. We have no measured crowded-scene quality or recall yet.

Source: `pipeline/people.py`, module overview; `team/experiments.md`, 05; `team/round3_readiness.md`, Testing before we travel.

### What have you measured about false positives and speed?
In the CPU sample, 9 of 296 frames had a false detection and the largest mask covered 2.6% of a frame. Masking took about 1 second per frame on 32 CPU cores. Clothes in a doorway were one false detection. We have yet to measure GPU throughput and person recall on a controlled people-in-frame capture.

Source: `team/experiments.md`, 05 and Open questions; `team/round3_readiness.md`, People in the captures.

### Can AR route around someone or a newly moved table?
The route comes from the exported snapshot. Replanning responds to where you walk, while the person mask is used during reconstruction. The current phone flow does not detect live obstacles for routing, so you still have to look where you are going.

Source: `pipeline/people.py`, module overview; `viewer/src/ar.js`, guide and plan; `viewer/README.md`, Scene contract.

## Compute and hand-over

### What would the organisers run?
The hand-over script prepares a ZIP with one Bash entry, `namma.sh`, and the built viewer. The runner takes the named videos and measurements, checks the Linux NVIDIA environment, and uses Apptainer or Docker to run the pipeline. It stages a static site and keeps the reports and logs. The clean ZIP run on a machine new to the project is still due before travel.

Source: `namma.sh`, runtime selection, pipeline and viewer; `setup/make_handover.sh`, archive contents; `team/round3_readiness.md`, Testing before we travel.

### Can it run without SSH or internet?
The organisers said no SSH. The hand-over can include a built Apptainer image with the vocabulary and model weights, and the viewer is built before packaging. Building the image from its recipe needs internet, and the target still needs a compatible driver and runtime. We have yet to verify the clean package on the organisers' machine.

Source: `team/round3_readiness.md`, Round 3 schedule and compute; `setup/make_handover.sh`, `--sif`; `setup/image.sh`, cached assets; `namma.sh`, machine and container checks.

### What's the bottleneck and how much time do you have?
On the old 5,920-frame capture, the A100 test spent about 35 minutes on features and matching and about 4 hours 25 minutes on mapping and merge. A separate two-floor laptop build from video to export finished in about 4 hours 20 minutes. One retry can spend roughly another full mapping attempt. Capture starts on 16 December, and the exact compute allocation and venue access hours are open in our notes.

Source: `team/experiments.md`, 00, 01 and 15; `team/round3_readiness.md`, Round 3 schedule and compute and Build window.

### What prevents a failed run from becoming the demo?
Before training, the runner checks scale and paths, then requires at least 95% frame placement overall and 90% per group. Before copying the export into the viewer it requires at least 95% of the filmed path to be reachable and checks each available landing measurement against a 10% tolerance. We still walk the stairs and check the POIs, because the automatic tests operate on the reconstruction.

Source: `pipeline/run.py`, placement_problems, acceptance_problems and publish; `README.md`, Verify; `viewer/tools/check_routes.mjs`, route validation.

### What if mapping fails on 16 December?
We use the path reports and clip timestamps to find what to refilm while we still have access. We retry with fresh matching if there is time, and the runner keeps the failure reports by attempt. If we cannot validate the new venue in time, we can show the checked hostel build as prior work and explain where the venue run stopped.

Source: `pipeline/run.py`, map_until_clean and check_report; `team/sop_round3_draft.md`, Before leaving the venue; `team/round3_readiness.md`, Build window; `team/experiments.md`, 15 and 18 for the hostel fallback example.

## Limitations and failure modes

### What happens behind a closed door or in a missed wing?
We only reconstruct what was filmed with enough overlap. A closed door gives no views of the room behind it, and a disconnected wing needs a separate verified scene or connecting capture. The draft SOP checks room coverage before leaving.

Source: `team/sop_round3_draft.md`, Filming and Before leaving the venue; `README.md`, Known limits; `team/PRODUCT_SCOPE.md`, Site with several buildings or disconnected sections.

### What breaks with mirrors, shiny floors or dark stairs?
Mirrors and shiny floors can create points below the real floor. Dark stairs can have too few useful features to connect the floors. We light the stairs, film floor edges and check floor height and stair reach against the survey and the walk. The rough capture check has already read 2.36 metres against 3.00 metres taped.

Source: `team/experiments.md`, 44, 45 and 47; `pipeline/scale.py`, floor_surface; `team/sop_round3_draft.md`, Filming; `README.md`, Known limits.

### Can this handle a tower or floors we skip?
Naming supports higher floors and basements, but the pipeline expects adjacent captured floors joined by stairs. The grid has a finite number of overlapping surfaces and the viewer currently loads all storeys before entry. A tall building and routes through disconnected wings or lifts are unverified.

Source: `README.md`, Input and Known limits; `pipeline/folders.py`, floor_number; `pipeline/nav.py`, MAX_LAYERS; `team/PRODUCT_SCOPE.md`, Product gaps.

### Does the AR stay usable when tracking goes away?
When WebXR has no pose or gives a pose with an emulated position, the app shows the tracking warning and pauses guidance updates. On resume, we check where we are relative to the route and can realign at a known place. Recovery after a phone restart or loss of tracking in a real corridor has yet to be measured.

Source: `viewer/src/ar.js`, frame, realignment and guide; `team/reference/finalists_survey_5dec.md`, Strongest ideas to borrow; `team/round3_readiness.md`, Testing before we travel.

## Comparisons with alternatives

### Would LiDAR make this more reliable?
Direct depth would help where images have little texture, provided the depth and RGB views were aligned. We use a regular phone camera and tape, which is the capture setup we have tested on the hostel. The organisers said strong results without LiDAR carry more weight. A matched test on the same building would tell us how much depth helps.

Source: `team/reference/02_reconstruction_pipeline.md`, capture and pose comparison; `team/reference/rules_and_organizer_answers.md`, external sensors answer; `team/experiments.md`, capture summary and Open questions.

### Why build this when Polycam and Scaniverse exist?
Those apps can produce useful scans, and the finalist survey records working viewers built on Polycam and Scaniverse outputs. The organisers said commercial reconstruction platforms cannot produce the competition model. Our local pipeline also gives us the camera, scale and route reports we need to inspect a failed run. We have no matched quality or speed comparison against either app.

Source: `team/reference/finalists_survey_5dec.md`, teamCookie, Palak Sharma and Named leads; `team/reference/rules_and_organizer_answers.md`, reconstruction platform answer; `README.md`, Outputs.

### Why splats instead of a NeRF?
A standard NeRF renders by sampling a learned field along camera rays. Splats project explicit Gaussians and fit the Spark browser renderer and SPZ export we have working. Either approach still needs camera poses and a checked routing map in our design. We have no matched NeRF benchmark on the hostel.

Source: `team/reference/02_reconstruction_pipeline.md`, Nerfstudio and Splatfacto workflow and references; `pipeline/train.py`, render; `viewer/README.md`, Scene contract.

### Why not a textured mesh?
A mesh gives an explicit surface, which can help collision and measurement if the geometry is good. A COLMAP and OpenMVS pipeline still needs reliable camera alignment and can leave gaps on blank or reflective surfaces. Our viewer renders splats and uses a separate height grid for walking. We have no matched hostel mesh comparison.

Source: `team/reference/06_reset_alternatives.md`, Traditional textured meshes and Splats and collision; `pipeline/nav.py`, module overview.

### Why would a venue use this instead of Matterport?
We would test it for a venue that wants to run reconstruction locally, publish its own place data and connect a trip to the door inside the building. The prototype already has a walkable viewer and scene-level POI data. We have not benchmarked Matterport's quality, capture cost or time against ours.

Source: `team/PRODUCT_SCOPE.md`, Site with several buildings, Startup and mobile reliability and Interoperable map and route data; `README.md`, Outputs; `viewer/README.md`, Scene contract.

## Product and scaling as a service

### What would one building cost to map?
We have no measured rupee cost per building yet. We'd log time for capture, survey, POI placement and checks, then add compute time including retries, storage and delivery. The timed rehearsal gives us the first set of inputs for a cost estimate. It takes paid runs on different sites to quote a price with confidence.

Source: `team/round3_readiness.md`, Build window and Testing before we travel; `team/experiments.md`, 00 and 15; `team/reference/02_reconstruction_pipeline.md`, Round 3 compute uncertainty.

### How long would it take to map an actual customer site?
The two-floor hostel used 16 minutes 27 seconds of video, and a later hostel processing run took about 4 hours 20 minutes. Video length excludes the survey, capture preparation, transfer, POI tagging and final walk. We have yet to measure the full time from first access to a checked deployment in an unfamiliar venue. The dress rehearsal is set up to time that loop.

Source: `team/reference/finalists_survey_5dec.md`, mcarkade; `team/experiments.md`, 15; `team/round3_readiness.md`, Build window and Testing before we travel.

### How do you update a map when the building changes?
Today we can edit names and places and export a new POI file. If a corridor or stair changes, we'd recapture the affected area with overlap, rebuild and check the routes before replacing the published scene. A partial rebuild that keeps other floors and their old routes intact is still a proposal.

Source: `viewer/README.md`, Find and label places and Publishing a new build; `team/reference/finalists_survey_5dec.md`, Strongest ideas to borrow; `pipeline/run.py`, publish.

### How would you handle privacy in a hospital or a workplace?
We would get venue approval, plan off-peak routes, exclude sensitive rooms and restrict who can see the raw recordings. The person mask helps avoid fitting people into the scene, but it leaves the original video intact and can miss a person or a sign. We would review the recording and published model before release and agree a retention period with the venue. We have no enterprise retention or access-control deployment.

Source: `team/STATUS.md`, washroom capture and private-room decisions; `team/round3_readiness.md`, People in the captures; `pipeline/people.py`, mask outputs; `viewer/README.md`, Publishing a new build.

### Which places make sense for an initial pilot?
We would start with a campus or mall where a visitor can test finding a room or shop from a signed entrance. Hospitals might use it for an outpatient desk, and airports for an authorised route from a drop-off to a terminal landmark. Those sites add access rules, changes in layout and step-free requirements. We have tested the hostel, and these are proposals for pilots.

Source: `viewer/README.md`, Find and label places; `team/PRODUCT_SCOPE.md`, site hierarchy, place links and step-free routes; `team/experiments.md`, 28.

### Where would this fit into a Juspay or Namma Yatri trip?
A ride could end at the correct hospital gate or campus drop-off, then open a route to a named desk or room. The reverse trip could guide a rider back to the pickup point. We'd agree stable entrance and place IDs, use the web route on any supported viewer and offer camera directions when available. We have no ride-app integration yet.

Source: `team/reference/rules_and_organizer_answers.md`, competition objective and Juspay mention; `team/PRODUCT_SCOPE.md`, Site search and Interoperable map and route data; `viewer/README.md`, Find and label places and AR directions.

### How would you tell Juspay whether the pilot worked?
We'd compare how often visitors pick the correct entrance or pickup point and how often they reach their intended desk without help. Alongside that we'd measure time to first direction, alignment failures and phone drift, and log any detours forced by building access. Those are proposed pilot measures. So far we have measured hostel grid reachability and run simulated and emulated AR checks.

Source: `team/experiments.md`, 28; `team/STATUS.md`, 6–7 Dec AR checks; `team/round3_readiness.md`, Testing before we travel.

## Weak spots

### How can you promise a good map when half the fresh trials failed?
We can't promise that from these trials. Three of six fresh maps of the old capture passed, and every failure repeated the same blank-wall turns. We changed the turn procedure and added phone checks, with fresh-run evidence still due from the recapture.

Source: `team/experiments.md`, 00; `team/sop_round3_draft.md`, Filming; `team/round3_readiness.md`, Testing before we travel.

Stronger evidence would be several clean runs from the new capture and agreement between their paths and independently taped landmarks.

### Is the AR claim based on a phone walk?
We have the scripted flow with simulated tracking and an actual WebXR session in an Android emulator. The reported 0 to 6 centimetres was an emulator alignment result. Physical phone drift and tracking on stairs remain due in the rehearsal.

Source: `team/STATUS.md`, 6–7 Dec AR checks; `viewer/README.md`, AR directions.

Stronger evidence would be an uninterrupted OnePlus walk through both floors, with measured offsets at surveyed marks and a recovery after restarting.

### What if a retry burns the entire venue window?
A full mapping attempt on the old capture was about five hours in the A100 repeat. We check capture problems while there is time to refilm and reserve time for a fresh retry if the window allows. If the venue build fails its checks, we disclose that and identify any hostel demo as prior work.

Source: `team/experiments.md`, 00; `team/round3_readiness.md`, Build window; `pipeline/run.py`, map_until_clean and acceptance_problems.

Stronger evidence would be a timed dry run with transfer, a failed attempt and recovery, plus confirmed venue access and compute hours.

### How do you know the ZIP works on a clean machine?
The runner and packaging recipe are in the checkout, and the older public sample worked in an existing Linux environment. A clean finale ZIP run is still due. We need the packaged image, target runtime and actual venue-style input to pass together.

Source: `setup/make_handover.sh`, archive and build steps; `namma.sh`, preflight and run; `team/experiments.md`, 14; `team/round3_readiness.md`, Testing before we travel.

Stronger evidence would be an empty-cache timed run using the final ZIP, with the full report, outputs and a checked resume.

### Can I trust the scale errors you quote?
The tape gives us a 3.00 metre scale anchor at the hostel. The landing check shares that riser reference, corridor widths were approximate, and the observed stair-width error was large. The results support local checks, and we need more independent measurements before quoting a wider accuracy figure.

Source: `team/experiments.md`, 15, 31, 46 and Open questions; `pipeline/scale.py`, taped_spacing.

Stronger evidence would be a table of signed errors in centimetres for individually taped door edges, marked corridor lengths, stair dimensions and room widths that did not set scale.

### Can you walk off the demo path or does the scene fall apart?
The viewer lets you walk wherever the grid has connected free floor, and some new views smear. The held-out video frames have close training neighbours, so their scores mainly test views near the filming path. We still need a separate recorded walk at viewpoints outside that path.

Source: `docs/abstract.html`, Blur and floaters; `team/experiments.md`, 18, 19 and Open questions; `viewer/README.md`, Movement rules.

Stronger evidence would be fixed camera comparisons for withheld stretches and offset walks, with raw and colour-matched scores and the worst visible failures.

### Does the route test mean a person can safely follow any route?
It passed all 1,560 ordered POI pairs on the hostel grid, including 800 across floors. The grid and collision checks share the reconstruction, so a wrong floor cell or unmodelled obstacle can fool both. We still require walks and doorway and stair spot checks.

Source: `team/experiments.md`, 12 and 28; `viewer/tools/check_routes.mjs`, route clearance checks; `viewer/README.md`, route validation.

Stronger evidence would be physical route walks across representative stairs and tight doors, with measured clearances at the narrowest points.

### What happens if the crowd fills every take?
We film off-peak where possible and take overlapping passes to expose the background. The mask test measured false positives and CPU speed. We have yet to measure how well it recovers a scene with people across several passes.

Source: `team/reference/rules_and_organizer_answers.md`, organiser answer 6; `team/experiments.md`, 05; `team/round3_readiness.md`, People in the captures.

Stronger evidence would be a controlled empty-versus-occupied capture with and without masks, reviewed for missed people, ghosts and holes, with GPU timings.

### What if the GPU spec is different from the one you assumed?
The runner checks GPU access, compute capability and free space, then picks a smaller Gaussian cap on lower-memory cards. That protects some setup and training cases, while mapping time still depends heavily on the host CPU. We need the organisers' hardware details and a test on a comparable host to quote a reliable time.

Source: `namma.sh`, machine and container checks; `setup/image.sh`, supported GPU architectures; `team/experiments.md`, 00 and 01; `team/round3_readiness.md`, Round 3 schedule and compute.

Stronger evidence would be a successful hand-over run with the agreed runtime, GPU, CPU allocation, storage and internet conditions.

### Why should Juspay care before this is reliable at more than one site?
The use case we would test is the trip between the curb and a named indoor destination, where the entrance and floor both matter. The hostel proves the route data and viewer flow, and we can use those to test a trip handoff. Phone tracking reliability and an actual partner integration still need evidence.

Source: `team/reference/rules_and_organizer_answers.md`, competition objective and Juspay mention; `team/PRODUCT_SCOPE.md`, Site search and Interoperable map and route data; `team/experiments.md`, 28.

Stronger evidence would be a small pilot at an authorised venue that compares correct entrances, arrivals and pickups against the current directions.
