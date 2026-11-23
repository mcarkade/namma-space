# Smartphone capture SOP for indoor Gaussian-splat twins

**Recommendation:** use a stabilized, exposure-locked *main-camera RGB video* as the master capture, extracted later to sharp, overlapping frames; add an ARKit/ARCore RGB-D recording in parallel only if the phone/app records cleanly and its RGB remains usable. Walk a connected route through the whole building, with doorway and stair bridges, and add short room sweeps at two heights. A single orbit around each room is not enough. Treat the exact depth-app mode and export as a device-specific option to qualify before the event.

This draft targets R1 (one home/hostel) and a timed R3 multi-floor capture. It is a field SOP, not a claim that a particular phone has been tested. Organizers' supplied challenge details are taken from the team brief (not independently verified here).

## Evidence labels

- **Documented:** stated by the linked paper, official docs or app maker.
- **Practice:** commonly recommended capture practice; not a guarantee for this building/phone.
- **Estimate:** planning values calculated here. Measure the actual phone's bitrate, storage and room count in rehearsal.

## Why this capture shape

COLMAP's guidance emphasizes textured, sharp images and sufficient overlap, while Nerfstudio accepts videos and image folders and extracts video frames for processing. A video gives a simple path record, but using every video frame creates redundant, blurred samples; the proposed 2–3 selected frames/second is a manageable starting point, not a Nerfstudio requirement. For 3DGS, stationary backgrounds and view coverage matter; moving people can become floaters/ghosts. A corridor-only pass under-samples room interiors, and an isolated room orbit risks disconnected camera poses. Connect each room through its doorway and revisit a visible landmark on return (loop closure); on multi-floor routes, the stairs are the bridge, while a known length and floor elevation help recover scale.

**Practice decisions:** main lens over ultrawide for lower distortion and better pixel density; slow movement and sharp overlap over a high nominal frame rate; locked exposure/focus/white balance to avoid frame-to-frame appearance changes; EIS off when it visibly crops/warps the image, while retaining optical stabilization if the phone's OIS is clean. Do a short test and inspect the result: phones differ.

## Capture settings

| Setting | Starting value | Status / reason |
|---|---|---|
| Camera | Rear **1× main** camera; do not change lenses mid-chunk. | Practice. A consistent calibrated lens is easier to register. Use ultrawide only when the room is too tight, as its own separate chunk, and expect more distortion. |
| RGB | 4K (3840×2160) at 30 fps; use 1080p30 only if heat/storage requires it. | Practice; 4K preserves detail for frame extraction. 60 fps is not automatically better: it costs storage and may force shorter exposure/higher noise. |
| Shutter | Lock near 1/60 s at 30 fps if manual controls allow; do not go slower than 1/30 s while walking. | Practice; blur is more damaging than modest noise. Add light / slow down before raising ISO far. |
| Exposure, focus, WB | Lock after metering a mid-tone wall; focus around 1.5–3 m / room depth; set WB for the dominant light. Re-lock only at a major lighting zone and start a new chunk. | Practice. Prevents exposure pumping, focus hunting and color shifts; avoid clipping windows. |
| Stabilization | Walk smoothly; leave optical stabilization on if available. Disable electronic stabilization if it causes changing crop or geometric warping. | Practice; compare a 10-second test. Do not deliberately shake or whip-pan. |
| Recording | H.265/HEVC at high quality if the reconstruction pipeline supports it; otherwise H.264. Keep original video and a copy of any app-native project. | Practice. Confirm decoder compatibility before event day. |
| Frame extraction | Start with one frame every 10–15 frames (2–3 fps at 30fps), then retain only sharp frames; target about 70–80% adjacent image overlap. | Practice / heuristic. Image overlap depends on speed and scene; use a denser sample near turns, doors and distinctive features. |

**Free camera control:** Blackmagic Camera is a free iOS/Android camera app whose official product material describes manual camera controls, including shutter, ISO, focus and white balance. Device support and available controls vary; confirm main-lens selection, 4K, codec, stabilization and lock behavior on the actual handset. On iOS, the built-in Camera app supports exposure/focus lock (AE/AF Lock), but does not provide the same explicit manual control surface. Android Camera2/manual-camera apps vary by manufacturer. For R1, rehearse the exact phone/app combination instead of assuming a control exists.

## SOP A — R1 home/hostel rehearsal (about 12–20 minutes capture)

1. **Prep (2–3 min).** Clear clutter only if convenient; switch on stable room lights, open doors, remove moving fans from frame if possible, and ask people to stay out for the capture. Note phone model, lens, app, resolution/fps, codec, and free storage. Film a 10-second test, walk, stop, inspect focus/exposure and decode it once.
2. **Set anchors (1 min).** Mark the entrance and choose a visible fixed feature at each room/doorway junction. Measure one easy reference length (e.g. door width or a 1 m tape length). If using AR capture, briefly image a printed ArUco/AprilTag with known size beside that reference; do not rely on the tag alone for camera pose.
3. **Continuous connectivity pass (4–7 min).** Begin at entrance, hold phone at ~1.4–1.6 m, walk slowly around the perimeter/corridor and enter every room. At each doorway, pause, face into the room, then turn and capture the door frame and both sides; continue through to the next doorway without stopping video. End by returning to the starting view for loop closure. Use gentle turns, not a spin in place.
4. **Room detail pass (4–7 min).** In each room, make a slow broad arc along walls with ~1–2 m spacing, looking toward textured corners/furniture. Add a waist-height (~0.9–1.1 m) pass around desks/counters and a brief upward/downward tilt for ceiling corners and floor edges. Capture ceiling/floor in overlapping views; avoid long featureless ceiling-only sweeps. Do not walk backward near stairs/obstacles.
5. **Hard areas (1–2 min).** For windows, point obliquely so wall/frame remains visible; do not expose for the bright window and silhouette the room. Mirrors/glass: capture from an angle, include frame/wall context, and expect reflections to be unreliable geometry. Keep the phone out of mirrors. If a blank wall has no features, include adjoining corners/door frames and capture both ends of it; optional stationary image targets/markers can improve registration but must not obscure the scene.
6. **QA before leaving (2–4 min).** Check the full clip plays; inspect frames at every room, doorway, stair/transition and lighting change; reject blurry/blocked sections and re-capture missing bridges. Run a quick image-pair/pose registration (COLMAP/GLOMAP or chosen pipeline) if laptop/time permits, or use a contact sheet and coverage sketch: every room visible from at least 3 separated positions; every opening seen from both sides; start/end loop visible; ceiling and floor represented. Confirm one measured length and floor labels are recorded. Save originals and a short manifest.

## SOP B — R3 on-site multi-floor capture (about 35–55 minutes for ~2,000 m² / two floors)

**Before the clock starts:** assign one operator, one phone, one lens/app and one map note-taker if staffing allows. Get permission and a rough floor diagram/dimensions; label floors and room/zone IDs. Carry a power bank, microfiber cloth, printed known-size marker (optional), and tape/laser measure. Check storage: plan roughly 10–20 GB for video before any duplicate export. Prefer a low-occupancy window; if people are present, ask organizers to hold busy doorways briefly, walk behind/around people, stop and wait for a clear view, and record a second empty view of important features. Never depend on AI masking to fix a crowd.

1. **Settings & test (3 min).** Apply the capture table above. Lock exposure/focus/WB per lighting zone. Use the rear main camera. Note start time and floor/route. If app RGB-D recording is used, verify that color is still sharp and wide enough; run it as an optional parallel record only if it does not compromise the primary video.
2. **Ground-floor connected route (12–18 min).** Film one continuous route along the main circulation spine and into each major room/wing; include door jambs and a short view back through each doorway. Add a room arc and waist pass for each important space. At junctions, pause 2–3 seconds on a textured landmark. Keep similar camera height and pace. If the floor is too large for one clip, use per-zone clips, each with a 5–10 second overlap covering the same doorway/corridor landmark; record an explicit zone/clip sequence.
3. **Stair bridge (3–5 min).** Capture the stairwell before climbing: landing, each flight, handrail/wall details, both landings, and views back down/up. Move slowly and safely; never prioritize capture over footing. At the upper landing, capture the stair door and adjoining corridor in the same clip.
4. **Upper floor (12–18 min).** Repeat the connected spine and room-entry sequence. Revisit a stair landing/central landmark and note corresponding points across floors. If multiple stairs exist, use the second stair as an extra loop/constraint if time permits. Capture a measurable vertical reference (floor-to-floor rise or stair riser count × measured riser height) and one horizontal known length per floor.
5. **Coverage sweep (5–8 min).** Identify missed rooms or blank areas from a marked-up rough plan; capture missing doorway bridges, ceiling/floor transitions, both sides of critical corridors and at least one return view in each wing. For occupied areas, wait for movement to clear; if impossible, make a second pass from a different angle. Capture a short static clip of the empty architectural background where feasible.
6. **On-site QA (5–8 min).** On phone, verify clips open, focus is sharp, audio is irrelevant/optional, files exist and storage remains. Review contact sheets or seek a fast sparse reconstruction / pose map on laptop. Look for broken pose chains specifically at doorways, stair flights, dark-to-bright transitions, mirrors and featureless walls. If registration splits, recapture the transition with a slow shared view of both sides. Ensure clip-to-floor mapping, marker/reference measurements and route sketch are saved before leaving.

## Capture routes and tricky scenes

- **Arcs vs corridors:** use both. The perimeter/corridor path provides global connectivity; local arcs provide parallax and multiple viewpoints within rooms. A turntable-like orbit around a single object is useful for the object, not a complete room SOP.
- **Pose overlap and closure:** keep adjacent frames close enough to share textured details; avoid motion blur and pure rotation. See a scene from multiple positions and directions. Finish each zone by returning to a shared doorway/corridor view. Overlap is a visual condition, not a fixed percentage that guarantees COLMAP registration.
- **Ceilings/floors:** downward/upward tilts should overlap side-wall corners; hold still briefly while tilting. Do not record only horizontal eye-level strips. Ceiling lights and floor patterns can provide features; a blank white ceiling generally cannot.
- **Textureless surfaces:** connect blank walls to corners, trim, doors and furniture; move laterally to create parallax. Avoid adding temporary targets that are repetitive or move. Do not expect AI/depth to invent geometry unsupported by observations.
- **Lighting:** avoid walking from bright windows into dark rooms while auto exposure changes continuously. Lock per zone, use lights, slow down at transitions and create a new clip if exposure must change. Keep windows visible but not dominating exposure.
- **People:** best option is temporal: quieter hour, brief access control, or repeat a pass after people move. Segmentation/masking (SAM 2 video predictor or a detector such as YOLO plus tracking) is a post-processing aid, not a capture substitute: masks need review, people occlude background, reflections/shadows remain, and dynamic masks can erase real edges. Save unmasked originals.

## Multi-room, floors, scale and gravity

- **One continuous video vs chunks:** R1 can usually be one video. For a large R3 building, use per-floor or per-zone chunks with deliberate shared doorway/landing overlap and a route manifest. Chunking makes recovery and relocalization manageable; wholly isolated room clips can have no common coordinate frame. Process chunks, then align/optimize their shared features; use markers/measured lengths to set scale if image-only SfM leaves scale ambiguous.
- **Floor registration:** stair footage gives a visual bridge; record corresponding landing/corridor views on both floors and known floor-to-floor rise. If the stair is inaccessible/disconnected, use shared visible landmarks or a measured control baseline in each floor and register coordinates afterward. Do not assume separate floors align from gravity alone.
- **Gravity and metric scale:** ARKit/ARCore poses provide an estimated camera trajectory and gravity-aligned frame, but visual-inertial tracking can drift, relocalize or fail on blank/low-light surfaces. Preserve native poses/depth/intrinsics where available, but compare their trajectory to image SfM. A known-length ArUco/AprilTag or tape-measured baseline sets scale; gravity sets orientation, not global position or scale. A floor-plane estimate helps horizontal alignment but is not a substitute for measured elevation or checking sloped/raised floors.

## App and data choices (confirm on the actual release/device)

| Option | What it can contribute | Limits / qualification |
|---|---|---|
| Plain camera / Blackmagic Camera | Highest-quality conventional RGB video; manual exposure, focus and WB controls on supported devices. Easy universal fallback. | Normally no synchronized depth or per-frame camera pose. Preserve original metadata; estimate poses in COLMAP/GLOMAP. |
| Record3D (iOS) | Maker documents RGB-D video/point-cloud capture, .r3d recordings, glTF/PLY exports, USB streaming, and an optional paid extension for Wi-Fi streaming and RGB-D MP4 export. The data workflow includes RGB/depth and calibration/pose data for compatible devices. | Device capabilities/modes differ (TrueDepth vs LiDAR); output resolution, fps, depth confidence and RGB scaling vary by mode/app version. Inspect a short export for image dimensions, timestamps, intrinsics/poses and confidence fields before committing. Do not assume its RGB matches the native 4K camera. |
| Stray Scanner (iOS) | Raw RGB-D capture workflow (per project description), potentially useful for geometry and registration alongside RGB. | The open-source StrayRobots project describes itself as an app for collecting raw RGB-D scans on iOS. Verify the current build's export schema and whether it exposes per-frame RGB/depth/poses; do not assume its scan export is a conventional high-resolution video. Check the repository license and device requirements before team use. |
| Polycam | iOS/Android room/object capture paths; maker advertises LiDAR, photogrammetry and Gaussian splat capture depending on device/mode. Useful quick baseline and preview. | App-level model/splat export is not the same as a lossless RGB-D sequence with original frames, camera intrinsics and per-frame poses. Raw capture/export availability can depend on subscription and mode. Record screen/app version and separately save a camera video if RGB quality is important. |
| NeRFCapture | iOS capture app intended for radiance-field data; potentially useful if it exports calibrated images/poses for the chosen reconstruction pipeline. | Confirm current availability, supported phones, export schema, resolution, frame rate, pose convention, intrinsics, licensing and price before relying on it. Not enough stable official material was found in this research pass to quote universal values. |
| Android RGB-D equivalent | ARCore Depth API / supported depth-capable apps can provide depth and poses; Polycam and Record3D availability/features depend on current Android support. | Android depth is not equivalent to iPhone LiDAR and is device/API dependent. Keep main-camera RGB as master; test export and calibration. |

**No universal rate/resolution table is safe here.** For app captures, values depend on model, OS, lens, depth mode and release; maker listings often describe capability rather than guaranteed simultaneous RGB/depth throughput. Before event day, capture 30 seconds, export it, and inspect: RGB width/height/fps; depth size/encoding/confidence; timestamp count; intrinsic matrix/distortion; pose count/coordinate convention; scale units; and whether RGB was downscaled when depth was enabled. Record storage/minute. If an app does not export those items, classify it as a preview/reference scan, not the calibrated source.

## Time and storage estimates

These are planning estimates, not measured outputs. Assume HEVC at **30–60 Mbit/s** for high-quality 4K phone video (actual device-dependent), plus 10–20% overhead for parallel app recording/duplicates. Storage uses bitrate × duration ÷ 8.

| Scope | Capture estimate | Primary-video estimate |
|---|---:|---:|
| Three-room flat (roughly 70–120 m²) | 12–20 min including tests and QA | 2.7–9 GB at 30–60 Mbit/s |
| Two floors, ~2,000 m², people present | 35–55 min capture and QA; allow 60–75 min if access is busy or many small rooms | 8–25 GB at 30–60 Mbit/s |

At 2–3 selected frames/s, expect about 1,400–3,600 frames for a 12–20 minute flat session and 4,200–9,900 frames for a 35–55 minute building pass before blur/duplicate rejection. Extracted JPEGs can add several GB depending on quality and resolution. Confirm remaining phone/laptop storage before starting; do not rely on cloud upload onsite.

## Quick QA acceptance before leaving

- [ ] Every file opens; no missing/corrupt clip; floor/zone and route order are unambiguous.
- [ ] Sharp samples through the clip; no long motion-blurred/defocused run; no lens switch mid-chunk.
- [ ] Every target room has multiple separated viewpoints; every doorway appears from both sides; clip boundaries share a visible bridge.
- [ ] Return/loop view exists per zone; stair flights and both landings are captured; floor-to-floor height or riser count is noted.
- [ ] Ceiling, floor edges, window frames and important blank-wall corners have coverage.
- [ ] Moving people do not occupy every view of a critical background; note areas that need a quiet-hour revisit.
- [ ] At least one measured length per floor and floor labels are recorded; AR marker size is known if used.
- [ ] Contact sheet or fast pose registration shows no isolated room/floor component. If it does, recapture the shared transition now.
- [ ] If using RGB-D: export opens and has aligned color/depth, timestamps, intrinsics and poses; actual resolution/rate and file size were checked.
- [ ] Preserve original clips and native app exports; make two copies when practical.

## Sources (primary/credible; access date 22 Oct 2026)

1. Schönberger & Frahm, **Structure-from-Motion Revisited**, CVPR 2016 (COLMAP): https://colmap.github.io/ and capture/reconstruction tutorial https://colmap.github.io/tutorial.html — SfM pipeline and image collection considerations.
2. Nerfstudio official **Using custom data**: https://docs.nerf.studio/quickstart/custom_dataset.html — video/image input and data processing pipeline.
3. Nerfstudio official **Splatfacto**: https://docs.nerf.studio/nerfology/methods/splat.html — 3D Gaussian Splatting implementation and data expectations.
4. Apple ARKit official **Understanding world tracking**: https://developer.apple.com/documentation/arkit/understanding-world-tracking — visual-inertial tracking, world coordinates and relocalization concepts.
5. Google ARCore official **Depth developer guide**: https://developers.google.com/ar/develop/depth — supported devices, depth acquisition and limitations.
6. Blackmagic Design official **Blackmagic Camera**: https://www.blackmagicdesign.com/products/blackmagiccamera — supported platforms and manual camera controls; handset feature parity varies.
7. Record3D official site and features: https://record3d.app/ and https://record3d.app/features — .r3d, glTF/PLY and RGB-D MP4/USB streaming claims; feature page says the MP4 extension is paid, and recommends USB streaming for highest depth accuracy. No universal capture rate/resolution is stated.
8. Stray Scanner source repository: https://github.com/strayrobots/scanner — project description identifies an iOS raw RGB-D capture app; inspect current README/build, license and export details before use.
9. Polycam official help center: https://learn.poly.cam/ and plans: https://poly.cam/pricing — capture modes, exports and subscription-dependent features.
10. Meta official **SAM 2** repository: https://github.com/facebookresearch/segment-anything-2 — promptable image/video segmentation; segmentation quality still requires review.
11. GLOMAP project: https://github.com/colmap/glomap — global SfM alternative; input still depends on sufficient matchable image coverage.

**Source boundary:** exact per-app capture resolution, frame/depth rate, RGB downscaling, export schema and licensing are version/device-dependent. This document intentionally avoids quoting one numeric app spec as universal; the 30-second export audit above closes that gap on the selected phone. Likewise, the organizer-specific scoring/permissions in the brief should be retained as team-provided requirements unless an organizer document is separately cited.

