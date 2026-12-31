// node studio_check.mjs <studio folder> <packet folder> [...]: does the studio accept the packet as it is?
import {pathToFileURL} from 'node:url'
import {mkdtempSync,symlinkSync,readFileSync} from 'node:fs'
import {tmpdir} from 'node:os'
import {join,basename,resolve} from 'node:path'
const [studio,...packets]=process.argv.slice(2).map(p=>resolve(p)),load=f=>import(pathToFileURL(join(studio,f)).href)
const {build}=await load('catalog/build.mjs'),{indexCatalog,recipe,compile}=await load('lab/project.js'),{reshell}=await load('lab/reshell.js'),{wallOpening}=await load('catalog/walls.js'),{wheelProfile}=await load('web/mechanics.js'),{nearestFree,checkLayout}=await load('catalog/fit.js').catch(()=>({}))
let bad=0
for(const p of packets){
 const id=basename(p),notes=[],faults=[]
 try{
  const dir=mkdtempSync(join(tmpdir(),'packet-'));symlinkSync(p,join(dir,id))
  const catalog=build(dir),d=catalog.devices[0],db=indexCatalog(catalog),built=compile(db,recipe(id))
  const wall=d.parts.filter(q=>q.face!=='top'),open=wall.filter(q=>wallOpening(q)).length
  if(built.parts.length!==d.parts.length)faults.push(`${d.parts.length-built.parts.length} controls lost when compiled`)
  const r=reshell(db,recipe(id));if(r.moved.length)faults.push('does not fit its own walls: '+r.moved.map(m=>`${m.id} moved ${m.distance}`).join(', '))
  if(r.missing.length)notes.push('no opening shape for '+r.missing.map(m=>m.id||m.name).join(', '))
  const wheels=built.parts.filter(q=>q.role?.endsWith('.jog'));if(wheels.length)notes.push('wheels '+wheels.map(q=>wheelProfile(q).kind).join('/'))
  if(nearestFree&&checkLayout)for(const q of wall){const c={width:480,depth:240,height:72,parts:[],kind:'custom'},s=nearestFree(c,q,1,0);if(!s)faults.push('no place on a plain case for '+q.id)}
  notes.push(`inventory row [${d.templateCount},${d.parts.length},${open},${wall.length-open}]`)
 }catch(e){faults.push(String(e.message||e).split('\n')[0])}
 bad+=faults.length?1:0;console.log(`${faults.length?'NO':'OK'} ${id}${faults.length?': '+faults.join('; '):''} | ${notes.join(' | ')}`)
}
process.exit(bad?1:0)
