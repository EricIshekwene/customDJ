import {readFileSync} from 'node:fs'
import {join} from 'node:path'
import {createCanvas,loadImage} from '@napi-rs/canvas'

// Draw the mounted part in context, using the exact review crop for this model.
export async function mountedPreview(site,file,d,hash){
 const index=JSON.parse(readFileSync(file))
 if(index.model!==hash||d.parts.length!==index.rows.length)throw Error('Stale mounted preview '+d.id)
 const rows=new Map(index.rows.map(r=>[r.id,r])),pictures=new Map()
 const c=createCanvas(1760,136*Math.ceil(d.parts.length/10)),ctx=c.getContext('2d')
 ctx.imageSmoothingQuality='high'
 ctx.fillStyle='#ebeff4';ctx.fillRect(0,0,c.width,c.height)
 for(const [i,p] of d.parts.entries()){
   const {view,crop:[x,y,x1,y1]}=rows.get(p.id).samples[0]
   if(!pictures.has(view))pictures.set(view,await loadImage(join(site,'angles',d.id,view+'.jpg')))
   const img=pictures.get(view),w=x1-x,h=y1-y
   const k=Math.min(176/w,136/h)
   // Some tall or wide parts have a centred matte outside the photo.
   // Clip the source only and use the same scale on both destination axes.
   const l=Math.max(x,0),t=Math.max(y,0),width=Math.min(x1,img.width)-l,height=Math.min(y1,img.height)-t
   if(!Number.isFinite(k)||k<=0||!(width>0&&height>0))throw Error('Invalid crop '+p.id)
   const tx=176*(i%10)+(176-w*k)/2+(l-x)*k,ty=136*Math.floor(i/10)+(136-h*k)/2+(t-y)*k
   ctx.drawImage(img,l,t,width,height,tx,ty,width*k,height*k)
 }
 return c.toBuffer('image/webp',92)
}
