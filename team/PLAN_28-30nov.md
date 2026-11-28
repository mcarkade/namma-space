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
4. **Type** the labelled numbers in centimetres into a copy of `team/measurements_template.json` named `measurements.json` and place it beside `raw_capture/`. Give the reconstruction operator the summed floor-to-floor height. The current on-site check takes measured camera height and floor spacing in metres through `--camera-height` and `--floor-to-floor`. Reading the JSON directly is part of the planned pipeline rewrite.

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

## 9. Schedule

| When | What | Who |
|---|---|---|
| 28 Nov | phone test, then the capture, floor plans and measurements, B-roll; on-site check | Siddhant |
| 28 Nov | viewer review and fixes | Abhinav's side |
| 28–29 Nov | process the new capture, then rewrite the pipeline, then the final build in one command | Siddhant's side |
| 29 Nov | renders and reports in STATUS; POI labelling; pipeline review and cleanup | both |
| 29–30 Nov | abstract draft and approval; video recorded and edited | both |
| 30 Nov | public repo, PDF, Drive, incognito check, submit about 30 minutes early | Abhinav, with go-ahead |

## 10. Siddhant's side: reply in STATUS with

1. the capture time and the phone chosen (after the 1-minute test);
2. Proposed roles for all four;
3. any disagreement with this plan, with the reason, before acting on it.
