const $=id=>document.getElementById(id)
const read=async p=>{const response=await fetch(p,{cache:'no-store'});if(!response.ok)throw Error('This report is being rebuilt.');return response.json()}
const words=s=>s.replace(/[-_]+/g,' ').replace(/\b\w/g,c=>c.toUpperCase())
const opt=(p,k)=>new Option(p,k)
const [index,cat,prints]=await Promise.all([read('angles/index.json'),read('catalog.json'),read('checks/inscriptions.json').catch(()=>({}))])
const models=new Map(index.map(v=>[v.id,v])),catalog=new Map(cat.devices.map(d=>[d.id,d]))
const [requested,partKey]=location.hash.slice(1).split('/').map(decodeURIComponent)
const ready=index.filter(a=>a.coverage)
for(const a of [...ready,...index.filter(a=>!a.coverage)]){
 $('model').add(opt(a.title+(a.coverage?'':' · '+(a.views?.length||0)+'/10'),a.id))
}
let current,entries,checks,pick,shortlist,serial=0
const dialog=document.querySelector('dialog')
$('dismiss').onclick=()=>dialog.close()
function showText(id,s){$(id).textContent=s}
const info=(k,s)=>{const el=document.createElement(k);el.textContent=s;return el}
const partLabel=p=>p?.name||words(p?.id||'')
function review(key){
 const jacks=$('jacks'),ports=current.ports
 jacks.replaceChildren()
 if(ports){
  const found=ports.pages.find(p=>p.parts.includes(key))
  const total=ports.pages.reduce((v,p)=>v+p.parts.length,0)
  const a=info('a',found?'View this control from three sides ↗':'View '+total+' mounted ports and controls ↗')
  a.target='_blank';a.rel='noopener';a.href=found?.url||ports.cover
  jacks.append(info('h3','Front and rear detail'),a)
  const row=info('div','')
  row.className='pages'
  ports.pages.forEach((p,i)=>{
    const b=info('a',String(i+1))
    b.title=p.parts.join(' · ');b.target='_blank';b.rel='noopener';b.href=p.url
    b.classList.toggle('selected',p===found)
    row.append(b)
  })
  jacks.append(row)
 }
 const box=$('audit'),s=current.sheets
 box.replaceChildren(info('h3','Visual review'))
 if(!s){box.append(info('p','Waiting for numbered close-ups for this build.'));return}
 const n=s.pages.findIndex(p=>p.parts.includes(key))
 box.append(info('p',current.parts+' parts on file · '+s.count+' visually reviewed'))
 const proof=prints[current.id]
 if(current.stock){
   if(proof?.sha256===current.hash&&!proof.errors.length){
     box.append(info('p','Automated checks covered '+proof.count+' parts and '+proof.required+' required markings. Review the images for accuracy and placement.'))
   }else box.append(info('p','Artwork checks pending for this version.'))
 }
 if(key)box.append(info('b',s.pages[n]?.notes?'Selected part reviewed':'Selected part awaiting review'))
 const row=info('div','')
 row.className='pages'
 s.pages.forEach((p,i)=>{
   const a=info('a',String(i+1))
   a.href=p.file+'?v='+p.sha.slice(0,10);a.target='_blank';a.rel='noopener'
   a.classList.toggle('selected',i===n)
   a.classList.toggle('seen',!!p.notes)
   a.title='Open sheet '+(i+1)+' · '+(p.notes?'Reviewed':'Awaiting review')+' · '+p.parts[0]+' – '+p.parts.at(-1)
   row.append(a)
 })
 box.append(row,info('small','Open a numbered sheet for three close-ups per part. Green marks reviewed sheets.'))
 for(const note of s.notes)if(!key||note.pages.includes(n+1))box.append(info('p',note.observation))
}
function draw(){
 const key=$('part').value
 pick=key
 review(key)
 const v=entries[key],point=v?.meta,rec=checks?.controls?.[key]
 const hash='#'+current.id+(v?'/'+encodeURIComponent(key):'')
 history.replaceState(null,'',location.pathname+hash)
 $('model3d').href='./#'+(current.stock?v?'locate/'+current.id+'/'+encodeURIComponent(key):'preset/'+current.id:current.id==='rig-io'?'rig':current.id)
 $('model3d').textContent=v&&current.stock?'Focus in 3D ↗':'Open in 3D ↗'
 const [donor,part]=v?.source?.split('/')||[]
 const src=catalog.get(donor)?.parts.find(p=>p.id===part)
 $('pickPart').hidden=!src
 if(src)$('pickPart').href='./#pick/'+donor+'/'+encodeURIComponent(src.id)
 else $('pickPart').removeAttribute('href')
 $('step').querySelector('span').textContent=v?shortlist.indexOf(key)+1+' of '+shortlist.length:shortlist.length+' matching parts'
 for(const id of ['prev','next'])$(id).disabled=!shortlist.length
 $('reset').disabled=!key
 const facts=$('facts');facts.replaceChildren()
 const issues=$('issues');issues.replaceChildren()
 if(v){
    facts.append(info('h3',point?.face||'Part'),info('h2',partLabel(point)||key),info('small',v.source))
    if(rec?.meshMm){
      const {w,d,height}=rec.meshMm
      facts.append(info('p','Mesh bounds · '+[w,d].map(q=>Number(q.toFixed(2))).join(' × ')+' mm. Height from mount '+Number(height.toFixed(2))+' mm.'))
    }
    facts.append(info('p','Visible in '+v.visible.length+' of 10 views.'))
    for(const msg of rec?.review||[])issues.append(info('span',msg))
 }else{
    facts.append(info('h2',current.title),info('p',current.coverage?current.parts+' parts · '+current.hidden+' fully obscured'+(current.flagged!=null?' · '+current.flagged+' flagged for dimensions':' · Dimension check pending'):'New camera views are being generated.'))
 }
 for(const card of $('shots').children)card.paint?.()
}
function choose(key){
 const query=$('search').value.trim().toLowerCase().split(/\s+/),filter=$('filter').value
 shortlist=Object.keys(entries).filter(k=>{
    const v=entries[k],p=v.meta
    const s=[k,v.source,p?.name,p?.type,p?.label,p?.capText].join(' ').toLowerCase().replace(/[_.]/g,' ')
    if(!query.every(t=>s.includes(t.replace(/[_.]/g,' '))))return false
    return filter==='all'||filter==='pending'&&!current.sheets?.pages.some(p=>p.notes&&p.parts.includes(k))||filter==='flagged'&&checks?.controls?.[k]?.review.length||filter==='hidden'&&!v.visible.length||filter===p?.face
 })
 $('part').replaceChildren(opt('Full assembly',''),...shortlist.map(k=>opt(k+' · '+partLabel(entries[k].meta),k)))
 if(key&&shortlist.includes(key))$('part').value=key
 else if((query[0]||filter!=='all')&&shortlist.length)$('part').value=shortlist[0]
 draw()
}
function addShot(name,slug,n){
 const b=document.createElement('button'),canvas=document.createElement('canvas'),caption=document.createElement('div'),label=info('small','Rendering…')
 caption.className='row'
 caption.append(info('b',words(name)),label)
 canvas.width=1000;canvas.height=630
 const ctx=canvas.getContext('2d')
 b.append(canvas,caption)
 $('shots').appendChild(b)
 const image=new Image()
 b.paint=()=>{
  if(serial!==n||!image.naturalWidth)return
  const w=image.naturalWidth,h=image.naturalHeight
  const rect=entries[pick]?.view[name]
  const [a,t,r,f,count]=rect||[0,0,w,h]
  const padding=rect?Math.max(26,Math.max(r-a,f-t)*.43):0
  const span=Math.max((r-a+2*padding)/canvas.width,(f-t+2*padding)/canvas.height)
  const x=(a+r)/2,y=(t+f)/2
  ctx.fillStyle='#bcbec1';ctx.fillRect(0,0,canvas.width,canvas.height)
  ctx.imageSmoothingQuality='high'
  ctx.drawImage(image,500-x/span,315-y/span,w/span,h/span)
  const blocked=rect&&count<5
  b.classList.toggle('occluded',!!blocked)
  if(rect){
    ctx.strokeStyle=blocked?'#b87624':'#317bf9';ctx.lineWidth=3
    const l=500-(r-a)*.5/span-12,u=315-(f-t)*.5/span-12
    for(const X of [l,canvas.width-l])for(const Y of [u,canvas.height-u]){
      ctx.beginPath();ctx.moveTo(X+(X<500?21:-21),Y);ctx.lineTo(X,Y);ctx.lineTo(X,Y+(Y<315?21:-21));ctx.stroke()
    }
  }
  label.textContent=rect?(blocked?'Obscured':count.toLocaleString()+' visible px'):w+' × '+h
 }
 image.onload=b.paint
 image.onerror=()=>label.textContent='Image unavailable'
 image.src=(current.folder||'angles/'+slug)+'/'+name+'.jpg?v='+current.hash
 b.onclick=()=>{
   const full=dialog.querySelector('img')
   full.src=rectShowing()?canvas.toDataURL('image/png'):image.src
   full.alt=current.title+' · '+words(name)+(pick?' · '+pick:'')
   dialog.querySelector('strong').textContent=full.alt
   dialog.showModal()
 }
 function rectShowing(){return !!entries[pick]?.view[name]}
}
async function select(slug,key,alternate=false,keep=false){
 const n=++serial
 $('model').value=slug
 if(!keep){$('search').value='';$('filter').value='all'}
 const primary=models.get(slug)
 current=alternate&&primary.alternate?{...primary,...primary.alternate}:primary
 $('switcher').hidden=!primary.alternate
 if(primary.alternate){
   showText('primary',primary.renderer)
   showText('secondary',primary.alternate.renderer)
   showText('proofSource','The numbered review sheets use '+primary.renderer+'.')
   $('primary').setAttribute('aria-pressed',String(!alternate))
   $('secondary').setAttribute('aria-pressed',String(alternate))
 }
 $('shots').replaceChildren();$('part').replaceChildren()
 showText('title',current.title)
 showText('intro',index.reduce((n,m)=>n+(m.sheets?.count||0),0).toLocaleString()+' parts visually reviewed. '+ready.length+' of '+index.length+' assemblies have ten camera views and visibility results. This build has '+(current.views?.length||0)+' of 10 views.')
 showText('tally',current.renderer+' · Build '+current.hash.slice(0,12)+' · '+(current.stock?'Catalog preset':'Hybrid assembly'))
 entries={};checks=null
 const [audit,dims]=await Promise.all([current.coverage?read((current.folder||'angles/'+slug)+'/visibility.json'):null,current.flagged!=null?read('checks/'+slug+'.parts.json'):null])
 if(n!==serial)return
 if(audit&&audit.sha256===current.hash)entries=audit.parts
 if(dims&&dims.modelSha256===current.hash)checks=dims
 for(const part of Object.values(entries)){
   const [id,...label]=part.source.split('/')
   part.meta=catalog.get(id)?.parts.find(o=>o.id===label.join('/'))
 }
 for(const view of current.views||[])addShot(view,slug,n)
 if(!current.views?.length)$('shots').append(info('p','Camera views pending. The 3D model is available.'))
 choose(key)
}
$('filter').onchange=$('search').oninput=()=>choose()
$('part').onchange=draw
$('primary').onclick=()=>select(current.id,pick,false,true)
$('secondary').onclick=()=>select(current.id,pick,true,true)
$('model').onchange=()=>select($('model').value)
$('reset').onclick=()=>{$('search').value='';$('filter').value='all';choose()}
function step(k){
 if(!shortlist.length)return
 const i=shortlist.indexOf(pick)
 $('part').value=shortlist[(i<0?k>0?0:shortlist.length-1:(i+k+shortlist.length)%shortlist.length)]
 draw()
}
$('next').onclick=()=>step(1)
$('prev').onclick=()=>step(-1)
window.onkeydown=e=>{
 if(dialog.open||/INPUT|SELECT/.test(e.target.tagName))return
 if(e.key==='ArrowLeft'||e.key==='ArrowRight'){e.preventDefault();step(e.key==='ArrowLeft'?-1:1)}
}
await select(models.has(requested)?requested:'ddj-flx10',partKey)
