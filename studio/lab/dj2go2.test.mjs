import test from 'node:test'
import assert from 'node:assert/strict'
import {build} from '../catalog/build.mjs'
import {checkLayout} from '../catalog/fit.js'
import {openings} from './plate.js'
import {recipe, compile, validate, indexCatalog} from './project.js'
import {reshell} from './reshell.js'

test('Pocket deck keeps two independent four-pad banks, two short pitch controls and three side sockets',()=>{
 const db=indexCatalog(build()), c=recipe('numark-dj2go2-touch')
 const b=compile(db,validate(db,JSON.parse(JSON.stringify(c))))
 assert.ok(checkLayout(b).ok)
 assert.equal(b.parts.length,32)
 assert.deepEqual(openings(b).skipped,[])
 const byId=id=>b.parts.find(p=>p.id===id)
 for(const dir of ['deck_left.','deck_right.']){
   for(let n=1;n<=4;n++)assert.equal(byId(dir+'pad_'+n).role,dir+'pad_'+n)
   assert.equal(byId(dir+'tempo').travel,30)
   assert.equal(byId(dir+'load').role,dir+'load')
 }
 assert.equal(byId('mixer.crossfader').travel,45)
 assert.equal(byId('mixer.ch1_level').role,'mixer.ch1_level')
 assert.equal(byId('mixer.master_level').role,'mixer.main_level')
 assert.equal(byId('mixer.cue_ch2').role,'mixer.cue_ch2')
 const custom=reshell(db,c)
 assert.deepEqual(custom.moved,[])
 assert.equal(custom.wallCount,3)
})
