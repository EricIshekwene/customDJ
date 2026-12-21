import {primeTouch} from '../web/prime4.js'
import {motorTouch} from '../web/sc6m.js'
import {sampleTouch} from '../web/sampler.js'
import {compactTouch} from '../web/compact-player.js'
import {softboxAngle} from './photo-light.js'
import {photograph} from './contact.js'
import {sectorKey} from './sectors.js'
import {environments} from './surfaces.js'
import * as T from 'three'
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js'
import {navigation} from '../web/navigation.js'
import {library,assembly} from './assembly.js'
import {round,continuous,extent,bankRole,sideOf,tag,isSide,uv,panelPosition,roles,words} from './project.js'
const $=k=>document.getElementById(k)
const V=T.Vector3
const clamp=T.MathUtils.clamp
export function createStage(db,engine,api){
 const canvas=$('viewport'),r=new T.WebGLRenderer({canvas,alpha:true,antialias:true,preserveDrawingBuffer:true,powerPreference:'high-performance'})
 r.toneMapping=T.NeutralToneMapping;r.toneMappingExposure=.98;r.shadowMap.enabled=true;r.shadowMap.type=T.PCFShadowMap;r.shadowMap.autoUpdate=false
 const scene=new T.Scene(),camera=new T.PerspectiveCamera(26,1,3,18000)
 const pm=new T.PMREMGenerator(r),room=new RoomEnvironment()
 scene.environment=pm.fromScene(room,.035).texture;scene.environmentIntensity=.89;room.dispose();pm.dispose()
 const key=new T.DirectionalLight(0xfff9f4,1.6)
 key.position.set(-440,1050,410);key.castShadow=true;key.shadow.mapSize.set(2048,2048)
 key.shadow.normalBias=.42;key.shadow.bias=-.00011;key.shadow.radius=3
 const rim=new T.DirectionalLight(0xe6efff,1.26)
 rim.position.set(440,260,-420)
 const sideLight=new T.DirectionalLight(0xffffff,0)
 sideLight.position.set(-700,180,-90)
 scene.add(key,rim,sideLight)
 function lighting(name){
  const env=environments[name]||environments.Studio
  $('stage').dataset.light=name
  r.toneMappingExposure=env.exposure;scene.environmentIntensity=env.sky
  key.color.setHex(env.keyColor);key.intensity=env.key
  rim.color.setHex(env.rimColor);rim.intensity=env.rim
  sideLight.color.setHex(env.fill);sideLight.intensity=env.power
  changed()
 }
 const floorMap=document.createElement('canvas')
 floorMap.width=1024;floorMap.height=768
 const floorTex=new T.CanvasTexture(floorMap)
 const floor=new T.Mesh(new T.PlaneGeometry(1,1),new T.MeshBasicMaterial({map:floorTex,transparent:true,depthWrite:false}))
 floor.rotation.x=-Math.PI/2;floor.position.y=-.6
 scene.add(floor)
 function shadow(d){
  const w=d.width+240,h=d.depth+240
  const c=floorMap.getContext('2d');c.clearRect(0,0,1024,768)
  c.save();c.scale(1024/w,768/h)
  for(const [blur,a,k] of [[33,.24,0],[14,.34,9],[6,.25,24]]){
   c.filter='blur('+blur+'px)';c.fillStyle='rgba(13,20,32,'+a+')'
   c.beginPath();c.roundRect(122+k,125+k,Math.max(10,d.width-k*2),Math.max(10,d.depth-k*2),18);c.fill()
  }
  c.restore();floorTex.needsUpdate=true;floor.scale.set(w,h,1)
  const b=Math.max(d.width,d.depth)*.71+40
  Object.assign(key.shadow.camera,{left:-b,right:b,bottom:-b,top:b,near:100,far:2500})
  key.shadow.camera.updateProjectionMatrix()
 }
 const outline=new T.Mesh(new T.BufferGeometry(),new T.MeshBasicMaterial({color:0x548dff,side:T.DoubleSide,depthWrite:false,toneMapped:false}))
 let outlined=null
 function halo({o,p,rotor}){
   if(outlined!==o){
    const {w,d}=extent(p),round=rotor||p.shape==='round'||/knob|encoder/.test(p.type)
    const shape=new T.Shape(),hole=new T.Path()
    const arc=sectorKey(p)
    const weight=Math.min(1.6,Math.max(.6,w*.018))
    for(const [path,margin] of [[shape,2+weight],[hole,2]]){
      const x=w/2+margin,y=d/2+margin,r=3
      if(arc){
        const gap=path===hole?.55:1.02,t=-Math.PI/180
        const a=(arc.angle-30.6-gap*4)*t,b=(arc.angle+30.6+gap*4)*t
        path.absarc(arc.cx,-arc.cy,17.44+gap,a,b,true)
        path.absarc(arc.cx,-arc.cy,8.96-gap,b,a,false)
        path.closePath()
      }else if(round)path.absellipse(0,0,x,y,0,Math.PI*2,path===hole)
      else{
        path.moveTo(-x+r,-y);path.lineTo(x-r,-y);path.quadraticCurveTo(x,-y,x,-y+r)
        path.lineTo(x,y-r);path.quadraticCurveTo(x,y,x-r,y)
        path.lineTo(-x+r,y);path.quadraticCurveTo(-x,y,-x,y-r)
        path.lineTo(-x,-y+r);path.quadraticCurveTo(-x,-y,-x+r,-y)
      }
    }
    shape.holes.push(hole)
    outline.geometry.dispose();outline.geometry=new T.ShapeGeometry(shape,56)
    outlined=o
   }
   outline.position.copy(o.position)
   outline.quaternion.copy(o.quaternion)
   outline.translateY(1)
   outline.rotateX(-Math.PI/2)
 }
 outline.material.depthTest=true;outline.material.transparent=true;outline.material.opacity=.85;outline.renderOrder=500
 outline.visible=false;scene.add(outline)
 const lib=library(db)
 let d={width:780,height:90,depth:377},s,dirty=true,refresh=true,playing=false,moving=false,busy=false,
 selected=null,split=0,splitGoal=0,wasRunning=false,last=0,request=0
 function invalidate(){dirty=true}
 function changed(){dirty=refresh=r.shadowMap.needsUpdate=true}
 function separate(v){
  splitGoal=v?1:0
  $('explode').setAttribute('aria-pressed',v)
  $('explode').querySelector('span').textContent=v?'Assemble':'Explode'
  changed()
 }
 let cameraDirty=true,bounds=null
 const nav=navigation(canvas,camera,()=>{cameraDirty=true;invalidate()},()=>d.width,()=>separate(false),()=>({width:d.width,height:d.height,depth:d.depth,bounds}),
   (clientX,clientY)=>intersection({clientX,clientY})?.point)
 const resize=()=>{
   if(!canvas.clientWidth||!canvas.clientHeight)return
   r.setPixelRatio(Math.min(devicePixelRatio||1,2));r.setSize(canvas.clientWidth,canvas.clientHeight,false);nav.resize();changed()
 }
 new ResizeObserver(resize).observe(canvas)
 resize()
 async function load(next,reset=false){
  const index=++request
  busy=true;$('busy').hidden=false
  try{
   const assets=await lib.load(next)
   if(index!==request)return false
   const candidate=assembly(next,assets,engine)
   const domainChanged=d.id!==next.id||d.width!==next.width||d.depth!==next.depth||d.height!==next.height
   if(s){scene.remove(s.root);s.dispose()}
   s=candidate;d=next;lighting(d.look.light)
   // Keep the overhead softbox off the jog LCDs in the top camera.
   scene.environmentRotation.x=Math.max(0,...Array.from(assets.keys(),softboxAngle))
   scene.add(s.root);s.root.updateMatrixWorld(true)
   // Cache the assembled envelope before the exploded view can move parts.
   bounds=new T.Box3().setFromObject(s.root)
   lib.prune(assets);shadow(d)
   if(reset||domainChanged){split=0;nav.fit('angle',true)}
   changed()
   return true
  }finally{if(index===request){busy=false;$('busy').hidden=true}}
 }
 let prev=0
 function frame(time){
  requestAnimationFrame(frame)
  const dt=clamp((time-prev)/1000,0,.08);prev=time
  const running=engine.moving()
  if(!dirty&&!refresh&&!running&&!wasRunning)return
  // Audio frames do not need to redraw the orientation cube or update
  // camera state. Conversely, a camera move alone never alters a deck.
  if(cameraDirty)cameraDirty=nav.update()
  dirty=cameraDirty
  floor.visible=camera.position.y>=0
  if(!s)return
  if(split!==splitGoal){
   split+=.17*(splitGoal-split)
   if(Math.abs(splitGoal-split)<.002||matchMedia('(prefers-reduced-motion:reduce)').matches)split=splitGoal
   dirty=true;r.shadowMap.needsUpdate=true
  }
  if(refresh||running||wasRunning||s.animating||split!==s.lastSplit)s.tick(playing,split,dt)
  if(s.animating){dirty=true;r.shadowMap.needsUpdate=true}
  if(refresh||running&&time-last>48||running!==wasRunning){
   s.screens.forEach(draw=>draw());api.update();last=time;refresh=false
  }
  wasRunning=running
  const entry=s.parts.get(selected)
  outline.visible=!!entry&&(!playing||nav.locked)
  if(outline.visible)halo(entry)
  r.render(scene,camera)
 }
 requestAnimationFrame(frame)
 function focus(id,kind){
  const item=s?.parts.get(id)
  if(!item)return
  const {p,pos}=item
  const angle={front:0,rear:Math.PI,left:-Math.PI/2,right:Math.PI/2}
  const front=p.face!=='top',jog=!!item.rotor
  const {w,d:depth}=extent(p)
  if(kind==='layers'){
   nav.focus(pos.x,pos.y+120,pos.z,-.24,.32,Math.max(w*1.37,259),260)
   separate(true);return
  }
  if(kind==='display')return nav.focus(pos.x,pos.y+16,pos.z,-.06,1.4,136,118)
  // Aim at the installed part. Tonearms and raised screen groups can sit
  // far from their mounting datum. Keep the complete fader travel in frame.
  const box=new T.Box3().setFromObject(item.o,true)
  const center=box.getCenter(new V()),size=box.getSize(new V())
  if(split||box.isEmpty())center.copy(pos).y+=front?0:jog?12:6
  if(p.axis==='x')center.x=pos.x
  if(p.axis==='y')center.z=pos.z
  const span=Math.max(w,isSide(p)?size.z:size.x)
  const height=Math.max(depth,front?size.y:size.z)
  nav.focus(center.x,center.y,center.z,angle[p.face]??-.23,front?.11:jog?1.14:1.02,Math.max(65,span*1.39,height*.96),Math.max(56,height*1.34,span*.7))
 }
 const ray=new T.Raycaster(),hitPlane=new T.Plane(new V(0,1,0),0)
 function cursor(e){
   const b=canvas.getBoundingClientRect()
   ray.setFromCamera({x:2*(e.clientX-b.left)/b.width-1,y:1-2*(e.clientY-b.top)/b.height},camera)
 }
 function intersection(e){
  if(!s)return
  cursor(e)
  return ray.intersectObject(s.root,true).find(({object})=>{
    for(let o=object;o;o=o.parent)if(!o.visible)return false
    return true
  })
 }
 function pick(e){
  for(let o=intersection(e)?.object;o;o=o.parent)if(o.userData.slot)return s.parts.get(o.userData.slot)
 }
 function point(e,y){
  cursor(e);hitPlane.constant=-y
  return ray.ray.intersectPlane(hitPlane,new V())
 }
 function seekDisplay(e,target,side){
   cursor(e)
   // Intersect the actual UV-mapped display rather than using page-space X.
   // This works with a raised screen viewed from either side of the case.
   const hit=ray.intersectObject(target.o,true).find(h=>h.uv&&h.object.material?.emissiveMap?.isCanvasTexture)
   if(!hit)return false
   if(target.p.src.device==='denon-dj-prime-4'){
     const acted=primeTouch(engine,hit.uv.x,hit.uv.y)
     if(acted)changed()
     return acted
   }
   if(['sc6000m-prime','sc5000-prime'].includes(target.p.src.device)){
     const acted=motorTouch(engine,side,hit.uv.x,hit.uv.y)
     if(acted)changed()
     return acted
   }
   if(target.p.src.device==='djs-1000'){
     const acted=sampleTouch(engine,side,hit.uv.x,hit.uv.y)
     if(acted)changed()
     return acted
   }
   if(['xdj-700','xdj-1000mk2'].includes(target.p.src.device)){
     const acted=compactTouch(engine,side,hit.uv.x,hit.uv.y)
     if(acted)changed()
     return acted
   }
   const t=engine.state(side),{x,y}=hit.uv
   if(x<.02||x>.98||y<.18||y>.96)return false
   const fraction=clamp((x*800-18)/764,0,1)
   const overview=target.p.src.device==='cdj-3000x'?.812:.76
   if(y>=overview)engine.seek(side,fraction*t.duration)
   else if(y<.61)engine.seek(side,t.time+(fraction-.5)*Math.min(8,t.duration))
   else return false
   changed()
   return true
 }
 function mountPoint(e,item){
   const {p,pos}=item
   if(p.face==='top')return point(e,pos.y)
   cursor(e)
   const plane=new T.Plane().setFromNormalAndCoplanarPoint(isSide(p)?new V(1,0,0):new V(0,0,1),pos)
   return ray.ray.intersectPlane(plane,new V())
 }
 const touches=new Map()
 let drag=null,pinch=0
 const distance=()=>{const [x,y]=[...touches.values()];return x.distanceTo(y)}
 function cancel(){
  if(drag?.kind==='arm')drag.target.pickup.manual=null
  if(drag?.held){engine.hold?.(drag.role,false);drag.target.o.position.copy(drag.target.pos)}
  if(drag?.timer)clearTimeout(drag.timer)
  if(drag?.kind==='jog')engine.release(drag.side)
  if(drag?.kind==='move')drag.target.o.position.copy(drag.target.pos)
  if(drag?.target?.actuator)drag.target.actuator.grip=null
  if(drag?.target?.rocker){drag.target.rocker.rotation.x=0;delete drag.target.rocker.userData.gripped}
  drag=null;changed()
 }
 const tip=$('hoverTip')
 let hoverTimer
 function clearTip(){clearTimeout(hoverTimer);tip.hidden=true}
 function hover(e){
   clearTip()
   hoverTimer=setTimeout(()=>{
     if(busy||touches.size||!s)return
     const target=pick(e),p=target?.p
     if(!p)return
     const b=canvas.getBoundingClientRect()
     tip.hidden=false
     const role=bankRole(p.role,engine.banks)
     tip.textContent=playing&&target?.pickup?'Tonearm · Drag to seek, click to start or stop':playing&&role?roles[role]+(role.includes('paddle_')?' · Hold or click':''):(p.src.name||words(p.src.id))+(role?'':' · Visual only')
     tip.style.left=clamp(e.clientX-b.left+15,5,b.width-tip.offsetWidth-6)+'px'
     tip.style.top=clamp(e.clientY-b.top+15,5,b.height-tip.offsetHeight-6)+'px'
   },330)
 }
 canvas.onpointerleave=clearTip
 for(const name of ['wheel','gesturestart'])canvas.addEventListener(name,clearTip,{passive:true})
 canvas.oncontextmenu=e=>e.preventDefault()
 canvas.onpointerdown=e=>{
  clearTip()
  if(!s||busy)return
  canvas.setPointerCapture(e.pointerId)
  touches.set(e.pointerId,new T.Vector2(e.clientX,e.clientY))
  if(touches.size>1){cancel();pinch=distance();return}
  const target=e.button===0?pick(e):null,p=target?.p
  const editCue=playing&&!nav.locked&&e.shiftKey&&/\.pad_[1-8]$/.test(p?.role)&&!!engine.setHot
  const memory=playing&&!nav.locked&&e.shiftKey&&/\.call_(back|fwd)$/.test(p?.role)
  const pan=e.shiftKey&&!editCue&&!memory||e.button!==0
  const role=bankRole(p?.role||'',engine.banks),side=sideOf(role)
  if(memory){
   const storing=role.endsWith('.call_back')
   const result=storing?engine.storeMemory(side):engine.deleteMemory(side)
   changed();api.toast('Deck '+tag(side)+' · '+(result===false?'No change to memory':storing?'Memory cue saved':'Memory cue removed'))
   return
  }
  if(editCue){
   const num=Number(role.slice(-1)),page=engine.state(side).cuePage??0
   if(e.altKey)engine.clearHot(side,num);else engine.setHot(side,num)
   changed();api.toast('Deck '+tag(side)+' · Cue '+String.fromCharCode(64+num+8*page)+(e.altKey?' cleared':' saved'));return
  }
  const interact=playing&&!nav.locked&&!e.altKey&&p
  const kind=pan?'pan':moving&&p&&(p.face==='top'||d.custom)&&!e.altKey&&!splitGoal?'move':interact?(target.pickup&&!role?'arm':role.endsWith('.jog')?'jog':role&&continuous(role)?'adjust':'press'):'orbit'
  const pos=target?.pos,hit=pos&&(kind==='move'?mountPoint(e,target):point(e,pos.y+(kind==='jog'?p.h:0)))
  drag={target,kind,role,side,focus:e.altKey&&kind==='orbit',x:e.clientX,y:e.clientY,px:e.clientX,py:e.clientY,hit,moved:false,start:engine.value(role)}
  if(kind==='jog'){
    drag.angle=hit?Math.atan2(hit.z-pos.z,hit.x-pos.x):0;engine.grab(side);changed()
  }
  if(kind==='press'&&engine.hold&&(/\.(pitch_bend_(minus|plus)|slip_reverse)$/.test(role)||(/\.pad_[1-8]$/.test(role)&&engine.state(side).playing&&engine.state(side).slip&&engine.state(side).padMode==='hot'))){
    drag.held=engine.hold(role,true)!==false
    if(!drag.held)return
    drag.target.o.position.copy(drag.target.pos);drag.target.o.translateY(-Math.min(1,(p.h||2)*.36))
    changed()
  }
  if(kind==='press'&&role.startsWith('mixer.fx_paddle_')&&engine.hold){
    const hold=drag
    drag.timer=setTimeout(()=>{if(drag===hold){hold.held=true;engine.hold(role,true);changed()}},185)
  }
  if(kind==='press'&&target.rocker){target.rocker.userData.gripped=true;target.rocker.rotation.x=.21;changed()}
 }
 canvas.onpointermove=e=>{
  if(!touches.has(e.pointerId)){
    if(e.pointerType==='mouse'&&!busy&&s)hover(e)
    return
  }
  touches.get(e.pointerId).set(e.clientX,e.clientY)
  if(touches.size>1){
    const next=distance()
    if(pinch&&next)nav.zoom(next/pinch)
    pinch=next;return
  }
  if(!drag)return
  const {kind,target,x,y,role,side}=drag,dx=e.clientX-x,dy=e.clientY-y
  if(!drag.moved&&Math.hypot(dx,dy)<3)return
  drag.moved=true
  if(kind==='move'){
    const {p,o}=target,h=mountPoint(e,target)
    if(!h||!drag.hit)return
    const snap=e.metaKey?.1:1
    const scale=v=>Math.round(v/snap)*snap
    const [u,v]=uv(p),delta=h.sub(drag.hit)
    const x=scale(u+(isSide(p)?delta.z:delta.x)),y=scale(v+(p.face==='top'?delta.z:-delta.y))
    const site=panelPosition(d,p,x,y)
    o.position.set(site.x-d.width/2,p.face==='top'?target.pos.y:d.height+site.z,site.y-d.depth/2)
    selected=p.id;drag.pending=[round(x),round(y)]
    api.drag(...drag.pending)
    invalidate()
  }else if(kind==='arm'){
    const arm=target.pickup,h=point(e,arm.height)
    if(h){arm.seek(h);changed()}
  }else if(kind==='jog'){
    const {pos,p}=target,h=point(e,pos.y+p.h);if(!h)return
    const angle=Math.atan2(h.z-pos.z,h.x-pos.x),da=angle-drag.angle
    engine.turn(side,Math.atan2(Math.sin(da),Math.cos(da)));drag.angle=angle;changed()
  }else if(kind==='adjust'){
    const {p,o}=target
    let delta=-dy/120
    if(target.actuator?.type==='stick'){
     const amount=Math.abs(dx)>Math.abs(dy)?dx:-dy
     target.actuator.grip=clamp(amount/20,-1,1)
     delta=amount/110
    }
    if(p.axis){
     const a=o.getWorldPosition(new V()),u=p.axis==='x'?new V(p.travel,0,0):new V(0,0,p.travel)
     const b=a.clone().add(u).project(camera)
     a.project(camera)
     const vx=(b.x-a.x)*canvas.clientWidth/2,vy=(a.y-b.y)*canvas.clientHeight/2
     delta=(dx*vx+dy*vy)/Math.max(60,vx*vx+vy*vy)
     if(role.includes('fader_ch'))delta*=-1
    }
    engine.set(role,drag.start+delta);changed()
  }else if(kind==='press'&&drag.held){return
  }else if(kind==='press'&&role.startsWith('mixer.fx_paddle_')){
   if(!drag.held){drag.held=true;engine.hold?.(role,true);changed()}
  }else{
   const a=e.clientX-drag.px,b=e.clientY-drag.py
   if(kind==='pan')nav.pan(a,b)
   else nav.rotate(-a*.008,b*.008)
   drag.px=e.clientX;drag.py=e.clientY
  }
 }
 canvas.onpointerup=e=>{
  touches.delete(e.pointerId)
  if(!drag)return
  const {kind,target,moved,role,held,focus}=drag
  if(kind==='move'&&moved){
   const pending=drag.pending
   cancel();if(pending)api.move(target.p.id,...pending);return
  }
  if(kind==='arm'){
   const arm=target.pickup
   if(moved){arm.drop();if(!engine.state(arm.side()).playing)engine.press(arm.role())}
   else engine.press(arm.role())
   cancel();return
  }
  if(kind==='adjust'&&!moved&&target.actuator?.type==='stick'){
    const h=point(e,target.o.position.y+target.p.h)
    engine.set(role,drag.start+(h&&h.x<target.o.position.x?-.2:.2))
  }
  if(kind==='adjust'&&!moved&&target.p.axis&&target.p.travel){
    const {p,o}=target
    const h=point(e,o.position.y+(p.h||0))
    if(h){
       const v=clamp(.5+(p.axis==='x'?h.x-o.position.x:h.z-o.position.z)/p.travel,0,1)
       engine.set(role,role.includes('fader_ch')?1-v:v)
    }
  }
  cancel()
  if(held||moved||kind==='jog'||kind==='pan'||kind==='adjust')return
  if(kind==='press'){
   if(role.endsWith('.needle_drop')){
     cursor(e)
     const hit=ray.intersectObject(target.o,true)[0]
     if(!hit)return
     const x=target.o.worldToLocal(hit.point.clone()).x
     const span=target.p.w*(target.p.src.device==='denon-dj-lc6000-prime'?114/135:1)
     engine.press(role,.5+x/span)
     changed();return
   }
   if(target.toggleLamp&&!role){api.toast(target.toggleLamp()?'Stylus light raised':'Stylus light lowered');changed();return}
   if(role.endsWith('.screen')&&role!=='mixer.screen'&&((target.p.src.device==='denon-dj-prime-4'&&target.p.src.id==='screen.touchscreen')||(['sc6000m-prime','sc5000-prime'].includes(target.p.src.device)&&target.p.src.id==='screen_panel.touchscreen')||(target.p.src.id==='hood.display'&&['cdj-3000','cdj-3000x','cdj-2000nxs2','djs-1000','xdj-1000mk2','xdj-700'].includes(target.p.src.device)))){
     if(!seekDisplay(e,target,sideOf(role)))api.toast(target.p.src.device==='djs-1000'?'Tap a slice in the sample grid':'Click a waveform to seek · Overview below')
     return
   }
   if(/(\.screen|\.pads)$/.test(role)){api.toast('Live display · Use the deck controls to change it');return}
   if(!role||!engine.press(role)){api.toast(target.rocker?'Paddle motion preview · Effects not routed':'No transport action assigned');return}
   if(role.startsWith('bank.'))api.toast('Deck '+tag(engine.banks[role.split('.')[1]])+' selected')
   if(target.actuator){
     if(role.startsWith('mixer.xf_assign_ch'))api.toast(roles[role]+' · '+['Left','Through','Right'][engine.value(role)*2])
     changed();return
   }
   const o=target.o
   o.position.copy(target.pos);o.translateY(-Math.min(.82,(target.p.h||2)*.32))
   clearTimeout(target.timer);target.timer=setTimeout(()=>{o.position.copy(target.pos);changed()},110)
  }else if(target)api.select(target.p.id,focus)
  else api.select(null)
 }
 canvas.addEventListener('dblclick',e=>{const part=pick(e);if(part&&(!playing||nav.locked)){e.stopImmediatePropagation();api.select(part.p.id,true)}},true)
 canvas.onpointercancel=canvas.onlostpointercapture=e=>{if(touches.delete(e.pointerId))cancel()}
 return {load,nav,focus,changed,lighting,select(id){selected=id;invalidate()},setMove(v){moving=v;canvas.style.cursor=v?'move':'grab'},mode(v){playing=v;nav.mode(v);if(v&&splitGoal)nav.fit();changed()},
  explode(){if(splitGoal)nav.fit();else{nav.exploded();separate(true)}},
  photos(){
    if(!s||busy)throw Error('Wait for the model to load.')
    if(playing)throw Error('Switch to Design first. This keeps live screens out of the archive.')
    if(split||splitGoal)throw Error('Assemble the model before capturing parts.')
    const initial=s
    return (id,key,wide)=>{
      if(playing||split||splitGoal||busy||initial!==s)throw Error('The assembly changed. Start the capture again.')
      const displays=[]
      s.root.traverse(o=>{
        const stock=s.stockDisplays.get(o.uuid)
        if(stock){displays.push([o,o.material]);o.material=stock}
      })
      try{return photograph(r,scene,s,outline,floor,id,key,wide)}
      finally{
        for(const [o,material] of displays)o.material=material
        r.render(scene,camera)
      }
    }
  },
  picture(){r.render(scene,camera);return canvas.toDataURL('image/png')},
  export(){return s.export()}}
}
