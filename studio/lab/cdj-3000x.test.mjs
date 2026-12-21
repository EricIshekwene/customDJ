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
const player = 'cdj-3000x'
const reload = design => compile(db, validate(db, JSON.parse(JSON.stringify(design))))

test('3000X includes a mounted player, eight rear parts and a front contactless window', () => {
  const b = reload(recipe(player))
  assert.deepEqual([b.width,b.depth,b.height], [344.6,423.8,87.5])
  assert.equal(b.parts.length,67)
  assert.equal(b.parts.filter(p=>p.face==='rear').length,8)
  assert.equal(b.parts.filter(p=>p.face==='front').length,1)
  assert.ok(checkLayout(b).ok)
  assert.deepEqual(openings(b).skipped,[])
  for(const [key,role] of Object.entries({
    'hood.browse':'load', 'transport.direction':'slip_reverse', 'right.vinyl_speed':'brake',
    'right.tempo_reset':'tempo_reset', 'loop.beat8':'beat_loop_8', 'jog.wheel':'jog',
  }))assert.equal(b.parts.find(p=>p.id===key).role,'deck_left.'+role)
  assert.equal(b.parts.find(p=>p.id==='right.tempo').travel,100)
})

test('3000X surround panels route the two waveforms independently after a round trip', () => {
  const panel = side => ({device:player,section:'Whole panel',side})
  const b=reload(compose(db,[panel('L'),{device:'djm-450',section:'Whole panel'},panel('R')]))
  assert.ok(checkLayout(b).ok)
  assert.deepEqual(openings(b).skipped,[])
  const decks=b.parts.filter(p=>p.src.device===player)
  assert.equal(decks.length,116)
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

test('player search keys seek within the current track and select adjacent local files on their own side', () => {
  const engine=new DeckEngine(4)
  const b=reload(recipe(player))
  engine.mechanicsLayout(b.parts)
  assert.equal(engine.trackSearch,true)
  const press = id => assert.ok(engine.press(b.parts.find(p=>p.id==='transport.'+id).role))
  engine.seek('L',5)
  press('search_back')
  assert.equal(engine.state('L').time,4)
  press('search_fwd')
  assert.equal(engine.state('L').time,5)
  assert.equal(engine.state('R').time,0)
  const requests=[]
  engine.requestTrack=(...pair)=>{requests.push(pair);return true}
  press('track_search_fwd')
  press('track_search_back')
  assert.deepEqual(requests,[['L',1],['L',-1]])
  engine.destroy()
})
