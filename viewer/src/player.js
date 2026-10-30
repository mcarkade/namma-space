// First-person body: look angles, smoothed velocity, nav-constrained movement.
export const WALK_SPEED = 1.3; // m/s
export const FAST_SPEED = 2.6; // m/s
const ACCEL = 12; // 1/s: velocity chases its target with this rate (exponential, frame-rate independent)
const DECEL = 14;
const EYE_OMEGA = 9; // 1/s: critically damped eye-height spring
const PITCH_LIMIT = (85 * Math.PI) / 180;
const MAX_DT = 0.1;

export class Player {
  constructor({ nav, eyeHeight, spawn }) {
    this.nav = nav;
    this.eyeHeight = eyeHeight;
    this.pos = { x: 0, y: 0, z: 0 }; // feet
    this.vel = { x: 0, y: 0, z: 0 };
    this.yaw = spawn.yaw ?? 0; // radians about +Y, 0 looks toward -Z
    this.pitch = 0;
    this.noclip = !nav;
    this.blocked = false; // pushing against the edge of the walkable area this frame
    this.eyeY = 0;
    this.eyeVel = 0;
    this.teleport(spawn.position[0], spawn.position[1], spawn.position[2], true);
  }

  get eyePos() {
    return { x: this.pos.x, y: this.eyeY, z: this.pos.z };
  }

  /** Put the feet at a point. With nav, snaps to the nearest surface that fits the body. */
  teleport(x, y, z, snap = false) {
    if (this.nav && !this.noclip) {
      const p = this.nav.place(x, z, y, 0.4);
      if (p) ({ x, y, z } = p);
      else if (!snap) return false;
    }
    this.pos = { x, y, z };
    this.vel = { x: 0, y: 0, z: 0 };
    this.eyeY = y + this.eyeHeight;
    this.eyeVel = 0;
    return true;
  }

  look(dx, dy, sensitivity) {
    this.yaw -= dx * sensitivity;
    this.pitch -= dy * sensitivity;
    this.pitch = Math.max(-PITCH_LIMIT, Math.min(PITCH_LIMIT, this.pitch));
  }

  /** Toggle noclip; leaving it re-seats the player on the nearest floor (or stays in flight). */
  setNoclip(on) {
    if (!this.nav) return true; // no nav: flight is the only mode
    if (on) {
      this.noclip = true;
      return true;
    }
    const p = this.nav.place(this.pos.x, this.pos.z, this.pos.y, 1.0);
    if (!p) return false;
    this.noclip = false;
    this.teleport(p.x, p.y, p.z);
    return true;
  }

  /**
   * @param {number} dt seconds
   * @param {{fwd:number, right:number, up:number, fast:boolean}} input axes in [-1, 1]
   */
  update(dt, input) {
    dt = Math.min(dt, MAX_DT);
    if (!(dt > 0)) return;

    const speed = (input.fast ? FAST_SPEED : WALK_SPEED) * (this.noclip ? 2 : 1);
    const sinY = Math.sin(this.yaw);
    const cosY = Math.cos(this.yaw);
    const flying = this.noclip;
    const cosP = flying ? Math.cos(this.pitch) : 1;
    // forward = (-sin yaw, -cos yaw) on the ground plane; fly mode follows the view pitch
    let wx = -sinY * cosP * input.fwd + cosY * input.right;
    let wz = -cosY * cosP * input.fwd - sinY * input.right;
    let wy = flying ? Math.sin(this.pitch) * input.fwd + input.up : 0;
    const len = Math.hypot(wx, wy, wz);
    if (len > 1) {
      wx /= len;
      wy /= len;
      wz /= len;
    }
    const moving = len > 1e-3;
    const k = 1 - Math.exp(-(moving ? ACCEL : DECEL) * dt);
    this.vel.x += (wx * speed - this.vel.x) * k;
    this.vel.y += (wy * speed - this.vel.y) * k;
    this.vel.z += (wz * speed - this.vel.z) * k;
    if (!moving && Math.hypot(this.vel.x, this.vel.y, this.vel.z) < 0.01) this.vel.x = this.vel.y = this.vel.z = 0;

    this.blocked = false;
    if (flying) {
      this.pos.x += this.vel.x * dt;
      this.pos.y += this.vel.y * dt;
      this.pos.z += this.vel.z * dt;
      this.eyeY = this.pos.y + this.eyeHeight;
      this.eyeVel = 0;
      return;
    }

    const m = this.nav.move(this.pos.x, this.pos.y, this.pos.z, this.vel.x * dt, this.vel.z * dt);
    this.blocked = moving && (m.blockedX || m.blockedZ) && Math.hypot(m.x - this.pos.x, m.z - this.pos.z) < 0.25 * speed * dt;
    this.pos.x = m.x;
    this.pos.y = m.y;
    this.pos.z = m.z;
    if (m.blockedX) this.vel.x = 0;
    if (m.blockedZ) this.vel.z = 0;

    // Critically damped spring toward the eye height: smooth over stair treads and landings.
    const target = this.pos.y + this.eyeHeight;
    const x = this.eyeY - target;
    const e = Math.exp(-EYE_OMEGA * dt);
    const t = this.eyeVel + EYE_OMEGA * x;
    this.eyeY = target + (x + t * dt) * e;
    this.eyeVel = (this.eyeVel - EYE_OMEGA * t * dt) * e;
  }

  applyTo(camera) {
    camera.position.set(this.pos.x, this.eyeY, this.pos.z);
    camera.rotation.set(this.pitch, this.yaw, 0, 'YXZ');
  }
}
