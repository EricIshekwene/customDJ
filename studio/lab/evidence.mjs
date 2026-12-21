import {progress} from './progress.mjs'
import {indexSheets,portSheets} from './sheet-index.mjs'
import {readFileSync,writeFileSync,existsSync,readdirSync,mkdirSync,copyFileSync,renameSync} from 'node:fs'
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
       info.parts=Object.keys(details.parts).length
       info.sheets=indexSheets(info,dir,details.parts)
       info.hidden=details.hidden.length
       info.parts=Object.keys(details.parts).length
       info.coverage=Object.values(details.parts).reduce((n,p)=>n+p.visible.length,0)
     }
    }
   }
   const web=join(process.env.SCR,'browser/BuilderV3/angles',slug)
   const proof=join(web,'visibility.json'),meta=join(web,'views.json')
   const cycles=info.coverage?{folder:'angles/'+slug,renderer:'Blender Cycles',views:info.views,hidden:info.hidden}:null
   info.renderer='Blender Cycles'
   if(existsSync(proof)&&existsSync(meta)){
     const data=read(proof),snap=read(meta)
     if(data.sha256===digest&&snap.source.sha256===digest&&Object.keys(snap.views).length===10){
       const parts=Object.keys(data.parts).length
       const webSheets=indexSheets({...info,parts},dir,data.parts,true)
       const useWeb=!info.coverage||!info.sheets||webSheets?.count>info.sheets.count
       if(webSheets&&(useWeb||cycles)){
         const from='angles/'+slug+'/webgl/'+digest.slice(0,12)+'-'+snap.source.rig.replace(/[^a-z0-9]/gi,'')
         const dest=join(site,from)
         mkdirSync(dest,{recursive:true})
         for(const name of [...Object.keys(snap.views).map(k=>k+'.jpg'),'visibility.json','views.json']){
           const file=join(dest,name)
           if(!existsSync(file)||sha(file)!==sha(join(web,name))){
             const tmp=file+'.'+process.pid
             copyFileSync(join(web,name),tmp)
             renameSync(tmp,file)
           }
         }
         const browser={renderer:'WebGL',folder:from,views:data.views,hidden:data.hidden.length}
         if(useWeb)Object.assign(info,browser,{parts,coverage:Object.values(data.parts).reduce((n,p)=>n+p.visible.length,0),sheets:webSheets})
         // Keep the reviewed proof as the default. A second camera set
         // must describe the same GLB, components and ten orientations.
         const alternate=useWeb?cycles:browser
         if(alternate&&alternate.hidden===0&&info.hidden===0&&alternate.views.length===10&&
            alternate.views.every(v=>info.views.includes(v))){
           const a=read(visible).parts
           if(Object.keys(a).length===parts&&Object.keys(a).every(k=>a[k].source===data.parts[k]?.source))info.alternate=alternate
         }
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
if(existsSync(join(site,'checks/index.json')))progress(site,rows)
