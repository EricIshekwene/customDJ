// The original PRIME 4 puts the selected four players on one 216 x 139 mm panel.
// The short top overview and the vertical detail share one track clock.
const colors = ['#2d92ff','#2cefc1','#ffba5b','#d184ff']
export function primeTouch(engine,u,v) {
  if (!(u>=0&&u<1&&v>=.1&&v<=.84)) return false
  const n=engine.sides.length, i=Math.floor(n*u)
  const side=engine.sides[i], t=engine.state(side)
  if(v<=.21) engine.seek(side,(n*u-i)*t.duration)
  else engine.seek(side,t.time+(v-.525)/.63*Math.min(8,t.duration))
  return true
}

export function primeDisplay(canvas,engine) {
  const c=canvas.getContext('2d')
  c.save()
  c.scale(canvas.width/800,canvas.height/500)
  const w=800/engine.sides.length
  const rect=(x,y,dx,dy,color)=>{c.fillStyle=color;c.fillRect(x,y,dx,dy)}
  const text=(x,y,s,size,max,color='#f5f8ff')=>{
    c.fillStyle=color
    c.font='600 '+size+'px sans-serif'
    c.fillText(s,x,y,max)
  }
  rect(0,0,800,500,'#080a0f')
  engine.sides.forEach((side,i)=>{
    const t=engine.state(side), tr=engine.tracks[side], tint=colors[i]
    const peaks=tr.peaks, samples=peaks.length/4
    const length=Math.max(.01,t.duration), detail=Math.min(8,length)
    const left=i*w
    rect(left+2,0,w-4,46,'#242830')
    rect(left+2,46,w-4,2,tint)
    text(left+11,32,i+1,23,24,tint)
    text(left+40,32,t.name,20,w-46)
    for(let x=1;x<w-1;x++){
      const j=4*Math.floor(samples*x/w)
      const peak=20*Math.max(peaks[j],peaks[j+1])
      rect(left+x,78-peak,1.3,2*peak,tint)
    }
    rect(left+t.time/length*w,50,2,55,'white')
    const mid=left+w/2
    for(let y=105;y<420;y++){
      let time=t.time+(y-262.5)*detail/315
      if(tr.demo) time=(time%length+length)%length
      if(time<0||time>=length)continue
      const j=4*Math.floor(samples*time/length)
      const peak=Math.max(peaks[j],peaks[j+1])
      const band=(value,color)=>{
        const a=w*.45*value
        rect(mid-a,y,a*2,1.4,color)
      }
      band(peak,'#1261bd')
      band(Math.min(peak,peaks[j+2]+.38*peak),tint)
      band(Math.min(peak,peaks[j+3]+.07*peak),'#f2f6fc')
    }
    for(const cue of t.cues||[]){
      if(cue==null||Math.abs(cue-t.time)>detail/2)continue
      rect(left+5,262+(cue-t.time)*315/detail,16,4,'#ff457f')
    }
    rect(left+1,262,w-2,2,'white')
    rect(left+2,420,w-4,80,'#1f222a')
    text(left+12,450,t.bpm.toFixed(1),24,w*.58)
    text(left+w*.61,450,t.loop?'LOOP':t.playing?'PLAY':'CUE',17,w*.34,tint)
    const sec=Math.max(0,length-t.time), pad=n=>String(Math.floor(n)).padStart(2,'0')
    text(left+12,484,'−'+pad(sec/60)+':'+pad(sec%60)+'.'+Math.floor(sec*10)%10,28,w-24)
  })
  c.restore()
}
