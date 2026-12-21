import test from 'node:test'
import assert from 'node:assert/strict'
import { createCanvas } from '@napi-rs/canvas'
import { build } from '../catalog/build.mjs'
import { checkLayout } from '../catalog/fit.js'
import { openings } from './plate.js'
import { recipe, compile, compose, validate, indexCatalog } from './project.js'
import { nxsJog } from './waves.js'
import { DeckEngine } from '../web/audio.js'
import { compactTouch } from '../web/compact-player.js'
import { instrument, drawInstrument } from '../web/instruments.js'

const db = indexCatalog(build())
const device = 'xdj-1000mk2'
const reload = design => compile(db, validate(db, JSON.parse(JSON.stringify(design))))

test('XDJ-1000MK2 preserves both display surfaces, eight rear items and a 100 mm pitch rail', () => {
  const b = reload(recipe(device))
  assert.deepEqual([b.width, b.depth, b.height], [305, 361.1, 87.48])
  assert.equal(b.parts.length, 35)
  assert.equal(b.parts.filter(p => p.face === 'rear').length, 8)
  assert.ok(checkLayout(b).ok)
  assert.deepEqual(openings(b).skipped, [])
  for (const [key, role] of Object.entries({
    'transport.direction':'slip_reverse', 'right.vinyl_speed':'brake',
    'jog.wheel':'jog', 'transport.search_back':'search_back',
    'transport.track_search_fwd':'track_search_fwd', 'hood.quantize':'quantize',
    'hood.display':'screen', 'right.tempo':'pitch_fader',
  })) assert.equal(b.parts.find(p => p.id === key).role, 'deck_left.' + role)
  assert.equal(b.parts.find(p => p.id === 'right.tempo').travel, 100)
})

test('A right-hand XDJ overview seek repaints only its own touch panel and jog', () => {
  const panel = side => ({ device, section:'Whole panel', side })
  const b = reload(compose(db, [panel('L'), { device:'djm-750mk2', section:'Whole panel' }, panel('R')]))
  assert.ok(checkLayout(b).ok)
  assert.deepEqual(openings(b).skipped, [])
  const decks = b.parts.filter(p => p.src.device === device)
  assert.equal(decks.length, 54)
  const engine = new DeckEngine(2)
  try {
    for (const [id, control] of [['hood.display','screen'], ['jog.wheel','jog']]) {
      const items = decks.filter(p => p.src.id === id)
      assert.deepEqual(items.map(p => p.role), ['deck_left.' + control, 'deck_right.' + control])
      const frame = side => {
        const c = createCanvas(360, control === 'screen' ? 202 : 360)
        if (control === 'screen') {
          const p = items[side === 'L' ? 0 : 1]
          const screen = instrument(p.src, p.role)
          assert.equal(screen.kind, 'compact')
          drawInstrument(c, screen, engine, side)
        } else nxsJog(c, engine, side)
        return c.toBuffer('image/png')
      }
      engine.seek('R',0)
      const left = frame('L'), right = frame('R')
      assert.ok(compactTouch(engine, 'R', .41, .91))
      assert.ok(engine.state('R').time > 0)
      assert.ok(frame('L').equals(left))
      assert.ok(!frame('R').equals(right))
    }
  } finally {
    engine.destroy()
  }
})
