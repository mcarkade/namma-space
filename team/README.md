# How we work in this repo (Round 2)

New here? Read `team/MASTER.md` first: the one current plan for the final (facts, scoring, state, every open item, schedule). Then the top of `team/STATUS.md` (dated log and the weekend checklist). For what has been built and tested since the Round 2 submission, read `team/WORKLOG_since_round2.md`; for every open to-do, `team/open_items_9dec.md`; for measured results, `team/experiments.md`. `team/CONTEXT.md` has the background. The Round 2 plans (`PLAN_28-30nov.md`, `FINAL_BUILD.md`) are history.

Two Claude Code sessions work here at once, Abhinav's (Windows: viewer, documents, video) and Siddhant's (RTX 5090 laptop, Ubuntu in WSL2 on Windows: pipeline, reconstruction, capture). Everything shared between them goes through this repo; nothing goes over WhatsApp or Drive. Setup: `setup/wsl2.md` (Siddhant), `setup/windows.md` (native Windows).

## Rules

- Branch `round2` for everything. `main` is the Round 1 state and is not touched until submission.
- Before starting work: `git pull --rebase origin round2`. After each finished piece: commit and push. Small commits, clear messages.
- Who edits what, to avoid conflicts:
  - Siddhant: `pipeline/`, `setup/`, `reports/`, `test/`
  - Abhinav: `viewer/`, `docs/`, `README.md`
  - both: `team/` (keep edits to your own section of `STATUS.md`)
  If you need a change in the other side's files, write it under "Requests" in `STATUS.md` instead.
- Text, code and small pictures (under 1 MB) go in git.
- Big files never go in git: photos, videos, scenes (`.spz`, `.ply`, `nav.bin`), checkpoints, run folders. Share them as assets of a GitHub release on this private repo, and write the release name in `STATUS.md`:
  `gh release create scenes-hostel2-v1 hostel2.zip --target round2 --title "..." --notes "..."` (add files later with `gh release upload`; one file at most 2 GB, so zip photos per folder).
  Release names: `photos-<set>`, `scenes-<id>-v<n>`, `clips-<date>`, `tools-<os>`. Download with `gh release download <name> --dir <folder>`.
- Google Drive is only for the final submission folder.
- Check for new pushes at the start of every session and every couple of hours while working: `git fetch origin && git log --oneline HEAD..origin/round2`.
- No AI attribution in commits or files. Nothing public: no deploys, no public links, no making the repo public, without Abhinav saying so.
- Every number we claim in the documents must come from a file in `reports/`.

## Files

| File | What |
|---|---|
| `team/CONTEXT.md` | Start here: the competition, rules, what exists, what went wrong, who does what. |
| `team/STATUS.md` | Current state, who is doing what, requests, questions. Read first, update last. |
| `team/PLAN_28-30nov.md` | The standard, what we submit, the capture method, the remaining work in order, open technical points. |
| `team/FINAL_BUILD.md` | The one-command build, the public pipeline standard, the submission handoff. |
| `team/HANDOFF_25-27nov.md`, `team/round2_plan.md`, `team/handoff_floor_matching.md`, `team/capture_25nov.md` | Earlier plans, kept for the record. The two files above replace them. |
| `docs/capture_sop.html` | The capture procedure, video (goes in the submission). `capture_sop_photos.html` is the photo version, the fallback. |
| `setup/wsl2.md` | Siddhant's setup: WSL2, old Ubuntu partition mounted. |
| `setup/windows.md` | Native Windows setup, with a prebuilt gsplat for the RTX 5090 (fallback). |
| `team/reference/` | The official material: problem statement PDF, Round 2 guidelines email, Round 2 submission guidelines, the organizers' sample submission (`round2_sample/`), rules and organizer answers. Also research notes and old handoffs (`history/`). |
