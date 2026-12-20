import {indexSheets,portSheets} from './sheet-index.mjs'
import {readFileSync,writeFileSync,existsSync,readdirSync,copyFileSync,renameSync} from 'node:fs'
import {createHash} from 'node:crypto'
import {join} from 'node:path'
const site=join(process.env.OUT,'BuilderV3'),root=join(site,'angles')
const read=file=>JSON.parse(readFileSync(file)),sha=f=>createHash('sha256').update(readFileSync(f)).digest('hex')
const catalog=read(join(site,'catalog.json')).devices
const rows=[]
for(const folder of ['models','examples']){
 for(const file of readdirSync(join(site,folder)).filter(f=>f.endsWith('.glb')&&f!=='rig-layers.glb')){
   const slug=file.slice(0,-4),dev=catalog.find(d=>d.id===slug)
   const model=join(site,folder,file),dir=join(root,slug),digest=sha(model)
   const info={id:slug,model:folder+'/'+file,hash:digest,title:dev?.name||read(join(site,folder,slug+'.json')).name||slug,stock:!!dev}
   const dimensions=join(process.env.SCR,'inspection/parts',slug+'.parts.json')
   if(existsSync(dimensions)){
    const audit=read(dimensions)
    if(audit.modelSha256===digest){
      copyFileSync(dimensions,join(site,'checks',slug+'.parts.json'))
      info.flagged=audit.flagged
    }
   }
   const view=join(dir,'views.json')
   const visible=join(dir,'visibility.json')
   info.parts=dev?.parts.length
   if(existsSync(view)&&read(view).source.sha256===digest){
    info.views=Object.keys(read(view).views)
    if(info.views.length===10&&existsSync(visible)){
     const details=read(visible)
     if(details.sha256===digest){
       info.sheets=indexSheets(info,dir,details.parts)
       info.hidden=details.hidden.length
       info.parts=Object.keys(details.parts).length
       info.coverage=Object.values(details.parts).reduce((n,p)=>n+p.visible.length,0)
     }
    }
   }
   info.ports=portSheets(info,dir)
   rows.push(info)
 }
}
writeFileSync(join(root,'index.'+process.pid+'.part'),JSON.stringify(rows))
renameSync(join(root,'index.'+process.pid+'.part'),join(root,'index.json'))
console.log(rows.length,'models,',rows.filter(q=>q.coverage).length,'have completed ten angles,',rows.reduce((n,r)=>n+(r.views?.length||0),0),'renders,',rows.filter(q=>q.coverage).reduce((n,r)=>n+r.parts,0),'components tested')
for(const name of ['inspect.html','inspect.js'])if(existsSync('lab/'+name))copyFileSync('lab/'+name,join(site,name))
