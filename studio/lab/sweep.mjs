import {stylusPose,traceStylus} from './arms.js'
// Offline inspection of the same Three scene graph used by the live editor.
import fs from 'node:fs'
import {resolve,join} from 'node:path'
import assert from 'node:assert/strict'
import * as T from 'three'
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js'
import {createCanvas,loadImage} from '@napi-rs/canvas'
import {assembly,unpack,label} from './assembly.js'
import {recipe,compile,indexCatalog,validate,compose,editPart,ref,validRoles} from './project.js'
import {openings} from './plate.js'
import {DeckEngine} from '../web/audio.js'
import {checkLayout} from '../catalog/fit.js'
const site=resolve(process.env.OUT||'dist','BuilderV3')
globalThis.self=globalThis
globalThis.createImageBitmap=async blob=>loadImage(Buffer.from(await blob.arrayBuffer()))
globalThis.document={createElement:type=>{assert.equal(type,'canvas');return createCanvas(8,8)}}
const file=path=>fs.readFileSync(join(site,path))
const cat=JSON.parse(file('catalog.json')),db=indexCatalog(cat),engine=new DeckEngine(4)
const rows=[]
async function device(id){
 const buf=file('models/'+id+'.glb')
 const data=await new GLTFLoader().parseAsync(buf.buffer.slice(buf.byteOffset,buf.byteOffset+buf.length),'')
 return unpack(data,db.devices.get(id))
}
function inspect(b,s){
 engine.mechanicsLayout(b.parts);engine.monitorLayout(b.parts)
 const q=openings(b),all=[q,...q.auxiliary],stock=!b.custom&&!b.parts.some(p=>p.swapped)
 const targets=new Set(all.flatMap(a=>[...a.holes.map(p=>p.id),...a.shared.map(p=>p.id),...a.skipped]))
 assert.equal(targets.size,b.parts.filter(p=>p.face==='top').length)
 assert.equal(s.parts.size,b.parts.length)
 const row={id:b.id,components:b.parts.length,bindings:b.parts.filter(p=>p.role).length,sliders:0,rotors:0,screens:s.screens.length,triangles:0,auxiliary:q.auxiliary.length,openings:all.reduce((n,a)=>n+a.holes.length,0),shared:all.reduce((n,a)=>n+a.shared.length,0),omitted:all.reduce((n,a)=>n+a.skipped.length,0),layout:checkLayout(b).ok}
 for(const [id,{o,p,cap,rotor}] of s.parts){
    assert.equal(o.userData.slot,id)
    assert.ok(validRoles(p).some(([r])=>r===p.role),id+' incompatible '+p.role)
    if(cap)row.sliders++
    if(rotor)row.rotors++
    if(p.axis&&!cap)throw Error(id+' missing sliding cap')
    if(p.role.endsWith('.jog')&&!rotor)throw Error(id+' missing rotor')
    if(!stock)continue
    if(p.face==='top'){
      const x=o.position.x+b.width/2,y=o.position.z+b.depth/2
      assert.ok(Math.hypot(p.x-x,p.y-y)<.05,id+' origin differs from current catalog by '+Math.hypot(p.x-x,p.y-y).toFixed(4)+' mm')
    }
 }
 s.tick(false,0)
 if(stock&&b.parts.some(p=>p.type==='tonearm')){
   assert.equal(s.arms.length,1)
   const rig=s.arms[0],{pivot,platter,rest,ground}=rig
   for(let i=0;i<=100;i++){
     const t=i/100
     const pose=stylusPose(pivot,platter,rest,t,ground),q=traceStylus(pivot,rest,pose)
     assert.ok(Math.abs(q.y-ground)<1e-6)
     assert.ok(Math.abs(q.distanceTo(pivot)-rest.distanceTo(pivot))<1e-6)
     assert.ok(Math.abs(Math.hypot(q.x-platter.x,q.z-platter.z)-(144-83*t))<1e-6)
   }
   const states={L:{time:42,duration:84,playing:true}}
   rig.update(true,states,1)
   assert.equal(rig.progress,1)
   assert.equal(rig.preview.visible,true)
   const head=Array.from(s.parts.values()).find(p=>p.p.type==='headshell')
   if(head)assert.ok(head.o.position.distanceTo(head.pos)>31)
   if(['plx-1000','audio-technica-at-lp140xp'].includes(b.id)){
     s.root.updateMatrixWorld(true)
     let point
     head.o.traverse(o=>{if(label(o)==='Diamond')point=new T.Box3().setFromObject(o,true)})
     const middle=point.getCenter(new T.Vector3())
     assert.ok(Math.abs(middle.y-.44-ground)<.1,'check physical height '+(middle.y-ground))
     assert.ok(Math.abs(Math.hypot(middle.x-platter.x,middle.z-platter.z)-102.5)<.2,'check projected radius')
   }
   s.tick(false,0)
   assert.equal(rig.preview.visible,false)
   if(head)assert.ok(head.o.position.equals(head.pos))
 }
 const rest=new Map(Array.from(s.parts,([id,a])=>[id,a.o.position.clone()]))
 const motion=s.layers.map(([o,base,amount,axis='y'])=>[o,axis,o.position[axis],amount])
 for(const lamp of s.lamps.values()){
   const parts=Array.from(s.parts.values()).filter(o=>o.toggleLamp)
   assert.ok(parts.length>=2,'lamp should also have a switch')
   parts[0].toggleLamp();assert.equal(lamp.node.position.y,0)
   parts[1].toggleLamp();assert.equal(lamp.node.position.y,lamp.travel)
 }
 s.tick(true,1)
 for(const [o,axis,base,mm] of motion)assert.ok(Math.abs(o.position[axis]-base-mm)<.001,label(o)+' did not split')
 s.screens.forEach(draw=>draw())
 s.tick(false,0)
 for(const [o,axis,base] of motion)assert.ok(Math.abs(o.position[axis]-base)<.001,label(o)+' did not return')
 s.root.updateMatrixWorld(true)
 for(const [id,a] of s.parts)assert.ok(a.o.position.equals(rest.get(id)))
 s.root.traverseVisible(o=>{
    assert.ok(o.matrixWorld.elements.every(Number.isFinite),label(o)+' invalid matrix')
    if(o.isMesh)row.triangles+=(o.geometry.index||o.geometry.attributes.position).count/3
 })
 if(stock){
    rows.push(row)
    assert.equal(row.omitted,0)
 }
 return row
}
if(process.argv.includes("--studies")){
// Exercise every translated recipe in the editor's real assembly pipeline.
// This checks geometry and behavior only. Visual review is separate.
const studies=JSON.parse(file('archive/index.json')),pool=new Map(),results=[]
let failed=0
for(const row of studies.filter(d=>d.parts)){
 try{
 const design=validate(db,JSON.parse(file('archive/'+row.id+'.json')).recipe),b=compile(db,design)
 const assets=new Map()
 for(const id of new Set(b.parts.map(p=>p.src.device))){
  if(!pool.has(id))pool.set(id,await device(id))
  const model=pool.get(id)
  pool.delete(id);pool.set(id,model);assets.set(id,model)
 }
 const s=assembly(b,assets,engine)
 try{
 const r=inspect(b,s)
 assert.ok(r.layout&&r.triangles>0)
 assert.equal(r.components,row.parts)
 assert.equal(r.bindings,b.parts.filter(p=>p.role).length)
 assert.ok(file('archive/'+row.id+'.webp').length>400)
 results.push({...r,id:row.id})
 }finally{s.dispose()}
 while(pool.size>10){
    const first=pool.keys().next().value;pool.get(first).dispose();pool.delete(first)
 }
 }catch(e){failed++;console.error(row.id,e.message,e.stack.split('\n')[1])}
 if((failed+results.length)%10===0)console.log('Processed',results.length+failed,'failed',failed)
}
for(const m of pool.values())m.dispose()
console.log('Compiled',results.length,'remaining',failed)
if(failed||!results.length)process.exitCode=1
else fs.writeFileSync(join(site,'checks/studies.json'),JSON.stringify(results))
}else{
let failures=0
for(const id of cat.shipped){
 try{
  const b=compile(db,validate(db,recipe(id))),m=await device(id),s=assembly(b,new Map([[id,m]]),engine)
  inspect(b,s);s.dispose();m.dispose()
 }catch(e){console.error(id,e.message,e.stack.split('\n')[1]);failures++}
}
const club=compose(db,[{device:'cdj-3000',section:'Whole panel',side:'L'},{device:'djm-s11',section:'Whole panel',side:''},{device:'cdj-3000',section:'Whole panel',side:'R'}])
const mixed=recipe('rane-four')
editPart(mixed,'deck_left.jog',ref(db.devices.get('rane-performer').byId.get('deck_left.platter')))
const studio=JSON.parse(file('examples/studio-mix.json'))
for(const design of [club,mixed,studio]){
 const b=compile(db,validate(db,design)),assets=new Map()
 for(const p of b.parts)if(!assets.has(p.src.device))assets.set(p.src.device,await device(p.src.device))
 const s=assembly(b,assets,engine)
 const report=inspect(b,s)
 if(design===studio){
   assert.ok(report.layout)
   assert.equal(report.omitted,0)
   assert.equal(report.screens,7)
   assert.equal(report.rotors,2)
 }
 if(b.custom){
   const glass=[...s.parts.values()].filter(a=>a.p.src.id==='hood.display')
   assert.equal(glass.length,2)
   for(const {o} of glass){
     assert.ok(o.position.y-b.height>14)
     assert.ok(o.rotation.x>.2)
     const lower=new T.Box3().setFromObject(o).min.y
     assert.ok(lower>b.height-.1,'screen intersects panel by '+(b.height-lower))
   }
   assert.equal(s.root.children.filter(o=>o.name.startsWith('Display mount')).length,2)
 }else assert.equal(s.parts.get('deck_left.jog').p.role,'deck_left.jog')
 console.log('Hybrid',report)
 s.dispose()
 for(const v of assets.values())v.dispose()
}
console.log('Assemblies',rows.length,'failures',failures)
for(const key of Object.keys(rows[0]||{}).filter(k=>k!=='id'))console.log(key,rows.reduce((n,r)=>n+Number(r[key]),0))
if(failures||rows.length!==cat.shipped.length||cat.shipped.length!==cat.devices.length)process.exitCode=1
else fs.writeFileSync(join(site,'checks/assemblies.csv'),[Object.keys(rows[0]),...rows.map(r=>Object.values(r))].map(a=>a.join(',')).join('\n')+'\n')
}
