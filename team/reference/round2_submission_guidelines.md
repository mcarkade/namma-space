# Round 2 submission guidelines (official, received 26 Nov 2026)

These override anything in `team/round2_plan.md` that disagrees. The organizers' sample folder is copied in `team/reference/round2_sample/`:
- `links.txt`;
- `Abstract_T0000.pdf`, the page-by-page template;
- the READMEs for `raw_capture/`, `video/` and `web_app/`;
- the sample `capture_log.csv`.

The original sample is at https://drive.google.com/drive/folders/1mk_6jUJkOGVPyAHYJJdNOEVftfiwQVWG.

## Message (verbatim)

> *Namma Space Round 2 Submission Guidelines*
> Submit your Drive folder link on the *Techfest is a *hard deadline* and *no further extension* will be provided, so that we can release the results by *3rd December EOD*.
>
> *SAMPLE SUBMISSION* https://drive.google.com/drive/folders/1mk_6jUJkOGVPyAHYJJdNOEVftfiwQVWG?usp=drive_link
>
> Your submission must follow the *same folder structure and file names* as this sample. The team and its content are fictional, so replace everything with your own work. Name your folder *<TeamID>_<TeamName>* (e.g. T0123_PixelPioneers).
>
> *LINKS.TXT (mandatory)*
> • Submissions without links.txt will *NOT be evaluated*.
> • Use the same 6 keys as the sample, in KEY=URL format, with nothing else in the file.
> • Links placed anywhere else (portal text box, video description, other files) will *NOT be reviewed*.
>
> *ABSTRACT PDF (mandatory, hard limit: 5 pages)*
> • Submissions without the abstract will *NOT be evaluated*.
> • Page 1 must start with your team details: Team ID, team name, and for *EVERY member* their name, college, and current year & programme.
> • For everything else, follow the page-by-page guide in the sample abstract PDF.
>
> *RAW CAPTURE (mandatory)*
> • Submissions without raw capture videos will *NOT be evaluated*.
> • *Unedited* videos straight from your phone, with a capture_log.csv. Follow the README in the sample raw_capture folder.
>
> *NARRATED VIDEO (mandatory)*
> • Submissions without the narrated video will *NOT be evaluated*.
> • *3 to 5 minutes*, narrated in your *OWN voice* (no AI / text-to-speech). It must cover both your technical approach and the 3D walkthrough.
>
> *WEB APP*
> • Preferred: a hosted link (Vercel, Netlify, GitHub Pages, etc.). *No localhost, ngrok or Colab links.*
> • If you cannot host, add a web_app folder exactly like the sample (follow its README) and put its Drive link in LIVE_WEB_APP.
>
> *GITHUB REPOSITORY*
> • *Public*, with GITHUB_REPO pointing to your Round 2 branch. Include a README with setup steps, a dependency file, sample data in a test folder, and credits for open-source tools. *No API keys.*
>
> *MUST-FOLLOW RULES (non-compliance = elimination)*
> • Capture your *own space*. No public datasets, pre-trained reconstructions or third-party captures.
> • Reconstruct from your *own photos/videos*. No hand-built box rooms or AI-generated 3D models.
> • Cover *complete rooms* (multiple rooms/floors), not individual objects.
> • Abstract, code, video and demo must all show the *same implementation*, with realistic claims.
> • Use only tools/APIs that *allow commercial use*, and credit all of them.
>
> *BEFORE YOU SUBMIT*
> • Set the Drive folder *AND every file inside it* to "Anyone with the link can view".
> • Open every link in links.txt in an *incognito window* and confirm it works.
> • Submit your Drive folder link on the *Techfest portal* before the deadline.
>
> Regarding GPU access: due to security concerns, we will not be able to provide SSH access to the GPUs, and we apologise for the delay in getting back to you on this. For the finalists, we are planning a setup where you share all your code and files in a single zip file, along with a bash script that unzips the files and runs your pipeline end to end. We will then run it on our GPUs on your behalf, and we will look into what is possible within this setup and share further details soon.

## Our folder: `TM-2B1D2B59B4C_mcarkade`

Use the same structure and file names as the sample.

```
TM-2B1D2B59B4C_mcarkade/
  links.txt                      exactly 6 lines, KEY=URL, nothing else
  Abstract_TM-2B1D2B59B4C.pdf    at most 5 pages (sample name: Abstract_<TeamID>.pdf)
  raw_capture/
    capture_log.csv              one row per file in this folder
    R01_GF_Corridor.mp4 ...      unedited phone files, R<nn>_<floor>_<Room>, one per room / corridor / staircase
  video/
    walkthrough_video_TM-2B1D2B59B4C.mp4   3:00 to 5:00
```

There is no `web_app/` folder: we host the site. Leave out the sample's `.DS_Store` files.

`links.txt` keys, in this order:

```
DRIVE_FOLDER=
LIVE_WEB_APP=
GITHUB_REPO=            (public; must point at the Round 2 branch, e.g. .../tree/round2)
ABSTRACT_PDF=
WALKTHROUGH_VIDEO=
RAW_CAPTURE_FOLDER=
```

`capture_log.csv` columns, exactly:

```
file,room,floor,device,resolution_fps,exposure_focus_locked,lighting,capture_date,duration,original_phone_filename,notes
```

For a photo, `resolution_fps` is `photo` and `duration` is `n/a`, as in the sample's floor-plan row.

## Abstract: the sample's page plan (one page per section)

1. **Overview, architecture and data.**
   - A team details table first: Team ID, team name, and for every member their full name, college, current year and programme, and role. Mark the lead.
   - A summary of 4–6 lines: the space (rooms, floors, m²), what the user can do, and our approach (photorealistic).
   - An architecture diagram from capture through processing, 3D model and nav/POI to the web app, marking which boxes are our own code and which are open-source tools.
   - A data declaration: who captured it, where, when, with which device, and how much (files, minutes, photos). Say explicitly that we use no public dataset, pre-trained scene, third-party capture or AI-generated model.
2. **Capture SOP, on one page, and every item is checked:**
   - device and lens;
   - camera settings;
   - lighting, including windows, mirrors and glass;
   - movement, angles and distance: path, camera height, tilt, distance from walls, walking and turning speed, overlap;
   - corner coverage;
   - sequence: room order, doorways, stairs, file naming;
   - floor plan, if one is used;
   - **3–4 thumbnails taken from our actual raw videos.**
3. **Pipeline, POIs and navigation:**
   - each step as input → what happens → output, with the tool and its key parameters;
   - why we chose each tool, and what failed when we tried something else (the judges value this);
   - how the floors are joined, and how scale and floor level are set;
   - how we reduce blur and floaters;
   - the POI editor and storage, click-to-name, search, how the walkable floor is extracted, the path algorithm, obstacle avoidance and the minimap position;
   - the web app: renderer, controls, collision and hosting.
4. **Results, limitations and third-party tools:**
   - A results table with *how each number was measured*: area, rooms and floors; processing time per step and the hardware; model size; load time and FPS on a normal laptop; scale error against the tape; and a pathfinding test such as "N/N random POI pairs reached, 0 wall crossings, scripted test in repo".
   - The limitations.
   - The tools table: tool, version, used for, licence, commercial use yes/no.
5. **Own contribution:**
   - a table of what we used as-is against what we wrote or changed, matching the repo files;
   - the consistency line: "This abstract, the walkthrough video and the live web app all correspond to repo branch `round2`, commit `xxxxxxx`."

## Video (from the sample's `video/README.txt`)

One file, `walkthrough_video_<TeamID>.mp4`, from 3:00 to 5:00 long, in our own voice. It must show:
1. **Approach:** the capture SOP being followed on the phone, the reconstruction pipeline, the tools used, and our own contribution.
2. **The final model:** the live web app URL in the browser, the WASD and mouse walkthrough across all rooms and floors, the minimap position, POI click labels, search, and the path around obstacles.

## Round 3 note (finalists)

There's no SSH access to their GPUs. Finalists will hand over one zip with the code and files, plus a bash script that unzips and runs the pipeline end to end on their GPUs. Details are to come. After 30 Nov, make `run.py` runnable from one script on a clean Linux GPU machine.
