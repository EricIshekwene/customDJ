// 16:10 player layout. Seek regions use the same XY intervals as the glass.
// Both views read the actual four-bin analysis in DeckEngine.
export function playerXDisplay(canvas, engine, side) {
  const c = canvas.getContext('2d')
  const t = engine.state(side)
  const track = engine.tracks[side]
  const ink = '#ececef'
  const clock = seconds => {
    const ms = Math.floor(Math.max(0, seconds) * 1000)
    return [Math.floor(ms/60000), Math.floor(ms/1000)%60].map(n=>String(n).padStart(2,'0')).join(':') + '.' + String(ms%1000).padStart(3,'0')
  }
  c.save()
  c.scale(canvas.width / 800, canvas.height / 500)
  c.fillStyle = '#050506'
  c.fillRect(0,0,800,500)
  function text(s,x,y,size,w,color=ink) {
    c.fillStyle = color
    c.font = '600 '+size+'px Arial, sans-serif'
    c.fillText(s,x,y,w)
  }
  function peaks(tr,state,y,h,detail) {
    const bins=tr.peaks, span=detail?Math.min(8,state.duration):state.duration
    const start=detail?state.time-span/2:0
    if(!(span>0))return
    const beat=60/Math.max(1,state.baseBpm)
    if(detail)for(let n=Math.ceil((start-state.grid)/beat);n<(start+span-state.grid)/beat;n++){
      const u=18+(state.grid+n*beat-start)*764/span
      c.fillStyle=n%4?'#574f48':'#af4747'
      c.fillRect(u,y,n%4?1:2,6)
      c.fillRect(u,y+h-6,n%4?1:2,6)
    }
    for(let x=0;x<764;x++){
      let time=start+span*x/764
      if(tr.demo)time=(time%state.duration+state.duration)%state.duration
      if(time<0||time>=state.duration)continue
      const i=Math.floor(time/state.duration*(bins.length/4))*4
      const peak=Math.max(bins[i],bins[i+1])
      const past=detail?x<382:time<state.time
      const wave=(color,amplitude)=>{
        c.fillStyle=color
        const a=amplitude*h*.47
        c.fillRect(18+x,y+h/2-a,1.16,a*2+.65)
      }
      wave(past?'#ffa72a':'#367cff',peak)
      wave(past?'#ffe6ac':'#95b5ff',Math.min(peak,bins[i+2]+peak*.31))
      wave('#fffef5',Math.min(peak,bins[i+3]+peak*.1))
    }
    c.fillStyle='#ff413e'
    c.fillRect(18+(detail?382:764*state.time/state.duration)-1.3,y,2.6,h)
  }
  const other=engine.sides.find(s=>s!==side&&engine.tracks[s]?.playing)
  c.fillStyle='#1a1a1c'
  c.fillRect(0,0,800,49)
  c.fillStyle='#295181'
  c.fillRect(0,0,65,49)
  const deck=engine.sides.indexOf(side)+1
  text('0'+deck,16,34,26,40)
  text(t.name,83,32,25,390)
  text(t.loop?'LOOP':t.slip?'SLIP':t.playing?'PLAY':'CUE',504,32,20,96,'#91bcff')
  text(track.key||'—',620,32,20,76)
  text(clock(t.duration),689,31,16,100)
  if(other)peaks(engine.tracks[other],engine.state(other),54,32,true)
  peaks(track,t,91,211,true)
  c.strokeStyle=ink
  c.lineWidth=1.3
  for (const [x,w] of [[15,70],[630,150]]) c.strokeRect(x,335,w,61)
  text('PLAYER',24,352,13,53)
  text(String(deck),43,385,33,26)
  text('TIME',122,351,14,70)
  text(clock(t.time),122,386,36,200)
  text('REMAIN',338,351,14,85)
  text('−'+clock(t.duration-t.time),338,386,29,166)
  text('TEMPO',520,351,14,72)
  text((100*(t.bpm/t.baseBpm-1)).toFixed(1)+'%',520,386,26,94)
  text('BPM',641,351,13,56)
  text(t.bpm.toFixed(1),650,387,39,115)
  peaks(track,t,406,74,false)
  for(let i=0;i<(t.cues?.length||0);i++){
    if(t.cues[i]==null)continue
    const x=18+t.cues[i]/t.duration*764
    c.fillStyle=['#fa5950','#39c5ff','#ccf645','#ffbfe6','#00dd69','#ffb700','#3562ff','#f2ff32'][i%8]
    c.fillRect(x,407,2,68)
    c.fillRect(x,407,7,6)
  }
  c.restore()
}
