// A conversion makes a new instrument. Never alter the actual measured preset to
// accommodate the standard floor, cheeks, lid and feet of our rectangular case.
import {caseMin,recipe,compile,addPart,editPart,round,validate} from './project.js'
import {checkLayout,footprint,nearestFree} from '../catalog/fit.js'
import {verticalPanels} from '../catalog/panels.js'
import {openings} from './plate.js'
const up=x=>Math.ceil(x*10-1e-6)/10
export function reshell(db,c){
 const d=compile(db,c)
 if(d.custom)throw Error('Use Resize to change a custom enclosure.')
 const next=recipe('custom',(d.title+' · Custom').slice(0,80))
 next.finish=d.finish
 if(c.look)next.look=structuredClone(c.look)
 const top=d.parts.filter(p=>p.face==='top'),walls=d.parts.filter(p=>p.face!=='top')
 function span(axis,size,start,min){
   const before=Math.max(0,...top.map(p=>2+footprint(p)[size]/2-p[axis]))
   const after=Math.max(0,...top.map(p=>2+footprint(p)[size]/2+p[axis]-start))
   const extent=Math.max(min,up(start+before+after))
   return [extent,round(before+(extent-start-before-after)/2)]
 }
 const [width,x]=span('x','w',d.width,180),[depth,y]=span('y','d',d.depth,caseMin[1])
 const height=up(Math.max(28,d.height,...walls.map(p=>-p.z+footprint(p).d/2+13)))
 next.size=[width,depth,height]
 for(const p of d.parts){
   const group=p.face==='top'?(p.group?'copy-'+p.group:'main'):''
   const name=group?(p.groupName||d.name+' · Top panel'):''
   const id=addPart(next,p.src,p.x+x,p.y+y,p.role,group,name,p.z)
   if(p.paint!=='Original'||p.caption)editPart(next,id,{paint:p.paint,caption:p.caption})
 }
 const moved=[]
 let b=compile(db,validate(db,next)),fit=checkLayout(b)
 // A few exterior fittings can overhang the source's shaped walls. Only the
 // converted shell can relocate them, and the preview names each displacement.
 for(let i=0;!fit.ok&&i<6;i++){
   const issue=fit.issues.find(q=>q.severity==='error')
   const p=b.parts.find(q=>q.id===issue.ids.at(-1))
   if(!p||p.face==='top'||!['bounds','collision','web'].includes(issue.code))break
   const pos=nearestFree(b,p)
   if(!pos)break
   editPart(next,p.id,pos)
   moved.push({name:p.name,id:p.src.id,distance:round(Math.hypot(pos.x-p.x,pos.y-p.y,pos.z-p.z))})
   b=compile(db,validate(db,next));fit=checkLayout(b)
 }
 if(!fit.ok)throw Error(fit.issues.find(q=>q.severity==='error').message)
 const main=openings(b),panels=verticalPanels(b),unresolved=[main,...main.auxiliary,...panels].flatMap(q=>q.skipped)
 const missing=unresolved.map(id=>b.parts.find(p=>p.id===id).name)
 return {next,build:b,moved,missing,wallCount:panels.reduce((n,p)=>n+p.holes.length,0),offset:[x,y]}
}
