import { readFileSync } from 'node:fs';
import { resolve } from 'node:path';
import { NavGrid, nearestFloorIndex } from '../src/nav.js';
import { PoiStore } from '../src/pois.js';
import { Router } from '../src/route.js';

function checkPath(nav, points) {
  let height = points[0][1];
  for (let i = 1; i < points.length; i++) {
    const [x, , z] = points[i - 1];
    const [endX, endY, endZ] = points[i];
    const dx = endX - x, dz = endZ - z;
    const steps = Math.max(1, Math.ceil(Math.hypot(dx, dz) / (nav.cell / 8)));
    for (let step = 1; step <= steps; step++) {
      const at = step / steps;
      const px = x + dx * at, pz = z + dz * at;
      height = nav.stand(px, pz, height);
      if (height === null) return { segment: i, x: px, z: pz, reason: 'blocked by the walkable map' };
    }
    if (height !== endY) return { segment: i, x: endX, z: endZ, height, endY, reason: 'wrong surface height' };
  }
  return null;
}

const [scene] = process.argv.slice(2);
if (!scene) {
  console.error('Usage: node tools/check_routes.mjs <scene folder>');
  process.exit(2);
}

try {
  const read = (file) => readFileSync(resolve(scene, file));
  const manifest = JSON.parse(read('manifest.json'));
  const bytes = read(manifest.nav.file);
  const nav = new NavGrid(manifest.nav, new Int16Array(bytes.buffer, bytes.byteOffset, bytes.length / 2));
  const pois = new PoiStore(manifest.name, [], () => null);
  pois.import(read('pois.json'));
  const placed = pois.list().filter((poi) => poi.position);
  if (placed.length < 2) throw new Error('Place at least two destinations before checking routes.');

  for (const poi of placed) {
    const [x, y, z] = poi.position;
    if (poi.floor >= manifest.floors.length || nearestFloorIndex(manifest.floors, y) !== poi.floor ||
        nav.stand(x, z, y, 0, 0) !== y) {
      throw new Error(`Place "${poi.name}" on a walkable surface on its stated floor.`);
    }
  }

  const router = new Router(nav, manifest.floors);
  const report = {
    scene: manifest.name,
    placedPois: placed.length,
    pairs: placed.length * (placed.length - 1),
    crossFloorPairs: 0,
    reached: 0,
    blockedRoutes: 0,
    failures: [],
    examples: { detours: [], crossFloor: null },
  };
  const detours = new Map();
  const example = (from, to, route) => ({
    from: from.name, fromFloor: manifest.floors[from.floor].name,
    to: to.name, toFloor: manifest.floors[to.floor].name, metres: route.length,
  });
  for (const from of placed) {
    for (const to of placed) {
      if (from === to) continue;
      if (from.floor !== to.floor) report.crossFloorPairs++;
      const route = router.find(from.position, to.position);
      const failure = checkPath(nav, route.points);
      if (failure) report.blockedRoutes++;
      if (!route.exact || failure) {
        report.failures.push({ from: from.id, to: to.id, ...(failure ?? { reason: 'destination unreachable' }) });
        continue;
      }
      report.reached++;
      if (from.floor !== to.floor) {
        if (!report.examples.crossFloor || route.length < report.examples.crossFloor.metres) {
          report.examples.crossFloor = example(from, to, route);
        }
      } else if (route.floors.length === 1) {
        // A bend alone need not be a detour. Check that a straight walk really is blocked.
        const direct = Math.hypot(...from.position.map((v, i) => v - to.position[i]));
        const extra = route.length - direct;
        if (extra <= (detours.get(from.floor)?.extraMetres ?? 0)) continue;
        const hit = checkPath(nav, [from.position, to.position]);
        if (hit) detours.set(from.floor, { ...example(from, to, route), extraMetres: extra, straightWalk: hit });
      }
    }
  }
  report.examples.detours = [...detours.values()];
  console.log(JSON.stringify(report, null, 2));
  if (report.failures.length) process.exitCode = 1;
} catch (error) {
  console.error(error.message);
  process.exitCode = 1;
}
