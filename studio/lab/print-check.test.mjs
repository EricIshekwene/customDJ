import {capArtwork} from './print-spec.js'
import {rgbRange} from './print-pixels.mjs'
import {test} from 'node:test'
import assert from 'node:assert/strict'
import {printAudit} from './print-check.js'
function fixture(){
 return {
 nodes:[
  {name:'deck_left.cue',extras:{role:'button'},children:[1,2]},
  {name:'Spun metal cap',mesh:0},
  {name:'Label.001',mesh:1,translation:[0,1.38,0]}],
 meshes:[{primitives:[{attributes:{POSITION:0}}]},{primitives:[{attributes:{POSITION:1,TEXCOORD_0:2},material:0}]}],
 materials:[{pbrMetallicRoughness:{baseColorTexture:{index:0}}}],
 accessors:[{min:[-9.595,.21,-9.595],max:[9.595,1.44,9.595]},{min:[-6,0,-1.94],max:[6,.089,1.94]}]
 }
}
test('FLX4 12 × 3.88 × 0.089 mm plaque fails, including in a swapped and rotated donor',()=>{
 const g=fixture()
 assert.equal(printAudit(g).errors.length,1)
 g.nodes[2].name='Unmarked object'
 g.nodes[0].extras={slot:'new005',source:'ddj-flx4/deck_left.cue'}
 g.nodes[0].rotation=[0,.70710678,0,.70710678]
 assert.match(printAudit(g).errors[0][2],/thin overlay/)
 g.nodes[2].name='Pixels:fake'
 assert.equal(printAudit(g).errors.length,1)
})
test('a real display is separate from the cover',()=>{
 const g=fixture()
 g.nodes[0].extras={role:'display'}
 g.nodes[2].name='Pixels:deck.display'
 assert.deepEqual(printAudit(g).errors,[])
})
test('textured cap must have UVs and a physical body, missing control roots fail closed',()=>{
 const g=fixture()
 g.nodes[0].children=[1]
 g.nodes[1].extras={printSurface:'integral'}
 const p=g.meshes[0].primitives[0]
 p.material=0
 assert.match(printAudit(g).errors[0][2],/missing UV/)
 p.attributes.TEXCOORD_0=2
 assert.deepEqual(printAudit(g).errors,[])
 assert.equal(printAudit(g,['missing']).errors.length,1)
 p.attributes.POSITION=1
 assert.match(printAudit(g).errors[0][2],/no physical cap/)
})
test('deleting both plaque and inscription fails on stock and swapped keys',()=>{
 const g=fixture()
 g.nodes[0].children=[1]
 assert.match(printAudit(g,[{id:'deck_left.cue',capArtwork:'CUE'}]).errors[0][2],/missing cap artwork/)
 g.nodes[0].extras={slot:'new1',capArtwork:'CUE'}
 assert.match(printAudit(g).errors[0][2],/missing cap artwork/)
})
test('material names cannot break WebGL shader compilation',()=>{
 const g=fixture()
 g.nodes[0].children=[1]
 g.materials[0].name='Cap BEAT\nSYNC'
 assert.match(printAudit(g).errors[0][2],/unsafe shader/)
 g.materials[0].name='Cap BEAT_NL_SYNC'
 assert.deepEqual(printAudit(g).errors,[])
})
test('multi-material exports allow only the flush face of an integral mould',()=>{
 const g=fixture()
 g.nodes.push({name:'Mould',children:[1,2],extras:{printSurface:'integral'}})
 g.nodes[0].children=[3]
 g.nodes[0].extras={slot:'mixed01'}
 assert.match(printAudit(g).errors[0][2],/detached crown/)
 g.accessors[1].max[1]=0
 g.nodes[2].translation[1]=1.44
 assert.deepEqual(printAudit(g).errors,[])
 g.nodes[2].translation[1]+=.02
 assert.match(printAudit(g).errors[0][2],/detached crown/)
})
test('reserved blank faces, face-only icons and uniform textures',()=>{
 assert.equal(capArtwork({type:'button',cap_text:' '}),undefined)
 assert.equal(capArtwork({type:'button',cap_face:{icon:'ring_dot'}}),'ring_dot')
 assert.equal(capArtwork({type:'button',cap_text:'BEAT\nSYNC'}),'BEAT\nSYNC')
 assert.equal(rgbRange([255,50,30,255,255,50,30,255]),0)
 assert.equal(rgbRange([255,50,30,255,255,240,30,255]),190)
})
