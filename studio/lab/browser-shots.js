import {softboxAngle} from './photo-light.js'
// Local review worker. Render from the shipped files and keep the camera matrices
// for visibility tests against the exact exported triangle data.
import * as T from 'three'
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js'
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js'
import {directions} from './contact.js'
const status=document.querySelector('p'),log=document.querySelector('pre')
const r=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true})
let shaderError
r.debug.onShaderError=(gl,program,vs,fs)=>{
 shaderError=new Error('Shader compilation failed · '+[vs,fs].map(s=>gl.getShaderInfoLog(s)).join(' ').slice(0,200))
}
r.toneMapping=T.NeutralToneMapping;r.toneMappingExposure=.98
r.shadowMap.enabled=true;r.shadowMap.autoUpdate=false;r.shadowMap.type=T.PCFShadowMap
document.body.append(r.domElement)
const scene=new T.Scene(),pm=new T.PMREMGenerator(r),room=new RoomEnvironment()
scene.environment=pm.fromScene(room,.035).texture;scene.environmentIntensity=.89;room.dispose();pm.dispose()
scene.background=new T.Color(0xbec2c9)
const key=new T.DirectionalLight(0xfff9f4,1.6)
key.position.set(-.44,1.05,.41);key.castShadow=true;key.shadow.mapSize.set(2048,2048)
key.shadow.normalBias=.00042;key.shadow.bias=-.00011;key.shadow.radius=3
const rim=new T.DirectionalLight(0xe6efff,1.26);rim.position.set(.44,.26,-.42)
scene.add(key,rim)
const loader=new GLTFLoader(),V=T.Vector3
const inverse=new T.Matrix4().makeRotationX(-Math.PI/2)
async function take({id,hash,model}){
 const raw=await (await fetch('/'+model)).arrayBuffer()
 const sha=[...new Uint8Array(await crypto.subtle.digest('SHA-256',raw))].map(n=>n.toString(16).padStart(2,'0')).join('')
 if(hash!==sha)throw Error('File changed during import')
 const obj=(await loader.parseAsync(raw,'')).scene,resources=new Set()
 scene.environmentRotation.x=softboxAngle(id)
 scene.add(obj)
 try{
  obj.traverse(o=>{
   if(!o.isMesh)return
   o.castShadow=o.receiveShadow=true
   resources.add(o.geometry)
   for(const m of [o.material].flat()){
    resources.add(m)
    for(const item of Object.values(m))if(item?.isTexture)resources.add(item)
    if(m.transmission>0){o.castShadow=false;m.thickness=Math.min(.0012,m.thickness)}
   }
  })
  obj.updateMatrixWorld(true)
  const box=new T.Box3().setFromObject(obj,true),center=box.getCenter(new V()),size=box.getSize(new V())
  const b=size.length()*.55
  Object.assign(key.shadow.camera,{left:-b,right:b,bottom:-b,top:b,near:.01,far:4})
  key.shadow.camera.updateProjectionMatrix();r.shadowMap.needsUpdate=true
  for(const [name,xyz] of Object.entries(directions)){
   status.textContent=id+' · '+name
   const cam=new T.OrthographicCamera(-1,1,1,-1,.01,10)
   cam.position.copy(center).addScaledVector(new V(...xyz).normalize(),3)
   if(name==='top'||name==='bottom')cam.up.set(0,0,name==='top'?-1:1)
   cam.lookAt(center);cam.updateMatrixWorld(true)
   const bounds=new T.Box3()
   obj.traverse(o=>{
    if(!o.isMesh)return
    const coords=o.geometry.attributes.position,mat=cam.matrixWorldInverse.clone().multiply(o.matrixWorld),v=new V()
    for(let i=0;i<coords.count;i++)bounds.expandByPoint(v.fromBufferAttribute(coords,i).applyMatrix4(mat))
   })
   const diff=bounds.getSize(new V()),mid=bounds.getCenter(new V())
   cam.translateX(mid.x);cam.translateY(mid.y)
   const span=Math.max(diff.x,diff.y)*1.052,scale=(name==='top'?3600:name==='bottom'?1500:2200)/Math.max(diff.x,diff.y)
   const width=Math.round(diff.x*scale),height=Math.round(diff.y*scale)
   const m=span/Math.max(width,height)/2
   Object.assign(cam,{left:-width*m,right:width*m,bottom:-height*m,top:height*m})
   cam.updateProjectionMatrix();cam.updateMatrixWorld(true)
   const mat=cam.matrixWorldInverse.clone().multiply(inverse).transpose().elements
   const worldToCamera=[0,4,8,12].map(i=>mat.slice(i,i+4))
   r.setSize(width,height,false)
   if(r.getContext().isContextLost())throw Error('Graphics context lost')
   if(shaderError)throw shaderError
   r.render(scene,cam)
   if(shaderError)throw shaderError
   if(r.getContext().getError()!==0)throw Error('WebGL frame failed')
   const blob=await new Promise(done=>r.domElement.toBlob(done,'image/jpeg',.965))
   if(!blob)throw Error('Encoding failed')
   const response=await fetch('/capture/'+id+'/'+name,{method:'POST',headers:{'X-View':JSON.stringify({hash,width,height,span,worldToCamera})},body:blob})
   if(!response.ok)throw Error(await response.text())
  }
 }finally{
   scene.remove(obj)
   for(const o of resources){o.dispose();if(o.isTexture)o.image?.close?.()}
   r.renderLists.dispose()
 }
}
async function run(){
 const q=await (await fetch('/queue')).json()
 for(const [i,job] of q.entries()){
   try{await take(job);log.textContent=(i+1)+' / '+q.length+'   '+job.id+' ✓\n'+log.textContent}
   catch(e){log.textContent=job.id+'   '+e.message+'\n'+log.textContent}
 }
 status.textContent='Finished · '+q.length+' assemblies requested'
}
run().catch(e=>status.textContent=e.message)
