const $=id=>document.getElementById(id)
const read=url=>fetch(url).then(r=>r.json())
const esc=s=>String(s??'').replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('"','&quot;')
const phases={'Shell':'rig-io-shell','Panel':'rig-io-surface','Exploded':'rig-layers-layers','Assembly':'rig-io-hero','Top':'rig-io-top','Rear':'rig-io-back','Front':'rig-io-front'}
for(const [name,id] of Object.entries(phases)){
 const btn=document.createElement('button')
 btn.textContent=name;btn.setAttribute('aria-pressed',name==='Assembly')
 btn.onclick=()=>{
   for(const b of $('steps').children)b.setAttribute('aria-pressed',b===btn)
   $('display').src='progress/'+id+'.jpg';$('display').alt=name+' view of the club rig'
 }
 $('steps').appendChild(btn)
}
const modal=document.querySelector('dialog')
function zoom(img){
 modal.querySelector('img').src=img.src
 modal.querySelector('h3').textContent=img.alt
 modal.showModal()
}
$('close').onclick=()=>modal.close()
$('display').onclick=()=>zoom($('display'))
$('display').style.cursor='zoom-in'
const extraDesigns=await read('examples/editions.json').catch(()=>[])
for(const [id,name,desc] of [['motor-four','Motorized Four','Both platter assemblies come from the Performer. The Four keeps its mixer, hot cues and 187 controls.'],['split-decks','Split decks','A Performer left deck and Four right deck share one panel with an S11 mixer.'],['rig-io','Club rig','A 950 × 469 mm faceplate carries two tilted screens and 205 top controls. Its four walls hold another 26 controls.'],...extraDesigns]){
 $('hybrids').insertAdjacentHTML('beforeend','<article><a href="./#'+(id==='rig-io'?'rig':id)+'"><img src="progress/'+id+'-hero.jpg" alt="'+name+'"></a><h3>'+name+'</h3><p>'+desc+'</p><div class="actions"><a href="./#'+(id==='rig-io'?'rig':id)+'">Edit build ↗</a>'+['blend','glb','json'].map(ext=>'<a href="examples/'+id+'.'+ext+'" download>'+ext.toUpperCase()+'</a>').join('')+'<a href="cad/'+id+'.step" download>STEP</a></div></article>')
}
for(const [name,alt] of Object.entries({'stage1-rane-four-hero':'Four · First assembly','stage2-rane-four-hero':'Four · Second pass','rane-four-hero':'Four · Revised optics','rane-four-transport':'Four · Play and cue','rane-four-jog':'Four · Jog hub','jog':'Performer · Platter','lens':'Performer · Lens','pads':'Performer · Hot cues','cdj-3000-hood':'CDJ · Tilted screen','cdj-3000-cdj':'CDJ · Scalloped wheel','ddj-flx10-wheel':'FLX10 · Display and rim','djm-s11-paddle':'S11 · Effect paddles','djm-s11-meter':'S11 · Meter bridge','plx-1000-headshell':'PLX · Cartridge','plx-1000-bearing':'PLX · Arm bearing','sl-1200mk7-headshell':'MK7 · Headshell','sl-1200mk7-bearing':'MK7 · Pivot'})){
 const b=document.createElement('button');b.innerHTML='<img loading="lazy" src="progress/'+name+'.jpg" alt="'+alt+'"><span>'+alt+'</span>'
 b.onclick=()=>zoom(b.querySelector('img'));$('museum').appendChild(b)
}
const films=await read('checks/motion.json').catch(()=>[])
for(const film of films){
 const base='motion/'+film.name
 const motor=film.name==='performer'
 const title=motor?'Performer · Motorized platter':'Four · Touch jog'
 const desc=motor?'A motor ramps up to 33⅓ rpm. The pointer follows the cue stripe while the display stays under a 1.21 mm lens.':'The jog stays still during normal playback. A short manual nudge moves the outer ring around the fixed round display.'
 if(!film.stills.length)continue
 $('motion').hidden=false
 const article=document.createElement('article')
 article.innerHTML='<figure>'+(film.movie?'<video controls playsinline muted preload="metadata" src="'+base+'.mp4" poster="'+base+'-70.jpg" aria-label="'+title+'"></video>':'<img src="'+base+'-70.jpg" alt="'+title+'">')+'</figure><div class="dots"></div><h3>'+title+'</h3><p>'+desc+'</p><div class="actions">'+(film.movie?'<a href="'+base+'.mp4" download>MP4</a>':'')+'<a href="'+base+'.blend" download>Animated Blender file</a><a href="'+base+'.json" download>Motion checks</a><a href="./#preset/rane-'+film.name+'">Try in 3D ↗</a></div>'
 const img=article.querySelector('img')
 if(img)img.onclick=()=>zoom(img)
 for(const [k,t] of [[1,'Full view'],[35,'Pads'],[70,'Jog'],[108,'Mixer'],[156,'End']]){
    if(!film.stills.includes(k))continue
    const b=document.createElement('button')
    b.textContent=t
    b.onclick=()=>{
      const p=article.querySelector('video')
      if(p){p.pause();p.currentTime=(k-.5)/film.fps}
      else{img.src=base+'-'+k+'.jpg';img.alt=title+' · '+t}
      article.querySelectorAll('.dots button').forEach(el=>el.setAttribute('aria-pressed',el===b))
    }
    article.querySelector('.dots').appendChild(b)
 }
 $('films').appendChild(article)
}
const movies=Array.from($('films').querySelectorAll('video'))
if(movies.length===2){
 $('syncFilms').hidden=false
 $('syncFilms').onclick=async()=>{
   const pause=movies.some(v=>!v.paused)
   if(pause)movies.forEach(v=>v.pause())
   else{
      const at=movies.some(v=>v.ended)?0:movies[0].currentTime
      await Promise.all(movies.map(v=>{v.currentTime=at;return v.play()}))
   }
 }
 for(const v of movies){
    v.onplay=()=>{$('syncFilms').textContent='Pause both'}
    v.onpause=()=>{if(movies.every(m=>m.paused))$('syncFilms').textContent='Play together'}
 }
}
const [cat,grades]=await Promise.all([read('catalog.json'),read('checks/index.json')])
const items=cat.devices.filter(d=>cat.shipped.includes(d.id)).map(d=>({...d,g:grades[d.id]}))
const good=items.filter(d=>d.g.status==='checked').length,views=items.flatMap(d=>d.g.views),scored=views.filter(v=>v.passed)
$('stats').innerHTML=[[items.length,'3D presets'],[cat.counts.templates.toLocaleString(),'Part templates'],[cat.counts.parts.toLocaleString(),'Individual controls'],[good+' / '+items.length,'Passed three views']].map(([n,l])=>'<div><b>'+n+'</b><small>'+l+'</small></div>').join('')
$('totals').textContent=scored.length+' of '+views.length+' measured views passed. '+(items.reduce((n,d)=>n+Math.max(0,3-d.g.views.length),0))+' views still need evidence. Pick a device below to inspect the top control positions and the image checks.'
const state=g=>g.status==='checked'?'<span class="badge">'+g.viewsPassed+' views matched</span>':'<span class="badge amber">In review</span>'
const value=(x,unit=' px')=>x==null?'—':x+unit
const label=d=>[d.brand,d.name].filter(Boolean).join(' ')
const pair=$('pair')
pair.innerHTML=items.map(d=>'<option value="'+d.id+'">'+esc(label(d))+'</option>').join('')
function wipe(n){
 $('versus').style.setProperty('--x',n+'%')
 $('wipe').value=n
 $('wipe').setAttribute('aria-valuetext',n+' percent original, '+(100-n)+' percent V3')
 for(const el of $('legend').querySelectorAll('button'))el.setAttribute('aria-pressed',Number(el.dataset.percent)===Number(n))
}
$('wipe').oninput=e=>wipe(e.target.value)
for(const el of $('legend').querySelectorAll('button'))el.onclick=()=>wipe(el.dataset.percent)
wipe(50)
function compare(d){
 pair.value=d.id
 const unavailable=d.earlier==='none'
 $('versus').hidden=unavailable
 for(const el of $('legend').querySelectorAll('button'))el.hidden=unavailable
 $('legend').querySelector('button').textContent=d.earlier==='draft'?'First Blender pass':'Claude · original'
 $('open3d').href='./#preset/'+d.id
 if(unavailable)return
 $('versus').style.setProperty('--r',d.width/d.depth)
 for(const [key,edition] of [['latest','v3'],['earlier','original']]){
    $(key).src='compare/'+d.id+'-'+edition+'.webp'
    $(key).alt=label(d)+' · '+(edition==='v3'?'Blender V3':d.earlier==='draft'?'First Blender pass':'Original')
 }
 $('open3d').href='./#preset/'+d.id
}
pair.onchange=()=>{
 active=pair.value;history.replaceState(null,'','#compare/'+active);draw();show()
}
let active=location.hash.slice(1).replace(/^compare\//,''),serial=0
if(!items.some(d=>d.id===active))active='rane-performer'
function draw(){
 const list=items.filter(d=>label(d).toLowerCase().includes($('search').value.trim().toLowerCase())&&(!$('filter').value||d.g.status===$('filter').value))
 $('found').textContent=list.length+' models'
 const metric=(d,name)=>value(d.g.views.find(v=>v.name===name)?.rmsPx)
 $('devices').innerHTML=list.map(d=>'<tr aria-current="'+(d.id===active)+'"><td><button><img loading="lazy" src="thumbs/'+d.id+'-hero.webp" alt="">'+esc(label(d))+'</button></td><td>'+d.parts.length+'</td><td>'+value(d.g.topP90mm,' mm')+'</td><td>'+metric(d,'Angle')+'</td><td>'+metric(d,'Photo')+'</td><td>'+d.g.viewsPassed+'/'+Math.max(3,d.g.views.length)+'</td><td>'+state(d.g)+'</td></tr>').join('')
 Array.from($('devices').children).forEach((tr,i)=>tr.onclick=()=>{
  active=list[i].id;history.replaceState(null,'','#'+active)
  for(const row of $('devices').children)row.setAttribute('aria-current',row===tr)
  show()
  $('inspection').scrollIntoView()
 })
}
async function show(){
 const i=++serial,d=items.find(d=>d.id===active),g=await read('checks/'+d.id+'.json')
 if(serial!==i)return
 compare(d)
 const measured=g.landmarks?.Top?.test||{}
 const parts=d.parts.filter(p=>p.face==='top')
 const top=Math.min(0,...parts.map(p=>p.y-p.d/2))
 const color=a=>a==null?'#c2c9d3':a<=.5?'#267d7b':a<=1?'#4976d5':'#d07a27'
 $('map').innerHTML='<small>'+[[.2,'≤ 0.5 mm'],[.9,'≤ 1 mm'],[2,'> 1 mm'],[null,'Unscored']].map(([a,l])=>'<span><i style="background:'+color(a)+'"></i>'+l+'</span>').join('')+'</small><svg viewBox="-5 '+(top-5)+' '+(d.width+10)+' '+(d.depth-top+10)+'"><rect x="0" y="0" rx="4" width="'+d.width+'" height="'+d.depth+'" fill="white" stroke="#bcc5d1"/>'+parts.map((p,id)=>'<rect data-part="'+id+'" x="'+(p.x-p.w/2)+'" y="'+(p.y-p.d/2)+'" width="'+p.w+'" height="'+p.d+'" rx="'+(p.shape==='round'?p.w/2:1)+'" fill="'+color(measured[p.id]?.errorMm)+'"><title>'+esc(p.id)+'</title></rect>').join('')+'</svg><div id="readout">Point to a control to see its measured offset.</div>'
 $('map').insertAdjacentHTML('beforeend','<div class="record"><select id="measurement" aria-label="Measured control">'+parts.map((p,k)=>'<option value="'+k+'">'+esc(p.name||p.id)+'</option>').join('')+'</select><a class="btn" id="inspect3d">Inspect in 3D ↗</a></div>')
 function inspect(k){
    const p=parts[k],a=measured[p.id]
    $('measurement').value=k
    $('map').querySelector('.chosen')?.classList.remove('chosen')
    $('map').querySelector('[data-part="'+k+'"]').classList.add('chosen')
    $('inspect3d').href='./#locate/'+d.id+'/'+encodeURIComponent(p.id)
    $('readout').textContent=p.id+' · '+(a?value(a.errorMm,' mm')+' / '+value(a.errorPx):'No top measurement')
 }
 for(const el of $('map').querySelectorAll('[data-part]')){
  el.onclick=()=>inspect(el.dataset.part)
  el.onpointerenter=()=>{const p=parts[el.dataset.part],a=measured[p.id];$('readout').textContent=p.id+' · '+(a?value(a.errorMm,' mm')+' / '+value(a.errorPx):'No top measurement')}
 }
 $('measurement').onchange=e=>inspect(e.target.value)
 $('map').querySelector('svg').onpointerleave=()=>inspect($('measurement').value)
 inspect(Math.max(0,parts.findIndex(p=>p.id===g.views[0]?.worst)))
 $('gauge').innerHTML='<div class="heading"><h3>'+esc(label(d))+'</h3>'+state(g)+'</div><small>'+g.mapped+' mapped controls · '+g.templates+' templates · '+Number(g.triangles).toLocaleString()+' triangles</small>'+
 ['Top','Angle','Photo'].map(view=>{
   const v=g.views.find(a=>a.name===view)
   if(!v)return '<div class="metric"><div class="bar">'+view+'<small>Needs reference</small></div></div>'
   return '<div class="metric"><div class="bar"><strong>'+view+'</strong><b>'+value(v.rmsPx)+' / '+v.limitPx+' px</b></div><small>'+v.points+' landmarks'+(v.p90mm!=null?' · p90 '+v.p90mm+' mm':'')+' · '+esc(v.method)+'</small><div class="track"><i class="'+(v.passed?'':'warn')+'" style="width:'+Math.min(100,v.rmsPx/v.limitPx*100)+'%"></i></div></div>'
 }).join('')+'<div class="actions"><a class="btn action" href="./#preset/'+d.id+'">Open preset ↗</a><a href="checks/'+d.id+'.json" download>Measurements</a><a href="models/'+d.id+'.glb" download>GLB</a><a href="blender/'+d.id+'.blend" download>Blender</a></div><div id="cadLink"></div><div id="variantLink"></div>'
 if(d.refined)$('gauge').insertAdjacentHTML('beforeend','<div class="actions"><a class="btn" href="./#finish/'+d.id+'">Try calibrated surfaces ↗</a><a href="finishes/'+d.id+'.glb" download>Material study GLB</a></div>')
 fetch('cad/'+d.id+'.json').then(r=>r.ok?r.json():null).then(a=>{
    if(!a||i!==serial)return
    const count=a.omittedOffPanel.length+a.skippedTop.length
    $('cadLink').innerHTML='<small>CAD shell study · '+count+' unresolved mounts</small><div class="actions"><a href="cad/'+d.id+'.step" download>Shell STEP</a>'+(a.wallStudy?'<a href="cad/'+d.id+'-walls.step" download>Walls STEP</a>':'')+(a.auxiliaryStudy?'<a href="cad/'+d.id+'-display.step" download>Displays STEP</a>':'')+'<a href="cad/'+d.id+'.json" download>Mount report</a></div>'
 })
 fetch('adapted/'+d.id+'.json').then(r=>r.ok?r.json():null).then(a=>{
    if(!a||i!==serial)return
    const n=a.omittedOffPanel.length+a.skippedTop.length
    $('variantLink').innerHTML='<small>Custom case · '+[a.width,a.depth,a.height].join(' × ')+' mm · '+n+' unresolved mounts</small><div class="actions"><a href="./#adapt/'+d.id+'">Preview changes ↗</a><a href="adapted/'+d.id+'-design.json" download>Design</a><a href="adapted/'+d.id+'.step" download>Case STEP</a>'+(a.wallStudy?'<a href="adapted/'+d.id+'-walls.step" download>Walls</a>':'')+(a.auxiliaryStudy?'<a href="adapted/'+d.id+'-display.step" download>Displays</a>':'')+'<a href="adapted/'+d.id+'.json" download>Report</a></div>'
 })
}
$('search').oninput=$('filter').onchange=draw
draw();await show()
if(location.hash&&active===location.hash.slice(1))$('inspection').scrollIntoView()

if(location.hash.startsWith('#compare/'))$('compare').scrollIntoView()
if(['#motion','#builds'].includes(location.hash))$(location.hash.slice(1)).scrollIntoView()

for(const [key,name,was,now] of [
['top','FLX4 · Top','The gray rectangle sits above the metal.','The letters and play symbol share the cap surface.'],
['angle','FLX4 · Angle','A raised label covers the circular finish.','The reflection continues through the spaces around the letters.'],
['keys','FLX10 · Play and cue','6.9 mm cap and tall luminous wall','1.7 mm cap, flush light guide and a dark beveled edge'],
['lip','Side profile','The glowing side hides the rim','Shallow cap over a separate optical guide'],
['iso','Part ISO','Two labels compete for one space','One measured gray block on each channel'],
['sectors','FX keys','Flat labels overlap the sector edges','Lettering follows each curved surface']
]){
 const el=document.createElement('button')
 el.textContent=name
 el.onclick=()=>{
  for(const k of $('detailKeys').children)k.setAttribute('aria-pressed',k===el)
  document.querySelector('.detailPair').innerHTML=[['old-','Before',was],['','Revised',now]].map(([a,b,c])=>'<button><strong>'+b+'</strong><img src="progress/'+a+(['top','angle'].includes(key)?'ddj-flx4-':'ddj-flx10-')+key+'.jpg" alt="'+name+' · '+b+'"><span>'+c+'</span></button>').join('')
  document.querySelectorAll('.detailPair button').forEach(o=>o.onclick=()=>zoom(o.querySelector('img')))
 }
 $('detailKeys').appendChild(el)
 if(key==='top')el.click()
}
if(location.hash==='#details')$('details').scrollIntoView()
