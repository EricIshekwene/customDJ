import test from 'node:test'
import assert from 'node:assert/strict'
import {createCanvas} from '@napi-rs/canvas'
import {build} from '../catalog/build.mjs'
import {checkLayout} from '../catalog/fit.js'
import {openings} from './plate.js'
import {recipe, compile, compose, validate, indexCatalog} from './project.js'
import {instrument, drawInstrument} from '../web/instruments.js'
import {DeckEngine} from '../web/audio.js'

import {bridgePlan} from './euphonia.js'

const db = indexCatalog(build())
const mixer = 'alphatheta-euphonia'
const reload = design => compile(db, validate(db, JSON.parse(JSON.stringify(design))))

test('Euphonia keeps four rotary faders and its 41 rear components', () => {
  const b = reload(recipe(mixer))
  assert.deepEqual([b.width,b.depth,b.height], [429.2,320.5,87.5])
  assert.equal(b.parts.length,110)
  assert.equal(b.parts.filter(p => p.face === 'rear').length,41)
  assert.equal(b.parts.filter(p => p.axis).length,0)
  assert.ok(checkLayout(b).ok)
  for(let i=1;i<=4;i++) {
    const id = 'mixer.fader_ch' + i
    const knob = b.parts.find(p => p.id===id)
    assert.equal(knob.type,'knob')
    assert.equal(knob.role,id)
    assert.equal(knob.style,'bronze')
  }
})

test('Editing an Euphonia input retains the raised bridge unless the edit crosses into it', () => {
  const c = recipe(mixer)
  c.edits['mixer.fader_ch1'] = {x:99}
  const first = reload(c)
  const screen = first.parts.find(p => p.id==='mixer.fx_meter')
  assert.ok(first.rebuilt && bridgePlan(first).preserve(screen))
  c.edits['mixer.fader_ch1'] = {y:132}
  assert.equal(bridgePlan(reload(c)).preserve(screen),false)
  c.edits['mixer.fader_ch1'] = {x:99}
  c.edits['iso.low'] = {removed:true}
  assert.equal(bridgePlan(reload(c)).preserve(screen),false)
})

test('A hybrid Euphonia meter follows all four input levels and the stereo master peaks', () => {
  const player = side => ({device:'cdj-3000', section:'Whole panel', side})
  const b = reload(compose(db, [player('L'), {device:mixer, section:'Whole panel'}, player('R')]))
  assert.equal(b.parts.filter(p => p.src.device === mixer).length,69)
  assert.ok(checkLayout(b).ok)
  assert.deepEqual(openings(b).skipped,[])
  const lcd = b.parts.find(p => p.src.id==='mixer.fx_meter')
  const screen = instrument(lcd.src,lcd.role)
  assert.equal(screen.device,mixer)
  const engine = new DeckEngine(4)
  const canvas = createCanvas(720,Math.round(720*screen.depth/screen.width))
  const draw = () => {
    drawInstrument(canvas,screen,engine)
    return canvas.toBuffer('image/png')
  }
  const start = draw()
  const values = engine.monitorMeters()
  engine.monitorMeters = () => values
  assert.equal(values.channels.length,4)
  assert.equal(values.main.length,2)
  for (const q of values.channels) {
    q.level = .39
    assert.notDeepEqual(draw(),start)
    q.level = 0
  }
  for (const q of values.main) {
    q.peak = -5
    assert.notDeepEqual(draw(),start)
    q.peak = -Infinity
  }
  assert.deepEqual(draw(),start)
  engine.destroy()
})
