import {test} from 'node:test'
import {strict as assert} from 'node:assert'
import {Box3,Vector3} from 'three'
import {directions,frameBox,collect} from './contact.js'
import {unzipSync} from 'three/addons/libs/fflate.module.js'
test('all corners stay inside every inspection angle, including rear ports and thin fader caps',()=>{
 assert.equal(Object.keys(directions).length,10)
 for(const [w,h,d] of [[14,1,9],[235,28,235],[1900,139,590],[9,9,20],[2,1,60]]){
  const low=new Vector3(-355,50,143)
  const box=new Box3(low,low.clone().add(new Vector3(w,h,d)))
  for(const key of Object.keys(directions)){
    const cam=frameBox(box,key,1.6)
    for(const x of [0,w])for(const y of [0,h])for(const z of [0,d]){
      const pt=new Vector3(x,y,z).add(low).project(cam)
      assert.ok(pt.toArray().every(x=>Math.abs(x)<1),key)
    }
  }
 }
 assert.throws(()=>frameBox(new Box3(),'top',1.6))
})
test('numbered local archives cover every slot even when source IDs repeat',async()=>{
 const mock={getContext:()=>({fillRect(){},drawImage(){},fillText(){}}),toBlob:cb=>cb(new Blob(['test']))}
 globalThis.document={createElement:()=>({...mock})}
 globalThis.requestAnimationFrame=cb=>setImmediate(cb)
 try{
  const parts=['top','front','rear','left','right'].map((face,i)=>({id:'custom/'+i,face,src:{id:'part',device:'test'}}))
  for(const all of [false,true]){
   const calls=[]
   const options={all,parts,name:'Mock',progress(){},shot:(...args)=>{calls.push(args);return mock},active:()=>true}
   const zip=unzipSync(new Uint8Array(await (await collect(options)).arrayBuffer()))
   const log=JSON.parse(new TextDecoder().decode(zip['index.json']))
   assert.equal(calls.length,10+parts.length*(all?10:3))
   assert.equal(log.reviewed,false)
   assert.equal(log.parts.length,parts.length)
   for(const row of log.parts){
     assert.ok(row.views.includes(row.face))
     assert.ok(row.files.every(k=>zip[k]))
   }
   assert.equal(Object.keys(zip).length,11+parts.length*(all?4:1))
   await assert.rejects(collect({...options,active:()=>false}),{name:'AbortError'})
  }
 }finally{delete globalThis.document;delete globalThis.requestAnimationFrame}
})
