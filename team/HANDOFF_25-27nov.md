> Historical record. Use the [current plan](MASTER.md) for Round 3.

# Handoff: Siddhant's laptop runs Namma Space until submission

Rewritten 26 Nov by Abhinav's side. This replaces the 24 Nov version.

Siddhant's laptop and Claude do the work; Abhinav's side reviews and submits. Siddhant's side may edit every file. Keep `team/STATUS.md` short and current.

**Submission:** 30 Nov, about 30 minutes before the deadline. The official format is in `team/reference/round2_submission_guidelines.md`, and the sample folder is in `team/reference/round2_sample/`. Follow it exactly.

**Keep it simple.** Build only what the submission needs. Don't add new features, extra reports, side experiments or long status entries. If a step isn't on this page, ask before doing it.

## What we hand in

```
TM-2B1D2B59B4C_mcarkade/
  links.txt                                6 keys, as in the sample
  Abstract_TM-2B1D2B59B4C.pdf              5 pages
  raw_capture/  R01_GF_Corridor.mp4 ...    unedited phone videos + capture_log.csv
  video/        walkthrough_video_TM-2B1D2B59B4C.mp4   3:00 to 5:00, our own voice
```

The site is hosted (Vercel), and the repo is public at submission.

## Steps

### 1. Capture by video (the capture hasn't happened yet)

Tonight's step-by-step plan, taken from the organizers' sample: `team/capture_26nov_video.md`.

The organizers require raw capture videos. So we capture **by video**: the raw videos are then the data itself, and the SOP, the raw capture folder and the pipeline input are all the same thing. `frames.py` already takes videos and keeps the sharpest frame in each time window. We train at 1920 px anyway, so 4K video loses nothing against 12 MP photos.

1. **Test first, today, one room (about 30 min).**
   - Film one room by the video rules below and run the pipeline on it.
   - Go on if at least 95% of frames are placed and held-out PSNR is about 23 or better (the photo captures reached 23–26).
   - If it fails, capture by photos as before and film every part with the second phone for `raw_capture/`.
2. **Video rules.** Keep the photo SOP's rules, replacing "stop, shoot, step" with slow, steady movement:
   - 0.5x lens, landscape, 4K 30 fps;
   - exposure and focus locked; HDR video, Action mode, Cinematic mode and filters off;
   - camera held at a measured height;
   - walk about 0.3 m/s and turn no faster than about 30° per second;
   - the same room loops, corners, doorways, corridors both ways, and stairs both ways as in `docs/capture_sop.html`.
3. **Files.** Make one video per room, corridor or flight of stairs, named as in the sample: `R01_GF_Corridor.mp4`, `R02_GF_Room101.mp4`, `R05_Stairs_GF-FF.mp4`, `R06_FF_Corridor.mp4`, and so on. Each video starts by walking through the doorway it connects to. Fill in one row per file in `capture_log.csv`, with the sample's columns.
4. **Pipeline change.** In `frames.py`, folders currently come from photo subfolders. Make each video's frames take a folder from its name (GF / FF / Stairs) so the floor-aware matching works unchanged. This is a small change: don't redesign anything.
5. **Space.** Both floors: the corridors, the common rooms, at least two ordinary rooms per floor, and the stairs both ways.
6. **Two numbers.** The camera height (the pipeline scales the model from it) and one door width (to check the scale for the results table). Any tape or ruler works; nothing else is measured.

### 2. Build

- Run the pipeline with the measured `--camera-height` and export `hostel2-storeys` (`export.py --storey-splats`). Run `walkcheck.mjs` on it.
- If this capture comes out worse than `hostel-storeys` v3, ship v3 and say so honestly.
- Release it as `scenes-hostel2-v1`, and the raw videos as `raw-capture-v1`.

### 3. Viewer

- **POIs:** tag every room, the stairs, the washrooms and a few items with the editor (**T**), then export `pois.json`.
- **Walk check:** walk it once end to end, both floors.
- **Measure:**
  - frame rate and load time on one ordinary laptop;
  - a scripted route test between all POI pairs (how many arrive, and how many cross a wall), with the output kept in `reports/`.
- **Build:** `npm run build` with `index.json` listing only the shipped scene.

### 4. Abstract (5 pages)

- **Content:** the sample's page plan, one page each:
  1. team, summary, architecture, data;
  2. SOP;
  3. pipeline, POIs, navigation;
  4. results, limits, tools and licences;
  5. own contribution and the consistency line (branch and commit).
- **Style:** a professional technical paper. Use the official problem statement (`team/reference/problem_statement.pdf`) as the reference for look and tone: clean sections, real figures with short captions, and tables.
  - No yellow boxes, callouts, side notes, subtitles under headings or filler.
  - Figures are real: frames from our raw videos, renders, the walkable map, a route screenshot, and one clean architecture diagram drawn as an SVG. No AI-generated or clip-art illustrations.
- **Team details for page 1:** Siddhant's Claude asks Siddhant to collect each member's name, college, current year and programme, and role (Abhinav is the lead). It writes them into `STATUS.md` under "Team details" and pushes.
- **Making the PDF:** start from Siddhant's current draft in `docs/abstract.html`. Print it from Chrome, and check it is 5 pages or fewer.

### 5. README

Setup steps, the dependency files (`requirements.txt`, `viewer/package.json`), the sample data in `test/`, and credits (`docs/licences.md`). No keys.

### 6. Video (3:00 to 5:00)

- **Script:** in `docs/narration.md`, plain spoken sentences, written the way we talk.
- **What it shows:** the capture being done on the phone, the pipeline with real pictures, the tools and our own part. Then the live URL in the browser: walking all rooms and both floors, the minimap, clicking a POI, search, and the route.
- **Style:** professional. No AI voice, no stock music, no flashy transitions, no captions that repeat the narration.
- **Recording:** Abhinav and Siddhant narrate. Record the screen from the deployed build.

### 7. Hand back

At the top of `STATUS.md`, list:
- the scene release;
- the PDF;
- the video;
- the raw capture release;
- the site build;
- what wasn't done.

Don't deploy or make anything public: Abhinav's side does that at submission.
