// Exercise every stock model and saved hybrid against one packaged catalog.
// Keep the previous reports intact if any worker fails.
import {spawn} from 'node:child_process'
import {readFileSync,writeFileSync,renameSync,mkdtempSync,rmSync} from 'node:fs'
import {join} from 'node:path'
import {tmpdir} from 'node:os'
import assert from 'node:assert/strict'
const site=join(process.env.OUT,'BuilderV3'),temp=mkdtempSync(join(tmpdir(),'customdj-checks-'))
const examples=['highline','afterhours','studio-mix','four-decks','ivory','vinyl-pair','motor-four','split-decks','rig-io']
const read=f=>JSON.parse(readFileSync(f))
const catalog=read(join(site,'catalog.json'))
const workers=3
const files=Array.from({length:workers},(_,n)=>{
 const f=join(temp,'catalog'+n+'.json')
 writeFileSync(f,JSON.stringify({...catalog,shipped:catalog.shipped.filter((_,i)=>i%workers===n)}))
 return f
})
function run(path,file,extra=[]){
 return new Promise((resolve,reject)=>{
  const child=spawn(process.execPath,['tests/interactions.mjs','--models',join(site,'models'),'--catalog',path,'--out',join(temp,file),...extra],{stdio:'inherit'})
  child.once('error',reject)
  child.once('exit',code=>code===0?resolve():reject(Error(file+' failed, exit '+code)))
 })
}
try{
 const results=await Promise.allSettled(files.map(async(f,i)=>{
  await run(f,'stock'+i+'.json')
  for(let j=i;j<examples.length;j+=workers){
   const id=examples[j]
   await run(join(site,'catalog.json'),id+'.interaction.json',['--recipe',join(site,'examples',id+'.json')])
  }
 }))
 for(const r of results)if(r.status==='rejected')throw r.reason
 const items=files.flatMap((_,i)=>read(join(temp,'stock'+i+'.json')))
 const order=catalog.shipped
 assert.deepEqual(items.map(r=>r.summary.id).sort(),[...order].sort())
 const write=(file,data)=>{
   const dest=join(site,'checks',file),tmp=dest+'.'+process.pid
   writeFileSync(tmp,JSON.stringify(data,null,2)+'\n')
   renameSync(tmp,dest)
 }
 write('interactions.json',items.sort((a,b)=>order.indexOf(a.summary.id)-order.indexOf(b.summary.id)))
 for(const k of examples)write(k+'.interaction.json',read(join(temp,k+'.interaction.json')))
 console.log('Interaction checks passed',items.length,'presets and',examples.length,'mixed assemblies')
}finally{rmSync(temp,{recursive:true,force:true})}
