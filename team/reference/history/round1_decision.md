# Namma Space: Round 1 decision from the requirements

31 October 2026. Planning deadline: 1 November 23:59 IST, reported by Abhinav. The saved official PDF has the previous date.

## The result we need

A recognizable reconstruction of our captured home, usable for free first-person roaming in a desktop browser, supported by a repeatable capture procedure and an honest explanation of its limits. The official Round 1 walkthrough assigns SOP, reconstruction and roaming to this round. Search, POI tagging and optimal obstacle-aware routes belong to Round 2; AR is a finale bonus.

The saved organizer answer also says to focus on large spaces, multiple rooms and floors. That remains our target. A small single-room demo is a fallback with reduced scope, not an equivalent completion of that target.

Deliverables in the official PDF, page 9: a technical abstract PDF of at most five pages; PoC document with a working viewer link; a 3-5 minute demo covering scope, capture and walkthrough; a code repository with rebuild instructions and sample data in a test directory. These go in one link-viewable Google Drive folder for the portal. Judging names SOP/pipeline soundness, visual quality/fidelity, viewer performance, documentation/video clarity. No numerical Round 1 weights appear there.

## Why the pipeline has separate acceptance steps

First recover where the cameras were. Then fit an appearance model to those views. Then supply movement constraints and browser delivery. A splat can look convincing from its training views while having poor geometry away from them. A nav grid grown from a camera path can exist even when the splat model is empty. Each stage needs its own evidence.

Our house has two observed failures: disconnected camera models and a collapsed trainer. Re-capturing alone cannot fix the trainer. Reducing a match threshold can join more frames while also adding wrong connections. Neither more registered frames nor a completed training process is enough.

## What the research supports

- COLMAP's official capture advice calls for texture, overlap and different viewpoints. More near-identical frames cannot replace missing doorway coverage. Use one consistent lens/calibration and inspect transitions. Source: https://colmap.github.io/tutorial.html#structure-from-motion
- gsplat has an open report of MCMC failure at large scene scale. That report documents a failure, not a universal remedy. Source: https://github.com/nerfstudio-project/gsplat/issues/542
- A third-party corridor project reports that lowering opacity regularization stabilized its MCMC run. It used robot VIO and a separate LiDAR collision model. Its result supports a controlled trainer experiment, not a claim that our phone-only house is solved. Source: https://github.com/asdfut/eb-gaussian-splatting
- Normalized coordinates are used by gsplat's reference trainer. Our current trainer instead compensates for scene size in position noise and scale regularization. Those implementations need matched-input comparison if the house test still fails. Source: https://github.com/nerfstudio-project/gsplat/blob/main/examples/simple_trainer.py

The earlier research also considered VIO capture apps and learned pose methods. They introduce new capture/export, licensing or deployment work with no demonstrated end-to-end result on our house. I would not make them the critical path the day before submission.

## The chosen next action

Keep the existing open-source COLMAP, gsplat and web-viewer stack for the next controlled tests. This is a bounded recovery decision based on reusable data and code, not a claim that the design is already reliable.

1. Test the lower opacity penalty for 5,000 steps on the exact saved house scene. Preserve the input and use a fresh output. Accept from renders, loss trajectory and geometry together.
2. Re-map the existing match database with nearby-frame links enabled, keeping the strict model. Compare the actual room layout and stair connections as well as registration.
3. Train a quick candidate from the largest correctly connected model. Open it and test the real walking workflow. Record omissions.
4. Once that candidate passes, retain it and spend remaining compute on the full-resolution version. Run GPU-heavy jobs sequentially.
5. Re-film missing joins only when inspecting their images/matches identifies an actual coverage failure. Test one connection before repeating the house capture.
6. Finalize documents and the required video around the accepted artifact. Show actual free roaming, not only automatic camera playback.

Runnable steps and the files Siddhant should return are in `handoff/5090_next.md`.

## Limits of the evidence

The previous local sample run reported better registration across two models and a stable short training run. Its scratch artifacts were deleted before the interruption, so it cannot serve as retained building acceptance evidence. The house rerun with the new penalty has not been received. The four CUDA regressions passed again during this continuation; they only cover unseen-geometry behavior. Multi-floor reconstruction, scale, collision behavior and browser performance must still be accepted on the chosen house artifact.

The current abstract and PoC are drafts with placeholders and statements about floors/stairs that exceed this evidence. Keep them as working sources until the final scene is selected. Do not submit them unchanged.
