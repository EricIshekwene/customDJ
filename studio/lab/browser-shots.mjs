// Local-only companion for the WebGL proof page. No upload routes on the builder.
import {createServer} from 'node:http'
import {resolve,join} from 'node:path'
import {readFileSync,existsSync,mkdirSync,writeFileSync,renameSync,symlinkSync,createReadStream} from 'node:fs'
import {build} from 'esbuild'
import {createHash} from 'node:crypto'
import {directions} from './contact.js'
const site=resolve(process.env.OUT,'BuilderV3'),work=resolve(process.env.SCR,'browser'),proof=join(work,'BuilderV3')
mkdirSync(join(proof,'angles'),{recursive:true})
for(const f of ['catalog.json','models','examples'])if(!existsSync(join(proof,f)))symlinkSync(join(site,f),join(proof,f))
const read=p=>JSON.parse(readFileSync(p))
const sha=f=>createHash('sha256').update(readFileSync(f)).digest('hex')
const bundle=(await build({entryPoints:['lab/browser-shots.js'],bundle:true,format:'esm',write:false})).outputFiles[0].contents
const host='127.0.0.1:'+(process.env.PHOTO_PORT||5396)
const index=()=>read(join(site,'angles/index.json'))
const assets=new Map(index().map(o=>['/'+o.model,join(site,o.model)]))
const targets=new Map(index().map(o=>[o.id,join(site,o.model)]))
const views=Object.keys(directions),rigFor=id=>['ddj-flx10','xdj-az'].includes(id)?'WebGL 3':'WebGL 1'
function queue(){
 const q=index().filter(o=>{
   if(process.argv.length>2&&!process.argv.slice(2).includes(o.id))return false
   const info=join(proof,'angles',o.id,'views.json')
   if(!existsSync(info))return true
   const meta=read(info)
   return !(meta.source.sha256===o.hash&&meta.source.rig===rigFor(o.id)&&views.every(v=>meta.views[v]&&existsSync(join(proof,'angles',o.id,v+'.jpg'))))
 })
 const order=['ddj-flx10','rane-four','rane-performer','cdj-3000','djm-s11','xdj-az','xdj-rx3','xdj-xz','rig-io','motor-four','four-decks','split-decks','ivory','vinyl-pair']
 const priority=id=>order.includes(id)?order.indexOf(id):50
 return q.sort((a,b)=>priority(a.id)-priority(b.id)).map(({id,model,hash})=>({id,model,hash}))
}
createServer(async(req,res)=>{
 const send=(code,data,type='text/plain')=>{res.writeHead(code,{'Content-Type':type,'Cache-Control':'no-store','Cross-Origin-Resource-Policy':'same-origin'});res.end(data)}
 try{
 if(req.headers.host!==host)return send(403,'Local requests only')
 const url=req.url
 if(req.method==='GET'){
   if(url==='/')return send(200,'<!doctype html><meta charset="utf-8"><title>CustomDJ inspection cameras</title><style>body{margin:5%;background:#151920;color:white;font:18px system-ui}canvas{width:75vw;max-height:62vh;object-fit:contain}pre{max-height:112px;overflow:auto;font:12px monospace}</style><p>Preparing cameras…</p><pre></pre><script type="module" src="/worker.js"></script>','text/html')
   if(url==='/worker.js')return send(200,bundle,'text/javascript')
   if(url==='/queue')return send(200,JSON.stringify(queue()),'application/json')
   if(!assets.has(url))return send(404,'Unknown model')
   res.writeHead(200,{'Content-Type':'model/gltf-binary','Cache-Control':'no-store','Cross-Origin-Resource-Policy':'same-origin'})
   createReadStream(assets.get(url)).pipe(res);return
 }
 const [,route,id,name]=url.split('/')
 if(req.method!=='POST'||req.headers.origin!=='http://'+host||req.headers['content-type']!=='image/jpeg'||route!=='capture'||!targets.has(id)||!views.includes(name))return send(403,'Invalid frame')
 const {hash,width,height,span,worldToCamera}=JSON.parse(req.headers['x-view'])
 if(![width,height].every(n=>Number.isInteger(n)&&n>0&&n<=4000)||!(span>0&&span<8)||!Array.isArray(worldToCamera)||worldToCamera.length!==4||!worldToCamera.every(a=>Array.isArray(a)&&a.length===4&&a.every(Number.isFinite)))return send(422,'Invalid dimensions')
 let n=0;const pieces=[]
 for await(const b of req){n+=b.length;if(n>10000000)return send(413,'Frame too large');pieces.push(b)}
 const jpg=Buffer.concat(pieces)
 if(jpg.readUInt16BE(0)!==0xffd8||jpg.readUInt16BE(jpg.length-2)!==0xffd9)return send(422,'Invalid frame')
 if(sha(targets.get(id))!==hash)return send(409,'Model changed')
 const folder=join(proof,'angles',id),dest=join(folder,name+'.jpg'),file=join(folder,'views.json')
 mkdirSync(folder,{recursive:true})
 const prev=existsSync(file)?read(file):{}
 const rig=rigFor(id)
 const ready=prev.source?.sha256===hash&&prev.source?.rig===rig?prev.views:{}
 writeFileSync(dest+'.tmp',jpg);renameSync(dest+'.tmp',dest)
 ready[name]={width,height,span,worldToCamera}
 writeFileSync(file+'.tmp',JSON.stringify({source:{sha256:hash,rig},views:ready}));renameSync(file+'.tmp',file)
 console.log('FRAME',id,name,width,height)
 send(200,'OK')
 }catch(e){console.error(e.message);send(400,'Frame rejected')}
}).listen(Number(host.split(':')[1]),'127.0.0.1',()=>console.log('Local camera queue','http://'+host,queue().length))
