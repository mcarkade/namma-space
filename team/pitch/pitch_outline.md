# 10-minute pitch outline (draft, 9 Dec)

How the final is scored (portal FAQ, `reference/01_portal_and_group.md:57–62`): SOP execution and field capture, reconstruction and visual quality, web viewer and UX, spatial search and path calculation, and pitch and technical Q&A, 20% each, plus a 10% bonus for on-site AR navigation, which "makes teams eligible for job consideration at Juspay". Every scored category needs a moment in the talk. So the order of the talk is: **show the venue, then show it working on a phone, then show why it is reliable, then the product.** Every number on a slide comes from `experiments.md` or the venue's `report.json`. Venue numbers are filled in on the night of 16 Dec.

Q&A answers: [qa_bank.md](qa_bank.md).

## Running order

| Time | What | Who / what is on screen |
|---|---|---|
| 0:00–0:40 | **Hook.** "This morning we filmed [venue] with one phone. Here it is." The page opens on the venue at the entrance. One line: *Google Maps walking directions, but indoors, from ordinary phone video.* | Laptop, viewer full screen |
| 0:40–3:00 | **The venue, live.** Walk the main corridor. Search "[POI on the other floor]". **Guide me** walks the route, up the stairs, to the door. Open the map and show both floors. | Laptop |
| 3:00–5:00 | **AR on the phone, live.** Stand at a taped mark near the stage. **I'm here**, **Mark**, then chevrons on the real floor towards [nearby POI]. Turn round: the hint says "behind you". Backup: the Sunday screen recording, if the stage floor defeats the hit test. | Phone mirrored to the projector (`scrcpy` over USB) |
| 5:00–7:45 | **Why it is reliable** (three slides, one problem each, with the number that proves the fix). | Slides |
| 7:45–9:15 | **The product.** Time and cost to map a building; who buys it; how it fits Namma Yatri. | Slides |
| 9:15–10:00 | **Close.** One slide of numbers. Thanks. | Slide |

## 5:00–7:45, the three slides

1. **Floors that never mix.** Two floors look alike: same doors, same tiles. Frames from different floors are matched only through the stairs videos. Each floor is mapped on its own, and the floors are joined on the shared stairs frames. Result: [venue] floors at [x.xx] m against [x.xx] m on the tape. Round 2 evidence: 3.008 m against 3.000 m taped (`experiments.md`).
2. **A map that lies is stopped, not shipped.**
   - Mapping is not repeatable: on our hostel test, 3 of 6 fresh maps folded or bent at blank-wall turns.
   - Two independent checks stop such a map before training:
     - the camera path must not jump;
     - the mapped camera must move as the phone's own motion tracking (ARCore) did, over every few seconds.
   - On all 19 of our hostel maps, the second check passed the 8 sound ones and stopped all 11 bad ones, including a 75 cm bend with no jump that the first check missed. That ran on simulated phone tracking; on the venue it runs on the real log.
   - A rejected map is rebuilt automatically, and the capture SOP removes the cause: turn wide, never face a blank wall.
3. **Metres you can trust.** Scale comes from the tape (the stair risers), not from a guess, and is checked against other taped lengths and against the phone's metres. The venue's error table goes here: [lengths, error %].

One line for the hand-over: "One command on any Linux GPU machine. The container is built from a recipe in the ZIP, checks the machine first, and resumes if stopped. It publishes nothing that fails its checks."

## 7:45–9:15, the product

- **Time to map** (venue numbers): [n] min filming, [n] h processing on [GPU], no LiDAR, no special hardware.
- **What it costs:** a phone, a gimbal, a tape and [n] GPU-hours (about Rs [x] on a rented [GPU] at Rs [y] per hour). Fill this in only from measured hours.
- **Who pays for it:**
  - **campuses and hospitals:** first-time visitors, wards, labs;
  - **malls and airports:** stores and gates;
  - **metro and rail stations:** platforms and exits;
  - **event venues:** Techfest itself.
- **Namma Yatri fit, the last 100 metres.** A ride ends at the kerb. The rider still has to find platform 3, ward B or gate 12. The same app that drops them off can hand over to indoor directions that start from the drop-off point. The building is mapped once from a phone video and kept current by refilming only the part that changed.
- **What we would build next** (only what the evidence asks for):
  - live progress of a build;
  - remapping one floor without touching the others;
  - AR that realigns itself on known places.

## Explaining AR in one minute (spoken, for judges who ask "how does the phone know where it is?")

> The phone already tracks its own motion. ARCore follows corners in the camera image and the motion sensors, so it knows how far it has moved and which way is up, in metres. What it does not know is where it is in *our* model. So the visitor tells it twice: "I'm here" at one named place, and "that spot over there" at a second one. Two points fix the only two unknowns left: which way the phone's world is turned, and where its origin sits in the model. Gravity already fixes up and down, and the tape already fixes the metres. If the two marks are not as far apart as the two places are in the model, we refuse them, because one mark was wrong. From then on, every phone position maps straight into the model. We route on the same walkable map as the 3D viewer, and draw the next few metres of route as chevrons on the real floor. The route is planned again whenever you stray more than 1.2 m from it. On stairs, the phone's height says which floor you are on. Tracking drifts slowly, so a Realign button re-marks one nearby place.

What was measured where:
- **Desktop Chrome:** the full flow with simulated tracking (`viewer/tools/ar_check.mjs`).
- **ARCore emulator:** a real WebXR session, marks within 0–6 cm, chevrons on the floor.
- **Hostel, on the OnePlus:** drift, shiny floors and the stairs are tested on 13 Dec. Until then, do not quote AR accuracy.

## Demo safety

- The scene is loaded and walked once in the presentation browser before going on stage. Have a second tab of the Round 2 hostel scene ready.
- Phone: charged, airplane mode with Wi-Fi off, the page already loaded (it then needs no network), `scrcpy` tested on the venue projector.
- If AR fails on stage: say why in one sentence (for example, "the hit test cannot see this glossy floor"), play the recording and move on. Do not debug live.
