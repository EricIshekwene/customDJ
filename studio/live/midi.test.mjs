import { test } from 'node:test'
import assert from 'node:assert/strict'
import { createMidi, decodeMidi, controlKind, messageLabel } from './midi.js'
import { DeckEngine } from '../web/audio.js'
import { build } from '../catalog/build.mjs'
import { indexCatalog, recipe, compile, roles } from '../lab/project.js'

class Input extends EventTarget {
  constructor(id) {
    super()
    this.id = id
    this.name = id + ' test'
    this.state = 'connected'
  }
  sendToApp(...data) {
    const event = new Event('midimessage')
    event.data = Uint8Array.from(data)
    this.dispatchEvent(event)
  }
}
function setup(count = 1) {
  const ports = new EventTarget()
  ports.inputs = new Map()
  Object.defineProperty(ports, 'outputs', {
    get() {
      throw Error('The app must not inspect outputs.')
    },
  })
  const add = (id) => {
    const p = new Input(id)
    ports.inputs.set(id, p)
    ports.dispatchEvent(new Event('statechange'))
    return p
  }
  const sources = Array.from({ length: count }, (_, i) => add('input' + i))
  const parts = [
    { id: 'start', role: 'deck_left.start_stop' },
    { id: 'hot', role: 'deck_right.pad_1' },
    { id: 'jog', role: 'deck_right.jog' },
    { id: 'fader', role: 'mixer.fader_ch1' },
    { id: 'tempo', role: 'deck_left.pitch_fader' },
    { id: 'bank', role: 'bank.L.toggle' },
    { id: 'level', role: 'mixer.main_level' },
    { id: 'screen', role: 'deck_left.screen' },
    { id: 'blank', role: '' },
  ]
  const values = new Map(),
    calls = [],
    requests = [],
    saves = [],
    events = [],
    messages = []
  const engine = {
    banks: { L: 'L', R: 'R' },
    value: (r) => values.get(r) ?? 0.5,
    set: (r, v) => {
      calls.push(['set', r, v])
      values.set(r, v)
      return true
    },
    press: (r) => {
      calls.push(['press', r])
      return true
    },
    turn: (s, d) => calls.push(['turn', s, d]),
  }
  const navigator = {
    requestMIDIAccess: async (opts) => {
      requests.push(opts)
      return ports
    },
  }
  const env = { playing: true }
  const options = {
    engine,
    getParts: () => parts,
    isPlaying: () => env.playing,
    changed: (...args) => events.push(args),
    notify: (msg) => messages.push(msg),
    onMap: (rows) => saves.push(rows),
    navigator,
  }
  return {
    m: createMidi(options),
    ports,
    add,
    env,
    engine,
    options,
    parts,
    calls,
    messages,
    requests,
    saves,
    events,
    sources,
    input: sources[0],
  }
}
test('no permission prompt on startup or restore, and no output ports', async () => {
  const { m, requests, input, calls } = setup()
  m.load([])
  assert.equal(m.connected, false)
  assert.deepEqual(requests, [])
  assert.equal(m.supported, true)
  assert.throws(() => m.learn('start'), /Connect/)
  await Promise.all([m.connect(), m.connect()])
  assert.deepEqual(requests, [{ sysex: false }])
  assert.equal(m.portId, input.id)
  m.assign('start', { type: 'note', channel: 1, number: 27 })
  m.disconnect()
  input.sendToApp(144, 27, 127)
  assert.deepEqual(calls, [])
  assert.equal(m.connected, false)
})
test('failed permission, unsupported browser and canceled connection are recoverable', async () => {
  const { options, ports } = setup()
  await assert.rejects(createMidi({ ...options, navigator: {} }).connect(), /unavailable/)
  const denied = createMidi({
    ...options,
    navigator: { requestMIDIAccess: () => Promise.reject({ name: 'NotAllowedError' }) },
  })
  await assert.rejects(denied.connect(), /declined/)
  assert.equal(denied.connecting, false)
  let complete
  const delayed = createMidi({
    ...options,
    navigator: { requestMIDIAccess: () => new Promise((resolve) => (complete = resolve)) },
  })
  const pending = delayed.connect()
  delayed.disconnect()
  complete(ports)
  await pending
  assert.equal(delayed.connected, false)
})
test('rejects unsupported bytes, system events, channel modes and untrusted profiles', () => {
  const { m } = setup()
  for (const bytes of [
    null,
    [],
    [0x90, 48],
    [0xb0, 120, 1],
    [0xa0, 12, 13],
    [0xf0, 45, 0xf7],
    [0xf8],
    [0xe2, 128, 1],
    [0x90, 0, -1],
    [0xc0, 1, 0],
  ])
    assert.equal(decodeMidi(bytes), null)
  assert.deepEqual(decodeMidi([0xef, 0, 64]), { type: 'bend', channel: 16, number: 0, value: 8192 })
  assert.equal(decodeMidi([0x82, 45, 120]).value, 0)
  assert.equal(decodeMidi([0x91, 45, 0]).value, 0)
  const good = { type: 'cc', channel: 16, number: 0 }
  m.assign('level', good)
  const old = m.save()
  for (const bad of [
    { id: 'missing' },
    { channel: 17 },
    { type: 'mystery' },
    { mode: 'script' },
    { invert: 'yes' },
    { number: -1 },
    { pickup: [] },
    { sensitivity: Infinity },
  ]) {
    assert.throws(() => m.load([{ ...old[0], ...bad }]))
    assert.deepEqual(m.save(), old)
  }
  assert.throws(() => m.load([...old, ...old]), /twice/)
  assert.throws(() => m.assign('screen', good))
  assert.throws(() => m.assign('blank', good))
  assert.throws(() => m.assign('level', { ...good, type: 'note' }))
  assert.throws(() => m.assign('level', { ...good, mode: 'cc14', number: 32 }))
  old[0].number = 30
  assert.equal(m.binding('level').number, 0)
})
test('learn suppresses the teaching gesture, ignores releases and routes only in Play', async () => {
  const { m, input, calls, events, env, saves, engine, parts } = setup()
  await m.connect()
  m.learn('start')
  input.sendToApp(0x83, 30, 8)
  input.sendToApp(0xe3, 3, 1)
  assert.equal(m.listening, 'start')
  input.sendToApp(0x93, 30, 100)
  assert.equal(m.describe('start'), 'Ch 4 · Note 30')
  assert.equal(m.listening, null)
  assert.equal(saves.length, 1)
  input.sendToApp(0x93, 30, 127)
  input.sendToApp(0x93, 30, 0)
  input.sendToApp(0x92, 30, 127)
  assert.equal(calls.length, 0)
  env.playing = false
  input.sendToApp(0x93, 30, 127)
  assert.equal(calls.length, 0)
  env.playing = true
  input.sendToApp(0x93, 30, 1)
  input.sendToApp(0x93, 30, 127)
  input.sendToApp(0x83, 30, 12)
  assert.deepEqual(calls, [['press', 'deck_left.start_stop']])
  assert.deepEqual(events, [['start', 'deck_left.start_stop']])
  engine.banks.L = 'C'
  input.sendToApp(0x93, 30, 100)
  assert.deepEqual(calls.at(-1), ['press', 'deck_c.start_stop'])
  parts[0].role = 'mixer.fader_ch1'
  input.sendToApp(0x93, 30, 120)
  assert.equal(calls.length, 2)
})
test('one selected input, no automatic reattachment after hot unplug', async () => {
  const {
    m,
    ports,
    sources: [a, b],
    calls,
    add,
  } = setup(2)
  await m.connect()
  assert.equal(m.portId, '')
  m.selectPort(a.id)
  m.assign('start', { type: 'note', number: 3, channel: 1 })
  b.sendToApp(0x90, 3, 9)
  assert.equal(calls.length, 0)
  m.selectPort(b.id)
  a.sendToApp(0x90, 3, 9)
  b.sendToApp(0x90, 3, 9)
  assert.equal(calls.length, 1)
  m.learn('level')
  b.state = 'disconnected'
  ports.dispatchEvent(new Event('statechange'))
  assert.equal(m.listening, null)
  assert.equal(m.portId, '')
  assert.equal(m.ports().length, 1)
  const c = add(b.id)
  c.sendToApp(0x90, 3, 9)
  assert.equal(calls.length, 1)
  m.selectPort(c.id)
  c.sendToApp(0x90, 3, 9)
  assert.equal(calls.length, 2)
})
test('absolute, reversed, pickup, relative and paired CC use the same engine values', async () => {
  const { m, input, calls, engine } = setup()
  await m.connect()
  m.learn('level')
  const cc = (v) => input.sendToApp(0xb1, 4, v)
  cc(12)
  assert.equal(calls.length, 0)
  for (const [raw, value] of [
    [0, 0],
    [64, 0.5],
    [127, 1],
  ]) {
    cc(raw)
    assert.deepEqual(calls.at(-1), ['set', 'mixer.main_level', value])
  }
  m.configure('level', { invert: true })
  cc(127)
  assert.equal(calls.at(-1)[2], 0)
  m.configure('level', { invert: false, pickup: true })
  const n = calls.length
  cc(93)
  cc(9)
  assert.equal(calls.length, n)
  cc(0)
  assert.equal(calls.length, n + 1)
  cc(110)
  engine.set('mixer.main_level', 0.5)
  cc(120)
  assert.equal(calls.at(-1)[2], 0.5)
  cc(40)
  assert.ok(calls.at(-1)[2] < 0.5)
  m.assign('fader', { type: 'cc', channel: 2, number: 36 })
  assert.deepEqual(m.configure('level', { mode: 'cc14', pickup: false }), ['fader'])
  assert.equal(m.describe('level'), 'Ch 2 · CC 4 + 36')
  cc(64)
  input.sendToApp(0xb1, 36, 0)
  assert.equal(calls.at(-1)[2], 0.5)
  input.sendToApp(0xb1, 36, 1)
  assert.ok(calls.at(-1)[2] > 0.5 && calls.at(-1)[2] < 0.501)
  m.configure('level', { mode: 'relative', sensitivity: 2 })
  const start = calls.at(-1)[2]
  cc(1)
  assert.equal(calls.at(-1)[2], start + 2 / 127)
  cc(127)
  assert.ok(Math.abs(start - calls.at(-1)[2]) < 1e-10)
})
test('jog supports signed, offset and sign-magnitude relative encoders on switched decks', async () => {
  const { m, input, engine, calls } = setup()
  await m.connect()
  m.learn('jog')
  input.sendToApp(0x90, 30, 1)
  assert.equal(m.listening, 'jog')
  input.sendToApp(0xb0, 25, 1)
  engine.banks.R = 'D'
  for (const [mode, a, b] of [
    ['relative', 1, 127],
    ['offset', 65, 63],
    ['sign', 1, 65],
  ]) {
    m.configure('jog', { mode })
    input.sendToApp(0xb0, 25, a)
    input.sendToApp(0xb0, 25, b)
    assert.deepEqual(calls.slice(-2), [
      ['turn', 'D', Math.PI / 128],
      ['turn', 'D', -Math.PI / 128],
    ])
  }
})
test('MIDI routes into the application four-deck engine and saves no hardware trace', async () => {
  const { options, input } = setup()
  const engine = new DeckEngine(4)
  const midi = createMidi({ ...options, engine })
  await midi.connect()
  midi.assign('tempo', { type: 'bend', number: 0, channel: 1 })
  midi.assign('bank', { type: 'note', channel: 1, number: 22 })
  midi.assign('fader', { type: 'cc', channel: 3, number: 14 })
  const saved = midi.save()
  assert.ok(!JSON.stringify(saved).includes(input.name))
  midi.clearAll()
  assert.deepEqual(midi.save(), [])
  midi.load(JSON.parse(JSON.stringify(saved)))
  input.sendToApp(0x90, 22, 120)
  assert.equal(engine.banks.L, 'C')
  for (const [lsb, msb, value] of [
    [0, 0, 0],
    [0, 64, 0.5],
    [127, 127, 1],
  ]) {
    input.sendToApp(0xe0, lsb, msb)
    assert.equal(engine.value('deck_c.pitch_fader'), value)
  }
  assert.equal(engine.value('deck_left.pitch_fader'), 0.5)
  input.sendToApp(0xb2, 14, 0)
  assert.equal(engine.value('mixer.fader_ch1'), 0)
  assert.equal(messageLabel(midi.binding('tempo')), 'Ch 1 · Pitch bend')
  midi.clear('bank')
  assert.equal(midi.binding('bank'), null)
})
test('all presets expose only eligible live targets and survive mapping restore', () => {
  const db = indexCatalog(build())
  for (const d of db.devices.values()) {
    const c = compile(db, recipe(d.id))
    const midi = createMidi({ engine: {}, getParts: () => c.parts, navigator: {} })
    let i = 0
    for (const p of c.parts) {
      if (!controlKind(p)) continue
      assert.ok(Object.hasOwn(roles, p.role))
      assert.doesNotMatch(p.role, /\.screen$|\.pads$/)
      midi.assign(p.id, { type: 'cc', channel: 1 + Math.floor(i / 100), number: i % 100 })
      i++
    }
    const rows = midi.save()
    midi.load(rows)
    assert.equal(midi.save().length, i)
  }
})

test('MIDI paddles follow held hardware, release on disconnect and optionally latch', async () => {
  const { parts, options, input } = setup()
  parts.push({ id: 'paddle', role: 'mixer.fx_paddle_left' })
  const engine = new DeckEngine(4)
  const midi = createMidi({ ...options, engine })
  await midi.connect()
  midi.assign('paddle', { type: 'note', channel: 4, number: 81 })
  input.sendToApp(0x93, 81, 127)
  assert.deepEqual(engine.fxState().held, [true, false])
  input.sendToApp(0x83, 81, 0)
  assert.deepEqual(engine.fxState().held, [false, false])
  input.sendToApp(0x93, 81, 127)
  midi.disconnect()
  assert.equal(engine.lit('mixer.fx_paddle_left'), false)
  await midi.connect()
  midi.configure('paddle', { mode: 'button' })
  input.sendToApp(0x93, 81, 127)
  input.sendToApp(0x83, 81, 0)
  assert.equal(engine.lit('mixer.fx_paddle_left'), true)
  engine.resetFx()
})
