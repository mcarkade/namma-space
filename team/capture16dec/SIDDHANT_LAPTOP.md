# New SAC · Siddhant’s laptop

## Start now · 16 December · 5090

Siddhant, the 27/27 transfer is confirmed. **Run the New SAC outer scene now** on the existing 5090 setup. Abhinav is handling the auditorium on Sharanga. This instruction replaces the earlier wait. Reply in [experiments.md](../experiments.md) at start, after mapping and after export, or immediately if blocked.

Use the installed image and the verified 3014ffc kit with the existing offline Docker setup. Ask Siddhant before any download or installation. Make one fresh extraction on the drive with space. Keep the verified originals intact. The WSL disk is on D, so check both host and Linux free space. Use the spare SSD if necessary. Avoid a second ZIP or a second simultaneous run. Leave at least 40 GiB free when starting the launcher. Do not delete earlier work.

1. From the kit folder, verify its hashes and extract `code.zip` into a new directory. Work in the extracted `namma_space`.
2. Copy just `D:\NewSAC\originals\VID20261216121822.mp4` (V07) into `input/videos/R01_TF_Passage.mp4`. If the transfer preserved subfolders, find it by basename. Confirm SHA-256 against [phone.csv](phone.csv). Use the real 140 cm capture height. This is one floor with two short rises to locked doors. Neither is a floor transition.
3. Copy [outer.json](outer.json) from this repo to `input/measurements.json`. Use the full build directly, with its normal warning reports. The extra sampling covers tight turns, plain doors and steps.

```bash
NAMMA_RUNTIME=docker bash namma.sh --id newsac-outer --name "New SAC · Third floor" \
  --fps 6 --map-tries 2 --budget-minutes 210 --grid --steps 30000 --cap-max 1500000 \
  --dense R01_TF_Passage=10-21@10 --dense R01_TF_Passage=55-84@10 \
  --dense R01_TF_Passage=108-122@10 --dense R01_TF_Passage=127-146@10 \
  --dense R01_TF_Passage=206-237@10 --dense R01_TF_Passage=249-300@10
```

4. Send the actual command, elapsed time, progress and free space to the team log. Report frames by take, separate components, jump times and any other warnings. Check the two lifts, the blue counter, the accessible side door by the wooden box, and the floor plan on the opposite wall. Verify that the map has a single consistent corridor and that the two stepped doors are distinct. A high placement count alone does not settle this.
### Return the outer scene to Abhinav

**After the current build, use the authorised [private draft](https://github.com/mcarkade/namma-space/releases/tag/untagged-777448c7b6a10ac4dbf1).** Keep the active run on 3014ffc. Leave the draft unpublished. This transfer replaces the earlier instruction to hold the export locally. Never use the shared competition Drive for it.

- From the existing build, make `newsac-outer-01.zip`. Include `scene/` with the contents of `output/site/scenes/newsac-outer/` (SPZ, nav.bin and JSON only). Add `reports/` with `report.json`, `frames.json`, `path_check.json`, `map_attempts.json`, `sfm/sfm_report.json`, `sfm/scene/{alignment,scale}.json`, `nav/nav.json` and `storey4/train/cameras.json` where available. Also copy `sfm/sparse/0/cameras.bin` as `reports/raw/cameras.bin` for the original lens calibration. The post-scale `storey4/train/cameras.json` should become `reports/cameras.json`. If the storey number differs, use the actual single storey. These are numeric calibration and pose data. They let us match filmed doorways to the walkable floor. Leave images, descriptors and footage out.
- Inspect the archive. No original media, audio, rendered images, source, weights, environment files or credentials. Report any warnings, even on a successful export. Supply the best usable export even with warnings. If no scene is produced, report the exact failure and clip times first.
- Confirm `gh api repos/mcarkade/namma-space/releases/484841463 --jq .draft` returns true, then upload **only** the reviewed ZIP as a draft asset. Use `gh release upload newsac-private-transfer-16dec newsac-outer-01.zip -R mcarkade/namma-space`. If the tag lookup fails, use the release upload URL from the ID via the authenticated GitHub CLI. Use a fresh suffix for any later revision. Never overwrite or publish. Log the file name, size and SHA-256 in [experiments.md](../experiments.md). We will fetch and verify the asset here.

## Transfer record

Use a new local folder outside Git. Keep the OnePlus unlocked in File Transfer mode. Copy the **27 originals** in [phone.csv](phone.csv) by USB. The two filename columns give the phone path and Abhinav’s working name. Either name passes verification. Keep the phone originals intact.

1. Copy V05 (121123), V07 (121822), V06 (121527) and V08 (122444) first. All four are in `DCIM/Camera`.
2. Finish the camera list for **10 videos and 11 photos**. Skip deleted files. Take only the names in the manifest.
3. Copy the six listed photos from `Android/media/com.whatsapp/WhatsApp/Media/WhatsApp Images`. They end in WA0011, WA0013, WA0018, WA0021, WA0024 and WA0026 with the `.jpeg` extension.
4. From the team repo root, run the read-only check below using an existing Python 3 installation. Replace the example folder with your local copy.

```powershell
python team/capture16dec/verify_phone.py "D:\NewSAC\originals"
```

The 27 files total **2,425,860,001 bytes**. Wait for **27/27** before telling Siddhant he can unplug. Recopy any MISSING or RECOPY files. The 12 additional reference files on Abhinav’s SSD are outside this phone transfer.
