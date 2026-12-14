# Namma Space | Round 3 decisions, 14 December 2026

Abhinav and Siddhant · mcarkade · TM-2B1D2B59B4C · in person at IIT Bombay

## 1. Goal

Show a visitor finding a real destination in the new venue. Start at a recognizable point, search by the name the organizers gave us, reveal why the straight route fails, walk the detour and arrive at the correct entrance. Repeat on the phone if physical alignment holds. Both people must be able to explain and run the whole demonstration.

## 2. Facts and sources

- **By 12 Dec** the [selection email](https://mail.google.com/mail/u/?authuser=f20251199%40hyderabad.bits-pilani.ac.in#all/1a251c3d32a4b510) asks for a [Techfest entry pass](https://techfest.org/passes). Abhinav confirmed both passes and registration are complete. Keep offline copies with student IDs.
- **By 13 Dec EOD** each member must file the [finalist form](https://forms.gle/QJo8cobkD1HRspgQ8) with the exact team ID. Both reported filing it. Keep confirmations. The [10 Dec jury email](https://mail.google.com/mail/u/?authuser=f20251199%40hyderabad.bits-pilani.ac.in#all/1a2608ee7149264f) specifies the five topics below. Check WhatsApp for time, joining details and updates.
- **16 Dec** capture the assigned venue and train after capture, per the coordinator's 8 Dec call with Abhinav. This is our team’s exception to the general 15 Dec reporting notice. Keep the coordinator details available. **17 Dec** show the venue live within the ten-minute pitch, then take five minutes of questions. The exact processing cutoff is unknown.
- Contest rules, page 4, [organizer record](reference/rules_and_organizer_answers.md) and [portal FAQ](reference/01_portal_and_group.md) define the weights below. The [illustrated problem statement](reference/problem_statement.pdf) describes the product. Desktop navigation is mandatory. On-site phone AR adds up to 10% and can lead to Juspay consideration. It guarantees neither an interview nor an offer.
- [Organizer answers](reference/rules_and_organizer_answers.md) allow human POI labelling and WebXR. Expect a rough plan, approximate dimensions and names on site. Construct our own input plan. Expect people and multiple floors. Ask before taping surfaces or filming restricted spaces.
- [Email guidance](reference/round2_guidelines_email.md) and [submission guidance](reference/round2_submission_guidelines.md) require original work, tool credits and commercial-use permission. No closed reconstruction service. No paid inference API is used. The original five-page limit, Drive layout and public-repository requirement belong to earlier rounds. No final deck format or new public-release requirement is established by the jury email.
- Use the [finalist handover](reference/round2_submission_guidelines.md#round-3-note-finalists). The organizers run our ZIP and Bash launcher on their GPUs without giving us SSH access. Follow the delivery and timing instructions they announce. The 5090 is for rehearsal and a backup where allowed. Keep the team repo private, the previous submission unchanged and the new venue local until authorized.

The [10 December jury email](https://mail.google.com/mail/u/?authuser=f20251199%40hyderabad.bits-pilani.ac.in#all/1a2608ee7149264f) asks how POIs are detected, labelled and placed. Show a real example and explain any human correction. The [field guide](print/round3-field-guide.pdf) covers both recording modes.

## 3. What the jury should see

| Scored area | Demonstration | Required evidence |
|---|---|---|
| Capture · 20% | Show a difficult turn, reflective floor or stair join and the decision to repeat or keep it | Plan, take log, matching video frame and on-site check |
| Reconstruction · 20% | Move sideways past the same doorway in 3D | Independent taped length, registration and build time from this run, visible limitations |
| Viewer · 20% | Walk freely, open a label, change floors, recover from pause | Test actual keyboard, mouse and projector offline. Record cold start and frame rate on that machine |
| Search and routing · 20% | Search a real name, show a blocked straight line and walk the route | Verify entrance and obstacle in person. Test all directed pairs and both directions of each stair |
| Pitch and questions · 20% | Explain capture, reconstruction, POI detection and review, walkability and routing, then building and campus scaling | Two timed runs and both people able to answer each topic |
| AR bonus | Walk a verified route in the same physical venue | Show alignment, drift at a third point, route recovery and arrival on the correct floor |

## 4. Evidence boundary

The older hostel viewer reached all 1,560 ordered trips among 40 manually checked places, including 800 across floors. Every route tests the grid. A wrong doorway can still be reachable. In the [plan experiment](plan_places.md), shape alone found 13 correct doors. Two **simulated** markers per floor raised this to 36. Use a third surveyed point as a check and inspect every pin.

The 11 Dec H200 run placed 5,857 of 5,920 frames and trained both floors in about 111 minutes before merged scoring failed. A later resume reached the checks but strict publication rejected the landing height. The 12 Dec GPU rehearsal unpacked and published the 40-second sample in 5 min 3 s. On 14 Dec an offline 5090 build finished in 2 h 38 min but duplicated the staircase. The new stair check flags that map. Verify the revised ZIP on the recapture. See [experiment 02](experiments.md) for the stage breakdown. Simulated AR checks are separate from walking with the OnePlus.

## 5. Decisions for the rehearsal

1. Choose the camera from the side-by-side image, tracking, sync, storage and endurance tests. DJI Osmo Mobile 7 received by Siddhant. Verify its shutter actually records exactly one mark. Use stock footage if tracking or quality fails.
2. Use real stand measurements and the plan first. Check the fit on a point withheld from the alignment. Test video detection on signs or objects from different viewpoints. Keep detection, labelling and placement evidence separate. Mark unverified doors by hand. Place names live in the survey by floor.
3. Protect time for a second mapping attempt, pin review, an offline replay and physical AR. Time the full hostel build on the 5090. A queue wait is not processing time. Use Sharanga for additional rehearsal runs when available, within the project scratch folder and cluster rules.
4. Keep GPU SIFT as agreed 10 Dec. The organizer rule concerns commercial use and credits. No organizer specified a matcher or container. Review [licences and notices](../docs/licences.md) for the actual handover.
5. Use the actual plan, access rules and jury instructions to decide which features to show. Enable [lift and building links](../viewer/README.md#optional-venue-features) only for verified connections. Separate wings can share a [surveyed plan](plan_places.md#if-wings-have-to-be-built-separately). A lift pin alone does not establish a step-free route.

## 6. Work and owners

| Work | First owner | Finish when |
|---|---|---|
| A · Capture | Abhinav | Both can film a floor alone. Stand timing, lanes, rooms and two-way joins pass field checks |
| B · Reconstruction | Siddhant | Compare recapture with the old hostel at matched views, including glare, stairs and any moving people. Check map bends, unobserved views, tape and time |
| C · Places | Siddhant | Compare logged stands and sheet detections against tape. Reconcile every floor and name in the exported site |
| D · Routes | Abhinav | Check a detour, wrong-floor search, each stair and return, manual walk and Guide me |
| E · AR | Abhinav | Record a measured OnePlus walk, drift and recovery. Arrange venue re-entry following export |
| F · Handover | Siddhant | Run the latest archive and image from a clean folder on the 5090 without network access. Verify publication, scores and served files |
| G · Viewer | Abhinav | Measure phone load and desktop fluidity. Test keyboard, touch, pause and projector with no internet |
| H · Venue | Both | Rehearse [the runbook](runbook_16dec.md) and adapt it to the actual slot |
| I · Pitch | Both | Build slides around one route, address all five topics and rehearse twice |
| J · Release | Both | Check rights, code revision, ZIP and image hashes, log, backup and exact instructions |

## 7. Day by day

- **Mon 14 · Before filming** Read the [capture steps](sop_round3_draft.md) together. Choose fixed landmarks. Printed targets are optional. Run [phone tests 1–3](phone_session_13dec.md) with the updated recorder before choosing the camera.
- **Mon 14 · Recapture** Check each floor and stair join while you can still refilm. Keep two copies of accepted originals, logs and measurements. Start the full 5090 build. Walk the existing hostel in AR, measure drift and save recordings.
- **Mon 14 evening to Tue 15** Use the results to improve tracking, reconstruction and navigation. Keep a working copy, retest changes and finish the [visual review](runbook_16dec.md#visual-review). Time the pitch twice. If access and time allow, rehearse in an unfamiliar building.
- **Tue 15 · Departure at 3 pm IST** Allow for the exam. Before leaving, run the final ZIP offline from an empty folder, verify the output and copy the ZIP and container image to the SSD. Pack and check both laptops, phone, hotspot, cables and display adapter.
- **Wed 16** confirm handover and return access, capture, process, review and deploy locally. Save all evidence from the chosen build. Update the deck and [technical document](../docs/technical_document.html) only with measured venue results.
- **Thu 17** check the slot and projector, rehearse the live route and the recovery, then present. If awarded a prize, check the portal form deadline of 31 Dec.

## 8. If time is short

Keep a connected route between real places available first. Refilm a broken join on site. Show isolated areas separately and disclose gaps if a join cannot be recovered. Never draw directions through missing floors. Keep an offline desktop copy and a clearly labelled recording of a real venue walk. If phone alignment fails, continue the live desktop demo. No recording substitutes for a required live demonstration.
