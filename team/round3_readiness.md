# Namma Space Round 3 readiness

## Desktop keyboard follow-up

On 1 December, T3 Preview opened the live hostel scene and pressed W, A, S and D while the viewer was playing and the canvas had focus. The page received trusted keydown and keyup events about 3–7 ms apart. W left the position unchanged. A, S and D each moved it by roughly 6–7 mm. M opened the map. W, A and S were tested while the mouse was captured.

The viewer samples held movement keys once per animation frame. A tap can begin and end between frames, or register for one frame and produce very little movement. The integrated preview test used taps. A separate Chrome test held each key for 450 ms and moved the player with and without mouse capture. The cause of Abhinav's physical-keyboard report is still open. The earlier fix for failed mouse recapture covers a separate case.

For Round 3, reproduce with short taps and physical key holds in T3 Preview and desktop Chrome or Edge. Record the actual key events, page focus, viewer state and distance moved. Test after Start, after closing Navigation and the map, and after switching away from the tab. Add a regression for any remaining failure before changing the controls.

## What to prove before the finale

1. Run a timed rehearsal on an unfamiliar two-floor space. Start from fresh phone captures and measurements with an empty cache. The submitted hostel build reused saved feature matches. Fresh mapping runs failed at two corridor turns. A later run on the same footage produced a comparable map after denser frame sampling and removal of one misplaced frame.
2. Prepare the proposed organizer handoff as a clean Linux GPU ZIP with one Bash entry point. Verify setup, stage timings, logs, resume, and rebuilding without the hostel's saved matches or developer paths. The organizers ruled out SSH and have yet to specify the final packaging and GPU limits.
3. Rehearse checking coverage and the stairs before leaving the venue, then tagging the supplied POIs, publishing the viewer, and walking real cross-floor routes in a clean browser. Time the complete loop through the live demo.

The public Round 2 branch at `a96c9e2` is the judge-facing snapshot referenced by the abstract. The separate keyboard maintenance snapshot is `f41d7f3`. Keep new Round 3 work in the private development repo while awaiting the finalist instructions. The competition lists on-site capture and processing on 16 December and the live demo and Q&A on 17 December. AR is optional bonus credit.

Sources: [public competition page](https://techfest.org/competitions/nammaspace), [organizer Q&A](reference/rules_and_organizer_answers.md), [submission rules and GPU note](reference/round2_submission_guidelines.md), [reconstruction results](STATUS.md).
