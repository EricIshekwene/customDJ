import * as T from 'three'
import {zipSync,strToU8} from 'three/addons/libs/fflate.module.js'

export const directions={top:[0,1,0],front:[0,0,1],right:[1,0,0],rear:[0,0,-1],left:[-1,0,0],bottom:[0,-1,0],
 'front-left':[-.76,.86,1],'front-right':[.76,.86,1],'rear-right':[.76,.86,-1],'rear-left':[-.76,.86,-1]}
const V=T.Vector3
const triple={top:['top','front-left','rear-right'],bottom:['bottom','front','rear'],front:['front','front-left','front-right'],rear:['rear','rear-right','rear-left'],left:['left','rear-left','front-left'],right:['right','front-right','rear-right']}
export function frameBox(box,view,aspect){
 const center=box.getCenter(new V()),size=box.getSize(new V())
 if(!directions[view]||box.isEmpty()||!Number.isFinite(size.length())||!aspect)throw Error('Cannot frame a missing component.')
 const cam=new T.OrthographicCamera(-1,1,1,-1,1,18000)
 cam.position.copy(center).addScaledVector(new V(...directions[view]).normalize(),7000)
 if(view==='top'||view==='bottom')cam.up.set(0,0,view==='top'?-1:1)
 cam.lookAt(center)
 const inv=cam.quaternion.clone().invert()
 let scale=0
 for(const x of [-1,1])for(const y of [-1,1])for(const z of [-1,1]){
    const v=new V(x,y,z).multiply(size).applyQuaternion(inv)
    scale=Math.max(scale,Math.abs(v.x)/aspect,Math.abs(v.y))
 }
 // Keep enough panel in the picture to judge the recess, print and nearby controls.
 const h=Math.max(21,scale*1.14+12)/2
 Object.assign(cam,{left:-h*aspect,right:h*aspect,top:h,bottom:-h})
 cam.updateProjectionMatrix();cam.updateMatrixWorld()
 return cam
}
function tile(w,h){
 const c=document.createElement('canvas');c.width=w;c.height=h
 return c
}
// Use the actual lit builder scene, in its assembled pose, with all neighbors.
export function photograph(r,scene,s,outline,floor,id,view,wide=false){
 const object=id?s.parts.get(id)?.o:s.root
 if(!object)throw Error('No mesh for '+id)
 s.root.updateMatrixWorld(true)
 const bounds=new T.Box3().setFromObject(object,true)
 const canvas=r.domElement,limit=wide?1632:540
 const width=Math.floor(Math.min(limit,canvas.width,canvas.height*1.6)/8)*8
 if(width<8)throw Error('The 3D window is hidden.')
 const height=width*5/8,cam=frameBox(bounds,view,width/height)
 const output=tile(width,height),ctx=output.getContext('2d')
 const before=r.getViewport(new T.Vector4()),was=[floor.visible,outline.visible],ratio=r.getPixelRatio()
 try{
  outline.visible=floor.visible=false
  r.setViewport(0,0,width/ratio,height/ratio)
  r.render(scene,cam)
  ctx.fillStyle='#c6cbd1';ctx.fillRect(0,0,width,height)
  ctx.drawImage(canvas,0,canvas.height-height,width,height,0,0,width,height)
 }finally{
  r.setViewport(before);[floor.visible,outline.visible]=was
 }
 return output
}
const jpg=async c=>new Uint8Array(await (await new Promise((ok,fail)=>c.toBlob(b=>b?ok(b):fail(Error('Could not encode picture.')),'image/jpeg',.96))).arrayBuffer())
const frame=()=>new Promise(resolve=>requestAnimationFrame(resolve))
const number=i=>String(i+1).padStart(3,'0')
export async function collect({parts,name,shot,progress,active,all}){
 const files={},log={assembly:name,renderer:'Builder WebGL',reviewed:false,parts:[],views:Object.keys(directions)}
 const check=()=>{if(!active())throw new DOMException('Cancelled','AbortError')}
 const total=10+(all?10:3)*parts.length
 let done=0
 for(const key of log.views){
   check()
   const c=shot(null,key,true)
   progress(c,++done,total,'Assembly · '+key)
   files['assembly/'+key+'.jpg']=await jpg(c)
   await frame()
 }
 for(const [i,p] of parts.entries()){
   const seq=number(i),keys=all?log.views:triple[p.face]||triple.top
   const title=seq+'   '+p.id+'   /   '+p.src.device+'   /   '+p.src.id
   const filenames=[]
   for(let start=0;start<keys.length;start+=3){
     const chunk=keys.slice(start,start+3)
     const c=tile(540*chunk.length,398),g=c.getContext('2d')
     g.fillStyle='#172331';g.fillRect(0,0,c.width,c.height)
     g.font='bold 19px sans-serif';g.fillStyle='white';g.fillText(title,12,26,c.width-24)
     for(const [j,key] of chunk.entries()){
       check()
       const photo=shot(p.id,key)
       g.drawImage(photo,j*540,40,539,337)
       g.font='15px sans-serif';g.fillText(key,j*540+12,393)
       progress(photo,++done,total,seq+' · '+p.id+' · '+key)
       if(done%3===0)await frame()
     }
     const file='parts/'+seq+'-'+(1+start/3)+'.jpg'
     files[file]=await jpg(c);filenames.push(file)
   }
   log.parts.push({number:i+1,id:p.id,source:p.src.device+'/'+p.src.id,face:p.face,views:keys,files:filenames})
 }
 check()
 files['index.json']=strToU8(JSON.stringify(log,null,2))
 return new Blob([zipSync(files,{level:0})],{type:'application/zip'})
}
