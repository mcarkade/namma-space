> Historical record. Use the [current plan](MASTER.md) for Round 3.

# Reconstruction pipeline audit

Audit of local `round2` at `616fce0`. This is a source and history review. The evidence from past runs is cited where used. The audit counts Git-tracked pipeline files and physical source lines, including comments and blank lines. There are 27 tracked files and 4,244 lines.

## What the rewrite should solve

- Preserve one route from captured clips and a measured survey to a walkable scene. The branch already deleted the photo/global-mapper paths, piece links, stair-only re-solving, corridor-width rescaling and table-tennis scale. Those are historical code, removed by `a87d508`. The current route is per-floor incremental SfM with a shared metric scene. [run.py:269–326](../pipeline/run.py#L269) · [PLAN_28-30nov.md:115–144](PLAN_28-30nov.md#L115)
- Validate geometry before spending GPU time. Three recent fresh CPU runs all placed 97.8% of frames. One still folded, with two jumps above 43 m. The two clean runs aligned within 1.9 cm median. Registration count alone misses that failure. The earlier v8 run passed after an individual frame was dropped. Its manual dense intervals and later guard change make it one recovery result. [STATUS.md:5–10](STATUS.md#L5) · [STATUS.md:835–839](STATUS.md#L835) · [STATUS.md:859–861](STATUS.md#L859)
- Put the capture and survey in one explicit input record. Keep floor and connector IDs, real clip times, camera groups, measured constraints and the settings used. The existing filename, shared camera, midpoint and global height assumptions belong at this boundary. Persist clean stage outputs so a survey change can use the unscaled map, and cache matches against the exact frames, masks and matcher settings. [frames.py:178–202](../pipeline/frames.py#L178) · [folders.py:71–89](../pipeline/folders.py#L71) · [sfm.py:129–155](../pipeline/sfm.py#L129) · [sfm.py:179–194](../pipeline/sfm.py#L179) · [run.py:282–307](../pipeline/run.py#L282)

## Files and callers

All paths in the file, flag and constant tables are relative to `pipeline/` unless prefixed with another directory. Callers here are tracked source and documented script invocations on this branch. An unused item has no caller in that search, or an assignment has no reader.

| File | Lines | Purpose and functions that matter | Caller and unused code |
|---|---:|---|---|
| align.py | 255 | Camera up, floor-band search, yaw and provisional similarity transform. `camera_up`, `local_floors`, `cluster_levels`, `manhattan_yaw`, `main` (45–249). | `run.py:306–307` always supplies floor metadata and camera levels. Unlabelled clustering and floor-plane refinement remain reachable via the standalone optional flags or if every group misses the 10-camera cutoff (134–187, 207–237). |
| bilagrid.py | 40 | Per-image RGB affine grids guided by luminance. `BilateralGrid.forward`, `tv_loss` (18–40). | `train.py:379–380,445–462`. Grid and optimizer are allocated even with correction off (379–380). |
| checks.py | 136 | Measures tape comparisons. `walls_apart`, `main` and inner `add` (27–132). | `run.py:330,339`. Stair width discards slice count `n` (116–120). `walls_apart` returns a dominant-width group, despite the opening docstring's wording (27–61). |
| common.py | 156 | Tool lookup, input enumeration, retrieval index, subprocess lifecycle and JSON. `find_tool`, `video_inputs`, `capture_files`, `vocab_tree`, `run`, `stop_running`, `remove` (19–156). | `frames.py:19`, `run.py:33`, `sfm.py:23,198,273`. Unused `model_dir()` names ALIKED files (91–93). |
| export.py | 118 | Compresses floor PLYs, writes manifest, tour and scene index. `to_spz`, `tour`, `main` (24–114). | `run.py:321–326`. Manifest `splat` is a compatibility field alongside `storeySplats` (94–105). |
| foldcheck.py | 125 | Classifies jumps and backwards gaps. Finds and removes isolated poses. `problems`, `isolated`, `drop_isolated`, `check`, `main` (34–121). | Full build invokes mutating CLI at `run.py:74–77,319`. Quick check imports read-only `check` at `run.py:227–232`. |
| folders.py | 89 | Filename and floor-code parsers, plus pair filter. `floor_number`, `floor_pair`, `parse`, `video_folder`, `keeper` (28–89). | `frames.py:178–196`, `sfm.py:189–194,227–240`, `scale.py:36,48,76–82`, `checks.py:24,92,125`. Unit tests call the 8-frame default directly. SfM passes a converted window (192). |
| frames.py | 207 | Probes clips, decodes, picks sharp frames per time window and records blur spans. `probe`, `sharpness`, `blur_score`, `parse_dense`, `extract_clip`, `blurry_spans` (27–156). | `run.py:291`. Blur reports guide quick checks (222–224). They leave the frame set intact (frames.py:196–202). |
| ingest.py | 150 | Standalone submission copy and capture log. `sha256`, `room_and_floor`, `probe`, `main` (47–146). | Documented in `team/STATUS.md:295` and the tool usage (15). No invocation from `run.py:269–345`. Probe asks for rotation then labels resolution by sorted dimensions (74–97). |
| nav.py | 348 | Estimates surfaces from Gaussian opacity and grows walkable layers from camera paths. `CellIndex`, `seed_heights`, `fill_specks`, `fill_pits`, `main` (49–344). | `run.py:322–323`. Viewer consumes exported height grid, and `test_nav_seeds.py:38–94` covers three heuristics. |
| people.py | 126 | Detects and grows person masks, records coverage, remaps masks into undistorted views. `detect`, `write_mask`, `summary`, `undistort_masks`, `remap_tables` (28–110). | Opt-in from `run.py:297–302`. `sfm.py:183–186,310–312`, `storeys.py:70–74`, `train.py:150–164` consume masks. The count returned by `undistort_masks` is ignored at its only production call. |
| ply.py | 72 | Binary and ASCII scalar-vertex PLY I/O. `read_vertices`, `write_vertices` (21–72). | `nav.py:28,116`, `storeys.py:25,126,136,150`, `train.py:50,262`. Big-endian and ASCII paths have tests (test_ply.py:27–42). |
| run.py | 352 | CLI, stage reuse, quick check and final report. `stage`, `forced`, `check_survey`, `check_paths`, `train_floors`, `shape_report`, `check_report`, `main` (43–349). | Primary entry point (README.md:27–40). `stage` duplicates `forced`'s predicate (45,57–58). `report.json` omits the fold check's removed-frame count (319,331–345). |
| scale.py | 162 | Derives one metric scale and measures floor levels. `taped_spacing`, `floor_surface`, `main` (44–158). | `run.py:317–318`. The exit-code comment about remapping (41) reflects an old retry. The current orchestrator propagates stage failures (common.py:124–127). |
| sfm.py | 340 | COLMAP feature/match, per-floor mapper, merge, adjustment and training view preparation. `drop_weak_far_pairs`, `drop_disallowed_pairs`, `drop_stray_cameras`, `check_database`, `feature_images`, `sequential`, `storey_mapping`, `mapping` (40–336). | `run.py:292–303` and `setup/sharanga/mapping_repeat.sbatch:37–45`. Lower-priority merged-piece reporting normally has no second piece because this path makes just `sparse/0` (283–295). The largest-piece choice inside each floor is live (254–257). |
| spz.mjs | 34 | Spark PLY-to-SPZ encoder. Options and empty-output guard (17–34). | `export.py:24–32`, `test_spz.mjs:30–38`. |
| storeys.py | 193 | Splits training inputs, crops and merges PLYs for navigation, evaluates the merge. `walk`, `members`, `split`, `levels`, `cut`, `merge`, `evaluate_merged` (35–181). | `run.py:92–104`. Export reads uncut per-floor PLYs. Merged evaluation scores a different asset from those sent to the viewer (run.py:321–326, storeys.py:141–155). |
| train.py | 608 | Reads views and masks, trains and checkpoints gsplat, exports and scores. `Scene`, `initialize`, `make_optimizers`, `render`, `ssim`, `affine_correct`, `evaluate`, `save_checkpoint`, `train`, `main` (60–604). | `run.py:95–101,311–315`, `storeys.py:148–167`. Main command does not use evaluation-only mode (train.py:528,585–588). Crop coordinates are built even with the grid off (442–446). |
| walk_report.py | 89 | Standalone path plots and camera-level diagnostics. `draw`, `main` (22–85). | Historical photo diagnostic from `9d8440d`. Current frames have `name/clip/time` and no `source`, so this raises at line 57 on normal output (frames.py:115–118,195–202). Its floor-to-floor summary uses the first two string-sorted floor keys (78–80). |
| walkcheck.mjs | 152 | Runs cell and viewer collision floods from spawn. `layerOf`, `fill`, `area` and report construction (33–150). | `run.py:113–120,328`. Optional plan raster has no consumer in the runner (140–150). |
| test_foldcheck.py | 74 | Synthetic true walks, gaps, folds and isolated-pose cases. `walk`, `fold`, `test_*` (7–67). | README.md:59 direct test. Keep path geometry cases when the cutoff values change. |
| test_folders.py | 104 | Pair restrictions, stair direction, filenames and basements. `walk`, `pairs`, `test_*` (9–97). | README.md:59 direct test. Keep distinct-floor isolation and direction tests. Update fixture to cover real timestamp windows. |
| test_nav_seeds.py | 112 | Tests shiny and bare floors, a stair-foot pit and blocked specks. `SeedHeightTest`, `PitTest`, `SpeckTest` (38–94). | README.md:59 direct test. Keep the regression inputs and expected geometry. `scene` and `scene_parts` duplicate the synthetic layout (26–35,97–108). |
| test_people.py | 51 | Verifies pinhole remap, mask growth and summary. `cams`, `test_*` (9–44). | Direct execution (47–51). Keep mask/intrinsics alignment tests. The fixed `/tmp` filename (37) makes concurrent and Windows runs brittle. |
| test_ply.py | 46 | Binary round trip, big-endian and ASCII reads. `PlyTest` (13–42). | README.md:59 direct test. Keep if the rewrite still owns PLY I/O. |
| test_spz.mjs | 40 | Real encoder rejects an empty crop and preserves prior bytes (14–40). | Node test invocation (1). Keep it as an export contract test. |
| test_train_visibility.py | 65 | Real CUDA renderer tests unseen splats for full views, crops, recomputation and empty views (17–61). | Direct unittest recipe (3–4). Keep if the trainer is retained or replaced. Module imports `train` relatively (14), but `train.py:50` imports `ply` as a top-level module. The documented module invocation needs the pipeline directory on the import path or another way to resolve `ply`. |

## Special cases and workarounds

Each numbered entry is one workaround. A general guard can survive even when its current trigger comes from one capture.

1. **CPU video decode after silent CUDA truncation.** WSL2 ffmpeg could exit successfully after losing the tail. Software decode and a duration check address the same incident. Keep the completeness check regardless of decoder. [frames.py:97–106,136–139](../pipeline/frames.py#L97) · [STATUS.md:507–510](STATUS.md#L507) · `d07dfdc`
2. **Extra samples at particular turns.** V8 used four manually chosen intervals at 12 FPS, up from 6. R01 was sampled at 39–49 s and 125–133 s. R02 was sampled at 36–48 s and 131–142 s. Three earlier runs without extra samples failed at the second-floor turns, including two every-frame maps. One v8 frame still needed removal. Keep intervals as diagnostic evidence and test data-driven sampling. [frames.py:68–97](../pipeline/frames.py#L68) · [STATUS.md:739,835–839](STATUS.md#L739) · [STATUS.md:859–875](STATUS.md#L859) · `0652f6a`
3. **Brighten dark landings for features.** Dark originals get CLAHE copies for feature extraction. The original RGB still feeds undistortion and training. Test dark landings with and without it. [sfm.py:157–186,304–309](../pipeline/sfm.py#L157) · `0652f6a`
4. **Forbid direct matches between look-alike floors, then permit a narrow stair crossing.** The first hostel matching joined similar stair ends. The rule tags stairs by frame-count halves and allows same-clip pairs through a window. Keep floor identity. Replace frame-count boundaries with clip evidence. [folders.py:3–13,71–89](../pipeline/folders.py#L3) · [sfm.py:189–194](../pipeline/sfm.py#L189) · `9d8440d`
5. **Keep weak matches only near the same video.** Relaxed local matches recover links while weak distant pairs can create wrong joins. Tune the match filter with the actual camera geometry and overlap. [sfm.py:30–32,40–57,233–236](../pipeline/sfm.py#L30) · `13d9512`, `e0f9ecf`
6. **Replace the global mapper with incremental storey mapping.** The 27 Nov global solve distorted the straight corridor. Incremental solutions join through shared stair views. The fast check subsamples the initial solve, but every-second-frame mapping produced wrong sizes twice in three cited trials. [sfm.py:214–286](../pipeline/sfm.py#L214) · [PLAN_28-30nov.md:220–224](PLAN_28-30nov.md#L220) · `0652f6a`
7. **Copy the COLMAP DB for each concurrent storey.** The v6 workers opened the same DB in the same second and one got “database is locked.” WAL checkpoint, one copy per floor and stopping other workers are active. Keep isolation and cap parallel jobs by resources. [sfm.py:250–274](../pipeline/sfm.py#L250) · [common.py:100–127](../pipeline/common.py#L100) · [STATUS.md:43](STATUS.md#L43) · `9ebe996`
8. **Remap from saved matches.** The shipped poses came from saved matches. A repeat on a copy agreed within 2.3 cm median, with every frame. It is a valid cache path and a diagnostic, provided new settings or frames can never reuse incompatible matches. [sfm.py:129–155,289–293](../pipeline/sfm.py#L129) · [STATUS.md:910–915](STATUS.md#L910) · `0b611f5`
9. **Deregister spatially remote cameras.** The training scale depends on the max spread of camera centres. A stray could inflate noise and learning rates even if most poses are good. The third-neighbour ratio is a separate test from the later timestamped fold guard. [sfm.py:80–95,295–301](../pipeline/sfm.py#L80) · [train.py:186–187,396,473–478](../pipeline/train.py#L186) · `4b5e12b`
10. **Use camera planes and tape after the shiny-floor scale failed.** With a nominal 1.45 m lens height, the hostel gap read 2.63 m vs 3.00 m taped. Floors are now shifted from provisional alignment, then fit in a fixed band. Retain the independent measured scale and test the band against real floor surfaces. [align.py:130–164,203–215](../pipeline/align.py#L130) · [scale.py:38–65,91–130](../pipeline/scale.py#L38) · [STATUS.md:306–311](STATUS.md#L306) · `281e869`, `237d526`
11. **Reject floors at different reconstruction sizes.** Two storeys could merge and place many frames while one was shrunken. The 10% max/min camera-height rule is a proxy for this. Keep per-floor scale consistency and verify the proxy when camera height changes by floor. [scale.py:121–130](../pipeline/scale.py#L121) · [PLAN_28-30nov.md:222](PLAN_28-30nov.md#L222) · `61ce922`
12. **Tighten the fold guard after v5.** The 1.5 m/s setting missed a 5.38 m jump across 4.46 s. Tightening it to 1.0 m/s rejected v4 and v5 and passed diag. Keep before-training geometric guards and measure false refusals, especially lateral/backward footage and long gaps. [foldcheck.py:26–53](../pipeline/foldcheck.py#L26) · [STATUS.md:71–75](STATUS.md#L71) · `2795e58`
13. **Remove one bad frame instead of refusing v8.** An interior frame can be dropped if both adjacent jumps fail while their direct join passes. Adjacent candidates are excluded and at most three in a capture are removed. The current code edits sparse before the final check and leaves the original placement report. Keep the candidate diagnostic, apply it only in a new validated stage result, and re-score placement. [foldcheck.py:57–81,105–120](../pipeline/foldcheck.py#L57) · [run.py:331–345](../pipeline/run.py#L331) · [STATUS.md:838,851](STATUS.md#L838) · `3036b6c`
14. **Ignore COLMAP unset reprojection errors after merge.** A few unset point errors inflated the mean to about 1e149 px. The branch filters nonfinite values and large sentinels and reports the median too. It leaves positions alone. [sfm.py:314–329](../pipeline/sfm.py#L314) · [STATUS.md:10](STATUS.md#L10) · `616fce0`
15. **Separate training by floor and cut the joined PLY.** A whole-building model competed for one Gaussian budget. Training now shares stair views between adjacent floors and cuts the merge around the slab and stairwell midpoint. Measure whether it helps beyond this capture. Make nav and viewer asset comparisons on the same exported geometry. [storeys.py:3–17,97–137](../pipeline/storeys.py#L3) · [run.py:321–326](../pipeline/run.py#L321) · `5ed47e9`
16. **Recover building training from fading opacities.** Visible-only penalties protect unseen Gaussians. The branch also reduced the baseline opacity penalty and aborts a run that keeps too few splats above 0.05 opacity. Keep the visibility correctness test and test the empirical stop rule separately. [train.py:455–491,513–514](../pipeline/train.py#L455) · [STATUS.md:237,388](STATUS.md#L237) · `e0f9ecf`, `56ba301`
17. **Scale MCMC noise for metric coordinates.** The metric scene is larger than the normalised scene the preset assumed. Dividing by scene scale squared controls the relative noise amplitude. Keep if the trainer uses the same update rule. [train.py:473–478](../pipeline/train.py#L473) · `9e2048f`
18. **Use a colour grid after hostel exposure smear.** A same-pose/settings retrain removed haze in the second floor's chosen views but reduced neutral PSNR, with faint tints in some views. The runner default switched on to match that build. Test on locked and changed exposures with the same held-out views. [train.py:437–464](../pipeline/train.py#L437) · [run.py:259–261,311–315](../pipeline/run.py#L259) · [STATUS.md:796–813](STATUS.md#L796) · `207be47`
19. **Change the fixed training-frame cap.** It briefly grew from 2,000 to 6,000 during the smudge investigation, returned to 2,000 for submission reproduction, and now defaults to unlimited with a RAM check. Treat input memory and quality separately. [run.py:249–255](../pipeline/run.py#L249) · [train.py:95–114](../pipeline/train.py#L95) · [STATUS.md:14,841,852](STATUS.md#L14) · `cf5b69e`, `04f8873`, `fabaa1a`
20. **Force near-level floor seeds and bound evidence-free spread.** Shiny tiles reflected a false lower surface and sparse real floors let a floater seed a raised corridor. The near-level preference and the 0.5 m missing-evidence radius address these failure shapes. Keep floor evidence and test floor continuity without manufactured routes. [nav.py:177–199,277–294](../pipeline/nav.py#L177) · [test_nav_seeds.py:38–62](../pipeline/test_nav_seeds.py#L38) · `e83b1ab`, `a8d3e87`
21. **Fill enclosed holes in shiny or plain floors.** Incomplete splats left invisible walls. The patch fills small holes unless a lower surface or overhead obstacle argues against it. Verify real shaft and mezzanine edges before keeping it. [nav.py:296–317](../pipeline/nav.py#L296) · `3ff8a26`
22. **Raise stair-foot cells that read the floor below.** The tests import a real 1.1 by 1 m patch from the viewer and require one cell to rise. Test the symptom on other stair profiles before carrying the special filter into the default. [nav.py:84–111](../pipeline/nav.py#L84) · [test_nav_seeds.py:65–78](../pipeline/test_nav_seeds.py#L65) · `a8d3e87`
23. **Open tiny blocked specks in flat floor.** The hostel showed 189 opened cells and an increase in reachable area. A per-cell size rule changes with grid pitch. Test against actual narrow obstacles. [nav.py:49–80](../pipeline/nav.py#L49) · [STATUS.md:516](STATUS.md#L516) · `436e6bb`
24. **Reduce tour position smoothing.** Heavy smoothing cut sharp hostel doorways and the walker jammed. Preserve this failure as a tour check. [export.py:35–51](../pipeline/export.py#L35) · [STATUS.md:515](STATUS.md#L515) · `436e6bb`
25. **Reject an empty SPZ before replacing it.** Filtering and clipping can remove everything. The real encoder test proves that the previous file survives this particular failure. Keep the guard and extend atomicity to the scene directory. [spz.mjs:27–34](../pipeline/spz.mjs#L27) · [test_spz.mjs:14–40](../pipeline/test_spz.mjs#L14) · `77129ef`
26. **Compare coarse reach with actual walker reach.** Cell adjacency said the early hostel nav could enter areas the viewer body could not. The audit's same-code walkcheck is a reusable check. Preserve per-layer detail and add return reach for traversable routes. [walkcheck.mjs:19–20,63–96](../pipeline/walkcheck.mjs#L19) · [STATUS.md:964–966](STATUS.md#L964) · `a8d3e87`

People masking is a new general input option. The readiness notes record nine false positives in 296 sampled nominally people-free frames and call for a people test. The status log records a person in another hostel clip. Those records do not demonstrate the option's effectiveness in a busy capture. [people.py:28–51](../pipeline/people.py#L28) · [round3_readiness.md:149–156](round3_readiness.md#L149) · [STATUS.md:42](STATUS.md#L42)

## Minimal rewrite

| Stage | Inputs and outputs | Guards and checks to keep |
|---|---|---|
| Capture preflight and frames | Ordered clips, floor/connector IDs, camera grouping and survey → decoded frames, per-frame timestamps, dimensions and blur/coverage report. Keep the low-resolution mode as a path through the same stages. | Check that all floor and connector IDs resolve and that the video decoded completely. Show lost or blurry time spans per clip. Use full timestamps and reject invalid sample rates before decoding. [frames.py:27–44,81–97,136–156,178–202](../pipeline/frames.py#L27) · [run.py:61–71,190–235](../pipeline/run.py#L61) |
| SfM | Frames, camera groups, optional masks and known connector relations → match cache, sparse poses/points and explicit undistorted view set. | Report per-clip/floor registration, lost spans, connected components, reprojection median and unset count. Keep cross-floor pair rules, known overlaps and isolated per-floor databases. Reject missing expected floor geometry before scale. [sfm.py:129–155,179–194,214–286,314–336](../pipeline/sfm.py#L129) |
| Orientation and metric scale | Sparse map plus floor observations and survey → one metric transform, measured level heights, floor IDs, residuals and spawn candidate. | Validate finite, positive measurements, a sufficient connector graph, gravity and per-floor support. Keep the single-floor camera-height path. Check independent lengths and avoid reusing a transformed scene as the raw input. [align.py:125–187,220–249](../pipeline/align.py#L125) · [scale.py:44–65,75–156](../pipeline/scale.py#L44) |
| Pose validation | Metric poses and timestamps → accepted pose set and rejected spans/frame IDs. | Check jumps, reversals, connector endpoints and gap residuals. Report removals in coverage. Check both look-alike corridors and known valid gaits. Preserve distinct action/status for quick check and full run. [foldcheck.py:34–120](../pipeline/foldcheck.py#L34) · [run.py:146–235,319](../pipeline/run.py#L146) |
| Train and score | Accepted metric map and RGB/masks, selected views and run budget → Gaussian assets, resume state and held-out evidence. | Refuse invalid images/poses, unsafe memory or disk use, fully masked training views and nonfinite output. Record neutral quality, and score exposure-corrected quality separately. Hold out contiguous stretches. If splitting floors, compare the exact exported seam. [train.py:95–192,242–263,304–369,455–496,542–603](../pipeline/train.py#L95) · [storeys.py:141–181](../pipeline/storeys.py#L141) |
| Navigation | Accepted poses, levels, connectors and the geometry that the viewer loads → collision surfaces with floor/connector identity. | Limit fill to supported terrain. Reject silent layer overflow or clipped elevations. Validate spawn, route continuity through every captured stair and body reach on each floor. [nav.py:213–331](../pipeline/nav.py#L213) · [walkcheck.mjs:26–133](../pipeline/walkcheck.mjs#L26) |
| Package and accept | Gaussian assets and collision map → staged viewer bundle, validation report and published index entry. | Check nonempty assets, matching floor IDs and counts, viewer load, walking and return reach, and held-out tape lengths. Publish after checking. Keep manual walking on each floor and each stairs direction. [export.py:76–113](../pipeline/export.py#L76) · [spz.mjs:27–34](../pipeline/spz.mjs#L27) · [checks.py:82–132](../pipeline/checks.py#L82) · [README.md:54–59](../README.md#L54) |

The seven test files in the file inventory are worth keeping as regression fixtures. Their coverage is narrow. The installed sample exercises only one room on one floor. Use the shipped capture as a known regression and a different building to decide thresholds. Keep the unknown-building run independent from settings selection. [README.md:54–64](../README.md#L54) · [STATUS.md:903–906](STATUS.md#L903) · [round3_readiness.md:155–170](round3_readiness.md#L155)

## Rewrite risks on an unknown building

| Risk | Current behaviour and likely failure |
|---|---|
| Five or more stacked surfaces, long or tall buildings | A cell stores four surfaces. A fifth distinct height at the same XZ is discarded. Heights over 32.767 m saturate. Dense arrays scale with length × width × layer count and include empty space around the camera extent. SfM copies the match DB and starts a mapper per floor. A tall building hits physical limits before it hits a filename limit. [nav.py:219–247,324–330](../pipeline/nav.py#L219) · [sfm.py:263–274](../pipeline/sfm.py#L263) · [folders.py:18–41](../pipeline/folders.py#L18) |
| Skipped floors, mezzanines, split levels or branching stairs | Merge assumes sorted floor order and shared views. Storey cuts require floor IDs k±1. Multiple stairs of the same directed pair are refused, even if they are in different wings. A straight stair can give a degenerate 2-D hull. Mezzanines less than 0.5 m apart may share a height slot. [sfm.py:229–240,275–286](../pipeline/sfm.py#L229) · [storeys.py:97–128](../pipeline/storeys.py#L97) · [frames.py:184–186](../pipeline/frames.py#L184) · [nav.py:236–247](../pipeline/nav.py#L236) |
| Lift-only connection | There is no lift relation; only stair names join floor groups. Floor interiors with no shared views cannot be glued by the current merger. Flag unsupported topology before training. [folders.py:9–13,61–89](../pipeline/folders.py#L9) · [sfm.py:238–240,275–286](../pipeline/sfm.py#L238) · [README.md:15–18,73](../README.md#L15) |
| Survey missing edges, unequal risers, changed filming height | Scale accepts one known gap even when other consecutive floor gaps are unmeasured. Duplicate unordered pairs overwrite, nonzero risers can be negative, and there is no explicit positive finite gap or denominator guard. Camera-plane height differences include operator-held height differences. The quick check compares every gap with the same scalar. [run.py:61–71,178–185](../pipeline/run.py#L61) · [scale.py:44–52,87–106,121–134](../pipeline/scale.py#L44) |
| Sparse floors, glossy floors, glass and ramps | Align needs evidence beneath enough cameras and uses a low percentile; scale assumes a hand-held-height floor band. Empty groups can throw during percentile/array access before a contextual diagnostic, and a long glide down a visually repetitive corridor can pass the jump check. Nav fills some unobserved areas and can flatten small level changes. [align.py:148–173](../pipeline/align.py#L148) · [scale.py:56–65,87–110](../pipeline/scale.py#L56) · [foldcheck.py:5–9,34–50](../pipeline/foldcheck.py#L5) · [nav.py:285–322](../pipeline/nav.py#L285) |
| Different phones or lenses, portrait mixed with landscape | Decoding swaps dimensions for rotated metadata and warns on portrait. All views still use one OPENCV camera. Different dimensions or orientation can fail at extraction or produce wrong intrinsics. Camera up initially assumes horizontal image-sideways axes and then uses near-level camera trajectories. A rolled phone or a mostly straight slope can make these estimates unreliable. [frames.py:27–44,81–86](../pipeline/frames.py#L27) · [sfm.py:179–186](../pipeline/sfm.py#L179) · [align.py:45–54,125–156](../pipeline/align.py#L45) |
| Different FPS, VFR, fast motion and many clips | FFmpeg converts to CFR; the script uses index/rate as time. High requested rates can duplicate source images. Pair windows and thinning use frame numbers, blur spans use the base cadence, and the tour smooths across clips in frame units. Beyond clip 99 or frame 99,999, name sorts cease to be numeric. Nominal six FPS is not a universal overlap guarantee. [frames.py:87–102,113–133,143–156](../pipeline/frames.py#L87) · [sfm.py:129,192,304–305](../pipeline/sfm.py#L129) · [export.py:35–51](../pipeline/export.py#L35) |
| Crowds, stationary people and masks | Masking is off by default. With it enabled the detector can remove useful features, leave empty or almost empty views, and misses reflections and shadows. Training loss is masked, but the visible-splat regularizers use renderer IDs and do not consult the pixel mask. Fully masked training frames cause refusal. A fully masked held-out view comes back without a neutral score, but merged evaluation indexes that score unconditionally. Shot coverage needs people-free observations. [run.py:266–267](../pipeline/run.py#L266) · [people.py:7–11,34–47](../pipeline/people.py#L7) · [train.py:188–191,310–336,431–464](../pipeline/train.py#L188) · [storeys.py:169–173](../pipeline/storeys.py#L169) · [round3_readiness.md:149–156](round3_readiness.md#L149) |
| Stair clips, pauses, camera height changes and clip boundaries | Matching assigns the first half of the sampled frames to the starting floor. Long walk-ins, a slow climb, pauses or local dense sampling can move the boundary. Nav filters the sequence of all clips without boundary resets and bridges close XZ poses even if their heights differ. A clip-end pair at the same plan position on stacked floors can seed a phantom connector. Tour smoothing also crosses clip cuts. [folders.py:71–89](../pipeline/folders.py#L71) · [nav.py:184–199,216–217,266–275](../pipeline/nav.py#L184) · [export.py:35–51](../pipeline/export.py#L35) |
| Spawn and export bounds | Scale sets spawn y to 0 even if the first clip started upstairs. Export uses the aligned levels, a hard-coded 3.5 m headroom above the top floor and a floor count check. The packaged splats are per-floor files before cuts, while nav uses the cut PLY. Viewer seams and obstacles can disagree. [scale.py:111–112,141–150](../pipeline/scale.py#L111) · [export.py:70–87,93–105](../pipeline/export.py#L70) · [run.py:321–326](../pipeline/run.py#L321) |
| False success or publication of partial outputs | `--check` prints RE-FILM then returns success. The full build does not enforce the README's 95% placement or reach criteria. A missing measurement result is omitted and can read like an empty pass. Export can overwrite SPZs before reporting another floor failed and writes the manifest before the tour. Validate the whole bundle before publication. [run.py:233–235,308–310,317–345](../pipeline/run.py#L233) · [checks.py:82–89](../pipeline/checks.py#L82) · [export.py:79–113](../pipeline/export.py#L79) · [README.md:54–58](../README.md#L54) |
| Interrupted rerun or changed settings | Existence alone marks a stage done. SfM removes old scene files before saved DB validation, but the old SfM report can survive. Training writes the PLY before metrics; a failed scoring run can leave a PLY that the next run skips. Explicit redo suppresses the automatic frame comparison. Fresh masks or mapper options can coexist with cached poses unless the user reruns SfM. Rank changes or floor removals can leave stale parts. [run.py:43–58,80–104,282–303](../pipeline/run.py#L43) · [sfm.py:129–155](../pipeline/sfm.py#L129) · [train.py:592–603](../pipeline/train.py#L592) |
| Tight-space and route metrics | Walkcheck moves one grid cell in four directions from spawn; it does not test return reach. Its stuck spot arrays collapse layers by XZ. Human checks and longer movement steps can disagree with the single-step numbers. [walkcheck.mjs:44–124](../pipeline/walkcheck.mjs#L44) · [STATUS.md:964–966](STATUS.md#L964) |
| Wrong targets for tape checks and quality | The first-flight check requires exactly two flights, and the flattest stair window may be an endpoint. The width estimator assumes one straight axis and compares every eligible floor to each generic corridor measurement. A joined floor with no stair poses can hit an unhandled empty-array error. SH schedule defaults and overlapping held-out stair views make the merged quality score easy to misread. [checks.py:27–61,91–131](../pipeline/checks.py#L27) · [storeys.py:141–181](../pipeline/storeys.py#L141) · [README.md:69](../README.md#L69) |
| Resource or dependency constraints | A default full trainer needs CUDA and uses an estimated memory guard. Disk stats on the WSL virtual disk can overstate backing volume space. People model weights and the retrieval index may download on demand, and LPIPS asks to download in the runner. Cold/offline packaging has different behavior from a warm laptop. [train.py:95–114,285–300,542–560](../pipeline/train.py#L95) · [common.py:74–88](../pipeline/common.py#L74) · [people.py:28–34](../pipeline/people.py#L28) · [run.py:311](../pipeline/run.py#L311) · [README.md:9–11](../README.md#L9) |

## CLI inventory

Counted flags are explicit options and their generated negative forms. Each command owns its own spelling and default. The automatic argparse -h/--help switch is common to all Python CLIs below and to the people detect subcommand (ArgumentParser call sites at the start of each listed range). Node tools use positionals.

| Command | Positional argument or subcommand | Why | Scope and verdict |
|---|---|---|---|
| run.py:240 | videos, one or more paths | 8839b13, a87d508 | General. Keep ordered input. |
| frames.py:161 | inputs, one or more paths | 8839b13, a87d508 | General. Keep ordered input. |
| ingest.py:102 | source directory | b1201d5 | General. Keep in standalone ingest. |
| people.py:115–116 | detect | 5a1ebd6 | General. Keep optional masks. |
| storeys.py:186 | split, merge or eval | 5ed47e9 | General. Keep any stages justified by the floor-split comparison. |
| spz.mjs:12–25 | input, output, optional maxSh (3), optional comma-separated clip bounds | 8839b13 | General. Keep internal format interface. |
| walkcheck.mjs:21–25 | scene directory and optional report path | a8d3e87 | General. Keep as an exported-scene check. |
| test_spz.mjs:1–2 | no script-specific flags; Node's --test selects the runner | 77129ef | General. Keep real encoder test. |

| Location | Flag | Default or requirement | Controls | Why | Scope | Verdict |
|---|---|---|---|---|---|---|
| [run.py:241](../pipeline/run.py#L241) | `--id` | `required` | Scene identifier | 8839b13 | General | Keep |
| [run.py:242](../pipeline/run.py#L242) | `--name` | `scene ID if omitted` | Display title | 8839b13 | General | Keep |
| [run.py:243](../pipeline/run.py#L243) | `--work` | `../work/runs/<id>, or <id>_check` | Cache and run directory | 8839b13 | General | Keep |
| [run.py:244](../pipeline/run.py#L244) | `--check` | `false` | Stop at aligned poses and print recapture guidance | 8839b13, 43ba974 | General | Keep |
| [run.py:245](../pipeline/run.py#L245) | `--redo` | `unset, frames/sfm/align/scale/train/nav/export` | Force this and subsequent stages | 8839b13, a87d508 | General | Generalize: invalidate by actual inputs and options |
| [run.py:246](../pipeline/run.py#L246) | `--fps` | `6.0` | Pose-frame cadence | 13d9512 | General | Decide by experiment: Sampling |
| [run.py:247–248](../pipeline/run.py#L247) | `--dense` | `repeatable, empty` | Extra samples at named clip intervals | 0652f6a, STATUS.md:859–861 | Hostel-derived | Generalize: retain interval diagnostics and choose extra samples from overlap evidence |
| [run.py:249](../pipeline/run.py#L249) | `--steps` | `30000` | Training steps per floor | 8839b13, STATUS.md:388 | General | Decide by experiment: Training budget |
| [run.py:250](../pipeline/run.py#L250) | `--cap-max` | `1500000` | Gaussian limit per floor | 8839b13, STATUS.md:388 | General | Generalize: measure memory and time budget per floor |
| [run.py:251–254](../pipeline/run.py#L251) | `--train-max` | `0, unlimited` | Uniform global limit on undistorted views | fabaa1a, STATUS.md:14 | Hostel-derived | Generalize: budget per floor by image bytes and observed coverage |
| [run.py:255](../pipeline/run.py#L255) | `--data-factor` | `1` | Training downscale factor | 8839b13 | General | Decide by experiment: Training budget |
| [run.py:256](../pipeline/run.py#L256) | `--patch-size` | `auto, 0 is full` | Training crop size | 8839b13, 4b5e12b | General | Generalize: select from render memory evidence |
| [run.py:257–258](../pipeline/run.py#L257) | `--reuse-matches` | `false` | Skip feature extraction and matching on remap | 0b611f5, STATUS.md:910–915 | Hostel-derived | Keep: cache exact inputs including masks and tuning |
| [run.py:259–261](../pipeline/run.py#L259) | `--grid` | `true` | Enable colour grid | 207be47, STATUS.md:796–812 | Hostel-derived | Decide by experiment: Exposure |
| [run.py:259–261](../pipeline/run.py#L259) | `--no-grid` | `false as an override` | Disable colour grid | 207be47 | Hostel-derived | Decide by experiment: Exposure |
| [run.py:262](../pipeline/run.py#L262) | `--map-every` | `1 full, 4 check` | Thin initial mapping, then register others | 43ba974, 606dae5, PLAN_28-30nov.md:222 | Hostel-derived | Decide by experiment: Mapping |
| [run.py:263](../pipeline/run.py#L263) | `--floor-to-floor` | `unset` | One taped gap for all quick-check pairs | 43ba974 | Hostel-derived | Generalize: read measured gaps per edge from survey |
| [run.py:264–265](../pipeline/run.py#L264) | `--measurements` | `required for full run` | Tape survey path | 237d526, e2079e8 | General | Keep |
| [run.py:266–267](../pipeline/run.py#L266) | `--people` | `true` (since 14 Dec) | Mask people in SfM and training | 5a1ebd6, round3_readiness.md:149–156 | General | Decide by experiment: People |
| [frames.py:162](../pipeline/frames.py#L162) | `--out` | `required` | Frame directory | 8839b13 | General | Keep |
| [frames.py:163](../pipeline/frames.py#L163) | `--fps` | `6.0` | Base selected-frame cadence | 13d9512 | General | Decide by experiment: Sampling |
| [frames.py:164](../pipeline/frames.py#L164) | `--width` | `1920` | Max decoded width before rounding height | 8839b13, exact value no record | General | Decide by experiment: Sampling |
| [frames.py:165–166](../pipeline/frames.py#L165) | `--dense` | `repeatable, empty` | Higher local cadence by stem and seconds | 0652f6a, STATUS.md:859–861 | Hostel-derived | Generalize: use overlap evidence |
| [sfm.py:109](../pipeline/sfm.py#L109) | `--images` | `required` | Frame directory | 8839b13 | General | Keep |
| [sfm.py:110](../pipeline/sfm.py#L110) | `--work` | `required` | SfM outputs/cache | 8839b13 | General | Keep |
| [sfm.py:111](../pipeline/sfm.py#L111) | `--overlap` | `20` | Sequential pair radius and near-pair exception | 13d9512, e0f9ecf | Hostel-derived | Decide by experiment: Mapping |
| [sfm.py:112](../pipeline/sfm.py#L112) | `--loop-every` | `15` | Fallback exhaustive keyframe stride | 8839b13, exact stride no record | General | Decide by experiment: Mapping |
| [sfm.py:113](../pipeline/sfm.py#L113) | `--max-features` | `8192` | SIFT limit per image | 8839b13, exact cap no record | General | Decide by experiment: Mapping |
| [sfm.py:114](../pipeline/sfm.py#L114) | `--train-every` | `1 standalone` | Stride through registered images before undistortion | 13d9512 | General | Generalize: select by time and spatial coverage |
| [sfm.py:115](../pipeline/sfm.py#L115) | `--train-max` | `0, unlimited` | Induces stride ceil(placed/cap) | fabaa1a, STATUS.md:14 | Hostel-derived | Generalize: budget by floor |
| [sfm.py:116](../pipeline/sfm.py#L116) | `--frames-json` | `required` | Floor and stair assignment | 9d8440d, a87d508 | General | Keep |
| [sfm.py:117–118](../pipeline/sfm.py#L117) | `--reuse-matches` | `false` | Require same filename set and reuse DB | 0b611f5, STATUS.md:910–915 | Hostel-derived | Keep: validate exact cache key |
| [sfm.py:119–120](../pipeline/sfm.py#L119) | `--map-every` | `1` | Initial floor mapper stride | 0652f6a, 606dae5 | Hostel-derived | Decide by experiment: Mapping |
| [sfm.py:121–122](../pipeline/sfm.py#L121) | `--masks` | `unset` | COLMAP mask input and output remap | 5a1ebd6 | General | Decide by experiment: People |
| [align.py:110](../pipeline/align.py#L110) | `--scene` | `required` | Sparse scene to align | 8839b13 | General | Keep |
| [align.py:111](../pipeline/align.py#L111) | `--camera-height` | `1.30 m` | Provisional metric scale target | 8839b13, STATUS.md:121 | Hostel-derived | Generalize: metric only after measured input |
| [align.py:112](../pipeline/align.py#L112) | `--frames-json` | `unset` | Floor groups for up and local point selection | 9d8440d | General | Keep: require metadata for supported workflow |
| [align.py:113–116](../pipeline/align.py#L113) | `--levels-from-cameras` | `false standalone, true in runner` | Use offset camera planes for provisional levels | 281e869 | Hostel-derived | Generalize: fit floors with survey and floor observations together |
| [scale.py:70](../pipeline/scale.py#L70) | `--scene` | `required` | Aligned sparse scene | 237d526 | General | Keep |
| [scale.py:71](../pipeline/scale.py#L71) | `--frames-json` | `required` | Floor frame metadata | 237d526 | General | Keep |
| [scale.py:72](../pipeline/scale.py#L72) | `--measurements` | `required` | Tape survey | 237d526 | General | Keep |
| [foldcheck.py:107](../pipeline/foldcheck.py#L107) | `--scene` | `required` | Metric scene to validate | c90f268 | General | Keep |
| [foldcheck.py:108](../pipeline/foldcheck.py#L108) | `--frames-json` | `required` | Per-clip pose times | c90f268 | General | Keep |
| [foldcheck.py:109](../pipeline/foldcheck.py#L109) | `--out` | `required` | Path report destination | c90f268 | General | Keep |
| [people.py:117](../pipeline/people.py#L117) | `--images` | `required` | Frame directory | 5a1ebd6 | General | Keep |
| [people.py:118](../pipeline/people.py#L118) | `--out` | `required` | Mask and coverage directory | 5a1ebd6 | General | Keep |
| [people.py:119](../pipeline/people.py#L119) | `--batch` | `4` | Inference batch size | 5a1ebd6, exact batch no record | General | Generalize: fit available GPU memory |
| [people.py:120](../pipeline/people.py#L120) | `--threads` | `0, torch default` | CPU detector thread count | 5a1ebd6 | General | Keep |
| [storeys.py:187](../pipeline/storeys.py#L187) | `--run` | `required` | Run folder for split/merge/eval | 5ed47e9 | General | Keep |
| [train.py:508](../pipeline/train.py#L508) | `--scene` | `required` | Undistorted scene input | 8839b13 | General | Keep |
| [train.py:508](../pipeline/train.py#L508) | `--data-dir` | `alias of --scene` | Undistorted scene input | 8839b13, alias rationale no record | General | Drop: redundant alias |
| [train.py:509](../pipeline/train.py#L509) | `--out` | `required` | Training output directory | 8839b13 | General | Keep |
| [train.py:509](../pipeline/train.py#L509) | `--result-dir` | `alias of --out` | Training output directory | 8839b13, alias rationale no record | General | Drop: redundant alias |
| [train.py:510](../pipeline/train.py#L510) | `--steps` | `30000` | Total training steps, including resumed steps | 8839b13, STATUS.md:388 | General | Decide by experiment: Training budget |
| [train.py:511](../pipeline/train.py#L511) | `--schedule-steps` | `30000` | Independent learning and refinement horizon | 8839b13, train.py:18–20 | General | Decide by experiment: Training budget |
| [train.py:512](../pipeline/train.py#L512) | `--cap-max` | `1500000` | Gaussian budget and disk estimate input | 8839b13, STATUS.md:388 | General | Generalize: measured GPU and disk budgets |
| [train.py:513–514](../pipeline/train.py#L513) | `--opacity-reg` | `0.001` | Visible-Gaussian opacity penalty | e0f9ecf, 56ba301 | Hostel-derived | Decide by experiment: Training stability |
| [train.py:515–518](../pipeline/train.py#L515) | `--grid` | `false standalone` | Apply bilateral exposure correction in training | 4b5e12b, c145f8c | Hostel-derived | Decide by experiment: Exposure |
| [train.py:515–518](../pipeline/train.py#L515) | `--no-grid` | `default effect standalone` | Disable exposure correction | c145f8c, 207be47 | Hostel-derived | Decide by experiment: Exposure |
| [train.py:519](../pipeline/train.py#L519) | `--noise` | `1.0, 0 disables` | MCMC position noise multiplier | 4b5e12b, 9e2048f | General | Decide by experiment: Training stability |
| [train.py:520](../pipeline/train.py#L520) | `--seed` | `42` | Training initialization and sampler seed | 8839b13, specific seed no record | General | Keep: log seed |
| [train.py:521](../pipeline/train.py#L521) | `--data-factor` | `2 standalone` | Resize training images and intrinsics | 8839b13, exact factor no record | General | Decide by experiment: Training budget |
| [train.py:522](../pipeline/train.py#L522) | `--patch-size` | `auto 512 on <=8 GiB, else 0` | Training crop, 0 means full frame | 8839b13 | General | Generalize: choose from measured memory |
| [train.py:523](../pipeline/train.py#L523) | `--memory-efficient` | `auto on <=8 GiB` | Recompute grid/SSIM during backward | 8839b13 | General | Generalize: choose from measured memory |
| [train.py:523](../pipeline/train.py#L523) | `--no-memory-efficient` | `explicit false` | Skip recomputation | 8839b13 | General | Generalize: same memory policy |
| [train.py:524](../pipeline/train.py#L524) | `--sh-interval` | `1000` | Raise SH degree every N steps to degree 3 | 8839b13, exact interval no record | General | Decide by experiment: Training budget |
| [train.py:525](../pipeline/train.py#L525) | `--checkpoint-every` | `5000` | Rolling checkpoint period and final step | 8839b13, exact interval no record | General | Generalize: choose by acceptable work lost |
| [train.py:526](../pipeline/train.py#L526) | `--log-every` | `100` | Training progress and collapse check period | 8839b13, e0f9ecf | General | Keep: separate safety check from printing |
| [train.py:527](../pipeline/train.py#L527) | `--resume` | `unset` | Load checkpoint, validate settings and restore state | 8839b13 | General | Keep |
| [train.py:528](../pipeline/train.py#L528) | `--eval-only` | `false, requires resume` | Score a trained checkpoint | 8839b13 | General | Keep: offline evaluation command |
| [train.py:529](../pipeline/train.py#L529) | `--lpips` | `auto/download/off, auto standalone, download runner` | Controls AlexNet metric weights policy | 8839b13, run.py:311 | General | Generalize: document one pinned optional metric |
| [train.py:530](../pipeline/train.py#L530) | `--save-comparisons` | `4` | Limit held-out image strips | 8839b13, exact count no record | General | Keep |
| [nav.py:204](../pipeline/nav.py#L204) | `--splats` | `required` | Merged Gaussian PLY | 8839b13 | General | Keep |
| [nav.py:205](../pipeline/nav.py#L205) | `--scene` | `required` | Aligned poses and levels | 8839b13 | General | Keep |
| [nav.py:206](../pipeline/nav.py#L206) | `--out` | `required` | Nav grid and metadata directory | 8839b13 | General | Keep |
| [nav.py:207](../pipeline/nav.py#L207) | `--cell` | `0.05 m` | Grid pitch | 8839b13, exact value no record | General | Decide by experiment: Navigation |
| [nav.py:208](../pipeline/nav.py#L208) | `--reach` | `3.0 m` | Limit distance from path | 8839b13, nav.py:14–15 | General | Decide by experiment: Navigation |
| [nav.py:209–210](../pipeline/nav.py#L209) | `--obstacle-opacity` | `1.5` | Summed alpha cutoff in body band | 8839b13, exact value no record | General | Decide by experiment: Navigation |
| [export.py:56](../pipeline/export.py#L56) | `--storey-splats` | `required, lowest first` | Viewer PLYs, one per floor | a8d3e87, a87d508 | General | Generalize: associate assets by floor ID |
| [export.py:57](../pipeline/export.py#L57) | `--scene` | `required` | Aligned model and floor metadata | 8839b13 | General | Keep |
| [export.py:58](../pipeline/export.py#L58) | `--nav` | `required` | Grid and metadata | 8839b13 | General | Keep |
| [export.py:59](../pipeline/export.py#L59) | `--id` | `required` | Export folder and index key | 8839b13 | General | Keep |
| [export.py:60](../pipeline/export.py#L60) | `--name` | `required` | Scene display title | 8839b13 | General | Keep |
| [export.py:61](../pipeline/export.py#L61) | `--viewer` | `repo/viewer` | Viewer export root | 8839b13 | General | Generalize: explicit output root |
| [export.py:62](../pipeline/export.py#L62) | `--margin` | `1.5 m` | Clip expansion | 8839b13, exact value no record | General | Generalize: derive from measured bounds and visible wall extent |
| [checks.py:66](../pipeline/checks.py#L66) | `--run` | `required` | Run folder | c8876a3 | General | Keep |
| [checks.py:67](../pipeline/checks.py#L67) | `--measurements` | `required` | Independent taped lengths | c8876a3 | General | Keep |
| [ingest.py:103](../pipeline/ingest.py#L103) | `--names` | `required` | Rename map | b1201d5 | General | Keep: separate ingest tool |
| [ingest.py:104](../pipeline/ingest.py#L104) | `--out` | `required` | Submission copy directory | b1201d5 | General | Keep: separate ingest tool |
| [ingest.py:105](../pipeline/ingest.py#L105) | `--device` | `unset` | Override missing device tags | b1201d5 | General | Keep |
| [ingest.py:106](../pipeline/ingest.py#L106) | `--lighting` | `daylight + all lights on` | Capture log field | b1201d5, exact default no record | Hostel-derived | Generalize: record what was used |
| [ingest.py:107](../pipeline/ingest.py#L107) | `--locked` | `yes` | Capture log AE/AF field | b1201d5, STATUS.md:973 records no for hostel | Hostel-derived | Generalize: record actual state or unknown |
| [ingest.py:108](../pipeline/ingest.py#L108) | `--utc-offset` | `5.5 h` | Convert UTC creation date to local date | b1201d5, exact default no record | Hostel-derived | Generalize: take capture timezone from metadata or explicit input |
| [walk_report.py:51](../pipeline/walk_report.py#L51) | `--run` | `required` | Run to plot | 9d8440d | Hostel-derived | Drop: replace with quick-check diagnostics |
| [walk_report.py:52](../pipeline/walk_report.py#L52) | `--out` | `required` | Plot and JSON destination | 9d8440d | Hostel-derived | Drop: same as --run |

### External command switches

These switches belong to child programs. Their fixed values and source rationale are in the constant rows at the same sites. Python-stage forwarding uses the flags already listed.

| Program | Switches and location | Scope and verdict |
|---|---|---|
| FFprobe | -v error, -select_streams v:0 for frames, -show_entries, -of json (frames.py:27–32, ingest.py:72–76) | General. Keep explicit media probing. |
| FFmpeg | -v error, -i, -vf, -f rawvideo, stdout "-" (frames.py:97–106) | General. Keep complete decode. See Sampling and the CPU truncation case. |
| COLMAP features | --database_path, --image_path, --ImageReader.single_camera, --ImageReader.camera_model, --FeatureExtraction.type, --SiftExtraction.max_num_features, --FeatureExtraction.use_gpu, --ImageReader.mask_path (sfm.py:35–37,179–186) | General. Keep fixed format selection and generalize camera grouping. See Mapping. |
| COLMAP matching | --database_path, --SequentialMatching.overlap, --SequentialMatching.loop_detection, --SequentialMatching.loop_detection_period, --SequentialMatching.loop_detection_num_images, --SequentialMatching.vocab_tree_path, --FeatureMatching.use_gpu, --match_list_path, --match_type (sfm.py:35–37,197–211) | General. Keep the appropriate backend and tune pair selection via Mapping. |
| COLMAP mapping and merge | --database_path, --image_path, --input_path, --input_path1, --input_path2, --output_path, --Mapper.image_list_path, --Mapper.min_num_matches, --Mapper.ba_global_ignore_redundant_points3D, --Mapper.ba_global_frames_ratio, --Mapper.ba_global_points_ratio, --Mapper.ba_global_max_num_iterations, --Mapper.ba_global_max_refinements (1 since 9 Dec, [experiments 00](experiments.md#00--9-dec-0751--faster-mapping-fewer-refinements-sparser-global-adjustment-gpu-bundle-adjustment-caspar)), --Mapper.abs_pose_min_num_inliers, --Mapper.abs_pose_min_inlier_ratio, --BundleAdjustmentCeres.max_num_iterations (sfm.py:233–257,275–286) | General controls with hostel-tuned usage. See Mapping. |
| COLMAP undistortion | --image_path, --input_path, --output_path, --output_type COLMAP, --image_list_path (sfm.py:304–309) | General. Keep explicit selected views and output format. |
| nvidia-smi | --query-gpu=name,memory.total, --format=csv,noheader (run.py:123–126) | General. Keep environment reporting. |

## Constants and thresholds

One row is one setting or a group of settings that control the same operation. CLI defaults appear in the CLI inventory. Defaults the runner overrides and fixed values used in operation appear here. The groups include external tool settings, schemas, report formatting and test fixtures. Routine index, array-shape and unit-conversion arithmetic is described with its operation. “No record” means the reviewed history gives no reason for the exact choice. A commit can explain the feature without explaining the selected number.

### Experiments referenced by the tables

| Experiment | Hold fixed and compare |
|---|---|
| Sampling | Use the same clips across phones, orientations and frame rates. Compare uniform time sampling, FPS, image size and local density on blur, duplicate frames, registered stretches, confirmed pose error and runtime. Include the four hostel turns as a regression. [frames.py:81–156](../pipeline/frames.py#L81) · [STATUS.md:859–875](STATUS.md#L859) |
| Mapping | Repeat both fresh and cached-match runs on the hostel and a different multi-floor building. Change one of feature caps, match windows, pair filters, dark-frame treatment, mapping stride or adjustment limits. Score floor connectivity, held-out tape residuals, differentiated failure counts and time. [sfm.py:157–286](../pipeline/sfm.py#L157) · [STATUS.md:5–10](STATUS.md#L5) |
| Metric geometry | Use independently taped gaps and wall/landing measurements in shiny and matte sites, with varying camera heights. Compare floor bands, yaw alignment and width sampling against those targets. [align.py:88–105,158–199](../pipeline/align.py#L88) · [scale.py:38–65](../pipeline/scale.py#L38) · [checks.py:27–61,91–131](../pipeline/checks.py#L27) |
| Pose guards | Label correct walks, real folds, isolated poses, variable-speed climbs and long gaps. Sweep each threshold and record missed failures and false refusals on independently checked poses. [foldcheck.py:26–81](../pipeline/foldcheck.py#L26) · [STATUS.md:74,838](STATUS.md#L74) |
| People | Film the same spaces empty and with moving and stationary people. Compare masks off/on and vary detector score, padding and batch size. Record false masks, placed poses, geometry holes, ghosts, time and memory. [people.py:21–62](../pipeline/people.py#L21) · [round3_readiness.md:149–156](round3_readiness.md#L149) |
| Training budget | Fix mapping, held-out stretches and training seed. Compare 1,000, 2,000 and all selected frames per floor at equal steps, then vary steps, downscale, splat cap, and per-floor vs joined training. Record neutral render quality, seams, RAM, VRAM, disk and time. [train.py:95–114,174–185,506–530](../pipeline/train.py#L95) · [storeys.py:119–181](../pipeline/storeys.py#L119) · [round3_readiness.md:163–170](round3_readiness.md#L163) |
| Training stability | In the same metric scene with matching frames, seeds and budgets, vary opacity/scale penalties, noise and learning schedule. Score finite output, collapse counts, active opacity, unseen geometry and held-out quality. [train.py:195–239,455–496](../pipeline/train.py#L195) · [test_train_visibility.py:19–61](../pipeline/test_train_visibility.py#L19) |
| Exposure | Same cameras, same held-out stretches, grid off/on and same budgets. Include both locked exposure and exposure changes. Compare neutral/corrected metrics, matching path renders, tints and seam continuity. [train.py:266–360,437–464](../pipeline/train.py#L266) · [STATUS.md:796–813](STATUS.md#L796) |
| Navigation | Reuse known geometry and viewer collision. Compare pitch, opacity, hole sizes and filters on flat glossy/matte floors, narrow obstacles, different stairs, open edges and stacked layers. Measure missed/false walkable area and actual walking both ways. [nav.py:33–46,219–326](../pipeline/nav.py#L33) · [walkcheck.mjs:44–136](../pipeline/walkcheck.mjs#L44) |

#### common.py

| Location | Value | Controls | Why | Scope | Verdict |
|---|---|---|---|---|---|
| [common.py:12–16](../pipeline/common.py#L12) | repo parent index 1, NAMMA_WORK or ../work, TORCH_HOME=work/cache/torch | Repository, work and torch cache paths | no record | General | Keep |
| [common.py:19–41](../pipeline/common.py#L19) | NAMMA_COLMAP, NAMMA_FFMPEG, NAMMA_FFPROBE, work/colmap/bin/colmap[.exe], PATH | Tool resolution order | 8839b13, exact search list no record | General | Keep |
| [common.py:44,61–68](../pipeline/common.py#L44) | .mp4, .mov, .m4v, .mkv, .avi, one child directory level | Directory discovery | a87d508, precise extension list no record | General | Generalize: accept supported codecs via probe or explicit clip list |
| [common.py:47–49](../pipeline/common.py#L47) | digit chunks, numeric sort, case-fold other chunks | Filming-order filename sort | no record | General | Keep: use explicit clip order first |
| [common.py:52–58](../pipeline/common.py#L52) | resolved path and file size | Input change fingerprint | a414831 | General | Generalize: hash or verified identity for file and settings |
| [common.py:71–88](../pipeline/common.py#L71) | COLMAP 3.11.1 Flickr100K 256K-word Faiss tree, NAMMA_VOCAB_TREE, cache/colmap, .part | Index identity and download fallback | 13d9512, exact asset choice no record | General | Keep: pin asset and validate cache |
| [common.py:91–93](../pipeline/common.py#L91) | NAMMA_MODELS, work/colmap-models, ALIKED model names | Unused model-path helper | no record | General | Drop |
| [common.py:96–127](../pipeline/common.py#L96) | HH:MM:SS, 2 digit prefix, last 30 lines, negative exit to 1 | Log mirroring and failure diagnostics | e2079e8 for exit propagation, exact tail no record | General | Keep |
| [common.py:130–148](../pipeline/common.py#L130) | 10 attempts, 0.5 s, chmod S_IWRITE on tree removal | Clear Windows read-only flags and retry locked paths | source comment 131–132, exact limits no record | Past incident | Keep: isolate platform retry |
| [common.py:151–156](../pipeline/common.py#L151) | UTF-8, JSON indent 2 | Sidecar format | no record | General | Keep |

#### folders.py

| Location | Value | Controls | Why | Scope | Verdict |
|---|---|---|---|---|---|
| [folders.py:18–25,28–49](../pipeline/folders.py#L18) | floorN/stairsA-B, R+number, GF=1 FF=2 SF=3 TF=4, nF=n+1, Bn=1−n, n>=1, 2 endpoint codes | Capture naming and floor keys | d07dfdc, 6005ec1, PLAN_28-30nov.md:220 | General | Generalize: explicit floor and connector IDs, keep names as ingest adapter |
| [folders.py:20,71–87](../pipeline/folders.py#L20) | 8 default frames standalone, <=window; ceil(count/2) assigns first half | Stairs can cross floor match groups near midpoint | 9d8440d, 795bd30, sfm.py:192 scales it by fps | Hostel-derived | Generalize: derive transition interval per clip from timestamps and floor observations |

#### frames.py

| Location | Value | Controls | Why | Scope | Verdict |
|---|---|---|---|---|---|
| [frames.py:21,36–44](../pipeline/frames.py#L21) | HLG arib-std-b67, PQ smpte2084; rotation mod 180, absent rotation 0 | Identify HDR and swap axes for display orientation | 8839b13, exact rotation rule no record | General | Generalize: use explicit decoded orientation and color metadata |
| [frames.py:22,85–94](../pipeline/frames.py#L22) | 4 candidates/window; even height; floor(t×rate), half-open dense intervals | Cadence, scan cost and output dimensions | 8839b13, 0652f6a for dense intervals, factor 4 no record | General | Decide by experiment: Sampling |
| [frames.py:23–24,53–65](../pipeline/frames.py#L23) | 960 px, blur >0.55, separable 1×9 and 9×1 kernels; flat image baseline 0 | Blur warning at reference width | 8839b13, exact settings no record | General | Decide by experiment: Sampling |
| [frames.py:47–50](../pipeline/frames.py#L47) | half width and height, area resize, 32-bit Laplacian variance | Sharpness ranking within each window | 8839b13, exact resize no record | General | Decide by experiment: Sampling |
| [frames.py:97–106](../pipeline/frames.py#L97) | CPU decode; Hable, npl=100, desat=0, BT.709 TV range, Lanczos, rgb24 | Decode and tone-map normalisation | STATUS.md:509, d07dfdc for CPU, tone-map numbers no record | Past incident | Keep: validate decode and compare HDR/SDR fidelity on supported phones |
| [frames.py:110–130,174–176](../pipeline/frames.py#L110) | 3 channels, floor index 0, one-based clip, c two digits, frame five digits, JPEG 95, time/blur 3 decimals, sharpness 1 decimal | Raw frame packing, ordering and JPEG output | 8839b13, exact widths and quality no record | General | Generalize: use manifest sort keys and full timestamps |
| [frames.py:136–139](../pipeline/frames.py#L136) | nonzero decoder exit or output more than 1.0 s short | Reject premature decode | d07dfdc, STATUS.md:509, 1 s rationale no record | Past incident | Keep: compare decoded video timestamps/duration |
| [frames.py:143–156](../pipeline/frames.py#L143) | 1.5/fps max gap, >=1.0 s | Group blur warnings; only base cadence used | 8839b13, exact cutoffs no record | General | Decide by experiment: Sampling |
| [frames.py:184–186](../pipeline/frames.py#L184) | one stair clip per end-to-end direction | Reject duplicate stair folder | a87d508, exact restriction rationale no record | Hostel-derived | Generalize: give stair path and clip distinct IDs |

#### ingest.py

| Location | Value | Controls | Why | Scope | Verdict |
|---|---|---|---|---|---|
| [ingest.py:28–44](../pipeline/ingest.py#L28) | four display aliases, ordinal exceptions 11/12/13, capture log column schema | Submission names and log fields | b1201d5, 6005ec1 | General | Keep: submission adapter |
| [ingest.py:47–51](../pipeline/ingest.py#L47) | SHA-256, 2^22-byte blocks | Byte identity on ingest | b1201d5, block size no record | General | Keep |
| [ingest.py:61–69](../pipeline/ingest.py#L61) | stair name, room name or FloorPlan_<floor> | Submission naming convention | b1201d5, 6005ec1 | General | Keep: submission adapter |
| [ingest.py:72–97](../pipeline/ingest.py#L72) | Apple and Android keys, suppress Apple make, date prefix 10 chars, embedded date then creation time then mtime | Device/date metadata heuristics | b1201d5, precedence no record | General | Generalize: preserve raw fields and identify unknowns |
| [ingest.py:89–97](../pipeline/ingest.py#L89) | photo set .jpg/.jpeg/.heic/.png, max dimension >=3800 → 4K, >=1900 → 1080p, rounded avg fps, 60 s/min | Presentation labels and duration | b1201d5, cutoffs no record | General | Generalize: give exact frame dimensions, timestamps and rational FPS |
| [ingest.py:114–143](../pipeline/ingest.py#L114) | # comments, tab or >=2 spaces, max 2 splits, filename suffix unchanged, photo n/a, R-first sort | Ingest map and CSV conventions | b1201d5 | General | Keep: submission adapter |

#### sfm.py

| Location | Value | Controls | Why | Scope | Verdict |
|---|---|---|---|---|---|
| [sfm.py:25,129–131](../pipeline/sfm.py#L25) | .jpg/.jpeg/.png and >=10 images | Input image formats and minimum size | 8839b13, minimum no record | General | Generalize: check usable observations and graph connectivity |
| [sfm.py:30,40–57,289–290](../pipeline/sfm.py#L30) | 50 verified inliers, same clip within --overlap exempt, otherwise drop | Weak distant pair filter, also clips crossing folders | 13d9512, e0f9ecf | Hostel-derived | Decide by experiment: Mapping |
| [sfm.py:31,233–236,256–257](../pipeline/sfm.py#L31) | 15 verified matches, 15 absolute-pose inliers, 0.15 inlier ratio | Relaxed local mappers and pose acceptance | e0f9ecf, 0652f6a, exact 0.15 no record | Hostel-derived | Decide by experiment: Mapping |
| [sfm.py:32,164–175](../pipeline/sfm.py#L32) | LAB mean L <70, CLAHE clip 3 and 8×8 tiles, JPEG 95 | Enhance dark frames for features only | 0652f6a rationale near original code, exact thresholds no record | Past incident | Decide by experiment: Mapping |
| [sfm.py:33](../pipeline/sfm.py#L33) | 2147483647 | COLMAP DB pair encoding | sfm.py:33, COLMAP format | General | Keep |
| [sfm.py:35–37](../pipeline/sfm.py#L35) | NAMMA_COLMAP_CPU=1, feature/match use_gpu=0 | CPU diagnostic execution | a35f15b, STATUS.md:5–8 | General | Keep |
| [sfm.py:80–95](../pipeline/sfm.py#L80) | >=10 cams, 3rd non-self neighbour (query k=4), >20× median gap | Deregister spatial strays before metric alignment | 4b5e12b, sfm.py:80–84 | Past incident | Decide by experiment: Pose guards |
| [sfm.py:147–155](../pipeline/sfm.py#L147) | exact filename set only | Saved DB reuse predicate | 0b611f5 | Hostel-derived | Generalize: include bytes, ordering, floor assignments, solver inputs and masks |
| [sfm.py:183–186](../pipeline/sfm.py#L183) | single_camera=1, OPENCV model, SIFT type | Shared intrinsics and feature backend for all clips | 8839b13, README.md:15 documents one lens | General | Generalize: group by lens, intrinsics, size and orientation |
| [sfm.py:189–194](../pipeline/sfm.py#L189) | round(8×base fps) frames | Nominal eight-second stair pair window in SfM | 9d8440d, d07dfdc, exact conversion rationale no record | Hostel-derived | Generalize: compare timestamps directly |
| [sfm.py:199–211](../pipeline/sfm.py#L199) | loop enabled=1, period 5 frames, 50 retrieval candidates; fallback only pairs beyond overlap | Loop candidates | 13d9512, exact candidate count no record | General | Decide by experiment: Mapping |
| [sfm.py:233–236,285–286](../pipeline/sfm.py#L233) | ignore redundant points=1, BA frame/point growth 1.3 each, max iterations 30 local and merged | Cut COLMAP adjustment work | 0652f6a, 30-iteration rationale no record | Past incident | Decide by experiment: Mapping |
| [sfm.py:238–261](../pipeline/sfm.py#L238) | map stride >=1, greatest piece only at index 0, always register again | Per-storey solve and addition of remaining images | 0652f6a, a87d508 | Hostel-derived | Decide by experiment: Mapping |
| [sfm.py:263–274](../pipeline/sfm.py#L263) | one DB copy and worker per floor, WAL TRUNCATE, first exception | Avoid locked database and abandon failed batch | 9ebe996, STATUS.md:43 | Past incident | Keep: isolated DB and bounded concurrency |
| [sfm.py:275–286](../pipeline/sfm.py#L275) | numeric floor order, merge from first, output sparse/0 | Merge sequence and COLMAP output layout | 0652f6a, a87d508 | General | Generalize: merge by measured overlaps and supported edges |
| [sfm.py:304–309](../pipeline/sfm.py#L304) | max(stride, ceil(n/cap) or 1), list sorted by filename, COLMAP output | Undistorted training subset | 13d9512, fabaa1a | General | Generalize: time and floor coverage instead of global index |
| [sfm.py:318–329](../pipeline/sfm.py#L318) | nonfinite or >1e100 ignored, precision 4/3/2/1 | Reprojection report sentinel and display | 616fce0, STATUS.md:10 | Past incident | Generalize: use documented unset validity convention |

#### align.py

| Location | Value | Controls | Why | Scope | Verdict |
|---|---|---|---|---|---|
| [align.py:35–54](../pipeline/align.py#L35) | +Y, opposite case diagonal 1/−1/−1, norm <1e-9, singular-value ratio <0.1 | Up vector rotation, fallback for low-turn paths | d0d3898, exact tolerances no record | General | Decide by experiment: Metric geometry |
| [align.py:57–71](../pipeline/align.py#L57) | radii 1×/2×/3×, >=20 points, 5th percentile | Local low surface beneath each pose | 13d9512, exact values no record | General | Decide by experiment: Metric geometry |
| [align.py:134–156](../pipeline/align.py#L134) | >=10 cameras per floor, plane via smallest SVD component and sign toward +Y | Camera-plane refinement assuming one phone height | 9d8440d, exact count no record | Hostel-derived | Generalize: adequate baseline, inlier support and gravity check |
| [align.py:159–167](../pipeline/align.py#L159) | 5th-percentile rough floor, radius 0.6×, clearance 0.3×, >=max(5,20% of cameras) | Search and minimum floor evidence | 13d9512, 9d8440d, exact values no record | General | Decide by experiment: Metric geometry |
| [align.py:172–187,217,235](../pipeline/align.py#L172) | cluster gap 0.5× rough height or 0.6× metric camera height, >=max(5,5%); plane radius 0.6× and band 0.05×, >=50 points, tilt <10° | Level grouping and optional no-floor-folder refinement | 13d9512, 9d8440d, exact values no record | General | Drop: remove implicit unlabelled fallback from the named workflow |
| [align.py:88–105,198–200](../pipeline/align.py#L88) | 4000 cells per dimension, count cap 5, blur σ1.5, first-order Sobel, 90 bins over 90°, five-bin smooth, yaw folded ±45° | Align dominant walls to grid and limit histogram memory | 8839b13, exact values no record | General | Decide by experiment: Metric geometry |
| [align.py:198–199](../pipeline/align.py#L198) | wall band floor min+0.3× to floor max+1.3× height, 0.02× height grid | Yaw estimation input | 8839b13, exact values no record | General | Decide by experiment: Metric geometry |
| [align.py:203–247](../pipeline/align.py#L203) | origin at first pose's nearest level, y=0, 1st/99th percentile bounds, 2–4 decimal output | Export provisional alignment and spawn | 8839b13, 9d8440d, exact percentiles no record | General | Generalize: final spawn uses an actual walkable level |

#### scale.py

| Location | Value | Controls | Why | Scope | Verdict |
|---|---|---|---|---|---|
| [scale.py:38,56–65](../pipeline/scale.py#L38) | 0.9–1.9 m below median camera | Plausible band for floor extraction | 237d526, STATUS.md:306–311, exact band no record | Hostel-derived | Generalize: estimate from taped camera height and observed variance |
| [scale.py:39,59–65](../pipeline/scale.py#L39) | 0.02 m bins, radius 0.6 m, >=50 points, ±0.05 m around winning bin | Local floor surface fit | 237d526, exact parameters no record | Hostel-derived | Decide by experiment: Metric geometry |
| [scale.py:40,124–130](../pipeline/scale.py#L40) | height max/min >1.10 | Reject floor scale mismatch | 61ce922, PLAN_28-30nov.md:222 | Hostel-derived | Decide by experiment: Pose guards |
| [scale.py:41](../pipeline/scale.py#L41) | exit 3 | Distinguish floor-scale refusal | 61ce922, 606dae5 for stop | General | Keep |
| [scale.py:47–52,91–106](../pipeline/scale.py#L47) | mean nonzero risers × steps /100, accept any measured consecutive captured pair, ratio of sums | Scale from one pooled adjacent-floor height fit | 237d526, 6005ec1 | Hostel-derived | Generalize: positive finite per-edge constraints with residuals and missing edges reported |
| [scale.py:109–123](../pipeline/scale.py#L109) | lowest-numbered surface to y=0, second one-floor rescale | Set origin and make camera height match tape | 237d526, 6005ec1 | General | Keep: solve once with measured constraints |
| [scale.py:132–156](../pipeline/scale.py#L132) | cm↔m /100, %×100; 1.5 m camera bounds pad, force spawn y=0, 0.001 m rounding | Scale report and viewer fields | 237d526, exact pad no record | General | Generalize: derive safe spawn and bounds from geometry |

#### foldcheck.py

| Location | Value | Controls | Why | Scope | Verdict |
|---|---|---|---|---|---|
| [foldcheck.py:26,41,59](../pipeline/foldcheck.py#L26) | 1.0 m | Minimum distance for a jump and an isolated pose | c90f268, exact cutoff no record | Hostel-derived | Decide by experiment: Pose guards |
| [foldcheck.py:27,41,59](../pipeline/foldcheck.py#L27) | 1.0 m/s | Allowed distance grows with gap duration | 2795e58, STATUS.md:74 | Hostel-derived | Decide by experiment: Pose guards |
| [foldcheck.py:28–29,43–49](../pipeline/foldcheck.py#L28) | dt >1 s, step >2 m, heading windows 1–4 s away, normalize ε1e-9, heading dot >0.7, movement dot <−0.5 | Detect long folded gaps missed by speed | c90f268, exact values no record | Hostel-derived | Decide by experiment: Pose guards |
| [foldcheck.py:30,105–120](../pipeline/foldcheck.py#L30) | exit 4, timestamp 0.1 s and distance 0.01 m report precision | Failure and evidence contract | c90f268, STATUS.md:130 | General | Keep |
| [foldcheck.py:31,57–81](../pipeline/foldcheck.py#L31) | at most 3, zero adjacent candidates and endpoints excluded | Deregister isolated pose errors | 3036b6c, STATUS.md:838,851 | Hostel-derived | Decide by experiment: Pose guards |

#### run.py

| Location | Value | Controls | Why | Scope | Verdict |
|---|---|---|---|---|---|
| [run.py:35–40,43–58](../pipeline/run.py#L35) | current Python, seven named redo stages, 1.30 m provisional, 3.0 fps target training | Stage orchestration and provisional defaults | 8839b13, 13d9512, a87d508, STATUS.md:121 | General | Generalize: align before metric sizing and sample training views per clip |
| [run.py:61–71](../pipeline/run.py#L61) | under 2 floors requires nonzero camera_height_cm, every floor named | Survey preflight | e2079e8, STATUS.md:121–123 | General | Keep: validate all required data before decoding |
| [run.py:109–126](../pipeline/run.py#L109) | storey prefix offset 6, node PATH, nvidia-smi or none | Discover parts and record environment | 237d526, a87d508 | General | Keep: pass explicit indexed part list |
| [run.py:129–143](../pipeline/run.py#L129) | 3.0 s link gap, mm:ss, tenths | Group lost poses for capture review | d942426, exact gap no record | General | Decide by experiment: Sampling |
| [run.py:156–185](../pipeline/run.py#L156) | median floor plane, first/last up to 8 placed poses, >0.3 m vertical or >1.5 m horizontal, >10% against one measured gap | Quick stairs endpoint and floor gap checks | 43ba974, exact tolerances no record | Hostel-derived | Generalize: time windows and tolerance from survey and capture error |
| [run.py:208–235](../pipeline/run.py#L208) | 95% by part and overall, one model, unplaced span >=1 s | Quick check warning and GOOD verdict | 43ba974, README.md:56–58, exact values no record | General | Decide by experiment: Pose guards |
| [run.py:277–289](../pipeline/run.py#L277) | runs/<id>[_check], compare input path/size, fps, width and dense only unless --redo | Resume and invalidation | a414831, a87d508 | General | Generalize: cache by stage input signatures |
| [run.py:284,292–295](../pipeline/run.py#L284) | 960/1920 px, map every 4/1, check 4096 SIFT features, full train stride max(1,round(fps/3)) | Fast vs production mode | 43ba974, 606dae5, STATUS.md:14, exact width/feature count no record | General | Decide by experiment: Sampling and Mapping |
| [run.py:297–307](../pipeline/run.py#L297) | people.json sentinel, always --levels-from-cameras | Mask cache and shiny-floor alignment path | 5a1ebd6, 281e869 | Hostel-derived | Generalize: validate cache, fit from geometry and survey |
| [run.py:311–315](../pipeline/run.py#L311) | LPIPS download always, grid on by CLI default | Evaluation and training policy | 237d526, 207be47, exact download policy no record | General | Generalize: opt in to pinned offline-capable metrics |
| [run.py:324–345](../pipeline/run.py#L324) | viewer/public/scenes/<id>, time in minutes, stage/report filenames | Export and report contract | 237d526 | General | Keep: publish after checks |

#### people.py

| Location | Value | Controls | Why | Scope | Verdict |
|---|---|---|---|---|---|
| [people.py:21–25,45–46](../pipeline/people.py#L21) | JPG/JPEG/PNG, COCO person=1, score >=0.5, per-pixel mask >0.5, dilation 1% width, mostly >0.5 | Detector policy and mask statistics | 5a1ebd6, round3_readiness.md:151–156 | General | Decide by experiment: People |
| [people.py:30–42,49–54](../pipeline/people.py#L30) | Mask R-CNN ResNet50 FPN v2 DEFAULT weights, CUDA else CPU, RGB /255, progress every 50 batches, JSON indent 1 | Inference, model/cache dependency and reporting | 5a1ebd6, exact model/interval no record | General | Generalize: pin weights and measure speed |
| [people.py:57–71](../pipeline/people.py#L57) | minimum 1 px, ellipse diameter 2r+1, black 0/white 255, precision 4 decimals | Keep-mask storage and dilation | 5a1ebd6 | General | Keep: preserve the convention, tune radius via People |
| [people.py:74–110](../pipeline/people.py#L74) | .png appended, OPENCV→PINHOLE only, nearest neighbour, border 255, CV_32FC1 | Undistort masks to match RGB | 5a1ebd6 | General | Keep: use the same transform for image and mask |

#### bilagrid.py

| Location | Value | Controls | Why | Scope | Verdict |
|---|---|---|---|---|---|
| [bilagrid.py:21–25](../pipeline/bilagrid.py#L21) | 16×16×8, 12 coefficients, identity 3×4, luma [0.299,0.587,0.114] | Grid resolution and RGB luminance guide | train.py:9–10 and bilagrid.py:1–4, 4b5e12b; exact size rationale no record | General | Decide by experiment: Exposure |
| [bilagrid.py:27–40](../pipeline/bilagrid.py#L27) | [0,1]→[−1,1], bilinear, border, align_corners true, mean squared TV across 3 axes | Differentiable colour lookup and smoothness penalty | bilagrid.py:1–4, exact interpolation rationale no record | General | Keep: if grid retained |

#### train.py

| Location | Value | Controls | Why | Scope | Verdict |
|---|---|---|---|---|---|
| [train.py:67–86,162,323–329](../pipeline/train.py#L67) | 11×11 Gaussian σ1.5 (largest odd window if small), SSIM constants 0.01²/0.03², valid coverage >=1−1e-7, 3 channels, empty window uses SSIM=1 in training | Masked and unmasked SSIM | 8839b13, train.py:60–65 | General | Keep: preserve metric definition and mask semantics |
| [train.py:95–114](../pipeline/train.py#L95) | 70% of available RAM, 4 bytes per pixel, /proc kB ×1024, psutil fallback, no probe means no test | Image-cache RAM guard | fabaa1a, STATUS.md:14, exact 70% no record | General | Generalize: estimate actual post-decode memory and report unavailable probes |
| [train.py:121–139,150–164](../pipeline/train.py#L121) | sparse/cameras.bin or .txt else sparse/0, PINHOLE only, mask .png or .jpg.png, nonzero means valid | Scene and mask loading contract | 8839b13, 5a1ebd6 | General | Keep: require consistent input model and mask format |
| [train.py:140–173](../pipeline/train.py#L140) | minimum 1 px per dimension, per-axis K rescale, OpenCV w2c/+Y, SHA-256 prepared inputs | Camera alignment and checkpoint fingerprint | 8839b13 | General | Keep |
| [train.py:174–182](../pipeline/train.py#L174) | >=2 views, every 8th name-sorted view held out from index 0, >=4 finite SfM points | Split and initialization minima | 8839b13, README.md:69 notes temporal bias | General | Generalize: hold out stretches and preserve enough view coverage |
| [train.py:186–191](../pipeline/train.py#L186) | radius max distance to mean ×1.1, floor 1e-4; refuse fully masked train view | LR scale and invalid-view policy | 8839b13, exact radius factors no record | General | Generalize: robust scale and explicit coverage guard |
| [train.py:197–211](../pipeline/train.py#L197) | cap via random subset, 3 neighbours (k=4), one KD worker, RMS distance ×0.1 with floor 1e-7, opacity logit 0 (0.5), random normalized wxyz | Seed Gaussian geometry from SfM | 8839b13, train.py:202 identifies MCMC preset | General | Decide by experiment: Training stability |
| [train.py:210–211,246–249](../pipeline/train.py#L210) | RGB /255, −0.5, SH DC /0.28209479177387814, 15 higher SH terms/colour, 45 SH rest, 3 scale values, 4 quaternion values, float32 | 3DGS SH and PLY format | 8839b13, train.py:243–244 | General | Keep: format conventions |
| [train.py:215–219,396,437–440](../pipeline/train.py#L215) | Adam rates means 1.6e-4×scene size, scale 5e-3, quaternion 1e-3, opacity 5e-2, SH DC 2.5e-3, SH rest ÷20; eps 1e-15, foreach false; means/grid decay 0.01^fraction | Optimization defaults | 8839b13, exact prescriptions no record beyond trainer adaptation | General | Decide by experiment: Training stability |
| [train.py:222–239](../pipeline/train.py#L222) | packed antialiased, near 0.01, far 1e10, implicit black | Rasterisation and packed API workaround | 8839b13, train.py:235–236, exact clip planes no record | Past incident | Generalize: derive clipping from scene and keep valid renderer API |
| [train.py:242–263](../pipeline/train.py#L242) | zero normals, finite parameters, .ply.tmp then replace | Atomic PLY output | 8839b13 | General | Keep |
| [train.py:266–282](../pipeline/train.py#L266) | unsaturated margins 0.5/255; <=65536 samples and >=16, rank >=4, output clamp [0,1] | Affine colour match for evaluation | 8839b13, exact sampling limits no record | General | Keep: report neutral separately |
| [train.py:285–300](../pipeline/train.py#L285) | AlexNet alexnet-owt-7be5be79.pth, auto uses cache, timeout 15 s, normalize true | Optional LPIPS metric | 8839b13, exact timeout no record | General | Keep: pin weights for comparable runs |
| [train.py:304–358](../pipeline/train.py#L304) | SH up to 3 at last completed step, RGB /255, MSE floor 1e-12, PSNR −10 log10, 3-column comparison, PNG indices 3 digits, log every 8 | Scoring and output policy | 8839b13, exact display and epsilon no record | General | Keep: preserve metric comparability |
| [train.py:363–372,565–577](../pipeline/train.py#L363) | checkpoint version 1, weights_only true, CPU checkpoint load, exact prepared-input hash; compare six resume settings | Rolling state compatibility | 8839b13 and train.py:18–22 | General | Generalize: validate all settings that affect continuation |
| [train.py:379–381,437–440](../pipeline/train.py#L379) | grid Adam 2e-3, epsilon 1e-15, warmup min(1,0.01+step/1000), MCMC refinement stops at horizon×25000/30000 | Appearance learning and refinement schedule | 4b5e12b, 8839b13, exact tune values no record | General | Decide by experiment: Exposure and Training stability |
| [train.py:398–418](../pipeline/train.py#L398) | CSV rows beyond checkpoint trimmed, exact step match, header step/loss/num_gaussians/time | Crash recovery for metrics | train.py:398–414, origin in 8839b13 | General | Keep |
| [train.py:427–454](../pipeline/train.py#L427) | uniform random crop, zero-size sentinel gives whole view, empty valid crop uses whole view, pixel centre +0.5, SH max 3 | Training sample and view grid | 8839b13, 5a1ebd6 for masks | General | Keep: sample only valid evidence |
| [train.py:455–464](../pipeline/train.py#L455) | 0.8 L1 +0.2 (1−SSIM), TV weight 10, scale penalty 0.01/scene size, means divided by at least 1; visibility via rasterized IDs | Loss and preservation of unseen geometry | 9e2048f, 56ba301, exact weights no record beyond base trainer | General | Decide by experiment: Training stability |
| [train.py:473–478](../pipeline/train.py#L473) | noise scales by means LR and divides by scene size² | Metric noise normalisation | 9e2048f | Past incident | Keep: scale-relative noise if retaining MCMC |
| [train.py:484–491](../pipeline/train.py#L484) | opacity >0.05 counts live, abort from step 3000 if live <0.02; checked at log interval | Detect collapsed training | e0f9ecf, train.py:487–488 | Hostel-derived | Decide by experiment: Training stability |
| [train.py:485,502,557–560,599–604](../pipeline/train.py#L485) | seconds floor 1e-9; bytes/GiB 2³⁰; disk reserves 10 GiB plus cap×62×4+16 MiB (eval) or cap×59×4×8+128 MiB | Timing and disk headroom | 8839b13, exact reserves no record; STATUS.md:71–74 records full-drive failure | General | Generalize: budget actual checkpoint/output bytes on backing volume |
| [train.py:547–551](../pipeline/train.py#L547) | VRAM <=8 GiB → 512 crop and recomputation, otherwise full and no recompute | Select low-memory training mode | 8839b13, exact values no record | General | Generalize: size from render memory |

#### storeys.py

| Location | Value | Controls | Why | Scope | Verdict |
|---|---|---|---|---|---|
| [storeys.py:31,108–115](../pipeline/storeys.py#L31) | 0.12 m below next floor, next floor must be ID+1 | Assign slab and storey geometry | 5ed47e9, exact 12 cm no record | Hostel-derived | Generalize: floor surfaces and actual adjacent floor IDs |
| [storeys.py:32,97–115](../pipeline/storeys.py#L32) | 1.2 m hull margin, >=3 stair poses, half elevation in stair hull | Partition stairs between floors | 5ed47e9, exact hull margin no record | Hostel-derived | Generalize: measured connector footprint and elevations |
| [storeys.py:55–82](../pipeline/storeys.py#L55) | share all touching stairs, require >=2 supporting views per point, symlink RGB and masks | Per-floor training input subset | 5ed47e9, 5a1ebd6 | General | Keep: retain view support and shared transforms |
| [storeys.py:86–95](../pipeline/storeys.py#L86) | fall back from tagged floor y to median camera y minus building camera height | Estimate missing level for merge | 5ed47e9 | General | Drop: require validated levels from metric stage |
| [storeys.py:124–137](../pipeline/storeys.py#L124) | merged PLY and nested per-storey neutral/corrected metrics, level precision 3 | Nav geometry and merge reporting | 5ed47e9 | General | Keep: evaluate exact product geometry |
| [storeys.py:149–175](../pipeline/storeys.py#L149) | CUDA, 3 scales/4 quaternion elements/15×3 SH rest, LPIPS off, SH interval 1000, 0 comparisons, 2-decimal scores, floor-only clean rows | Merged PLY scoring; format and report settings | 5ed47e9, exact SH override rationale no record | General | Generalize: read trainer config, compare by view ID and use disjoint views |

#### nav.py

| Location | Value | Controls | Why | Scope | Verdict |
|---|---|---|---|---|---|
| [nav.py:33,324–330](../pipeline/nav.py#L33) | blocked −32768, mm×1000, clamp [−32767,32767], little-endian signed 16-bit, origin 4 decimals | Viewer height codec | 8839b13 | General | Generalize: represent full building range without silent saturation |
| [nav.py:34,168–174](../pipeline/nav.py#L34) | 0.06 m neighbouring-floor search and speck height range | Off-path traversable height tolerance | 8839b13, exact value no record | General | Decide by experiment: Navigation |
| [nav.py:35,249–250](../pipeline/nav.py#L35) | 0.25–1.70 m body clearance band | Obstacle opacity integration | 8839b13, exact heights no record | General | Decide by experiment: Navigation |
| [nav.py:36,238–247,313](../pipeline/nav.py#L36) | 0.5 m same-surface tolerance | Layer deduplication and lower-layer hole guard | 8839b13, exact value no record | General | Decide by experiment: Navigation |
| [nav.py:37,236–247,324](../pipeline/nav.py#L37) | 4 layers, discard further distinct surfaces | Height slots per XZ cell | 8839b13, exact cap no record | Hostel-derived | Generalize: allocate from measured stacked surfaces |
| [nav.py:38,264–275](../pipeline/nav.py#L38) | 0.25 m foot path radius | Seed walked corridor width even without opacity support | 8839b13, exact width no record | General | Decide by experiment: Navigation |
| [nav.py:39,149–173](../pipeline/nav.py#L39) | sum alpha >=0.3, 0.02 m bins, [1,2,1] smooth, midpoint 0.01, support ±0.04 m | Local height selection | 8839b13, e83b1ab, exact values no record | General | Decide by experiment: Navigation |
| [nav.py:40,296–317](../pipeline/nav.py#L40) | enclosed gap <=2.0 m², nearest cell height, exclude where a lower surface or overhead obstacle exists | Fill missing shiny/plain floor evidence | 3ff8a26, exact area no record | Hostel-derived | Decide by experiment: Navigation |
| [nav.py:41–44,184–199,320–321](../pipeline/nav.py#L41) | seed band −0.4/+0.8 m, level search and snapping ±0.1 m, near-level override <0.1 m, search radius 0.2 m, median 5 frames | Find stable feet despite camera height or reflections | e83b1ab, a8d3e87, exact values no record | Hostel-derived | Generalize: use clip/time and measured floor evidence |
| [nav.py:45,49–80](../pipeline/nav.py#L45) | <=4 cells; 8-connected (3×3) and one-cell ring, adjacent height range <=STEP | Clear isolated blocked specks | 436e6bb, STATUS.md:516 | Hostel-derived | Decide by experiment: Navigation |
| [nav.py:46,84–111](../pipeline/nav.py#L46) | pit depth >0.1 m, >=5 of 8 inner and >=12 of 24 wide neighbours, radius 1/2 cells, exclude within LEVEL_SNAP of floor | Fill narrow stair-foot pits | a8d3e87, test_nav_seeds.py:66–78 | Hostel-derived | Decide by experiment: Navigation |
| [nav.py:219–223](../pipeline/nav.py#L219) | min alpha >0.02, max scale <0.25 m, extent pad reach+0.5 m | Select plausible floor splats and size dense grid | 8839b13, exact values no record | General | Decide by experiment: Navigation |
| [nav.py:227–234,266–271](../pipeline/nav.py#L227) | path lines for Chebyshev grid gap <int(1 m/cell), seed bridges up to 1.0 m in XZ, density ≈ half a cell, distance mask 5 | Join and widen path while limiting flood distance | 8839b13, exact thresholds no record | General | Generalize: interpolate only within one clip/verified joins |
| [nav.py:256–257,277–293](../pipeline/nav.py#L256) | floor fallback y=0, 4-connected flood, missing-evidence extension <=0.5 m near level | Bound false raised floors near sparse path | a8d3e87, exact 0.5 m no record | Hostel-derived | Decide by experiment: Navigation |
| [nav.py:333–343](../pipeline/nav.py#L333) | RGB base 30 and red path, VIRIDIS 200×t+40, height range floor 0.1 m, area counts unique XZ | Preview display and coverage log | 8839b13, exact values no record | General | Keep: diagnostic only |

#### export.py

| Location | Value | Controls | Why | Scope | Verdict |
|---|---|---|---|---|---|
| [export.py:21,79–87](../pipeline/export.py#L21) | 80,000,000 bytes per floor, retry SH 3→2→1→0 | Viewer download-size budget | 8839b13, exact 80 MB rationale no record | General | Generalize: choose tested asset budget and inspect quality loss |
| [export.py:24–32](../pipeline/export.py#L24) | Node PATH, expected Node 20+, clip rounded to 3 decimals, stderr tail 2000 chars | Spark converter interface | 8839b13, exact diagnostic limits no record | General | Keep |
| [export.py:35–51](../pipeline/export.py#L35) | 0.1 m spacing, 0.5 m/radian, position σ2 and forward σ9 frames, pitch gain 0.6, bounds [−0.4,+0.25] rad, 3 decimals | Tour sampling and smoothing | 8490fb8, 436e6bb, STATUS.md:515 | Hostel-derived | Generalize: use time/distance per clip and check the emitted route |
| [export.py:70–78](../pipeline/export.py#L70) | bottom −margin, top floor+3.5 m+margin, horizontal grid bounds±margin, exactly one PLY per floor | Clip extent and asset count | 8839b13, a8d3e87, 3.5 m rationale no record | General | Generalize: derive vertical extent from surveyed and observed geometry |
| [export.py:78,92–113](../pipeline/export.py#L78) | one-based display/file numbering, quaternion [0,0,0,1], metres/+y, first PLY as legacy splat, prepend index entry | Viewer manifest contract | 8839b13, a8d3e87 | General | Keep: maintain format or version it with viewer |

#### spz.mjs

| Location | Value | Controls | Why | Scope | Verdict |
|---|---|---|---|---|---|
| [spz.mjs:9,12,17–25](../pipeline/spz.mjs#L9) | Spark module under viewer/node_modules, SH default 3, opacity 0.02, SPZ version 3, 3+3 clip coordinates | Spark conversion configuration | 8839b13, exact opacity no record | General | Decide by experiment: Navigation for opacity and export completeness |
| [spz.mjs:13–15,27–34](../pipeline/spz.mjs#L13) | usage exit 2, count at decompressed byte 8 as uint32 LE, reject 0 | Format header and empty-export guard | 77129ef | Past incident | Keep |

#### checks.py

| Location | Value | Controls | Why | Scope | Verdict |
|---|---|---|---|---|---|
| [checks.py:27–50](../pipeline/checks.py#L27) | step 0.5 m, floor band 0.5–2.0 m, reach 2.5 m, trim 1 m each end, slice ±step/2, wall min 0.3 m and >=15 points/side, bin 0.05 and midpoint 0.025 | Straight corridor side wall estimation | c8876a3, exact settings no record | Hostel-derived | Generalize: use measured segment and confidence tied to wall evidence |
| [checks.py:55–61](../pipeline/checks.py#L55) | width-mode bins 0.05 m to max+0.1, median within 0.1 m of bin centre | Widths robust to wider openings | c8876a3, exact tolerance no record | Hostel-derived | Decide by experiment: Metric geometry |
| [checks.py:91–110](../pipeline/checks.py#L91) | exactly 2 flights; flattest 4 s window with >8 poses; first flight riser×steps | Landing tape check | c8876a3, STATUS.md:18,311 | Hostel-derived | Generalize: match a named landing and its actual measured segments |
| [checks.py:111–120](../pipeline/checks.py#L111) | trim 0.3 m up/down around floor camera planes, step 0.3 m, reach 1.5 m | Stair width proxy | c8876a3, exact settings no record, source warns handrail risk | Hostel-derived | Decide by experiment: Metric geometry |
| [checks.py:82–89,121–131](../pipeline/checks.py#L82) | literal corridor width/substring corridor, >=20 camera centres, same tape for every floor, cm×100 and 1 decimal | Choose corridor measurement target and format output | c8876a3, STATUS.md:20 | Hostel-derived | Generalize: associate each held-out tape length with one floor and segment |

#### walkcheck.mjs

| Location | Value | Controls | Why | Scope | Verdict |
|---|---|---|---|---|---|
| [walkcheck.mjs:19–40](../pipeline/walkcheck.mjs#L19) | viewer NavGrid, Int16×2 bytes, nav.bin fallback, mm/1000, y match <1e-3 m, missing input exit 2 | Load and place spawn on the exported grid | a8d3e87, exact tolerance no record | General | Keep: validate codec, dimensions and spawn |
| [walkcheck.mjs:44–80](../pipeline/walkcheck.mjs#L44) | 4 neighbours, one-cell movement, step epsilon 1e-4 m | Compare walker against step-only graph | a8d3e87, exact epsilon no record | General | Generalize: check both directions, multiple movement lengths |
| [walkcheck.mjs:83–117](../pipeline/walkcheck.mjs#L83) | 8-connected plan groups, collapse layers at one XZ, floor proximity <0.15 m | Summarize blocked places under actual collision | a8d3e87, exact floor tolerance no record | General | Generalize: preserve layers and floor IDs |
| [walkcheck.mjs:120–139](../pipeline/walkcheck.mjs#L120) | floor band ±0.15 m, minimum shown island 0.01 m², top 20, area/coordinates rounded 1–3 decimals | Reachability report | a8d3e87, exact values no record | General | Generalize: explicit floor membership and fail criteria |
| [walkcheck.mjs:140–150](../pipeline/walkcheck.mjs#L140) | raster classes 1/2/3/4, optional *_map.bin | Plan overlay sidecar | a8d3e87 | General | Drop: keep only if used for review |

#### walk_report.py

| Location | Value | Controls | Why | Scope | Verdict |
|---|---|---|---|---|---|
| [walk_report.py:19,23–46](../pipeline/walk_report.py#L19) | six RGB triples (230,120,30), (40,160,40), (40,40,220), (180,60,180), (30,170,200), (120,120,120); y-flip, 1 m pad, 1500×900 px target, +40/+80 canvas, 160 px legend stride, labels every 20, compression 9 | Debug plot styling, marker and text geometry (line 1px, radii 3/5px, text .35/.6/.5, grey 210, white 255 and black 0) | 9d8440d, 5ed47e9 for legend | Hostel-derived | Drop: obsolete interface |
| [walk_report.py:55–81](../pipeline/walk_report.py#L55) | all group fallback, source filename field, axes (0,2)/(0,1), p10/p90, 2–3 decimals, first two string-sorted floor keys | Photo-era path reporting | 9d8440d | Hostel-derived | Drop: replace with active capture diagnostics |

#### ply.py

| Location | Value | Controls | Why | Scope | Verdict |
|---|---|---|---|---|---|
| [ply.py:14–18,24–55,67–68](../pipeline/ply.py#L14) | standard scalar PLY types, binary little/big endian or ASCII, scalar-only, output version 1.0 LE | PLY format conventions | f68a2a4, STATUS.md:514 | General | Keep |

#### test_foldcheck.py

| Location | Value | Controls | Why | Scope | Verdict |
|---|---|---|---|---|---|
| [test_foldcheck.py:7–16,20–24,28–67](../pipeline/test_foldcheck.py#L7) | 20 m out/back at 0.5 m/s, 6 fps, 3 s turn, 1.4 m camera Y, gap pair cases 0–25 s, offsets 1.2/11.9/4 m, isolated index 100 | Synthetic motion and gap regression fixtures | c90f268, 3036b6c | General | Keep |

#### test_folders.py

| Location | Value | Controls | Why | Scope | Verdict |
|---|---|---|---|---|---|
| [test_folders.py:6–14,27–97](../pipeline/test_folders.py#L6) | 20 stair images, 6/5 floor images, sample GF/FF/4F/12F/basement names and edge pairs | Folder rule and naming fixtures | 795bd30, 6005ec1 | General | Keep |

#### test_nav_seeds.py

| Location | Value | Controls | Why | Scope | Verdict |
|---|---|---|---|---|---|
| [test_nav_seeds.py:15–54,97–108](../pipeline/test_nav_seeds.py#L15) | 0.05 m cells, origin (−1,−1), 0.175 m rise, 0.25 m tread, 16 treads, reflection −0.7 m at alpha 0.8 vs floor 0.5; seed 0, noise σ0.08, floor atol0.02, ascent atol0.01 | Synthetic storey, reflection and seed cases | e83b1ab, a8d3e87 | General | Keep |
| [test_nav_seeds.py:56–62,81–94](../pipeline/test_nav_seeds.py#L56) | floater y0.6 alpha0.6, bare foot y0.03 expected 0; 1×30×30 grid, two-cell speck vs six-cell block, edge and 0.15 m step | Floaters and obstruction fixtures | a8d3e87, 436e6bb | Hostel-derived | Keep |
| [test_nav_seeds.py:66–78](../pipeline/test_nav_seeds.py#L66) | viewer STAIR_FOOT fixture, 2×20×22, 0/2.781 m floors, one raised cell [0,10,11]→0.156 m | Real stair-foot failure regression | a8d3e87 | Hostel-derived | Keep |

#### test_people.py

| Location | Value | Controls | Why | Scope | Verdict |
|---|---|---|---|---|---|
| [test_people.py:9–44](../pipeline/test_people.py#L9) | 640×360/600×340 cameras, f500/480, principal 320/180→300/170, distortion [−0.12,0.03,0.001,−0.002], .001/.05 px tolerances, fixed /tmp output, 100×200 mask, 20×20 patch, 0.7 mostly case | Mask coordinate and summary tests | 5a1ebd6 | General | Keep: use temporary fixture directory |

#### test_ply.py

| Location | Value | Controls | Why | Scope | Verdict |
|---|---|---|---|---|---|
| [test_ply.py:14–42](../pipeline/test_ply.py#L14) | seed 0, 1000 mixed scalar vertices, endian and ASCII samples of 2 vertices | PLY round-trip fixtures | f68a2a4 | General | Keep |

#### test_spz.mjs

| Location | Value | Controls | Why | Scope | Verdict |
|---|---|---|---|---|---|
| [test_spz.mjs:10–38](../pipeline/test_spz.mjs#L10) | ../../work/scratch, single vertex x100/z2, logits 8/−3, unit quaternion, SH3, clip [−1,−1,−1,1,1,1], count at byte 8 equals 1 before clip | Empty SPZ and previous-good-output test | 77129ef | Past incident | Keep |

#### test_train_visibility.py

| Location | Value | Controls | Why | Scope | Verdict |
|---|---|---|---|---|---|
| [test_train_visibility.py:19–61](../pipeline/test_train_visibility.py#L19) | crop16/full0, seed42, two 4-point squares around z2, offsets x10/x20, 32² view and K f32/c16, 8 splats, steps100, penalty0.01, noise1, schedule30000, SH interval1000, atol1e-6 | Correct unchanged opacity for unseen splats and empty renders | 56ba301 | Past incident | Keep |

Inventory totals. 95 CLI flags, 154 constant and threshold rows, 26 special cases.
