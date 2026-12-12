import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { liftPairs, sceneTransfer, onFloor } from '../src/transfers.js';
import { canShareQr } from '../src/navigation-ui.js';
import { PoiStore, placePhoto, searchPois } from '../src/pois.js';

const shipped = JSON.parse(readFileSync(new URL('../public/scenes/test-house/pois.json', import.meta.url)));
const floors = [{ name: 'Ground floor' }, { name: 'First floor' }];
const from = { x: 2.5, y: 0, z: 2 };
const copy = (p, fields) => ({ ...p, ...fields });
const draft = { id: 'draft', name: 'Draft', category: 'room', aliases: [], position: null, floor: null };

test('search ranks exact names and matches aliases, case, and a typo for every sample POI', () => {
  for (const poi of shipped) {
    assert.equal(searchPois(shipped, poi.name.toUpperCase(), floors, from)[0].poi.id, poi.id);
    assert.equal(searchPois(shipped, poi.aliases[0], floors, from)[0].poi.id, poi.id);
    assert.ok(searchPois(shipped, 'X' + poi.name.slice(1), floors, from).some((r) => r.poi.id === poi.id));
  }
  assert.equal(searchPois(shipped, 'raeding room', floors, from)[0].poi.id, 'reading-room');
  assert.equal(searchPois(shipped, 'redign room', floors, from)[0].poi.id, 'reading-room');
  assert.equal(searchPois(shipped, 'facility', floors, from)[0].poi.category, 'facility');
  assert.equal(searchPois(shipped, 'first floor', floors, from)[0].poi.floor, 1);
});

test('duplicate names appear on both floors with their floor labels', () => {
  const name = 'Help desk';
  const list = [copy(shipped[0], { name }), copy(shipped.at(-1), { name })];
  assert.deepEqual(searchPois(list, name, floors, from).map((r) => r.floor), ['Ground floor', 'First floor']);
  assert.equal(searchPois(list, 'Help desk first', floors, from)[0].poi.floor, 1);
});

test('local POI edits, drafts and deletions persist by scene without replacing new shipped POIs', () => {
  const data = new Map();
  const storage = () => ({ getItem: (k) => data.get(k), setItem: (k, v) => data.set(k, v) });
  const initial = new PoiStore('house', shipped, storage);
  const moved = copy(shipped[0], { name: 'New name', position: [1, 0, 3] });
  initial.put(moved);
  initial.put(draft);
  initial.remove(shipped[1].id);
  const added = copy(shipped[0], { id: 'new' });
  const restored = new PoiStore('house', [...shipped, added], storage).list();
  assert.deepEqual(restored.find((p) => p.id === moved.id), moved);
  assert.deepEqual(restored.find((p) => p.id === draft.id), draft);
  assert.deepEqual(restored.find((p) => p.id === added.id), added);
  assert.ok(!restored.some((p) => p.id === shipped[1].id));
  assert.deepEqual(new PoiStore('other', shipped, storage).list(), shipped);
});

test('export/import round-trips removals, Unicode, and unplaced names', () => {
  const src = new PoiStore('house', shipped, () => null);
  src.remove(shipped[0].id);
  src.put(copy(draft, { name: 'ಕನ್ನಡ' }));
  const dst = new PoiStore('copy', shipped, () => null);
  dst.import(src.export());
  assert.deepEqual(dst.list(), src.list());
  assert.throws(() => dst.import('[{}]'));
  assert.deepEqual(dst.list(), src.list());
});

test('blocked storage getter, reads and writes leave working in-memory edits', () => {
  const deny = () => { throw new Error('denied'); };
  for (const storage of [deny, () => ({ getItem: deny, setItem: deny })]) {
    const store = new PoiStore('house', shipped, storage);
    store.put(draft);
    assert.ok(store.list().some((p) => p.id === draft.id));
    store.remove(draft.id);
    assert.ok(!store.list().some((p) => p.id === draft.id));
    store.import(JSON.stringify([draft]));
    assert.deepEqual(store.list(), [draft]);
  }
});

test('place photos stay in the scene folder and survive editing', () => {
  const store = new PoiStore('house', shipped, () => null);
  const room = { ...shipped[0], photo: 'Door-01.webp' };
  store.put(room);
  const { photo } = JSON.parse(store.export()).find(p => p.id === room.id);
  assert.equal(placePhoto('house', photo), './scenes/house/photos/Door-01.webp');
  for (const bad of [null, '', '../abc.jpg', 'https://example.org/a.jpg', 'x.svg', ['x.png']]) {
    assert.equal(placePhoto('house', bad), null);
  }
});

test('QR sharing needs a published destination and a hosted HTTPS address', () => {
  const store = new PoiStore('house', [draft], () => null);
  store.put({ ...draft, floor: 0, position: [1, 0, 2] });
  assert.equal(store.isPublished(draft.id), false);
  const edited = new PoiStore('house', shipped, () => null);
  edited.put({ ...shipped[0], position: [1.5, 0, 2] });
  assert.equal(edited.isPublished(shipped[0].id), false);
  assert.equal(canShareQr(new URL('https://viewer.example.org')), true);
  for (const url of ['http://localhost:8080', 'https://localhost', 'https://127.0.0.1', 'https://[::1]', 'https://test.local']) {
    assert.equal(canShareQr(new URL(url)), false);
  }
});

test('lift stops must be explicit, unique and served by the same lift', () => {
  const entry = { ...shipped[0], lift: 'north' };
  const exit = { ...shipped.at(-1), lift: 'north' };
  assert.deepEqual(liftPairs([entry, exit], 0, 1), [{ entry, exit }]);
  assert.deepEqual(liftPairs([entry, { ...exit, lift: 'south' }], 0, 1), []);
  assert.deepEqual(liftPairs([entry, entry, exit], 0, 1), []);
  assert.deepEqual(liftPairs([entry, exit], 0, 0), []);
  assert.deepEqual(liftPairs(shipped, 0, 1), []);
  assert.equal(onFloor({ exact: true, floors: [0, 1, 0] }, 0), false);
  assert.equal(onFloor({ exact: false, floors: [0] }, 0), false);
});

test('a building link can only open a named entrance in a different local scene', () => {
  const connection = { scene: 'east', entry: 'west gate', name: 'East block', poi: 'lab' };
  assert.equal(sceneTransfer({ connection }, 'west').href, '?scene=east&entry=west+gate&poi=lab');
  for (const scene of ['west', '..', 'https://other.example']) {
    assert.equal(sceneTransfer({ connection: { ...connection, scene } }, 'west'), null);
  }
});
