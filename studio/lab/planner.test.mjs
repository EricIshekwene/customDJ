import {counts,openingsExpected,unsupportedExpected} from '../catalog/inventory.mjs'
import test from 'node:test'
import assert from 'node:assert/strict'
import {compile,recipe,indexCatalog,addPart,editPart,validate,compose,groups} from './project.js'
import {appendSection} from './modules.js'
import {assess,transform,capture} from './planner.js'
import {build} from '../catalog/build.mjs'
import {openings} from './plate.js'
const db=indexCatalog(build())
test('Save a named, painted deck strip from stock and add it to an empty enclosure',()=>{
 const base=recipe('rane-four')
 const ids=groups(db.devices.get(base.base)).find(([name])=>name==='Channel 1')[1].map(p=>p.id)
 editPart(base,ids[0],{caption:'LEFT'})
 let d=compile(db,base)
 d=compile(db,transform(base,d.parts.filter(p=>ids.includes(p.id)),'paint','Blue'))
 const selection=d.parts.filter(p=>ids.includes(p.id))
 const saved=capture('Custom channel',selection)
 const savedParts=compile(db,validate(db,JSON.parse(JSON.stringify(saved)))).parts
 const {build:placed}=appendSection(db,recipe('custom'),{device:'rane-four',items:savedParts,placement:'inside',side:'C',name:saved.name})
 assert.equal(placed.parts.length,selection.length)
 assert.ok(placed.parts.every(p=>p.paint==='Blue'&&p.groupName===saved.name))
 assert.ok(placed.parts.some(p=>p.caption==='LEFT'))
 assert.deepEqual(placed.parts.map(p=>p.src.id),selection.map(p=>p.src.id))
 assert.ok(placed.parts.some(p=>p.role==='mixer.fader_ch3'))
 assert.ok(!placed.parts.some(p=>p.role.includes('ch1')))
 assert.deepEqual(base.edits[ids[0]],{caption:'LEFT'})
})
test('Precise distribution, alignment, movement, removal and collision rejection',()=>{
 const c=recipe('custom')
 for(const [x,y] of [[68,40],[92,42],[144,44]])addPart(c,db.devices.get('rane-four').byId.get('mixer.ch1_high'),x,y,'')
 let d=compile(db,c)
 const first=transform(c,d.parts,'row')
 d=assess(db,first,d).d
 assert.deepEqual(d.parts.map(p=>p.y),[42,42,42])
 const second=transform(first,d.parts,'spaceX')
 d=assess(db,second,d).d
 assert.deepEqual(d.parts.map(p=>p.x),[68,106,144])
 const aligned=transform(second,d.parts,'move',[.1,-.2])
 d=assess(db,aligned,d).d
 assert.equal(d.parts[1].x,106.1)
 assert.equal(d.parts[2].y,41.8)
 assert.ok(assess(db,transform(aligned,d.parts,'column'),d).error)
 assert.ok(assess(db,transform(aligned,d.parts,'move',[-100,0]),d).error)
 assert.equal(compile(db,transform(aligned,d.parts.slice(1),'delete')).parts.length,1)
 assert.equal(c.extra.length,3)
})
test('Whole screen assemblies move together without flattening the angled controls',()=>{
 const c=compose(db,[{device:'cdj-3000',section:'Whole panel',side:'L'}])
 const d=compile(db,c)
 const next=transform(c,d.parts,'move',[.4,.3])
 const q=assess(db,next,d)
 assert.equal(q.error,undefined)
 assert.ok(!q.d.parts.some(p=>p.moved))
 assert.equal(openings(q.d).auxiliary.length,1)
 assert.ok(Math.abs(openings(q.d).auxiliary[0].left-openings(d).auxiliary[0].left-.4)<1e-6)
})
import {reshell} from './reshell.js'
test('Every stock donor converts to an editable five-face design without dropping controls',()=>{
 let count=0,holes=0,skipped=0
 for(const [id,d] of db.devices){
   const orig=recipe(id),a=compile(db,orig)
   const {build:b,next,moved,missing,wallCount,offset:[x,y]}=reshell(db,orig)
   assert.ok(b.custom)
   assert.deepEqual(b.parts.map(p=>[p.src.id,p.role]),a.parts.map(p=>[p.id,p.role]),id)
   assert.equal(b.parts.length,d.parts.length)
   for(const p of b.parts.filter(p=>p.face==='top')){
     assert.ok(Math.abs(p.src.x+x-p.x)<=.0051,id+' '+p.src.id)
     assert.ok(Math.abs(p.src.y+y-p.y)<=.0051,id+' '+p.src.id)
   }
   assert.equal(openings(b).auxiliary.length,openings(a).auxiliary.length,id)
   assert.ok(moved.length===0||['ddj-rev1','technics-sl-1200gr2'].includes(id))
   assert.equal(next.base,'custom')
   assert.equal(orig.base,id)
   count+=b.parts.length;holes+=wallCount;skipped+=missing.length
 }
 assert.equal(count,counts.parts)
 assert.equal(holes,openingsExpected)
 assert.equal(skipped,unsupportedExpected)
})
