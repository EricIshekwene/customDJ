import test from 'node:test'
import assert from 'node:assert/strict'
import { createCanvas } from '@napi-rs/canvas'
import { build } from '../catalog/build.mjs'
import { mapping, indexCatalog } from '../lab/project.js'
import { DeckEngine } from '../web/audio.js'
import { instrument, drawInstrument } from '../web/instruments.js'

const catalog = indexCatalog(build())
const engine = new DeckEngine(4)
const devices = ['ddj-flx10', 'ddj-rev7', 'rane-seventy', 'plx-crss12', 'reloop-rp-8000-mk2']
const screens = devices.map((device) => {
  const d = catalog.devices.get(device)
  const p = d.parts.find((q) => q.type === 'display')
  return instrument(p, mapping(p, d))
})

function capture(screen, side = 'L') {
  const canvas = createCanvas(720, Math.round((720 * screen.depth) / screen.width))
  const c = canvas.getContext('2d'),
    text = [],
    fill = c.fillText.bind(c)
  c.fillText = (...args) => {
    text.push(args[0])
    fill(...args)
  }
  drawInstrument(canvas, screen, engine, side)
  return { text, png: canvas.toBuffer('image/png') }
}

test('specific readouts bind to physical display donors and yield on role changes', () => {
  assert.deepEqual(
    screens.map((s) => s.device),
    devices,
  )
  assert.equal(instrument({ device: devices[0], id: 'fx.display' }, 'deck_left.screen'), undefined)
  assert.equal(instrument({ device: devices[0], id: 'deck_left.jog' }, 'mixer.screen'), undefined)
})

test('FLX10 and REV7 read FX state and routed tempo', () => {
  for (const s of screens.slice(0, 2)) {
    const idle = capture(s)
    assert.deepEqual(idle.text, ['ECHO', 'MASTER', '1/2', 'BEAT', '124.0', 'BPM'])
    engine.effects.destination = 2
    const change = capture(s)
    assert.ok(change.text.includes('CH 2'))
    assert.ok(change.text.includes(engine.state('R').bpm.toFixed(1)))
    engine.effects.destination = 'Master'
  }
})

test('Seventy indicates software FX and responds to a live depth change', () => {
  const s = screens[2]
  const saved = capture(s)
  assert.ok(saved.text.includes('SW FX'))
  engine.values['mixer.fx_depth'] = 0.25
  const edit = capture(s)
  assert.ok(edit.text.includes('DEPTH 25%'))
  assert.notDeepEqual(saved.png, edit.png)
})

test('deck bank, key and physical pitch state affect vinyl readouts', () => {
  const plx = capture(screens[3], 'D')
  assert.ok(plx.text.includes('DECK 4'))
  assert.ok(plx.text.includes(engine.tracks.D.key))
  const lcd = capture(screens[4])
  engine.tracks.L.rate = 0.974
  assert.notDeepEqual(lcd.png, capture(screens[4]).png)
})
