import assert from 'node:assert/strict'
import test from 'node:test'
import {build} from '../catalog/build.mjs'
import {checkLayout} from '../catalog/fit.js'
import {compile, indexCatalog, recipe, validate} from './project.js'
const id='playdifferently-model-1'
const db=indexCatalog(build(undefined,k=>k===id))
const b=compile(db,validate(db,recipe(id)))
test('MODEL 1 elevation sets the panel size, six rails and 40 rear fittings',()=>{
  assert.deepEqual([b.width,b.depth,b.height],[320,360,86])
  assert.deepEqual(b.parts.filter(p=>p.axis).map(p=>p.travel),Array(6).fill(60))
  assert.equal(b.parts.filter(p=>p.face==='rear').length,40)
  assert.equal(b.parts.filter(p=>p.face==='top').length,125)
  assert.ok(checkLayout(b).ok)
})
test('MODEL 1 keeps extra channels and secondary cue paths independent of the four audio decks',()=>{
  const live=b.parts.filter(p=>p.role)
  assert.equal(live.length,20)
  assert.equal(new Set(live.map(p=>p.role)).size,live.length)
  assert.deepEqual(live.filter(p=>/ch[56]|cue_b|aux\d|\.return/.test(p.src.id)),[])
})
