// End-to-end check in real Chrome (Playwright). Needs the dev or preview server running.
//   node tools/e2e.mjs [baseUrl] [--shots=<dir>]
// Uses the test-house fixture (node tools/make_test_scene.mjs).
import { createRequire } from 'node:module';
import { mkdirSync } from 'node:fs';
import { join } from 'node:path';
const require = createRequire('C:/Abhinav/Study/BITS/Dump/Club projects/DART/IITB tf 26/Namma Space/work/docs-build/');
const { chromium } = require('playwright');

const base = (process.argv.find((a) => a.startsWith('http')) ?? 'http://127.0.0.1:5391/').replace(/\/?$/, '/');
const shotsDir = process.argv.find((a) => a.startsWith('--shots='))?.slice(8);
if (shotsDir) mkdirSync(shotsDir, { recursive: true });
const shot = (page, name) => shotsDir && page.screenshot({ path: join(shotsDir, `${name}.png`) });

let failed = 0;
const check = (ok, name, detail = '') => {
  console.log(`${ok ? 'PASS' : 'FAIL'}  ${name}${detail ? `  (${detail})` : ''}`);
  if (!ok) failed++;
};
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const BENIGN = /X4122|X3203|X3550|\[vite\]|Program Info Log|GPU stall due to ReadPixels/;

const browser = await chromium.launch({ channel: 'chrome', headless: false, args: ['--ignore-gpu-blocklist'] });

async function open(url, { viewport = { width: 1280, height: 720 }, ...ctxOpts } = {}) {
  const context = await browser.newContext({ viewport, ...ctxOpts });
  const page = await context.newPage();
  const errors = [];
  page.on('console', (m) => m.type() === 'error' && !BENIGN.test(m.text()) && errors.push(m.text()));
  page.on('pageerror', (e) => errors.push(`pageerror: ${e.message}`));
  await page.goto(url);
  return { context, page, errors };
}
const V = (page, fn, arg) => page.evaluate(fn, arg);
let recovered = 0;
/** Chrome drops pointer lock when the window loses OS focus (the viewer then pauses, correctly). Recover and count it. */
async function ensurePlaying(page) {
  await page.bringToFront();
  if ((await V(page, () => __viewer.state)) === 'playing') return;
  recovered++;
  console.log('  (window lost focus / lock: viewer was paused, pressing Resume)');
  const st = await V(page, () => __viewer.state);
  if (st === 'paused') await page.click('#resume');
  else if (st === 'map') await page.keyboard.press('KeyM');
  await sleep(1500);
}
const pos = (page) => V(page, () => ({ ...__viewer.player.pos, eyeY: __viewer.player.eyeY, yaw: __viewer.player.yaw }));

/** Walk toward a world point holding W, steering by setting the yaw; resolves when within tol. */
async function walkTo(page, x, z, { tol = 0.12, ms = 20000, fast = true } = {}) {
  await ensurePlaying(page);
  await page.keyboard.down('KeyW');
  if (fast) await page.keyboard.down('ShiftLeft');
  const t0 = Date.now();
  let p;
  while (Date.now() - t0 < ms) {
    p = await pos(page);
    const dx = x - p.x;
    const dz = z - p.z;
    if (Math.hypot(dx, dz) < tol) break;
    // forward = (-sin yaw, -cos yaw)  =>  yaw = atan2(-dx, -dz)
    await V(page, (yaw) => __viewer.setLook(yaw, 0), Math.atan2(-dx, -dz));
    await sleep(30);
  }
  await page.keyboard.up('KeyW');
  if (fast) await page.keyboard.up('ShiftLeft');
  await sleep(400);
  return pos(page);
}

/* ------------------------------------------------------------ phase 1: real pointer lock */
{
  const { context, page: lp, errors: le } = await open(`${base}?debug=1`);
  await lp.waitForSelector('#start:not([disabled])', { timeout: 60000 });
  await lp.click('#start');
  await sleep(800);
  const locked = await V(lp, () => Boolean(document.pointerLockElement));
  check(locked, 'click on "Click to explore" acquires pointer lock');
  if (locked) {
    // a programmatic unlock stands in for Esc (Chrome swallows the Esc keydown while locked)
    await V(lp, () => document.exitPointerLock());
    await sleep(400);
    check((await V(lp, () => __viewer.state)) === 'paused' && (await lp.isVisible('#pause')), 'losing pointer lock shows the pause overlay');
    await lp.click('#resume');
    await sleep(900);
    check((await V(lp, () => __viewer.state)) === 'playing' && (await V(lp, () => Boolean(document.pointerLockElement))), 'Resume re-acquires pointer lock');
  }
  check(le.length === 0, 'no console errors in the pointer-lock phase', le.slice(0, 2).join(' | '));
  await context.close();
}

/* ------------------------------------------------------------ phase 2: main scenario (lock=0: physical mouse noise cannot turn the camera) */
const { page, errors } = await open(`${base}?debug=1&lock=0`);
await page.waitForSelector('#start:not([disabled])', { timeout: 60000 });
check(await page.isVisible('#loading'), 'start overlay visible');
check((await page.textContent('#scene-name')) === 'Test house', 'scene name shown', await page.textContent('#scene-name'));
check((await page.textContent('#start')).includes('Click to explore'), 'start button says "Click to explore"');
check((await page.textContent('#bar-text')).includes('splats'), 'progress finished', await page.textContent('#bar-text'));
await shot(page, '01-loading');

const gpu = await V(page, () => __viewer.gpu);
console.log('GPU:', gpu);

await page.click('#start');
await sleep(800);
const locked = false; // this phase runs in drag-look mode
check((await V(page, () => __viewer.state)) === 'playing', 'state is playing after click');
check(await page.isVisible('#hud'), 'HUD visible');
await shot(page, '02-spawn');

// --- movement smoothing: no instant start/stop
await ensurePlaying(page);
{
  await V(page, () => __viewer.setLook(Math.PI / 2, 0)); // face west along the room
  const a = await pos(page);
  await page.keyboard.down('KeyW');
  await sleep(40);
  const v1 = await V(page, () => Math.hypot(__viewer.player.vel.x, __viewer.player.vel.z));
  await sleep(900);
  const v2 = await V(page, () => Math.hypot(__viewer.player.vel.x, __viewer.player.vel.z));
  await page.keyboard.up('KeyW');
  await sleep(30);
  const v3 = await V(page, () => Math.hypot(__viewer.player.vel.x, __viewer.player.vel.z));
  check(v1 < 1.0 && v2 > 1.2 && v2 <= 1.31, 'walk speed ramps to ~1.3 m/s', `v@40ms=${v1.toFixed(2)} v@1s=${v2.toFixed(2)}`);
  check(v3 > 0.1 && v3 < v2, 'deceleration is smoothed, not instant', `v@30ms after release=${v3.toFixed(2)}`);
  await sleep(600);
  const b = await pos(page);
  check(b.x < a.x, 'moved west with yaw=pi/2', `x ${a.x.toFixed(2)} -> ${b.x.toFixed(2)}`);
}

// --- walls
await ensurePlaying(page);
await V(page, () => (__viewer.player.teleport(2.5, 0, 2.0), __viewer.setLook(0, 0)));
await sleep(200);
{
  await page.keyboard.down('KeyW');
  await page.keyboard.down('ShiftLeft');
  await sleep(2500);
  await page.keyboard.up('KeyW');
  await page.keyboard.up('ShiftLeft');
  const p = await pos(page);
  check(p.z >= 0.45 && p.z <= 0.56, 'walking into the north wall stops at a body radius', `z=${p.z.toFixed(3)} (wall at 0.30)`);
  await shot(page, '03-at-wall');
}
await ensurePlaying(page);
// sliding: face north-west into the north wall; x must keep decreasing while z is pinned
{
  await V(page, () => __viewer.setLook(Math.PI / 4, 0));
  const a = await pos(page);
  await page.keyboard.down('KeyW');
  await sleep(1000);
  await page.keyboard.up('KeyW');
  const b = await pos(page);
  check(b.x < a.x - 0.5 && Math.abs(b.z - a.z) < 0.02, 'slides along the wall', `dx=${(b.x - a.x).toFixed(2)} dz=${(b.z - a.z).toFixed(3)}`);
}
// pillar in room B is solid
await ensurePlaying(page);
{
  await V(page, () => __viewer.player.teleport(9.1, 0, 0.8));
  await V(page, () => __viewer.setLook(0, 0)); // toward -Z? pillar is at z 1.8..2.2 so face +Z
  await V(page, () => __viewer.setLook(Math.PI, 0));
  await page.keyboard.down('KeyW');
  const trace = [];
  for (let i = 0; i < 6; i++) {
    await sleep(300);
    const q = await pos(page);
    trace.push(`${q.x.toFixed(2)},${q.z.toFixed(2)}`);
  }
  await page.keyboard.up('KeyW');
  const p = await pos(page);
  console.log('pillar trace (x,z):', trace.join('  '));
  check(p.z < 1.8, 'pillar blocks the player', `z=${p.z.toFixed(2)} (pillar starts z=1.8, body 0.2)`);
}

// --- route to the first floor with a sampled eye height, stairs included
await V(page, () => (__viewer.player.teleport(2.5, 0, 2.0), __viewer.setLook(0, 0)));
await sleep(300);
const eyeSamples = [];
const sampler = setInterval(async () => {
  try {
    eyeSamples.push(await V(page, () => [performance.now(), __viewer.player.eyeY]));
  } catch {
    /* page closing */
  }
}, 16);
const labelBefore = await page.textContent('#mini-label');
let p = null;
for (const [x, z] of [[2.5, 3.5], [2.5, 4.9], [11.9, 4.9], [11.9, 6.3], [7.2, 6.3], [5.0, 6.3]]) {
  p = await walkTo(page, x, z, { fast: false });
  if (x === 11.9 && z === 6.3) await shot(page, '04-stair-foot');
  if (x === 7.2) await shot(page, '05-stair-top');
}
clearInterval(sampler);
check(labelBefore === 'Ground floor', 'minimap label starts on Ground floor', labelBefore);
check(Math.abs(p.y - 3.05) < 0.02, 'climbed the stairs to the first floor', `foot y=${p.y.toFixed(3)}`);
const labelAfter = await page.textContent('#mini-label');
check(labelAfter === 'First floor', 'floor label switches to First floor', labelAfter);
// eye smoothness: per-sample jump must stay small even though foot height is quantised by nav cells
let maxJump = 0;
for (let i = 1; i < eyeSamples.length; i++) maxJump = Math.max(maxJump, Math.abs(eyeSamples[i][1] - eyeSamples[i - 1][1]));
check(maxJump < 0.06, 'eye height is smooth over the stairs', `max step between samples ${maxJump.toFixed(3)} m over ${eyeSamples.length} samples`);
await shot(page, '06-first-floor');

// --- minimap updates as we move
{
  const hash = () => V(page, () => {
    const c = document.getElementById('mini-canvas');
    return Array.from(c.getContext('2d').getImageData(0, 0, c.width, c.height).data.filter((_, i) => i % 97 === 0)).join(',');
  });
  const h1 = await hash();
  await V(page, () => __viewer.setLook(Math.PI / 2, 0));
  await page.keyboard.down('KeyW');
  await sleep(1200);
  await page.keyboard.up('KeyW');
  const h2 = await hash();
  check(h1 !== h2, 'minimap redraws as the player moves');
}

// --- big map + teleport
await page.keyboard.press('KeyM');
await sleep(300);
check((await V(page, () => __viewer.state)) === 'map', 'M opens the big map');
check(await page.isVisible('#map-canvas'), 'big map visible');
const tabs = await page.$$eval('#map-tabs button', (b) => b.map((x) => x.textContent));
check(tabs.join('|') === 'Ground floor|First floor', 'map has a tab per floor', tabs.join('|'));
await shot(page, '07-map-first');
await page.click('#map-tabs button:first-child');
await sleep(150);
await shot(page, '08-map-ground');
// click the centre of room A on the ground-floor level: world (3, 2)
const pt = await V(page, () => {
  const m = __viewer.minimap;
  const v = m.bigView;
  const r = document.getElementById('map-canvas').getBoundingClientRect();
  const k = r.width / document.getElementById('map-canvas').width;
  return { x: r.left + (3 * v.scale + v.tx) * k, y: r.top + (2 * v.scale + v.ty) * k };
});
await page.mouse.click(pt.x, pt.y);
await sleep(600);
{
  const q = await pos(page);
  check((await V(page, () => __viewer.state)) === 'playing', 'clicking the map closes it and resumes');
  check(Math.abs(q.x - 3) < 0.4 && Math.abs(q.z - 2) < 0.4 && Math.abs(q.y) < 0.01, 'teleported to the clicked ground-floor cell', `(${q.x.toFixed(2)}, ${q.y.toFixed(2)}, ${q.z.toFixed(2)})`);
  check((await page.textContent('#mini-label')) === 'Ground floor', 'label follows the teleport');
}
// teleport to the first floor via the other tab
await page.keyboard.press('KeyM');
await sleep(200);
await page.click('#map-tabs button:nth-child(2)');
await sleep(150);
const pt2 = await V(page, () => {
  const v = __viewer.minimap.bigView;
  const r = document.getElementById('map-canvas').getBoundingClientRect();
  const k = r.width / document.getElementById('map-canvas').width;
  return { x: r.left + (3 * v.scale + v.tx) * k, y: r.top + (2 * v.scale + v.ty) * k };
});
await page.mouse.click(pt2.x, pt2.y);
await sleep(500);
{
  const q = await pos(page);
  check(Math.abs(q.y - 3.05) < 0.01, 'teleport to the first-floor tab lands on level 2', `y=${q.y.toFixed(3)} at (${q.x.toFixed(2)}, ${q.z.toFixed(2)})`);
}

// --- pause overlay
await page.keyboard.press('Escape');
await sleep(200);
check((await V(page, () => __viewer.state)) === 'paused' && (await page.isVisible('#pause')), 'Esc shows the pause overlay');
await shot(page, '09-pause');
await page.click('#quality button[data-q="low"]');
check((await V(page, () => __viewer.quality)) === 'low', 'quality preset switches to Low');
await page.fill('#sens', '2');
await page.dispatchEvent('#sens', 'input');
check((await page.textContent('#sens-out')).startsWith('2.0'), 'sensitivity slider updates');
await page.click('#quality button[data-q="high"]');
await page.click('#resume');
await sleep(800);
check((await V(page, () => __viewer.state)) === 'playing', 'Resume returns to play');

// --- noclip (debug)
await ensurePlaying(page);
await V(page, () => (__viewer.player.teleport(2.5, 0, 2.0), __viewer.setLook(0, 0)));
await page.keyboard.press('KeyF');
await sleep(100);
check(await V(page, () => __viewer.player.noclip), 'N toggles noclip on');
await page.keyboard.down('KeyW');
await sleep(2500);
await page.keyboard.up('KeyW');
{
  const q = await pos(page);
  check(q.z < 0.0, 'noclip flies through the wall', `z=${q.z.toFixed(2)}`);
}
await V(page, () => __viewer.player.teleport(2.5, 0, 2.0));
await page.keyboard.press('KeyF');
// (teleport in noclip skips nav; F again re-seats on the floor)
await sleep(200);
check(!(await V(page, () => __viewer.player.noclip)), 'N toggles noclip off and re-seats on the floor');

// --- frame times: stand still, then walk, at High with debug overlay on
await V(page, () => (__viewer.player.teleport(2.5, 0, 2.0), __viewer.setLook(0, 0), __viewer.applyQuality('high', true)));
await sleep(1500);
await V(page, () => __viewer.stats.reset());
await sleep(5000);
const idle = await V(page, () => __viewer.stats.summary(300));
await V(page, () => __viewer.stats.reset());
for (let i = 0; i < 8; i++) {
  await V(page, (a) => __viewer.setLook(a, 0), (i * Math.PI) / 4);
  await sleep(250);
  await page.keyboard.down('KeyW');
  await sleep(350);
  await page.keyboard.up('KeyW');
}
const moving = await V(page, () => __viewer.stats.summary(300));
const f = (s) => `${s.fps.toFixed(0)} fps, avg ${s.avg.toFixed(2)} ms, p95 ${s.p95.toFixed(2)} ms, max ${s.max.toFixed(1)} ms, cpu ${s.cpu.toFixed(2)} ms (${s.frames} frames)`;
console.log('FRAME idle  :', f(idle));
console.log('FRAME moving:', f(moving));
const dbg = await page.textContent('#debug');
console.log('debug overlay:\n' + dbg);
check(idle.frames > 100 && idle.fps > 50, 'idle frame rate >= 50 fps (vsync-bound)', f(idle));
check(/fps/.test(dbg) && /pos /.test(dbg) && /layer /.test(dbg), 'debug overlay shows fps, position and layer');
await shot(page, '10-debug');

// --- render pauses when the tab is hidden
{
  await V(page, () => {
    Object.defineProperty(document, 'hidden', { configurable: true, get: () => true });
    document.dispatchEvent(new Event('visibilitychange'));
  });
  await sleep(150);
  const c1 = await V(page, () => __viewer.stats.count);
  await sleep(600);
  const c2 = await V(page, () => __viewer.stats.count);
  await V(page, () => {
    Object.defineProperty(document, 'hidden', { configurable: true, get: () => false });
    document.dispatchEvent(new Event('visibilitychange'));
  });
  await sleep(500);
  const c3 = await V(page, () => __viewer.stats.count);
  check(c2 === c1 && c3 > 0, 'rendering stops while hidden and resumes after (stats reset on resume)', `${c1} -> ${c2} -> ${c3}`);
}

// --- Spark round trip: PLY -> SPZ -> load; must render the same orientation (convention probe)
{
  const r = await V(page, async () => {
    const { Spark, mesh } = __viewer;
    const { fileBytes } = await Spark.writeSpz(mesh.packedSplats, { maxSh: 0 });
    const m2 = new Spark.SplatMesh({ fileBytes, fileName: 'x.spz' });
    await m2.initialized;
    const bb1 = mesh.getBoundingBox();
    const bb2 = m2.getBoundingBox();
    const n1 = mesh.numSplats;
    const n2 = m2.numSplats;
    return { n1, n2, spzBytes: fileBytes.length, bb1: [bb1.min.toArray(), bb1.max.toArray()], bb2: [bb2.min.toArray(), bb2.max.toArray()] };
  });
  console.log('SPZ roundtrip:', JSON.stringify(r));
  const close = r.bb1.every((v, i) => v.every((c, k) => Math.abs(c - r.bb2[i][k]) < 0.05));
  check(r.n1 === r.n2 && close, 'SPZ re-encode of the scene decodes to the same splats and bounds');
}

await shot(page, '11-final');
check(errors.length === 0, 'no console errors during the run', errors.slice(0, 3).join(' | '));
await page.context().close();

/* ------------------------------------------------------------ error screens */
{
  const { page: p1, errors: e1 } = await open(`${base}?scene=does-not-exist`);
  await p1.waitForSelector('#error:not([hidden])', { timeout: 15000 });
  const t = await p1.textContent('#error-title');
  const m = await p1.textContent('#error-text');
  check(/not found/i.test(t) && m.includes('does-not-exist'), 'missing scene shows a clean message', `${t}: ${m}`);
  await shot(p1, '12-error-missing');
  await p1.context().close();
}
{
  const ctx = await browser.newContext({ viewport: { width: 1280, height: 720 } });
  await ctx.addInitScript(() => delete window.WebGL2RenderingContext);
  const p2 = await ctx.newPage();
  await p2.goto(`${base}?scene=test-house`);
  await p2.waitForSelector('#error:not([hidden])', { timeout: 15000 });
  const t = await p2.textContent('#error-title');
  check(/WebGL/i.test(t), 'no WebGL2 shows a clean message', t);
  await ctx.close();
}
{
  const { context, page: p3 } = await open('about:blank');
  await p3.route('**/scene.ply', (r) => r.fulfill({ status: 500, body: 'boom' }));
  await p3.goto(`${base}?scene=test-house`);
  await p3.waitForSelector('#error:not([hidden])', { timeout: 15000 });
  const m = await p3.textContent('#error-text');
  check(/could not be downloaded|HTTP 500/.test(m), 'failed splat download shows a clean message', m);
  await context.close();
}
{
  const { context, page: p4, errors: e4 } = await open('about:blank');
  await p4.route('**/nav.bin', (r) => r.fulfill({ status: 404, body: 'nope' }));
  await p4.goto(`${base}?scene=test-house&debug=1`);
  await p4.waitForSelector('#start:not([disabled])', { timeout: 60000 });
  await p4.click('#start');
  await sleep(500);
  const noclip = await V(p4, () => __viewer.player.noclip);
  const miniHidden = await p4.evaluate(() => document.getElementById('mini').hidden);
  check(noclip && miniHidden, 'missing nav.bin falls back to free flight (no minimap)', await p4.textContent('#toast'));
  await context.close();
}

/* ------------------------------------------------------------ touch */
{
  const { context, page: t, errors: te } = await open(`${base}?scene=test-house&debug=1`, {
    viewport: { width: 844, height: 390 }, hasTouch: true, isMobile: true, deviceScaleFactor: 2,
  });
  await t.waitForSelector('#start:not([disabled])', { timeout: 60000 });
  check((await t.textContent('#start')).includes('Tap'), 'touch device: start button says Tap to explore');
  await t.tap('#start');
  await sleep(500);
  check(await t.isVisible('#touch'), 'touch controls visible');
  check((await V(t, () => __viewer.quality)) === 'low', 'touch device defaults to Low quality');
  // synthetic pointer drag on the left zone = joystick forward; right zone = look
  const moved = await V(t, async () => {
    const z = document.getElementById('touch-left');
    const ev = (type, x, y) => new PointerEvent(type, { pointerId: 7, pointerType: 'touch', clientX: x, clientY: y, bubbles: true });
    const p0 = { ...__viewer.player.pos };
    z.dispatchEvent(ev('pointerdown', 120, 300));
    z.dispatchEvent(ev('pointermove', 120, 250));
    await new Promise((r) => setTimeout(r, 900));
    z.dispatchEvent(ev('pointerup', 120, 250));
    const p1 = __viewer.player.pos;
    return Math.hypot(p1.x - p0.x, p1.z - p0.z);
  });
  check(moved > 0.4, 'virtual joystick moves the player', `${moved.toFixed(2)} m`);
  const yawChange = await V(t, async () => {
    const z = document.getElementById('touch-right');
    const ev = (type, x, y) => new PointerEvent(type, { pointerId: 8, pointerType: 'touch', clientX: x, clientY: y, bubbles: true });
    const y0 = __viewer.player.yaw;
    z.dispatchEvent(ev('pointerdown', 600, 200));
    z.dispatchEvent(ev('pointermove', 660, 200));
    z.dispatchEvent(ev('pointerup', 660, 200));
    return __viewer.player.yaw - y0;
  });
  check(Math.abs(yawChange) > 0.1, 'drag-to-look turns the camera', `${yawChange.toFixed(2)} rad`);
  await shot(t, '13-touch');
  check(te.length === 0, 'no console errors on touch', te.slice(0, 2).join(' | '));
  await context.close();
}

await browser.close();
console.log(`focus/lock recoveries during the run: ${recovered}`);
console.log(failed ? `\n${failed} check(s) FAILED` : '\nall checks passed');
process.exit(failed ? 1 : 0);
