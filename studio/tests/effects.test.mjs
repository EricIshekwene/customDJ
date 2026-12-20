import test from 'node:test'
import assert from 'node:assert/strict'
import { DeckEngine } from '../web/audio.js'
import { BEATS, MAIN_FX, COLOR_FX } from '../web/effects.js'
import { restoreCues, storeCues } from '../web/cues.js'

test('four-deck effect routing respects channel assignments, holds, latches and reset', () => {
  const a = new DeckEngine(4)
  const paddle = 'mixer.fx_paddle_left'
  assert.deepEqual(a.fxState().active, [false, false, false, false])
  assert.ok(a.hold(paddle, true))
  assert.ok(a.lit(paddle))
  assert.deepEqual(a.fxState().active, [true, false, true, false])
  a.press('mixer.fx_assign_ch3')
  assert.equal(a.lit('mixer.fx_assign_ch3'), false)
  assert.deepEqual(a.fxState().active, [true, false, false, false])
  a.press(paddle)
  a.hold(paddle, false)
  assert.ok(a.lit(paddle))
  assert.deepEqual(a.fxState().latched, [true, false])
  assert.ok(a.press('mixer.fx_paddle_right'))
  assert.deepEqual(a.fxState().active, [true, true, false, true])
  a.press('mixer.fx_on')
  assert.equal(a.lit('mixer.fx_on'), false)
  a.press('mixer.fx_on')
  a.hold(paddle, true)
  a.resetFx()
  assert.deepEqual(a.fxState().active, [false, false, false, false])
  assert.deepEqual(a.fxState().assigned, [true, true, false, true])
  assert.equal(a.hold('mixer.fx_on', true), false)
  assert.equal(new DeckEngine(2).press('mixer.fx_assign_ch4'), false)
})
test('all main and color presets, parameter controls and beat selectors are bounded', () => {
  const a = new DeckEngine(4)
  MAIN_FX.forEach((name, i) => {
    const role = 'mixer.main_fx_' + (i + 1)
    assert.ok(a.press(role))
    assert.ok(a.lit(role))
    assert.equal(a.fxState().name, name)
    assert.ok(a.fxState().help.length > 10)
  })
  assert.ok(a.press('mixer.fx_select'))
  assert.equal(a.fxState().number, 1)
  COLOR_FX.forEach((name, i) => {
    const role = 'mixer.chfx_sel_' + (i + 1)
    assert.ok(a.press(role))
    assert.ok(a.lit(role))
    assert.equal(a.fxState().color, name)
  })
  a.set('mixer.fx_depth', 1.5)
  a.set('mixer.fx_parameter', -0.5)
  assert.equal(a.fxState().depth, 1)
  assert.equal(a.fxState().parameter, 0)
  assert.equal(a.set('mixer.fx_beat', NaN), false)
  a.set('mixer.fx_beat', 0)
  assert.equal(a.fxState().beats, BEATS[0])
  a.press('mixer.beat_left')
  assert.equal(a.fxState().beats, BEATS[0])
  for (const beat of BEATS) {
    assert.equal(a.fxState().beats, beat)
    a.press('mixer.beat_right')
  }
  assert.equal(a.fxState().beats, BEATS.at(-1))
  assert.equal(a.press('mixer.main_fx_' + (MAIN_FX.length + 1)), false)
  assert.equal(a.press('mixer.chfx_sel_' + (COLOR_FX.length + 1)), false)
})
function memory() {
  const old = Object.getOwnPropertyDescriptor(globalThis, 'localStorage')
  const data = new Map()
  Object.defineProperty(globalThis, 'localStorage', {
    configurable: true,
    value: {
      setItem: (k, v) => data.set(k, v),
      getItem: (k) => data.get(k),
    },
  })
  return {
    data,
    restore() {
      if (old) Object.defineProperty(globalThis, 'localStorage', old)
      else delete globalThis.localStorage
    },
  }
}
test('set, clear, persist and recall cue points, including zero and empty pads', () => {
  const { data, restore } = memory()
  try {
    const a = new DeckEngine()
    assert.equal(a.setHot('L', 0), false)
    assert.equal(a.setHot('L', 9), false)
    assert.equal(a.setHot('R', 1, NaN), false)
    a.seek('L', 1.125)
    a.setCue('L')
    assert.ok(a.setHot('L', 1))
    a.setHot('L', 3, 0)
    a.clearHot('L', 4)
    const b = new DeckEngine()
    const track = b.state('L')
    assert.equal(track.cues[0], 1.125)
    assert.equal(track.cues[2], 0)
    assert.equal(track.cues[3], null)
    assert.equal(track.cue, 1.125)
    assert.equal(track.cuesSaved, true)
    assert.equal(data.size, 1)
    b.seek('L', 1.75)
    b.press('deck_left.pad_4')
    assert.equal(b.state('L').playing, false)
    assert.equal(b.state('L').cues[3], 1.75)
    assert.notEqual(b.state('L').cues[3], b.state('R').cues[3])
    track.cues[0] = 22
    assert.equal(b.state('L').cues[0], 1.125)
    assert.ok(!JSON.stringify([...data]).includes('Night Shift'))
  } finally {
    restore()
  }
})
test('imported cues follow the same samples on another deck, never the filename', () => {
  const { data, restore } = memory()
  try {
    const track = (name, pitch) =>
      restoreCues({
        name,
        channels: [Float32Array.from({ length: 22050 }, (_, i) => Math.sin(i * pitch))],
        duration: 1,
        sr: 22050,
        cue: 0,
      })
    const a = track('alpha', 0.2),
      b = track('beta', 0.2),
      c = track('alpha', 0.3)
    assert.deepEqual(a.cues, Array(8).fill(null))
    a.cues[0] = 0.25
    storeCues(a, [a, b, c])
    assert.equal(b.cues[0], 0.25)
    assert.equal(c.cues[0], null)
    assert.equal(track('renamed', 0.2).cues[0], 0.25)
    data.set(a.cueId, JSON.stringify({ cue: 0, cues: Array(8).fill(200) }))
    assert.equal(track('copy', 0.2).cues[0], null)
  } finally {
    restore()
  }
})
test('unavailable storage leaves in-session cues usable', () => {
  const a = new DeckEngine()
  a.setHot('R', 2, 1.25)
  assert.equal(a.state('R').cuesSaved, false)
  assert.equal(a.state('R').cues[1], 1.25)
})
