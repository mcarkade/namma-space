import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { align, checkMarks, shiftTo, toModel, toPhone } from '../src/ar-math.js';
import { cumulative, nextCue, pointAt, routeProgress } from '../src/path.js';
import { NavGrid, nearestFloorIndex } from '../src/nav.js';
import { Router } from '../src/route.js';

const close = (a, b, tol = 1e-9) => a.forEach((v, i) => assert.ok(Math.abs(v - b[i]) < tol, `${a} vs ${b}`));

test('two marks recover the turn and shift between phone and model', () => {
  const truth = { yaw: 2.1, t: [4, -0.3, -7] };
  const places = [[1, 0, 2], [9, 0, -3], [-4, 3, 6]];
  const marks = places.map((model) => ({ model, phone: toPhone(truth, model) }));
  const fit = align(marks.slice(0, 2));
  assert.ok(Math.abs(fit.yaw - truth.yaw) < 1e-9);
  close(fit.t, truth.t);
  close(toModel(fit, marks[2].phone), places[2]);
  assert.ok(Math.abs(fit.modelSpan - Math.hypot(8, 5)) < 1e-9);
  assert.ok(Math.abs(fit.phoneSpan - fit.modelSpan) < 1e-9);
  assert.ok(fit.misfit < 1e-9);
  assert.equal(checkMarks(fit), null);
});

test('toPhone undoes toModel', () => {
  const T = { yaw: -0.7, t: [1, 2, 3] };
  close(toPhone(T, toModel(T, [5, -1, 8])), [5, -1, 8]);
});

test('marks too close or at the wrong places are refused', () => {
  const T = { yaw: 0.4, t: [0, 0, 0] };
  const near = align([[0, 0, 0], [1.5, 0, 1]].map((model) => ({ model, phone: toPhone(T, model) })));
  assert.match(checkMarks(near), /at least 3 m apart/);
  // The visitor stood at the wrong second place: 8 m in the model, 5 m marked.
  const wrong = align([{ model: [0, 0, 0], phone: [0, 0, 0] }, { model: [8, 0, 0], phone: [5, 0, 0] }]);
  assert.match(checkMarks(wrong), /mark again/);
});

test('a fresh mark corrects drift without changing the heading', () => {
  const T = { yaw: 1.2, t: [3, 0, 1] };
  const drifted = shiftTo(T, [10, 0, 10], [0.5, 0, -0.2]);
  assert.equal(drifted.yaw, T.yaw);
  close(toModel(drifted, [0.5, 0, -0.2]), [10, 0, 10]);
});

test('route geometry: points along the route and progress', () => {
  const points = [[0, 0, 0], [0, 0, -4], [3, 0, -4]];
  close(pointAt(points, 2), [0, 0, -2]);
  close(pointAt(points, 5.5), [1.5, 0, -4]);
  close(pointAt(points, 99), [3, 0, -4]);
  assert.deepEqual(cumulative(points), [0, 4, 7]);
  const p = routeProgress(points, { x: 0.3, y: 0, z: -1 });
  assert.ok(Math.abs(p.along - 1) < 1e-9 && p.index === 0);
});

test('turn cues: facing -Z, a bend to +X is a right turn and to -X a left turn', () => {
  const floorOf = () => 0;
  assert.deepEqual(nextCue([[0, 0, 0], [0, 0, -4], [3, 0, -4]], 1, floorOf), { kind: 'right', in: 3 });
  assert.deepEqual(nextCue([[0, 0, 0], [0, 0, -4], [-3, 0, -4]], 0, floorOf), { kind: 'left', in: 4 });
  // A gentle bend is not a turn.
  assert.equal(nextCue([[0, 0, 0], [0, 0, -4], [1, 0, -8]], 0, floorOf).kind, 'straight');
  // Past the bend, the rest is straight.
  assert.deepEqual(nextCue([[0, 0, 0], [0, 0, -4], [3, 0, -4]], 4.5, floorOf), { kind: 'straight', in: 2.5 });
});

test('a cross-floor route announces the stairs before the bends of the landing', () => {
  const fixture = new URL('../public/scenes/test-house/', import.meta.url);
  const read = (name) => readFileSync(new URL(name, fixture));
  const manifest = JSON.parse(read('manifest.json'));
  const bin = read('nav.bin');
  const nav = new NavGrid(manifest.nav, new Int16Array(bin.buffer, bin.byteOffset, bin.length / 2));
  const floors = manifest.floors;
  assert.ok(floors.length >= 2, 'fixture has two floors');
  const pois = JSON.parse(read('pois.json')).filter((p) => p.position);
  const a = pois.find((p) => p.floor === 0), b = pois.find((p) => p.floor === 1);
  const route = new Router(nav, floors).find(a.position, b.position);
  assert.ok(route.points.length > 1);
  const floorOf = (y) => {
    const i = nearestFloorIndex(floors, y);
    return Math.abs(floors[i].y - y) < 0.3 ? i : null;
  };
  const along = cumulative(route.points);
  // Walk the route in 0.5 m steps; before the climb, some cue must name floor 1.
  let sawStairs = false;
  for (let s = 0; s < along.at(-1); s += 0.5) {
    const cue = nextCue(route.points, s, floorOf, 25, along);
    if (cue.kind === 'floor') {
      assert.equal(cue.to, 1);
      sawStairs = true;
    }
  }
  assert.ok(sawStairs);
});
