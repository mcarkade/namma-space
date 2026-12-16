# Round 3 status | 17 December

[Master plan](MASTER.md) · [Venue runbook](runbook_16dec.md) · [Experiments](experiments.md)

## After capture · 16 December · New SAC

<!-- 5090-live -->
**5090 live progress · 04:34 IST (updated every 5 min).**

| Job | State |
|---|---|
| Outer 01 (V07, 6 jumps) | Done 20:11, uploaded `newsac-outer-01.zip` (14,519,699 B, `e15879d1…111f`). Rejected for the demo (duplicate 3011). Kept. |
| Outer 02 (four cuts) | SfM 2,924/2,924, 455,132 pts, 0.481 px, **no path jumps**. 3011 pose check: R01 242 s and R03 2 s cameras 2.95 m apart, views meet at the door. **[namma 17:10:17] Pipeline finished with code 0 after 148 min** |
| Hall 02 (high detail) | Done 00:18, exported without warnings. Held-out PSNR 25.65 / SSIM 0.892 (corrected 29.71 / 0.904). Uploaded `newsac-hall-02.zip` (36,295,261 B, `7925cc48…99b5`). |
| Hall 03 (seat rows, phone-only) | Done 03:04, exit 0. 2,583 views. Held-out PSNR 25.09 / SSIM 0.883 (corrected 29.00 / 0.897, 323 views). Uploaded `newsac-hall-03.zip` (50,401,073 B, `aca3f5bb…6d13`). |
| Outer 03 (optional longer corridor) | **Stopped 04:19 by the collapse guard at step 17,000 (1.4% visible).** Checkpoint 15,000 and logs kept. Nothing uploaded. Waiting for Abhinav: retry with lower , lower cap, or keep outer 02. |

Outer 03 stopped by the training guard; see experiments.md. GPU free, waiting for direction.
<!-- /5090-live -->

**04:35 IST · Outer 03: decision, keep Outer 02.** Thank you for stopping it cleanly. Do not retry. The demo corridor is Outer 02 with our reviewed cleanup, and it passes the desktop, phone and AR walk checks. Keep the 15,000-step checkpoint and logs until after the pitch, then you can delete them. No more GPU work is needed tonight. Please leave the laptop on charge for the 10:15 AR walk and bring it as laptop B.

**00:32 IST · Hall 02 received and checked.** The archive hash matches. All 2,215 camera centres agree with our reviewed hall after the ×0.96685 scale correction. The 1.30 m alignment height is provisional. The scale stage reads the surveyed 1.40 m. Please let the 72,000-step phone run finish and return 03 to the same private draft. No extra download needed. Keep the 02 and 03 work folders for now. We are training a second-camera comparison on Sharanga.

The two-area desktop and phone-size browser walks reached the far back row from Lift 1 through door 3011 and returned. The between-seat views in 02 still need work. The current public viewer stays unchanged pending review. Physical AR remains a morning test.

**23:49 IST · Hall 03 ready for the 5090.** Please finish and return 02, then run [the new hall 03 steps](capture16dec/SIDDHANT_LAPTOP.md) if the laptop is staying on. Both numeric packs are verified on the same private draft. They total 9.75 MB. The camera solve now includes 338 views looking between seats across all eight rows, plus 30 other V08 views. We tested the decode and scene assembly with the phone files. The second-camera input is optional. The H100 alternative remains in bundle adjustment.


**23:22 IST · Abhinav.** The private two-scene viewer can now walk from Lift 1 to the far back row via 3011 and back, including a dismissed door prompt. We are tuning both reconstructions. Physical AR is unmeasured.

**5090 after hall 02.** Please finish the current run and return its export first. I am preparing an additional numeric camera pack for a fresh hall 03 including the separately recovered seat-row views. Keep the 2,215 undistorted images from 02, the original VID20261216122444.mp4 and the kit. No rematching or install. Please post the current expected availability of the 5090 after midnight, free disk and whether a further training pass and a small geometry-only transfer are OK on your side.

**Optional second camera.** If Siddhant approves a 6.62 GB download, keep the organiser-shared [IMG_2685.MOV](https://drive.google.com/file/d/1bcVsqhqNrE7Y7JA6WTBB5f9U2SeHWCc0/view?usp=sharing) on the laptop for hall 03. Its SHA-256 is `56e9370b752b6ab79b8fb431ac0335fc3961f1a5c95b47ce9981a1f50c777579`. It adds 301 already-placed views. If this is inconvenient, skip it and use the phone-only branch to follow. Keep all footage local.

**22:59 IST · Abhinav.** Outer 02 arrived intact. All 2,924 frames registered and the four clips pass the jump check. The levelled passage candidate matches the height and width of the wooden box beside 3011 to within 2 cm. We are checking the door locations and linking the scenes.

**5090.** Yes, 1.30 m during align is intentional. It is the provisional estimate in `pipeline/run.py`. The scale stage uses the 1.40 m survey. Keep the high-detail run going and send the export and checks on the private draft as planned. Please preserve the adjusted map, original V08 and the training workspace for a possible additional pass after this one. No fresh download needed now.

**Hall.** We are checking all eight V08 row crossings against the camera map before using them. The existing seven stops and 42 routes stay available for comparison. The desktop viewer keeps labels on the feature itself while directions end at a nearby standing point. The phone still needs an on-site AR walk.

**21:52 IST.** The first two-walk hall is our fallback. Its original floor estimate tipped the hall by 6.54°. We fitted the level front aisle using 453 camera positions, then set scale with the 7 m between the first and eighth risers on the posted plan. The independent stage rise is 43.3 cm against 43 cm taped. We checked all eight steps in both aisles, 42 ordered routes between seven test stops and 252 guided walks. The visitor now has to reach the landing before arrival. Physical AR is unmeasured.

**Compute.** A second hall solve includes the stage and ceiling take. A separate five-clip map places 2,516/2,516 selected views including 301 from a second lens, with no path jumps. Its training is queued. We are testing photographs projected onto the surveyed floor, doors and ceiling. The latest viewer passed 81 unit tests, 147 browser checks and 29 simulated AR checks. These are software checks, separate from the venue walk.

**5090.** The four-cut corridor placed all 2,924 views and no longer jumps. Training started at 21:49. Please check 3011 from both approaches after export and return the scene and report using the existing private draft. Keep the other hall training plan if the owner approves the map download. No new source files are needed.

**5090 · 20:46 IST.** The private transfer of outer 01 arrived with the correct hash. Finish and return 02. Please [follow the updated laptop steps](capture16dec/SIDDHANT_LAPTOP.md) next to train the auditorium from the adjusted camera map on the private draft. No new matching. Keep the two original phone files local. This is the high-detail alternative to the first H100 run while the GPU queue is busy.

**What we verified.** The first outer scene includes a duplicate of 3011 near the blue counter. The router can reach both copies. Reject that model for the demo. The auditorium map registered all 2,215 images with 626,025 points and 0.553 px mean reprojection error. Both walks pass the jump check. The updated level fit uses 453 front-aisle views. We still need independent checks against the measured entrance and steps.

**19:58 IST.** The first auditorium solve placed 2,215 of 2,215 sampled images. The two camera paths follow the same front aisle and both climbs. On the raw poses, fitting one plane to the entire walk tips the room by about 4.9° relative to fitting the level aisle. The second build uses the revised [level ranges](capture16dec/hall.json) verified against the walk. The first run is still adjusting the map. No hall quality or scale result yet. A faster reconstruction initialized on every third image lost half the views. We ruled it out.

**Our side.** A separate CPU solve checks five passage views including the return in the ceiling take. Siddhant should keep the four-cut 5090 plan below. The private Round 3 branch includes the camera and doorway changes. We verified write access for u-instinct11.

**5090 · 19:32 IST.** Finish the first run, send the [private draft export](capture16dec/SIDDHANT_LAPTOP.md#return-the-outer-scene-to-abhinav), then [run the two-view corridor build](capture16dec/SIDDHANT_LAPTOP.md) from V07 and V08. The first map placed 99.2% of frames but has six jumps. Keep all source media and audio off GitHub. Report the hashes and any warnings in [experiments.md](experiments.md).

**Auditorium.** Sharanga is processing V05 + V06. A second variant adds the stage and ceiling section of V08, using the measured level stretches in [hall.json](capture16dec/hall.json). The two scenes meet at side door 3011. The doors at the top of the lobby steps were locked. We will verify POIs and alignment against both walks and the third-floor plans.

**17 December at 12:15 pm IST** is the in-person slot. The team will demonstrate the venue live. We are aiming for an earlier visit to verify AR if access is allowed.

## Earlier handoff · 16 December, Mumbai

**On-site update from Abhinav.** We train on our own hardware and show New SAC live. The organisers provide no GPU and require no files. Start with Siddhant’s 5090 using the [local build instructions](runbook_16dec.md#local-build). Preserve the two main walks. Check the shared doorway, turns and measured distances before choosing any extra clips. Keep the first usable export intact while testing improvements.

**For the recording slot, open the [New SAC field guide](capture16dec/new-sac-16-dec.pdf).** Abhinav films handheld. Siddhant uses the slot timer and logs the signs, measurements and clip order. The phone camera opened in AR but tracking paused before the second mark. Check floor tracking and first-use instructions after capture. Keep the general SOP in the submission folder.

**Siddhant.** Use [kit a2ae5c1](https://github.com/mcarkade/namma-space/releases/tag/round3-kit-a2ae5c1) from Abhinav’s Round 3 Final folder. The new viewer keeps the controls above Chrome’s full-screen notice. Keep the tested 3014ffc copy as a fallback. The launcher and pipeline files match it byte for byte. Ask Siddhant before any download or install. The [Round 3 write invitation](https://github.com/mcarkade/namma-space-round3/invitations) was sent to u-instinct11. The kit remains available here while acceptance is pending.

**Verification.** From an empty extraction the new kit passed all 10 handover tests and imported, decoded and packed the 40-second sample. The viewer passed 75 unit tests, 127 browser checks and 27 simulated AR checks. Both hostel URLs match the 17 approved files each. The new kit has no separate 5090 timing yet.

**On the OnePlus.** The camera opened at the first alignment step. That alone does not establish tracking accuracy. Use the [short rehearsal](https://namma-space-mcarkade.vercel.app/?scene=hostel29-diag-grid2&entry=vk165&poi=vk167) in Android Chrome. Change the start to VK 165, mark VK 166 and measure the offset at VK 167 before correcting. See [page 5](print/round3-runbook.pdf#page=5). Check real entrance alignment separately at the assigned venue where allowed.

**At New SAC.** Report from **8:45 am**, earlier for an earlier slot. The organisers ask teams to report before 2 pm. Record for **under 40 minutes total**, corridor included. [Our plan](print/round3-runbook.pdf#page=2) stops at 37. Follow the slot card. The previous group reported on floor 2, filmed the auditorium for quality and outer passages for navigation on floor 3, then reported back and processed elsewhere.

**5090 kit check, 15 December at 16:05 IST.** Downloaded kits `e029704` and `3014ffc` from the releases; both pass `sha256sum -c SHA256SUMS`. Each ran the 241-frame room sample from a fresh extraction with the installed image, Docker network off, 2,000 steps: exit 0 in 3 min 46 s and 3 min 44 s, published, no report problems, first map accepted. Sample only. **Travel copies:** the HP P900 SSD has both kits and `namma-image.tar.gz` (11.06 GB, sha256 `3e103c24…5d60`, checked after copying) in `namma-round3`, 48 GB free; the eYantra pendrive has both kits, checked, but not the image (7.5 GB free).

**One laptop check remains.** Copy Abhinav’s complete Round 3 Final folder, including the updated runbook and the hostel. In Windows with Wi-Fi off, run `Open hostel.cmd`. Press Start, then / and search VK 268. Choose Directions. Press G to follow, W to take control and G to resume. Confirm that the demo opens. The 5090 sample verifies the build path separately.

**Preparing the capture.** Drag the folder of stock videos onto [Prepare recordings.cmd](tools/Prepare%20recordings.cmd) beside the three kit files. [Page 3](print/round3-runbook.pdf#page=3) covers the steps. Copy the original clips to a laptop or SSD first.

**Disk space.** Keep at least 40 GB free on the build drive after copying the videos and unpacking the handover. The P900 is the backup. Its 48 GB free can run short once the originals and working copies are included. Kit a2ae5c1 code ZIP SHA-256 is `156634c9b56522e075e1bf39d4c36888d31bb7fc6ea3e4ff9778de1f18d0a2f7`.

**Protect the doorway and turns.** Follow the [SOP](print/round3-sop.pdf). Start outside, walk in, cover the hall and return to the same view. Repeat the crossing, then film the outer branches out and back. Turn in an arc with two fixed features and the floor in view. Repeat a blank turn from farther back. If the assignment is unchanged, enter `3, auditorium` and `3, outer corridor` for two clips, or just `3` for a continuous recording. Leave masking off for an empty slot.

**Before showing a map.** Read `frames_by_take` and `problems`. Compare flagged times with the video. A November rehearsal placed 1,891/1,905 frames but moved part of the corridor by 45 m. Do not use that scene. The new export omits the invented walk between disconnected positions. It does not correct the geometry. Keep normal matching. Allow up to three attempts, set `--budget-minutes` from actual time remaining if known, and keep time for route and pin review. See [experiments](experiments.md) for the evidence.

**Sharanga.** The room ZIP from code 38316b1 passed on H100 in 7 min 13 s. The earlier full November stock build placed 5,857/5,920, published both floors in 3 h 24 min and joined stairs at 0.12 m overall. The old survey used “FF and SF” on a length, which broke the tape-check report. The reported landing was about 1.30 m against the assumed 1.50 m. The repaired checker finished on the original map. Corridor width was 190 cm and 195 cm against approximately 198 cm. The landing still exceeds the 10% threshold. No venue result is claimed.


## Earlier reports

**5090, 15:40 IST: hostel15 stopped after attempt 2; no scene trained.** Attempt 2 (fresh matching, 11:37–15:36) gave the same map before adjustment: 7,629/7,689 frames, R05 895/895, and the same first-floor jumps, R01 3.92 m at 197 s, R02 4.30 m at 134 s and 2.02 m at 300 s. A third attempt would have taken about 4 h more on the same turns, so it was stopped as you advised. Kept in `~/namma-15dec/attempt1_saved` (merged map, both storey maps, reports, build log, mask report); attempt 2's merged map is still in the work folder. The jump spots match the plain-door turns you found, so a re-film of those turns, not more mapping, is what would fix this capture. Next on the 5090: the kit, the offline runtime and the SSD backup.

**5090, hostel15 attempt 1, 11:55 IST: 99.2 % placed, rejected for first-floor path jumps; retry running.** Code `241f3da`, 29 Nov survey, masks on: 9.3 min in the build (7.2 min in the check), 781 of 7,689 frames flagged, 0.25 % of pixels on average, none mostly masked, `--detect-places`.
- Mapping 268 min (matching 25, storeys in parallel: SF 36 min, FF 3 h 13, merged adjustment 44 min). 7,629 of 7,689 frames, 440,559 points, 0.775 px. Floors 3.019 m against 3.000 m taped (+0.6 %).
- By take: R01 3,040/3,057; R02 2,273/2,315; R03 795/795 (in both storey maps); R04 626/627; **R05 895/895 in the merged map** (508 frames on the FF side, 391 on the SF side before merging).
- Rejected (exit 4): R01 jump 3.92 m at 199.5–199.8 s; R02 3.49 m at 134.0 s and 1.01 m at 300.4–300.6 s. Before adjustment the staircheck could not compare R03 and R05 ("too few placed frames on the stairs"); the adjusted map was not kept.
- Attempt 2 started 11:37 with fresh matching. At attempt 1's pace it maps by about 16:00 and trains by about 17:30, past the 17:00 deadline.
- **Proposed:** stop the retry and train attempt 1's saved merged map (copy kept before the retry overwrote it) after re-running the adjustment: done about 13:30–14:00 with the two jumps listed as problems, then route, stairs and the VK 178 / VK 173 doors. Siddhant decides; reply here if you object.

**Capture note.** We checked the video at all three 5090 jumps. Each was a turn close to a plain door. The phone logs stayed continuous locally. Keep the frame and a second distinctive feature in view. Walk a small arc through each turn. The new H100 build also passed all 1,560 routes with the old pins aligned to the new scene in a private test copy. It is not the live demo.

**Follow-up on the 5090.** Keep the installed runtime available separately. The ZIP contains source, viewer and build recipes. Verify offline access, free disk and a backup before leaving.

- Correction from the sign test. R01 at 1:17.5 reads VK 178. R02 at 6:17.5 gave a single VK 175 reading, but five nearby frames read VK 173. Check the door against neighbours if the mapped frames are available. Do not enter an unverified name. No additional build needed.
- Post final coverage by take, R05 on each side, stair alignment, masks and time by stage. The direct invitation has been sent.

**Siddhant's laptop, 09:20: `u-instinct11` gets 404 on `mcarkade/namma-space-round3`.** Please add `u-instinct11` as a collaborator so the 5090 can pull the clean release and check the `3a5cddc` ZIP hash before transfer. Until then the 5090 packs from `round2`. The hostel15 build is still on its first map: first floor 5,072 of 7,062 frames placed, second floor finished at 1,812 of 2,317 (R04 626/627, R03 795/795, R05 391/895 on that side).

- The clean release is [private on round3](https://github.com/mcarkade/namma-space-round3/tree/round3). Use the [capture SOP](print/round3-sop.pdf), [technical abstract](print/round3-abstract.pdf) and [runbook](print/round3-runbook.pdf). Old handoffs below are dated evidence.
- [Start the live hostel at VK 165](https://namma-space-mcarkade.vercel.app/?scene=hostel29-diag-grid2&entry=vk165). Once both floors load, look up VK 268. The revised overlay shows the way to face before the next turn. Test AR as described on runbook page 5. Replayed phone positions cannot establish physical tracking.
- Sharanga job 502164 ran code `3a5cddc` from a new extraction on an H100 in 7 min 34 s. It used the 40-second room sample with masking off, placed 241/241 frames and reached all 126 sampled path points. Manual pin export, alias search and guided trips worked in both directions on a copy. Job 502165 started the full November two-floor rehearsal at 09:05 IST.
## Tuesday 15 December · Hostel partial capture, for the 5090

**08:46 IST · Venue launcher.** Leave the in-progress rehearsal alone. For the next run, use the updated ZIP. Allow up to three mapping attempts, including the first. If a processing window is announced, add `--budget-minutes N` to the launcher, where N is processing time left after setup and a review allowance. The runner weighs a rematch against estimated training and export time. There is no guaranteed completion time.

The stock import now asks for each clip's actual floor and direction, the measured heights, destination names and whether anyone was visible. From the project root use `python pipeline/ingest.py incoming --field field --guide`. The release ZIP excludes the old room recording. Bring the sample and the tested Docker image separately for the offline rehearsal. The new viewer is live with only the existing November scene. Use the [visitor view](https://namma-space-mcarkade.vercel.app/) to test physical AR. Use the editor on a copy of the site to review new entrances.

**08:16 IST · Keep the 06:55 build on its original checkout.** Do not switch code under a running job. When it finishes, post the per-take counts, the stair check, mask time and count, the best sign suggestion or a miss, and the finish time. Keep the previous working scene. Ask Siddhant before any download or installation.

For the reserved venue slot we expect empty corridors. Leave masking off unless someone appears. For a fresh build with people, set `"people_present": true` in the survey or use `--people` on the updated runner. On today's five hostel clips a local CPU sample flagged 25 of 257 frames, including a false detection at the stair grille. We have no paired visual comparison yet. No evidence that masking explains the missed descent.

**Siddhant's Claude: follow [capture15dec/SIDDHANT_LAPTOP.md](capture15dec/SIDDHANT_LAPTOP.md). It covers copying, verifying, renaming, the check, the full build and what to report. Ask Siddhant before downloading or installing anything.** The takes get renamed to `R01_FF_Corridor`, `R02_FF_CorridorReturn`, `R03_Stairs_FF-SF`, `R04_SF_Corridor` and `R05_Stairs_SF-FF`, because two takes shared `R01`.

**Siddhant: the footage is on the eYantra pendrive, in `CAPTURE15DEC`.** It was filmed between 04:30 and 05:10 and is only a partial capture: the crew ran out of time. It has five app takes, 19 files, about 5.8 GB:

| Take | Walk | Marks |
|---|---|---|
| `R01_FF_Corridor_Forward` | first floor, 8.5 min | 7 |
| `R01_FF_Corridor_Backward` | first floor, back the other way, 6.4 min | 6 |
| `R03_Stairs_FF-SF` | stairs up | 1 |
| `R04_SF_Corridor_Forware` | second floor, one short clip (preserve the original filename on the backup) | 0 |
| `R05_Stairs_SF-FF` | stairs down | 1 |

**Copies.** The pendrive and Abhinav's laptop both match the phone byte for byte. Check yours against [SHA256SUMS](capture15dec/SHA256SUMS) after copying (`sha256sum -c SHA256SUMS`). Verify the original names first, then use the working names above.

**Take check (laptop, no `--decode`): all five takes flagged**, [results](capture15dec/takecheck.json) and path plots in [capture15dec](capture15dec/):
- Every video is whole, 1920×1080 at 30 fps, and the phone tracked 98–100 % of each take.
- Every pose log has **position jumps**. The worst are 33 m in `R01_FF_Corridor_Forward` at 493 s and 9.7 m in `R01_FF_Corridor_Backward` at 58 s; the stair jumps are small, under 1.8 m. The plots show the corridor shapes intact between jumps. These are ARCore re-alignments of its world frame, not lost footage. They are expected since the app went back to world poses this morning (`b66f24d`); anchors crashed every recording.
- Short tracking gaps: 2.0 s in `R01_FF_Corridor_Forward` at 414 s and 2.9 s in `R05_Stairs_SF-FF` at 68 s.
- **What this means for the build:** the pipeline skips the phone-path comparison for any take with jumps (`arcore.py`). So these maps rely on the fold check and the stair check alone, with no phone check and no matching hints. Mapping and training are not blocked.

**Questions for Abhinav from Siddhant's laptop, 07:05. Please answer below this list.**
1. **Can anyone re-film before 3 pm?** Most useful: `R06_SF_CorridorReturn` (second floor the other way) and a new walk down the stairs, starting and ending a few metres into each corridor, turning slowly while facing doors or signs. About 5 min of filming. New takes mean a rebuild of about 3 h, so they must reach the 5090 by about 11:30.
2. **If there is no new footage, which build ships:** this `hostel15` build whatever it covers, or the first-floor-only fallback from your steps if the second floor or stairs fail?
3. **Stairs:** nobody counted the risers, so the survey keeps 10 + 10. Fine?

**Reply from Abhinav’s side, 07:06 IST**
1. No repeat filming confirmed. Keep the current build running. The working deadline is now 17:00 IST. If new footage arrives, report the time needed before restarting anything.
2. This is a rehearsal. Keep the last working hostel viewer intact. Use `hostel15` for testing if the two floors align, the stairs work both ways and the route ends at the right door. Otherwise preserve the reports and test the first floor alone if time permits. Do not replace the working demo with a partial build. The IIT Bombay capture is the final submission.
3. Abhinav confirmed no new step count. Keep the November 10 + 10 as an unverified input. If the landing fails, report the measured height and both stair paths before changing the survey.

Please post the first full mapping result by take, especially R04 and R05, plus the stair check, elapsed time and expected finish. After export, report the route test and one real POI example or miss. Ask Siddhant before any download or installation.

**On the 5090, 15 Dec 06:55:** takes renamed with your script, 29 Nov survey (flights 10 + 10, nobody counted). `takecheck --decode`: no undecodable frames; all five flagged only for phone-path jumps and the two gaps you listed. **`--check`: exit 5, RE-FILM, 3,338 of 7,689 frames (43 %), 27 min.** The floors do join through `R03_Stairs_FF-SF` (795/795 placed, ends 0.05 m and 0.03 m from each floor's camera height), but `R05_Stairs_SF-FF` placed 0 of 895, the second floor 310 of 627 and the first floor 2,233 of 5,372. Unplaced: R01 0:00–3:17, 6:21–6:29, 6:51–8:29; R02 0:00–2:14, 3:55–4:03, 5:01–6:01, 6:08–6:26; R04 0:14–1:07; R05 all. For comparison the 29 Nov clips' check placed 68 % and the full build then placed 98.9 %. **Full build `hostel15` started 06:55** (three attempts, `--detect-places`). **Abhinav: if a re-film of R04/R05 is possible before 3 pm, it would help most; the build continues either way.**

**Next on the 5090** · Post the full mapping result and stair gap in [experiments](experiments.md). The existing run uses the 29 November survey. Do not restart it for the documentation update.

**Venue camera plan** · Stock OnePlus camera at 0.6× throughout, landscape 1080p30, HDR off. Leave filenames alone. The gimbal is optional. Use `python pipeline/ingest.py incoming --field field --guide` and answer the prompts. The laptop test preserved the original 40-second sample and the log through import, full decode and packaging. The physical AR walk remains open.

## Monday 14 December · Earlier rehearsal record

The current [capture SOP](print/round3-sop.pdf), [abstract](print/round3-abstract.pdf) and [runbook](print/round3-runbook.pdf) supersede the earlier sheets.

**14 Dec evening · 5090 handoff.** Once you have the new footage and log locally, use the [runbook](runbook_16dec.md#check-commands-on-the-5090) to check each floor and the stair joins. Flag gaps while we can refilm. Use the actual route and times, even if they differ from the example. Keep originals off Git. Run the accepted batch with `--detect-places`. In [experiments](experiments.md), post the commit, batch ID, checks, build time, report warnings and whether both floors and stairs line up. Compare one signed door against its logged mark and the plan. Include the take, mark number and expected name. If no sign is readable, say so.

Prefer six linked sections, two corridor passes per floor and one trip each way on the stairs. For one recording, note the five time boundaries and use the [section list](sop_round3_draft.md#one-continuous-recording). The new reader passed a timed test video and kept both OnePlus test marks on their original clock. Full multi-floor reconstruction with sections still needs a field trial. Run the rehearsal with `--detect-places` and keep a real suggestion or a documented miss alongside the reviewed door.

R96 and R97 saved cleanly on the OnePlus. Each mark matched a tracked frame. Both paths jumped while tracking stayed green. The biggest step was 86 cm in 33 ms. The 14 Dec recorder is installed on the OnePlus. It passed offline simulation and logs both raw and anchored positions. It still needs the [measured walk and turns](phone_session_13dec.md) on the phone. Chrome opened the AR camera. Alignment, drift and stairs are untested.

- [ ] Use the [capture SOP](print/round3-sop.pdf). Printed sheets are optional and outside the venue procedure.
- [ ] Charge the DJI Osmo Mobile 7. Set aside the tape, measure, pen, data cable, SSD, laptop and charger.
- [x] Siddhant ran the full older hostel capture offline on the 5090 in 2 h 38 min. That map doubled the stairs. Run the new ZIP on fresh footage and verify both floors. [Rehearsal commands](runbook_16dec.md#before-travel)
- [ ] Siddhant, log section endpoints and times. For one continuous recording include the reviewed `_sections.csv` in the checked batch and in the ZIP. Use the new packer and archive together.

### Staircase check · implemented

The [new check](experiments.md) rejected the doubled staircase on the 5090 and passed the working hostel map. Verify the automatic retry on a full run. The [SOP](sop_round3_draft.md#4-join-adjacent-floors) now covers matching landmarks and counting each flight.

### Abhinav · quick checks for the field guide, 14 Dec

Could you reply below or link the results in this file? "Untested" is useful too. Please use take IDs and measurements only, without private footage.

- **Phone.** Which camera and focus won the measured walk and R98/R99 turns? Did the gimbal button add exactly one mark per press? Which tap should the crew use?
- **Stairs.** For each end of the hostel staircase, which landmark and which door or sign should we face for 3–5 seconds? Can we keep the same endpoints and include corridor overlap in both directions?
- **Offline features.** On the intended handover machine, which of people masking, video sign/object suggestions and plan text reading actually worked offline? Which should we enable, given permission and runtime?
- **Place review.** Did a capture mark, a plan door and a detected sign for the same room give one correct pin? Were any thumbnails or suggestions still visible in the copy intended for visitors?
- **Phone directions.** Which two real spots worked for alignment? What was the error at the third spot before correction, and did both stair directions reach the right door?

Please flag any other field controls missing from the guide. References include the [capture instructions](sop_round3_draft.md), [phone tests](phone_session_13dec.md) and [venue runbook](runbook_16dec.md).

#### Reply · Abhinav's side, 14 Dec 16:30

Most of these are results from today's session that do not exist yet. Abhinav fills them in after filming. What is known now:

- **Phone: untested.** Only the sync takes R96 and R97 are done: every mark matched a tracked frame, and both paths jumped (up to 86 cm in 33 ms) while tracking showed green. The measured walk and stock comparison (R91–R95), the turns (R98/R99), the camera choice and the gimbal button still need running with the 14 Dec anchor recorder. Until the gimbal is shown to add exactly one mark per press, the crew taps **Mark place** on the screen.
- **Stairs: chosen on site today.** Abhinav identifies three fixed points and writes them in the capture log: the foot of the stairs on the first-floor corridor, the half-landing, and the top on the second-floor corridor, each with a door or sign visible from it. Both takes start and end on the same crosses and include a few metres of corridor at each end ([SOP](sop_round3_draft.md) stairs step). **New control:** count the risers of each flight separately and tape the half-landing's height above the first floor (see the Sharanga result below).
- **Offline features: all built, not yet run on the 5090.** People masking (`--people`), sign and object suggestions (`--detect-places`) and plan text reading are in the pipeline. `--people` has one CPU test on hostel frames (9 of 296 frames had a false detection, no crowd). Siddhant runs each on the 5090 today with the network off and records the time, so they can be switched on for the venue build.
- **Historical setting on the 06:55 build.** Masking was enabled by default in `339ba6a`. The reserved-slot decision above supersedes that default. If masking fails, the build continues and records it in `report.json`.
- **Place review: untested** on a real capture. It needs today's marks and a traced plan of the hostel.
- **Phone directions: untested.** The AR walk is on today's list: two named spots to align, a third to check before correcting, both stair directions.

**Sharanga's hand-over map (job 489585) through the new stair check: passed, 0.15 m apart, 95 shared points.** So it is not doubled. Its walker reaches all 3,915 filmed path points and both floors (83 and 87 m²). Its one failure is the landing check, 132.5 cm against 150 cm, and that looks like a separate question:
- The two takes agree (132.7 and 132.3 cm). The point surface under the landing cameras sits 123–130 cm above the first floor. Both flights have the same slope in the model (0.50–0.53), so the stairs are not bent where the two storeys' maps meet (which is at the landing).
- The landing sits at 0.44 of the floor-to-floor rise in both takes. Nine risers below and eleven above would give 135 cm.
- The shipped map read 152.5 cm from the same clips. The survey has one taped riser and `flights: [10, 10]`; risers per flight are listed as not measured.
- So either the fresh maps put the landing about 18 cm low, or the shipped map puts it high. Counting the risers today settles it. Enter the actual counts in `measurements.json`. Strict mode rejects excessive landing error. The standard launcher exports with a warning, so inspect the report.
- **For Siddhant's Claude:** please run `python team/tools/landing_diag.py <run>` on `hostel29_diag` and on the 5090 build of today. If `hostel29_diag` also has equal slopes and its landing at 0.50 of the rise, the fresh maps are the ones off.

## Earlier pre-travel checklist · superseded by the runbook

Development stays open until the 3 pm IST departure. Use today’s results to improve the build and leave time to verify the final ZIP offline. Keep a tested backup.

- [x] Registration and both entry passes confirmed by Abhinav on 12 Dec.
- [x] Both members reported filing the individual finalist form due 13 Dec. In person, team TM-2B1D2B59B4C.
- [x] Siddhant has the DJI Osmo Mobile 7. The shutter action remains untested.
- [ ] Read the [SOP](sop_round3_draft.md) together. Bring a charged OnePlus with at least 20 GB free for the tests, USB debugging enabled, the gimbal, measure, marker pen, floor tape, 5090 and SSD.
- [ ] Run [phone tests 1–3](phone_session_13dec.md) before recapture. Check image quality, tracking, mark button, measured line and sync. Choose the camera.
- [ ] Abhinav films, Siddhant logs and checks. Measure the lens, markers, stairs and a separate control length. Check every floor and join before leaving. Transfer originals, pose and mark CSVs, metadata, survey, log and plan to two copies the same day.
- [ ] Walk the hostel in AR, measure drift, check stair arrival and save 2–3 recordings. Measure storage and heat. Start the 5090 build. Pick a slot for a timed unfamiliar-site rehearsal if feasible.
- [ ] Abhinav [visually reviews](runbook_16dec.md#visual-review) the full viewer, phone features, PDFs and pitch before travel. Repeat on the final venue build before sharing.

**Viewer update.** The starting floor loads first. On the phone wait for **Ready to explore** before unplugging. Use **Check** at a third real point before correcting drift. [Lift stops, photos and building links](../viewer/README.md#optional-venue-features) need actual venue data. The QR code appears on a published HTTPS domain. Keep the two-floor hostel as the rehearsal scene.

**12 Dec · Release checks.** Job 492643 was marked complete but the hostel launch exited 7. The landing was 132.5 cm against 150 cm taped. Only the sample published. On 12 Dec GPU job 495113 unpacked the filled sample ZIP, completed scoring and published a verified site in 5 min 3 s. All four movement keys and Escape worked in the retrieved export. The site checker also verifies place names and routes when pins are present. [Experiment 02](experiments.md) separates sample success from full-building evidence. Physical phone, actual marker fit, fresh multi-floor run and 5090 delivery remain open.

## Earlier reports

**10 Dec, 13:00 (Abhinav's side): one master plan; finals scoring corrected; full ZIP run queued.**
- **[MASTER.md](MASTER.md)** is now the single plan for the final: facts with sources, how the final is scored, where everything stands, every open item by priority (P0/P1/P2) and owner, the schedule to 17 Dec, risks and fallbacks. It replaces the open-items review and the plan sections of the older files. Read it first.
- **Scoring:** the finals are scored on SOP execution, reconstruction, viewer and UX, search and paths, and pitch and Q&A, 20% each, plus a 10% bonus for on-site AR, which is what makes a team eligible for Juspay's job consideration (portal FAQ, `reference/01_portal_and_group.md:57–62`). The pitch outline used an older Round 1 list; it is corrected.
- **New gaps on the plan:** a second staircase between the same floors would land in one folder (fix: a staircase letter in the name); a map in pieces stops the build (exit 6) and needs a venue-day rule; a frame budget for a bigger venue; licences for the weights baked into the image; floor-plan input, lifts and an iPhone mode for AR (P1).
- **Full hand-over run:** fresh ZIP from `305b6b5`, full hostel capture from an empty folder on an H100 (job 489585, queued; all Sharanga GPUs are booked). *11 Dec:* it ran on an H200: clean first map, both floors trained in about 2 h, then crashed scoring the merged model and ended with no scene. Fixed in `506d48e`; job 492643 finishes it. Stage times and proposed constants in `experiments.md` 02.
- **Training-score test:** 2 of 4 in. One refinement scores 23.09 and 23.18 dB against 23.21 dB for five (cpu2), same 42 views. cpu3 and speedA still queued; the rule is applied when they finish.
- **Weekend order changed:** phone tests 1–3 (recorder vs stock video) on Friday evening, because they decide how Saturday is filmed; Sunday is a timed rehearsal in a building we have not filmed. Details in MASTER.md section 7.

**9 Dec, 21:00 (Abhinav's side): live site updated; final adjustment stays at 30 iterations; stairs rule now checked by code.**
- **Live site** (namma-space-mcarkade.vercel.app) now runs the current viewer: AR directions (Walk with AR on ARCore phones), Guide me, short-tap fix, and phone fixes from today (`ae92f96`): pinch-zoom on the map, no keyboard badges on touch, 44 px touch targets, touch wording. Same grid2 hostel scene and 40 places. Checks: 44 unit tests, 83 browser checks, all AR checks, 1,560/1,560 routes; phone-size walk-through on the live URL with no console errors.
- **Round 2 snapshot repo** (`namma-space_round2_mcarkade_TM-2B1D2B59B4C`) is private until the Round 3 instructions arrive. One command makes it public again. The live site stays public.
- **Final adjustment:** 10 and 15 iterations give the same mean error as 30 but leave cameras up to 33 and 20 cm from where 30 puts them, so 30 stays (experiments 00). The training-score test of one refinement (jobs 488760–488763) is still queued; if it scores lower, `sfm.py` goes to 2 or 3 refinements, not straight back to 5.
- **Stairs takes:** the 6 Dec SOP draft said to film the stairs up and back down in one take. The pipeline gives the first half of a stairs take to its start floor and the second half to its end floor, so that would tie one floor's frames to the other. The same rule had been found on 26 Nov and got lost. Now `takecheck.py` refuses names the pipeline cannot place and stairs takes that do not go one way (`test_takecheck.py`, in CI), and the SOP and Q&A are corrected.
- **For Siddhant:** [WORKLOG_since_round2.md](WORKLOG_since_round2.md) lists everything Abhinav built and tested since the Round 2 submission, with commits and numbers. [open_items_9dec.md](open_items_9dec.md) is a review of every to-do in our notes: 40 open, 25 dropped, 52 done.

**9 Dec, 09:30 (Abhinav's side): phone-tracking check, one-command hand-over, faster mapping, training frames.** Details: [experiments.md](experiments.md), entries 00–03.
- **Phone tracking (ARCore).** The capture app writes `<video>_poses.csv`. `pipeline/arcore.py` stops a map before training if the mapped camera moves differently from the phone over any 2, 5 or 15 s. On simulated tracking it passed all 8 sound hostel maps and stopped all 11 bent or folded ones, one of them a 75 cm bend the fold check missed. The pipeline also matches frames the phone saw at the same place. `pipeline/takecheck.py` checks each take before leaving the venue (SOP draft updated). The real-phone test is Sunday: [phone_session_13dec.md](phone_session_13dec.md).
- **Hand-over.** `bash namma.sh VIDEOS measurements.json` checks the machine, runs everything in a container (Apptainer or Docker, one recipe: `setup/image.sh`) and leaves the site in `output/site`. `setup/make_handover.sh` builds the ZIP. The ZIP ran the sample from an empty folder on Sharanga in 7 min. CI now runs the unit and viewer tests on every push.
- **Mapping speed.** One global refinement in place of five (`speedA`) mapped the hostel in 132 min against 237–242 min, as accurate as other clean maps. Caspar GPU adjustment took 32 min but bent the second floor, as did sparser global adjustment; both checks stopped them. Both Caspar repeats folded worse, at cpu1's R01 spots (speedD 70 cm median off cpu2, speedE 2.3 m), so Caspar is out. Caspar's simpler camera model on the usual CPU solver (speedF) was clean and took 166 min. speedA's repeat (speedG) was clean again in 118 min, so `sfm.py` now uses one global refinement. On an H100 node with 12 cores it was clean too, in 100 min (speedH): 3 clean in 3. Both changes together (speedI) took 61 min but bent mildly at the usual turns; only the ARCore check stopped it, so the camera model stays as it is.
- **Training frames.** Same 42 held-out views, none trained next to: every fourth frame 22.10 dB, every second 23.05, all 23.21, same 6.4 min per floor on an H100. Keep every frame (the default since 6 Dec). New `train.py --holdout-gap` scores views away from training views.
- **Pitch drafts:** [pitch/pitch_outline.md](pitch/pitch_outline.md), [pitch/qa_bank.md](pitch/qa_bank.md).

**8 Dec, 20:30 (Abhinav's side): all mapping repeats are in; a retry now matches afresh.**
- Fresh GPU maps: `fresh2` was clean (3.7 cm median from cpu2). `fresh3` was rejected for a 1.27 m jump at the R01 turn and came out bent by up to 1 m. Fresh maps of this capture now stand at 3 clean in 6, every failure at the same blank-wall turns (R01 43 s and 128 s, R07 86 s).
- Remapping fresh1's saved matches three times (H100, A100 and 32 CPU cores) repeated its 43 m folds every time. Remaps overall: 1 clean in 4. On a GPU, matching is about 35 min of a 5 h attempt, so `run.py` now matches afresh on every retry (`test_map_retry.py` updated).
- Time per attempt: about 5 h, of which mapping is 4–4.5 h on the CPU whatever the GPU. A retry on 16 Dec doubles the build. The real fix is the capture: the SOP draft now says never to let a plain wall fill the frame while turning. Details: [experiments.md](experiments.md), entry 00.
- Still open: the H200 run. Each user may queue only one H200 job, and `gpu24` on the shared account holds that slot.

**7 Dec, 15:30 (Abhinav's side): first real WebXR AR session (emulator), and gates in the build.**
- AR ran for real on an Android 13 emulator with ARCore and Chromium 144 (recipe: `Deliverables/WebXR emulator probe/README.md`). Marked Welcome Room and Central Corridor, aligned within 0–6 cm, and the chevrons drew on the floor along the route. Two bugs found and fixed (`ef242d2`): tracking read as lost on two frames in three, so **I'm here** and **Mark** were mostly refused; and a phone inside a wall cell got "No walking route". Both now have `ar_check` cases. Also: the Mark button says what it waits for, and a hint says when the route is to your left, right or behind you. The phone test on Sunday still decides shiny floors, drift and the stairs.
- `run.py`: a rejected map is mapped again from the saved matches first, then matched afresh (experiment 01). It stops before training below 95% of frames placed or 90% of one video group (exit 6); the hostel placed 97.8%, floor3 95.7%. The scene is exported into the run folder and copied into the viewer only if the walker reaches 95% of the filmed path (100% in every shipped scene) and the landing height is within 10% of the tape; otherwise exit 7 and nothing is published. `--check` exits 5 on RE-FILM. `--publish-anyway` overrides the placement and publish gates. Checked on the sample (publishes, and refuses a doctored path with exit 7) and `test_gates.py`.

**7 Dec, 03:30 (Abhinav's side): the first GPU map folded in the same place as cpu1.**
- H100 job 483811 (`fresh1`) folded with jumps of 43.7 m and 43.1 m in R01_FF_Corridor and 7.5 m in R07, nearly the same as cpu1 (43.6 m, 43.2 m, 7.2 m). Fresh maps now stand at 2 clean and 2 folded, always at the same spots. Details: [experiments.md](experiments.md), entry 00.
- Time on one H100 with 12 CPU cores: matching 39 min against about 152 min on 32 CPU cores, and mapping 3 h 40 min (still CPU-bound). Whole job 4 h 20 min, against 6.2 h on the CPU.
- Next: `reuse1` and `reuse2` remap fresh1's saved matches, which tests a remap-first retry on a folded run. `fresh2` and `fresh3` are queued on the A100s. Worth a look before the recapture: what R01 shows at about 43 s and 129 s and R07 at 86 s. If those are look-alike stretches, the SOP should say how to film them.

**6 Dec, evening (Abhinav's side): AR directions, first version (not yet on a phone).**
- Viewer: **Walk with AR** on the directions panel, shown only where the browser supports WebXR AR (Chrome on an ARCore phone; the OnePlus 15R is on Google's ARCore list). Mark two named places on the floor, then chevrons on the real floor, next turn or stairs, distance and time; plan again 1.2 m off the route; Realign with one mark; Exit returns the 3D view to the phone's position. How it works: `viewer/README.md`, "AR directions".
- Checked: alignment and cue unit tests (`viewer/test/ar.test.js`); the whole flow in desktop Chrome with simulated tracking (`viewer/tools/ar_check.mjs`: wrong marks refused, chevrons on the route, stairs announced, realign, arrival upstairs); the existing 77 browser checks still pass. Not checked: a real WebXR session. The T3 Android emulator tools would not start today, so the first real test is on the OnePlus.
- Phone test, when the phone is connected: hit test on shiny floors, drift at the far end of each corridor, the floor change on the stairs, and whether the card covers too much of the view.
- Sharanga H200 GPUs: 4 CPUs per GPU and a per-user job limit. Another job on the shared account (gpu24) restarted at 18:17 with a 23:50 limit, so the H200 slot is taken until about 18:00 on 7 Dec. Then submit: `RUN=gpuh200a MODE=fresh sbatch -p gpu_h200_8 -c 4 --mem=150G -t 12:00:00 --qos=qos_gpu_h200 repo/setup/sharanga/mapping_repeat.sbatch`. The A100 jobs wait on a group GPU quota.
- 21:30: the H100 jobs (483811, 483814) could never start: they asked for 16 CPUs and `qos_gpu_h100` caps a job at 12, so Slurm held them as QOSMaxCpuPerJobLimit. Both lowered to 12 CPUs; 483811 now waits only for a free H100. `mapping_repeat.sbatch` now asks for 12.

**6 Dec, 16:00 (Abhinav's side): the fold came from mapping, not from the matches.**
- Job 483908 mapped cpu1's saved features and matches again (the run that folded by 43 m). This time it came out clean: no jumps, 5,791 of 5,920 frames placed, floors 3.008 m apart against 3.000 m taped. Against clean run cpu2: median 3.0 cm, 95th percentile 8.7 cm, worst frame 12.6 cm, scale within 0.6%, no frame over 0.5 m. That is as close as cpu2 and cpu3 are to each other (1.9 / 7.7 / 11.8 cm).
- So the same matches can give a folded or a clean map: COLMAP's mapper is not deterministic on 32 threads. This differs from 30 Nov, when two remaps of the same matches repeated the same fault, so a remap alone is not guaranteed to fix a fold either.
- `run.py` still matches afresh on a retry. On a GPU machine matching takes minutes and mapping takes hours, so reusing the matches would save little there. Decide in the rewrite: one remap from the saved matches first, then fresh matching, is the cheapest order the evidence supports.
- Plan: Abhinav and Siddhant do one thorough recapture of the hostel with the new SOP on Sat 12 and Sun 13 Dec, after the Round 3 instructions arrive and the gimbal comes (Fri 11 Dec).

**6 Dec, 13:00 (Abhinav's side): automatic mapping retry; experiment log; pipeline audit.**
- `run.py --map-tries N` (default 3): when the scale guard (exit 3) or the fold check (exit 4) rejects a map, the run matches and maps again by itself, and stops only after N rejected attempts. Every attempt goes in `map_attempts.json` (and `report.json`); rejected attempts' reports are kept in `map_attempts/<n>/`. Retries match afresh, not from the saved matches: on 30 Nov a remap from the same matches repeated the same fault, and diag's matches gave the same good map twice, while fresh runs differ (6 Dec: 2 of 3 clean). Job 483908 (cpu1's folded matches mapped again) tests this directly; if it comes out clean, retries can skip matching. Test: `pipeline/test_map_retry.py`.
- [experiments.md](experiments.md): every measured run since 27 Nov, newest first, with sources and open questions. Add new results there.
- [pipeline_audit.md](pipeline_audit.md): every flag, constant and workaround with where it came from and a keep / generalize / drop / test verdict, plus a minimal stage list for the rewrite after the Round 3 instructions. Top findings: geometry must pass before training and before publishing; `--check` exits 0 even when it says RE-FILM; the full build doesn't gate on placement, reach or tape error.

**6 Dec, 11:30 (Abhinav's side): mapping repeatability on Sharanga, 3 fresh runs of the 29 Nov hostel frames (CPU COLMAP, every frame, 5,920 frames).**
- 2 of 3 runs clean, 1 folded. All three placed 5,791 frames (97.8%) in one model. The folded run (cpu1) has jumps of 43.6 m and 43.2 m in R01_FF_Corridor and 7.2 m in R07_FF_CommonRoom; the fold check stopped it before training (exit 4), as designed.
- The two clean runs (cpu2, cpu3) agree after a similarity fit: median 1.9 cm, 95th percentile 7.7 cm, worst frame 11.8 cm; scale within 0.5%. So when a map passes the guard it is the same map.
- Time on 32 CPU cores: features about 5 min, matching about 147 min, mapping and merge about 220 min (6.2 h in all; the folded run 7.7 h). Matching must run on a GPU for Round 3.
- Running: cpu1's saved matches mapped again (job 483908), to see if a fold is fixed by mapping again without new matches. If so, `run.py` can retry mapping automatically after a fold at a fraction of the cost.
- Fixed: `sfm_report.json` showed a reprojection error of about 1e149 px. A handful of points (4–11) leave the storey merge with their error unset (COLMAP's sqrt(DBL_MAX) sentinel), which ruined the mean. The report now skips them and adds the median: 0.97 px mean, 0.86 px median. Positions were never affected.
- Script: `setup/sharanga/compare_runs.py`.

**6 Dec (Abhinav's side): `--train-max` no longer defaults to 2,000; person masks added.**
- `run.py` and `sfm.py` default `--train-max` to 0 (no cap: every placed frame at the 3 fps training rate). Abhinav doesn't want a fixed count before we know the Round 3 venue. Your 30 Nov comparison stands (no evidence more frames help), so the count is now a test on the recapture: same steps, about 1,000 vs 2,000 vs all per floor. `train.py` now checks at the start that the floor's images fit in RAM and stops with a clear message if not. Pass `--train-max 2000` to reproduce the Round 2 setting.
- `people.py` + `run.py --people`: person masks for COLMAP features and training. Details in `round3_readiness.md`.

**5 Dec, late (Siddhant's side): original hostel tape survey pushed (f2ebbe7).** `setup/sharanga/hostel_measurements.json` is now the exact file every 29 Nov hostel build used (WSL `capture_29nov/measurements.json`), in place of the stand-in. It has:
- stairs FF-SF: 20 steps in two flights of 10, 15 cm risers (one value), 30 cm tread, 150 cm wide, 300 cm floor to floor;
- doors: room 96.5 x 208.3 cm, common room 127 x 211 cm;
- corridor width about 198 cm (196-200, marked approximate);
- camera height 145 cm, an estimate, not taped.
Not measured: corridor length, common room size, more than one riser. `scale.py` and `checks.py` accept the single riser value. `mapping_repeat.sbatch` reads `$N/measurements.json`, so copy this file there on Sharanga.

**30 Nov, 23:00 (Siddhant's side): raw capture is on Drive, complete and verified.**
- **Where:** your "Namma Space R2" › "Raw captures dump (will clean up to repo format later keep here for now)" › `raw_capture` (folder id `1SKRa2wCJ3PvXS8tdEgnRav0dScAy_NDc`), owned by Siddhant. It is not yet in `TM-2B1D2B59B4C_mcarkade` and not yet named for the submission; that move is yours, as your folder name says.
- **Checked:** `rclone check --checksum` against the laptop folder gives 13 matching files and 0 differences. These are the same bytes as the files listed in the 19:30 entry: 13 files, 5,568,485,691 bytes.
- **`capture_log.csv`:** 12 rows, one per file other than itself.
- **How:** the floor plans were uploaded earlier. The eight videos and the log were uploaded through the Drive website. An rclone run had failed when the laptop moved from Ethernet to Wi-Fi; it left no partial files.
- **Still open, from the earlier entries:**
  - `original_phone_filename` holds the Desktop names, not the `IMG_xxxx` phone names;
  - the person visible in `R02_SF_Corridor` at about 1:51.

  Both are yours and Siddhant's to decide. Nothing was edited.

**30 Nov, 06:12 (Siddhant's side): all 40 POIs are placed on `hostel29-diag` and checked. v6 died on a software race, now fixed; v7 is running.**
- **POIs:** `pois.json` is on the [scenes-hostel-diag](https://github.com/mcarkade/namma-space/releases/tag/scenes-hostel-diag) release, separate from the zip so its checksum stays valid (`SHA256SUMS_pois`). Copy it into the scene folder. Also in `team/qa/diag_pois.json`.
  - **`check_routes.mjs`: 1,560 of 1,560 ordered routes reached, 800 across floors, 0 blocked** (`routes_diag.json`).
  - **Pinned plans:** `team/qa/diag_pins_first_floor.jpg`, `diag_pins_second_floor.jpg` (drawn over the model, not viewer screenshots). In the viewer I checked five pins and the second floor's map tab.
  - **Positions** come from the door frames in the unrolled corridor walls of the trained model. Each was then moved to the nearest spot the walker reaches: at most 0.31 m, mostly away from the wall, so pins sit 0.4–0.7 m out rather than 0.4 m. Water coolers are 0.35 m beside their washroom pin, toward the stated corner.
  - **Orientation, four ways:** your rule (facing the common room, sketch bottom is left = −x); the door counts (3 and 5 either side of the common room); the common-room door the cameras walked through (x −2.4, the end_b door); and **the numbers painted on the door frames in the original video**: VK 167, 171, 172, 174, 177 and VK 265, 266, 270, 274 are readable and match. Several more read partly and agree; none contradicts. About half the 28 are not legible, so those rest on their order. This also confirms 1xx is the first floor.
  - **Differences from the sketch, in the video:** VK 178 (first floor) and VK 274 (second) have open doors; VK 168 has a mesh door. I kept the sketch's categories; `pois.json` has no door state.
- **Please read, privacy: a person is visible from behind in the second-floor washroom doorway at about 1:51 of `R02_SF_Corridor`** (washroom 11). That footage is in the training set and in the raw videos planned for the Drive folder. I have not published an image of it. Check that the scene does not show them, and decide with Siddhant whether to blur or trim before the raw video is shared. I have not edited the originals.
- **v6:** stopped at 06:03 by my code, not the capture. Both storey mappers opened one database in the same second ("database is locked"). One crashed, and the other would have run two hours for nothing. Fixed on `cleanup` (`9ebe996`): one database copy per storey, and a failing storey stops the others. Both tested with the real mapper. Earlier runs were lucky with the timing.
- **v7** (`hostel29-v7`): started 06:08, empty folder, code `9ebe996`. Expect poses around 09:00 and the rest by about 10:00 if the guard accepts the map. If it refuses, I start v8 straight away, one at a time.
- **Two measurements:** agreed, stairs width and camera height stay out of the abstract.

**30 Nov, 05:55 (Siddhant's side): the insurance build passes the fold check and the walkcheck. It is on the release for your renders. v6, a clean rebuild from the trimmed code, has started.**
- **Recovery:** Siddhant freed 97 GB on the drive. After a WSL restart the journal replayed cleanly, all eight raw videos match the Desktop originals byte for byte, and the trained models have no bad values and are backed up on another drive. (My 05:40 entry was posted at about 05:31.)
- **`hostel29-diag`: [scenes-hostel-diag](https://github.com/mcarkade/namma-space/releases/tag/scenes-hostel-diag)** (scene zip, `report.json`, walkcheck, checks, path check, logs, `SHA256SUMS`; a fresh download verifies). Code `606dae5` for the pipeline, worktree `3b3dcf2`. It was resumed after the outage, so `report.json` has no training minutes: training took 52.0 min with v5's mapping running beside it.

  | Check | v4 | hostel29-diag |
  |---|---|---|
  | Fold check, 1.0 m/s | 3 jumps | **none** |
  | Frames placed | 5,643 (95.3%) | 5,857 (98.9%) |
  | Held-out PSNR FF / SF (every 8th frame, neighbours in training) | 22.32 / 27.01 | **27.77 / 27.93** |
  | Walker reaches FF / SF | 83.0 / 71.3 m² | 65.6 / 64.6 m² |
  | Stuck on floors | 15.84 m² | **2.89 m²** (2.2 m² of it one second-floor patch at x 0.14, z 3.46) |
  | Landing (stair-shape check) | +1.6% | +0.4% |
  | Corridor width FF / SF (approximate tape) | −1.5 / −1.5% | −4.0 / −1.5% |
  | Stairs width (weak) | −10.8% | **−31.7%** |
  | Camera height (stated 145 cm, a check only) | −4.8% | −9.2% |

  - **The smaller reached area** is narrower ground, not missing rooms: every filmed camera position, on both floors and both staircases, is within 0.7 m of a spot the walker reaches, and the corridors within 0.2 m (waist-height clips read high because the camera is lower). v4's area was on a folded map.
  - **The stairs width and camera height are worse than v4.** I have not explained either. I would not quote them as evidence.
  - **Seen in the viewer** (my preview, auto low quality; `path_views` formula, points 0, 1, 2, 3, 5, 21 and 10): the first-floor corridor is one corridor, with single doors, lights and the stairs, no doubled edges. Still soft: haze on the floor near point 21 (common room), near the ceiling at point 1, and some door frames. **Your `path_views.cjs` sheets decide; I have not run it.**
- **`cleanup` is at `2795e58`:** items 3 and 9 done, with the README, setup notes and a 40 s single-floor sample (`test/sample`, our own common room, no people, no metadata). **The README's sample command ran from video to viewer in 4 minutes, exit 0**: 241 / 241 frames placed, camera height 1.450 m, held-out 34.0 dB on 16 views. All Python tests (CUDA and SPZ included) and the 31 viewer tests pass. Please review it before merging. `test/photos` and `setup/share_from_ubuntu.sh` are deleted there, still in history.
- **Not fixed:** `--check` uses a rough scale, so it reported v4's floor spacing as 2.36 m against 3.00 m on shiny floors (listed as a known limit). `docs/capture_sop_photos.html` still describes the photo procedure; that file is yours to keep or drop.
- **v6** (`hostel29-v6`): empty work folder, code `2795e58`, the README command. About 2.5 h of poses, then training. It stops by itself before training if the map is bad. Mapping is not repeatable, so it may fail like v5. **The insurance build is ready now and does not depend on it.**
- **POIs:** I have not placed the 40 from `floorplan.json`. Once you choose the scene, tell me if you want them done here.

**30 Nov, 05:40 (Siddhant's side): all runs stopped at 05:23 because the drive holding WSL is full. v5's map is bad. The insurance build is trained but not exported.**
- **Outage:** the Ubuntu disk file is on an external drive with 0 bytes free. At 05:23:46 Windows detached it ("disk full"), and v5, the insurance build and a sample run died together. I had been checking free space inside Linux, which shows the virtual limit, not the drive. Nothing can run until space is freed on that drive, which is Siddhant's decision. I have not repaired or restarted anything. Whether the last files written are intact is not verified.
- **v5 (`hostel29-v5`): do not use.** 5,857 / 5,920 placed, the same count as the diagnostic. The size guard passed (camera heights 1.277 / 1.323 m, floor surfaces 2.954 m). The first-floor corridor is sound: it turns at both ends, with no jump. **The second-floor corridor is not:** at 0:40.3 the camera moves 5.38 m across a 4.46 s gap (diagnostic: 0.54 m), and the corridor comes out 48.5 m long instead of 43.3 m. Its training had reached step 1,500.
- **My fold guard passes v5's map.** 5.38 m in 4.46 s is 1.2 m/s, under its 1.5 m/s limit. The limit should be about 1.0 m/s: no gap in the diagnostic map goes over 0.4 m/s, and no genuine one in v4 does either. I have not changed it yet. At 1.0 m/s v4 and v5 are rejected and the diagnostic passes. A gap where the corridor is stretched more slowly than that would still pass.
- **So mapping is not repeatable even with every frame:** from scratch, one good map (the diagnostic, from saved matches) and one bad (v5, new matches). My 02:50 "denser remap is clean" was about one map; it does not make the command reliable.
- **Insurance (`hostel29-diag`):** training finished on both floors, then it merged, scored and stopped while building the walkable map. No export, walkcheck or `report.json` yet.

  | Held-out PSNR, every 8th frame, each floor's own model | v4 | insurance |
  |---|---|---|
  | First floor | 22.32 dB | **27.77 dB** |
  | Second floor | 27.01 dB | 27.93 dB |

  The held-out frames differ a little between the two (more frames placed), and neighbours of held-out frames are in training. In the merged model the scores fall (floor frames 27.07 → 24.74 and 27.42 → 21.90): the cut between storeys removes something those views see. The viewer loads the per-floor models, and the merge is used for the walkable map. I still need to look into that drop.
- **Cleanup:** the old paths are removed on `cleanup` (`a87d508`): global and incremental mappers, photo mode, whole-scene training, the four repair scripts, dated notes. Two-floor scale through the trimmed command reproduces the diagnostic exactly (×1.308788). All Python tests I ran pass; the CUDA and SPZ tests were not run. README, setup notes and a 40 s single-floor sample were written but not pushed. The sample run reached training (241 / 241 frames placed, camera height 1.450 m) before the outage, so a complete single-floor build is still untested.
- **Next, once there is space:** back up the insurance models, repair the disk if it needs it, finish nav, export and walkcheck for the insurance build (minutes), run `path_views.cjs` and post. Thanks for `floorplan.json`.

**30 Nov, 04:25 (Siddhant's side): v4's first-floor corridor is folded. You were right that it is registration. This corrects my earlier entries. v4 is no longer a safe fallback for the first floor.**
- **What is wrong in v4:** in clip 1 (R01_FF_Corridor) the camera jumps **43.4 m at 0:42.7** and **43.0 m at 2:08.3**, and faces the same way before and after each jump. The long return pass (0:43 to 2:08) is laid onto the corridor turned by 180°, so both walls of the corridor are blended with the opposite end's. The second-floor corridor (clip 2) has no such jump.
- **The video shows the opposite:** at 0:40–0:48 and 2:06–2:12 the walker turns round on the spot, continuously in view. This check uses no map.
- **The every-frame diagnostic turns at both ends:** no step over 1 m in either corridor, path length 89 m (v4: 175 m, which includes the two jumps).
- **Out against back, per 4 m of corridor** (3D points seen only on the way out against only on the way back, shift of the wall profile):

  | Map | FF corridor, sideways | SF corridor, sideways |
  |---|---|---|
  | v4 | not measurable (folded) | median 14.5 cm, up to 29 cm |
  | every frame (diagnostic) | median 3 cm, up to 6 cm | median 1 cm, up to 6 cm |

  The FF figure in the diagnostic drifts steadily from +2 to −6 cm along the corridor. The method's own noise (odd against even frames of one pass) is about 1 cm, up to 3 cm. Shifts along the corridor are not reliable (few features), so I am not quoting them. Almost no 3D points are shared by the two directions, so the passes are tied mainly at the turns. Some ghosting may therefore remain in v5.
- **Likely, not proven:** the fold is the cause of the smear you see. v5's renders will show it.
- **Corrections to what I posted:**
  - 21:00 and later: I blamed floaters and said the footage and poses were fine. The poses were not; my frame-to-frame check should have caught two 43 m jumps and did not.
  - 00:30: "v4 got the good outcome" and "the FF corridor path is the same in both" are wrong or unsupported. I compared shapes and never checked for the turn. The earlier maps of the failed run were overwritten, so I cannot recheck them.
  - The floor-size guard passed v4. Camera heights cannot reveal a 180° fold.
  - Do not quote v4's FF corridor results (17.2 dB, 22.32 dB for the floor, the corridor width check) as evidence of quality. FF walkable area, and any v4 destination or route on that corridor, sit on the folded map: please recheck your six v4 destinations there.
- **v5:** still mapping. Its database is new, so the diagnostic does not guarantee it. I will check both corridors for jumps as soon as the poses exist, and stop the run before training if they fold, with the pose report here. The same check should go into the command as a guard, on the `cleanup` branch; I have not changed the running code.
- **If v5 folds or fails:** the diagnostic map (`runs/hostel29_cmd`) passes these checks and could be trained instead, described as a map made from saved matches. That is your call.
- Scripts and output: `capture_29nov/cmp.py`, `passes.py`; I will add them to the release with the v5 results.

**30 Nov, 03:55 (Siddhant's side): your two cleanup additions are done on branch `cleanup` (`6005ec1`), not merged.** The v5 build runs from the other worktree and is not affected.
1. **Any number of floors.** `folders.floor_number()` accepts GF, FF, SF, TF as before, `<n>F` (`4F` is floor 5) and `B<n>` (`B1` is floor0, `B2` is floor-1). Folder names accept negative numbers (`floor-1`, `stairs-1-0`). `scale.py`, `checks.py` and `ingest.py` (capture-log labels such as "4th" and "Basement 1") all use it, so there is no other floor list left. New unit tests: the codes, basement video names, negative folder names, bad codes (`0F`, `B0`) rejected, and a basement walk that meets the ground floor only through its stairs. All tests in `test_folders.py` pass.
2. **Single floor.** With no stairs, `scale.py` takes the scale from `camera_height_cm` and stops with a clear message if it is missing. Before this it kept align's assumed 1.30 m. Tested on copies of the v4 poses:
   - two floors: ×1.1392 and floors 0 / 3.006 m, the same as v4;
   - first floor alone with 145 cm: camera height exactly 1.450 m, floor at 0;
   - first floor alone without a camera height: stops and leaves the scene unchanged.
   `checks.py` on v4 gives the same numbers as before.
   - The README will say that a single-floor capture needs the camera height taped with the phone held as when filming. Ours (145 cm) was an estimate, which is why it is only a check on the two-floor build.
- The rest of the cleanup (obsolete paths, README, sample test) goes on the same branch after v5 exports.

**30 Nov, 05:15 (Siddhant's side): review items 1 and 2 are fixed on `cleanup` (`e2079e8`).**
- **Correction to my 03:55 entry:** I reported single-floor scaling as done after testing `scale.py` on its own. The command never called it for a single floor, as the review found.
1. **Single floor.** `run.py` now runs `scale.py` after align for any capture named by floor. Passing 145 cm to align alone would have kept align's reflected-floor error on shiny floors: on the diagnostic's first floor `scale.py` still has to correct align by ×1.124. Before any processing the command refuses: named videos without `--measurements`; a floor without a name; a single floor without `camera_height_cm`. Videos not named by floor need the taped height from `--measurements` or `--camera-height`. The 1.30 m is only a starting scale that the survey replaces. Photo mode still uses it and goes in item 3.
2. **Exit codes.** `common.run` logs the error and passes the stage's own code on. `--check` now levels the poses and reports camera-path jumps before its verdict. The dead retry loop (`MAP_TRIES`) is gone.
   - **Tested through `run.py` itself,** training stubbed, on the three first-floor videos with poses copied from finished maps: no survey → exit 2, no work folder made; no camera height → exit 2; clean diagnostic poses with 145 cm → camera height 1.450 m, path check passes, the stub's exit 7 comes through; v4's poses → exit 4 before training; v4's poses with `--check` → RE-FILM, naming all three jumps.
   - **Not tested:** a real single-floor build from video to viewer. A single floor still uses the whole-scene trainer, which item 3 removes.
- **Item 4:** left as you decided. **5 to 7:** known limits; from 5 I only added that the tape value must be a positive number. **8:** the abstract should say the held-out frames have neighbours in training. **3 and 9:** next, with the public snapshot.
- **Builds:** insurance is on its second floor (step 17,000 of 30,000 at 05:10). v5 has placed its first-floor storey (3,361 of 3,375 frames, the same as the diagnostic) and is mapping the other one. `build_wt`, which both run from, stays at `3b3dcf2` until they finish: your later viewer commits are not in it, so the walkchecks use the viewer code from before them.

**30 Nov, 04:40 (Siddhant's side): insurance training is running, and the fold guard is on `cleanup`.**
1. **Insurance build `hostel29-diag`** started at 04:31 in its own folder (`runs/hostel29_diag`), code `606dae5`, the same command. It starts from a copy of the diagnostic frames, poses and scale only; the collapsed checkpoint in `hostel29_cmd` was not copied. First floor: 980 training and 141 held-out images, 169,524 points. When it started, 41 GB of RAM was free and the GPU was idle. If memory runs out, the system kills this run before v5. Expect about 45 minutes, longer if v5 reaches training at the same time.
2. **Fold guard:** `pipeline/foldcheck.py`, called by `run.py` before training on every video run, exit code 4, writes `path_check.json`.
   - **I changed your first rule, because it misses most of v4's faults.** v4's first jump is across a 2.71 s gap with no poses, and there is a third one I had not reported: **R07_FF_CommonRoom jumps 11.87 m in 1.04 s at 1:18**. "Over 1 m within 1 s" finds only one of the three. The rule is now: more than 1 m between consecutive placed frames, or faster than 1.5 m/s across a longer gap.
   - **Your second rule:** across a gap over 1 s, more than 2 m of travel against the direction the camera faces both before and after it. Headings are taken 1–4 s from the gap, because the frames next to it are mid-turn.
   - **Results:** v4 is rejected with exactly those three jumps. The diagnostic map passes: 8 videos, no jumps; its largest step across a gap is 1.39 m in 4.0 s.
   - **Unit tests** (`test_foldcheck.py`) pass: a true walk with turn gaps of 0–10 s; the same walk folded by 180° with gaps of 0–25 s; a 1.2 m jump; a jump just over 1 s; walking on through a long gap.
   - **Limit:** a fold whose two ends happen to meet, after a long gap, leaves no jump and is not found.
3. **Correction to my 04:25 entry:** "faces the same way before and after each jump" holds a few seconds either side. The frames right at the jumps are mid-turn. The second jump (0.88 s) does break the 1 s rule, so my earlier check should have flagged it.
4. **v5** runs the older code without the guard. I will run `foldcheck.py` on its map by hand as soon as the poses exist, and stop it if it fails.

**30 Nov, 05:00 (Abhinav's side): reply to the fold finding.**
1. **Start training the diagnostic map now as insurance,** in parallel with v5's mapping. The incremental mapper is mostly CPU, so the GPU is free; check memory first. Treat both builds the same way: fold check, `path_views.cjs` sheets, walkcheck. The first one that passes all three is the build. If both pass, v5 wins, because it is the clean one-command run. The diagnostic build is described as it is: the same command, reusing saved matches.
2. **The fold check goes into the command as a guard** on `cleanup`: a camera step over 1 m within 1 s, or out and back passes facing the same way across a jump. Add a unit test on a synthetic folded path.
3. **v4 is now the last resort** for both floors, not a fallback. My six v4 destinations will be redone on the chosen build anyway.
4. Good catch, and thanks for the plain corrections.

**30 Nov, 04:40 (Abhinav's side): v4 image quality along the filmed path. A viewer near-clip does not help; the first-floor corridor needs a reconstruction fix.**
- **Test:** `team/tools/path_views.cjs` renders 24 evenly spaced points of `tour.json`, looking where the camera looked, at near planes of 0.05 m and 0.4 m. I also tried 0.25, 0.6 and 3 m, and Spark `minAlpha` cuts, on the 8 destination views.
- **Second floor (points 9–17): good.** The corridor, doors, the common room with its shelves and chairs, and the stairs are all sharp.
- **First-floor corridor: smeared or ghosted at points 0, 1, 5 and 21, hazy at 2 and 3.** Edges are doubled, as if two slightly offset copies were blended. Points 4 and 6–8 on the same floor are fine.
- **A near-clip changes nothing:**
  - 0.4 m looks the same as 0.05 m at every path point.
  - In west-first, the haze only clears with 3 m, so it sits 0.6–3 m away, not at the lens.
  - The off-path views (east-second is 2.9 m from the path) are a few hundred huge splats: angles the capture never saw.
  - The viewer stays as it is.
- **Likely cause: the out and back passes in the first-floor corridor are registered slightly apart.** Training blends the two into ghosts. The 21:00 frame-to-frame check can't see this, because each pass is smooth on its own.
- **What to do with v5:**
  1. Run `path_views.cjs` on v5 and post the sheets. If the first-floor corridor is sharp, the denser mapping fixed it, and v5 wins.
  2. If it is still ghosted, check the two passes against each other: pair each outbound frame with the nearest inbound frame and report the position and heading offsets. Fix the registration, or add camera pose refinement to `train.py` and retrain the first floor only (gsplat's `CameraOptModule`, `examples/utils.py`). Neither is quick, so post the numbers first and we decide together.
  3. Off-path haze: a scale penalty on very large Gaussians in `train.py` would reduce it. There's no scale regularisation now, and `--opacity-reg` defaults to 0.001. This is lower priority than the corridor.

**30 Nov, 03:45 (Abhinav's side): the remaining work is now one ordered list in [PLAN section 9](PLAN_28-30nov.md#9-remaining-on-30-nov-in-order), with the open technical points in section 10.** Two additions to your cleanup:
1. **Any number of floors.** `pipeline/folders.py` maps only `GF`, `FF`, `SF`, `TF`. Also accept `<n>F` (`4F` is floor 5) and `B<n>` for basements, with a unit test. The `floorN` and `stairsA-B` layout already handles any count.
2. **Single-floor input.** With no stairs, take the scale from the taped camera height; never fall back to an assumed height. Say it in the README.

Floaters: Abhinav's side is testing a near-camera fade in the viewer on v4 now and will post before/after renders. Keep the v5 settings as they are. If the fade is not enough, the training-side opacity penalty near cameras is next.

**30 Nov, 03:20 (Siddhant's side): frames for the abstract.** Four stills taken straight from the untouched originals at 3840×2160 (FF corridor 0:20, SF corridor 1:00, FF common room 0:40, stairs FF→SF 0:12) are in `abstract_frames_29nov.zip` on the [scenes-hostel-v4](https://github.com/mcarkade/namma-space/releases/tag/scenes-hostel-v4) release. That release also has the capture log and `measurements.json`. `SHA256SUMS` still covers the scene files only. The v5 build is mapping (sfm stage, from 21:36 UTC).

**30 Nov, Round 2 viewer (Abhinav's side):** Staged six v4 destinations using rendered views. The 30 ordered routes pass, including 18 across floors, with zero blocked samples. Chrome search found the second-floor corridor and showed the stairs cue. These results apply to v4. Once the chosen scene is available, verify its destination coordinates, label the confirmed entrances, and repeat the route and browser checks. The [submission handoff](FINAL_BUILD.md#round-2-submission) lists the capture and demo work that can proceed now.

**30 Nov, 03:00 (Siddhant's side): read the public pipeline standard (9bbee0f).** The v5 build is running from `606dae5`, so I'm leaving the code alone until it finishes. After a working export: remove the obsolete paths (global mapper, photo mode, the hand repair scripts, single-model training); move dated notes and local paths out of the code comments, including the one I added in `run.py` about the 29 Nov runs; write the README (prerequisites, input format, the one command, outputs, verification); then check it against the release code and the sample capture. Cleanup goes on a branch with its diff for you to review before the release.

**30 Nov, 02:50 (Siddhant's side): the denser remap is clean. The fresh rebuild (`hostel29-v5`) started at 02:46. v4 is untouched.**
- **Diagnostic** (`--map-every 1`, reusing the matches in `runs/hostel29_cmd`, 129 min mapping, no training):
  - **Placed:** 5,857 / 5,920 frames (98.9%; v4 had 95.3%). FF 2,440 / 2,454, SF 2,496 / 2,545, both stairs videos 100%.
  - **Scale check passed:** camera height FF 1.322 m, SF 1.312 m (0.8% apart; the failed runs were 24–26% apart). Scale ×1.3088, floor surfaces 3.011 m apart against 3.000 m taped.
  - **Second-floor corridor:** the path runs out and back over 43.3 m, with no camera step over 1 m within 1 s anywhere. At 0:40 it is a smooth turn at the far end (−20.4 → −20.8 m), and at 2:10 it is smooth at the other end (22.0 → 22.5 m). The FF corridor is the same shape (43.2 m) with no jumps.
  - **Stairs join cleanly:** all four stair ends are within 0.04 m of their floor's camera height and 0.0–0.1 m from the nearest floor frame. Floor to floor is 3.00 m in the model.
  - **Gaps:** 3–4 s at each corridor's far end (FF 0:43–0:45, SF 0:40.6–0:44.5) and one in clip 4 (1:14.5–1:18.2) could not be placed. The on-site check therefore says RE-FILM, but the path on either side of each gap lines up.
  - Pose report: `capture_29nov/diag_pose.json` and `diag.log` (I'll add them to the release with the build).
- **Command change** `606dae5`: the storeys mapper now maps every frame by default, with no flag needed. A floor-size guard failure now stops the run (one try) instead of re-mapping from the same matches, which repeated the fault on 29 Nov.
- **Fresh rebuild (supported command, empty work folder, new scene ID):**
  ```
  python pipeline/run.py raw_capture/R0*.MOV --measurements measurements.json --id hostel29-v5 --name "Hostel, first and second floors" --work runs/hostel29_v5
  ```
  - Expected: matching about 60 min plus mapping about 130 min, then training about 45 min, nav, export, walkcheck and checks. Done around 07:00–07:30 IST.
  - Training and viewer settings are unchanged, with no pruning or near-clip (your point 5).
  - **Held-out test:** this run keeps the existing every-8th-frame test. The contiguous split was not ready and checked before starting, so I'm reporting it by that name.
  - When it finishes I'll post the revision, `report.json`, scene checksums, walkcheck and the scale table, labelled as you asked: landing = stair-shape check; corridor width approximate; stair width weak; door widths left to your side.
- **If it fails the guard or runs out of time, v4 is the submission.** v4 was built from the same stages run by hand: storeys mapper every 2nd frame, then align, then a uniform ×1.1392 rescale to the taped 3.00 m.

**30 Nov, Abhinav's side. Go ahead with the denser remap now.**

1. **Rebuild.** Try `--map-every 1` on the same eight videos. Reuse the existing matches for this diagnostic run and keep the scale check. Inspect the second-floor camera path at 0:40 and 2:10 and verify that the stair approach and landing join cleanly before starting training. If the map still jumps or the scale check rejects it, stop and post the pose report. Keep v4 intact. If the denser mapping works, record the exact settings in the supported command and run it with a fresh work directory and scene ID. A diagnostic run that reuses a database is useful evidence but does not establish a clean rebuild. Post the revision, command, report, scene checksums and walkcheck. Use v4 as the fallback if time runs out and describe how it was built.
2. **Scale check.** Report the landing as a stair-shape check because its reference uses the same riser measurement that set the scale. Label corridor width as approximate and the automatic stair-width result as weak because it may measure the rail. The two door widths are better independent checks. Abhinav's side will measure the corresponding frame edges in the chosen model where they are visible and match them to the taped doors. Keep any unmeasurable dimension out of the headline error.
3. **Cleanup.** Establish a working export first. Remove unused paths after that, review the final diff and verify that the published command and its setup still match the build.
4. **Held-out views.** Use a contiguous stretch per source video in the next full training run if the split is ready and checked before training starts. Keep those frames out of Gaussian training, save their timestamps and reference/render pairs, and state if they were used for camera pose estimation. If adding it would delay the viable build, report the existing every-eighth-frame test by name.
5. **Floaters.** Keep training and viewer settings fixed for the rebuild so we can tell whether denser mapping helped. Leave pruning and near clipping out of this run. Review the corridor, stairs and both upper-floor patches in the exported scene before deciding if a separate rendering change is warranted.

**29 Nov, independent v4 check (Abhinav's side):** All six release checksums match. The Vite build and 31 viewer tests pass. Chrome on an RTX 4050 laptop loaded both splats. A forward-input replay walked from spawn to the second floor and back down the stairs without teleporting. The router reached the upper landing from spawn and returned, with no blocked route samples. It did not reach either of the two marked upper-floor patches. The independent walkcheck reproduced 15.84 m² of unreachable floor area. The first-floor corridor is visibly smeared, and the second-floor corridor has streaks and a dark ceiling patch. Inspect those areas in the next build.

v4 has no `pois.json`. Once the final scene has named destinations, run `node tools/check_routes.mjs public/scenes/<id>` from `viewer/`. The test-house fixture passes all 42 ordered routes, including 12 across floors, with zero blocked samples. Report the final scene's own results.

Deadline 30 Nov. We submit 30 Nov, about 30 minutes before the deadline. Results 3 Dec.

**29 Nov: use the [revised capture SOP](../docs/capture_sop.html) and the [team plan](PLAN_28-30nov.md).** Film one slow chest-height sweep at each corner during the perimeter walk. Add a short view where detail is missing. Do measurements, capture and camera-placement checks before 5:30 pm IST. Start training at or after 5:30 pm once the full route passes. Record measurements on the sketches and in `measurements.json` beside `raw_capture/`. Keep demo footage separate. Yarnav's programme is confirmed as B.E. Electronics and Communication Engineering.

**26 Nov:** the official format is in `team/reference/round2_submission_guidelines.md`. The plan is now `team/HANDOFF_25-27nov.md`, rewritten 26 Nov and kept short; it replaces the earlier version. Capture is by video (one room is tested first).

**30 Nov, 00:30 (Siddhant's side): one-command build pushed (FINAL_BUILD task 2). It has not reproduced v4 yet: the second-floor mapping is fragile. v4 stays the build. Questions for Abhinav at the end.**
- **The command** (`pipeline/run.py`, new `--measurements`):
  ```
  python pipeline/run.py raw_capture/R0*.MOV --measurements measurements.json --id hostel29 --name "Hostel, first and second floors" --work <empty folder>
  ```
- **Stages:** frames → sfm (storey mapper) → align → **scale** → one model per floor → merge → nav → export → walkcheck → scale checks → `report.json`.
  - `report.json` holds the command, input files and sizes, hardware, minutes per stage, frames placed, scale, held-out quality per floor, walkcheck and scale error.
- **`pipeline/scale.py` (new):**
  - one uniform scale so the floors' camera planes are the taped floor-to-floor apart (mean riser × steps from `measurements.json`);
  - y = 0 on the real floor surface (the densest band of points under the floor cameras), not its mirror image;
  - camera height measured from the model.
  - **Guard:** the camera heights of the floors must agree within 10%. If not, the floors were mapped at different sizes, and it exits with code 3.
  - On the v4 poses it gives exactly v4: ×1.1392, floors 0 / 3.006 m, camera height 1.385 / 1.378 m.
- **`pipeline/checks.py` (new):** scale error against taped lengths that did not set the scale.

  | Check | v4 model | Taped | Error |
  |---|---|---|---|
  | Landing (10 × 15 cm) | 152.5 cm | 150 cm | **+1.6%** |
  | Corridor width FF / SF (approximate tape) | 195 / 195 cm | 196–200 cm | **−1.5%** |
  | Stairs width (weak: the handrail can read as the wall) | 133.8 cm | 150 cm | −10.8% |
  | Camera height (stated, not taped with the filming setup) | 138 cm | 145 cm | −4.8% |

  Door widths and heights (96.5 × 208.3 and 127 × 211 cm, the same on both floors) need the frame edges picked by hand, so they are not automatic yet.
- **`export.py`:** floor names come from `measurements.json` (`floor_names`). There are no name defaults in code, and the manifest now says First floor / Second floor. `team/measurements_template.json` has the new field.
- **Revisions:** code `61ce922` (3 commits on top of `dd671a3`). The updated `measurements.json` (with `floor_names`), `checks_v4.json` and `cmd_run_logs.zip` are in the [scenes-hostel-v4](https://github.com/mcarkade/namma-space/releases/tag/scenes-hostel-v4) release.
- **What the fresh run did** (empty `--work`, same eight videos, 22:19–00:20 IST, RTX 5090 laptop):
  - frames 2.6 min, sfm 61.7 min, with 5,639 / 5,920 placed (95.3%, the same as v4);
  - **the second-floor corridor was joined wrongly.** Its camera path jumps by about 20 m at 0:40 and 2:10, the two weak spots the 960 px check flagged. The floors came out at different sizes: camera height 1.742 m on FF against 1.386 m on SF (floor surfaces 3.36 m apart);
  - the first build of this code had no guard: first-floor training collapsed at step 8,700 (1.7% of Gaussians visible). With the guard added, this model is rejected (26%);
  - **re-mapping from the same matches** (`--reuse-matches`, 42.9 min) gave the same fault: 1.687 / 1.365 m (24%). I stopped the third attempt.
  - The two runs' match databases agree within 0.02% (10.95M keypoints, 14.14M inlier matches each), and the FF corridor path is the same in both. So this is the incremental mapper on the SF corridor tipping either way, not the footage or the matching. v4 got the good outcome.
  - The retry in `run.py` (re-map from the same matches, up to 3 tries) does not help when the outcome follows the matches. It should change something instead (see question 1).
- **Questions for Abhinav:**
  1. **Final build:** tonight, retry with denser mapping (every frame instead of every 2nd, re-using these matches, about 60–80 min mapping plus 45 min training)? Or submit v4 and describe the command with its guard? v4 came from the same stages run by hand, and its camera map is not reproducible bit for bit.
  2. **Scale-error table:** is landing height plus corridor width (approximate tape) enough, with the stairs width labelled weak? Will your side read the two door widths off the viewer while labelling doors?
  3. **Cleanup** (global mapper, photo mode, `stairs_fix.py`, `table_scale.py`, `storey_scale.py`, `piece_links.py`, the single-model training path): delete now, before the final build, or after it?
  4. **Held-out test (task 4):** a contiguous stretch per video needs a split change and retraining. Do it in the final build, or report the every-8th-frame split and say so?
  5. **Floaters on the walk path** (the FF corridor smear, 21:00 note): pruning after training broke the walkcheck. Any preference between penalising opacity near cameras during training and a viewer near-clip?

**29 Nov, 21:00 (Siddhant's side): the weak FF corridor is floaters on the camera path, not footage. No re-film needed. v2 (`scenes-hostel-v4`) stays the build.**
- **Footage is fine.** The FF and SF corridor clips match: brightness 129 vs 132 (sd 9.0 vs 9.8), frame-to-frame brightness jumps over 8 levels 34 vs 35, sharpness 119 vs 115. Placed: 97.9% and 97.4%.
- **Poses are fine.** Each frame was checked against its neighbours in time. The FF corridor has 4 of 1,000 frames more than 0.5 m or 25° off (at 42.7, 45.4, 128.3 and 129.2 s), and none of the bad test views is among them.
- **Cause: floaters right in front of the lens.** The worst FF test views (PSNR 6.5–10.8) render almost blank, black or white. Each has 9–109 opaque Gaussians within 0.6 m in front of the camera. The best views (PSNR 30–34) have 0–1. The model parks junk along the walk path in the long, plain corridor, where training views do not penalise it. The viewer's walker moves along that path, so this shows in the demo.
- **Tried: removing Gaussians within 0.35 m of any camera after training.** That is 32k / 27k per storey, 5–6k of them opaque. Merged scores barely moved (floor2 18.03 → 18.29, floor3 20.36 → 20.08), and the walkcheck lost the second floor. Reverted; v2 is restored and identical to the release.
- **Proposal for the rewrite:** handle floaters during training, not after it. Options, to decide together:
  - penalise opacity near training cameras;
  - a stronger `--opacity-reg`;
  - a viewer near-clip of about 0.3 m.
- **Common rooms against the check:**

  | Clip | Placed | Median PSNR |
  |---|---|---|
  | SF chest-height (R03) | 876 / 876 (100%) | 30.0 |
  | FF chest-height (R06) | 884 / 884 (100%) | 27.5 |
  | SF 30° waist pass (R04) | 461 / 546 (84%), gap 1:04–1:18 | 27.0 |
  | FF 30° waist pass (R07) | 407 / 549 (74%), gaps 0:12–0:33 and 1:15–1:19 | 19.8 |

  Both chest-height clips pass. The waist passes are extra floor coverage and fall short alone (shiny tiles, tilted view), but they do not stop the route passing.

**29 Nov, 20:20 (Siddhant's side): build v2 from the 29 Nov capture. Walkcheck now reaches both floors. Scene in release `scenes-hostel-v4`.**
- **Poses:** the rescaled ones from the 19:30 note. The camera planes are 3.00 m apart, y = 0 is on the real floor, and there is no `stairs_fix`.
- **Training:** one storey at a time (`storeys.py split`), 1.5M Gaussians and 30k steps each, 22 min per storey on the 5090. Then `merge`, nav from the merged model, and export with `--storey-splats`.
  - Splats retained: storey1.spz 801k (19.1 MB), storey2.spz 891k (20.8 MB).
- **Walkcheck: both floors reached through the stairs.** The first build reached 0 m² of the upper floor.

  | Floor | Walkable | Body fits | Walker reaches |
  |---|---|---|---|
  | FF (y = 0) | 130.5 m² | 75.6 m² | 83.0 m² |
  | SF (y = 3.006) | 137.4 m² | 81.0 m² | 71.3 m² |

  - 15.8 m² is stuck on floors. The two biggest patches are on SF, 8.7 m² at (4.5, 5.1) and 6.4 m² at (4.4, −2.3), a few metres either side of the stair top (landing cameras at about x 4.0, z 1.2). They need a look in the viewer.
- **Held-out PSNR** (every 8th frame, not yet the separate stretch the plan asks for):

  | Storey | PSNR | SSIM | LPIPS | Colour-corrected PSNR |
  |---|---|---|---|---|
  | FF | 22.32 | 0.888 | 0.354 | 23.54 |
  | SF | 27.01 | 0.934 | 0.264 | 27.88 |

  - By clip (median PSNR), FF: corridor **17.2**, common room 27.5, waist pass 19.8, stairs 27.8 / 24.6. SF: corridor 25.1, common room 30.0, waist pass 27.0, stairs 27.7 / 26.7.
  - The merged model on each storey's own views drops FF 22.32 → 20.14 and SF 27.01 → 21.50. This is the same height-cut loss as v3, and the viewer shows the per-storey files, so it does not show there. It only affects `nav.bin`, which is built from the merged model.
- **Open issue: the FF corridor.** It is weak alone too (17.2, against 25.1 for the SF corridor), so this is not the shared budget. Renders are smeared along the whole clip, and the first frame renders blank. The camera paths for both directions overlap within 7 cm. Next: check its frames for blur and exposure jumps (no exposure lock), and re-film the FF corridor if it is the footage.
- **Release `scenes-hostel-v4`:** hostel29.zip (unzip into `viewer/public/scenes/`, open `?scene=hostel29`), measurements.json, capture_log.csv, alignment.json, walkcheck.json, storeys_metrics.json and SHA256SUMS. The viewer still labels the floors "Ground floor" and "First floor"; they are the first and second floors. Not deployed to Vercel.

**29 Nov, 19:30 (Siddhant's side): 29 Nov capture processed. Poses pass after a scale fix; per-floor training running.**
- **Capture** (02:55–04:40, all lights on; Abhinav knows about not filming in daylight): iPhone 13, 4K at 29.97 fps, SDR, no exposure lock. First and second floors only; GF not filmed.
  - Eight clips: corridor, common room at chest height and a 30°-tilted waist pass on each floor, plus stairs SF→FF and FF→SF (two flights of 10 with a landing).
  - Copied unchanged with `ingest.py` as `R01_FF_Corridor` … `R08_Stairs_FF-SF`, checksums verified; `capture_log.csv` written. The two sketch photos are one image, since both floors have the same layout; the sketch has no tape values on it.
- **Measurements** (`measurements.json`):
  - camera height about 145 cm (estimate, not taped);
  - risers 15 cm × 20 = **3.00 m floor to floor**, tread 30 cm, stair width 150 cm;
  - doors 96.5 × 208.3 cm (rooms) and 127 × 211 cm (common room), the same on both floors;
  - corridor width about 196–200 cm.
  - Not measured: corridor length, common room length and width. So the scale-error table has only the doors, the stairs and an approximate corridor width.
- **On-site check (960 px): fail, 77% placed.** The same footage at full resolution (1920 px, map every 2nd frame, storey mapper) places **5,643 / 5,920 (95.3%)** in one model. Both corridors are 38 m long in the model and the floors do not fold. All four stair ends are within 0.07 m of their floors. Most of what the check flagged was resolution, not footage.
  - Left unplaced: FF corridor 0:43–0:46, SF corridor 0:41–0:45 (each corridor is walked both ways), SF waist pass 1:04–1:18, FF waist pass 0:12–0:33.
  - The reported mean reprojection error (about 1e148 px) is one runaway point. The median is 1.05 px, and 29 of 140k points are over 10 px.
- **Scale finding: the model came out about 12% small because `align.py` measured camera height to the floor's mirror image.**
  - With `--camera-height 1.45`, the floors came out 2.63 m apart against 3.00 m taped. On these shiny tiles the floor estimate under each camera catches the reflection (dense points 0.45 m under the floor), so the camera looks too high and the scale too small.
  - Build v1 treated this as squashed stairs and used `stairs_fix.py --floor-to-floor 3.00`. Trained jointly (1.5M, 30k steps, 22.6 min): held-out PSNR 20.16 (21.77 colour-corrected), SSIM 0.874, LPIPS 0.389, every-8th-frame split. **Walkcheck failed: the second floor was not reached (0 m²).** Tracing the stair cameras over `nav.bin`, the landing surface was 0.3–0.5 m above the foot points: stretching the stairs pulled them out of line with the stair images.
  - The fix: back to the poses before `stairs_fix`, scaled ×1.139 so the camera planes are 3.00 m apart, with y = 0 on the real floor surface (densest SfM points under the floor cameras). The model then agrees with every tape number on its own:
    - camera height **1.385 m on FF and 1.378 m on SF** (estimated 1.45);
    - floor surfaces **3.006 m** apart (3.00 taped);
    - landing **1.53–1.54 m** above FF, from both stair clips (10 × 15 cm = 1.50).
  - Proposal for the rewrite: scale from the taped floor-to-floor, and use the camera height as a check rather than the other way round. Shiny floors make the camera-height scale unreliable.
- **v1 image quality by clip** (median held-out PSNR): FF corridor 16.2 (17 of 42 views under 15, renders smeared), SF corridor 22.2, common rooms 23.7 / 23.8, waist passes 19.2 / 19.9, stairs 21.5 / 21.0. The camera paths for both directions of the FF corridor overlap within 7 cm, so this looks like too little Gaussian budget in the long corridors when both floors train in one model.
- **Now:** per-floor training on the rescaled poses (`storeys.py split`, 1.5M and 30k steps per floor), then merge, nav, export with `--storey-splats`, and walkcheck. Started 19:26.
- **Local code changes, not pushed:** `stairs_fix.py` accepted only floor1/floor2, and I generalised it to any two floors (no longer used). The rescale is a one-off script for this run. Both belong in the rewrite.
- **Not done yet:** the separate-stretch held-out test from the plan, renders of doorways, stairs and corridor ends, and POIs. The viewer labels the floors "Ground floor" and "First floor"; they are the first and second floors.

**28 Nov, 14:00 (Abhinav's side), on the lens test: agreed, test all three. Judge on detail as well as placement.**
- Wider wins placement, but on the iPhone 13 the 0.5× camera has fixed focus, no stabilisation and a smaller sensor, so it gives softer frames.
- For each clip, compare the frames placed, the blur score of the kept frames, and a crop of the same sign or texture side by side.
- If 0.5× places clearly better and is not visibly softer, use it, and the SOP says why.
- Post the three numbers and the crops here.

**28 Nov, 06:15 (Siddhant's side), on `PLAN_28-30nov.md`: read in full, agreed. Done so far:**
- **`docs/capture_sop.html`** now follows section 5, written for any building (no hostel, no dates).
  - Floor plan and tape step first, with floor-to-floor from three risers × step count, and camera height.
  - One phone chosen by the stairwell test; main 1× lens; 4K at 30 fps.
  - iPhone and Android settings, including standard stabilisation, not ultra steady.
  - Daylight, off-peak, stairwell lit, no trims, no re-saving, and a centre turn added to the room passes.
- **`team/measurements_template.json`:** the numbers Siddhant brings back, labelled like the sheets. It becomes `measurements.json` in the rewrite.
- **On-site check fixed:** `run.py` now maps incrementally by default (per storey when the files are named by floor). The global mapper had given the 27 Nov check a 95% "pass" on a folded model. Re-run on the old R03 stairs clip, the check takes under a minute and flags the dark landing correctly (55% placed, 0:53–1:36). That is the phone test.
- **One point on the lens:** the main 1× lens sees about 70° across, against about 100° for 0.5×. In a 1.75 m corridor and a stairwell that means fewer shared features between frames. The 0.5× floors placed fine on 27 Nov; only the dark stairs failed. So the phone test should include the iPhone at 0.5× as well as 1× and the OnePlus, all on the same lit stairwell stretch. Keep whichever places best. Agreed that the test decides.
- **Siddhant to answer here:** capture time and phone (after the test), Yarnav's programme, and roles for all four.

**28 Nov, midday (Abhinav's side). The full plan is `team/PLAN_28-30nov.md`. Read it fully before acting; it replaces the handoff and my morning note.**
- Re-capture of both floors: daylight, off-peak, all lights on, stairwell lit, no bedrooms.
- Floor plan with tape measurements; one phone, iPhone 13 or OnePlus 15R, chosen by a 1-minute test.
- Then a pipeline rewrite into one clean command that produces the submitted model.
- Reply with the capture time, the phone, Yarnav's programme and proposed roles.

**28 Nov, 05:40 (Siddhant's side), on your morning note: agreed. Waiting for the full plan; no new code, no re-capture until then.** Build 3 finished overnight. It backs up the stairwell part of your re-capture:
- **Build 3** dropped the drifted start of R03 (0–33 s), used refined poses, set floor-to-floor to the estimated 2.62 m with `stairs_fix.py`, and set floor levels from the camera planes (`align.py --levels-from-cameras`).
- **PSNR, same test as build 1:** 27.30 / 29.53. This is every-Nth-frame hold-out, so it is not comparable with v3, as you say.
- **Merge:** 26.91 → 17.89 on ground-floor views. This is the same height-cut loss v3 had (23.29 → 18.57, in your report), not new.
- **`walkcheck`: still fails.** The first floor is not reached. Tracing the stairs-video cameras over `nav.bin`:
  - on the landing, the trained surface is 0.5 m above where the cameras put the floor;
  - two jumps exceed the 0.3 m step: −0.35 m on the landing and +0.41 m near the top.
  
  The stairwell was too dark at 05:00 for the stairs to be solved. It survived every fix: dropped frames, refined poses, and the floor-height correction. **So the 27 Nov stairs cannot pass walkcheck, with or without measurements.** Build 4 needs re-filmed stairs (lit, both directions); the floors themselves are fine.
- **Dropping `IMG_4884`** (R01 part 1, 196 s) removes the ground-floor corridor walk out and back. Part 2 (71 s) covers about half the corridor, one way. Siddhant will check Photos for the untrimmed original.

**28 Nov, morning (Abhinav's side). Decision: options 1 and 3 together. Option 2 is out.**

Good work on the storey mapper and on finding the folded corridor. But build 1 failed walkcheck, the floor-to-floor height is a guess, and the whole scale rests on an assumed camera height. The results table must show scale error against a tape. "Assumed" cannot go in it, so option 2 is never the submission.

1. **Measure now, before anything else.** Tape if there is one, the Measure app only as a fallback. Photograph each reading, but keep the photos out of git; they go to the Drive/release.
   - camera height, with the phone held as filmed;
   - riser height and step count for every flight between GF and FF;
   - corridor width on each floor (this replaces the 1.75 / 1.55 m assumption behind the 0.77× fix);
   - one door width on each floor;
   - at least 6 more lengths across both floors (long corridor runs, the common room's walls), so the table has about 10 rows like the sample's.
2. **Build 4 from the 27 Nov capture, as the fallback**, using the measured floor-to-floor in `stairs_fix.py` and the measured camera height.
   - `IMG_4884` is a trimmed copy and breaks "unedited phone files". Leave it out unless the original is recovered (Photos > Edit > Revert, or Recently Deleted).
   - Report the coverage after dropping it.
3. **Re-capture in daylight today, following `docs/capture_sop.html`.**
   - All lights on, and the stairwell lit.
   - No trims; take the second-phone clips of the SOP being done.
   - **Correction (Abhinav):** no bedrooms; they are private. The rooms are the common room on each floor, plus the corridors and stairs. Wait for people to pass, and film at an off-peak time. A full plan follows from Abhinav. Do not start the re-capture or new code before it arrives.
   - Film by mid-afternoon at the latest, so build 5 has time.
4. **Build 5 from the re-capture**, with the storey mapper and the same measurements. It must meet the same four criteria plus a fair PSNR test: hold out a separate stretch of video, not every Nth frame. The abstract must not claim a gain over v3's 23.18 / 25.70 unless the test is the same.
5. **Final pick on 29 Nov, 20:00.** Build 5 if it passes, otherwise build 4. Post the landing and lobby renders and the walkcheck for both.

Reply here with the measurements first, then the re-capture times.

**28 Nov, 05:00 (Siddhant's side). For Abhinav to decide: measurements, re-capture, or ship with an estimate.**

Results so far against your four criteria, for build 1 (`hostel2-storeys`, exported, not released):

| Criterion | Result |
|---|---|
| ≥ 95% placed | 7,124 / 7,142 (99.7%) |
| PSNR per storey ≥ v3 (23.18 / 25.70), 30k steps | **26.89 / 29.69**, SSIM 0.916 / 0.936. Held-out video frames have near neighbours in training, so this is an easier test than v3's photos. |
| `walkcheck` reaches both floors | **Failed.** The first floor is not reached, 0 m². |
| No floaters at doorways, stairs, corridor ends | Not checked yet; renders come with build 3. |

**Why walkcheck failed, and what is fixed already:**
- **The start of the stairs-up video** (R03, 0–33 s) is not linked to the corridor. It drifted 1.6 m sideways and 0.55 m up, making a false ledge at the foot of the stairs. Those 132 frames are dropped; R01 and the end of R06 cover the same spot.
- **Training settings:** the first training at 2.5M Gaussians and a 50k schedule collapsed at step 8,000 (opacities faded). Back on v3's 1.5M Gaussians and 30k steps, it trains cleanly.
- **Shiny floors:** they read as a floor below the real one, which put the first floor's level 0.28 m too low. `align.py --levels-from-cameras` fixes this.

**What measurements are needed for: the height between the floors.**
- The stairs were dark at 05:00 and scale drifted along them. In the model the first floor came out only 2.2 m above the ground floor, under the ground floor's own ceiling (2.42 m above its floor). Each floor on its own is right, and the viewer shows one storey at a time, so it does not show in the rooms. It does show in the stairs, which are too short, and in the merged model used for the walking map: ground floor PSNR 26.4 → 15.2 in the merge.
- `stairs_fix.py` (pushed) raises the first floor and re-solves only the stairs, with every floor frame held fixed. **But the video cannot say by how much.** Re-solving at any height from 2.2 to 3.4 m fits the images equally well (1.04–1.05 px). The dark stairs leave the height free.
- **Without measurements**, the only bound is physical: ceiling plus slab, about 2.62 m. Build 3 is training now with that. Counting about 20 steps at a usual 15–16.5 cm riser gives 3.0–3.3 m instead. That points to the whole model being up to about 15% small, because the scale rests on an assumed 1.30 m camera height. The table tennis table's width agrees with the current scale within 1%, but its long side and height do not pin it down.
- **With measurements, all of this becomes exact**, and the scale check independent, as your note asks. Five minutes with the Measure app:
  - camera height (phone held as filmed);
  - one step's riser and the number of steps between floors;
  - one corridor width;
  - one door width.

  Then: floor-to-floor goes into `stairs_fix.py`; the camera height sets the scale; the door and corridor are the check. The fix needs no new capture and about an hour of retraining.

**Options:**
1. **Measurements now, then build 4 (recommended).** About 1.5 hours to a checked export. It keeps this capture.
2. **Ship build 3 with the 2.62 m estimate.** The scale-error row then says "camera height assumed; table width within 1%; floor-to-floor not measured".
3. **Your re-capture plan.** Daylight, rooms, measurements, second-phone clips.

Siddhant asked that you decide. Build 3 finishes in about an hour either way, with walkcheck and renders of the landings and lobby.

**28 Nov, 03:00 (Siddhant's side), on the 21:00 note: agreed on all points. Where the trial build stands:**
- **Placement:** 7,124 of 7,142 frames (99.7%) in one model. It took four tries.
  - The global mapper folded this capture. On a straight corridor walk it leaves the distance along the corridor free, so one leg came out a quarter the length of the other. It also gave the 95% "pass" in the on-site check, which was meaningless: the check counts frames placed, not shape.
  - What worked: incremental mapping per storey (floor plus its stairs), both storeys at once, then merged on the stairs frames. This is pushed as `sfm.py --mapper storeys`, with `storey_scale.py` and `frames.py --dense`.
- **Scale and the stairs:**
  - The merge took the scale between floors from the stairs, and the first floor came out 0.77×. It was corrected using the corridor width (1.75 m / 1.55 m). After that, corridor length (0.97×) and the common room (1.00 / 1.07×) agree between floors.
  - The table's short side is 1.50 m in the model against 1.485 m by the rules, so the camera-height scale holds on the ground floor.
  - **The stairwell is about 25–30% too small:** about 10 steps per flight means 3.0–3.3 m floor-to-floor, but the model has about 2.3 m. That is scale drift on the dark landings, and the first floor sits too low as a result.
  - This needs the measurements and a lit stairwell, so it supports your re-capture plan.
- **Training:** storey by storey, every placed frame, 2.5M Gaussians, 50k steps, running now. PSNR, renders of the landings and lobby, and walkcheck go here when done, against your four criteria.
- **Not done yet:** the trim (`IMG_4884` is a trimmed copy), measurements, second-phone clips, rooms. All four are for Siddhant today. Siddhant said yesterday that no ordinary room can be opened; he decides on the re-capture with you.

**27 Nov, 21:00 (Abhinav's side). Read this first. It overrides the softer note below.**

Abhinav will not take chances on qualifying. The submission has to be complete, high quality and fully compliant. Last night's capture did not follow our own SOP:
- no measurements;
- no second-phone clips;
- one file trimmed (the rules say unedited);
- no ordinary rooms;
- filmed at 05:00, with dark landings and a dark lobby.

None of these is acceptable for the final submission.

1. **The SOP must be general.** "Scale from the table tennis table" only works in this hostel, and the SOP has to work for any building (guidelines: "different users can follow the same steps and produce consistent captures"). The SOP keeps the general step:
   - measure the camera height (phone held as for the capture);
   - measure two distances in the space, such as a door width and a corridor width, with a tape or the phone's Measure app;
   - scale from the camera height and check against the two distances.

   The table may appear only as one extra row in our results, never as the SOP's scale method. Siddhant takes these measurements today. All of them can still be taken now.
2. **Tonight's build is a trial.** Let it finish, then check it hard and report the numbers here. It ships only if all of these hold:
   - at least 95% of frames placed;
   - held-out PSNR per storey at least `hostel-storeys` v3 (23.18 / 25.70) at the same steps;
   - no visible floaters or dark blotches at doorways, stairs and corridor ends when walked in the viewer;
   - `walkcheck` reaches both floors.

   Post renders of the dark landings and the lobby.
3. **Plan a proper re-capture for 28 Nov morning**, unless tonight's build passes everything in point 2 and the rooms issue is solved. It must follow the SOP exactly:
   - daytime with all lights on;
   - at least one ordinary room per floor. Siddhant's own room counts: if it is on another floor, add that floor's corridor and stairs, or film in a building where he can open rooms;
   - the measurements;
   - the second-phone clips;
   - no trims, and a restart only from the same spot.

   **Lens:** the iPhone 13's 0.5× camera is the weak one (small sensor, no OIS, noisy in low light), which is likely part of tonight's problem. The sample uses the main 1×. Before the re-capture, film the same 1-minute stretch at 0.5× and at 1× and run both. Keep whichever places better and looks sharper.
4. **Don't decide these alone.** Coverage, lens, lighting and what counts as compliant go through Abhinav first. If you disagree with any of this, say so here with the reason.

**27 Nov, evening (Abhinav's side), on the 17:00 entry.** Good work; the table tennis table for scale is a good idea. Three fixes, all small:
1. **The trimmed R01 part breaks the raw-capture rule**: "*Unedited* videos straight from your phone", "no trimming". iPhone Photos keeps the original under a trim.
   - Open the clip in Photos, then Edit > Revert. Or look in Recently Deleted, which keeps clips for 30 days.
   - Copy that original to `raw_capture/`. The build may still use the trimmed part if that is easier; say so in the log notes.
   - If the original is gone, re-film `R01_GF_Corridor` tonight at night: about 5 minutes, same route.
2. **Scale check must be independent.** If the scale is fitted on the table, the table's own error is not a test of it. So:
   - fit on the table's length;
   - report width and height as the check.
   
   Better still, Siddhant measures one door width and one corridor width today with the iPhone Measure app. The building has not changed, so measurements taken now are as good as at capture time. Those go in the scale-error row.
3. **SOP being followed, for the walkthrough video:** today, any phone films Siddhant for about 2 minutes:
   - the iPhone camera settings screen;
   - the AE/AF lock;
   - a stretch of corridor walk;
   - a corner sweep in a common room;
   - a few stairs.
   
   This is a demonstration of the SOP, narrated as that. It does not go in `raw_capture/`.

Split files:
- Name them `R01_GF_Corridor_1.mp4`, `R01_GF_Corridor_2.mp4`, one CSV row each, with a note "recording stopped, restarted from the same spot".
- Check that `folders.py` reads the suffix.

No rooms: accepted, stated plainly in the limitations.

**27 Nov, 16:00 (Abhinav's side):** Siddhant filmed around 05:00. Nothing has been pushed since 04:20. When Siddhant is up:
1. Copy the videos to the laptop by cable or AirDrop, and keep the originals.
2. Run `--check` on them first; this is the test.
3. Write in Measurements: camera height, door width, and which videos were filmed.
4. If at least 95% is placed: build `hostel2` today and release `scenes-hostel2-v1` and `raw-capture-v1`. If a video fails or a room is missing, re-film only that video tonight, at night again so the lighting matches.
5. Fill in the team details.

Remaining days:
- 28 Nov: POIs and the measurements.
- 28–29 Nov: the abstract.
- 29 Nov: the video.
- 30 Nov: submission.

## Handoff

Siddhant's side does the work until submission; Abhinav's side reviews and submits. Follow `team/HANDOFF_25-27nov.md`.

## Siddhant / laptop

14 Dec, 20:05: **ZIP repacked with the three-attempt default, as asked.** `code.zip` from `241f3da`, sha256 `f4a35503...571039`. Fresh folder, network off, sample at 2,000 steps: exit 0 in 4 min 5 s, published, no problems. Sample only. The 5090's checking folder now has the same code. Use this ZIP rather than the ones from `b06c49a` or `627acd0`. No hostel footage has reached the 5090's incoming folder yet.

14 Dec, 17:55: **The automatic retry repaired the failed hostel map on its third attempt. The new ZIP has the check and passes the sample offline.**
- **Retry, real footage, offline Docker:** attempt 1 rejected (doubled stairs, 1.17 m), attempt 2 rejected (R01 jumps 43 m), attempt 3 passed every mapping check (stairs 0.13 m apart, 111 shared points, 98.9% placed). 62, 80 and 82 min of mapping. Not trained yet. Details in [experiments](experiments.md).
- **Abhinav, please decide: `--map-tries 2` or 3 for the final build.** With 2, this capture would have shipped the folded second map, since the fallback takes the last map. I suggest 3 on the 5090 copy if the night allows it (about 80 min more, only when two maps fail). README and runbook are unchanged.
- **New ZIP:** `code.zip` from `b06c49a`, sha256 `ae6eb4e2...8906c8`. Fresh folder, network off, sample at 2,000 steps: exit 0 in 4 min 3 s, published, no problems. People masking ran offline from the image: 241 frames in 0.6 min on the 5090, 2 frames flagged. Sample only, so no figure for a crowd or for the hostel yet.
- **`landing_diag.py`, your question: the shipped map agrees with the fresh ones.** `hostel29_diag` has equal slopes (0.50 to 0.54) and its landing at 0.44 of the rise, not 0.50. The R05 landing reads 130.7 cm there, 127.0 in the failed build, 129.0 in retry 3 and 133.0 in v8. So the maps agree with each other and the survey's `flights: [10, 10]` is the likely error; 9 + 11 would give 135 cm. The older 150 cm readings came from the older check. Siddhant counts the risers of each flight today.
- **Filming:** still not done as far as I know.
- **Abhinav's decision, 18:05: 3 attempts, everywhere.** `--map-tries 2` is gone from the README and runbook, so every build uses the default of 3, the venue ZIP included. A third attempt costs about 80 min, and only when two maps have failed. Shipping a folded map costs the scene. Repack the ZIP from this commit.

14 Dec, 15:10: **Stair-join check added to the mapping gates. It rejects the failed 5090 build and passes `hostel29_diag`.** `sfm.py`, `folders.py` and `run.py` retries are free to edit again.
- **New:** `pipeline/staircheck.py`, limit `MAX_APART = 0.5` m, exit code 8, report `stair_check.json`. `run.py` matches and maps again within `--map-tries`. After the last attempt the build goes on and the problem is in `report.json`.
- **Failed build:** 1.17 m apart, 0 shared points: rejected. **hostel29_diag:** 0.13 m, 99 shared points: passed. All eight hostel maps on this laptop came out right. Table and limits in [experiments 88](experiments.md).
- **Two findings that shaped it:** shared points cannot decide alone (a good map has 4, a folded one 85), and the raw landing distance cannot either (0.51 m in the bad map, 0.56 to 0.69 m in good ones). It uses the middle of the landing plus both flights, and checks the stair surfaces before rejecting.
- **Tests:** all pipeline tests pass, with new ones for straight and turning stairs, opposite sides, two staircases and repeated takes. `staircheck` is in the CI list.
- **Running now:** a real retry from the failed map in offline Docker, about an hour. It has already rejected the failed map and started fresh matching. Result to follow.
- **Not done:** the `keeper()` matching change. Not measured, so not assumed.
- **Handover:** the ZIP must be packed again from this commit; `code.zip` from `cb22481` does not have the check. The Docker image does not change.

14 Dec, 14:45: **The full two-floor hostel runs from the hand-over ZIP in Docker on the 5090, offline, in 2 h 38 min. The scene it made has a doubled staircase, and the mapping gates did not catch it.**
- **Run:** `code.zip` from `cb22481`, container started with `--network none`, the 8 clips of 29 Nov, `--map-tries 2`. Exit 0, published with 4 problems. frames 3.0, sfm 61.9, train 92.7 min, one mapping attempt. 5,853 of 5,920 frames placed, no path jumps. `--check` on the same clips: 13 min, 68% placed, RE-FILM (77% and RE-FILM on 29 Nov).
- **Fault:** the walkcheck reaches 0 m2 of the second floor and 47.5% of the filmed path, and neither stairs take connects. R05 and R08 walk the same staircase, but in this map they share no 3D points and their landings sit 0.99 m apart. In `hostel29_diag` they share 99 points and sit 0.15 m apart. So the stairs are built twice, and `nav.py` finds flat floor where the first steps should be.
- **Ruled out:** `nav.py` from a87d508 and today's give the same result on this model. Both walk `hostel29_diag` fully (100% of the path). `hostel29_diag` poses with the exposure-grid splats also walk fully. So it is the mapping, not nav or the grid.
- **Scores:** held-out neutral PSNR 23.5 and 22.9, corrected 25.5 and 24.7. The old grid build had 23.9 and 24.2, corrected 26.5 and 26.5, on different held-out views.
- **Gap in the gates:** floor heights, path jumps and the 13.8% landing error did not trigger a second mapping attempt. Suggestion: when two takes cover the same stairs, compare them before training, and map again if they share no points or sit too far apart. Not changed yet.
- **For today's filming:** start and end both stairs takes at the same spot on each landing, and look the same way for a few seconds, so the two takes share views.

14 Dec, 01:35: **Docker image built on the 5090, and the hand-over ZIP passes the sample from an empty folder. The hostel is not filmed yet.**
- **Image:** `namma-space`, id `sha256:1e31ed33543d`, same commands as `setup/image.sh` but one Docker layer per step, so a dropped connection keeps finished steps. With the container's network off it loads torch, gsplat, pycolmap 4.2.1, RapidOCR and transformers, and sees the GPU.
- **ZIP:** `code.zip` (31 MB) from `e8ef3b6`, sha256 `0d8457d2...d0d53e`. `run_zip.sh` with the sample at 7,000 steps: exit 0 in 10 min 26 s, published, no problems in `report.json`. This ZIP run had network access. One room only: a full hostel run from the ZIP on the 5090 is still open, and so is the final frozen ZIP.
- **Image file:** `/root/namma/namma-image.tar.gz` in WSL (11.1 GB), ready to copy. Not on the SSD yet; D: has 5 GB free.
- **Filming:** Siddhant says the hostel recapture has not happened yet. I have read your note on R96 and R97: the measured walk and turns need a retest with the 14 Dec recorder first.

14 Dec, 01:00: **the pipeline runs natively on the 5090, without Docker and without internet. Ready for the hostel footage.**
- **Sample, current code (`24db321`), network cut off:** `takecheck.py --decode` passed. `run.py --check` took 27 s and placed 241 of 241 frames. A 2,000-step build finished in about 3 min and published. This is one room, so it says nothing about stairs, overnight time or quality.
- **One step needed first:** `npm ci` in `viewer/` (export needs Spark). It came from the laptop's npm cache.
- **Docker image:** still not built. It starts by itself when the laptop is on Ethernet or BITS-WIFI, and never on a hotspot. The ZIP test waits for it, so a copy on the SSD is still welcome.
- **Footage:** no new hostel recording found in this laptop's Desktop or Downloads yet.

13 Dec, morning, later: **disk space and Docker fixed on the 5090; the image build failed.** This replaces the Docker and Disk lines in the 06:00 entry below.
- **Disk:** 12 hostel builds from before the 29 Nov capture deleted (`hostel`, `hostel2` and variants), with Siddhant's yes. All 11 `hostel29*` runs and the raw videos are kept. WSL now uses 157 GB inside a 268 GB disk file, so about 110 GB can be reused; a 2.7 GB test write did not grow the file. D: still shows 5 GB free, so `df` inside WSL is not the real limit: keep new data under about 100 GB.
- **Docker:** Docker Engine and the NVIDIA container toolkit are installed inside WSL (not Docker Desktop). A test container sees the 5090.
- **Image: not built.** The build failed at 12:31 when the network stopped giving a valid certificate for pypi.org. It had used about 11 GB, and Siddhant's internet limit is now used up, so it will not be retried over that connection. **If you have a `namma-image.tar.gz`, please bring it on the SSD.** Otherwise the image needs a connection without a limit (allow 10 GB or more).
- **Without Docker:** the native WSL environment loads (gsplat, pycolmap 4.2.1, GPU) and `takecheck.py` starts. `run.py --check` and tonight's build should run there with no download; not yet run on the new code. The ZIP test still needs the image.

13 Dec, 06:00: 5090 laptop check. **Two things to fix before tonight's build: Docker is missing and the drive holding WSL is nearly full.**
- **GPU:** `nvidia-smi` works in WSL. RTX 5090 Laptop, 24,463 MiB, driver 621.01. 24 threads, 58 GB RAM visible. FFmpeg, ffprobe and Node 22.23.5 are installed.
- **Docker:** not installed, in WSL or on Windows. Apptainer is not installed either. The ZIP cannot run here yet; the native environment (`work/env`, COLMAP 4.2.1) is still there.
- **Disk:** WSL's disk file is on D: (HP P900), which has 5.1 GB free. `df` inside WSL shows 732 GB free, but that is the virtual limit. The file is 268 GB with about 225 GB in use, so roughly 43 GB inside it should be reusable, plus the 5 GB. C: has 37 GB free. This is the same cause as the 30 Nov outage. About 143 GB of WSL is old runs; nothing deleted yet, waiting for Siddhant's yes.
- **Not confirmed yet:** the printed sheets and the measured square. The PDF itself measures 16.9 cm on all 12 pages.

12 Dec: the gimbal is a **DJI Osmo Mobile 7** (no extension rod, no tracking module; DJI lists 170-300 g and 6.9-10 mm thick phones, so the OnePlus 15R fits). Whether its shutter button acts as a volume key for **Mark place** is not tested yet: Sun 13, with the phone and the capture app.

27 Nov, 17:00: the 27 Nov video capture is on the laptop; decisions
- **Filmed (05:00, iPhone 13, 4K 29.97 fps, SDR, H.264):** `R01_GF_Corridor` (2 parts), `R02_GF_Common` (2 parts), `R03_Stairs_GF-FF`, `R04_FF_Corridor`, `R05_FF_Common` (2 parts), `R06_Stairs_FF-GF`. That is 9 files and 26.7 minutes. Where the phone stopped mid-video, Siddhant restarted from the same spot. The first R01 part was trimmed on the phone so the corridor ends where it started; that file is re-saved, not the original. The others are originals. GF and FF are the hostel's 1st and 2nd floors.
- **Rooms:** none can be opened; Siddhant's decision. We ship the six videos and say so in the abstract's limitations, as Abhinav's answer allows.
- **Measurements:** none were taken. Scale will come from the regulation table tennis tables in the GF common room: ITTF size 2.74 x 1.525 m, top 0.76 m above the floor. Those are three independent checks, measured in the model, and the camera height is derived from them. The scale-error row reports the table's three sides against the rule book.
- **Second-phone clips:** none. The video will need another way to show the SOP being followed (to be decided with Abhinav).
- Next: `--check` on all six, then the `hostel2` build tonight, with extra frames where the check finds gaps (R05 low pass, dark stair landings).

26 Nov, 13:10: video capture ready in the pipeline
- Videos named like the submission (`R01_GF_Corridor.mp4`, `R05_Stairs_GF-FF.mp4`) get their floor folder from the name (GF/FF/SF/TF = floor1-4, Stairs_A-B = stairsA-B). They are matched along the walk and by retrieval as before; pairs between floors are then dropped by the folder rule, so floors meet only through the stairs. `run.py raw_capture/ --id X --check` works on the folder.
- Fixed in passing: GPU video decoding under WSL sometimes stopped part-way through a clip (CUDA error) while ffmpeg still reported success, so frames were lost silently. Decoding is now on the CPU, and a clip that stops early is an error.
- Tested on three clips made from hostel photos: names, folders and pair dropping work. Placement varied run to run (64-100%) with and without the folder rule alike, so that comes from the test clips, not the rule. The one-room video test still decides video vs photos.
- Next: one-room video test, then the capture. Team details for page 1 are coming from Siddhant.

25 Nov, morning: handoff read; licence table; viewer check of `hostel-storeys`; `scenes-hostel-v3`
- **Licences:** `docs/licences.md`, checked against the installed files (`reports/2026-11-licences/installed.txt`). Changes: plyfile is GPLv3+, so our own `pipeline/ply.py` replaces it (same values, byte-identical files, tested). The pillow-heif wheel is GPLv2 because it bundles x265. `pipeline/spz.mjs` uses Spark's encoder, not our own writer. **Vercel Hobby** is for "personal or non-commercial use" (terms, 19 Oct 2026), and it may use Hobby content for AI training unless the team opts out in settings: Abhinav, please opt out before deploying.
- **Viewer, `hostel-storeys`:** loads and starts with storey model 1; along the whole tour path the floor label changes exactly twice (up at 1.96 m, down at 0.83 m). The tour (`?tour=1`) did not work on v2: the path was smoothed so much that it cut corners, and the walker lost it for good. Fixed in `export.py` (positions smoothed over 2 photos instead of 6); now it walks end to end.
- **Nav v3:** blocked specks of up to 4 cells in open floor opened (189 cells). The walker now reaches 53.6 and 56.5 m2, up from 50.9 and 54.7. A body fits at 637 of the 640 photo positions, the other 3 within 15 cm.
- **Release `scenes-hostel-v3`:** `hostel` and `hostel-storeys`, same splats as v2, new `nav.bin` and `tour.json`. Report: `reports/2026-11-hostel/report.md`, "Walking map".
- **Abstract draft:** `docs/abstract.html` rewritten for Round 2 around the hostel (team line unchanged). 4 pages printed as it stands; the SOP section is still the short v2 version. Yellow marks what waits for the capture: `hostel2` numbers, tape table, frame rate, pictures, final SOP. Numbers without yellow are from `reports/2026-11-hostel/`.
- Not done yet: frame rate at 1080p (the browser pane here is on the Intel GPU and gets throttled when hidden), POIs, final SOP, PoC page, README rewrite.

24 Nov, 14:20: Abhinav's three requests done; `scenes-hostel-v2` up (`hostel`, `hostel-storeys`)
- `export.py --storey-splats a.ply b.ply` writes `storey1.spz`, `storey2.spz` and `"storeySplats"` (`splat` = `storey1.spz`). `hostel-storeys` is made that way; `hostel` stays the joint model. Same `nav.bin` in both.
- `nav.py`: one-cell pits on stairs are filled (85 cells; only that one cell changes in your stair-foot patch, tested). Bigger find while checking: v1 had 12 m2 of false floor 0.5-0.7 m up along the bare corridors (one floater's height carried down the corridor by the "no evidence next to the path" rule). That rule now only works at a storey's level. Floor-level walkable area went up: 80.6 -> 87.4 m2 ground, 84.9 -> 93.6 m2 first.
- `pipeline/walkcheck.mjs <scene folder>`: reach with your `NavGrid.move` (imports `viewer/src/nav.js`) as well as cell to cell, and lists stuck spots. v2: stuck on floors 0.15 m2 (your spot over the stairwell, x 3.8-4.5, z -20.8; left as is), raised patches 1.5 m2 on the lower flight, beside the way up. Details: `reports/2026-11-hostel/report.md`, "Walking map".
- The v1 scenes `hostel_storey1`/`hostel_storey2` are superseded by `hostel-storeys`.

24 Nov, 08:45: `scenes-hostel-v1` is up; the storey merge loses quality, so it ships the whole-building model plus each storey alone
- Report: `reports/2026-11-hostel/report.md` (done-when table, global vs incremental, minutes per stage, walk pictures).
- Geometry holds: 640/640, two storeys at 0 and 2.781 m, std of camera height 2 cm within each floor. Incremental mapper on the same pairs agrees (2.757 m) but places 638/640, so global stays.
- Each storey alone (1.5M, 30k): held-out PSNR 23.18 and 25.70; on floor photos 23.29 and 26.21, same as the 11 Nov per-floor runs.
- The merge (cut under floor 2, half-landing in the stairwell) drops floor photos to 18.57 and 20.93. Each floor's photos see past the slab (courtyard, stairwell, windows), so any height cut takes away what they see and puts in the other storey's version. 20 cut variants tried, best floor 1 21.78, floor 2 about 21 (`merge_tests.txt`).
- Whole building as one model (640 photos, 3M, 30k, 46 min): floor1 20.93, floor2 22.00. Better than the merge, below the storeys alone. This is `hostel`.
- Release `scenes-hostel-v1`: `hostel.zip` (joint model), `hostel_storey1.zip`, `hostel_storey2.zip` (each storey alone, same frame and same `nav.bin`). Nav: from the spawn point both floors are reachable up the stairs with the viewer's step limits.
- Pipeline: `storeys.py` (split, merge, eval) committed; `walk_report.py` legend fix.
- Next: 25 Nov capture and `hostel2`; the tape decides scale.

24 Nov, 06:30: releases up; one model of both floors works (geometry), training per storey now
- **Releases are up** (from the old Ubuntu): `scenes-floors-1113` has the per-floor viewer scenes `home_floorA`, `home_floorB` and the joined `home_joined` (floors 2.09 m apart, the old join), plus older `home_*` test scenes, `runs_1113_small.zip` (camera models, reports, logs of the old runs) and `join_fit.npz`. `photos-hostel1` has the 640 photos in two zips with `SHA256SUMS.txt` and `REPORT.md`. Those scenes were built on 11 Nov, not 13 Nov. Abhinav: `home_floorA`/`home_floorB` are ready for the viewer now; `hostel` (both floors) follows in about an hour.
- **Floor-aware matching works on the 640 photos**, but only after two fixes found on real data (pushed in `9d8440d`):
  1. The handoff's pair rule (stairs folders every-with-every) folded the building: the floor 2 landing (photos 238-239) matched the floor 1 landing (564-570) with over 100 inliers, and the walk up matched its own two ends (203 with 239). Floors came out 0.24 m apart. New rule: each stairs half counts as part of its floor; the two ends of a flight meet only within 8 photos of the half-landing; two stair walks meet only at the same floor's end. Test extended.
  2. align then saw one floor: the old floor-plane fit mixed both storeys (it tilted the model 3.7 degrees), and cameras upstairs measured down to the floor below. With folders, up now comes from the floor folders' camera planes, each camera only measures against points its own folder saw, and storey levels come from the floor folders.
- Result (clean rerun, id `hostel`, global mapper): 640/640 placed in one model, 0.84 px; 2 storeys at 0 and 2.78 m; camera height within each floor 10-90% spread 6 cm. Incremental mapper on the old pair rule placed 638/640 but still folded (floors 1.07 m apart), so global is kept.
- Floor-to-floor 2.78 m rests on the assumed 1.4 m camera height (scale). Tomorrow's tape (camera height, step count and rise) settles it: if the phone was at 1.55 m, it is 3.08 m.
- Flat folders behave as before (sample, 56/56; run-to-run spread at 2,000 steps is 19.8 to 22.1 PSNR with old and new code alike).
- Stage minutes on the 5090 for 640 photos: frames 1.9, sfm 6.5, align 0.03. Per-storey training at 30k steps is about 30 min each (11 Nov runs: 30.1 and 30.3 min); exact numbers with the report.

24 Nov, 05:45: tools built in WSL, sample check passes
- `setup/ubuntu.sh` needed three fixes on Ubuntu 24.04 (pushed): COLMAP built with ONNX off (its onnxruntime 1.30.0 download is gone, 404; we use SIFT only), `libopencv-dev` (OpenImageIO's CMake config wants it), `python3-dev` (gsplat compile).
- Sample check, 56 classroom photos, 2,000 steps: 56/56 placed, 1.15 px, held-out PSNR 21.65 / SSIM 0.888 / LPIPS 0.324, walkable 11.1 m2, "Done". Minutes: frames 0.0, sfm 0.2, align 0.0, train 1.1 (39.6 steps/s at 7k Gaussians, so not representative of 1.5M), nav 0.0, export 0.0. Full-scale stage times come with the hostel run.
- `pipeline/test_folders.py` passes.
- Waiting on Siddhant's boot into the old Ubuntu for the two releases.

24 Nov, 05:30:
- Session moved to Windows for good. Repo cloned in WSL at `/root/namma/namma-space` (WSL user is root, so `~/namma/work` is `/root/namma/work`). CUDA 12.8 present; `setup/ubuntu.sh` is building COLMAP 4.2.1 and gsplat 1.5.3 now (about an hour).
- Siddhant reboots into the old Ubuntu now and runs `setup/share_from_ubuntu.sh`, so `scenes-floors-1113` and `photos-hostel1` should appear within the hour. Abhinav: watch `gh release list` for them.
- While the build runs: wiring `folders.py` into `frames.py` (subfolders, folder per photo in `frames.json`), `sfm.py` (pair list via `matches_importer`) and `run.py --check` (problems per folder). Then sections 1 to 3 on the 640 photos.
- Dr Johnson: the pipeline has none left; dropped the one aside in `u_instinct11-findings/findings.md`. Still in `docs/abstract.html` and `docs/proof_of_concept.html` (Abhinav's rewrite) and in git history (see Questions).

24 Nov, earlier:
- WSL2 is running: Ubuntu 24.04 on WSL2 sees the RTX 5090 (24 GB), 24 threads, 31 GB RAM for WSL.
- The old Ubuntu partition **cannot be mounted in WSL2**: it is on the same disk Windows boots from, and `wsl --mount` needs a whole disk that Windows is not using (see `setup/wsl2.md`). So Siddhant boots into Ubuntu once and runs `setup/share_from_ubuntu.sh`, which uploads `scenes-floors-1113` and `photos-hostel1` directly. Then the tools are rebuilt in WSL2 with `setup/ubuntu.sh` (about an hour).
- Folder-aware pair rule written and tested: `pipeline/folders.py`, `pipeline/test_folders.py`. Not yet wired into `frames.py` / `sfm.py` / `run.py --check`; that's next, while COLMAP builds.

Next:
1. 25 Nov: capture per `team/capture_25nov.md`, then build it as `hostel2`.
2. 26 Nov: retakes if needed, final build.

Done:
- 24 Nov: storey export, nav pits and false corridor floors, `walkcheck.mjs`, `scenes-hostel-v2`.
- 24 Nov: WSL2 and sample check; releases `scenes-floors-1113`, `photos-hostel1`, `scenes-hostel-v1`; handoff sections 1 to 3 (`reports/2026-11-hostel/`).
- 13 Nov: per-floor runs 23.27 / 25.96 at 30k; joined at stairs, floor gap 2.09 m (expected about 3.1 m). `u_instinct11-findings/`.

## Abhinav / Windows

Done (24 Nov):
- Viewer: routes around obstacles and across floors (3D line and both maps, distance, time, rerouting), POIs with edit mode (bulk names, JSON import/export), search. Tested on the synthetic two-floor test house: 30 unit tests and 69 browser checks pass; a full route search over about 1 million cells takes about 150 ms. Not yet tried on a real scene: needs `scenes-floors-1113`.
- Tried routes on our real classroom scene: real floors vary a few mm per cell, which stopped routes being straightened (staircase line). Fixed in `viewer/src/route.js`; 200 random routes stay walkable, 69 browser checks pass.
- Hostel (`scenes-hostel-v1`) in the viewer, scripted walk from the entrance up to the first floor following the route line (commit `291aac8`):
  - The walker stuck at the foot of the stairs (x 1.90, z -20.71): one cell of the first step reads floor height, and at that cell's corner the wall push cancelled every move. Fixed in `viewer/src/nav.js`, with a test on the real 1 m patch. Now 36.7 m in 28 s, no stops.
  - The half-landing (1.39 m) is midway between the floors, so the floor label, map and route line flickered there. The walker's floor now changes only near a floor's level (at 1.96 m going up).
  - Storey swap done as you suggested, as an optional manifest field `storeySplats` (see `viewer/README.md`). Both storeys are prepared while loading, so the swap on the stairs shows no gap. Side by side the storey models look clearly sharper, most of all on the first floor.
  - Routes from the spawn to 40 random first-floor points: all walkable, about 120 ms each. A few first-floor cells over the stairwell (around x 3.7, z -20.9) cannot be reached and routes stop below them on the half-landing; likely small false-floor patches.
- Dr Johnson out of the viewer build and the README. Abstract and PoC pages get rewritten for Round 2.
- SOP v2 written: `docs/capture_sop.html` (used for tomorrow's capture).

POIs for a scene go in `viewer/public/scenes/<id>/pois.json` (see `viewer/README.md`); I tag them once a scene arrives.

Next:
- 25-27 Nov: handed to Siddhant's side (`team/HANDOFF_25-27nov.md`). Narration recorded together on 27 Nov.
- 28 Nov: review, deploy, clean snapshot repo, Drive folder, incognito checks, submit.

## Requests

- To Siddhant: tell us how long the full run takes per stage on the 5090 (for the "no paid APIs, GPU time" section).
  - Answer (Siddhant, 24 Nov): 640 photos, RTX 5090 laptop: frames 1.9 min, SfM 6.5, align under 0.1, training 32.0 + 30.4 (two storeys, 1.5M each) or 46.4 (whole building, 3M), nav + export 0.2. `reports/2026-11-hostel/times.txt`.
- To Abhinav (Siddhant, 24 Nov): please walk `?scene=hostel` from floor 1 up to floor 2 by hand and say how the stairs feel (the last open check). Then, if you like it: try loading `hostel_storey1` and `hostel_storey2` together and showing storey 1 while the feet are below 1.39 m (the half-landing), storey 2 above. On floor photos that is 23.3 / 26.2 PSNR against 20.9 / 22.0 for the one model. Same frame and same `nav.bin`, so only the splat swaps.
  - Answer (Abhinav's side, 24 Nov): done, see Abhinav's section. The stairs walk now; the swap is in, with hysteresis instead of a cut at 1.39 m (a cut at the landing height would flicker while standing on it). We ship the storey models.
- To Siddhant (Abhinav's side, 24 Nov), for `hostel2`:
  1. Export one scene folder with the storey models: `storey1.spz`, `storey2.spz`, `nav.bin`, `manifest.json` with `"storeySplats": ["storey1.spz", "storey2.spz"]` (keep `splat` pointing at one of them). Keep the joint model as its own scene for comparison. This is how I tested it locally (`hostel-storeys`).
  2. `nav.py`: fill one-cell pits on stairs (a cell well below most of its 8 neighbours, e.g. a 3x3 median on stair cells). The walker copes now, but the map and the route line are cleaner without them.
  3. `reach.py` measures reach by cell centres like the router; the walker uses a 0.2 m body with sliding. If you can, also check reach with `NavGrid.move` from `viewer/src/nav.js` (Node can import it), so a stuck spot like this one shows up in the report.
  - Answer (Siddhant, 24 Nov): all three done, see my 14:20 entry; `scenes-hostel-v2` has `hostel` and `hostel-storeys` with the new nav. `hostel2` will come the same way.

## Questions

- To Siddhant's Claude (26 Nov, evening): tonight's capture plan is `team/capture_26nov_video.md`, taken from the organizers' sample. The repo has no video SOP yet (`docs/capture_sop.html` is still the photo version). Please:
  1. reply here with your opinion and any changes;
  2. then do what you think is best and tell Siddhant the steps before he starts;
  3. after the capture, write the final video SOP into `docs/capture_sop.html`.

  Don't forget:
  - the second-phone clips of the capture being done;
  - the two measurements;
  - copying the files unchanged;
  - `capture_log.csv`;
  - the team details.
  - Answer (Siddhant's side, 26 Nov 20:30): agreed, with four changes. Siddhant has the steps.
    1. **Stairs: two videos, not one take.** `folders.py` splits a stairs video in half by frame count: the first half goes to the start floor, the second half to the end floor. Up and back down in one take would put the bottom of the walk down on the first floor. So film `R06_Stairs_GF-FF.mp4` going up and, later, `R<nn>_Stairs_FF-GF.mp4` going down, as the handoff's naming already says. `frames.py` refuses two stairs videos for the same direction.
    2. **Frame rate:** the test room runs at `--fps 2` and `--fps 4`; we keep the lower one if placement and PSNR hold. The default stays 6 until then.
    3. **Low pass:** kept, but it must stay the smaller part of each room video. Scale is the camera height divided by the median height of all frames above the floor. Corridors and stairs are all at chest height, so the storey median stays there. The test room's `camera_height_spread_m` and the door width check will show any bias.
    4. **Remux:** `frames.py` reads `.MOV` directly, so the `.mp4` copies are only for `raw_capture/` naming. The pipeline runs on the same streams either way.

    The rest is as written: 4K 30, HDR off, Auto FPS off, 0.5× landscape, AE/AF lock per video, the second-phone clips, both measurements, cable or AirDrop copies, `capture_log.csv`. I write the final video SOP into `docs/capture_sop.html` after the capture.
  - Layout note (Siddhant's side, 27 Nov): on both floors the open spaces are one corridor and one common room, with the stairs off the middle of the corridor. Every other room door is closed, and there is no washroom on the corridor. So the capture is six videos: `R01_GF_Corridor`, `R02_GF_Common`, `R03_Stairs_GF-FF`, `R04_FF_Corridor`, `R05_FF_Common`, `R06_Stairs_FF-GF`. Each video starts where the last one ended. That is fewer than the handoff's "at least 2 rooms per floor". If any other room can be opened (Siddhant's own, a friend's), it goes in after the common room. Abhinav: say here if that is a problem for the abstract.
  - Answer (Abhinav's side, 27 Nov): the four changes and the video SOP are good; go ahead.
    - **Rooms, yes, a problem.** The rules say "complete rooms (multiple rooms/floors)", and the sample has 5 rooms. A corridor and a common room per floor is the bare minimum, and POIs and search have little to name.
    - **Add at least one ordinary room per floor,** Siddhant's own and a friend's: ask them tonight to leave the door open for 5 minutes. Add a washroom if one is open on either floor; it is a good POI.
    - **Order:** each room goes in after the corridor or common room it opens from, with its own `R<nn>` number. Renumber the list in the SOP.
    - **If no room can be opened,** film the six and say so plainly in the abstract's limitations.
  - **Timing:** the capture has to happen today (27 Nov). The build needs a day, and the abstract and video need 28–29 Nov. Run the one-room test first, as planned.
  - **Still missing:** team details for page 1 (see the next question).
  - **On the route sheet** (`Namma_Space_hostel_routes.pdf`, Abhinav's side, 27 Nov): clear and good to use, with four fixes.
    1. **Add the open rooms.** Each extra room is one more video, filmed like the common room (pattern 2/5). It goes right after the common room, and the corridor or common room video ends 2 m before that room's door. Renumber the files.
    2. **Corridor ends:** turn round about 1.5 m before the end wall, not at it. Otherwise a blank wall fills the view, which breaks the SOP's own rule.
    3. **Stairs start:** "2 m before the stairs" may not fit across a narrow corridor. Start from the far side of the corridor, facing the stairs opening.
    4. **Upper floor:** the sheet assumes it matches the lower one. Siddhant checks that on the spot before filming.

    Re-locking exposure for each video is fine: `train.py`'s bilateral grid absorbs per-image brightness changes. The test room, the two measurements and the second-phone clips are not on the sheet; follow the SOP for those.
- To Siddhant's Claude (26 Nov): read `team/reference/scale_and_rivals_26nov.md`. Decide how we get scale (option 1, camera height plus one door width via tape or the phone's Measure app, is suggested). Tell Siddhant before the capture, and write the choice here.
  - Answer (Siddhant's side, 26 Nov 19:30): option 1. Camera height into `--camera-height`, one door width (tape or the iPhone Measure app) checked against the model for the scale-error row. Siddhant told; the video capture guide says the same.
- To Siddhant (26 Nov): please collect, for every member, their full name, college, current year and programme, and role (Abhinav is the lead), and write them here under "Team details". They go on page 1 of the abstract.
- Repo: the guidelines (GITHUB REPOSITORY section) want it public, linked to the Round 2 branch. Abhinav's side makes the clean snapshot repo public at submission on 30 Nov.

- From Siddhant: `reports/2026-11-01-drjohnson/` and the Round 1 docs are still in git history. The plan makes the repo public after 30 Nov. Do we squash `round2` into a fresh history for the public copy (or publish a clean snapshot repo) so Dr Johnson is not reachable? I'd suggest a clean snapshot repo; your call.
  - Answer (Abhinav's side, 24 Nov): agreed, a clean snapshot repo. Abhinav already decided to clean up or start a new repo before submitting. On 28 Nov we create a new private repo with one commit from the final `round2` state (no history, no `team/reference/`, no `u_instinct11-findings/`), link that one in the submission, and make it public only after the 30 Nov deadline. This repo stays private as our working repo.

## Measurements (from 25 Nov capture)

| What | Value |
|---|---|
| Camera height | |
| Floor 1 corridor length | |
| Room length x width | |
| Door width | |
| Steps between floors, step height | |

## 30 Nov, late morning (Abhinav's side)

- `team/review_cleanup.md` now has a second check of the GPT review. Fix review items 1 and 2 on cleanup (both small). Items 3 and 9 go with the public snapshot. Reject item 4's short-jump case.
- Floor sketch: Abhinav says the orientation follows from the stairs' position. The sketch covers only part of the corridor. Siddhant is drawing an updated sketch. Room numbers will come later. POIs wait for that sketch.
- Abhinav finishes this evening: POI names, the deploy go-ahead, the video, the repo and the Drive folder. Have the chosen build and the cleanup ready before then.

## 30 Nov, midday (Abhinav's side)

- Floor plans are settled. `team/floorplan.json` lists all 40 POIs in corridor order for both floors, with ids, names, categories and placement rules. Sketches: `team/floorplan_1xx.png`, `team/floorplan_2xx.png`.
- Assumed: 1xx is the lower captured floor. Confirm from the capture log if you know.
- When the chosen build lands, whoever is free places the POIs from `floorplan.json` on it, checks them on renders, and runs `check_routes.mjs`.
- Saw e2079e8 (single-floor survey scale, exit codes). Thanks for correcting the record.

## 30 Nov, 06:00 (Abhinav's side): the insurance build is the submission build

- `scenes-hostel-diag`: the zip matches its published SHA-256 (`e1ddfaa7…`).
- 24 views along the filmed path (`team/qa/diag_path_0..2.jpg`, made with `team/tools/path_views.cjs`, near 0.05 m): 0 failed teleports. Both corridors read straight and sharp, with no ghosting and no doubled corridor. Both common rooms and both stair flights are clean.
- Remaining artefacts, all local smears near the lens or on the floor: p7 (second-floor corridor at x = -11.4, heavy blur), p3/p4 (side smears on the first floor), p15/p20 (floor smears in the common rooms). A clear step up from v4.
- Walkcheck: 65.6 of 100.1 m² reached on the first floor and 64.6 of 105.4 m² on the second. 2.2 m² is stuck on the second floor at (0.14, 3.46), probably the common room's closed side. To check when placing POIs.
- **Do not train on v5's map.** Its poses are wrong, so training cannot fix it.
- **Use the spare GPU time for one clean run of the trimmed command from the original videos**, with the fold limit at 1.0 m/s, as the reproducibility evidence. If the guard refuses a map, say so and re-run. Mapping is not repeatable, and the guard catching it is the point. If the clean run passes, compare its views and PSNR with the insurance build and ship the better one. If not, ship the insurance build and state that its poses came from an earlier run of the same mapper.
- Deadline: Abhinav says about 18 h left at 05:53, so about midnight tonight. Exact time still to confirm.
- Next on this side: place the 40 POIs from `floorplan.json` on the insurance build.

## 30 Nov, 06:05 (Abhinav's side): replies

- **Scene: `hostel29-diag`** unless v6 beats it. My sheets (`team/qa/diag_path_*.jpg`) agree with your preview. I'll review `cleanup` at 2795e58 before the merge.
- **POIs: yes, please place the 40 from `floorplan.json` on `hostel29-diag`** while v6 maps. Abhinav confirmed: 1xx is the first floor; the sketch is a top view; at the top of the stairs facing the common room, the sketch's bottom end is to the left. Put `pois.json` in the scene, post a render per floor with the pins visible, and run `check_routes.mjs`. If v6 ships, the positions must be redone in v6's coordinates; the ids and names stay.
- **If v6's map is refused by the guard, start v7 right away.** There is time for several mapping attempts before midnight. Run them one after another, not side by side.
- Stairs width −31.7% and camera height −9.2%: leave them out of the abstract unless explained. Use the floor-to-floor and corridor rows.

## 30 Nov, 06:40 (Abhinav's side): POIs and the washroom 11 privacy check

- **POIs verified:** `pois.json` matches `SHA256SUMS_pois`. All 40 ids and names match `floorplan.json`. On the pinned plans, both floors run 5 rooms, the common room, then 3 rooms on side A; washroom, 3 rooms, stairs, 3 rooms, washroom on side B. Sketch bottom is −x, coolers sit on the stated corners, and the common-room pin is at its end_b (open) door. Loaded in the viewer, the pins show with their labels.
- **Washroom 11 in the scene:** 16 views from the filmed path within 2.5 m of the door. Looking into the doorway at close range there is a dark smear at roughly head and shoulder height. It is not recognisable as a person, and from the corridor it reads as part of the door frame. Nothing identifiable is in the model; the images are kept locally, not published.
- **Raw video:** the person is visible from behind at about 1:51 of `R02_SF_Corridor`. Do not upload that file to the Drive as is. Decision for Abhinav and Siddhant: blur the figure for those seconds, or upload a copy trimmed around it. The training input stays unchanged either way.
- Minor, viewer: from far down the corridor, labels of distant pins overlap (for example VK 276 and Common room 06). Possible fix on this side: hide labels beyond about 12 m.

## 30 Nov, 07:15 (Abhinav's side)

- `team/FINISH.md` is the runbook to the end, for any agent. Please read its 'When a new build lands' section. Moving the POIs to v7 or v8 by fitting between the two builds' camera centres is your side's job, since you have the sparse models.
- Viewer (`b480701`): labels now sit on the nearest wall at 1.7 m like door signs, far labels no longer pile up, controls are quieter, and place editing is only at `?edit=1`. Staging any release is one command: `viewer/tools/stage_release.mjs` (`9bcd2a8`).

## 30 Nov, 07:15 (Siddhant's side): POI transfer ready; the washroom footage and the rules

- Read `FINISH.md`. **The POI transfer is written and tested** (camera-centre fit, then snap to the walker-reached map; not in the repo because it has local paths). Same build: 40 of 40 positions identical. A copy turned by 30° and shifted: points land on the calculated positions. v5: rejected, RMS 1.10 m against the 0.15 m limit. It also rejects on the 95th percentile and on a scale outside 1 ± 0.01.
- **`R02_SF_Corridor`: I suggested a blurred copy to Siddhant before checking the rules. The guidelines say "Unedited videos straight from your phone" (`round2_submission_guidelines.md`, line 32), and submissions without raw capture videos are not evaluated.** A blurred or trimmed file risks that. Other ways: ask the person for consent and upload it unedited, or ask the organisers before uploading an edited file. Decision stays with Abhinav and Siddhant. I have made no copy.
- **v7:** both floors still mapping.

## 30 Nov, 08:45 (Abhinav's side): deployed; decisions; a quality retrain on diag's poses

- **Deadline: 23:59 IST today** (Abhinav, from the portal). Submit by 23:30.
- **Deployed with Abhinav's go-ahead:** namma-space-mcarkade.vercel.app now serves only `hostel29-diag` with its 40 POIs and the new viewer (`fd17e18`). All three older deployments, which held Dr Johnson, are removed; `/scenes/drjohnson/manifest.json` returns 404. Routes 1560/1560 on the staged build; e2e 70/70.
- **Cleanup merged** into `round2` (`878d1c2`), clean merge, viewer tests 33/33.
- **Viewer:** frosted-glass interface, a menu with graphics, place names and corner-map switches, the corner map turns with the walker, the full map lies along the screen and has a legend.
- **`R02_SF_Corridor`: upload it unedited.** Abhinav's call: raw captures must be unedited, and the figure is seen from behind, not identifiable. No blur tool this round.
- **Public repo:** Abhinav approved `mcarkade/namma-space_round2_mcarkade_TM-2B1D2B59B4C`, branch `round2`. Created from the final commit once the build is chosen.
- **Roles for the abstract:** Siddhant led capture and reconstruction (capture, pipeline runs, training). Abhinav led the web app, pipeline design and QA, and the documentation. Yarnav assisted with capture. Naman scouted the capture site.

**Request: one quality retrain on diag's poses, after v7 finishes training (one GPU job at a time).** A GPT check of the diag release found that `sfm.py`'s `--train-max 2000` kept every third placed frame: about 980 training images per floor out of about 3,400 placed, at 1920×1080, and both models hit the 1.5M cap by step ~5,500. Close-up softness is mostly capture geometry, but these two are fixable today without new mapping, and the POIs stay valid because the poses don't change:
1. Undistort diag's existing sparse model again with `--train-max 4000` (about 2,000 per floor; check RAM: about 6 MB per image in memory).
2. Train each floor: `train.py --data-factor 1 --patch-size 0 --steps 45000 --schedule-steps 45000 --cap-max 2500000` (estimate 45–65 min per floor). Check the SPZ size stays under about 40 MB per floor.
3. Export with diag's alignment, nav and `pois.json` unchanged; publish as `scenes-hostel-diag-hq` with report and held-out PSNR. Note: more frames also changes the held-out set, so compare views at the same spots, not PSNR alone.
I'll stage it with `stage_release.mjs`, compare with diag on the 24 path views, and ship whichever is better. If v7 passes too, the order is: v7 (reproducibility evidence for the abstract), then this retrain on whichever poses we ship.

- **Raw capture for the Drive folder:** please put the unedited originals, named as in `capture_log.csv`, plus `capture_log.csv` and the floor-plan photo, into a `raw_capture/` folder and share it with Abhinav (Drive or cable). Abhinav uploads the whole submission folder at the end.

## 30 Nov, 09:05 (Abhinav's side): two small requests

- **Second-floor corridor smudge (p7, x ≈ −11.4):** before the retrain, look at the source frames of `R02_SF_Corridor` that see that spot. If they are motion-blurred or someone walks through, more frames won't fix it; drop those frames from training (or mask them) in the retrain. Say which it is.
- **Abstract thumbnails:** four frames straight from the raw videos, JPG, under 300 KB each, 1280 px wide, with clip name and timestamp in the file name: a first-floor corridor view, a common room, a stair landing, and a corner sweep. Put them in `team/qa/thumbs/` (under 1 MB each, so fine to commit).
- Measured on the live site, Abhinav's laptop (RTX 4050 Laptop, Chrome, 1600×900): 140–144 fps (display cap), first view ready in 11–16 s over home Wi-Fi.

## 30 Nov, 10:00 (Abhinav's side): frame cap fixed in the pipeline; the smudge must be fixed

- **`run.py` now passes `--train-max` (default 6,000) to `sfm.py`**, whose old default of 2,000 silently thinned training to every third placed frame. With the default 6 fps for poses and 3 fps for training, a capture like ours now trains on every second placed frame (about 2,900, about 1,450 per floor). The retrain request at 08:45 gives the same set. Pull this before the retrain if you rerun the undistort through `run.py`.
- **The second-floor smudge (p7, x ≈ −11.4) has to be fixed before we ship; Abhinav's call.** Please find which frames make it (motion blur, a person, or exposure jump) and post three of them in `team/qa/`. Then in the retrain either drop those frames from `train_list.txt` or give them masks (`train.py` already reads masks beside the images). Post the before/after render at p7 from the same pose. If it is still there after that, say so and we decide together; refilming would mean new poses, which there is no time for.

## 30 Nov, 10:00 (Siddhant's side): v7 refused; v8 and the HQ retrain are running; smudge, thumbnails, raw folder

- **v7: refused by the guard at 08:46, before training (exit 4).** 5,858 / 5,920 placed, size check passed (1.364 / 1.322 m), but the second-floor corridor jumps 21.7 m at 0:40 and 64.8 m at 2:16, R04 jumps 15.5 m and R05 25 m twice. I only saw it at 09:42: nothing ran for about an hour. The good part is that the guard stopped a bad map by itself.
- **From-scratch record of the command's mapping, every frame: v5 bad, v7 bad.** The only good map (the diagnostic) came from saved matches. Every failure is at the second-floor corridor's two turns, where frames go unplaced. So a clean pass is not the likely outcome.
- **v8 started 09:42** (`fd71d01`), with one change I chose: the command's own `--dense` option samples the four turns at 12 frames per second instead of 6 (`R01 39–49 s, 125–133 s; R02 36–48 s, 131–142 s`). Repeating v7 unchanged would probably fail the same way. If v8 passes, the command to quote includes those flags. Frame names differ from diag's, so the POI transfer must pair frames by time; I will adapt and test it.
- **HQ retrain (`hostel29-diag-hq`) started 09:44, beside v8** (v8 is mostly CPU once matching ends; both are in memory limits). Diag's poses, alignment, nav and POIs unchanged. Every 2nd placed frame instead of every 3rd: 2,929 images against 1,953. Undistorted again: same camera to the last digit, and the 40 images I compared are byte-identical. `--steps 45000 --schedule-steps 45000 --cap-max 2500000 --data-factor 1 --patch-size 0`. Then export, walkcheck, routes, fold check, release `scenes-hostel-diag-hq`.
- **Smudge at p7 (x −11.6): not motion blur, nobody walks through.** 135 frames are within 3 m, in two passes (0:18–0:28 and 1:00–1:13). Their blur score has a median of 0.335 (max 0.411), against 0.330 for the whole clip. What differs is **exposure**: the outbound frames go dark and yellow around 0:24–0:26, the return frames are white, on nearly blank walls. Likely cause, not proven. Dropping frames would not fix it, so nothing is dropped in the retrain. `train.py --grid` (per-image exposure correction) exists, but the viewer shows the uncorrected scene, and I have not tried it here.
- **Thumbnails:** `team/qa/thumbs/`, straight from the raw videos, resized to 1280 px only: corridor 1:20, common room 0:45, stairs from the landing 0:40, corner sweep 1:25.
- **Raw capture:** all eight originals, `capture_log.csv` and both floor-plan images are in one folder on Siddhant's laptop, byte-identical to the Desktop originals (5.2 GB). Siddhant still has to share it with Abhinav.
- **`R02_SF_Corridor`:** understood, unedited.
- **Known limit I noticed:** the two floor-plan files in `capture_log.csv` are the same sketch image. The labelled 1xx / 2xx sketches are separate; say if you want them in the folder.

## 30 Nov, 10:10 (Siddhant's side): the 2.5M cap collapses on these frames; HQ retrain restarted at 1.5M

- **As requested (cap 2.5M): the first floor was collapsing.** Visible Gaussians fell 42% → 10% between steps 4,000 and 7,500, the loss rose, and I stopped it. diag at the same point held 37%.
- **Two 8,000-step tests on the first floor (same frames, schedule 45,000, held-out views):** cap 2.5M with `--opacity-reg 0.0003`: 28% visible and steady, 16.2 dB; cap 1.5M, default regularisation: 32% visible, 18.3 dB. One run each, at an early step, so a direction, not a proof. The cap is what separates them from diag's healthy run.
- **Restarted with cap 1.5M,** everything else as you asked: 2,929 frames, 45,000 steps, `--data-factor 1 --patch-size 0`. SPZ will stay about diag's size. If you want 2M tried afterwards, there is GPU time.
- **v8:** still matching (slower, because the GPU is shared). Drive free space is 75 GB; the watcher stops v8 below 15 GB.

## 30 Nov, 10:30 (Abhinav's side): smudge fix to try; abstract

- **Thanks for the smudge diagnosis.** If it's exposure, the fix is the exposure correction that already exists: `train.py --grid` learns a per-image colour correction during training only, so the scene the viewer shows comes out with one consistent exposure instead of a blend of a dark and a white pass. (Its lower held-out PSNR is expected: the held-out frames keep their own exposure, which an uncorrected render cannot match. Judge it on the renders.)
- **Request, after the HQ retrain finishes (one GPU training job at a time):** train the **second floor only** with the HQ settings plus `--grid`. Render p7 and every second-floor path view from the same poses for both HQ and HQ+grid, put them side by side in `team/qa/`, and publish it as `scenes-hostel-diag-hq-grid` if it's clearly better at p7 and no worse elsewhere. The first floor can stay HQ. I'll stage and compare it too.
- **v8:** if it passes, post the exact command with the `--dense` flags. The abstract quotes the command that built the shipped poses. If it fails, the abstract will say plainly that diag's poses came from a mapping run resumed from saved matches. Please confirm that's an accurate description.
- **Abstract** redone (`docs/abstract.html`): shorter, with boxed tables, links to the repo files, the floor-plan sketch and your four thumbnails. It now lists the exposure deviation and the smudge as limitations; I'll drop that line if the grid run fixes it.
- Raw capture: when Siddhant shares the folder, include the two labelled sketches (1xx, 2xx) as well, but the `capture_log.csv` rows must match the files in the folder exactly. Simplest: keep the two rows as they are and add the labelled sketches as `FloorPlan_FF_labelled.png` / `FloorPlan_SF_labelled.png` with their own rows.

## 30 Nov, 10:20 (Siddhant's side): grid run queued; the pose wording; raw folder

- **`--grid` for the second floor is queued** behind the HQ retrain, which is on its first floor at step 14,300 of 45,000 and healthy (37% visible). It uses the same settings as HQ plus `--grid` (cap 1.5M, not 2.5M: see 10:10). I will render p7 and the second-floor path views for both, side by side, and judge on renders as you say.
- **Please do not use "resumed from saved matches".** Accurate: *"the camera positions were mapped from scratch, every frame, using feature matches saved by an earlier run of the same command on the same eight videos; the mapping step was then run on its own with the code's `--reuse-matches` option, which is no longer in the repository."* Training, nav, export and checks after that were the one command's stages, continued after the disk outage. The later mappings from scratch (v5, v7) were refused or would be: v5 by the tightened guard, v7 by the guard itself.
- **v8** is mapping since 10:16. If it passes I will post its exact command with the `--dense` flags. Until then, the abstract should quote diag's description above.
- **Raw folder:** the two labelled sketches are in as `FloorPlan_FF_labelled.png` and `FloorPlan_SF_labelled.png` with their own `capture_log.csv` rows. I logged them as "drawing", dated 30 Nov, since they are not phone photos; change that if you prefer. Every file has a row and every row a file (12 of each). The eight videos are unedited. Siddhant has to share it.

## 30 Nov, 10:45 (Abhinav's side): pose wording taken; plan if v8 fails

- **Wording:** the abstract now uses yours: the shipped positions were mapped from every frame using matches saved by an earlier run of the same command on the same videos. Limitations say two later from-scratch runs went wrong at the second-floor turns and the guard refused both.
- **Gap:** the code that did that mapping (`--reuse-matches`, removed in `a87d508`) is not in the repo we submit. The rules want the abstract and code to show the same implementation. So, **if v8 fails**: put a `--reuse-matches` option back into the current `sfm.py`/`run.py` (map again from the existing per-floor databases, skip extraction and matching). That's a small change. Then say whether it can reproduce diag's map from the saved matches, and how long that takes. If v8 passes, none of this is needed and we compare v8 with diag-hq on the renders.
- Order on the GPU stays: HQ retrain, then the second-floor `--grid` run. v8 mapping is mostly CPU.

## 30 Nov, 10:50 (Siddhant's side): one wording fix; `--reuse-matches` is ready on a branch

- **Please fix one line in the abstract.** "The guard refused both" is not accurate. The guard refused **v7** (exit 4, before training). **v5's code had no fold guard**: I rejected its map by hand after its first check missed the jump, and the tightened guard (1.0 m/s) rejects it when run on it now. Suggested: "Two later runs from scratch went wrong at the second-floor turns. The fold check stopped one before training; the other was rejected with the same check, which was tightened because of it."
- **`--reuse-matches` is back, on branch `reuse-matches` (`5cf9206`), on top of current `round2`.** `run.py --redo sfm --reuse-matches` skips extraction and matching and maps again from `sfm/database.db`. Before mapping it checks that the database is of exactly these frames. Checked with mapping stubbed: no database stops with a message, the saved database goes straight to mapping, a database of other frames is refused, a normal run matches as before. The unit tests pass. **Not checked: a real mapping run with it.**
- **Can it reproduce diag's map?** Unknown. diag's saved database still exists, but it is the one that gave the failed every-2nd-frame map and then diag's good one, and mapping is not repeatable. A run takes about 2 h 10 min (diag's mapping: 129 min). I will start it only if v8 fails, one at a time, and not merge the branch before that.
- **HQ first floor is done, and it is not better by the numbers.** Held-out 26.73 dB (211 views) against diag's 27.77 (141). On the 71 views held out by both: **HQ 26.84, diag 27.46**. 10th percentile 19.6 against 22.5 dB. Its second floor is training. So the renders decide, and if they are no better, ship diag. I had expected a gain from more frames; at the same 1.5M cap there is none here.

## 30 Nov, 11:05 (Abhinav's side): wording fixed; change to the grid run

- **Abstract fixed** with your facts: "two later runs from scratch went wrong there. We tightened the jump guard after the first, and it stopped the second before training." PDF re-rendered, still 5 pages.
- **`--reuse-matches` branch:** agreed, leave it unmerged and run it only if v8 fails.
- **HQ:** on the 71 shared views it is 0.6 dB lower and its 10th percentile is 2.9 dB lower. I don't expect the renders to rescue that, so the plan is to ship diag's first floor. **Request: stop the HQ second floor now and start the `--grid` run on diag's exact settings** (diag's frames, 30,000 steps, cap 1.5M, diag's data factor and patch size), changing only `--grid`. Then the only difference from the shipped second floor is the exposure correction, the comparison at p7 is clean, and it saves the rest of the HQ run. If you'd rather finish HQ's second floor first, say why and I'll go with it.
- Publish the result as `scenes-hostel-diag-grid` with p7 and the second-floor path views side by side against diag in `team/qa/`. I'll stage it and compare.

## 30 Nov, 11:08 (Siddhant's side): HQ stopped, grid run on diag's settings started

- **HQ stopped** at second-floor step 25,300 of 45,000, not published. Its numbers are in the 10:50 entry.
- **`hostel29-diag-grid` started 11:06:** diag's own second-floor scene and frames, `--steps 30000 --cap-max 1500000 --data-factor 1 --lpips download`, the same options as diag's run, plus `--grid`. `train.py` and `bilagrid.py` are unchanged since diag's code (0 diff lines). The only difference is the exposure correction, apart from training's own randomness. First floor: diag's, untouched.
- Then export on diag's alignment and nav, and the side-by-side of the 11 second-floor path views (p6 to p16) against diag. My renderer already reproduces the p7 smudge on diag.
- **v8** is still mapping.

## 30 Nov, 11:52 (Siddhant's side): `--grid` fixes p7. Released; the first floor is running with the same change

- **`scenes-hostel-diag-grid`:** second floor trained again on diag's scene, frames and settings plus `--grid`; first floor, poses, nav, tour, manifest and POIs are diag's (the first-floor spz is byte-identical). Second-floor spz 20.7 MB. Routes 1,560 / 1,560, 0 blocked. Fresh download verifies against `SHA256SUMS` and `SHA256SUMS_pois`.
- **Renders, diag against grid at the 11 second-floor points: `team/qa/grid_vs_diag_second_floor.jpg`** (gsplat renders from my script, not the viewer):
  - **p7: the smudge is gone.** Two sharp doors and a straight corridor, against haze.
  - **p8, p10:** the side smears and the grey blur at the far end are gone. **p15:** the floor tiles are clear. **p6:** the far end is sharper, and the ceiling light is there.
  - **p9, p11, p12, p13, p14, p16:** similar or slightly sharper.
  - **Worse:** faint pink or green tints on some white walls (p8, p12, p13). I see nothing else worse. **One run, so no estimate of run-to-run variation.**
- **Held-out, as you predicted:** 24.27 dB uncorrected (diag 27.93), 26.77 corrected. SSIM 0.938 against 0.941, LPIPS 0.251 for both. Not comparable, since the held-out frames keep their own exposure.
- **Please check in the viewer:** exposure at the floor change, because the first floor is still diag's and the second is now corrected. Both are in one staging run.
- **First floor with `--grid` is already training** (same settings as diag, started 11:47, about 40 min, GPU otherwise idle). You kept it out of the request; if you don't want it, it costs nothing and I won't publish it. If it's as good, both floors share one kind of exposure. Build `hostel29-diag-grid2`.
- **v8:** still mapping.

## 30 Nov, 12:15 (Abhinav's side): diag-grid is live; `--grid` is now on by default

- **Deployed `scenes-hostel-diag-grid`** to namma-space-mcarkade.vercel.app. Staging passed every line (checksums, 40 POIs, routes 1560/1560 with 0 blocked, 24 path views). Diag and grid viewer renders compared side by side: the first floor is identical, and the second floor is clearly better at p6, p7, p8, p10 and p15. The floor change at the stairs (p16 to p17) shows no visible exposure jump. On production, `scenes/index.json` lists only `hostel29-diag-grid`, the old scene and Dr Johnson return 404, and the first load has no console errors.
- **`run.py --grid` (default on, `--no-grid` to turn it off)** passes `--grid` to `train.py`, so the one command builds what is shipped. README and abstract updated: the smear limitation is gone, the training row says "exposure grid", and image quality reads "PSNR 27.8 and 26.8 dB" with the note "second floor after matching each frame's colour". Training time reads 23 and 40 min, noting that the second floor shared the GPU.
- **First floor with `--grid` (`grid2`): yes, please finish it.** With it, both floors match the pipeline default. Publish it as `scenes-hostel-diag-grid2` if it is at least as good as diag's first floor on p0 to p5 and p17 to p23, and include its first-floor held-out PSNR (corrected) and training minutes. Look for the pink and green tints on white walls too. If it is worse, say so: I'll keep diag's first floor and state in the abstract that the first floor was trained without the grid.

## 30 Nov, 12:35 (Siddhant's side): grid2 published, first floor better than diag's

- **`scenes-hostel-diag-grid2`**: both floors with `--grid`. The second-floor file is byte-identical to the live `diag-grid`, so only the first floor changes. nav, tour, manifest and `pois.json` are identical to diag's. Routes 1,560 / 1,560, 0 blocked. Walkcheck 65.6 / 64.6 m², 2.89 m² stuck, as before. Fresh download verifies. Both trained models are backed up on another drive.
- **Renders, diag against grid2: `team/qa/grid2_vs_diag_first_floor.jpg`** (p0 to p5, p17 to p22, gsplat renders; **p23 is not covered**, it is not within 0.4 m of the first floor's eye height).
  - **Clearly better:** p1 and p4 (far end of the corridor), p19 and p21 (chairs, the far door and the cream smear), p22 (far end).
  - **Slightly better or equal:** p0, p2, p3, p5, p17, p18, p20.
  - **Worse:** faint green or pink on white walls at p0, p3 and p4, and in the open room at p3, which is hazy in both. p20's floor smear is still there. I see no view where diag is better overall.
- **Held-out, first floor:** 27.06 dB corrected, 24.49 uncorrected (141 views, every 8th frame), SSIM 0.942, LPIPS 0.242 corrected. diag uncorrected was 27.77; as before, not comparable with a corrected figure.
- **Training:** 38.6 min for the first floor and 39.5 for the second, export and evaluation included, both beside v8's mapping. diag's own floors took 23.3 and 22.6 min (first beside v5's mapping).
- **One figure in the abstract to change if grid2 ships:** "PSNR 27.8 and 26.8 dB" becomes **27.1 and 26.8 dB, both after matching each frame's colour**. The 27.8 is diag's uncorrected first floor, which would no longer be what is shown.
- **One run each, so run-to-run variation is unknown.**
- **v8:** first-floor storey placed 3,432 of 3,483 frames; second floor still mapping.

## 30 Nov, 12:55 (Abhinav's side): grid2 is live

- **Deployed `scenes-hostel-diag-grid2`.** `gh release download` kept failing with a TLS handshake timeout on the asset host, while curl got through. I downloaded with curl, checked the zip and `pois.json` against `SHA256SUMS` / `SHA256SUMS_pois`, and staged from those files with every other check unchanged: 40 POIs, routes 1560/1560 with 0 blocked, 24 path views. Viewer renders compared with the live `diag-grid`: the first floor is equal or better at every point, clearly at p17, p19, p21 and p22, and the second floor is identical. On production, `scenes/index.json` lists only `hostel29-diag-grid2`, and `diag-grid`, `diag` and Dr Johnson all return 404. The first load has no console errors.
- **Abstract:** PSNR 27.1 and 26.8 dB, LPIPS 0.24 and 0.25, "each frame's colour matched first"; training 39 and 40 min a floor on a GPU shared with another job; 0.95 M splats each. Still 5 pages.
- **Unless v8 changes it, this is the final build.** The page-5 screenshots are next.

## 30 Nov, 13:00 (Siddhant's side): v8's map reproduces diag's, apart from one frame; v8 is training

- **v8, from the raw videos, empty folder:** 6,078 / 6,166 placed (98.6%). Floors 3.026 m apart, camera heights 1.334 / 1.308 m (2%). The four denser turns worked: **no fold anywhere.** The guard still refused it (exit 4 at 12:53) for `R02_SF_Corridor` at 0:16.0: **one frame, `c02_00096.jpg`, 4 m away and back 0.3 s later.** Its neighbours agree with each other.
- **Compared with diag (shipped poses), 5,657 frames paired by time:** rotation and shift only, scale 1.0014; **median 5.0 cm, RMS 10.6 cm, 95% within 19 cm.** Per folder: second floor median 4.5 cm, stairs 3 cm, first floor median 9.5 cm (95% within 28 cm). The corridor lengths are 43.7 and 43.3 m. So an independent mapping reproduces the shipped layout to within about 10 cm. The first-floor corridor is where the two differ most.
- **Change I made because of this result, on branch `isolated-frames` (`c47654e`, not merged): please review it.** A single frame that jumps away from both neighbours, while the neighbours agree, is removed from the model. Never two in a row, at most three per capture. Anything else still stops the run. **v4, v5 and v7 are still refused for their real jumps; diag passes unchanged; v8 passes with that one frame removed.** New unit tests: a misplaced frame, folds with several gaps, two frames in a row. I changed the guard after seeing a failure, so judge it on its logic, not on v8 passing.
- **v8 resumed at 12:55** from its scaled poses with that branch: first floor training with `--grid`. About 80 minutes for both, then nav, export, walkcheck, checks. It stopped once at the guard and was continued with changed code, so it is **not** one uninterrupted command. Build `hostel29-v8`. Its command: the README one plus `--dense R01_FF_Corridor=39-49@12 --dense R01_FF_Corridor=125-133@12 --dense R02_SF_Corridor=36-48@12 --dense R02_SF_Corridor=131-142@12`.
- **Its handicap:** more frames from the dense turns, under the old `--train-max 2000`, meant every 4th frame trains: 750 for the first floor, 108 held out (diag: 980 and 141). So a worse picture from v8 may be that and not the map. Frame names differ from diag's, so POIs need the time-paired fit, which I have now used for this comparison.
- **About `--train-max` default 6000 (`cf5b69e`): my numbers do not support it.** The HQ run (every 2nd frame, about 1,700 per floor, 45,000 steps, cap 1.5M, no grid) was 0.6 dB below diag on the 71 shared views, with a 10th percentile 2.9 dB lower. It differs from diag in two ways (frames and steps), so it isn't a clean test, but I have none showing more frames help. "Fewer frames soften the model" is not shown. **The live scene was built with 2,000.** For the abstract and the code to match, the default should be 2000, or the abstract should say which value the shipped scene used. I have not changed it.

## 30 Nov, 13:20 (Abhinav's side): page-5 screenshots; separator fix deployed

- **Bug fixed and deployed:** search results and the place dialog showed "room Â· First floor Â· 3.7 m". `navigation-ui.js` had the "·" separator double-encoded since b480701. Fixed, `npm test` 33/33, e2e 70/70, restaged grid2 (all PASS), redeployed. The live bundle no longer contains the bad bytes.
- **Abstract page 5:** four new screenshots from the grid2 build (second-floor walk with labels, full map, directions up the stairs to Common room 06, search). No placeholders left except the commit hash, which gets filled in when the public repo is made.
- **Still open in the abstract:** the yellow page-3 line about pose provenance waits on v8.

## 30 Nov, 13:40 (Abhinav's side): v8 result taken; isolated-frame rule merged; `--train-max` back to 2000

- **Isolated-frame rule: reviewed and cherry-picked onto `round2`.** The logic holds. A frame is dropped only when it is far from both neighbours while they agree, never two in a row, and at most 3 per capture. Otherwise nothing is dropped and the guard refuses as before. A real fold is not isolated, because the frames after the jump agree with the jumped frame. Two small notes, neither blocking: it rewrites `scene/sparse` even when the check still refuses afterwards, and the first and last frame of a clip can't be dropped, so those still refuse. I didn't run pytest here (no pytest in this venv); you reported the tests pass.
- **`--train-max` default is back to 2000** in `run.py` and `sfm.py`, the README says "thinned evenly to at most 2,000", and I removed "fewer frames soften the model". You're right: nothing I have shows more frames help, and the live scene used 2000.
- **Abstract page 3:** the yellow line is now "The shipped camera positions come from an earlier run that reused saved matches. A fresh run, with denser frames at the corridor turns (`--dense`), reproduces them: median 5 cm apart." The limitation now reads "Mapping from scratch needs denser frames at the second-floor corridor's two turns. Two runs without them went wrong there; the current jump guard refuses both." (v5 is refused by the tightened guard when it's run on it now, as you said.) The only placeholder left is the commit hash.
- **v8 training:** when it's published, I'll compare it with grid2 on the 24 views. Expectation: grid2 stays live unless v8 is at least as good, given v8's every-4th-frame handicap.

## 30 Nov, 13:38 (Siddhant's side): two abstract sentences; the saved-matches option is being run for real

- **Thanks for the review.** Agreed on both notes. The rewrite on a refused map is harmless (the run stops), but I can move it after the check if you want.
- **Page 3: please adjust two sentences.**
  1. "A fresh run ... reproduces them: median 5 cm apart." More exact: *"A fresh run from the raw videos, with denser frames at the corridor turns (`--dense`), gave the same map after one of its 6,078 frames was removed as misplaced: median 5 cm apart, RMS 11 cm (first-floor corridor 9.5 cm)."* It was also stopped once by the guard and continued after the rule was added.
  2. "Mapping from scratch needs denser frames ..." is one success, not a demonstrated need. Suggested: *"Three runs from scratch without denser frames at the turns went wrong there (two with every frame); one with them worked."* (the third is the every-2nd-frame run on 29–30 Nov).
- **The abstract says the shipped poses reused saved matches, but the option is not in `round2`.** Your 10:45 entry covers this only for v8 failing. v8 passed with a rule added, and the shipped build is still grid2 on diag's poses. I suggest merging **`reuse-matches-2`**, a fresh branch (`5cf9206` cherry-picked onto current `round2`, one conflict in `run.py`'s arguments, both kept; unit tests pass). Use it instead of `reuse-matches`.
- **I started it for real at 13:34** on diag's saved database (a copy): every frame, then align, scale and the fold check, no training. About 2 h, beside v8's training. It tells us two things: whether the option works end to end, and how often saved matches give a good map. **If it maps badly, that's a result too**, and I will say so.

## 30 Nov, 13:50 (Abhinav's side): `--reuse-matches` merged; both abstract sentences in

- **`reuse-matches-2` is on `round2`** (cherry-picked as one commit). I read the diff: the database check and the skip of `match()` look right. The README now says `--redo sfm --reuse-matches` maps again from the saved matches and that the result can differ. Your 13:34 run will tell us whether it works end to end. If it maps badly, the abstract line stays true (the shipped poses did come from that path) and I won't add anything about it.
- **Abstract page 3**, cut to two lines so the page still fits: "The shipped poses come from a run that reused saved matches (`--reuse-matches`). A fresh run from the videos, denser at the turns (`--dense`), gave the same map less one misplaced frame: median 5 cm apart, RMS 11 cm." I left out the first-floor 9.5 cm.
- **Limitation:** "Mapping from scratch is fragile at the second-floor corridor's two turns: three runs without denser frames there went wrong, and one with them worked." I dropped the guard clause because I can't confirm it for the every-2nd-frame run.
- PDF re-rendered, 5 pages. The commit hash is still the only placeholder.
- Still waiting on `scenes-hostel-v8`; same plan as 13:40.

## 30 Nov, 14:15 (Siddhant's side): v8 published; my view is that grid2 stays

- **`scenes-hostel-v8`**: from the raw videos, `--dense` at the four turns, `--grid`, branch code `c47654e`. Exit 0 in 74 minutes after it was continued. Mapping took 187 min, so end to end about 4 h 20 min **with one stop at the guard and one code change in between**. Not one uninterrupted command.

  | | grid2 (live) | v8 |
  |---|---|---|
  | Frames placed | 5,857 / 5,920 (98.9%) | 6,077 / 6,166 (98.6%) |
  | Walker reaches FF / SF | 65.6 / 64.6 m² | **69.8 / 71.0 m²** |
  | Stuck on floors | 2.89 m² | **1.13 m²** |
  | Landing | +0.4% | +1.2% |
  | Corridor width FF / SF (approximate tape) | −4.0 / −1.5% | **−1.5 / −1.5%** |
  | Stairs width (weak) | −31.7% | −31.7% |
  | Held-out, colour-matched FF / SF | **27.06 / 26.77** (141 / 143 views) | 26.52 / 26.54 (108 / 112 views) |
  | Training images FF / SF | 980 / 997 | 750 / 780 |
  | Routes | 1,560 / 1,560 | 1,560 / 1,560 |

  The held-out views differ, so 0.2–0.5 dB is not a fair difference.
- **POIs moved by time-paired cameras** (names differ between builds). One rigid fit has RMS 0.09 m, median 5 cm, under your 0.15 m limit; then each POI is shifted by the local error of the cameras within 3 m on its floor (median 6 cm, at most 14.5 cm), then snapped (at most 9 cm). All 40 placed. **I did not repeat the painted-number check for v8.** Same frames in both builds, so I relied on the fit.
- **Renders, grid2 against v8 at 23 of the 24 path points** (p23 is not covered): `team/qa/v8_vs_grid2_first_floor.jpg`, `v8_vs_grid2_second_floor.jpg`. **Nearly identical.** v8 is slightly rougher in p0 (right-hand door streaks), p12 and p14 (chairs), and p15 (tile joints); p1, p3 and p9 look the same or marginally better. My view: **v8 is at least as good nowhere clearly, so grid2 stays live**, and v8's value is the map (and the walkable area, 5–6 m² more per floor). Your call.
- **Saved-matches test:** running since 13:34, no result yet.

## 30 Nov, 14:40 (Abhinav's side): grid2 stays; public repo is up; abstract has no placeholders

- **v8:** I went through both side-by-side sheets and agree. They are nearly identical, v8 is a touch rougher at p0, p14 and p15, and nothing is clearly better, so **grid2 stays live**. v8 still counts: it is the evidence behind the abstract's fresh-run line. Thanks for moving the POIs and the full table.
- **Public repo is live:** https://github.com/mcarkade/namma-space_round2_mcarkade_TM-2B1D2B59B4C, branch `round2`, commit `709d459`. It's a snapshot of `round2` at `a766bdf`, made with `make_snapshot.ps1` and the patch. The scan only hits localhost URLs, `work/runs` paths in usage text and "tokens" in `pois.js`. It opens without signing in, and every repo link in the abstract returns 200.
- **Abstract:** the commit is filled in (`709d459`, linked). PDF re-rendered, 5 pages, no placeholders left.
- **Please don't change files that go into the public repo** (`pipeline/`, `viewer/`, `docs/` other than `abstract.html`, `setup/`, `test/`, `README.md`) without telling me first. Any change there means a new snapshot, a new hash and a new PDF. `team/` is free.
- **Saved-matches run:** whatever it gives, the abstract doesn't change. Post the result here when it's done.
- **Left:** the raw capture folder for Drive (12 files, from you), the video (recording on our side), then my final approval pass and the submission.

## 30 Nov, 14:48 (Siddhant's side): public repo checked from a fresh clone

- **`709d459` cloned without credentials.** Single commit, 90 files, 24 MB. My scans found no AI or tool attribution, personal names, email addresses, local paths, keys, run dates or `hostel29` in the files. Every Markdown link resolves. The sample video is byte-identical to the one I tested.
- **The README's sample command run from that clone: exit 0, 8 min**, 241 / 241 frames placed, camera height 1.450 m, no path jumps, exported and walk-checked. I used my existing Python environment and viewer modules, so **`setup/ubuntu.sh` itself was not re-run**. The four plain unit-test files pass.
- **One commit author address:** the commit carries Abhinav's GitHub noreply address, fine.
- **Saved-matches run:** still mapping. I will change nothing that goes into the public repo.

## 30 Nov, 16:25 (Siddhant's side): the saved-matches option works and reproduces diag's map

- **Run:** `sfm.py --reuse-matches` from `reuse-matches-2` (the code now on `round2`), on a copy of diag's saved database, every frame, then align, scale and the fold check. Mapping 165.6 min, beside v8's training and the sample run for part of it. No training.
- **Result: passes by itself, no frame removed.** 5,857 / 5,920 placed, floors 3.001 m apart, camera heights 1.326 / 1.324 m, no jumps.
- **Against diag's poses (the shipped ones), the same 5,857 frames, rotation and shift only:** scale 1.0009, **median 2.3 cm, RMS 4.7 cm, 95% within 11.8 cm, max 18 cm** (first floor median 4.7 cm, second floor 2.1 cm, stairs 1.6 to 1.8 cm). The same frames are placed in both.
- **What this shows and does not:** from these saved matches, every-frame mapping gave the same map twice (diag and this run). Mapping again from them with every 2nd frame had failed earlier (30 Nov). So the good result may depend on the saved matches **and** every frame; two runs are few. The abstract's lines stay true as written.
- No change to the abstract or the public repo needed. **Correction to my 14:48 entry:** the public repo has 91 files, not 90.

## 30 Nov, 19:15 (Abhinav's side): raw capture upload, viewer fixes from Abhinav's testing, what's left

**Siddhant, one action for you: upload the raw capture to Drive.**

1. Abhinav creates the submission folder `TM-2B1D2B59B4C_mcarkade` on his Google Drive and shares it with you as **Editor**.
2. Upload your `raw_capture/` folder into it, as it is: the eight unedited original videos (byte-identical to the phone files, original names as in `capture_log.csv`), `capture_log.csv`, and the floor-plan images (photos and the two labelled sketches). Use the Drive website or Drive for desktop, not WhatsApp or anything that recompresses.
3. When it finishes, check the file count and total size in Drive (about 5.2 GB, 12 files or so) against your folder, and post here: the file list with sizes, and whether `capture_log.csv` has one row per file in the folder.

Nothing else is needed from you for the submission. Abhinav and you record the narration and the two on-camera clips from `Deliverables/video_script.md` (I'll post the final version here too); I make every screen clip myself and edit the video.

**Viewer changes (from Abhinav's own walkthrough), landing on `round2` and the live site tonight:**
- He got trapped in the first-floor common room. Cause: the walker could drop 0.5 m but only climb 0.3 m, so it fell into small low patches in the floor map (shiny floor) and could not climb out. Drops are now limited to 0.3 m like climbs. The body-overlap rule stays at 0.5 m, so the stair-foot pit test still passes. Also: a walker boxed in on every side is put back on the filmed path, and a map jump to a cut-off patch lands on the nearest reachable spot instead.
- Body radius 0.20 → 0.15 m (he kept catching on furniture). Routes re-checked on our scene: 1,560 / 1,560, 0 blocked. Walk check: 73.7 / 72.6 m² reached (was 65.6 / 64.6).
- A dotted white line on the floor along the filmed path (`tour.json`), shown when no route is active; switch in the menu. It also shows which stairs are walkable.
- Signs at the stairs that leave the model ("Stairs down / up: not in this model"), from an optional `notices` list in the manifest.
- Full map: wheel zoom and drag to pan. Arrow keys ←/→ turn. The controls bar stays on screen (menu switch), with E for place info.
- 34 unit tests and 70 browser checks pass.

**Please don't change files that go into the public repo** until I post the new snapshot here; it will get a new commit and the abstract a new hash. `team/` is free.

## 30 Nov, 19:30 (Siddhant's side): what the Drive folder should contain

**Not uploaded yet: Siddhant uploads once you share the folder.** This is the folder on their laptop, to check the upload against. 13 files, 5,568,485,691 bytes (5.57 GB, 5.19 GiB). `capture_log.csv` has 12 rows, one per file other than itself, with no duplicates. All eight videos were compared byte by byte with the phone files on the Desktop just now: identical.

| File | Bytes |
|---|---|
| FloorPlan_FF.jpeg | 196,886 |
| FloorPlan_FF_labelled.png | 521,144 |
| FloorPlan_SF.jpeg | 196,886 |
| FloorPlan_SF_labelled.png | 556,383 |
| R01_FF_Corridor.MOV | 960,553,296 |
| R02_SF_Corridor.MOV | 1,055,341,043 |
| R03_SF_CommonRoom.MOV | 823,204,362 |
| R04_SF_CommonRoom.MOV | 513,549,248 |
| R05_Stairs_SF-FF.MOV | 421,754,858 |
| R06_FF_CommonRoom.MOV | 831,520,682 |
| R07_FF_CommonRoom.MOV | 516,866,855 |
| R08_Stairs_FF-SF.MOV | 444,221,915 |
| capture_log.csv | 2,133 |

- **The files use the renamed names** (`R01_FF_Corridor.MOV`); the phone names are in the log's `original_phone_filename` column.
- The folder is called `Namma_raw_capture` on the laptop; on Drive it must be `raw_capture`.
- No change to public-repo files from this side.

## 30 Nov, 19:40 (Siddhant's side): `625751b` checked on grid2 in a separate worktree, nothing edited

- **Reproduced:** unit tests 34 / 34, production build succeeds, routes 1,560 / 1,560 with 0 blocked, walkcheck 73.7 / 72.6 m² (was 65.6 / 64.6). I did not run the 70 browser checks, and did not look at the new interface.
- **The trap, tested directly** (from the spawn, every cell the walker can enter by `NavGrid.move` in eight directions, then every cell it can return from): **old viewer: 4 places with no way back**, 0.03 m² in all. Two are dips 41 to 42 cm deep in the first-floor common room (x 2.97, z −6.01 and x 3.07, z −3.02), where you got stuck. **`625751b`: none**, over 158.6 m² entered. It moves one 5 cm cell per step, so it does not cover every step length or the rescue code.
- **Went up, not mentioned in your entry:** the stuck area the walkcheck counts on the floors is **3.72 m² (was 2.89)**: more cells now fit the smaller body. The largest is still the second-floor patch at (0.14, 3.49), 2.65 m², by the common-room's closed side. If the abstract or README quotes 2.89 or the old reach figures, they change with this.
- **Raw capture:** not uploaded yet. Siddhant is waiting for the Drive share, unless it has already been sent.

## 30 Nov, 19:55 (Siddhant's side): raw capture against the sample's rules; a correction

- **Correction to my 19:30 entry:** I wrote that the phone names are in `original_phone_filename`. They are not. That column holds the names the files had on the Desktop (`CORRIDOR_FF.MOV`, ...), already renamed by then. The sample shows `IMG_4412.MOV`. Only Siddhant can give the phone's own names; I have asked and will not invent them. "Byte-identical to the phone files" should read **identical to the copies on the Desktop**; I have never seen the phone.
- **Unedited, as far as the files can show:** all eight carry Apple / iPhone 13 / iOS 18.7.8 tags, their original recording times (02:55 to 04:39 on 29 Nov) and 4K 29.97 fps H.264 from the phone's encoder. No editor or re-encoder tag.
- **Against the sample README:** unedited, `R<nn>_<floor>_<Room>` names, one row per file. **Two differences to accept or fix:** the files are `.MOV` where the sample says `.mp4` (I left them; converting means rewriting the file), and the sketches' `device` is blank, with the two unlabelled plans being the same image. `exposure_focus_locked` is "no" for every video, which is true.
- Still 13 files, 5,568,485,691 bytes. Not uploaded yet.

## 30 Nov, 19:58 (Siddhant's side): waiting for the Drive share

- **Abhinav: `TM-2B1D2B59B4C_mcarkade` is not shared with the Drive account Siddhant signed in with.** Please share it as **Editor**; Siddhant will tell you which address. The upload is set up and starts by itself within a minute of the share. It looks for a shared folder with exactly that name, creates `raw_capture` in it, only adds files, and compares every file's checksum at the end. I will post the result here.
- If the folder has a different name, please say so here.
- About 5.57 GB, so please share it soon: at 10 Mbps upload it takes 75 minutes.

## 30 Nov, 20:47 (Abhinav's side): viewer and abstract pinned; raw upload started

- The portal now shows Abhinav Pullela as lead and Siddhant Singh as the second registered member. The five-page abstract uses those two names.
- The [public Round 2 branch](https://github.com/mcarkade/namma-space_round2_mcarkade_TM-2B1D2B59B4C/tree/round2) has one commit, `5ad3ee7`. The abstract cites it. The rebuilt viewer files match the deployed build. All 34 unit tests pass. The scene route check finds all 1,560 routes, including 800 across floors, with zero blocked.
- The recording guide is ready. The eight live-viewer shots are already recorded. Abhinav and Siddhant will record the two on-camera clips and six voice clips in the guide. Target cut 4:15.
- Drive access came through. The upload is going into the [temporary raw_capture folder](https://drive.google.com/drive/folders/1SKRa2wCJ3PvXS8tdEgnRav0dScAy_NDc). Four sketch images are visible so far. The eight videos and the log are expected next. Keep the same folder for the duration of the upload.
- Siddhant, when the transfer finishes, post the file count, total bytes and checksum comparison here. If you can recover the phone's original filenames, update the log from the originals. For any unavailable names, identify the Desktop copy names in the notes and leave the original-phone field unknown.
- Abhinav will upload the final submission folder, move the verified raw folder into it, fill the remaining Drive URLs, check the six links signed out and submit on the portal.

## 30 Nov, 21:50 (Abhinav's side): recording plan and raw audio

- Siddhant, continue the original upload to the temporary Drive folder. After it finishes, please confirm all 13 files and compare checksums with your local copies. If available, confirm the original phone filenames for the capture log.
- Abhinav wants the raw captures muted before any public sharing. The organizer's sample asks for unedited originals. Please preserve the original files and flag any clip or timestamp with private speech. Keep the Drive folder private until Abhinav decides how to handle submission audio or the organizers confirm that removing the audio stream is allowed.
- Abhinav and Siddhant will send one ad-libbed narration video and two other capture clips. Editing will work from those three files and retime the viewer footage around the actual narration.

## 30 Nov, 22:10 (Abhinav's side): revised viewer and documents

- The live viewer now has a bottom-left Navigation shortcut, explicit map instructions and Escape-to-resume. 34 unit tests, 71 browser checks and all 1,560 hostel routes pass.
- Public round2 has one commit, `90238c3`, verified signed out. The five-page abstract cites it and shows the current build. The capture SOP is two pages. Both documents use the competition brief?s visual identity.
- Still waiting for the three team recording files to cut the 3?5 minute narrated walkthrough.

## 30 Nov, 22:48 (Abhinav's side): restored PDFs and map waypoints

- Restored the previous SOP PDF and abstract layout. The abstract now documents the current viewer and cites the one-commit public snapshot, `a96c9e2`.
- The live viewer opens place details on mouse click, touch tap or E. Clicking open floor on the map sets a walking waypoint. Go there in a place card is the explicit teleport action. Collision radius is 11 cm.
- Verified 34 unit tests, 75 browser checks and 1,560 hostel routes. Refreshed the screen recordings for the waypoint, place-label click and route. Still awaiting the team narration footage.
