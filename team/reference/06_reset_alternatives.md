# Reset alternatives: evidence and limits

Primary documentation checked 31 October 2026. Scope assumes the saved organizer clarification requires local, open-source reconstruction and disallows commercial reconstruction services. Browser visitors should need no installation; reconstruction still runs locally.

## Traditional textured meshes

COLMAP plus OpenMVS is a documented alternative to splat training. [OpenMVS usage](https://github.com/cdcseacave/openMVS/wiki/Usage) specifies COLMAP image undistortion, importing camera poses, sparse points and undistorted images through InterfaceCOLMAP, then dense reconstruction, meshing, refinement and texturing. OpenMVS is [AGPL licensed](https://github.com/cdcseacave/openMVS/blob/develop/COPYRIGHT.md). This changes the reconstruction representation, but still depends on successful camera alignment.

[Meshroom's default pipeline](https://github.com/alicevision/meshroom-manual/blob/develop/source/feature-documentation/core/pipelines/photogrammetry.rst) likewise runs feature extraction/matching, structure from motion, depth maps, meshing and texturing. Meshroom is [MPLv2 licensed](https://github.com/alicevision/Meshroom#license). Its [requirements](https://github.com/alicevision/meshroom-manual/blob/develop/source/first-steps/install/requirements.rst) specify NVIDIA CUDA for dense MVS. That generic requirement does not establish compatibility of a particular binary with the teammate's RTX 5090 environment.

Neither route bypasses textureless interiors. [COLMAP's tutorial](https://github.com/colmap/colmap/blob/main/doc/tutorial.rst) explicitly warns against blank walls, suggests additional textured objects such as posters, requires overlapping translated viewpoints, and cautions against specular surfaces and illumination changes. Its [FAQ](https://github.com/colmap/colmap/blob/main/doc/faq.rst) suggests higher image resolution, larger matching patches and adjusted filtering for weak texture. These are mitigations, not evidence that blank walls become reliable geometry. Texture mapping colours existing surfaces; it does not validate missing geometry. Inference: a few markers may help camera alignment without supporting dense reconstruction across an entire wall.

Both routes still need browser delivery and first-person controls. Neither documented reconstruction pipeline alone supplies the requested walkthrough.

## Splats and collision

[PlayCanvas's collision documentation](https://developer.playcanvas.com/user-manual/supersplat/studio/collision/) says splats have no physical presence by default and the camera passes through them. Grounded walking adds a separate voxel representation, independently optimized for physics.

Therefore, free first-person camera roaming does not inherently require collision. Walking with floors and wall blocking requires additional collision handling; a separate triangle mesh is not universally required. [Local splat-transform documentation](https://developer.playcanvas.com/user-manual/splat-transform/collision/) supports voxel collision and optional collision-mesh generation from splats. Its hole sealing, seed placement and capsule fitting requirements show why derived collision still needs inspection, especially around doorways and stairs. Hosted collision generation is unnecessary for this local route.

## Capture links and photos versus video

[Meshroom capture guidance](https://github.com/alicevision/meshroom-manual/blob/develop/source/capturing/capturing.rst) recommends at least 60% side overlap and 80% frontal overlap, fixed focal length, new camera positions, diffuse lighting and rejection of blurry or warped frames. COLMAP asks that each object appear in at least three images and explicitly accepts downsampled video input.

Practical inference from those principles: capture overlapping translated views approaching, crossing and leaving each doorway; retain shared textured features across the threshold. Continue that chain through stair flights and landings, with views linking both levels. Avoid disconnected room-only captures and rotation-only panoramas. These are derived capture recommendations, not a verified house recipe. COLMAP's FAQ documents merging for submodels with common registered images.

The [PlayCanvas capture guide](https://developer.playcanvas.com/user-manual/gaussian-splatting/creating/taking-photos/) describes still/video quality tradeoffs. Switching to photos is justified when inspected video frames show blur, compression or inadequate detail and deliberate stills improve them. It is not established as a universal fix. Photos cannot supply absent overlap, parallax or wall texture. No universal frame interval, whole-house image count or staircase success guarantee follows from these sources.

## Recommendation and unresolved work

Rank next steps by evidence: first validate one connected two-room capture; then pilot COLMAP/OpenMVS as the documented mesh fallback if alignment is sound. Meshroom is a supported alternative workflow, with no evidence here that it will outperform that route indoors. Compare against the parent's official splat baseline before selecting the final representation. Expand to floors only after doorway continuity and browser navigation pass. No reconstruction, GPU timing, browser performance or successful house result was tested here; organizer documents and Spark remain with the parent.
