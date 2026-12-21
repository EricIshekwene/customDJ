import {counts} from '../catalog/inventory.mjs'
import test from 'node:test'
import assert from 'node:assert/strict'
import {build} from '../catalog/build.mjs'
import {checkLayout,checkSwap,nearestFree} from '../catalog/fit.js'
import {indexCatalog,compile,recipe,compose,editPart,validate,ref,addPart,removePart,bankRole,validRoles} from './project.js'
import {openings,layoutSVG} from './plate.js'
const db=indexCatalog(build())
const prep=c=>compile(db,validate(db,c))
const original=(id,part)=>db.devices.get(id).byId.get(part)
test('Stock round trips preserve all usable controls, unique assignments and active footprints',()=>{
 let n=0
 for(const d of db.devices.values()){
   const b=prep(JSON.parse(JSON.stringify(recipe(d.id))))
   assert.equal(b.parts.length,d.parts.length)
   assert.ok(!b.rebuilt)
   assert.equal(checkLayout(b).ok,true,d.id)
   const assigned=new Set()
   for(const p of b.parts){
    n++
    assert.ok(validRoles(p).some(([r])=>r===p.role),p.id)
    if(p.role&&!p.role.endsWith('.screen')&&!p.role.startsWith('mixer.main_fx_')){
     assert.ok(!assigned.has(p.role),d.id+' '+p.id+' '+p.role)
     assigned.add(p.role)
    }
   }
   if(d.kind==='controller')for(const wing of ['left','right'])assert.ok(assigned.has('deck_'+wing+'.start_stop'),d.id)
   if(d.kind==='mixer')assert.ok(!assigned.has('deck_left.start_stop')&&!assigned.has('deck_right.start_stop'),d.id)
 }
 assert.equal(n,counts.parts)
})
test('Four keeps 187 instances, 216.4 mm measured jog clearance, per-wing hot cues and four actual channel faders',()=>{
 const b=prep(recipe('rane-four'))
 assert.equal(b.parts.length,187)
 const wheels=b.parts.filter(q=>q.type==='jog_wheel')
 assert.equal(wheels.length,2)
 for(const p of wheels)assert.ok(p.w===216.4 && Math.abs(p.w-8.5*25.4)<=.501)
 assert.equal(b.parts.filter(q=>q.role.startsWith('mixer.fader_ch')).length,4)
 assert.equal(b.parts.filter(q=>q.role.includes('.pad_')).length,16)
 assert.equal(bankRole('deck_right.start_stop',{L:'C',R:'D'}),'deck_d.start_stop')
 assert.equal(bankRole('deck_left.pad_8',{L:'C',R:'D'}),'deck_c.pad_8')
 assert.equal(bankRole('mixer.ch1_fx',{L:'C',R:'D'}),'mixer.ch1_fx')
})
test('A real Performer replacement keeps the original deck and survives JSON reload',()=>{
 const c=recipe('rane-four'),target='deck_left.jog',p=original('rane-performer','deck_right.platter')
 assert.equal(checkSwap(prep(c),target,p).ok,true)
 editPart(c,target,{...ref(p),paint:'Blue'})
 const b=prep(JSON.parse(JSON.stringify(c))),slot=b.parts.find(q=>q.id===target)
 assert.equal(slot.src,p)
 assert.equal(slot.role,'deck_left.jog')
 assert.equal(slot.paint,'Blue')
 assert.equal(slot.original,original(c.base,target))
})
test('Two players flanking a mixer are independent panels including their angled display sections',()=>{
 const c=compose(db,[{device:'cdj-3000',section:'Whole panel',side:'L'},{device:'djm-s11',section:'Whole panel'},{device:'cdj-3000',section:'Whole panel',side:'R'}])
 const b=prep(c),cut=openings(b)
 assert.equal(b.parts.length,205)
 assert.equal(cut.holes.length,177)
 assert.equal(cut.shared.length,2)
 assert.equal(cut.auxiliary.length,2)
 for(const a of cut.auxiliary){
  assert.equal(a.holes.length,13)
  assert.ok(!layoutSVG(a,a).includes('NaN'))
 }
 assert.deepEqual(b.parts.filter(p=>p.role.endsWith('.start_stop')).map(p=>p.role),['deck_left.start_stop','deck_right.start_stop'])
 assert.ok(checkLayout(b).ok)
})
test('Add, overlap detection, nearest placement and removal on a blank chassis',()=>{
 const c=recipe('custom'),p=original('rane-four','deck_left.pad_1')
 addPart(c,p,50,50,'deck_left.pad_1')
 const uid=addPart(c,p,50,50,'deck_left.pad_2')
 let b=prep(c)
 assert.ok(!checkLayout(b).ok)
 const spot=nearestFree(b,b.parts[1],50,50)
 editPart(c,uid,spot)
 b=prep(c)
 assert.ok(checkLayout(b).ok)
 removePart(c,b.parts[1])
 assert.equal(prep(c).parts.length,1)
 assert.deepEqual(c.edits,{})
})
test('Invalid recipes are rejected before the scene is changed',()=>{
 const c=recipe('rane-four')
 for(const patch of [{base:'unknown'},{size:[NaN,50,700]},{edits:{bad:{x:0}}},{version:2},{extra:[null]},{edits:{'deck_left.jog':{role:'mixer.crossfader'}}},{edits:{'deck_left.jog':{device:'rane-four',part:'deck_left.pad_1'}}}])assert.throws(()=>prep({...c,...patch}))
})
import {appendSection,changeSection,groupsIn,planPreview} from './modules.js'
test('A channel strip travels as a unit and does not rearrange unrelated donor sections',()=>{
 const c=recipe('custom')
 const {next,build:first}=appendSection(db,c,{device:'rane-four',section:'Channel 1',side:'D',placement:'inside'})
 const strip=groupsIn(first)[0]
 assert.ok(strip.parts.some(p=>p.role==='mixer.fader_ch4'))
 assert.ok(!strip.parts.some(p=>p.role==='mixer.fader_ch1'))
 const moved=changeSection(next,strip.parts,'move',[-10,15])
 const b=prep(moved)
 assert.ok(checkLayout(b).ok)
 assert.equal(b.parts.length,first.parts.length)
 assert.ok(Math.abs(b.parts[0].y-first.parts[0].y-15)<.001)
 const both=appendSection(db,moved,{device:'ddj-flx4',section:'Left deck',placement:'left'})
 assert.equal(groupsIn(both.build).length,2)
 assert.ok(both.build.width>b.width)
 assert.ok(!planPreview(both.build).includes('undefined'))
 const smaller=changeSection(both.next,groupsIn(both.build)[1].parts,'remove')
 assert.equal(prep(smaller).parts.length,strip.parts.length)
})
test('Changing deck layers reroutes a two-channel strip, keeping physical four-channel stages independent',()=>{
 assert.equal(bankRole('mixer.fader_ch2',{L:'C',R:'D',linkMixer:true}),'mixer.fader_ch4')
 assert.equal(bankRole('mixer.ch1_high',{L:'C',R:'D',linkMixer:false}),'mixer.ch1_high')
})
test('Headphone controls use the first monitor, distinguish cue and crossfaders, and follow a two-channel bank',()=>{
 for(const id of ['rane-four','rane-performer']){
   const get=key=>prep(recipe(id)).parts.find(q=>q.id===key).role
   assert.equal(get('front.cue_level'),'mixer.cue_level')
   assert.equal(get('front.cue_mix'),'mixer.cue_mix')
   assert.equal(get('front.split_cue'),'mixer.split_cue')
   for(let i=1;i<=4;i++)assert.equal(get('mixer.cue_ch'+i),'mixer.cue_ch'+i)
 }
 assert.equal(bankRole('mixer.cue_ch2',{L:'C',R:'D',linkMixer:true}),'mixer.cue_ch4')
 const deck=prep(recipe('djm-s11'))
 assert.equal(deck.parts.filter(q=>q.role==='mixer.crossfader').length,1)
 assert.equal(deck.parts.find(q=>q.id==='mixer.hp_cue_fader').role,'mixer.cue_crossfader')
 const a9=prep(recipe('djm-a9'))
 assert.equal(a9.parts.find(q=>q.id==='ch1.cue_a').role,'mixer.cue_ch1')
 assert.equal(a9.parts.find(q=>q.id==='ch1.cue_b').role,'')
})
test('Speed buttons, drive switches and braking use the correct wing and action',()=>{
 const pick=(d,id)=>prep(recipe(d)).parts.find(p=>p.id===id)?.role
 assert.equal(pick('ddj-rev7','deck_right.speed_45'),'deck_right.speed_45')
 assert.equal(pick('sl-1200mk7','deck.speed_33'),'deck_left.speed_33')
 assert.equal(pick('sl-1200mk7','deck.power'),'deck_left.motor')
 assert.equal(pick('rane-twelve-mkii','transport.rpm_45'),'deck_left.speed_45')
 assert.equal(pick('reloop-rp-8000-mk2','motor.brake'),'deck_left.brake')
 assert.equal(pick('plx-crss12','front.brake'),'deck_left.brake_step')
 assert.equal(pick('rane-seventy','fx.brake'),'')
})
