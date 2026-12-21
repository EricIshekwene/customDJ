import test from 'node:test'
import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'
import {alignDecks} from './deck-starts.js'

const starts=JSON.parse(readFileSync(new URL('../inspection/deck-starts.json',import.meta.url)))
test('Photographic jog centers preserve left and right, without padding compact layouts',()=>{
 for(const [id,start] of Object.entries(starts)){
  const design={size:[800,400,70]}
  const rows=[600,200].map(x=>({x,y:160,face:'top',p:{role:'jog',id:'jog'}}))
  const notes=[]
  alignDecks(start,id)(design,rows,notes)
  const [w,d]=start.size
  assert.deepEqual(design.size,[w,d,70])
  assert.match(notes[0].message,/substitute/)
  assert.deepEqual(rows.reverse().map(r=>[r.x,r.y]),start.jogs)
  assert.ok(rows[0].x<w/2&&rows[1].x>w/2)
 }
})
test('T10 uses the manual footprint and cannot silently proceed with an incomplete pair',()=>{
 const id='hercules-djcontrol-t10'
 assert.deepEqual(starts[id].size,[950,353])
 assert.throws(()=>alignDecks(starts[id],id)({size:[800,400,70]},[],[]),/one left and one right/)
})

import {recipe,validate,indexCatalog} from './project.js'
test('A compact panel can match the 86 mm DJ2GO2 depth, with finite size limits',()=>{
 const db=indexCatalog({devices:[]})
 const example=recipe('custom')
 for(const depth of [86,100,160]){
  example.size=[340,depth,40]
  assert.deepEqual(validate(db,example).size,example.size)
 }
 for(const depth of [85.99,NaN,851]){
  example.size[1]=depth
  assert.throws(()=>validate(db,example))
 }
})

import {capFits} from './key-art.js'
import {build} from '../catalog/build.mjs'
import {footprint} from '../catalog/fit.js'
test('Include the full energy ring and keep numbered pads and guide symbols on their own actions',()=>{
 const db=indexCatalog(build())
 for(const slug of ['inpulse-500','djcontrol-inpulse-500-silver-edition']){
  const b=footprint(db.devices.get(slug).byId.get('mixer.browse'))
  assert.equal(b.w,30)
  assert.equal(b.d,30)
 }
 assert.equal(footprint(db.devices.get('xdj-rx3').byId.get('browse.encoder')).w,52.45)
 const parts=db.devices.get('djcontrol-inpulse-200-mk2').byId
 assert.ok(capFits(parts.get('deck_left.pad2'),'pad-2','deck_right.pad_2'))
 assert.ok(!capFits(parts.get('deck_left.pad1'),'pad-2','deck_right.pad_2'))
 assert.ok(!capFits(parts.get('mixer.beatmatch_guide'),'DRUMS'))
})
