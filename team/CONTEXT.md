> Historical record. Use the [current plan](MASTER.md) for Round 3.

# Namma Space: context for anyone joining (read this first)

## The competition

Techfest 2026-27, IIT Bombay, "Namma Space". Team mcarkade (TM-2B1D2B59B4C): Abhinav Pullela (lead) and Siddhant Singh. Turn ordinary photos or video of an indoor space into a 3D web app where a remote visitor walks around in first person, searches for a room or item, and gets the best walking path around obstacles.

- Round 1 (online, done): capture procedure (SOP), 3D reconstruction, free roaming in the browser. We qualified: 71 of 105 teams.
- **Round 2 (online, now): deadline 30 Nov 2026. We submit 28 Nov.** POI tagging, search, obstacle-aware pathfinding, demo video. Results 7 Dec.
- Round 3 (on site at IIT Bombay, 16-17 Dec): capture an unfamiliar multi-floor venue in one day, rebuild it, tag POIs from names given on site, live pitch. AR navigation is a bonus.

Sources, all in `team/reference/`: `problem_statement.pdf` (official slides), `round2_guidelines_email.md` (the 15 rules for Round 2, verbatim; breaking some means elimination), `rules_and_organizer_answers.md` (rules, timeline, organizer answers in the WhatsApp group). Research notes `01` to `06` are background from Round 1.

## Round 2 rules that decide everything

1. **Only our own capture.** Public datasets mean elimination. The Dr Johnson house (Deep Blending dataset) we showed in Round 1 must be gone from the site, repo, documents and video.
2. Real reconstruction from our photos. No hand-built or AI-generated geometry.
3. Complete rooms, several rooms, more than one floor. Little blur, few floaters. A map.
4. SOP detailed enough that different people get the same capture, with real capture examples and **raw capture video**.
5. Abstract and SOP together, **at most 5 pages**.
6. **Video narrated in our own voice** (no AI voice), covering the technical approach and the walkthrough. No narration means elimination.
7. Credit every tool with its licence; all must allow commercial use. We use no paid APIs, so no API cost analysis is needed; we state GPU time instead.
8. Abstract, code, video and demo must show the same thing. Realistic claims, backed by files in `reports/`.
9. Every link opens in an incognito window.

## What we have

- `pipeline/`: photos in, web scene out. `run.py` runs frames -> sfm (COLMAP 4.2.1, exhaustive matching, global mapper) -> align (metres, +Y up, storeys, scale from the measured camera height) -> train (gsplat 1.5.3, MCMC, 1.5M Gaussians, every 8th photo held out) -> nav (5 cm walkable grid per storey) -> export (SPZ, nav.bin, manifest). See `README.md`.
- `viewer/`: three.js + Spark static site. WASD + mouse, collisions, stairs, minimap and full map. Routes, POIs and search are being added now on branch `round2`.
- `docs/`: Round 1 abstract and proof-of-concept pages (built around Dr Johnson; being rewritten), and `capture_sop.html` (SOP v2, written 24 Nov for the new capture).
- `test/photos/`: 56 photos of a classroom we captured (sample data, our own).
- Live site: namma-space-mcarkade.vercel.app (still shows Dr Johnson; deploys only with Abhinav's go-ahead).

## What went wrong with our own capture, and the fix

Our capture is a two-floor hostel (640 iPhone photos, 0.5x lens): corridors, two common rooms, stairs. The two floors look almost identical, so matching every photo against every other folded floor 2 onto floor 1 (held-out PSNR 16). Reconstructing each floor separately works: floor A 23.27, floor B 25.96 PSNR at 30k steps (`u_instinct11-findings/findings.md`). Joining them afterwards at the stairs gave a 2.09 m floor gap where about 3.1 m is expected, and the scale was never checked with a tape.

The fix (`team/handoff_floor_matching.md`): photos sorted into folders per part of the walk (`floor1/`, `stairs1-2/`, `floor2/`, `stairs2-1/`); floors are only matched with each other through the stairs; one camera model for the whole building; then each storey trained separately in that shared frame and merged. Checked against tape measurements.

The capture also lacks ordinary rooms, so the hostel is captured again on 25 Nov under SOP v2, with rooms on both floors and raw clips filmed (`team/capture_25nov.md`).

## Who does what

- Siddhant (RTX 5090 laptop, Ubuntu in WSL2 on Windows, see `setup/wsl2.md`): pipeline, reconstruction, capture. Owns `pipeline/`, `setup/`, `reports/`, `test/`.
- Abhinav (Windows laptop): viewer, documents, video, submission. Owns `viewer/`, `docs/`, `README.md`.
- Narration: both, together, at the end.
- Day-by-day schedule and acceptance targets: `team/round2_plan.md`. Live state: `team/STATUS.md`.

## How we work

Rules in `team/README.md`. In short: branch `round2`; pull before work, push after each piece; everything shared goes through this repo (big files as release assets, never in git); write progress and questions into `team/STATUS.md`; no AI attribution; nothing public without Abhinav.

Older working notes from Round 1 and early November are in `team/reference/history/` (superseded; read only for background).

## Writing style for anything we submit

Plain, short, concrete. Real numbers from `reports/`. No hype, no claims we cannot show.
