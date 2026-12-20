// Inspect decoded RGB artwork before publishing. A plain solid texture can
// still have valid UV coordinates and masquerade as a printed key.
import {createCanvas,loadImage} from '@napi-rs/canvas'
export async function checkImages(bytes,parts,id){
 const end=20+bytes.readUInt32LE(12)
 const g=JSON.parse(bytes.toString('utf8',20,end))
 const nodes=new Map(g.nodes.map(n=>[n.name,n])),cache=new Map()
 async function range(index){
   const image=g.textures[index].source
   if(cache.has(image))return cache.get(image)
   const v=g.bufferViews[g.images[image].bufferView]
   const start=end+8+(v.byteOffset||0)
   const img=await loadImage(bytes.subarray(start,start+v.byteLength))
   const ctx=createCanvas(128,128).getContext('2d')
   ctx.drawImage(img,0,0,128,128)
   const pixels=ctx.getImageData(0,0,128,128).data
   const contrast=rgbRange(pixels)
   cache.set(image,contrast)
   return contrast
 }
 function* maps(n){
   if(n.mesh!=null)for(const p of g.meshes[n.mesh].primitives){
     const m=g.materials[p.material]
     for(const t of [m.pbrMetallicRoughness?.baseColorTexture,m.emissiveTexture])if(t)yield t.index
   }
   for(const i of n.children||[])yield* maps(g.nodes[i])
 }
 let count=0
 for(const p of parts){
   if(!p.capArtwork||p.capArtwork==='•'&&p.id.endsWith('.tempo_reset'))continue
   const ranges=await Promise.all(Array.from(maps(nodes.get(p.id)),range))
   if(Math.max(...ranges)<10)throw Error(id+' / '+p.id+' · missing or flat cap image')
   count++
 }
 return count
}
export function rgbRange(rgba){
 let range=0
 for(let c=0;c<3;c++){
   let lo=255,hi=0
   for(let i=c;i<rgba.length;i+=4){
      lo=Math.min(lo,rgba[i])
      hi=Math.max(hi,rgba[i])
   }
   range=Math.max(range,hi-lo)
 }
 return range
}
