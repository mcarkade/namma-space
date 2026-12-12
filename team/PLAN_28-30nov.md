> Historical record. Use the [current plan](MASTER.md) for Round 3.

# Plan to submission, 28–30 Nov

This replaces `HANDOFF_25-27nov.md` and `capture_26nov_video.md`. The official rules are in `reference/round2_submission_guidelines.md`, `reference/round2_guidelines_email.md`, `reference/problem_statement.pdf` and `reference/round2_sample/`. Abhinav's side read all of them in full on 28 Nov. Where this plan and those files differ, the official files win.

## 1. The standard

The minimum is a submission that wins. The aim is a product that could ship to a paying customer. That applies to the capture, the model, the code, the site, the abstract and the video.

- **Code is public-facing.** Each comment says what the code does and, when it isn't obvious, why. No dates, no "on the 27 Nov video", no build numbers, no team names, no history of what was tried. That history goes on page 3 of the abstract, briefly.
- **One path, no leftovers.** Code we don't use for the submitted result is deleted: alternative mappers, photo mode, compatibility with old runs, side scripts, experiments.
- **One command reproduces the submitted model**, from raw videos plus a measurements file, with no hand-run steps between stages. We treat this as a Round 2 requirement, not only Round 3, because the rules say the abstract, code, video and demo must show the same implementation.
- **Documents read like professional documentation.** The abstract has no internal callouts, no filler headers, footers or subtitles, and no hype. Every number in it is measured, and it says how.
- **No assumed numbers in results.** Scale and floor height come from tape measurements. Image quality is tested on frames the model never trained on, taken from a separate stretch of video.

## 2. What we submit

One Drive folder, `TM-2B1D2B59B4C_mcarkade`, with the same structure and file names as the sample:

| Item | Content |
|---|---|
| `links.txt` | exactly 6 lines, `KEY=URL`, keys in the sample's order, nothing else. Without it, nothing is evaluated. |
| `Abstract_TM-2B1D2B59B4C.pdf` | at most 5 pages, following the sample's page plan (section 6 below) |
| `raw_capture/` | the unedited phone videos named `R<nn>_<floor>_<Room>`, the floor-plan photo, and `capture_log.csv` with one row per file |
| `video/walkthrough_video_TM-2B1D2B59B4C.mp4` | 3:00–5:00, narrated in our own voices |

Plus the hosted site (`https://namma-space-mcarkade.vercel.app`, Vercel) and the public GitHub repo, linked from `links.txt`.

Rules that eliminate us if broken:
- our own capture only;
- unedited videos (no trim, filter or re-encode);
- no hand-built or AI-generated geometry;
- complete rooms over multiple rooms and floors;
- the abstract, code, video and site show the same implementation, with realistic claims;
- only tools that allow commercial use, all credited.

## 3. What reading all the material settled

- **AR is not needed for Round 2.** The problem statement lists AR navigation as a "finale bonus" for extra credit, and the Round 2 email says AR cannot replace the browser walkthrough. The organizers accept WebXR. iPhone Safari does not support WebXR AR, so a Round 3 AR demo needs an Android phone with ARCore. We plan it after 30 Nov if we qualify.
- **A floor plan with tape measurements is the general method,** not a workaround. The organizers' sample SOP uses "a top-view sketch per floor with every room's length × width tape-measured", photographed and listed in `capture_log.csv`. For Round 3 they will give only a rough plan, and teams "must construct the actual floor plan" themselves. So the floor-plan step belongs in our SOP, and it also gives the scale-error row ("model vs tape measure").
- **People:** the organizers' answer allows scanning "during off-peak hours". The SOP says to film off-peak and wait for people to leave the frame.
- **Rooms:** the common room on each floor is a complete room. Two floors, each with a corridor and a common room, plus the stairwell, meet "multiple rooms and floors". Bedrooms are private and are not filmed.
- **Points of interest:**
  - room doors labelled from the corridor ("Room 214"), which matches the problem statement's office use case of finding a room without asking around;
  - the stairs and washroom entrances;
  - water coolers, fire exits and notice boards;
  - the common-room furniture.
  Human labelling of POIs is allowed (organizer answer 12).
- **What failed belongs in the abstract,** page 3, in two or three plain sentences:
  - the global mapper compressed a straight corridor, so mapping is now incremental and per floor;
  - a dark stairwell left the height between floors undetermined, so the stairs are filmed lit and the height is measured.

## 4. Team details (page 1)

All four members are 2nd-year students at Birla Institute of Technology and Science (BITS) Pilani, Hyderabad Campus.

| Member | Programme | Role |
|---|---|---|
| Abhinav Pullela (team lead) | Dual degree, M.Sc. Physics and B.E. Mechanical Engineering | to fill |
| Siddhant Singh | Dual degree, M.Sc. Physics and B.E. Mechanical Engineering | to fill |
| Naman Mittal | B.E. Civil Engineering | to fill |
| Yarnav Tanwar | B.E. Electronics and Communication Engineering | to fill |

**Siddhant: propose the roles.**

## 5. Capture (Siddhant decides the time and phone; tell Abhinav first)

**Space.** The ground and first floors of the hostel block: the corridor, the common room on each floor, and the stairwell between them. Bedrooms are not filmed.

**When.** In daylight, at an off-peak time with every corridor, common-room and stairwell light switched on. The stairwell must be clearly lit; this is the failure that sank the 27 Nov stairs. Wait for people to pass rather than filming around them.

**Phone.** Use one phone for every video. Mixed phones mean mixed lenses, and the mapper solves one camera.
- **Candidates:** the iPhone 13 or Abhinav's OnePlus 15R.
- **Pick by test:** film the same lit stairwell stretch on the OnePlus and on the iPhone at 1× and 0.5×. Compare frame placement and inspect the same visible detail in each clip. Use the winning phone and lens throughout the capture.
- **A plus for the OnePlus:** it is Android, so the same phone can run the Round 3 WebXR AR demo.
- **Settings on either phone:**
  - one fixed lens, chosen in the stairwell test;
  - 4K at 30 fps, landscape;
  - HDR video, filters, beauty and AI enhancement off;
  - exposure and focus locked by press-and-hold on a mid-grey wall. Check the lock indicator before you start.
- **OnePlus only:** stabilisation set to standard, not Ultra Steady. Ultra Steady crops and warps each frame, which breaks the camera model.
- **Files:** keep each phone's own container. Name the files `R01_GF_Corridor.MOV` or `.mp4` as the phone wrote them. Never convert or re-save.

**Files and order.**
1. One video per room, corridor or stairs, each ending 3 s through the doorway into the next.
2. Stairs: one video going up and one coming down, at about one step per second.
3. No trimming, ever. If a take goes wrong, keep it and film a new one. Every file goes in `capture_log.csv`.

**Movement.** Follow `docs/capture_sop.html`. Take one slow chest-height sweep per corner during the perimeter walk. Add a brief angled view or a short waist-height pass where floor detail is missing.

**Floor plan and measurements.** Do this before filming, with a tape of at least 5 m (or a laser distance meter). It takes 15–20 minutes.
1. **Sketch.** One A4 sheet per floor, top view: walls, corridors, rooms, doors, windows and stairs, roughly to proportion.
2. **Measure, in cm, and write each number on the sketch with a label (L1, L2, …):**
   - every room: length and width, wall to wall, at about 1 m height;
   - every corridor: width at two points, and its length between two clear features such as door frames;
   - one door width per floor, frame edge to frame edge;
   - **floor-to-floor height:** measure three vertical risers per flight, multiply their average by the number of rises, and add the flight totals. If risers vary noticeably, measure and sum each rise. Record one tread depth per flight;
   - **camera height:** floor to phone lens, with the phone held the way it is held while filming.
   This gives at least 10 lengths, like the sample.
3. **Photograph** each sheet from straight above in good light, with the whole sheet in frame. The photos go into `raw_capture/` with rows in `capture_log.csv`, as in the sample.
4. **Type** the labelled numbers in centimetres into a copy of `team/measurements_template.json` named `measurements.json` and place it beside `raw_capture/`. `pipeline/run.py --measurements measurements.json` reads it directly.

**Second-phone footage for the video.** A second person films the capturer following the SOP: the lock, the perimeter loop, a corner sweep, the stairs, and the tape measurements. This footage is the B-roll for the video and is not used in reconstruction.

**Before leaving the site,** run the on-site check on the complete route. Pass the video files explicitly so the floor-plan photos stay out of reconstruction. Confirm that the report includes checks for both ends of the stair clips and the measured floor spacing. Re-film any part it flags.

**29 Nov timing.** Do measurements, filming, the lens test and the full-route camera-placement check before training. The checks run without training. Training can start from 5:30 pm IST once the capture passes.

## 6. Pipeline (Siddhant's side builds it, Abhinav's side reviews it)

**Order.**
1. Process the new capture with the current code first, so problems in the footage show up early.
2. Once the approach is confirmed on the new footage, rewrite the pipeline as one clean path.
3. Run the final build **with the rewritten pipeline, one command**, so the submitted model comes from the submitted code.
4. Abhinav's side reviews and cleans the rewrite before the public snapshot.

**What the rewrite must do.**
- **Input:** a folder of raw videos plus `measurements.json`. Floors and stairs come from the file names.
- **Stages:** frames → poses (COLMAP, incremental, per floor, floors joined on the stairs) → scale and floor levels from `measurements.json` → training (gsplat, per floor) → walkable map → export → reports.
- **Scale and the scale-error number:**
  - Scale comes from the measured camera height. The height between floors comes from the measured floor-to-floor.
  - The tape lengths are the check: model length vs tape length for each one. The reported error never uses a length that set the scale.
- **Image quality:** PSNR, SSIM and LPIPS on a held-out stretch of each video, never frames next to training frames.
- **Reports:** written automatically by the pipeline.
  - time per stage, and the hardware;
  - frames placed;
  - scale error per length;
  - held-out quality;
  - walkcheck across both floors;
  - the pathfinding test: N/N random POI pairs reached, 0 wall crossings.
- **Delete:**
  - the global mapper and the photo mode;
  - the dark-frame equalisation, unless lit footage still needs it;
  - `table_scale.py`, `storey_scale.py`, `stairs_fix.py` and `piece_links.py`, plus anything else not on the one path;
  - old-run compatibility code;
  - every dated or story comment.
- **Tests:** each stage's own logic has a unit test. The test folder holds a short sample of the new capture, so the README steps run on it.

**Pass criteria for the final build:**
- at least 95% of frames placed, in one model whose shape matches the floor plan;
- walkcheck reaches every floor through the stairs;
- no floaters or dark patches at doorways, stairs or corridor ends, checked on renders posted to STATUS;
- scale error from the tape check is reported, whatever it is;
- the held-out quality is reported.

## 7. Viewer and site (Abhinav's side)

Abhinav's side reviews `viewer/` and rewrites any part that is not product grade.
- **Already there:** walking, the minimap, POI labels, search and routes. Their quality is not yet confirmed.
- **Measured for the results table on an ordinary laptop:** load time and FPS.
- **Deployment:** the new build is deployed to the existing Vercel site only with Abhinav's go-ahead.
- **POIs:** labelled by hand in the viewer's editor, after the final build.
- **Added on 30 Nov:**
  - **Places list.** The start and pause screens list every scene in `scenes/index.json`. Each is its own building, section or separately captured floor. The list only shows when more than one scene is published.
  - **Place links.** `?scene=<id>&poi=<id>` opens the scene with directions to that place once the visitor enters. *Copy link* in a place's details produces it, for published places only.
  - **Tests:** unit tests in `viewer/test/links.test.js`, and checked in Chrome with two scenes.
  - **Rule:** only scenes we captured ourselves are ever published. The test house is a generated fixture and never goes on the live site.

**Floor layout from Abhinav's sketch** (`team/floorplan_sketch.png`; red is a closed door, blue an open door). One straight corridor:
- **One side, in order:** 5 locked rooms, the common room (3 doors, one open), 3 locked rooms.
- **Other side, in order:** a washroom (open), 3 locked rooms, the stairs, 3 locked rooms, a washroom (open).

POI candidates per floor:
- the two washrooms;
- the stairs;
- the common room;
- each room door, by number.

**Settled (Siddhant's labelled sketches, `team/floorplan_1xx.png` and `team/floorplan_2xx.png`; machine-readable in `team/floorplan.json`):**
- Both floors share the layout. 1xx rooms with common room 07 and washrooms 6 and 10; 2xx rooms with common room 06 and washrooms 11 and 15. Room names are "VK <number>".
- We captured one side of a rectangular loop corridor, with a wall and a sharp turn at both ends. The sketches cover everything captured.
- Washrooms have a water cooler inside, at the corridor-end corner.
- 20 POIs per floor, 40 in all. Placement rules are in `floorplan.json`.

Confirmed by Abhinav: 1xx is the lower floor. The sketch is a true top view: at the top of the stairs facing the common room, the sketch's bottom end is to the left and its top end to the right.

## 8. Abstract, video, repo, Drive

- **SOP page (`docs/capture_sop.html`, the source for abstract page 2):** Siddhant's side adds the floor-plan and measurement step and the phone settings from section 5. It is written as general instructions for any building, detailed enough that a stranger gets the same capture. It must not mention a specific hostel or date.
- **Abstract:** Abhinav's side drafts it and Abhinav approves it page by page. Siddhant's side supplies the measured numbers, 3–4 frames from the raw videos, and renders.
- **Video:** the team records and edits it. The narration covers the approach and the walkthrough, with the second-phone capture clips as B-roll.
- **Public repo:** created on 30 Nov, about an hour before submitting, as one clean commit on branch `round2`.
  - **Contents:** README with setup, requirements, `pipeline/`, `viewer/`, `test/` with the sample capture, licences.
  - **Not included:** `team/`, `reports/`, `u_instinct11-findings/`, the Round 1 docs, and the old test-house scene.
  - The abstract's consistency line quotes this commit, so the order is: freeze code → public repo → hash into the abstract → PDF.
- **Drive:**
  - the folder and every file inside it set to "Anyone with the link can view";
  - every link opened in an incognito window;
  - submitted on the portal about 30 minutes before the deadline.

## 9. Remaining on 30 Nov, in order

| # | Task | Who | Done when |
|---|---|---|---|
| 1 | v5 build (`hostel29-v5`, one command, fresh work folder) finishes, about 07:30 IST | Siddhant's side | revision, `report.json`, checksums, walkcheck and scale table posted in STATUS |
| 2 | Check v5 against the same 8 views as v4, the full corridor walk, the stairs and walkcheck; choose v4 or v5 | Abhinav's side | choice and renders in STATUS |
| 3 | Floaters on the walk path: test a near-camera fade in the viewer on v4 now; if not enough, a training-side opacity penalty near cameras and a retrain (about 45 min) | viewer: Abhinav's side; training: Siddhant's side | the 4 bad v4 views (east-second, west-first, west-first-look-in, second-stair-approach) no longer smeared or dark |
| 4 | POIs on the chosen scene: Abhinav gives the names and positions, then they are placed, checked on renders and route-tested (`tools/check_routes.mjs`) | Abhinav, then Abhinav's side | N/N routes, 0 blocked samples |
| 5 | Scale table: door widths measured in the model against 96.5 and 127 cm taped | Abhinav's side | rows in the results table |
| 6 | Load time and FPS on an ordinary laptop (the RTX 4050 numbers are 144 fps and about 3.2 s) | Abhinav's side | numbers with the device named |
| 7 | Pipeline cleanup on a branch, README, test sample; review | Siddhant's side, then Abhinav's side | merged; README steps run on the sample |
| 8 | Deploy the chosen scene to the Vercel site from a clean build whose `scenes/` holds only that scene. The live site still serves the Dr Johnson house (Deep Blending) as its default scene; it must be gone, including old deployments that contain it | Abhinav's side, with Abhinav's go-ahead | live link checked in incognito; `scenes/drjohnson/` returns 404 |
| 9 | Abstract: final numbers and frames into the draft; Abhinav approves | Abhinav's side, Abhinav | PDF of at most 5 pages |
| 10 | Video: Abhinav records the walkthrough on the hosted scene and the narration; Abhinav's side edits it with the capture B-roll to Abhinav's instructions | Abhinav, then Abhinav's side | 3:00–5:00, own voices |
| 11 | Public repo: one clean commit on `round2`, made public at the last moment; hash into the abstract, then the PDF | Abhinav's side, with go-ahead | consistency line quotes the hash |
| 12 | Drive folder, `links.txt`, sharing on every file, incognito check of every link, submit on the portal about 30 minutes early | Abhinav, with go-ahead | portal confirmation |

**Needed from Abhinav, in order:**
1. **After the scene is chosen:** POI names and where each one is. That means room numbers per floor in order from the stairs, with the side of the corridor; washrooms; water coolers; fire extinguishers and exits; notice boards.
2. **Go-ahead to deploy** the chosen scene, which also removes the Dr Johnson scene from the live site.
3. **The exact deadline time** on the portal.
4. **Roles** for all four members on page 1, or approval of Siddhant's proposal.
5. **An ordinary laptop** (integrated graphics), for the load time and FPS. Open the live site with `?debug=1` and read the overlay.
6. **Abstract approval,** page by page.
7. **Video:** the screen recording of the walkthrough on the live site, the narration in your own voice, and the B-roll clips. Then the edit instructions.
8. **Go-ahead for the public repo:** a new repo with one clean commit. Name it, or approve the proposed name.
9. **Drive:** create `TM-2B1D2B59B4C_mcarkade`, upload the original phone files (Siddhant has them), set sharing on the folder and every file, and submit the link on the portal.

## 10. Open technical points

- **Number of floors.** The pipeline's internal layout (`floorN`, `stairsA-B`) already handles any number of floors. Only the file-name map in `pipeline/folders.py` (`GF`, `FF`, `SF`, `TF`) stops at 4. The cleanup must accept any floor: `GF` and `FF`, `SF`, `TF` as now, plus `<n>F` for higher floors (`4F` is floor 5) and `B<n>` for basements. Stairs remain the only connector between floors, because a lift ride has no view that ties the two floors together.
- **Single-floor buildings.** With no stairs there is no floor-to-floor height, so scale must come from the taped camera height. The README says so, and the run refuses to fall back to an assumed height.
- **Mapping.** Mapping every 2nd frame joined the second-floor corridor at the wrong size in 2 of 3 runs. Every frame worked in the diagnostic (98.9% placed, camera heights 0.8% apart). The v5 rebuild matches and maps again from scratch, so if it passes the same guard that is two clean runs out of two. If a run maps the floors at different sizes, the guard now stops it before training.
- **Floaters.** Not fixed yet by either the pipeline or the viewer. v5 keeps the same training settings on purpose, so any change shows the effect of denser mapping alone. Task 3 above is the fix.
- **Navigation and POIs.** The walkable map and the routes are automatic: the pipeline extracts the floor, and the viewer routes over it, across floors by the stairs. POI names are given by a person (organizer answer 12 allows it) and placed with the viewer's editor.

## 11. Siddhant's side: reply in STATUS with

1. the capture time and the phone chosen (after the 1-minute test);
2. Proposed roles for all four;
3. any disagreement with this plan, with the reason, before acting on it.
