import {savedParts} from './saved-parts.js'
import {partPicker} from './part-picker.js'
import {joinedCase} from './rack.js'
import {capFits} from './key-art.js'
import {sharePage} from './handoff.js'
import {patterns,pigment,linkedEdit,kindOf,statusOf} from './personalize.js'
import {opposite,pairedSwap,swapFit} from './paired.js'
import {collect} from './contact.js'
import {legacyTemplates,previewTemplate,previewLegacy} from '../legacy/index.js'
import {editions} from './editions.js'
import {reshell} from './reshell.js'
import {planner} from './planner.js'
import {createAdviceEditor} from '../advice/editor.js'
import {appendSection,changeSection,groupsIn,planPreview} from './modules.js'
import {createMidiEditor} from '../live/editor.js'
import {DeckEngine} from '../web/audio.js'
import {decks} from '../web/decks.js'
import {estimate} from '../catalog/price.js'
import {checkLayout,nearestFree} from '../catalog/fit.js'
import {createStage} from './stage.js'
import {verticalPanels} from '../catalog/panels.js'
import {openings,layoutSVG} from './plate.js'
import {caseMin,indexCatalog,recipe,compile,roles,coats,environments,defaults,isSide,uv,panelPosition,validRoles,words,finishes,paints,locationName,compose,groups,editPart,addPart,removePart,round,validate,ref,mapping} from './project.js'
import {$,esc,icon,on,press,money} from './icons.js'
const read=async url=>{const response=await fetch(url,{cache:'no-store'});if(!response.ok)throw Error('Could not open '+url);return response.json()}
const btn=(id,name,i='',style='outlined')=>'<button id="'+id+'" class="'+style+'">'+(i?icon(i):'')+esc(name)+'</button>'
const opt=(key,label,active)=>'<option value="'+esc(key)+'" '+(active===key?'selected':'')+'>'+esc(label)+'</option>'
const pill=(s,style='')=>'<span class="badge '+style+'">'+esc(s)+'</span>'
const section=(name,body,action='',cls='')=>'<div class="section '+cls+'"><h3>'+esc(name)+action+'</h3>'+body+'</div>'
const hint=s=>'<p class="info">'+esc(s)+'</p>'
const thumb=id=>'<div class="thumb"><img loading="lazy" alt="" src="thumbs/'+esc(id)+'-hero.webp"></div>'
const sourceLabel=d=>[d.brand,d.name].filter(Boolean).join(' ')
const card=(id,title,sub,kind='grid',picture='')=>'<button class="card" id="'+esc(id)+'">'+(picture||'<div class="identity">'+icon(kind)+'</div>')+'<span><strong>'+esc(title)+'</strong><small>'+esc(sub)+'</small></span>'+icon('right')+'</button>'
const kindTitle=t=>({jog_wheel:'Jog wheel',performance_pad:'Performance pad',pitch_fader:'Tempo fader',led_meter:'LED meter'}[t]||words(t))
const short=p=>words(p.id.split('.').at(-1)).replace('Ch1 ','Ch 1 ').replace('Ch2 ','Ch 2 ')
const label=p=>p.caption||p.original.label||p.original.capText||short(p.original)
const size=p=>round(p.w)+' × '+round(p.d)+' mm'
const typeIcon=t=>/jog|platter/.test(t)?'disc':/button|pad/.test(t)?'grid':/fader/.test(t)?'sliders':'target'
const searchBox=placeholder=>'<input id="query" type="search" aria-label="Search" autocomplete="off" autofocus placeholder="'+esc(placeholder)+'">'
const choices=(items,current)=>items.map(([key,text])=>opt(key,text,current)).join('')
const has=(s,q)=>q.toLowerCase().trim().split(/\s+/).every(t=>s.toLowerCase().includes(t))
let clock,sticky=false
function toast(message,duration=2900,error=false){
 clearTimeout(clock);$('status').hidden=false;$('status').className=error?'error':'';$('status').textContent=message
 clock=setTimeout(()=>$('status').hidden=true,duration)
}
function fail(e){console.error(e);toast(e.message||String(e),5700,true)}
function close(){$('popup').close()}
function modal(heading,content,wide=false){
 const d=$('popup')
 d.className=wide?'wide':''
 d.querySelector('h2').textContent=heading
 $('content').innerHTML=content
 if(!d.open)d.showModal()
 d.scrollTop=0
 $('query')?.focus()
}
function download(data,name){
 const a=document.createElement('a'),url=typeof data==='string'?data:URL.createObjectURL(data)
 a.href=url;a.download=name;a.click()
 if(data instanceof Blob)setTimeout(()=>URL.revokeObjectURL(url),60000)
}
const blob=(s,type='application/json')=>new Blob([s],{type})
function cache(k,def){try{return JSON.parse(localStorage.getItem('customdj.v3.'+k))??def}catch{return def}}
function store(k,val){try{localStorage.setItem('customdj.v3.'+k,JSON.stringify(val));return true}catch{toast('Browser storage full. Export the design as JSON.',4500,true);return false}}
const byPriority=['rane-performer','rane-four','ddj-flx4','cdj-3000','djm-s11','ddj-rev7','djm-a9','ddj-flx10','opus-quad']
const order=id=>byPriority.includes(id)?byPriority.indexOf(id):999
document.querySelectorAll('[data-i]').forEach(el=>el.outerHTML=icon(el.dataset.i))
document.querySelectorAll('[data-close]').forEach(el=>el.onclick=()=>el.closest('dialog').close())
document.querySelectorAll('dialog').forEach(el=>el.addEventListener('click',e=>{
 const b=el.getBoundingClientRect()
 if(e.target===el&&(e.clientX<b.left||e.clientX>b.right||e.clientY<b.top||e.clientY>b.bottom))el.close()
}))
async function run(){
 const [catalog,grades]=await Promise.all([read('catalog.json'),read('checks/index.json'),document.fonts.load('600 16px "Barlow Condensed"')])
 const db=indexCatalog(catalog)
 const devices=Array.from(db.devices.values()).filter(d=>catalog.shipped.includes(d.id)).sort((a,b)=>order(a.id)-order(b.id))
 const pins=savedParts(devices,()=>cache('savedParts',[]),v=>store('savedParts',v))
 const engine=new DeckEngine(4),past=[],future=[]
 let c=recipe(),d,fit,cost,cut,playing=false,moving=false,selected=null,tab='build',loading=false,filter='',sectionFilter='',bookmarks=cache('saved',[])
 if(!Array.isArray(bookmarks))bookmarks=[]
 let simple=cache('simple',true)===true,linked=false,usage=''
 for(const key of ['simple','advanced'])on(key,()=>{
   simple=key==='simple';store('simple',simple)
   if(simple)setMoving(false)
   render(true)
 })
 const update=decks(engine,()=>stage.changed(),toast)
 const stage=createStage(db,engine,{update,toast,select,move,drag:(x,y)=>toast('X '+x+'    Y '+y+' mm',700)})
 for(const key of document.querySelectorAll('[data-layer]'))key.onclick=()=>{
    const to=key.dataset.layer,wing=['L','C'].includes(to)?'L':'R'
    engine.press('bank.'+wing+'.'+to)
    stage.changed()
 }
 const nav=stage.nav
 const midi=createMidiEditor({engine,getParts:()=>d?.parts||[],isPlaying:()=>playing,changed:()=>stage.changed(),notify:toast})
 on('midi',()=>midi.open(selected))
 const selectedPart=()=>d.parts.find(p=>p.id===selected)
 const device=id=>db.devices.get(id)
 const title=()=>d.title==='PERFORMER'?'Performer':d.title==='FOUR'?'Four':d.title
 const available=id=>catalog.shipped.includes(id)
 const advice=createAdviceEditor({db,getRecipe:()=>c,apply:next=>apply(next),select:id=>select(id,true),notify:toast,available})
 const modelName=id=>device(id)?.name||'Custom panel'
 function preview(p){
   const m=device(p.device)
   if(!m.sheet)return thumb(m.id)
   const i=m.parts.indexOf(p),rows=Math.ceil(m.parts.length/10)
   if(i<0)return thumb(m.id)
   return '<div class="thumb component"><div style="background-image:url(parts/'+esc(m.id)+'.webp);background-size:1000% '+(100*rows)+'%;background-position:'+(100*(i%10)/9)+'% '+(100*Math.floor(i/10)/Math.max(1,rows-1))+'%"></div></div>'
 }
 const currentPreset=()=>({id:c.base,name:title()})
 function setMoving(v){
   moving=v
   stage.setMove(v);press('move',v)
   if(v){if(simple){simple=false;store('simple',false);render()}const view=selectedPart()?.face||'top';nav.fit(view);toast('Drag a part to reposition it · ⌘ for fine steps')}
 }
 function select(id,focus=false){
   selected=id;stage.select(id)
   if(id&&focus)stage.focus(id)
   if(!playing){tab='build';render(true)}else heading()
 }
 function heading(){
  const p=selectedPart()
  $('eyebrow').textContent=p?kindTitle(p.type):[d.brand,words(d.kind)].filter(Boolean).join('   /   ')
  $('title').querySelector('h1').textContent=p?label(p):title()
  $('summary').textContent=p?modelName(p.src.device)+'  ·  '+size(p):[round(d.width)+' × '+round(d.depth)+' mm',d.parts.length+' parts'].join('  ·  ')
  $('inspect').disabled=!p
 }
 function mode(v){
  if(!d||loading)return
  midi.midi.reset?.()
  if(v)engine._activate()
  if(!v){$('stopall').click();engine.resetFx?.()}
  playing=v;setMoving(false);stage.mode(v)
  if(v&&d.parts.some(p=>p.type==='tonearm'))toast('Record preview · Click the arm to start or stop. Drag the stylus to seek.',4900)
  for(const key of ['navlock','playPanel'])$(key).hidden=!v
  for(const key of ['designPanel','explode','move'])$(key).hidden=v
  press('design',!v);press('play',v)
  render()
 }
 async function apply(next,{reset=false,save=true,pick=selected,history=true}={}){
  if(loading)return false
  loading=true
  try{
   const clean=validate(db,next),result=compile(db,clean)
   const layout=checkLayout(result),price=estimate(result),holes=openings(result)
   if(!await stage.load(result,reset))return false
   if(history&&d){past.push(c);if(past.length>60)past.shift();future.length=0}
   c=clean;d=result;fit=layout;cost=price;cut={...holes,walls:verticalPanels(d)}
   selected=d.parts.some(p=>p.id===pick)?pick:null
   stage.select(selected)
   if(save){
    store('current',c)
    if(location.hash&&!reset)window.history.replaceState(null,'',location.pathname)
   }
   if(reset){engine.banks={L:'L',R:'R'};tab='build';filter=sectionFilter=usage='';linked=false;setMoving(false)}
   engine.banks.linkMixer=!d.parts.some(p=>/^mixer\.(?:ch|fader_ch)[34]/.test(p.role))
   engine.monitorLayout?.(d.parts)
   engine.mechanicsLayout?.(d.parts)
   midi.refresh()
   render(reset)
   document.querySelector('header').inert=false
   document.querySelector('main').inert=false
   return true
  }catch(e){fail(e);return false}finally{loading=false}
 }
 function edit(change,opts={}){
  const next=structuredClone(c)
  change(next)
  return apply(next,opts)
 }
 async function replaceProject(next){
   close()
   if(playing)mode(false)
   if(await apply(next,{reset:true,pick:null})&&location.hash)window.history.replaceState(null,'',location.pathname)
 }
 async function history(from,to){
   if(!from.length||loading)return
   const before=c,target=from.pop()
   if(await apply(target,{reset:target.base!==c.base,history:false})){to.push(before)}else from.push(target)
   $('undo').disabled=!past.length;$('redo').disabled=!future.length
 }
 function move(id,x,y){
  const p=d.parts.find(p=>p.id===id)
  if(!p||p.face!=='top'&&!d.custom)return
  if(![x,y].every(Number.isFinite))return toast('Enter both coordinates in mm.')
  const pos=panelPosition(d,p,x,y)
  if(linked&&opposite(d,p)){
    try{return apply(linkedEdit(db,c,d,p,pos,true),{pick:id})}catch(e){toast(e.message,4400,true);select(id);return}
  }
  const adjusted={...p,...pos,moved:true}
  const test=checkLayout(d,d.parts.map(q=>q===p?adjusted:q))
  const issue=test.issues.find(i=>i.severity==='error'&&i.ids.includes(id))
  if(issue){toast(issue.message,4400,true);select(id);return}
  edit(z=>editPart(z,id,pos),{pick:id})
 }
 function activateTab(name){
   tab=name
   if(name==='build'){selected=null;stage.select(null)}
   render(true)
 }
 function render(scroll=false){
  heading()
  $('undo').disabled=!past.length;$('redo').disabled=!future.length
  $('count').textContent=d.parts.length
  $('price').querySelector('strong').textContent=money(cost.low)+' – '+money(cost.high)
  $('dot').className=fit.ok?(fit.issues.some(i=>i.severity==='warning')||grades[d.id]?.status!=='checked'?'warn':''):'error'
  for(const k of ['build','parts','check'])press(k+'Tab',k===tab)
  if(playing)return
  $('complexity').hidden=tab!=='build'
  press('simple',simple);press('advanced',!simple)
  $('designPanel').classList.toggle('simple',simple)
  const host=$('editor'),prev=host.scrollTop
  if(tab==='parts')partsList(host)
  else if(tab==='check')checks(host)
  else if(selectedPart())inspector(host,selectedPart())
  else dashboard(host)
  host.scrollTop=scroll?0:prev
 }
 function swatches(items,active){
  return '<div class="swatches">'+Object.entries(items).map(([name,color])=>'<button title="'+name+'" aria-label="'+name+'" aria-pressed="'+(name===active)+'" style="--c:'+(color||'conic-gradient(#f06463,#f9d35e,#4bd2b3,#4981f7,#b885e8,#f06463)')+'"></button>').join('')+'</div>'
 }
 function colors(host,apply){
   host.querySelectorAll('.swatches button').forEach(el=>el.onclick=()=>apply(el.title))
 }
 function dashboard(host){
  const defaults=[['Platter','jog','jog_wheel','Record, grip & display'],['Mixer knobs','mixer','knob','Profiles & finishes'],['Performance pads','pads','performance_pad','Lighting & hot cues'],['Faders','faders','channel_fader','Caps & travel'],['Transport','pads','button','Playback controls'],['Displays','lens','display','Screen assignment'],['Tempo fader','faders','pitch_fader','Pitch range']]
  const hits=[]
  for(const [name,pic,type,sub] of defaults){
    const p=d.parts.find(p=>p.id==='mixer.ch1_high'&&type==='knob')||d.parts.find(p=>p.type===type&&p.face==='top')
    if(p&&hits.length<4)hits.push({name,pic,type,sub,p})
  }
  const sourceCount=new Set(d.parts.map(p=>p.src.device)).size
  host.innerHTML='<div class="dashboard">'+section('Starting point',
   card('starter',title(),d.custom?sourceCount+' source models':(d.brand||'')+' · '+words(d.kind),'grid',d.custom?'':thumb(d.id)).replace('class="card"','class="card outlined"')+
   '<div class="two">'+btn('presets','Presets','grid')+btn('sections','Combine','build')+'</div>'+
   '<div class="row between expert">'+btn('moduleAdd','Add section','plus','link')+(d.parts.some(p=>p.group)?btn('moduleEditBtn','Sections','edit','link'):'')+'</div>',btn('blank','Start blank','','link'))+
  section('Faceplate',(!simple&&d.parts.some(p=>p.face==='top')?btn('openPlan','Panel editor','edit','outlined full'):'')+swatches(finishes,c.finish)+'<div class="row between">'+btn('surface',d.custom?'Skin & engraving':'Material & light','sliders','link')+(d.custom?btn('dimensions','Resize','edit','link'):btn('reshell','Custom case','build','link'))+'</div>','<small>'+esc(c.finish)+'</small>')+
  section('Components','<div class="shortcuts">'+hits.map(({name,pic,sub,p},i)=>card('quick'+i,name,sub,typeIcon(p.type),d.id==='rane-performer'&&!p.swapped?'<img alt="" src="progress/'+pic+'.jpg">':preview(p.src))).join('')+'</div>'+(!hits.length?hint('Add individual controls or combine a deck and mixer to get started.'):'')+btn('addMain','Add a part','plus','primary full'),btn('allparts','View all','','link'),'jumpSection')+'</div>'
  on('presets',presets);on('starter',presets);on('sections',()=>sections());on('blank',()=>dimensions(false));if(d.custom)on('dimensions',()=>dimensions(true));else on('reshell',adapt)
  if($('openPlan'))on('openPlan',plan)
  on('surface',appearance)
  on('moduleAdd',()=>addSection())
  if($('moduleEditBtn'))on('moduleEditBtn',()=>sectionEditor())
  on('allparts',()=>activateTab('parts'));on('addMain',()=>browse())
  colors(host,x=>edit(z=>z.finish=x))
  hits.forEach(({p},i)=>on('quick'+i,()=>select(p.id,true)))
 }
 function plan(){planner({db,c,selected,modal,close,apply,store,cache,toast})}
 function appearance(){
  const look={...d.look}
  const tuned=d.parts.some(p=>device(p.src.device).refined)
  modal('Material & light','<label>Lighting<select id="rigLight">'+choices(environments.map(k=>[k,k]),look.light)+'</select></label>'+
  '<label>Panel finish<select id="coat">'+choices(coats.map(k=>[k,k]),look.coat)+'</select></label>'+
  (tuned?'<label>Benchmark surfaces<select id="surfacePreset">'+choices([['base','Original'],['refined','Calibrated preview']],look.refined?'refined':'base')+'</select></label>'+hint('Adjusts the Four and Performer using measured pad, platter and panel brightness. Lighting affects the result.'):'')+
  (d.custom?'<canvas id="skinPreview" width="780" height="146" aria-label="Panel skin preview"></canvas><div class="two"><label>Panel pattern<select id="pattern">'+choices(patterns.map(k=>[k,k]),look.pattern||'Plain')+'</select></label><label>Accent<input type="color" id="accent" value="'+esc(look.accent||'#66c9ef')+'"></label></div><label>Pattern scale<input type="range" id="scale" min=".5" max="3" step=".25" value="'+(look.scale||1)+'"></label><label>Front inscription<input type="text" maxlength="36" placeholder="Your name or edition" id="signature" value="'+esc(look.inscription)+'"></label>'+hint('Lettering uses a clear area of the front panel. Check it in Front view.'):'')+
  '<p>Lighting applies to the 3D workspace and PNGs. The surface finish travels with the exported model.</p>'+btn('applyLook','Apply','check','primary full'))
  if(d.custom){
    const preview=()=>{
      const sheet=$('skinPreview'),ctx=sheet.getContext('2d')
      Object.assign(look,{pattern:$('pattern').value,accent:$('accent').value,scale:Number($('scale').value)})
      for(const key of ['accent','scale'])$(key).disabled=look.pattern==='Plain'
      ctx.save();ctx.scale(2,2);pigment(ctx,390,73,{...d,look});ctx.restore()
    }
    for(const key of ['pattern','accent','scale'])$(key).oninput=preview
    preview()
  }
  $('rigLight').onchange=e=>stage.lighting(e.target.value)
  const revert=()=>stage.lighting(d.look.light)
  $('popup').addEventListener('close',revert,{once:true})
  on('applyLook',()=>{
    if(tuned)look.refined=$('surfacePreset').value==='refined'
    look.coat=$('coat').value;look.light=$('rigLight').value;look.inscription=$('signature')?.value.trim()||''
    $('popup').removeEventListener('close',revert);close()
    edit(z=>z.look=look).then(ok=>{if(!ok)revert()})
  })
 }
 function inspector(host,p){
  const orig=p.original,src=p.src,top=p.face==='top',canMove=top||d.custom
  const assign=validRoles(src)
  const changed=!!c.edits[p.id]
  const metadata=('<dl><dt>Footprint</dt><dd>'+size(p)+'</dd><dt>Face</dt><dd>'+esc(locationName(p))+'</dd>'+(p.travel?'<dt>Travel</dt><dd>'+round(p.travel)+' mm</dd>':'')+'</dl>')
  const built=section(kindTitle(p.type),'<div class="card outlined">'+preview(src)+'<span><strong>'+esc(modelName(src.device))+'</strong><small>'+esc(short(src))+'</small></span></div>'+metadata+btn('swap','Swap part','swap','accent full')+
   btn('pinControl',pins.has(src)?'Remove from saved parts':'Save part','save','link')+
   (p.group?btn('groupLink','Edit section','build','link'):'')+
   (p.swapped?hint('Original part from '+modelName(orig.device)+'. Its assignment stays with this position.'):'')+
   (src.device==='rane-performer'&&p.type==='jog_wheel'?'<div class="two" style="margin-top:10px">'+btn('display','Jog display')+btn('layers','Layers')+'</div>':''),
   btn('overview','All controls','left','link'))
  const customText=d.custom||d.rebuilt&&top
  const pair=opposite(d,p)
  const paired=pair?'<label class="toggle"><input type="checkbox" id="syncBoth" '+(linked?'checked':'')+'> Link A + B · paint, swap and mirror moves</label>':''
  const marking=src.capText||src.capArtwork
  const changedMark=marking&&((p.caption&&!capFits(src,p.caption,p.role))||c.edits[p.id]?.role!==undefined&&p.role!==mapping(src,device(src.device)))
  const customize=paired+(changedMark?hint('The cap still reads “'+esc(marking)+'”. Change the part to replace that marking.'):'')+section('Finish',swatches(paints,p.paint),'<small>'+esc(p.paint)+'</small>')+
    (simple||assign.length<=1?section('Playback',hint(roles[p.role]||'Visual only'),pill(kindOf(p),p.role?'':'neutral')):section('Playback','<select id="editRole" class="full" aria-label="Assigned function">'+choices(assign,p.role)+'</select>',p.role?btn('midiEdit','MIDI','','link'):'') )+
    (!simple&&customText?section('Panel label','<div class="row"><input aria-label="Panel label" placeholder="Auto" id="caption" type="text" maxlength="28" value="'+esc(p.caption)+'">'+btn('setCaption','Apply')+'</div>'+hint('Labels are printed where space allows.')):'')+
    (!simple&&canMove?section('Position','<div class="two">'+['x','y'].map((k,i)=>'<label>'+(top?k.toUpperCase():i?'Down':isSide(p)?'Depth':'Across')+' <input aria-label="'+k.toUpperCase()+' position" type="number" step=".1" id="'+k+'Pos" value="'+round(uv(p)[i])+'"></label>').join('')+'</div><div class="two" style="margin-top:10px">'+btn('applyPos','Apply')+btn('findSpace','Find space')+'</div><p class="muted" style="margin-top:8px">'+(top?'Millimetres from the top left.':(isSide(p)?'Depth from the rear edge.':'Across from the left edge as seen from above.')+' Down from the top, in mm.')+' Use Move parts to drag on the panel.</p>',btn('toMove',moving?'Finish moving':'Move parts','move','link')):'')+
    '<div class="row between expert">'+(changed?btn('revert','Restore','undo','link'):'')+(canMove?btn('duplicate','Duplicate','copy','link'):'')+btn('delete','Remove','trash','danger')+'</div>'
  host.innerHTML='<div class="inspector"><div>'+built+'</div><div>'+customize+'</div></div>'
  on('overview',()=>{if(nav.detail)nav.back();activateTab('build')})
  on('swap',()=>browse(p))
  on('pinControl',()=>{
   if(pins.toggle(src)){
     render()
     toast(pins.has(src)?'Saved in Add a part → Saved parts':'Removed from saved parts')
   }
  })
  if(p.group)on('groupLink',()=>sectionEditor(p.group))
  if($('display')){on('display',()=>stage.focus(p.id,'display'));on('layers',()=>stage.focus(p.id,'layers'))}
  if(pair)$('syncBoth').onchange=e=>linked=e.target.checked
  colors(host,col=>{
    try{apply(linkedEdit(db,c,d,p,{paint:col},!!pair&&linked))}catch(e){toast(e.message,4200,true)}
  })
  if($('setCaption'))on('setCaption',()=>edit(z=>editPart(z,p.id,{caption:$('caption').value.trim()||undefined})))
  if($('midiEdit'))on('midiEdit',()=>midi.open(p.id))
  if($('editRole'))$('editRole').onchange=e=>edit(z=>editPart(z,p.id,{role:e.target.value}))
  if(!simple&&canMove){
    on('applyPos',()=>move(p.id,Number($('xPos').value),Number($('yPos').value)))
    on('findSpace',()=>{
      const pos=nearestFree(d,p,Number($('xPos').value),(top?1:-1)*Number($('yPos').value))
      if(pos)move(p.id,...uv({...p,...pos}).map(round));else toast('No space available on this panel.')
    })
    on('toMove',()=>{setMoving(!moving);render()})
    on('duplicate',()=>insert(p.src))
  }
  if(changed)on('revert',()=>edit(z=>delete z.edits[p.id]))
  on('delete',()=>{if(nav.detail)nav.back();edit(z=>removePart(z,p),{pick:null});toast('Part removed · Undo to restore')})
 }
 function matchPart(p,q){return has([p.id,p.name,p.label,p.capText,p.type,p.face,p.section,modelName(p.src.device),locationName(p),roles[p.role],short(p.src)].join(' ').replaceAll('_',' '),q)}
 function partsList(host){
  const counts=statusOf(d.parts)
  host.innerHTML='<div class="section"><div class="row"><input type="search" id="partsSearch"  placeholder="Filter parts" aria-label="Filter parts" value="'+esc(filter)+'">'+btn('add','Add','plus','primary')+'</div><select aria-label="Part type" id="partType" class="full">'+choices([['','All types'],...Array.from(new Set(d.parts.map(p=>p.type))).sort().map(k=>[k,kindTitle(k)])],sectionFilter)+'</select><select id="partUsage" aria-label="Playback status" class="full">'+choices([['','All playback states'],...Object.entries(counts).map(([key,n])=>[key,key+' · '+n])],usage)+'</select><div id="partList"></div></div>'
  const draw=()=>{
   const parts=d.parts.filter(p=>(!usage||kindOf(p)===usage)&&(!sectionFilter||p.type===sectionFilter)&&matchPart(p,filter))
   $('partList').innerHTML=parts.map((p,i)=>card('instance'+i,label(p),(p.role?roles[p.role]:'Visual only')+' · '+locationName(p)+' · '+modelName(p.src.device),typeIcon(p.type),preview(p.src))).join('')||hint('No parts match this filter.')
   parts.forEach((p,i)=>on('instance'+i,()=>select(p.id,true)))
  }
  $('partUsage').onchange=e=>{usage=e.target.value;draw()}
  on('add',()=>browse());$('partType').onchange=e=>{sectionFilter=e.target.value;draw()};$('partsSearch').oninput=e=>{filter=e.target.value;draw()};draw()
 }
 function checks(host){
  const g=grades[d.id],issues=fit.issues,actions=new Set(d.parts.map(p=>p.role)),counts=statusOf(d.parts)
  const miss=['left','right'].filter(side=>actions.has('deck_'+side+'.jog')&&!actions.has('deck_'+side+'.start_stop'))
  const omitted=[cut,...cut.auxiliary,...cut.walls].flatMap(q=>q.skipped)
  const physical=!d.custom&&g?section('Source model','<p class="muted">'+esc(sourceLabel(d))+' · '+g.mapped+' / '+g.controls+' mapped</p>'+
   '<dl>'+g.views.map(v=>'<dt>'+esc(v.name)+' · '+v.points+' points</dt><dd>'+round(v.rmsPx)+' px '+(v.passed?'✓':'· review')+'</dd>').join('')+'</dl>'+
   '<p class="muted">'+esc([...(g.issues??[]),...(g.notes??[])].join(' · '))+'</p>'+hint('Checks apply to the original preset. Material likeness and physical fit need separate evidence.'),
   pill(g.viewsPassed+' / '+g.viewsRequired+' views',g.status==='checked'?'':'amber')):''
  host.innerHTML=section('Design review',btn('runAdvice','Check my design','check','primary full')+hint('Find missing controls, repair assignments and plan audio ports.')+btn('mounted','Photograph mounted parts','grid','outlined full'))+section('Layout',hint('Checks use swept control footprints. Unchanged source overlaps are preserved.')+issues.slice(0,20).map((issue,i)=>'<div class="notice">'+esc(issue.message)+(issue.ids?.length?btn('issue'+i,'Inspect','','link'):'')+'</div>').join('')+(issues.length>20?'<small>'+ (issues.length-20)+' additional notes</small>':''),
   pill(fit.ok?'No new overlaps':'Needs attention',fit.ok?'':'red'))+
   section('Panel study','<p class="muted">'+panelSummary()+'</p>'+(omitted.length?hint(omitted.length+' openings omitted. '+omitted.slice(0,5).join(', ')+(omitted.length>5?'…':'')):'')+btn('plateReport','Open layout report','right','link'))+
   section('Playback','<p class="muted">'+counts.Playable+' playable · '+counts.Display+' display slots · '+counts['Visual only']+' visual only</p>'+miss.map(k=>hint('Add a play button for deck '+(k==='left'?'A':'B')+'.')).join('')+btn('routes','View assignments','right','link'))+
   physical+section('Library',btn('quality','Review all models','grid','outlined full')+(!d.custom?'<a class="reportlink" href="inspect.html#'+d.id+'">Inspect ten angles ↗</a><a class="reportlink" href="review.html#compare/'+d.id+'">Compare versions ↗</a>':'')+'<a href="review.html" class="reportlink">Assembly gallery and inspection results ↗</a>')
  on('mounted',contact);on('runAdvice',()=>advice.open());on('plateReport',plateReport);on('routes',bindings);on('quality',quality)
  issues.slice(0,20).forEach((q,i)=>{if($('issue'+i))on('issue'+i,()=>select(q.ids[0],true))})
 }
 function originalPreview({recipe:next,stats:s,notes},back){
  const build=compile(db,validate(db,next))
  modal('Original builder · '+(next.name||'Imported layout'),
    '<p>Review how this layout translates to measured parts. You can undo the import. Your original file stays unchanged.</p>'+
    planPreview(build)+
    '<dl><dt>Original modules</dt><dd>'+s.modules+'</dd><dt>Fitted parts</dt><dd>'+s.parts+'</dd><dt>Playback assignments</dt><dd>'+s.connected+'</dd><dt>Connectors</dt><dd>'+s.sockets+'</dd><dt>Positions adjusted</dt><dd>'+s.moved+'</dd><dt>Items omitted</dt><dd>'+s.omitted+'</dd></dl>'+
    hint('Substitute parts keep their real dimensions. Controls, screens, colors and labels can differ from the original.')+
    '<div class="two">'+btn('goBack','Back','left')+btn('applyOriginal','Open in builder','build','primary')+'</div>'+
    ['omitted','change','fit','part'].map(k=>{
      const rows=notes.filter(n=>n.kind===k)
      if(!rows.length)return ''
      return '<details class="conversion" '+(k==='omitted'?'open':'')+'><summary>'+({omitted:'Omitted items',change:'Changes',fit:'Clearance notes',part:'Donor parts'})[k]+' · '+rows.length+'</summary>'+rows.map(n=>'<p><strong>'+esc(n.path||'Design')+'</strong> '+esc(n.message)+'</p>').join('')+'</details>'
    }).join(''),true)
  on('goBack',()=>back())
  on('applyOriginal',()=>replaceProject(next))
 }
 function originalImport(){
  modal('Open an original design','<p>Choose a JSON file or paste a build code from the first CustomDJ builder.</p><label class="file outlined">Choose file<input type="file" hidden accept=".json" id="oldFile"></label><textarea id="oldText" aria-label="Original build code" maxlength="4000000" placeholder="Paste original build code"></textarea><p class="danger" id="oldError" role="alert"></p><div class="two">'+btn('oldBack','Back','left')+btn('oldCheck','Preview conversion','right','primary')+'</div>')
  function readOriginal(text){
   try{originalPreview(previewLegacy(db,text),originalImport)}catch(e){$('oldError').textContent=e.message}
  }
  on('oldBack',()=>presets('Original'))
  on('oldCheck',()=>readOriginal($('oldText').value))
  $('oldFile').onchange=async e=>{
    const f=e.target.files[0]
    if(!f)return
    if(f.size>4000000){$('oldError').textContent='Choose a file under 4 MB.';return}
    readOriginal(await f.text())
  }
 }
 async function study(id,query=''){
  if(!/^[a-z0-9-]+$/.test(id))return
  try{
   const study=await read('archive/'+id+'.json')
   originalPreview(study,()=>{
     presets('Studies')
     $('query').value=query;$('query').oninput()
   })
  }catch{toast('This study is unavailable. Check the measured presets.',4200,true)}
 }
 function presets(initial='All'){

  modal('Choose a preset',searchBox('Search '+devices.length+' models by name or manufacturer')+'<div class="pills" id="categories"></div><div id="results" class="tiles"></div><p class="muted">Choose a starting point. All devices are independent models inspired by the original hardware. Open Checks to see measurement coverage.</p>',true)
  let key=initial,studies
  const results=$('results')
  async function drafts(query){
    if(!studies){
      results.textContent='Opening the original library…'
      try{studies=await read('archive/index.json')}catch{results.textContent='Layout studies are unavailable in this build.';return}
      if(key!=='Studies'||results!==$('results'))return
      query=$('query').value
    }
    const rows=studies.filter(s=>has([s.model,s.brand,s.category,s.id].join(' '),query))
    results.innerHTML='<div class="archiveIntro"><strong>Original layout studies</strong> · '+rows.length+' results<p>These layouts use substitute parts and have no mounted review. Review the changes before opening. Only measured presets supply parts to the library.</p></div>'+rows.map((s,i)=>'<button id="study'+i+'" class="choice" '+(!s.parts?'disabled':'')+'>'+(s.parts?'<div class="thumb"><img alt="" loading="lazy" src="archive/'+esc(s.id)+'.webp"></div>':'')+'<span><strong>'+esc(s.model)+'</strong><small>'+esc(s.brand)+' · '+esc(words(s.category))+'</small></span><div class="meta">'+(s.parts?s.parts+' parts · '+(s.demo?'Demo mapping':s.assigned+' playable'):'Reference only')+'</div></button>').join('')
    rows.forEach((s,i)=>on('study'+i,()=>study(s.id,query)))
    results.scrollTop=0
  }
  const categories=['All','Saved','Hybrids','Original','Studies','Controller','Mixer','Player','Standalone','Turntable']
  function draw(){
   const saved=key==='Saved',query=$('query').value
   $('query').placeholder=key==='Studies'?'Search original layout studies':'Search by model or maker'
   if(key==='Studies')return drafts(query)
   if(key==='Original'){
    const list=legacyTemplates.filter(t=>has([t.name,t.base,t.blurb].join(' '),query))
    $('results').innerHTML='<button class="choice" id="originalFile"><span><strong>Open build code</strong><small>Import an original design from a file or pasted text.</small></span><div class="meta">Preview first ↗</div></button>'+list.map((t,i)=>'<button class="choice" id="template'+i+'"><span><strong>'+esc(t.name)+'</strong><small>'+esc(t.blurb||'')+'</small></span><div class="meta">'+esc(words(t.base))+' · Original</div></button>').join('')
    on('originalFile',originalImport)
    list.forEach((t,i)=>on('template'+i,()=>{
      try{originalPreview(previewTemplate(db,t.id),()=>presets('Original'))}catch(e){toast(e.message,5000,true)}
    }))
    return
   }
   if(key==='Hybrids'){
    const cards=[...editions,['rig-io','Club rig','Two players, mixer and 26 ports'],['split-decks','Split decks','Performer, S11 and Four'],['motor-four','Motorized Four','Performer platters on a Four']].filter(a=>has(a.join(' '),query))
    $('results').innerHTML=cards.map(([id,name,detail],i)=>'<button id="mix'+i+'" class="choice"><div class="thumb"><img src="progress/'+id+'-hero.jpg" alt=""></div><span><strong>'+name+'</strong><small>'+detail+'</small></span></button>').join('')||hint('No matching hybrids.')
    cards.forEach(([id],i)=>on('mix'+i,async()=>replaceProject(await read('examples/'+id+'.json'))))
    return
   }
   const list=(saved?bookmarks:devices).filter(p=>has(saved?p.name:sourceLabel(p),query)&&(saved||key==='All'||key.toLowerCase()===p.kind))
   $('results').innerHTML=list.map((p,i)=>{
     const id=saved?p.base:p.id
     const g=grades[id]
     return '<button class="choice" id="choice'+i+'">'+(id==='custom'?'<div class="thumb">'+icon('build')+'</div>':thumb(id))+'<span><strong>'+esc(p.name)+'</strong><small>'+esc(saved?modelName(id):[p.brand,words(p.kind)].join(' · '))+'</small></span><div class="meta">'+(saved?'Saved design':p.parts.length+' parts · '+(g?.status==='checked'?'3 views checked':g?.status==='failed'?'Check issues':'In review'))+'</div></button>'
   }).join('')||hint(saved?'No saved presets match. Use Save to keep a copy here.':'No matching instruments.')
   list.forEach((p,i)=>on('choice'+i,()=>replaceProject(saved?p:recipe(p.id))))
   $('results').scrollTop=0
  }
  $('categories').innerHTML=categories.map(x=>btn('cat'+x,x,'','')).join('')
  categories.forEach(k=>on('cat'+k,()=>{key=k;categories.forEach(v=>press('cat'+v,k===v));draw()}))
  press('cat'+key,true)
  $('query').oninput=draw;draw()
 }
 function sections(initial){
  let slots=initial||[{device:'cdj-3000',section:'Whole panel',side:'L'},{device:'djm-s11',section:'Whole panel',side:''},{device:'cdj-3000',section:'Whole panel',side:'R'}]
  const board=()=>$('mountPorts').checked?joinedCase(db,slots):compose(db,slots)
  modal('Combine sections','<p>Choose the panels from left to right. Controls keep their original size on a new shared faceplate. Select whole panels to bring their ports into the new case.</p><label class="toggle"><input type="checkbox" id="mountPorts"> Include front and rear connections</label><div id="slots"></div><div class="row between">'+btn('another','Add section','plus')+btn('demo','Club layout','','link')+'</div><div id="sectionResult"></div>'+btn('assemble','Create layout','build','primary full'),true)
  const options=devices.map(x=>[x.id,sourceLabel(x)])
  function draw(){
   $('slots').innerHTML=slots.map((p,i)=>'<div class="slot"><div class="thumb"><img src="thumbs/'+p.device+'-hero.webp" alt=""></div><select id="dev'+i+'" aria-label="Source '+(i+1)+'">'+choices(options,p.device)+'</select><select id="sect'+i+'" aria-label="Section '+(i+1)+'">'+choices(groups(device(p.device)).map(([k,a])=>[k,k+' · '+a.length]),p.section)+'</select><select id="side'+i+'" aria-label="Deck '+(i+1)+'">'+choices([['','Auto'],['L','Deck A'],['R','Deck B'],['C','Deck C'],['D','Deck D']],p.side)+'</select>'+btn('drop'+i,'','close','')+'</div>').join('')
   slots.forEach((p,i)=>{
    $('dev'+i).onchange=e=>{p.device=e.target.value;p.section='Whole panel';draw()}
    $('sect'+i).onchange=e=>{p.section=e.target.value;draw()}
    $('side'+i).onchange=e=>{p.side=e.target.value;draw()}
    $('drop'+i).title='Remove section';$('drop'+i).disabled=slots.length===1
    on('drop'+i,()=>{slots.splice(i,1);draw()})
   })
   $('another').disabled=slots.length>=6
   try{
    const config=board(),result=compile(db,config),status=checkLayout(result)
    $('sectionResult').innerHTML=planPreview(result)+hint(config.extra.length+' parts · '+config.size.join(' × ')+' mm · '+(status.ok?'No new overlaps':status.issues.find(q=>q.severity==='error').message))
    $('assemble').disabled=!status.ok
   }catch(e){$('sectionResult').innerHTML=hint(e.message);$('assemble').disabled=true}
  }
  $('mountPorts').onchange=draw
  on('another',()=>{slots.push({device:'ddj-flx4',section:'Left deck',side:''});draw()})
  on('demo',()=>sections());on('assemble',()=>replaceProject(board()))
  draw()
 }
 function addSection(copy){
  const defaults=copy?copy.parts[0].src.device:'rane-four'
  const saved=[]
  for(const entry of cache('sections',[])){
    try{const kit=compile(db,validate(db,entry));if(kit.parts.length)saved.push({name:entry.name,parts:kit.parts})}catch{}
  }
  const targets=[...saved.map((v,i)=>['kit'+i,'Saved · '+v.name]),...devices.map(x=>[x.id,sourceLabel(x)])]
  const deckChoices=[['','Keep assignments'],['L','Deck A'],['R','Deck B'],['C','Deck C'],['D','Deck D']]
  const place=[['inside','Find space on panel'],...(d.custom?[['left','Extend left edge'],['right','Extend right edge'],['rear','Extend rear edge'],['front','Extend front edge']]:[])]
  const startPlace=d.custom&&d.parts.length?'right':'inside'
  modal(copy?'Duplicate section':'Add a section',
    (copy?'<h3>'+esc(copy.name)+'</h3>':'<label>Source<select id="sourceModule">'+choices(targets,defaults)+'</select></label><label>Section<select id="module"></select></label>')+
    '<label>Routing<select id="deckModule">'+choices(deckChoices,'')+'</select></label>'+
    '<label>Placement<select id="placeModule">'+choices(place,startPlace)+'</select></label>'+
    '<div id="modulePreview"></div>'+btn('insertModule','Add to design','plus','primary full'),true)
  let candidate,kit=copy
  function draw(){
   const args={device:kit?kit.parts[0].src.device:$('sourceModule').value,section:kit?undefined:$('module').value,side:$('deckModule').value,placement:$('placeModule').value,items:kit?.parts,name:kit?.name}
   try{
    candidate=appendSection(db,c,args)
    const {build:b,group}=candidate
    $('modulePreview').innerHTML=planPreview(b,group)+'<p>'+b.parts.filter(p=>p.group===group).length+' new controls · '+b.width+' × '+b.depth+' mm · '+b.parts.length+' total</p>'
    $('insertModule').disabled=false
   }catch(e){
    candidate=null
    $('modulePreview').innerHTML=hint(e.message)
    $('insertModule').disabled=true
   }
  }
  function load(){
    const k=$('sourceModule').value
    kit=k.startsWith('kit')?saved[Number(k.slice(3))]:null
    $('module').closest('label').hidden=!!kit
    if(kit){draw();return}
    const list=groups(device(k))
    $('module').innerHTML=choices(list.map(([k,parts])=>[k,k+' · '+parts.length]),list.find(([k])=>k==='Channel 1')?.[0]||list[0]?.[0])
    draw()
  }
  if(!copy){
    $('sourceModule').onchange=load
    $('module').onchange=draw
    load()
  }else draw()
  $('deckModule').onchange=$('placeModule').onchange=draw
  on('insertModule',async()=>{
    if(!candidate)return
    close()
    if(await apply(candidate.next,{pick:null})){
      stage.nav.fit('top');activateTab('build')
      toast('Section added · Open Sections to move or copy it')
    }
  })
 }
 function sectionEditor(key){
   const entries=groupsIn(d)
   if(!entries.length){addSection();return}
   const a=entries.find(q=>q.key===key)||entries[0]
   const whole=a.parts.some(p=>p.role.includes('mixer.'))&&a.parts.some(p=>p.role.startsWith('deck_'))
   modal('Edit sections','<label>Section<select id="moduleEdit">'+choices(entries.map((b,i)=>[b.key,(i+1)+' · '+b.name+' ('+b.parts.length+')']),a.key)+'</select></label><div id="proposed">'+planPreview(d,a.key)+'</div>'+
   '<p>Shift the highlighted controls together. Positive values go right and toward the front.</p><div class="two"><label>Right (mm)<input id="shiftX" type="number" step=".1" value="0"></label><label>Forward (mm)<input id="shiftY" type="number" step=".1" value="0"></label></div>'+
   '<p id="moduleIssue" class="muted"></p>'+btn('moveSection','Apply shift','move','primary full')+
   (!whole?'<label>Route to<select id="moduleRoute">'+choices([['','Keep assignments'],['L','Deck A'],['R','Deck B'],['C','Deck C'],['D','Deck D']],'')+'</select></label>':'')+
   '<div class="row between">'+btn('copySection','Duplicate','copy','link')+btn('newSection','Add section','plus','link')+btn('dropSection','Remove','trash','danger')+'</div>',true)
   $('moduleEdit').onchange=e=>sectionEditor(e.target.value)
   const change=async(action,value)=>{
    const next=changeSection(c,a.parts,action,value)
    close()
    if(await apply(next,{pick:null})){activateTab('build');nav.fit('top')}
   }
   const vector=()=>[$('shiftX').valueAsNumber,$('shiftY').valueAsNumber]
   function check(){
     $('moveSection').disabled=true
     try{
      const next=changeSection(c,a.parts,'move',vector()),b=compile(db,validate(db,next)),status=checkLayout(b)
      $('proposed').innerHTML=planPreview(b,a.key)
      $('moveSection').disabled=!status.ok||!vector().some(Boolean)
      $('moduleIssue').textContent=status.ok?'Clear of other controls.':status.issues.find(i=>i.severity==='error').message
     }catch(e){$('moduleIssue').textContent=e.message}
   }
   $('shiftX').oninput=$('shiftY').oninput=check
   check()
   if($('moduleRoute'))$('moduleRoute').onchange=e=>{if(e.target.value)change('deck',e.target.value)}
   on('moveSection',()=>change('move',vector()))
   on('copySection',()=>addSection(a))
   on('newSection',()=>addSection())
   on('dropSection',()=>change('remove'))
 }
 function adapt(){
  try{
   const {next,build:b,moved,wallCount,missing,offset}=reshell(db,c)
   modal('Make a custom case',
   '<p>Keep your controls, colors and assignments. Replace the stock body and printed artwork with a rectangular enclosure, new labels and movable ports. You can resize it or extend either edge.</p>'+
   '<dl><dt>Current case</dt><dd>'+[d.width,d.depth,d.height].join(' × ')+' mm</dd><dt>Custom case</dt><dd>'+next.size.join(' × ')+' mm</dd><dt>Controls retained</dt><dd>'+b.parts.length+' / '+d.parts.length+'</dd><dt>Wall openings</dt><dd>'+wallCount+'</dd></dl>'+planPreview(b)+
   (offset.some(Boolean)?hint('The top panel shifts '+offset[0]+' mm right and '+offset[1]+' mm forward to leave edge clearance.'):'')+
   moved.map(row=>hint(row.name+' moves '+row.distance+' mm to clear the new frame.')).join('')+
   (missing.length?hint('Shown without mounting holes · '+missing.join(', ')):'')+
   hint('The case is a fit study. Inspect the parts and estimated openings in Checks. Undo restores the original case.')+
   btn('toCustom','Use custom case','build','primary full'))
   on('toCustom',()=>replaceProject(next))
  }catch(e){toast(e.message,4500,true)}
 }
 function dimensions(resize){
  let z=resize?structuredClone(c):recipe('custom')
  modal(resize?'Resize chassis':'Start with a blank panel','<p>Dimensions are in millimetres. Height is measured from the desk to the faceplate.</p>'+['Width','Depth','Height'].map((name,i)=>'<label>'+name+'<input id="dim'+i+'" type="number" value="'+z.size[i]+'" min="'+caseMin[i]+'" max="'+[1800,850,185][i]+'" step="0.01"></label>').join('')+'<p id="invalid" class="danger"></p>'+btn('confirmSize',resize?'Apply size':'Create panel','build','primary full'))
  on('confirmSize',()=>{
   z.size=z.size.map((_,i)=>Number($('dim'+i).value))
   const bad=z.size.findIndex((_,i)=>!$('dim'+i).checkValidity()||!$('dim'+i).value)
   if(bad>=0){$('invalid').textContent='Choose '+$('dim'+bad).min+'–'+$('dim'+bad).max+' mm for this dimension.';return}
   const result=checkLayout(compile(db,z))
   if(!result.ok){$('invalid').textContent=result.issues[0].message;return}
   replaceProject(z)
  })
 }
 async function insert(src){
  const pos=nearestFree(d,{...src,id:'__pending'},(isSide(src)?d.depth:d.width)/2,src.face==='top'?d.depth/2:-d.height*.45)
  if(!pos){toast('No free space. Move or remove a part, or start a larger panel.',4400,true);return}
  const next=structuredClone(c)
  const role=mapping(src,device(src.device))
  const uid=addPart(next,src,pos.x,pos.y,role,'','',pos.z)
  const compiled=compile(db,next),report=checkLayout(compiled)
  if(!report.ok){toast(report.issues[0].message,4000,true);return}
  close();tab='build'
  if(await apply(next,{pick:uid})){select(uid);setMoving(true)}
 }
 function browse(target,from='',startFace,show=false,startPart){
  const swap=!!target,pair=swap&&opposite(d,target)
  const options=devices.flatMap(d=>d.parts).filter(p=>available(p.device)&&(swap?p.type===target.type&&p.face===target.face:d.custom||p.face==='top')).sort((a,b)=>order(a.device)-order(b.device))
  const types=[...new Set(options.map(p=>p.type))].sort()
  const sources=devices.filter(d=>options.some(p=>p.device===d.id))
  modal(swap?'Swap '+kindTitle(target.type).toLowerCase():'Add a part','<div class="mapLaunch">'+searchBox('Find a control, model or style')+btn('showMap','Pick on model','target','primary')+'</div>'+'<div class="row filter"><select aria-label="Source model" id="source">'+choices([['','All models'],...sources.map(d=>[d.id,sourceLabel(d)])])+'</select>'+
   (swap?'<label><input type="checkbox" id="fitsOnly"> Fits only</label>':'<select aria-label="Category" id="category">'+choices([['','All part types'],...types.map(k=>[k,kindTitle(k)])])+'</select>')+
   '</div>'+(!swap&&d.custom?'<div id="faces" class="pills">'+['top','front','rear','left','right'].map(k=>btn('face-'+k,words(k),'','')).join('')+'</div>':'')+(pair?'<label class="toggle"><input type="checkbox" id="pairDecks"> Swap both decks · A + B</label><p id="pairWarning" role="alert" class="muted"></p>':'')+'<div class="row pinOptions"><label class="toggle"><input type="checkbox" id="exact"> Show each individual control</label><label class="toggle"><input type="checkbox" id="pinsOnly"> Saved parts ('+pins.get().length+')</label></div><p class="muted" id="listInfo"></p><div id="results"></div>',true)
  if(pair){
    $('pairDecks').checked=linked
    $('pairDecks').onchange=e=>{linked=e.target.checked;if($('syncBoth'))$('syncBoth').checked=linked;$('pairWarning').textContent='';draw()}
  }
  if(swap)$('fitsOnly').checked=simple
  let face=startFace||target?.face||'top'
  if(from)$('source').value=from
  const free=new WeakMap()
  function swapReason(p,both){
   if(!swap){
    if(!d.custom&&p.face!=='top')return 'Use a custom case to add wall connections.'
    if(!free.has(p))free.set(p,nearestFree(d,{...p,id:'__pending'},(isSide(p)?d.depth:d.width)/2,p.face==='top'?d.depth/2:-d.height*.45))
    return free.get(p)?'':'No room on this face. Choose a smaller part or resize the case.'
   }
   if(p.type!==target.type||p.face!==target.face)return 'Select a '+kindTitle(target.type).toLowerCase()+' on the '+target.face+' face.'
   try{
    const t=swapFit(db,d,target,p,both)
    if(!t.ok)return t.issues.find(x=>x.severity==='error')?.message||'Does not fit'
    if(both)pairedSwap(db,c,d,target,p)
    return ''
   }catch(e){return e.message}
  }
  async function usePart(p,both){
   if(!swap){close();await insert(p);return}
   if(both){
    const next=pairedSwap(db,c,d,target,p)
    if(await apply(next)){close();stage.focus(target.id);toast('Both decks updated · '+modelName(p.device))}
    return
   }
   const patch=p===target.original?{device:undefined,part:undefined}:ref(p)
   if(await edit(z=>editPart(z,target.id,patch))){
    close();stage.focus(target.id);toast('Swapped to '+modelName(p.device)+' · '+roles[target.role])
   }
  }
  on('showMap',()=>{
   const first=$('source').value||target?.src.device||d.id
   const initial=sources.find(m=>m.id===first)?.id||sources[0]?.id
   if(!initial)return
   const both=!!$('pairDecks')?.checked
   modal(swap?'Replace '+label(target)+(both?' on both decks':''):'Pick a part','<div id="mapRoot"></div>',true)
   partPicker({root:$('mapRoot'),devices:sources,initial,startPart,view:face,modelName:sourceLabel,
     pins,hash:id=>grades[id]?.modelSha256,back:id=>browse(target,id,face),
     action:swap?(both?'Swap both':'Swap part'):'Add part',check:p=>swapReason(p,both),accept:p=>usePart(p,both)})
  })
  function draw(){
    if($('faces'))for(const k of ['top','front','rear','left','right']){
      press('face-'+k,k===face)
      on('face-'+k,()=>{face=k;$('category').value='';$('source').value='';draw()})
    }
    const query=$('query').value,dev=$('source').value,type=$('category')?.value
    const pinned=$('pinsOnly').checked?new Set(pins.get()):null
    const exact=!!pinned||$('exact').checked||!!dev||query.trim().length>1, used=new Set()
    const matches=options.filter(p=>(!pinned||pinned.has(p))&&p.face===face&&(!dev||p.device===dev)&&(!type||p.type===type)&&has([p.name,kindTitle(p.type),short(p),p.style,sourceLabel(device(p.device)),p.label,p.id,locationName(p)].join(' '),query)).filter(p=>{
       const key=[p.device,p.template||p.id,p.face].join('/')
       if(exact)return true
       if(used.has(key))return false
       used.add(key);return true
    })
    const results=matches.map(p=>{
      if(!swap)return {p}
      return {p,test:swapFit(db,d,target,p,!!$('pairDecks')?.checked)}
    }).filter(({test})=>!$('fitsOnly')?.checked||test.ok)
    if(swap){
      const score=p=>Math.abs(Math.log(p.w/target.w))+Math.abs(Math.log(p.d/target.d))+(p.id===target.src.id?0:.06)
      results.sort((a,b)=>Number(b.test.ok)-Number(a.test.ok)||score(a.p)-score(b.p))
    }
    $('listInfo').textContent=results.length+(results.length===1?' option':' options')+(swap?' · Target '+size(target)+' · '+(roles[target.role]||'Visual only'):' · Place at full size, then drag to adjust')
    const host=$('results');host.replaceChildren()
    let offset=0
    function more(){
     $('loadmore')?.remove()
     for(const {p,test} of results.slice(offset,offset+45)){
      const b=document.createElement('button'),problem=test?.issues.find(q=>q.severity==='error')
      b.className='card donor'
      const status=swap?(problem?pill('Blocked','red'):target.src===p?pill('Current'):pill('Fits layout')):icon('plus')
      b.innerHTML=preview(p)+'<span><strong>'+esc(modelName(p.device))+' · '+esc(short(p))+'</strong><small>'+esc(locationName(p))+' · '+esc(kindTitle(p.type)+' · '+size(p)+(p.travel?' · '+p.travel+' mm travel':''))+'</small><small>'+esc(problem?.message||p.name)+'</small></span>'+status
      b.setAttribute('aria-disabled',problem?'true':'false')
      b.onclick=async()=>{
       if(problem)return
       try{await usePart(p,!!$('pairDecks')?.checked)}
       catch(e){if($('pairWarning'))$('pairWarning').textContent=e.message;else fail(e)}
      }
      host.append(b)
     }
     offset+=45
     if(offset<results.length){host.insertAdjacentHTML('beforeend',btn('loadmore','Show more','plus'));on('loadmore',more)}
    }
    if(results.length)more();else host.innerHTML=hint(pinned?'No saved parts match this face and filter. Pick on model to save a part.':'No matches. Try another model or filter.')
    host.scrollTop=0
  }
  if(show){$('showMap').click();return}
  $('pinsOnly').onchange=()=>{
   if($('pinsOnly').checked){$('source').value='';$('query').value='';if($('category'))$('category').value=''}
   draw()
  }
  $('exact').onchange=draw;$('query').oninput=draw;$('source').onchange=draw;$(swap?'fitsOnly':'category').onchange=draw;draw()
 }
 function find(){
  modal('Find a part',searchBox('Try jog, pitch, pads or XLR')+'<div id="results"></div>')
  const q=$('query')
  function draw(){
   const results=d.parts.filter(p=>matchPart(p,q.value)).sort((a,b)=>Number(!!b.role)-Number(!!a.role))
   $('results').innerHTML=results.map((p,i)=>card('match'+i,label(p),locationName(p)+' · '+modelName(p.src.device)+' · '+roles[p.role],typeIcon(p.type))).join('')||hint('No matching parts.')
   results.forEach((p,i)=>on('match'+i,()=>{close();if(playing&&!nav.locked)$('navlock').click();select(p.id,true)}))
   $('results').scrollTop=0
  }
  q.oninput=draw;q.onkeydown=e=>{if(e.key==='Enter'){e.preventDefault();$('match0')?.click()}if(e.key==='ArrowDown'){e.preventDefault();$('match0')?.focus()}}
  $('results').onkeydown=e=>{if(['ArrowDown','ArrowUp'].includes(e.key)){e.preventDefault();(e.key==='ArrowUp'?e.target.previousElementSibling||q:e.target.nextElementSibling)?.focus()}}
  draw()
 }
 function bindings(){
  modal('Playback assignments','<p>Choose a control to edit its assignment in Design. This pauses all decks.</p><div id="results"></div>')
  const active=d.parts.filter(p=>!!p.role)
  $('results').innerHTML=active.map((p,i)=>card('binding'+i,roles[p.role],modelName(p.src.device)+' · '+label(p),typeIcon(p.type))).join('')||hint('No controls assigned yet.')
  active.forEach((p,i)=>on('binding'+i,()=>{close();mode(false);select(p.id,true)}))
 }
 function quality(){
  const checked=devices.filter(m=>grades[m.id]?.status==='checked')
  modal('Model checks','<p>'+checked.length+' of '+devices.length+' presets passed three reference views. Target RMS below 5 pixels on renders and 10 pixels on photos. These checks measure position, not material accuracy.</p>'+searchBox('Filter models')+'<div id="results"></div>')
  function draw(){
   const list=devices.filter(m=>has(sourceLabel(m),$('query').value))
   $('results').innerHTML=list.map((m,i)=>{
    const g=grades[m.id]
    return card('grade'+i,m.name,(g?.mapped||0)+' parts · '+(g?.viewsPassed||0)+'/'+Math.max(3,g?.views?.length||0)+' views · '+(g?.status==='checked'?'Camera match':g?.status==='failed'?'Issues':'In review'),'grid',thumb(m.id))
   }).join('')
   list.forEach((m,i)=>on('grade'+i,()=>grade(m)))
  }
  $('query').oninput=draw;draw()
 }
 function grade(m){
  const g=grades[m.id]
  modal(m.name+' checks',!g?hint('Awaiting inspection'):('<p>'+g.mapped+' / '+g.controls+' mapped controls. '+g.viewsPassed+' of 3 reference checks passed.</p>'+g.views.map(v=>'<div class="notice"><div class="row between"><b>'+esc(v.name)+'</b>'+pill(v.passed?'Passed':'Review',v.passed?'':'amber')+'</div><p>'+v.points+' landmarks · '+v.rmsPx+' px RMS · '+v.limitPx+' px target'+(v.p90mm?' · p90 '+v.p90mm+' mm':'')+'</p></div>').join('')+
   hint([...(g.issues||[]),...(g.notes||[])].join(' ')||'Landmark checks passed. Materials, alignment beyond tested landmarks and production fit remain unverified.')+
   '<div class="row between">'+btn('backQuality','All models','left','link')+btn('openPreset','Load preset','grid','primary')+'</div>'))
  if(g){on('backQuality',quality);on('openPreset',()=>replaceProject(recipe(m.id)))}
 }
 function panelSummary(){
   const aux=cut.auxiliary,all=[cut,...aux,...cut.walls],holes=all.flatMap(q=>q.holes)
   const second=aux.length?' · '+aux.map(q=>q.holes.length).join(' + ')+' on raised panels':''
   return cut.holes.length+' main openings'+second+(cut.walls.length?' · '+cut.walls.flatMap(w=>w.holes).length+' on walls':'')+' · '+holes.filter(a=>a.est).length+' estimated · '+all.flatMap(q=>q.shared).length+' shared mounts'
 }
 function plateReport(){
  const plans=[cut,...cut.auxiliary,...cut.walls],svg=plans.map((plan,i)=>layoutSVG(i?plan:d,plan))
  modal('Panel study','<p>'+panelSummary()+'</p>'+hint('Blue indicates estimated geometry. Verify shaft, wiring and internal clearances before fabrication.')+
  plans.map((q,i)=>'<div class="section"><h3>'+(q.face?words(q.face)+' wall · outside view':i?'Raised panel '+i+' · '+q.angle+'°':'Main panel')+'</h3>'+
   svg[i].replace('<svg ','<svg style="display:block;width:100%;height:auto" ')+
   hint(q.holes.length+' openings · '+q.holes.filter(a=>a.est).length+' estimated · '+q.skipped.length+' omitted')+
   q.unresolved.map(a=>'<p>'+esc(a.id+' · '+a.reason)+'</p>').join('')+
   (q.shared.length?'<details><summary>'+q.shared.length+' shared mounts</summary>'+q.shared.map(a=>'<p>'+esc(a.id+' → '+a.host+' · '+a.reason)+'</p>').join('')+'</details>':'')+
   btn('savePlate'+i,'Download layout SVG','download','outlined full')+'</div>').join(''),true)
  svg.forEach((s,i)=>on('savePlate'+i,()=>download(blob(s,'image/svg+xml'),'CustomDJ-'+(plans[i].face||(i?'raised-'+i:'main'))+'.svg')))
 }
 function named(save){
   modal(save?'Save preset':'Rename design','<label>Name <input id="name" value="'+esc(title().slice(0,74)+(save?' copy':''))+'" maxlength="80" autofocus></label>'+
   (save?'<p>Saved in this browser. Use Export for a portable copy.</p>':'')+'<p id="nameHint"></p>'+btn('nameIt',save?'Save preset':'Rename','save','primary full'))
   const input=$('name');input.select()
   on('nameIt',()=>{
    const name=input.value.trim()
    if(!name)return
    if(save&&bookmarks.some(p=>p.name===name)){$('nameHint').textContent='That name is already saved. Choose a different name.';return}
    if(save){
     const list=[{...c,name},...bookmarks]
     if(!store('saved',list))return
     bookmarks=list;toast('Saved in Presets → Saved')
    }
    close();edit(z=>z.name=name)
   })
   input.onkeydown=e=>{if(e.key==='Enter'){e.preventDefault();$('nameIt').click()}}
 }
 function pricing(){
  modal('Estimated cost','<p>'+esc(cost.note)+'</p><h2>'+money(cost.low)+' – '+money(cost.high)+'</h2><dl>'+cost.lines.map(l=>'<dt>'+esc(l.label)+(l.count>1?' × '+l.count:'')+'</dt><dd>'+money(l.total)+'</dd>').join('')+'</dl>'+hint('Small-batch planning estimate based on the project cost table dated '+cost.asOf+'. No orders or payments.')+(cost.unpriced.length?'<p>Excluded parts</p><p>'+esc(cost.unpriced.join(', '))+'</p>':''))
 }
 function contact(){
  modal('Photograph mounted parts','<p>Capture the assembled design from ten directions, then frame every installed part with its neighbors. Some angles will be blocked by the case or other parts.</p><label>Close-ups per part<select id="howMany"><option value="3">Three · mounting face and two angles</option><option value="10">All ten directions</option></select></label><p id="howMuch"></p><div id="liveProof" style="display:grid;place-items:center"></div><progress hidden id="photoProgress" style="width:100%"></progress><p id="photoStatus" role="status">The ZIP stays on this Mac. Captures use the current lighting. Each part has a number and an entry in index.json.</p>'+btn('takePhotos','Capture and save ZIP','download','primary full'))
  const status=$('photoStatus'),bar=$('photoProgress'),preview=$('liveProof'),button=$('takePhotos'),mode=$('howMany')
  const active=()=>$('popup').open&&status.isConnected
  mode.onchange=()=>$('howMuch').textContent=d.parts.length+' installed parts · '+(10+d.parts.length*Number(mode.value)).toLocaleString()+' views'
  mode.onchange()
  on('takePhotos',async()=>{
   button.disabled=mode.disabled=true
   bar.hidden=false;bar.value=0
   try{
    const data=await collect({name:title(),parts:d.parts,shot:stage.photos(),all:mode.value==='10',active,
     progress(c,n,total,label){
      c.style.cssText='max-width:100%;max-height:230px;border-radius:8px'
      preview.replaceChildren(c);bar.max=total;bar.value=n
      status.textContent=n+' of '+total+' · '+label+' · Close to cancel'
     }})
    if(!active())return
    download(data,'CustomDJ-'+c.base+'-mounted.zip')
    status.textContent=bar.max+' views captured · '+(data.size/1048576).toFixed(1)+' MB. Visual review pending.'
   }catch(e){if(active())status.textContent=e.message}
   finally{button.disabled=mode.disabled=false;bar.hidden=true}
  })
 }
 function share(){
  modal('Share this design','<p>Send a playable copy of <strong>'+esc(title())+'</strong>. Open the HTML file in a desktop browser to explore the model and load music offline.</p>'+btn('offline','Save offline player · HTML','download','primary full')+
    '<p id="packing" role="status">Includes this layout, its donor models and demo tracks. Your music, MIDI settings and other designs stay here.</p>'+
    '<hr><p>Already using CustomDJ? Send the smaller design file. Open it with Export → Open a design.</p>'+btn('transfer','Save editable design · JSON','save','outlined full'))
  const design=structuredClone(c),trigger=$('offline'),msg=$('packing')
  on('transfer',()=>download(blob(JSON.stringify(design,null,2)),'CustomDJ-design.json'))
  trigger.onclick=async()=>{
    trigger.disabled=true
    try{
      const player=await sharePage(db,design,async path=>{
        const res=await fetch(path)
        if(!res.ok)throw Error('Missing asset. Refresh the builder and try again.')
        return new Uint8Array(await res.arrayBuffer())
      },(i,total)=>msg.textContent='Packing model '+i+' of '+total+'…')
      download(player,'CustomDJ-player.html')
      msg.textContent='Saved a '+(player.size/1048576).toFixed(1)+' MB player. No upload was made.'
    }catch(e){msg.textContent=e.message}finally{trigger.disabled=false}
  }
 }
 on('share',share)
 function exports(){
  modal('Export design','<p>Current design</p><div class="stack">'+btn('json','Save editable design · JSON','save')+btn('mesh','Save assembled model · GLB','stack')+btn('shot','Save image · PNG','download')+btn('exportMounted','Photograph mounted parts · ZIP','grid')+
   '<label class="file outlined">Open a design<input type="file" hidden accept=".json" id="import"></label></div><p>Panel study</p><div class="stack">'+btn('plate','Inspect layout · SVG','grid')+btn('cad','Export chassis · STEP','download')+(cut.walls.some(w=>w.holes.length)?btn('walls','Export walls · STEP','download'):'')+(cut.auxiliary.length?btn('displays','Export raised panels · STEP','download'):'')+'</div>'+hint('The STEP study covers a concept shell and main panel. '+panelSummary()+'. '+[cut,...cut.auxiliary,...cut.walls].flatMap(q=>q.skipped).length+' unresolved. Verify all dimensions before fabrication.')+
   '<p id="notice">GLB captures the current pose and demo displays. With local music loaded, it uses stock screens for privacy. Audio stays on this device.</p>')
  const name='CustomDJ-'+c.base
  on('json',()=>download(blob(JSON.stringify(c,null,2)),name+'.json'))
  on('exportMounted',contact);on('shot',()=>download(stage.picture(),name+'.png'))
  on('plate',plateReport)
  const status=$('notice')
  async function task(button,fn,ext){
   const b=$(button),html=b.innerHTML
   b.disabled=true;b.textContent='Building '+ext.toUpperCase()+'…'
   try{const data=await fn();download(data,name+(button==='displays'?'-displays':button==='walls'?'-walls':'')+'.'+ext);status.textContent='Exported '+Math.ceil(data.size/1024)+' KB.'}catch(e){status.textContent=e.message}finally{b.disabled=false;b.innerHTML=html}
  }
  on('mesh',()=>task('mesh',()=>stage.export(),'glb'))
  for(const key of ['cad','displays','walls'])if($(key))on(key,()=>task(key,async()=>{
    const res=await fetch(key==='cad'?'api/step':key==='walls'?'api/wall-step':'api/display-step',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(c)})
    if(!res.ok)throw Error(res.status===501||res.status===404?'Launch Open Builder V3.command to enable local CAD export.':(await res.text()).slice(0,240))
    return res.blob()
  },'step'))
  $('import').onchange=async e=>{
   const f=e.target.files[0]
   if(!f)return
   try{
    if(f.size>1048576)throw Error('This file is too large.')
    const raw=JSON.parse(await f.text())
    if(raw?.schema===1)return originalPreview(previewLegacy(db,raw),exports)
    const next=validate(db,raw)
    await replaceProject(next)
   }catch{status.textContent='Choose a valid V3 or original CustomDJ design file.'}
  }
 }
 on('buildTab',()=>activateTab('build'));on('partsTab',()=>activateTab('parts'));on('checkTab',()=>activateTab('check'))
 on('design',()=>mode(false));on('play',()=>mode(true));on('mapping',bindings)
 on('save',()=>named(true));on('export',exports);on('price',pricing);on('title',()=>named(false))
 on('undo',()=>history(past,future));on('redo',()=>history(future,past))
 on('explode',()=>{setMoving(false);stage.explode()})
 on('move',()=>{setMoving(!moving);render()});on('inspect',()=>stage.focus(selected))
 on('jump',find)
 on('expand',()=>{const v=document.body.classList.toggle('focus');$('expand').title=v?'Show editor':'Focus view';$('expand').innerHTML=icon(v?'close':'expand')})
 for(const el of $('views').children)el.onclick=()=>{if(el.dataset.view!=='top')setMoving(false);nav.fit(el.dataset.view)}
 on('returnView',()=>nav.back());on('fit',()=>{setMoving(false);nav.fit();select(null)})
 on('plus',()=>nav.zoom(1.27));on('minus',()=>nav.zoom(1/1.27))
 window.addEventListener('keydown',e=>{
  if(!d||loading||document.querySelector('dialog[open]')||/INPUT|SELECT|TEXTAREA/.test(e.target.tagName))return
  if((e.metaKey||e.ctrlKey)&&e.key.toLowerCase()==='z'){e.preventDefault();$(e.shiftKey?'redo':'undo').click()}
  if(e.key==='Escape'){
   if(nav.detail)nav.back()
   else if(moving){setMoving(false);render()}
   else if(selected)select(null)
   else if(document.body.classList.contains('focus'))$('expand').click()
   else nav.fit()
  }
  if(e.key===' '&&playing&&e.target===document.body){e.preventDefault();$('stopall').click()}
 })
 const club=()=>compose(db,[{device:'cdj-3000',section:'Whole panel',side:'L'},{device:'djm-s11',section:'Whole panel',side:''},{device:'cdj-3000',section:'Whole panel',side:'R'}])
 async function launch(first){
   const [path,key,focusKey]=location.hash.slice(1).split('/')
   let config=first?cache('current',recipe()):c
   if(['preset','adapt','locate','finish'].includes(path)&&available(key))config=recipe(key)
   if(path==='built'&&available(key))config=reshell(db,recipe(key)).next
   if(path==='finish'&&device(key)?.refined)config.look={...defaults,refined:true}
   if(path==='club')config=club()
   if(path==='rig')config=await read('examples/rig-io.json')
   if(['split-decks','motor-four',...editions.map(a=>a[0])].includes(path))config=await read('examples/'+path+'.json')
   if(path==='blank'||path==='pick')config=recipe('custom')
   if(!await apply(config,{reset:true,save:!first&&path!=='built',history:!first,pick:null}))await apply(recipe(),{reset:true,history:false,save:false})
   if(path==='studies')presets('Studies')
   if(path==='study')await study(key)
   if(path==='share')share()
   if(path==='library')presets()
   if(path==='original')presets('Original')
   if(path==='parts')browse()
   if(path==='pick'){
    const start=available(key)?device(key).parts.find(p=>encodeURIComponent(p.id)===focusKey):null
    browse(null,available(key)?key:'ddj-flx4',start?.face||'top',true,start)
   }
   if(path==='quality')quality()
   if(path==='advice')advice.open()
   if(path==='combine')sections()
   if(path==='modules')sectionEditor()
   if(path==='panel')plan()
   if(path==='adapt'&&available(key))adapt()
   if(['locate','built'].includes(path)&&available(key)){
     const p=d.parts.find(p=>encodeURIComponent(path==='built'?p.src.id:p.id)===focusKey)
     if(p)select(p.id,true)
   }
   if(path==='part'&&d.parts.some(p=>p.id===key))select(key,true)
   if(path==='view'&&$(key+'Snap')?.dataset.view)$(key+'Snap').click()
 }
 window.addEventListener('hashchange',()=>launch(false))
 await launch(true)
}
run().catch(e=>{$('busy').hidden=true;fail(e)})
