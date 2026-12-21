import {createHash} from 'node:crypto'
import {editions,edition} from './editions.js'
// Exercise the same GLB writer as the Export menu, including texture handling.
import fs from 'node:fs'
import {resolve,join} from 'node:path'
import assert from 'node:assert/strict'
import * as T from 'three'
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js'
import {Image,createCanvas,loadImage} from '@napi-rs/canvas'
import {assembly,unpack} from './assembly.js'
import {recipe,compile,indexCatalog,validate,compose,editPart,ref} from './project.js'
import {DeckEngine} from '../web/audio.js'
import {checkLayout} from '../catalog/fit.js'
import {verticalPanels} from '../catalog/panels.js'
const site=resolve(process.env.OUT||'dist','BuilderV3'),dest=process.argv[2]==='--presets'?join(process.env.SCR,'export-check'):join(site,'examples')
globalThis.self=globalThis
globalThis.HTMLImageElement=Image
globalThis.HTMLCanvasElement=createCanvas(1,1).constructor
globalThis.FileReader=class{async readAsArrayBuffer(blob){this.result=await blob.arrayBuffer();this.onloadend()}}
globalThis.createImageBitmap=async blob=>loadImage(Buffer.from(await blob.arrayBuffer()))
globalThis.document={createElement:type=>{assert.equal(type,'canvas');const c=createCanvas(8,8);Object.defineProperty(c,'data',{value:undefined});return c}}
const file=path=>fs.readFileSync(join(site,path))
const db=indexCatalog(JSON.parse(file('catalog.json'))),engine=new DeckEngine(4)
const parse=buf=>new GLTFLoader().parseAsync(buf.buffer.slice(buf.byteOffset,buf.byteOffset+buf.length),'')
async function exportDesign(name,design,split=false,folder=dest){
 const b=compile(db,validate(db,design)),assets=new Map()
 const fit=checkLayout(b)
 if(!fit.ok)throw Error(fit.issues.find(q=>q.severity==='error').message)
 for(const id of new Set([...b.parts.map(p=>p.src.device),...b.custom?[]:[b.id]])){
  assets.set(id,unpack(await parse(file('models/'+id+'.glb')),db.devices.get(id)))
 }
 engine.mechanicsLayout(b.parts);engine.monitorLayout(b.parts)
 const s=assembly(b,assets,engine)
 if(name==='vinyl-pair')assert.equal(s.arms.length,2)
 s.tick(false,split?1:0)
 const walls=verticalPanels(b)
 if(b.custom)assert.equal(walls.flatMap(a=>a.skipped).length,0)
 for(const {p,o} of s.parts.values())if(b.custom&&p.face!=='top'){
   const n=new T.Vector3(0,1,0).applyQuaternion(o.quaternion)
   const want={left:[-1,0,0],right:[1,0,0],rear:[0,0,-1],front:[0,0,1]}[p.face]
   assert.ok(n.distanceTo(new T.Vector3(...want))<.001,p.id+' orientation')
 }
 const glb=Buffer.from(await (await s.export()).arrayBuffer())
 const view=await parse(glb)
 const bounds=new T.Box3().setFromObject(view.scene),size=bounds.getSize(new T.Vector3()).multiplyScalar(1000)
 const ids=new Set()
 view.scene.traverse(o=>{if(o.userData.slot)ids.add(o.userData.slot)})
 assert.equal(ids.size,b.parts.length)
 assert.ok(size.x>=b.width-2&&size.x<b.width+250)
 console.log(name,ids.size,'controls,',size.toArray().map(x=>x.toFixed(1)).join(' × '),'mm,',glb.length,'bytes')
 fs.writeFileSync(join(folder,name+'.glb'),glb)
 if(!split)fs.writeFileSync(join(folder,name+'.json'),JSON.stringify(design,null,2)+'\n')
 s.dispose()
 for(const a of assets.values())a.dispose()
}
if(process.argv[2]==='--studies'){
 // Use a separate inspection index so layout studies cannot become donors.
 const base=join(process.env.SCR,'studies','BuilderV3')
 for(const name of ['examples','angles'])fs.mkdirSync(join(base,name),{recursive:true})
 fs.copyFileSync(join(site,'catalog.json'),join(base,'catalog.json'))
 const rows=[]
 for(const s of JSON.parse(file('archive/index.json')).filter(d=>d.start)){
   const id='study-'+s.id,model='examples/'+id+'.glb'
   const spec=JSON.parse(file('archive/'+s.id+'.json'))
   await exportDesign(id,spec.recipe,false,join(base,'examples'))
   const hash=createHash('sha256').update(fs.readFileSync(join(base,model))).digest('hex')
   rows.push({id,model,hash,title:s.model,parts:s.parts})
 }
 fs.writeFileSync(join(base,'angles/index.json'),JSON.stringify(rows))
 process.exitCode=0
}else{
const mixed=recipe('rane-four','Four with motorized platters')
for(const wing of ['left','right'])editPart(mixed,'deck_'+wing+'.jog',ref(db.devices.get('rane-performer').byId.get('deck_'+wing+'.platter')))
const rig=JSON.parse(file('examples/rig-io.json'))
const hybrid=compose(db,[{device:'rane-performer',section:'Left deck',side:'L'},{device:'djm-s11',section:'Whole panel'},{device:'rane-four',section:'Right deck',side:'R'}])
hybrid.name='Split decks'
const demos={...Object.fromEntries(editions.map(([id])=>[id,edition(db,id)])),'rig-io':rig,'rig-layers':rig,'motor-four':mixed,'split-decks':hybrid}
if(process.argv[2]==='--presets'){
 fs.mkdirSync(dest,{recursive:true})
 for(const id of process.argv.slice(3)){
  if(!db.devices.has(id))throw Error('Missing preset '+id)
  await exportDesign(id,recipe(id,id))
 }
}else for(const id of process.argv.slice(2).length?process.argv.slice(2):Object.keys(demos))await exportDesign(id,demos[id],id==='rig-layers')
}
