# Namma Space | Finale pitch, 17 December, 12:15 IST

In person at IIT Bombay. **10 minutes including the live demo, then 5 minutes of questions.** The deck `New SAC.pptx` (d04) has 10 main slides and 4 backup slides. The main slides run **8:40**, leaving 1:20 for a slow load or an interruption. Answers and evidence for the questions are in the [Q&A bank](qa_bank.md).

The jury asked about capture and tough areas, reconstruction and design choices, how places are found and placed, walkability and routing, and scale and deployment cost. Desktop navigation is mandatory. On-site phone AR is a bonus of up to 10%. We have no physical AR measurement, so slide 8 presents it as pending.

The viewer shows bundle `combined18`: the 5090 hall retrain and the cleaned corridor with 18 places. Model-specific facts live in one place: [Internal · final hall model](qa_bank.md#internal--final-hall-model).

## Setup, done by 12:00

| Item | Owner | State at 12:15 |
|---|---|---|
| Laptop A · deck and demo | Abhinav | Wi-Fi off, charger in, brightness at maximum. Deck open at slide 1 in slideshow mode. The final bundle served locally in a clean browser profile, open at **Lift 1**, nothing selected. Browser zoom raised for the jury. Alt+Tab switches between deck and viewer. |
| Laptop B · fallback | Siddhant | The same bundle, offline, already **inside the auditorium** at the entry by 3011, facing in, with directions to **Back row · far aisle** set. Untouched until needed. Evidence tabs behind it: posted plan photo, 3011 footage still, back-landing still, `metrics.json`, both routes logs. |
| Phone | Abhinav | In a pocket. Not shown unless a physical walk was measured before the slot. |
| Timer card | Siddhant | Stopwatch plus the checkpoints below. |

If a display is offered, mirror laptop A. If not, turn laptop A toward the jury. Nothing depends on a second screen.

## Roles

- **Abhinav** drives laptop A and the viewer. He speaks on slides 1, 2, 7, 8 and 10.
- **Siddhant** keeps time and speaks on slides 3, 4, 5, 6 and 9. He says "next" and Abhinav advances. He owns laptop B and calls the switch if laptop A fails.
- Each person rehearses the other's slides once. Either can run the whole demo alone.

## Checkpoints on Siddhant's card

| Clock | Should be | Signal |
|---|---|---|
| 1:25 | Slide 3, Siddhant starts | none |
| 4:20 | Slide 7, switch to viewer | tap the table |
| 5:20 | Inside the hall, first guided walk done | hold up 1 finger if late |
| 6:35 | Back on slide 8 | tap |
| 8:15 | Slide 10 | tap |
| 9:45 | Hard stop | say "time" |

## Script

Spoken lines are targets, not a word-for-word script. Hit the facts in bold.

### Slide 1 · 0:00–0:25 · Abhinav · Finding the back row

> "A friend has saved you a seat in the back row, on the far side of the New SAC auditorium. You step out of Lift 1, see two staircases and climb the nearest. **Both sets of doors at the top were locked when we visited.** We'll take you in through the side door that worked, 3011, and show why your choice of aisle matters."

### Slide 2 · 0:25–1:25 · Abhinav · How we filmed the route

- **Under 40 minutes for both areas.** Before filming: posted plan checked, signs photographed, camera height, door and stage taped.
- **Stock camera, 0.6× lens only, 1080p30 landscape, HDR off, held level at 1.40 m.** A short moving test clip first.
- Two complementary passes, one facing in and one facing out.
- **Turns:** keep moving round the corner so a landmark (the extinguisher) stays in common across frames. A pivot on the spot gives almost no depth. On plain walls, aim at the fire cabinet, a sign or a doorway, and film the reverse view.
- **Seats:** film sideways across the rows. **Ceiling:** a separate overhead pass.
- Before leaving, check the files and confirm which doors are usable.

> "Siddhant, show what can go wrong even when almost every frame matches."

### Slide 3 · 1:25–2:10 · Siddhant · A 21.5 m jump exposed a bad map

> "These two frames are **less than half a second apart**, 29.175 and 29.650 seconds, and show the same door. The first corridor map **placed 99.2% of frames** and still put these two camera positions **21.48 metres apart**. It flagged six jumps and gave us a duplicate entrance. A pathfinder routes to the wrong door perfectly well, so **we discarded that map**."

- Rebuilt from **four overlapping cuts**: the route, ceiling, door and its approach. Denser sampling through turns. Positions checked in time order.
- **2,924 of 2,924 frames placed, no jumps.** 3011 checked visually from both approaches; a local disagreement at the handle was corrected.

If asked about the times: the exact times come from the placed frames; the path report rounds its own timestamps.

### Slide 4 · 2:10–2:55 · Siddhant · Levelling a hall with tiered seating

- Sharp frames from video, about six per second and ten around difficult turns. COLMAP matches, triangulates and jointly refines cameras and points. That gives shape, not true level or scale.
- **One plane through the whole walk tilted the hall by 6.54°**, because the camera climbs the steps. We fitted **453 camera positions on the level front aisle** instead.
- **Scale from the 7 m riser span on the posted plan**, seven one-metre intervals. That span calibrates, so it can't also validate.
- **Held-out tape checks:** stage rise **43 cm taped, 43.3 cm in 3D**; door frame **120 cm taped, 119.4 cm in 3D**. Two local checks, not centimetre accuracy everywhere. Backup slide 11 has all five.
- Reference hall run: **2,215 camera positions, 626,025 points, 0.553 px** mean reprojection error.

### Slide 5 · 2:55–3:35 · Siddhant · The front aisle from the same camera position

- Left: the phone frame, lens distortion removed. Right: the browser render from the same camera matrix. **Compare the stage lip, wall panels and seat backs; point out where it softens** under the seats and around the lights.
- Gaussian splats: optimise centres, scales, opacity and view-dependent colour from the sparse points. A bilateral colour grid absorbs exposure changes between passes. Compressed to SPZ.
- **Edits, said plainly:** we removed splats inside measured surface footprints, and projected photographs onto the floors, steps, selected ceiling areas and doors. **These change what you see. Routing uses its own geometry.**
- This is a visual comparison. The training scores don't cover the edits.

### Slide 6 · 3:35–4:20 · Siddhant · Door 3011 connects the two walks

- **Two reconstructions, because we couldn't hold the door open** for a continuous view. We recorded a brief crossing and photographed the entrance.
- **An operator** read the signs, placed the stops and added search terms such as "back row right". Door numbers come from the building; the two landing names are ours. **Automatic sign reading was off for this build.**
- The label sits on the feature; the destination is where your feet go. Each stop passes three checks: **floor support, nearest-stop on arrival, and an arrival view that matches the photograph.**
- **18 places in the corridor and lobby, 10 in the auditorium**, including every fire point, extinguisher and emergency exit we filmed, and the evacuation plan. The two pins at 3011 link the scenes in both directions.

> "Abhinav, start at the lift."

### Slide 7 · 4:20–6:35 · Abhinav · Live demo

Alt+Tab to the viewer. It is already at **Lift 1**.

**One search, lift to seat (4:20–5:20)**

1. Press **/**, type `back row far aisle`, choose **Back row · far aisle**, then **Directions**. The panel reads *To door · 23 m*.
2. Press **G** (Guide me). While you walk, a light tint shows where you can walk; it fades when you stop (V turns it off). While it walks, name what passes: the reception desk, the stairs up to the locked doors, the evacuation plan, the turn into the passage, the wooden box beside 3011.
3. At 3011 choose **Enter auditorium** (or press **E** if the prompt was dismissed).
   > "The viewer kept the goal, so the visitor doesn't search again. The hall opens facing in."
4. The panel reads *18 m*. Press **G** again. At the landing, stop and show the arrival view across the seats.

**Wrong aisle (5:20–6:20), only if the clock reads 5:20 or earlier**

5. Press **/**, search `Back row · entrance aisle`, choose **Go there**. This is the landing a visitor entering by 3011 would naturally climb to.
6. Press **/**, type `back row right`, choose **Directions**. The panel reads *26 m*.
7. Press **M**. Trace the straight line across the seats and the route down, across the front and up.
   > "7.4 metres apart, but fixed seats are in the way. The route is **25.8 metres** by the aisles."
8. Close the map. Press **G**. After a few steps press **W** to take over, then **G** to resume.

**If later than 5:20:** do steps 5–7 only, skip the walk.

**Say once during the demo (6:20–6:35):** a **5 cm grid of supported floor heights, reviewed by hand**, an 11 cm body clearance, at most 30 cm up or down per move, and **A\* search that favours space away from walls**. Routing stays in the aisles because a folding seat can block a row.

Alt+Tab back to the deck.

### Slide 8 · 6:35–7:10 · Abhinav · Checking the route on a phone

- WebXR in the browser. **Mark two thresholds on the floor: Lift 1 and Tech Room 5456, 9.9 m apart.** The pair sets direction and position.
- Rejected pairs: under 3 m apart, spacing more than 12% off the model, or a height mismatch over 40 cm.
- **Check a third point, Door 1396, before correcting**, which measures the residual. Then keep walking to 3011.
- Tracking loss, resume and a known offset are **exercised in simulation only**.

> "**We have no on-site accuracy measurement yet**, so we aren't claiming one."

Only if a physical walk was measured before the slot: report the measured offset at 1396, any tracking loss or restart, and whether it arrived at 3011. Same 35 seconds.

### Slide 9 · 7:10–8:15 · Siddhant · What changes at campus scale?

- **Build and check one area at a time.** Link floors at measured landings or lifts and buildings at entrances. Search a campus directory first, route between links, then solve the local leg on the floor grid.
- A caretaker reviews changed names, access rules and closures. Version and test a changed area before replacing a working one.
- **Cost:** the first hall run took almost three hours on one H100. **Mapping about 151 minutes, training about 22.** At E2E Networks' listed **₹379.05 per H100 hour**, about **₹1,117**. We used university compute. Illustrative only: it excludes the corridor, iterations, labour, storage and traffic.
- The visitor's device renders static files. No GPU at viewing time.
- Commercial use: resolve the GPU SIFT licence or switch extractor and revalidate.

### Slide 10 · 8:15–8:40 · Abhinav · The view from the far aisle

> "The visitor asked for the back row once. The route kept that choice at the door, used the open aisles and arrived where they can see the seats. We can take another destination of your choice."

Stop. Leave the viewer one Alt+Tab away. Backup slides 11–14 are for questions only.

## If something goes wrong

Siddhant makes the call.

- **Laptop A freezes or the viewer fails.** Siddhant says "Switching machines" and turns laptop B round, within 15 seconds. Laptop B is already inside the hall with the far-landing route set: press **G** and continue from step 4. Don't go back for the lift leg. Slides continue on laptop A if it recovers; otherwise Siddhant gives slides 8–10 from memory with laptop B on the far landing.
- **Late at 5:20.** Skip the second walk (steps 5–7 only).
- **Late at 6:35.** Cut slide 8 to one sentence: "AR alignment is built and simulated; we haven't measured it in the room."
- **A juror interrupts.** One-sentence answer, then "We'll show that in the questions." Siddhant notes it on the card.
- **Hard stop at 9:45.** Say the closing sentence from wherever you are.

## Rehearse

Run all three before 12:00 on laptops A and B, offline.

1. **Full timed run.** One clean run against the card. Write the actual time at each checkpoint.
2. **Forced failure.** At about 4:50, mid-corridor, close the viewer tab on laptop A. Switch to laptop B and finish from step 4. Time the switch.
3. **Swap roles.** Siddhant drives the demo, Abhinav keeps time. Then five minutes of questions from the Q&A bank, each answering their own topics, followed by one round where the other person answers.

Before the first run, on the final bundle, repeat the passed checks: Lift 1 to Back row · far aisle in one search via Enter auditorium; the 25.84 m detour; W then G; dismiss the door prompt with Esc, then E; Exit to corridor back to Lift 1.
