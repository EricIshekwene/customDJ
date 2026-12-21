import * as T from 'three'
import {wallPoint} from '../catalog/walls.js'
import {finishes} from './project.js'
import {wallLegend,layoutLegend} from './legends.js'
// Values are art-directed starting points in linear scene units, not material scans.
const coats={
 'Original':null,
 'Powder coat':{metalness:.17,roughness:.64},
 'Brushed alloy':{metalness:.78,roughness:.36},
 'Satin':{metalness:.37,roughness:.43},
 'Gloss':{metalness:.25,roughness:.21}
}
export function stylePanel(m,d,temp){
 const coat=coats[d.look?.coat]
 if(coat)Object.assign(m,coat)
 const tint=finishes[d.finish]
 if(!tint)return
 if(!m.map){m.color.set(tint);return}
 // Transfer neutral screen printing onto colored stock. A multiplier alone
 // clips white ink and makes characters disappear on pale metal.
 const img=m.map.image,canvas=document.createElement('canvas')
 canvas.width=img.width;canvas.height=img.height
 const ctx=canvas.getContext('2d',{willReadFrequently:true})
 ctx.drawImage(img,0,0)
 const pixels=ctx.getImageData(0,0,img.width,img.height),a=pixels.data
 const rgb=[1,3,5].map(i=>parseInt(tint.slice(i,i+2),16))
 const light=rgb[0]+rgb[1]+rgb[2]>432
 const hist=new Uint32Array(256)
 for(let i=0;i<a.length;i+=40)hist[(a[i]+a[i+1]+a[i+2])/3|0]++
 let peak=0
 for(let i=0;i<256;i++)if(hist[i]>hist[peak])peak=i
 for(let i=0;i<a.length;i+=4){
   const r=a[i],g=a[i+1],b=a[i+2],lum=(r+g+b)/3
   if(Math.max(r,g,b)-Math.min(r,g,b)>32)continue
   const letter=T.MathUtils.clamp((peak>120?peak-lum:lum-peak)/(peak>120?peak-16:225-peak),0,1)
   const shade=T.MathUtils.clamp(1+(lum-peak)*.007,.45,1.12)
   for(let k=0;k<3;k++)a[i+k]=(1-letter)*rgb[k]*shade+letter*(light?22:242)
 }
 ctx.putImageData(pixels,0,0)
 const map=new T.CanvasTexture(canvas)
 map.flipY=m.map.flipY;map.colorSpace=T.SRGBColorSpace;map.anisotropy=8
 m.map=map;m.color.set(0xffffff);temp.add(map)
}
export function inkTexture(canvas){
 const map=new T.CanvasTexture(canvas)
 map.colorSpace=T.SRGBColorSpace;map.anisotropy=8
 return map
}
export function wallMaterial(d,w,onCaption){
 const a=document.createElement('canvas'),s=Math.min(10,5900/w.width)
 a.width=Math.round(w.width*s);a.height=Math.round(w.depth*s)
 const c=a.getContext('2d')
 c.scale(s,s);c.fillStyle=w.side?'#282b31':'#1e2026'
 c.fillRect(0,0,w.width,w.depth)
 const ports=d.parts.filter(p=>p.face===w.face).map(p=>({...p,...wallPoint(w,p)}))
 const boxes=ports.map(p=>({x:p.x,y:p.y,w:Math.max(p.w,p.flange?.w||0),d:Math.max(p.d,p.flange?.d||0)}))
 const put=(text,x,y,width,size,engraved=false)=>{
   c.font='600 '+size+'px "Barlow Condensed", sans-serif'
   const label=Array.isArray(text)?layoutLegend(c,text,size,width):null
   width=label?label.width:Math.min(width,c.measureText(text).width)
   if(!width)return false
   if(x<width/2+2||x+width/2>w.width-2||y<size/2+1||y+size/2>w.depth-1)return false
   if(boxes.some(q=>Math.abs(x-q.x)<(width+q.w)/2+1&&Math.abs(y-q.y)<(size+q.d)/2+.7))return false
   boxes.push({x,y,w:width,d:size})
   c.fillStyle=engraved?'#b9bfca':'#e0e3e9'
   if(label)label.draw(x,y)
   else c.fillText(text,x,y,width)
   return true
 }
 c.textAlign='center';c.textBaseline='middle'
 ports.forEach((p,i)=>{
   const text=wallLegend(p)
   const step=boxes[i].d/2+3.3
   // Place input selectors below the full bank of projecting jack collars.
   // A clear spot by the recess can still be hidden by a neighbouring plug.
   const offsets=/^rear\.line_phono_/.test(p.src?.id)?[step+5,step+9,-step]:[-step,step]
   // Each RCA channel needs its own caption. Budget the pair together so
   // printing the first channel cannot consume the second one's space.
   const twin=typeof text==='string'&&/^rca_/i.test(p.style)&&/ [LR]$/.test(text)
     &&ports.find(q=>q!==p&&q.group===p.group&&q.group&&Math.abs(q.y-p.y)<1&&
       wallLegend(q)===text.slice(0,-1)+(text.endsWith('L')?'R':'L'))
   const limit=Math.max(17,p.w*1.3)
   const width=twin?Math.min(limit,Math.max(6,Math.abs(twin.x-p.x)-1.5)):limit
   for(const dy of offsets){
     if(put(text,p.x,p.y+dy,width,3.1)){
       onCaption?.(p,text,boxes.at(-1))
       break
     }
   }
   if(/knob|encoder/.test(p.type)){
     for(let j=-4;j<=4;j++){
       const angle=j*.57
       c.fillStyle='#949eae';c.beginPath();c.arc(p.x+(p.w/2+1.7)*Math.sin(angle),p.y-(p.d/2+1.7)*Math.cos(angle),.31,0,Math.PI*2);c.fill()
     }
   }
 })
 if(w.face==='front'&&d.look?.inscription){
   const text=d.look.inscription
   let done=false
   for(const scale of [6.5,5,3.6]){
     for(const x of [w.width/2,w.width*.25,w.width*.75,Math.min(83,w.width/2)])for(const y of [w.depth*.51,w.depth*.19,w.depth*.82]){
       if(!done)done=put(text,x,y,Math.min(122,w.width*.7),scale,true)
     }
   }
 }
 return new T.MeshStandardMaterial({map:inkTexture(a),metalness:w.side?.58:.21,roughness:.49})
}
export const environments={
 Studio:{sky:.89,key:1.6,keyColor:0xfff9f4,rim:1.26,rimColor:0xe6efff,exposure:.98,fill:0xffffff,power:0},
 Daylight:{sky:1.38,key:1.45,keyColor:0xf5faff,rim:.88,rimColor:0xffeed8,exposure:1.04,fill:0xc0e5ff,power:.45},
 Booth:{sky:.25,key:.85,keyColor:0xa3c6ff,rim:2.82,rimColor:0xa074ff,exposure:.94,fill:0xff4f86,power:1.6},
 Blackout:{sky:.088,key:.34,keyColor:0x94b9ff,rim:1.16,rimColor:0x5885ff,exposure:.8,fill:0x9e55ff,power:.53}
}

// A planar diffuser with pigment in the silicone and a recessed light source.
// The design target is a broad center and a softer falloff near the perimeter.
// Use exportable UVs and linear emission rather than a postprocessing glow.
function spread(){
 const c=document.createElement('canvas');c.width=256;c.height=192
 const ctx=c.getContext('2d'),image=ctx.createImageData(c.width,c.height)
 for(let y=0;y<c.height;y++)for(let x=0;x<c.width;x++){
   const u=Math.abs(2*(x+.5)/c.width-1),v=Math.abs(2*(y+.5)/c.height-1)
   const dist=Math.pow(u**5+v**5,.2)
   const intensity=.275+.725*(1-T.MathUtils.smoothstep(dist,.125,1.15))
   const i=4*(y*c.width+x)
   image.data[i]=image.data[i+1]=image.data[i+2]=Math.round(255*intensity)
   image.data[i+3]=255
 }
 ctx.putImageData(image,0,0)
 const map=new T.CanvasTexture(c);map.anisotropy=4
 return map
}
export function refineMaterial(o,device,textures){
 const m=o.material
 if(device==='rane-performer'&&m.name.startsWith('Diffuser pad ')){
   const p=o.geometry.attributes.position,uv=new T.BufferAttribute(new Float32Array(p.count*2),2)
   for(let i=0;i<p.count;i++)uv.setXY(i,.5+p.getX(i)/27.778,.5+p.getZ(i)/20.958)
   o.geometry.setAttribute('uv',uv)
   m.emissiveMap=textures.diffuser??=spread()
   if(!textures.seen.has(m)){m.emissiveIntensity*=1.66;textures.seen.add(m)}
 }
 if(device==='rane-four'&&/^(Satin record|Concentric cut • face)$/.test(m.name)){
   // The tangent of a spun metal surface runs radially across its grooves.
   // Build an orthonormal frame in rotor-local space. The highlight follows
   // the studio environment as the viewer turns the controller.
   const p=o.geometry.attributes.position,n=o.geometry.attributes.normal
   const t=new T.BufferAttribute(new Float32Array(p.count*4),4)
   const vec=new T.Vector3(),normal=new T.Vector3()
   for(let i=0;i<p.count;i++){
     normal.fromBufferAttribute(n,i).normalize()
     vec.set(p.getX(i),0,p.getZ(i)).projectOnPlane(normal)
     if(vec.lengthSq()<.00001)vec.set(-p.getZ(i),0,p.getX(i)).projectOnPlane(normal)
     vec.normalize()
     t.setXYZW(i,vec.x,vec.y,vec.z,1)
   }
   o.geometry.setAttribute('tangent',t)
   const alloy=new T.MeshPhysicalMaterial()
   T.MeshStandardMaterial.prototype.copy.call(alloy,m)
   alloy.defines={STANDARD:'',PHYSICAL:''}
   alloy.anisotropy=.77
   alloy.envMapIntensity=1.3
   o.material=alloy
 }
}
