> Historical record. Use the [current plan](MASTER.md) for Round 3.

# Round 2 plan (rewritten 15 Nov 2026, schedule 24 Nov)

Team mcarkade. Qualified Round 1 (71 of 105 teams). Round 2 deadline 30 Nov; we submit 28 Nov. Results 7 Dec. Round 3 on site at IIT Bombay, 16-17 Dec.

## What Round 2 asks for

From the problem statement, the rules and the organizer feedback of 14 Nov. The detailed Round 2 guidelines have not reached us; reconcile this list when they do.

1. Our own capture only. Any public dataset means elimination. A real reconstruction, not hand-built or AI-made geometry.
2. Complete rooms, several rooms, more than one floor. Little blur, few floaters. A map.
3. Browser walkthrough, zero install, smooth with no navigation running.
4. POIs: tag rooms, zones and single items; clicking one shows its name.
5. Search for a room or item and jump to it.
6. Best walking path around real obstacles.
7. SOP covering device, settings, lighting, movement, angles, distance, sequence and corner coverage, repeatable by different people, with real capture examples and raw capture video.
8. Abstract and SOP in one document, at most 5 pages.
9. Demo video narrated in a team member's own voice (no AI voice): technical approach and walkthrough.
10. Every tool credited with its licence; all must allow commercial use. Cost analysis only if paid APIs are used (we use none).
11. Abstract, code, video and demo show the same implementation, with realistic claims.
12. Repository, video and demo open without login, tested in incognito.

Judging order stated by the organizers: reconstruction quality first; a simpler SOP wins only at equal quality; "large spaces, multiple floors and rooms"; no LiDAR is weighted up if quality is close.

## Where we stand

| Part | State |
|---|---|
| Pipeline | Works on a single level. On the hostel (two identical floors) the floors fold onto each other: held-out PSNR 16. |
| Per-floor builds | Floor A 23.27, floor B 25.96 at 30k steps, no collapse (Siddhant, 13 Nov). |
| Joined building | Floors 2.09 m apart; real value is probably about 3.1 m. Floor A's ceiling is cut. Scale never tape-checked. |
| Capture | 640 photos: corridors, two common rooms, stairs. No ordinary rooms. Not filmed. |
| Viewer | Walking, collisions, stairs, minimap, full map. No POIs, search or routes. |
| Live site | Still shows Dr Johnson, a public dataset. Must be replaced. |
| Docs | Abstract 4 pages and SOP 1 page, both built around Dr Johnson and too thin on SOP detail. |
| Video | No narration. |
| Sample data | `test/photos`: 56 photos of a classroom we captured. Already our own; keep. |

## 1. Reconstruction: one building, two floors, right heights

Method: solve the cameras once for the whole building, train one storey at a time, merge.

- Photos go in folders: `floor1/`, `stairs1-2/` (walked up), `floor2/`, `stairs2-1/` (walked down).
- Matching: all pairs inside a folder. A stairs folder joins a floor only at its own end: its first half is matched with the floor it starts on, its second half with the floor it ends on. Two stairs folders between the same floors are matched with each other. Floors are never matched with each other. This keeps identical corridors and identical landings apart.
- One model, so the floor-to-floor height comes from the stairs being solved with both floors, not from a fit afterwards.
- Training per storey (that storey's photos plus the stairs), 1.5M Gaussians each, 30k steps, in the shared frame. Merge with the existing cut under the upper floor and at the half-landing. This is what already scored 23.3 and 26.0, and it scales to three or more floors in Round 3.
- Ground truth: tape the corridor length and one door width; count the stair steps and measure one riser for floor-to-floor height.

Fallback if the joint model folds or its height is more than 5% off: per-floor models joined at the stairs (already working), with more stair photos. Last resort: two correct floors linked by a stair portal in the viewer and in routing, stated honestly in the abstract.

Spec for the laptop: `handoff/5090_floor_matching.md`.

## 2. Capture quality and the SOP

- Lens: 0.5x (floor B reached 26.0 with it). The lens test was cut for time.
- Floaters and blur: remove Gaussians that are huge, nearly transparent, or seen by too few cameras; clip to the walked area. Judge by 12 fixed viewpoints before and after, with held-out PSNR unchanged or better.
- SOP v2 (about 2 pages of the 5): device and lens; resolution, format, HDR and flash off; lights on, curtains fixed, no people; stance and phone height; step length and overlap; the two loops per room (level, tilted down) and corners; doorways shot from both sides; corridors both ways; stairs step by step in both directions; the fixed order (floor, stairs, floor, back); folder naming; the on-site check and what to retake. With photos of a good and a bad shot, a walked-path diagram and real numbers.
- Repeatability: a teammate who has never captured follows only the SOP on one room. Report both people's results side by side.
- Evidence (in the submission folder): all raw photos, and uncut clips of the capture being done. Shared within the team as release assets.

## 3. The Round 2 capture

The hostel: both floors, corridors, both common rooms, stairs in both directions, and at least two ordinary rooms per floor (more if access allows). About 1,000 photos.

- Capture on 19-20 Nov, filmed. Run the on-site check per folder before putting the phone away.
- Review 21 Nov. Retake weak parts 22-23 Nov (the team lives there, so retakes are cheap).
- Scene frozen 24 Nov.

Done when:

| Check | Target |
|---|---|
| Photos placed | at least 95% in every folder, one model |
| Storeys | 2; floor-to-floor within 5% of measured |
| Corridor length, door width | within 3% of tape |
| Held-out PSNR, each storey | at least 24, aiming for 26 |
| Training | 30k steps, no collapse |
| Walkable map | every doorway open, stairs connect, no false floors |
| Viewer | at least 30 fps at 1080p on a 6 GB laptop GPU; scene at most 80 MB; first view within 15 s |
| Look | no floaters or smeared walls along the standard walk (12 viewpoints) |

## 4. Viewer features

Built first on the synthetic two-floor test scene, so it needs neither the laptop nor Dr Johnson.

- Routes: A* over the layered 5 cm grid with the same step limits as walking, so stairs need no special case. Cells closer to a wall than the body radius are closed; cells near walls cost more, so the route runs down the middle. Straightened by line of sight. Drawn on the floor, the minimap and the full map, with distance, walking time and a "take the stairs to floor 2" cue. Re-routes when the visitor strays. Optional auto-walk.
- POIs: `pois.json` per scene (name, category, aliases, position, floor). Pins in the 3D view and on the maps; clicking one shows a card with "Go there" (jump) and "Directions" (route). Edit mode: add at the crosshair, rename, move, delete. Visitor edits are kept in the browser, with export and import. Paste a list of names to place later (Round 3 gives names on site).
- Search: `/` opens it. Matches names, aliases, categories and floors, tolerant of typos. Results show floor and distance; Enter routes.
- No server: the site stays static and zero-install.

Tests (`node --test` plus the existing browser run):
- a route never crosses a closed cell and never passes within body radius of a wall;
- floor 1 to floor 2 goes by the stairs; an unreachable target returns the nearest reachable point and says so;
- every shipped POI is reachable from spawn;
- search finds every POI by name, by alias and with one wrong letter; duplicate names on two floors are told apart;
- POI edits survive a reload, export and import;
- frame rate with a route drawn is no lower than without.

## 5. Remove Dr Johnson everywhere

Viewer scenes, README, abstract, PoC document, `reports/2026-11-01-drjohnson/`, video. Replace it on the live site with the per-floor hostel scenes as soon as they arrive (needs Abhinav's go-ahead), then with the final scene on 24 Nov.

## 6. Documents, video, submission

- One PDF, at most 5 pages: about 2 of SOP, 3 of architecture, results (measured against tape), limits, and credits.
- Credits table: every tool, version, licence, and that it allows commercial use, each checked against its own licence file. State that no paid API or cloud service is used, with GPU minutes per stage on the RTX 5090.
- PoC page with the live link. README rewritten around the hostel.
- Video, 3 to 5 minutes, recorded from the deployed site, narrated by a team member: the space and the goal; the capture as filmed; the pipeline with its real intermediate pictures; walking both floors and the stairs; tagging a POI; search and a route across floors; numbers and limits. Script written here, voice recorded on a phone in a quiet room.
- Drive folder: PDF, PoC page, video, code as a browsable folder and as a zip, raw photos, raw capture film. Local copy in `Deliverables/Round2/`.
- Every number in the PDF comes from a report file in the repository. Video, PDF and site show the same scene.
- Check every link in an incognito window, in Chrome, Edge and Firefox, and on a laptop without a strong GPU. No deploys after submitting.
- Repository: private while building; public on GitHub from just after the deadline until results on 7 Dec, then private again. History checked for anything private first. No open-source licence.

## Current schedule (24 Nov)

| Date | Abhinav (viewer, docs) | Siddhant (laptop) | Hostel |
|---|---|---|---|
| 24 Nov | Routes, POIs, search. SOP v2. Dr Johnson out. | Move to Windows. Per-floor scenes as a release. Floor-aware matching on the 640 photos. | |
| 25 Nov | Features on per-floor hostel scenes. PDF draft. | Build the new capture (`hostel2`). | Recapture with rooms, filmed raw clips, tape measurements (`team/capture_25nov.md`). |
| 26 Nov | Tag POIs, floater filter, licence table, narration script. | Retakes, final build. | Retakes if any. |
| 27 Nov | Final scene live, full test pass. | | Narration recorded together, video cut. |
| 28 Nov | PDF final, Drive folder, incognito checks. | | Abhinav submits. |
| 29-30 Nov | Spare. Repo public after the deadline. | | |

Gates: 25 Nov night, the joint model on the 640 photos matches the measured floor height, or the new capture uses the per-floor join. 26 Nov night, the new capture meets the section 3 table, or we ship the best scene we have. 27 Nov noon, scene frozen.

## Risks

| Risk | Answer |
|---|---|
| Joint model still folds | Per-floor join; then stair portal |
| Rooms not available | Other complete rooms (mess, study room, washroom block); minimum is whole rooms on both floors |
| Scene too heavy for weak laptops | Load one storey at a time, or lower the Gaussian budget |
| Laptop unavailable | Rent a cloud GPU for the final build (cost; ask first) |
| Drive video will not play | Upload a day early; keep an unlisted YouTube copy if Abhinav agrees |
| Round 2 guidelines add something | Two spare days; reconcile the day they arrive |

## After 30 Nov

Round 3 rehearsal: an unfamiliar building, capture to deployed site in one day, with POI names from a list. AR navigation bonus (WebXR).
