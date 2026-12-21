// Replay the picker against published views and independent per-part depth counts.
import {readFileSync,writeFileSync,existsSync,renameSync} from 'node:fs'
import {join} from 'node:path'
import {createHash} from 'node:crypto'
import assert from 'node:assert/strict'
import {ownerAt,validateMap,preferredAngle,visibleBox} from './part-picker.js'
const root=join(process.env.OUT,'BuilderV3')
const read=p=>JSON.parse(readFileSync(join(root,p)))
const models=new Map(read('angles/index.json').map(m=>[m.id,m]))
const out={}
let views=0,parts=0,points=0
for(const d of read('catalog.json').devices){
 const m=models.get(d.id),base='maps/'+d.id+'/',data=read(base+'index.json')
 assert.equal(data.model,m.hash,d.id)
 assert.deepEqual(data.ids,d.parts.map(p=>p.id))
 const folder=m.folder||'angles/'+d.id
 const ref=read(folder+'/visibility.json')
 assert.equal(ref.sha256,m.hash)
 const found=new Set()
 const preferred=d.parts.map(p=>{
  const sizes=Object.fromEntries(Object.keys(data.views).map(k=>[k,ref.parts[p.id].view[k][4]]))
  assert.ok(Object.hasOwn(sizes,p.face),p.id)
  return preferredAngle(sizes,p.face)
 })
 assert.equal(Object.keys(data.views).length,9)
 for(const [key,v] of Object.entries(data.views)){
  assert.equal(v.image,folder+'/'+key+'.jpg')
  assert.ok(existsSync(join(root,v.image)))
  const buf=readFileSync(join(root,base,v.map))
  assert.equal(v.map,key+'-'+createHash('sha256').update(buf).digest('hex').slice(0,12)+'.json')
  const runs=new Uint32Array(JSON.parse(buf))
  assert.ok(validateMap(runs,v.width*v.height,data.ids.length))
  const area=new Uint32Array(data.ids.length+1)
  let begin=0
  for(let j=0;j<runs.length;j+=2){
    const end=runs[j],owner=runs[j+1]
    if(!area[owner]){
     assert.equal(ownerAt(runs,begin),owner)
     assert.equal(ownerAt(runs,end-1),owner)
     points+=2
    }
    area[owner]+=end-begin
    begin=end
  }
  data.ids.forEach((k,i)=>{
    assert.equal(area[i+1],ref.parts[k].view[key][4],d.id+'/'+k)
    if(preferred[i]===key){
      const box=visibleBox(runs,v.width,i+1)
      assert.ok(box&&box.pixels>=5,d.id+'/'+k+' focus')
      assert.equal(box.pixels,area[i+1])
      assert.ok(box.left>=0&&box.top>=0&&box.bottom<=v.height&&box.right<=v.width)
      found.add(k)
    }
  })
  views++
 }
 assert.equal(found.size,data.ids.length,d.id+' unreachable controls')
 const path=join(root,base,'index.json')
 writeFileSync(path+'.next',JSON.stringify({...data,preferred}))
 renameSync(path+'.next',path)
 parts+=found.size
 out[d.id]={hash:m.hash,parts:found.size,views:9}
}
const totals={models:Object.keys(out).length,parts,views,points}
writeFileSync(join(root,'checks/picker.json'),JSON.stringify({totals,devices:out},null,2))
console.log(totals)
