# How we work in this repo (Round 2)

New here? Read `team/CONTEXT.md` first. From 24 to 27 Nov, also read `team/HANDOFF_25-27nov.md`: Siddhant's side does all the work and may edit every file.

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
| `team/HANDOFF_25-27nov.md` | 25-27 Nov: Siddhant's side does everything (capture, build, viewer checks, POIs, SOP, PDF, licences, video). Overrides the ownership split below until 28 Nov. |
| `team/round2_plan.md` | The plan and the Round 2 requirements. |
| `team/handoff_floor_matching.md` | Pipeline task: one model of both floors. |
| `team/capture_25nov.md` | The new hostel capture. |
| `docs/capture_sop.html` | The capture procedure, video (goes in the submission). `capture_sop_photos.html` is the photo version, the fallback. |
| `setup/wsl2.md` | Siddhant's setup: WSL2, old Ubuntu partition mounted. |
| `setup/windows.md` | Native Windows setup, with a prebuilt gsplat for the RTX 5090 (fallback). |
| `team/reference/` | Problem statement PDF, Round 2 guidelines email, rules and organizer answers, research notes, old handoffs (`history/`). |
