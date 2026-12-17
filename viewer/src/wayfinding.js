import * as THREE from 'three';
import { NOT_WALKABLE, nearestFloorIndex } from './nav.js';
import { Router } from './route.js';
import { arrivalLookAt, labelPosition } from './pois.js';
import { facingDoor, liftPairs, onFloor, sceneTransfer } from './transfers.js';
import { WALK_SPEED } from './player.js';
import { metres } from './navigation-ui.js';
import { closestToPlace, hasArrived, routeProgress, nextCue, pointAt } from './path.js';
import { $, toast } from './ui.js';

const PIN_DISTANCE = 25;
const LABEL_HEIGHT = 30;   // px; labels closer than this vertically and overlapping horizontally collide
const PIN_HEIGHT = 1.7;    // m above the floor, where a door sign would be
const NOTICE_HEIGHT = 1.2; // m; scene notices sit lower, over a stair opening rather than on a door
const WALL_REACH = 1.2;    // m; a label moves to a wall this close to the place, else stays at the place
const UPDATE_MS = 500;
const EDGE = 0.042;

/** Remaining distance and walking time as separate pieces, e.g. ['To door · 23 m', 'about 18 s']. */
export function routeDetail(distance, toDoor) {
  const seconds = Math.ceil(distance / WALK_SPEED);
  const time = seconds < 60 ? `${seconds} s` : `${Math.floor(seconds / 60)} min ${seconds % 60} s`;
  return [`${toDoor ? 'To door · ' : ''}${metres(distance)}`, `about ${time}`];
}

function splitRoute(points, floors) {
  const levels = floors.map(() => []);
  for (let i = 1; i < points.length; i++) {
    const a = points[i - 1], b = points[i];
    const from = nearestFloorIndex(floors, a[1]), to = nearestFloorIndex(floors, b[1]);
    if (from === to) {
      levels[from].push([a, b]);
    } else {
      const t = ((floors[from].y + floors[to].y) * 0.5 - a[1]) / (b[1] - a[1]);
      const mid = a.map((v, i) => v + (b[i] - v) * t);
      levels[from].push([a, mid]);
      levels[to].push([mid, b]);
    }
  }
  return levels;
}

/**
 * Cells that hide what is behind them: unwalkable cells joined to the edge of the grid, which are walls
 * and rooms nobody filmed. Unwalkable islands inside the floor (a counter, a bin, a pillar) are left
 * out, since you can see the floor beyond most of them.
 */
function wallMask(nav) {
  const { width: W, depth: D } = nav;
  const open = new Uint8Array(W * D), wall = new Uint8Array(W * D), stack = [];
  for (let r = 0; r < D; r++) for (let c = 0; c < W; c++) {
    for (let l = 0; l < nav.layers; l++) if (nav.heightAtCell(l, c, r) !== null) { open[r * W + c] = 1; break; }
  }
  const visit = (k) => { if (!open[k] && !wall[k]) { wall[k] = 1; stack.push(k); } };
  for (let c = 0; c < W; c++) { visit(c); visit((D - 1) * W + c); }
  for (let r = 0; r < D; r++) { visit(r * W); visit(r * W + W - 1); }
  while (stack.length) {
    const k = stack.pop(), c = k % W;
    if (c > 0) visit(k - 1);
    if (c < W - 1) visit(k + 1);
    if (k >= W) visit(k - W);
    if (k < (D - 1) * W) visit(k + W);
  }
  return wall;
}

/** Splats write no depth, so a floor line behind a wall would show through it unless hidden. */
function inSight(nav, wall, from, [x, , z]) {
  const dx = x - from.x, dz = z - from.z;
  const n = Math.ceil(Math.hypot(dx, dz) / nav.cell);
  for (let i = 1; i < n - 1; i++) {
    const c = nav.col(from.x + dx * i / n), r = nav.row(from.z + dz * i / n);
    if (c < 0 || r < 0 || c >= nav.width || r >= nav.depth || wall[r * nav.width + c]) return false;
  }
  return true;
}

const TINT_RADIUS = 8; // m around the walker
const TINT_TILE = 0.1; // m
const TINT_EDGE = 0.2; // m over which the tint fades out toward the edge of the walkable floor

/** Distance (m) from each walkable cell to the nearest unwalkable one, capped at `cap`, as 0..255. */
function edgeField(nav, cap) {
  const { width: W, depth: D, cell } = nav, n = W * D, d = new Float32Array(n);
  for (let i = 0; i < n; i++) {
    let open = false;
    for (let l = 0; l < nav.layers && !open; l++) open = nav.data[l * n + i] !== NOT_WALKABLE;
    d[i] = open ? Infinity : 0;
  }
  const diag = Math.SQRT2 * cell;
  const relax = (i, j, w) => { if (d[j] + w < d[i]) d[i] = d[j] + w; };
  for (let r = 0; r < D; r++) for (let c = 0; c < W; c++) {
    const i = r * W + c;
    if (c === 0 || r === 0 || c === W - 1 || r === D - 1) d[i] = Math.min(d[i], 0.5 * cell);
    if (c > 0) relax(i, i - 1, cell);
    if (r > 0) {
      relax(i, i - W, cell);
      if (c > 0) relax(i, i - W - 1, diag);
      if (c < W - 1) relax(i, i - W + 1, diag);
    }
  }
  for (let r = D - 1; r >= 0; r--) for (let c = W - 1; c >= 0; c--) {
    const i = r * W + c;
    if (c < W - 1) relax(i, i + 1, cell);
    if (r < D - 1) {
      relax(i, i + W, cell);
      if (c < W - 1) relax(i, i + W + 1, diag);
      if (c > 0) relax(i, i + W - 1, diag);
    }
  }
  // A walkable cell's centre is half a cell from the edge of its unwalkable neighbour.
  return Uint8Array.from(d, (v) => v === 0 ? 0 : Math.round(255 * Math.min(1, (v - 0.5 * cell) / cap)));
}

/**
 * A soft tint on the walkable floor near the walker, from the nav grid. One mesh, rebuilt as the walker moves.
 * Splats write no depth, so floor hidden behind a wall is left out; a distance-to-edge texture fades the
 * edges and per-corner sight blends the cut, so neither shows cell steps.
 */
class FloorTint {
  constructor(nav, scene) {
    this.nav = nav;
    this.walls = null;
    this.from = null;
    this.step = Math.max(1, Math.round(TINT_TILE / nav.cell));
    const span = Math.ceil(TINT_RADIUS / (this.step * nav.cell));
    const tiles = (2 * span + 1) ** 2;
    this.span = span;
    this.position = new Float32Array(tiles * 18);
    this.alpha = new Float32Array(tiles * 6);
    const geometry = new THREE.BufferGeometry();
    geometry.setAttribute('position', new THREE.BufferAttribute(this.position, 3).setUsage(THREE.DynamicDrawUsage));
    geometry.setAttribute('alpha', new THREE.BufferAttribute(this.alpha, 1).setUsage(THREE.DynamicDrawUsage));
    geometry.setDrawRange(0, 0);
    this.field = new THREE.DataTexture(edgeField(nav, TINT_EDGE), nav.width, nav.depth, THREE.RedFormat, THREE.UnsignedByteType);
    this.field.magFilter = this.field.minFilter = THREE.LinearFilter;
    this.field.unpackAlignment = 1; // rows are one byte per cell, and the grid width need not be a multiple of 4
    this.field.needsUpdate = true;
    this.mesh = new THREE.Mesh(geometry, new THREE.ShaderMaterial({
      uniforms: {
        field: { value: this.field },
        origin: { value: new THREE.Vector2(nav.x0, nav.z0) },
        size: { value: new THREE.Vector2(nav.width * nav.cell, nav.depth * nav.cell) },
        color: { value: new THREE.Color(0xa8f0e6) },
        opacity: { value: 0.26 },
      },
      vertexShader: `
        attribute float alpha;
        uniform vec2 origin, size;
        varying vec2 vUv;
        varying float vAlpha;
        void main() {
          vUv = (position.xz - origin) / size;
          vAlpha = alpha;
          gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
        }`,
      fragmentShader: `
        uniform sampler2D field;
        uniform vec3 color;
        uniform float opacity;
        varying vec2 vUv;
        varying float vAlpha;
        void main() {
          float a = smoothstep(0.0, 1.0, texture2D(field, vUv).r) * vAlpha * opacity;
          if (a < 0.002) discard;
          gl_FragColor = vec4(color, a);
          #include <colorspace_fragment>
        }`,
      side: THREE.DoubleSide, depthTest: false, depthWrite: false, transparent: true,
    }));
    this.mesh.renderOrder = 98;
    this.mesh.frustumCulled = false;
    this.mesh.visible = false;
    scene.add(this.mesh);
  }

  /** Rebuild the tiles around the feet after the walker has moved 30 cm. */
  update(pos) {
    const last = this.from;
    if (last && Math.hypot(pos.x - last.x, pos.z - last.z) < 0.3 && Math.abs(pos.y - last.y) < 0.1) return;
    this.from = { x: pos.x, y: pos.y, z: pos.z };
    const { nav, step, span, position, alpha } = this;
    this.walls ??= wallMask(nav);
    const size = step * nav.cell;
    const c0 = Math.floor(nav.col(pos.x) / step) * step, r0 = Math.floor(nav.row(pos.z) / step) * step;
    // Corner weights: in sight and near enough, shared by the four tiles around each corner.
    const side = 2 * span + 2, corner = new Float32Array(side * side).fill(-1);
    const weight = (i, j) => {
      const k = (j + span) * side + i + span;
      if (corner[k] < 0) {
        const x = nav.x0 + (c0 + i * step) * nav.cell, z = nav.z0 + (r0 + j * step) * nav.cell;
        const d = Math.hypot(x - pos.x, z - pos.z);
        corner[k] = d >= TINT_RADIUS || !inSight(nav, this.walls, pos, [x, 0, z]) ? 0 : 1 - (d / TINT_RADIUS) ** 2;
      }
      return corner[k];
    };
    let n = 0;
    for (let j = -span; j <= span; j++) {
      for (let i = -span; i <= span; i++) {
        const c = c0 + i * step + (step >> 1), r = r0 + j * step + (step >> 1);
        const y = nav.probeCell(c, r, pos.y, 0.35, 0.35);
        if (y === null) continue;
        const w = [weight(i, j), weight(i + 1, j), weight(i + 1, j + 1), weight(i, j + 1)];
        if (!(w[0] + w[1] + w[2] + w[3] > 0)) continue;
        const h = y + 0.03, x0 = nav.x0 + (c0 + i * step) * nav.cell, z0 = nav.z0 + (r0 + j * step) * nav.cell;
        const x1 = x0 + size, z1 = z0 + size;
        position.set([x0, h, z0, x1, h, z0, x1, h, z1, x0, h, z0, x1, h, z1, x0, h, z1], n * 18);
        alpha.set([w[0], w[1], w[2], w[0], w[2], w[3]], n * 6);
        n++;
      }
    }
    const { geometry } = this.mesh;
    geometry.setDrawRange(0, n * 6);
    geometry.attributes.position.needsUpdate = true;
    geometry.attributes.alpha.needsUpdate = true;
  }

  dispose() {
    this.mesh.geometry.dispose();
    this.mesh.material.dispose();
    this.field.dispose();
  }
}

// Keep the routing and collision points intact. A shared edge at each bend closes the cracks
// between adjacent strips. Average only the rendered stair height across a few centimetres.
function ribbon(segments, material, edge = EDGE) {
  const vertices = [];
  const side = ([x, y, z], [a, , b], [u, , v]) => {
    const scale = edge / (Math.hypot(u - a, v - b) || 1);
    const dx = (v - b) * scale, dz = (a - u) * scale;
    return [[x + dx, y + 0.045, z + dz], [x - dx, y + 0.045, z - dz]];
  };
  let last, strip;
  for (let i = 0; i < segments.length; i++) {
    const [a, b] = segments[i];
    if (last !== a) strip = side(a, a, b);
    const next = segments[i + 1];
    const c = next?.[0] === b ? next[1] : b;
    const height = c === b ? b[1] : b[1] + THREE.MathUtils.clamp((a[1] + c[1] - 2 * b[1]) / 4, -0.05, 0.05);
    const end = side([b[0], height, b[2]], a, c);
    vertices.push(...strip[0], ...strip[1], ...end[0], ...strip[1], ...end[1], ...end[0]);
    last = b;
    strip = end;
  }
  const geometry = new THREE.BufferGeometry();
  geometry.setAttribute('position', new THREE.Float32BufferAttribute(vertices, 3));
  const mesh = new THREE.Mesh(geometry, material);
  mesh.renderOrder = 100;
  return mesh;
}

export class Wayfinding {
  constructor({ player, minimap, camera, scene, store, redrawMap, onPin, notices = [] }) {
    Object.assign(this, { player, minimap, camera, store, redrawMap, onPin, notices });
    this.nav = player.nav;
    this.floors = minimap.levels;
    this.pinLayer = $('poi-pins');
    this.projected = new THREE.Vector3();
    this.aim = $('poi-aim');
    this.aimName = this.aim.querySelector('output');
    this.routeGroup = new THREE.Group();
    this.material = new THREE.MeshBasicMaterial({
      color: 0x60e5ff, side: THREE.DoubleSide, depthTest: false, depthWrite: false, transparent: true, opacity: 0.91,
    });
    scene.add(this.routeGroup);
    this.floorTint = new FloorTint(this.nav, scene);
    this.showFloor = true;
    this.pending = new Map();
    this.requestId = 0;
    this.checkAt = 0;
    this.doors = [];
    this.doorButton = $('doorway');
    this.generation = 0;
    this.refreshPois();
    this.pinLayer.hidden = false;
    $('wayfinding-tools').hidden = $('pause-wayfinding').hidden = false;
    $('route-clear').addEventListener('click', () => this.clear());
  }

  floorName(i) {
    return this.floors[i]?.name ?? `Floor ${i + 1}`;
  }

  atFeet() {
    const { x, y, z } = this.player.pos;
    return { position: [x, y, z], floor: this.minimap.currentLevel(y) };
  }

  crosshairFloor() {
    const dir = this.camera.getWorldDirection(new THREE.Vector3());
    if (dir.y >= -0.04) return null;
    const { player, nav } = this;
    const { x, y, z } = player.pos;
    const floor = this.minimap.currentLevel(y);
    const step = Math.min(nav.cell / 2, 0.075);
    let surface = y;
    for (let d = 0; d <= 12; d += step) {
      const px = x + dir.x * d, pz = z + dir.z * d;
      surface = nav.probeCell(nav.col(px), nav.row(pz), surface);
      if (surface === null || this.minimap.currentLevel(surface) !== floor) return null;
      if (player.eyeY + dir.y * d > surface) continue;
      const at = nav.place(px, pz, surface, 0.3);
      if (at && this.minimap.currentLevel(at.y) === floor) return { position: [at.x, at.y, at.z], floor };
      return null;
    }
    return null;
  }

  /** Where a place's label goes: on the nearest wall within reach, like a door sign. The place itself
   * stays where a walker can stand, so routes still end there. */
  wallAnchor([x, y, z]) {
    const { nav } = this;
    const step = Math.min(nav.cell, 0.05);
    let best = null;
    for (let k = 0; k < 16; k++) {
      const dx = Math.cos(k * Math.PI / 8), dz = Math.sin(k * Math.PI / 8);
      let surface = y;
      for (let d = step; d <= WALL_REACH && (!best || d < best.d); d += step) {
        const s = nav.probeCell(nav.col(x + dx * d), nav.row(z + dz * d), surface);
        if (s === null || Math.abs(s - y) > 0.25) {
          best = { d, dx, dz };
          break;
        }
        surface = s;
      }
    }
    if (!best) return [x, y, z];
    const d = Math.max(0, best.d - 0.08);
    return [x + best.dx * d, y, z + best.dz * d];
  }

  refreshPois() {
    this.placed = this.store.list().filter((p) => p.position && this.floors[p.floor]);
    this.minimap.setPois(this.placed);
    this.pinPose = '';
    this.aimed = null;
    this.aimName.textContent = '';
    this.pins = this.placed.map((poi) => {
      const button = document.createElement('button');
      button.type = 'button';
      button.className = 'poi-pin';
      button.dataset.category = poi.category;
      const name = document.createElement('span');
      name.textContent = poi.name;
      button.append(name);
      button.title = poi.name;
      button.hidden = true;
      button.addEventListener('click', () => this.onPin(poi));
      const label = labelPosition(poi);
      return { button, poi, anchor: label ?? this.wallAnchor(poi.position), offsetY: label ? 0 : PIN_HEIGHT };
    });
    // Scene notices (manifest "notices"), such as stairs that lead out of the model: shown, never a place.
    for (const { text, position, floor } of this.notices) {
      if (!text || !Array.isArray(position) || !this.floors[floor]) continue;
      const button = document.createElement('span');
      button.className = 'poi-pin notice';
      button.textContent = text;
      button.hidden = true;
      this.pins.push({ button, poi: { name: text, floor, position }, anchor: position, offsetY: NOTICE_HEIGHT, notice: true });
    }
    this.pinLayer.replaceChildren(...this.pins.map(({ button }) => button));
    if (this.destination?.id && !this.placed.includes(this.destination)) this.clear();
    this.redrawMap();
  }

  setViewActive(active) {
    if (this.pinLayer.hidden === active) this.pinLayer.hidden = !active;
    if (!active) this.aim.hidden = true;
  }

  nearbyDoor() {
    if (this.destination) return null;
    return facingDoor(this.doors, this.player, this.minimap.currentLevel(this.player.pos.y), this.placed, this.pendingDoor?.via);
  }

  updateView(floor, locked) {
    const { camera, player } = this;
    if (this.doors.length) {
      const door = this.pinLayer.hidden ? null : this.nearbyDoor();
      if (this.currentDoor !== door) {
        this.currentDoor = door;
        this.doorButton.hidden = !door;
        if (door) {
          const { via } = door;
          const goal = this.pendingDoor?.via === via && this.pendingDoor.leg.goal;
          this.doorButton.querySelector('span').textContent = via.connection.action + (goal ? ` → ${goal.name}` : '');
        }
      }
    }
    this.routeGroup.visible = !this.pinLayer.hidden;
    // On the stairs, show the route on both floors so the next flight stays visible.
    const onStairs = this.minimap.levelAt(player.pos.y) === null;
    for (let i = 0; i < this.routeGroup.children.length; i++) this.routeGroup.children[i].visible = onStairs || i === floor;
    this.floorTint.mesh.visible = !this.pinLayer.hidden && this.showFloor;
    if (this.floorTint.mesh.visible) this.floorTint.update(player.pos);
    if (this.pinLayer.hidden) {
      this.aim.hidden = true;
      return;
    }
    if (this.aim.hidden === locked) this.aim.hidden = !locked;
    if (!this.pins.length) return;
    const pos = player.pos;
    const pose = [pos.x, player.eyeY, pos.z, player.yaw, player.pitch, floor, innerWidth, innerHeight, locked].join('|');
    if (pose === this.pinPose) return;
    this.pinPose = pose;
    camera.updateMatrixWorld();
    let bestDot = 28 ** 2;
    this.aimed = null;
    // Nearest first, so a label that would cover a nearer one is dropped (far doors crowd the vanishing point).
    const shown = [];
    const order = this.pins.map((pin) => {
      const [x, , z] = pin.anchor;
      return { pin, d2: (x - pos.x) ** 2 + (z - pos.z) ** 2 };
    }).sort((a, b) => a.d2 - b.d2);
    for (const { pin, d2: dist2 } of order) {
      const { poi, button } = pin;
      const [x, y, z] = pin.anchor;
      if (poi.floor !== floor || dist2 > PIN_DISTANCE ** 2) {
        button.hidden = true;
        continue;
      }
      const p = this.projected.set(x, y + pin.offsetY, z).project(camera);
      button.hidden = p.z < -1 || p.z > 1 || Math.abs(p.x) > 0.96 || Math.abs(p.y) > 0.94;
      if (button.hidden) continue;
      const px = (p.x + 1) * innerWidth * 0.5, py = (1 - p.y) * innerHeight * 0.5;
      if (pin.viewport !== innerWidth) {
        pin.viewport = innerWidth;
        pin.width = button.offsetWidth || 8 * poi.name.length + 24;
        pin.height = Math.max(LABEL_HEIGHT, button.offsetHeight);
      }
      const { width: w, height: h } = pin;
      if (px < w / 2 + 4 || px > innerWidth - w / 2 - 4 ||
          shown.some((s) => Math.abs(s.px - px) < (s.w + w) / 2 && Math.abs(s.py - py) < (s.h + h) / 2)) {
        button.hidden = true;
        continue;
      }
      shown.push({ px, py, w, h });
      button.style.translate = `${Math.round(px)}px ${Math.round(py)}px`;
      const d2 = (px - innerWidth * 0.5) ** 2 + (py - innerHeight * 0.5) ** 2;
      if (d2 < bestDot && !pin.notice) {
        bestDot = d2;
        this.aimed = poi;
      }
    }
    this.aimName.textContent = this.aimed ? `E · ${this.aimed.name}` : '';
  }

  jump(poi) {
    const [x, y, z] = poi.position;
    const { player, nav } = this;
    const preferred = Math.atan2(player.pos.z - z, player.pos.x - x);
    const floorY = this.minimap.currentLevel(y) === poi.floor ? y : this.floors[poi.floor].y;
    const at = nav.stand(x, z, y, 0, 0);
    // A surveyed viewpoint belongs on its marked tread. At ordinary pins, stand back to see the label.
    const look = arrivalLookAt(poi);
    const distances = look && at !== null ? [0, 0.4, 0.75, 1.05] : [0.75, 0.4, 1.05, 0];
    for (const distance of distances) {
      for (const turn of distance === 0 ? [0] : [0, 1, -1, 2, -2, 3, -3, 4]) {
        const angle = preferred + turn * Math.PI / 4;
        const p = nav.place(x + Math.cos(angle) * distance, z + Math.sin(angle) * distance, floorY, 0.15);
        if (!p || this.minimap.currentLevel(p.y) !== poi.floor) continue;
        if (!closestToPlace(p, poi.position, poi.floor, this.placed)) continue;
        if (at !== null) {
          const near = nav.move(x, at, z, p.x - x, p.z - z);
          if (near.y !== p.y || Math.hypot(near.x - p.x, near.z - p.z) > 0.025) continue;
        }
        if (!player.teleport(p.x, p.y, p.z)) continue;
        // Yaw 0 faces -Z.
        const [tx, ty, tz] = look ?? labelPosition(poi) ?? [x, y + PIN_HEIGHT, z];
        const range = Math.hypot(p.x - tx, p.z - tz);
        if (range > 0.05) {
          player.yaw = Math.atan2(p.x - tx, p.z - tz);
          const pitch = Math.atan2(ty - player.eyeY, range);
          player.pitch = look ? Math.max(-0.6, Math.min(0.6, pitch)) : pitch;
        }
        this.clear();
        return true;
      }
    }
    return false;
  }

  createWorker() {
    const worker = new Worker(new URL('./route-worker.js', import.meta.url), { type: 'module' });
    worker.onmessage = ({ data }) => {
      const request = this.pending.get(data.id);
      if (!request) return;
      this.pending.delete(data.id);
      if (data.error) request.reject(new Error(data.error));
      else request.resolve(data.result);
    };
    worker.onerror = () => {
      worker.terminate();
      this.worker = null;
      this.workerUnavailable = true;
      for (const request of this.pending.values()) request.reject(new Error('Route worker unavailable'));
      this.pending.clear();
    };
    const { nav } = this;
    const heights = nav.data.slice();
    const meta = { origin: [nav.x0, nav.z0], cell: nav.cell, width: nav.width, depth: nav.depth, layers: nav.layers };
    const options = { radius: nav.radius, stepUp: nav.stepUp, stepDown: nav.stepDown };
    worker.postMessage({ init: { meta, heights, options, floors: this.floors } }, [heights.buffer]);
    return worker;
  }

  async find(start, target) {
    if (!this.workerUnavailable) {
      try {
        this.worker ??= this.createWorker();
        return await new Promise((resolve, reject) => {
          const id = ++this.requestId;
          this.worker.postMessage({ id, start, target });
          this.pending.set(id, { resolve, reject });
        });
      } catch {
        this.workerUnavailable = true;
      }
    }
    this.router ??= new Router(this.nav, this.floors);
    return this.router.find(start, target);
  }

  /** The walkable floor point a route to this place ends at. */
  targetOf(poi) {
    const [x, y, z] = poi.position;
    const nominal = this.floors[poi.floor].y;
    const ref = this.minimap.currentLevel(y) === poi.floor ? y : nominal;
    const height = this.nav.probeCell(this.nav.col(x), this.nav.row(z), ref, Infinity, Infinity);
    return [x, height !== null && this.minimap.currentLevel(height) === poi.floor ? height : nominal, z];
  }

  liftsTo(goal) {
    return liftPairs(this.placed, this.minimap.levelAt(this.player.pos.y), goal?.floor);
  }

  async viaLift(goal) {
    this.clear();
    const generation = ++this.generation;
    const start = this.atFeet().position;
    this.destination = goal;
    this.pendingRoute = true;
    $('route-name').textContent = goal.name;
    $('route-detail').textContent = 'Checking both lift stops…';
    $('route-cue').textContent = '';
    $('route-panel').hidden = false;
    let best;
    for (const { entry, exit } of this.liftsTo(goal)) {
      if ([entry, exit].some(({ position: [x, y, z], floor }) =>
        this.minimap.levelAt(y) !== floor || this.nav.stand(x, z, y, 0, 0) !== y)) continue;
      const first = await this.find(start, entry.position);
      if (generation !== this.generation) return;
      if (!onFloor(first, entry.floor)) continue;
      const last = await this.find(exit.position, this.targetOf(goal));
      if (generation !== this.generation) return;
      if (!onFloor(last, exit.floor)) continue;
      const distance = first.length + last.length;
      if (!best || distance < best.distance) best = { entry, exit, distance };
    }
    if (!best) {
      this.clear();
      return toast('No verified walk to and from the lift. Try Directions.');
    }
    const { entry, exit } = best, floor = this.floorName(exit.floor);
    return this.directions(entry, performance.now(), {
      goal, exit, instruction: `Take ${entry.name} to ${floor}.`, label: `Continue on ${floor}`,
    });
  }

  transferFor(poi, goal) {
    if (poi.connection?.action != null) {
      const door = this.doors.find((d) => d.via === poi);
      if (!door) return null;
      const transfer = sceneTransfer(poi, this.store.sceneId, goal ?? door.goal);
      return transfer && { ...transfer, file: door.file };
    }
    return sceneTransfer(poi, this.store.sceneId, goal);
  }

  async directions(poi, now = performance.now(), transfer = this.transferFor(poi)) {
    this.pendingDoor = null;
    this.transfer = transfer;
    if (this.destination && this.destination !== poi) this.showRoute(null);
    this.destination = poi;
    this.pendingRoute = true;
    const generation = ++this.generation;
    this.checkAt = now + UPDATE_MS;
    const target = this.targetOf(poi);
    const throughDoor = transfer?.doorway && transfer.goal;
    $('route-name').textContent = throughDoor ? transfer.goal.name : poi.name;
    if (throughDoor) {
      const via = document.createElement('span');
      via.className = 'via';
      via.textContent = ` via ${poi.name}`;
      $('route-name').append(via);
    }
    $('route-detail').textContent = this.route ? 'Updating directions…' : 'Finding a walking route…';
    $('route-cue').textContent = '';
    $('route-panel').hidden = false;
    try {
      const route = await this.find(this.atFeet().position, target);
      if (generation !== this.generation) return;
      if (transfer?.exit && !onFloor(route, poi.floor)) {
        this.clear();
        return toast('No route to the lift on this floor.');
      }
      this.pendingRoute = false;
      this.showRoute(route);
      this.updateRoute(performance.now(), true);
    } catch (error) {
      if (generation !== this.generation) return;
      console.warn('Could not find walking directions:', error);
      this.clear();
      toast('Could not find walking directions.');
    }
  }

  showRoute(route) {
    for (const mesh of [...this.routeGroup.children]) {
      this.routeGroup.remove(mesh);
      mesh.geometry.dispose();
    }
    this.route = route;
    const levels = splitRoute(route?.points ?? [], this.floors);
    if (route) {
      const floor = this.minimap.currentLevel(this.player.pos.y);
      for (const [i, segments] of levels.entries()) {
        const mesh = ribbon(segments, this.material);
        mesh.visible = i === floor;
        this.routeGroup.add(mesh);
      }
    }
    this.minimap.setRoute(levels, route?.points.length > 1 ? route.points.at(-1) : null);
    this.redrawMap();
  }

  clear() {
    if (!this.destination && !this.pendingDoor) return false;
    this.pendingDoor = null;
    this.currentDoor = null;
    this.doorButton.hidden = true;
    this.generation++;
    this.transfer = null;
    this.destination = null;
    this.pendingRoute = false;
    this.showRoute(null);
    $('route-panel').hidden = true;
    return true;
  }

  updateRoute(now, immediate = false, guiding = false) {
    if (!this.destination || !this.route || this.pendingRoute || (!immediate && now < this.checkAt)) return;
    this.checkAt = now + UPDATE_MS;
    const route = this.route;
    const { pos } = this.player;
    const end = route.points.at(-1);
    const floor = this.minimap.playerLevel(pos.y);
    // The guide finishes its final step and turns to the destination before opening a door.
    if (!guiding && route.exact && floor === this.destination.floor && floor === this.minimap.currentLevel(end[1]) &&
        hasArrived(this.nav, pos, end, { floor, places: this.placed })) {
      const leg = this.transfer, via = this.destination;
      if (leg && $('place-dialog').open) return;
      this.clear();
      if (leg?.doorway && leg.goal) this.pendingDoor = { via, leg };
      if (leg) this.onTransfer(leg);
      else toast(labelPosition(via) ? `Arrived at ${via.name}` : 'You have arrived');
      return;
    }
    const progress = routeProgress(route.points, pos);
    if (!immediate && progress.nearest2 > 1.5 ** 2) {
      this.directions(this.destination, now, this.transfer);
      return;
    }
    const distance = Math.max(0, route.length - progress.along);
    const parts = route.points.length > 1
      ? routeDetail(distance, Boolean(this.transfer?.doorway && this.transfer.goal))
      : ['No walking route from here'];
    const remaining = route.points.slice(progress.index + 1);
    // Stair points are skipped: a half-landing must not read as "down to the floor below".
    const next = remaining.map((p) => this.minimap.levelAt(p[1])).find((f) => f !== null && f !== floor);
    const turn = next === undefined && route.points.length > 1
      ? nextCue(route.points, progress.along, (y) => this.minimap.levelAt(y)) : null;
    const cue = next !== undefined
      ? `Take the stairs ${this.floors[next].y > this.floors[floor].y ? 'up' : 'down'} to ${this.floorName(next)}`
      : turn?.kind === 'left' || turn?.kind === 'right'
        ? `Turn ${turn.kind} ${turn.in < 1.5 ? 'now' : `in ${metres(turn.in)}`}`
        : route.points.length > 1 ? 'Follow the blue line' : '';
    const [tx, , tz] = pointAt(route.points, progress.along + 1.2);
    const dx = tx - pos.x, dz = tz - pos.z;
    const forward = -Math.sin(this.player.yaw) * dx - Math.cos(this.player.yaw) * dz;
    const right = Math.cos(this.player.yaw) * dx - Math.sin(this.player.yaw) * dz;
    const heading = Math.atan2(right, forward);
    let face = '';
    if (Math.hypot(dx, dz) >= 0.4 && Math.abs(heading) > 1.1) {
      face = Math.abs(heading) > 2.45 ? 'Turn around' : heading > 0 ? 'Face right' : 'Face left';
    }
    const instruction = face && next !== undefined ? face + ' · ' + cue : face || cue;
    const secondary = [this.transfer?.exit && distance < 3 ? this.transfer.instruction : instruction, !route.exact && route.points.length > 1 ? 'Ends at the closest reachable spot' : ''].filter(Boolean).join(' · ');
    const detail = $('route-detail');
    if (detail.textContent !== parts.join(' · ')) {
      // Unbreakable pieces: a narrow panel wraps between distance and time, never inside "23 m" or before a "·".
      detail.replaceChildren(...parts.flatMap((text, i) => {
        const piece = document.createElement('span');
        piece.textContent = text;
        if (!i) return [piece];
        const dot = document.createElement('span');
        dot.className = 'sep';
        dot.textContent = ' · ';
        return [dot, piece];
      }));
    }
    if ($('route-cue').textContent !== secondary) $('route-cue').textContent = secondary;
  }
}
