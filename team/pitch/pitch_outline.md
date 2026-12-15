# Namma Space | In-person finale, 17 December

Abhinav and Siddhant have **10 minutes including the live demo**, then **5 minutes for the jury**. Start inside the new IIT Bombay venue captured on 16 December. Pick one visitor's trip between two official places. Show where they start, what blocks a straight line and how they recognise the destination.

Use the five questions in the [finalist notice summary](../MASTER.md) in order. The [problem statement](../reference/problem_statement.pdf) asks for free roaming, search, jumping to a place and obstacle-aware directions. The [finals FAQ](../reference/01_portal_and_group.md) gives 20% each to capture, reconstruction, viewer, search and routing, and pitch with Q&A. On-site AR is a 10% bonus. Keep the desktop walk even if AR works.

## Running order

The speaker leads each section. Abhinav drives the desktop by default. Siddhant changes slides, prepares the backup and signals the time. Swap roles in rehearsal. Both should be able to run the entire demo and answer every section of the [Q&A bank](qa_bank.md).

### 0:00 to 1:45 | Abhinav | How did we capture this venue?

- Open the live scene at the checked start. Name the venue, start, destination and obstacle. Walk a few steps with WASD and look around with the mouse before turning on any directions.
- Put the actual marked plan beside a short take or still of the difficult turn. Trace the route with the pointer. Explain how you surveyed rooms, measured scale, marked landmarks, logged takes and divided the work between two people. Use the camera and settings you actually used.
- Show how sideways separation gives depth. Cover each corridor both ways, include floor edges, keep a door or sign in view on wide turns and film through doorways. For stairs, show a separate take each way with corridor overlap at both ends. If there were crowds or glare, show the affected pass and how you recovered coverage.
- Point to a real capture log entry and its playback, take check and quick map verdict. Explain the decision to keep or repeat it. Hand over at a frame the jury can recognise in 3D.

### 1:45 to 3:45 | Siddhant | How did we reconstruct it and how good is it?

- Trace one architecture diagram. Sharp video frames feed COLMAP. Matching repeated details gives camera positions and sparse points. Solve each floor separately to reduce confusion between similar corridors. Shared stair frames tie adjacent floors together. Refine the cameras and points together, then set metres from the survey.
- Show one scale reference and a separate check if available. Explain the path test with a turn on the map. A jump can reveal a wrong match even with high frame placement. Give the actual attempts and any remaining warnings. Mention phone motion checks only for takes with usable logs.
- Explain the two outputs. The trainer adjusts small coloured 3D Gaussians to reproduce the views. The browser draws compressed splats for appearance. A separate height grid governs where a visitor can walk.
- Return live to the same view as the capture frame. Look along a door edge, move sideways and turn into the adjoining space. Point out what stays aligned and what changes. Give placed frames over sampled frames and the tape comparison. Keep any image score tied to its test views.

### 3:45 to 5:20 | Abhinav | How did we detect, label and place destinations?

- Follow one real place from the official list to the door. Show the evidence that located it, such as a sign, a mark recorded at the door or a traced plan. Say which steps ran automatically, which needed human input and how you resolved any ambiguous match.
- Show the plan fit or the mapped camera position, then the final pin on walkable floor. Give confirmed official places over the full list. Count automated suggestions separately from accepted pins.
- Press **/**, search by the starting place's name or alias and choose **Go there**. Click its label to show the name and floor. This jump sets the start. Now search for the destination and choose **Directions**. Keep the visitor at the start.

### 5:20 to 7:50 | Siddhant explains, Abhinav drives | How did we plan the walk?

- Press **M**. Trace the obstruction and the detour. Show both floor tabs and the connecting stair if present. Point to a narrow turn. By default, each 5 cm cell can store several foot heights. The map grows from the filmed path where it finds floor support and headroom.
- Explain why the line turns early. A* checks the walker's clearance, charges more near walls and keeps changes in step height. Close the map. Press **G** for **Guide me**. Take over with a movement key, then resume. Show the turn and arrival at the correct door. Choose a route short enough to finish this live.
- While walking, give the checked route count, including cross-floor cases if applicable. Distinguish simulated grid checks from routes physically walked. With only one floor, show a second obstacle or a different start.
- Reserve the final 30 seconds for AR only if demonstrated. With directions active, tap **Walk with AR**, stand on the first named point and tap **I'm here**. Aim at the second floor mark on the same storey and tap **Mark**. Follow the chevrons. Use a prepared venue clip if alignment or mirroring would exceed the slot. Otherwise use the time for another live search or a detour.

### 7:50 to 9:40 | Both | What would a building or campus take?

- **Siddhant** shows the actual crew time, processing time with machine and retries, and download size for this build. Explain the bottleneck. Floor mapping can overlap. Training runs one floor at a time, and the viewer opens the first visible floor while the rest load. More rooms add footage even at the same area.
- **Abhinav** traces a proposed campus trip from a drop-off to a room. Link entrances and paths between separate building maps, load the next section on demand and have a venue owner verify access and changes. Distinguish our verified entrance links from the proposed outdoor route network. Explain what needs a new capture versus a pin edit.
- Return to the live destination. Name the visible landmark that confirms arrival and summarise the coverage the team verified. Leave the final map ready for questions.

**9:40 to 10:00** is spare time for transitions. If behind, drop the optional AR segment and extra examples. Stop by 10:00. For the next five minutes, answer the question first, then point to the evidence or show it live.

## Prepare on 16 December

Follow the [venue runbook](../runbook_16dec.md) for commands and file locations. Keep the slides, [technical document](../../docs/technical_document.html), demo and answers tied to one accepted export. Identify whose machine produced it. Use the following as a checklist, leaving unmeasured results out of the talk.

| Evidence to keep open | What it supports |
|---|---|
| Capture log, survey, plan and take verdicts | Actual areas covered, missing rooms, settings, refilms, person-hours and the dimensions used to set scale |
| Build log, report.json, map attempts and checks.json | Wall-clock duration including failed attempts, machine, frame counts, warnings and signed errors on other measured lengths. Stage times alone can miss work before a restart. |
| Official list, plan_fit.json if used, marks or detection report, final pois.json | Source and corrections for the example pin, confirmed names over total, missing or duplicate places and any extra alignment pins |
| acceptance.json after final edits | Reachable area, stair checks, exact routes over ordered pairs, cross-floor pairs and failures. Keep physical walk notes separate. |
| Local site files, browser observations and phone recordings | Actual file sizes, device and load conditions, observed drift or failed tracking. Label every clip by location and device. |

## Rehearse the failures

1. On both laptops, serve the accepted export with `bash namma.sh --serve` and open [the venue](http://127.0.0.1:8080/?scene=venue) in a clean profile. Reload offline, check the actual display setup and confirm the final pins. If available, use `routes.examples` in `acceptance.json` to shortlist trips. Walk them in the viewer before choosing. Time one full run. Swap roles and repeat with a forced fallback and five minutes of questions.
2. If the preferred route fails, use a second checked route in the same venue. With fewer than two places, use a map waypoint and explain the missing coverage. If the viewer fails, switch to the second loaded laptop or play the verified local venue walkthrough. Identify playback aloud. Keep the MP4 on both laptops and the USB drive.
3. Live AR needs a successful physical walk, a supported phone, permission, a tested display connection and two real alignment points in the mapped space. A stage elsewhere cannot substitute. If tracking fails, use the venue recording or stay on desktop. Label any rehearsal footage by building. Emulator results cannot establish on-site performance.
4. If there is no usable venue export, show the actual venue input and where the run stopped. Label any hostel example as prior work. The live venue requirement remains unmet.
