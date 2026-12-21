import {inventory,inventoryRow,counts} from '../catalog/inventory.mjs'
import test from 'node:test'
import assert from 'node:assert/strict'
import { build } from './build.mjs'
import { checkLayout, checkSwap, clearance, footprint, nearestFree, replacePart } from './fit.js'
import { estimate, unitCost } from './price.js'
import { addPart, indexCatalog, compile, compose, editPart, recipe } from '../lab/project.js'

const data = build()
const db = indexCatalog(data)
const device = (id) => db.devices.get(id)
const performer = device('rane-performer')
const donor = (model, type) => device(model).parts.find((q) => q.type === type)
const mixed = () =>
  compose(
    db,
    ['cdj-3000', 'djm-s11', 'cdj-3000'].map((device, i) => ({
      device,
      section: 'Whole panel',
      side: i === 2 ? 'R' : 'L',
    })),
  )

test('all reviewed local devices and all templates survive normalization', () => {
  assert.deepEqual(data.counts, counts)
  assert.deepEqual(Object.fromEntries(data.devices.map(d=>[d.id,inventoryRow(d)])),inventory)
  for (const d of data.devices) {
    assert.ok(
      [d.width, d.depth, d.height, d.published.width, d.published.depth, d.published.height].every(
        (n) => n > 0,
      ),
      d.name,
    )
    assert.equal(new Set(d.parts.map((p) => p.template)).size, d.templateCount)
    assert.equal(new Set(d.parts.map((p) => p.id)).size, d.parts.length)
    assert.ok(checkLayout(compile(db, recipe(d.id))).ok, d.name)
    for (const p of d.parts) {
      assert.ok([p.x, p.y, p.z, p.w, p.d, p.h].every(Number.isFinite))
      assert.ok(p.w > 0 && p.d > 0 && p.name && p.style)
      assert.equal(p.device, d.id)
      assert.ok(p.face === 'top' ? p.z === 0 : p.z <= 0)
      if (p.axis) assert.ok(p.home >= 0 && p.home <= 1 && p.travel > 0)
    }
  }
  assert.ok(!/raw\/|https?:|\/Users\//.test(JSON.stringify(data)))
})
test('Rane Four benchmark and independent V2 coordinates are distinct', () => {
  const parts = device('rane-four').parts
  assert.deepEqual(
    ['top', 'front', 'rear'].map((face) => parts.filter((p) => p.face === face).length),
    [153, 14, 20],
  )
  const jogs = parts.filter((p) => p.type === 'jog_wheel')
  assert.equal(jogs.length, 2)
  assert.ok(jogs.every((p) => Math.abs(p.w - 215.9) < 0.6))
  const p = performer.byId.get('mixer.fader_ch1')
  assert.deepEqual(
    [p.w, p.d, p.h, p.y, p.sourceY, p.home],
    [20.059, 11.789, 14.5, 291.336, 271.246, 0.0536],
  )
  for (const channel of [1, 2, 3, 4]) {
    const fader = performer.byId.get('mixer.fader_ch' + channel)
    assert.ok(Math.abs((fader.home - 0.5) * fader.travel - (channel < 3 ? -20 : 20)) < 0.1)
  }
  assert.equal(performer.byId.get('mixer.ch1_high').w, 17.298)
  assert.equal(performer.byId.get('rear.main_xlr_l').x, 426.228)
  assert.deepEqual([performer.width, performer.depth, performer.height], [783.3, 376.9, 90.5])
})
test('swap checks type, mounting face, axis and movement envelope', () => {
  const target = performer.byId.get('deck_left.pitch_fader')
  const match = donor('ddj-flx4', 'pitch_fader')
  const good = checkSwap(performer, target.id, match)
  assert.ok(good.ok)
  assert.ok(good.issues.some((i) => i.code === 'slot'))
  assert.equal(good.part.src.id, match.id)
  assert.equal(good.part.id, target.id)
  assert.equal(good.part.x, target.x)
  assert.equal(replacePart({ ...target, role: 'speed' }, match).role, 'speed')
  for (const [p, code] of [
    [{ ...match, face: 'front' }, 'face'],
    [donor('ddj-rev7', 'pitch_fader'), 'axis'],
    [donor('ddj-flx4', 'knob'), 'type'],
    [{ ...match, travel: 490 }, 'bounds'],
  ]) {
    const result = checkSwap(performer, target.id, p)
    assert.ok(!result.ok && result.issues.some((i) => i.code === code))
  }
  assert.equal(checkSwap(performer, 'missing', match).ok, false)
})
test('composed stock pairs retain offsets but new overlaps fail', () => {
  const c = mixed(),
    b = compile(db, c)
  assert.equal(b.parts.length, 205)
  assert.ok(checkLayout(b).ok)
  const a = b.parts[0],
    other = b.parts.at(-1)
  editPart(c, a.id, { x: other.x, y: other.y })
  const result = checkLayout(compile(db, c))
  assert.ok(!result.ok && result.issues.some((i) => i.code === 'collision' && i.ids.includes(a.id)))
})
test('round parts clear corners even inside the rectangular bounding box', () => {
  const disc = { x: 0, y: 0, w: 20, d: 20, r: 10 }
  assert.ok(clearance(disc, { x: 10, y: 10, w: 2, d: 2, r: 0 }) > 0)
  assert.ok(clearance(disc, { ...disc, x: 19 }) < 0)
  assert.equal(clearance(disc, { ...disc, x: 20 }), 0)
  assert.ok(clearance(disc, { x: 10, y: 0, w: 2, d: 2, r: 0 }) < 0)
})
test('the free-position search avoids neighbors and swept fader travel', () => {
  const fader = { ...donor('rane-four', 'channel_fader'), x: 80, y: 80 }
  const custom = { width: 160, depth: 160, height: 30, parts: [fader] }
  const knob = { ...donor('ddj-flx4', 'knob'), id: 'proposed', x: 80, y: 103 }
  const result = checkLayout(custom, [fader, knob])
  assert.ok(result.issues.some((i) => i.code === 'collision' && i.message.includes('fader travel')))
  const proposed = nearestFree(custom, knob, 80, 103)
  assert.ok(proposed)
  assert.ok(clearance(footprint(fader), footprint({ ...knob, ...proposed })) >= 1 - 0.00001)
  assert.ok(checkLayout(custom, [fader, { ...knob, ...proposed }]).ok)
  assert.equal(nearestFree(custom, donor('rane-four', 'jog_wheel')), null)
})
test('same ID on different faces is invalid, distinct front and top IDs do not collide', () => {
  const p = donor('ddj-flx4', 'knob'),
    front = { ...p, face: 'front', z: -25 }
  assert.equal(checkLayout(performer, [p, front]).ok, false)
  assert.equal(
    checkLayout(performer, [
      { ...p, id: 'customTop' },
      { ...front, id: 'customFront' },
    ]).ok,
    true,
  )
})
test('small-batch estimate reconciles lines and exposes unpriced components', () => {
  for (const d of data.devices) {
    const e = estimate(d)
    assert.equal(e.currency, 'USD')
    assert.ok(e.low <= e.total && e.total <= e.high)
    assert.equal(Math.round(e.lines.reduce((n, row) => n + row.total, 0) * 100), e.total * 100)
    assert.ok(e.unpriced.every((id) => d.parts.some((p) => p.id === id)))
  }
  assert.ok(unitCost(donor('rane-performer', 'jog_wheel')) > unitCost(donor('rane-four', 'jog_wheel')))
  const c = recipe('custom'),
    base = estimate(compile(db, c))
  addPart(c, donor('rane-performer', 'jog_wheel'), 250, 160, 'deck_left.jog')
  const extra = estimate(compile(db, c))
  assert.ok(extra.total > base.total)
  assert.ok(estimate(device('cdj-3000')).unpriced.includes('rear.kensington'))
})

test('NS4FX slot calibration and original end-stop cap poses survive normalization', () => {
  const slots = device('ns4fx').parts.filter((p) => p.type === 'pitch_fader')
  assert.equal(slots.length, 2)
  for (const p of slots) {
    assert.equal(p.slotLength, 107.22)
    assert.equal(p.slotSource, 'photo')
    assert.equal(p.guideSlotLength, 95.39)
    assert.equal(p.travel, 100)
    assert.ok(p.slotLength - p.slotTolerance > p.travel)
  }
  for (const [id, n, offset] of [
    ['roland-dj-808', 5, -1.2],
    ['traktor-s4-mk3', 4, -1.05],
  ]) {
    const caps = device(id).parts.filter((p) => p.homeDelta)
    assert.equal(caps.length, n)
    for (const p of caps) {
      assert.equal(p.home, 0)
      assert.equal(p.homeDelta, offset)
      assert.equal(p.travel, 45)
      assert.ok(Math.abs(p.y - p.travel / 2 + p.homeDelta - p.sourceY) < 1e-4)
    }
  }
})

test('three tonearm dials use the rear elevation above the deck', () => {
  for (const [id, h, plinth, page] of [
    ['sl-1200mk7', 20.05, 15, 8],
    ['technics-sl-1200gr2', 20.05, 15.5, 11],
    ['audio-technica-at-lp140xp', 19.54, 14.44, 6],
  ]) {
    const p = donor(id, 'tonearm_dial')
    assert.deepEqual([p.h, p.plinth, p.elevationPage], [h, plinth, page])
    assert.equal(p.confidence.h, 'drw')
    assert.ok(!p.estimated.includes('h') && p.originalHeight < h)
  }
})

test('speed key caps and light positions agree with the corrected source survey', () => {
  for (const [id, depth] of [
    ['sl-1200mk7', 6],
    ['technics-sl-1200gr2', 6.1],
  ]) {
    const d = device(id)
    for (const [name, x, led] of [
      ['deck.speed_33', 70, 73],
      ['deck.speed_45', 95.3, 98.4],
    ]) {
      const p = d.byId.get(name)
      assert.deepEqual([p.x, p.w, p.d, p.led.x0], [x, 21.4, depth, led])
      assert.equal(p.confidence.pos, 'photo')
      assert.equal(p.confidence.tolerance.size, 0.7)
    }
  }
})

test('MK7 rear drawing measures the dial along X and retains photo Y', () => {
  const p = device('sl-1200mk7').byId.get('tonearm.anti_skating')
  assert.deepEqual([p.originalX, p.x, p.y], [420.4, 416.9, 92.9])
  assert.deepEqual([p.confidence.x, p.confidence.y], ['drw', 'photo'])
})

test('XDJ-AZ pad and transport heights follow the dimension drawing on both decks', () => {
  const d = device('xdj-az')
  const pads = d.parts.filter((p) => p.type === 'performance_pad')
  assert.equal(pads.length, 16)
  assert.ok(pads.every((p) => p.h === 2 && p.originalHeight === 3 && p.confidence.h === 'drw'))
  for (const k of ['left', 'right'])
    for (const key of ['cue', 'play']) {
      const p = d.byId.get('deck_' + k + '.' + key)
      assert.deepEqual([p.h, p.rimHeight, p.originalHeight, p.confidence.h], [1.5, 2, 4, 'drw'])
    }
})

test('stock connector recesses follow the source geometry and flatten on a custom wall', () => {
  const mounts = [
    ['cdj-3000', 'rear.link', 3],
    ['xdj-az', 'rear.ac_in', 4.7],
    ['xdj-rx3', 'rear.usb_b', 16],
    ['xdj-xz', 'rear.link_ch4', 16],
    ['prime-2', 'rear.usb_b', 10],
  ]
  for (const [id, key, recess] of mounts) {
    const donor = device(id).byId.get(key)
    const stock = compile(db, recipe(id))
    assert.equal(donor.y, recess)
    assert.equal(stock.parts.find((p) => p.id === key).y, recess)
    assert.equal(stock.parts.find((p) => p.id === 'rear.power').y, 0)
    const blank = recipe('custom')
    addPart(blank, donor, 330, donor.y, '', '', '', -41)
    const build = compile(db, blank)
    assert.equal(build.parts[0].y, 0)
    assert.equal(build.parts[0].z, -41)
    assert.ok(checkLayout(build).ok)
  }
})

test('turntable recesses and the media slots on both SC6000 faces retain their stock offsets', () => {
  const sockets = [
    ['technics-sl-1200gr2', 'rear.ac_in', 18],
    ['technics-sl-1200gr2', 'rear.phono_out_l', 3],
    ['plx-1000', 'rear.ac_in', 14],
    ['plx-crss12', 'rear.usb', 4],
    ['sc6000-prime', 'rear.ac_in', 75],
    ['sc6000-prime', 'front.usb_1', 441.15],
    ['sc6000-prime', 'front.sd', 441.15],
  ]
  for (const [model, key, depth] of sockets) {
    const source = device(model).byId.get(key)
    const stock = compile(db, recipe(model))
    assert.equal(source.y, depth)
    assert.equal(stock.parts.find((p) => p.id === key).y, depth)
    const blank = recipe('custom')
    addPart(blank, source, 310, source.y, '', '', '', -35)
    const build = compile(db, blank)
    assert.equal(build.parts[0].y, source.face === 'front' ? build.depth : 0)
    assert.ok(checkLayout(build).ok)
  }
})

test('OPUS microphone crowns project 6.24 mm along the sloping front wing', () => {
  const board = device('opus-quad')
  const tips = [
    ['level', 196.085, 418.116],
    ['low', 225.618, 420.289],
    ['mid', 251.548, 422.196],
    ['hi', 277.478, 424.104],
  ]
  for (const [key, x, y] of tips) {
    const part = board.byId.get('front.mic2_' + key)
    const height = (y - part.y) * Math.cos(0.0735) - (x - part.x) * Math.sin(0.0735)
    assert.ok(Math.abs(height - part.h) < 0.01)
    assert.equal(part.confidence.h, 'drw')
    assert.equal(part.originalHeight, 14)
    assert.equal(part.estimated.includes('h'), false)
  }
})
