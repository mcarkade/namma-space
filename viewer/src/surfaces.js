import * as THREE from 'three';

const matrix = (v, n) => Array.isArray(v) && v.length === 4 &&
  v.every((row) => Array.isArray(row) && row.length === n && row.every(Number.isFinite));

const FEATHER = 0.15; // m: each patch fades into the splats over this much of every edge
const MASK = 256; // px

/**
 * Draw measured photo planes. The opaque core is drawn before the translucent splats and hides what is
 * behind it; the feathered border writes no depth and is blended after them, so the photo fades into the
 * splats instead of ending in a hard edge. Walkability comes from the grid alone.
 */
export function addSurfaces(scene, { base, surfaces = [] }, loader = new THREE.TextureLoader()) {
  const textures = new Map(); // image -> { texture, loaded, materials waiting for it }
  const patches = [];
  for (const p of surfaces) {
    if (!p || !matrix(p.corners, 3) || !matrix(p.uv, 2) ||
        typeof p.texture !== 'string' || !/^[\w-]+\.(?:jpe?g|webp|png)$/i.test(p.texture)) continue;
    if (!textures.has(p.texture)) {
      const entry = { texture: null, loaded: false, materials: [] };
      // An unloaded or missing image must never turn into a white rectangle.
      entry.texture = loader.load(`${base}/${p.texture}`, () => {
        entry.loaded = true;
        entry.materials.forEach((m) => { m.visible = true; });
      });
      entry.texture.colorSpace = THREE.SRGBColorSpace;
      entry.texture.anisotropy = 4;
      textures.set(p.texture, entry);
    }
    const entry = textures.get(p.texture);
    const [c0, c1, c2] = p.corners.map((c) => new THREE.Vector3(...c));
    const { core, edge } = edgeMasks(c0.distanceTo(c1), c0.distanceTo(c2));
    const geo = new THREE.BufferGeometry();
    geo.setAttribute('position', new THREE.Float32BufferAttribute(p.corners.flat(), 3));
    geo.setAttribute('uv', new THREE.Float32BufferAttribute(p.uv.flat(), 2));
    geo.setIndex([0, 2, 1, 1, 2, 3]);
    const layers = [
      [new THREE.MeshBasicMaterial({ map: entry.texture, alphaMap: core, alphaTest: 0.5 }), -10],
      [new THREE.MeshBasicMaterial({ map: entry.texture, alphaMap: edge, transparent: true, depthWrite: false }), 1000],
    ];
    for (const [material, order] of layers) {
      material.visible = entry.loaded;
      entry.materials.push(material);
      const mesh = new THREE.Mesh(geo, material);
      mesh.renderOrder = order;
      scene.add(mesh);
      patches.push(mesh);
    }
  }
  return () => {
    const geometries = new Set();
    for (const patch of patches) {
      scene.remove(patch);
      geometries.add(patch.geometry);
      patch.material.alphaMap.dispose();
      patch.material.dispose();
    }
    geometries.forEach((g) => g.dispose());
    for (const { texture } of textures.values()) texture.dispose();
  };
}

/** Masks for a w x h metre patch: `core` is 1 where fully opaque, `edge` is the easing border and 0 elsewhere. */
function edgeMasks(w, h) {
  const ease = (d, len) => {
    const t = Math.min(1, (d * len) / Math.min(FEATHER, len / 3));
    return t * t * (3 - 2 * t);
  };
  const make = (pick) => {
    const canvas = document.createElement('canvas');
    canvas.width = canvas.height = MASK;
    const ctx = canvas.getContext('2d');
    const img = ctx.createImageData(MASK, MASK);
    for (let j = 0; j < MASK; j++) {
      for (let i = 0; i < MASK; i++) {
        const u = (i + 0.5) / MASK, v = (j + 0.5) / MASK;
        const a = Math.round(255 * pick(ease(Math.min(u, 1 - u), w) * ease(Math.min(v, 1 - v), h)));
        const k = (j * MASK + i) * 4;
        img.data[k] = img.data[k + 1] = img.data[k + 2] = a;
        img.data[k + 3] = 255;
      }
    }
    ctx.putImageData(img, 0, 0);
    const tex = new THREE.CanvasTexture(canvas);
    tex.colorSpace = THREE.NoColorSpace;
    // Nearest sampling keeps the core and the border meeting on the same texel edge: no gap, no overlap.
    tex.magFilter = tex.minFilter = THREE.NearestFilter;
    tex.generateMipmaps = false;
    return tex;
  };
  return { core: make((a) => (a >= 0.999 ? 1 : 0)), edge: make((a) => (a >= 0.999 ? 0 : a)) };
}
