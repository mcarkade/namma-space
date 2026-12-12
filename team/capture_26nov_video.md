> Historical record. Use the [current plan](MASTER.md) for Round 3.

# Tonight's capture (26 Nov): video, following the organizers' sample

Abhinav's side wrote this from the sample abstract's page 2 and `raw_capture/README.txt`, so the capture, the raw folder and the SOP page all match what the judges expect.

**Siddhant's Claude:**
1. Read this before the capture and change anything you think is wrong for the hostel or the pipeline. You know the pipeline and the building better.
2. Write your opinion and changes in `STATUS.md` (Questions), so both sides agree.
3. Then tell Siddhant exactly what to do tonight, in short steps he can follow on the phone.
4. After the capture, turn this into the final video SOP in `docs/capture_sop.html` (it is still the photo version), with the real numbers.

## 0. Before leaving the room (5 min)

- **Phone:** charged, at least 20 GB free (4K 30 is about 350 MB a minute), Low Power Mode off.
- **Settings > Camera** (iPhone):
  - Record Video 4K 30 fps;
  - HDR Video off;
  - Auto FPS / Auto Low Light FPS off. At night the phone otherwise drops to 24 fps and blurs.
  - Leave the other camera settings as they are, and don't change any during the capture.
- **Camera app:**
  - Video mode, 0.5× lens, landscape. 0.5× is what our 640-photo captures used, and it placed 640/640.
  - Action mode, Cinematic and filters off.
- **Lock:** long-press on a mid-grey, well-lit wall until AE/AF LOCK shows. Re-lock at the start of each video.
- **Second phone:** for filming Siddhant during the capture (step 5). The walkthrough video must show the SOP being followed on the phone.

## 1. Measure (2 min, phone Measure app or any tape)

- **Camera height.** Hold the phone the way you will for the whole capture: two hands, elbows against the body, chest height. Measure lens to floor. This goes into `--camera-height`.
- **One door width,** say room R02's door, frame to frame. This is checked in the model later for the "scale error" results row.

Write both numbers in `STATUS.md` under "Measurements".

## 2. One-room test first (about 30 min)

- Film one ordinary room by section 3 and copy it to the laptop.
- Run `run.py <folder> --id vtest --check`, then a short training run.
- Go on with video if at least 95% of frames are placed, the frames are not blurred, and held-out PSNR is close to the photo captures at the **same step count**. (The 23–26 figures were at 30k steps; compare a 7k-step video run with a 7k-step photo run.)
- If it fails, use photos with the photo SOP, and film each room on the second phone for `raw_capture/`. Siddhant's Claude decides.

## 3. How to film each room (from the sample, adapted to hostel rooms)

One video per room, without stopping the recording.

| Step | Movement | Height and angle | Distance | Speed |
|---|---|---|---|---|
| a. Perimeter loop | Clockwise along the walls, facing the room centre | Chest (measured height), level | As close to the walls as the furniture allows, about 0.8 m | about 0.3 m/s |
| b. Corners | At each corner, sweep about 90° from one wall to the next | Chest, then tilted about 30° down | about 1 m | about 4 s per sweep |
| c. Low pass | Anticlockwise loop | Waist (about 0.8 m), tilted about 30° down | about 1 m | about 0.3 m/s |

- **Turning:** never faster than 30° per second.
- **Coverage:** every corner is seen from at least 3 positions (a, b and c), and every wall from 2 heights.
- **Doorways:** each video ends by walking about 3 s through the doorway into the next space, and the next video starts there.
- **Corridors:** filmed in both directions in the same video: walk to the end, turn slowly, walk back.
- **Stairs:** a separate video for each change of floor, up and back down in one take, at about one step per second, looking ahead with a slight downward tilt.
- **Lighting:** all lights on. Night is fine: windows are dark, so nothing is overexposed. No screen or area should be fully black or white.
- **Mirrors:** cover large mirrors, for example the washroom mirrors with a towel or paper. Otherwise film them at an angle, never straight on.
- **Glass:** don't point the camera straight at glass.
- **People:** none in frame. Doors between spaces open.

## 4. What to film, in this order

Both floors.
- **Ground floor:** corridor, common rooms, at least two ordinary rooms, washroom.
- **Stairs:** up to the first floor.
- **First floor:** the same set as the ground floor.

Number the files in the order filmed:

```
R01_GF_Corridor.mp4   R02_GF_Room<no>.mp4   R03_GF_Room<no>.mp4   R04_GF_Common.mp4   R05_GF_Washroom.mp4
R06_Stairs_GF-FF.mp4
R07_FF_Corridor.mp4   R08_FF_Room<no>.mp4   ...
```

Siddhant's `folders.py` reads the floor from the name: GF/FF, and Stairs_GF-FF.

## 5. Film the capture being done (second phone, about 2 min in total)

These clips are for our walkthrough video, not for `raw_capture/`. Someone films Siddhant from behind or beside:
- the settings screen and the AE/AF lock;
- part of a perimeter loop;
- one corner sweep;
- the low pass;
- the stairs.

## 6. Right after the capture

- **Copy the originals unchanged.** Use a cable or AirDrop with "All Photos Data" on. Never use WhatsApp, Google Photos or a shared link that compresses.
- **Naming as in the sample:**
  - iPhone files are `IMG_xxxx.MOV`. Remux to `.mp4` without re-encoding:

    ```
    ffmpeg -i IMG_4412.MOV -map 0 -c copy R01_GF_Corridor.mp4
    ```

    The sample itself does this (`IMG_4412.MOV` becomes `R01_...mp4`). Check that the video stream is unchanged, for example by comparing `ffprobe` codec and frame count.
  - Keep the `.MOV` originals too.
- **`capture_log.csv`:** one row per file, with the sample's columns. Duration and `original_phone_filename` come from the files.
- **No floor plan.** The sample makes one optional. The minimap comes from the model, so the SOP says "not used".
- **Thumbnails:** pick 3–4 frames for abstract page 2, from the raw videos only: perimeter loop, corner sweep, low pass, stairs.
- **Release:** the raw videos and the second-phone clips as `raw-capture-v1` (zip per floor if over 2 GB).

## 7. Pipeline notes for Siddhant's Claude (your call)

- **Frame rate.** `frames.py --fps 6` at 0.3 m/s means a frame every 5 cm. Twelve 2-minute videos at that rate is about 8,600 frames, far more than the 640 photos that worked.
  - Something like `--fps 2` gives 15 cm and at most 15° between frames at the turn limit, which is still dense.
  - Choose on the test room: placement and PSNR against frame count and time.
- **Training.** Keep 1.5M per storey and 30k steps, as for `hostel-storeys`.

## After tonight

- **27 Nov:** build `hostel2`, run walkcheck, release `scenes-hostel2-v1`. If it is worse, ship v3.
- **28 Nov:**
  - POIs;
  - frame rate and load time;
  - the all-POI-pair route test;
  - the scale check on the door;
  - the abstract, including team details from Siddhant (still missing in `STATUS.md`).
- **29 Nov:** README, narration and recording.
- **30 Nov:** Abhinav's side deploys, makes the clean repo public, builds the Drive folder and checks every link in incognito. We submit about 30 minutes before the deadline.
