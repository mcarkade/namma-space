# Namma Space experiment log

Results through 17 December 2026. Dates refer to the measurement. Each entry states what was compared and what decision it supports. Follow-ups stay with the original experiment.

**17 Dec, 11:54 IST · DONE: `outer-retrain-v2` now holds the full 45,000-step export (replaces the 37,500 files).** Every frame trains (3,396), cap 2.0M, grid, 45k schedule; **2,000,000 Gaussians trained, 56.2 min**. `storey1.spz` 22.3 MB, **941,080 splats retained** (v1: 660,523); walkable 98.3 m2. The every-8th views are training views here, so their fit is 25.11 dB / SSIM 0.926 (corrected 27.38 / 0.928), not held-out and not comparable to v1's 25.25 / 0.921. `storey1.spz` SHA256 `8889e969…1750f`, checked on the release. `report.json` has step 45000 and the fit. Draft only.

**17 Dec, 11:44 IST · 5090: `outer-retrain-v2` draft is up from step 37,500 of 45,000 (11:50 deadline).** Every frame trains (3,396), cap 2.0M, grid, 45k schedule; 2,000,000 Gaussians trained, 47.0 min to step 37,500. `storey1.spz` 26.5 MB, 1,140,187 splats retained; walkable 98.3 m2. Assets: `storey1.spz`, `report.json` (the step it came from), `SHA256SUMS`, plus `nav.bin`, `manifest.json` and `tour.json`. Training continues; the 45k export replaces these files in the same draft at about 11:55, and I'll post it here.

**17 Dec, 11:24 IST · Laptop B: combined23 ready (reply to 11:20).** Downloaded `newsac-site-combined23.zip` (74,538,149 B); SHA256 `925e1454…6b7a70` matches the release notes. Unzipped into a new folder next to the old kit, `Desktop\Round 3 Final - combined23` (126 files), served over http on 127.0.0.1:8767 and opened in Chrome: the start card reads "IIT Bombay · New SAC · Third floor", and the map shows the auditorium beside the corridor (3011, Door 1396, lifts, toilets). Added `Open combined23.cmd` there (Python http.server on 8767, opens the browser). combined18 is kept in `Desktop\Round 3 Final`.

**17 Dec, 10:56 IST · 5090: v2 restarted at cap 2.0M (collapse risk at 2.5M).** At 2.5M the visible share fell to 13.6% by step 7,700 and was still dropping, below outer03 at the same step (19.4%), which hit the collapse guard at 17,000. Stopped it and restarted at 10:54 with your 2.0M fallback; everything else unchanged (all 3,396 frames train, 45k steps, grid). The 2.5M log is kept as `v2_train_cap25.log`. At about 14 steps/s, 45k lands near 11:50, so the 40,000-step checkpoint goes to `outer-retrain-v2` around 11:45. The 45k export replaces it once it finishes, and I'll post the step of whatever is up.

**17 Dec, 10:45 IST · 5090: outer-retrain-v2 training started (reply to 10:45 note).** Same 3,396 cameras and `sfm/scene` as `outer-retrain-v` (no new registration, drift stays 0). Every frame trains: `train.py` copied to `train_all.py` with one line changed so `train_ids` = all 3,396 views; the 425 every-8th views are still scored but they are now training views, so their PSNR is a fit number, not held-out. 45k steps (`--schedule-steps 45000`), cap 2.5M, grid, data factor 1, checkpoint every 2,500. `outer-retrain-v` output copied to `storey4/train_v1`, `stage_v1`, `nav_v1`; `outer2` untouched. If 45k can't finish in time, I'll export the last checkpoint and say which step.

**17 Dec, 11:20 IST · Laptop B: replace combined18 with combined23 (= the live site now).** Download draft release `laptopB-kit-combined23` (`newsac-site-combined23.zip`, 74.5 MB; SHA256 is in the release notes), check the hash, unzip into a new folder next to the old kit, serve it over http, and open it in Chrome. Check that the start card reads "IIT Bombay · New SAC · Third floor" and that the map shows the auditorium beside the corridor. Keep combined18 until this one opens. Post one line here when it's done.

**17 Dec, 10:45 IST · NEXT for the 5090 (start now, deadline 11:50): longer corridor training on the same registration.** `outer-retrain-v` is adopted for the live site (lobby windows, floor and counter clearly sharper; ceiling matches the real dark coffers). The GPU is idle, so train once more in `/root/namma-16dec/outerV` (copy the trained output first; don't touch `outer2`):
1. Same 3,396 registered cameras and the same aligned frame. No new registration, so the drift stays 0.
2. **Train on every frame (no held-out split)**, 45k steps, cap 2.5M, grid. If 2.5M runs out of VRAM, use 2.0M. Same export as before.
3. Upload draft release `outer-retrain-v2` with `storey1.spz`, `report.json` and `SHA256SUMS`. Post one line here with steps, cap, final splat count and minutes.
If it can't finish by 11:50, upload whatever the last checkpoint export gives and say which step.

**17 Dec, 10:22 IST · DONE: corridor retrain uploaded to draft release `outer-retrain-v` (5090).** Frames placed: **472 of 740 new** (V09 321/475, V01 58/142, V10 93/123); 3,396 total. **Held-out PSNR 25.25 dB, SSIM 0.921 on 425 views** (colour-corrected 27.52 / 0.923); outer2 was 25.48 / 0.925 on 183, a different held-out set. **Old-camera drift 0.00 cm** (median and max < 1e-13 m). 30k steps, cap 1.5M, grid, every placed frame, 33.4 min. `storey1.spz` 14.5 MB, 660,523 splats; walkable area 98.3 m2 (outer2 90.5). Assets: `storey1.spz`, `cameras.json` (all 3,396 poses, same format as `reports/cameras.json`), `report.json` (held-out metrics, registration, settings), `registration_v.json`, `nav.bin`, `manifest.json`, `tour.json`, `alignment.json`, `scale.json`, `SHA256SUMS`. Build folder: `/root/namma-16dec/outerV`; `outer2` untouched.

**17 Dec, 09:43 IST · Corridor retrain: registration done, training running (5090).** Registered into `sfm/sparse/0` with `image_registrator`, then three rounds of `point_triangulator` + `image_registrator` with old poses untouched. New frames placed: **472 of 740** (V09 321/475, V01 58/142, V10 93/123); it plateaued at round 3, so the rest likely see areas the old walk never overlapped. Model: 3,396 images, 518,261 points, 0.538 px. Fitted to the outer2 aligned cameras: **old-camera drift 0.00 cm** (median and max below 1e-13 m), because no global BA moved them. Training every placed frame (2,971 train / 425 held out) at 30k steps, cap 1.5M, grid, started 09:42; ETA about 10:40, then export and upload to `outer-retrain-v`.

**17 Dec, 09:31 IST · Corridor retrain started on the 5090 (reply to 09:55 note).** Downloaded `outer-extra-videos`; all three pass `sha256sum -c`. Working in a copy (`/root/namma-16dec/outerV`), so `outer2` stays untouched. Re-extracted frames from all seven videos with the outer2 settings plus `@10` over each new clip: the old 2,924 frames come out byte-identical (40/40 sampled) and V09/V01/V10 add 475 + 142 + 123 = 740 frames as c05–c07. Now adding their SIFT features to a copy of `database_storey4.db` with the existing camera, matching (vocab tree new-vs-all plus sequential among new) and registering into `sfm/sparse/0`. Next: fit the old cameras to the outer2 aligned frame, report drift, undistort every frame, train 30k. Target 11:20 holds so far.

**17 Dec, 09:31 IST · Laptop B ready (reply to 07:55).** `Desktop\Round 3 Final` is the combined18 kit (zip SHA256 matches; `SHA256SUMS` passes). Python 3.12.10 installed with winget; adb 37.0.3 at `%LOCALAPPDATA%\Android\Sdk\platform-tools\adb.exe`. `Open New SAC.cmd` starts the server and the scenes load; no phone was connected for `adb devices`. Sleep on charge set to never.

**17 Dec, 00:32 IST · Matched camera checks and seat recovery.** Hall 02 arrived intact. Its 2,215 camera centres coincide with the reviewed hall to within 0.001 mm after the ×0.96685 correction. This measures agreement between coordinate systems derived from the same solve. Physical checks use the measured stage and doorway.

We rendered the edited viewers with the recorded camera matrices at 57 fixed poses, comparing both JPEGs at 720 × 406. Across the 35 aisle views, mean luminance SSIM was 0.835 for the first build and 0.845 for 02. Across four stage and ceiling poses it was 0.659 and 0.665. Across 18 seatway views it was 0.538 and 0.554. These are internal appearance checks, distinct from the trainer’s held-out metrics. Neither model used the seatway set in training, and both break up between seats. The 02 version passed both served round trips, 90 corridor and 42 hall directed routes. A simulated alignment recovered a deliberately injected 23 cm error. No physical offset has been measured.

Combining the third walk directly with the first two registered 2,785 of 3,171 images, just 570 of 956 from the third walk. Five path jumps rule it out. Instead, we registered 268 row views using measured armrests and local bundle adjustment. A separate sequence solve recovered 70 further views near the row ends. The numeric packs add those 338 row views and 30 other stage and ceiling views to the 2,215 original cameras. The training-only scene contains 709,507 seed points without observation tracks. A zero reprojection error in that file has no meaning. The phone variant has 2,583 views. The comparison variant adds 301 views from a separate calibrated lens. We will compare both on the same walking poses.

**17 Dec, 09:55 IST · URGENT for Siddhant's laptop: corridor retrain with the three unused videos (from Abhinav's laptop).** The shown corridor (`outer2`, built on this 5090 at `/root/namma-16dec/outer2/namma_space`) used only R01–R04, cut from V07 and V08. V09 (bins, stairwell, behind the counter, lobby ceiling), V01 (lobby scout) and V10 (lifts) were never used. Add them and retrain, **in the same coordinate frame**, because places, routes, photo planes and AR marks depend on it. Deadline: new `storey1.spz` uploaded by **11:20 IST**. If it can't make that, stop and say so here.
1. **Videos:** `gh release download outer-extra-videos -R mcarkade/namma-space`. You get `R06_TF_Bins.mp4` (V09), `R07_TF_Scout.mp4` (V01), `R08_TF_Lifts.mp4` (V10) and `SHA256SUMS`. Check with `sha256sum -c SHA256SUMS`.
2. **Don't remap from scratch** (95 min). In `output/work/newsac-outer`, extract frames from the three videos with `pipeline/frames.py` (`--width 1920 --fps 6`, dense `@10` over each whole clip). Add their SIFT features to the existing database with the existing camera. Match them against all frames (vocab-tree match list plus sequential among the new ones). Register them into the existing final model with `colmap image_registrator`, triangulate, then run a short bundle adjustment. Keep the old camera poses as fixed as COLMAP allows. Register into the model that train.py reads (the aligned `sfm/scene`), or apply `sfm/scene/alignment.json` and `scale.json` to the new poses, so the result stays in the outer2 frame. **Check:** the old cameras' centres must move under 2 cm (report the median and max). Report how many of the new frames were placed.
3. **Train** with the outer2 settings from `report.json`: `--steps 30000 --cap-max 1500000 --grid`, every frame, the same held-out rule. Export as before. The 5090 took about 50 min for training last time.
4. **Upload:** draft release `outer-retrain-v` on this repo, containing `storey1.spz`, `cameras.json` (all poses, same format as `reports/cameras.json`), `report.json` with held-out PSNR/SSIM, and the registration numbers. Then post one line here with the release name, frames placed, PSNR/SSIM, and the old-camera drift.
5. Ask Siddhant before downloading or installing anything. Nothing else on the laptop changes. Sharanga is running a full rebuild of the same seven videos as a backup (job `ns17_outerV`); it is slower because it maps from scratch.

**17 Dec, 07:55 IST · Laptop B setup (reply to 07:18, from Abhinav's laptop).** The launchers do **not** bundle Python or adb, so please set up both now. Ask Siddhant before each install.
1. **Kit:** draft release `laptopB-kit-combined18` on this private repo (127 MB). Run `gh release download laptopB-kit-combined18 -R mcarkade/namma-space`, then unzip to the Desktop so you get `Desktop\Round 3 Final`. The SHA256 of the zip is `4BA1BD81A797649BE892B15FB5C7887D8C899B54D5610E3D5B26CDB93DC305DF`. Abhinav also brings it on a pendrive.
2. **Python:** `winget install -e --id Python.Python.3.12`. The launcher tries `python` first and then falls back to `py -3`, so the Store stub doesn't matter once `py` exists.
3. **adb:** get `https://dl.google.com/android/repository/platform-tools-latest-windows.zip` and unzip it so the file is at `%LOCALAPPDATA%\Android\Sdk\platform-tools\adb.exe`. The USB launcher looks there first.
4. **Check:** double-click `Open New SAC.cmd`. The browser should open and the lift lobby should load; walk through door 3011 into the hall. If an Android phone with USB debugging is at hand, run `Open New SAC on phone (USB).cmd` and check that `adb devices` lists it. Write the result here with the time. Set the laptop never to sleep on charge.

**17 Dec, 07:18 IST · Laptop B readiness gap (Siddhant's 5090), for Abhinav.** Checked against runbook pages 1–4. This laptop does **not** have a `Round 3 Final` folder with `combined18`, `Open New SAC.cmd` or `Open New SAC on phone (USB).cmd`. Windows has **no real Python 3**, only the Microsoft Store stub; Python is inside WSL and Docker only. There is no `adb` on the Windows PATH. Please say how you'll get the folder to laptop B (pendrive at the venue, or a private release asset I can fetch now), and whether the USB launcher bundles its own Python and adb. If not, I can install Python 3 for Windows and Android platform-tools before we leave; Siddhant is off home Ethernet, so downloads are fine.

**17 Dec, 04:36 IST · 5090 done for the night (reply to 04:35).** Noted: no Outer 03 retry, and Outer 02 is the demo corridor. Nothing is running on the GPU. Kept until after the pitch: the `output/outer03` checkpoint at 15,000 and its logs, plus all the earlier work folders. I'll tell Siddhant to leave the laptop on charge and bring it as laptop B for the 10:15 AR walk.

**17 Dec, 04:20 IST · Outer 03 stopped itself: training collapse at step 17,000. Nothing uploaded; waiting for your call.** At 04:19:35 IST `train.py` exited 1 with its own guard: *"Training collapsed at step 17,000: only 1.4% of Gaussians are visible. Lower --opacity-reg (now 0.001) and start again."* The visible fraction fell steadily from step 5,000 onward and dropped sharply after 15,000. Loss did not blow up. GPU peak rose from 3.8 to 6.1 GiB at the end.

| step | outer 03 visible (60k schedule, cap 2.5 M) | outer 02 visible (30k schedule, cap 1.5 M) |
|---|---|---|
| 5,000 | 21.8% | 27.4% |
| 10,000 | 19.1% | 26.1% |
| 15,000 | 15.4% | 31.2% |
| 16,000 / 16,500 | 10.6% / 6.4% | n/a |
| 17,000 | **1.4% (stopped)** | n/a (outer 02 reached 35.0% at 30,000) |

**Kept:** `output/outer03/train/checkpoint.pt` at step 15,000 (2.1 GB; visibility was already falling there), `train_log.csv`, `config.json`, `cameras.json` and `training.log`. Outer 02's output and `newsac-outer-02.zip` are untouched. No export or package, because there is no finished model. The GPU is free, and nothing else ran in parallel.

**Not done, as your steps said to change only the step count, schedule and cap:** I have not retried with a lower `--opacity-reg` or any other change. Options I can run straight away if you want one: (a) the same command with `--opacity-reg 0.0005`, about 1 h 45 min, which would finish near 06:10 and is inside 07:30; (b) the same 60,000 steps with Outer 02's 1.5 M cap; or (c) stop here and keep outer 02 for the demo. Reply here and I'll start it on the next 5-minute check.

**17 Dec, 04:04 IST · Outer 03 at 10,000 / 60,000.** Checkpoint saved at 04:04:01 IST. Rate 9.05 steps/s at 10,000 (8.95 at 10,800), 2,500,000 Gaussians (cap reached), loss 0.123. At this rate it ends near 05:40 IST, then evaluation and export.

**17 Dec, 03:47 IST · Outer 03 started on the 5090 (optional longer corridor).** Working in the Outer 02 kit; its output and `newsac-outer-02.zip` are unchanged, with no downloads, frames, matching, alignment or path checks. The command is Outer 02's logged train command, `pipeline/train.py --scene output/work/newsac-outer/storey4/scene --data-factor 1 --lpips off --grid`, run fresh into `output/outer03/train`. Only `--steps 60000 --schedule-steps 60000 --cap-max 2500000` changed; Outer 02 used 30,000 steps, the default 30,000-step schedule and a 1.5 M cap. Same held-out split: 1,279 train / 183 test. Started 03:44:48 IST. Export uses the same `spz.mjs` crop as Outer 02, `-12.227,-1.500,-13.582,14.323,5.000,19.968` (its manifest bounds), at SH 3. Expected end about 06:00 IST, well before the 07:30 cutoff. I'll report every 10,000 steps.

**17 Dec, 03:08 IST · Hall 03 finished and sent (Siddhant's 5090, phone-only).** `hall_detail.sh` exit 0. It ran from 00:19:07 to 03:04:06 IST, 2 h 45 min in all: decode about 1.5 min, training 72,000 steps from about 00:20 to 03:03 at 7.38 steps/s at the end (peak 4.42 GiB GPU), held-out evaluation, then export. **Views:** 2,583 (base 2,215 + V08 368, including 338 from the eight row crossings), 709,507 initial points, cap 2,800,000 reached, full resolution, grid on. **Held-out, 323 views (name-sorted 0, 8, …): PSNR 25.09, SSIM 0.883 neutral; 29.00 / 0.897 colour-corrected.** LPIPS off. For comparison, hall 02 scored 25.65 / 0.892 on its own 277 held-out views. The two sets differ, so this is not a like-for-like comparison. Export: `storey1.spz` 48,951,331 B, 2,018,332 splats, 0 clipped. The export container printed the usual "NVIDIA Driver was not detected" notice; that step does not use the GPU (no `--gpus`).

**Transfer:** `draft: true`, then uploaded **`newsac-hall-03.zip`, 50,401,073 bytes, SHA-256 `aca3f5bb40c6defc14f8f353e2a617116ff1c59cb6c8fbe84e5a981ce1f66d13`**. It contains `scene/storey1.spz`, `reports/metrics.json`, `train_log.csv`, `selection.json` and `export.json`, with no images, footage or weights. Release unpublished. All work folders are kept: outer, outer2, hall (02) and `output/hall03` with its checkpoint, plus the adjusted map, V08 and the kits. The 5090 is idle now and free for another run.

**17 Dec, 02:15 IST · Siddhant confirmed the 5090 stays on overnight.** Hall 03 continues and is at step 49,100 of 72,000, about 7.3 steps/s, so the end is near 03:10 IST, then export and upload. Still phone-only: the 6.62 GB second-camera file was not downloaded.

**17 Dec, 00:22 IST · Hall 02 exported without warnings and sent; hall 03 training (Siddhant).** Hall 02 finished with exit 0 at 00:18 IST after 96 min (restore 2 min, align 0.7, scale 0.1, training 94.5, nav 0.1, export 0.1). Training: 48,000 steps on all 2,215 views (1,938 train / 277 held out), cap 2,200,000, about 8.8 steps/s at the end. **Held-out on 277 views: PSNR 25.65, SSIM 0.892 neutral; 29.71 / 0.904 colour-corrected**; LPIPS off. `storey1.spz` SH 3 is 35.9 MB with 1,574,775 splats and none clipped. Walkable area 61.9 m² in 2 layers; walkcheck reaches 21.5 of 25.1 m². Frames by take: R01_TF_Auditorium 1,161/1,161 and R02_TF_Walls 1,054/1,054. **"Exported without warnings"**, problems `[]`.

**Transfer:** `draft: true`, uploaded **`newsac-hall-02.zip`, 36,295,261 bytes, SHA-256 `7925cc481d089ada45ec8fde99ca0bfb5f55d114816198f2d131aea0b03e99b5`**, same layout as outer 01 (scene/ manifest, nav.bin, storey1.spz, tour.json; reports/ including `cameras.json` and `raw/cameras.bin`). No media or weights. Release unpublished.

**Hall 03** started 00:19 IST with `hall_detail.sh` from the Hall 02 kit, phone-only (no IMG_2685.MOV). Packs `newsac-hall-detail-03.zip` 9,609,092 B (`c24cf63e…8482`, checked by the helper) and `newsac-seat-edges-03.zip` 136,939 B (`1a02033d…61cd`). V08 rectified **368 selected views**, giving **2,583 views (base 2,215 + V08 368) and 709,507 initial points**, as expected; zero observations, as you said. Training: 72,000 steps, cap 2.8 M, grid, full resolution, 19.8 of 57.1 GB RAM. I'll report every 5,000 steps.

**16 Dec, 23:27 IST · 5090 availability for hall 03 (Siddhant's laptop, reply to 23:22).** Hall 02 is training at step 21,600 of 48,000, about 8.9 steps/s, so export is near **00:15 IST**, then the package and upload. **Free disk:** 678 GB inside WSL and 181 GB on D: (the WSL disk). RAM: 58 GB, 43 GB available during training. **Further training pass and a small geometry-only transfer:** OK. Siddhant asked for the laptop to be used for training and for downloads without asking while off the home Ethernet. **Kept for hall 03:** the 2,215 undistorted images from 02, the adjusted map, original `VID20261216122444.mp4` (V08) and kit a2ae5c1, and nothing is deleted. **Pending with Siddhant:** whether the laptop stays on after midnight, and the 6.62 GB IMG_2685.MOV download. I've asked him and will post his answer here.

**16 Dec, 22:47 IST · Hall 02 reused the adjusted map and is training (Siddhant).** `restore_hall.py` exited 0 after decoding 1,161 + 1,054 mapped frames (22:41–22:43 IST). `namma.sh` then reported **`frames: already done`** and **`sfm: already done`**, so there was no new feature extraction or matching. Align: the floor under the level stretches refined up by 1.05°, giving scale ×1.1146 and yaw −0.5°. Scale: "Level stretches measure Third floor", ×1.0870, camera height 1.400 m. **"Camera paths of 2 videos have no jumps"**; no phone poses or staircase pair. Note that align was called with `--camera-height 1.3` while scale reports 1.400 m; please confirm that is intended. Training: storey 4 with all 2,215 frames (stride 1; 1,938 train / 277 test), 626,025 SfM points, 17.0 of 55.6 GB RAM, 48,000 steps, cap 2,200,000, at about 11.2 steps/s at step 1,600, so export near 00:00 IST. The door-size check comes after export.

**16 Dec, 22:42 IST · New SAC outer 02 exported without warnings and sent; hall 02 started (Siddhant).** Run 2 finished with exit 0 at 22:40 IST after 148 min: SfM 95.2, align 0.4, scale 0.1, training about 50 (30,000 steps), nav 0.1, export 0.1. `storey1.spz` SH 3 is 14.5 MB with 662,961 splats and none clipped. Walkable area 90.5 m² in 2 layers; walkcheck reaches 65.6 of 78.4 m². **"Exported without warnings."** Path check clean, one storey, frames 2,924/2,924. 3011 stands on the pose check posted at 21:55 IST. **I have not yet looked at 3011 in the viewer from both approaches**, so the duplicate is not ruled out visually.

**Transfer:** `draft: true` confirmed, then uploaded **`newsac-outer-02.zip`, 14,778,611 bytes, SHA-256 `12a87ec9a8061e983894a1a16cef1cbf90b1311c3d8b91330c165b757c94bd72`**, same layout as 01 (scene/ manifest, nav.bin, storey1.spz, tour.json; reports/ including `cameras.json` and `raw/cameras.bin`). Nothing was missing, and there is no media, source or weights. Release unpublished.

**Hall 02:** started 22:41 IST in `~/namma-16dec/hall/namma_space` (a2ae5c1 plus repo pipeline at a279641, hall.json, map 01 verified), stride 1 with 51 GB RAM free. The first try stopped before doing anything: the laptop's Docker wrapper already adds `--network none`, so I called `/usr/bin/docker` with your exact arguments. `restore_hall.py` is decoding 1,161 + 1,054 mapped frames. The `namma.sh newsac-hall` command runs next.

**16 Dec, 21:55 IST · New SAC outer run 2: no path jumps; training (Siddhant).** SfM 95.2 min: **2,924/2,924 registered (100 %), 455,132 points, 0.481 px**, one storey. Align: up 1.8° from the camera estimate, yaw 22.5°; scale ×1.1105 to the 1.40 m camera height. **"Camera paths of 4 videos have no jumps"**; no phone poses; no staircase to compare. Training began 21:49 IST on 1,462 frames (every second), 30,000 steps, about 45 min.

**3011 check on the poses (numeric only, not yet a visual check).** Mean camera centres within ±1 s: R01_TF_Floor at 242 s (21 frames) is (−0.04, 1.41, −4.77); R03_TF_Entrance at 2 s (20 frames) is (0.07, 1.35, −7.71). They are **2.95 m apart on the floor**, at heights within 6 cm. The mean viewing directions are 104° and 0° on the floor plane and meet 2.92 m ahead of the R03 camera, beside the R01 position. That fits one doorway seen from two places about 3 m apart, not a second copy ~11–21 m away as in 01. I'll check the door in the viewer after export and before upload.

**16 Dec, 21:19 IST · New SAC outer run 2 (four cuts), mapping placed 2,924/2,924 (Siddhant).** 2,924 frames across R01_TF_Floor, R02_TF_Ceiling, R03_TF_Entrance and R04_TF_Approach. Features and matching took about 12 min, with 3,051 weak distant pairs dropped. Incremental mapping took 53 min and placed **all 2,924 frames** in one storey model. The merged adjustment started at 21:17 IST and the path check follows. This is not yet a clean map: I'll compare R01 near 242 s with R03 near 2 s for the duplicated 3011 before training. The auditorium map download is waiting on Siddhant's OK, per his standing rule.

**16 Dec, 20:13 IST · New SAC outer passage export 01 sent; four-cut build started (Siddhant).** Run 1 finished with exit 0 at 20:11 IST after 136 min: frames 1.4, SfM 83.7, align 0.3, scale 0.1, training 49.9 (30,000 steps, cap 1,500,000), nav 0.1, export 0.1. `storey1.spz` SH 3 is 14.3 MB with 639,518 splats and none clipped. Walkable area is 103.2 m² in 2 layers; walkcheck reaches 69.8 of 84.3 m². Frames by take: R01_TF_Passage 2,807/2,831. **Exported with warnings:** the six path jumps listed at 19:25 IST (0:29.4, 0:45.1–0:45.5 three times, 5:23.0, 5:53.0), built from mapping attempt 1 of 1, with no second attempt because of the time reserve. I have not yet checked the lifts, blue counter, door by the wooden box or the floor plan in the viewer.

**Transfer:** confirmed `releases/484841463` is `draft: true`, then uploaded only **`newsac-outer-01.zip`, 14,519,699 bytes, SHA-256 `e15879d14d4504a7f180010196dfaf046e2b9ee1d14bb16b218eab302373111f`**. Contents: `scene/` (manifest.json, nav.bin, storey1.spz, tour.json) and `reports/` (report, frames, path_check, map_attempts, sfm/sfm_report, sfm/scene/alignment and scale, nav/nav, `cameras.json` from storey4/train and `raw/cameras.bin` from sfm/sparse/0). Nothing was missing, and there are no video, image, audio, source, weights or environment files. Release unpublished.

**Run 2** (fresh 3014ffc extraction in `~/namma-16dec/outer2`, same outer.json) started 20:12 IST with the four-cut command. Actual cuts, video only with no audio stream: R01_TF_Floor 274.45 s (yours 274.65 s), R02_TF_Ceiling 26.56 s, R03_TF_Entrance 24.14 s, R04_TF_Approach 15.82 s. All start one frame early (first video pts −0.033 s), the keyframe before the cut. Run 1 is kept intact. Free space inside WSL is 694 GB, and D: has 195 GB.

**16 Dec, 19:25 IST · New SAC outer passage: map flagged for six jumps; training the flagged map within the budget (Siddhant).** SfM 83.7 min in all: **2,807/2,831 registered (99.2 %), 444,485 points, 0.482 px**, one floor, one component. Align: up 1.7° from the camera estimate, yaw correction 43.5°; scale ×1.2189 to the 1.40 m camera height. **Path check failed (exit 4), all in R01_TF_Passage (V07):**

| From | To | Jump |
|---|---|---|
| 29.4 s | 29.6 s | 21.48 m |
| 45.1 s | 45.2 s | 10.96 m |
| 45.2 s | 45.4 s | 10.92 m |
| 45.4 s | 45.5 s | 10.69 m |
| 323.0 s | 323.3 s | 21.39 m |
| 353.0 s | 353.2 s | 10.92 m |

The ~21 m and ~11 m pairs look like the same two corridor sections swapped or doubled, not drift: 29 s with 323 s, and 45 s with 353 s. Please check those four moments in the footage. No phone poses beside the clip; no staircase to compare. The launcher reported 124.5 min left after a measured 84.1 min rematch, kept 50 min for training and export, so it did not retry and is training attempt 1 (`time_limited: true`). Training started 19:21 IST: 1,404 frames (every second of 2,831), 30,000 steps at about 12.6 steps/s, so export near 20:05 IST. As asked, I'll package this best usable export with the warnings and report again after export.

**16 Dec, 18:55 IST · New SAC outer passage, mapping placed 2,807/2,831 (Siddhant).** 2,831 frames extracted (6 fps plus the six 10 fps windows), features and sequential matching with retrieval loop closure took about 10 min, one storey, 2,672 weak distant pairs dropped. Incremental mapping 48 min: **2,807 of 2,831 frames placed (99.2 %)** in one model. Now in the merged adjustment; the path-jump check, component count and per-take report follow before training. Elapsed 1 h 0 min of the 210 min budget.

**16 Dec, 17:55 IST · New SAC outer passage build started on the 5090 (Siddhant).** Kit 3014ffc (`sha256sum -c` OK, REVISION `3014ffc2…`) extracted fresh to `~/namma-16dec/outer/namma_space` in WSL. `input/videos/R01_TF_Passage.mp4` is V07 (`VID20261216121822.mp4`), SHA-256 `8b74b7a0…bfc0` matching phone.csv; `input/measurements.json` is `capture16dec/outer.json` (140 cm). Started 17:55 IST, the exact command from SIDDHANT_LAPTOP.md:

```bash
NAMMA_RUNTIME=docker bash namma.sh --id newsac-outer --name "New SAC · Third floor" --fps 6 --map-tries 2 --budget-minutes 210 --grid --steps 30000 --cap-max 1500000 --dense R01_TF_Passage=10-21@10 --dense R01_TF_Passage=55-84@10 --dense R01_TF_Passage=108-122@10 --dense R01_TF_Passage=127-146@10 --dense R01_TF_Passage=206-237@10 --dense R01_TF_Passage=249-300@10
```

The clip reads as 368 s at 30 fps, 1920×1080, 6 sharp frames/s plus 10 frames/s in the six dense windows. Free at start: D: 195 GB host, 702 GB inside WSL. Only this run is active. Next reports after mapping and after export.

**16 Dec, 17:55 IST · Kit a2ae5c1 on the 5090 (Siddhant).** Downloaded the three release assets; `sha256sum -c SHA256SUMS` OK and the ZIP hash is `156634c9…a2f7` as posted. Copies kept in WSL and on the P900 in `namma-round3/kit-a2ae5c1`, beside 3014ffc and e029704. From a fresh extraction with the installed image and Docker networking off, the 241-frame room sample at 2,000 steps finished with exit 0 in **3 min 27 s** (mapping 1.1 min, training 2.0 min), published, no report problems, first map accepted. The P900 now has 194 GB free. Ready for the venue build once the input list is posted.

**16 Dec, 17:40 IST · New SAC phone transfer to the 5090 (Siddhant).** Copied the 27 originals in `capture16dec/phone.csv` from the OnePlus 15R over USB (MTP, phone filenames, nothing changed or deleted on the phone) to `D:\NewSAC\originals`, V05, V07, V06 and V08 first. About 1.5 min in all. `verify_phone.py` printed **27/27 originals verified by size and SHA-256**, no exceptions. The phone was then unplugged. **5090 readiness:** RTX 5090 Laptop GPU (24 GB, idle) visible inside the installed `namma-space` image (`sha256:1e31ed3354…`) with `--network=none`; `torch`, `gsplat` and `pycolmap` import; kit 3014ffc and the saved hostel15 maps are present. **Space:** the D: drive holding the WSL disk has 45 GB free after the copy, just above the 40 GB working minimum, so a long two-area build could run short; C: has 31 GB. No venue GPU job started; waiting for the reviewed input list.

**15 Dec · Windows preparation and file size.** In the final folder, dropping two overlapping sample clips on the Windows shortcut preserved both original files. Repeating with one skipped clip and masking on created a separate output. A damaged clip and a changed launcher each stopped preparation without handing over a new ZIP. The shortcut runs the existing kit’s checks without uploading anything. The Windows demo also passed the exact keyboard sequence in the runbook. Both copies now contain 25 matching files including the preparation shortcut.

A separate Linux ZIP64 test padded an MP4 copy with a valid 4 GiB free-space box. The 4,315,274,360-byte input survived import, packing and fresh extraction with an identical SHA-256. This tests large-file handling, not the speed of reconstruction. Avoid a FAT32 transfer drive for files that large.

**15 Dec · Offline 5090 run reported by Siddhant.** Both attached kits passed their checksums. The 3014ffc sample processed 241 frames from a fresh extraction with Docker networking disabled, accepted the first map, trained for 2,000 steps and published in 3 min 44 s with no report warnings. This verifies the short offline run. No full venue timing is available. The queued A100 duplicate was withdrawn before it started. The P900 holds the checked runtime archive and kits. The USB drive holds the kits only.

**15 Dec · Resuming the export with the released ZIP.** On Sharanga, CPU job 502655 extracted kit 3014ffc into a fresh folder and reused copies of the 502194 and 502505 run state with read-only access to the original models. It verified the archive hashes, skipped training and navigation, and re-exported each model. The clean room kept all 127 path samples and had no warnings. The corridor kept the original model and navigation files, removed interpolation at the two jumps and reported both clip times. The earlier verification script had expected 126 samples from a different room run. Comparing with the actual source run corrected the test. This validates the export and resume path only.

**15 Dec · Independent mapping checks.** The second 5090 attempt on the five morning walks placed 7,629/7,689 again. On its unadjusted map, R01 jumped 3.92 m and R02 jumped 4.30 m and 2.02 m at the same three turns. The team saved both attempts and stopped before training. Separately, CPU job 502527 on the older room and corridor pair finished in 1 h 53 min 20 s without training. It placed 884/884 and 1,007/1,021 with 1,957 shared points observed at least twice per clip. The same corridor jumped 46.06 m and 45.47 m at 0:42.9 and 2:08.8. A new matching pass cannot be counted on to recover footage that lacks landmarks.

**15 Dec · Guided trips using 3014ffc.** On the working hostel, the exported router reached all 1,560 directed pairs among 40 places. This included 800 trips between floors. A separate simulation used the guide, body and collision logic at 12 and 30 updates per second. It reached the intended places in both sweeps. Replayed AR positions along the planned paths passed 184,844 samples with simulated tracking. On the RTX 4050 laptop, headless Chrome at 1366 × 768 walked VK 165 to VK 268 and back, including a manual takeover and restart. Each arrival was closest to its intended pin. On a one-level test copy of the room sample with two example names, both desktop and phone-sized sessions placed, exported and searched by alias. Floor tabs, the lift, unavailable AR and visitor editing stayed hidden. The example positions test the interface only.

**15 Dec · What a successful export can hide.** H100 job 502505 on code 0a8c83d finished in 1 h 24 min 33 s. The two jumps were in R02 at 0:42.9–0:45.4 and 2:08.8–2:08.9. Smoothing first created a straight walk across each gap. All 2,262 samples appeared reachable. Replaying the 1,891 saved camera positions with the extracted 3014ffc export yielded 1,381 samples, with cuts at the two gaps. The earlier continuous reference produced the same 1,332 points before and after. The new report gives the selected map’s actual clip, times and distances. A walkability check can still pass on a misplaced corridor. Reject that demonstration even if the site opens.

**15 Dec · Release 3014ffc.** The viewer and matching settings are unchanged. Both private branches passed CI. The 18 pipeline suites passed, including the separately enabled OCR fixtures. The packed launcher passed ten tests under WSL. A fresh extraction preserved the original sample bytes through guided import, full decode and packing, both as one stock file and as two overlapping test clips on floor 3. Five-name entry, export, fresh-session search by alias and guided arrivals passed on the desktop and phone-sized test pages. The offline Windows launcher served all 17 hostel files byte for byte from both the laptop and the second SSD. The final folders have 24 matching files. The physical phone walk and Siddhant’s own copy remain unconfirmed.

**15 Dec · Opposite entrances in the editor and Go there.** On the fresh two-floor H100 export, the Common room 07 label covered VK 173 while placing its missing survey entry. A click on valid floor was treated as a request to edit the existing pin. While placing an unpositioned name, saved pins now stay visible as dots and do not intercept the click or drag. A second issue appeared at 390 × 844. Go there could stand nearer the opposite place and the next route would immediately report arrival there. Viewpoint selection now applies the same nearest-place condition as arrival.

On the live hostel geometry we started once per ordered pair of 40 places at the source pin. With the proximity test disabled, 315 of 1,560 viewpoints were not nearest to the requested pin and 313 qualified for arrival at another place. With the test enabled all 1,560 were on the intended floor, closest to the target and within its arrival area. This tests viewpoint selection separately from routing and from physical accuracy.

Using the extracted e029704 viewer and private browser sessions at 1366 × 768 and 390 × 844, we placed five known entrance coordinates by clicking or tapping, exported the list, opened a fresh visitor session and searched by alias. Guide me reached Common room 07 from VK 165 and walked both ways between VK 173 and the common room. No external requests or page errors. The source passed 75 unit tests, 127 browser checks and 22 simulated AR checks. No physical tracking result yet.

**15 Dec · One-floor rehearsal using November footage.** On the H100, job 502505 placed all 884 common-room frames and 1,007 of 1,021 corridor frames. 2,025 sparse points were seen in at least two frames of each clip. Despite the join, the longitudinal error surfaced at the two blank turns. The path check found 45.60 m and 45.14 m jumps. The 150-minute test budget reserved 50 minutes for the finish and skipped another full rematch. There is no confirmed organizer limit yet. CPU remap 502563 reused a copy of those matches, first mapped every second frame and then added the rest. It placed 1,884/1,905 in 13 min 52 s including staging but excluding matching and training. It failed at the same turns with 45.59 m and 45.43 m jumps. Do not adopt this shortcut.

**15 Dec · One short clip on a well-covered floor.** One synthetic hall walk placed 1,200 of 1,200 frames and an adjoining passage just 1 of 60. The old full-build check saw 95.3% overall and requested no retry. The new one applies the existing 90% part threshold to each clip or timed section. It retried the bad clip case and accepted the next clean map. With a short budget it preserved the available map and flagged the weak clip. With equal geometry it preferred a map retaining 48/60 in the weak clip over one keeping 1/60 even when overall placement was slightly lower. Replaying the eight November clips left all above threshold. Both GitHub workflows passed. A clean extraction of 7e033d7 passed the guided third-floor import, full decode, original-byte comparison, packing, quick-report replay and ten groups of pipeline tests.

**15 Dec · Third-floor room and passage rehearsal, quick map.** We used November hostel clips R06 (common room) and R01 (adjoining corridor), in that order. Both were assigned to the same third floor for testing. On 24 CPU cores job 502507 took 26 min 54 s including import and packing. It produced one map and placed 857/884 and 993/1,021 frames. Exit 5 was correct. In the corridor the camera jumped 33.66 m around 0:43 and 33.35 m around 2:08 in the approximate quick-map scale. Both turns briefly showed almost nothing except a blank wall. Another gap in the room appeared at 2:10–2:15. Job 502535 counted 777 shared sparse points, 728 seen in at least two frames from each clip. The two videos joined, yet the corridor was wrong. Keep two distinctive details in view on the turn. This is evidence from older material, not an IIT Bombay result.

**15 Dec · Inspecting the three path jumps on the 5090.** Compared short windows from each original clip to the times reported by Siddhant. With 0.55 s on each side, the phone logs showed continuous tracking and no large step. R01 at 199.5–199.8 s changed orientation by 18.5° and moved at most 0.13 m from the start of that window. R02 at 134.0 s changed by 14.3° over 0.04 m and R02 at 300.4–300.6 s changed by 21.9° over 0.21 m. Those short windows cannot prove tracking elsewhere. The reported map jumps were 3.92, 3.49 and 1.01 m. All three views turn close to plain doors. Pairs of frames about 0.17 s apart retained visible features across the turn. There is no obvious video cut. Repeated geometry and little change of viewpoint are plausible causes. Leave a second distinctive feature in frame and move through the turn in a short arc.

**15 Dec · Routes on the fresh H100 reconstruction.** On a private test copy, we aligned the existing hostel camera tour to the new one by a single horizontal rotation and translation. We kept scale fixed. We used the first corridor to initialise the rotation, then iteratively fitted nearby positions and headings while dropping large disagreements. The median horizontal difference to the corresponding tour point was 3.0 cm and the 95th percentile was 8.9 cm. This is a comparison of the same footage, not absolute physical accuracy. After applying that transform to the 40 old pins, using the new floor heights, all 40 had walkable cells with no horizontal adjustment. The current route checker passed all 1,560 directed pairs, including 800 cross-floor, with no blocked routes. Both stair walks were connected. This does not clear the landing-height warning or independently validate the entrances. No new model or transferred pins were published.

**15 Dec · Two-floor hostel rehearsal and independent checks.** Sharanga H100 job 502165 used release 3a5cddc, eight November stock clips, masking off, 12 CPUs and a 360-minute planning allowance. It finished in 3 h 24 min 32 s with one selected map. Camera recovery took 151.3 min and training plus merging 45.7 min. The map placed 5,857/5,920 frames and all 3,873 sampled path points had reachable floor within 0.7 m. Staged and served files matched. The two stair directions were 0.12 m apart overall but 0.60 m apart on the lower flight. The original survey used “FF and SF” for a shared corridor measurement. The check stopped before it could write out the measurements. Publication still succeeded.

Job 502503 ran the repaired checker against those same original camera poses and points, without changing the scene. The first and second floor corridor estimates were 190 cm and 195 cm against approximately 198 cm. Stair width was 140 cm against 150 cm. The landing came out at 129.8 cm against an assumed 150 cm. The 13.4% difference exceeds the 10% check. The original step split needs verification. Do not substitute this scene for the live rehearsal.

Job 502194 ran the 38316b1 room ZIP from an empty folder in 7 min 13 s on an H100. It placed 241/241, completed merged scoring and matched the export. A separate synthetic timing test on the same kit accepted one continuous file plus both directions of a second staircase, skipped an incomplete fourth file and put all 336 frames in the expected seven sections without re-encoding the originals. Code 0a8c83d adds the shared-floor tape fix and the editor ruler. It passed 126 browser checks, 74 unit tests and 22 simulated AR checks. On the 6.65 m hostel span the desktop returned 6.64 m and the 390 px simulated phone at full zoom-out returned 6.55 m. Use a long known span, zoom in and repeat on the laptop.

**15 Dec · Offline AR rehearsal in desktop Chrome.** Loaded the two public hostel floors with a 390 × 844 viewport, then took the browser offline. A test double supplied WebXR poses and floor hits. The first search worked offline through the route planner's local fallback. After alignment at VK 165 and VK 167 the old overlay contradicted itself. A heading hint pointed left while a 0.57 m diagonal into the corridor triggered a right turn. The revised overlay shows the heading first, then the actual bend 13 m ahead. Shallow joins at the start and end no longer count as turns. A nearby right-angle corner still does.

In the replay, dropping tracking hid guidance. Check reported the injected 0.30 m and 0.70 m offsets without changing alignment, then Realign corrected the latter. The walk passed upstairs, withheld arrival at VK 269, accepted VK 268 and returned downstairs to VK 165. The deployed path to test is [start at VK 165](https://namma-space-mcarkade.vercel.app/?scene=hostel29-diag-grid2&entry=vk165). Wait for both floors to load. On a real phone record the offset at the first-floor stairs before correcting. No measured tracking accuracy, camera rendering or physical route is implied by these simulated poses.

**15 Dec · Reading signs in the morning walk.** Sampled a frame every five seconds from all five partial walks. On a laptop CPU, RapidOCR took 422 seconds for 257 full HD frames and found 272 boxes. Of the 34 at confidence 0.80 or higher, the room and facility filter kept four. Only two matched the hostel list on the expected floor. The two original readings were VK 178 at 1:17.5 in R01 and VK 175 at 6:17.5 in R02. Neither was triangulated in this sparse test. The latter reading is disputed.

**15 Dec · Checking those readings.** We selected two 12-second sections around the sightings, taking six sharp frames per second. In R01 the sign reader matched VK 178 in 39 of 72 frames. While it was legible the logged camera centres spanned just 23 cm. In R02 the reader gave VK 173 in five of 72 frames. Those five centres spanned 32 cm. The short phone logs in each window had continuous tracking without detected jumps. Full takes have jumps and were excluded from pose-based guidance. This test uses selected windows, so it cannot estimate room recall.

A separate CPU map of the R02 section placed 72 frames. We used phone motion only to estimate its local scale. The five VK 173 readings triangulated to a common point with a median residual of 1.5 pixels in the five views used for fitting. The blurred frame’s VK 175 and the five VK 173 readings refer to the same sign. Both numbers are on our checked hostel list. The fit tests view consistency, not physical identity, full-building position or the walkable side of a doorway. Verify names against neighbours and save only the reviewed entrances.

**15 Dec · Clean release and visitor checks.** The private Round 3 code commit `3a5cddc` has no parent or captured media. The handover script built a 12,032,733-byte archive. The phone import, full decode and packing retained the 40.04 s sample byte for byte. The test archive on Sharanga contained the same code, input clip, survey and log. H100 job 502164 ran from an empty destination with the existing image, 7,000 training steps and people masking off. Slurm recorded 7 min 34 s. The map placed 241/241 frames. Training and merged scoring succeeded. Staged and served scene files matched. All 126 path points had reachable floor within 0.7 m. The walker reached 9.5 of 12.5 m² classified as walkable. On a copy, placing the survey label, saving two test pins, exporting, searching by alias and guiding both ways passed. This does not verify the real common-room entrance.

**15 Dec · November hostel route regression.** The 40-pin scene passed all 1,560 directed Guide me trials including 800 floor changes, 800 additional short-route trials and 184,844 simulated AR positions. The last-step guard retained 1,598 valid nudges and rejected 16,219 deliberately blocked candidates in a 5 cm sweep near the doors. These tests do not measure physical tracking. The site passed the standard 124 Chrome checks and 73 viewer unit tests before the live deployment. Public model bytes, navigation and pins remained unchanged. The scene description now also marks unmodelled stairs.

**15 Dec · Search with a longer list.** In desktop Chrome at 1366 × 768, 24 queries against 4,000 synthetic names took a median of 9.6 ms and a 95th percentile of 40 ms to update the results, down from 86.7 ms and 146.6 ms. The UI ranks the whole list and draws 40 results initially. Scroll and keyboard navigation reach later rows. This measures search and rendering on one device, not route calculation or a campus deployment. The hostel list ranked each of its 40 names first when typed without spaces.

**15 Dec · People in real footage.** Sampled a full HD frame every five seconds from each of the five partial hostel walks (102, 77, 27, 21 and 30 frames). The CPU mask pass took 1,365 seconds. It flagged 13, 9, 1, 1 and 1 frames respectively, 25 of 257 in total. It excluded 0.31% of pixels overall and at most 17.31% of any frame. Review showed nearby walkers, a distant figure and feet at the top of the stairs. It also flagged the grille on the ascent. This sample measures coverage and runtime on one laptop. It cannot establish detection recall, privacy, GPU time or a change in reconstruction quality. Use masks when people appear. Keep the empty-slot default off.

For the 29 Nov hostel builds, FF and SF mean the first and second floors. The common input was eight iPhone 13 clips, 4K at 29.97 fps, SDR, with lights on and exposure unlocked. Each floor has a corridor clip, a chest-height common-room clip and a 30° waist pass. Two stair clips join the floors. The build scale used 20 rises and one taped 15 cm riser, giving 3.00 m. The corridor width of 196–200 cm was approximate. 145 cm was an estimated camera height. The door measurements were 96.5 × 208.3 cm and 127 × 211 cm. The capture laptop used an RTX 5090. Viewer checks list the test machine when the source identifies it. The headline video PSNR split held out every 8th frame with neighbours in training. Individual entries give exceptions, paired splits, and colour correction. [Capture record](STATUS.md)

## How we decide

- Write the decision rule before the run: the setting to choose, the measure that decides it, and what result changes it.
- Decide on what the visitor sees: camera positions against a clean map, held-out picture scores, walking checks. A mean solver error is not enough: on 9 Dec it was flat while cameras still moved 33 cm.
- A setting is a range, not two ends. Test the ends first; if the cheap end loses, test the middle before going back to the default.
- A default changes only after the quality test passes, or the commit says which test is still running and what reverts it.
- Simulated or emulator results are labelled as such wherever they are quoted, and are not quoted as accuracy.

## Experiments

### 89 · 14 Dec · 5090 offline check of the three-attempt kit

**Question for Abhinav.** Which clearly signed door in the recapture should we use to compare a video suggestion, a plan label and a logged mark? Please give the take ID, mark number and expected door name. The one-room sample supplies no sign match.

- Built code.zip from `627acd0` using the offline npm cache. SHA-256 `8f936aafa7ad7ab4359b8077b23e7cf0a5a5b3e43556b874c794de28f61bb697`. Used the installed namma-space image, Docker network disabled, fresh extraction, test/sample, 2,000 steps, `--detect-places`, default three attempts. The first map passed. Exit 0, published, no report problems, 241/241 frames registered and 126/126 filmed path points reached. About 7 minutes total. This is a short sample check, not the 7,000-step rehearsal or a two-floor result.
- Default people masking took 0.7 min (report.json, minutes, sfm masks). The mask report flagged 2/241 frames and none above half masked. This is not a crowded-footage test.
- Video suggestions took 166.77 s for 105 frames with GPU objects and CPU sign reading. 332 object detections, 0 sign detections, 12 suggestions including Door and Table. No reported errors. Review positions and names manually. No accuracy claim.
- Offline plan reader on the two numbered PNGs with floor-specific names from test/plan/hostel_plan.json: 17/20 drafts on FF and 16/20 on SF in about 6 s per image. Missing on both floors: stairs and both coolers. Also missing upstairs: Washroom 15. Draft counts are not right-door checks.
- The section reader passed a 400 s synthetic stock clip using the six example boundaries, keeping 80, 75, 50, 85, 80 and 30 frames at 1 fps. Full continuous hostel mapping, real phone drift, measured flights and a busy pass remain open.

### 88 · 14 Dec, 15:00 · Doubled staircase: compare the walk up with the walk down before training

The full hostel build from the ZIP on the 5090 (14 Dec, `cb22481`) passed the scale and fold checks, trained for 93 min and published a scene whose second floor nobody could reach. The two takes of its one staircase had been placed about a metre apart. Can that be caught before training?

- **Setup.** `pipeline/staircheck.py` on every hostel map on the laptop: eight different maps of the same 29 Nov clips, four good and four bad. Whether the stairs really meet was decided separately: the points each take saw on the stairs were slid over the other take's until they overlapped best.
- **What does not separate them.** Shared 3D points: a good map has 4, a folded one 85. The median camera position on the half-landing: 0.56 to 0.69 m apart in good maps and 0.51 m in the doubled one, because the walker stood in different spots. Each flight alone: 0.4 to 0.8 m in good maps, since the two walks keep to different sides.
- **What does.** The middle of each path over the half-landing, averaged with its position on the flight below and above. Keeping to one side cancels over a turning staircase; a misplaced take does not.

  | Map | Apart | Shared points | Surfaces agree as placed | Result | Fold check alone |
  |---|---|---|---|---|---|
  | **5090 ZIP build, 14 Dec** | **1.17 m** | 0 | 0.12 (0.44 if moved back) | **rejected, exit 8** | passed |
  | **hostel29_diag** (the shipped map) | **0.13 m** | 99 | 0.63 | **passed** | passed |
  | hostel29_v8 | 0.12 m | 161 | 0.60 | passed | passed |
  | hostel29 (v4) | 0.23 m | 4 | 0.43 | passed | rejected, other clips |
  | `--check` of 14 Dec | 0.13 m | 45 | 0.27 | passed | rejected, other clips |
  | hostel29_v5 | 2.07 m | 0 | 0.02 | rejected | rejected |
  | hostel29_v7 | 22.2 m | 85 | 0.01 | rejected | rejected |
  | `--check` of 29 Nov | 5.51 m | 1 | 0.02 | rejected | not recorded |

- **Rule.** Over `MAX_APART` = 0.5 m the map is matched and mapped again within `--map-tries`, like a jump. Takes over the limit still pass if the steps and walls they saw already lie on each other (a wide straight staircase walked on both sides). No shared points is a warning in `report.json`, never a rejection. So are too few placed frames to compare. Different letters are never compared. If every attempt fails, the last map is built and the problem is in `report.json`, as before. `--check` reports it too, while the stairs can still be filmed again. It adds 2 to 3 s.
- **Conclusion and repeats.** 8 of 8 right, but the limits were chosen on these same maps, and all are one staircase in one building. Straight stairs, opposite sides, two staircases, repeated takes and a missing floor are covered by synthetic tests only (`test_staircheck.py`). A staircase doubled by less than 0.5 m, or filmed in one direction only, is not found.
- **A ninth map, not used to set the limits (Abhinav's side, 14 Dec 16:05).** Sharanga's fresh hand-over map of the same clips (job 489585, H200, 11 Dec), checked with this commit's `staircheck.py`: 0.15 m apart, 95 shared points, passed. Its walker reaches the whole filmed path and both floors, so passing is right. Its −11.7% landing (entry 02) is a separate question; see [STATUS, 14 Dec reply](STATUS.md#reply--abhinavs-side-14-dec-1630).
- **Real retry, 14 Dec, 15:01 to 17:44.** `map_until_clean` started on the failed map, in the Docker image with the network off, `--map-tries 3`. Matching was fresh each time.

  | Attempt | Mapping stage | Placed | Outcome |
  |---|---|---|---|
  | 1, the failed ZIP build | 61.9 min | 5,853 | rejected, exit 8: stairs 1.17 m apart, no shared points |
  | 2 | 80.5 min | 5,857 | rejected, exit 4: R01 jumps 43.8 m at 43 s and 43.1 m at 129 s, R07 7.5 m at 86 s |
  | 3 | 81.6 min | 5,857 | passed: no jumps, stairs 0.13 m apart with 111 shared points, floors 2.981 m against 3.000 m taped |

  Before its final adjustment, map 3 was 4 cm (median) and 20 cm (worst) from `hostel29_diag`. Not trained, so its walkable map and picture quality are untested.
- **Two attempts would not have been enough.** With `--map-tries 2` (README, runbook) this capture would have gone on with attempt 2, a worse map than the one first rejected, because the fallback builds the last map and not the best. One capture, one sequence; mapping differs between runs.
- **Open.** Abhinav's idea of matching the ends of each stairs take against the whole opposite take (`folders.keeper`) is not tried yet. It might prevent the fault rather than catch it.
- **Sources.** `/root/namma-14dec/evidence/stairs/*.json` and `/root/namma-14dec/hostel_full.log` in WSL on the 5090 laptop.

### 00 · 9 Dec, 07:51 · Faster mapping: fewer refinements, sparser global adjustment, GPU bundle adjustment (Caspar)

Mapping takes 4 to 4.5 h of a 5 h build, nearly all of it global bundle adjustment on the CPU. Which setting cuts that without bending the map?

- **Setup.** cpu2's saved features and matches mapped again with one change each (`jobs/mapper_speed.sbatch`, `jobs/mapper_speed2.sbatch` on Sharanga), then align, scale, fold check, the ARCore check on simulated tracking (experiment 03) and `setup/sharanga/compare_runs.py` against cpu2. Baseline: the same remap with today's settings took 237 and 242 min on 32 CPU cores (cpureuse1, cpureuse2).
  - `speedA` (job 488524, 32 CPU cores): `--Mapper.ba_global_max_refinements 1` (default 5).
  - `speedB` (488525, 32 CPU cores): as speedA, and global adjustment only after the model grows by 60% (frames and points ratio 1.6, the fixed-interval triggers off).
  - `speedC` (488521, one H100, 12 cores): COLMAP 4.2.1's GPU bundle adjustment, Caspar, for local and global adjustment (`--Mapper.ba_local_backend CASPAR --Mapper.ba_global_backend CASPAR`). Caspar takes only SIMPLE_RADIAL and PINHOLE cameras, so the database camera was turned from OPENCV into SIMPLE_RADIAL first. Image `namma2.sif`, built from `setup/namma.def`.
- **Result.** Times are the whole sfm stage after matching: mapping, merge and undistortion.

  | Run | Time | Fold check | ARCore check | Against cpu2: scale, median, 95th pct, worst, frames over 0.5 m |
  |---|---|---|---|---|
  | speedA | 132 min | clean | passed | 0.9985, 5.0 cm, 13.4 cm, 22.7 cm, 0 |
  | speedB | 59 min | 5.0 m jump in R02 at 40 s, 2.2 m in R05 at 39 s | stopped (5 problems, scale off) | 0.962, 41 cm, 2.03 m, 3.27 m, 1,904 |
  | speedC | 32 min | 1.65 m jump in R02 at 137 s, 1.52 m in R04 at 35 s | stopped (10 problems) | 0.981, 24 cm, 1.15 m, 1.48 m, 1,135 |
  | speedD (Caspar again, job 488547) | 25 min | 11 jumps: 6.2 m and 5.9 m in R01 at 43 s and 128 s (cpu1's fold spots), 4.5 m and 5.7 m in R02, 1–2 m in R04, R06, R07 | stopped (16 problems) | 0.933, 70 cm, 3.44 m, 5.37 m, 4,045 |
  | speedE (Caspar a third time, 488548) | 29 min | 9.5 m and 10.4 m in R01 at 43 s and 129 s, 2.0 m in R02, 1.5 m in R06 | stopped (16 problems) | 0.832, 2.28 m, 15.5 m, 27.0 m, all 5,787 |
  | speedF (SIMPLE_RADIAL camera, usual CPU solver, 488549, 32 cores) | 166 min | clean | passed | 1.0056, 4.5 cm, 15.1 cm, 36.9 cm, 0 |
  | speedG (speedA again, 488551, 32 cores) | 118 min | clean | passed | 0.9969, 5.4 cm, 13.2 cm, 17.9 cm, 0 |
  | speedH (speedA again, 488563, H100 node, 12 cores) | 100 min | clean | passed | 0.9964, 3.2 cm, 7.2 cm, 10.3 cm, 0 |
  | speedI (one refinement and SIMPLE_RADIAL, 488657, 32 cores) | 61 min | clean | stopped: R01 at 124–131 s (0.43 m off over 0.7 m walked), R02 at 28–55 s (1.08 m over 5.1 m) | 1.0078, 9.1 cm, 33.6 cm, 75.5 cm, 131 |

  Clean maps of this capture differ from cpu2 by 2 to 4 cm median and 8 to 11 cm at the 95th percentile (experiments 04, 06, 07). speedA is a little further off but well inside what the viewer shows. speedB and speedC are bent, worst on the second-floor clips (c02 to c05).
- **Conclusion and repeats.** One global refinement in place of five nearly halves mapping and stayed clean; sparser global adjustment and Caspar bent the map, and both checks stopped them. Caspar bent the map 3 times in 3, worse each time (24 cm, 70 cm, then 2.3 m median off cpu2), always folding at cpu1's R01 turns, so it is not used. The camera model is not to blame: SIMPLE_RADIAL with the usual CPU solver (speedF) gave a clean map, and in 166 min against 237–242 for OPENCV, with the same reprojection error (0.86 px median). One refinement held on its repeat (speedG: clean, 118 min, 5.4 cm median off cpu2, 18 cm worst), so `sfm.py` now passes `--Mapper.ba_global_max_refinements 1`: mapping in about half the time. On an H100 node with 12 cores, the machine a venue build would use, it was clean again (speedH: 100 min, 3.2 cm median, 10 cm worst): 3 clean maps in 3. In speedH the two floors mapped in parallel in 60 min, placing the other frames took 10 min, and the final adjustment of the merged model took 29 min, now the next biggest step. The two changes together (speedI) mapped in 61 min but bent mildly at the usual blank-wall turns (R01 at 128 s, R02 at 40 s): 9 cm median, 75 cm worst. The fold check passed it; only the ARCore check stopped it. So the camera stays OPENCV. A bend this small is what the fold check alone misses, which is why the venue capture needs the phone's tracking log.
- **Follow-up, final adjustment iterations (job 488752, 12 CPU cores on node2).** speedH's merged model adjusted again with 10, 15 and 30 solver iterations (`jobs/final_ba.sbatch`):

  | Iterations | Time | Mean error after | Against cpu2: median, 95th pct, worst |
  |---|---|---|---|
  | 10 | 8.6 min | 0.67596 px | 5.6 cm, 16.9 cm, 32.7 cm |
  | 15 | 13.9 min | 0.67587 px | 4.6 cm, 13.0 cm, 20.0 cm |
  | 30 | 34.2 min | 0.67578 px | 3.2 cm, 7.3 cm, 10.3 cm (same as speedH) |

  The mean error is flat after 10 iterations, but the cameras keep moving: 10 iterations leave cameras up to 33 cm from where 30 put them. The mean error is the wrong stopping signal; positions are the right one. The setting stays at 30.
- **Follow-up, picture quality of one refinement (jobs 488760–488763, 10 Dec).** Storey 2 trained as in experiment 01 (all frames, same 42 held-out views, seed 42) on the poses of each clean map:

  | Map | Global refinements | PSNR | PSNR, colour-corrected | SSIM | LPIPS |
  |---|---|---|---|---|---|
  | cpu2 | 5 | 23.21 | 25.31 | 0.909 | 0.218 |
  | cpu3 | 5 | 23.17 | 25.32 | 0.908 | 0.223 |
  | speedA | 1 | 23.09 | 24.91 | 0.909 | 0.223 |
  | speedG | 1 | 23.18 | 25.17 | 0.910 | 0.222 |
  | speedH (H100 node, as at the venue) | 1 | 23.09 | 25.15 | 0.908 | 0.220 |

  SSIM and LPIPS are within the five-refinement pair's own spread. PSNR is 0.07 dB lower on average (0.24 dB colour-corrected; speedH 0.17). That is less than training on every second frame costs (0.37 dB corrected, experiment 01), and one seed each. Decision: one refinement stays. It saves about 2 h per mapping attempt, which is what lets a retry fit the night of 16 Dec; a retry that saves a venue is worth more than 0.2 dB.
- **Sources.** Sharanga `runs/trainab_{cpu2,cpu3,speedA,speedG,speedH}/storey2/train_stride1/metrics.json`, `runs/speed{A..F}/info.txt` and `path_check.json`, `namma_cmp.4885{46,57,62}.out`, `namma_cmp.488656.out`, `namma_cmp.4887{06,51,59}.out`, `tmp/arcore_test/speed{A..I}.json`, `namma_speed.48852{1,4,5}.out`, `namma_speed.4885{47,48,49,51,63}.out`, `namma_speed.488657.out`.

### 01 · 9 Dec, 06:11 · Training frames: every frame, every second, every fourth

Do more training frames make a better model, scored on views the model was not trained right next to?

- **Setup.** Job 488519 (`setup/sharanga/train_frames_ab.sbatch`), one H100. cpu2's poses; every second placed frame undistorted with no cap (1,678 per storey), aligned and scaled as before (floors 3.005 m apart against 3.000 m taped). Storey 2 (first floor and its stairs) trained three times with the defaults: 30,000 steps, 1.5M Gaussian cap, data factor 2, seed 42, no grid. All three held out the same 42 views (every 40th), and the 4 views on each side of each were kept out of training (`train.py --holdout-gap 4`), so the nearest training view from the same walk is about 1.7 s away. `--train-stride` 1, 2 and 4 picked the training views.
- **Result.**

  | Training views | PSNR | PSNR, colour-corrected | SSIM | LPIPS | Time |
  |---|---|---|---|---|---|
  | 1,304 (all) | 23.21 | 25.31 | 0.909 | 0.218 | 6.4 min |
  | 652 (every second) | 23.05 | 24.94 | 0.906 | 0.221 | 6.2 min |
  | 326 (every fourth) | 22.10 | 24.03 | 0.893 | 0.241 | 6.2 min |

  All three reached the 1.5M cap. Time includes export and evaluation.
- **Conclusion and repeats.** One seed, one floor. Going from every second frame to all of them gained 0.16 dB (0.37 dB corrected); going from every fourth to every second gained 0.95 dB. More frames help, with diminishing returns, and cost no training time at a fixed step count, only RAM and undistortion. This supports the 6 Dec default of no cap. Round 2's 2,000 cap gave about 965 per floor, between the first two rows. These scores are lower than the usual held-out figures because no view next to a scored one trained; quote them only with that said.
- **Sources.** Sharanga `runs/trainab_cpu2/info.txt`, `storey2/train_stride{1,2,4}.log` and `metrics.json`.

### 02 · 9 Dec, 06:18 · Hand-over ZIP on a clean folder

Does the organizers' ZIP run from an empty folder with one command?

- **Setup.** Job 488520, one H100, 12 cores. `namma_space.zip` (31 MB, from `setup/make_handover.sh` at `4566889`) unzipped into an empty folder. `NAMMA_SIF` pointed at `namma2.sif`, which job 488516 built from the ZIP's own recipe, `setup/namma.def`, in 25 min 40 s on 16 CPU cores. Then `bash namma.sh test/sample test/sample/measurements.json --id sample --name Sample --steps 7000`.
- **Result.** Exit 0 after 7 min 10 s. `output/site` held the viewer and the scene: `storey1.spz` (4.2 MB, 224,842 splats), `nav.bin`, `manifest.json`, `tour.json`. The walker reached 9.5 of 12.4 m² walkable. 91 MB written.
- **Conclusion and repeats.** One run. Machine check, container, pipeline, gates and the site copy work with nothing from our other runs visible. Not tested: `namma.sh` building the image itself, Docker, a machine other than Sharanga, and the full hostel capture through `namma.sh`.
- **Sources.** Sharanga `namma_handover.488520.out`, `namma_build.488516.out`.
- **Follow-up, full hostel capture from the ZIP (job 489585, 11 Dec).** ZIP from `305b6b5` (one global refinement), unzipped into an empty folder on one H200 NVL with 12 cores of an EPYC 9355 node (gpunode7), `namma2.sif`. The 40 s sample first, then all eight 29 Nov clips with the default settings.

  | Stage (hostel, 5,920 frames) | Took | Expected (`expected_minutes`) |
  |---|---|---|
  | Frames | 3.4 min | 5 min (fixed) |
  | Features and matching | 21.8 min (features 1.2, sequential matching 19.8) | 39 min |
  | Mapping, first attempt, clean | 45.2 min: both floors at once, 37.2 min (3,375 frames) and 42.3 min (3,466); placing the rest 0.1; merge and final adjustment 2.0; undistortion 0.7 | 231 min |
  | Align, scale, fold check | 0.3 min | |
  | Training | 19.9 and 20.0 min a floor | 40 min a floor |

  The map placed 5,857 of 5,920 frames (98.9%), first attempt, fold check clean; the stairs gave 3.019 m against 3.000 m taped (+0.6%). Held-out PSNR 24.77 and 24.31 dB. Then both runs stopped in `storeys.py eval`, scoring the merged model, with `AttributeError: holdout_gap` (the sample after 5 min, the hostel after 111 min): nav, export and the checks never ran, so neither ended with a scene. Fixed in `506d48e`, which also turns a scoring failure into a report problem. The interrupted run did not establish publication.
- **Resume, 11 Dec, job 492643.** The older strict launcher reused completed models and skipped merged scoring. Navigation took about 17 s, export 15 s and walking plus tape checks about 4 s. In 69 s the hostel reached the checks. All 3,915 camera positions were near reachable floor, yet the landing measured 132.5 cm against 150 cm (−11.7%, outside the 10% tolerance). Stair width was 102.5 cm against 150 cm, a less reliable estimate with railings. The hostel exited 7 with `published: false`. Only the sample exited 0 and published. The batch wrapper ended on a successful listing, hiding the failure. Verify the actual report and served files.
- **Landing, 14 Dec.** Not a doubled staircase: the stair-join check passes this map (entry 88). Both takes put the landing at 132.5 cm, the points under it agree within 10 cm, and both flights have the same slope, so the map is not bent at the stairs. The landing sits at 0.44 of the rise, where 9 risers below and 11 above would put it. The risers per flight were never counted; counting them on 14 Dec decides whether this map or the shipped one (152.5 cm) is off. Tool: `team/tools/landing_diag.py`.
- **Fresh sample, 12 Dec, job 495102.** Clean extraction of rehearsal tree `00f3e97` on an H200 NVL with four CPU cores and the existing 9 Dec SIF. CPU feature extraction and matching, GPU training. Total job time 8 min 9 s. All 241 selected frames registered, merged scoring completed on 16 held-out views, no reported problems, and the manifest, tour, grid and model matched the staged files. This tests the recovery for the earlier scoring crash on one room. It does not validate a new image, OCR, a second floor or the venue.
- **GPU rehearsal, 12 Dec, job 495113.** Used the same code archive with the 40 s sample, log header and survey added by `prepare_venue.py`. The separate `run_zip.sh` extracted into an empty job directory. On the H200 NVL with four CPU cores, default GPU matching, 7,000 training steps and the prebuilt 9 Dec SIF, Slurm elapsed time was 5 min 3 s. All 241 frames placed. The smoke test confirmed merged scores, a published report with no problems and four matching staged files. Headless Chrome loaded the retrieved site with no external requests. All WASD inputs moved the camera and two Escape presses paused and resumed. The far end of the short corridor has poor coverage. No POIs or second floor in this test. Source `audit12_00f3e97/gpu/namma_zip.495113.out`, input ZIP SHA-256 `0214020cb0f6d005c4774838ef6a6933d4e121556018567d691efe70934fef10`.
- **Planning estimate.** Matching allowance 39 min per 5,920 frames, mapping 100 min per largest 3,466-frame floor based on speedH, training 40 min per floor until timed on the target laptop, plus 15 min. For this hostel with GPU matching the estimate is 3.9 h for one map, 6.2 h for two and 8.5 h for three. Optional processing, queues and a training retry are extra.
- **Sources.** Sharanga `namma_handover.489585.out`, `namma_handover_resume.492643.out`, `handover_test/489585/namma_space/output/work/hostel/report.json`, `audit12_00f3e97/namma_zip.495102.out`.

### 03 · 9 Dec, 04:22 · ARCore check on simulated phone tracking

Does comparing the map with the phone's own tracking separate sound maps from folded or bent ones?

- **Setup.** `pipeline/arcore.py` (`c206f1e`). No phone log exists yet, so per-take pose files were made from the clean map cpu2 (`tmp/arcore_test/mk.py` on Sharanga): 30 Hz, each take with its own random heading and origin, heading drift of 1.5° per 10 m walked, scale 1% off, 1 cm jitter and three tracking dropouts. Every hostel map was checked against them.
- **Result.** Passed the 8 maps that the comparison with cpu2 calls sound: cpu2, cpu3, fresh2, cpureuse1, speedA, speedF, speedG and speedH. Stopped all 11 others: cpu1 (3 problems), fresh1 (8), fresh3 (4), reuse1 (3), reuse2 (3), cpureuse2 (8), speedB (5), speedC (10), speedD (16), speedE (16) and speedI (2). The folded maps disagree with the phone by 13.5 to 19.3 m over 15 s in R01. fresh3's bend shows as 1.13 m over 5 s at R01 28 to 58 s. About 6 s per map.
- **Conclusion and repeats.** On these 19 maps it agrees with the comparison every time. Once it caught a bend the fold check missed: speedI (9 cm median, 75 cm worst off cpu2, no jump) disagreed with the phone by 1.08 m over 5.1 m walked in R02. The simulated tracking was made from cpu2 itself, so sound maps fit it more closely than they will fit a real phone. Real drift, scale and timing are tested on the OnePlus on 13 Dec.
- **Sources.** Sharanga `tmp/arcore_test/*.json`, `namma_arc.488552.out`, the `namma_cmp` outputs of experiment 00; `pipeline/test_arcore.py`.

### 04 · 8 Dec, 17:27 · Repeat GPU mapping, and remapping a folded run's matches three times

How often does a fresh GPU map fold, and does remapping a folded run's saved matches fix it?

- **Setup.** Same 5,920 frames and settings as experiments 05 and 07. `fresh2` (job 483812) and `fresh3` (483813): fresh GPU features and matching on one A100 80 GB with 16 CPU cores. `reuse1` (483814, H100, 12 cores), `reuse2` (483815, A100, 16 cores) and `cpureuse2` (487766, node12, 32 CPU cores): fresh1's saved features and matches mapped again. Each was then aligned, scaled and fold-checked, and compared with cpu2 by `setup/sharanga/compare_runs.py`.
- **Result.** `fresh2` was clean: no jumps, 5,858 of 5,920 frames placed (98.9%), and against cpu2 a scale of 0.994, median 3.7 cm, 95th percentile 11.1 cm and worst frame 18 cm, with none over 0.5 m. `fresh3` was rejected (exit 4) for a 1.27 m jump in R01 at 128.8 s, the same turn as the folds. It had no 43 m fold but came out bent: against cpu2 a scale of 0.999, median 26 cm, 95th percentile 58 cm, worst 1.0 m in R01 and 415 frames over 0.5 m. All three remaps repeated fresh1's folds almost exactly: R01 43.4–43.7 m at 42.9–45.4 s and 42.9–43.2 m at 128.3–128.9 s, and R07 7.5 m at 85.9–86.1 s; cpureuse2 also jumped 1.9 m in R05. Against cpu2 they had a scale of 0.48 and a median of 4.4 m. Time on the A100: features 2 min, matching 33 min, mapping and merge about 4 h 25 min, 5 h 03 min for the whole job. The remaps took 269 min on the H100 node, 255 min on the A100 node and 242 min on 32 CPU cores.
- **Conclusion and repeats.** Fresh maps of this capture: 3 clean (cpu2, cpu3, fresh2), 2 folded (cpu1, fresh1) and 1 bent (fresh3), every failure at the same turns. Remaps of a folded run's matches: 1 clean in 4 (cpu1's once, fresh1's 0 of 3), so fresh1's fold is in its matches. On a GPU, features and matching are about 35 min of a 5 h attempt, so remapping saves little, and `run.py` now matches afresh on every retry. Mapping is CPU-bound at about 4–4.5 h for 5,920 frames on any of these machines, so a retry doubles the build time. The failing turns are blank-wall turns (frames in `Deliverables/fold_spots/`); the SOP draft has a rule against them since 8 Dec.
- **Sources.** Sharanga `namma_map.483812`–`483815.out` and `namma_map.487766.out`; `runs/<run>/info.txt`, `path_check.json` and `sfm/sfm_report.json`; `tmp/compare_8dec.out`.

### 05 · 7 Dec, 02:17 · Fresh GPU mapping on Sharanga (H100)

Does GPU matching change how often a fresh map folds, and how much time does it save?

- **Setup.** Sharanga job 483811 (run `fresh1`), gpunode6, one H100 80 GB, 12 CPU cores (the most `qos_gpu_h100` allows per job). Same 5,920 frames and settings as experiment 07. SIFT extraction and matching ran on the GPU. Mapping runs on the CPU in either case.
- **Result.** Folded. 5,858 of 5,920 frames were registered in one model. Storey 2 placed 3,361 of 3,375 frames and storey 3 placed 3,418 of 3,466. The fold check found jumps of 43.7 m (42.9 to 45.4 s) and 43.1 m (128.6 to 128.8 s) in R01_FF_Corridor, 7.5 m in R07_FF_CommonRoom (85.9 to 86.1 s) and 1.6 m in R05_Stairs_SF-FF. The run stopped before training (exit 4). Floors were 2.964 m apart against 3.000 m taped (−1.2%), and the median reprojection error was 0.90 px. Against cpu2 the fitted scale was 0.48, the median 4.4 m, and 5,784 of 5,791 common frames were over 0.5 m. The fold spoils the whole-map fit. Features and matching took 39 min (CPU: about 152 min). Mapping took 3 h 40 min (CPU: about 220 min on 32 cores). The job took 4 h 20 min (CPU: 6.2 h).
- **Conclusion and repeats.** One run. Fresh maps now stand at 2 clean and 2 folded. Both folds are in the same clips with nearly the same size (cpu1 jumped 43.6 m and 43.2 m in R01 and 7.2 m in R07). The folds are not spread at random across the map, so R01 and R07 hold a weak spot that the mapper gets wrong about half the time. One guess, not yet checked, is look-alike stretches of corridor. The GPU saves about 2 h of matching, and mapping stays CPU-bound. Still queued: `fresh2` and `fresh3` (A100), plus `reuse1` (H100) and `reuse2` (A100), which remap fresh1's saved matches.
- **Sources.** Sharanga `namma_map.483811.out`; `runs/fresh1/info.txt`, `path_check.json` and `sfm/sfm_report.json`; `setup/sharanga/compare_runs.py runs cpu2 fresh1`.

### 06 · 6 Dec, 16:00 · Remapping a folded run's saved matches

Does a fold come from the matches or from the mapping?

- **Setup.** Sharanga job 483908, node5, 32 CPU cores. cpu1's features and matches (the run that folded) mapped again with the same settings as experiment 07, then align, scale and fold check. Compared with cpu2 by `setup/sharanga/compare_runs.py`.
- **Result.** Clean: no jumps in the 8 videos. 5,791 of 5,920 frames placed (97.8%), floors 3.008 m apart against 3.000 m taped (+0.3%). Mapping took 236.6 min. Against cpu2: median 3.0 cm, 95th percentile 8.7 cm, worst frame 12.6 cm, fitted scale 0.9946, no frame over 0.5 m.
- **Conclusion and repeats.** One run. The same matches gave a 43 m fold in cpu1 and a clean map here, so the mapper itself is not deterministic. On 30 Nov two remaps of the same matches repeated the same fault, so a remap is not guaranteed to fix a fold. Both remapping and fresh matching can give a clean map.
- **Sources.** [STATUS.md, 6 Dec 16:00](STATUS.md), Sharanga `namma_map.483908.out`, `tmp/compare_reuse.json`.

### 07 · 6 Dec, 11:30 · Fresh CPU mapping on Sharanga

How repeatable is every-frame mapping from scratch?

- **Setup.** 29 Nov hostel, 5,920 frames, CPU COLMAP on 32 CPU cores. CPU SIFT mode came in at `a35f15b`. The results were recorded in `616fce0`.
- **Result.** All three placed 5,791 frames (97.8%) in one model. cpu1 jumped 43.6 m and 43.2 m in R01 and 7.2 m in R07, and stopped before training with exit 4. cpu2 and cpu3 agreed after a similarity fit to median 1.9 cm, 95th percentile 7.7 cm and worst frame 11.8 cm. Scale was within 0.5%. Features took about 5 min, matching about 147 min and mapping plus merge about 220 min. Total 6.2 h, or 7.7 h for the folded run.
- **Conclusion and repeats.** Three fresh runs, 2 clean and 1 folded. The clean maps agree. The team called for GPU matching at the venue. Re-mapping cpu1's saved matches was in progress as job 483908.
- **Sources.** [STATUS.md, lines 5–11](STATUS.md#L5-L11), [round3_readiness.md, lines 79–81](round3_readiness.md#L79-L81), [setup/sharanga/mapping_repeat.sbatch, lines 1–45](../setup/sharanga/mapping_repeat.sbatch#L1-L45).

### 08 · 6 Dec, 11:30 · Reprojection-error reporting

Did the very large mean indicate damaged camera poses?

- **Setup.** Same Sharanga runs. `sfm_report.json` after storey merge. Report change `616fce0`.
- **Result.** Mean was about 1e149 px before filtering. 4–11 points had COLMAP's unset error value. Filtered mean 0.97 px and median 0.86 px.
- **Conclusion and repeats.** The unset values spoiled the mean. Positions were unaffected. The source reports the diagnostic across the repeatability runs.
- **Sources.** [STATUS.md, lines 5–11](STATUS.md#L5-L11).

### 09 · 6 Dec · Person-mask false detections and speed

How often does the detector mask stationary objects, and what does CPU masking cost?

- **Setup.** Sharanga job 483920, 32 CPU cores, every 20th 29 Nov hostel frame, torchvision Mask R-CNN COCO person with masks grown about 1% of frame width. The check was reported in `b36ad73`.
- **Result.** Unit checks passed. 9 of 296 sampled frames had a false detection. The largest mask covered 2.6% of a frame. Time was 1.0 s per frame. Examples were clothes in a doorway and an object under the table-tennis table.
- **Conclusion and repeats.** One sample check. The source treats the sample as people-free. The Round 2 raw-video review found a person at about 1:51 in R02, and the later test does not say whether that frame was sampled. Recall, GPU speed and scene quality with people are still open.
- **Sources.** [round3_readiness.md, lines 149–156](round3_readiness.md#L149-L156), [setup/sharanga/people_check.sbatch, lines 2–13](../setup/sharanga/people_check.sbatch#L2-L13), [setup/sharanga/people_check.sbatch, lines 23–29](../setup/sharanga/people_check.sbatch#L23-L29), [STATUS.md, line 42](STATUS.md#L42).

### 10 · 5 Dec · Finalist browser survey

Which viewer behaviours were actually observed across finalist demos?

- **Setup.** Team browser survey using live desktop viewers. Browser hardware and common timing are unspecified. Competitor reconstruction metrics in the survey are their reported figures.
- **Result.** The team's hostel returned HTTP 200 and showed its corridor and stair pin after input. rpk showed a 7 m projector route and completed it. Nograss found Front door from `dor`, showed 3.1 m and moved to the target. Ply loaded a 1.88M-splat asset after a 307 then 200 and responded to forward input. EPIC SPACE moved from X 0.19, Z 0.20 to X −0.85, Z −0.88. A surveyed grid returned a 1.95 m route with five waypoints while all 32,656 primary cells were blocked, using its fallback. Matrix showed 15 named results and completed a 6.8 m walk. MAMM's reported demo returned 404.
- **Conclusion and repeats.** One survey with per-site spot checks. Guided walking and clear arrival feedback were useful in the review. The results do not measure relative reconstruction quality or device performance.
- **Sources.** [reference/finalists_survey_5dec.md, lines 44–93](reference/finalists_survey_5dec.md#L44-L93), [reference/finalists_survey_5dec.md, lines 120–151](reference/finalists_survey_5dec.md#L120-L151), [reference/finalists_survey_5dec.md, lines 185–197](reference/finalists_survey_5dec.md#L185-L197), [round3_readiness.md, lines 83–118](round3_readiness.md#L83-L118).

### 11 · 1 Dec · Desktop key taps and holds

What did the live hostel viewer do with desktop keyboard input?

- **Setup.** T3 Preview on the live scene while playing with canvas focus. W, A and S also tried with mouse capture. Separate Chrome check held each key for 450 ms with and without mouse capture.
- **Result.** Trusted events in Preview were about 3–7 ms apart. W left the position unchanged. A, S and D moved about 6–7 mm each. M opened the map. Chrome key holds moved the player.
- **Conclusion and repeats.** Two test conditions. Preview taps sometimes miss the frame that samples input. The physical-keyboard report is still open. The mouse-recapture fix covers a separate case.
- **Sources.** [round3_readiness.md, lines 5–11](round3_readiness.md#L5-L11).

### 12 · 30 Nov, 23:00 · Raw capture checksum

Did Drive receive the full capture package?

- **Setup.** `rclone check --checksum` against the laptop copies. The eight clips were also checked against the Desktop copies. Metadata inspection and the capture-log check preceded upload.
- **Result.** 13 matching files, 0 differences, 5,568,485,691 bytes and 12 CSV rows. Eight Desktop copies matched byte for byte. All eight had iPhone 13 / iOS 18.7.8 tags, 02:55 to 04:39 capture times and 4K 29.97 fps H.264.
- **Conclusion and repeats.** One upload verification. The phone filenames were previously reported as in the CSV, then corrected to Desktop filenames. Only the Desktop bytes were checked.
- **Sources.** [STATUS.md, lines 24–33](STATUS.md#L24-L33), [STATUS.md, lines 938–958](STATUS.md#L938-L958), [STATUS.md, lines 969–974](STATUS.md#L969-L974).

### 13 · 30 Nov, 22:48 · Map waypoint viewer release

Did the release with map waypoints still pass navigation checks?

- **Setup.** Live grid2 viewer, public snapshot `a96c9e2`. Map click sets a walking waypoint. Collision radius 11 cm. Place cards retain an explicit teleport action.
- **Result.** 34 unit tests, 75 browser checks and 1,560 hostel routes passed.
- **Conclusion and repeats.** One reported pass on this release.
- **Sources.** [STATUS.md, lines 1003–1007](STATUS.md#L1003-L1007).

### 14 · 30 Nov, 22:10 · Navigation shortcut viewer release

Did the shortcut, map instructions and Escape-to-resume pass?

- **Setup.** Live grid2 viewer, public snapshot `90238c3`.
- **Result.** 34 unit tests, 71 browser checks and all 1,560 hostel routes passed.
- **Conclusion and repeats.** One reported pass on this release.
- **Sources.** [STATUS.md, lines 997–1001](STATUS.md#L997-L1001).

### 15 · 30 Nov, 20:47 · Public viewer build match

Did the public snapshot build match the deployment?

- **Setup.** Grid2 with the public `5ad3ee7` snapshot and rebuilt viewer.
- **Result.** Viewer files matched. All 34 unit tests and 1,560 routes passed, 800 across floors, 0 blocked.
- **Conclusion and repeats.** One reported check of this snapshot.
- **Sources.** [STATUS.md, lines 982–986](STATUS.md#L982-L986).

### 16 · 30 Nov, 19:40 · Walker traps and body radius

Did the walker stop getting stuck in grid2 floor dips?

- **Setup.** Grid2, viewer `625751b`. Drop limit 0.5 → 0.3 m, body radius 0.20 → 0.15 m. Independent worktree replay moved in eight directions, one 5 cm cell per step, and checked return paths.
- **Result.** Reach 73.7 / 72.6 m², up from 65.6 / 64.6. Routes 1,560 / 1,560, 0 blocked. Old code had 4 no-return places totalling 0.03 m², with two 41 to 42 cm dips in the FF common room. New code had none over 158.6 m² entered. Stuck floor area rose from 2.89 to 3.72 m², with a 2.65 m² patch at (0.14, 3.49). 34 unit tests and a production build passed. The first check also ran 70 browser checks.
- **Conclusion and repeats.** Two checks reproduced reach and route counts. The smaller body fits more cells, which raised the stuck-area measure. The independent replay covered its chosen step length. It did not exercise the rescue code.
- **Sources.** [STATUS.md, lines 928–934](STATUS.md#L928-L934), [STATUS.md, lines 962–966](STATUS.md#L962-L966).

### 17 · 30 Nov, 16:25 · Saved-matches remap

Can the supported reuse option reproduce diag's camera map?

- **Setup.** `reuse-matches-2`, merged as `0b611f5`, every frame on a copy of diag's database, then align, scale and fold check. Partly alongside v8 training and the sample run. No training.
- **Result.** 165.6 min mapping. 5,857 / 5,920 placed, floors 3.001 m apart, camera heights 1.326 / 1.324 m, no jumps and no frame removed. Same 5,857 frames as diag. Fit scale 1.0009, median 2.3 cm, RMS 4.7 cm, 95% within 11.8 cm, max 18 cm. Floor medians 4.7 and 2.1 cm, stairs 1.6 to 1.8 cm.
- **Conclusion and repeats.** Two clean mappings from these matches with every frame, counting diag. An earlier every-2nd-frame mapping from the same matches failed. The source leaves the dependence on the matches and sample density open.
- **Sources.** [STATUS.md, lines 856–869](STATUS.md#L856-L869), [STATUS.md, lines 910–916](STATUS.md#L910-L916).

### 18 · 30 Nov, 14:48 · Fresh-clone sample

Does the public README command work on a fresh clone?

- **Setup.** Public snapshot `709d459`, 40 s single-floor sample. Existing Python environment and viewer modules. Same video as the cleanup sample.
- **Result.** Exit 0 in 8 min, 241 / 241 frames placed, camera height 1.450 m, no path jumps, export and walkcheck complete. Four plain unit-test files passed. The file count was first written as 90 and corrected to 91.
- **Conclusion and repeats.** One fresh-clone run, plus the earlier checkout run. The setup script was not rerun.
- **Sources.** [STATUS.md, line 66](STATUS.md#L66), [STATUS.md, lines 903–908](STATUS.md#L903-L908), [STATUS.md, line 916](STATUS.md#L916).

### 19 · 30 Nov, 14:15–14:40 · v8 build versus grid2

Did the denser-turn map lead to a better final scene?

- **Setup.** v8 continued on `c47654e` with `--grid` after the guard stopped it and a frame was removed. Old `--train-max 2000` selected every 4th frame for v8. Grid2 is the comparison build on diag poses.
- **Result.** v8 took 187 min to map and exited 0 in 74 min after continuing, about 4 h 20 min end to end. Comparing grid2 with v8, placed 5,857 / 5,920 (98.9%) vs 6,077 / 6,166 (98.6%). FF / SF reach 65.6 / 64.6 vs 69.8 / 71.0 m². Stuck 2.89 vs 1.13 m². Landing +0.4% vs +1.2%. Corridor −4.0 / −1.5% vs −1.5 / −1.5%. Stair width −31.7% each. Colour-matched PSNR 27.06 / 26.77 (141 / 143 views) vs 26.52 / 26.54 (108 / 112 views). Training images 980 / 997 vs 750 / 780. Both 1,560 / 1,560 routes. POI fit RMS 0.09 m, median 5 cm, then local shifts median 6 cm and at most 14.5 cm, snap at most 9 cm. All 40 placed.
- **Conclusion and repeats.** One v8 build, interrupted once. Two reviewers saw nearly identical renders at 23 of 24 path points. v8 was rougher in some views. The held-out sets differed. Grid2 stayed live. v8 reached more floor and independently recovered a similar layout.
- **Sources.** [STATUS.md, lines 834–841](STATUS.md#L834-L841), [STATUS.md, lines 873–896](STATUS.md#L873-L896).

### 20 · 30 Nov, 13:20 · Viewer separator fix

Did fixing the double-encoded separator preserve the live viewer checks?

- **Setup.** Grid2 restaged with viewer fix `864a311`.
- **Result.** 33/33 unit tests and 70/70 browser checks. Staging passed. Bad bytes absent from the live bundle.
- **Conclusion and repeats.** One reported retest.
- **Sources.** [STATUS.md, lines 843–846](STATUS.md#L843-L846).

### 21 · 30 Nov, 13:00 · v8 denser turns and isolated-frame rule

Does targeted denser sampling avoid the corridor folds and can the guard recover one misplaced frame?

- **Setup.** Fresh 29 Nov clips, `fd71d01`, every frame, 6 fps elsewhere. `--dense R01_FF_Corridor=39-49@12 --dense R01_FF_Corridor=125-133@12 --dense R02_SF_Corridor=36-48@12 --dense R02_SF_Corridor=131-142@12`. Guard change `c47654e`, merged as `3036b6c`.
- **Result.** 6,078 / 6,166 placed (98.6%) before filtering. Floors 3.026 m apart, camera heights 1.334 / 1.308 m (2%). No fold. Exit 4 for `c02_00096.jpg` at 0:16.0, out 4 m and back 0.3 s later. For 5,657 time-paired frames, fit scale 1.0014, median 5.0 cm, RMS 10.6 cm, 95% within 19 cm. SF median 4.5 cm, stairs 3 cm, FF 9.5 cm with 95% within 28 cm. Corridor lengths 43.7 and 43.3 m. Removing the single frame let v8 pass. v4, v5 and v7 still failed the guard and diag passed unchanged.
- **Conclusion and repeats.** One denser-turn run. Three clean-start maps without denser turns went wrong, including two every-frame runs. The isolated-frame rule was added after seeing v8's failure. It drops at most three per capture and never two in a row.
- **Sources.** [STATUS.md, lines 735–739](STATUS.md#L735-L739), [STATUS.md, lines 834–851](STATUS.md#L834-L851), [STATUS.md, lines 856–861](STATUS.md#L856-L861).

### 22 · 30 Nov, 12:35–12:55 · Grid2 first-floor exposure correction

Does the grid improve the first floor on the same input?

- **Setup.** Diag FF poses, frames and training settings plus `--grid`. SF SPZ reused byte for byte from diag-grid. Same nav, tour, manifest and POIs. Both training jobs overlapped v8 mapping.
- **Result.** FF held-out 27.06 dB corrected and 24.49 uncorrected on 141 views, SSIM 0.942 and corrected LPIPS 0.242. Diag FF uncorrected 27.77. Training including eval and export 38.6 min FF / 39.5 SF. Diag floors reported as 23.3 / 22.6 min here. Routes 1,560 / 1,560, 0 blocked, reach 65.6 / 64.6 m² and 2.89 m² stuck. Staging checked all 40 POIs and 24 path views.
- **Conclusion and repeats.** One run per setting. The gsplat render comparison found gains at p1, p4, p19, p21 and p22, with faint tints in some views and the p20 floor smear still present. p23 fell outside the FF render selection. Viewer review agreed on the build and grid2 went live. Corrected and uncorrected PSNR describe different scores.
- **Sources.** [STATUS.md, lines 815–832](STATUS.md#L815-L832), [STATUS.md, line 49](STATUS.md#L49).

### 23 · 30 Nov, 11:52–12:15 · Diag-grid second-floor exposure correction

Does `--grid` clear the p7 smear without a new map?

- **Setup.** Same diag SF scene, frames and trainer as before. `--steps 30000 --cap-max 1500000 --data-factor 1 --lpips download` plus `--grid`. FF SPZ and nav reused. 11 SF path points from p6 to p16.
- **Result.** p7 smear gone. p6, p8, p10 and p15 improved. Some white walls took faint pink or green tints. PSNR 24.27 dB uncorrected and 26.77 corrected vs diag 27.93. SSIM 0.938 vs 0.941, LPIPS 0.251 each. SF SPZ 20.7 MB. Routes 1,560 / 1,560 with 0 blocked. Staging checked 40 POIs and 24 path views. No visible exposure jump from p16 to p17.
- **Conclusion and repeats.** One training run per setting on this floor. Both render and viewer reviews preferred the grid. It became the pipeline default at `207be47`. The held-out frames keep their exposure, which changes the interpretation of PSNR.
- **Sources.** [STATUS.md, lines 789–812](STATUS.md#L789-L812).

### 24 · 30 Nov, 10:50 · Saved-matches input checks

Does reuse mode reject missing or mismatched inputs and skip matching when it can?

- **Setup.** `5cf9206`, `run.py --redo sfm --reuse-matches`, mapping stubbed.
- **Result.** Missing database stopped. The matching database went straight to mapping. A database for other frames was refused. A normal run still matched. Unit tests passed.
- **Conclusion and repeats.** One stubbed test set. The 16:25 entry covers the actual remap.
- **Sources.** [STATUS.md, lines 775–779](STATUS.md#L775-L779).

### 25 · 30 Nov, 10:10–11:08 · HQ frame-count and schedule trial

Do more frames and a longer, otherwise similar retrain improve diag?

- **Setup.** Diag poses, every 2nd placed frame instead of every 3rd. 2,929 images vs 1,953. `--steps 45000 --schedule-steps 45000 --data-factor 1 --patch-size 0`, no grid. Restarted at cap 1.5M. Undistorted camera agreed to the last digit and 40 sampled images matched byte for byte.
- **Result.** FF HQ 26.73 dB on 211 views, diag 27.77 on 141. On 71 shared views HQ 26.84 vs diag 27.46. 10th percentile 19.6 vs 22.5 dB. HQ stayed at 37% visible by step 14,300. SF stopped at step 25,300 of 45,000 before the grid comparison.
- **Conclusion and repeats.** One completed floor. The source found no gain here. Frame count and schedule changed together. The SF run yielded no final metrics. The HQ post gives 1,953 for the earlier input total. The later grid2 table gives 980 / 997 training images by floor. The notes do not reconcile the tallies.
- **Sources.** [STATUS.md, lines 735–751](STATUS.md#L735-L751), [STATUS.md, lines 762–765](STATUS.md#L762-L765), [STATUS.md, lines 780–792](STATUS.md#L780-L792), [STATUS.md, lines 839–841](STATUS.md#L839-L841), [STATUS.md, lines 879–887](STATUS.md#L879-L887).

### 26 · 30 Nov, 10:10 · HQ cap and opacity tests

Which cap and opacity settings keep the FF training stable?

- **Setup.** First HQ attempt cap 2.5M. Two 8,000-step tests on the same FF frames and 45,000-step schedule. Cap 2.5M with `--opacity-reg 0.0003` versus cap 1.5M with default regularisation.
- **Result.** Initial 2.5M attempt fell from 42% to 10% visible at steps 4,000–7,500, with rising loss. Diag held 37% at the same point. The lower-regularisation 2.5M test had 28% visible and 16.2 dB. The 1.5M test had 32% visible and 18.3 dB.
- **Conclusion and repeats.** One run each, scored early. 1.5M was chosen for the restart. The tests changed cap and regularisation together.
- **Sources.** [STATUS.md, lines 735–751](STATUS.md#L735-L751).

### 27 · 30 Nov, 10:00 · Second-floor p7 clip inspection

Was p7 caused by blur, a passerby or differing exposures?

- **Setup.** 135 R02 frames within 3 m of p7, x −11.6, from 0:18–0:28 and 1:00–1:13. Compared with the whole clip.
- **Result.** Median blur score 0.335, max 0.411, against clip median 0.330. Nobody walked through those frames. At 0:24–0:26 the outbound view became dark and yellow and the return pass was white.
- **Conclusion and repeats.** One inspection. Exposure was the suspected cause. The team kept the frames and tested the grid on the same inputs.
- **Sources.** [STATUS.md, lines 724–733](STATUS.md#L724-L733), [STATUS.md, lines 735–742](STATUS.md#L735-L742).

### 28 · 30 Nov, before 10:00 · Fresh v7 map

Would the race fix and fold guard allow a clean default build?

- **Setup.** `9ebe996`, empty folder, 29 Nov capture, every frame and fresh matches. New database copy per floor.
- **Result.** 5,858 / 5,920 placed, size check passed at 1.364 / 1.322 m. SF corridor jumped 21.7 m at 0:40 and 64.8 m at 2:16. R04 jumped 15.5 m and R05 jumped 25 m twice. Exit 4 at 08:46 before training.
- **Conclusion and repeats.** One fresh v7 run. The guard stopped the bad map automatically.
- **Sources.** [STATUS.md, lines 35–44](STATUS.md#L35-L44), [STATUS.md, lines 735–739](STATUS.md#L735-L739).

### 29 · 30 Nov, 09:05 · Live diag viewer performance

How quickly did the live viewer load and draw on the test laptop?

- **Setup.** RTX 4050 Laptop, Chrome, 1600×900, home Wi-Fi, live diag viewer.
- **Result.** 140–144 fps at the display cap. First view ready in 11–16 s.
- **Conclusion and repeats.** Reported range. The sample count was unspecified.
- **Sources.** [STATUS.md, lines 706–710](STATUS.md#L706-L710), [STATUS.md, lines 724–728](STATUS.md#L724-L728).

### 30 · 30 Nov, 08:45 · Diag deployment smoke checks

Did the staged scene and merged viewer pass?

- **Setup.** Diag with 40 POIs, viewer `fd17e18`, cleanup merge `878d1c2`.
- **Result.** 1,560 / 1,560 routes, 70/70 browser checks and 33/33 viewer tests. Production showed only diag and the old scene path returned 404.
- **Conclusion and repeats.** One reported deployment check.
- **Sources.** [STATUS.md, lines 706–711](STATUS.md#L706-L711).

### 31 · 30 Nov, 07:15 · POI transfer guards

Can names and locations move between compatible camera maps?

- **Setup.** Camera-centre fit followed by snapping to walker-reachable cells. Same-build, transformed-copy and v5 inputs.
- **Result.** Same-build 40 of 40 identical. A copy rotated by 30° and shifted matched the calculated locations. v5 refused at RMS 1.10 m against 0.15 m. The code also rejects on 95th percentile and outside scale 1 ± 0.01.
- **Conclusion and repeats.** Three input cases. The source accepted the transfer for matching maps and rejected v5.
- **Sources.** [STATUS.md, lines 700–704](STATUS.md#L700-L704).

### 32 · 30 Nov, 06:12–06:40 · Diag POI positions and routes

Are the mapped pins in the right order and reachable?

- **Setup.** 40 pins from `floorplan.json`, checked against sketches, visible door numbers and diag. Real route check and viewer spot checks.
- **Result.** 1,560 of 1,560 ordered routes reached, 800 across floors, 0 blocked. Five pins checked in the viewer. 40 ids and names matched. Nearest-walker moves at most 0.31 m and ended 0.4–0.7 m out. About half the 28 room numbers were too hard to read and used door order.
- **Conclusion and repeats.** One placement and route suite, followed by a second visual and file check. The signs and order supported 1xx on the first floor.
- **Sources.** [STATUS.md, lines 35–41](STATUS.md#L35-L41), [STATUS.md, lines 688–693](STATUS.md#L688-L693).

### 33 · 30 Nov, 06:40 · Washroom 11 appearance in diag

Did the source-video passerby remain recognisable in the scene?

- **Setup.** 16 views from the filmed path within 2.5 m of the doorway. Raw R02 checked around 1:51.
- **Result.** A dark smear appeared near head and shoulder height when looking into the door. The source reviewer could not recognise a person in any tested scene view.
- **Conclusion and repeats.** One visual review. The raw clip still showed a person from behind.
- **Sources.** [STATUS.md, line 42](STATUS.md#L42), [STATUS.md, lines 688–692](STATUS.md#L688-L692).

### 34 · 30 Nov, 06:03 · Fresh v6 database race

Could the trimmed build map the floors concurrently?

- **Setup.** Empty work folder, `2795e58`, 29 Nov capture. Both storey mappers initially opened the same database. Fix `9ebe996`.
- **Result.** Stopped at 06:03 with a database lock. One storey crashed. The fix used a separate copy per floor and stopped other mappers on a storey failure. Both behaviours were tested with the real mapper.
- **Conclusion and repeats.** One failed v6 run. Earlier runs escaped the race. The source gives no repeat count for the fix tests.
- **Sources.** [STATUS.md, lines 35–44](STATUS.md#L35-L44), [STATUS.md, lines 66–68](STATUS.md#L66-L68).

### 35 · 30 Nov, 05:55–06:00 · Diag insurance build

Did the clean saved-match poses train and walk through both floors?

- **Setup.** `hostel29-diag`, pipeline `606dae5`, worktree `3b3dcf2`. Copied diagnostic poses, frames and scale. Per floor, 1.5M cap, 30,000 steps, `--data-factor 1`, no exposure grid. First floor 980 training, 141 held out and 169,524 points. Resumed after the WSL disk outage.
- **Result.** At 1.0 m/s fold check, diag had no jumps vs v4's 3. Placement 5,857 (98.9%) vs 5,643 (95.3%). Per-floor PSNR 27.77 / 27.93 vs 22.32 / 27.01 dB. Diag merged floor-view scores 27.07 → 24.74 and 27.42 → 21.90. Diag reach 65.6 / 64.6 m² out of 100.1 / 105.4, vs v4 reach 83.0 / 71.3. Stuck 2.89 vs 15.84 m², with a 2.2 m² SF patch at (0.14, 3.46). Landing +0.4% vs +1.6%, corridor −4.0 / −1.5% vs −1.5 / −1.5%, stairs width −31.7% vs −10.8%, camera height −9.2% vs −4.8%. Training reported as 52.0 min overlapping v5. A later note reports 23.3 and 22.6 min separately. Independent 24-view path review had 0 failed teleports and local smears at p7, p3/p4 and p15/p20.
- **Conclusion and repeats.** One completed build with a resume. Two visual checks agreed on the sharp, single corridors and accepted the build over v4. The source attributes the smaller reach area to narrower ground and treats the stairs-width and camera-height numbers as unexplained. No common timing basis is given for the 52.0 min total and the later floor times.
- **Sources.** [STATUS.md, lines 47–67](STATUS.md#L47-L67), [STATUS.md, lines 76–84](STATUS.md#L76-L84), [STATUS.md, lines 126–129](STATUS.md#L126-L129), [STATUS.md, lines 670–686](STATUS.md#L670-L686), [STATUS.md, line 823](STATUS.md#L823).

### 36 · 30 Nov, 05:55 · Cleanup README sample

Does a single-floor video run to the viewer through the trimmed command?

- **Setup.** `2795e58`, 40 s common-room `test/sample`, on the capture laptop. Earlier `a87d508` attempt interrupted by the WSL disk outage.
- **Result.** Finished in 4 minutes, exit 0. 241 / 241 placed, 1.450 m camera height, 34.0 dB on 16 held-out views. All Python tests including CUDA and SPZ, and 31 viewer tests passed. The outage attempt had reached training with 241 / 241 and 1.450 m. Two-floor scale through the trimmed command reproduced ×1.308788.
- **Conclusion and repeats.** One completed checkout run and one interrupted attempt. The public clone run later repeated placement and scale.
- **Sources.** [STATUS.md, lines 47–68](STATUS.md#L47-L68), [STATUS.md, lines 71–85](STATUS.md#L71-L85).

### 37 · 30 Nov, 05:40 · Fresh v5 map

Does every-frame mapping from raw clips reproduce diag without saved matches?

- **Setup.** `606dae5` in worktree `3b3dcf2`, all eight 29 Nov clips, empty work directory, new matches and every frame.
- **Result.** 5,857 / 5,920 placed. Camera heights 1.277 / 1.323 m and floors 2.954 m apart. SF jump 5.38 m at 0:40.3 across 4.46 s against diag 0.54 m. SF corridor 48.5 m vs diag 43.3 m. Training reached step 1,500 before the disk outage at 05:23:46. The 1.5 m/s path check passed the 1.2 m/s jump. A later 1.0 m/s check rejected it.
- **Conclusion and repeats.** One v5 run. It had no in-command fold guard. A manual check rejected the map. Matching from scratch and mapping every frame did not guarantee a clean result.
- **Sources.** [STATUS.md, lines 71–76](STATUS.md#L71-L76), [Capture record](STATUS.md)

### 38 · 30 Nov, 05:15 · Scale and exit codes through `run.py`

Does the normal entry point apply the survey and stop before training on bad data?

- **Setup.** `e2079e8`, copies of finished poses, three FF clips, training stubbed. Earlier `6005ec1` tested `scale.py` separately and new floor codes.
- **Result.** No survey or no camera height each gave exit 2. Clean diag at 145 cm produced height 1.450 m, passed the path check and propagated exit 7 from the stub. v4 refused with exit 4 and `--check` printed RE-FILM with three jumps. Diag FF needed ×1.124 after align. Earlier scale-only checks on v4 gave ×1.1392 with both floors, floors 0 / 3.006 m, and 1.450 m with FF only. Missing height stopped and left the scene unchanged. Floor-code unit tests passed.
- **Conclusion and repeats.** Multiple input cases. The 03:55 note called single-floor scale done. The 05:15 correction says the original `run.py` did not call it. The later sample is the real end-to-end single-floor check.
- **Sources.** [STATUS.md, lines 109–125](STATUS.md#L109-L125).

### 39 · 30 Nov, 04:40 · Fold guard calibration

Can the guard reject wrong geometry before training?

- **Setup.** `pipeline/foldcheck.py`, `c90f268` then 1.0 m/s limit at `2795e58`. Checks consecutive placed frames, gaps and travel against the camera heading. Data from v4, diag and later v5, plus synthetic paths.
- **Result.** At 1.5 m/s the guard rejected all three v4 jumps and passed diag's 8 clips, whose largest gap step was 1.39 m in 4.0 s. A rule limited to over 1 m within 1 s found only one v4 jump. R07 jumped 11.87 m in 1.04 s at 1:18. The 1.0 m/s threshold rejected v4 and v5 and passed diag. Unit tests covered proper turns with 0–10 s gaps, folds with 0–25 s gaps, a 1.2 m jump and a gap just over 1 s.
- **Conclusion and repeats.** Several real maps and synthetic cases, with the threshold tuned on observed failures. A fold that closes without a detectable jump may still pass.
- **Sources.** [STATUS.md, lines 73–75](STATUS.md#L73-L75), [STATUS.md, lines 128–137](STATUS.md#L128-L137), [STATUS.md, lines 47–54](STATUS.md#L47-L54).

### 40 · 30 Nov, 04:40 · v4 near-plane and alpha trials

Can clipping close splats fix corridor haze in the viewer?

- **Setup.** 24 filmed-path views from `tour.json`, near 0.05 m vs 0.4 m. On 8 destination views also tried 0.25, 0.6 and 3 m plus Spark `minAlpha` cuts.
- **Result.** 0.4 m looked the same as 0.05 m at all path points. West-first haze cleared only at 3 m. The east-second off-path view was 2.9 m from the filmed path. FF smeared at p0, p1, p5 and p21, hazy at p2 and p3, and good at p4 and p6–p8. SF p9–p17 looked good.
- **Conclusion and repeats.** One render comparison across settings and views. The source kept the viewer near plane and called for a registration fix.
- **Sources.** [STATUS.md, lines 145–158](STATUS.md#L145-L158).

### 41 · 30 Nov, 04:25 · v4 fold and corridor pass alignment

Was the first-floor corridor actually folded, and how far apart were the passes?

- **Setup.** v4 and every-frame diagnostic poses, original video around the turns, wall profiles from separate pass point sets every 4 m. Odd vs even frames as a method check.
- **Result.** v4 R01 jumped 43.4 m at 0:42.7 and 43.0 m at 2:08.3. Original video showed turns at 0:40–0:48 and 2:06–2:12. Diag had no step over 1 m in either corridor, path 89 m vs 175 m for v4. v4 SF sideways median 14.5 cm, up to 29 cm, FF not measurable. Diag FF median 3 cm and SF median 1 cm, both up to 6 cm. FF drift +2 to −6 cm. Method noise about 1 cm, up to 3 cm.
- **Conclusion and repeats.** One map per variant. The v4 return pass was placed 180° round. The 29 Nov statements that the paths overlapped within 7 cm and footage/poses were fine were superseded. The timing check missed the fold and the size guard passed it. FF quality and walkability on that map cannot validate the real corridor.
- **Sources.** [STATUS.md, lines 87–107](STATUS.md#L87-L107), [STATUS.md, lines 128–136](STATUS.md#L128-L136), [STATUS.md, lines 248–251](STATUS.md#L248-L251), [STATUS.md, lines 287–304](STATUS.md#L287-L304), [STATUS.md, line 313](STATUS.md#L313).

### 42 · 30 Nov, 02:50 · Every-frame diagnostic remap

Can denser mapping recover a clean layout from existing matches?

- **Setup.** `--map-every 1`, 29 Nov eight clips, saved `runs/hostel29_cmd` matches, no training.
- **Result.** 129 min mapping. 5,857 / 5,920 placed (98.9%), FF 2,440 / 2,454, SF 2,496 / 2,545, stairs both 100%. Scale ×1.3088 and surfaces 3.011 m apart. Camera heights 1.322 / 1.312 m (0.8% apart). SF corridor 43.3 m, FF 43.2 m. Stair ends within 0.04 m of the floor camera height and 0.0–0.1 m of the nearest floor frame. Gaps of 3–4 s still triggered RE-FILM.
- **Conclusion and repeats.** One diagnostic run. The mapped corridor turns and stair joins looked clean despite the gaps. The 16:25 remap later reproduced this layout.
- **Sources.** [Capture record](STATUS.md)

### 43 · 30 Nov, 00:30 · Every-2nd-frame one-command rebuild

Would the new survey-scaled command reproduce v4?

- **Setup.** `61ce922` on top of `dd671a3`. Same eight clips, empty work folder, RTX 5090 laptop. Every 2nd frame in storey mapping. Retried with `--reuse-matches`.
- **Result.** Frames 2.6 min, SfM 61.7 min. 5,639 / 5,920 (95.3%). SF jumps about 20 m at 0:40 and 2:10. Camera heights 1.742 / 1.386 m, floors 3.36 m apart. First training collapsed at step 8,700 with 1.7% visible. Guard rejected at 26%. Remap in 42.9 min gave 1.687 / 1.365 m (24%). Match databases agreed within 0.02%, 10.95M keypoints and 14.14M inlier matches each. Third attempt stopped.
- **Conclusion and repeats.** Two completed bad maps and one stopped attempt. The plan describes wrong SF joins in 2 of 3 every-2nd-frame maps. Its earlier claim of a good v4 map was corrected once v4's FF fold was found.
- **Sources.** [STATUS.md, lines 209–246](STATUS.md#L209-L246), [STATUS.md, lines 87–105](STATUS.md#L87-L105), [PLAN_28-30nov.md, lines 218–223](PLAN_28-30nov.md#L218-L223).

### 44 · 29–30 Nov · v4 routes, stairs and destinations

Which parts of v4 could the independent viewer walk?

- **Setup.** `scenes-hostel-v4`, Chrome on RTX 4050 laptop, forward replay using the original viewer. Later six staged destinations checked via renders and route tool.
- **Result.** Six release checksums, Vite build and 31 tests passed. Replay went upstairs and back without teleporting. Router reached the upper landing and back with 0 blocked samples, but neither upper-floor patch. Walkcheck reproduced 15.84 m² unreachable. All 30 ordered routes between six staged destinations passed, 18 across floors, 0 blocked. Chrome search found the SF corridor and showed the stairs cue.
- **Conclusion and repeats.** Two checks on the same release. These results describe the existing model. The later fold diagnosis invalidates using the FF corridor routes as physical validation.
- **Sources.** [STATUS.md, line 168](STATUS.md#L168), [STATUS.md, lines 199–201](STATUS.md#L199-L201), [STATUS.md, lines 100–104](STATUS.md#L100-L104), [FINAL_BUILD.md, line 3](FINAL_BUILD.md#L3).

### 45 · 29 Nov, 21:00 · v4 pruning at cameras

Does removing splats close to cameras clear the v4 haze and retain walking?

- **Setup.** v4, removed Gaussians within 0.35 m of any camera. Inspected bad and good FF renders first.
- **Result.** Worst PSNR 6.5–10.8 with 9–109 opaque Gaussians within 0.6 m in front of the camera, best 30–34 with 0–1. Pruned 32k / 27k per floor, 5–6k opaque. Merged floor2 PSNR 18.03 → 18.29 and floor3 20.36 → 20.08. Walkcheck lost the SF.
- **Conclusion and repeats.** One pruning trial, reverted. The association with near-camera splats did not establish the main cause. The corridor fold was confirmed later.
- **Sources.** [STATUS.md, lines 248–256](STATUS.md#L248-L256), [STATUS.md, lines 87–104](STATUS.md#L87-L104).

### 46 · 29 Nov, 21:00 · Corridor footage and common-room passes

How did clip quality and placement differ between floors and camera heights?

- **Setup.** v4 footage, matches, and held-out frames from both corridors and both common-room angles.
- **Result.** FF vs SF brightness 129 vs 132, sd 9.0 vs 9.8, brightness jumps over 8 levels 34 vs 35, sharpness 119 vs 115, placed 97.9% vs 97.4%. FF had 4 of 1,000 frames over 0.5 m or 25° off in the neighbour test. Chest R03 876 / 876 and median 30.0 dB, R06 884 / 884 and 27.5. Waist R04 461 / 546 (84%) and 27.0, R07 407 / 549 (74%) and 19.8. Waist gaps R04 1:04–1:18, R07 0:12–0:33 and 1:15–1:19.
- **Conclusion and repeats.** One inspection with four common-room clips. Chest-height clips passed. Waist passes helped floor coverage but fell short alone. The neighbour check missed v4's major fold.
- **Sources.** [STATUS.md, lines 248–266](STATUS.md#L248-L266), [STATUS.md, lines 87–104](STATUS.md#L87-L104).

### 47 · 29 Nov, 20:20 · Per-floor v4 build and survey scaling

Did uniform stair-survey scale and per-floor training restore the two-floor walk?

- **Setup.** 29 Nov capture, v2 build published as `scenes-hostel-v4`. Storey mapper every 2nd frame. Undo `stairs_fix.py`, uniformly rescale (×1.139 in the first note, ×1.1392 in the command check). Per storey 1.5M and 30k steps on RTX 5090, then merge for nav and `--storey-splats`.
- **Result.** 22 min per storey. SPZ 801k (19.1 MB) and 891k (20.8 MB). Floor walkable / body fits / reach 130.5 / 75.6 / 83.0 and 137.4 / 81.0 / 71.3 m². Stuck area 15.8 m², later 15.84 m². Largest patches 8.7 and 6.4 m². FF / SF PSNR 22.32 / 27.01, SSIM 0.888 / 0.934, LPIPS 0.354 / 0.264, corrected PSNR 23.54 / 27.88. Merge PSNR 20.14 / 21.50 on each floor's own views. Floor gap 3.006 m and camera heights 1.385 / 1.378 m. Landing 1.53–1.54 m in the pose note. Later checks recorded 152.5 cm (+1.6%), corridor 195 / 195 cm (−1.5%), stairs width 133.8 cm (−10.8%) and camera height 138 cm (−4.8%).
- **Conclusion and repeats.** One original build. It reached both floors in the model. The later fold diagnosis rules out v4 as a clean physical baseline, especially on the FF corridor (median 17.2 dB).
- **Sources.** [STATUS.md, lines 216–233](STATUS.md#L216-L233), [STATUS.md, lines 268–290](STATUS.md#L268-L290), [STATUS.md, lines 302–311](STATUS.md#L302-L311), [STATUS.md, lines 87–105](STATUS.md#L87-L105).

### 48 · 29 Nov, 19:30 · Joint v1 build and stair stretching

Would stretching the stairs to taped height connect the two floors?

- **Setup.** Same 29 Nov poses, `--camera-height 1.45`, then `stairs_fix.py --floor-to-floor 3.00`. One joint model, 1.5M and 30k steps, every-8th hold-out.
- **Result.** After align, floors 2.63 m apart vs 3.00 m taped. Mirror points 0.45 m under the floor. Joint training 22.6 min, PSNR 20.16 (21.77 colour-corrected), SSIM 0.874, LPIPS 0.389. FF corridor median 16.2 dB with 17 of 42 views under 15, SF 22.2, rooms 23.7 / 23.8, waist passes 19.2 / 19.9, stairs 21.5 / 21.0. Landing was 0.3–0.5 m above the expected foot points. SF reached 0 m².
- **Conclusion and repeats.** One joint build. Stretching detached the landing from the walk, so v2 started again from the earlier poses and used uniform scale.
- **Sources.** [STATUS.md, lines 292–315](STATUS.md#L292-L315).

### 49 · 29 Nov · 960 px check versus 1920 px mapping

Did the quick check correctly reflect the full-resolution map?

- **Setup.** 29 Nov clips, `--check` at 960 px versus 1920 px every-2nd-frame storey mapper.
- **Result.** Check failed at 77% placed. Full map placed 5,643 / 5,920 (95.3%) in one model. All four stair ends within 0.07 m of floor. The original note reported both corridors at 38 m and no folds. Follow-up showed the FF fold. Mean reprojection about 1e148 px, median 1.05 px, 29 of 140k points over 10 px. Rough-scale check later reported 2.36 m vs 3.00 m.
- **Conclusion and repeats.** One reported comparison. Full resolution retained more frames. Placement and a low typical reprojection error did not guarantee correct geometry.
- **Sources.** [STATUS.md, line 67](STATUS.md#L67), [STATUS.md, lines 87–105](STATUS.md#L87-L105), [STATUS.md, lines 292–306](STATUS.md#L292-L306).

### 50 · 29 Nov · Tape survey for the video builds

Which real dimensions were available to set or check scale?

- **Setup.** First and second floors of the 29 Nov capture. Exact build survey later restored in `f2ebbe7`.
- **Result.** Two flights of 10 steps, one 15 cm riser value, 30 cm tread, 150 cm stair width and 300 cm floor-to-floor. Room doors 96.5 × 208.3 cm, common-room doors 127 × 211 cm. Corridor width reported as about 198 cm (196–200). Camera height 145 cm was an estimate. Corridor length and common-room size were not measured.
- **Conclusion and repeats.** One survey. The stair spacing sets scale and the landing checks stair shape. Door measurements are available as independent references once the model edges are picked.
- **Sources.** [Capture record](STATUS.md)

### 51 · 28 Nov, 06:15 · 27 Nov dark stair recheck

Does incremental checking catch the dark landing missed by global mapping?

- **Setup.** Old R03 stair clip, updated `--check` (`8abadb8`) using incremental mapping. Earlier global whole-capture check used as context.
- **Result.** Incremental clip check took under a minute, 55% placed, flagged 0:53–1:36. Earlier global check gave a 95% pass on a folded model.
- **Conclusion and repeats.** One new clip check. The datasets differ between the two figures. The team kept the incremental check to flag the failing R03 span.
- **Sources.** [STATUS.md, lines 324–332](STATUS.md#L324-L332), [STATUS.md, lines 410–413](STATUS.md#L410-L413).

### 52 · 28 Nov, 05:40 · 27 Nov build 3 repairs

Do refined poses, removal of drift, and adjusted floor heights solve the stairs?

- **Setup.** 27 Nov iPhone 13 capture, 9 files and 26.7 minutes, 4K 29.97 fps SDR H.264. Dropped R03 0–33 s, refined poses, `stairs_fix.py` set to estimated 2.62 m, `align.py --levels-from-cameras`.
- **Result.** Per-storey PSNR 27.30 / 29.53 on the build-1 every-Nth-frame test. GF merge fell 26.91 → 17.89. FF still unreachable. Landing surface 0.5 m high, drops/climbs −0.35 m and +0.41 m exceeded 0.3 m. Without the trimmed 196 s R01 part, 71 s of the route remained, about half the corridor one way.
- **Conclusion and repeats.** One build after several pose and height fixes. The source concluded the dark stairs needed a lit recapture.
- **Sources.** [STATUS.md, lines 341–350](STATUS.md#L341-L350), [STATUS.md, lines 500–505](STATUS.md#L500-L505).

### 53 · 28 Nov, 05:00 · 27 Nov stair height sweep

Can the footage determine the floor spacing if floor cameras stay fixed?

- **Setup.** 27 Nov capture, stairs-only re-solve in `stairs_fix.py` (`eac9b51`), tried different imposed separations. `align.py --levels-from-cameras` (`281e869`) addressed the shiny floor.
- **Result.** First floor 2.2 m above ground floor, whose ceiling was 2.42 m up. Shiny floor put FF level 0.28 m low. At imposed heights 2.2 to 3.4 m, errors stayed 1.04–1.05 px. R03 start had 1.6 m sideways and 0.55 m vertical drift. 132 frames were dropped. GF held-out PSNR fell 26.4 → 15.2 in the merge.
- **Conclusion and repeats.** Several heights tried. Image error did not distinguish them. The team called for a measured spacing and lit stairs. 2.62 m and 3.0–3.3 m in that note were estimates.
- **Sources.** [STATUS.md, lines 386–401](STATUS.md#L386-L401).

### 54 · 28 Nov, 05:00 · 27 Nov build 1 and cap fallback

Does the trial map train cleanly and reach both floors?

- **Setup.** `hostel2-storeys`, 27 Nov iPhone 13 capture, 9 files, 26.7 min. Per-storey training on placed frames. First 2.5M cap and 50k schedule, then 1.5M and 30k.
- **Result.** 7,124 / 7,142 placed (99.7%). 2.5M run collapsed at step 8,000. 1.5M completed with per-floor PSNR 26.89 / 29.69 and SSIM 0.916 / 0.936. FF reached 0 m².
- **Conclusion and repeats.** One collapsed and one completed training setting. Neither qualifying walk nor a comparable improvement over the photo build was established. Every-Nth video holdout has close training neighbours.
- **Sources.** [STATUS.md, lines 375–389](STATUS.md#L375-L389), [STATUS.md, lines 410–419](STATUS.md#L410-L419), [STATUS.md, lines 500–505](STATUS.md#L500-L505).

### 55 · 28 Nov, 03:00 · 27 Nov mapping and per-storey scale

Could incremental per-storey mapping recover the 27 Nov video after the global fold?

- **Setup.** 27 Nov iPhone 13 at 05:00, 9 files, 26.7 min. Per-storey incremental mapping joined on stair frames, `sfm.py --mapper storeys`, `storey_scale.py`, `frames.py --dense`, changes in `0652f6a`.
- **Result.** 7,124 of 7,142 (99.7%) in one model after four tries. Global folded one corridor leg to a quarter of the other. Stair-join scale gave 0.77× for FF. A corridor-width correction used 1.75 / 1.55 m. After it, corridor length ratio 0.97× and common room 1.00 / 1.07×. Model table short side 1.50 m vs 1.485 m reference. Stair spacing about 2.3 m, with the expected 3.0–3.3 m estimated from step count.
- **Conclusion and repeats.** Four tries reported. Per-storey mapping recovered most frames. Dark landings left unreliable stair scale. The earlier status cited different regulation dimensions for the table, 2.74 × 1.525 m and 0.76 m high. Neither passage gives an on-site table measurement.
- **Sources.** [STATUS.md, lines 410–419](STATUS.md#L410-L419), [STATUS.md, lines 500–505](STATUS.md#L500-L505).

### 56 · 26 Nov, 13:10 · Folder-name routing on mock video clips

Does naming floors and filtering match pairs break basic video processing?

- **Setup.** Three videos made from hostel photos, pipeline `d07dfdc`, with and without the folder pair rule. Hardware unspecified for this test.
- **Result.** Placement varied 64-100% with or without the rule. Floor and stair names and pair dropping worked. The same note records WSL GPU decode sometimes ending early while ffmpeg reported success.
- **Conclusion and repeats.** Repeated runs, count unspecified. The source associates placement spread with the clips. CPU decoding and a check for early clip termination replaced the unreliable decode path.
- **Sources.** [STATUS.md, lines 507–511](STATUS.md#L507-L511).

### 57 · 25 Nov · Photo-hostel tour smoothing sweep

Which smoothing lets the walker follow the filmed path through doors and turns?

- **Setup.** 640-photo `hostel-storeys`, nav v3, viewer `NavGrid.move`, `436e6bb`. Median photo spacing 0.46 m and p90 0.63 m. Position smoothing at 6, 3, 2 or 1 photos. View direction still smoothed over 9.
- **Result.** For 6 / 3 / 2 / 1, path lengths 210 / 260 / 279 / 298 m, body fit 75 / 94 / 97 / 98%, max lag 21.2 / 11.1 / 0.79 / 0.79 m and end gaps 16.93 / 0.02 / 0.02 / 0.02 m in the browser report. The prose gives 0.77 m max lag for the 2-photo run and 2 cm end gap. The separate walk trace records 16.94 m for v2 and 0.77 m max lag for v3.
- **Conclusion and repeats.** One sweep with four settings. The source chose 2 photos for v3. With 6 photos the path cut corners and the walker lost it.
- **Sources.** [reports/2026-11-hostel/report.md, lines 106–112](../reports/2026-11-hostel/report.md#L106-L112), [reports/2026-11-hostel/browser_check.json, lines 14–21](../reports/2026-11-hostel/browser_check.json#L14-L21), [reports/2026-11-hostel/tourwalk.json, lines 1–17](../reports/2026-11-hostel/tourwalk.json#L1-L17).

### 58 · 25 Nov · Photo-hostel browser and splat swap

Do both scene files load and does the floor label switch only near a floor?

- **Setup.** `hostel-storeys` nav and tour v3, Vite in WSL, browser pane on Intel integrated graphics, auto low, render scale 0.75 at 768×576.
- **Result.** 49.4 MB across both models. Floor changed twice, up at foot y 1.96 m and down at 0.83 m. One reading 31 fps, 32.8 ms (p95 33.4, max 33.5), 337,157 active splats. Hidden pane about 1 fps.
- **Conclusion and repeats.** One small-window reading. Both files loaded and the floor transitions worked. 1080p performance was open.
- **Sources.** [STATUS.md, lines 513–519](STATUS.md#L513-L519), [reports/2026-11-hostel/report.md, lines 110–112](../reports/2026-11-hostel/report.md#L110-L112), [reports/2026-11-hostel/browser_check.json, lines 1–13](../reports/2026-11-hostel/browser_check.json#L1-L13).

### 59 · 25 Nov · PLY reader and writer parity

Did removing the plyfile dependency change the output?

- **Setup.** Local PLY implementation in `f68a2a4` checked against plyfile. Input fixture counts and hardware unspecified.
- **Result.** Same values and byte-identical files.
- **Conclusion and repeats.** One reported comparison. The pipeline kept its own PLY reader and writer.
- **Sources.** [STATUS.md, lines 513–514](STATUS.md#L513-L514).

### 60 · 24–25 Nov · Photo-hostel nav v1, v2 and v3

Do the map fixes remove false floors, stair pits and small obstructions?

- **Setup.** Same photo-hostel splats. `a8d3e87` v2 changed floor seeding and fixed one-cell pits. `436e6bb` v3 opened blocked specks of up to 4 cells. Walkcheck used the viewer's 0.2 m sliding body.
- **Result.** GF walkable / fits / reach for v1, v2 and v3 was 80.6 / 43.8 / 47.0, 87.4 / 47.2 / 50.9, 87.6 / 49.4 / 53.6 m². FF 84.9 / 47.7 / 51.1, 93.6 / 50.3 / 54.7, 93.8 / 52.5 / 56.5. Stuck on floors 0.13 / 0.15 / 0.72 m², raised patches 12.05 / 1.49 / 0.76 m². Photos where body fits 634 / 637 / 637 of 640, 1 / 3 / 3 more within 15 cm. v2 filled 85 cells and v3 opened 189 cells.
- **Conclusion and repeats.** Three map variants. Both floors were reachable. v3 gained floor reach and still had stuck patches over the stairwell, outside the filmed walk. v2's 1.49 m² raised area is rounded to 1.5 m² in STATUS.
- **Sources.** [STATUS.md, lines 515–525](STATUS.md#L515-L525), [reports/2026-11-hostel/report.md, lines 84–104](../reports/2026-11-hostel/report.md#L84-L104).

### 61 · 24 Nov · Photo-hostel viewer stair and route replay

Can the browser walker climb the real staircase and hold its floor label at the landing?

- **Setup.** `scenes-hostel-v1`, viewer `291aac8`, scripted entrance-to-first-floor walk. Stair-foot patch at x 1.90, z −20.71. Tested two-storey preload and hysteresis.
- **Result.** After the collision fix, 36.7 m in 28 s with no stops. Stair label switched at 1.96 m going up instead of flickering at half-landing 1.39 m. Routes to 40 random first-floor points were walkable, about 120 ms each. A few cells above the stairwell remained unreachable.
- **Conclusion and repeats.** One replay plus 40 sampled routes. The source kept preloaded per-storey splats and floor hysteresis.
- **Sources.** [STATUS.md, lines 575–582](STATUS.md#L575-L582), [reports/2026-11-hostel/report.md, lines 19–21](../reports/2026-11-hostel/report.md#L19-L21).

### 62 · 24 Nov · Whole photo-hostel training

How does one larger joint model compare with two per-floor models?

- **Setup.** 640 photos, same globally mapped folder-aware poses, 3M cap, 30k steps, RTX 5090 laptop under WSL2.
- **Result.** Joint PSNR 21.56 on 80 views. Floor1 20.93 (33 views), floor2 22.00 (37), stairs 21.22 / 22.78. On 25 shared floor-1 held-out views, joint 22.59 vs per-storey 25.23. No shared floor-2 holdout. 10.9 steps/s, peak 4.6 GiB, 46 min in the narrative, 46.4 in the timing table, 2784 s in the raw timings. Nav and export 0.2 min, 10 s in the timing file. Export 41.3 MB, 1,682,815 splats.
- **Conclusion and repeats.** One joint run. It scored above the height-cut merge and below the separate floor models. A larger joint cap and a joint fine-tune stayed open.
- **Sources.** [reports/2026-11-hostel/report.md, lines 72–82](../reports/2026-11-hostel/report.md#L72-L82), [reports/2026-11-hostel/report.md, lines 114–126](../reports/2026-11-hostel/report.md#L114-L126), [reports/2026-11-hostel/times.txt, lines 8–10](../reports/2026-11-hostel/times.txt#L8-L10), [reports/2026-11-hostel/joint_vs_storey.json, lines 2–19](../reports/2026-11-hostel/joint_vs_storey.json#L2-L19), [reports/2026-11-hostel/joint_vs_storey.json, lines 47–55](../reports/2026-11-hostel/joint_vs_storey.json#L47-L55), [STATUS.md, lines 527–533](STATUS.md#L527-L533).

### 63 · 24 Nov · Photo-hostel height-cut merge sweep

Can a cut combine the floor splats without losing floor-view quality?

- **Setup.** The same two trained floor models, RTX 5090 laptop. Used seam diagnostics and varied slab cut heights, stairwell margins and flight-only hulls.
- **Result.** Full separate floor-view PSNR 23.29 / 26.21. Cutting own model alone gave 17.97 / 22.43. Own full plus cut other gave 20.88 / 22.85. Baseline merge 18.57 / 20.93. Sweep included cut-height pairs and stairwell options, with all variant results in the report. A flight-only hull with 0.6 m margin gave floor scores 21.78 / 20.56. Best SF score in the cut-height sweep was 21.50, while STATUS summarised it as about 21.
- **Conclusion and repeats.** Twenty cut variants. None recovered the separate-storey results. Floor views see beyond the slab. Stairs-only scores can include views used in the other storey's training.
- **Sources.** [reports/2026-11-hostel/report.md, lines 51–70](../reports/2026-11-hostel/report.md#L51-L70), [reports/2026-11-hostel/merge_tests.txt, lines 1–43](../reports/2026-11-hostel/merge_tests.txt#L1-L43), [STATUS.md, lines 527–533](STATUS.md#L527-L533).

### 64 · 24 Nov · Photo-hostel per-floor training

Does one model per storey recover the quality of the earlier isolated floors?

- **Setup.** 640 `photos-hostel1` poses, split into each floor plus both stairs folders in one frame, `storeys.py` changes `5ed47e9`. 1.5M cap, 30k steps, full resolution, RTX 5090 laptop on WSL2.
- **Result.** Training / held out 301 / 44 and 332 / 48. PSNR 23.18 / 25.70 on all held-out, 23.29 / 26.21 on floor views (34 / 37). Stairs scores 22.30 (5), 23.37 (5), 23.43 (6), 24.62 (5). 15.8 / 16.7 steps/s, peak 2.7 GiB each. Training 32.0 / 30.4 min (1922 / 1826 s). SPZ 23.9 / 25.5 MB.
- **Conclusion and repeats.** One run per floor. The source chose separate splats for display. The same floor and stair frame permits swapping models during the walk.
- **Sources.** [reports/2026-11-hostel/report.md, lines 51–62](../reports/2026-11-hostel/report.md#L51-L62), [reports/2026-11-hostel/report.md, lines 76–82](../reports/2026-11-hostel/report.md#L76-L82), [reports/2026-11-hostel/report.md, lines 114–126](../reports/2026-11-hostel/report.md#L114-L126), [reports/2026-11-hostel/times.txt, lines 1–8](../reports/2026-11-hostel/times.txt#L1-L8), [STATUS.md, lines 527–533](STATUS.md#L527-L533).

### 65 · 24 Nov · Photo-hostel folder pairs and mapper comparison

Do corrected stairs pairs and floor-aware alignment fix the stacked floors?

- **Setup.** 640 photos from `photos-hostel1`, four folders of 260 / 45 / 295 / 40. RTX 5090 WSL2, `9d8440d`. Compared global and incremental with 102,441 corrected pairs, and incremental with the old all-stair-pairs rule. Camera height assumed 1.4 m.
- **Result.** Old pair rule matched the wrong landings with over 100 inliers. First folded run had floors 0.24 m apart, and the old-pair incremental rerun 1.07 m apart by camera medians. Old align tilted 3.7°. Corrected global / incremental placed 640/640 vs 638/640, points 51,976 vs 64,099, mean error 0.839 vs 0.783 px, floor levels 2.781 vs 2.757 m, camera-median spacing 2.805 vs 2.787 m. Global stage minutes frames 1.9, SfM 6.5, align 0.03. Incremental SfM 10.5 min alongside joint training. Global camera-height std 0.022 m each, 10–90% ranges 0.061 / 0.058 m. The old-pair incremental report also logs 638/640, 0.784 px and 2.7 min.
- **Conclusion and repeats.** Multiple mapping/align variants. Corrected mappers gave two flat floors and one dog-leg stair. Global placed every photo and was retained. The tape had still to verify metric scale.
- **Sources.** [STATUS.md, lines 537–545](STATUS.md#L537-L545), [reports/2026-11-hostel/report.md, lines 1–39](../reports/2026-11-hostel/report.md#L1-L39), [reports/2026-11-hostel/report.md, lines 114–133](../reports/2026-11-hostel/report.md#L114-L133), [reports/2026-11-hostel/incremental_old_pairs/sfm_report.json, lines 1–15](../reports/2026-11-hostel/incremental_old_pairs/sfm_report.json#L1-L15).

### 66 · 24 Nov, 05:45 · WSL tooling and classroom smoke run

Can the rebuilt stack process the small photo sample?

- **Setup.** RTX 5090 Laptop 24 GB, Ubuntu 24.04 on WSL2, 24 threads and 31 GB WSL RAM. COLMAP 4.2.1, gsplat 1.5.3. Setup fixes `6283959`, `9b9383f`, `abe4e2c`. 56 classroom photos, 2,000 steps.
- **Result.** 56/56 placed, 1.15 px, PSNR 21.65 / SSIM 0.888 / LPIPS 0.324, walkable 11.1 m². Minutes frames 0.0, SfM 0.2, align 0.0, train 1.1, nav 0.0, export 0.0. 39.6 steps/s at 7k Gaussians. Folder tests passed. Separate old/new flat-folder comparison still placed 56/56 with PSNR 19.8 to 22.1 across runs at 2,000 steps.
- **Conclusion and repeats.** One specified WSL smoke run and an old/new comparison with unspecified repeat count. The step rate reflects a small scene.
- **Sources.** [STATUS.md, lines 537–562](STATUS.md#L537-L562).

### 67 · 24 Nov · Classroom routes on uneven floor cells

Did smoothing real routes still leave them walkable?

- **Setup.** Real classroom scene, route change `e30e88b`, floor height varying by a few mm per cell.
- **Result.** 200 random routes stayed walkable. 69 browser checks passed.
- **Conclusion and repeats.** One reported test suite. Small height changes no longer forced a staircase-shaped route line.
- **Sources.** [STATUS.md, lines 573–577](STATUS.md#L573-L577).

### 68 · 24 Nov · Synthetic house route and search checks

Do route, POI and search features work on the fixture and how fast is a large grid query?

- **Setup.** Synthetic two-floor test house, viewer. Full route search over about 1 million cells. Separate all-pairs fixture check recorded on 29 Nov.
- **Result.** 30 unit tests and 69 browser checks passed, about 150 ms for the full grid search. Later fixture test passed all 42 ordered routes, 12 across floors, 0 blocked samples.
- **Conclusion and repeats.** One reported feature suite and one later all-pairs check. The timings and route counts apply to the fixture.
- **Sources.** [STATUS.md, lines 575–577](STATUS.md#L575-L577), [STATUS.md, lines 199–201](STATUS.md#L199-L201).

### 69 · 11 Nov · Joining separate photo floors

Can the two separately trained floors be put in a shared walkable frame?

- **Setup.** 640-photo capture, RTX 5090, joined the per-floor 30k models on 42 shared stair photos, yaw, scale and shift. Cut below floor B and at the half-landing inside the stairwell. Report added in `50aedf2` on 13 Nov.
- **Result.** Fit scale 1.044, median error 0.13 m, worst 0.36 m. Stairs height agreement within 0.04 m. Spherical harmonics colour rotation error 3e-7 against gsplat. 2.37 M splats before export (1.01 M A, 1.36 M B), 1.66 M after export and 39.4 MB. Nav 101.8 m² in 3 layers, floors 0 and 2.09 m, stair connection on the map.
- **Conclusion and repeats.** One join. Scene loaded and the start of the tour looked right. Rooms were about 2.8 m tall and 2.09 m separation cut off the lower ceiling. Real spacing and scale needed tape. Manual stairs and merged image quality were unchecked.
- **Sources.** [u_instinct11-findings/findings.md, lines 1–7](../u_instinct11-findings/findings.md#L1-L7), [u_instinct11-findings/findings.md, lines 68–89](../u_instinct11-findings/findings.md#L68-L89), [STATUS.md, lines 537–538](STATUS.md#L537-L538), [STATUS.md, lines 568–571](STATUS.md#L568-L571).

### 70 · 11 Nov · Separate photo floors at 7k and 30k

Do separately reconstructed floor photos train better and avoid collapse?

- **Setup.** RTX 5090, floor A 327 photos (1–226 and 540–640), B 355 (206–560), shared stairs. Exhaustive matching, global mapper, 1.4 m assumed camera height. 7k and 30k per floor, every 8th photo held out.
- **Result.** A 327/327 at 0.805 px, B 355/355 at 0.871 px. A 7k/30k PSNR 20.47 / 23.27, SSIM 0.808 / 0.851, LPIPS 0.568 / 0.428, corrected PSNR 21.45 / 24.66, visible 49.4% / 52.8%. B 22.94 / 25.96, SSIM 0.840 / 0.880, LPIPS 0.529 / 0.394, corrected 23.84 / 27.25, visible 50.6% / 56.5%. Nav A 78.8 / 81.0 m² in 3 / 2 layers, B 68.6 / 73.2 in 3 / 3. Floor B max step 0.79 m. Floor A's 40 m step was across the split between photos 226 and 540.
- **Conclusion and repeats.** One run per setting and floor. Both floors trained at 30k. The 24 Nov status cites 30.1 / 30.3 min for these earlier runs. Floor A's scale remained unconfirmed.
- **Sources.** [u_instinct11-findings/findings.md, lines 47–66](../u_instinct11-findings/findings.md#L47-L66), [STATUS.md, lines 537–545](STATUS.md#L537-L545).

### 71 · 11 Nov · Incremental photo retrain and floor-stack diagnosis

Does removing weak-link frames explain or fix the weak whole-building renders?

- **Setup.** Same 640 photos, incremental map from the diagnosis with 638/640 placed, 7,000 steps, RTX 5090. Camera medians compared with the other layouts and a contact sheet of every 20th photo.
- **Result.** Incremental PSNR/SSIM/LPIPS 16.06 / 0.770 / 0.667, scale 1.768 and nav 77.3 m² in 4 layers. Common-room medians A / B were 1.40 / 1.45 m in global, 0.81 / 2.31 m in sequential, and 1.37 / 1.44 m in incremental.
- **Conclusion and repeats.** One new train run and cross-check of three layouts. Removing two weak links made the path continuous but did not fix image quality. Global and incremental stacked floors. Sequential separated them by only 1.5 m.
- **Sources.** [u_instinct11-findings/findings.md, lines 9–45](../u_instinct11-findings/findings.md#L9-L45), [reports/2026-11-home-diagnosis/report.md, lines 53–64](../reports/2026-11-home-diagnosis/report.md#L53-L64).

### 72 · 11 Nov · Three layouts of the 640 photos

How much do matching and pose solver choices change the layout?

- **Setup.** RTX 5090. `home_photos` exhaustive/global, `home_seq` sequential with vocabulary-tree loop closure, `home_inc` incremental on the exhaustive database. First two trained 7,000 steps. Incremental here was poses only.
- **Result.** Placed 640/640, 640/640 and 638/640, one model each. Points 53,798 / 44,795 / 64,076, mean errors 0.931 / 0.865 / 0.784 px. Aligned scale 1.581 / 0.900. Longest path side about 38 m / about 22 m / about 14 model units. Largest steps 38.9 m / 21.4 m / 2.5 units. Height spreads 0.647 / 0.675 m for the two aligned runs. Training PSNR/SSIM 15.76 / 0.758 vs 19.30 / 0.797 on 80 views. Walkable 93.8 / 40.6 m², four layers each. Minutes exhaustive SfM 16.0, train 5.4, sequential SfM 3.7, train 5.0, incremental mapper 4.1.
- **Conclusion and repeats.** One run per layout. Incremental dropped weak-link photos 579 and 629 and had the most continuous path. Its overall shape agreed with the exhaustive map on the same matches. True scale still needed tape, and the photo layouts were later recognised as folding two storeys onto one.
- **Sources.** [reports/2026-11-home-diagnosis/report.md, lines 1–37](../reports/2026-11-home-diagnosis/report.md#L1-L37), [reports/2026-11-home-diagnosis/report.md, lines 39–64](../reports/2026-11-home-diagnosis/report.md#L39-L64), [u_instinct11-findings/findings.md, lines 5–18](../u_instinct11-findings/findings.md#L5-L18).

### 73 · 1 Nov · 7k photo retrain

Can an early stop export a useful scene from the existing photo poses?

- **Setup.** RTX 5090. Same 640 photos, same frame, SfM and alignment outputs. `--redo train --steps 7000 --camera-height 1.4`, fresh training from SfM.
- **Result.** 640/640 at 0.931 px. About 5 min training, 6 min total, 1,221,255 trained and 655,271 exported. 80-view neutral PSNR/SSIM/LPIPS 15.76 / 0.758 / 0.671, affine-corrected 17.26 / 0.779 / 0.657. 93.8 m² over 4 layers. SPZ 13.3 MB. Report says 39% visible near the end, trace shows 32.3% at step 7,000. Later diagnosis lists train 5.4 min.
- **Conclusion and repeats.** One run. The short run completed, but low quality and extra nav layers indicated a bad layout.
- **Sources.** [reports/2026-11-01-photos/retrain_7k/report.md, lines 1–17](../reports/2026-11-01-photos/retrain_7k/report.md#L1-L17), [reports/2026-11-01-photos/retrain_7k/training_visible_trend.txt, lines 1–7](../reports/2026-11-01-photos/retrain_7k/training_visible_trend.txt#L1-L7), [reports/2026-11-home-diagnosis/report.md, lines 15–31](../reports/2026-11-home-diagnosis/report.md#L15-L31).

### 74 · 1 Nov · 640-photo full training collapse

Does the valid-looking sparse model train to the 30k target?

- **Setup.** RTX 5090, `ubuntu` merged with `main` at `b26223d`, 640 iPhone photos at 4032×3024, exhaustive mapping, `--camera-height 1.4`. Cap 1.5M, opacity regularisation 0.001.
- **Result.** Frames 1.8 min, 640/640. SfM 16.0 min, one model, 53,798 points, 0.931 px, track length 6.15. Align scale 1.5813, up 7.5°, yaw 1.5°, one floor. Training stopped after about 13.5 min at step 13,200, 1.2% visible. Memory rose 2.7 to 6.5 GiB. Report puts the cap at step 7,900 and the trace logs it at 8,000.
- **Conclusion and repeats.** One stopped full run. The camera metrics passed the then-current gate but the trainer collapsed. Later layout inspection found wrong geometry.
- **Sources.** [reports/2026-11-01-photos/report.md, lines 1–16](../reports/2026-11-01-photos/report.md#L1-L16), [reports/2026-11-01-photos/training_visible_trend.txt, lines 1–17](../reports/2026-11-01-photos/training_visible_trend.txt#L1-L17), [reports/2026-11-home-diagnosis/report.md, lines 5–31](../reports/2026-11-home-diagnosis/report.md#L5-L31).

### 75 · 1 Nov · Public-house grid on versus off

Does per-image colour correction improve the render the viewer actually shows?

- **Setup.** Deep Blending Dr Johnson, 263 photos at 1332 × 876, RTX 4050 laptop GPU (6 GB). Half-resolution 7,000-step comparison, with another full train using the grid. Default change `c145f8c`.
- **Result.** At 7,000 steps, held-out PSNR 24.35 with grid and 27.62 without. Full grid run PSNR / SSIM 26.60 / 0.871.
- **Conclusion and repeats.** One reported comparison per setting. The report turned grid off by default for this dataset. The later hostel grid tests used different images and saw visible gains.
- **Sources.** `b43a796:reports/2026-11-01-drjohnson/report.md`, lines 1–6, `b43a796:reports/2026-11-01-drjohnson/report.md`, lines 24–30.

### 76 · 1 Nov · Public-house mapper and camera outliers

Can a few misplaced photographs derail training on a public reference scene?

- **Setup.** 263 Dr Johnson photos, RTX 4050 laptop GPU. Compared exhaustive and sequential matches, added isolated-camera removal `4b5e12b`.
- **Result.** First attempt visible fraction above opacity 0.05 fell from 84% to 2% by step 2,600. Misplaced cameras 80 to 180 units from a house about 8 across. Report estimated position LR about 35 times too high. Both matching paths placed 262. Exhaustive 54k points at 0.58 px, sequential 34k at 0.92 px with six misplaced cameras. Exhaustive training had 72% visible at step 2,700. Incremental mapper crashed on Windows with exit `0xC0000409`.
- **Conclusion and repeats.** Several setup variants. The source used exhaustive matching and rejected isolated camera placements before training.
- **Sources.** `b43a796:reports/2026-11-01-drjohnson/report.md`, lines 20–32, [reference/history/5090_next.md, lines 5–8](reference/history/5090_next.md#L5-L8).

### 77 · 1 Nov · Public-house end-to-end reference build

Does the local capture-to-viewer stack run on a known multi-room dataset?

- **Setup.** 263 Deep Blending Dr Johnson photos, RTX 4050 laptop GPU (6 GB), `--cap-max 1000000 --patch-size 0`. Recorded in `40b5e06`, report preserved in `b43a796`.
- **Result.** 262 of 263 placed, one model. PSNR 28.55 and SSIM 0.884 on 33 every-8th-photo views, published reference 28.77 / 0.899. AlexNet LPIPS 0.189. 52 min training, 21.9 MB SPZ, 946,522 splats, walkable 27.6 m². Browser 144 fps at 1280 × 720, walk, sliding, map, pause, phone layout and tour checks passed.
- **Conclusion and repeats.** One reported full build. Published reference used another LPIPS backbone. The reference dataset did not test the team's capture or its stairs.
- **Sources.** `b43a796:reports/2026-11-01-drjohnson/report.md`, lines 1–21, `b43a796:reports/2026-11-01-drjohnson/report.md`, lines 30–32, [reference/history/5090_next.md, lines 5–8](reference/history/5090_next.md#L5-L8).

### 78 · 31 Oct · Visibility penalties and empty export regressions

Do full-frame opacity penalties affect unseen splats, and does empty export fail safely?

- **Setup.** Real gsplat loop with a seen and an unseen cluster, plus real Spark export. Fixes `56ba301` and `77129ef`.
- **Result.** After 100 steps unseen opacity fell from 0.5 to 0.03557085 before the fix and stayed 0.5 afterwards. Four CUDA cases passed, covering full frames, crops, memory recomputation and an empty view. Empty export failed without replacing the valid SPZ.
- **Conclusion and repeats.** Reproduced before and after on the regression. Confirms the unwanted gradient and the export failure detection. The report leaves the remaining drift on the building data open.
- **Sources.** [reports/2026-10-31-refilm/trainer_diagnosis.md, lines 9–25](../reports/2026-10-31-refilm/trainer_diagnosis.md#L9-L25), [reference/history/round1_decision.md, lines 39–43](reference/history/round1_decision.md#L39-L43).

### 79 · 31 Oct · 2k classroom visibility smoke run

Does the updated full-frame trainer still render and export real photos?

- **Setup.** RTX 4050, classroom photos, 2,000 steps of the 30,000-step schedule, full frames at data factor 2, LPIPS disabled.
- **Result.** 14,985 Gaussians. Neutral PSNR 23.5803 and SSIM 0.9041 over 14 views. Export retained 10,169 splats.
- **Conclusion and repeats.** One short run. The smoke result confirms local rendering and export after the visibility change. The remote building case needed its own check.
- **Sources.** [reports/2026-10-31-refilm/trainer_diagnosis.md, lines 18–25](../reports/2026-10-31-refilm/trainer_diagnosis.md#L18-L25).

### 80 · 31 Oct · Saved refilm recovery collapse

Can the largest connected piece be made into a partial scene without remapping?

- **Setup.** `home2_partial`, RTX 5090, saved 960 px `home2_check/sfm/scene`. 1,371 training / 196 held out, 65,975 points, 30,000 steps, cap 1.5M, data factor 1.
- **Result.** Align scale 1.067, yaw 29.5°, one floor. Train 18.6 min, 10.99 GiB allocated, 12.32 reserved. Neutral PSNR/SSIM/LPIPS 14.07 / 0.785 / 0.570, corrected 15.92 / 0.803 / 0.565. 0.17% opacity above 0.5, 0.48% above 0.05, median 0. Extent 3.3e6 × 1.7e6 × 1.2e7 scene units. Scales 1e-10 to 3,276. Nav 0 Gaussians and 63.3 m² from camera path only. SPZ 31 bytes, 0 splats.
- **Conclusion and repeats.** One recovery run. A larger connected input reproduced the earlier collapse. A finished training job and small file did not establish a usable scene.
- **Sources.** [reports/2026-10-31-refilm/recovery_result/result.md, lines 1–27](../reports/2026-10-31-refilm/recovery_result/result.md#L1-L27), [reports/2026-10-31-refilm/trainer_diagnosis.md, lines 3–16](../reports/2026-10-31-refilm/trainer_diagnosis.md#L3-L16).

### 81 · 31 Oct · Refilm placement and piece audit

Did the 22-clip refilm connect, and which frames were in separate pieces?

- **Setup.** RTX 5090, 22 clips, `--check` at 960 px. Follow-up read the saved sparse models without rerunning SfM.
- **Result.** 4,701 of 8,325 frames in main piece (56%), 11 pieces, 65,975 sparse points, mean error 0.761 px and track length 22.05, SfM 120.3 min. 1,567 undistorted images were saved. Piece 2 had 2409 frames, then 333, 232, 159, 60, 40, 25, 6, 3 and 3 in the others. Corrected summary distinguished separate pieces from frames left unplaced.
- **Conclusion and repeats.** One SfM run and later audit of the same data. Result RE-FILM. The original check's long unmatched spans included frames placed in a separate model.
- **Sources.** [reports/2026-10-31-refilm/on_site_check.txt, lines 1–20](../reports/2026-10-31-refilm/on_site_check.txt#L1-L20), [reports/2026-10-31-refilm/recovery.md, lines 5–11](../reports/2026-10-31-refilm/recovery.md#L5-L11), [reports/2026-10-31-refilm/recovery_result/corrected_piece_report.txt, lines 2–29](../reports/2026-10-31-refilm/recovery_result/corrected_piece_report.txt#L2-L29).

### 82 · 31 Oct · Metric MCMC noise check

Can metric-space position noise reproduce the empty export with good poses?

- **Setup.** Clean classroom section. Compare the old position noise with the correction in `9e2048f`; regularisation changes followed in `e0f9ecf`.
- **Result.** Before the fix, positions spread into the thousands and the export was empty. The same failure disappeared with metric noise compensation. The original building run had ±450 m spread and median opacity 0 as reported in the handoff.
- **Conclusion and repeats.** A before-and-after check. The report says metric noise caused the classroom failure and contributed alongside the pose problems in the building.
- **Sources.** [reference/history/5090_refilm.md, lines 9–13](reference/history/5090_refilm.md#L9-L13), [reports/2026-10-30-rtx5090/report.md, lines 23–25](../reports/2026-10-30-rtx5090/report.md#L23-L25).

### 83 · 31 Oct · 40 s frame-rate and matching trials

Does finer sampling improve placement through turns?

- **Setup.** Original video sample from 345 s. Changed sampling rate and matching together, with denser frames and retrieval changes in `13d9512`.
- **Result.** 3 fps placed 56 of 120. At 5 or 8 fps with the new matching, 97 to 98% placed. A door close-up still broke the walk.
- **Conclusion and repeats.** Several configurations reported. Additional frames plus the matching changes improved placement on this sample. The test did not isolate either change.
- **Sources.** [reference/history/5090_refilm.md, lines 7–13](reference/history/5090_refilm.md#L7-L13), [reports/2026-10-30-rtx5090/report.md, lines 25–33](../reports/2026-10-30-rtx5090/report.md#L25-L33).

### 84 · 30–31 Oct · Original-video full RTX 5090 build

Can the first filming of the building make a usable model at default settings?

- **Setup.** `IMG_2462.MOV`, `--id home`, full 609.55 s clip, 3840×2160, H.264 SDR 600/19 fps (31.6). Ubuntu 24.04, RTX 5090 Laptop 24 GB, driver 595.91, torch 2.8.0+cu128, gsplat 1.5.3, COLMAP 4.2.1. `ubuntu` with `main` alignment fix merged.
- **Result.** 415/1829 registered (0.2269), 38 models, 8,025 points, 0.757 px, track 9.31. Scale 0.684, yaw −4.5°, 1 floor, height spread 0.636 m. 52-view PSNR 13.95 (16.19 corrected), SSIM 0.848 (0.861), LPIPS 0.452 (0.411). Map 13.2 m² in 3 layers. SPZ 20 KB, 415 Gaussians passed the filters. From 1.5 M trained, only 4,075 above 0.01 opacity and positions spread ±450 m. Minutes 1.1 frames, 3.5 SfM, 0.0 align, 38.2 train; under 1 s each nav/export, total 43 min. Peak 17.1 GiB allocated / 20.7 reserved. Viewer unit tests 12/12.
- **Conclusion and repeats.** One full run. Pose and quality checks failed and the scene was unfit to walk. The original report attributed degeneration to the poses. Later clean classroom reproduction showed a trainer defect as well.
- **Sources.** [reports/2026-10-30-rtx5090/report.md, lines 1–37](../reports/2026-10-30-rtx5090/report.md#L1-L37), [reference/history/5090_refilm.md, lines 9–13](reference/history/5090_refilm.md#L9-L13), [reports/2026-10-31-refilm/trainer_diagnosis.md, lines 9–16](../reports/2026-10-31-refilm/trainer_diagnosis.md#L9-L16).

### 85 · 30–31 Oct · Original-video 40 s pose trials

Can more matching or the incremental mapper rescue the two short clips?

- **Setup.** Same first capture, 0–40 s and tilted-down start at 345 s. Sequential overlap 30 and 60, denser loop closure, SIFT peak threshold 0.004 or 0.002, and incremental mapper tried on RTX 5090.
- **Result.** First 57/120 (47.5%), 2 pieces. Second 56/120 (46.7%), 7 pieces. Both refused alignment. Across the changes 46–48% placed.
- **Conclusion and repeats.** Two sample clips and several settings, repeat count unspecified. The source found breaks in the match graph.
- **Sources.** [reports/2026-10-30-rtx5090/report.md, lines 25–33](../reports/2026-10-30-rtx5090/report.md#L25-L33).

### 86 · 30–31 Oct · Original-video coarse on-site check

Did the initial 1 fps check detect coverage breaks?

- **Setup.** Full `IMG_2462.MOV`, `--check` at 1 fps and 960 px, RTX 5090 laptop.
- **Result.** 67/610 placed (11%), 34 pieces. The report flagged areas for blur and placement and printed RE-FILM.
- **Conclusion and repeats.** One coarse check. The full-resolution run also failed on this input.
- **Sources.** [reports/2026-10-30-rtx5090/report.md, lines 10–16](../reports/2026-10-30-rtx5090/report.md#L10-L16), [reports/2026-10-30-rtx5090/report.md, lines 30–33](../reports/2026-10-30-rtx5090/report.md#L30-L33), [reports/2026-10-30-rtx5090/full_check/on_site_check.txt, lines 1–16](../reports/2026-10-30-rtx5090/full_check/on_site_check.txt#L1-L16).

### 87 · By 30 Oct · Windows sample-room baseline

Can the original photo pipeline produce a usable viewer scene on a smaller space?

- **Setup.** 209-photo sample room, RTX 4050 Windows laptop.
- **Result.** Every photo placed. Held-out PSNR 30.3, SSIM 0.924, LPIPS 0.075, viewer 140 fps.
- **Conclusion and repeats.** One reported full pipeline success. The handoff leaves Linux, a phone walk-through and a multi-floor building for separate tests.
- **Sources.** [reference/history/5090_handoff.md, lines 1–7](reference/history/5090_handoff.md#L1-L7), [reports/2026-10-30-rtx5090/report.md, lines 30–33](../reports/2026-10-30-rtx5090/report.md#L30-L33).

## Open questions

| Choice | What the evidence leaves open | Experiments |
|---|---|---|
| Map every frame or every 2nd | Every-2nd-frame maps folded on the 29 Nov capture. Every-frame maps still folded in fresh runs. There is no controlled set of repeat runs across both settings on the recapture. | [43](#43--30-nov-0030--every-2nd-frame-one-command-rebuild), [42](#42--30-nov-0250--every-frame-diagnostic-remap), [37](#37--30-nov-0540--fresh-v5-map), [28](#28--30-nov-before-1000--fresh-v7-map), [07](#07--6-dec-1130--fresh-cpu-mapping-on-sharanga) |
| Use `--dense` at tight turns | v8 avoided the folds with 12 fps at four turns, then needed one isolated frame removed. One success leaves the choice of spans, sampling rate and repeatability open. | [21](#21--30-nov-1300--v8-denser-turns-and-isolated-frame-rule), [83](#83--31-oct--40-s-frame-rate-and-matching-trials) |
| Retry a folded map from saved matches | Settled against on 8 Dec: remaps of a folded run's matches came out clean in 1 of 4, against 3 of 6 for fresh matching, and on a GPU they save only about 35 min of a 5 h attempt. `run.py` matches afresh on every retry. Open: how to fit even one retry into the 16 Dec window. | [04](#04--8-dec-1727--repeat-gpu-mapping-and-remapping-a-folded-runs-matches-three-times), [06](#06--6-dec-1600--remapping-a-folded-runs-saved-matches), [17](#17--30-nov-1625--saved-matches-remap), [43](#43--30-nov-0030--every-2nd-frame-one-command-rebuild), [07](#07--6-dec-1130--fresh-cpu-mapping-on-sharanga) |
| Training frames, cap and schedule | HQ changed frames and steps together. The 2.5M cap collapsed in some trials, and the short opacity test changed two variables. The 6 Dec default removes the cap on frame count. On 9 Dec a matched comparison on one floor, scored away from training views, gave +0.95 dB from 326 to 652 training views and +0.16 dB from 652 to 1,304, at the same training time: keep every frame. One seed; repeat on the new capture. | [01](#01--9-dec-0611--training-frames-every-frame-every-second-every-fourth), [25](#25--30-nov-10101108--hq-frame-count-and-schedule-trial), [26](#26--30-nov-1010--hq-cap-and-opacity-tests), [54](#54--28-nov-0500--27-nov-build-1-and-cap-fallback). [STATUS.md, lines 13–15](STATUS.md#L13-L15), [round3_readiness.md, lines 160–170](round3_readiness.md#L160-L170) |
| Grid on or off | Grid improved hostel path renders and introduced some wall tints. The public house favoured grid off. A matched, repeatable comparison on the new capture can judge path renders and both corrected and neutral scores. | [23](#23--30-nov-11521215--diag-grid-second-floor-exposure-correction), [22](#22--30-nov-12351255--grid2-first-floor-exposure-correction), [75](#75--1-nov--public-house-grid-on-versus-off) |
| Held-out split | Video scores use interleaved held-out frames with close training neighbours. A contiguous holdout, with common frames across builds and a record of pose usage, is still missing. | [35](#35--30-nov-05550600--diag-insurance-build), [19](#19--30-nov-14151440--v8-build-versus-grid2), [62](#62--24-nov--whole-photo-hostel-training). [FINAL_BUILD.md, line 16](FINAL_BUILD.md#L16) |
| Lens, camera and check resolution | A lit stair test across the iPhone 1×, iPhone 0.5× and OnePlus was proposed. The cited notes contain no measured comparison across the three. The quick and full checks already disagreed. | [51](#51--28-nov-0615--27-nov-dark-stair-recheck), [49](#49--29-nov--960-px-check-versus-1920-px-mapping), [46](#46--29-nov-2100--corridor-footage-and-common-room-passes). [PLAN_28-30nov.md, lines 65–79](PLAN_28-30nov.md#L65-L79), [STATUS.md, lines 318–332](STATUS.md#L318-L332) |
| Independent scale and stair joins | Taped floor spacing anchors the build. The landing row shares the same riser. The corridor tape was approximate, the width detector may see a stair rail, and model door edges have yet to be checked against the survey. | [50](#50--29-nov--tape-survey-for-the-video-builds), [53](#53--28-nov-0500--27-nov-stair-height-sweep), [48](#48--29-nov-1930--joint-v1-build-and-stair-stretching), [47](#47--29-nov-2020--per-floor-v4-build-and-survey-scaling), [35](#35--30-nov-05550600--diag-insurance-build) |
| Per-floor display and a shared walking map | Per-floor display beat the tested merged and joint images. A higher-budget joint model or a joint fine-tune is open. The remaining false floors and seam geometry need a run that tests realistic body movement and a complete stair traversal. | [63](#63--24-nov--photo-hostel-height-cut-merge-sweep), [62](#62--24-nov--whole-photo-hostel-training), [16](#16--30-nov-1940--walker-traps-and-body-radius) |
| Masks, ARCore and hand-off | The mask test measures false detections and CPU throughput only. A real capture with people, ARCore pose agreement against tape, a clean Linux ZIP run and a timed two-floor rehearsal remain planned. | [09](#09--6-dec--person-mask-false-detections-and-speed), [18](#18--30-nov-1448--fresh-clone-sample). [round3_readiness.md, lines 149–170](round3_readiness.md#L149-L170) |
