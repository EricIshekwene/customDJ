import {mountedPreview} from './mounted-preview.mjs'
import {checkImages} from './print-pixels.mjs'
import {requirePrintCheck} from './print-check.js'
import {editions} from './editions.js'
import {createHash} from 'node:crypto'
import {compose,indexCatalog,mapping} from './project.js'
import fs from 'node:fs'
import path from 'node:path'
import {createCanvas,loadImage} from '@napi-rs/canvas'
import {build} from '../catalog/build.mjs'
import {build as bundle} from 'esbuild'
const folder=process.env.SCR||'.build/v3',site=path.resolve(process.env.OUT||'dist','BuilderV3')
const exists=fs.existsSync
const copy=(src,to)=>fs.copyFileSync(src,path.join(site,to))
for(const sub of ['models','thumbs','progress','checks','parts','examples'])fs.mkdirSync(path.join(site,sub),{recursive:true})
const cat=build(undefined,id=>id==='rane-performer'||exists(path.join(folder,'factory/dist',id+'.glb'))||exists(path.join(site,'models',id+'.glb')))
const finish=path.join(folder,'inspection/finish/release')
const manifest=exists(path.join(finish,'manifest.json'))?JSON.parse(fs.readFileSync(path.join(finish,'manifest.json'))):{}
const sha=file=>createHash('sha256').update(fs.readFileSync(file)).digest('hex')
fs.mkdirSync(path.join(site,'finishes'),{recursive:true})
for(const file of ['manifest.json','surface.json','comparison.json'])if(exists(path.join(finish,file)))copy(path.join(finish,file),'finishes/'+file)
const shipped=[]
const angleIndex=path.join(site,'angles/index.json')
const captures=new Map((exists(angleIndex)?JSON.parse(fs.readFileSync(angleIndex)):[]).map(o=>[o.id,o]))
const performer=path.join(folder,'inspection/performer/build')
// Validate every candidate before writing any of the new model files.
const inscriptions={}
for(const d of cat.devices){
 const model=d.id+'.glb'
 const source=d.id==='rane-performer'?path.join(performer,'Twin.glb'):path.join(folder,'factory/dist',model)
 const target=path.join(site,'models',model)
 const file=exists(source)&&(!exists(target)||fs.statSync(source).mtimeMs>fs.statSync(target).mtimeMs)?source:target
 if(!exists(file))continue
 const bytes=fs.readFileSync(file)
 const parts=d.parts
 inscriptions[d.id]={...requirePrintCheck(bytes,d.id,parts),images:await checkImages(bytes,parts,d.id),sha256:sha(file)}
 if(manifest[d.id]?.sourceSha256===inscriptions[d.id].sha256){
   const variant=path.join(finish,model)
   if(exists(variant)&&manifest[d.id].variantSha256===sha(variant))requirePrintCheck(fs.readFileSync(variant),d.id+' finish',parts)
 }
}
fs.writeFileSync(path.join(site,'checks','inscriptions.json'),JSON.stringify(inscriptions,null,2))
for(const d of cat.devices){
 for(const part of d.parts.filter(p=>p.type==='tonearm')){
    let spec
    JSON.parse(fs.readFileSync('../device-dossiers/'+d.id+'/dossier.json','utf8'),(key,v)=>{if(key==='tonearm'&&v?.arm_axis_h_mm)spec=v;return v})
    const tip=spec.rest_stylus||spec.stylus_if_fitted
    const [endX,endY]=spec.tube_path_rest_xy.points.at(-1)
    part.arm={axis:spec.arm_axis_h_mm.v,dx:tip.x-part.x,dy:tip.y-part.y,endX:endX-part.x,endY:endY-part.y,source:tip.c}
 }
 const f=d.id+'.glb',target='models/'+f
 const file=d.id==='rane-performer'?path.join(performer,'Twin.glb'):path.join(folder,'factory/dist',f)
 if(exists(file)&&(!exists(path.join(site,target))||fs.statSync(file).mtimeMs>fs.statSync(path.join(site,target)).mtimeMs)){
  const buf=fs.readFileSync(file)
  if(buf.length===buf.readUInt32LE(8)&&buf.toString('ascii',0,4)==='glTF')fs.writeFileSync(path.join(site,target),buf)
 }
 if(exists(path.join(site,target)))shipped.push(d.id)
 if(manifest[d.id]&&manifest[d.id].sourceSha256===sha(path.join(site,target))&&manifest[d.id].variantSha256===sha(path.join(finish,f))){
   copy(path.join(finish,f),'finishes/'+f)
   d.refined=true
 }
 const sheet=path.join(folder,'parts',d.id+'.png'),asset=path.join(site,'parts',d.id+'.webp')
 if(exists(sheet)&&(!exists(asset)||fs.statSync(sheet).mtimeMs>fs.statSync(asset).mtimeMs)){
    try{
     const img=await loadImage(sheet)
     if(img.width!==1760||img.height!==136*Math.ceil(d.parts.length/10))throw Error('source or size mismatch')
     const c=createCanvas(img.width,img.height)
     c.getContext('2d').drawImage(img,0,0)
     fs.writeFileSync(asset,c.toBuffer('image/webp',91))
    }catch(e){console.log('Pending sheet',d.id,e.message)}
 }
 const index=path.join(folder,'catalog/visual',d.id,'index.json')
 if(!exists(sheet)&&exists(index))fs.writeFileSync(asset,await mountedPreview(site,index,d,inscriptions[d.id].sha256))
 d.sheet=exists(asset)
 d.earlier=['jpg','png'].some(ext=>exists('../device-dossiers/'+d.id+'/model/renders/top.'+ext))?'original':exists(path.join(folder,'factory/check/stage1',d.id+'-top.jpg'))?'draft':'none'
 for(const shot of ['hero','top']){
   const out=path.join(site,'thumbs',d.id+'-'+shot+'.webp')
   if(exists(out)&&!process.env.FRESH)continue
   const shotSet=captures.get(d.id)
   const current=shotSet?.hash===inscriptions[d.id]?.sha256&&shotSet?.coverage&&path.join(site,shotSet.folder||'angles/'+d.id,shot==='top'?'top.jpg':'front-left.jpg')
   const src=[current,shot==='top'&&d.id!=='rane-performer'&&path.join(folder,'factory/check',d.id+'-top.jpg'),shot==='hero'&&d.id!=='rane-performer'&&path.join(folder,'factory/preview',d.id+'.jpg'),shot==='hero'&&d.id!=='rane-performer'&&path.join(folder,'factory/check',d.id+'-hero.jpg'),d.id==='rane-performer'&&path.join(performer,shot==='top'?'overhead.jpg':'hero.jpg'),...['jpg','png'].map(ext=>'../device-dossiers/'+d.id+'/model/renders/'+shot+'.'+ext)].find(f=>f&&exists(f))
   if(!src){console.warn('Missing preview',d.id,shot);continue}
   const img=await loadImage(src),width=shot==='hero'?440:760,height=Math.round(width*img.height/img.width)
   const c=createCanvas(width,height),ctx=c.getContext('2d')
   ctx.imageSmoothingQuality='high';ctx.drawImage(img,0,0,width,height)
   fs.writeFileSync(out,c.toBuffer('image/webp',86))
 }
}
fs.writeFileSync(path.join(site,'catalog.json'),JSON.stringify({...cat,shipped}))
for(const name of ['rig-io.json','rig-io.report.json','rig-io.step','rig-io.display.step','rig-io.walls.step']){
 const src=path.join(folder,'catalog/cad',name)
 if(exists(src))copy(src,'examples/'+name)
}
for(const name of ['summary.csv','REPORT.md','REVIEW.md','changes.csv','ranked.csv','residuals.csv',...shipped.map(id=>id+'.json')]){
 const src=path.join(folder,'inspection/dist',name)
 if(exists(src))copy(src,'checks/'+name)
}
// Regenerate top-panel functions as the live engine gains controls. Preserve
// hand-placed jack locations and reject stale source geometry.
const rigFile=path.join(site,'examples/rig-io.json')
if(exists(rigFile)){
 const rig=JSON.parse(fs.readFileSync(rigFile))
 const db=indexCatalog(cat)
 const club=compose(db,[{device:'cdj-3000',section:'Whole panel',side:'L'},{device:'djm-s11',section:'Whole panel'},{device:'cdj-3000',section:'Whole panel',side:'R'}])
 for(const slot of club.extra){
   const e=rig.extra.find(q=>q.uid===slot.uid)
   if(!e||e.device!==slot.device||e.part!==slot.part||e.x!==slot.x||e.y!==slot.y)throw Error('Recheck the measured club rig before export')
   e.role=slot.role
 }
 for(const e of rig.extra){
   const p=db.lookup(e)
   if(p.face!=='top'&&!e.role)e.role=mapping(p,db.devices.get(e.device))
 }
 fs.writeFileSync(rigFile,JSON.stringify(rig,null,2)+'\n')
}
for(const name of ['effects-render','monitor-render','mechanics-render'])if(exists('tests/'+name+'.html')){
 copy('tests/'+name+'.html','checks/'+name+'.html')
 await bundle({entryPoints:['tests/'+name+'.js'],bundle:true,format:'esm',minify:true,outfile:path.join(site,'checks/'+name+'.js')})
}
const ele=path.join(folder,'inspection/verify/elevations.json')
if(exists(ele))copy(ele,'checks/elevations.json')
const surface=path.join(folder,'inspection/verify/surface.json')
if(exists(surface))copy(surface,'checks/surface.json')
const wheels=path.join(folder,'factory/wheel-audit.json')
if(exists(wheels))copy(wheels,'checks/wheel-audit.json')
const report=path.join(folder,'inspection/dist/index.json')
if(exists(report))copy(report,'checks/index.json')
else fs.writeFileSync(path.join(site,'checks/index.json'),'{}')
copy('assets/BarlowCondensed-600.woff2','BarlowCondensed-600.woff2')
copy('assets/OFL-BarlowCondensed.txt','OFL-BarlowCondensed.txt')
for(const dependency of ['three','camera-controls'])copy('node_modules/'+dependency+'/LICENSE',dependency+'-LICENSE.txt')
copy('V3-PLAN.md','Plan.md')
console.log('Published locally',shipped.length,'3D assemblies',cat.counts)
if(exists('lab/main.js')){
 await bundle({entryPoints:['lab/player.js'],bundle:true,format:'esm',minify:true,outfile:path.join(site,'player.js')})
 await bundle({entryPoints:['lab/main.js'],bundle:true,format:'esm',minify:true,outfile:path.join(site,'app.js')})
 for(const p of ['index.html','ui.css'])copy('lab/'+p,p)
}
for(const id of ['rane-four','djm-s11','cdj-3000','ddj-flx10','ddj-rev7','ddj-flx4','djm-a9','opus-quad','plx-1000','plx-crss12','sl-1200mk7','technics-sl-1200gr2','ddj-flx6','ddj-grv6','omnis-duo','prime-4-plus','rane-twelve-mkii','sc6000-prime','traktor-s4-mk3','xdj-xz']){
 for(const view of ['hero','top','front','rear','wheel','lamp','transport','jog','cdj','hood','meter','paddle','headshell','bearing']){
   for(const stage of ['stage1','stage2','']){
     const name=id+'-'+view+'.jpg',file=path.join(folder,'factory/check',stage,name)
     if(exists(file))copy(file,'progress/'+(stage?stage+'-':'')+name)
   }
 }
}
for(const [prefix,src] of [['old-','before-proof'],['','final']]){
 const folder4=path.join(folder,'sticker',src,'ddj-flx4')
 if(!exists(path.join(folder4,'index.json')))continue
 if(!prefix&&JSON.parse(fs.readFileSync(path.join(folder4,'index.json'))).sha256!==inscriptions['ddj-flx4'].sha256)continue
 for(const view of ['top','angle'])copy(path.join(folder4,'transport-left-'+view+'.jpg'),'progress/'+prefix+'ddj-flx4-'+view+'.jpg')
}
for(const f of ['review.html','review.js'])if(exists('lab/'+f))copy('lab/'+f,f)
for(const shot of ['jog','mixer','faders','pads','lens']){
 const file=path.join(performer,shot+'.jpg')
 if(exists(file))copy(file,'progress/'+shot+'.jpg')
}

const launched=editions.filter(([id])=>exists(path.join(site,'progress',id+'-hero.jpg')))
fs.writeFileSync(path.join(site,'examples/editions.json'),JSON.stringify(launched))
const films=[]
for(const name of ['four','performer']){
 const dir=path.join(folder,'motion',name)
 const ck=path.join(dir,'motion-check.json')
 if(!exists(ck)||!exists(path.join(dir,name+'.blend')))continue
 const data=JSON.parse(fs.readFileSync(ck))
 fs.mkdirSync(path.join(site,'motion'),{recursive:true})
 const target='motion/'+name
 copy(ck,target+'.json')
 copy(path.join(dir,name+'.blend'),target+'.blend')
 const stills=[]
 for(const frame of [1,35,70,108,156]){
  const f=path.join(dir,'checks',String(frame).padStart(4,'0')+'.jpg')
  if(!exists(f))continue
  copy(f,target+'-'+frame+'.jpg');stills.push(frame)
 }
 const video=path.join(dir,name+'.mp4')
 let movie=false
 if(exists(video)){
   const buf=fs.readFileSync(video)
   if(buf.includes('moov')&&buf.includes('mdat')){
    copy(video,target+'.mp4')
    movie=true
   }
 }
 films.push({name,movie,stills,...data})
}
fs.writeFileSync(path.join(site,'checks/motion.json'),JSON.stringify(films))
