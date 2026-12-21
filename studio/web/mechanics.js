// Audio-clock mechanics. Angular speeds are multiples of 33 1/3 rpm and
// angles are clockwise radians as seen from above. See tests/MECHANICS.md.
export const BASE_RPM = 100 / 3
export const OMEGA = (2 * Math.PI * BASE_RPM) / 60
const wrap = (angle) => ((angle % (2 * Math.PI)) + 2 * Math.PI) % (2 * Math.PI)
const clamp = (v, min, max) => Math.min(max, Math.max(min, v))

// Standstill to 33 1/3 rpm in seconds. Values backed by the local dossiers.
// Brake values are approximations except the two explicitly adjustable drives.
const profileData = {
  'sl-1200mk7': [0.7, 0.45, 'pub'],
  'technics-sl-1200gr2': [0.7, 0.45, 'pub'],
  'plx-1000': [0.3, 0.35, 'pub'],
  'plx-crss12': [0.3, 0.5, 'pub'],
  'reloop-rp-8000-mk2': [0.18, 0.2, 'bound'],
  'audio-technica-at-lp140xp': [0.5, 0.4, 'est'],
  'rane-twelve-mkii': [0.35, 0.35, 'bound'],
  'ddj-rev7': [0.7, 0.35, 'pub'],
  'djcontrol-inpulse-t7': [0.1, 0.22, 'pub'],
}
const poweredPart = (p) =>
  p?.type === 'turntable_platter' ||
  !!profileData[p?.device] ||
  /(?:platter|motori[sz]ed)/i.test(p?.style ?? '')
export function wheelProfile(part) {
  const p = part?.src ?? part
  const device = p?.device || ''
  const analog = p?.type === 'turntable_platter'
  const powered = poweredPart(p)
  const [start, brake, source] = profileData[device] ?? [0.15, 0.24, 'est']
  const ranges =
    device === 'numark-ndx500' ? [.04,.08,.16,1] :
    analog || device === 'rane-twelve-mkii' || device === 'ddj-rev7'
      ? device === 'audio-technica-at-lp140xp'
        ? [0.08, 0.16, 0.24]
        : ['sl-1200mk7', 'technics-sl-1200gr2'].includes(device)
          ? [0.08, 0.16]
          : [0.08, 0.16, 0.5]
      : null
  return { device, kind: analog ? 'record' : powered ? 'motor' : 'jog', start, brake, source, ranges }
}
export function layoutProfiles(parts) {
  const bySide = {}
  for (const part of parts) {
    const key = /^deck_(left|right|c|d)\.jog$/.exec(part.role)?.[1]
    if (!key) continue
    const side = { left: 'L', right: 'R', c: 'C', d: 'D' }[key]
    bySide[side] ??= wheelProfile(part)
  }
  // A physical wing serves both software layers unless each has its own platter.
  bySide.C ??= bySide.L
  bySide.D ??= bySide.R
  return bySide
}
export function rotorAngle(part, state) {
  const p = part.src ?? part
  const powered = poweredPart(p)
  return powered ? (state.motorAngle ?? state.angle) : (state.jogAngle ?? 0)
}

// Integrate constant angular acceleration exactly, splitting at cruise speed.
// Works for either direction of the manually spun disc.
export function ramp(speed, target, secondsPerUnit, dt) {
  const duration = Math.abs(target - speed) * secondsPerUnit
  const next = dt >= duration ? target : speed + (target - speed) * (dt / duration)
  const distance = (speed + next) * 0.5 * Math.min(dt, duration) + target * Math.max(0, dt - duration)
  return { next, distance, duration }
}
export class Wheel {
  constructor(profile = wheelProfile({ device: 'rane-performer', style: 'platter_motorized' })) {
    this.profile = profile
    this.enabled = profile.kind !== 'jog'
    this.speed = 0
    this.angle = 0
    this.rpm = BASE_RPM
    this.brake = profile.brake
    this.feel = 0.5
    this.jogAngle = 0
    this.jogSpeed = 0
  }
  get analog() {
    return this.profile.kind === 'record'
  }
  get motor() {
    return this.profile.kind !== 'jog'
  }
  get recordRatio() {
    return this.analog ? this.rpm / BASE_RPM : 1
  }
  get secondsPerRadian() {
    return this.analog ? 1 / OMEGA : 60 / (2 * Math.PI * this.rpm)
  }
  get moving() {
    return this.speed !== 0 || this.jogSpeed !== 0
  }
  get rpmNow() {
    return BASE_RPM * (this.motor ? this.speed : this.jogSpeed)
  }
  get ranges() {
    return this.profile.ranges ?? [0.06, 0.1, 0.16, 0.5]
  }
  get range() {
    return this.profile.ranges?.[0] ?? 0.1
  }
  roleLit(k) {
    if (!this.motor) return false
    if (k === 'speed_33') return this.rpm === BASE_RPM
    if (k === 'speed_45') return this.rpm === 45
    if (k === 'motor_off') return !this.enabled
    if (k === 'motor') return this.enabled
    return false
  }
  select(k) {
    if (!this.motor) return false
    if (k === 'speed_33') this.rpm = BASE_RPM
    else if (k === 'speed_45') this.rpm = 45
    else if (k === 'motor_off' || k === 'motor') this.enabled = !this.enabled
    else if (k === 'brake_step') {
      const choices = [0.5, 1, 3.5]
      this.brake = choices[(choices.indexOf(this.brake) + 1) % choices.length]
    } else return false
    return true
  }
  motion(playing, rate, dt = 0) {
    const target = playing && this.enabled ? rate * (this.analog ? 1 : this.rpm / BASE_RPM) : 0
    const { next, distance, duration } = ramp(
      this.speed,
      target,
      target > this.speed ? this.profile.start : this.brake,
      dt,
    )
    return { next, distance, duration, target }
  }
  advance(dt, playing, rate) {
    const m = this.motion(playing, rate, dt)
    this.angle = wrap(this.angle + m.distance * OMEGA)
    this.speed = m.next
    if (this.jogSpeed !== 0) {
      const drag = ramp(this.jogSpeed, 0, 0.09 - 0.06 * this.feel, dt)
      this.jogAngle = wrap(this.jogAngle + drag.distance * OMEGA)
      this.jogSpeed = drag.next
    }
    return m.distance
  }
  // Finish any powered run at the actual PCM duration, even if the final
  // render interval extends past track end. Return the elapsed real seconds.
  timeToEnd(rate, remaining) {
    if (!this.analog) return remaining / rate
    const { target, duration } = this.motion(true, rate)
    const rampLength = (this.speed + target) * 0.5 * duration
    if (remaining >= rampLength) return duration + (remaining - rampLength) / target
    // Solve distance = speed*t + a*t²/2 without subtracting near-equal values.
    const endSpeed = Math.sqrt(
      Math.max(0, this.speed ** 2 + (2 * remaining * (target - this.speed)) / duration),
    )
    return (2 * remaining) / (this.speed + endSpeed)
  }
  schedule(param, now, playing, rate, release = 0, nominal = rate) {
    param.cancelScheduledValues(now)
    const pulse = playing && release > now
    if (!this.analog) {
      param.setValueAtTime(rate, now)
      if (pulse) param.setValueAtTime(nominal, release)
      return 0
    }
    const { target, duration, next } = this.motion(playing, rate, pulse ? release - now : 0)
    param.setValueAtTime(this.speed, now)
    if (pulse) {
      const rampEnd = Math.min(now + duration, release)
      if (duration > 0) param.linearRampToValueAtTime(next, rampEnd)
      if (rampEnd < release) param.setValueAtTime(next, release)
      const restore = Math.abs(nominal - next) * (nominal > next ? this.profile.start : this.brake)
      if (restore > 0) param.linearRampToValueAtTime(nominal, release + restore)
    } else if (duration > 0) param.linearRampToValueAtTime(target, now + duration)
    return duration
  }
  grab(now) {
    this.rest()
    this.lastMove = now
    this.releaseSpeed = 0
  }
  turn(radians, now) {
    this.angle = wrap(this.angle + radians)
    this.jogAngle = wrap(this.jogAngle + radians)
    this.speed = 0
    this.jogSpeed = 0
    const dt = clamp(now - (this.lastMove ?? now), 0.008, 0.05)
    const limit = Math.min(3, 0.18 / (0.09 - 0.06 * this.feel))
    this.releaseSpeed = clamp(radians / (dt * OMEGA), -limit, limit)
    this.lastMove = now
  }
  release(now) {
    // Drop velocity if the hand stops before lifting. Freewheel motion is
    // visual after release. Audio resumes at the last touched sample.
    this.jogSpeed = this.motor
      ? 0
      : (this.releaseSpeed || 0) * clamp(1 - (now - this.lastMove) / 0.08, 0, 1)
    this.lastMove = undefined
  }
  rest() {
    this.jogSpeed = this.speed = 0
    this.releaseSpeed = 0
  }
}

// Apply motion to the actuator children, keeping the recess, bezel and
// mounting hardware stationary. Coordinates are local millimetres. A user
// may put the same control on a different panel or rotate the assembly.
export function actuator(part, root) {
  const stick = part.type === 'joystick'
  const slide = part.type === 'switch' && /slide/.test(part.style)
  if (!part.role || (!stick && !slide)) return null
  const meshes = root.children.filter((o) => o.isMesh)
  const legacy = part.src?.device === 'rane-performer'
  // The ONE MKII has a separate grip modeled around the pivot and a
  // metal shaft starting above the stationary bezel at the panel datum.
  const separateGrip = stick && meshes.some(o => /^Joystick[ _]grip(?:\.|$)/.test(o.userData.name || o.name))
  const moving = meshes.filter((o) =>
    stick
      // Turned thumb levers are drawn in pivot coordinates. Their object
      // origin sits on the panel even though the grip rises above it.
      ? /^(Thumb[ _]lever|Joystick[ _]grip)(?:\.|$)/.test(o.userData.name || o.name) ||
        (separateGrip && /^Ferrule(?:\.|$)/.test(o.userData.name || o.name) && o.position.y > 0.1) ||
        o.position.y > (legacy ? 0.1 : part.h * 0.24)
      : legacy
        ? o.position.y >= 0
        : /^(Slide|Rib)(\.|$)/.test(o.userData.name || o.name),
  )
  if (!moving.length) return null
  const pose = moving.map((o) => ({ node: o, base: o.position.clone(), rotation: o.quaternion.clone() }))
  const pivot = Math.min(...pose.map((p) => p.base.y))
  let travel = 0
  if (slide) {
    // Derive travel from the actual cutout and cap rather than assuming the
    // published width belongs to the opening.
    const width = (o) => {
      o.geometry.computeBoundingBox()
      const b = o.geometry.boundingBox
      return (b.max.x - b.min.x) * o.scale.x
    }
    const shell = meshes.filter((m) => !moving.includes(m))
    const aperture = shell.length ? Math.max(...shell.map(width)) : part.w
    // A marked front-panel switch can start in any detent and have a
    // shorter mechanical throw than the decorative surround suggests.
    travel = root.userData.slideTravelMm ?? Math.max(0, (aperture - Math.max(...moving.map(width))) * 0.92)
  }
  const motion = {
    type: stick ? 'stick' : 'switch',
    moving,
    travel,
    amount: 0,
    grip: null,
    tick(play, value, lit, brake, dt = 1 / 60) {
      if (!play) {
        this.amount = 0
        this.last = null
        this.grip = null
      } else if (slide) {
        this.amount =
          part.role === 'mixer.split_cue'
            ? lit
              ? 1
              : -1
            : part.role.endsWith('.brake_step')
              ? brake < 0.75
                ? -1
                : brake > 2
                  ? 1
                  : 0
              : 2 * value - 1
      } else {
        if (this.grip !== null) this.amount = clamp(this.grip, -1, 1)
        else if (this.last != null && value !== this.last) this.amount = Math.sign(value - this.last)
        else this.amount *= Math.exp(-dt * 17)
        this.last = value
        if (Math.abs(this.amount) < 0.005) this.amount = 0
      }
      for (const { node, base, rotation } of pose) {
        node.position.copy(base)
        node.quaternion.copy(rotation)
        if (stick) {
          const a = -this.amount * 0.23,
            h = base.y - pivot
          node.position.set(base.x - h * Math.sin(a), pivot + h * Math.cos(a), base.z)
          node.rotateZ(a)
        } else if (play) {
          node.position.x += this.amount * travel * 0.5 - (root.userData.slideOffsetMm ?? 0)
        }
      }
      return stick && this.grip == null && this.amount !== 0
    },
  }
  return motion
}
