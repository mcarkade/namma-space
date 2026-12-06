import * as THREE from 'three';
import { align, checkMarks, shiftTo, toModel } from './ar-math.js';
import { cumulative, nextCue, pointAt, routeProgress } from './path.js';
import { nearestFloorIndex } from './nav.js';
import { WALK_SPEED } from './player.js';
import { metres } from './navigation-ui.js';
import { $, toast } from './ui.js';

const cm = (m) => (m < 1 ? `${Math.round(m * 100)} cm` : metres(m));

/*
 * Walking directions drawn on the real floor through the phone camera (WebXR immersive-ar, Android Chrome).
 * The visitor marks two named places on the floor; that fixes the turn and shift between the phone's tracking
 * space and the model (ar-math.js). From then on the phone's position is a position in the model: the route is
 * planned on the walkable map as in the viewer, and the next few metres are drawn as chevrons on the floor.
 * Realign marks one place again to remove drift. No splats are drawn in AR; the camera image is the scene.
 */

const AHEAD = 7;         // m of route shown ahead
const SPACING = 0.7;     // m between chevrons
const FIRST = 0.8;       // m; the first chevron sits a step ahead of the feet
const OFF_ROUTE = 1.2;   // m from the route before planning again
const ARRIVED = 1.0;     // m from the destination
const REPLAN_MS = 1500;
const CHEVRONS = Math.ceil(AHEAD / SPACING);

export async function arSupported() {
  try {
    return Boolean(navigator.xr) && await navigator.xr.isSessionSupported('immersive-ar');
  } catch {
    return false;
  }
}

function walkTime(distance) {
  const seconds = Math.ceil(distance / WALK_SPEED);
  return seconds < 60 ? `${seconds} s` : `${Math.floor(seconds / 60)} min ${seconds % 60} s`;
}

function chevronGeometry() {
  const s = new THREE.Shape();
  s.moveTo(0, 0.18);
  s.lineTo(0.26, -0.08);
  s.lineTo(0.17, -0.15);
  s.lineTo(0, 0.03);
  s.lineTo(-0.17, -0.15);
  s.lineTo(-0.26, -0.08);
  s.closePath();
  return new THREE.ShapeGeometry(s).rotateX(-Math.PI / 2); // flat on the floor, pointing along -Z
}

export class ArNavigation {
  /** @param {{ wayfinding: import('./wayfinding.js').Wayfinding, onEnd: (pos: number[] | null) => void }} opts */
  constructor({ wayfinding, onEnd }) {
    this.way = wayfinding;
    this.nav = wayfinding.nav;
    this.floors = wayfinding.floors;
    this.onEnd = onEnd;
    this.overlay = $('ar');
    this.session = null;
    $('ar-mark').addEventListener('click', () => this.mark());
    $('ar-realign').addEventListener('click', () => this.setPhase('realign'));
    $('ar-restart').addEventListener('click', () => this.setPhase('first'));
    $('ar-exit').addEventListener('click', () => this.session?.end());
  }

  /** Call straight from a tap: the browser only opens AR inside the user's gesture. */
  async start(destination) {
    if (this.session) return;
    this.destination = destination;
    this.overlay.hidden = false;
    let session;
    try {
      session = await navigator.xr.requestSession('immersive-ar', {
        requiredFeatures: ['local-floor', 'hit-test', 'dom-overlay'],
        domOverlay: { root: this.overlay },
      });
    } catch (error) {
      this.overlay.hidden = true;
      throw error;
    }
    this.session = session;
    session.addEventListener('end', () => this.finish());
    try {
      this.renderer ??= this.createRenderer();
      this.renderer.xr.setReferenceSpaceType('local-floor');
      await this.renderer.xr.setSession(session);
      this.space = this.renderer.xr.getReferenceSpace();
      const viewer = await session.requestReferenceSpace('viewer');
      this.hitSource = await session.requestHitTestSource({ space: viewer });
    } catch (error) {
      console.warn('AR setup failed:', error);
      toast('AR could not start on this phone.');
      session.end();
      return;
    }
    this.T = null;
    this.route = null;
    this.lastPos = null;
    this.heights = [];
    this.fillPlaces();
    this.setPhase('first');
    this.renderer.setAnimationLoop((time, frame) => this.frame(time, frame));
  }

  createRenderer() {
    const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
    renderer.xr.enabled = true;
    this.scene = new THREE.Scene();
    this.camera = new THREE.PerspectiveCamera();
    const white = new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.9 });
    this.reticle = new THREE.Group();
    this.reticle.add(new THREE.Mesh(new THREE.RingGeometry(0.1, 0.13, 40).rotateX(-Math.PI / 2), white));
    this.reticle.add(new THREE.Mesh(new THREE.CircleGeometry(0.02, 16).rotateX(-Math.PI / 2), white));
    this.reticle.matrixAutoUpdate = false;
    this.reticle.visible = false;
    this.scene.add(this.reticle);
    // Chevrons live in model coordinates; the group carries the model into the phone's space.
    this.routeGroup = new THREE.Group();
    this.routeGroup.matrixAutoUpdate = false;
    const material = new THREE.MeshBasicMaterial({
      color: 0x60e5ff, side: THREE.DoubleSide, transparent: true, opacity: 0.92, depthTest: false, depthWrite: false,
    });
    const geometry = chevronGeometry();
    this.chevrons = Array.from({ length: CHEVRONS }, () => {
      const m = new THREE.Mesh(geometry, material);
      m.renderOrder = 10;
      m.visible = false;
      this.routeGroup.add(m);
      return m;
    });
    this.scene.add(this.routeGroup);
    return renderer;
  }

  fillPlaces() {
    const places = this.way.placed.slice().sort((a, b) => a.floor - b.floor || a.name.localeCompare(b.name));
    this.places = places;
    $('ar-place').replaceChildren(...places.map((p, i) => {
      const option = document.createElement('option');
      option.value = String(i);
      option.textContent = `${p.name} · ${this.way.floorName(p.floor)}`;
      return option;
    }));
  }

  setPhase(phase, note = '') {
    this.phase = phase;
    if (phase === 'first') {
      this.marks = [];
      this.T = null;
      this.route = null;
      for (const c of this.chevrons) c.visible = false;
    }
    const marking = phase !== 'guide';
    const steps = {
      first: 'Step 1 of 2. Choose a place you can see. Aim the ring at the floor there and tap Mark.',
      second: `Step 2 of 2. Now a second place, at least 3 m from ${this.marks[0]?.place.name ?? 'the first'}. Aim and tap Mark.`,
      realign: 'Realign. Aim the ring at the floor at any named place and tap Mark.',
      guide: '',
    };
    $('ar-step').textContent = this.places.length ? [note, steps[phase]].filter(Boolean).join(' ')
      : 'This scene has no named places to line up with, so AR directions are not available.';
    $('ar-step').hidden = !$('ar-step').textContent;
    $('ar-place-row').hidden = $('ar-mark').hidden = !marking;
    $('ar-realign').hidden = phase !== 'guide';
    $('ar-restart').hidden = phase !== 'realign';
    $('ar-route').hidden = !this.T;
    $('ar-dest').textContent = this.destination.name;
    if (phase === 'second') {
      // Suggest the next place in the list as the second one.
      const select = $('ar-place');
      select.value = String((Number(select.value) + 1) % this.places.length);
    }
  }

  mark() {
    if (!this.hit) {
      $('ar-step').textContent = 'No floor under the ring yet. Point the phone at the floor and move it slowly.';
      return;
    }
    const place = this.places[Number($('ar-place').value)];
    if (!place) return;
    const phone = this.hit.slice();
    this.heights.push(this.viewerY - phone[1]);
    if (this.phase === 'realign') {
      const before = toModel(this.T, phone);
      this.T = shiftTo(this.T, place.position, phone);
      this.setTransform();
      this.route = null; // plan again from the corrected position
      const moved = Math.hypot(before[0] - place.position[0], before[2] - place.position[2]);
      this.setPhase('guide');
      this.flash(`Realigned: moved ${cm(moved)}.`);
      return;
    }
    if (this.marks.some((m) => m.place === place)) {
      this.setPhase(this.phase, 'That place is already marked. Choose another.');
      return;
    }
    this.marks.push({ place, model: place.position, phone });
    if (this.marks.length < 2) {
      this.setPhase('second');
      return;
    }
    const fit = align(this.marks);
    const problem = checkMarks(fit);
    if (problem) {
      this.setPhase('first', problem);
      return;
    }
    this.T = fit;
    this.setTransform();
    this.setPhase('guide');
    this.flash(`Aligned. The marks agree with the model within ${cm(Math.abs(fit.phoneSpan - fit.modelSpan))}.`);
  }

  flash(text) {
    $('ar-step').textContent = text;
    $('ar-step').hidden = false;
    clearTimeout(this.flashTimer);
    this.flashTimer = setTimeout(() => { if (this.phase === 'guide') $('ar-step').hidden = true; }, 4000);
  }

  /** Model to phone: the inverse of model = Ry(yaw) * phone + t. */
  setTransform() {
    const { yaw, t } = this.T;
    this.routeGroup.matrix.makeRotationY(-yaw).multiply(new THREE.Matrix4().makeTranslation(-t[0], -t[1], -t[2]));
    this.routeGroup.matrixWorldNeedsUpdate = true;
  }

  floorOf(y) {
    const i = nearestFloorIndex(this.floors, y);
    return Math.abs(this.floors[i].y - y) < 0.4 ? i : null;
  }

  frame(time, frame) {
    const pose = frame?.getViewerPose(this.space);
    if (pose) {
      const p = pose.transform.position;
      this.viewer = [p.x, p.y, p.z];
      this.viewerY = p.y;
      this.lost = pose.emulatedPosition;
    } else {
      this.lost = true;
    }
    this.updateHit(frame);
    if (this.T && !this.lost) this.guide(time);
    $('ar-lost').hidden = !this.lost;
    this.renderer.render(this.scene, this.camera);
  }

  /** The floor point under the ring: an upward-facing hit at least 40 cm below the phone. */
  updateHit(frame) {
    this.hit = null;
    const marking = this.phase !== 'guide';
    if (marking && frame && this.hitSource && !this.lost) {
      for (const result of frame.getHitTestResults(this.hitSource)) {
        const m = result.getPose(this.space)?.transform.matrix;
        if (!m || m[5] < 0.85 || this.viewerY - m[13] < 0.4) continue;
        this.hit = [m[12], m[13], m[14]];
        this.reticle.matrix.fromArray(m);
        this.reticle.matrixWorldNeedsUpdate = true;
        break;
      }
    }
    this.reticle.visible = Boolean(this.hit);
  }

  guide(time) {
    const cam = toModel(this.T, this.viewer);
    const height = this.heights.reduce((a, h) => a + h, 0) / this.heights.length;
    const guess = cam[1] - height;
    const { nav } = this;
    const foot = nav.probeCell(nav.col(cam[0]), nav.row(cam[2]), guess, 0.6, 0.6) ?? guess;
    const pos = { x: cam[0], y: foot, z: cam[2] };
    this.lastPos = [pos.x, pos.y, pos.z];
    const floor = nearestFloorIndex(this.floors, foot);
    $('ar-floor').textContent = this.way.floorName(floor);

    const route = this.route;
    const progress = route ? routeProgress(route.points, pos) : null;
    if ((!route || progress.nearest2 > OFF_ROUTE ** 2) && !this.planning && !(time < this.replanAt)) {
      this.plan(pos);
    }
    if (!route) {
      for (const c of this.chevrons) c.visible = false;
      return;
    }
    const along = this.along;
    const end = along.at(-1);
    const remaining = Math.max(0, end - progress.along);
    if (route.exact && remaining < ARRIVED) {
      for (const c of this.chevrons) c.visible = false;
      $('ar-detail').textContent = 'You have arrived';
      $('ar-cue').textContent = '';
      return;
    }
    for (let k = 0; k < CHEVRONS; k++) {
      const s = progress.along + FIRST + k * SPACING;
      const c = this.chevrons[k];
      c.visible = s < Math.min(end, progress.along + AHEAD);
      if (!c.visible) continue;
      const [x, y, z] = pointAt(route.points, s, along);
      const a = pointAt(route.points, s - 0.25, along), b = pointAt(route.points, s + 0.25, along);
      c.position.set(x, y + 0.02, z);
      c.rotation.y = Math.atan2(-(b[0] - a[0]), -(b[2] - a[2]));
    }
    const detail = `${metres(remaining)} · about ${walkTime(remaining)}`;
    const cue = nextCue(route.points, progress.along, (y) => this.floorOf(y), 25, along);
    const here = this.floorOf(foot) ?? floor;
    const text = cue.kind === 'floor'
      ? `Stairs ${this.floors[cue.to].y > this.floors[here].y ? 'up' : 'down'} to ${this.way.floorName(cue.to)}${cue.in < 1.5 ? '' : ` in ${metres(cue.in)}`}`
      : cue.kind === 'straight' ? `Straight on${cue.in > 1 ? ` for ${metres(cue.in)}` : ''}`
        : `Turn ${cue.kind} ${cue.in < 1.5 ? 'now' : `in ${metres(cue.in)}`}`;
    if ($('ar-detail').textContent !== detail) $('ar-detail').textContent = detail;
    if ($('ar-cue').textContent !== text) $('ar-cue').textContent = text;
  }

  async plan(pos) {
    this.planning = true;
    this.replanAt = performance.now() + REPLAN_MS;
    try {
      const route = await this.way.find([pos.x, pos.y, pos.z], this.way.targetOf(this.destination));
      if (!this.session) return;
      if (route.points.length > 1) {
        this.route = route;
        this.along = cumulative(route.points);
      } else {
        this.route = null;
        $('ar-detail').textContent = 'No walking route from here. Realign at a named place.';
      }
    } catch (error) {
      console.warn('AR route failed:', error);
    } finally {
      this.planning = false;
    }
  }

  finish() {
    this.hitSource?.cancel();
    this.hitSource = null;
    this.renderer?.setAnimationLoop(null);
    this.session = null;
    this.overlay.hidden = true;
    clearTimeout(this.flashTimer);
    this.onEnd(this.T ? this.lastPos : null);
  }
}
