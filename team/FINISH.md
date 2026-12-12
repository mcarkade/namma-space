> Historical record. Use the [current plan](MASTER.md) for Round 3.

# Finishing Round 2

The runbook for whoever finishes: Abhinav's Claude, Siddhant's Claude, a GPT agent or a person. Read this, then the newest entries at the bottom of `STATUS.md`. `PLAN_28-30nov.md` has the full rules and background.

Deadline: **23:59 IST on 30 Nov** (portal). Submit by 23:30.

## Rules that cannot bend

- Only our own capture is ever published. The Dr Johnson scene (Deep Blending, a public dataset) must not be on the live site or in any deployment. Public datasets mean elimination.
- Raw videos are uploaded unedited (no trim, filter or re-encode). Decided: `R02_SF_Corridor` goes up unedited too (the figure at 1:51 is seen from behind).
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
State at 09:30, 30 Nov. Done: cleanup merged (`878d1c2`); deployed with the go-ahead (diag, new viewer, Dr Johnson deployments removed); laptop numbers measured; abstract drafted (`docs/abstract.html`, PDF in Abhinav's `Deliverables/`); video script written (`Deliverables/video_script.md` on Abhinav's machine); public snapshot prepared locally (`work/public/make_snapshot.ps1`, not yet created on GitHub).

| # | Task | Who | Done when |
|---|---|---|---|
| 1 | v7 finishes; then the quality retrain on the shipped poses (STATUS 08:45) | Siddhant's side | releases with report and checks |
| 2 | Choose the final build (step 4 above); restage and redeploy it; re-shoot the abstract figures from it | Abhinav's side | choice in STATUS, live site updated |
| 3 | Thumbnails from the raw videos for abstract page 2 (STATUS 09:05) | Siddhant's side | four JPGs in `team/qa/thumbs/` |
| 4 | Abstract: final numbers from the chosen build, thumbnails, the public commit hash; render to `Abstract_TM-2B1D2B59B4C.pdf` (5 pages) | Abhinav's side | **Abhinav approves** at the end |
| 5 | Video: Abhinav and Siddhant record the narration and footage from the script; edit to 3:00–5:00 | **Abhinav and Siddhant** record; Abhinav's side edits | **Abhinav approves** |
| 6 | Public repo `mcarkade/namma-space_round2_mcarkade_TM-2B1D2B59B4C` (approved), branch `round2`, made from the final commit with `team/tools/make_snapshot.ps1` (copy it and `public-edits.patch` to `../work/public/`, run `.\make_snapshot.ps1 <commit>` there, read `snapshot-grep.txt`, then `gh repo create` with the snapshot as source and push `round2`), then made public | Abhinav's side | link opens in incognito |
| 7 | Raw capture: originals, `capture_log.csv`, floor-plan photo, unedited | Siddhant's side gives them to Abhinav | |
| 8 | Drive folder `TM-2B1D2B59B4C_mcarkade` (local copy prepared in Abhinav's `Deliverables/`): upload, share folder and every file "Anyone with the link", fill the four Drive links in `links.txt`, open every link in incognito | **Abhinav** | |
| 9 | Submit on the portal by 23:30 | **Abhinav** | portal confirmation |

## What only Abhinav can do or approve

1. Record the narration and the screen footage (with Siddhant), following the script.
2. Approve the abstract and the edited video at the end.
3. Upload the Drive folder, share it, fill `links.txt`, and submit on the portal.

## Checking work done by another agent

Check every claim against the files before relaying it: read the commit, re-run the check, look at the render. GPT agents have reported confident results that were narrower than stated. Monitors report only facts with commit hashes; anything they summarise gets read in the source.
