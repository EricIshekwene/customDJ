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
const player = 'denon-dj-lc6000-prime'
const reload = design => compile(db, validate(db, JSON.parse(JSON.stringify(design))))

test('LC6000 preserves a single player assignment, capacitive wheel, keypad and four rear parts',()=>{
  const b = reload(recipe(player))
  assert.equal(b.kind,'player')
  assert.deepEqual([b.width,b.depth,b.height],[319.5,352.06,90.42])
  assert.equal(b.parts.length,43)
  assert.equal(b.parts.filter(p=>p.face==='rear').length,4)
  assert.ok(checkLayout(b).ok)
  assert.deepEqual(openings(b).skipped,[])
  const engine=new DeckEngine(4)
  for(const [key,role] of Object.entries({
    'screen_panel.browse':'load','deck.censor':'slip_reverse','deck.jog_feel':'jog_feel',
    'deck.pad_8':'pad_8','deck.play_pause':'start_stop','deck.track_skip_back':'track_search_back',
    'deck.auto_loop':'loop_on','deck.jog':'jog','screen_panel.needle':'needle_drop',
  }))assert.equal(b.parts.find(p=>p.id===key).role,'deck_left.'+role)
  assert.equal(b.parts.find(p=>p.id==='deck.tempo').travel,100)
  engine.destroy()
})

test('LC6000 needle drop seeks on the matching side and changes the stationary circular display',()=>{
  const panel=side=>({device:player,section:'Whole panel',side})
  const b=reload(compose(db,[panel('L'),{device:'djm-450',section:'Whole panel'},panel('R')]))
  assert.ok(checkLayout(b).ok)
  assert.deepEqual(openings(b).skipped,[])
  const wheels=b.parts.filter(p=>p.src.id==='deck.jog')
  const strips=b.parts.filter(p=>p.src.id==='screen_panel.needle')
  assert.deepEqual(wheels.map(p=>p.role),['deck_left.jog','deck_right.jog'])
  assert.deepEqual(strips.map(p=>p.role),['deck_left.needle_drop','deck_right.needle_drop'])
  const engine=new DeckEngine(4)
  const draw=i=>{
    const p=wheels[i], info=instrument(p.src,p.role)
    assert.equal(info.kind,'capacitive-jog')
    const c=createCanvas(360,360)
    drawInstrument(c,info,engine,i?'R':'L')
    return c.toBuffer('image/png')
  }
  const a=draw(0),d=draw(1)
  engine.press(strips[0].role,.37)
  assert.ok(Math.abs(engine.state('L').time-engine.state('L').duration*.37)<.01)
  assert.notDeepEqual(draw(0),a)
  assert.deepEqual(draw(1),d)
  engine.press(strips[1].role,1.1)
  assert.ok(Math.abs(engine.state('R').time-engine.state('R').duration)<.01)
  assert.equal(engine.press(strips[1].role,NaN),false)
  engine.destroy()
})
