import test from 'node:test'
import assert from 'node:assert/strict'
import {createCanvas} from '@napi-rs/canvas'
import {build} from '../catalog/build.mjs'
import {estimate} from '../catalog/price.js'
import {checkLayout} from '../catalog/fit.js'
import {compile,indexCatalog,recipe,validate} from './project.js'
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
