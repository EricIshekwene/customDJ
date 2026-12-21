// Pair only the project's own earlier renders and the new Blender renders.
// Detect the long straight silhouette edges, scale isotropically and preserve
// a small border. This is a presentation aid. It is excluded from all grades.
import {createCanvas,loadImage} from '@napi-rs/canvas'
import {existsSync,mkdirSync,readFileSync,writeFileSync} from 'node:fs'
import {createHash} from 'node:crypto'
import {join} from 'node:path'
const root=join(process.env.OUT,'BuilderV3'),temp=process.env.SCR,folder=join(root,'compare')
mkdirSync(folder,{recursive:true})
const ds=JSON.parse(readFileSync(join(root,'catalog.json'))).devices
function frame(img,d){
 const w=img.width,h=img.height,c=createCanvas(w,h),ctx=c.getContext('2d')
 ctx.fillStyle='#fff';ctx.fillRect(0,0,w,h);ctx.drawImage(img,0,0)
 const a=ctx.getImageData(0,0,w,h).data,r=d.width/d.depth
 const xs=new Float32Array(w),ys=new Float32Array(h)
 for(let y=0;y<h;y++)for(let x=0;x<w;x++){
   const i=4*(y*w+x)
   if(a[i]+a[i+1]+a[i+2]<(d.id==='xone-96'?635:368)){
      xs[x]++;ys[y]++
   }
 }
 const bounds=(v,scale)=>{
   const threshold=scale*.29
   const a=v.findIndex(x=>x>threshold),b=v.findLastIndex(x=>x>threshold)
   return a<0?[0,v.length]:[a,b+1]
 }
 const [x0,x1]=bounds(xs,Math.min(h,w/r)),[y0,y1]=bounds(ys,Math.min(w,h*r))
 const width=x1-x0,height=y1-y0,ratio=width/height/r
 return {x:(x0+x1)/2,y:(y0+y1)/2,width,height,ratio}
}
const selected=process.argv.slice(2),summaryPath=join(folder,'index.json')
const summary=selected.length&&existsSync(summaryPath)?JSON.parse(readFileSync(summaryPath)):{}
const index=join(root,'angles/index.json')
const captures=new Map((existsSync(index)?JSON.parse(readFileSync(index)):[]).map(o=>[o.id,o]))
for(const d of ds){
 if(selected.length&&!selected.includes(d.id))continue
 const sources=[['jpg','png'].map(ext=>'../device-dossiers/'+d.id+'/model/renders/top.'+ext).find(f=>existsSync(f)),join(temp,d.id==='rane-performer'?'inspection/performer/build/overhead.jpg':'factory/check/'+d.id+'-top.jpg')]
 if(!sources[0])sources[0]=join(temp,'factory/check/stage1',d.id+'-top.jpg')
 if(!existsSync(sources[0])){delete summary[d.id];continue}
 const latest=captures.get(d.id)
 if(latest?.coverage&&latest.hash===createHash('sha256').update(readFileSync(join(root,latest.model))).digest('hex')){
   sources[1]=join(root,latest.folder||'angles/'+d.id,'top.jpg')
 }
 const pair=await Promise.all(sources.map(f=>loadImage(f)))
 const w=Math.min(2140,Math.round(2140*d.width/d.depth)),h=Math.round(w*d.depth/d.width)
 summary[d.id]=[]
 for(const [i,img] of pair.entries()){
   const {x,y,width,height,ratio}=frame(img,d)
   const c=createCanvas(w,h),ctx=c.getContext('2d')
   ctx.fillStyle=i?'#e6e7ea':'#fff';ctx.fillRect(0,0,w,h)
   const k=.91*Math.min(w/width,h/height)
   ctx.imageSmoothingQuality='high'
   ctx.drawImage(img,w/2-x*k,h/2-y*k,img.width*k,img.height*k)
   const file=d.id+(i?'-v3':'-original')+'.webp'
   writeFileSync(join(folder,file),c.toBuffer('image/webp',93))
   summary[d.id].push({file,ratio:+ratio.toFixed(3),width,height})
   if(Math.abs(ratio-1)>.04)console.log(d.id,i,ratio.toFixed(3),width,height)
 }
}
writeFileSync(join(folder,'index.json'),JSON.stringify(summary,null,2))
