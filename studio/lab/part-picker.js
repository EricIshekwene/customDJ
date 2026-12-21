// Runs store [exclusive pixel end, owner] in row-major camera order.
// Zero is the body or background. The matching GLB supplies all other IDs.
export function ownerAt(runs,offset){
 if(!Number.isInteger(offset)||offset<0||offset>=runs[runs.length-2])return 0
 let a=0,b=runs.length/2
 while(a<b){
  const i=(a+b)>>>1
  if(offset<runs[2*i])b=i
  else a=i+1
 }
 return runs[2*a+1]
}
export function validateMap(runs,pixels,count){
 let previous=0
 if(!runs.length||runs.length%2)return false
 for(let i=0;i<runs.length;i+=2){
  if(runs[i]<=previous||runs[i+1]>count)return false
  previous=runs[i]
 }
 return previous===pixels
}
// Only the visible pixels belong to this part. A bounding box of the
// entire mesh could point at a neighbouring switch or under the panel.
export function visibleBox(runs,width,owner){
 if(!(owner>0))return null
 let left=width,top=Infinity,right=0,bottom=0,pixels=0
 for(let i=0;i<runs.length;i+=2){
  if(runs[i+1]!==owner)continue
  const start=i?runs[i-2]:0,end=runs[i]-1
  const a=Math.floor(start/width),b=Math.floor(end/width)
  top=Math.min(top,a);bottom=Math.max(bottom,b+1)
  left=Math.min(left,a===b?start%width:0)
  right=Math.max(right,a===b?end%width+1:width)
  pixels+=end+1-start
 }
 return pixels?{left,top,right,bottom,pixels}:null
}
export function preferredAngle(areas,face){
 const best=Object.keys(areas).reduce((best,name)=>areas[name]>areas[best]?name:best,face)
 // Keep the part's natural face if the control is clearly exposed.
 return areas[face]>=Math.max(5,areas[best]*.35)?face:best
}
const names={top:'Top',front:'Front',rear:'Rear',left:'Left',right:'Right',
 'front-left':'Front left','front-right':'Front right','rear-left':'Rear left','rear-right':'Rear right'}
export function partPicker({root,devices,initial,startPart,view,modelName,check,accept,back,action,hash,pins}){
 const $=s=>root.querySelector(s)
 root.innerHTML=`<div class="row mapBar"><button class="outlined" id="backList">← List</button>
 <select aria-label="Source model" id="pickSource"></select>
 <select aria-label="Camera" id="pickAngle"></select></div>
 <div class="mapStage"><canvas aria-label="Pick a mounted control" id="mapView"></canvas>
 <div class="mapZoom"><button id="mapFocus" disabled>Focus part</button><button aria-label="Zoom out" id="mapMinus">−</button><button id="mapFit">Fit</button><button aria-label="Zoom in" id="mapPlus">+</button></div></div>
 <div class="mapActions"><div><strong id="pointName"></strong><p id="pointDetail"></p></div><button class="outlined" id="mapPin" disabled>Save part</button><button id="take" class="primary" disabled></button></div>
 <div class="row mapBar"><select id="mapPins" aria-label="Saved parts"></select><select id="mapPart" aria-label="Mounted control"></select><a target="_blank" rel="noopener" id="mapInspect">Inspect angles ↗</a></div>`
 const area=$('#mapView'),ctx=area.getContext('2d'),box=$('.mapStage')
 const source=$('#pickSource'),angle=$('#pickAngle'),list=$('#mapPart'),take=$('#take')
 const pin=$('#mapPin'),saved=$('#mapPins'),focus=$('#mapFocus')
 let preferred=[],framed=false
 function populate(){
  const choices=pins.get().filter(p=>devices.some(d=>d.id===p.device))
  saved.replaceChildren(new Option('Saved parts ('+choices.length+')',''),...choices.map(p=>new Option(devices.find(d=>d.id===p.device).name+' · '+p.name+' · '+p.id,p.device+'/'+p.id)))
  saved.hidden=!choices.length
 }
 populate()
 const title=$('#pointName'),detail=$('#pointDetail'),inspect=$('#mapInspect')
 for(const d of devices)source.add(new Option(modelName(d),d.id))
 for(const [id,name] of Object.entries(names))angle.add(new Option(name,id))
 source.value=initial;angle.value=view
 take.textContent=action
 let sequence=0,current,points,selected=startPart,over,photo,runs,map,zoom=1,cx=0,cy=0,drag=null,scale,x0,y0
 const clamp=(n,lo,hi)=>Math.min(hi,Math.max(lo,n))
 function paint(){
  if(!photo)return
  const w=area.width,h=area.height
  scale=zoom*Math.min(w/map.width,h/map.height)
  const width=map.width*scale,height=map.height*scale
  if(framed){
   // Anchor the selected part, even at an outer corner. Keep its position
   // stable through dialog resizes and the first layout of a saved design.
   x0=w/2-cx*scale;y0=h/2-cy*scale
  }else{
   x0=width<w?(w-width)/2:clamp(w/2-cx*scale,w-width,0)
   y0=height<h?(h-height)/2:clamp(h/2-cy*scale,h-height,0)
   cx=(w/2-x0)/scale;cy=(h/2-y0)/scale
  }
  ctx.clearRect(0,0,w,h)
  ctx.drawImage(photo,x0,y0,width,height)
  if(!(over||selected))return
  ctx.save();ctx.translate(x0,y0);ctx.scale(scale,scale)
  for(const [which,fill] of [[over===selected?null:over,'#7ad7ff80'],[selected,zoom>1.5?'#1b8cff12':'#1b8cff80']]){
   if(!which)continue
   ctx.fillStyle=fill
   const want=points.indexOf(which)
   for(let i=0;i<runs.length;i+=2){
    if(runs[i+1]!==want)continue
    let p=i?runs[i-2]:0
    while(p<runs[i]){
      const x=p%map.width,n=Math.min(runs[i]-p,map.width-x)
      ctx.fillRect(x,Math.floor(p/map.width),n,1);p+=n
    }
   }
  }
  ctx.restore()
  if(selected&&zoom>1.5){
   const b=visibleBox(runs,map.width,points.indexOf(selected))
   if(!b)return
   const l=b.left*scale+x0-10,r=b.right*scale+x0+10,t=b.top*scale+y0-10,bm=b.bottom*scale+y0+10
   const size=Math.min(28,(r-l)/3,(bm-t)/3)
   ctx.save();ctx.beginPath()
   for(const [x,dx] of [[l,size],[r,-size]])for(const [y,dy] of [[t,size],[bm,-size]]){
    ctx.moveTo(x+dx,y);ctx.lineTo(x,y);ctx.lineTo(x,y+dy)
   }
   ctx.strokeStyle='#ffffff';ctx.lineWidth=7;ctx.stroke()
   ctx.strokeStyle='#1168d6';ctx.lineWidth=4;ctx.stroke();ctx.restore()
  }
 }
 const resize=()=>{area.width=Math.round(box.clientWidth*2);area.height=Math.round(box.clientHeight*2);paint()}
 const observer=new ResizeObserver(resize);observer.observe(box)
 const popup=root.closest('dialog')
 popup?.addEventListener('close',()=>observer.disconnect(),{once:true})
 $('#backList').onclick=()=>{observer.disconnect();back(source.value)}
 function update(){
  const p=selected||over
  list.value=selected?.id||''
  focus.disabled=pin.disabled=!selected
  pin.textContent=pins.has(selected)?'Unsave part':'Save part'
  saved.value=pins.has(selected)?selected.device+'/'+selected.id:''
  take.disabled=true
  inspect.href='inspect.html#'+current.id+(p?'/'+encodeURIComponent(p.id):'')
  if(!p){
   title.textContent='Pick a control on the model'
   detail.textContent='Click to select. Double-click a part to focus. Pinch to zoom or drag to pan.'
  }else{
   const reason=selected?check(p):''
   title.textContent=p.name+' · '+p.w+' × '+p.d+' mm'
   detail.textContent=reason||p.face+' · '+p.id+(p.travel?' · '+p.travel+' mm travel':'')
   take.disabled=!selected||!!reason
  }
  paint()
 }
 function fit(){
  if(!photo)return
  framed=false;zoom=1;cx=map.width/2;cy=map.height/2;resize()
 }
 function frame(allowSwitch=true){
  if(!photo||!selected)return
  const i=points.indexOf(selected),best=preferred[i-1]||selected.face
  const b=visibleBox(runs,map.width,i)
  if(allowSwitch&&(!b||b.pixels<5)&&angle.value!==best){
   angle.value=best
   return load(true,true)
  }
  if(!b)return
  const w=area.width,h=area.height
  framed=true;cx=(b.left+b.right)/2;cy=(b.top+b.bottom)/2
  zoom=clamp(.42*Math.min(w/(b.right-b.left),h/(b.bottom-b.top))/Math.min(w/map.width,h/map.height),1,8)
  paint()
 }
 focus.onclick=()=>frame()
 async function load(same=false,closeUp=false){
  const seq=++sequence,id=source.value
  current=devices.find(d=>d.id===id)
  if(!same)selected=null
  if(drag&&area.hasPointerCapture(drag.id))area.releasePointerCapture(drag.id)
  drag=over=photo=null
  ctx.clearRect(0,0,area.width,area.height)
  title.textContent='Opening '+current.name+'…';detail.textContent=''
  focus.disabled=pin.disabled=list.disabled=take.disabled=true;inspect.href='inspect.html#'+id
  try{
   const base='maps/'+id+'/'
   const index=await fetch(base+'index.json',{cache:'no-store'}).then(r=>r.json())
   if(seq!==sequence)return
   if(index.model!==hash(id)||index.ids.length!==current.parts.length||index.ids.some((k,i)=>k!==current.parts[i].id))throw Error('Source changed')
   preferred=index.preferred||[]
   if(closeUp&&selected&&source.value===selected.device&&angle.value===selected.face)
    angle.value=preferred[index.ids.indexOf(selected.id)]||selected.face
   const cam=index.views[angle.value],pic=new Image()
   pic.src=cam.image+'?v='+index.model
   const [data]=await Promise.all([fetch(base+cam.map).then(r=>r.json()),pic.decode()])
   if(seq!==sequence||!area.isConnected)return
   const code=new Uint32Array(data)
   if(pic.naturalWidth!==cam.width||pic.naturalHeight!==cam.height||!validateMap(code,cam.width*cam.height,index.ids.length))throw Error('Invalid map')
   points=[null,...current.parts]
   list.replaceChildren(new Option('Choose by name…',''),...current.parts.map(p=>new Option(p.name+' · '+p.id,p.id)))
   list.disabled=false
   runs=code;photo=pic;map=cam
   fit();update()
   if(closeUp)frame(false)
  }catch(e){
   if(seq!==sequence)return
   title.textContent='Camera unavailable'
   detail.textContent='Try another camera or return to List to choose a control.'
  }
 }
 function coordinates(e){
  const rect=area.getBoundingClientRect()
  return [(e.clientX-rect.left)*area.width/rect.width,(e.clientY-rect.top)*area.height/rect.height]
 }
 function hit(e){
  const [u,v]=coordinates(e),x=Math.floor((u-x0)/scale),y=Math.floor((v-y0)/scale)
  if(x<0||x>=map.width||y<0||y>=map.height)return null
  return points[ownerAt(runs,y*map.width+x)]
 }
 function magnify(f,u=area.width/2,v=area.height/2){
  if(!photo)return
  framed=false
  const value=clamp(zoom*f,1,8)
  cx+=(u-area.width/2)*(1-zoom/value)/scale
  cy+=(v-area.height/2)*(1-zoom/value)/scale
  zoom=value;paint()
 }
 area.onwheel=e=>{
  if(!photo||!e.ctrlKey&&!e.metaKey&&zoom===1)return
  e.preventDefault()
  if(e.ctrlKey||e.metaKey)magnify(Math.exp(-e.deltaY*.018),...coordinates(e))
  else{framed=false;cx+=2*e.deltaX/scale;cy+=2*e.deltaY/scale;paint()}
 }
 area.onpointerdown=e=>{
  if(!photo||e.button!==0)return
  area.setPointerCapture(e.pointerId)
  const [x,y]=coordinates(e);drag={x,y,cx,cy,id:e.pointerId}
 }
 area.onpointermove=e=>{
  if(!photo)return
  if(drag){
   if(drag.id!==e.pointerId)return
   const [x,y]=coordinates(e)
   if(Math.hypot(x-drag.x,y-drag.y)>8)drag.moved=true
   if(drag.moved){framed=false;cx=drag.cx+(drag.x-x)/scale;cy=drag.cy+(drag.y-y)/scale;paint()}
  }else{
   const p=hit(e)
   if(p!==over){over=p;update()}
  }
 }
 area.onpointerup=e=>{
  if(!drag||drag.id!==e.pointerId)return
  if(!drag.moved){selected=hit(e);over=null;update()}
  drag=null
 }
 area.ondblclick=()=>{if(selected)frame();else fit()}
 area.onpointercancel=()=>{drag=null}
 area.onpointerleave=()=>{if(over){over=null;update()}}
 $('#mapPlus').onclick=()=>magnify(1.65)
 $('#mapMinus').onclick=()=>magnify(1/1.65)
 $('#mapFit').onclick=fit
 pin.onclick=()=>{if(selected&&pins.toggle(selected)){populate();update()}}
 saved.onchange=()=>{
  const p=pins.get().find(q=>q.device+'/'+q.id===saved.value)
  if(!p)return
  source.value=p.device;angle.value=p.face;selected=p;load(true,true)
 }
 source.onchange=()=>load()
 angle.onchange=()=>load(true)
 list.onchange=()=>{
  selected=current.parts.find(p=>p.id===list.value)
  const best=selected&&(preferred[points.indexOf(selected)-1]||selected.face)
  if(best&&angle.value!==best){angle.value=best;load(true,true)}
  else{update();frame()}
 }
 take.onclick=async()=>{
  if(!selected||take.disabled||check(selected))return
  take.disabled=true
  try{await accept(selected)}catch(e){detail.textContent=e.message;take.disabled=false}
  if(root.isConnected&&popup.open)take.disabled=false
 }
 load(!!startPart,!!startPart)
}
