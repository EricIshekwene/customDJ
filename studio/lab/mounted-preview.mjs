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
   if(!Number.isFinite(k)||k<=0||x1>img.width||y1>img.height)throw Error('Invalid crop '+p.id)
   ctx.drawImage(img,x,y,w,h,176*(i%10)+(176-w*k)/2,136*Math.floor(i/10)+(136-h*k)/2,w*k,h*k)
 }
 return c.toBuffer('image/webp',92)
}
