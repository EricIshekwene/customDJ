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
