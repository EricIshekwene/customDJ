import test from 'node:test'
import assert from 'node:assert/strict'
import { DeckEngine } from '../web/audio.js'
import { TestContext } from './audio-clock.mjs'
import { gridOrigin } from '../web/performance.js'
import { beatOrder, routes } from '../web/effects.js'
function rig() {
  const e = new DeckEngine(4, () => new TestContext())
  e.mechanicsLayout([{ role: 'deck_left.jog', device: 'ddj-flx10', type: 'jog_wheel' }])
  e.setBpm('L', 120)
  const fire = (id) => assert.equal(e.press('deck_left.' + id), true, id)
  return { e, fire, state: () => e.state('L'), seek: (t) => e.seek('L', t) }
}
const close = (actual, value) => assert.ok(Math.abs(actual - value) < 1e-7, actual + ' vs ' + value)
test('quantized in/out follow the measured phase, preserve manual loops and support half or double', () => {
  const { e, fire, state, seek } = rig()
  const onsets = Array.from({ length: 500 }, (_, i) => (i % 50 === 12 ? 1 : 0))
  const origin = gridOrigin(onsets, 100, 120)
  close(origin, 0.12)
  e.tracks.L.grid = origin
  fire('quantize')
  seek(1.04)
  fire('loop_in')
  close(state().loopIn, 1.12)
  seek(2.18)
  fire('loop_out')
  close(state().loopEnd, 2.12)
  close(state().beats, 2)
  fire('loop_in')
  close(state().beats, 1)
  fire('loop_out')
  close(state().beats, 2)
  fire('start_stop')
  e.ctx.currentTime = 1.3
  close(state().time, 1.42)
  fire('loop_on')
  assert.equal(state().loop, false)
  fire('loop_on')
  close(state().beats, 4)
  assert.ok(e.lit('deck_left.loop_in'))
})
test('Slip resumes the hidden timeline after a loop, held hot cue and jog', () => {
  const { e, fire, state, seek } = rig()
  seek(2)
  fire('start_stop')
  fire('slip')
  fire('loop_on')
  e.ctx.currentTime = 2.5
  close(state().time, 2.5)
  close(state().slipTime, 4.5)
  fire('loop_on')
  close(state().time, 4.5)
  e.setHot('L', 1, 0.5)
  e.hold('deck_left.pad_1', true)
  e.ctx.currentTime = 3.25
  close(state().time, 1.25)
  e.hold('deck_left.pad_1', false)
  close(state().time, 5.25)
  e.grab('L')
  e.turn('L', -1)
  e.ctx.currentTime = 4
  e.release('L')
  close(state().time, 6)
  assert.equal(state().slipTime, null)
})
test('Slip Reverse restores the running source on early release and automatically after 8 beats', () => {
  const { e, fire, state, seek } = rig()
  seek(5)
  fire('start_stop')
  assert.ok(e.hold('deck_left.slip_reverse', true))
  e.ctx.currentTime = 1.5
  close(state().time, 3.5)
  close(state().slipTime, 6.5)
  assert.ok(e.hold('deck_left.slip_reverse', false))
  close(state().time, 6.5)
  e.hold('deck_left.slip_reverse', true)
  e.ctx.currentTime = 5.5
  assert.equal(state().reverse, false)
  close(state().time, 10.5)
  fire('slip_reverse')
  assert.ok(state().reverse)
  e.ctx.currentTime = 6.01
  assert.equal(state().reverse, false)
})
test('16 hot cues, loop spans and sorted memories survive reload, and beat jumps preserve cue data', () => {
  const property = Object.getOwnPropertyDescriptor(globalThis, 'localStorage')
  const map = new Map()
  Object.defineProperty(globalThis, 'localStorage', {
    configurable: true,
    value: { getItem: (k) => map.get(k), setItem: (k, v) => map.set(k, v) },
  })
  try {
    const { e, fire, state, seek } = rig()
    fire('page_fwd')
    assert.equal(state().padLabels[0], 'I')
    seek(2)
    fire('loop_in')
    seek(3.25)
    fire('loop_out')
    e.setHot('L', 1)
    assert.ok(e.storeMemory('L'))
    seek(0)
    assert.ok(e.storeMemory('L'))
    const next = rig()
    next.fire('page_fwd')
    close(next.state().hotLoopSpans[0], 1.25)
    next.fire('pad_1')
    close(next.state().loopIn, 2)
    close(next.state().loopEnd, 3.25)
    next.fire('call_back')
    close(next.state().time, 0)
    next.fire('call_fwd')
    close(next.state().loopEnd, 3.25)
    assert.ok(next.e.deleteMemory('L'))
    assert.equal(next.state().memoryCount, 1)
    next.fire('beat_jump_mode')
    next.fire('page_fwd')
    assert.equal(next.state().padLabels[1], '+2')
    next.fire('pad_2')
    close(next.state().time, 3)
    next.fire('hot_cue')
    assert.equal(next.state().padLabels[1], 'J')
    assert.equal(next.state().cues[1], null)
  } finally {
    if (property) Object.defineProperty(globalThis, 'localStorage', property)
    else delete globalThis.localStorage
  }
})
test('tempo reset preserves the physical fader, and cue while paused updates the return point', () => {
  const { e, fire, state, seek } = rig()
  seek(2)
  fire('cue')
  close(state().cue, 2)
  e.set('deck_left.pitch_fader', 0.85)
  const pitched = state().bpm
  fire('tempo_reset')
  close(e.value('deck_left.pitch_fader'), 0.85)
  close(state().bpm, 120)
  fire('tempo_reset')
  close(state().bpm, pitched)
  fire('tempo_reset')
  e.set('deck_left.pitch_fader', 0.3)
  assert.equal(state().tempoReset, false)
})
test('all beat selector positions are distinct, Mic and Sampler inputs are isolated and the crossfader can be bypassed', () => {
  const { e } = rig()
  const names = new Set()
  for (let i = 0; i < 14; i++) {
    assert.ok(e.set('mixer.fx_rotary', i / 13))
    assert.equal(e.fxState().number, beatOrder[i])
    names.add(e.fxState().name)
  }
  assert.equal(names.size, 14)
  e.press('mixer.fx_on')
  for (const [i, route] of routes.entries()) {
    e.set('mixer.fx_route', i / 6)
    assert.equal(e.fxState().destination, route)
    assert.deepEqual(
      e.fxState().active,
      [1, 2, 3, 4].map((n) => route === 'Master' || route === n),
    )
  }
  const assign = 'mixer.xf_assign_ch1'
  for (const v of [0.5, 1, 0]) {
    e.press(assign)
    close(e.value(assign), v)
  }
})
test('assigning a crossfader side configures the actual signal path on all four channels', () => {
  const { e } = rig()
  e._activate()
  e.set('mixer.crossfader', 1)
  for (const [i, side] of e.sides.entries()) {
    const id = 'mixer.xf_assign_ch' + (i + 1)
    for (let step = 0; step < 3; step++) {
      const v = e.value(id)
      close(e.buses[side].cross.gain.value, v === 0 ? 0 : 1)
      e.press(id)
    }
  }
})
