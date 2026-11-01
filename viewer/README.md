# Namma Space viewer

First-person web viewer for a Gaussian-splat reconstruction of a multi-floor building.
three.js + [Spark](https://sparkjs.dev) (`@sparkjsdev/spark`), plain ES modules, built with Vite.
Zero install for the visitor: a static site, WebGL2, WASD + mouse.

## Run

```
npm install
node tools/make_test_scene.mjs   # synthetic two-floor house -> public/scenes/test-house/
npm run dev                      # http://127.0.0.1:5173/
npm test                         # navigation and movement tests (node --test)
npm run build                    # static site in dist/ (base './', works from any sub-path)
npm run preview
```

URL options: `?scene=<id>` (default: first entry of `public/scenes/index.json`),
`?debug=1` (FPS, frame time, position, layer), `?lock=0` (drag look without mouse capture),
`?lod=0` (disable Spark LoD), `?power=low` (ask the browser for the integrated GPU),
`?tour=1` (after Start, walk hands-free along the filmed path; used to record the demo).

## Scene contract

`public/scenes/index.json` is `[{"id": "...", "name": "..."}]`. A scene is the folder
`public/scenes/<id>/` containing:

- `manifest.json`: `name`, `splat` (`.spz` or `.ply`), optional `splatQuaternion [x,y,z,w]`
  (applied to the splat mesh), `eyeHeight`, `spawn {position (feet), yaw}`, `floors [{name,y}]`,
  `nav {file, origin [x0,z0], cell, width, depth, layers}`, `bounds`.
- the splat file (keep each file under 100 MB).
- `nav.bin`: Int16 little-endian, no header, index `layer*(D*W) + row*W + col`, value = walkable
  floor height in millimetres (world Y), `-32768` = not walkable. Column runs along +X, row along +Z,
  cell centre `x = x0 + (col+0.5)*cell`, `z = z0 + (row+0.5)*cell`.
- optional `tour.json`: `{step, points: [[x, eyeY, z, yaw, pitch], ...]}`, points `step` metres apart.

World frame: metres, +Y up, yaw 0 looks toward -Z. A valid `nav` grid is required for walking. Missing or corrupt navigation shows a loading error.

### Movement rules (`src/nav.js`)

Controls: WASD or arrows to move, mouse to look, Shift to walk faster, Esc to pause,
and M for the map. The pause card has Resume and mouse sensitivity. Phones use a left
thumb joystick and right thumb look. Quality adapts automatically.

At the target position every layer is looked up and the walkable height **nearest the current foot
height** is taken, provided it is at most 0.30 m higher or 0.50 m lower. If none qualifies the move is
blocked. A 0.20 m body circle is checked against cell rectangles at the exact foot position. Small
substeps prevent tunnelling, wall contacts remove the blocked motion, and the remaining motion
slides along the wall. Velocity easing starts and stops promptly without resetting on wall contact.

Authoring note for the pipeline: because the nearest surface wins, ground cells **under a staircase**
should be marked not walkable (no headroom), otherwise the player can walk under the stairs instead of
climbing them.

## Layout

```
src/nav.js        pure grid logic (no three.js / DOM), unit-tested
src/player.js    look, smoothed velocity, nav movement, critically damped eye height
src/input.js     keyboard, pointer-lock look, touch joystick + drag look
src/minimap.js   per-level offscreen canvas, corner map, large map, click-to-teleport
src/scene.js     manifest, nav.bin, byte-progress download, clean errors
src/quality.js   GPU-based automatic quality with frame-time adaptation
src/main.js      renderer, Spark, state machine (loading / menu / playing / paused / map)
tools/make_test_scene.mjs   fixture generator (also self-checks that the stairs are walkable)
tools/e2e.mjs               Playwright run against the fixture (needs the dev server)
```
