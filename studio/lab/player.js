// Standalone local performance view. The recipient can also take the editable recipe.
import {embedded} from './handoff.js'
import {createStage} from './stage.js'
import {compile,indexCatalog,validate,roles,round} from './project.js'
import {DeckEngine} from '../web/audio.js'
import {decks} from '../web/decks.js'
import {$,icon,on,press} from './icons.js'
async function run(){
 const manifest=JSON.parse(new TextDecoder().decode(embedded('handoff')))
 const db=indexCatalog(manifest),c=validate(db,manifest.design),d=compile(db,c)
 db.modelBytes=path=>embedded('donor'+manifest.paths.indexOf(path))
 await document.fonts.load('600 16px "Barlow Condensed"')
 const engine=new DeckEngine(4)
 document.querySelectorAll('[data-i]').forEach(el=>el.outerHTML=icon(el.dataset.i))
 document.querySelectorAll('[data-close]').forEach(el=>el.onclick=()=>el.closest('dialog').close())
 document.querySelector('.brand').removeAttribute('href')
 for(const id of ['designPanel','move','explode','undo','redo','price','share','save','midi','inspect'])$(id).hidden=true
 document.querySelector('.line').hidden=true
 $('title').removeAttribute('title')
 $('title').disabled=true
 $('title').style.opacity=1
 $('title').querySelector('svg')?.remove()
 $('playPanel').hidden=false
 $('playPanel').querySelector('p.muted').textContent='Load music from this device or use the demo tracks. Choose Explore to inspect a part without playing it.'
 $('export').innerHTML=icon('download')+'<span>Save design</span>'
 $('export').setAttribute('aria-label','Save editable design')
 $('design').textContent='Explore'
 $('mapping').textContent='Find a control'
 $('manual').querySelectorAll('p')[1].textContent='Option-click to focus a control. Choose Play to use it or Explore to navigate.'
 document.title=(c.name||d.name)+' · CustomDJ'
 let timer
 function toast(t,ms=3200){
  const el=$('status')
  el.hidden=false;el.textContent=t;clearTimeout(timer);timer=setTimeout(()=>el.hidden=true,ms)
 }
 const update=decks(engine,()=>stage.changed(),toast)
 const stage=createStage(db,engine,{update,toast,select,move:()=>{},drag:()=>{}})
 const nav=stage.nav
 function select(id,focus){
   const p=d.parts.find(q=>q.id===id)
   stage.select(p?.id||null)
   if(p&&focus)stage.focus(id)
   $('eyebrow').textContent=p?(db.devices.get(p.src.device)?.name||'Part'):'CustomDJ · Shared design'
   $('title').querySelector('h1').textContent=p?(p.caption||p.src.label||p.src.id.split('.').at(-1).replaceAll('_',' ')):d.title
   $('summary').textContent=p?roles[p.role]:round(d.width)+' × '+round(d.depth)+' mm · '+d.parts.length+' parts'
 }
 function explore(v){
   if(nav.locked!==v)$('navlock').click()
   press('play',!v);press('design',v)
   if(!v)select(null)
 }
 on('design',()=>explore(true));on('play',()=>{engine._activate();explore(false)})
 $('navlock').addEventListener('click',()=>{press('play',!nav.locked);press('design',nav.locked)})
 on('export',()=>{
   const a=document.createElement('a')
   a.download='CustomDJ-design.json';a.href=URL.createObjectURL(new Blob([JSON.stringify(c,null,2)],{type:'application/json'}))
   a.click();setTimeout(()=>URL.revokeObjectURL(a.href),60000)
   toast('In the full builder, choose Export → Open a design and select this JSON file.',6500)
 })
 for(const el of $('views').children)el.onclick=()=>nav.fit(el.dataset.view)
 on('returnView',()=>nav.back());on('fit',()=>{nav.fit();select(null)})
 on('plus',()=>nav.zoom(1.27));on('minus',()=>nav.zoom(1/1.27))
 on('expand',()=>document.body.classList.toggle('focus'))
 on('mapping',()=>$('jump').click())
 on('jump',()=>{
   const box=$('popup'),host=$('content'),q=document.createElement('input'),list=document.createElement('div')
   box.querySelector('h2').textContent='Find a control'
   q.type='search';q.placeholder='Search controls';q.setAttribute('aria-label',q.placeholder);list.id='results'
   host.replaceChildren(q,list)
   q.oninput=()=>{
     list.replaceChildren()
     for(const p of d.parts){
       const name=[p.caption||p.src.name||p.src.id,roles[p.role]].join(' · ')
       if(!name.toLowerCase().includes(q.value.toLowerCase()))continue
       const b=document.createElement('button');b.className='card';b.textContent=name
       b.onclick=()=>{box.close();explore(true);select(p.id,true)}
       list.append(b)
     }
   }
   q.oninput();box.showModal();q.focus()
 })
 document.querySelectorAll('[data-layer]').forEach(el=>el.onclick=()=>{
   const dest=el.dataset.layer;engine.press('bank.'+('LC'.includes(dest)?'L':'R')+'.'+dest);stage.changed()
 })
 window.addEventListener('keydown',e=>{
   if(e.key==='Escape'&&!document.querySelector('dialog[open]')){if(nav.detail)nav.back();else nav.fit();select(null)}
 })
 engine.banks.linkMixer=!d.parts.some(p=>/^mixer\.(?:ch|fader_ch)[34]/.test(p.role))
 engine.monitorLayout(d.parts);engine.mechanicsLayout(d.parts)
 await stage.load(d,true)
 stage.mode(true);explore(false);select(null)
 for(const el of document.querySelectorAll('[inert]'))el.inert=false
}
run().catch(e=>{$('busy').hidden=false;$('busy').textContent='Could not open the 3D player. '+e.message})
