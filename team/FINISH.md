# Finishing Round 2

The runbook for whoever finishes: Abhinav's Claude, Siddhant's Claude, a GPT agent or a person. Read this, then the newest entries at the bottom of `STATUS.md`. `PLAN_28-30nov.md` has the full rules and background.

Deadline: about midnight IST on 30 Nov (confirm the exact time on the portal). Submit 30 minutes early.

## Rules that cannot bend

- Only our own capture is ever published. The Dr Johnson scene (Deep Blending, a public dataset) must not be on the live site or in any deployment. Public datasets mean elimination.
- Raw videos are uploaded unedited (no trim, filter or re-encode). Exception under discussion: `R02_SF_Corridor` shows a person from behind at about 1:51 (see STATUS). Abhinav and Siddhant decide before that file is uploaded.
- No AI attribution or co-author lines anywhere: commits, PRs, documents, video.
- Nothing is deployed, made public or submitted without Abhinav's explicit go-ahead.
- Never commit photos, scenes or checkpoints. Pictures under 1 MB are fine.
- Public text has no internal notes, dates or team chatter.

## Where things are

- **The pipeline is COLMAP for camera positions, then gsplat for training, run by one command.** Its inputs are the raw videos, named by the SOP (`R<nn>_<floor>_<place>`), and `measurements.json`, filled in from the taped survey per the SOP. The command runs every stage, including the 2–3 h of camera positions, a fold check that refuses a broken map before training, training per floor, the walkable map, export and checks. It writes `report.json`.
- **Scene shipped unless a better one lands:** `hostel29-diag`, on the release `scenes-hostel-diag`, with its 40 POIs as `pois.json` beside it. It passes the fold check; renders are in `team/qa/diag_path_*.jpg`.
- **Better builds:** v7 (`hostel29-v7`) is a clean run of the trimmed command from the original videos. If the fold check refuses its map, v8 follows, one run at a time.
- **POIs:** `team/floorplan.json` (names and order for both floors) and `team/floorplan_1xx.png` / `floorplan_2xx.png`.

## When a new build lands (drop-in replacement)

1. Siddhant's side publishes a release with the scene zip, `SHA256SUMS`, `report.json`, walkcheck and path check.
2. **Move the POIs to the new build.** Both builds come from the same video frames. Fit a rigid transform (rotation about the vertical, translation; scale should be 1 ± 0.01) between the two builds' camera centres for the same frame names. Apply it to every POI position, then snap each to the nearest walkable spot. Reject the transfer if the fit residual is over 0.15 m. Publish `pois.json` with `SHA256SUMS_pois` on the new release. Siddhant's side has the sparse models needed.
3. Stage and check it, from `viewer/`:
   `node tools/stage_release.mjs --release <tag> --scene <id> --name "Hostel, first and second floors" --out <dir>`
   It verifies checksums, builds a site holding only that scene, validates the POIs, routes every pair and renders 24 views along the path. Every line must say PASS.
4. Compare it with the shipped build: the 24 path views side by side, held-out PSNR per floor, walkcheck, fold check. Ship the new one only if it is at least as good everywhere and clearly better somewhere. Write the comparison in STATUS.
5. With Abhinav's go-ahead: `vercel deploy --prod <dir>`. Then remove older deployments that contain Dr Johnson. Check in an incognito window that the site loads our scene and that `/scenes/drjohnson/manifest.json` returns 404.

## Remaining, in order

| # | Task | Who | Done when |
|---|---|---|---|
| 1 | Review `cleanup` (`9ebe996` or later) and merge it into `round2` | Abhinav's side | merged; README sample command runs |
| 2 | Choose the final build (step 4 above) | Abhinav's side | choice in STATUS |
| 3 | Door-width scale rows: door widths in the model against the taped 96.5 and 127 cm | Abhinav's side | rows in the abstract's results table |
| 4 | **Deploy** (step 5 above) | Abhinav's side | **Abhinav's go-ahead**; incognito check |
| 5 | Ordinary-laptop numbers: open the live site with `?debug=1`, read FPS and load time | **Abhinav** | numbers with the device named |
| 6 | Abstract: final numbers, frames and the public commit hash; at most 5 pages, following the sample's page plan | Abhinav's side drafts | **Abhinav approves** each page |
| 7 | Video, 3:00–5:00 in our own voices: Abhinav records the walkthrough on the live site and the narration; it is edited with the capture B-roll to his instructions | **Abhinav** records; Abhinav's side edits | **Abhinav approves** |
| 8 | Public repo: one clean commit (README, `pipeline/`, `viewer/`, `test/`, licences; no `team/`, `reports/`, Round 1 docs or the test house) | Abhinav's side | **Abhinav's go-ahead and repo name** |
| 9 | Drive folder `TM-2B1D2B59B4C_mcarkade`: `links.txt` (6 lines, the sample's keys and order), the abstract PDF, `raw_capture/` (originals, the floor-plan photo, `capture_log.csv`) and the video. Sharing on the folder and every file; every link opened in incognito | **Abhinav** | |
| 10 | Submit on the portal, about 30 minutes before the deadline | **Abhinav** | portal confirmation |

## What only Abhinav can do or approve

1. The exact deadline time from the portal.
2. Go-ahead to deploy.
3. Whether to blur or trim the person in `R02_SF_Corridor` before upload (with Siddhant).
4. The ordinary-laptop numbers.
5. Roles for all four members on abstract page 1.
6. Abstract approval, page by page.
7. The video: screen recording, narration, B-roll, edit instructions, then approval.
8. Go-ahead and name for the public repo.
9. The Drive folder, uploads, sharing and the portal submission.

## Checking work done by another agent

Check every claim against the files before relaying it: read the commit, re-run the check, look at the render. GPT agents have reported confident results that were narrower than stated. Monitors report only facts with commit hashes; anything they summarise gets read in the source.
