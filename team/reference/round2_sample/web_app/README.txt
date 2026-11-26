SAMPLE - web_app folder (only for teams that could NOT host their web app online)

Upload this folder, or the same folder zipped as web_app.zip, in your submission.
A judge must be able to do exactly this and see your app:

    bash run.sh          then open http://localhost:8000

Folder layout
  run.sh          start script (do not rename). Uses only Python 3, no installs.
  README.txt      this file: browser, controls, anything the judge must know
  site/           the BUILT web app. Everything the browser loads must be inside it:
    index.html    entry page
    assets/       JS, CSS, fonts, wasm (the build output, e.g. Vite "dist/" or the React "build/" folder)
    model/        your 3D model files (.splat / .ply / .spz / .glb), navmesh
    data/         pois.json, minimap image, any other data the app reads

Rules
  1. Put the BUILD output in site/, not your source code. No "npm install" or "npm run dev" step.
  2. Use relative paths (./model/scene.spz), not absolute paths or localhost URLs.
  3. Everything must work offline: no files loaded from your own laptop path or a private server.
     Public CDNs are allowed but avoid them if you can.
  4. Do not put API keys in any file.
  5. Test it: copy the folder to a different computer (or a fresh folder), run bash run.sh,
     and check that the walkthrough, minimap, POI click, search and navigation all work.
  6. Keep the total under 1 GB. If the model is larger, compress it before submitting.

Write below: recommended browser, controls, and known issues.
  Browser:  Chrome / Edge (desktop)
  Controls: WASD move, mouse look (click to lock pointer, Esc to release), / to search
  Known issues: none
