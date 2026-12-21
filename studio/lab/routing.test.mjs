import test from 'node:test'
import assert from 'node:assert/strict'
import { build } from '../catalog/build.mjs'
import { DeckEngine } from '../web/audio.js'
import { createMidi } from '../live/midi.js'
import {
  addPart,
  bankRole,
  compile,
  compose,
  editPart,
  indexCatalog,
  mapping,
  recipe,
  ref,
  validate,
  validRoles,
} from './project.js'

const db = indexCatalog(build())
const stock = (device, id) => db.devices.get(device).byId.get(id)
const role = (device, id, side) => mapping(stock(device, id), db.devices.get(device), side)
const roundTrip = (c) => compile(db, validate(db, JSON.parse(JSON.stringify(c))))
test('stock channel numbers agree with independent printed control names', () => {
  let labels = 0
  for (const d of db.devices.values()) {
    for (const p of compile(db, recipe(d.id)).parts) {
      const routed = /^mixer\.(?:cue_|fader_|fx_assign_)?ch([1-4])/.exec(p.role)?.[1]
      if (!routed) continue
      const label = /\b(?:Channel|CH|Deck)\s*([1-4])\b/i.exec(p.name)?.[1]
      if (!label) continue
      assert.equal(routed, label, d.id + ' / ' + p.name)
      labels++
    }
  }
  assert.ok(labels > 380, 'Only ' + labels + ' channel numbers checked')
})
test('pre-fader cue and transport cue use different paths including banked switches', () => {
  for (const [d, id, n] of [
    ['djcontrol-inpulse-200-mk2', 'mixer.pfl_1', 1],
    ['reloop-mixon-8-pro', 'mixer.pfl_4', 4],
    ['reloop-mixtour-pro', 'fx_right.cfx', 2],
    ['rane-seventy-two-mkii', 'deck1.cue', 1],
    ['rane-seventy-two-mkii', 'deck2.cue', 2],
  ]) {
    assert.equal(role(d, id), 'mixer.cue_ch' + n)
  }
  assert.equal(
    bankRole(role('reloop-mixtour-pro', 'fx_right.cfx'), { L: 'C', R: 'D', linkMixer: true }),
    'mixer.cue_ch4',
  )
  assert.equal(role('rane-seventy-two-mkii', 'session_in.cue'), '')
  assert.equal(role('prime-go-plus', 'deck1.cue'), 'deck_left.cue')
  assert.equal(role('xone-96', 'monitor.level'), 'mixer.cue_level')
  assert.equal(role('xone-96', 'phones2.level'), '')
  for (const [d, id] of [
    ['ddj-flx2', 'left.master_level'],
    ['mixtrack-pro-fx', 'deck_right.master_gain'],
    ['reloop-mixon-8-pro', 'mixer.volume'],
    ['reloop-ready', 'right.master_vol'],
    ['reloop-buddy', 'right.master_vol'],
  ])
    assert.equal(role(d, id), 'mixer.main_level')
  assert.equal(role('mixtrack-pro-fx', 'deck_left.mic_gain'), '')
})
test('all pad positions bind to their intended source deck and cue number', () => {
  for (const d of db.devices.values()) {
    for (const p of d.parts.filter((p) => p.type === 'performance_pad')) {
      if (d.id === 'djs-1000') {
        assert.match(p.id, /^(pads|steps)\.([1-9]|1[0-6])$/)
        const [group, number] = p.id.split('.')
        const kind = group === 'pads' ? 'hit' : 'step'
        assert.equal(mapping(p, d), 'deck_left.sample_' + kind + '_' + number)
        assert.equal(mapping(p, d, 'R'), 'deck_right.sample_' + kind + '_' + number)
      } else assert.match(mapping(p, d), /^deck_(left|right)\.pad_[1-8]$/, d.id + ' ' + p.id)
    }
  }
  for (const [i, letter] of [...'abcdefgh'].entries()) {
    for (const wing of ['left', 'right'])
      assert.equal(
        role('omnis-duo', 'deck_' + wing + '.pad_' + letter),
        'deck_' + wing + '.pad_' + (i + 1),
      )
    const key = 'pads.pad' + (i + 1)
    assert.equal(
      role('reloop-mixtour-pro', key),
      'deck_' + (i % 2 ? 'right' : 'left') + '.pad_' + (Math.floor(i / 2) + 1),
    )
    assert.equal(role('reloop-mixtour-pro', key, 'C'), 'deck_c.pad_' + (i + 1))
  }
})
test('loop actions use push controls and leave pad mode and library encoders alone', () => {
  for (const [d, id] of [
    ['prime-4-plus', 'deck_left.auto_loop'],
    ['sc6000-prime', 'deck.auto_loop'],
    ['traktor-s4-mk3', 'deck_left.loop'],
    ['opus-quad', 'deck_left.beat_loop'],
    ['numark-scratch', 'channel_1.loop'],
    ['omnis-duo', 'beat_left.beat_loop'],
  ]) {
    assert.equal(role(d, id), 'deck_left.loop_on')
    assert.ok(validRoles(stock(d, id)).some(([r]) => r === 'deck_left.loop_on'))
  }
  assert.equal(role('sc6000-prime', 'deck.loop'), '')
  const p = stock('reloop-mixtour-pro', 'mixer.browse')
  assert.ok(!validRoles(p).some(([r]) => r === 'deck_left.loop_on'))
  assert.equal(role('djcontrol-inpulse-200-mk2', 'deck_left.half'), 'deck_left.loop_half')
  assert.equal(role('rane-system-one', 'deck_right.loop_in'), 'deck_right.loop_half')
  assert.equal(role('rane-system-one', 'deck_left.loop_out'), 'deck_left.loop_double')
  assert.equal(role('ddj-flx10', 'deck_right.four_beat'), 'deck_right.loop_on')
  assert.equal(role('prime-4-plus', 'deck_left.deck_lower'), 'bank.L.C')
  assert.equal(role('prime-4-plus', 'deck_right.deck_upper'), 'bank.R.R')
})
test('FX select follows the named processor and preserves independent signal paths', () => {
  assert.equal(role('rane-four', 'mixer.main_fx_3'), 'mixer.main_fx_3')
  assert.equal(role('rane-four', 'mixer.main_fx_4'), 'mixer.main_fx_11')
  assert.equal(role('rane-one', 'mixer.fx_1'), '')
  assert.equal(role('rane-one-mkii', 'mixer.fx_1'), 'mixer.main_fx_1')
  assert.equal(role('numark-scratch', 'fx.select_2'), '')
  assert.equal(role('numark-scratch', 'fx.select_3'), 'mixer.main_fx_8')
  assert.equal(role('ddj-rev7', 'mixer.fx_select_c_2'), 'mixer.main_fx_4')
  assert.equal(role('djm-a9', 'mic.fx_echo'), '')
  assert.equal(role('xdj-rx3', 'mixer.fx_level_depth'), 'mixer.fx_depth')
  assert.equal(role('xdj-xz', 'mixer.fx_on_off'), 'mixer.fx_on')
  assert.equal(role('rane-system-one', 'mixer.sweep_fx_1'), 'mixer.ch1_fx')
  assert.equal(role('prime-4-plus', 'mixer.ch3.sweep_fx'), 'mixer.ch3_fx')
  assert.equal(role('x1850-prime', 'ch3.sweep_fx'), '')
  assert.equal(role('rane-seventy', 'display'), 'mixer.screen')
})
test('custom section, individual control and replaced slot keep their own routing', () => {
  const c = compose(db, [{ device: 'sc6000-prime', section: 'Whole panel', side: 'D' }])
  let b = roundTrip(c)
  assert.equal(b.parts.find((p) => p.src.id === 'deck.auto_loop').role, 'deck_d.loop_on')
  assert.equal(b.parts.find((p) => p.src.id === 'deck.pitch_bend_down').role, 'deck_d.pitch_bend_minus')
  const donor = stock('omnis-duo', 'deck_left.pad_e')
  const uid = addPart(c, donor, 10, 10, 'deck_c.pad_2')
  editPart(c, uid, ref(stock('rane-four', 'deck_right.pad_8')))
  b = roundTrip(c)
  assert.equal(b.parts.find((p) => p.id === uid).role, 'deck_c.pad_2')
  const slot = recipe('omnis-duo')
  editPart(slot, 'deck_left.pad_a', ref(stock('rane-four', 'deck_right.pad_7')))
  assert.equal(roundTrip(slot).parts.find((p) => p.id === 'deck_left.pad_a').role, 'deck_left.pad_1')
})
test('MIDI bends release on disconnect and layer changes and accept earlier one-shot maps', async () => {
  const engine = new DeckEngine(4)
  const id = 'deck_left.pitch_bend_minus'
  const input = Object.assign(new EventTarget(), { id: 'local', state: 'connected' })
  const access = Object.assign(new EventTarget(), { inputs: new Map([[input.id, input]]) })
  const send = (bytes) =>
    input.dispatchEvent(Object.assign(new Event('midimessage'), { data: Uint8Array.from(bytes) }))
  const midi = createMidi({
    engine,
    navigator: { requestMIDIAccess: async () => access },
    getParts: () => [{ id, role: id }],
  })
  await midi.connect()
  midi.assign(id, { type: 'note', number: 44, channel: 1 })
  assert.equal(midi.binding(id).mode, 'hold')
  send([144, 44, 127])
  assert.equal(engine.state('L').rate, 0.96)
  engine.press('bank.L.C')
  send([128, 44, 0])
  assert.equal(engine.state('L').rate, 1)
  send([144, 44, 127])
  assert.equal(engine.state('C').rate, 0.96)
  midi.disconnect()
  assert.equal(engine.state('C').rate, 1)
  midi.load([{ id, type: 'note', number: 44, channel: 1, mode: 'button' }])
  assert.equal(midi.binding(id).mode, 'button')
})
test('FLX10 supports the physical deck selections, both layers and six named channel effects', () => {
  const hardware = roundTrip(recipe('ddj-flx10'))
  assert.equal(hardware.parts.filter((p) => p.face === 'top').length, 162)
  for (const [wing, key, layer] of [
    ['left', 'L', 'c'],
    ['right', 'R', 'd'],
  ]) {
    for (const id of [
      'loop_in',
      'loop_out',
      'slip',
      'slip_reverse',
      'tempo_reset',
      'quantize',
      'hot_cue',
      'page_back',
      'page_fwd',
      'call_back',
      'call_fwd',
      'jog_feel',
      'beat_jump_mode',
    ]) {
      const fn = 'deck_' + wing + '.' + id
      assert.equal(role('ddj-flx10', fn), fn)
      assert.equal(bankRole(fn, { [key]: layer.toUpperCase() }), 'deck_' + layer + '.' + id)
    }
    for (const id of ['drums', 'vocal', 'inst', 'key_sync', 'sampler_mode', 'pad_fx1'])
      assert.equal(role('ddj-flx10', 'deck_' + wing + '.' + id), '')
  }
  assert.equal(role('ddj-flx10', 'fx.beat_fx_select'), 'mixer.fx_rotary')
  assert.equal(role('ddj-flx10', 'fx.beat_fx_ch'), 'mixer.fx_route')
  for (const [label, n] of Object.entries({
    space: 5,
    decho: 6,
    crush: 7,
    pitch: 8,
    noise: 3,
    filter: 1,
  })) {
    assert.equal(role('ddj-flx10', 'mixer.scfx_' + label), 'mixer.chfx_sel_' + n)
  }
})
test('all crossfader assignments follow the printed channel and linked mixer bank', () => {
  const assignments = {}
  for (const d of db.devices.values())
    for (const p of d.parts) {
      if (!p.id.includes('xf_assign')) continue
      const ch = p.name.match(/(?:channel|ch|assign(?:ment)?)\s*([1-6])/i)?.[1]
      assert.ok(ch, p.id)
      const r = mapping(p, d)
      assignments[d.id]=(assignments[d.id]||0)+1
      if(+ch>4){assert.equal(r,'',p.id); continue}
      assert.equal(r, 'mixer.xf_assign_ch' + ch)
      assert.equal(
        bankRole(r, { linkMixer: true, L: 'C', R: 'D' }),
        'mixer.xf_assign_ch' + (+ch <= 2 ? +ch + 2 : ch),
      )
    }
  assert.deepEqual(assignments, {
    'allen-heath-xone-92-mk2':4, 'allen-heath-xone-px5':4, 'ddj-flx10':4, 'djm-900nxs2':4, 'djm-a7':4, 'djm-750mk2':4, 'djm-v10':6, 'djm-a9':4, 'prime-2':2, 'prime-4-plus':4, 'denon-dj-prime-4':4,
    'rane-four':4, 'rane-performer':4, 'reloop-mixon-8-pro':4, 'sc-live-4':4, 'x1850-prime':4, 'xdj-xz':4,
  })
})
