// Repaint the moving surface in its existing UVs. Estimate two colour clusters
// from the actual pixels and retain the antialiasing, relief and machining marks.
// Restrict this to single-colour printed keys, never to display or platter maps.
import {CanvasTexture,SRGBColorSpace} from 'three'

const luminance=rgb=>rgb.reduce((sum,v,i)=>sum+[.2126,.7152,.0722][i]*(v<=10?v/3294.6:((v/255+.055)/1.055)**2.4),0)
const contrast=(a,b)=>(Math.max(a,b)+.05)/(Math.min(a,b)+.05)

export function recolorKey(bytes,hex){
 const base=hex.slice(1).match(/../g).map(s=>parseInt(s,16))
 const bins=new Map()
 for(let i=0;i<bytes.length;i+=4){
   if(bytes[i+3]<200)continue
   const key=(bytes[i]>>4)*256+(bytes[i+1]>>4)*16+(bytes[i+2]>>4)
   let a=bins.get(key)
   if(!a){a=[0,0,0,0];bins.set(key,a)}
   for(let j=0;j<3;j++)a[j]+=bytes[i+j]
   a[3]++
 }
 const groups=[...bins.values()].sort((a,b)=>b[3]-a[3])
 if(!groups.length)return
 const average=a=>a.slice(0,3).map(v=>v/a[3])
 const bg=average(groups[0])
 const delta=a=>a.map((v,i)=>v-bg[i])
 const mag=v=>v.reduce((s,a)=>s+a*a,0)
 const candidate=groups.filter(a=>a[3]>=Math.max(4,bytes.length/4000)).map(average)
   .sort((a,b)=>mag(delta(b))-mag(delta(a)))[0]
 if(!candidate||mag(delta(candidate))<45**2)return
 const dir=delta(candidate),length=mag(dir),Y=luminance(base)
 const paper=[252,252,252],black=[8,9,11]
 const ink=contrast(Y,luminance(candidate))>=4.5?candidate:
   contrast(Y,luminance(black))>contrast(Y,luminance(paper))?black:paper
 for(let i=0;i<bytes.length;i+=4){
    const a=((bytes[i]-bg[0])*dir[0]+(bytes[i+1]-bg[1])*dir[1]+(bytes[i+2]-bg[2])*dir[2])/length
    // Keep variation in the base within the base cluster instead of mistaking
    // reflected highlights on a turned face for extra printed characters.
    const f=Math.min(1,Math.max(0,(a-.12)/.88))
    for(let j=0;j<3;j++){
       const grain=(bytes[i+j]-bg[j]-f*dir[j])*.6
       bytes[i+j]=base[j]*(1-f)+ink[j]*f+grain
    }
 }
 return {ink,light:luminance(ink)>Y}
}

export function paintedKey(material,color,state){
 const input=material.map,im=input.image
 const id=input.uuid+color
 state.keyPaint??=new Map()
 if(!state.keyPaint.has(id)){
   const canvas=document.createElement('canvas')
   canvas.width=im.width;canvas.height=im.height
   const ctx=canvas.getContext('2d')
   ctx.drawImage(im,0,0)
   const pixels=ctx.getImageData(0,0,canvas.width,canvas.height)
   const result=recolorKey(pixels.data,color)
   if(!result)return material
   ctx.putImageData(pixels,0,0)
   const texture=new CanvasTexture(canvas)
   texture.flipY=input.flipY;texture.colorSpace=SRGBColorSpace
   texture.anisotropy=input.anisotropy
   texture.repeat.copy(input.repeat);texture.offset.copy(input.offset)
   texture.center.copy(input.center);texture.rotation=input.rotation
   texture.channel=input.channel;texture.wrapS=input.wrapS;texture.wrapT=input.wrapT
   state.temp.add(texture)
   state.keyPaint.set(id,{texture,light:result.light})
 }
 const {texture,light}=state.keyPaint.get(id)
 const m=material.clone()
 m.color.set(0xffffff);m.map=texture
 // A dark inscription cannot emit. Light guides remain independent meshes.
 if(!light||!m.emissiveMap){m.emissive?.set(0);m.emissiveMap=null}
 state.temp.add(m)
 return m
}
