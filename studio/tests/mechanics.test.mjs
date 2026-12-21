import {Mesh,Group} from 'three'
import assert from 'node:assert/strict'
import test from 'node:test'
import { compile, indexCatalog, recipe, continuous } from '../lab/project.js'
import { build } from '../catalog/build.mjs'
import { actuator, BASE_RPM, OMEGA, Wheel, layoutProfiles, rotorAngle, wheelProfile } from '../web/mechanics.js'
import { DeckEngine } from '../web/audio.js'

const close = (a, b) => assert.ok(Math.abs(a - b) < 1e-7, a + ' vs ' + b)
const motor = { device: 'rane-performer', style: 'platter_motorized vinyl_screen', type: 'jog_wheel' }
const passive = { device: 'rane-four', style: 'jog_static_display', type: 'jog_wheel' }
const analog = { device: 'sl-1200mk7', type: 'turntable_platter' }
test('each catalog wheel is classified and its physical keys map to live controls', () => {
  const db = indexCatalog(build())
  const a = new DeckEngine(4)
  const stats = { jog: 0, motor: 0, record: 0 }
  let controls = 0
  for (const d of db.devices.values()) {
    const { parts } = compile(db, recipe(d.id))
    a.mechanicsLayout(parts)
    for (const part of parts) {
      if (part.role?.endsWith('.jog')) {
        stats[wheelProfile(part).kind]++
        const s = part.role.startsWith('deck_right') ? 'R' : 'L'
        assert.equal(a.state(s).wheel, wheelProfile(part).kind, d.id)
      }
      if (!/\.(motor|speed_33|speed_45|motor_off|brake|brake_step)$/.test(part.role)) continue
      controls++
      const ok = continuous(part.role) ? a.set(part.role, 0.6) : a.press(part.role)
      assert.equal(ok, true, d.id + ' / ' + part.id)
    }
  }
  assert.deepEqual(stats, { jog: 70, motor: 15, record: 6 })
  assert.equal(controls, 37)
})
test('wheel swaps follow donor mechanics and paired layers inherit the wing profile', () => {
  const p = { ...passive, src: motor, role: 'deck_left.jog' }
  const q = { ...motor, src: passive, role: 'deck_right.jog' }
  const profiles = layoutProfiles([p, q, { ...analog, role: 'deck_d.jog' }])
  assert.deepEqual(
    ['L', 'R', 'C', 'D'].map((s) => profiles[s].kind),
    ['motor', 'jog', 'motor', 'record'],
  )
  const t = { angle: 3.5, motorAngle: 0.4, jogAngle: 0.15 }
  assert.equal(rotorAngle(p, t), 0.4)
  assert.equal(rotorAngle(q, t), 0.15)
})
test('measured powered startup timing is independent of rendering rate, even over braking and restart', () => {
  for (const [device, start] of [
    ['ddj-rev7', 0.7],
    ['djcontrol-inpulse-t7', 0.1],
    ['plx-1000', 0.3],
    ['plx-crss12', 0.3],
    ['sl-1200mk7', 0.7],
    ['technics-sl-1200gr2', 0.7],
  ]) {
    const profile = wheelProfile({
      device,
      type: device.startsWith('d') ? 'jog_wheel' : 'turntable_platter',
    })
    const a = new Wheel(profile),
      b = new Wheel(profile)
    assert.equal(profile.source, 'pub')
    a.advance(start * 0.5, true, 1)
    close(a.rpmNow, BASE_RPM * 0.5)
    close(a.angle, start * 0.125 * OMEGA)
    b.advance(start * 0.5, true, 1)
    for (const [dt, play, value] of [
      [1.121, true, 1],
      [0.114, false, 1],
      [0.437, true, 1.35],
      [0.052, true, 0.82],
      [6.1, false, 0.82],
    ]) {
      a.advance(dt, play, value)
      for (let i = 0; i < 617; i++) b.advance(dt / 617, play, value)
      close(a.angle, b.angle)
      close(a.rpmNow, b.rpmNow)
    }
    assert.equal(a.moving, false)
  }
})
test('manual slip is bounded and a hold with no motion has no residual speed', () => {
  for (const direction of [-1, 1]) {
    const a = new Wheel(wheelProfile(passive))
    a.grab(0)
    a.turn(direction * 2 * Math.PI, 0.0005)
    a.release(0.0005)
    close(a.rpmNow, direction * 100)
    a.advance(0.181, true, 1)
    close(a.rpmNow, 0)
    close(Math.min(a.jogAngle, 2 * Math.PI - a.jogAngle), Math.PI * 0.3)
    a.grab(1)
    a.release(1)
    assert.equal(a.moving, false)
  }
})
test('reaching the final sample during spin up or slowing to a new speed solves the exact crossing', () => {
  const a = new Wheel(wheelProfile(analog))
  const short = a.timeToEnd(1, 0.04)
  close(a.advance(short, true, 1), 0.04)
  a.advance(0.7, true, 1.4)
  const slow = a.timeToEnd(0.7, 0.1)
  close(a.advance(slow, true, 0.7), 0.1)
})

test('turned joystick tilts its grip around the origin and leaves the collar fixed',()=>{
  const root = new Group(), lever = new Mesh(), ring = new Mesh()
  lever.name = 'Thumb lever'
  ring.name = 'Pivot ring'
  root.add(lever,ring)
  const stick = actuator({type:'joystick',role:'mixer.fx_beat',h:11},root)
  stick.tick(true,0)
  stick.tick(true,1)
  close(Math.abs(lever.rotation.z),.23)
  close(ring.rotation.z,0)
  stick.tick(false,0)
  close(lever.rotation.z,0)
})

test('measured switches use native detents in Play and restore the photographed pose in Design', () => {
  const db = indexCatalog(build())
  const control = (id, key) => db.devices.get(id).parts.find((q) => q.id === key)
  const mic = control('roland-dj-808', 'vt.mic_switch')
  const reverse = control('reloop-elite', 'front.line1_reverse')
  const split = control('reloop-elite', 'front.hp_split')
  assert.deepEqual([mic.w, mic.d], [17.4, 5])
  assert.deepEqual([reverse.w, reverse.d], [10.4, 5.8])
  assert.deepEqual([split.w, split.d], [12, 7])
  const root = new Group(), stem = new Mesh(), index = new Mesh(), frame = new Mesh()
  stem.name = 'Slide.003'
  index.name = 'Rib'
  frame.name = 'Pivot'
  root.userData = { slideOffsetMm: -3, slideTravelMm: 6 }
  stem.position.x = index.position.x = -3
  root.add(stem, index, frame)
  const slide = actuator({ ...mic, role: 'mixer.xf_assign_ch3' }, root)
  for (const [play, value, expected] of [[true, 1, 3], [true, .5, 0], [true, 0, -3], [false, 1, -3]]) {
    slide.tick(play, value)
    close(stem.position.x, expected)
    close(index.position.x, expected)
    close(frame.position.x, 0)
  }
})

test('ONE MKII grip and steel shaft pivot together while the bezel stays on the panel', () => {
  const root = new Group(), grip = new Mesh(), shaft = new Mesh(), ring = new Mesh()
  grip.name = 'Joystick_grip'
  shaft.name = 'Ferrule.001'
  ring.name = 'Ferrule'
  shaft.position.y = .46
  ring.position.y = .02
  root.add(ring, shaft, grip)
  const stick = actuator({type:'joystick',role:'mixer.fx_beat',h:11}, root)
  stick.tick(true, 0)
  stick.tick(true, 1)
  close(grip.rotation.z, -.23)
  close(shaft.rotation.z, grip.rotation.z)
  close(shaft.position.x, .46*Math.sin(.23))
  close(ring.rotation.z, 0)
  stick.tick(false, 0)
  close(grip.rotation.z, 0)
  close(shaft.position.x, 0)
  close(shaft.position.y, .46)
})
