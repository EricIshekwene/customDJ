// Screen-local coordinates are shared by the artwork and touch controls.
const keyRows = [
  ['LOAD',0,0,166,52,'load'],['CUE ◀',174,0,144,52,'call_back'],
  ['CUE ▶',326,0,144,52,'call_fwd'],['MEMORY',478,0,152,52,'memory'],
  ['SYNC',638,0,162,52,'sync'],
  ['4 BEAT',0,76,115,64,'beat_loop_4'],['SLIP',0,147,115,64,'slip'],
  ['QUANTIZE',0,218,115,64,'quantize'],
  ...['A','B','C'].map((k,i)=>[k,710,76+i*71,90,64,'pad_'+(i+1)]),
]
const deck = {L:'deck_left.',R:'deck_right.',C:'deck_c.',D:'deck_d.'}
const clock = seconds => {
  const t=Math.round(Math.max(0,seconds)*100)
  const pair=n=>String(Math.floor(n)).padStart(2,'0')
  return pair(t/6000)+':'+pair(t/100%60)+'.'+pair(t%100)
}
export function compactTouch(engine,side,u,v) {
  const x=u*800,y=v*430
  for(const [,a,b,w,h,key] of keyRows)
    if(x>=a&&x<=a+w&&y>=b&&y<=b+h)return engine.press(deck[side]+key)
  const t=engine.state(side)
  if(y>=366&&y<430&&x>=14&&x<=786)engine.seek(side,(x-14)/772*t.duration)
  else if(y>=122&&y<282&&x>=125&&x<=700)
    engine.seek(side,t.time+((x-125)/575-.5)*Math.min(t.duration,8))
  else return false
  return true
}

export function compactDisplay(canvas,engine,side) {
  const c=canvas.getContext('2d'), t=engine.state(side),track=engine.tracks[side]
  c.save()
  c.scale(canvas.width/800,canvas.height/430)
  const rect=(x,y,w,h,color)=>{c.fillStyle=color;c.fillRect(x,y,w,h)}
  const word=(v,x,y,size,w,ink='#f9faff')=>{
    c.fillStyle=ink
    c.font='600 '+size+'px Arial,sans-serif'
    c.fillText(v,x,y,w)
  }
  rect(0,0,800,430,'#040608')
  for(const [s,x,y,w,h,k] of keyRows){
    const active = k.startsWith('pad_')?t.cues[Number(k.at(-1))-1]!=null:engine.lit(deck[side]+k)
    rect(x,y,w,h,active?'#943839':'#23364c')
    rect(x,y,w,2,active?'#ffac66':'#476380')
    c.textAlign='center'
    word(s,x+w/2,y+h/2+7,h>52&&w>90?18:22,w-12)
  }
  c.textAlign='left'
  rect(125,76,575,38,'#182939')
  word(t.name,136,104,24,445)
  word(t.playing?'PLAY':'CUE',612,103,20,80,'#ffae4f')
  function wave(x,y,w,h,detail){
    const span=detail?Math.min(t.duration,8):t.duration
    const start=detail?t.time-span/2:0
    if(!(span>0))return
    const bins=track.peaks
    for(let i=0;i<w;i++){
      let time=start+i*span/w
      if(track.demo)time=(time%t.duration+t.duration)%t.duration
      if(time<0||time>=t.duration)continue
      const k=4*Math.floor(time/t.duration*bins.length/4)
      const peak=Math.max(bins[k],bins[k+1])*h*.47,inner=peak*.28
      rect(x+i,y+h/2-peak,1.1,peak*2+.65,time<t.time?'#254cab':'#008bda')
      rect(x+i,y+h/2-inner,1.1,inner*2+.6,'#93edff')
    }
    rect(x+(detail?.5:t.time/t.duration)*w-1,y,2,h,'#fdfafa')
  }
  wave(125,122,575,160,true)
  word('TIME',14,304,14,92)
  word(clock(t.time),14,346,37,177)
  word('REMAIN',220,304,14,107)
  word('−'+clock(t.duration-t.time),220,346,37,209)
  word('TEMPO',468,304,14,99)
  word((100*(t.bpm/t.baseBpm-1)).toFixed(2)+'%',468,346,36,136)
  word('BPM',653,304,14,64)
  word(t.bpm.toFixed(1),653,346,38,133)
  wave(14,366,772,64,false)
  c.restore()
}
