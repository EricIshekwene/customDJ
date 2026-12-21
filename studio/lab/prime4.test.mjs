import test from 'node:test'
import assert from 'node:assert/strict'
import {createCanvas} from '@napi-rs/canvas'
import {build} from '../catalog/build.mjs'
import {checkLayout} from '../catalog/fit.js'
import {DeckEngine} from '../web/audio.js'
import {instrument,drawInstrument} from '../web/instruments.js'
import {primeTouch} from '../web/prime4.js'
import {compile,groups,indexCatalog,recipe,validate} from './project.js'
import {reshell} from './reshell.js'
import {openings} from './plate.js'

const device='denon-dj-prime-4'
const db=indexCatalog(build())
const design=recipe(device)
const panel=compile(db,validate(db,JSON.parse(JSON.stringify(design))))
const part=id=>panel.parts.find(p=>p.src.id===id)

test('Original PRIME 4 retains its four channels, two 39-part decks, raised screen and 38 wall components',()=>{
  assert.equal(panel.parts.length,227)
  assert.equal(panel.parts.filter(p=>p.face!=='top').length,38)
  assert.equal(panel.parts.filter(p=>p.role).length,102)
  assert.ok(checkLayout(panel).ok)
  assert.deepEqual(reshell(db,design).moved,[])
  const cuts=openings(panel)
  assert.equal(cuts.auxiliary.length,1)
  assert.equal(cuts.unresolved.length,0)
  const bank=Object.fromEntries(groups(db.devices.get(device)))
  for(const name of ['Left deck','Right deck']) assert.equal(bank[name].length,39)
  for(let i=1;i<=4;i++){
    assert.equal(part('mixer.ch'+i+'.xf_assign').role,'mixer.xf_assign_ch'+i)
    assert.equal(part('mixer.ch'+i+'.fader').role,'mixer.fader_ch'+i)
  }
  for(const side of ['left','right']){
    assert.equal(part('mixer.load_'+side).role,'deck_'+side+'.load')
    assert.equal(part('deck_'+side+'.track_skip_back').role,'deck_'+side+'.track_search_back')
  }
})

test('Touching each PRIME 4 waveform only seeks its own player',()=>{
  const engine=new DeckEngine(4)
  const display=part('screen.touchscreen')
  const screen=instrument(display.src,display.role)
  assert.deepEqual([screen.width,screen.depth],[216,139])
  const canvas=createCanvas(720,463)
  const draw=()=>{drawInstrument(canvas,screen,engine);return canvas.toBuffer('image/png')}
  const initial=draw()
  assert.equal(primeTouch(engine,.1,.95),false)
  for(const [i,side] of engine.sides.entries()){
    const others=engine.sides.filter(k=>k!==side)
    const times=()=>others.map(k=>engine.state(k).time)
    const before=times()
    assert.ok(primeTouch(engine,(i+.25)/4,.15))
    const t=engine.state(side)
    assert.ok(Math.abs(t.time-t.duration/4)<.001)
    assert.ok(primeTouch(engine,(i+.5)/4,.6825))
    assert.ok(Math.abs(engine.state(side).time-t.duration/4-2)<.001)
    assert.deepEqual(times(),before)
  }
  assert.ok(!draw().equals(initial))
})

test('PRIME 4 hub clocks and the two OLED banks respond to pitch and FX depth',()=>{
  const engine=new DeckEngine(4)
  for(const [id,side] of [['deck_left.jog','L'],['deck_right.jog','R'],['mic_fx1.fx1_display','L'],['media_fx2.fx2_display','R']]){
    const p=part(id), screen=instrument(p.src,p.role)
    const canvas=createCanvas(720,Math.round(720*screen.depth/screen.width))
    const draw=()=>{drawInstrument(canvas,screen,engine,side);return canvas.toBuffer('image/png')}
    const initial=draw()
    if(screen.kind==='fx')engine.set('mixer.fx_depth',side==='L'?.23:.87)
    else engine.set('deck_'+(side==='L'?'left':'right')+'.pitch_fader',.69)
    assert.ok(!draw().equals(initial),id)
  }
})
