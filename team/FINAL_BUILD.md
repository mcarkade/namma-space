> Historical record. Use the [current plan](MASTER.md) for Round 3.

# Round 2 final build

The 29 November capture covers the first and second floors, with a corridor and a common room on each floor. [Hostel v4](https://github.com/mcarkade/namma-space/releases/tag/scenes-hostel-v4) used all eight original videos. Full-resolution reconstruction placed 5,643 of 5,920 frames. Per-floor training finished, and the scripted walker reached both floors after a uniform scale adjustment using the taped 3.00 m floor spacing. Keep this release, inputs and checkpoints as a baseline.

## Public pipeline

The pipeline and its entry script must work with other captures that follow the documented input format. Supply capture paths, floor names and measured dimensions through arguments or the measurements file. The public README must give a new user the prerequisites, input format, one build command, expected outputs and verification steps. Check those instructions against the release code and the sample capture.

Keep public code and documentation focused on current behavior. Remove obsolete build paths after the clean run works. Keep teammate handoffs, local machine paths, dated experiment notes and one-off scene repairs out of the public release.

## Siddhant's side

1. Inspect the first-floor corridor source frames, camera poses and renders against one another. The median held-out PSNR was 17.2 dB, with a blank first render and smearing along the clip. Check registration, blur and exposure before deciding whether a targeted recapture is needed. Inspect both second-floor unreachable patches near the stair top. Check whether each patch is a real obstruction, a false surface or a gap in the map. Save views that show the fault and the fix.
2. Wire the working build into one supported command. From untouched videos and `measurements.json`, with an empty run directory, extract frames, reconstruct and join the floors, apply one uniform metric scale, train per floor, build the shared walkable map, and export the scene and reports. The exported manifest must carry the actual floor names. Use the taped floor spacing for this capture: camera-height alignment picked up reflections under the floor. Derive the transform from the input measurements and reconstructed camera planes. Keep measurements, floor names and room labels out of code defaults. Remove obsolete paths and experiment notes from the release code once the clean build works.
3. Complete the tape survey and annotate one top-view sketch per floor with the exact endpoints. Record both common-room lengths and widths, corridor length between identifiable features, corridor widths at two marked locations per floor, and clear door widths. Record camera height only if it can be measured with the original filming setup and identify it as a separate measurement. Keep the original capture and log, sketch photos and measurements together and share the location. Use independently measured lengths for scale error. The taped floor spacing is a build input.
4. Withhold a contiguous stretch of each video from Gaussian training. Record the clip and time ranges. Save PSNR, SSIM and LPIPS and a few reference/render pairs, including the first-floor corridor and stairs. Save stage timings, hardware, placed frames, scale checks and the walkcheck report from the same run.
5. Push the supported command, pin the code revision and link the new scene, checksums and reports in [STATUS.md](STATUS.md). Run the command from a clean output directory and record it exactly. Include runtime, input identifiers and the viewer launch command. Report any incomplete checks and the first failing step.

## Abhinav's side

- Verify the exported scene with the viewer's collision code and exercise both stairs directions in the browser. Check the corridor, common rooms and both problem patches, then label verified doors and destinations. Test POI search, routing and wall clearance. Record load time and FPS on an ordinary laptop.
- Verify that the final scene comes from the supported command and review the release code, setup instructions and sample capture. Prepare the five-page abstract, credits, results and links from the same build shown in the video and hosted viewer.
- The team records the demo with its own narration and footage of the capture procedure. Stage the Drive package and public repo snapshot for approval. Before submission, test the public links signed out and check the exact package names against the [organizer guidelines](reference/round2_submission_guidelines.md).

The build is ready when the supported command reproduces the scene, the corridor and stairs hold up in the viewer, both floors and their destinations can be reached, and the results have supporting evidence from that run.

## Round 2 submission

Use v4 to test tagging, search and cross-floor directions while the rebuild runs. Label the same physical destinations again on the chosen export and check their positions and routes. Record the chosen scene's load time, frame rate and route results for the abstract.

The capture team can finish the tape survey, photograph the annotated floor plans and prepare the untouched videos and their capture log now. Share three or four frames from the originals for the abstract. The demo editors can assemble the capture footage and narrate the method while the viewer is being checked.

Record the browser section on the chosen scene. Show the hosted URL, free walking through the rooms and stairs, the minimap marker, adding and naming a point of interest, searching for it and following a route around an obstacle. Keep the finished video between three and five minutes with the team's own narration.

Assemble the five-page abstract, capture folder and narrated video in the Drive folder. Add the hosted viewer and public `round2` branch URLs to the six-line `links.txt`. Use the organizer's filenames. Open all six links signed out and verify that the abstract, code, hosted scene and demo agree before submitting the Drive link.
