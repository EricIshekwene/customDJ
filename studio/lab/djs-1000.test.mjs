import test from 'node:test'
import assert from 'node:assert/strict'
import { createCanvas } from '@napi-rs/canvas'
import { build } from '../catalog/build.mjs'
import { checkLayout } from '../catalog/fit.js'
import { openings } from './plate.js'
import { recipe, compile, compose, validate, indexCatalog } from './project.js'
import { reshell } from './reshell.js'
import { DeckEngine } from '../web/audio.js'
import { sampleTouch } from '../web/sampler.js'
import { instrument, drawInstrument } from '../web/instruments.js'
import { TestContext } from '../tests/audio-clock.mjs'

const db = indexCatalog(build())
const device = 'djs-1000'
const reload = design => compile(db, validate(db, JSON.parse(JSON.stringify(design))))

test('The sampler preserves each matrix position and both connector levels when recased', () => {
  const b = reload(recipe(device))
  assert.deepEqual([b.width, b.depth, b.height], [320,399,87.49])
  assert.equal(b.parts.length,103)
  assert.equal(b.parts.filter(p=>p.face==='rear').length,13)
  assert.equal(b.parts.filter(p=>p.face==='front').length,3)
  const part=id=>b.parts.find(p=>p.id===id)
  for(let n=1;n<=16;n++){
    assert.equal(part('pads.'+n).role,'deck_left.sample_hit_'+n)
    assert.equal(part('steps.'+n).role,'deck_left.sample_step_'+n)
  }
  assert.equal(part('tempo.fader').travel,100)
  assert.ok(checkLayout(b).ok)
  assert.deepEqual(openings(b).skipped,[])
  const {moved,missing,wallCount}=reshell(db,recipe(device))
  assert.deepEqual(moved,[])
  assert.deepEqual(missing,[])
  assert.equal(wallCount,16)
})

test('Touch grid, slice and 16th-note keys follow the right deck, preserving the left one',()=>{
  const panel=side=>({device,section:'Whole panel',side})
  const b=reload(compose(db,[panel('L'),{device:'djm-750mk2',section:'Whole panel'},panel('R')]))
  assert.ok(checkLayout(b).ok)
  const part=id=>b.parts.find(p=>p.src.device===device&&p.src.id===id&&p.role.startsWith('deck_right.'))
  const ctx=new TestContext()
  const engine=new DeckEngine(2,()=>ctx)
  try{
    const p=part('hood.display')
    const screen=instrument(p.src,p.role)
    const frame=side=>{
      const c=createCanvas(400,221)
      drawInstrument(c,screen,engine,side)
      return c.toBuffer('image/png')
    }
    const left=frame('L'),right=frame('R')
    assert.equal(screen.kind,'sampler')
    assert.equal(sampleTouch(engine,'R',.01,.03),false)
    assert.ok(sampleTouch(engine,'R',.85,.18))
    assert.ok(engine.lit(part('pads.16').role))
    assert.ok(!frame('R').equals(right))
    assert.ok(frame('L').equals(left))
    assert.ok(engine.press(part('steps.1').role))
    assert.ok(engine.lit(part('steps.1').role))
    assert.ok(engine.press(part('transport.play').role))
    const t=engine.tracks.R
    assert.notEqual(t.src.buffer,t.buffer)
    assert.ok(t.src.loop)
    const phrase=t.src.buffer
    const a=phrase.getChannelData(0)
    assert.ok(a.some(x=>x!==0))
    assert.ok(a.slice(Math.ceil(a.length/16)).every(x=>x===0))
    ctx.currentTime=phrase.duration*3.16
    assert.ok(engine.state('R').playing)
    assert.ok(engine.press(part('transport.rec').role))
    assert.ok(engine.press(part('pads.4').role))
    assert.ok(engine.lit(part('steps.3').role))
    assert.notEqual(t.src.buffer,phrase)
    assert.ok(engine.press(part('mode.mute').role))
    assert.equal(t.src.buffer,t.buffer)
    assert.ok(engine.press(part('transport.stop').role))
    assert.equal(engine.state('R').time,0)
    assert.equal(engine.state('R').playing,false)
    assert.ok(frame('L').equals(left))
  }finally{engine.destroy()}
})
