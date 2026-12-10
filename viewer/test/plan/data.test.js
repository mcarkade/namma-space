import { describe, expect, test } from 'vitest';
import { newFloor, readPlan, scaleFromPoints, writePlan } from '../../src/plan.js';

const floor = {
  floor: 'FF',
  image: 'plans/first floor.jpg',
  metres_per_unit: 0.025,
  walkable: [
    { kind: 'corridor', points: [[0, 0], [100, 0], [100, 100]], width_m: 2 },
    { kind: 'area', points: [[0, 0], [20, 0], [20, 20]] },
  ],
  stairs: [{ id: 'A', at: [100, 100], to: ['SF'] }],
  lifts: [{ id: 'L1', at: [10, 0] }],
  markers: [{ id: 'M2', at: [20, 0] }],
  places: [
    { name: 'VK 165', category: 'room', aliases: ['165'], at: [20, 30], door: [20, 0] },
    { name: 'Help desk', category: 'facility', aliases: [], at: [10, 0] },
  ],
};

describe('floor plans', () => {
  test('sets the scale with the straight-line distance between two image points', () => {
    expect(scaleFromPoints([12, 9], [15, 13], 2.5)).toBe(0.5);
    expect(scaleFromPoints([15, 13], [12, 9], 2.5)).toBe(0.5);
  });

  test('writes only the plan fields and reads them back, including optional images and doors', () => {
    const second = { ...floor, floor: 'SF', stairs: [{ id: 'A', at: [30, 20], to: ['FF'] }], image: undefined };
    const draft = [{ ...floor, name: 'Reading rooms', asset: 'local-image' }, second];
    const expected = { version: 1, floors: [floor, JSON.parse(JSON.stringify(second))] };
    const json = writePlan(draft);
    expect(JSON.parse(json)).toEqual(expected);
    expect(readPlan(json)).toEqual(expected.floors);
    expect(writePlan(readPlan(json))).toBe(json);
  });

  test('explains how to fix missing scale and invalid geometry', () => {
    expect(() => scaleFromPoints([3, 4], [3, 4], 2)).toThrow('Choose two different points on the plan.');
    expect(() => scaleFromPoints([0, 0], [3, 4], 0)).toThrow('Enter a distance greater than zero in metres.');
    expect(() => writePlan([newFloor('ff', 'Reading rooms', [])])).toThrow('Reading rooms. Set the scale using a known distance.');
    expect(() => writePlan([{ ...floor, walkable: [] }])).toThrow('Trace a corridor or an open area before downloading.');
    expect(() => writePlan([{ ...floor, walkable: [{ ...floor.walkable[0], width_m: -1 }] }])).toThrow('Enter a corridor width greater than zero in metres.');
    expect(() => writePlan([{ ...floor, walkable: [{ kind: 'area', points: [[0, 0], [1, 1], [2, 2]] }] }])).toThrow('Draw the corners around an open area.');
  });

  test('rejects invalid files, repeated survey floors and stairs leading to the same floor', () => {
    expect(() => readPlan('invalid json')).toThrow('This file could not be read. Choose a plan.json file.');
    expect(() => writePlan([floor, { ...floor, floor: '1F' }])).toThrow('Each floor needs its own survey floor code.');
    expect(() => writePlan([{ ...floor, stairs: [{ id: 'A', at: [0, 0], to: ['1F'] }] }])).toThrow('Choose which other floor the stairs lead to.');
  });
});
