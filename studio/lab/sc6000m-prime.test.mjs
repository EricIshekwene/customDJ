import assert from 'node:assert/strict'
import test from 'node:test'
import { createCanvas } from '@napi-rs/canvas'
import { build } from '../catalog/build.mjs'
import { checkLayout } from '../catalog/fit.js'
import { DeckEngine } from '../web/audio.js'
import { instrument, drawInstrument } from '../web/instruments.js'
import { motorTouch } from '../web/sc6m.js'
import { rotorAngle, wheelProfile } from '../web/mechanics.js'
import { compose, groups, indexCatalog, recipe, validate, compile } from './project.js'
import { reshell } from './reshell.js'

const db = indexCatalog(build())
const reopen = design => compile(db,validate(db,JSON.parse(JSON.stringify(design))))
const id = 'sc6000m-prime'
const base = recipe(id)
const player = reopen(base)

test('SC6000M has a separate motor, tilted panel, eight pads and sixteen wall parts', () => {
  assert.deepEqual([player.width,player.depth,player.height],[319.5,463.3,87.35])
  assert.equal(player.parts.length,64)
  assert.equal(player.parts.filter(p=>p.role).length,32)
  assert.ok(checkLayout(player).ok)
  assert.deepEqual(reshell(db,base).moved,[])
  const bank = Object.fromEntries(groups(db.devices.get(id)))
  assert.equal(bank['Pad bank'].length,8)
  assert.equal(bank['Display and browse controls'].length,12)
  assert.equal(bank['Motorized deck'].length,36)
  assert.equal(player.parts.filter(p=>p.face==='front').length,2)
  assert.equal(player.parts.filter(p=>p.face==='rear').length,14)
  const motor = player.parts.find(p=>p.src.id==='deck.platter')
  assert.equal(wheelProfile(motor).kind,'motor')
  assert.equal(rotorAngle(motor,{motorAngle:2.1,jogAngle:0}),2.1)
  const engine = new DeckEngine(4)
  engine.mechanicsLayout(player.parts)
  assert.equal(engine.state('L').motor,true)
  assert.ok(engine.press('deck_left.motor'))
  assert.equal(engine.state('L').motor,false)
  assert.ok(engine.press('deck_left.motor'))
  engine.set('deck_left.brake',.5)
  assert.equal(engine.state('L').brake,3.1)
})

test('Two SC6000M donors keep independent motors, layers and playlists around a 250 mixer', () => {
  const deck = side => ({device:id, section:'Whole panel', side})
  const panel = reopen(compose(db,[deck('L'),{device:'djm-250mk2',section:'Whole panel'},deck('R')]))
  assert.ok(checkLayout(panel).ok)
  const engine = new DeckEngine(4)
  engine.mechanicsLayout(panel.parts)
  assert.ok(engine.trackSearch)
  for(const [i,side] of ['L','R'].entries()){
    const prefix = i?'deck_right.':'deck_left.'
    for(const key of ['jog','brake','motor','screen','track_search_back','track_search_fwd','load','loop_on','pad_8']){
      assert.equal(panel.parts.filter(p=>p.role===prefix+key).length,1)
    }
    assert.ok(engine.press('bank.'+side+'.toggle'))
    assert.equal(engine.banks[side],i?'D':'C')
    const picked=[]
    engine.requestTrack = (s,step=0) => { picked.push([s,step]);return true }
    for (const key of ['load','track_search_back','track_search_fwd']) assert.ok(engine.press(prefix+key))
    assert.deepEqual(picked,[[side,0],[side,-1],[side,1]])
  }
})

test('SC6000M glass reads the current track and seeks on the two independent waveform scales', () => {
  const screen=instrument({device:id,id:'screen_panel.touchscreen'},'deck_right.screen')
  assert.deepEqual([screen.width,screen.depth],[217.67,144.2])
  const engine = new DeckEngine(4)
  const canvas = createCanvas(800,530)
  const render = () => {drawInstrument(canvas,screen,engine,'R');return canvas.toBuffer('image/png')}
  const idle = render()
  assert.equal(motorTouch(engine,'R',.01,.88),false)
  assert.ok(motorTouch(engine,'R',.15,.2))
  assert.ok(engine.state('R').quantize)
  assert.ok(!engine.state('L').quantize)
  const duration = engine.state('R').duration
  assert.ok(motorTouch(engine,'R',(82+698*.25)/800,.9))
  assert.ok(Math.abs(engine.state('R').time-duration*.25)<.001)
  assert.ok(motorTouch(engine,'R',(82+698*.75)/800,.53))
  assert.ok(Math.abs(engine.state('R').time-duration*.25-2)<.001)
  assert.notDeepEqual(render(),idle)
})
