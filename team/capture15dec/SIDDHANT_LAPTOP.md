# 15 Dec hostel build on the 5090 · steps for Siddhant's Claude

**Rule: ask Siddhant before downloading or installing anything** (packages, images, models, updates). Everything below runs offline with the kit he tested on 14 Dec. Work in WSL Bash. Never commit footage, frames, scenes or checkpoints.

## What is on the pendrive

Folder `CAPTURE15DEC`: five capture-app takes, 19 files, filmed between 04:30 and 05:10. Abhinav's Claude looked through every take:

| Original name | Renamed to | What it shows |
|---|---|---|
| `R01_FF_Corridor_Forward` | `R01_FF_Corridor` | whole first floor, 8.5 min, passes the staircase, glimpses into rooms, 7 marks |
| `R01_FF_Corridor_Backward` | `R02_FF_CorridorReturn` | first floor again, the other way, 6.4 min, 6 marks |
| `R03_Stairs_FF-SF` | same | first-floor corridor, up both flights, second-floor lobby and corridor |
| `R04_SF_Corridor_Forware` | `R04_SF_Corridor` | second floor, one corridor out and back, 1.7 min, no marks |
| `R05_Stairs_SF-FF` | same | second-floor corridor, down both flights, first-floor lobby and corridor |

Why rename: both first-floor takes were `R01`, and the pipeline also looks takes up by their `R<nn>` number, so they must be unique. The script also fixes the typo and the take name inside each `_meta.json`.

## 1. Copy, verify, rename

```bash
cd "$REPO" && git pull
export DAY="$HOME/namma-15dec" FIELD="$HOME/namma-15dec/field"
mkdir -p "$FIELD"/{incoming,checks}
cp /path/to/CAPTURE15DEC/* "$FIELD/incoming/"      # wherever Siddhant copied the pendrive
cd "$FIELD/incoming" && sha256sum -c "$REPO/team/capture15dec/SHA256SUMS"   # all 19 must say OK
python3 "$REPO/team/capture15dec/rename_takes.py" "$FIELD/incoming"
cp "$REPO/setup/sharanga/hostel_measurements.json" "$FIELD/measurements.json"
```

The measurements are the 29 Nov hostel survey. If Siddhant counted the steps per flight or taped anything today, put those numbers in `$FIELD/measurements.json` first. In particular, `flights` there says 10 and 10, but the older maps suggested 9 and 11.

## 2. Quick check (10–20 min)

Use the extracted kit from the `241f3da` ZIP (14 Dec, 20:05, sha256 `f4a35503...571039`). This is the historical kit for the 06:55 run. Use the [current runbook](../print/round3-runbook.pdf) for the venue.

```bash
cd "$KIT/smoke/namma_space"
ID=15dec-all; BATCH="$FIELD/checks/$ID"; mkdir -p "$BATCH"
cp "$FIELD"/incoming/R0* "$BATCH/"
python pipeline/takecheck.py "$BATCH" --decode
bash namma.sh "$BATCH" "$FIELD/measurements.json" --check --id "$ID"
```

Expected from the laptop take check: every take is flagged for phone-path jumps, and two have 2–3 s tracking gaps. **That alone is not a reason to stop.** The app now logs world poses, which ARCore re-aligns mid-walk. The pipeline then skips the phone-path comparison for those takes and relies on the fold and stair checks. Stop and tell Siddhant only if `--decode` finds undecodable frames or the `--check` says a floor or the stairs cannot be joined.

## 3. Full build: start it as soon as the check passes

```bash
cd "$KIT/smoke/namma_space"
bash namma.sh "$BATCH" "$FIELD/measurements.json" --id hostel15 --name "Hostel, first and second floors" --detect-places
```

- Three map attempts are the default. Each took 60–80 min on the 14 Dec hostel footage, so allow up to about 4 h before training.
- The 06:55 build already has masks enabled. Keep it running. On the updated runner use `--people` to repeat this occupied-hostel test. Leave masks off for empty venues.
- The 7 + 6 + 1 + 1 marks come out as place suggestions with thumbnails, to be named in the editor afterwards.
- If interrupted, rerun the same line from the same folder; it resumes.
- The rehearsal deadline is 17:00 IST. Report the ETA after mapping and leave time to check the export and pack the laptop.

**Fallback, only if the full build's report says the stairs or second floor failed:** build the first floor alone, after the main build, never at the same time on the one GPU.

```bash
ID=15dec-ff; BATCH="$FIELD/checks/$ID"; mkdir -p "$BATCH"
cp "$FIELD"/incoming/R01_* "$FIELD"/incoming/R02_* "$BATCH/"
bash namma.sh "$BATCH" "$FIELD/measurements.json" --id hostel15ff --name "Hostel, first floor" --detect-places
```

## 4. Report back in `team/experiments.md`, then push

- The commit and kit used, the batch ID and the start and end times.
- The `--decode` and `--check` verdicts.
- For each map attempt: the stair gap and shared points from the staircheck, and whether it passed.
- `report.json` problems and warnings, verbatim.
- Whether both floors and the staircase line up in the viewer (`bash namma.sh --serve`, then `/?scene=hostel15`).
- How many of the 15 marks were placed, and one mark compared against the door it was pressed at.

Also add a two-line entry at the top of `team/STATUS.md` under 15 Dec. Abhinav's Claude reads the repo.
