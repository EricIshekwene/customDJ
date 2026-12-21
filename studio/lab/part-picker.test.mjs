import assert from 'node:assert/strict'
import test from 'node:test'
import {ownerAt,validateMap} from './part-picker.js'

test('Surface picks resolve exact pixel boundaries, including the last pixel and empty shell',()=>{
 const runs=new Uint32Array([1,0,4,7,5,0,7,350,8,1])
 assert.ok(validateMap(runs,8,350))
 assert.deepEqual(Array.from({length:10},(_,i)=>ownerAt(runs,i-1)),[0,0,7,7,7,0,350,350,1,0])
 assert.equal(ownerAt(runs,1.5),0)
})
test('Invalid map extents, unknown owners and incomplete streams fail closed',()=>{
 for(const data of [[],[4],[3,1],[5,0],[4,3],[1,1,1,2,4,0],[2,1,1,0,4,1]])
  assert.equal(validateMap(new Uint32Array(data),4,2),false)
})

import {savedParts} from './saved-parts.js'
test('Saved parts follow exact donor and instance across designs and discard stale references',()=>{
 const a={device:'left',id:'deck.cue'},b={device:'right',id:'deck.cue'}
 let store=['missing/cue','left/deck.cue','left/deck.cue']
 const tray=savedParts([{parts:[a,b]}],()=>store,v=>{store=v;return true})
 assert.deepEqual(tray.get(),[a])
 assert.ok(tray.toggle(b))
 assert.deepEqual(tray.get(),[b,a])
 assert.ok(tray.has({...a}))
 assert.ok(tray.toggle(a))
 assert.deepEqual(tray.get(),[b])
 store='invalid'
 assert.deepEqual(tray.get(),[])
 assert.equal(tray.toggle({id:'missing'}),false)
})

import {visibleBox,preferredAngle} from './part-picker.js'
test('Focus includes split islands, wrapped rows and end pixels without the background',()=>{
 const runs=new Uint32Array([1,0,3,1,5,2,7,0,8,1,12,3])
 assert.deepEqual(visibleBox(runs,4,1),{left:1,top:0,right:4,bottom:2,pixels:3})
 assert.deepEqual(visibleBox(runs,4,2),{left:0,top:0,right:4,bottom:2,pixels:2})
 assert.deepEqual(visibleBox(runs,4,3),{left:0,top:2,right:4,bottom:3,pixels:4})
 assert.equal(visibleBox(runs,4,0),null)
 assert.equal(visibleBox(runs,4,4),null)
})
test('Choose the natural face for clear controls and the best exposed angle for obscured controls',()=>{
 assert.equal(preferredAngle({rear:38,top:100,left:20},'rear'),'rear')
 assert.equal(preferredAngle({rear:0,top:0,left:20},'rear'),'left')
 assert.equal(preferredAngle({top:4,right:8},'top'),'right')
})
