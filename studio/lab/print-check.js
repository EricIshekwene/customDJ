// Audit the *exported* GLB. Inspect control-local bounds, independent of the
// ancestry and placement in a custom build. A renamed plaque must still fail.
import {Box3,Matrix4,Vector3,Quaternion} from 'three'

function local(node){
 if(node.matrix)return new Matrix4().fromArray(node.matrix)
 return new Matrix4().compose(new Vector3(...(node.translation||[0,0,0])),new Quaternion(...(node.rotation||[0,0,0,1])),new Vector3(...(node.scale||[1,1,1])))
}
export function printAudit(g,expected){
 const errors=[],controls=[],printed=[]
 const wanted=expected&&new Set(expected.map(p=>typeof p==='string'?p:p.id))
 const artwork=new Map((expected||[]).filter(p=>p.capArtwork).map(p=>[p.id,p.capArtwork]))
 for(const mat of g.materials||[]){
   if(/[\r\n]|\/\*|\\$/.test(mat.name||''))errors.push(['material',mat.name,'unsafe shader name'])
 }
 let required=0
 const assembly=g.nodes.some(node=>node.extras?.slot)
 for(const parent of g.nodes){
   const {role,slot}=parent.extras||{}
   if(assembly?!slot:wanted?!wanted.has(parent.name):!role)continue
   const id=slot||parent.name
   controls.push(id)
   const meshes=[]
   function visit(i,matrix,group=null){
     const child=g.nodes[i],m=matrix.clone().multiply(local(child))
     if(child.mesh!=null){
       const mesh=g.meshes[child.mesh]
       const box=new Box3()
       let textured=false
       const name=child.extras?.name||child.name||mesh.name||''
       for(const p of mesh.primitives){
         const a=g.accessors[p.attributes.POSITION]
         if(!a.min||!a.max)throw Error('Missing vertex bounds on '+id)
         box.union(new Box3(new Vector3(...a.min),new Vector3(...a.max)).applyMatrix4(m))
         const mat=g.materials?.[p.material]
         if(mat?.pbrMetallicRoughness?.baseColorTexture||mat?.emissiveTexture){
           textured=true
           if(p.attributes.TEXCOORD_0==null)errors.push([id,name,'missing UVs'])
         }
       }
       const size=box.getSize(new Vector3()),center=box.getCenter(new Vector3())
       meshes.push({group,name,center,w:size.x,h:size.y,d:size.z,y:box.max.y,textured,integral:child.extras?.printSurface==='integral'})
     }
     const mould=child.extras?.printSurface==='integral'&&child.mesh==null?i:null
     for(const j of child.children||[])visit(j,m,mould)
   }
   for(const j of parent.children||[])visit(j,new Matrix4())
   // GLTFLoader splits multi-material meshes. A split print must be a
   // zero-thickness polygon at the exact height of its own mould rim.
   for(const group of new Set(meshes.map(m=>m.group).filter(x=>x!==null))){
     const parts=meshes.filter(m=>m.group===group)
     const sides=parts.filter(m=>!m.textured)
     const surface=parts.filter(m=>m.textured)
     const rim=Math.max(...sides.map(m=>m.y))
     if(!surface.length||!sides.some(m=>m.h>=.28)||surface.some(m=>m.h>.001||Math.abs(m.y-rim)>.001)){
       errors.push([id,g.nodes[group].name,'detached crown on split cap'])
     }else{
       printed.push(id)
       for(const m of surface)m.joined=true
     }
   }
   const mark=artwork.get(id)||parent.extras?.capArtwork
   if(mark){
     required++
     const light=mark==='•'&&meshes.some(m=>/^Reset[ _]light/.test(m.name))
     if(!light&&!meshes.some(m=>m.textured))errors.push([id,mark,'missing cap artwork'])
   }
   const peak=Math.max(...meshes.map(m=>m.y))
   for(const a of meshes){
     if(a.integral){
       printed.push(id)
       if(!a.textured||a.h<.28)errors.push([id,a.name,'ink has no physical cap'])
     }
     // Actual LCDs have a separate active matrix inside their lens. Do
     // not allow a button to opt out merely by renaming a print "Pixels".
     const optical=/^(Pixels[:_]|OLED[._])/.test(a.name)
     const display=/display|screen|lcd|oled|jog|platter/i
     if(optical&&(display.test(role)||display.test(parent.extras?.source||id)))continue
     if(a.joined||a.h>.38||a.y<peak-.65||Math.min(a.w,a.d)<1.25)continue
     const over=meshes.filter(b=>b!==a&&b.h>.38&&a.y>=b.y-.12&&
       a.w<=b.w*1.02&&a.d<=b.d*1.02&&
       Math.abs(b.center.x-a.center.x)+a.w*.5<=b.w*.56&&Math.abs(b.center.z-a.center.z)+a.d*.5<=b.d*.56).sort((a,b)=>b.y-a.y)[0]
     const named=/^(?:label|decal|sticker|caption|legend)(?:[. ]|$)/i.test(a.name)
     if(over&&(a.textured||named))errors.push([id,a.name,'thin overlay on '+over.name])
   }
 }
 if(wanted){
    const found=new Set(controls)
    for(const id of wanted)if(!found.has(id))errors.push([id,"","missing control root"])
    if(found.size!==controls.length)errors.push(["duplicate control root","","inspect assembly"])
 }
 return {count:controls.length,required,integral:printed.length,errors}
}
export function auditBytes(buf,expected){
 const length=new DataView(buf.buffer,buf.byteOffset,buf.byteLength).getUint32(12,true)
 return printAudit(JSON.parse(new TextDecoder().decode(buf.subarray(20,20+length))),expected)
}
export function requirePrintCheck(bytes,label,expected){
 const audit=auditBytes(bytes,expected)
 if(audit.errors.length)throw Error(label+' · inscription check failed · '+audit.errors.slice(0,5).map(e=>e.join(' / ')).join(', '))
 return audit
}
