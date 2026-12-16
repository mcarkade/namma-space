import test from 'node:test';
import assert from 'node:assert/strict';
import { NavGrid, NOT_WALKABLE } from '../src/nav.js';
import { doorDirectory, facingDoor, sceneTransfer, searchAcrossDoors } from '../src/transfers.js';

const grid = { origin: [0, 0], width: 50, depth: 50, cell: 0.1, layers: 1 };
const floors = [{ name: 'Third floor', y: 0 }];
const portal = {
  id: 'side-door', name: 'Gallery entrance', entryYaw: 0, category: 'facility', aliases: [],
  position: [2.5, 0, 2.5], floor: 0,
  connection: { scene: 'gallery', entry: 'inside', name: 'Gallery', action: 'Enter gallery' },
};
const inside = { ...portal, id: 'inside', name: 'Gallery exit', entryYaw: Math.PI, position: [1, 0, 1] };
const desk = { id: 'art & design', name: 'Design desk', floor: 0, category: 'item', aliases: ['help'], position: [4, 0, 3] };

test('search for a nearby room routes via the local pin and carries the chosen goal across the door', () => {
  const nav = new NavGrid(grid, new Int16Array(2500));
  const door = doorDirectory(portal, { places: [inside, desk], nav, floors });
  const [result] = searchAcrossDoors([], [door], 'help');
  assert.equal(result.via, portal);
  assert.equal(result.poi, desk);
  assert.equal(result.distance, undefined);
  assert.equal(searchAcrossDoors([], [door], '').length, 1);
  const leg = sceneTransfer(result.via, 'lobby', result.poi);
  assert.equal(leg.label, 'Enter gallery');
  assert.equal(leg.href, '?scene=gallery&entry=inside&poi=art+%26+design&door=1');
});

test('a missing, blocked or misconfigured doorway offers no transition', () => {
  const nav = new NavGrid(grid, new Int16Array(2500));
  const check = (places) => doorDirectory(portal, { places, nav, floors });
  assert.equal(check([desk]), null);
  assert.equal(check([inside, inside]), null);
  assert.equal(check([{ ...inside, entryYaw: '90' }]), null);
  nav.data[10 * grid.width + 10] = NOT_WALKABLE;
  assert.equal(check([inside, desk]), null);
  assert.equal(sceneTransfer({ connection: { ...portal.connection, action: ' ' } }, 'lobby'), null);
  assert.equal(sceneTransfer({ connection: { ...portal.connection, poi: 'inside' } }, 'lobby'), null);
});

test('free walking only offers a door on approach with a clear last step', () => {
  const nav = new NavGrid(grid, new Int16Array(2500));
  const walker = { pos: { x: 2.5, y: 0, z: 1.75 }, yaw: Math.PI, nav };
  const door = { via: portal };
  const check = (floor = 0) => facingDoor([door], walker, floor, [portal]);
  assert.equal(check(), door);
  assert.equal(check(1), undefined);
  walker.yaw = 0;
  assert.equal(check(), undefined);
  walker.yaw = Math.PI;
  nav.data.fill(NOT_WALKABLE, 20 * grid.width, 21 * grid.width);
  assert.equal(check(), undefined);
});
