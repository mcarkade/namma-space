# Namma Space: master plan for the final

The single current plan. Read it first, every session, before acting.

How to keep it: edit in place. When an item is finished and checked, delete it from its workstream and add one line to "Done" with the commit. When a fact changes, change it here and delete the old one; dated logs go in `STATUS.md`, measured results in `experiments.md`. Every fact names its source. Last full review: 10 Dec (reviewed once by a second model against the record; its corrections are in).

## 1. Goal

Win first place (₹75,000) on 17 Dec and qualify for Juspay's job consideration. The bar: every part a judge sees works on the new venue, and every part that can fail on stage has a rehearsed fallback.

## 2. Facts

**How the final is scored** (portal FAQ, `reference/01_portal_and_group.md:57–62`):

| Category | Weight |
|---|---|
| SOP execution and field capture | 20% |
| Reconstruction and visual quality | 20% |
| Web viewer and UX | 20% |
| Spatial search and path calculation | 20% |
| Pitch and technical Q&A | 20% |
| On-site AR navigation | +10% bonus |

"Desktop navigation is mandatory. AR navigation on mobile is a bonus feature (10% extra weightage in evaluation) that makes teams eligible for job consideration at Juspay." The problem statement adds: "Top performers achieving the full end-to-end pipeline with AR navigation will also be considered for full-time job opportunities at Juspay" (`reference/rules_and_organizer_answers.md:1`). Nothing was said about interviews; that is an assumption.

**Round 3** (`reference/rules_and_organizer_answers.md:27,222–246,280–288`, `reference/round2_submission_guidelines.md:132–134`, `round3_readiness.md:21–25`):
- 16 Dec: each finalist captures a new IIT Bombay venue, reconstructs the 3D twin, annotates POIs and deploys the web platform. 17 Dec: 10-minute live pitch and demo, 5-minute technical Q&A. 24 finalist teams.
- Coordinator call, 8 Dec: we capture on 16 Dec and start training after capture; the build and demo must be ready for 17 Dec.
- Hand-over: no SSH to the organizers' GPUs. One ZIP with the code and files and a bash script that unzips and runs the pipeline end to end on their GPUs. "Details are to come."
- Venue: a rough floor plan and basic rough dimensions are given; "teams must construct the actual floor plan that their model accepts as input themselves". Expect multiple floors. People may be present (off-peak filming allowed). Basic facilities at the venue.
- POI names are given on site; human labelling of POIs is allowed. WebXR AR is acceptable, no native app needed. Hosting the viewer "would be good".
- Reconstruction must resemble reality as closely as possible and be automatic (no manual 3D modelling). Results without LiDAR carry more weight. A simpler SOP gains only at equal quality. "Focus on large spaces, multiple floors and rooms."
- Rules: own capture only; original work; no commercial or non-open-source reconstruction platforms; only tools and APIs that allow commercial use, all credited (Round 2: "non-compliance = elimination", `reference/round2_submission_guidelines.md:46–51`); queries only through the portal Doubt section.
- Not known yet: the organizers' GPU type, CPU cores and time limit; ZIP format and size limit; whether their build or ours is judged; venue internet; capture slot length; presentation slot; the venue. Unknowns are the same for every team; rehearsed any-venue handling turns them into an advantage.

## 3. Our constraints

- No AI attribution in commits, PRs or documents. Nothing public and no contact with the organizers without Abhinav. No travel changes.
- Never commit photos, videos, scenes or checkpoints (releases only). Masks on people before anything is published.
- Repos stay private until the finale instructions say otherwise (Abhinav, 9 Dec); the live site stays public. Round 2 required a public repo (`round2_submission_guidelines.md:43`), so decide again when the instructions arrive.
- Sharanga: Abhinav allows any use for this project, within the shared-account rules: only `/scratch/abhisheks/abhinavpullelascratch/namma`, own `namma_*` jobs, nothing heavy on the login node, GPU jobs ≤ 12 h. GPUs are often fully booked (6–8 h waits on 9–10 Dec): queue early, never depend on it for a deadline.
- Abhinav: exam and flight on 15 Dec. Siddhant's RTX 5090 laptop comes to Mumbai.

## 4. Where we stand (10 Dec)

- **Pipeline** (`pipeline/`, `namma.sh`): phone video and a tape survey in, a web scene out. Per-floor COLMAP mapping joined through the stairs videos, tape scale from the stair rise, gsplat training per floor, walkable grid, export. Checks stop a bad map before training (fold check, ARCore motion check, placement, landing and scale gates) and retry with fresh matching. A map in more than one piece stops the build before training (exit 6) unless `--publish-anyway` (`pipeline/run.py:112–113,443–449`). One global refinement (`37f827e`); quality confirmation 2 of 4 jobs in, no loss so far. Mapping takes 100–132 min (`STATUS.md:29`); the end-to-end time with one refinement is unmeasured until job 489585 runs.
- **Viewer** (`viewer/`, live at namma-space-mcarkade.vercel.app, grid2 hostel scene, 40 places): first-person walk with collision, floor maps, POI authoring, search, A* directions across floors, Guide me, touch controls, pinch-zoom map, filmed-path tour. 44 unit tests, 83 browser checks, 1,560/1,560 hostel routes.
- **AR** (`viewer/src/ar.js`, `ar-math.js`, `ar-places.js`): WebXR in Chrome on ARCore Android phones. Align on two named places, chevrons on the floor, off-route replanning, realign. Emulator only (0–6 cm at the marks); never walked on a real phone. iOS Safari has no WebXR AR mode, so iPhones get nothing yet. No finalist was seen with AR working on a phone; Ply, Tron and NoGrass ship Android WebXR code, Epic Stars a compass heading arrow (`round3_readiness.md:117`).
- **Hand-over:** `setup/make_handover.sh` builds a 31 MB ZIP; `namma.sh` checks the machine (prints GPU, cores, disk), runs in Apptainer or Docker and resumes on rerun. Passed only the 40 s sample on Sharanga with a ready image. Full hostel run from the ZIP queued (job 489585, ZIP from `305b6b5`).
- **Capture:** SOP draft revised 9 Dec (`sop_round3_draft.md`); `takecheck.py` checks takes before leaving. ARCore recorder app built, untested on the OnePlus.
- **Known gaps:** no floor-plan input; lifts unsupported; a frame budget for a larger venue is undecided. Licences (audit 10 Dec, in progress): COLMAP's vendored SiftGPU allows only "educational, research and non-profit purposes" (`colmap/src/thirdparty/SiftGPU/LICENSE`, verified) and is compiled into our CUDA COLMAP build and used by default for SIFT extraction and matching; the baked AlexNet (LPIPS) and Mask R-CNN weights and the Flickr100K retrieval index have no verified commercial-use grant.

## 5. What first place needs, by scored category

| Category | First place looks like | Our gap |
|---|---|---|
| SOP execution and field capture (20%) | A drilled crew captures the whole venue by a printed SOP, with a visible capture log and tape survey | SOP untested; no drill yet |
| Reconstruction and visual quality (20%) | Every floor and room, sharp at walls and floors, no ghosts or dips, true to the tape | Round 2 edges and ghosting (Abhinav's 6 Dec walk-through: Tron and Sunday Wasters held up better at edges); new SOP untested |
| Web viewer and UX (20%) | Fast on a laptop and a phone, obvious without instructions, works on stage without internet | Phone performance unmeasured |
| Spatial search and path calculation (20%) | Venue POIs found by any name; routes around obstacles and across floors, with an all-pairs count to prove it | Venue acceptance report not yet automatic |
| Pitch and Q&A (20%) | Venue numbers on slides; every member answers architecture questions | Deck by the team; venue numbers on 16 Dec |
| On-site AR (+10%, Juspay) | A judge follows arrows on the venue floor to a POI, across floors, recovering from a restart | Never walked for real; no iPhone tier |

## 6. Workstreams

P0: needed to win. P1: strong advantage, after the P0s. P2: only with spare time. "Me" means Abhinav's Claude session (GPT subagents for well-scoped pieces).

### A. Capture and SOP
- P0 · Phone tests 1–3 (recorder vs stock video, pose log, gimbal) on Fri 11 Dec evening, before the recapture, because they decide how Saturday is filmed (`phone_session_13dec.md:39–89`). · team, my checks
- P0 · Hostel recapture to the SOP, Sat 12 Dec; `takecheck.py` before leaving. · team
- P0 · Timed rehearsal in a building we have not filmed, ideally with rooms and two staircases, Sun 13 Dec (`round3_readiness.md:176`). · team
- P0 · Frame budget by venue size so one attempt plus a retry fits the night of 16 Dec: frames per metre and `--map-every`/fps chosen from the recapture timings. · me
- P0 · Final SOP from the weekend: rooms joined to the corridor within the same take, floors joined by stairs (not lifts), marker protocol, crowd handling, capture time per 100 m², printed one-page card and capture log as visible artefacts on 16 Dec. · me
- P0 · Crew drill: each member can run the SOP alone. · team

### B. Reconstruction quality
- P0 · Build the recapture on the 5090 and Sharanga; pass the checks; compare against grid2 on the same viewpoints (walls, floors, doors). · me + Siddhant
- P0 · Overnight quality settings from two arms only (grid on/off or Gaussian budget), held-out views plus side-by-side renders. · me
- P0 · Path check as a warning in the build report: blocked cells and floor dips within 1 m of the filmed path. · me
- P0 · People: masked vs unmasked on a crowded take. · me
- P1 · Finish the one-refinement decision (jobs 488762–3, daily task).

### C. Floor plan, markers, lifts and separate rooms
- P0 · Marker positions from the takes: each take starts and ends standing still on a numbered marker (`capture_log.csv`); the camera at rest, corrected by the measured gimbal hold offset (camera ahead of the feet), gives the marker's position. Used as AR alignment points and as marker-to-marker length checks in the build report. · me
- P0 · Runbook rule for exit 6 (map in pieces): refilm the joining stretch if still on site, else build what was placed with `--publish-anyway` and show the rest as its own scene. · me
- P1 · `plan.json`, the floor plan our model accepts: taped markers, rooms, doors, stairs and lifts, POIs with names; POIs placed on the plan and projected into the model, then checked reachable; plan overlay on the floor map.
- P1 · Lift as a connector in routes and AR ("take the lift to SF", re-mark on exit); a floor joined only by a lift placed by its markers and the taped floor height.
- P2 · Keep every mapped piece and place each by its markers; plan editor in the viewer.

### D. Search and paths
- P0 · Venue acceptance report: all ordered POI pairs, cross-floor count, blocked samples, kept with the export; one obstacle detour and one cross-floor route ready for the pitch. · me
- P0 · Stair seams, stuck spots and return reach on the recapture. · me
- P1 · Typed connectors (stairs, lift) in directions and on the map.

### E. AR (bonus and Juspay)
- P0 · Hostel walk on the OnePlus at the weekend (`phone_session_13dec.md` test 5): align at taped marks, walk to a POI on the other floor, drift at the far end < 0.5 m, restart and recover, shiny floor, stairs. Screen recordings as stage backup. · team, my test plan
- P0 · AR on the venue build on 16 Dec, with its own time slot after deploy: marks at the venue, walk to two POIs, recordings. AR from a stage outside the scanned venue cannot align (`open_items_9dec.md:21`). · team + me
- P0 · Fix what the real walks find, nothing speculative before them. · me
- P1 · Third-point check after alignment (warn if a known third place is off by more than 0.5 m).
- P1 · Phones without WebXR AR (iPhones, older Android): camera view with a compass arrow and distance from a marked start, clearly labelled as the simpler mode.

### F. Hand-over ZIP and the organizers' run
- P0 · Full hostel build from the ZIP, timed (job 489585). · me
- P0 · Runs without internet: built image beside the ZIP (Apptainer SIF; Docker image tar), also on a USB SSD. · me
- P0 · Docker test on the 5090 from an empty folder. · me + Siddhant
- P0 · Expected build time printed at the start, from frames and cores. · me
- P1 · Dry run on another GPU type if one is free (A100, H200).

### G. Viewer and UX
- P0 · Stage without internet: `bash namma.sh --serve` on the laptop; phone pre-loaded and tested in airplane mode. · me
- P0 · Phone load time and frame rate on the OnePlus; current-floor-first loading only if slow. · me
- P1 · First-run hints (walk, search, Guide me); venue name and floor selector; POI categories and filters; place cards with a capture photo; QR link to a place or route for the judges' phones; "About this model" panel (area, floors, scale error, build time); error states (no WebGL, low memory); keyboard-only and reduced motion; service worker cache.
- P2 · Measurement tool; building hierarchy across scenes.

### H. Venue day (16 Dec)
- P0 · Runbook, hour by hour, with roles for all four: survey and markers, capture per floor, takecheck, copy, ZIP to the organizers, our 5090 build alongside, POIs, acceptance report, deploy, AR slot, venue numbers into the deck, recorded walkthrough as the last fallback. · me
- P0 · Connectivity: my session needs internet; phone hotspots with data for both laptops; SSH from Abhinav's laptop to the 5090 (Tailscale) set up before travel. · Abhinav + Siddhant
- P0 · Kit: gimbal, OnePlus, 5090 laptop and charger, power banks, tape and laser measure, floor tape, marker pen, USB SSD with the image, HDMI and USB-C cables, printed SOP cards.

### I. Pitch and preparation
- P0 · Deck, built by the team. I supply the content: architecture slide, the three reliability slides with numbers, search and path evidence, AR, the product, and the venue numbers on the night of 16 Dec. Fix the judging order in `pitch/pitch_outline.md` to the finals rubric. · team + me
- P0 · Q&A bank updated to the final build; two timed rehearsals. · team + me
- P0 · Architecture explainer for the team: every stage, why it was chosen, the algorithm behind it, trade-offs, with interview fundamentals woven in (A*, priority queues, flood fill, least squares and Levenberg–Marquardt, RANSAC, rotations and similarity transforms, matching complexity, idempotent and resumable pipelines, containers, CI, web rendering). Written after the code freeze; read on 15 Dec. · me

### J. Cleanup, licences and final rebuild
- P0 · Licences (audit in `docs/licences.md`, release actions at its end). Decided: LPIPS off in `run.py` (done; PSNR and SSIM stay); Mask R-CNN replaced by a person segmenter whose weights carry a commercial-use licence (agent running); SiftGPU and Flickr100K out if the CPU-only timing jobs 489602 (8192 features) and 489603 (4096) give a clean map inside the night budget, then one image rebuild with COLMAP `CUDA_ENABLED=OFF OPENGL_ENABLED=OFF CASPAR_ENABLED=OFF LSD_ENABLED=OFF` (gsplat keeps CUDA) and no AlexNet, Mask R-CNN or index files. Before the final ZIP: third-party notices in the ZIP and the viewer, image digest and package manifest. Open, Abhinav's call: Vercel Hobby is "personal or non-commercial use" only (move to a host whose free plan allows commercial use, or Vercel Pro); whether to ask the organizers through the portal about ARCore poses. · me
- P0 · Before the final rebuild: remove only experiment options and scripts that tests cover; retire old plans (this file replaces them); clean Sharanga `runs/speed*`, `runs/trainab_*`, `tmp/`, `handover_test/` and local `work/` (17.5 GB). Code freeze Mon 14 Dec noon, then the final ZIP from an empty folder. Deeper refactoring after 17 Dec. · me

## 7. Schedule

| Day | What |
|---|---|
| Thu 10 | This plan. Staircase letter; ZIP offline image; marker positions; frame-budget levers; licences. |
| Fri 11 | Gimbal. Phone tests 1–3 in the evening. Expected-time print; runbook draft; AR test plan. |
| Sat 12 | Hostel recapture and AR walk. Builds overnight on the 5090 and Sharanga. |
| Sun 13 | Timed rehearsal in an unfamiliar building. Build overnight. Quality comparison on the hostel build. |
| Mon 14 | Morning: POIs, acceptance report, deploy and AR at the rehearsal building. Code freeze at noon. Afternoon: final ZIP run, deck content, two rehearsals, explainer. |
| Tue 15 | Exam and flight. Read the explainer. |
| Wed 16 | Venue: capture, hand-over, build, POIs, deploy, AR slot, deck numbers. |
| Thu 17 | Pitch and Q&A. |

## 8. Risks and fallbacks

| Risk | Fallback |
|---|---|
| Map folds on the venue | Automatic retry with fresh matching; refilm the bad turn while still at the venue. |
| Map in pieces (exit 6) | Refilm the join on site; else `--publish-anyway` and the rest as its own scene. |
| Organizers' machine cannot run the ZIP | Image beside it; Docker and Apptainer paths; our 5090 build ready either way. |
| Build too slow for the night | Frame budget set before capture; retry budget in the runbook. |
| Venue internet poor | Local site on the laptop, pre-loaded phone, hotspots. |
| AR fails on the stage floor | Recordings from the weekend and the venue. |
| Live demo fails entirely | Recorded walkthrough of the venue build from the night before. |

## 9. Waiting on the finale instructions

GPU type and time limit, ZIP format and size, which build is judged, capture slot, presentation slot, repo visibility, any new deliverables. When they arrive: update section 2, then re-plan F and H.

## 10. Lessons (each with the structural fix)

- A rule found once was lost later (stairs round trip, 26 Nov then 6 Dec). Fix: `takecheck.py` refuses it; rules live in this file, not in chat.
- Defaults changed before their quality test (one refinement). Fix: "How we decide" in `experiments.md`.
- Claims stretched past the evidence (simulated ARCore check; "finale-ready ZIP" from one sample room). Fix: every claim names its denominator and source.
- Plans made from memory instead of the record: the finals rubric (5 × 20% + 10% AR) was replaced by the Round 1 list; organizer questions already answered were asked again; the organizers' ZIP run was forgotten. Fix: read sections 2 and 9 before planning; one outside review of this file after each major revision.
- Experiments on old footage beyond their value. Fix: P0 work first; experiments only when a decision depends on them.

## 11. Done

The full record with commits and numbers is `WORKLOG_since_round2.md`. Since the Round 2 submission, mostly Abhinav's side: ARCore capture app and pose check; fold, landing and scale gates; automatic retry with fresh matching; one-command hand-over and container; CI; mapping speed study (237 → 100–132 min); training-frame study; WebXR AR directions verified in an emulator; Guide me; phone UX; people masking pipeline; takecheck with naming and stairs rules; second staircase between the same floors (`StairsB` names, own folders, duplicate-take refusal, capture app and guide); finalist survey of 17 teams; live site updates; pitch and Q&A drafts.

## 12. Other documents

`STATUS.md` (dated log), `experiments.md` (measured results), `WORKLOG_since_round2.md` (what was built), `sop_round3_draft.md`, `phone_session_13dec.md`, `pitch/`, `pipeline_audit.md`. Snapshots replaced by this file: `open_items_9dec.md`, `round3_readiness.md` (plans), `PRODUCT_SCOPE.md` (gaps), `PLAN_28-30nov.md`, `FINAL_BUILD.md`.
