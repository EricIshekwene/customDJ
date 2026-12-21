// Rigid section editing works in design-space mm. Native overlaps only survive
// when the original relative placement of two parts is preserved (see fit.js).
import {box,groups,round,addPart,recipe,mapping,compile,validate,prefix,sides,removePart,editPart} from './project.js'
import {checkLayout,footprint,clearance} from '../catalog/fit.js'
export const groupsIn=build=>Array.from(new Set(build.parts.map(p=>p.group).filter(Boolean)),key=>{
 const parts=build.parts.filter(p=>p.group===key)
 return {key,name:parts[0].groupName,parts,box:box(parts)}
})
const position=(p,x,y)=>({...p,x:round(x),y:round(y)})
export function remap(role,side){
 if(!side)return role
 const n=sides.indexOf(side)+1
 return role.replace(/^deck_(left|right|c|d)\./,prefix(side)).replace(/^mixer\.(fader_ch|cue_ch|ch)[1-4](_|$)/,(_,id,end)=>'mixer.'+id+n+end)
}
export function shift(c,items,dx,dy){
 if(!Number.isFinite(dx+dy))throw Error('Choose a valid displacement.')
 const ids=new Set(items.map(p=>p.id))
 for(const row of c.extra){
   if(!ids.has(row.uid))continue
   row.x=round(row.x+dx);row.y=round(row.y+dy)
   const mod=c.edits[row.uid]
   if(mod?.x!==undefined)mod.x=round(mod.x+dx)
   if(mod?.y!==undefined)mod.y=round(mod.y+dy)
 }
}
export function changeSection(c,items,action,value){
 const next=structuredClone(c)
 if(action==='move')shift(next,items,...value)
 if(action==='remove')for(const p of items)removePart(next,p)
 if(action==='deck')for(const p of items)editPart(next,p.id,{role:remap(p.role,value)})
 if(action==='color')for(const p of items)editPart(next,p.id,{paint:value})
 return next
}
function newKey(c){
 let i=0
 const taken=new Set(c.extra.map(p=>p.group))
 while(taken.has('s'+i))i++
 return 's'+i
}
function openPlace(d,items,bounds){
 const other=d.parts.filter(p=>p.face==='top').map(footprint)
 const pieces=items.map(p=>footprint(p))
 const extra=2
 // Start near the center, then try integer millimetres close to all edges.
 const xs=new Set([extra,round((d.width-bounds.w)/2),round(d.width-extra-bounds.w)])
 const ys=new Set([extra,round((d.depth-bounds.d)/2),round(d.depth-extra-bounds.d)])
 for(const p of other){
  xs.add(round(p.x+p.w/2+extra));xs.add(round(p.x-p.w/2-extra-bounds.w))
  ys.add(round(p.y+p.d/2+extra));ys.add(round(p.y-p.d/2-extra-bounds.d))
 }
 const range=(a,size,extent)=>[...a].filter(x=>x>=extra&&x+extent<=size-extra).sort((x,y)=>Math.abs(2*x+extent-size)-Math.abs(2*y+extent-size)).slice(0,45)
 for(const x of range(xs,d.width,bounds.w))for(const y of range(ys,d.depth,bounds.d)){
   const dx=x-bounds.x,dy=y-bounds.y
   const coarse=other.filter(q=>Math.abs(q.x-x-bounds.w/2)<(q.w+bounds.w)/2+extra&&Math.abs(q.y-y-bounds.d/2)<(q.d+bounds.d)/2+extra)
   if(pieces.every(a=>{
     const b=position(a,a.x+dx,a.y+dy)
     return coarse.every(q=>clearance(b,q)>=.8)
   }))return [dx,dy]
 }
 throw Error('No clear space found on this faceplate. Extend a side or use a smaller section.')
}
export function appendSection(db,c,{device,section,side='',placement='right',items,name}){
 const d=compile(db,c)
 const donor=db.devices.get(device)
 const parts=items||groups(donor).find(([k])=>k===section)?.[1]
 if(!parts?.length||parts.some(p=>p.face!=='top'))throw Error('Choose a complete top section.')
 if(c.extra.length+parts.length>400)throw Error('This would exceed 400 added parts.')
 const bounds=box(parts),next=structuredClone(c)
 let dx,dy
 if(placement==='inside'){
   ;[dx,dy]=openPlace(d,parts,bounds)
 }else{
   if(!d.custom)throw Error('This enclosure is fixed. Try placing within it or use Combine to rebuild the panel.')
   const stack=placement==='rear'||placement==='front'
   const w=Math.ceil(bounds.w+24),z=Math.ceil(bounds.d+26)
   const h=stack?d.depth+z:Math.max(d.depth,z)
   const dw=stack?Math.max(d.width,w):d.width+w
   const px=stack?round((dw-d.width)/2):placement==='left'?w:0
   const py=stack?(placement==='rear'?z:0):round((h-d.depth)/2)
   if(dw>1800||h>850)throw Error('This would exceed 1,800 × 850 mm.')
   next.size=[dw,h,d.height]
   shift(next,d.parts.filter(p=>p.face==='top'),px,py)
   shift(next,d.parts.filter(p=>['front','rear'].includes(p.face)),px,0)
   shift(next,d.parts.filter(p=>['left','right'].includes(p.face)),0,py)
   dx=round((stack?(dw-bounds.w)/2:(placement==='left'?0:d.width)+12)-bounds.x)
   dy=round((stack?(placement==='rear'?0:d.depth)+13:(h-bounds.d)/2)-bounds.y)
 }
 const group=newKey(next),groupName=name||donor.name+' · '+section
 for(const p of parts){
   const src=p.src||p
   const role=remap(p.role??mapping(src,donor,side),side&&(!section||section.startsWith('Channel '))?side:'')
   const id=addPart(next,src,p.x+dx,p.y+dy,role,group,groupName)
   if(p.caption)editPart(next,id,{caption:p.caption})
   if(p.paint&&p.paint!=='Original')editPart(next,id,{paint:p.paint})
 }
 const b=compile(db,validate(db,next))
 const report=checkLayout(b)
 if(!report.ok)throw Error(report.issues.find(i=>i.severity==='error').message)
 return {next,build:b,group}
}
export function planPreview(build,which=''){
 const nodes=[]
 for(const p of build.parts.filter(p=>p.face==='top')){
  const {w,d,r}=footprint(p),color=which?(p.group===which?'#3e5fff':'#b8c0cf'):['#647eb1','#243653','#427884','#805ba6','#456c92','#375da5'][Number(p.group.slice(1))%6]||'#3e63cb'
  nodes.push('<rect x="'+round(p.x-w/2)+'" y="'+round(p.y-d/2)+'" width="'+w+'" height="'+d+'" rx="'+(r||2)+'" fill="'+color+'"/>')
 }
 return '<svg class="plan-preview" aria-label="Proposed layout seen from above" viewBox="-4 -4 '+(build.width+8)+' '+(build.depth+8)+'"><rect fill="#fff" stroke="#c7cdd9" stroke-width="2" width="'+build.width+'" height="'+build.depth+'" rx="5"/>'+nodes.join('')+'</svg>'
}
