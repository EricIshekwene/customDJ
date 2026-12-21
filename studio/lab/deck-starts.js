// Apply only to the working copy of an archive study. Donor geometry stays
// unscaled. User imports and the original editor retain their own dimensions.
export function alignDecks({size:[w,d],jogs,tag},id){
 return (design,rows,notes)=>{
  const [width,depth]=design.size
  const next=d
  const wheels=rows.filter(r=>r.face==='top'&&r.p.role==='jog').sort((a,b)=>a.x-b.x)
  if(wheels.length!==2)throw Error('Expected one left and one right jog')
  for(const row of rows){
   row.x=Math.round(row.x*w/width*10)/10
   if(row.face==='top')row.y=Math.round(row.y*next/depth*10)/10
  }
  for(const row of rows){
   if(row.face!=='top')continue
   const part=row.p.id,deck=row.m?.deck,right=deck===2
   const put=(x,y)=>{row.x=x;row.y=y}
   const transport=['shift','sync','cue','play'].indexOf(part)
   const loop=['loop-in','loop-out','reloop','loop-half','loop-double'].indexOf(part)
   const pad=Number(part.match(/^pad-([1-4])$/)?.[1])-1
   if(w===340&&d===100){
    if(deck&&transport>=0)put((right?248:13)+transport*25,82)
    if(deck&&pad>=0)put((right?215:99)+24*(pad%2),47+24*Math.floor(pad/2))
    if(!deck){
     if(part==='xfader')put(170,87)
     else if(part==='knob')put(row.x,12)
     else if(part==='master')put(170,13)
     else if(part==='phones')put(170,35)
     else if(part==='filter')put(row.x,32)
     else if(part==='cue')put(row.x,48)
     else if(part==='volume')put(row.x,64)
    }
   }
   if(id==='hercules-djcontrol-t10'&&part==='jog-adjust')put(right?925:300,60)
   if(id==='hercules-djcontrol-mix-ultra'&&deck){
    if(loop>=0)put((right?196:12)+loop*21,114)
    if(part==='tempo')put(right?302:13,58)
   }
   if(id==='hercules-djcontrol-inpulse-200-mk3'&&deck){
    if(loop>=0)put((right?215:12)+loop*22,118)
    if(part==='tempo')put(right?210:110,63)
   }
   if(id.startsWith('numark-party-mix-')){
    // Keep the upper speaker band of the Live clear. The legacy template
    // supplies extra loop and EQ controls, so reserve space around the decks.
    const y=d===256?57:0
    if(deck){
     if(part==='tempo')put(right?224:101,y+149)
     if(transport>0)put((right?252:19)+27*(transport-1),y+180)
     if(pad>=0)put((right?264:22)+25*(pad%2),y+133+22*Math.floor(pad/2))
     if(loop>=0)put((right?225:14)+21*loop,y+9)
    }else{
     if(part==='browse')row.compactSelector=true
     if(['load-1','browse','load-2'].includes(part))put({'load-1':132,browse:163,'load-2':194}[part],y+16)
     if(part==='xfader')put(163,y+186)
     if(row.m?.type==='channel-strip')put(row.m.channel===1?130:196,y+({trim:35,'eq-hi':55,'eq-low':76,filter:98,cue:116,fader:148}[part]||40))
     if(['master','master-cue','phones-mix','phones'].includes(part))put(163,y+({master:38,'master-cue':60,'phones-mix':82,phones:104}[part]))
    }
   }
  }
  for(const [n,r] of wheels.entries()){
   // Approximate outer rim spans in the scaled top views, for choosing
   // an existing part only. Never resize a mesh or use the fit ring as a rim.
   if(w===340&&d===100)r.w=r.d=57
   if(id==='hercules-djcontrol-mix-ultra')r.w=r.d=80
   r.x=jogs[n][0]
   r.y=jogs[n][1]
  }
  design.size[0]=w
  design.size[1]=next
  const message='Study based on '+(tag==='pub'?'maker':'third-party')+' dimensions of '+w+' × '+d+' mm. '+
    'Both jog centers come from an overhead image. Other controls use approximate positions and substitute geometry. The case height is estimated.'
  const enclosure=notes.find(n=>n.path==='Enclosure')
  if(enclosure)enclosure.message=message
  else notes.unshift({kind:'change',path:'Enclosure',message})
 }
}
