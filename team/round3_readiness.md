# Namma Space Round 3 readiness

Background and decisions up to 6 Dec. The current plan, facts and schedule are in [MASTER.md](MASTER.md); where the two differ, MASTER.md is right.

The original hostel tape survey is in `setup/sharanga/hostel_measurements.json` (Siddhant, f2ebbe7) and is the file the Sharanga mapping test uses.

## Desktop keyboard follow-up

On 1 December, T3 Preview opened the live hostel scene and pressed W, A, S and D while the viewer was playing and the canvas had focus. The page received trusted keydown and keyup events about 3–7 ms apart. W left the position unchanged. A, S and D each moved it by roughly 6–7 mm. M opened the map. W, A and S were tested while the mouse was captured.

The viewer samples held movement keys once per animation frame. A tap can begin and end between frames, or register for one frame and produce very little movement. The integrated preview test used taps. A separate Chrome test held each key for 450 ms and moved the player with and without mouse capture. The cause of Abhinav's physical-keyboard report is still open. The earlier fix for failed mouse recapture covers a separate case.

For Round 3, reproduce with short taps and physical key holds in T3 Preview and desktop Chrome or Edge. Record the actual key events, page focus, viewer state and distance moved. Test after Start, after closing Navigation and the map, and after switching away from the tab. Add a regression for any remaining failure before changing the controls.

## What to prove before the finale

1. Run a timed rehearsal on an unfamiliar two-floor space. Start from fresh phone captures and measurements with an empty cache. The submitted hostel build reused saved feature matches. Fresh mapping runs failed at two corridor turns. A later run on the same footage produced a comparable map after denser frame sampling and removal of one misplaced frame.
2. Prepare the proposed organizer handoff as a clean Linux GPU ZIP with one Bash entry point. Verify setup, stage timings, logs, resume, and rebuilding without the hostel's saved matches or developer paths. The organizers ruled out SSH and have yet to specify the final packaging and GPU limits.
3. Rehearse checking coverage and the stairs before leaving the venue, then tagging the supplied POIs, publishing the viewer, and walking real cross-floor routes in a clean browser. Time the complete loop through the live demo.

## Round 3 schedule and compute

Finalist list published 5 Dec: TM-2B1D2B59B4C is one of 24 teams. The announcement gives the Grand Finale as 16–18 December at IIT Bombay; schedule, accommodation and guidelines will come by email.

- The coordinator confirmed by phone on 8 Dec that we can capture on 16 Dec and start training after capture. The build and demo need to be ready for the 17 Dec presentation. The exact capture slot, compute availability, and presentation time are still open.
- 16 Dec: capture a new IIT Bombay venue, reconstruct it, tag POIs and deploy. Expect multiple floors and people; capturing off-peak is allowed. Organizers give rough dimensions and a rough floor plan, and the POI names on site. Human POI labelling is allowed.
- Compute: no SSH. Finalists hand over one ZIP with a Bash script that unzips and runs the pipeline end to end on the organizers' GPUs. GPU type, time limit, laptop use, venue internet and Day 1 hours are still unconfirmed. The machine may be an IIT Bombay HPC cluster or something else, so the hand-over must run on any Linux GPU box: a container recipe (Apptainer for HPC without root, Docker otherwise) plus one Bash entry point, with no paths or caches from our machines.
- 17 Dec: 10-minute live pitch and demo, 5-minute technical Q&A. WebXR AR navigation is bonus credit and is tied to the Juspay job mention.
- Judging so far ranked reconstruction quality first, then SOP and pipeline soundness, viewer performance, and documentation. Organizers asked for large spaces with multiple floors and rooms, and give more weight to good results without LiDAR.

We send no questions to the organizers. Plan for the unknowns and adapt when their instructions arrive.

**Build window.** Start capture as early as the venue permits and transfer clips as they become available. Start the build once the capture and tape measurements are ready. Aim to have a checked, playable two-floor build on 16 Dec, with time left for POI tagging and a live walkthrough before the pitch. A completed hostel build took about 4 h 20 min on the RTX 5090 setup. A separate H100 run took 4 h 20 min just to build the camera map before the fold check stopped it, and one saved-match retry took nearly 4 h. These are hostel measurements. Time the rehearsal from the end of capture through a playable viewer, including transfer and setup, and reserve enough time for a remap. [Experiment timings](experiments.md#experiments)

## Learnings from other teams' Round 2 builds (survey of 3 Dec)

About 25 public projects had real evidence. All the strong ones captured one floor; ours is the only one found with two floors joined by real stairs. Our pitch should lead with that difficulty: two floors, stairs, a busy hostel, no LiDAR, real tape scale.

Abhinav walked the live viewers on 3 Dec. Verdict: ours is ahead of every one on image quality and on scope.
- Claudus: strong README numbers, but the walk-through looks worse than ours.
- Atharv: movement does not work and image quality is far worse, despite the best feature list.
- Doorway: clean model that does not break down anywhere (it is a Scaniverse mesh, not splats). Navigation is a different, original take. The closest real threat on look, but a commercial app built the model.
- Kaish: breaks down off the filmed path like ours, but worse overall.
- rpk, TM-12354C3F6F2, teamCookie: behind ours.
- Topoloka: broken, shows scattered points only.

Rule for Round 3: take only what fixes a weakness a judge will actually hit. Do not copy feature lists. A short list that works beats a long list where movement breaks (Atharv).

Capture and SOP:
- Film each floor in one uninterrupted take on a gimbal, off-peak (Claudus: one 5 min 50 s take). Our two corridor-turn failures came from pausing.
- At every turn, slow down and look back over the last few metres so the mapper can close the turn.
- Record phone motion poses as a mapping prior if an allowed app gives them (Atharv used ARCore poses). This targets the corridor-turn failures directly.
- Take more tape readings: corridor lengths, room sizes, door widths, ceiling height and every stair flight. Report model error in centimetres per reading.

Evidence:
- Report image quality (PSNR) on every 8th frame held out of training, as Claudus did (29.15 dB). Keep the all-pairs route check (ours: 1,560 routes).

Viewer, keep it lean:
- Fix the short-tap keyboard issue above. Movement must never fail in a demo.
- Make the cross-floor route impossible to miss: a judge who never climbs the stairs never sees our main advantage. One "Guide me" auto-walk along the route would do this.
- Typo-tolerant search, only if it is a small change.
- Further UX items only after the core loop is proven, and only if they do not clutter the screen.

## Decisions (3 Dec)

- Principle: learn from others and make everything robust, with good UX, quality and checks, without overcomplicating or cluttering anything.
- WebXR AR navigation is in scope (bonus credit, Juspay mention). Phone UX needs a real improvement without clutter.
- Walking data: fix ghost obstacles, floor dips and collision edges. Allow alternative paths where a space has them.
- SOP: make it standard and robust enough to work first time at an unknown venue, and choose the variant that fits the floor plan they give.
- Test recording phone motion poses (iPhone ARKit) during capture as a mapping prior.
- AI coding assistants on site: Abhinav says yes.
- Time: there is time until 16 Dec, so these are planned work, not leftovers.
- Q&A: no fumbles on technical questions. Prepare a written question bank with short, checked answers.

## Decisions (5 Dec, after the finalist list)

- AR navigation is a must, not a bonus to drop. The problem statement's end goal is "Google Maps walking directions, but indoors. Guided live through the camera view, with directions that update as you walk", with "live camera arrows on the real floor".
- Filming and the AR demo move to Abhinav's OnePlus 15R (Android). Siddhant's iPhone 13 is older. Android Chrome supports WebXR immersive AR through ARCore; iPhone Safari does not. Phone motion tracking (ARCore poses) gets tested in the new SOP together with the gimbal.
- New SOP, then a recapture, then retraining on Sharanga (BITS HPC) as often as needed. Sharanga work stays in `/scratch/abhisheks/abhinavpullelascratch/namma` and is cleaned up after each test.
- Viewer changes wait until the finalist survey (`reference/finalists_survey_5dec.md`) is analysed. No clutter, no overengineering; test phone UX on the Android emulator and the real phone.
- Recapture: Abhinav and Siddhant film the hostel thoroughly and hand the footage over: gimbal, ARCore poses, every corridor out and back, several passes and camera angles. Claude experiments with it on Sharanga and asks for specific parts to be refilmed if needed.
- The final SOP is written after the Round 3 instructions arrive: detailed and robust, no filler.
- AR, viewer UX and new features are planned after the mapping test results.
- First test: is our camera-pose mapping repeatable? Same hostel footage, fresh runs on Sharanga, fold check on each. Scripts: `setup/namma.def` (Apptainer image, COLMAP 4.2.1 with CUDA) and `setup/sharanga/`.
- Result (6 Dec, 3 fresh CPU runs of the old capture): 2 clean, 1 folded and stopped by the fold check. The clean runs agree to 1.9 cm median, 11.8 cm worst frame. Consequence: `run.py` now matches and maps again by itself when a guard rejects a map (`--map-tries`, default 3). Numbers in `STATUS.md` and [experiments.md](experiments.md). The pipeline is rebuilt from scratch after the Round 3 instructions, using [pipeline_audit.md](pipeline_audit.md) and the experiment log.

## Decisions (6 Dec, afternoon)

- One thorough recapture of the hostel with the new SOP on Sat 12 and Sun 13 Dec, after the Round 3 instructions arrive and the gimbal comes (Fri 11 Dec). It is the test footage for the rebuilt pipeline, the people test, the recorder app and the training-frame comparison.
- The pipeline is rebuilt from scratch after the instructions, from [pipeline_audit.md](pipeline_audit.md) and [experiments.md](experiments.md), so that the recapture runs through the new pipeline.
- A fold comes from the mapper, not the matches (job 483908): the folded run's own matches mapped again gave a clean map. Retry order for the rewrite: remap once, then match afresh.

## Finalists (survey of 5 Dec, IDs checked against each repo)

Full survey with links and screenshots: [reference/finalists_survey_5dec.md](reference/finalists_survey_5dec.md). 17 of 24 finalists identified (6 Dec: the Round 1 qualified sheet gives team names; most teams never wrote their ID in the repo). Unresolved: CodeManiacs, One Beyond, SpatialX, TESSERACTION, Zero0ne, Kirk-Innovations, teamFaah(). Atharv, Doorway, Topoloka and TM-12354C3F6F2 are not finalists (IDs outside the list).

Ranking by the judging order (reconstruction quality and scope first, then SOP and pipeline, viewer, docs), with rule risks:

| # | Team | Space | Why |
|---|---|---|---|
| 1 | mcarkade (us) | Hostel, 2 floors joined by stairs, 205 m² | Only multi-floor entry. Own pipeline, no LiDAR, tape scale, 1,560/1,560 routes. Weak: no AR yet, smearing off the filmed path. |
| 2 | Ply (TM-18D1E070E23) | 2 classrooms + corridor, 62 m² walkable | Strongest rival. Clean image, polished UI, Docker and CI, **working WebXR AR code** (two floor taps align phone and model). Risks: DJI action camera and a Leica laser scan for the office; proprietary licence. 16 fps in the survey preview. |
| 3 | Splats (TM-3D7DA1DDE3B) | 13th-floor corridor, squash court, gallery | Large, clean-looking architecture. No search, no AR; 14 fps. |
| 4 | Matrix (TM-E95444948E3) | Hallway, bedroom, kitchen area | Recognisable rooms, smeared ceiling, 9 fps in the survey. Clean place card: "6.8 m walk, about 5 s", Walk there / Fly there, Nearby. 29.12 dB reported. |
| 5 | Claudus (TM-60628EED289) | ~35 m² suite | Best guided route UX (Guide me, Jump there, turn card). Blurry up close, 79% of frames placed. |
| 6 | Tron (TM-4CA2C36D746) | Electrical switch room, ~19 m² | Very sharp but tiny. Floor band with chevrons, "nearest exit" search, spot thumbnails, WebXR AR code (unverified on a phone). |
| 7 | Sunday Wasters (TM-A06DEAC448B) | House, 6 rooms, ~111 m² | Widest connected single-floor scene, heavy hallway smearing. Click the plan to walk there; automatic room labels. Noncommercial model weights: rule risk. |
| 8 | NoGrass (TM-35E998A05A2) | Two separate hostel rooms, ~20 m² each | Tape scale, POI aliases (Main door = Exit = Entrance), "Keep right now" prompts, two-marker WebXR AR (unverified on a phone). Busy UI, 3 fps in the survey. |
| 9 | StarDust (TM-AFF7A2B2207) | Two separate hostel rooms | Sharp but small; search and routes. |
| 10 | rpk (TM-01842E9BF07) | One classroom | Clear image and strong desktop routes, but filmed on a DSLR: the rules ask for phone video. |
| 11 | Team Kaish (TM-F5DDFC6439C) | Apartment ~65 m², floor ~50 m² | Dense scenes, breaks down off path. Reconstruction by Postshot (proprietary): rule risk. |
| 12 | CheckMate (TM-44E185DB126) | Four separate rooms, ~110 m² | Escape-room game and multiplayer; hand-added walls and floor patches: rule risk. |
| 13 | 8BITS (TM-C3041549728) | Playroom | Live demo shows "Setup required", no route possible. |
| 14 | teamCookie (TM-30FE4AE51AA) | Classroom + corridor, 163 m² | Polycam LiDAR mesh: rule risk; visible holes. |
| 15 | Epic Stars (TM-829CFFAF53A) | 3-room suite | Mesh is documented as procedural CAD/BIM geometry: high rule risk. Heading-only AR arrow. |
| 16 | Palak Sharma (TM-9EDFB23FC70) | Home, one floor | Scaniverse reconstruction (commercial): rule risk; heavy smearing; walk grid fully blocked. |
| 17 | Triple Musketeer (TM-2D85427C069) | Home room | Public viewer returns 404. Polycam path: rule risk. |

AR is not unique to us: Ply, Tron and NoGrass ship WebXR AR code and Epic Stars a heading arrow, none shown working on a phone in their material. Ours must be shown working on the real hostel, both floors, on the OnePlus 15R.

What to take, and nothing more:
- **AR navigation (must).** Our own code; Ply's licence forbids copying. Android Chrome WebXR `immersive-ar` with `local-floor`, hit test and DOM overlay. Align by tapping the floor at two known places far apart (rotation and position from two points; scale checked, not assumed), with a third place as a check and a Realign button at any labelled place. Route from the existing route worker, drawn as chevrons on the real floor for the next few metres, replanned every ~0.4 m, distance and next turn on screen. Stairs: the phone's tracked height tells the floor; realign at the stair top. Test on the real hostel with the OnePlus 15R and measure drift at the far end of a corridor.
- **Guided route** that walks the visitor along the route (Claudus). We already have Jump there.
- **Small search and route touches, if they fit without clutter:** POI aliases in search (NoGrass), distance and walking time on the place card (Matrix), click the map to walk there (Sunday Wasters). Decide in the viewer phase.
- **Phone asset**: a smaller scene file for phones (Ply ships an 18 MB mobile model).
- **Hand-over**: pinned container, one entry script, stage reports, a small sample capture (Ply, StarDust, teamCookie all ship Docker files). Our Apptainer recipe is in `setup/namma.def`.
- **Mapping guards**: drop badly placed frames and register them again; checkpoint the mapper (Claudus, Ply). Decide after the Sharanga repeatability test.

## Walk-through verdicts on new finalists (Abhinav, 6 Dec)

- Matrix: ours is better.
- Tron: breaks down far less at the edges, very good image quality next to our Round 2 build, proper collision boundary; several unconnected places. Lesson: film right up to the walls, and add floor and ceiling passes.
- Sunday Wasters: same as Tron.
- NoGrass: AR does not work, viewer is basic, fine detail is good.

## Plans (6 Dec, finalised after the Round 3 instructions)

Capture SOP draft: [sop_round3_draft.md](sop_round3_draft.md). Several passes per corridor in both directions, wall, low and high passes, gimbal, ARCore poses recorded with the video.

ARCore poses in the pipeline, in order of risk (each step only if the previous one is proven on the recapture):
1. Checks: align the ARCore path to the mapped camera path and flag any frame that disagrees by more than about 0.5 m (a fold). Floor of each frame from its height. Metric scale cross-check against the tape.
2. Matching: pairs of frames close in ARCore position become candidate loop pairs (COLMAP spatial matching), which targets the corridor-turn failures.
3. Mapping: positions as pose priors in COLMAP's mapper, only if fresh runs still fold.
ARCore drifts on long walks and can lose tracking in blank corridors, so the poses are a check and a hint, never the answer.

AR navigation (Android Chrome WebXR, the OnePlus 15R):
- Session: `immersive-ar` with `local-floor`, hit test and DOM overlay. Both the phone and our model work in metres with Y up, so alignment needs only a heading and a position.
- Align: tap the floor at two numbered markers far apart (known in the model). Heading and position come from the two taps; the distance between them must match the model within about 3%. A third marker checks the fit. Realign at any marker.
- Route: the existing route worker plans from the phone's position mapped into the model. Chevrons on the floor for the next ~6 m; distance and next turn in the overlay; replan every ~0.4 m walked or when more than 1 m off the route.
- Stairs: the phone's tracked height tells the floor; realign at the stair-top marker.
- Test on the hostel, both floors, and measure drift at the far end of each corridor. Develop with the Android emulator's virtual ARCore scene, then the real phone.

Viewer features from the survey: we already have POI aliases in search, map-click waypoints, the minimap, the controls bar and distance on the place card. Add only: Guide me (auto-walk along the route, across floors), walking time next to distance, and the walking-data fixes.

Pre-finale experiments can run in the background. Siddhant's RTX 5090 laptop remains available for training. Choose the venue settings after capture on 16 Dec and start the build promptly.

Before travelling: a reference PDF like the Round 2 abstract with every feature, the pipeline, results and the Q&A bank, for the review and the pitch.

People in the captures (organizers: "The venue may have people present. If your algorithm struggles with people, you may scan during off-peak hours."). Our hostel captures had nobody in them, so the pipeline has never been tested with people. Layers, cheapest first:
1. Capture: film off-peak; keep walking when someone crosses (stopping multiplies the frames with them in); ask anyone standing in a corridor to step aside or wait; the several passes per corridor give every surface people-free views.
2. Mapping: `people.py` finds people in every frame (torchvision Mask R-CNN, COCO person, grown about 1% of the frame width) and `sfm.py --masks` keeps COLMAP's features off them. `run.py --people` runs both.
3. Training: the same masks, undistorted to the training cameras, are ignored by the loss (`train.py` already supported masks; `storeys.py` now links them per floor).
4. Leftovers the detector misses (shadows, reflections, carried bags): a robust loss that ignores pixels the model persistently fails to explain (SpotLessSplats-style), only if the people test shows them.
Navigation is unaffected (the walkable map comes from where the camera walked), and phone AR tracking tolerates passers-by.
Check on the people-free hostel frames (Sharanga job 483920, every 20th frame): unit checks pass; 9 of 296 frames got a false detection (clothes hanging in a doorway, something under the table-tennis table), at most 2.6% of a frame; 1.0 s per frame on 32 CPU cores (about 5.5 h for 20,000 frames on CPU; a GPU is far faster). The score threshold (0.5) is tuned on the people test.
Test needed: one corridor and the common room filmed twice with the SOP, once empty and once with 2 to 3 people walking both ways, one standing still about 10 s and one sitting. Compare empty, people without masks, and people with masks.

Round 3 changes: nothing seen so far ties Round 3 to the Round 2 code. The venue is new, the pipeline runs from our ZIP, and the rules on open-source, local reconstruction and original work still apply. Change what the evidence supports; keep the story continuous for the pitch.

## Testing before we travel (each with a pass mark)

1. Mapping: several fresh runs of the SOP recapture all pass the fold check, and their camera paths agree within a few cm. (The CPU runs of 6 Dec test the old capture.)
2. People: empty vs people vs people with masks on the same corridor and common room; no ghosts or holes worse than the empty run.
3. Recorder app on the OnePlus: video size and fps, pose rows match video frames, ARCore path length vs tape at each corridor end.
4. Training frames per floor: about 1,000 vs 2,000 vs all at the same steps; held-out PSNR and a side-by-side look. The winner becomes the setting.
5. Clean hand-over: the Linux ZIP from an empty cache on a machine that has never run it, end to end, timed.
6. Phone: viewer and AR on both floors and the stairs.
7. Dress rehearsal in a campus building we have not filmed, with only a rough plan, timed to the on-site window. This is the closest practice for learning a new venue quickly.

On site (16 Dec), after seeing the venue: frame rate and `--dense` for tight turns, the person-mask threshold, training frames and `--data-factor` for the machine, steps. Each is a run option, so nothing in the code changes on the day.

## Round 3 order of work

1. Before the finalist instructions: one rehearsal capture with the new SOP (single take per floor, gimbal, look back at turns, phone poses, more tape readings).
2. When the instructions arrive: implement and test everything, rerun and retrain from an empty cache, and finish the clean Linux ZIP and Bash entry point. Everything must work from outside before we travel.
3. Viewer: keyboard fix, Guide me across floors, walking-data fixes, phone UX, then WebXR AR.
4. Write the 10-minute pitch, opening with the two-floor difficulty, and rehearse the Q&A bank, including why splats smear off the filmed path.

The public Round 2 branch at `a96c9e2` is the judge-facing snapshot referenced by the abstract. The keyboard maintenance snapshot `f41d7f3` was removed from the public repo and is kept only in the local snapshot folder. Keep new Round 3 work in the private development repo while awaiting the finalist instructions. The competition lists on-site capture and processing on 16 December and the live demo and Q&A on 17 December. AR is optional bonus credit.

Sources: [public competition page](https://techfest.org/competitions/nammaspace), [organizer Q&A](reference/rules_and_organizer_answers.md), [submission rules and GPU note](reference/round2_submission_guidelines.md), [reconstruction results](STATUS.md).
