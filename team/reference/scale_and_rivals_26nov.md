# Scale in the SOP, and other teams' repos (checked 26 Nov)

For Siddhant's Claude: read this, pick the scale option, tell Siddhant what to do during the capture, and note the choice in `STATUS.md`.

## 1. Do we need a measuring tape?

Phone video has no real-world size. Structure from motion gets the shape right but not the size, so the size has to come from something whose length we know.

How it is done in practice:
- **Survey photogrammetry** (Metashape, RealityCapture): printed coded targets or calibrated scale bars placed in the scene, with the known distance typed in. A tape or laser distance meter is then used only to check the result. ([Agisoft: coded targets and scale bars](https://agisoft.freshdesk.com/support/solutions/articles/31000148855-coded-targets-and-scale-bars), [CHI scale bar guide](https://culturalheritageimaging.org/What_We_Offer/Gear/Scale_Bars/ScaleBars_UG_v3.pdf))
- **Commercial indoor scanning** (Matterport, iPhone LiDAR, Polycam): a depth sensor measures distance directly, so no tape is used. Matterport states about 1% error with depth cameras and 4–5% with phone or 360 captures. ([Matterport accuracy](https://support.matterport.com/s/article/How-accurate-are-dimensions-in-Matterport-Spaces?language=en_US))
- **The organizers' sample abstract** uses "one phone and one tape measure", a 15 cm marker for scale, and a results column "scale error: model vs tape measure, 10 walls".

How other teams do it:
- **rpk, NIT Goa** (`TheCodeNotTakenT-T/namma-space`, the strongest rival found): no tape. MoGe-2, a pre-trained depth model, estimates metric depth per frame, and they align it to the reconstruction.
- **amey-bauchkar/NammaSpace**: their SOP says "no measuring tape, markers or 3D skills are needed". Scale is unknown until a user clicks both ends of a door in the viewer and types its length.

What we do now: `align.py` sets the scale from the camera height (`--camera-height`, default 1.30 m). This works, but a wrong height scales the whole model by the same error. For example, phone actually at 1.50 m gives a model about 13% too small. That affects eye height, step heights in the nav grid, and the floor-to-floor distance.

### Options, simplest first

1. **(Recommended) Keep camera height.** Take two measurements with any tape, or with the phone's own Measure app (ARKit/ARCore, about 1–2 cm), so no tape is needed:
   - the camera height;
   - one door width.

   The door is measured again in the model, which gives the results row "scale error vs measured door". This takes about 2 minutes, needs no code, and matches what the sample asks for.
2. **Skip all measuring.** Assume 1.30 m and leave out the scale-error row. This costs a results row the sample lists, and the size is a guess.
3. **A4 sheet or printed marker on the floor as a known size.** This is closer to the sample's 15 cm marker, but needs new detection code. Not worth it now.

Not suggested: adding MoGe-2 depth priors as rpk did. It is a new pipeline stage four days before the deadline.

## 2. Has anyone submitted, and are their repos public?

- Submissions go to Drive and the portal, so GitHub doesn't show who has submitted.
- **Our repo `mcarkade/namma-space` is private.** That's fine: the rule is "public" at submission. Abhinav's side publishes the clean snapshot repo on 30 Nov.
- About 39 public repos match "namma space"; most were last pushed around 1 Nov (Round 1). Those still active in Round 2:

| Repo | Last push | Notes |
|---|---|---|
| `HemakshiAG/NammaSpace` | 26 Nov | Inria 3DGS on Colab, Netlify/Vercel config |
| `YASHCHAUDHARI007/NammaSpace` | 25 Nov | Procedural Three.js room plus "generated demonstration fixtures"; suggests Polycam/Luma. Rule risk for them. |
| `amey-bauchkar/NammaSpace` | 23 Nov | Polycam import, Record3D LiDAR; metrics on public datasets (ETH3D, ARKitScenes). Rule risk for them. |
| `TheCodeNotTakenT-T/namma-space` (rpk, NIT Goa) | 23 Nov | Has a `round2` branch. One video of one classroom; gsplat MCMC, COLMAP, MoGe-2, TSDF collision mesh. Live on Cloudflare Pages. Round 2 features: tagged places and zones, typo-tolerant search, navmesh routes with turn-by-turn directions, multi-stop visits, bird's-eye view, voice search. |
| `ShashwatK27/Nammaspace` | 21 Nov | COLMAP, live on Vercel |
| `BENi-Aditya/Namma-Space` | 17 Nov | Their README says "local prototype, not submission-ready" |

What this means for us:
- rpk is the one to beat on the viewer. They show a single room. We have two floors joined by stairs, which the rules ask for ("multiple rooms/floors").
- Our selling points are complete coverage, real measured numbers, and the clean rule record. Don't add features to match theirs. Nothing here changes the handoff except the scale choice above.
