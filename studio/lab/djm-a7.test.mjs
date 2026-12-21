import test from 'node:test'
import assert from 'node:assert/strict'
import {createCanvas} from '@napi-rs/canvas'
import {build} from '../catalog/build.mjs'
import {checkLayout} from '../catalog/fit.js'
import {openings} from './plate.js'
import {recipe, compile, compose, validate, indexCatalog} from './project.js'
import {instrument, drawInstrument} from '../web/instruments.js'
import {DeckEngine} from '../web/audio.js'

const db = indexCatalog(build())
const mixer = 'djm-a7'
const reload = design => compile(db, validate(db, JSON.parse(JSON.stringify(design))))

test('DJM-A7 keeps independent pairs of phono and line inputs and the original fader throws', () => {
  const board = reload(recipe(mixer))
  assert.deepEqual([board.width, board.depth, board.height], [331, 373.9, 87.5])
  assert.equal(board.parts.length, 116)
  assert.equal(board.parts.filter(p => p.face === 'rear' && p.style.startsWith('rca')).length, 18)
  assert.equal(board.parts.filter(p => p.face === 'front').length, 1)
  assert.deepEqual(board.parts.filter(p => p.axis).map(p => p.travel), [44, 44, 44, 44, 44])
  assert.ok(checkLayout(board).ok)
})

test('DJM-A7 keeps its live FX readout between two independent CDJ decks', () => {
  const player = side => ({device:'cdj-3000', section:'Whole panel', side})
  const b = reload(compose(db, [player('L'), {device:mixer, section:'Whole panel'}, player('R')]))
  const parts = new Map(b.parts.filter(p => p.src.device === mixer).map(p => [p.src.id, p]))
  assert.equal(parts.size, 86)
  assert.equal(parts.get('scfx.parameter').role, '')
  assert.equal(parts.get('fx.delay').role, '')
  assert.ok(checkLayout(b).ok)
  assert.deepEqual(openings(b).skipped, [])
  const input = parts.get('mixer.fx_depth')
  const lcd = parts.get('mixer.fx_display')
  const screen = instrument(lcd.src, lcd.role)
  assert.equal(screen.kind, 'fx')
  assert.equal(input.role, 'mixer.fx_depth')
  const engine = new DeckEngine(2)
  const canvas = createCanvas(720, Math.round(720 * screen.depth / screen.width))
  const draw = () => {
    drawInstrument(canvas, screen, engine)
    return canvas.toBuffer('image/png')
  }
  const start = draw()
  engine.set(input.role, .89)
  const wet = draw()
  assert.notDeepEqual(wet, start)
  engine.press(parts.get('mixer.beat_right').role)
  assert.notDeepEqual(draw(), wet)
  engine.destroy()
})
