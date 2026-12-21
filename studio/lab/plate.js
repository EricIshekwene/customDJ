import {pigment} from './personalize.js'
import {paintBeatJump,placeCaptions} from './legends.js'
import {sectorCut,sectorKey,sectorSVG} from './sectors.js'
import {wallMaterial,stylePanel} from './surfaces.js'
import {wallFaces,wallFrame} from '../catalog/walls.js'
import {verticalPanels,planOpenings} from '../catalog/panels.js'
import * as T from 'three'
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js'
import {round,extent} from './project.js'
const stock={roughness:.56,metalness:.18}
function material(hex,metalness=.14,roughness=.5){return new T.MeshStandardMaterial({color:hex,roughness,metalness})}
function add(parent,g,m,name,x,y,z){
 const o=new T.Mesh(g,m);o.name=name;o.position.set(x,y,z);o.castShadow=o.receiveShadow=true;parent.add(o);return o
}
function rounded(s,x,y,w,d,r){
 const a=x-w/2,b=y-d/2,c=x+w/2,e=y+d/2
 r=Math.min(r,w/2,d/2)
 s.moveTo(a+r,b);s.lineTo(c-r,b);s.quadraticCurveTo(c,b,c,b+r)
 s.lineTo(c,e-r);s.quadraticCurveTo(c,e,c-r,e);s.lineTo(a+r,e)
 s.quadraticCurveTo(a,e,a,e-r);s.lineTo(a,b+r);s.quadraticCurveTo(a,b,a+r,b)
 return s
}
export function cut(p){
 if(p.face!=='top')return
 const sector=sectorCut(p)
 if(sector)return sector
 if(p.cutout?.w>0&&p.cutout?.d>0)return {...p.cutout,est:false}
 if(p.window)return {...p.window,shape:'rect',est:true,basis:'Active display area'}
 if(p.axis){
  const w=p.slotWidth||2.8,d=p.slotLength||p.travel+4
  return {w:p.axis==='x'?d:w,d:p.axis==='x'?w:d,shape:'slot',est:!p.slotLength||!p.slotWidth}
 }
 if(/^(knob|encoder|rotary_switch|joystick)$/.test(p.type))return {w:7.1,d:7.1,shape:'round',est:true}
 if(/platter|jog/.test(p.type))return {w:18,d:18,shape:'round',est:true}
 if(/^(button|switch|performance_pad|paddle_lever)$/.test(p.type))return {w:p.w+.45,d:p.d+.45,shape:p.shape,est:true}
 return {w:Math.max(1,p.w*.8),d:Math.max(1,p.d*.8),shape:p.shape,est:true}
}
export function openings(build){
 return planOpenings(build,cut)
}
export function chassis(d){
 const body=new T.Group(),w=d.width,h=d.height,z=d.depth
 const abs=material('#18191d'), metal=material('#303038',.4,.33),rubber=material('#0c0c0f',0,.94)
 body.name='Modular enclosure'
 add(body,new RoundedBoxGeometry(w-9.5,2.2,z-4,3,1),abs,'Pan',0,11.1,0)
 const panels=verticalPanels(d)
 for(const face of wallFaces){
   const wall=panels.find(a=>a.face===face)??wallFrame(d,face)
   const shape=sheetOutline(wall.width,wall.depth,wall.holes||[],wall.side?2.2:.9)
   const geom=new T.ExtrudeGeometry(shape,{depth:wall.thickness,bevelEnabled:false,curveSegments:8})
   const phi={front:0,rear:Math.PI,right:Math.PI/2,left:-Math.PI/2}[face]
   const dy=h-wall.top-wall.depth/2
   const vector=new T.Vector3(Math.sin(phi),0,Math.cos(phi))
   const pos=vector.clone().multiplyScalar((wall.side?w:z)/2-wall.thickness)
   const attr=geom.getAttribute('position'),tex=geom.getAttribute('uv')
   for(let i=0;i<tex.count;i++)tex.setXY(i,attr.getX(i)/wall.width+.5,attr.getY(i)/wall.depth+.5)
   const mesh=add(body,geom,[wallMaterial(d,wall),wall.side?metal:abs],'Wall '+face,pos.x,dy,pos.z)
   mesh.rotation.y=phi
   const liner=add(body,new T.BoxGeometry(wall.width-.5,wall.depth-1,.45),material('#050608'),'Internal shadow '+face,pos.x-1.7*vector.x,dy,pos.z-1.7*vector.z)
   liner.rotation.y=phi
 }
 for(const a of [-1,1]){
  for(const b of [-1,1]){
   // Use a smaller recessed foot for compact cases, matching enclosure.py.
   const inset=z<108?22:32
   const foot=z<108?new T.LatheGeometry([[0,5],[15,5],[13,-5],[7.25,-5],[7.25,-2.8],[0,-2.8]].reverse().map(([x,y])=>new T.Vector2(x,y)),60):new T.CylinderGeometry(21,19,10,60)
   add(body,foot,rubber,'Foot',a*(w/2-35),5,b*(z/2-inset))
   add(body,new T.CylinderGeometry(7,7,2,40),metal,'Foot washer',a*(w/2-35),z<108?1.2:1,b*(z/2-inset))
  }
 }
 return body
}
function legend(d,record){
 const a=document.createElement('canvas'),s=Math.min(7,5100/d.width,3900/d.depth)
 a.width=Math.round(d.width*s);a.height=Math.round(d.depth*s)
 const c=a.getContext('2d');c.scale(s,s)
 pigment(c,d.width,d.depth,d)
 const light=['Ivory','Silver'].includes(d.finish),ink=light?'#272934':'#ecedf0',dim=light?'#545767':'#a7aab5'
 c.textAlign='center';c.textBaseline='middle';c.font='600 3.25px "Barlow Condensed",Arial'
 const regions=new Map(),texts=[],top=d.parts.filter(p=>p.face==='top')
 const labelled=paintBeatJump(c,d,top,texts,ink,light)
 for(const p of top){
  const {x,y}=p,{w,d:h}=extent(p)
  if(p.group){
   const bounds=regions.get(p.group)||{x,y,x1:x,y1:y}
   bounds.x=Math.min(bounds.x,x-w/2);bounds.x1=Math.max(bounds.x1,x+w/2)
   bounds.y=Math.min(bounds.y,y-h/2);bounds.y1=Math.max(bounds.y1,y+h/2)
   regions.set(p.group,bounds)
  }
  if(/knob|rotary_switch/.test(p.type)){
   const r=w/2+1.9
   for(let i=-5;i<=5;i++){
    const angle=i*.485
    c.fillStyle=i?dim:ink
    c.beginPath();c.arc(x+r*Math.sin(angle),y-r*Math.cos(angle),i?.36:.63,0,2*Math.PI);c.fill()
   }
  }
  if(p.axis){
   const vert=p.axis==='y',span=p.travel||35
   for(let i=-5;i<=5;i++){
    const k=span*i/10
    c.fillStyle=i?dim:ink
    if(vert)c.fillRect(x-w/2-2.2,y+k-.18,i?4:6,.36)
    else c.fillRect(x+k-.18,y-h/2-2.2,.36,i?4:6)
   }
  }
  const key=sectorKey(p)
  if(key){
   if(key.angle===-90&&top.filter(q=>{
    const k=sectorKey(q)
    return k&&Math.hypot(q.x+k.cx-x-key.cx,q.y+k.cy-y-key.cy)<.05
   }).length===3){
    c.strokeStyle=dim;c.lineWidth=.38
    for(const r of [11,13.3,15.7]){
      c.beginPath();c.arc(x+key.cx,y+key.cy,r,0,2*Math.PI);c.stroke()
    }
   }
   if(!p.caption)labelled.add(p)
  }
  if(/jog|platter|performance_pad|led_meter/.test(p.type))labelled.add(p)
 }
 c.fillStyle=ink
 for(const entry of placeCaptions(c,d,top,labelled,texts)){
  c.fillText(entry.text,entry.x,entry.y,entry.width)
  record?.(entry)
 }
 // Keep the light section dividers out of the lettering, especially an
 // alternate label position near either edge of a fitted group.
 c.save()
 c.beginPath()
 c.rect(0,0,d.width,d.depth)
 for(const [x,y,w] of texts)c.rect(x-w/2-.36,y-1.88,w+.72,3.76)
 c.clip('evenodd')
 for(const r of regions.values()){
  c.strokeStyle=light?'#0002':'#fff2';c.lineWidth=.25
  c.beginPath();c.roundRect(r.x-5.5,r.y-7.5,r.x1-r.x+11,r.y1-r.y+13,4);c.stroke()
 }
 c.restore()
 const map=new T.CanvasTexture(a);map.colorSpace=T.SRGBColorSpace;map.anisotropy=8
 return map
}
function sheetOutline(w,h,holes,r){
 const s=rounded(new T.Shape(),0,0,w,h,r)
 for(const a of holes){
  const p=new T.Path(),x=a.x-w/2,y=h/2-a.y
  if(a.arc){
   const {cx,cy,start,end,inner,outer}=a.arc
   const t=-Math.PI/180
   p.absarc(x+cx,y-cy,outer,t*start,t*end,true)
   p.absarc(x+cx,y-cy,inner,t*end,t*start,false)
   p.closePath()
  }else if(a.shape==='round')p.absarc(x,y,a.r,0,Math.PI*2,true)
  else rounded(p,x,y,a.w,a.d,a.r)
  s.holes.push(p)
 }
 return s
}
export function plate(d,record){
 const w=d.width,h=d.depth,s=sheetOutline(w,h,openings(d).holes,3.4)
 const g=new T.ExtrudeGeometry(s,{depth:1.6,bevelEnabled:false,curveSegments:8})
 const uv=g.getAttribute('uv'),pos=g.getAttribute('position')
 for(let i=0;i<uv.count;i++)uv.setXY(i,pos.getX(i)/w+.5,pos.getY(i)/h+.5)
 g.rotateX(-Math.PI/2)
 const panel=new T.Group();panel.name='Machined panel'
 const sheet=new T.MeshStandardMaterial({...stock,map:legend(d,record)})
 stylePanel(sheet,{...d,finish:'Original'})
 add(panel,g,[sheet,material('#414248',.6)],'Faceplate',0,d.height-1.6,0)
 add(panel,new T.BoxGeometry(w-5,1,h-5),material('#050507'),'Well liner',0,d.height-5,0)
 return panel
}
export function layoutSVG(d,plan=openings(d)){
 const {holes,skipped}=plan
 const num=round
 return '<svg xmlns="http://www.w3.org/2000/svg" width="'+d.width+'mm" height="'+d.depth+'mm" viewBox="0 0 '+d.width+' '+d.depth+'"><title>Layout study in millimetres. Blue indicates inferred openings. '+skipped.length+' unresolved openings. Check hardware before fabrication.</title><g fill="none" stroke-width=".18" stroke="#20232e"><rect x=".1" y=".1" width="'+(d.width-.2)+'" height="'+(d.depth-.2)+'" rx="3.4"/>'+holes.map(a=>a.arc?sectorSVG(a):'<rect x="'+num(a.x-a.w/2)+'" y="'+num(a.y-a.d/2)+'" width="'+num(a.w)+'" height="'+num(a.d)+'" rx="'+num(a.r)+'" stroke="'+(a.est?'#1662dd':'#151722')+'"/>').join('')+'</g></svg>'
}
