# Namma Space: master plan for the final

The single current plan. Read it first, every session, before acting. "What's the plan today?" is answered by today's block in section 7, for Abhinav, Siddhant and each of our Claude sessions.

How to keep it: edit in place. When an item is finished and checked, delete it from its workstream and add one line to "Done" with the commit. When a fact changes, change it here and delete the old one; dated logs go in `STATUS.md`, measured results in `experiments.md`. Every fact names its source. When a feature lands, also update the technical document (`docs/technical_document.html`, section 12). Last full review: 11 Dec.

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
- Finalist notice, 10 Dec (WhatsApp and email): every member fills the details form by Sun 13 Dec EOD with the Team ID exactly as on the portal (TM-2B1D2B59B4C). Presentation Thu 17 Dec: 10 min plus 5 min Q&A with the jury; time and joining details to follow. In person: the details form offered in person or online, and Abhinav chose in person; Abhinav and Siddhant both filed it. "A live demo of your reconstructed area is expected." The jury wants each of these explained in detail: (1) the capture SOP, step by step, and how difficult areas are handled; (2) 3D reconstruction: the full pipeline, the choices made and the quality of the result; (3) POIs: how they are detected, labelled and placed; (4) navigation: how the walkable map is built and routes planned; (5) scalability: how it works for a full building, campus or larger space, and what real-world deployment would take.
- Working assumptions until the organizers say otherwise (Abhinav, 11 Dec: decide by judgment, don't wait): their GPU is any NVIDIA card from compute 7.5 up, possibly with 24 GB, and the build already retries a floor at half size; one night from the hand-over to the demo, so the frame budget fits one attempt plus a retry; the ZIP stays code-only and small (31 MB), with the container image as a separate file; either their build or ours may be shown, and both come from the same ZIP and footage; no venue internet for the demo (local site, pre-loaded phone); a capture slot of about 3 h, so floors are filmed one at a time and each is complete before the next; the venue may be any building, so nothing may depend on what it has (`AGENTS.md`).

## 3. Our constraints

- No AI attribution in commits, PRs or documents. Nothing public and no contact with the organizers without Abhinav. No travel changes.
- Never commit photos, videos, scenes or checkpoints (releases only). Masks on people before anything is published.
- Repos stay private until the finale instructions say otherwise (Abhinav, 9 Dec); the live site stays public. Round 2 required a public repo (`round2_submission_guidelines.md:43`), so decide again when the instructions arrive.
- Sharanga: Abhinav allows any use for this project, within the shared-account rules: only `/scratch/abhisheks/abhinavpullelascratch/namma`, own `namma_*` jobs, nothing heavy on the login node, GPU jobs ≤ 12 h. GPUs are often fully booked (6–8 h waits on 9–10 Dec): queue early, never depend on it for a deadline.
- The team is Abhinav and Siddhant; Naman and Yarnav left (Abhinav, 11 Dec). Every plan, role and the venue runbook is for two people.
- Abhinav: exam and flight on 15 Dec. Siddhant's RTX 5090 laptop comes to Mumbai.

## 4. Where we stand (11 Dec)

- **Pipeline** (`pipeline/`, `namma.sh`): phone video and a tape survey in, a web scene out. Per-floor COLMAP mapping joined through the stairs videos, tape scale from the stair rise, gsplat training per floor, walkable grid, export. Checks stop a bad map before training (fold check, ARCore motion check, placement, landing and scale gates) and retry with fresh matching. A map in more than one piece stops the build before training (exit 6) unless `--publish-anyway` (`pipeline/run.py:112–113,443–449`). One global refinement (`37f827e`), confirmed within 0.07 dB of five (`experiments.md` 00). Mapping takes 100–132 min (`STATUS.md:29`); the end-to-end time with one refinement is unmeasured until job 489585 runs.
- **Viewer** (`viewer/`, live at namma-space-mcarkade.vercel.app, grid2 hostel scene, 40 places): first-person walk with collision, floor maps, POI authoring, search, A* directions across floors, Guide me, touch controls, pinch-zoom map, filmed-path tour, plan editor and plan overlay. 51 unit tests, 83 browser checks, 1,560/1,560 hostel routes.
- **AR** (`viewer/src/ar.js`, `ar-math.js`, `ar-places.js`): WebXR in Chrome on ARCore Android phones. Align on two named places, chevrons on the floor, off-route replanning, realign. Emulator only (0–6 cm at the marks); never walked on a real phone. iOS Safari has no WebXR AR mode, so iPhones get nothing yet. No finalist was seen with AR working on a phone; Ply, Tron and NoGrass ship Android WebXR code, Epic Stars a compass heading arrow (`round3_readiness.md:117`).
- **Hand-over:** `setup/make_handover.sh` builds a 31 MB ZIP; `namma.sh` checks the machine (prints GPU, cores, disk), runs in Apptainer or Docker and resumes on rerun. Passed only the 40 s sample on Sharanga with a ready image. Full hostel run from the ZIP running on an H200 since 11 Dec (job 489585, ZIP from `305b6b5`).
- **Capture:** SOP draft revised 9 Dec (`sop_round3_draft.md`); `takecheck.py` checks takes before leaving. ARCore recorder app built, untested on the OnePlus.
- **Places:** placed from the organizers' floor plan, fitted to the model by our markers (`pipeline/places.py`, `viewer/plan.html`; hostel results in C).
- **Known gaps:** marker positions not yet computed from takes; POI detection being built (C); lifts not yet in routes (P1); a frame budget for a larger venue is undecided. Licences decided 10 Dec (`docs/licences.md`, Decisions).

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
- P0 · Phone tests 1–3 (recorder vs stock video, pose log, gimbal) on Sun 13 Dec, first, because they decide how the recapture is filmed (`phone_session_13dec.md:39–89`). · team, my checks
- P0 · Hostel recapture to the SOP, Sun 13 Dec; `takecheck.py` before leaving. · team
- P0 · Timed rehearsal in a building we have not filmed, ideally with rooms and two staircases, day to be decided (`round3_readiness.md:176`). · team
- P0 · Frame budget by venue size so one attempt plus a retry fits the night of 16 Dec: frames per metre, `--fps`, `--map-every` and `--map-tries` chosen from the recapture timings (three attempts are ~14 h at hostel size). Waits on the recapture build. · me
- P0 · Final SOP from the weekend: rooms joined to the corridor within the same take, floors joined by stairs (not lifts), marker protocol, crowd handling, capture time per 100 m², printed one-page card and capture log as visible artefacts on 16 Dec. The card is a sequence of steps with the rules built in, clear to us and to the judges, so nobody juggles rules while filming (Abhinav, 10 Dec). Tuned from the weekend tests, and again on 16 Dec from what the organizers say. · me
- P0 · Crew drill: each member can run the SOP alone. · team

### B. Reconstruction quality
- P0 · Build the recapture on the 5090 and Sharanga; pass the checks; compare against grid2 on the same viewpoints (walls, floors, doors). · me + Siddhant
- P0 · Overnight quality settings from two arms only (grid on/off or Gaussian budget), held-out views plus side-by-side renders. · me
- P0 · Path check as a warning in the build report: blocked cells and floor dips within 1 m of the filmed path. · me
- P0 · People: masked vs unmasked on a crowded take. · me
- Done 10 Dec · One refinement stays: held-out scores within 0.07 dB (0.24 corrected) of five, for about 2 h less per mapping attempt (`experiments.md` 00).

### C. Floor plan, markers, lifts and separate rooms
- P0, first on Sun 13 (places from the plan depend on it) · Marker positions from the takes, written to the scene's `markers.json` for `places.py`. Markers are ours: numbered marks we bring, tape at spots easy to find on the plan (corridor ends, junctions, the foot of each staircase), and remove after. Each take starts and ends standing still on a numbered marker (`capture_log.csv`); the camera at rest, corrected by the measured gimbal hold offset (camera ahead of the feet), gives the marker's position. On Sat 12 also tape a printed ArUco sheet (A4, numbered) at each marker and film past it; on Sun 13 compare positions found by detecting the sheets in the frames against the stand-still method and the tape, and keep the more accurate one. Used by `places.py`, as AR alignment points, and as marker-to-marker length checks in the build report. · me
- P0 · Runbook rule for exit 6 (map in pieces): refilm the joining stretch if still on site, else build what was placed with `--publish-anyway` and show the rest as its own scene. · me
- P0, small (Abhinav asked 10 Dec) · Place names as an input: typed per floor from the organizers' list, in the survey file; the viewer lists the ones not yet placed, so none is missed. Sun–Mon, before the freeze. · me
- P0 · Places from the plan. Our choice, not a stated rule: the organizers give a rough plan and the names and allow human labelling (`reference/rules_and_organizer_answers.md`, answers 5, 9, 12). Placing names from a floor plan registered by control points is how indoor-map vendors build venue maps, it needs nothing from the venue, and it answers the jury's "detected and placed". Hand tagging on the model stays the fallback. · `plan.json`, the floor plan our model accepts, built in a plan editor from their plan; `pipeline/places.py` fits it to the model per floor (markers, else walkable-area fit) and places every named place, snapped to the walkable floor and checked reachable; plan overlay on the floor map. Spec and hostel proof: `plan_places.md`. Built 10 Dec (`pipeline/places.py`, `viewer/plan.html`, overlay and "Check" list in the place editor). Hostel, plan made in the editor from Siddhant's sketch: with two markers per floor 36/40 places at the right door, median 0.31 m (the 4 misses are a washroom and its cooler swapped at the same doorway); 40/40 with a marker at each washroom door; the plan shape alone 13/40 and flagged ambiguous. Markers were simulated from the hand tags. So the marker positions below are on the critical path, and the SOP tapes at least two markers per floor at spots easy to find on the plan. Left: real markers; a to-scale plan test (the rehearsal building's plan, Sun 13). · me
- Done 11 Dec (`1935d4d`) · Places read from the plan (the jury asks how POIs are "detected"): `pipeline/plan_read.py` reads the plan image offline with RapidOCR 3.10.1, matches the text to the names list, and **Read places from the plan** in the plan editor loads the draft; what isn't read is placed by hand. Fixtures: RapidOCR matched 49 of 78 names (Tesseract 17), no wrong matches; hostel sketches with two markers per floor put 28 of 40 at the right door from OCR alone (hand clicks 36). OCR tests rerun here and pass. Left: the organizers' real plan, and the CUDA image rebuild with RapidOCR in it (check in the Docker test).
- Done 11 Dec (`cd101cd`) · Places detected in the frames, as an option: `--detect-places` runs OWLv2 (objects) and RapidOCR (signs) on mapped frames, triangulates from two or more views, snaps to the walkable floor, and offers suggestions to accept or dismiss in the place editor. Off by default: on the hostel (120 frames, 7 min 45 s on the 4050) it found 4 of 40 places within 2 m (stairs, common rooms) and 110 unmatched suggestions, mostly unnamed doors; the hostel has no readable room plates. Turn it on only if the venue survey finds readable signs. Adds about 750 MB to the image.
- Done 11 Dec (`38bf483`) · Place marks while filming: **Mark place** (or a volume key, so possibly the gimbal button) logs the frame time in `<take>_marks.csv`; the build puts each mark at the camera's position at that moment, snapped to walkable floor, names it from the sign in that frame or the nearest fitted plan place, and sends unnamed marks to the editor with the frame as a thumbnail. Sign-named marks also act as plan markers. Hostel dry run with simulated presses (optimistic: each press at the camera position nearest the hand tag): all 40 on the right floor, typically 0.31 m from the hand tag, worst 0.50 m; plan naming got 12 right and none wrong, the rest left to a person. Not yet tested on the phone: ARCore would not record in the emulator. Test on Sat 12 with the new APK (`Deliverables/NammaCapture-marks-debug.apk`); tonight's tests use the current app.
- P1, wanted by Abhinav · Lift as a choice in routes and AR: lift places tagged on each floor form one connector; directions offer stairs or lift, re-mark on exit. A floor joined only by a lift placed by its markers and the taped floor height. After the P0s. UX bar (Abhinav, 10 Dec): the choice is one clear tap, not a settings screen; directions in plain words with the survey's floor names ("Take the lift to the Second floor"), never codes like SF. A scene without a lift shows no lift choice anywhere.
- P2 · Parts filmed apart on purpose (another wing or building): each built as its own scene in the same viewer, picked from the scene list.
- P1, Abhinav asked not to drop it · Place those separate scenes relative to each other (markers or the floor plan), so one site map and routes can span them.
- P2 · Keep every mapped piece and place each by its markers; plan editor in the viewer.

### D. Search and paths
- P0 · Venue acceptance report: all ordered POI pairs, cross-floor count, blocked samples, kept with the export; one obstacle detour and one cross-floor route ready for the pitch. · me
- P0 · Stair seams, stuck spots and return reach on the recapture. · me
- P1 · Typed connectors (stairs, lift) in directions and on the map.
- Done 10 Dec · Routes keep to the middle of corridors up to 2 m wide (wall cost reaches 1 m, was 0.5 m; 2 m L-corridor: mean distance from the wall 0.95 m, was 0.59 m); 1,560 hostel routes still all reach, same speed. Walkcheck walks each stairs take on its own stairs, so a break in one of two staircases is a build problem instead of hidden.

### E. AR (bonus and Juspay)
- P0 · Hostel walk on the OnePlus at the weekend (`phone_session_13dec.md` test 5): align at taped marks, walk to a POI on the other floor, drift at the far end < 0.5 m, restart and recover, shiny floor, stairs. Screen recordings as stage backup. · team, my test plan
- P0 · AR on the venue build on 16 Dec, with its own time slot after deploy: marks at the venue, walk to two POIs, recordings. AR from a stage outside the scanned venue cannot align (`open_items_9dec.md:21`). · team + me
- P0 · Fix what the real walks find, nothing speculative before them. · me
- P1 · Third-point check after alignment (warn if a known third place is off by more than 0.5 m).
- P1 · Phones without WebXR AR (iPhones, older Android): camera view with a compass arrow and distance from a marked start, clearly labelled as the simpler mode.

### F. Hand-over ZIP and the organizers' run
- P0 · Full hostel build from the ZIP, timed. Job 489585 (H200, ZIP from `305b6b5`): first mapping clean, 98.9% of frames placed, both floors trained, about 2 h to the end of training (stage times in `experiments.md` 02). It then crashed while scoring the merged model, so it ended with no scene; the sample run crashed at the same place. Fixed in `506d48e`. Left: job 492643 finishes that folder with the fix (nav, export, checks, their times); the final ZIP must be built from `506d48e` or later and run end to end again. Time constants: proposed mapping 220 → 100 min per 3,300-frame storey and training 40 → 25 min a floor (`experiments.md` 02); not changed yet. · me
- P0 · Runs without internet: `make_handover.sh --image` packs `namma.sif` or `namma-image.tar.gz` (`docker save namma-space | gzip`); the image already holds the index and model weights. Left: make the Docker tar on the 5090, copy both to the USB SSD. · me + Siddhant
- P0 · Docker test on the 5090 from an empty folder. · me + Siddhant
- Done 10 Dec · Expected build time printed after frames (scaled from the hostel H100 build: 5.7 h for the hostel, 13.9 h if all three mapping attempts run). Update the constants from job 489585.
- Done 10 Dec · `namma.sh` full builds end with a scene (`--publish-anyway` by default, `NAMMA_STRICT=1` to stop at the checks). Mapping is still retried; `--check` still stops. When every attempt is rejected, the last map is built, including one whose floors came out at different sizes (scaled from the tape anyway; tested on a real hostel map on Sharanga). A floor whose training fails (GPU memory, RAM, collapse) is trained once more with half the Gaussians and half-size images. `report.json` lists each. A full build still stops only for: no NVIDIA GPU or compute capability below 7.5, under 40 GB free disk, no container runtime (all checked in the first minute), a video that will not decode, or COLMAP placing nothing / no floor under the cameras. The on-site `--check` and `takecheck.py` catch the last two while we can still film.
- P0 · Our build alongside theirs: same ZIP and footage on the 5090 from the moment the hand-over is done, so a failure on their machine never leaves us with nothing. · Siddhant + me

### G. Viewer and UX
- P0 · Stage without internet: `bash namma.sh --serve` on the laptop; phone pre-loaded and tested in airplane mode. · me
- P0 · Phone load time and frame rate on the OnePlus; current-floor-first loading only if slow. · me
- P1 · First-run hints (walk, search, Guide me); venue name and floor selector; POI categories and filters; place cards with a capture photo; QR link to a place or route for the judges' phones; "About this model" panel (area, floors, scale error, build time); error states (no WebGL, low memory); keyboard-only and reduced motion; service worker cache.
- P2 · Measurement tool; building hierarchy across scenes.

### H. Venue day (16 Dec)
- Runbook rule (Abhinav, 10 Dec): on site, the videos go to Siddhant's 5090 and his Claude session runs the check and says what to refilm. So the runbook, constants and commands live in the repo, complete enough that a fresh session can follow them with no chat history.
- Done 11 Dec · Runbook for two (`team/runbook_16dec.md`, `b69c367`): survey and markers, capture per floor, both checks, plan tracing, hand-over, our 5090 build, overnight recovery, places and routes, AR, Thursday stage. Re-read it after Sunday's rehearsal and put in the timings, camera settings and marker method that passed. · me
- P0 · Connectivity: my session needs internet; phone hotspots with data for both laptops; SSH from Abhinav's laptop to the 5090 (Tailscale) set up before travel; Sharanga reached from outside campus over a phone hotspot, tested before travel (backup only: its GPUs often wait 6–8 h, so queue early). · Abhinav + Siddhant
- P0 · Kit: gimbal, OnePlus, 5090 laptop and charger, power banks, tape and laser measure, floor tape, marker pen, printed marker sheets M1–M12 (`python setup/make_markers.py`, print at 100%), USB SSD with the image, HDMI and USB-C cables, printed SOP cards.

### I. Pitch and preparation
- P0 · Deck, built by the team. I supply the content: architecture slide; how places and routes are found (POIs tagged on the model in metres, walkable grid from the filmed path and the floor, A* across floors through the stairs, Guide me and AR on the same route); the three reliability slides with numbers; search and path evidence; AR; the product. On the night of 16 Dec, update it with the venue: area, floors, frames, build time, scale error, route counts, what went wrong and how it was handled, so the Q&A answers match the venue build. · team + me
- P0 · The deck follows the jury's five topics in their order (section 2, notice of 10 Dec): SOP, reconstruction, POIs, navigation, scalability, each in depth, with the live demo of the venue build woven through rather than left to the end. 10 minutes, so each topic gets about 2. · team + me
- P0 · POIs "detected, labelled and placed": the names come from the organizers' list; places are read from their plan and detected in the frames (C); the plan, fitted to the model by our markers, places each one; it snaps to the walkable floor and is checked reachable by the acceptance report; a person confirms the few flagged. Venue numbers from 16 Dec. · me
- P0 · Scalability content: per-floor mapping joined through the stairs, floors trained in parallel, frame budget per 100 m², separate wings or buildings as scenes placed by markers (C), static hosting so any phone opens it, re-filming one floor without rebuilding the rest; what a campus deployment would take (crew-hours per floor, GPU-hours per floor, storage per floor, upkeep when rooms change). Numbers from the recapture and the venue. · me
- P0 · Q&A bank updated to the final build; two timed rehearsals. · team + me
- Format for the deck and every prep PDF (Abhinav, 10 Dec): clean and learnable like the Round 2 abstract PDF, figures and short lines, no walls of text; real implementation detail (for example the A* grid: cell size, cells across a corridor, the wall-distance cost). Strengths up front; we don't volunteer limitations. Abhinav reads and approves everything before it goes out. Every mechanism also gets a plain-language line a non-technical judge would follow (for example why mapping is retried: the matcher samples at random, so a second attempt can succeed where the first did not). Ready on the night of 16 Dec.
- P0 · Technical document kept current (section 12): the written answer to the five topics, ready if the finale asks for one and the source for the deck. Still to update: the two `DETECTION` blocks once plan reading and frame detection land, the viewer test counts (still 9 Dec), and the venue table on 16 Dec. · me, Abhinav approves
- Done 11 Dec · Technical document, first full version (`fe1e56b`): 8 A4 pages, sections for capture, reconstruction, POIs, navigation, scaling, AR, measured results, product. Cited numbers checked against `experiments.md` and the abstract.
- P0 · Architecture explainer for the team: every stage, why it was chosen, the algorithm behind it, trade-offs, with interview fundamentals woven in (A*, priority queues, flood fill, least squares and Levenberg–Marquardt, RANSAC, rotations and similarity transforms, matching complexity, idempotent and resumable pipelines, containers, CI, web rendering). Written after the code freeze; read on 15 Dec. · me

### J. Cleanup, licences and final rebuild
- P0 · Licences: decided 10 Dec (Abhinav: be lenient, COLMAP as a whole is fine, keep GPU SIFT), recorded in `docs/licences.md` "Decisions". LPIPS off in `run.py`; everything else kept with its terms stated plainly. Left: third-party notices in the ZIP and the viewer, image digest and package list, before the final ZIP. · me
- P0 · Before the final rebuild: remove only experiment options and scripts that tests cover; retire old plans (this file replaces them); clean Sharanga `runs/speed*`, `runs/trainab_*`, `tmp/`, `handover_test/` and local `work/` (17.5 GB). No early code freeze (Abhinav, 11 Dec): testing continues until we leave, Tue 15 Dec 3 pm; the final ZIP is built from an empty folder from the last commit that passed, that morning. Deeper refactoring after 17 Dec. · me

## 7. Day by day

"Me" or "Claude" is Abhinav's Claude session, which runs GPT helpers. Siddhant's Claude reads this file, `AGENTS.md` and the runbook, and helps Siddhant with his lines. Each evening, tick off what was done, move what was not, and correct the next day here.

Done on Thu 10: this plan, licences, staircase fixes, generality fixes, offline image in the ZIP, expected-time print, final builds that always end with a scene, corridor-centred routes, per-staircase walk check, places from the plan.

**Fri 11 (gimbal arrives in the evening)**
- Abhinav + Siddhant, evening: print the marker sheets (`python setup/make_markers.py markers.pdf`, at 100%; check one square measures 16.9 cm). Phone tests 1–3 on the OnePlus with the gimbal (`phone_session_13dec.md`): app against stock camera, pose log against the tape, time sync. In test 2 tape sheet M1 at cross A and M2 at cross B (10.00 m apart), so tonight's footage also tests marker detection. Measure the gimbal hold offset: stand on a cross holding the gimbal as when filming and tape the distance from the cross to the point under the phone. Copy the takes to Abhinav's laptop and tell Claude.
- Claude: three GPT helpers running (technical document; places read from the plan; places detected in the frames), each reviewed before it is relied on. Check tonight's takes as they come in and give the verdicts. Venue runbook for two people (`team/runbook_16dec.md`). Sharanga: hand-over test (job 489585) on an H200.

*Changed 11 Dec evening: the gimbal came and Siddhant has it. Sat 12 is reading the SOP; the kit, phone tests, hostel recapture, copying and phone session all move to Sun 13. Where the new-building rehearsal goes is not decided yet.*

**Sat 12**
- Abhinav + Siddhant: read the SOP draft and mark what will not work. Siddhant pushes the gimbal model to `STATUS.md`.

**Sun 13 (moved from Sat 12 and Fri 11)**
- Abhinav + Siddhant: phone tests 1–3 first (they decide how the recapture is filmed), then hostel recapture to the SOP, with the camera choice from test 1 and a marker sheet at each marker; `takecheck.py` before leaving; copy everything the same day. AR walk on the OnePlus (`phone_session_13dec.md` test 5), screen recordings.
- Siddhant, night: recapture build on the 5090; Docker image saved to the USB SSD.
- Claude: recapture build on Sharanga; marker positions from the sheets and from standing still, against the tape; frame budget from the timings; review the helpers' work.

**Rehearsal (was Sun 13; day to be decided)**
- Abhinav + Siddhant: timed rehearsal in a building we have not filmed (rooms, two staircases if possible). Photograph its fire-exit plan before filming; one films while the other tapes markers (two or more per floor, at spots on the plan) and builds `plan.json` in the plan editor. Each of us runs the SOP alone once.
- Claude: build the rehearsal footage; places from its plan, read and fitted; quality comparison against grid2; people masked against unmasked; stairs checks; final SOP card; place-name list input.

**Mon 14**
- Abhinav + Siddhant: at the rehearsal building, check the places, then AR to two of them; first timed pitch run; Q&A practice.
- Claude: fix what the weekend found; acceptance report; deck content; Q&A bank; architecture explainer; technical document updated.

**Tue 15 (Abhinav's exam; we leave at 3 pm)**
- Claude, morning: final ZIP from an empty folder from the last commit that passed; notices (Abhinav approves). Testing goes on until we leave.
- Siddhant: Docker run of the final ZIP on the 5090 from an empty folder.
- Abhinav + Siddhant, before leaving: Tailscale SSH from Abhinav's laptop to the 5090; Sharanga reached from a phone hotspot; kit packed (section H). Read the architecture explainer on the way.

**Wed 16, venue:** follow `team/runbook_16dec.md`. **Thu 17:** pitch and Q&A.

**After the P0s:** lift choice, placing separate scenes, typed connectors. **Daily 09:00:** Sharanga check, job 489585 stage timings against the time constants (scheduled).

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

## 9. When the finale instructions arrive

We work to the assumptions in section 2 and wait on nothing. When details arrive (GPU, time limit, ZIP rules, capture slot, presentation time, repo visibility, new deliverables), replace the matching assumption in section 2, then re-plan F and H.

## 10. Lessons (each with the structural fix)

- A rule found once was lost later (stairs round trip, 26 Nov then 6 Dec). Fix: `takecheck.py` refuses it; rules live in this file, not in chat.
- Defaults changed before their quality test (one refinement). Fix: "How we decide" in `experiments.md`.
- Claims stretched past the evidence (simulated ARCore check; "finale-ready ZIP" from one sample room). Fix: every claim names its denominator and source.
- Plans made from memory instead of the record: the finals rubric (5 × 20% + 10% AR) was replaced by the Round 1 list; organizer questions already answered were asked again; the organizers' ZIP run was forgotten. Fix: read sections 2 and 9 before planning; one outside review of this file after each major revision.
- Gates designed for our own tests were left on for the organizers' run: a failed check would have stopped the venue build with nothing to show, when the footage can no longer be filmed again (caught by Abhinav, 10 Dec; floors at different sizes still stopped it until the second fix the same day). Fix: on site `--check` finds what to refilm; after the hand-over a full build degrades and never stops (`run.py`, `test_map_retry.py`, `AGENTS.md` rule 1).
- Experiments on old footage beyond their value. Fix: P0 work first; experiments only when a decision depends on them.
- Facts stated without checking and corrections applied too far (11 Dec): a video-call pitch though the rules say on site; four people after two had left; the H200 called blocked from a day-old check; signs dropped instead of made optional; the jury's "detected" read as "placed". Fix: check the record or a fresh reading before stating a fact; apply the reason behind a correction, not its opposite; where a fact is unknown, state an assumption (section 2) and carry on.

## 11. Done

The full record with commits and numbers is `WORKLOG_since_round2.md`. Since the Round 2 submission, mostly Abhinav's side: ARCore capture app and pose check; fold, landing and scale gates; automatic retry with fresh matching; one-command hand-over and container; CI; mapping speed study (237 → 100–132 min); training-frame study; WebXR AR directions verified in an emulator; Guide me; phone UX; people masking pipeline; takecheck with naming and stairs rules; second staircase between the same floors (`StairsB` names, own folders, duplicate-take refusal, capture app and guide); finalist survey of 17 teams; live site updates; pitch and Q&A drafts.

## 12. Other documents

`docs/technical_document.html` is the formal technical document for the final: the Round 2 abstract brought up to date, structured by the jury's five topics, with a venue-results table filled on 16 Dec. Keep it current: update it whenever a feature lands or a result is measured; the PDF goes to `../Deliverables/Namma Space Technical Document.pdf`; Abhinav approves before it goes anywhere. `team/runbook_16dec.md` is the venue-day runbook.

`STATUS.md` (dated log), `experiments.md` (measured results), `WORKLOG_since_round2.md` (what was built), `sop_round3_draft.md`, `phone_session_13dec.md`, `pitch/`, `pipeline_audit.md`. Snapshots replaced by this file: `open_items_9dec.md`, `round3_readiness.md` (plans), `PRODUCT_SCOPE.md` (gaps), `PLAN_28-30nov.md`, `FINAL_BUILD.md`.
