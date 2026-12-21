import {paintedKey} from './key-finish.js'
import {bridgePlan} from './euphonia.js'
import {playerDisplay,mixerDisplay,nxsJog} from './waves.js'
import {requirePrintCheck} from './print-check.js'
import {instrument,drawInstrument} from '../web/instruments.js'
import {flxDisplay} from './jog.js'
import {setupArms} from './arms.js'
import {actuator,rotorAngle} from '../web/mechanics.js'
import {stylePanel,refineMaterial} from './surfaces.js'
import * as T from 'three'
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js'
import {GLTFExporter} from 'three/addons/exporters/GLTFExporter.js'
import {paints,finishes,bankRole,sideOf,sides} from './project.js'
import {chassis,plate,openings} from './plate.js'
export const label=o=>o.userData.name||o.name
const std=new GLTFLoader()
const v2='rane-performer'
const layer={ 'Acrylic disc':93,'Grooved surface':93,'Cue sticker':107,'Slip ring':52,'Fixed bezel':9,LCD:21,Aperture:37,Lens:62 }
function release(root){
 const all=new Set()
 root.traverse(o=>{
  if(!o.isMesh)return
  all.add(o.geometry)
  for(const m of [o.material].flat()){
    for(const tex of Object.values(m))if(tex?.isTexture)all.add(tex)
    all.add(m)
  }
 })
 all.forEach(o=>o.dispose())
}
function setRootTransform(o,m){
 m.decompose(o.position,o.quaternion,o.scale)
 o.updateMatrix()
}
export function unpack(g,d,refined=false){
 const textures={seen:new Set()}
 const src=g.scene
 src.scale.setScalar(1000)
 src.updateMatrixWorld(true)
 const parts=new Map(),hosts=[]
 src.traverse(o=>{
  const id=label(o)
  if(d.byId.has(id))hosts.push(o)
  if(!o.isMesh)return
  o.castShadow=o.receiveShadow=true
  if(id.startsWith('Lens.')){
    o.castShadow=false
    o.material=new T.MeshPhysicalMaterial({color:0xfafbff,transmission:.985,roughness:.036,thickness:['cdj-3000x','cdj-2000nxs2','djs-1000','xdj-1000mk2','xdj-700'].includes(d.id)?.31:d.id==='ddj-flx10'?.46:1.21,ior:1.49,specularIntensity:d.id==='ddj-flx10'?.23:.56,envMapIntensity:.28})
  }
  if(id.startsWith('Aperture.'))o.castShadow=false
  if(refined)refineMaterial(o,d.id,textures)
  if(o.material.map)o.material.map.anisotropy=6
 })
 // Three sanitizes dots in node names. Use the original glTF names for all joins.
 for(const o of hosts){
  const p=d.byId.get(label(o))
  const m=o.matrixWorld.clone()
  o.removeFromParent()
  setRootTransform(o,m)
  if(d.id===v2&&p.axis){
   const slot=new T.Group()
   slot.name=p.id
   slot.position.set(p.x-d.width/2,d.height,p.y-d.depth/2)
   o.position.sub(slot.position)
   o.userData.name=o.name='Cap:'+p.id
   slot.add(o)
   parts.set(p.id,slot)
  }else{
   if(d.id!==v2)o.position.y+=d.height
   parts.set(p.id,o)
  }
 }
 if(parts.size!==d.parts.length)throw Error('Model missing '+(d.parts.length-parts.size)+' components on '+d.name)
 if(d.id!==v2)src.position.y+=d.height
 return {id:d.id,info:d,parts,body:src,dispose(){release(src);parts.forEach(release)}}
}
export function library(db){
 const cache=new Map()
 function key(id,d){return (d.look.refined&&db.devices.get(id).refined?'finishes/':'models/')+id}
 async function fetchDevice(id,d){
  const path=key(id,d)
  if(!cache.has(path)){
   const source=db.modelBytes?std.parseAsync(db.modelBytes(path+'.glb').buffer,''):std.loadAsync(path+'.glb')
   const job=source.then(g=>unpack(g,db.devices.get(id),path.startsWith('finishes/')))
   cache.set(path,job)
   job.catch(()=>cache.delete(path))
  }
  return cache.get(path)
 }
 return {
  async load(d){
   const need=new Set(d.parts.map(p=>p.src.device))
   if(!d.custom)need.add(d.id)
   for(const p of d.parts)if(p.extra&&p.group&&p.original.type==='display')need.add(p.original.device)
   const found=new Map()
   found.keep=new Set([...need].map(id=>key(id,d)))
   // Limit peak decode pressure for recipes containing many different instruments.
   const queue=[...need]
   async function worker(){while(queue.length){const id=queue.shift();found.set(id,await fetchDevice(id,d))}}
   await Promise.all([worker(),worker()])
   return found
  },
  prune(found){
   for(const [id,item] of cache)if(!found.keep.has(id)&&cache.size>Math.max(found.size,3)){
    cache.delete(id);item.then(x=>x.dispose()).catch(()=>{})
   }
  }
 }
}
function liveDisplay(o,p,engine,state){
 const name=label(o),c=document.createElement('canvas')
 const role=p.role
 const isPads=role.endsWith('.pads')||name.startsWith('OLED.Pads')
 const isFX=role==='mixer.screen'||name==='OLED.FX'
 const round=name.startsWith('Pixels:')&&role.endsWith('.jog')
 const flx=round&&p.src.device==='ddj-flx10'
 const landscape=!isFX&&!isPads&&p.type==='display'&&p.w/p.d>1.12
 c.width=flx?520:isPads?800:landscape?800:360
 c.height=flx?520:round?360:isPads?86:isFX?120:landscape?Math.round(800/Math.min(5,p.w/p.d)):480
 const player=['cdj-3000','cdj-2000nxs2'].includes(p.src.device)&&p.src.id==='hood.display'&&!isFX&&!isPads
 const mixer=p.src.device==='djm-s11'&&p.src.id==='mixer.touch_screen'&&isFX
 if(player){c.width=800;c.height=448}
 if(mixer){c.width=480;c.height=600}
 const readout=instrument(p.src,role)
 if(readout){c.width=720;c.height=Math.round(720*readout.depth/readout.width)}
 const map=new T.CanvasTexture(c)
 map.flipY=false;map.colorSpace=T.SRGBColorSpace;map.anisotropy=6
 const m=new T.MeshStandardMaterial({color:0x000000,emissiveMap:map,emissive:0xffffff,emissiveIntensity:1.36,roughness:.66})
 state.temp.add(m);state.temp.add(map)
 state.stockDisplays.set(o.uuid,o.material)
 o.material=m;o.receiveShadow=false
 state.screens.push(()=>{
   const side=sideOf(bankRole(role,engine.banks))
   if(player)playerDisplay(c,engine,side)
   else if(mixer)mixerDisplay(c,engine)
   else if(readout)drawInstrument(c,readout,engine,side)
   else if(isPads)engine.drawPads(side,c)
   else if(isFX)engine.drawFx(c)
   else if(flx)flxDisplay(c,engine,side)
   else if(round&&['cdj-2000nxs2','xdj-1000mk2'].includes(p.src.device))nxsJog(c,engine,side)
   else if(round)roundDisplay(c,engine,side,['ns4fx','mixtrack-platinum-fx'].includes(p.src.device))
   else if(landscape)wideDisplay(c,engine,side)
   else engine.draw(side,c)
   map.needsUpdate=true
 })
}
function roundDisplay(canvas,engine,side,led){
 const c=canvas.getContext('2d'),t=engine.state(side),r=180
 c.fillStyle='#090c10';c.fillRect(0,0,360,360)
 c.save();c.translate(r,r)
 const arc=(rad,theta,weight,color)=>{
   c.lineWidth=weight;c.strokeStyle=color;c.beginPath()
   c.arc(0,0,rad,-Math.PI/2,theta-Math.PI/2);c.stroke()
 }
 const color=led?'#ff3a28':({L:'#69b3ff',R:'#68f0da',C:'#ffbf64',D:'#be92ff'})[side],u=t.time/t.duration
 arc(156,Math.PI*2,15,'#303641');arc(156,2*Math.PI*u,15,color)
 c.fillStyle=led?color:'white';c.textAlign='center';c.font='600 51px Barlow Condensed,sans-serif'
 c.fillText(t.bpm.toFixed(1),0,-55)
 const sec=Math.max(0,t.duration-t.time)
 c.font='600 38px Barlow Condensed,sans-serif'
 c.fillText('−'+Math.floor(sec/60)+':'+String(Math.floor(sec%60)).padStart(2,'0')+'.'+Math.floor(sec*10)%10,0,91)
 const peaks=engine.tracks[side].peaks,n=peaks.length/4
 for(let x=-128;x<128;x+=3){
   const k=Math.floor((u+x/(82*t.duration))*n)
   if(k<0||k>=n)continue
   const amp=1+Math.max(peaks[k*4],peaks[k*4+1])*48
   c.fillStyle=peaks[k*4+2]>.3?'#ff9d70':color
   c.fillRect(x,-amp,2,amp*2)
 }
 c.fillStyle='white';c.fillRect(-1.5,-40,3,80)
 c.rotate(t.angle);c.fillRect(-4,-177,8,42)
 c.restore()
}
function wideDisplay(canvas,engine,side){
 const ctx=canvas.getContext('2d'),t=engine.state(side),{width:w,height:h}=canvas
 const peaks=engine.tracks[side].peaks,n=peaks.length/4
 const blue=({L:'#85caff',R:'#62f5b9',C:'#ffc674',D:'#c7b1ff'})[side]
 ctx.fillStyle='#080c12';ctx.fillRect(0,0,w,h)
 ctx.fillStyle='white';ctx.font='600 '+Math.min(44,h*.17)+'px Barlow Condensed,sans-serif'
 ctx.fillText(t.name,22,h*.21,490)
 ctx.fillStyle=blue;ctx.fillText(t.bpm.toFixed(1)+' BPM',570,h*.21,200)
 const frac=t.time/t.duration,mid=h*.54
 for(let i=0;i<w;i+=3){
  const k=4*Math.floor((frac+(i/w-.5)*Math.min(1,10/t.duration))*n)
  if(k<0||k>=peaks.length)continue
  ctx.fillStyle=peaks[k+2]>.32?'#f9ac6e':blue
  const dy=h*.24*Math.max(peaks[k],peaks[k+1])
  ctx.fillRect(i,mid-dy,2,2*dy+.8)
 }
 ctx.fillStyle='#fff';ctx.fillRect(w/2,h*.27,2,h*.55)
 ctx.fillStyle='#455061';ctx.fillRect(16,h*.89,w-32,5)
 ctx.fillStyle=blue;ctx.fillRect(16,h*.89,(w-32)*frac,5)
}
function decorate(o,p,s,engine){
 const part={o,p,actuator:actuator(p,o),angle:o.rotation.y,pose:o.quaternion.clone(),pos:o.position.clone(),cap:null,rotor:null,rocker:null,signals:[]}
 o.userData.slot=p.id
 o.traverse(a=>{
  const n=label(a)
  if(/^Rotor[:.]/.test(n))part.rotor=a
  if(n.startsWith('Cap:')){
    part.cap=a
    s.layers.push([a,a.position.y,18])
  }
  if(n.startsWith('Lamp:')&&a.userData.travelMm){
    const lamp={node:a,travel:a.userData.travelMm,raised:a.userData.raised}
    part.lamp=lamp
    s.lamps.set([p.group,p.src.device,a.userData.switch].join('/'),lamp)
  }
  if(p.face==='top'&&p.src.device!==v2){
    const distance=/^Rotor:/.test(n)?25:/^Pixels:/.test(n)?(p.type==='display'?20:10):/^Annular glass|^Cover lip|^Lens gasket/.test(n)?17:/^Slipmat|^Mat pinstripe/.test(n)?16:0
    if(distance)s.layers.push([a,a.position.y,distance])
  }
  if(n.startsWith('FX rocker'))part.rocker=a
  if(layer[n.split('.')[0]])s.layers.push([a,a.position.y,layer[n.split('.')[0]]])
  if(!a.isMesh)return
  if(/^(LCD\.|OLED\.|Pixels:)/.test(n)&&p.role){liveDisplay(a,p,engine,s);return}
  if(n.startsWith('LED.')){
    // The physical mixer can have more channels than our four-deck engine.
    if(/(?:^|\.)(?:ch|channel)_?[56]_meter/.test(p.src.id))return
    const channel=n.split('.')
    if(p.src.id.endsWith('.main_meter_r'))channel[3]='1'
    s.lights.push([a,a.material,channel])
  }
  const color=paints[p.paint]
  if(color){
   const name=a.material.name
   if(a.material.map){
     if((p.src.capArtwork||p.src.capText)&&/button|key|switch|pad/.test(p.type))
       a.material=paintedKey(a.material,color,s)
     return
   }
   if(/gasket|diode|liner|spindle|well|chrom|index|strobe|screw|shadow|aperture|lens|letter|pointer|inlay|window|glass|pixel/i.test(name+' '+n))return
   if(/jog|platter/.test(p.type)&&!/acrylic|grip|record|groove|skirt/i.test(name))return
   const m=a.material.clone()
   m.color.set(color)
   if(m.emissive?.getHex())m.emissive.set(color)
   a.material=m;s.temp.add(m)
  }
 })
 const assignment=p.src.id.match(/^mixer\.beatfx_ind_ch([1-4])$/)
 if(assignment&&p.src.device==='ddj-flx10'){
   part.fxChannel=Number(assignment[1])-1
   o.traverse(a=>{
    if(!a.isMesh||!a.material?.emissive)return
    const m=a.material,dim=m.clone(),glow=m.clone()
    glow.emissive.set('#2a86ff');glow.emissiveIntensity=1.8
    dim.emissiveIntensity=0;dim.color.multiplyScalar(.16)
    part.signals.push([a,m,glow,dim]);s.temp.add(glow);s.temp.add(dim)
   })
 }
 if(!part.actuator&&p.role&&/pad|button|lever|switch/.test(p.type)){
   o.traverse(a=>{
     if(!a.isMesh||!a.material?.emissive||Array.isArray(a.material))return
     const m=a.material
     if(m.map&&!m.emissiveMap)return
     if(!m.emissive.getHex()&&!/cap |diffuser|actuator|key|illumin|led|light|glow|lit |paddle|button/i.test(m.name+' '+label(a)))return
     if(/glass|lens|gasket|inlay|print|letter|body|screw|frame|mount|stud/i.test(m.name))return
     const glow=m.clone()
     if(!glow.emissive.getHex())glow.emissive.set('#78baff')
     glow.emissiveIntensity=Math.max(.55,glow.emissiveIntensity*2)
     const dim=m.clone();dim.emissiveIntensity=.045;dim.color.multiplyScalar(.36)
     part.signals.push([a,m,glow,dim]);s.temp.add(glow);s.temp.add(dim)
   })
 }
 if(p.face!=='top'&&p.extra){
    const axis=['front','rear'].includes(p.face)?'z':'x'
    const delta=['front','right'].includes(p.face)?56:-56
    s.layers.push([o,o.position[axis],delta,axis])
 }
 if(p.face==='top')s.layers.push([o,o.position.y,part.rotor?86:/knob|encoder|fader/.test(p.type)?103:76])
 s.parts.set(p.id,part)
}
// A whole sloped display module travels with its panel. Standalone controls
// mount on the new face. Use donor datums in mm, including negative overhangs.
function displayModules(d,assets,s){
 const groups=new Map()
 for(const mount of openings(d).auxiliary){
  const p=d.parts.find(q=>q.id===mount.id)
  if(!p?.extra||!p.group)continue
  const donor=assets.get(mount.device),host=donor.parts.get(p.original.id)
  const supports=[]
  donor.body.traverse(o=>{if(['Display hood','Browse wing'].includes(label(o)))supports.push(o)})
  if(!supports.length||Math.abs(host.rotation.x)<.05)continue
  const offset=new T.Vector3(p.x-d.width/2-host.position.x,d.height-donor.info.height,p.y-d.depth/2-host.position.z)
  const group=new T.Group()
  group.name='Display mount '+p.group
  group.position.copy(offset)
  donor.body.updateMatrixWorld(true)
  for(const mesh of supports){
    const o=mesh.clone()
    setRootTransform(o,mesh.matrixWorld);group.add(o)
  }
  s.root.add(group)
  s.layers.push([group,offset.y,45])
  groups.set(p.group,{offset,dev:mount.device,tilt:host.rotation.x})
 }
 return groups
}
// Read the fitted hardware, including the recessed seat, trim and switch skirt.
// A dossier dimension can describe only the moving actuator or a panel cut.
export function mountedBounds(parts,assets){
 const bounds=new Map()
 for(const p of parts){
   if(p.face!=='top')continue
   const host=assets.get(p.src.device).parts.get(p.src.id)
   const box=new T.Box3().setFromObject(host)
   if(box.isEmpty())continue
   bounds.set(p.id,{
     w:2*Math.max(host.position.x-box.min.x,box.max.x-host.position.x),
     h:2*Math.max(host.position.z-box.min.z,box.max.z-host.position.z)
   })
 }
 return bounds
}
export function assembly(d,assets,engine){
 const state={root:new T.Group(),parts:new Map(),temp:new Set(),layers:[],lamps:new Map(),screens:[],lights:[],stockDisplays:new Map(),generated:[]}
 const s=state
 s.root.name='CustomDJ'
 s.dispose=()=>{s.temp.forEach(x=>x.dispose());s.generated.forEach(release)}
 const base=d.custom?chassis(d):assets.get(d.id).body.clone()
 if(d.custom)s.generated.push(base)
 const bridge=d.id==='alphatheta-euphonia'&&d.rebuilt?bridgePlan(d):null
 base.traverse(o=>{
  const n=label(o)
  if(bridge&&o.parent)bridge.prepare(o,n,label(o.parent),s.layers)
  if(!o.isMesh)return
  if(d.custom&&/^(Wall|Internal shadow) /.test(n)){
    const side=n.split(' ').at(-1),axis=['front','rear'].includes(side)?'z':'x'
    s.layers.push([o,o.position[axis],['front','right'].includes(side)?24:-24,axis])
  }
  const m=o.material
  const top=/^(Panel(Mixer|Faders|Left|Right)|Plate)$/.test(n)||/^Silkscreen • (Plate|Panel)/.test(m.name)
  if(top){
    if(d.rebuilt){o.visible=false;return}
    s.layers.push([o,o.position.y,46])
    if(finishes[d.finish]||d.look.coat!=='Original'){
      o.material=m.clone()
      stylePanel(o.material,d,s.temp)
      s.temp.add(o.material)
    }
  }
 })
 s.root.add(base)
 if(d.rebuilt){
  const sheet=plate({...d,inkBounds:mountedBounds(d.parts,assets)})
  s.generated.push(sheet);sheet.position.y=d.custom?0:.25
  s.root.add(sheet);s.layers.push([sheet,sheet.position.y,45])
 }
 const modules=displayModules(d,assets,s)
 for(const p of d.parts){
  const donor=assets.get(p.src.device).parts.get(p.src.id)
  const o=donor.clone()
  const group=modules.get(p.group)
  if(p.face!=='top'&&d.custom){
    o.position.set(p.x-d.width/2,d.height+p.z,p.y-d.depth/2)
    const phi={front:0,rear:Math.PI,right:Math.PI/2,left:-Math.PI/2}[p.face]
    o.quaternion.setFromEuler(new T.Euler(Math.PI/2,phi,0,'YXZ'))
  }else if(!p.extra&&!p.moved&&(!d.rebuilt||bridge?.preserve(p))){
    if(p.swapped){
      const stock=assets.get(d.id).parts.get(p.original.id)
      o.position.copy(stock.position);o.quaternion.copy(stock.quaternion)
    }
  }else if(group&&group.dev===p.original.device&&!p.moved&&Math.abs(assets.get(group.dev).parts.get(p.original.id).rotation.x-group.tilt)<.005){
    const slot=assets.get(group.dev).parts.get(p.original.id)
    o.position.copy(slot.position).add(group.offset);o.quaternion.copy(slot.quaternion)
  }else if(!p.extra&&!p.moved&&(!d.rebuilt||p.face!=='top'||Math.abs(assets.get(d.id).parts.get(p.original.id).rotation.x)>.15)){
    const stock=assets.get(d.id).parts.get(p.original.id)
    o.position.copy(stock.position);o.quaternion.copy(stock.quaternion)
  }else if(p.face==='top'){
    o.rotation.x=0
    o.position.set(p.x-d.width/2,d.height+(d.custom?0:.25),p.y-d.depth/2)
  }
  o.userData.name=o.name=p.id
  o.userData.source=p.src.device+'/'+p.src.id
  o.userData.role=p.role
  if(p.src.capArtwork)o.userData.capArtwork=p.src.capArtwork
  s.root.add(o)
  decorate(o,p,s,engine)
 }
 for(const item of s.parts.values()){
   const p=item.p
   const light=item.lamp||s.lamps.get([p.group,p.src.device,p.src.id].join('/'))
   if(light)item.toggleLamp=()=>{
     light.raised=!light.raised
     light.node.position.y=light.raised?light.travel:0
     return light.raised
   }
 }
 s.arms=setupArms(s,engine)
 const lamps=['#1e2127','#35ee86','#ffb712','#ff3535'].map(color=>new T.MeshBasicMaterial({color,toneMapped:false}))
 lamps.forEach(m=>s.temp.add(m))
 const counts=new Map()
 for(const [,,[,,id,l,i]] of s.lights)counts.set(id+'/'+l,Math.max(counts.get(id+'/'+l)||0,Number(i)+1))
 s.tick=(play,split,dt)=>{
  if((!play||split)&&s.arms.some(a=>a.active))for(const a of s.arms)a.update(false,{[a.side()]:{}},0)
  if(s.lastSplit!==split){
    s.lastSplit=split
    for(const [o,base,amount,axis='y'] of s.layers)o.position[axis]=base+amount*split
  }
  const active=Object.fromEntries(engine.sides.map(k=>[k,engine.state(k)])),master=engine.outputMeters()
  const fx=engine.fxState?.()
  s.animating=false
  for(const {o,p,cap,pose,rotor,rocker,signals,fxChannel,actuator} of s.parts.values()){
   const resolved=bankRole(p.role,engine.banks),side=active[sideOf(resolved)]||active.L
   if(rocker&&['cdj-3000x','cdj-2000nxs2','xdj-1000mk2'].includes(p.src.device)&&resolved.endsWith('.slip_reverse'))rocker.rotation.x=play&&side.reverse?-.24:0
   if(rocker&&resolved.startsWith('mixer.fx_paddle_')&&!rocker.userData.gripped)rocker.rotation.x=play&&engine.lit?.(resolved)?-.21:0
   if(fxChannel!=null&&fx){
     for(const [a,stock,light,dim] of signals)a.material=!play?stock:fx.active[fxChannel]?light:fx.assigned[fxChannel]?stock:dim
   }else if(signals.length){
     const bank=resolved.startsWith('bank.')?resolved.split('.'):null
     const pad=resolved.match(/\.pad_([1-8])$/)?.[1]
     const on=play&&(resolved.endsWith('.start_stop')?side.playing:resolved.endsWith('.loop_on')?side.loop:pad?side.hot===Number(pad):bank?engine.banks[bank[1]]===bank[2]:engine.lit?.(resolved))
     const off=play&&((pad&&side.padMode!=='jump'&&side.cues?.[Number(pad)-1]==null)||bank&&bank[2]!=='toggle'&&!on)
     for(const [a,stock,light,dim] of signals)a.material=on?light:off?dim:stock
   }
   if(rotor)rotor.rotation.y=p.role?-rotorAngle(p,side):0
   const val=engine.value(resolved)
   if(actuator?.tick(play,val,engine.lit?.(resolved),side.brake,dt))s.animating=true
   if(cap&&p.axis){
    const v=play&&p.role?(p.role.includes('fader_ch')?1-val:val):p.home??.5
    cap.position[p.axis==='x'?'x':'z']=(v-.5)*(p.travel||0)
   }else if(/knob|encoder|rotary/.test(p.type)&&p.role){
     o.quaternion.copy(pose)
     if(play)o.rotateY(resolved.endsWith('.motor')?(side.motor?-.67:0):(.5-val)*4.74)
   }
  }
  if(play&&!split)for(const arm of s.arms)if(arm.update(play,active,dt??1/60))s.animating=true
  for(const [m,stock,[,,id,l,i]] of s.lights){
    const channel=sides[Number(id?.match(/^ch([1-4])_meter/)?.[1])-1]
    const v=id==='main_meter'?master[+l]||0:active[engine.banks.linkMixer?engine.banks[channel]||channel:channel]?.level||0
    const count=counts.get(id+'/'+l)||8
    m.material=play?lamps[+i<Math.round(v*count)?(+i>=count-1?3:+i>=count*.62?2:1):0]:stock
  }
 }
 // Only original generated loops may be captured. Never embed local song
 // titles, waveforms or file metadata when saving a portable design.
 s.export=()=>{
   const demo=engine.sides.every(k=>engine.tracks[k]?.demo===true)
   if(demo)for(const paint of s.screens)paint()
   return saveGeometry(s.root,s.stockDisplays,demo)
 }
 return s
}
export async function saveGeometry(root,stockDisplays=new Map(),demo=false){
  const clone=root.clone(),a=[],b=[]
  root.traverse(o=>a.push(o));clone.traverse(o=>b.push(o))
  for(let i=0;i<a.length;i++){
   const o=b[i]
   if(o.isMesh&&o.geometry.attributes.normal){
     const normal=o.geometry.attributes.normal,vec=new T.Vector3()
     for(let j=0;j<normal.count;j++){
       if(Math.abs(vec.fromBufferAttribute(normal,j).length()-1)<.0005)continue
       o.geometry=o.geometry.clone()
       const a=o.geometry.attributes.normal
       for(let k=0;k<a.count;k++){
         vec.fromBufferAttribute(a,k)
         if(!vec.lengthSq())vec.set(0,1,0)
         vec.normalize();a.setXYZ(k,vec.x,vec.y,vec.z)
       }
       break
     }
   }
   if(stockDisplays.has(a[i].uuid)){
     const map=o.material.emissiveMap
     if(demo&&map?.isCanvasTexture){
       // Freeze at click time, before the asynchronous glTF encoder runs.
       const copy=document.createElement('canvas'),frame=map.image
       copy.width=frame.width;copy.height=frame.height
       copy.getContext('2d').drawImage(frame,0,0)
       const snapshot=new T.CanvasTexture(copy)
       snapshot.flipY=map.flipY;snapshot.colorSpace=map.colorSpace
       o.material=o.material.clone();o.material.emissiveMap=snapshot
     }else o.material=stockDisplays.get(a[i].uuid)
   }
   if(o.isMesh&&o.material.thickness){o.material=o.material.clone();o.material.thickness/=1000}
  }
  clone.scale.multiplyScalar(.001)
  clone.updateMatrixWorld(true)
  const buf=await new GLTFExporter().parseAsync(clone,{binary:true,trs:true,onlyVisible:true})
  requirePrintCheck(new Uint8Array(buf),'Exported assembly')
  return new Blob([buf],{type:'model/gltf-binary'})
 }
