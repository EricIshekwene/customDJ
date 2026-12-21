import test from 'node:test'
import assert from 'node:assert/strict'
import { createCanvas } from '@napi-rs/canvas'
import { build } from '../catalog/build.mjs'
import { checkLayout } from '../catalog/fit.js'
import { openings } from './plate.js'
import { recipe, compile, compose, validate, indexCatalog } from './project.js'
import { nxsJog, playerDisplay } from './waves.js'
import { DeckEngine } from '../web/audio.js'

const db = indexCatalog(build())
const player = 'cdj-2000nxs2'
const reload = design => compile(db, validate(db, JSON.parse(JSON.stringify(design))))

test('NXS2 exports a hood, optical drive, four hot cues and 100 mm pitch rail', () => {
  const b = reload(recipe(player))
  assert.deepEqual([b.width, b.depth, b.height], [320, 396.72, 87.22])
  assert.equal(b.parts.length, 71)
  assert.equal(b.parts.filter(p=>p.face==='rear').length, 8)
  assert.equal(b.parts.filter(p=>p.face==='front').length, 3)
  assert.ok(checkLayout(b).ok)
  assert.deepEqual(openings(b).skipped, [])
  for (const [key, role] of Object.entries({
    'hood.browse':'load', 'transport.direction':'slip_reverse', 'right.vinyl_speed':'brake',
    'right.tempo_reset':'tempo_reset', 'loop.beat4':'beat_loop_4', 'jog.wheel':'jog',
    'right.jog_adjust':'jog_feel', 'transport.search_back':'search_back',
    'transport.track_search_fwd':'track_search_fwd', 'hotcue.d':'pad_4', 'hood.quantize':'quantize'
  })) assert.equal(b.parts.find(p => p.id === key).role, 'deck_left.' + role)
  assert.equal(b.parts.find(p => p.id === 'right.tempo').travel, 100)
})

test('Twin NXS2 panels keep the waveform and recessed LED position display independent', () => {
  const panel = side => ({ device:player, section:'Whole panel', side })
  const b = reload(compose(db, [panel('L'), { device:'allen-heath-xone-23c', section:'Whole panel' }, panel('R')]))
  assert.ok(checkLayout(b).ok)
  assert.deepEqual(openings(b).skipped, [])
  const decks = b.parts.filter(p => p.src.device === player)
  assert.equal(decks.length, 120)
  const engine = new DeckEngine(2)
  try {
    for (const [id, control, paint] of [['hood.display','screen',playerDisplay], ['jog.wheel','jog',nxsJog]]) {
      const items = decks.filter(p=>p.src.id === id)
      assert.deepEqual(items.map(p=>p.role), ['deck_left.' + control, 'deck_right.' + control])
      const frame = side => {
        const c = createCanvas(360, control === 'screen' ? 202 : 360)
        paint(c, engine, side)
        return c.toBuffer('image/png')
      }
      engine.seek('L',0)
      const left = frame('L'), right = frame('R')
      engine.seek('L',4)
      assert.notDeepEqual(frame('L'),left)
      assert.deepEqual(frame('R'),right)
    }
  } finally {
    engine.destroy()
  }
})
