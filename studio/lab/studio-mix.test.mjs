import test from 'node:test'
import assert from 'node:assert/strict'
import {createCanvas} from '@napi-rs/canvas'
import {build} from '../catalog/build.mjs'
import {estimate} from '../catalog/price.js'
import {checkLayout} from '../catalog/fit.js'
import {bankRole,compile,indexCatalog,recipe,validate} from './project.js'
import {reshell} from './reshell.js'
import {TestContext} from '../tests/audio-clock.mjs'
import {edition} from './editions.js'
import {pairedSwap} from './paired.js'
import {appendSection,changeSection,groupsIn} from './modules.js'
import {openings} from './plate.js'
import {DeckEngine} from '../web/audio.js'
import {playerDisplay,mixerDisplay} from './waves.js'
const db=indexCatalog(build())
const load=c=>compile(db,validate(db,JSON.parse(JSON.stringify(c))))
const get=(c,r)=>c.parts.find(p=>p.role===r)
const donor=(d,k)=>db.devices.get(d).byId.get(k)
test('Studio Mix keeps both tilted screens, transport and independent audio mappings through a round trip',()=>{
 const c=edition(db,'studio-mix'),b=load(c)
 assert.equal(b.parts.length,227)
 assert.equal(checkLayout(b).ok,true)
 assert.equal(openings(b).auxiliary.length,2)
 for(const side of ['left','right']){
   const deck='deck_'+side+'.'
   for(const [role,model] of [['screen','cdj-3000'],['jog','rane-performer'],['start_stop','ddj-flx4'],['cue','ddj-flx4']]){
     assert.equal(get(b,deck+role).src.device,model)
   }
 }
 assert.equal(get(b,'mixer.screen').src.device,'djm-s11')
 assert.ok(estimate(b).low>0)
 assert.equal(estimate(b).low,estimate(compile(db,c)).low)
})
test('Replace both transport keys from either deck, leaving one reversible recipe and preserving assignments',()=>{
 const c=recipe('rane-performer'),before=load(c)
 const next=pairedSwap(db,c,before,get(before,'deck_left.cue'),donor('ddj-flx4','deck_right.cue'))
 const after=load(next)
 for(const k of ['deck_left.cue','deck_right.cue']){
   assert.equal(get(after,k).src.id,k)
   assert.equal(get(after,k).src.device,'ddj-flx4')
   assert.equal(get(before,k).src.device,'rane-performer')
 }
 assert.deepEqual(c.edits,{})
 assert.throws(()=>pairedSwap(db,c,before,get(before,'deck_left.cue'),donor('rane-performer','deck_left.platter')))
 assert.deepEqual(c.edits,{})
})
test('Blank case can grow a complete raised display and move it without flattening the carrier',()=>{
 const base=recipe('custom')
 const {next}=appendSection(db,base,{device:'rane-performer',section:'Left deck',placement:'inside'})
 const result=appendSection(db,next,{device:'cdj-3000',section:'Display and browse controls',placement:'rear',side:'R'})
 const g=groupsIn(result.build).find(p=>p.key===result.group)
 assert.equal(g.parts.length,13)
 assert.equal(get(result.build,'deck_right.screen').src.device,'cdj-3000')
 const moved=load(changeSection(result.next,g.parts,'move',[5,0]))
 assert.equal(openings(moved).auxiliary.length,1)
 assert.ok(checkLayout(moved).ok)
 const front=appendSection(db,result.next,{device:'ddj-flx4',section:'Right transport',side:'R',placement:'front'})
 assert.ok(front.build.depth>result.build.depth)
 assert.equal(openings(front.build).auxiliary.length,1)
})
test('Player and battle mixer screens respond independently to the underlying deck sample buffer',()=>{
 const e=new DeckEngine(4),canvas=createCanvas(800,448)
 const pixels=k=>{if(k)playerDisplay(canvas,e,k);else mixerDisplay(canvas,e);return canvas.toBuffer('image/png')}
 const a=pixels('L'),b=pixels('R'),both=pixels()
 assert.ok(!a.equals(b))
 e.tracks.R.peaks.fill(0)
 assert.ok(!b.equals(pixels('R')))
 assert.ok(!both.equals(pixels()))
 assert.ok(a.equals(pixels('L')))
})
test('Local track buttons dispatch only to the active deck and obey layer changes',()=>{
 const b=load(edition(db,'studio-mix')),e=new DeckEngine(4),seen=[]
 e.requestTrack=k=>{seen.push(k);return true}
 for(const side of ['left','right']){
   const keys=b.parts.filter(p=>p.role==='deck_'+side+'.load')
   assert.equal(keys.length,2)
   for(const p of keys)assert.ok(e.press(p.role))
 }
 assert.deepEqual(seen,['L','L','R','R'])
 for(const side of ['L','R']){
   assert.ok(e.press(get(b,'bank.'+side+'.toggle')?.role||get(b,side==='L'?'bank.L.C':'bank.R.D').role))
   const key=get(b,side==='L'?'deck_left.load':'deck_right.load')
   assert.ok(e.press(bankRole(key.role,e.banks)))
 }
 assert.deepEqual(seen.slice(4),['C','D'])
})
test('Studio Mix plays through the physical deck and S11 channel assignments',t=>{
 const prev=globalThis.AudioContext
 globalThis.AudioContext=TestContext
 const e=new DeckEngine(4),b=load(edition(db,'studio-mix'))
 t.after(()=>{e.destroy();globalThis.AudioContext=prev})
 e.mechanicsLayout(b.parts)
 e.monitorLayout(b.parts)
 const role=r=>bankRole(get(b,r).role,e.banks)
 e.press(role('deck_left.start_stop'))
 e.ctx.currentTime=1
 const bpm=e.state('L').bpm
 e.set(role('deck_left.pitch_fader'),1)
 assert.ok(e.state('L').bpm>bpm)
 assert.equal(e.state('R').time,0)
 e.set(role('mixer.crossfader'),1)
 assert.ok(e.buses.L.cross.gain.value<1e-6)
 assert.equal(e.buses.R.cross.gain.value,1)
 e.set(role('mixer.fader_ch2'),0)
 assert.equal(e.buses.R.fader.gain.value,0)
 e.press(role('deck_left.cue'))
 assert.equal(e.state('L').time,0)
 assert.equal(e.state('L').playing,false)
 e.turn('L',Math.PI*2)
 assert.ok(e.state('L').time>1)
 assert.equal(e.state('R').time,0)
})
test('A Performer preset keeps the FLX4 keys when converted to a custom shell with an S11 section',()=>{
 const original=recipe('rane-performer')
 const swapped=pairedSwap(db,original,load(original),get(load(original),'deck_left.cue'),donor('ddj-flx4','deck_left.cue'))
 const chassis=reshell(db,swapped)
 const changed=appendSection(db,chassis.next,{device:'djm-s11',section:'Whole panel',placement:'right'})
 const reopened=load(changed.next)
 assert.equal(get(reopened,'deck_right.cue').src.device,'ddj-flx4')
 assert.equal(get(reopened,'deck_left.jog').src.device,'rane-performer')
 assert.ok(reopened.parts.some(p=>p.src.device==='djm-s11'&&p.role==='mixer.crossfader'))
 assert.ok(checkLayout(reopened).ok)
 assert.equal(get(load(original),'deck_right.cue').src.device,'rane-performer')
})
test('Stem key artwork travels with the donor and panel captions retain the correct layer',async()=>{
 const {panelCaption}=await import('./legends.js')
 for(const id of ['studio-mix','ivory','four-decks','rane-four','rane-performer']){
   const b=load(id.startsWith('rane-')?recipe(id):edition(db,id))
   for(const p of b.parts.filter(p=>['rane-four','rane-performer'].includes(p.src.device))){
     if(/\.(acapella|instrumental)$/.test(p.src.id)){
       assert.ok(p.capText && p.capArtwork)
       assert.equal(panelCaption(p),'')
       assert.equal(panelCaption({...p,caption:'Solo'}),'SOLO')
     }
     if(p.src.id.endsWith('.pad_mode_4'))assert.equal(panelCaption(p),'STEMS')
     if(p.src.id.includes('.deck_layer_'))assert.match(panelCaption(p),/^DECK [ABCD1-4]$/)
     if(p.src.id.includes('.param_'))assert.ok(panelCaption(p).length<=7)
   }
 }
})
test('Both line/phono switches keep visible legends below the RCA bank and all wall fittings have captions',async t=>{
 const {wallMaterial}=await import('./surfaces.js')
 const {wallFrame}=await import('../catalog/walls.js')
 const old=globalThis.document
 globalThis.document={createElement:()=>createCanvas(10,10)}
 t.after(()=>{globalThis.document=old})
 for(const id of ['studio-mix','ivory']){
   const b=load(edition(db,id))
   for(const f of ['rear','front']){
     const captions=new Map()
     const m=wallMaterial(b,wallFrame(b,f),(p,text,box)=>captions.set(p.src.id,{text,box,p}))
     const absent=b.parts.filter(p=>p.face===f&&!captions.has(p.src.id))
     assert.deepEqual(absent.map(p=>p.src.id),[])
     if(f==='rear')for(const ch of [3,4]){
       const {p,text,box}=captions.get('rear.line_phono_'+ch)
       assert.equal(text,'LINE/PHONO')
       assert.ok(box.y>p.y+10)
     }
     else assert.equal(captions.get('front.xf_contour').text,'XF CURVE')
     m.map.dispose();m.dispose()
   }
 }
})
