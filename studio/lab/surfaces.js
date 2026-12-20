import * as T from 'three'
import {wallPoint} from '../catalog/walls.js'
import {finishes,words} from './project.js'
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
export function wallMaterial(d,w){
 const a=document.createElement('canvas'),s=Math.min(10,5900/w.width)
 a.width=Math.round(w.width*s);a.height=Math.round(w.depth*s)
 const c=a.getContext('2d')
 c.scale(s,s);c.fillStyle=w.side?'#282b31':'#1e2026'
 c.fillRect(0,0,w.width,w.depth)
 const ports=d.parts.filter(p=>p.face===w.face).map(p=>({...p,...wallPoint(w,p)}))
 const boxes=ports.map(p=>({x:p.x,y:p.y,w:Math.max(p.w,p.flange?.w||0),d:Math.max(p.d,p.flange?.d||0)}))
 const put=(text,x,y,width,size,engraved=false)=>{
   c.font='600 '+size+'px "Barlow Condensed", sans-serif'
   width=Math.min(width,c.measureText(text).width)
   if(x<width/2+2||x+width/2>w.width-2||y<size/2+1||y+size/2>w.depth-1)return false
   if(boxes.some(q=>Math.abs(x-q.x)<(width+q.w)/2+1&&Math.abs(y-q.y)<(size+q.d)/2+.7))return false
   boxes.push({x,y,w:width,d:size})
   c.fillStyle=engraved?'#b9bfca':'#e0e3e9'
   c.fillText(text,x,y,width)
   return true
 }
 c.textAlign='center';c.textBaseline='middle'
 ports.forEach((p,i)=>{
   const text=String(p.caption||p.label||p.name||words(p.src.id.split('.').at(-1))).split(' (')[0].toUpperCase().replace(/ PORT$/,'').replace(/ STEREO.*/,'')
   const step=boxes[i].d/2+3.3
   for(const sign of [-1,1]){
     if(put(text,p.x,p.y+step*sign,Math.max(17,p.w*1.3),3.1))break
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
