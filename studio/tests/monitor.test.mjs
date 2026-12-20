import assert from 'node:assert/strict'
import test from 'node:test'
import { DeckEngine } from '../web/audio.js'
import { trimGain, trimDb, MonitorRack } from '../web/monitor.js'
import { compile, indexCatalog, recipe, continuous } from '../lab/project.js'
import { build } from '../catalog/build.mjs'

test('monitor starts on stereo master without opening a context, with unity center trim', () => {
  const a = new DeckEngine(4, () => {
    throw Error('Unrequested audio context')
  })
  assert.equal(a.monitorState().mode, 'main')
  assert.deepEqual(a.monitorState().sends, [0, 0, 0, 0])
  assert.equal(a.setOutput('four'), false)
  assert.equal(a.setOutput('other'), false)
  assert.equal(trimGain(0.5), 1)
  assert.equal(trimGain(0), 0)
  assert.equal(trimDb(1), 12)
  assert.equal(trimDb(0.25), -12)
  assert.equal(a.set('mixer.ch2_level', 0.75), true)
  assert.equal(trimDb(a.value('mixer.ch2_level')), 6)
  assert.deepEqual(
    a.monitorMeters().main.map((x) => x.rms),
    [-Infinity, -Infinity],
  )
})
test('headphone channel buttons, master cue, split and stored routing are independent of the main levels', () => {
  const a = new DeckEngine(4)
  assert.ok(a.press('mixer.cue_ch1'))
  assert.ok(a.press('mixer.cue_ch4'))
  assert.ok(a.press('mixer.master_cue'))
  a.set('mixer.cue_level', 0.2)
  a.set('mixer.cue_mix', 0.8)
  assert.equal(a.value('mixer.main_level'), 0.75)
  assert.deepEqual(a.monitorState().sends, [1, 0, 0, 1])
  assert.ok(a.lit('mixer.cue_ch1') && a.lit('mixer.master_cue'))
  a.setOutput('phones')
  assert.ok(a.press('mixer.split_cue'))
  assert.equal(a.monitorState().mode, 'split')
  assert.equal(a.monitorState().mix, 0.8)
  assert.ok(a.lit('mixer.split_cue'))
  a.press('mixer.split_cue')
  assert.equal(a.monitorState().mode, 'phones')
  assert.equal(a.press('mixer.cue_ch5'), false)
  assert.equal(new DeckEngine().press('mixer.cue_ch3'), false)
})
test('battle mixer crossfader selects both deck layers without cue switches', () => {
  const a = new DeckEngine(4)
  a.monitorLayout([{ role: 'mixer.cue_crossfader' }])
  const mix = a.monitorState()
  assert.equal(mix.blend, true)
  assert.ok(Math.abs(mix.sends[0] - Math.SQRT1_2) < 1e-10)
  assert.equal(mix.sends[1], mix.sends[0])
  a.press('bank.L.C')
  a.set('mixer.cue_crossfader', 0)
  assert.equal(a.monitorState().sends[2], 1)
  a.press('bank.R.D')
  a.set('mixer.cue_crossfader', 1)
  assert.equal(a.monitorState().sends[3], 1)
  a.press('mixer.cue_ch1')
  assert.equal(a.monitorState().blend, false)
  assert.deepEqual(a.monitorState().sends, [1, 0, 0, 0])
  a.monitorLayout([{ role: 'mixer.cue_crossfader' }, { role: 'mixer.main_level' }])
  assert.equal(a.monitorState().blend, false)
  a.monitorLayout([{ role: 'mixer.cue_ch1' }])
  a.monitorLayout([{ role: 'mixer.cue_crossfader' }])
  assert.equal(a.monitorState().blend, true)
})
test('every assigned monitoring control in the shipped recipes is accepted by the engine', () => {
  const db = indexCatalog(build())
  const a = new DeckEngine(4)
  let count = 0
  for (const d of db.devices.values()) {
    const c = compile(db, recipe(d.id))
    for (const p of c.parts) {
      if (!/^mixer\.(cue_|master_cue|split_cue)/.test(p.role)) continue
      const ok = continuous(p.role) ? a.set(p.role, 0.6) : a.press(p.role)
      assert.equal(ok, true, d.id + '/' + p.id + ' ' + p.role)
      count++
    }
  }
  assert.ok(count > 200)
})
function graph(max = 4) {
  const node = () => ({
    connect(next) {
      return next
    },
  })
  const param = () => ({ value: 0 })
  const ctx = {
    destination: { channelCount: 2, maxChannelCount: max },
    createChannelSplitter: node,
    createChannelMerger: node,
    createGain: () => ({ ...node(), gain: param() }),
    createAnalyser: () => ({ ...node(), getFloatTimeDomainData: (a) => a.fill(0.25) }),
    createDynamicsCompressor: () => ({
      ...node(),
      threshold: param(),
      ratio: param(),
      knee: param(),
      attack: param(),
      release: param(),
    }),
  }
  const rack = new MonitorRack(['L', 'R'])
  rack.connect(ctx, { L: { pre: node() }, R: { pre: node() } }, node(), node())
  return { rack, ctx }
}
test('routed VU returns dBFS and unsupported four-channel configurations stay on main', () => {
  const { rack, ctx } = graph()
  const m = rack.meters()
  assert.equal(m.phones.length, 2)
  for (const v of [...m.phones, ...m.main, ...m.channels]) {
    assert.equal(v.rms, 20 * Math.log10(0.25))
    assert.equal(v.peak, v.rms)
    assert.ok(v.level > 0 && v.level < 1)
  }
  assert.equal(ctx.destination.channelCount, 2)
  assert.ok(rack.route('four'))
  assert.equal(ctx.destination.channelCount, 4)
  assert.ok(rack.route('main'))
  assert.equal(ctx.destination.channelCount, 2)
  const disabled = graph(2).rack
  assert.equal(disabled.route('four'), false)
  const blocked = graph()
  Object.defineProperty(blocked.ctx.destination, 'channelCount', { value: 2, writable: false })
  assert.equal(blocked.rack.route('four'), false)
  assert.equal(blocked.rack.mode, 'main')
})
