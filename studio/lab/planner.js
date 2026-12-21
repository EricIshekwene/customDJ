import {caseMin,recipe,box,compile,round,editPart,addPart,removePart,validate,paints,words} from './project.js'
import {shift,remap,groupsIn} from './modules.js'
import {footprint,checkLayout} from '../catalog/fit.js'
import {openings} from './plate.js'
import {$,esc,on} from './icons.js'

export function capture(name,items){
 if(!items.length||!name.trim())throw Error('Choose controls and give the section a name.')
 const c=recipe('custom',name.trim().slice(0,60)),b=box(items)
 c.size=[Math.max(180,Math.ceil(b.w+12)),Math.max(caseMin[1],Math.ceil(b.d+12)),70]
 for(const p of items){
  if(p.face!=='top')throw Error('Choose controls on the top panel.')
  const id=addPart(c,p.src,p.x-b.x+6,p.y-b.y+6,p.role,'s0',c.name)
  if(p.paint!=='Original'||p.caption)editPart(c,id,{paint:p.paint,caption:p.caption})
 }
 return c
}
export function transform(c,items,op,v){
 const copy=structuredClone(c)
 if(!items.length)return copy
 if(op==='move'){
   const [dx,dy]=v
   if(!Number.isFinite(dx+dy))throw Error('Enter the distance in millimetres.')
   // An entire module retains its tilted datum. Independent edits use
   // corrected coordinates rather than moving their neighbors.
   const ids=new Set(items.map(p=>p.id))
   const complete=new Set(items.filter(p=>p.group).map(p=>p.group))
   for(const p of c.extra)if(!ids.has(p.uid))complete.delete(p.group)
   shift(copy,items.filter(p=>complete.has(p.group)),dx,dy)
   for(const p of items)if(!complete.has(p.group))editPart(copy,p.id,{x:round(p.x+dx),y:round(p.y+dy)})
 }else if(op==='row'||op==='column'||op==='spaceX'||op==='spaceY'){
   const axis=op==='row'||op==='spaceY'?'y':'x'
   const sorted=[...items].sort((a,b)=>a[axis]-b[axis])
   const lo=sorted[0][axis],hi=sorted.at(-1)[axis]
   sorted.forEach((p,i)=>{
    const x=round(op.startsWith('space')?lo+(hi-lo)*i/Math.max(1,items.length-1):(hi+lo)/2)
    if(Math.abs(x-p[axis])>.001)editPart(copy,p.id,{[axis]:x})
   })
 }else for(const p of items){
  if(op==='delete')removePart(copy,p)
  if(op==='paint')editPart(copy,p.id,{paint:v==='Original'?undefined:v})
  if(op==='deck')editPart(copy,p.id,{role:remap(p.role,v)})
 }
 return copy
}
export function assess(db,c,old){
 const d=compile(db,validate(db,c)),fit=checkLayout(d)
 const error=fit.issues.find(a=>a.severity==='error')
 if(error)return {d,error:error.message,ids:error.ids}
 const skipped=d=>{const cut=openings(d);return new Set([cut,...cut.auxiliary].flatMap(q=>q.skipped))}
 const prev=skipped(old),added=[...skipped(d)].filter(a=>!prev.has(a))
 return added.length?{d,error:'No clear opening for '+added[0]+'.',ids:added}:{d}
}
export function planner({db,c,selected,modal,close,apply,store,cache,toast}){
 const orig=compile(db,c),sel=new Set(),undo=[],redo=[]
 let current=c,d=orig,drag=null
 const top=()=>d.parts.filter(p=>p.face==='top')
 if(top().some(p=>p.id===selected))sel.add(selected)
 const left=Math.min(0,...top().map(p=>p.x-p.w/2))-14
 const rear=Math.min(0,...top().map(p=>p.y-p.d/2))-14
 const width=Math.max(d.width,...top().map(p=>p.x+p.w/2))-left+14
 const depth=Math.max(d.depth,...top().map(p=>p.y+p.d/2))-rear+14
 const button=(id,v,cls='outlined')=>'<button class="'+cls+'" id="pl'+id+'">'+esc(v)+'</button>'
 const option=(k,v)=>'<option value="'+esc(k)+'">'+esc(v)+'</option>'
 modal('Panel editor','<div id="planner"><div class="barrow">'+button('All','Select all')+button('None','Clear')+'<select id="plSet" aria-label="Select controls"></select><span class="stretch"></span>'+button('Undo','Undo')+button('Redo','Redo')+'</div>'+
 '<div class="plStage"><svg role="group" tabindex="0" aria-label="Top panel in millimetres" viewBox="'+[left,rear,width,depth].join(' ')+'" id="plSvg"><defs><pattern id="plGrid" width="10" height="10" patternUnits="userSpaceOnUse"><circle cx="0.8" cy="0.8" r="0.66" fill="#c7d0e0"/></pattern></defs><rect width="'+d.width+'" height="'+d.depth+'" rx="5" stroke="#99a6be" fill="#fff"/><rect width="'+d.width+'" height="'+d.depth+'" fill="url(#plGrid)"/><g id="plShapes"></g><rect id="plRect" visibility="hidden" stroke="#265fff" fill="#265fff21"/></svg></div>'+
 '<div role="status" id="plState"></div><div class="barrow"><label>Snap<select id="plSnap">'+[1,.1,2,5,10].map(k=>option(k,k+' mm')).join('')+'</select></label><label>Right<input type="number" id="plX" step=".1" value="0"></label><label>Forward<input type="number" id="plY" step=".1" value="0"></label>'+button('Move','Move')+'</div>'+
 '<div class="barrow">'+button('Row','Align row')+button('Col','Align column')+button('SpaceX','Space across')+button('SpaceY','Space down')+'</div>'+
 '<div class="barrow"><select aria-label="Color selected parts" id="plPaint">'+option('','Part color')+Object.keys(paints).map(k=>option(k,k)).join('')+'</select><select aria-label="Route selection" id="plDeck">'+option('','Route to deck')+['L','R','C','D'].map((k,i)=>option(k,'Deck '+'ABCD'[i])).join('')+'</select>'+button('Remove','Remove','danger')+'</div>'+
 '<div class="barrow"><input id="plName" aria-label="Section name" placeholder="Name a reusable section" maxlength="60">'+button('Save','Save section')+'<span class="stretch"></span>'+button('Apply','Apply to 3D','primary')+'</div>'+
 '<p>Drag across controls to select them. Drag the selection or use arrow keys to move it. Shift adds to the selection. A dot marks every 10 mm. Saved sections stay in this browser under Add section.</p></div>',true)
 const svg=$('plSvg')
 const list=()=>top().filter(p=>sel.has(p.id))
 const message=(m,error=false)=>{$('plState').textContent=m;$('plState').className=error?'invalid':''}
 function render(show=d,issue=null){
  const a=show.parts.filter(p=>sel.has(p.id)&&p.face==='top'),b=a.length&&box(a)
  $('plShapes').innerHTML=show.parts.filter(p=>p.face==='top').sort((a,b)=>b.w*b.d-a.w*a.d).map(p=>{
    const f=footprint(p),hit=sel.has(p.id)
    const fill=issue?.ids?.includes(p.id)?'#cc433c':hit?'#2854dd':paints[p.paint]||(/display|jog|platter/.test(p.type)?'#33465e':'#8191a8')
    const name=p.caption||p.name||p.id
    return '<g data-key="'+esc(p.id)+'"><title>'+esc(name)+' · '+round(p.x)+', '+round(p.y)+' mm</title><rect x="'+(p.x-f.w/2)+'" y="'+(p.y-f.d/2)+'" width="'+f.w+'" height="'+f.d+'" rx="'+(f.r||1.15)+'" fill="'+fill+'" stroke="'+(hit?'#12399e':'#465a75')+'" stroke-width="'+(hit?1.6:.45)+'"/>'+(p.axis?'<rect x="'+(p.x-p.w/2)+'" y="'+(p.y-p.d/2)+'" width="'+p.w+'" height="'+p.d+'" fill="#ffffff90" rx="1.25"/>':/jog|platter/.test(p.type)?'<circle cx="'+p.x+'" cy="'+p.y+'" r="'+p.w*.16+'" fill="#ffffff36"/>':'')+'</g>'
  }).join('')
  message(issue?.error||(a.length?(a.length===1?(a[0].caption||a[0].name||a[0].id):a.length+' selected')+' · '+round(b.w)+' × '+round(b.d)+' mm · Left '+round(b.x)+' · Rear '+round(b.y):top().length+' parts · Click or drag to select'),!!issue?.error)
  for(const [key,n] of Object.entries({Move:1,Paint:1,Deck:1,Save:1,Remove:1,Row:2,Col:2,SpaceX:3,SpaceY:3}))$('pl'+key).disabled=a.length<n
  $('plUndo').disabled=!undo.length;$('plRedo').disabled=!redo.length
  $('plApply').disabled=current===c
 }
 function sets(){
  const options=new Map()
  for(const p of top()){
    for(const key of [p.groupName?'Section · '+p.groupName+' ('+p.group+')':'',p.section?'Area · '+words(p.section):'','Type · '+words(p.type)]){
      if(!key)continue
      if(!options.has(key))options.set(key,[])
      options.get(key).push(p.id)
    }
  }
  const rows=[...options].sort(([a],[b])=>a.localeCompare(b))
  $('plSet').innerHTML=option('','Select by group or type')+rows.map(([k,v],i)=>option(i,k+' · '+v.length)).join('')
  $('plSet').onchange=e=>{if(!e.target.value)return;sel.clear();rows[+e.target.value][1].forEach(id=>sel.add(id));e.target.value='';render()}
 }
 function action(op,v){
  if(!list().length)return
  try{
    const next=transform(current,list(),op,v),test=assess(db,next,d)
    if(test.error){render();message(test.error,true);return}
    undo.push(current);if(undo.length>60)undo.shift();redo.length=0
    current=next;d=test.d
    if(op==='delete')sel.clear()
    sets();render()
  }catch(e){render();message(e.message,true)}
 }
 function history(a,b){
   if(!a.length)return
   b.push(current);current=a.pop();d=compile(db,current);sets();render()
 }
 const coord=e=>new DOMPoint(e.clientX,e.clientY).matrixTransform(svg.getScreenCTM().inverse())
 const snap=v=>round(Math.round(v/Number($('plSnap').value))*Number($('plSnap').value))
 svg.onpointerdown=e=>{
  if(e.button!==0||drag)return
  svg.focus({preventScroll:true})
  svg.setPointerCapture(e.pointerId)
  const id=e.target.closest('[data-key]')?.dataset.key
  drag={id,start:coord(e),at:[e.clientX,e.clientY],before:new Set(sel),plus:e.shiftKey||e.metaKey}
  if(id&&!sel.has(id)){if(!drag.plus)sel.clear();sel.add(id)}
  render()
 }
 svg.onpointermove=e=>{
   if(!drag)return
   if(!drag.moving&&Math.hypot(e.clientX-drag.at[0],e.clientY-drag.at[1])<3)return
   drag.moving=true
   const pos=coord(e),x=drag.start.x,y=drag.start.y
   if(drag.id){
     drag.delta=[snap(pos.x-x),snap(pos.y-y)]
     const preview=compile(db,transform(current,list(),'move',drag.delta))
     const error=checkLayout(preview).issues.find(i=>i.severity==='error')
     render(preview,error)
   }else{
     const rect=$('plRect')
     const bounds={x:Math.min(x,pos.x),y:Math.min(y,pos.y),width:Math.abs(pos.x-x),height:Math.abs(pos.y-y)}
     for(const [k,v] of Object.entries(bounds))rect.setAttribute(k,v)
     rect.setAttribute('visibility','visible')
     sel.clear()
     if(drag.plus)drag.before.forEach(id=>sel.add(id))
     for(const p of top())if(p.x>=bounds.x&&p.x<=bounds.x+bounds.width&&p.y>=bounds.y&&p.y<=bounds.y+bounds.height)sel.add(p.id)
     render()
   }
 }
 svg.onpointerup=e=>{
   if(!drag)return
   const {delta,moving,id,plus,before}=drag
   drag=null;$('plRect').setAttribute('visibility','hidden')
   if(delta&&delta.some(Boolean)){action('move',delta);return}
   if(!moving){
     if(!plus)sel.clear()
     if(id){if(plus&&before.has(id))sel.delete(id);else sel.add(id)}
   }
   render()
 }
 svg.onlostpointercapture=svg.onpointercancel=()=>{if(!drag)return;sel.clear();drag.before.forEach(id=>sel.add(id));drag=null;$('plRect').setAttribute('visibility','hidden');render()}
 svg.onkeydown=e=>{
  const delta=({ArrowUp:[0,-1],ArrowDown:[0,1],ArrowLeft:[-1,0],ArrowRight:[1,0]})[e.key]
  if(!delta)return
  e.preventDefault()
  action('move',delta.map(x=>x*Number($('plSnap').value)*(e.shiftKey?10:1)))
 }
 on('plUndo',()=>history(undo,redo));on('plRedo',()=>history(redo,undo))
 on('plAll',()=>{for(const p of top())sel.add(p.id);render()})
 on('plNone',()=>{sel.clear();render()})
 on('plMove',()=>action('move',[$('plX').valueAsNumber,$('plY').valueAsNumber]))
 for(const [id,op] of Object.entries({Row:'row',Col:'column',SpaceX:'spaceX',SpaceY:'spaceY',Remove:'delete'}))on('pl'+id,()=>action(op))
 for(const id of ['Paint','Deck'])$('pl'+id).onchange=e=>{if(e.target.value)action(id.toLowerCase(),e.target.value);e.target.value=''}
 on('plSave',()=>{
  try{
   const entry=validate(db,capture($('plName').value,list()))
   const saved=cache('sections',[])
   if(saved.some(x=>x.name===entry.name))throw Error('That section name is already saved. Choose a new one.')
   if(store('sections',[entry,...saved]))message('Saved “'+entry.name+'” · '+entry.extra.length+' parts')
  }catch(e){message(e.message,true)}
 })
 on('plApply',async()=>{
  if(await apply(current,{pick:list().length===1?list()[0].id:null})){close();toast('Panel updated · Undo returns to the previous design')}
 })
 sets();render()
}
