import {recipe,addPart,compose,compile,validate,mapping,round} from './project.js'
import {checkLayout} from '../catalog/fit.js'
import {verticalPanels} from '../catalog/panels.js'
import {openings} from './plate.js'

// Align complete units on a common datum and transfer their wall hardware
// with the original x/z pitch. A separate display study carries tilted pods.
export function joinedCase(db,slots){
  if(slots.some(s=>s.section!=='Whole panel'))throw Error('Choose Whole panel for each source to include its connections.')
  const c=compose(db,slots),sources=slots.map(s=>db.devices.get(s.device))
  const gap=20
  if(sources.reduce((n,d)=>n+d.parts.length,0)>400)throw Error('Choose fewer panels to keep the assembly under 401 parts.')
  const backs=sources.map(d=>{
    const plan=openings(compile(db,recipe(d.id)))
    return Math.max(0,...plan.auxiliary.map(p=>-p.rear))
  })
  const depth=Math.ceil(Math.max(...sources.map((d,i)=>d.depth+backs[i]))+34)
  const width=Math.ceil(sources.reduce((v,d)=>v+d.width+gap,gap))
  c.size=[width,depth,Math.ceil(Math.max(88,...sources.map(d=>d.height))+8)]
  if(width>1800||depth>850)throw Error('Choose smaller panels to fit the 1,800 × 850 mm case limit.')
  let x=gap
  sources.forEach((d,i)=>{
    const y=round((depth-d.depth+backs[i])/2)
    for(const entry of c.extra){
      if(entry.group!=='s'+i)continue
      const p=db.lookup(entry)
      entry.x=round(x+p.x)
      entry.y=round(y+p.y)
    }
    for(const p of d.parts.filter(p=>p.face!=='top')){
      if((p.face==='left'&&i!==0)||(p.face==='right'&&i!==sources.length-1))
        throw Error(d.name+' has side hardware on an inside edge. Move it to the outside or add ports individually.')
      addPart(c,p,p.x+x,p.y+y,mapping(p,d,slots[i].side),'','',p.z)
    }
    x+=d.width+gap
  })
  const b=compile(db,validate(db,c))
  const fit=checkLayout(b)
  if(!fit.ok)throw Error(fit.issues.find(x=>x.severity==='error').message)
  const top=openings(b)
  const skipped=[top,...top.auxiliary,...verticalPanels(b)].flatMap(p=>p.skipped)
  if(skipped.length)throw Error('This layout needs '+skipped.length+' special mounts. Add those connections individually.')
  return c
}
