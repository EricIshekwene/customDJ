import assert from 'node:assert/strict'
import { reshell } from './reshell.js'
import test from 'node:test'
import { createCanvas } from '@napi-rs/canvas'
import { build } from '../catalog/build.mjs'
import { checkLayout } from '../catalog/fit.js'
import { DeckEngine } from '../web/audio.js'
import { instrument, drawInstrument } from '../web/instruments.js'
import { openings } from './plate.js'
import { compose, indexCatalog, recipe, validate, compile } from './project.js'

const db = indexCatalog(build())
const reopen = (design) => compile(db, validate(db, JSON.parse(JSON.stringify(design))))

const mixer = 'allen-heath-xone-px5'
test('PX5 preserves the independent A strip, four 60 mm channels, 45 mm crossfader and 48 rear components', () => {
  const panel = reopen(recipe(mixer))
  assert.deepEqual([panel.width, panel.depth, panel.height], [320, 358, 92])
  assert.equal(panel.parts.length, 142)
  assert.deepEqual(reshell(db,recipe(mixer)).moved, [])
  assert.equal(panel.parts.filter(p => p.face === 'rear').length, 48)
  assert.deepEqual(panel.parts.filter(p => p.axis).map(p => p.travel), [60,60,60,60,45])
  assert.ok(checkLayout(panel).ok)
})

test('PX5 routes the four program strips separately from A and preserves the shared filter bus', () => {
  const player = side => ({ device: 'cdj-3000', section: 'Whole panel', side })
  const panel = reopen(compose(db, [player('L'), {device:mixer, section:'Whole panel'}, player('R')]))
  const roles = new Map(panel.parts.filter(p => p.src.device === mixer).map(p => [p.src.id,p.role]))
  assert.equal(roles.size, 94)
  for(let i=1; i<=4; i++){
    for(const key of ['cue_ch'+i,'fader_ch'+i,'xf_assign_ch'+i,'ch'+i+'_mid']){
      const role = 'mixer.'+key
      assert.equal(roles.get(role), role)
    }
  }
  for(const id of ['aux.pfl','aux.level','vcf.freq','fx.assign']){
    assert.ok(roles.has(id) && !roles.get(id))
  }
  assert.equal(roles.get('mixer.fx_screen'), 'mixer.screen')
  for(const key of ['beat_left','beat_right','fx_beat','fx_depth','fx_on','fx_rotary']){
    assert.equal(roles.get('mixer.'+key), 'mixer.'+key)
  }
  assert.equal(openings(panel).skipped.length, 0)
  assert.ok(checkLayout(panel).ok)
})

test('PX5 OLED reads the current engine effect, beat, on state and BPM', () => {
  const src = { device: mixer, id: 'mixer.fx_screen' }
  const screen = instrument(src, 'mixer.screen')
  assert.deepEqual([screen.width, screen.depth], [19.81, 19.94])
  assert.equal(instrument(src, 'deck_left.screen'), undefined)
  const engine = new DeckEngine(4)
  const canvas = createCanvas(600, 604)
  const ctx = canvas.getContext('2d')
  const words = []
  const fill = ctx.fillText.bind(ctx)
  ctx.fillText = (...args) => { words.push(args[0]); fill(...args) }
  drawInstrument(canvas, screen, engine)
  assert.ok(words.includes('OFF'))
  const idle = canvas.toBuffer('image/png')
  words.length = 0
  engine.effects.selector('mixer.fx_rotary', 0.62)
  engine.effects.press('mixer.beat_right', engine.values)
  engine.effects.press('mixer.fx_on', engine.values)
  engine.effects.destination = 2
  drawInstrument(canvas, screen, engine)
  assert.ok(words.includes(engine.fxState().name.toUpperCase()))
  assert.ok(words.includes('ON'))
  assert.ok(words.includes(engine.fxState().beat))
  assert.ok(words.includes(engine.state('R').bpm.toFixed(1)))
  assert.notDeepEqual(idle, canvas.toBuffer('image/png'))
})
