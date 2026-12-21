// Private candidate lists are confined to SCR. Only publish device counts.
import {readFileSync,readdirSync,existsSync,mkdirSync,writeFileSync,renameSync} from 'node:fs'
import {join} from 'node:path'
import {spawnSync} from 'node:child_process'
import {homedir} from 'node:os'
import {matchRoadmap} from './roadmap.js'
const root=process.env.RAW_ROOT||join(homedir(),'code/gear-builder-assets/dossiers')
const site=join(process.env.OUT,'BuilderV3'),work=join(process.env.SCR,'sources')
const read=f=>JSON.parse(readFileSync(f))
const plan=read('../device-dossiers/roadmap/roadmap.json')
const catalog=read(join(site,'catalog.json'))
const measured=matchRoadmap(plan,catalog.shipped)
const folders=readdirSync(root).filter(k=>existsSync(join(root,k,'raw')))
const found=matchRoadmap(plan,folders)
const tasks=plan.devices.filter(d=>!measured.has(d.id)).map(d=>({
 id:d.id,batch:d.batch,folder:found.get(d.id)||null
}))
mkdirSync(work,{recursive:true})
writeFileSync(join(work,'tasks.json'),JSON.stringify(tasks))
const result=spawnSync(process.env.PY||'python3',['lab/source-queue.py',root,work],{stdio:'inherit'})
if(result.status!==0)throw Error('Could not complete the local reference scan')
const summary=read(join(work,'summary.json'))
const path=join(site,'checks/sources.json')
writeFileSync(path+'.next',JSON.stringify(summary,null,2))
renameSync(path+'.next',path)
console.log(summary.totals)
