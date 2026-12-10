import { expect, test } from 'vitest';
import { readPlanFit } from '../../src/plan-fit.js';

const floors = [{ name: 'First floor' }, { name: 'Second floor' }];
const row = {
  floor: 'SF', image: 'plan second.png', transform: { scale: 0.035, theta: 0.5, tx: 1, tz: -2 },
  places: [{ id: 'vitamin', flagged: true }, { id: 'study', flagged: false }],
};

test('matches a partial report by name and asks about all places on an ambiguous floor', () => {
  const result = readPlanFit({ floors: [null, { ...row, floor: 'B2' }, { ...row, ambiguous: true }] }, floors);
  expect([...result.entries()]).toEqual([[1, { overlay: { image: row.image, ...row.transform }, checks: ['vitamin', 'study'] }]]);
});

test('uses the supplied floor index and keeps place checks when the image cannot be drawn', () => {
  const report = { floors: [
    { ...row, floor_index: 3 },
    { ...row, floor_index: 0, transform: { ...row.transform, scale: 0 } },
    { ...row, floor_index: 1, image: '../file.png' },
  ] };
  expect([...readPlanFit(report, floors).values()]).toEqual([
    { overlay: null, checks: ['vitamin'] }, { overlay: null, checks: ['vitamin'] },
  ]);
  expect(readPlanFit({}, floors).size).toBe(0);
});

test('legacy reports match known floors and never substitute an explicitly named different floor', () => {
  const report = { floors: [{ ...row, floor: 'FF' }, row] };
  const named = [{ name: 'Ground floor' }, { name: 'Second floor' }];
  expect([...readPlanFit(report, named).keys()]).toEqual([1]);
  const custom = [{ name: 'Reading rooms' }, { name: 'Study hall' }];
  expect([...readPlanFit(report, custom).keys()]).toEqual([0, 1]);
});
