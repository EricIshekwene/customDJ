import test from 'node:test'
import assert from 'node:assert/strict'
import {createCanvas} from '@napi-rs/canvas'
import {build} from '../catalog/build.mjs'
import {checkLayout} from '../catalog/fit.js'
import {openings} from './plate.js'
import {recipe,compile,compose,validate,indexCatalog} from './project.js'
import {DeckEngine} from '../web/audio.js'
import {instrument,drawInstrument} from '../web/instruments.js'

const db=indexCatalog(build()),device='numark-ndx500'
const reload=p=>compile(db,validate(db,JSON.parse(JSON.stringify(p))))
test('NDX500 drive, plate, ports and 100 mm pitch travel survive reload',()=>{
 const b=reload(recipe(device))
 assert.deepEqual([b.width,b.depth,b.height],[216,292,89.5])
 assert.equal(b.parts.length,42)
 assert.equal(b.parts.filter(p=>p.face==='rear').length,7)
 assert.equal(b.parts.find(p=>p.id==='front.slot').face,'front')
 assert.equal(b.parts.find(p=>p.id==='deck.tempo').travel,100)
 assert.equal(b.parts.filter(p=>p.role).length,18)
 assert.ok(checkLayout(b).ok)
 assert.deepEqual(openings(b).skipped,[])
})
test('Dual NDX panels route TIME, pitch and +10 to the right deck independently',()=>{
 const panel=side=>({device,section:'Whole panel',side})
 const b=reload(compose(db,[panel('L'),{device:'djm-450',section:'Whole panel'},panel('R')]))
 assert.ok(checkLayout(b).ok)
 const engine=new DeckEngine(2)
 try{
  engine.mechanicsLayout(b.parts)
  const both=id=>b.parts.filter(p=>p.src.device===device&&p.src.id===id)
  const screens=both('deck.display').map(p=>instrument(p.src,p.role))
  assert.deepEqual(screens.map(s=>s.kind),['ndx','ndx'])
  function frame(i){
   const c=createCanvas(720,177)
   drawInstrument(c,screens[i],engine,i?'R':'L')
   return c.toBuffer('image/png')
  }
  const a=frame(0),b0=frame(1)
  assert.ok(engine.press(both('mode.time')[1].role))
  assert.equal(engine.state('R').elapsedMode,true)
  assert.ok(!frame(1).equals(b0))
  const before=frame(1)
  engine.seek('R',3)
  assert.ok(!frame(1).equals(before))
  assert.equal(engine.state('R').range,.04)
  engine.set(both('deck.tempo')[1].role,.75)
  assert.ok(Math.abs(engine.state('R').pitch-.02)<.0001)
  const selected=[]
  engine.requestTrack=(...args)=>{selected.push(args);return true}
  assert.ok(engine.press(both('media.track')[1].role))
  assert.deepEqual(selected,[['R',10]])
  assert.ok(frame(0).equals(a))
 }finally{engine.destroy()}
})
