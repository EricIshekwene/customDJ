// Match the removed overlay meshes in the archived GLBs to current WebGL crops.
import fs from 'node:fs'
import {createCanvas,loadImage} from '@napi-rs/canvas'
import {auditBytes} from './print-check.js'
import {createHash} from 'node:crypto'
const {SCR,OUT}=process.env,site=OUT+'/BuilderV3',dir=process.argv[2]||SCR+'/sticker/before',imgs=SCR+'/browser/BuilderV3/angles/'
const cases=[]
for(const file of fs.readdirSync(dir).filter(x=>x.endsWith('.glb'))){
 const findings=auditBytes(fs.readFileSync(dir+'/'+file)).errors.filter(e=>e[2].includes('thin overlay'))
 if(findings.length)cases.push({file,findings})
}
const count=cases.reduce((n,c)=>n+c.findings.length,0)
if(!count||cases.some(c=>c.findings.length!==2))throw Error('Expected paired deck controls in the archived GLBs')
const c=createCanvas(1400,158+250*cases.length),ctx=c.getContext('2d')
ctx.fillStyle='#13161b';ctx.fillRect(0,0,c.width,c.height)
ctx.fillStyle='#fafafa';ctx.font='bold 36px Helvetica';ctx.fillText('Transport controls   /   '+count+' repaired surfaces',38,56)
ctx.font='23px Helvetica';ctx.fillStyle='#b0bbc8';ctx.fillText('Mounted in the browser     •     Both decks     •     Three camera views per control',38,100)
let i=0
for(const {file,findings} of cases){
 const id=file.slice(0,-4)
 const index=JSON.parse(fs.readFileSync(SCR+'/browser/visual/'+id+'/index.json'))
 const raw=fs.readFileSync(site+'/models/'+file)
 if(index.model!==createHash('sha256').update(raw).digest('hex')||auditBytes(raw).errors.length)throw Error(id)
 const y=140+250*i
 ctx.fillStyle='#f5f6fa';ctx.font='bold 23px Helvetica';ctx.fillText(id.toUpperCase().replace('TRAKTOR-MX2','Traktor MX2'),38,y+29)
 ctx.fillStyle='#a8b4c7';ctx.font='18px Helvetica';ctx.fillText(findings[0][0].split('.')[1].replace('_',' / ').toUpperCase(),38,y+61)
 for(const [j,[key]] of findings.entries()){
  const row=index.rows.find(r=>r.id===key)
  ctx.font='bold 18px Helvetica';ctx.fillStyle='#97e8cd';ctx.fillText(j?'RIGHT':'LEFT',226+568*j,y+26)
  for(const [k,s] of row.samples.entries()){
   const img=await loadImage(imgs+id+'/'+s.view+'.jpg'),[x0,y0,x1,y1]=s.box,span=Math.max(x1-x0,y1-y0)*1.28
   const x=226+568*j+k*179
   ctx.drawImage(img,(x0+x1-span)/2,(y0+y1-span)/2,span,span,x,y+40,171,171)
   ctx.fillStyle='#c8d0db';ctx.font='16px Helvetica';ctx.fillText(s.view.replace('-',' '),x,y+232)
  }
 }
 i++
}
fs.writeFileSync(site+'/progress/transport-surfaces.jpg',c.toBuffer('image/jpeg',96))
