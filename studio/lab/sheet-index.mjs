import {readFileSync,existsSync,mkdirSync,copyFileSync,renameSync} from 'node:fs'
import {join} from 'node:path'
import {createHash} from 'node:crypto'
const hash=path=>createHash('sha256').update(readFileSync(path)).digest('hex')
const read=p=>JSON.parse(readFileSync(p))
export function indexSheets({id,hash:digest,parts},dir,visible,browser=false){
 const src=join(process.env.SCR,browser?'browser/visual':'catalog/visual',id)
 const list=join(src,'index.json')
 if(!existsSync(list))return
 const sheet=read(list)
 if(sheet.model!==digest||sheet.rows.length!==parts||sheet.id!==id)return
 const ids=new Set(Object.keys(visible))
 const out=join(dir,browser?'webgl-sheets':'sheets',digest.slice(0,12))
 const rows=sheet.rows
 if(rows.some((p,i)=>!ids.delete(p.id)||p.page!==1+Math.floor(i/12))||ids.size)return
 mkdirSync(out,{recursive:true})
 const pages=[]
 for(let i=1;i<=sheet.pages;i++){
   const name=String(i).padStart(2,'0')+'.jpg',from=join(src,name),target=join(out,name)
   if(!existsSync(from))return
   const sha=hash(from)
   if(!existsSync(target)||hash(target)!==sha){
    const tmp=target+'.'+process.pid
    copyFileSync(from,tmp)
    if(hash(tmp)!==sha)return
    renameSync(tmp,target)
   }
   pages.push({file:'angles/'+id+(browser?'/webgl-sheets/':'/sheets/')+digest.slice(0,12)+'/'+name,sha,parts:rows.slice((i-1)*12,i*12).map(p=>p.id)})
 }
 const report='lab/reviewed/'+id+'.json'
 const inspections=existsSync(report)?read(report).inspections:[]
 const reviewed=new Set(),notes=[]
 for(const item of inspections){
  if(item.model!==digest)continue
  const selected=Object.entries(item.sheets).filter(([n,h])=>pages[n-1]?.sha===h).map(([n])=>Number(n))
  if(!selected.length)continue
  const number=notes.length
  notes.push({pages:selected,observation:item.observation})
  for(const n of selected){
   const page=pages[n-1]
   if(!page.parts.every(p=>item.parts.includes(p)))continue
   page.parts.forEach(p=>reviewed.add(p))
   ;(page.notes??=[]).push(number)
  }
 }
 return {pages,notes,count:reviewed.size}
}

// Dedicated side cameras can see into a port that projects to only a few
// pixels in the full assembly. Keep these sheets independent of the set above.
export function portSheets({id,hash:digest},dir){
 const base=join(process.env.SCR,'io-replay/final')
 const src=join(base,id),file=join(src,'index.json')
 if(!existsSync(file))return
 const log=read(file)
 if(log.sha256!==digest||!log.views?.length)return
 const names=[...new Set(log.views.map(v=>v.sheet))]
 const key=digest.slice(0,12),prefix='angles/'+id+'/ports/'+key+'/'
 const dest=join(dir,'ports',key)
 mkdirSync(dest,{recursive:true})
 for(const name of [...names,id+'.jpg']){
   const from=name===id+'.jpg'?join(base,name):join(src,name)
   if(!existsSync(from))return
   const target=join(dest,name)
   if(!existsSync(target)){
     const tmp=target+'.'+process.pid
     copyFileSync(from,tmp)
     renameSync(tmp,target)
   }
 }
 return {cover:prefix+id+'.jpg',pages:names.map(n=>({url:prefix+n,parts:log.views.filter(v=>v.sheet===n).map(v=>v.id)}))}
}
