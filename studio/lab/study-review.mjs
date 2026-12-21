// Publish only reviewed, matching study renders. Keep source photos outside the site.
import {readFileSync,writeFileSync,mkdirSync,copyFileSync} from 'node:fs'
import {join} from 'node:path'
import {createHash} from 'node:crypto'
import assert from 'node:assert/strict'
const site=join(process.env.OUT,'BuilderV3'),work=join(process.env.SCR,'studies')
const read=p=>JSON.parse(readFileSync(p))
const sha=f=>createHash('sha256').update(readFileSync(f)).digest('hex')
const reports={}
for(const {id,hash,model,parts} of read(join(work,'BuilderV3/angles/index.json'))){
 const slug=id.slice(6),deck=read(join(site,'archive',slug+'.json'))
 const file=join(work,'BuilderV3',model)
 assert.equal(sha(file),hash)
 assert.deepEqual(read(file.replace(/\.glb$/,'.json')),deck.recipe)
 const path=join(work,'browser/visual',id),view=join(work,'browser/BuilderV3/angles',id)
 const v=read(join(view,'visibility.json')),proof=read(join(path,'index.json'))
 const notes=read(join('lab/reviewed',id+'.json')).inspections.filter(r=>r.model===hash)
 assert.equal(proof.model,hash);assert.equal(proof.rows.length,parts)
 assert.equal(v.sha256,hash);assert.equal(v.views.length,10);assert.deepEqual(v.hidden,[])
 const folder='progress/'+id+'/'+hash.slice(0,12),dest=join(site,folder)
 mkdirSync(dest,{recursive:true})
 const pages=[]
 for(let i=1;i<=proof.pages;i++){
  const img=String(i).padStart(2,'0')+'.jpg',digest=sha(join(path,img))
  const ids=proof.rows.filter(r=>r.page===i).map(r=>r.id)
  assert.ok(ids.length&&notes.some(r=>r.sheets[i]===digest&&ids.every(k=>r.parts.includes(k))))
  copyFileSync(join(path,img),join(dest,img))
  pages.push(folder+'/'+img)
 }
 for(const k of v.views)copyFileSync(join(view,k+'.jpg'),join(dest,k+'.jpg'))
 reports[slug]={hash,parts,folder,pages,views:v.views,notes:notes.at(-1).observation,
   recipe:sha(join(site,'archive',slug+'.json'))}
}
writeFileSync(join(site,'checks/study-views.json'),JSON.stringify(reports,null,2))
