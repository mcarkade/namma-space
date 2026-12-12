# Namma Space | Round 3 decisions, 12 December 2026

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
- The organizers proposed running one ZIP plus an unpack-and-run Bash script on their GPUs, with no SSH. Confirm the format, data limit, runtime, transfer route and whether the team build may be shown. Route technical queries through Techfest’s Doubt section. Keep the team repo private, the previous submission unchanged and the new venue local until authorized.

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

The 11 Dec H200 run placed 5,857 of 5,920 frames and trained both floors in about 111 minutes before merged scoring failed. A later resume reached the checks but strict publication rejected the landing height. The 12 Dec GPU rehearsal unpacked and published the 40-second sample in 5 min 3 s. A full multi-floor run of the new release still needs verification. See [experiment 02](experiments.md) for the stage breakdown. Simulated AR checks are separate from walking with the OnePlus.

## 5. Decisions before freezing

1. Choose the camera from Sunday's side-by-side image, tracking, sync, storage and endurance tests. DJI Osmo Mobile 7 received by Siddhant. Verify its shutter actually records exactly one mark. Use stock footage if tracking or quality fails.
2. Use real stand measurements and the plan first. Check the fit on a point withheld from the alignment. Use sign detection only where signs are legible. Mark unverified doors by hand. Place names live in the survey by floor.
3. Protect time for a second mapping attempt, pin review, an offline replay and physical AR. Measure Sunday’s wall time on the 5090. A queue wait is not processing time. Sharanga is a backup, within its shared-account rules and our Namma scratch folder only.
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
| F · Handover | Siddhant | Jobs 489585 and 492643 failed the full hostel release. Run the exact new archive and image from a clean folder on the 5090. Verify publication, scores and served files |
| G · Viewer | Abhinav | Measure phone load and desktop fluidity. Test keyboard, touch, pause and projector with no internet |
| H · Venue | Both | Rehearse [the runbook](runbook_16dec.md) and adapt it to the actual slot |
| I · Pitch | Both | Build slides around one route, address all five topics and rehearse twice |
| J · Release | Both | Check rights, code revision, ZIP and image hashes, log, backup and exact instructions |

## 7. Day by day

- **Sat 12** Abhinav is away. [Siddhant](STATUS.md) prints the [capture card](print/capture-card.pdf) and [markers](print/markers-M1-M12.pdf) at actual size. Check a 16.9 cm square.
- **Sun 13** read [the capture steps](sop_round3_draft.md) together and follow [the phone session](phone_session_13dec.md). Tests 1–3 precede the hostel recapture. Reserve about 2½ hours for tests plus filming and mapping checks. Transfer every file that day, keep two copies, start the 5090 build and save the image. Walk the existing hostel in AR and keep recordings. In the evening Abhinav starts the [visual review](runbook_16dec.md#visual-review).
- **Mon 14** compare results and fix failures. A separate timed rehearsal in an unfamiliar building is still unscheduled. Do it if access allows. Prefer a compact unseen floor, room and stair over another parameter sweep. Save the tested settings as a baseline, finish the visual review, practice questions and time the pitch. Adjust for new organizer instructions and the venue on arrival.
- **Tue 15** exam and 3 pm departure. Test the frozen ZIP offline from an empty directory before travel. Pack and verify the backup laptop, phone, SSD, hotspot, cables and display.
- **Wed 16** confirm handover and return access, capture, process, review and deploy locally. Save all evidence from the chosen build. Update the deck and [technical document](../docs/technical_document.html) only with measured venue results.
- **Thu 17** check the slot and projector, rehearse the live route and the recovery, then present. If awarded a prize, check the portal form deadline of 31 Dec.

## 8. If time is short

Keep a connected route between real places available first. Refilm a broken join on site. Show isolated areas separately and disclose gaps if a join cannot be recovered. Never draw directions through missing floors. Keep an offline desktop copy and a clearly labelled recording of a real venue walk. If phone alignment fails, continue the live desktop demo. No recording substitutes for a required live demonstration.
