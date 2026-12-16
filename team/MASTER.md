# Namma Space | Round 3 decisions, 16 December 2026

Abhinav and Siddhant · mcarkade · TM-2B1D2B59B4C · in person at IIT Bombay

## 1. Goal

Show a visitor finding a real destination in the new venue. Start at a recognizable point, search by the name the organizers gave us, reveal why the straight route fails, walk the detour and arrive at the correct entrance. Repeat on the phone if physical alignment holds. Both people must be able to explain and run the whole demonstration.

## 2. Facts and sources

- **By 12 Dec** the [selection email](https://mail.google.com/mail/u/?authuser=f20251199%40hyderabad.bits-pilani.ac.in#all/1a251c3d32a4b510) asks for a [Techfest entry pass](https://techfest.org/passes). Abhinav confirmed both passes and registration are complete. Keep offline copies with student IDs.
- **By 13 Dec EOD** each member must file the [finalist form](https://forms.gle/QJo8cobkD1HRspgQ8) with the exact team ID. Both reported filing it. Keep confirmations. The [10 Dec jury email](https://mail.google.com/mail/u/?authuser=f20251199%40hyderabad.bits-pilani.ac.in#all/1a2608ee7149264f) specifies the five topics below. Check WhatsApp for time, joining details and updates.
- **16 Dec** capture the assigned venue and train after capture, per the coordinator's 8 Dec call with Abhinav. This is our team’s exception to the general 15 Dec reporting notice. Keep the coordinator details available. **17 Dec** show the venue live within the ten-minute pitch, then take five minutes of questions. The exact processing cutoff is unknown.
- Contest rules, page 4, [organizer record](reference/rules_and_organizer_answers.md) and [portal FAQ](reference/01_portal_and_group.md) define the weights below. The [illustrated problem statement](reference/problem_statement.pdf) describes the product. Desktop navigation is mandatory. On-site phone AR adds up to 10% and can lead to Juspay consideration. It guarantees neither an interview nor an offer.
- [Organizer answers](reference/rules_and_organizer_answers.md) allow human POI labelling and WebXR. Expect a rough plan, approximate dimensions and names on site. Construct our own input plan. The reserved slot is expected to be empty. Check the footage for people. Prepare for more than one floor and respect access restrictions.
- [Email guidance](reference/round2_guidelines_email.md) and [submission guidance](reference/round2_submission_guidelines.md) require original work, tool credits and commercial-use permission. No closed reconstruction service. No paid inference API is used. The original five-page limit, Drive layout and public-repository requirement belong to earlier rounds. No final deck format or new public-release requirement is established by the jury email.
- **16 Dec, confirmed on site by Abhinav.** Teams run their own reconstruction and present it live. IIT Bombay has no GPUs available for this event. The organisers require no file transfer. This supersedes the [earlier plan](reference/round2_submission_guidelines.md#round-3-note-finalists). Use Siddhant’s 5090 first. Keep the archive for repeatable local runs, the team repos private and the earlier submission intact.

The [10 December jury email](https://mail.google.com/mail/u/?authuser=f20251199%40hyderabad.bits-pilani.ac.in#all/1a2608ee7149264f) asks how POIs are detected, labelled and placed. Show a real example and explain any human correction. Use the [capture SOP](print/round3-sop.pdf), [technical abstract](print/round3-abstract.pdf) and [prep and venue runbook](print/round3-runbook.pdf). The first two pages of the runbook cover the morning checks and the recording slot separately.

### New SAC update · 16 December

Abhinav relayed the coordinator’s update. **Report from 8:45 am** for an early slot. Try to report before 2 pm. **Recording is strictly under 40 minutes for both areas combined.** Our planned stop is minute 37. This limits recording only. Use the [handheld field guide](capture16dec/new-sac-16-dec.pdf) for this slot. Follow the organiser's directions if anything changes.

The 15 December group used New SAC opposite DSSE. Check-in and check-out were on floor 2. Film the auditorium on floor 3 for reconstruction quality and the outer passages for navigation if the assignment stands. Process after checking out. A phone has opened the AR camera. We still need a walk to verify tracking and arrival.

[Venue sources and public finalist checks](reference/new_sac_15dec.md) do not establish the hall layout. Check the signs before choosing a route.

## 3. What the jury should see

**Internal rehearsal estimate, 15 December at 15:42 IST · 77/110.** The [published weights](reference/01_portal_and_group.md) still apply. The 15 December briefing identifies where to show quality and navigation. It gives no numerical split between the two spaces. Reassess after the slot instructions, the physical walk and the actual export.

| Area | Now | What earns confidence at New SAC |
|---|---:|---|
| Capture | 16/20 | Follow the SOP within the slot. Show the short moving camera test, two overlapping passes and how the operator recognised and repeated a weak turn. |
| Reconstruction | 13/20 | Move sideways in the auditorium. Compare seats, stage edge, a sign and doorway with the footage. Check a taped span, each clip's placement, all jumps and processing time. |
| Viewer | 18/20 | Open the assigned scene on the demo laptop, navigate freely, recover from a pause and repeat offline. Measure load and frame rate. Show floor controls only if relevant. |
| Search and routes | 17/20 | Verify all official places at their entrances. Follow a real detour from an outer landmark through the door and back. Check opposite doors, collisions and all directed pairs. |
| Pitch and questions | 13/20 | Two timed rehearsals after tuning. Both people explain capture, reconstruction, how places are found and checked, walkability and routing, and what scaling would cost. |
| AR bonus | 0/10 | Credit follows a physical walk. Show two-point alignment, offset at a third known point before correcting, recovery and the right arrival. |

The 45 m corridor jumps lower the reconstruction estimate by one. The verified entrance fixes and offline replay raise the viewer estimate by one. The newer export flags the failed map but cannot repair missing views. No physical AR score yet.

The internal target is 106 or more. The estimate is based on rehearsals, including an untested physical walk and untimed pitch. It does not predict a jury result. Use the hall and outer passages if assigned. Preserve the hostel as supporting evidence for multiple floors.

## 4. Evidence boundary

The older hostel viewer reached all 1,560 ordered trips among 40 manually checked places, including 800 across floors. Every route tests the grid. A wrong doorway can still be reachable. In the [plan experiment](plan_places.md), shape alone found 13 correct doors. Two **simulated** markers per floor raised this to 36. Use a third surveyed point as a check and inspect every pin.

The 11 Dec H200 run placed 5,857 of 5,920 frames and trained both floors in about 111 minutes before merged scoring failed. A later resume reached the checks but strict publication rejected the landing height. The 12 Dec GPU rehearsal unpacked and published the 40-second sample in 5 min 3 s. On 14 Dec an offline 5090 build finished in 2 h 38 min but duplicated the staircase. The new stair check flags that map. On 15 Dec the H100 placed 241/241 room frames in the 7 min 13 s rehearsal of code `38316b1`. The earlier clean release placed 5,857/5,920 frames on the two-floor walk and published in 3 h 24 min. The rechecked landing was 1.30 m against the survey assumption of 1.50 m. Both fresh 5090 attempts placed 7,629/7,689 frames but jumped at the same three door turns. Siddhant kept the maps and stopped before training. See [experiment 02](experiments.md) for the stage breakdown. Simulated AR checks are separate from walking with the OnePlus.

## 5. Decisions for capture and review

1. Use the stock OnePlus camera at 0.6×, landscape 1080p30, HDR off. Hold the phone in both hands. Use one lens throughout. No app or printed markers are required. WebXR works independently. Leave masking off unless people appear.

2. Enter official names by floor. Review entrances in the editor after export. If using a plan, check its fit at a point withheld from alignment. Treat sign, object and plan suggestions as candidates. Keep evidence of what was detected, named and checked by hand.
3. Protect time for a second mapping attempt, pin review, an offline replay and physical AR. Record the venue build time and any queue wait separately. Use Sharanga for additional rehearsal runs when available, within the project scratch folder and cluster rules.
4. Keep the agreed GPU SIFT path for the rehearsal. Its bundled licence is limited to education, research and non-profit use. Do not claim commercial clearance. No organizer specified a matcher or container. Review [licences and notices](../docs/licences.md) before the demo.
5. Use the actual plan, access rules and jury instructions to decide which features to show. Enable [lift and building links](../viewer/README.md#optional-venue-features) only for verified connections. Separate wings can share a [surveyed plan](plan_places.md#if-wings-have-to-be-built-separately). A lift pin alone does not establish a step-free route.

## 6. Work and owners

| Work | First owner | Finish when |
|---|---|---|
| A · Capture | Abhinav | Both can follow the SOP. Check the shared doorway, turns, signs and both saved clips |
| B · Reconstruction | Siddhant | Compare the auditorium with the recorded views of its entrances, seating and stage. Check map bends, unobserved views, tape and time |
| C · Places | Siddhant | Check every official destination against the actual doorway and test a correction on the served site |
| D · Routes | Abhinav | Check a detour, wrong-floor search, each stair and return, manual walk and Guide me |
| E · AR | Abhinav | Record a measured OnePlus walk, drift and recovery. Arrange venue re-entry following export |
| F · Local build | Siddhant | Run the latest archive and image from a clean folder on the 5090 without network access. Verify publication, scores and served files |
| G · Viewer | Abhinav | Measure phone load and desktop fluidity. Test keyboard, touch, pause, display and offline reload |
| H · Venue | Both | Rehearse [the runbook](runbook_16dec.md) and adapt it to the actual slot |
| I · Pitch | Both | Build slides around one route, address all five topics and rehearse twice |
| J · Release | Both | Check rights, code revision, ZIP and image hashes, log, backup and exact instructions |

## 7. Day by day

- **Tue 15** The 5090 offline sample passed. The longer hostel capture had repeated camera jumps at blank turns. The [Round 3 source](https://github.com/mcarkade/namma-space-round3/tree/round3) stays private.
- **Wed 16** Report from 8:45 am. Follow the [runbook](runbook_16dec.md), confirm the demo time and return access for AR, capture, process, review and deploy locally. Save all evidence from the chosen build. Update the [abstract](../docs/round3_abstract.html) with measured venue results. Rehearse twice after capture and tuning.
- **Thu 17** check the slot and presentation setup, rehearse the live route and the recovery, then present. If awarded a prize, check the portal form deadline of 31 Dec.

## 8. If time is short

Keep a connected route between real places available first. Refilm a broken join on site. Show isolated areas separately and disclose gaps if a join cannot be recovered. Never draw directions through missing floors. Keep an offline desktop copy and a clearly labelled recording of a real venue walk. If phone alignment fails, continue the live desktop demo. No recording substitutes for a required live demonstration.
