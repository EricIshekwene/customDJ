import {compactTouch} from '../web/compact-player.js'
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
const player = 'xdj-700'
const reload = design => compile(db, validate(db, JSON.parse(JSON.stringify(design))))

test('XDJ-700 has one compact deck and seven fittings in the back', () => {
  const b = reload(recipe(player))
  assert.deepEqual([b.width,b.depth,b.height], [238,303.99,87.42])
  assert.equal(b.parts.length,29)
  assert.equal(b.parts.filter(p=>p.face==='rear').length,7)
  assert.equal(b.parts.filter(p=>p.face==='front').length,0)
  assert.ok(checkLayout(b).ok)
  assert.deepEqual(openings(b).skipped,[])
  for(const [key,role] of Object.entries({
    'loop.in':'loop_in','loop.out':'loop_out','loop.reloop':'loop_on',
    'transport.cue':'cue', 'transport.play':'start_stop', 'right.tempo_range':'range', 'jog.wheel':'jog',
  }))assert.equal(b.parts.find(p=>p.id===key).role,'deck_left.'+role)
  assert.equal(b.parts.find(p=>p.id==='right.tempo').travel,100)
})

test('XDJ-700 surround panels route the two waveforms independently after a round trip', () => {
  const panel = side => ({device:player,section:'Whole panel',side})
  const b=reload(compose(db,[panel('L'),{device:'djm-450',section:'Whole panel'},panel('R')]))
  assert.ok(checkLayout(b).ok)
  assert.deepEqual(openings(b).skipped,[])
  const decks=b.parts.filter(p=>p.src.device===player)
  assert.equal(decks.length,44)
  const screens=decks.filter(p=>p.src.id==='hood.display')
  assert.deepEqual(screens.map(p=>p.role),['deck_left.screen','deck_right.screen'])
  const engine=new DeckEngine(4)
  const draw = i => {
    const p=screens[i]
    const info=instrument(p.src,p.role)
    const c=createCanvas(720,Math.round(720*info.depth/info.width))
    drawInstrument(c,info,engine,i?'R':'L')
    return c.toBuffer('image/png')
  }
  const left=draw(0),right=draw(1)
  assert.notDeepEqual(left,right)
  engine.seek('L',4)
  assert.notDeepEqual(draw(0),left)
  assert.deepEqual(draw(1),right)
  engine.destroy()
})

test('Compact touch controls target the assigned deck and both waveforms accept gestures',()=>{
  const engine=new DeckEngine(4)
  const touch=(x,y)=>compactTouch(engine,'R',x/800,y/430)
  const state=()=>engine.state('R')
  assert.equal(touch(12,59),false)
  assert.ok(touch(400,390))
  const center=state().duration/2
  assert.ok(Math.abs(state().time-center)<.01)
  assert.ok(touch(125+575*.75,155))
  assert.ok(Math.abs(state().time-center-2)<.01)
  assert.equal(engine.state('L').time,0)
  const keys=[]
  engine.press=k=>keys.push(k)
  for(const y of [98,155,250])touch(760,y)
  touch(80,27)
  touch(53,103)
  assert.deepEqual(keys,['deck_right.pad_1','deck_right.pad_2','deck_right.pad_3','deck_right.load','deck_right.beat_loop_4'])
  engine.destroy()
})
