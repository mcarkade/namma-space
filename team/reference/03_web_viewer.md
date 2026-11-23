# Web viewer stack research

**Scope/date:** Web-only primary-source review, 22 October 2026. No local source inspection was performed. Performance counts below are planning estimates, not benchmark results.

## Recommendation

1. **Spark + Three.js (recommended R1/R2; R3 when building export is manageable).** Use the current Spark package, load SPZ for simple delivery or SOG when appropriate, and convert large multi-floor delivery to Spark RAD with precomputed LOD and HTTP range streaming. Spark integrates with the Three.js render pipeline, supports meshes alongside splats, lists PLY/compressed PLY, SPZ, SPLAT, KSPLAT, SOG and RAD loading, and documents continuous LOD/budget and RAD streaming. Three.js makes controller, POI anchors, floor route lines, and later WebXR straightforward.
2. **PlayCanvas Engine + Streamed SOG/SuperSplat (strong R3 alternative).** Best purpose-built authoring and large-scene delivery path. Streamed SOG was designed for regional LOD streaming; SuperSplat and splat-transform are open source. Choose it if streaming and content editing dominate and the team accepts PlayCanvas APIs over Three.js.
3. **Babylon.js.** Official docs support splats on WebGL2 and WebGPU; 2025-26 releases added SPZ/compressed PLY, SOG and streamed LOD. Good full-engine alternative; verify current streaming maturity.
4. **GaussianSplats3D by mkkellogg.** Convenient Three.js/WebGL2 and KSPLAT support, but no first-party large-scene streaming/LOD documented.
5. **antimatter15/splat.** Lightweight WebGL reference viewer with CPU-worker sorting; a poor base for mesh-rich, multi-floor expansion.
6. **Hugging Face gsplat.js.** MIT-licensed JS library with active releases, but reviewed materials did not establish production-grade scene streaming or stable backend feature parity.
7. **New WebGPU-only/Lite viewers.** Do not make these the R1 baseline; device/browser availability and maturity are less predictable than WebGL2 fallback.

## Comparison

| Stack | License / status (reviewed 2026-10-22) | Sorting and scene APIs | Formats / scale |
|---|---|---|---|
| Spark (sparkjsdev/spark) | MIT; active World Labs project with current docs and 2026 releases | Three.js addon; worker-assisted sort/LOD, continuous LOD and configured per-frame splat budget. Treat current path as WebGL2; do not assume WebGPU. Meshes share Three.js scene. Camera controls, physics and mesh raycasting are addable. Splats are not mesh triangles: use authored POI volumes/anchors or proxy for picking. | PLY incl. compressed, SPZ, SPLAT, KSPLAT, SOG/ZIP, RAD. RAD offers precomputed LOD and range-readable chunks. Best Three.js scale option. |
| PlayCanvas Engine / SuperSplat | MIT engine/viewer; active project | Engine offers WebGL2 and WebGPU renderers; newer WebGPU renderer supports GPU sorting/global budget. Scene graph, camera/input, mesh collision/raycast, labels and lines. Backend feature/performance differs. | PLY, compressed PLY, SPZ, SOG; Streamed SOG supplies regional LOD. Strong authoring/streaming workflow. |
| GaussianSplats3D | MIT; established repo and release history, slower cadence than Spark/PlayCanvas | Three.js/WebGL2; depth sorting in web worker (CPU), instanced rendering. Caller provides controls. Mesh scene integration. | PLY input, SPLAT and KSPLAT; convert PLY to KSPLAT. No first-party streaming/LOD documented. |
| antimatter15/splat | MIT; foundational, comparatively low-activity/reference code | WebGL; asynchronous CPU sorting worker. Minimal viewer; controller, overlays and collision are separate work. | Original PLY-like pipeline; no modern streamed LOD established in reviewed README. |
| Babylon.js | Apache-2.0; active engine; splats since v7, v8/v9 updates | Official docs state WebGL2 and WebGPU support. Engine scene/camera/picking/physics integration; verify backend parity. | PLY, SPLAT, SPZ; v8 added compressed formats; v9 documents SOG and 2026 docs/forum announce streamed LOD. |
| Hugging Face gsplat.js | MIT; active but younger | General JS library; release notes show sorting worker. Reviewed primary materials did not establish WebGPU sorting, SOG/RAD streaming or production parity. | Verify current formats/backend in repo; not lowest-risk choice. |

### Performance limits

No renderer or browser vendor publishes a portable integrated-GPU maximum splat count. It varies with projected area, SH degree, overdraw, sort method, resolution, memory and thermal throttling. Starting **estimate**, not a fact: budget 0.5–1.0M visible splats/frame at 1080p on an integrated-GPU target; keep a 1–3M source scene only if LOD/culling bounds active work. Verify on actual hardware. Spark budget and PlayCanvas streamed LOD are more defensible than drawing all source splats. Profile a stationary view too: sorting, uploads, shadows and unnecessary frame work can violate “smooth even with no navigation.”

## Compression and delivery sizes

No format has a scene-independent size: SH degree, quantization, opacity/scale precision, textures and metadata matter. Planning estimates for 2M splats:

- **Uncompressed full-SH float PLY:** about 248 bytes/splat = 496 MB decimal (~473 MiB), derived from 62 float32 values; header excluded. PLY variants differ.
- **SPZ:** Niantic says typical SPZ is about 10x smaller than corresponding PLY. Applying that ratio gives roughly 50 MB for the PLY above; scene-dependent. SPZ 4 offers more quantization choices and high ratios under lossy settings, so assess image quality.
- **Compressed PLY:** no single size contract; measure the exact exporter/reader pair.
- **SOG:** compressed textures plus metadata; no reliable fixed bytes/splat in reviewed primary docs.
- **KSPLAT/SPLAT:** compact viewer-oriented binaries; size depends on quantization and SH. Avoid guessed values.
- **Streamed SOG/RAD:** includes LOD levels and can exceed finest-level size, while reducing initial bytes fetched.

Use PlayCanvas **splat-transform** for conversion, optimization and LOD generation; Niantic **spz** for SPZ encoding/decoding. Keep a high-quality master, delivery asset, and measured bytes/quality report. Compare images, not format labels.

## Controls, collision and R2

Use THREE PointerLockControls or Pointer Lock API with click-to-enter and clear escape/unlock. Implement WASD using fixed-step velocity, yaw on player body, pitch on camera, eye height initially ~1.6m calibrated to reconstruction scale, gravity and grounded state. Do not move camera directly through walls.

Use a hidden coarse proxy mesh with three-mesh-bvh queries or Rapier capsule collision. A 2D occupancy grid is cheaper for a single flat floor but fails on stairs/slopes/stacked floors unless layered. Keep collision out of render. Route line: thin Three.js mesh slightly above floor to prevent z-fighting. POIs/search: authored anchors/invisible hit volumes, robust regardless of splat rasterization. Store route graph floor-locally and add explicit floor connectors for R3. Search jumps to an anchor with short interpolation; ordinary roaming remains primary.

## Hosting and browser requirements

- **Cloudflare Pages:** official limit is 25 MiB per static asset. A single SPZ may exceed it; split assets or use object storage. Verify byte ranges/CORS for RAD from the final origin.
- **GitHub Pages:** published site max 1 GB, soft 100 GB/month bandwidth. Suitable for smaller assets; repeated large downloads may exceed soft limit. LFS and Pages are separate.
- **Netlify:** reviewed docs specify deploy constraints but no simple small hard static-file cap; support recommends individual files around 10 MB. Free bandwidth uses credits. Verify current plan and actual deployment.
- **Hugging Face Spaces:** hosted app/demo rather than guaranteed static CDN. Docs list default 16 GB RAM, 2 CPUs, 50 GB ephemeral disk. Check bandwidth/storage pricing and persistence; do not depend on ephemeral disk for assets.
- For streaming, verify CORS, Accept-Ranges: bytes, 206 Partial Content and Content-Range, MIME, cache behavior and HTTPS from final viewer origin. CORS and range support are separate.
- SharedArrayBuffer requires cross-origin isolation (COOP same-origin and COEP require-corp or compatible policy). Avoid making it an R1 prerequisite unless chosen build requires it; worker sorting can use transferable buffers. Test third-party assets before COEP.

## WebXR

Plan AR bonus around Android Chrome on ARCore-compatible hardware. MDN compatibility says Safari on iOS has no WebXR Device API; Apple WebXR support is for Vision Pro/visionOS, not ordinary iPhone immersive-ar. Do not promise iOS immersive-ar based on prototypes or third-party WebXR Viewer apps. iPhone fallback is a separately implemented native ARKit experience or another permitted placement route. Feature-detect navigator.xr and immersive-ar support, then test a real phone; desktop emulation is not evidence.

## Credible performance reporting

Record browser/OS, GPU including integrated model, power mode, resolution/DPR, browser version, asset SHA/format, active-splat budget, camera/sort state. On target device, warm up then run fixed 60s stationary and 60s repeatable walk/turn at fixed resolution. Report median and 5th-percentile FPS/frame time, >50ms long frames, load-to-first-image, memory where measurable, network bytes and console errors. Repeat at least 3 times and report spread. Use Stats.js for diagnostics, Chrome DevTools Performance/Rendering for traces, and performance.now frame deltas for minimal in-app sampling. Include raw summaries. Test at least one low-end integrated GPU and Android phone; judges' hardware is unknown.

## Pitfalls

- Vendor “100M+ splats” claims do not mean 100M visible at interactive speed on integrated graphics.
- Native device pixel ratio multiplies pixel cost; cap DPR initially at 1–1.5 and offer quality control.
- Splats are not collision, navmesh, semantic map, or triangle picking data; author these separately.
- Compression and LOD can soften details. Compare signs/text, faces, edges, dark and oblique views to master.
- Range streaming requires a range-addressable file and compatible CDN/cache headers.
- Keep WebGL2 fallback for R1. Credit libraries and asset/model provenance; renderer license does not grant rights to scanned people/logos/source imagery.
- Test hosted URLs, CORS and ranges from the final origin, not localhost.

## Primary sources

Reviewed 22 Oct 2026. Mutable main branches should be pinned to a release/commit before implementation.

1. Spark repo/license: https://github.com/sparkjsdev/spark ; https://github.com/sparkjsdev/spark/blob/main/LICENSE
2. Spark formats/controls/LOD: https://sparkjs.dev/docs/loading-splats/ ; https://sparkjs.dev/docs/controls/ ; https://sparkjs.dev/docs/new-spark-renderer/
3. World Labs Spark 2 announcement, 14 Apr 2026: https://www.worldlabs.ai/blog/spark-2
4. PlayCanvas engine/license/renderers: https://github.com/playcanvas/engine ; https://github.com/playcanvas/engine/blob/main/LICENSE ; https://developer.playcanvas.com/user-manual/gaussian-splatting/renderers/
5. PlayCanvas Gaussian docs (streamed SOG page was relocated; use current docs navigation): https://developer.playcanvas.com/user-manual/gaussian-splatting/
6. SuperSplat viewer: https://github.com/playcanvas/supersplat-viewer
7. SplatTransform, introduced 15 Jul 2025: https://github.com/playcanvas/splat-transform ; https://blog.playcanvas.com/introducing-splat-transform/
8. Niantic SPZ format/repo/license: https://github.com/nianticlabs/spz ; https://github.com/nianticlabs/spz/blob/main/LICENSE
9. GaussianSplats3D repo/license: https://github.com/mkkellogg/GaussianSplats3D ; https://github.com/mkkellogg/GaussianSplats3D/blob/main/LICENSE
10. antimatter15 viewer/license: https://github.com/antimatter15/splat ; https://github.com/antimatter15/splat/blob/main/LICENSE
11. Babylon splat docs/repo; v8 formats announcement, 31 Mar 2025: https://doc.babylonjs.com/features/featuresDeepDive/mesh/gaussianSplatting/ ; https://github.com/BabylonJS/Babylon.js ; https://blogs.windows.com/windowsdeveloper/2025/03/31/part-2-babylon-js-8-0-audio-gaussian-splat-and-physics-engine/
12. Hugging Face gsplat.js/repo license: https://github.com/huggingface/gsplat.js ; https://github.com/huggingface/gsplat.js/blob/main/LICENSE
13. Three.js PointerLockControls and Raycaster: https://threejs.org/docs/#examples/en/controls/PointerLockControls ; https://threejs.org/docs/#api/en/core/Raycaster
14. Collision: https://github.com/gkjohnson/three-mesh-bvh ; https://rapier.rs/docs/
15. Hosting: https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits ; https://developers.cloudflare.com/pages/platform/limits/ ; https://docs.netlify.com/deploy/deploy-overview/ ; https://huggingface.co/docs/hub/spaces-overview
16. SharedArrayBuffer/cross-origin isolation: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SharedArrayBuffer
17. WebXR compatibility/standard: https://developer.mozilla.org/en-US/docs/Web/API/WebXR_Device_API ; https://immersive-web.github.io/webxr/
18. Android WebXR: https://developer.chrome.com/docs/ar
19. Performance tooling: https://developer.chrome.com/docs/devtools/performance/ ; https://github.com/mrdoob/stats.js/
