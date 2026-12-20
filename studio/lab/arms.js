import * as T from 'three'
import {bankRole,sideOf,prefix} from './project.js'
const {clamp,smoothstep}=T.MathUtils
const V=T.Vector3,Q=T.Quaternion
const TAU=Math.PI*2,up=new V(0,1,0)
const start=144,finish=61
const label=o=>o.userData.name||o.name
const wrap=t=>Math.atan2(Math.sin(t),Math.cos(t))
const yaw=v=>Math.atan2(v.z,v.x)
// Solve the arm and groove as intersecting circles. Keep the rest position's
// side of the pivot/spindle line, including on a sideways battle deck.
export function stylusPose(pivot,spindle,rest,progress,height){
 const rod=rest.clone().sub(pivot),center=spindle.clone().sub(pivot)
 const L=rod.length(),D=Math.hypot(center.x,center.z),origin=yaw(rod)
 const radius=start-(start-finish)*clamp(progress,0,1)
 const rise=height-pivot.y,reach=Math.sqrt(L*L-rise*rise)
 const cosine=(D*D+reach*reach-radius*radius)/(2*D*reach)
 if(!Number.isFinite(cosine)||Math.abs(cosine)>1)return null
 const direction=yaw(center)
 const target=direction+Math.sign(wrap(origin-direction))*Math.acos(cosine)
 const rot=wrap(origin-target)
 const tilt=Math.asin(rise/L)-Math.asin(rod.y/L)
 return {rot,tilt,radius}
}
function rotation(origin,rot,tilt){
 const normal=new V(-Math.sin(origin),0,Math.cos(origin))
 return new Q().setFromAxisAngle(up,rot).multiply(new Q().setFromAxisAngle(normal,tilt))
}
export function traceStylus(pivot,rest,pose){
 const a=rest.clone().sub(pivot)
 return a.applyQuaternion(rotation(yaw(a),pose.rot,pose.tilt)).add(pivot)
}
function mesh(group,name,geo,m){
 const o=new T.Mesh(geo,m);o.name=name;o.castShadow=o.receiveShadow=true
 group.add(o)
 return o
}
function cylinder(group,name,a,b,r,material){
 const o=mesh(group,name,new T.CylinderGeometry(r,r,a.distanceTo(b),24),material)
 o.position.copy(a).lerp(b,.5)
 o.quaternion.setFromUnitVectors(up,b.clone().sub(a).normalize())
 return o
}
function record(matTop,side){
 const root=new T.Group()
 root.name='Play preview • 12-inch record'
 root.position.y=matTop
 const canvas=document.createElement('canvas')
 canvas.width=canvas.height=1536
 const c=canvas.getContext('2d')
 c.translate(768,768);c.fillStyle='#111216';c.fillRect(-768,-768,1536,1536)
 for(let i=0;i<325;i++){
   c.beginPath();c.strokeStyle=i%49===0?'#212228':i%3?'#18191e':'#131419'
   c.lineWidth=i%49===0?3:.67
   c.arc(0,0,289+1.44*i,0,TAU);c.stroke()
 }
 c.fillStyle=({L:'#f05e36',R:'#2672ce',C:'#bd9636',D:'#985ec9'})[side]
 c.beginPath();c.arc(0,0,253,0,TAU);c.fill()
 c.fillStyle='#fff';c.font='600 111px "Barlow Condensed",sans-serif';c.textAlign='center'
 c.fillText('ABCD'['LRCD'.indexOf(side)],0,-70)
 c.font='600 36px "Barlow Condensed",sans-serif';c.fillText('CUSTOM DJ',0,125)
 c.strokeStyle='#ffffffcc';c.lineWidth=3;c.beginPath();c.arc(0,0,235,0,TAU);c.stroke()
 c.fillRect(-4,-310,8,85)
 const texture=new T.CanvasTexture(canvas);texture.anisotropy=6;texture.colorSpace=T.SRGBColorSpace
 const dark=new T.MeshStandardMaterial({roughness:.34,color:'#17181d',metalness:.04})
 const vinyl=new T.MeshStandardMaterial({map:texture,roughness:.31,metalness:.1})
 const shape=new T.Shape()
 shape.absarc(0,0,150,0,TAU,false)
 const hole=new T.Path();hole.absarc(0,0,3.68,0,TAU,true);shape.holes.push(hole)
 const disc=mesh(root,'Pressing',new T.ExtrudeGeometry(shape,{depth:1.56,curveSegments:96,bevelEnabled:true,bevelSize:.12,bevelThickness:.12,bevelSegments:2}),dark)
 disc.rotation.x=-Math.PI/2;disc.position.y=.13
 const art=mesh(root,'Grooves',new T.RingGeometry(3.65,149.99,224),vinyl)
 art.rotation.x=-Math.PI/2;art.position.y=1.82
 return root
}
function previewStylus(bridge,tip,hasShell){
 const tipRef=new T.Group()
 tipRef.name='Play preview • virtual pickup'
 const u=tip.clone().sub(bridge);u.y=0;u.normalize()
 if(!hasShell){
  const end=tip.clone().addScaledVector(u,3);end.y=bridge.y
  cylinder(tipRef,'Demo collar',bridge,bridge.clone().addScaledVector(u,11),4.55,new T.MeshStandardMaterial({color:'#999a9c',metalness:.8,roughness:.31}))
  const knee=bridge.clone().addScaledVector(u,9)
  const carrier=mesh(tipRef,'Demo headshell',new T.BoxGeometry(16,3.9,end.distanceTo(knee)),new T.MeshStandardMaterial({color:'#25262b',metalness:.5}))
  carrier.position.copy(end).lerp(knee,.5);carrier.quaternion.setFromUnitVectors(new V(0,0,1),u)
 }
 const back=tip.clone().addScaledVector(u,-5)
 const top=bridge.y-1.4,base=tip.y+3.7
 const cartridge=mesh(tipRef,'Demo cartridge',new T.BoxGeometry(11.8,Math.max(3,top-base),16),new T.MeshStandardMaterial({color:'#302f34',roughness:.45}))
 cartridge.position.copy(back);cartridge.position.y=(base+top)/2
 cartridge.quaternion.setFromUnitVectors(new V(0,0,1),u)
 back.y=base+.4
 cylinder(tipRef,'Demo cantilever',tip,back,.45,new T.MeshStandardMaterial({color:'#dcc483',metalness:.64}))
 return tipRef
}
export function setupArms(s,engine){
 const rigs=[]
 s.root.updateMatrixWorld(true)
 for(const holder of s.parts.values()){
   const {o,p}=holder,spec=p.src.arm
   if(!spec||p.type!=='tonearm')continue
   const group=[...s.parts.values()].filter(a=>a.p.src.device===p.src.device&&a.p.group===p.group)
   const disc=group.find(a=>a.p.type==='turntable_platter'&&a.rotor&&a.p.role.endsWith('.jog'))
   const same=a=>Math.abs(a.p.src.x-p.src.x-a.p.x+p.x)<.025&&Math.abs(a.p.src.y-p.src.y-a.p.y+p.y)<.025
   const moving=group.filter(a=>['counterweight','stylus_pressure_ring','aux_weight_mount','locking_nut','headshell'].includes(a.p.type))
   if(!disc||!same(disc)||!moving.every(same))continue
   const platter=disc.o.position.clone()
   const mat=disc.rotor.children.find(a=>label(a)==='Slipmat')
   if(!mat)continue
   const matTop=new T.Box3().setFromObject(mat,true).max.y+.08
   const pivot=o.position.clone().add(new V(0,spec.axis,0))
   const head=moving.find(a=>a.p.type==='headshell')
   let diamond
   head?.o.traverse(part=>{if(label(part)==='Diamond')diamond=part})
   const y=diamond?new T.Box3().setFromObject(diamond,true).min.y:matTop+4.4
   const rest=new V(o.position.x+spec.dx,y,o.position.z+spec.dy)
   const ground=matTop+1.82
   const origin=yaw(rest.clone().sub(pivot))
   if(!stylusPose(pivot,platter,rest,1,ground))continue
   const vinyl=record(matTop-platter.y,sideOf(disc.p.role))
   vinyl.visible=false
   disc.rotor.add(vinyl);s.generated.push(vinyl)
   const elements=[...o.children.filter(a=>/^(Tonearm tube|Bayonet coupling|Tube(\.|$))/.test(label(a))),...moving.map(q=>q.o)]
   let pickup=null
   if(!diamond){
     const end=o.position.clone().add(new V(spec.endX,spec.axis,spec.endY))
     pickup=previewStylus(end,rest,!!head)
     pickup.userData.slot=p.id
     pickup.visible=false
     s.root.add(pickup);s.generated.push(pickup);elements.push(pickup)
   }
   const pieces=elements.map(node=>({node,base:node.position.clone(),q:node.quaternion.clone(),local:node.parent===o}))
   const side=()=>sideOf(bankRole(disc.p.role,engine.banks))
   const role=()=>prefix(side())+'start_stop'
   const rig={disc,platter,pivot,rest,ground,side,role,height:ground,progress:0,active:false,arm:o,preview:vinyl,manual:null,
     seek(h){
       const distance=Math.hypot(h.x-platter.x,h.z-platter.z)
       rig.manual=clamp((start-distance)/(start-finish),0,1)
       return rig.manual
     },
     drop(){
       if(rig.manual!==null)engine.seek(side(),engine.state(side()).duration*Math.min(.999,rig.manual))
       rig.manual=null
     },
     update(play,states,dt){
       const track=states[side()]
       const reading=play&&(track.playing||track.held||track.braking||rig.manual!==null)
       vinyl.visible=play
       if(pickup)pickup.visible=play
       if(!play&&!rig.active)return false
       rig.active=play
       const old=rig.progress
       if(play){
         rig.progress=clamp(old+(reading?1:-1)*dt/.78,0,1)
         if(reading)rig.time=rig.manual??track.time/track.duration
       }else{rig.progress=0}
       const t=rig.progress
       const aim=stylusPose(pivot,platter,rest,rig.time||0,ground)
       const lift=.038*smoothstep(t,0,.24)*(1-smoothstep(t,.77,1))
       const q=rotation(origin,aim.rot*smoothstep(t,.16,.84),lift+aim.tilt*smoothstep(t,.77,1)+(rig.manual!=null?.019:0))
       const local=new V(0,spec.axis,0)
       for(const a of pieces){
         const at=a.local?local:pivot
         if(t===0){a.node.position.copy(a.base);a.node.quaternion.copy(a.q);continue}
         a.node.position.copy(a.base).sub(at).applyQuaternion(q).add(at)
         a.node.quaternion.copy(q).multiply(a.q)
       }
       return old!==t||t>0&&t<1
     }
   }
   for(const member of [holder,...moving,...group.filter(a=>a.p.type==='cue_lever')])member.pickup=rig
   rigs.push(rig)
 }
 return rigs
}
