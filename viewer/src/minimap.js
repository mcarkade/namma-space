// Corner minimap and full-screen map. Each level is rasterised ONCE into an
// offscreen canvas (in nav-grid cell units); every later frame is just a drawImage
// plus the route, POIs and player marker.
import { levelHeights, nearestFloorIndex } from './nav.js';

const RANGE = 1.2; // metres either side of the level height that still count as "this level"
const SMALL_VIEW = 7; // metres from the player to the minimap edge
const FLOOR_RGB = [228, 233, 241];
const RAMP_RGB = [138, 180, 255];

export class Minimap {
  /**
   * @param {import('./nav.js').NavGrid} nav
   * @param {{name:string,y:number}[]} floors
   */
  constructor(nav, floors, els) {
    this.nav = nav;
    this.levels = (floors.length ? floors : [{ name: 'Level', y: 0, all: true }]).map((f, i) => ({ ...f, index: i }));
    this.els = els;
    this.cache = new Map();
    this.small = els.small.getContext('2d');
    this.big = els.big.getContext('2d');
    this.bigView = null; // {level, scale, tx, ty} for click mapping
    this.lastKey = '';
    this.pois = [];
    this.routes = [];
    // Feet within `band` of a floor's level count as on that floor; between
    // bands (on the stairs) the walker keeps the floor they came from.
    const ys = this.levels.map((l) => l.y).sort((a, b) => a - b);
    const gap = Math.min(...ys.slice(1).map((y, i) => y - ys[i]));
    this.band = Number.isFinite(gap) ? 0.3 * gap : Infinity;
    this.walker = undefined;
  }

  /** Floor index for a height, or null on the stairs between floors. */
  levelAt(footY) {
    const i = this.currentLevel(footY);
    return Math.abs(footY - this.levels[i].y) <= this.band ? i : null;
  }

  /** The walker's floor. A half-landing midway between two floors would flip
   * the nearest floor back and forth; this only changes near a floor's level. */
  playerLevel(footY) {
    const i = this.levelAt(footY);
    if (i !== null || this.walker === undefined) this.walker = i ?? this.currentLevel(footY);
    return this.walker;
  }

  /** Rasterise (once) and return {canvas, heights, bbox} for a level. */
  level(i) {
    let lv = this.cache.get(i);
    if (lv) return lv;
    const { nav } = this;
    const def = this.levels[i];
    const heights = levelHeights(nav, def.y, def.all ? Infinity : RANGE);
    const s = Math.max(1, Math.min(4, Math.floor(1600 / Math.max(nav.width, nav.depth))));
    const canvas = document.createElement('canvas');
    canvas.width = nav.width * s;
    canvas.height = nav.depth * s;
    const ctx = canvas.getContext('2d');
    const img = ctx.createImageData(canvas.width, canvas.height);
    let minC = Infinity, minR = Infinity, maxC = -1, maxR = -1;
    for (let r = 0; r < nav.depth; r++) {
      for (let c = 0; c < nav.width; c++) {
        const h = heights[r * nav.width + c];
        if (Number.isNaN(h)) continue;
        if (c < minC) minC = c;
        if (c > maxC) maxC = c;
        if (r < minR) minR = r;
        if (r > maxR) maxR = r;
        const t = def.all ? 0 : Math.min(1, Math.abs(h - def.y) / RANGE);
        const rgb = t < 0.04 ? FLOOR_RGB : FLOOR_RGB.map((v, k) => v + (RAMP_RGB[k] - v) * Math.min(1, 0.45 + t));
        for (let yy = 0; yy < s; yy++) {
          for (let xx = 0; xx < s; xx++) {
            const o = ((r * s + yy) * canvas.width + c * s + xx) * 4;
            img.data[o] = rgb[0];
            img.data[o + 1] = rgb[1];
            img.data[o + 2] = rgb[2];
            img.data[o + 3] = 235;
          }
        }
      }
    }
    ctx.putImageData(img, 0, 0);
    const empty = maxC < 0;
    const pad = 8;
    const bbox = empty
      ? { x0: nav.x0, z0: nav.z0, x1: nav.x0 + nav.width * nav.cell, z1: nav.z0 + nav.depth * nav.cell }
      : {
          x0: nav.x0 + (minC - pad) * nav.cell,
          z0: nav.z0 + (minR - pad) * nav.cell,
          x1: nav.x0 + (maxC + 1 + pad) * nav.cell,
          z1: nav.z0 + (maxR + 1 + pad) * nav.cell,
        };
    lv = { canvas, heights, bbox };
    this.cache.set(i, lv);
    return lv;
  }

  currentLevel(footY) {
    return this.levels.length === 1 ? 0 : nearestFloorIndex(this.levels, footY);
  }

  setPois(pois) {
    this.pois = this.levels.map((_, i) => pois.filter((p) => p.floor === i));
    this.lastKey = '';
  }

  setRoute(levelSegments) {
    this.routes = levelSegments.map((segments) => {
      const path = new Path2D();
      let last;
      for (const [a, b] of segments) {
        if (!last || a[0] !== last[0] || a[2] !== last[2]) path.moveTo(a[0], a[2]);
        path.lineTo(b[0], b[2]);
        last = b;
      }
      return segments.length ? path : null;
    });
    this.lastKey = '';
  }

  /** Redraw the corner map. Skips work when nothing visible changed. */
  drawSmall(player) {
    const li = this.playerLevel(player.pos.y);
    const cv = this.els.small;
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    const css = cv.clientWidth || 168;
    const key = `${css}|${dpr}|${li}|${player.pos.x.toFixed(2)}|${player.pos.z.toFixed(2)}|${player.yaw.toFixed(2)}`;
    if (key === this.lastKey) return li;
    this.lastKey = key;

    if (cv.width !== Math.round(css * dpr)) cv.width = cv.height = Math.round(css * dpr);
    const ctx = this.small;
    const size = cv.width;
    const ppm = size / (2 * SMALL_VIEW);
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    ctx.clearRect(0, 0, size, size);
    const tx = size / 2 - player.pos.x * ppm, ty = size / 2 - player.pos.z * ppm;
    this.smallView = { li, scale: ppm, tx, ty };
    ctx.setTransform(ppm, 0, 0, ppm, tx, ty);
    this._drawLevel(ctx, li);
    this._drawRoute(ctx, li, (2.8 * dpr) / ppm);
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    this._drawPois(ctx, this.smallView, dpr, true);
    this._marker(ctx, size / 2, size / 2, player.yaw, dpr);
    return li;
  }

  /** Redraw the large map for level `li`. */
  drawBig(player, li) {
    const cv = this.els.big;
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    const w = cv.clientWidth;
    const h = cv.clientHeight;
    if (cv.width !== Math.round(w * dpr) || cv.height !== Math.round(h * dpr)) {
      cv.width = Math.round(w * dpr);
      cv.height = Math.round(h * dpr);
    }
    const { bbox } = this.level(li);
    const bw = bbox.x1 - bbox.x0;
    const bh = bbox.z1 - bbox.z0;
    const scale = Math.min(cv.width / bw, cv.height / bh);
    const tx = (cv.width - bw * scale) / 2 - bbox.x0 * scale;
    const ty = (cv.height - bh * scale) / 2 - bbox.z0 * scale;
    this.bigView = { li, scale, tx, ty, dpr };
    const ctx = this.big;
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    ctx.clearRect(0, 0, cv.width, cv.height);
    ctx.setTransform(scale, 0, 0, scale, tx, ty);
    this._drawLevel(ctx, li);
    this._drawRoute(ctx, li, (4 * dpr) / scale);
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    this._drawPois(ctx, this.bigView, dpr, false);
    if (this.playerLevel(player.pos.y) === li) {
      this._marker(ctx, player.pos.x * scale + tx, player.pos.z * scale + ty, player.yaw, dpr * 1.4);
    }
  }

  _drawLevel(ctx, li) {
    const { canvas } = this.level(li);
    const { nav } = this;
    ctx.imageSmoothingEnabled = true;
    ctx.imageSmoothingQuality = 'high';
    ctx.drawImage(canvas, nav.x0, nav.z0, nav.width * nav.cell, nav.depth * nav.cell);
  }

  _drawRoute(ctx, li, width) {
    const route = this.routes[li];
    if (!route) return;
    ctx.lineCap = ctx.lineJoin = 'round';
    ctx.strokeStyle = '#17355a';
    ctx.lineWidth = width * 1.8;
    ctx.stroke(route);
    ctx.strokeStyle = '#20bade';
    ctx.lineWidth = width;
    ctx.stroke(route);
  }

  _drawPois(ctx, { li, scale, tx, ty }, dpr, small) {
    const labelled = [];
    const radius = (small ? 3.5 : 6) * dpr;
    ctx.font = `600 ${(small ? 9 : 13) * dpr}px system-ui`;
    ctx.textBaseline = 'middle';
    for (const poi of this.pois[li] ?? []) {
      const [x, , z] = poi.position;
      const px = x * scale + tx, py = z * scale + ty;
      if (px < 0 || px > ctx.canvas.width || py < 0 || py > ctx.canvas.height) continue;
      ctx.beginPath();
      ctx.arc(px, py, radius, 0, Math.PI * 2);
      ctx.fillStyle = '#1f3e74';
      ctx.fill();
      ctx.lineWidth = dpr;
      ctx.strokeStyle = '#eef1f6';
      ctx.stroke();

      const label = small && poi.name.length > 17 ? poi.name.slice(0, 16) + '…' : poi.name;
      const w = ctx.measureText(label).width;
      const gap = radius + 3 * dpr;
      const lx = px + gap + w < ctx.canvas.width ? px + gap : px - gap - w;
      if (lx < 0 || labelled.some((r) => lx < r.x + r.w && lx + w > r.x && Math.abs(r.y - py) < 13 * dpr)) continue;
      labelled.push({ x: lx, y: py, w });
      ctx.lineWidth = 2.5 * dpr;
      ctx.strokeStyle = '#101824';
      ctx.strokeText(label, lx, py);
      ctx.fillStyle = '#eef1f6';
      ctx.fillText(label, lx, py);
    }
  }

  pickPoi(e, small = false) {
    const view = small ? this.smallView : this.bigView;
    if (!view) return null;
    const canvas = small ? this.els.small : this.els.big;
    const rect = canvas.getBoundingClientRect();
    const px = (e.clientX - rect.left) * canvas.width / rect.width;
    const py = (e.clientY - rect.top) * canvas.height / rect.height;
    let best = null, distance = 13 * canvas.width / rect.width;
    for (const poi of this.pois[view.li] ?? []) {
      const [x, , z] = poi.position;
      const d = Math.hypot(x * view.scale + view.tx - px, z * view.scale + view.ty - py);
      if (d >= distance) continue;
      best = poi;
      distance = d;
    }
    return best;
  }

  _marker(ctx, px, py, yaw, k) {
    const a = Math.atan2(-Math.cos(yaw), -Math.sin(yaw)); // forward = (-sin, -cos) on (x, z)
    const R = 26 * k;
    const g = ctx.createRadialGradient(px, py, 0, px, py, R);
    g.addColorStop(0, 'rgba(255,122,89,0.65)');
    g.addColorStop(1, 'rgba(255,122,89,0)');
    ctx.fillStyle = g;
    ctx.beginPath();
    ctx.moveTo(px, py);
    ctx.arc(px, py, R, a - 0.62, a + 0.62);
    ctx.closePath();
    ctx.fill();
    ctx.beginPath();
    ctx.arc(px, py, 4.5 * k, 0, Math.PI * 2);
    ctx.fillStyle = '#ff7a59';
    ctx.fill();
    ctx.lineWidth = 1.6 * k;
    ctx.strokeStyle = '#fff';
    ctx.stroke();
  }

  /** Map a pointer event on the big canvas to a walkable world position on the shown level. */
  pick(e) {
    const v = this.bigView;
    if (!v) return null;
    const r = this.els.big.getBoundingClientRect();
    const px = (e.clientX - r.left) * (this.els.big.width / r.width);
    const py = (e.clientY - r.top) * (this.els.big.height / r.height);
    const x = (px - v.tx) / v.scale;
    const z = (py - v.ty) / v.scale;
    const { nav } = this;
    const c = nav.col(x);
    const row = nav.row(z);
    if (!(c >= 0 && c < nav.width && row >= 0 && row < nav.depth)) return null;
    const h = this.level(v.li).heights[row * nav.width + c];
    if (Number.isNaN(h)) return null;
    return { x, y: h, z, level: v.li };
  }
}
