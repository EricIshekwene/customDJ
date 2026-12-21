// One bar of 16th notes over sixteen equal slices of the loaded deck.
// The phrase is rendered to an AudioBuffer so it stays on the audio clock
// with the main source, even when the browser stops drawing the display.
const colors=['#ff4b46','#f5915d','#f47e20','#ffac38','#ffc544','#d4e82f','#86e726','#5ada4e','#66e4aa','#5bc4e4','#4199fa','#6683eb','#ab89ff','#e76ef4','#fc69c5','#fc487f']
const grid=t=> t.sampler ??= {selected:0,notes:Array(16).fill(-1),record:false,muted:false,voices:new Set()}
const pos=t=> Math.floor(t.time * t.bpm / 15) % 16
const length=t=>Math.min(t.duration/16,15/t.bpm)

export function sampleLit(t,k){
  const g=t.sampler
  if(!g)return false
  if(k==='sample_mute')return g.muted
  if(k==='sample_record')return g.record
  if(k.startsWith('sample_hit_'))return g.selected===Number(k.slice(11))-1
  if(k.startsWith('sample_step_')){
    const i=Number(k.slice(12))-1
    return g.notes[i]>=0 || (t.playing && pos(t)===i)
  }
  return false
}
export function stopSamples(t){
  if(!t.sampler)return
  for(const v of t.sampler.voices)v.stop()
  t.sampler.voices.clear()
}
function trigger(engine,side,t,g){
  const ctx=engine._activate(), now=ctx.currentTime, source=ctx.createBufferSource()
  const gain=ctx.createGain()
  source.buffer=engine._buffer(t)
  const span=length(t)
  source.connect(gain).connect(engine.buses[side].input)
  gain.gain.setValueAtTime(0,now)
  gain.gain.linearRampToValueAtTime(.75,now+Math.min(.003,span*.2))
  gain.gain.setValueAtTime(.75,now+span*.81)
  gain.gain.linearRampToValueAtTime(0,now+span)
  source.onended=()=>g.voices.delete(source)
  g.voices.add(source)
  source.start(now,t.duration*g.selected/16,span)
}
export function sampleBuffer(ctx,t){
  const g=t.sampler
  if(!g||g.muted||!g.notes.some(n=>n>=0))return null
  if(g.audio)return g.audio
  const frames=Math.round(240*t.sr/t.bpm), span=Math.floor(length(t)*t.sr)
  const out=ctx.createBuffer(t.channels.length,frames,t.sr)
  t.channels.forEach((src,c)=>{
    const dest=out.getChannelData(c)
    for(const [step,n] of g.notes.entries()){
      if(n<0)continue
      const start=Math.floor(n*src.length/16), offset=Math.floor(frames*step/16)
      for(let j=0;j<span;j++){
        const edge=Math.min(1, j/100, (span-j)/100)
        dest[offset+j]=src[start+j]*edge
      }
    }
  })
  return g.audio=out
}
export function samplePress(engine,side,k){
  const t=engine.tracks[side],g=grid(t)
  const hit=/^sample_hit_([1-9]|1[0-6])$/.exec(k),step=/^sample_step_([1-9]|1[0-6])$/.exec(k)
  if(hit){
    g.selected=Number(hit[1])-1
    trigger(engine,side,t,g)
    if(!g.record)return true
    g.notes[pos(t)]=g.selected
  }else if(step){
    const i=Number(step[1])-1
    g.notes[i]=g.notes[i]===g.selected ? -1 : g.selected
  }else if(k==='sample_record'){g.record=!g.record;return true}
  else if(k==='sample_mute')g.muted=!g.muted
  else if(k==='sample_stop'){
    if(t.playing)engine.toggle(side)
    engine.seek(side,0)
    return true
  }else return false
  g.audio=null
  if(t.playing)engine._restart(side)
  return true
}
export function sampleTouch(engine,side,u,v){
  const x=u*800,y=v*442
  if(x<75||x>=787||y<39||y>=295)return false
  const n=1+Math.floor((x-75)/178)+4*(3-Math.floor((y-39)/64))
  return engine.press('deck_'+({L:'left',R:'right',C:'c',D:'d'})[side]+'.sample_hit_'+n)
}
export function sampleGrid(canvas,engine,side){
  const state=engine.state(side), t=engine.tracks[side],g=grid(t)
  const c=canvas.getContext('2d')
  c.save()
  c.scale(canvas.width/800,canvas.height/442)
  function box(x,y,w,h,col){c.fillStyle=col;c.fillRect(x,y,w,h)}
  function text(label,x,y,size,w,col='#e6e8eb'){
    c.fillStyle=col;c.font='bold '+size+'px Arial, sans-serif'
    c.fillText(label,x,y,w)
  }
  box(0,0,800,442,'#070b10')
  box(0,0,800,31,'#242d39')
  text(state.name,18,22,18,470)
  text('OUT',611,21,14,46)
  box(655,11,127,9,'#38404a')
  box(655,11,126*state.level,9,'#a2f242')
  for(let i=0;i<3;i++){
    box(11,39+64*i,58,60,'#252931')
    text(['SEQ.','TRACK','MIXER'][i],16,74+64*i,13,48)
  }
  const channels=t.channels[0]
  for(let i=0;i<16;i++){
    const x=75+(i%4)*178,y=39+(3-Math.floor(i/4))*64
    box(x,y,173,60,g.selected===i?'#393f4d':'#1b2028')
    box(x+7,y+7,23,17,colors[i])
    box(x+35,y+7,39,17,colors[i])
    text(String(i+1),x+10,y+21,14,18,'#12171d')
    text('▶',x+49,y+21,13,18,'#12171d')
    text('Slice '+String(i+1).padStart(2,'0'),x+7,y+49,18,83)
    const start=Math.floor(channels.length*i/16)
    const samples=Math.floor(t.sr*length(t))
    for(let b=0;b<29;b++){
      let peak=0
      for(let j=0;j<8;j++)peak=Math.max(peak,Math.abs(channels[start+Math.floor(samples*(8*b+j)/232)]))
      const h=1+Math.min(1,peak)*34
      box(x+107+b*2,y+29-h/2,1.45,h,colors[i])
    }
  }
  box(10,306,778,60,'#121923')
  for(const [x,name,v] of [[22,'DECK',side],[105,'STEP',pos(t)+1],[186,'SLICE',g.selected+1],[272,'RECORD',g.record?'ON':'OFF'],[397,'PATTERN',g.muted?'MUTED':g.notes.some(n=>n>=0)?'ACTIVE':'EMPTY'],[560,'TEMPO',(state.pitch*100).toFixed(1)+'%'],[688,'BPM',state.bpm.toFixed(1)]]){
    text(name,x,324,13,85,'#a4adb8')
    text(String(v),x,354,25,91)
  }
  for(let i=0;i<16;i++){
    const x=13+49*i
    box(x,380,43,38,colors[g.notes[i]]||'#21262c')
    text(String(i+1),x+12,405,16,22,g.notes[i]>=0?'#181a20':'#d2d5dc')
    if(i===pos(t))box(x,423,43,5,'#36c3ff')
  }
  c.restore()
}
