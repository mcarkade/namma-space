import * as THREE from 'three';
import * as Spark from '@sparkjsdev/spark';
import { SparkRenderer, SplatMesh } from '@sparkjsdev/spark';
import { Player } from './player.js';
import { Input } from './input.js';
import { Minimap } from './minimap.js';
import { FrameStats } from './stats.js';
import { PRESETS, ORDER, detectPreset, describeGpu, pixelRatio } from './quality.js';
import { loadSettings, saveSettings } from './settings.js';
import { ViewerError, resolveSceneId, loadManifest, loadNav, fetchBytes } from './scene.js';
import { $, showScreen, setLoading, showError, toast, flashFloor, mb } from './ui.js';

const params = new URLSearchParams(location.search);
const DEBUG = params.get('debug') === '1';
const NO_LOCK = DEBUG && params.get('lock') === '0'; // test hook: look by dragging, never capture the mouse
const TOUR = params.get('tour') === '1'; // hands-free walk along the filmed path (for recording the demo)
const TOUR_SPEED = 0.8; // m/s
const IS_TOUCH = matchMedia('(pointer: coarse)').matches && 'ontouchstart' in window;
const BASE_LOOK = 0.0022; // rad per mouse pixel at sensitivity 1
const FOV = 70;

/** 'loading' | 'menu' (loaded, waiting for click) | 'playing' | 'paused' | 'map' | 'error' */
let state = 'loading';
let renderer, camera, scene, spark, mesh, player, input, minimap, manifest, nav;
const stats = new FrameStats();
const settings = loadSettings();
let quality = 'medium';
let qualityManual = false;
let sensitivity = settings.sensitivity ?? 1;
let lockEverWorked = false;
let mapLevel = 0;
let lastLevel = null;
let framesRendered = 0;
let blockedFor = 0;
let flyTipAt = -Infinity;
let tour = null;
let tourAt = 0; // index into tour.points, fractional

boot().catch(fatal);
window.addEventListener('unhandledrejection', (e) => state === 'loading' && fatal(e.reason));
window.addEventListener('error', (e) => state === 'loading' && fatal(e.error ?? new Error(e.message)));
$('error-reload').addEventListener('click', () => location.reload());

function fatal(err) {
  console.error('[viewer]', err);
  state = 'error';
  renderer?.setAnimationLoop(null);
  if (err instanceof ViewerError) showError(err.title, err.message);
  else showError('Something went wrong', 'The viewer hit an unexpected problem. Reloading usually fixes it.');
}

/* ------------------------------------------------------------------ boot */

async function boot() {
  setLoading({ text: 'Starting…', fraction: null, ready: false });
  createRenderer();

  const id = await resolveSceneId(params);
  manifest = await loadManifest(id);
  setLoading({ name: manifest.name, text: 'Downloading…', fraction: 0 });

  const navPromise = loadNav(manifest);
  const bytes = await fetchBytes(manifest.splatUrl, `The scene file (${manifest.splat})`, (loaded, total) => {
    setLoading({
      text: total ? `${mb(loaded)} of ${mb(total)} MB` : `${mb(loaded)} MB`,
      fraction: total ? Math.min(loaded / total, 1) : null,
    });
  });
  const navResult = await navPromise;
  nav = navResult.nav;
  if (TOUR) tour = await fetch(`${manifest.base}/tour.json`).then((r) => (r.ok ? r.json() : null)).catch(() => null);

  setLoading({ text: 'Preparing scene…', fraction: null });
  buildScene(bytes);
  player = new Player({ nav, eyeHeight: manifest.eyeHeight, spawn: manifest.spawn });
  input = new Input({
    isActive: () => state === 'playing',
    onLook: (dx, dy) => player.look(dx, dy, BASE_LOOK * sensitivity),
  });
  if (nav) {
    minimap = new Minimap(nav, manifest.floors, { small: $('mini-canvas'), big: $('map-canvas') });
    buildMapTabs();
  } else {
    $('mini').hidden = true;
  }
  setupUi();
  applyQuality(settings.quality && PRESETS[settings.quality] ? settings.quality : detectPreset(renderer.getContext()), false);
  qualityManual = Boolean(settings.quality && PRESETS[settings.quality]);

  player.applyTo(camera);
  startLoop();
  await mesh.initialized; // throws on a corrupt or unsupported splat file
  await waitFrames(10); // let shaders compile and the first sort land before the click
  if (navResult.warning) toast(navResult.warning, 6000);
  state = 'menu';
  const count = mesh.packedSplats?.numSplats || mesh.numSplats;
  setLoading({ text: count ? `${count.toLocaleString('en')} splats ready` : 'Ready', fraction: 1, ready: true, startLabel: IS_TOUCH ? 'Tap to explore' : 'Click to explore' });
  if (DEBUG) exposeDebug();
}

function createRenderer() {
  if (!window.WebGL2RenderingContext) throw new ViewerError('WebGL 2 required', 'This browser does not support WebGL 2. Try the latest Chrome, Edge, Firefox or Safari.');
  try {
    renderer = new THREE.WebGLRenderer({ canvas: $('view'), antialias: false, alpha: false, powerPreference: params.get('power') === 'low' ? 'low-power' : 'high-performance' });
  } catch {
    throw new ViewerError('WebGL 2 unavailable', 'Your browser could not start 3D graphics. Check that hardware acceleration is enabled, then reload.');
  }
  renderer.setClearColor(0x0b0d11, 1);
  renderer.domElement.addEventListener('webglcontextlost', (e) => {
    e.preventDefault();
    fatal(new ViewerError('Graphics reset', 'The browser reset the graphics card. Reload the page to continue.'));
  });
  scene = new THREE.Scene();
  camera = new THREE.PerspectiveCamera(FOV, innerWidth / innerHeight, 0.05, 500);
  spark = new SparkRenderer({ renderer }); // antialias stays off: it only costs fill rate for splats
  scene.add(spark);
  window.addEventListener('resize', onResize);
}

function buildScene(bytes) {
  const q = manifest.splatQuaternion;
  const lodParam = params.get('lod');
  const useLod = lodParam === null ? true : lodParam !== '0';
  try {
    mesh = new SplatMesh({
      fileBytes: bytes,
      fileName: manifest.splat,
      lod: useLod,
      lodAbove: 1_000_000, // small scenes render faster without the LoD tree
    });
  } catch {
    throw new ViewerError('Could not read the scene', `${manifest.splat} is not a supported splat file.`);
  }
  mesh.quaternion.set(q[0], q[1], q[2], q[3]);
  scene.add(mesh);
}

/* ------------------------------------------------------------------ quality */

function applyQuality(name, manual) {
  quality = name;
  const p = PRESETS[name];
  renderer.setPixelRatio(pixelRatio(name));
  renderer.setSize(innerWidth, innerHeight, false);
  spark.maxStdDev = p.maxStdDev;
  spark.lodSplatScale = p.lodScale;
  spark.lodRenderScale = p.lodRender;
  if (manual) {
    qualityManual = true;
    saveSettings({ quality: name });
  }
  for (const b of document.querySelectorAll('#quality button')) b.setAttribute('aria-pressed', String(b.dataset.q === name));
  $('quality-note').textContent = qualityManual ? '' : '(auto)';
  stats.reset();
}

function onResize() {
  camera.aspect = innerWidth / innerHeight;
  camera.updateProjectionMatrix();
  renderer.setPixelRatio(pixelRatio(quality));
  renderer.setSize(innerWidth, innerHeight, false);
  if (state === 'map') minimap.drawBig(player, mapLevel);
}

// Auto mode: if the first seconds of play run slow, step the preset down once per window.
let slowSince = 0;
function autoAdapt(now) {
  if (qualityManual || state !== 'playing') return (slowSince = 0);
  const s = stats.summary(60);
  if (s.frames < 60 || s.avg < 23) return (slowSince = 0);
  slowSince ||= now;
  if (now - slowSince < 3000) return;
  slowSince = 0;
  const i = ORDER.indexOf(quality);
  if (i > 0) {
    applyQuality(ORDER[i - 1], false);
    toast(`Switched to ${PRESETS[ORDER[i - 1]].label} quality for smoother movement`);
  }
}

/* ------------------------------------------------------------------ loop */

let last = 0;
function startLoop() {
  last = performance.now();
  renderer.setAnimationLoop(frame);
  document.addEventListener('visibilitychange', () => {
    if (state === 'error') return;
    if (document.hidden) renderer.setAnimationLoop(null);
    else {
      last = performance.now();
      stats.reset();
      renderer.setAnimationLoop(frame);
    }
  });
}

let debugAt = 0;
function frame(now) {
  const t0 = performance.now();
  const dt = (now - last) / 1000;
  last = now;
  if (state === 'playing' && tour) {
    tourStep(dt);
    updateHud();
  } else if (state === 'playing') {
    player.update(dt, input.axes());
    blockedFor = player.blocked ? blockedFor + dt : 0;
    if (blockedFor > 0.7 && !IS_TOUCH && now - flyTipAt > 20000) {
      flyTipAt = now;
      toast("You can't walk further this way. Press F to fly, F again to land.", 4500);
    }
    updateHud();
  }
  player.applyTo(camera);
  renderer.render(scene, camera);
  framesRendered++;
  // intervals over 250 ms are tab switches / stalls, not rendering cost
  if (dt < 0.25) stats.push(dt * 1000, performance.now() - t0);
  autoAdapt(now);
  if (DEBUG && now - debugAt > 250) {
    debugAt = now;
    updateDebug();
  }
}

/** Move along the tour at walking pace, interpolating position and view between path points. */
function tourStep(dt) {
  if (!(dt > 0)) return; // the first frame after a click can carry a negative interval
  const pts = tour.points;
  tourAt = Math.min(tourAt + (TOUR_SPEED * Math.min(dt, 0.1)) / tour.step, pts.length - 1);
  const i = Math.min(Math.floor(tourAt), pts.length - 2);
  const f = tourAt - i;
  const [x, y, z, yaw, pitch] = pts[i].map((v, k) => v + (pts[i + 1][k] - v) * f);
  player.pos = { x, y: y - player.eyeHeight, z };
  player.eyeY = y;
  player.yaw = yaw;
  player.pitch = pitch;
}

function waitFrames(n) {
  const target = framesRendered + n;
  return new Promise((resolve) => {
    const tick = () => (framesRendered >= target ? resolve() : setTimeout(tick, 16));
    tick();
  });
}

function updateHud() {
  if (!minimap) return;
  const li = minimap.drawSmall(player);
  if (li !== lastLevel) {
    const name = minimap.levels[li].name;
    $('mini-label').textContent = name;
    if (lastLevel !== null && minimap.levels.length > 1) flashFloor(name);
    lastLevel = li;
  }
}

function updateDebug() {
  const s = stats.summary(60);
  const p = player.pos;
  const surfaces = nav ? nav.surfacesAt(p.x, p.z) : [];
  const surf = nav ? surfaces.map((h) => (h === null ? '-' : h.toFixed(2))).join(' / ') : 'n/a';
  let layer = -1; // the layer whose surface is nearest the feet
  surfaces.forEach((h, i) => {
    if (h !== null && (layer < 0 || Math.abs(h - p.y) < Math.abs(surfaces[layer] - p.y))) layer = i;
  });
  $('debug').textContent =
    `${s.fps.toFixed(0)} fps  ${s.avg.toFixed(1)} ms (p95 ${s.p95.toFixed(1)}, max ${s.max.toFixed(1)})  cpu ${s.cpu.toFixed(1)} ms\n` +
    `pos ${p.x.toFixed(2)} ${p.y.toFixed(2)} ${p.z.toFixed(2)}  yaw ${((player.yaw * 180) / Math.PI).toFixed(0)}°\n` +
    `layer ${layer}  surfaces ${surf}\n` +
    `floor ${minimap ? minimap.levels[minimap.currentLevel(p.y)].name : '-'}  mode ${player.noclip ? 'fly' : 'walk'}  state ${state}\n` +
    `quality ${quality}${qualityManual ? '' : ' (auto)'}  dpr ${renderer.getPixelRatio().toFixed(2)}  ${renderer.domElement.width}x${renderer.domElement.height}\n` +
    `splats ${(mesh?.packedSplats?.numSplats || mesh?.numSplats || 0).toLocaleString('en')}  active ${spark.activeSplats?.toLocaleString?.('en') ?? '?'}`;
}

/* ------------------------------------------------------------------ states */

async function requestLock() {
  const el = renderer.domElement;
  try {
    await el.requestPointerLock({ unadjustedMovement: true });
    return true;
  } catch {
    /* raw input unsupported or refused: try the plain request */
  }
  try {
    await el.requestPointerLock();
    return true;
  } catch {
    return false;
  }
}

async function enterPlay() {
  input.reset();
  state = 'playing';
  showScreen(null);
  $('hud').hidden = false;
  $('touch').hidden = !IS_TOUCH;
  last = performance.now();
  if (IS_TOUCH) return;
  if (NO_LOCK) return void (input.dragLook = true);
  const ok = await requestLock();
  if (ok) return void (lockEverWorked = true);
  if (state !== 'playing' || document.pointerLockElement) return;
  if (!lockEverWorked) {
    // Mouse capture is not available here (embedded frame, automation): look by dragging instead.
    input.dragLook = true;
    toast('Mouse capture is unavailable here. Drag with the left button to look around.', 5000);
  } else {
    pause();
    toast('Give it a second, then press Resume again.');
  }
}

function pause() {
  if (state !== 'playing') return;
  state = 'paused';
  input.reset();
  showScreen('pause');
  if (document.pointerLockElement) document.exitPointerLock();
}

function openMap() {
  if (state !== 'playing' || !minimap) return;
  state = 'map';
  input.reset();
  if (document.pointerLockElement) document.exitPointerLock();
  mapLevel = minimap.currentLevel(player.pos.y);
  showScreen('map');
  renderMapTabs();
  minimap.drawBig(player, mapLevel);
}

function closeMap(resume) {
  if (state !== 'map') return;
  if (resume) enterPlay();
  else {
    state = 'playing';
    pause();
  }
}

function buildMapTabs() {
  const tabs = $('map-tabs');
  tabs.hidden = minimap.levels.length < 2;
  tabs.addEventListener('click', (e) => {
    const b = e.target.closest('button');
    if (!b) return;
    mapLevel = Number(b.dataset.i);
    renderMapTabs();
    minimap.drawBig(player, mapLevel);
  });
}

function renderMapTabs() {
  const buttons = minimap.levels.map((l, i) => {
    const b = document.createElement('button');
    b.type = 'button';
    b.role = 'tab';
    b.dataset.i = String(i);
    b.setAttribute('aria-selected', String(i === mapLevel));
    b.textContent = l.name;
    return b;
  });
  $('map-tabs').replaceChildren(...buttons);
}

function setupUi() {
  $('start').addEventListener('click', () => state === 'menu' && enterPlay());
  $('resume').addEventListener('click', () => state === 'paused' && enterPlay());

  const sens = $('sens');
  sens.value = String(sensitivity);
  const showSens = () => ($('sens-out').textContent = `${Number(sens.value).toFixed(1)}×`);
  showSens();
  sens.addEventListener('input', () => {
    sensitivity = Number(sens.value);
    showSens();
    saveSettings({ sensitivity });
  });
  $('quality').addEventListener('click', (e) => {
    const b = e.target.closest('button[data-q]');
    if (b) applyQuality(b.dataset.q, true);
  });

  document.addEventListener('pointerlockchange', () => {
    if (!document.pointerLockElement && state === 'playing' && !input.dragLook) pause();
  });
  document.addEventListener('keydown', (e) => {
    if (e.repeat) return;
    if (e.code === 'KeyM') {
      if (state === 'playing') openMap();
      else if (state === 'map') closeMap(true);
    } else if (e.code === 'Escape') {
      if (state === 'map') closeMap(false);
      else if (state === 'playing' && (input.dragLook || IS_TOUCH)) pause();
    } else if (e.code === 'KeyF' && state === 'playing') {
      if (!player.setNoclip(!player.noclip)) toast('No floor to land on here. Fly back over the floor.');
      else toast(player.noclip ? 'Flying: Space / C to go up / down, F to land' : 'Walking');
    }
  });

  const big = $('map-canvas');
  big.addEventListener('mousemove', (e) => big.classList.toggle('pick', Boolean(minimap.pick(e))));
  big.addEventListener('click', (e) => {
    const hit = minimap.pick(e);
    if (!hit) return;
    if (!player.teleport(hit.x, hit.y, hit.z)) return toast("You can't stand there");
    closeMap(true);
  });
  // clicking the dim backdrop (not the map or tabs) closes the map
  $('map').addEventListener('click', (e) => e.target === $('map') && closeMap(true));

  if (IS_TOUCH) {
    input.enableTouch($('touch-left'), $('touch-right'), $('stick'), $('knob'));
    $('touch-menu').addEventListener('click', () => pause());
    $('touch-map').addEventListener('click', () => openMap());
    $('hint').hidden = true;
  } else {
    setTimeout(() => $('hint').classList.add('off'), 9000);
  }
}

/* ------------------------------------------------------------------ debug hooks */

function exposeDebug() {
  $('debug').hidden = false;
  window.__viewer = {
    Spark, THREE, renderer, camera, scene, spark, mesh, player, nav, minimap, input, stats, manifest,
    gpu: describeGpu(renderer.getContext()),
    get state() { return state; },
    get quality() { return quality; },
    applyQuality,
    setLook(yaw, pitch = 0) { player.yaw = yaw; player.pitch = pitch; },
  };
}
