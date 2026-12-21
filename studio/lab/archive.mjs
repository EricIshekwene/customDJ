// Run the original editor's position resolver off the interactive path.
// A successful translation is still a layout study, never a measured donor.
import {alignDecks} from './deck-starts.js'
import {audition} from './audition.js'
import {build} from 'esbuild'
import {createCanvas,loadImage} from '@napi-rs/canvas'
import {mkdir,readFile,writeFile,readdir,unlink} from 'node:fs/promises'
import {join} from 'node:path'
import {matchRoadmap} from './roadmap.js'
import {compile,indexCatalog,validate} from './project.js'
import {checkLayout} from '../catalog/fit.js'
import {estimate} from '../catalog/price.js'
import {statusOf} from './personalize.js'
import {planPreview} from './modules.js'
const site=join(process.env.OUT||'dist','BuilderV3')
const read=async path=>JSON.parse(await readFile(path))
const bundle=await build({stdin:{contents:"export {buildRecord} from '../app/src/core/library/index.ts';export {previewLegacy} from './legacy/index.js'",resolveDir:process.cwd()},bundle:true,write:false,format:'esm',external:['../store'],minify:true,platform:'browser'})
const {buildRecord,previewLegacy}=await import('data:text/javascript;base64,'+Buffer.from(bundle.outputFiles[0].contents).toString('base64'))
const plan=await read('../device-dossiers/roadmap/roadmap.json'),catalog=await read(join(site,'catalog.json'))
const db=indexCatalog({devices:catalog.devices.filter(d=>catalog.shipped.includes(d.id))})
const list=new Map((await read('../app/src/core/library/data.json')).map(r=>[r.i,r]))
const measured=matchRoadmap(plan,db.devices.keys())
const starts=await read('inspection/deck-starts.json')
const data=[],out=join(site,'archive')
await mkdir(out,{recursive:true})
for(const {id,model,brand,batch,category} of plan.devices){
 if(measured.has(id))continue
 const source=list.get(id)
 const row={id,model,brand,batch,category}
 data.push(row)
 if(source.hd){row.reason=source.hd;continue}
 try{
  const {build:old,report}=buildRecord(source)
  if(report.remaining.length||report.unknown.length)throw Error('Original layout needs review.')
  const start=starts[id]
  const preview=previewLegacy(db,old,start?alignDecks(start,id):undefined)
  if(start)row.start=start
  row.demo=audition(db,preview)
  preview.recipe.name=('Study · '+model).slice(0,80)
  const b=compile(db,validate(db,JSON.parse(JSON.stringify(preview.recipe))))
  if(!checkLayout(b).ok||!b.parts.some(p=>p.face==='top'))throw Error('No usable top controls.')
  if(b.parts.some(p=>!catalog.shipped.includes(p.src.device)))throw Error('Model pending.')
  const cost=estimate(b)
  Object.assign(row,{parts:b.parts.length,assigned:statusOf(b.parts).Playable,omitted:preview.stats.omitted,donors:new Set(b.parts.map(p=>p.src.device)).size,width:b.width,depth:b.depth,price:[cost.low,cost.high]})
  await writeFile(join(out,id+'.json'),JSON.stringify(preview))
  const w=Math.ceil(b.width+8),h=Math.ceil(b.depth+8),k=Math.min(320/w,230/h)
  const svg=planPreview(b).replace('<svg ','<svg xmlns="http://www.w3.org/2000/svg" width="'+w+'" height="'+h+'" ')
  const img=await loadImage(Buffer.from(svg)),canvas=createCanvas(Math.ceil(w*k),Math.ceil(h*k))
  canvas.getContext('2d').drawImage(img,0,0,canvas.width,canvas.height)
  await writeFile(join(out,id+'.webp'),canvas.toBuffer('image/webp',92))
 }catch(e){delete row.parts;row.reason=e.message;console.warn(id,row.reason)}
}
const live=new Set(data.filter(x=>x.parts).map(x=>x.id))
if(!live.size)throw Error('No usable studies')
for(const f of await readdir(out)){
 const [id,ext]=f.split('.')
 if(id!=='index'&&plan.devices.some(d=>d.id===id)&&(ext==='svg'||(!live.has(id)&&['json','webp'].includes(ext))))await unlink(join(out,f))
}
await writeFile(join(out,'index.json'),JSON.stringify(data))
console.log('Measured',measured.size,'layout studies',data.filter(x=>x.parts).length,'pending',data.filter(x=>!x.parts).length)
