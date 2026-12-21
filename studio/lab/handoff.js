// Embed only catalog records and stock meshes needed to reconstruct this recipe.
// Audio buffers, MIDI bindings, browser storage and review images never enter the file.
import {compile,validate} from './project.js'

export function delivery(db,design){
 const clean=validate(db,design),d=compile(db,clean)
 const donors=new Set([...d.parts.map(p=>p.src.device),...d.custom?[]:[d.id]])
 for(const p of d.parts)if(p.extra&&p.group&&p.original.type==='display')donors.add(p.original.device)
 const ids=new Set([...donors,...clean.extra.map(e=>e.device),...Object.values(clean.edits).map(e=>e.device).filter(Boolean)])
 const devices=[...ids].map(id=>{
   const {byId,...device}=db.devices.get(id)
   return device
 })
 const paths=[...donors].map(id=>(d.look.refined&&db.devices.get(id).refined?'finishes/':'models/')+id+'.glb')
 return {design:clean,devices,paths}
}

const encoder=new TextEncoder()
function base64(bytes){
 const chunks=[]
 for(let i=0;i<bytes.length;i+=24576)chunks.push(btoa(String.fromCharCode(...bytes.subarray(i,i+24576))))
 return chunks.join('')
}
export async function sharePage(db,design,file,report=()=>{}){
 const manifest=delivery(db,design)
 const read=async p=>new TextDecoder().decode(await file(p))
 const [index,css,js,font,...licenses]=await Promise.all([read('index.html'),read('ui.css'),read('player.js'),file('BarlowCondensed-600.woff2'),...['three-LICENSE.txt','camera-controls-LICENSE.txt','OFL-BarlowCondensed.txt'].map(read)])
 const html=index.replace('<link rel="stylesheet" href="ui.css">',()=>'<style>'+css.replace('url(BarlowCondensed-600.woff2)','url(data:font/woff2;base64,'+base64(font)+')')+'</style>')
 const [head,tail]=html.split('<script type="module" src="app.js"></script>')
 if(!tail)throw Error('Reopen this builder and try again.')
 // User-provided captions and binary data are inert, even with HTML in the design name.
 const data=(id,bytes)=>'<script type="application/octet-stream" id="'+id+'">'+base64(bytes)+'</script>'
 const pieces=[head,data('handoff',encoder.encode(JSON.stringify(manifest)))]
 for(const [i,path] of manifest.paths.entries()){
   report(i+1,manifest.paths.length)
   pieces.push(data('donor'+i,await file(path)))
 }
 pieces.push('<pre hidden>'+licenses.join('\n\n').replaceAll('&','&amp;').replaceAll('<','&lt;')+'</pre>',
   '<script type="module">'+js.replace(/<\/script/gi,'<\\/script')+'</script>',tail)
 return new Blob(pieces,{type:'text/html;charset=utf-8'})
}
export function embedded(id){
 const el=document.getElementById(id)
 if(!el)throw Error('Missing model data. Ask for a new copy.')
 const raw=atob(el.textContent),bytes=new Uint8Array(raw.length)
 for(let i=0;i<raw.length;i++)bytes[i]=raw.charCodeAt(i)
 return bytes
}
