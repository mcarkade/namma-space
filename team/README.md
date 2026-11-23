# How we work in this repo (Round 2)

Two Claude Code sessions work here at once: Abhinav's (Windows: viewer, documents, video) and Siddhant's (Ubuntu RTX 5090: pipeline, reconstruction, capture). The repo is how they talk to each other.

## Rules

- Branch `round2` for everything. `main` is the Round 1 state and is not touched until submission.
- Before starting work: `git pull --rebase origin round2`. After each finished piece: commit and push. Small commits, clear messages.
- Who edits what, to avoid conflicts:
  - Siddhant: `pipeline/`, `setup/`, `reports/`, `test/`
  - Abhinav: `viewer/`, `docs/`, `README.md`
  - both: `team/` (keep edits to your own section of `STATUS.md`)
  If you need a change in the other side's files, write it under "Requests" in `STATUS.md` instead.
- Never commit photos, videos, scenes (`.spz`, `.ply`, `nav.bin`), checkpoints or run folders. They go on Drive.
- No AI attribution in commits or files. Nothing public: no deploys, no public links, no making the repo public, without Abhinav saying so.
- Every number we claim in the documents must come from a file in `reports/`.

## Files

| File | What |
|---|---|
| `team/STATUS.md` | Current state, who is doing what, requests, questions. Read first, update last. |
| `team/round2_plan.md` | The plan and the Round 2 requirements. |
| `team/handoff_floor_matching.md` | Pipeline task: one model of both floors. |
| `team/capture_25nov.md` | The new hostel capture. |
| `docs/capture_sop.html` | The capture procedure (goes in the submission). |
