import test from 'node:test';
import assert from 'node:assert/strict';
import { NavGrid, NOT_WALKABLE as NW, nearestFloorIndex, levelHeights } from '../src/nav.js';

const CELL = 0.05;

/**
 * Build a grid from a painter: paint(layer, col, row) -> height in metres or null.
 * Origin is (0, 0), so cell (c, r) is centred at ((c+.5)*CELL, (r+.5)*CELL).
 */
function makeGrid(width, depth, layers, paint, opts) {
  const data = new Int16Array(width * depth * layers).fill(NW);
  for (let l = 0; l < layers; l++) {
    for (let r = 0; r < depth; r++) {
      for (let c = 0; c < width; c++) {
        const h = paint(l, c, r);
        if (h !== null && h !== undefined) data[l * width * depth + r * width + c] = Math.round(h * 1000);
      }
    }
  }
  return new NavGrid({ origin: [0, 0], cell: CELL, width, depth, layers }, data, opts);
}

// 10 m x 10 m open floor at y = 0 (200 x 200 cells)
const open = () => makeGrid(200, 200, 1, () => 0);

test('rejects a data array whose size does not match the metadata', () => {
  assert.throws(() => new NavGrid({ origin: [0, 0], cell: 0.05, width: 4, depth: 4, layers: 1 }, new Int16Array(15)), /mismatch/);
});

test('layer choice: picks the surface nearest the foot height', () => {
  // two overlapping surfaces: ground at 0, upper floor at 3.05
  const g = makeGrid(40, 40, 2, (l) => (l === 0 ? 0 : 3.05));
  assert.equal(g.probeCell(10, 10, 0), 0);
  assert.equal(g.probeCell(10, 10, 3.0), 3.05);
  assert.equal(g.probeCell(10, 10, 3.05), 3.05);
  // neither surface is within the step limits from mid-air
  assert.equal(g.probeCell(10, 10, 1.5), null);
});

test('layer choice: stairs over open floor choose by height, not by layer index', () => {
  // layer 0: ground everywhere. layer 1: a stair surface rising 0.2 m per 5 cells over it.
  const g = makeGrid(60, 20, 2, (l, c) => (l === 0 ? 0 : c < 10 ? null : 0.2 + (c - 10) * 0.04));
  // at c = 20 the stair is at 0.6 m; standing on the ground (0) cannot step onto it
  assert.equal(g.probeCell(20, 5, 0), 0);
  // standing on the stair at 0.6 chooses the stair, not the ground 0.6 m below
  assert.equal(g.probeCell(20, 5, 0.6), 0.6);
  // a foot at 0.3 sees the stair surface 0.3 up and the ground 0.3 down: ties go to the lower layer
  assert.equal(g.probeCell(20, 5, 0.3), 0);
  // slightly above the midpoint, the stair wins
  assert.equal(g.probeCell(20, 5, 0.31), 0.6);
});

test('stairs: walking up a ramp follows the surface and ends at the top height', () => {
  // ramp from x = 1 m to x = 5 m rising 3 m (slope 0.75), floor beyond it, 1.2 m wide
  const g = makeGrid(200, 40, 1, (l, c, r) => {
    if (r < 10 || r > 30) return null;
    const x = (c + 0.5) * CELL;
    if (x < 1) return 0;
    if (x < 5) return ((x - 1) / 4) * 3;
    return 3;
  });
  let p = { x: 0.6, y: 0, z: 1 };
  for (let i = 0; i < 500; i++) {
    const m = g.move(p.x, p.y, p.z, 0.02, 0);
    p = { x: m.x, y: m.y, z: m.z };
  }
  assert.ok(p.x > 5.5, `reached x=${p.x}`);
  assert.ok(Math.abs(p.y - 3) < 0.01, `ended at y=${p.y}`);
});

test('walls: a blocked move leaves the player at least a body radius from the wall', () => {
  // wall: cells with col >= 100 (x >= 5 m) are not walkable
  const g = makeGrid(200, 200, 1, (l, c) => (c < 100 ? 0 : null));
  const m = g.move(4, 0, 5, 3, 0);
  assert.ok(m.blockedX);
  assert.ok(!m.blockedZ);
  assert.ok(m.x > 4.0, 'moved some of the way');
  assert.ok(m.x <= 5 - 0.2 + 1e-6, `stopped at x=${m.x}, inside the body radius`);
  assert.ok(m.x > 5 - 0.2 - 0.1, `stopped too early at x=${m.x}`);
});

test('sliding: the component along a wall survives, the component into it is dropped', () => {
  const g = makeGrid(200, 200, 1, (l, c) => (c < 100 ? 0 : null));
  // diagonal move into the x = 5 m wall: z must still advance
  const m = g.move(4.7, 0, 5, 0.5, 0.5);
  assert.ok(m.blockedX);
  assert.ok(Math.abs(m.z - 5.5) < 1e-6, `z advanced to ${m.z}`);
  assert.ok(m.x <= 4.8 + 1e-6);
  // and the symmetric case: a wall along x (rows >= 100 blocked), slide in x
  const g2 = makeGrid(200, 200, 1, (l, c, r) => (r < 100 ? 0 : null));
  const m2 = g2.move(5, 0, 4.7, 0.5, 0.5);
  assert.ok(m2.blockedZ);
  assert.ok(Math.abs(m2.x - 5.5) < 1e-6);
});

test('step limits: 0.30 m rise ok, 0.31 m blocked; 0.50 m drop ok, 0.51 m blocked', () => {
  const stepGrid = (h) => makeGrid(100, 20, 1, (l, c) => (c < 50 ? 0 : h));
  // keep the body-radius disc on a single surface by putting the step far from the start
  const walk = (g, from, to) => g.move(from, 0, 0.5, to - from, 0);

  let m = walk(stepGrid(0.3), 1.0, 4.0);
  assert.ok(!m.blockedX && Math.abs(m.y - 0.3) < 1e-9, `0.30 rise: ${JSON.stringify(m)}`);
  m = walk(stepGrid(0.31), 1.0, 4.0);
  assert.ok(m.blockedX && m.y === 0, `0.31 rise should block: ${JSON.stringify(m)}`);

  const dropGrid = (h) => makeGrid(100, 20, 1, (l, c) => (c < 50 ? 0 : h));
  m = dropGrid(-0.5).move(1.0, 0, 0.5, 3.0, 0);
  assert.ok(!m.blockedX && Math.abs(m.y + 0.5) < 1e-9, `0.50 drop: ${JSON.stringify(m)}`);
  m = dropGrid(-0.51).move(1.0, 0, 0.5, 3.0, 0);
  assert.ok(m.blockedX && m.y === 0, `0.51 drop should block: ${JSON.stringify(m)}`);
});

test('out of grid: positions outside the grid are not standable and moves off the edge block', () => {
  const g = open();
  assert.equal(g.stand(-1, 5, 0), null);
  assert.equal(g.stand(5, -1, 0), null);
  assert.equal(g.stand(11, 5, 0), null);
  assert.equal(g.stand(5, 11, 0), null);
  assert.equal(g.stand(NaN, 5, 0), null);
  assert.equal(g.stand(Infinity, 5, 0), null);
  assert.equal(g.heightAtCell(0, -1, 0), null);
  assert.equal(g.heightAtCell(0, 0, 200), null);
  // walking off the west edge stops one body radius inside it
  const m = g.move(1, 0, 5, -5, 0);
  assert.ok(m.blockedX);
  assert.ok(m.x >= 0.2 - 1e-6 && m.x < 0.3, `stopped at x=${m.x}`);
});

test('body radius: a 0.3 m gap blocks, a 0.5 m gap lets the player through', () => {
  const door = (gapMetres) =>
    makeGrid(200, 200, 1, (l, c, r) => {
      const z = (r + 0.5) * CELL;
      if (Math.abs(z - 5) < 0.15 && Math.abs((c + 0.5) * CELL - 5) > gapMetres / 2) return null;
      return 0;
    });
  // wall is a 0.3 m thick strip at z = 5 with a gap centred on x = 5
  let m = door(0.3).move(5, 0, 4.0, 0, 2);
  assert.ok(m.blockedZ && m.z < 4.9, `narrow gap should block, z=${m.z}`);
  m = door(0.5).move(5, 0, 4.0, 0, 2);
  assert.ok(!m.blockedZ && Math.abs(m.z - 6) < 1e-6, `wide gap should pass, z=${m.z}`);
});

test('a large dt step cannot tunnel through a thin wall', () => {
  // one-cell-thick wall at col 100
  const g = makeGrid(200, 200, 1, (l, c) => (c === 100 ? null : 0));
  const m = g.move(4.5, 0, 5, 2, 0);
  assert.ok(m.blockedX);
  assert.ok(m.x < 5, `tunnelled to x=${m.x}`);
});

test('body clearance follows the exact position, including both sides of a doorway', () => {
  const g = makeGrid(200, 200, 1, (l, c, r) =>
    r >= 98 && r <= 101 && (c < 95 || c >= 105) ? null : 0);
  // The 50 cm doorway leaves 5 cm of lateral tolerance for a 40 cm body.
  for (const x of [4.96, 5.04]) {
    const m = g.move(x, 0, 4, 0, 2);
    assert.ok(Math.abs(m.z - 6) < 1e-6, `doorway at x=${x}: ${JSON.stringify(m)}`);
  }
  // Sampling cell centres must not let the body overlap a wall near a cell edge.
  const wall = makeGrid(200, 200, 1, (l, c) => c < 100 ? 0 : null);
  assert.equal(wall.stand(4.81, 5, 0), null);
  assert.equal(wall.stand(4.79, 5, 0), 0);
  const corner = makeGrid(200, 200, 1, (l, c, r) => c === 100 && r === 100 ? null : 0);
  assert.equal(corner.stand(4.87, 4.87, 0), null, 'body must not overlap a cell corner');
});

test('slides along a diagonal grid wall without sticking on its cell corners', () => {
  const g = makeGrid(200, 200, 1, (l, c, r) => c + r < 200 ? 0 : null);
  let p = { x: 4, y: 0, z: 5 };
  const positions = [];
  for (let i = 0; i < 180; i++) {
    p = g.move(p.x, p.y, p.z, 0.025, 0.005);
    assert.notEqual(g.stand(p.x, p.z, p.y), null, 'body stays clear of the wall');
    if (i === 90) positions.push({ ...p });
  }
  assert.ok(p.x - positions[0].x > 0.5, `stuck on diagonal wall: ${JSON.stringify(p)}`);
  assert.ok(p.z < positions[0].z - 0.5, 'movement follows the wall tangent');
});

test('an inside corner stops motion and reversing leaves it immediately', () => {
  const g = makeGrid(200, 200, 1, (l, c, r) => c < 100 && r < 100 ? 0 : null);
  const p = g.move(4, 0, 4, 2, 2);
  assert.ok(p.x <= 4.8 + 1e-6 && p.z <= 4.8 + 1e-6);
  const back = g.move(p.x, p.y, p.z, -0.2, -0.2);
  assert.ok(Math.abs(back.x - p.x + 0.2) < 1e-6);
  assert.ok(Math.abs(back.z - p.z + 0.2) < 1e-6);
});

test('place: snaps to the nearest surface ignoring step limits, nudges away from walls', () => {
  const g = makeGrid(80, 80, 2, (l, c, r) => (l === 0 ? 0 : c > 40 ? 3.05 : null));
  // in mid-air at 1.4 m over a two-layer area: nearest is the ground (1.4 vs 1.65)
  assert.deepEqual(g.place((60 + 0.5) * CELL, 2, 1.4), { x: (60 + 0.5) * CELL, y: 0, z: 2 });
  // from 2.5 m the upper floor is nearer
  assert.equal(g.place((60 + 0.5) * CELL, 2, 2.5).y, 3.05);
  // right at the grid edge the disc fails, so it nudges inward
  const p = g.place(0.02, 2, 0);
  assert.ok(p && p.x > 0.2);
  assert.equal(g.place(-5, 2, 0), null);
});

test('nearestFloorIndex and levelHeights', () => {
  const floors = [{ name: 'G', y: 0 }, { name: 'F1', y: 3.05 }];
  assert.equal(nearestFloorIndex(floors, 0.4), 0);
  assert.equal(nearestFloorIndex(floors, 1.4), 0);
  assert.equal(nearestFloorIndex(floors, 1.6), 1);
  assert.equal(nearestFloorIndex(floors, 3.0), 1);

  const g = makeGrid(10, 10, 2, (l, c) => (l === 0 ? (c < 5 ? 0 : 1.5) : c < 5 ? 3.05 : null));
  const lvl0 = levelHeights(g, 0, 1.2);
  assert.equal(lvl0[0], 0); // ground
  assert.ok(Number.isNaN(lvl0[7])); // 1.5 m is out of +-1.2 of 0
  const lvl1 = levelHeights(g, 3.05, 1.2);
  assert.ok(Math.abs(lvl1[0] - 3.05) < 1e-5);
  assert.ok(Number.isNaN(lvl1[7])); // 1.5 m is 1.55 below 3.05
});
