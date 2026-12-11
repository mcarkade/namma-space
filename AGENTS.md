# Namma Space: rules for anyone working in this repo, people and agents

Read `team/MASTER.md` first. It is the one plan: goal, facts, what is left, who does it and when.

The goal is first place at Techfest on 17 Dec, not a pass. Judge every piece against the best finalists and close the gap; nothing a judge sees may be "good enough".

Question every assumption and build on what is certain: the rules, what the organizers promise, and what we bring. Anything the venue may lack, such as signs, internet, a lift or a to-scale plan, may help but must never be required. When a fact is unknown, choose the most likely case, state it and carry on, so the plan holds in the worst plausible case.

## Rules learnt the hard way

1. **Nothing can be filmed again after the hand-over.** So every problem that needs refilming must be found on site: run `bash namma.sh <videos> <survey> --check` on each floor's videos as soon as they are copied, while the crew is still there. After that, failures degrade and never stop. A full build always ends with a scene you can open, and `report.json` lists what went wrong. Never add a check that stops a full build; add it to the report's problems instead. `NAMMA_STRICT=1` is for our own tests only.
2. **Never depend on one machine.** The organizers run our ZIP on their GPUs; our own build of the same footage runs alongside on Siddhant's 5090, with Sharanga as a backup.
3. **Show only what applies.** A control, option or direction appears only when the scene has it: a lift choice only with a lift, floor tabs only with two or more floors, the AR button only where the phone supports it.
4. **Plain words for users.** Use the survey's floor names ("Second floor") and place names. Never show internal codes such as SF, storey2 or exit 6.
5. **Say what was tested.** Say whether something is implemented, unit-tested, tested on the real phone, or tested end to end on venue-size footage. Don't round any of these up.
6. **The runbook is complete.** Every step on 16 Dec is in `team/` with its exact command and owner, so a fresh session with no chat history can run it.
7. **Simple for the crew.** The capture SOP is a sequence of steps with the rules built in, so nobody juggles rules while filming.
8. **Check what a change touches, in the real thing.** A new scene means re-checking places and routes. A collision change means re-checking routes and stairs. A release means running the exact ZIP from an empty folder. A video means watching it in full with sound. Passing tests prove only their part.
9. **Before saying done, find what the reader would otherwise have to catch.** Re-read the request and every question in it. Then fix the gap or name it.
10. No AI attribution in commits or documents. Never commit photos, videos, scenes or checkpoints. Repos stay private until Abhinav says otherwise.
