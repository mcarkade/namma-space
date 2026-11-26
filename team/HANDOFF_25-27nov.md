# Handoff: Siddhant's laptop runs Namma Space until 27 Nov

Written 24 Nov by Abhinav's side. Read this after `team/CONTEXT.md` and `team/STATUS.md`.

## 26 Nov update: the official submission format is out, so read this first

The organizers sent the Round 2 submission guidelines and a sample folder: `team/reference/round2_submission_guidelines.md`, with the sample files in `team/reference/round2_sample/`. Anything that misses a "mandatory" item is not evaluated. Where this update disagrees with the steps below, this update wins.

1. **Raw capture videos are mandatory**, and photos alone don't count. They must be unedited files straight from the phone, one per room, corridor or staircase, named `R<nn>_<floor>_<Room>.mp4` (for example `R01_GF_Corridor.mp4`, `R05_FF_Room214.mp4`, `R04_Stairs_GF-FF.mp4`). Each file needs one row in `raw_capture/capture_log.csv`, with the sample's exact columns.
   - If the 25 Nov capture was filmed part by part, name and log those clips.
   - If not, film now: one unedited clip per room, corridor and flight, showing the photo capture being done by the SOP on the phone. The team lives there, so this costs about an hour.
   - Put the photos in the same folder as one zip per part (for example `R01_GF_Corridor_photos.zip`), each with its own row in `capture_log.csv` (`resolution_fps` = `photo`, `duration` = `n/a`).
   - Release: `clips-25nov`, plus `capture_log.csv` committed under `reports/`.
2. **The abstract follows the sample's page plan:** one page each for (1) overview, architecture and data, (2) SOP, (3) pipeline, POIs and navigation, (4) results, limits and tools, (5) own contribution.
   - Restructure `docs/abstract.html` to match. The SOP gets **one page**, not two, so the long version stays in `docs/capture_sop.html` and goes in the repo.
   - Page 1 must start with a team details table: for **every member**, their full name, college, current year and programme, and role, with the lead marked. Abhinav has to supply these, so it is an open question in `STATUS.md`. Leave a clearly marked gap until then.
   - Page 2 needs **3–4 thumbnails taken from our raw videos**.
   - Page 4 needs:
     - every number with how it was measured;
     - load time and FPS on a normal laptop;
     - the scale error against the tape;
     - a pathfinding test result, for example routes between all POI pairs on `hostel2-storeys`: how many arrive and how many cross a wall. Write it as a scripted test, run it, and keep its output in `reports/`.
   - Page 5 needs the own-contribution table, plus the line "This abstract, the walkthrough video and the live web app all correspond to repo branch `round2`, commit `xxxxxxx`." Abhinav fills the commit on 28 Nov.
   - The PDF is named `Abstract_TM-2B1D2B59B4C.pdf`.
3. **The video** is `walkthrough_video_TM-2B1D2B59B4C.mp4`, from 3:00 to 5:00 long. Besides the approach, it must show on screen:
   - the SOP being followed on the phone (the raw clips);
   - the **live URL** in the browser;
   - the walkthrough across all rooms and both floors;
   - the minimap position;
   - clicking a POI to show its label;
   - search;
   - the route around obstacles.

   Fit the narration script (step 8) to this list.
4. **The repo must be public at submission**, with the link pointing at the Round 2 branch. It also needs:
   - a README with setup steps;
   - a dependency file;
   - sample data in `test/`;
   - credits;
   - no keys.

   Abhinav makes the clean snapshot repo public on 28 Nov instead of after 30 Nov. Check now that nothing in the tree we ship is private: keys, personal paths, phone numbers, emails.
5. **Results come on 3 Dec.** We still submit on 28 Nov.

From now until the evening of 27 Nov, Abhinav's Claude is offline (out of usage). Siddhant's laptop and Claude do all of the remaining Round 2 work, including the parts Abhinav's side owned before (`viewer/`, `docs/`, `README.md`). Abhinav is still reachable by phone for decisions. On 28 Nov Abhinav's side comes back, reviews everything, deploys and submits.

## What changes and what doesn't

- **Ownership:** until 27 Nov evening, Siddhant's side may edit every file in the repo. Keep `team/STATUS.md` up to date: Abhinav reads only that file and this one on 28 Nov.
- **Unchanged rules** (from `team/README.md`):
  - No AI attribution in commits or files.
  - Nothing public without Abhinav saying yes: no deploys, no public links, no making a repo public. A yes by phone counts; write it in `STATUS.md` with the time.
  - Never commit photos, videos, scenes or checkpoints. Share them as release assets.
  - Every number in a document comes from a file in `reports/`.
  - Dr Johnson appears nowhere: not in the site, docs, video or new reports.
  - Write plainly, briefly and concretely.
- **Commits:** push small commits often. If the laptop dies on 27 Nov, the repo is what Abhinav works from.

## Order of work

Do these in order. If time runs short, cut from the bottom of the list, not the top: a good scene plus the SOP plus a narrated video is the minimum that qualifies. Missing narration means elimination.

### 1. Capture, 25 Nov

Follow `team/capture_25nov.md` and `docs/capture_sop.html`. These parts can't be redone later, so don't skip them:

- **Tape measurements**, written into the table at the bottom of `STATUS.md`:
  - camera height (lens to floor, holding the phone as for every photo);
  - one corridor length;
  - one room's length and width;
  - one door width;
  - the number of steps between floors and the height of one step.

  The camera height sets the scale of the whole model.
- **Raw capture clips** filmed on the second phone, as listed in `capture_25nov.md`, kept unedited. The organizers require raw capture video. Upload them as release `clips-25nov`.
- **Photos** as release `photos-hostel2`, one zip per folder, with `SHA256SUMS.txt`.
- **Photo of the route sketch** (goes in the SOP).
- **Optional, but strong evidence for the SOP:** a second person captures one room from the SOP alone.
- **Time:** write down the total capture time and the photo count per folder.

### 2. Build `hostel2`, 25–26 Nov

1. Run the pipeline with the measured height:

   ```
   python pipeline/run.py --images <folder> --id hostel2 --camera-height <metres from tape>
   ```

   Use the same folder rules, global mapper and per-storey training (1.5M Gaussians, 30k steps) as `hostel`.
2. **Nav:** the stair-pit fill, the false-corridor-floor fix and `walkcheck.mjs` are already done (`a8d3e87`). Run `node pipeline/walkcheck.mjs <scene folder>` on both exports and put the stuck-spot numbers in the report.
3. **Export** as for `scenes-hostel-v2`:
   - `hostel2` is the joint model;
   - `hostel2-storeys` comes from `export.py --storey-splats` and is the one we ship.

   Keep each `.spz` under 100 MB; the total should stay near 50 MB (v2 storeys were 23.9 + 25.5 MB).
4. **Report** in `reports/2026-11-hostel2/report.md`, in the same shape as `reports/2026-11-hostel/report.md`:
   - photos placed per folder;
   - storey heights;
   - held-out PSNR/SSIM/LPIPS per storey;
   - GPU minutes per stage;
   - the walk pictures;
   - the tape comparison table below.
5. **Release** `scenes-hostel2-v1`.

**Done when** (from `team/round2_plan.md`, section 3):

| Check | Target |
|---|---|
| Photos placed | at least 95% in every folder, one model |
| Floor-to-floor height | within 5% of the tape (steps × step height) |
| Corridor length, door width | within 3% of the tape |
| Held-out PSNR, each storey | at least 24 |
| Walkable map | every doorway open, stairs connect, no false floors |

**Gate, 26 Nov night:** if `hostel2` misses these targets, ship the better of `hostel2` and `hostel` (v1). Don't start a third capture after 26 Nov.

**Fallbacks:**
- If the floors fold or the height is more than 5% off, use the per-floor models joined at the stairs (13 Nov method).
- If that fails too, use two correct floors joined by a stair portal, and say so honestly in the abstract.

### 3. Test `hostel2` in the viewer, 26 Nov

This is the check Abhinav's side would have done. Unzip `hostel2-storeys` into `viewer/public/scenes/` (gitignored), then:

```
cd viewer && npm install
npm test                                   # 30+ unit tests must pass
npm run dev                                # then open http://127.0.0.1:5173/?scene=hostel2-storeys&debug=1
```

Walk it by hand, and write what you find in `STATUS.md`:

- **Every room:** into each room and out again; along each corridor end to end; up and down every flight of stairs.
  - No spot where the walker sticks.
  - The floor label changes once going up and once going down: near the upper floor going up, near the lower floor going down.
  - When the storey model swaps on the stairs, there's no black frame and no gap. The debug line shows "storey splat N".
- **Looks:** stand at about 12 fixed spots (room centres, corridor ends, stair foot and top). Note floaters, smeared walls and holes. Screenshots of these go in the video and the PDF.
- **Routes:** use Search (`/`) and Directions to a far room on the other floor. The cyan line must go up the stairs, never through walls, and the walker must be able to follow it.
- **Speed:** frame rate shown with `?debug=1` at 1080p, time to first view, and total download in MB. If you can, also try an ordinary laptop with integrated graphics. Targets: at least 30 fps at 1080p on a 6 GB laptop GPU, first view within 15 s.
  - `viewer/tools/perf.mjs` does this in Chrome. Its `require` path points at Abhinav's machine: change it to wherever Playwright is installed (`npm i -D playwright` in `viewer/` is fine; don't commit the path change).

**If something is wrong in the viewer:**
- The code map is in `viewer/README.md` (Layout).
- Movement rules are in `src/nav.js`, tested in `test/nav.test.js`.
- When you fix a stuck spot, cut the real nav patch around it into a test, the way the `STAIR_FOOT` test in `test/nav.test.js` does. Run `npm test` and `node tools/e2e.mjs http://127.0.0.1:5173/ --headless` before committing.

### 4. Places (POIs), 26 Nov

- **What to tag:** every room you captured, by its number or name; the common rooms; washrooms; both stairs; the entrance; and a few single items (notice board, table-tennis table, water cooler, fire extinguisher). Categories are `room`, `zone`, `item` and `facility`. Add aliases people would search for, such as "TT room" or "loo".
- **How to tag:** press **T** in the viewer. Use **Paste names** for the list, then walk to each place and place it. Export `pois.json` into the scene folder.
- **Where it goes:** commit a copy as `reports/2026-11-hostel2/pois.json` (scene folders are not in git), and include it in the scene release.
- **Check:** search finds each one; Directions reaches each one from the spawn point.

### 5. The SOP for the submission, 26 Nov

The organizers judge the SOP on whether different people following it get the same capture. They ask for:
- device, settings and lighting;
- movement, angles, distance and sequence;
- how every corner is covered;
- real capture examples and raw videos.

`docs/capture_sop.html` (v2) already has the rules. Turn it into the final version, about 2 of the 5 pages:

- **Our real numbers from 25 Nov:**
  - camera height;
  - total time and photos per folder;
  - photos per room and per doorway;
  - the `--check` result.

  Replace the "to be replaced by our measured time" line.
- **Real example pictures**, small, with one-line captions:
  - one good shot;
  - three bad ones: blurred, too close or a blank wall, and the wrong lens;
  - one corner covered from three places;
  - one stair step;
  - the route sketch photo;
  - one frame from the raw clips.
- **A walked-path diagram** of one room: the two loops, the corner stops and the doorway. An SVG in `docs/fig/` like the existing ones is fine.
- **Where the raw clips are:** a line saying the raw capture clips are in the submission folder, with the folder name.
- **A floor plan sentence**, because the guidelines mention floor plans: "We use no 2D floor plan; the sketch only plans the route."
- **Repeatability:** if a second person captured a room, put both results side by side (photos placed, PSNR). If not, leave the claim out; don't write anything you didn't measure.

### 6. The abstract and the one PDF (at most 5 pages), 26–27 Nov

`docs/abstract.html` is the Round 1 abstract and is built around Dr Johnson. Rewrite it for Round 2 around the hostel; the SOP from step 5 becomes its SOP part. One PDF, at most 5 pages: about 2 pages of SOP and about 3 of everything else:

- **Opening:** the team line (keep it exactly as in the Round 1 abstract), the live link and what the system does now: capture → reconstruction → walkthrough → POIs, search and routes.
- **Architecture and pipeline:** update the stage table for folders, floor-aware matching, per-storey training and storey swap in the viewer. Keep the "what our first captures taught us" idea, short.
- **Viewer:** walking, the maps, POIs with the editor, search, routes, and the storey swap. The route method in one line: A* on the 5 cm layered grid with the walking step limits, kept away from walls, straightened by line of sight.
- **Results from `reports/` only:**
  - photos placed;
  - floor-to-floor height and corridor length against the tape;
  - held-out PSNR per storey (storey models against the joint model);
  - fps, download size and first-view time;
  - GPU minutes per stage on the RTX 5090.
- **No paid APIs:** "Everything runs locally on open-source software; we use no paid API or cloud service." State the GPU minutes instead of a cost analysis.
- **Limits, honestly:** for example, one building, scale from the hand-held camera height, small false-floor patches if any remain, and a heavy scene on weak GPUs.
- **Credits:** the licence table (step 7) and a list of what is our own work.

**Making the PDF:** print the HTML from Chrome, then check the page count:

```
chrome --headless --no-pdf-header-footer --print-to-pdf=Namma_Space_Round2.pdf file:///path/to/docs/abstract.html
pdfinfo Namma_Space_Round2.pdf | grep Pages     # must be 5 or fewer
```

Also rewrite `docs/proof_of_concept.html` for the hostel:
- the controls, now including M, T, `/`, E and Clear;
- four screenshots: walking, a POI card, search, and a route across floors.

Also rewrite `README.md` around the hostel and add a "Credits and licences" section.

### 7. Licence table, 26 Nov

Every tool we ship or run, with its version, its licence and whether it allows commercial use. Check each one against its own LICENSE file, not memory. The likely list, all to be verified:

| Tool | Expected licence | Note |
|---|---|---|
| COLMAP 4.2.1 / pycolmap | BSD-3-Clause | |
| gsplat 1.5.3 | Apache-2.0 | |
| PyTorch 2.8, torchvision | BSD-3-Clause | |
| torchmetrics (LPIPS) | Apache-2.0 | check the licence of the LPIPS network weights |
| NumPy, SciPy | BSD-3-Clause | |
| OpenCV (opencv-python) | Apache-2.0 | |
| Pillow | MIT-CMU (HPND) | |
| pillow-heif | BSD-3-Clause | bundles libheif (LGPL) and possibly x265 (GPL); still allowed commercially, but say so |
| imageio, plyfile, rich, jaxtyping, ninja | various permissive | check each |
| three.js | MIT | |
| Spark (`@sparkjsdev/spark`) | MIT | |
| Vite | MIT | build only |
| Playwright | Apache-2.0 | tests only |
| SPZ format | MIT (Niantic) | our `pipeline/spz.mjs` is our own writer |
| Vercel | hosting service, free tier | check its terms allow this use |

Use only what we actually use: `requirements.txt`, `setup/ubuntu.sh`, `viewer/package.json`. Remove anything we don't use, and add anything missing (CUDA toolkit, ffmpeg if `frames.py` calls it).

### 8. Narration script and video, 27 Nov

- **Script:** 3 to 5 minutes, in `docs/narration.md`. The order:
  1. the space and the goal (15 s);
  2. the capture as filmed, from the raw clips (45 s);
  3. the pipeline with its real intermediate pictures (camera model, storey split, nav map) (60 s);
  4. walking both floors and the stairs (45 s);
  5. tagging a POI, search, and a route across floors (45 s);
  6. the numbers and the limits (20 s).

  The video must cover both the technical approach and the walkthrough. Write it the way people talk, with short sentences.
- **Recording:**
  - Record the walkthrough from the exact build that will be deployed: `npm run build && npm run preview`, at 1080p, with OBS or the Windows Game Bar.
  - Abhinav and Siddhant record the narration together, on a phone in a quiet room. No AI voice: that means elimination.
- **Editing:** cut it to the script and export 1080p MP4. Upload it as release `video-round2-v1`, not to YouTube or Drive; Abhinav does that on 28 Nov.

### 9. Before you stop on 27 Nov

Write a "Ready for 28 Nov" section at the top of `STATUS.md`:

- the scene id and release to deploy;
- the PDF file and its page count;
- the video release;
- the photos and clips releases;
- what passed, what failed and what was not checked;
- open questions for Abhinav.

Also build the site:

```
cd viewer && npm run build
```

`viewer/public/scenes/index.json` must list only the scene we ship, `hostel2-storeys` (named "Hostel, two floors"). Take `test-house` out of it. Zip `dist/` as release `site-round2-v1`. Don't deploy it.

## What Abhinav's side does on 28 Nov

1. Review the scene, PDF and video.
2. Deploy `site-round2-v1` to the live site.
3. Make a clean snapshot repo: one commit, no `team/reference/`, no `u_instinct11-findings/`. It stays private until after 30 Nov.
4. Prepare the Drive folder (PDF, PoC page, video, code, raw photos, raw clips) and a copy in `Deliverables/Round2/`.
5. Check every link in incognito, then submit.

If you finish early, prepare for steps 2 and 4: write down the exact files for the Drive folder in `STATUS.md`. Don't do the public steps.
