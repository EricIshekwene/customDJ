// The browser never supplies file paths or switches to the CAD process.
import {createServer} from 'node:http'
import {spawn} from 'node:child_process'
import {resolve,extname,sep} from 'node:path'
import {stat,realpath} from 'node:fs/promises'
import {createReadStream} from 'node:fs'
import {fileURLToPath} from 'node:url'
const folder=await realpath(process.argv[2]||'dist/BuilderV3')
const port=Number(process.env.PORT||5393),host='127.0.0.1:'+port
const exporter=fileURLToPath(new URL('../catalog/export.mjs',import.meta.url))
const types={'.mp4':'video/mp4','.html':'text/html; charset=utf-8','.js':'text/javascript','.css':'text/css','.woff2':'font/woff2','.webp':'image/webp','.jpg':'image/jpeg','.json':'application/json','.glb':'model/gltf-binary','.zip':'application/zip','.md':'text/plain; charset=utf-8','.csv':'text/csv','.step':'application/step','.png':'image/png','.blend':'application/octet-stream'}
let processing=false
const server=createServer(async (req,res)=>{
 const send=(code,text,type='text/plain; charset=utf-8')=>{res.writeHead(code,{'Content-Type':type});res.end(text)}
 res.setHeader('X-Content-Type-Options','nosniff')
 res.setHeader('Cross-Origin-Resource-Policy','same-origin')
 res.setHeader('Cache-Control','no-cache')
 if(req.headers.host!==host)return send(403,'Use the local Builder address.')
 if(['/api/step','/api/display-step','/api/wall-step'].includes(req.url)&&req.method==='POST'){
  const display=req.url==='/api/display-step'
  if(req.headers.origin!=='http://'+host||req.headers['content-type']!=='application/json')return send(403,'Local JSON requests only.')
  if(processing)return send(429,'A CAD export is in progress. Try again after it completes.')
  const chunks=[]
  let n=0
  try{
   for await(const buf of req){n+=buf.length;if(n>1048576)return send(413,'Design too large.');chunks.push(buf)}
   if(processing)return send(429,'Another export is underway.')
   processing=true
   const child=spawn(process.execPath,display?[exporter,'--display']:req.url==='/api/wall-step'?[exporter,'--walls']:[exporter],{stdio:['pipe','pipe','pipe'],timeout:150000})
   const output=[],errors=[]
   child.stdout.on('data',b=>output.push(b))
   child.stderr.on('data',b=>errors.push(b))
   child.stdin.on('error',()=>{})
   child.on('close',code=>{
    processing=false
    const buf=Buffer.concat(output)
    if(code!==0||buf.subarray(0,13).toString()!=='ISO-10303-21;'){
      const msg=Buffer.concat(errors).toString()
      return send(422,msg.includes('Resolve layout')?'Resolve the layout conflicts in Checks first.':'This panel failed CAD verification. Check component spacing or reduce the number of cutouts.')
    }
    res.setHeader('Content-Disposition','attachment; filename=CustomDJ.step')
    send(200,buf,'application/step')
   })
   child.stdin.end(Buffer.concat(chunks))
   return
  }catch{return send(400,'Invalid design payload.')}
 }
 if(!['GET','HEAD'].includes(req.method))return send(405,'Method unavailable.')
 try{
  const url=new URL(req.url,'http://'+host)
  if(url.pathname==='/favicon.ico')return send(204,'')
  const path=await realpath(resolve(folder,'.'+(url.pathname==='/'?'/index.html':decodeURIComponent(url.pathname))))
  const type=types[extname(path).toLowerCase()]
  if(!path.startsWith(folder+sep)||!type)return send(404,'Unavailable.')
  const info=await stat(path)
  if(!info.isFile())return send(404,'Unavailable.')
  const tag='"'+info.size+'-'+info.mtimeMs+'"'
  res.setHeader('ETag',tag)
  if(req.headers['if-none-match']===tag)return send(304,'')
  res.setHeader('Accept-Ranges','bytes')
  let from=0,to=info.size-1
  const range=req.headers.range
  if(range){
   const fields=/^bytes=(\d*)-(\d*)$/.exec(range)
   if(fields&&(fields[1]||fields[2])){
     from=fields[1]?Number(fields[1]):Math.max(0,info.size-Number(fields[2]))
     if(fields[1]&&fields[2])to=Math.min(info.size-1,Number(fields[2]))
   }else from=info.size
   if(from>to){
     res.setHeader('Content-Range','bytes */'+info.size)
     return send(416,'Range unavailable')
   }
   res.setHeader('Content-Range','bytes '+from+'-'+to+'/'+info.size)
  }
  res.writeHead(range?206:200,{'Content-Length':Math.max(0,to-from+1),'Content-Type':type})
  if(req.method==='HEAD')return res.end()
  if(!info.size)return res.end()
  const input=createReadStream(path,{start:from,end:to})
  res.on('close',()=>input.destroy())
  input.on('error',()=>res.destroy());input.pipe(res)
 }catch{return send(404,'Unavailable.')}
})
server.listen(port,'127.0.0.1',()=>console.log('CustomDJ V3 at http://'+host+'/'))
