// SC6000M glass in the local display UV frame. Both scales use real track data.
const zone = {x: 82, width: 698, detail: [194, 402], overview: [430, 524]}
const deck = {L: 'deck_left.', R: 'deck_right.', C: 'deck_c.', D: 'deck_d.'}
const quantize = [82, 91, 193, 123]

export function motorTouch(engine, side, u, v) {
  const x = u * 800, y = v * 530
  if (x >= quantize[0] && y >= quantize[1] && x <= quantize[2] && y <= quantize[3])
    return engine.press(deck[side] + 'quantize')
  const p = (x - zone.x) / zone.width
  if (p < 0 || p > 1) return false
  const t = engine.state(side)
  if (y >= zone.overview[0] && y < zone.overview[1]) engine.seek(side, p * t.duration)
  else if (y >= zone.detail[0] && y < zone.detail[1])
    engine.seek(side, t.time + (p - .5) * Math.min(8, t.duration))
  else return false
  return true
}

export function motorDisplay(canvas, engine, side) {
  const c = canvas.getContext('2d'), t = engine.state(side), tr = engine.tracks[side]
  c.save()
  c.scale(canvas.width / 800, canvas.height / 530)
  const rect = (x,y,w,h,color) => {c.fillStyle = color; c.fillRect(x,y,w,h)}
  const text = (s,x,y,size,w,color='#fcfcff') => {
    c.font = '500 ' + size + 'px Arial, sans-serif'
    c.fillStyle = color
    c.fillText(s,x,y,w)
  }
  const green = '#03e680', blue = '#438ef9', black = '#08090c'
  rect(0,0,800,530,black)
  rect(0,0,66,530,'#1b1c22')
  rect(70,0,730,75,'#1c1d22')
  text(engine.sides.indexOf(side)+1,19,55,44,40)
  text(t.name,85,42,27,500)
  text(tr.key || '—',701,42,26,66,green)
  text(t.baseBpm.toFixed(1),600,42,25,84)
  rect(70,75,730,3,blue)
  text('BPM',12,141,18,45)
  text(t.bpm.toFixed(1),620,128,49,162)
  text(t.playing ? 'PLAY' : 'CUE',12,220,18,45,green)
  text('LOOP',9,300,18,48,t.loop ? green : '#8a9098')
  text('SLIP',12,379,18,44,t.slip ? green : '#8a9098')
  text('CUES',10,456,18,46)
  rect(82,91,111,32,t.quantize ? green : '#d1d6df')
  text('QUANTIZE',89,114,19,96,black)
  text(t.loop ? 'LOOP' : t.slip ? 'SLIP' : t.playing ? 'PLAYING' : 'CUE',208,115,22,102,green)
  const secs = Math.max(0,t.duration - t.time), pad = n => String(Math.floor(n)).padStart(2,'0')
  const bar = Math.max(1, Math.floor((t.time-t.grid)*t.baseBpm/240)+1)
  text('BAR ' + bar,414,116,21,154,green)
  text('−' + pad(secs/60) + ':' + pad(secs%60) + '.' + Math.floor(secs*10)%10,283,177,48,266)
  const rate = (t.bpm/t.baseBpm-1)*100
  text((rate >= 0 ? '+' : '') + rate.toFixed(2)+'%',645,170,26,133)
  function draw(range, detail) {
    const span = detail ? Math.min(8,t.duration) : t.duration
    if (!(span > 0)) return
    const start = detail ? t.time - span/2 : 0
    const peaks = tr.peaks, mid = (range[0]+range[1])/2, h = range[1]-range[0]
    const at = time => zone.x + (time - start) * zone.width/span
    if (detail) {
      const beat = 60/Math.max(1,t.baseBpm)
      for(let n=Math.ceil((start-t.grid)/beat); n<(start+span-t.grid)/beat; n++){
        const x = at(t.grid+n*beat)
        rect(x,range[0],1,h,'#292a30')
        rect(x,range[0],2,13,n%4 ? '#8f93a0' : '#ff344f')
      }
    }
    for(let x=0; x<zone.width; x++) {
      let time = start + x*span/zone.width
      if (tr.demo) time = (time%t.duration+t.duration)%t.duration
      if(time < 0 || time >= t.duration) continue
      const i = Math.floor(time/t.duration*(peaks.length/4))*4
      const peak = Math.max(peaks[i],peaks[i+1])
      const band = (value,color) => {
        const height = value*h*.465
        rect(zone.x+x,mid-height,1.18,height*2+.5,color)
      }
      band(peak,'#1455df')
      band(Math.min(peak,peaks[i+2]+peak*.37),green)
      band(Math.min(peak,peaks[i+3]+peak*.05),'#eaf9ff')
    }
    for (const [i,time] of (t.cues || []).entries()) {
      if(time == null || time < start || time >= start+span) continue
      const color = ['#ffb324','#ea235a','#1ad180','#25b0f8'][i%4]
      rect(at(time),range[0],2,h,color)
      rect(at(time),range[0],10,6,color)
    }
    rect(at(t.time)-1,range[0],2,h,'#ffffff')
  }
  draw(zone.detail,true)
  draw(zone.overview,false)
  c.restore()
}

// Stationary 56 mm LCD inside the SC5000 capacitive wheel. The band tracks
// playback rotation even when the touch surface itself is stationary.
export function primeJog(canvas, engine, side) {
  const c = canvas.getContext('2d'), t = engine.state(side)
  const color = { L:'#32f482', R:'#49bdff', C:'#ffc540', D:'#e776fa' }[side]
  const r = 180, tau = Math.PI * 2
  c.save()
  c.scale(canvas.width/360,canvas.height/360)
  c.fillStyle = '#0c1116'
  c.fillRect(0,0,360,360)
  c.translate(r,r)
  const cursor = Math.floor((t.angle/tau%1+1)*60)%60
  for (let i=0; i<60; i++) {
    const d = (i-cursor+60)%60
    c.fillStyle = d===0 ? color : d<4 ? '#28303d' : '#e6ebee'
    c.fillRect(-5,-175,10,d===0 ? 40 : 31)
    c.rotate(tau/60)
  }
  c.fillStyle=color
  c.textAlign='center'
  c.font='600 25px sans-serif'
  c.fillText(t.playing?'PLAY':t.loop?'LOOP':'CUE',0,-63)
  c.fillStyle='#eef4f8'
  c.font='600 67px sans-serif'
  c.fillText(t.bpm.toFixed(1),0,20,231)
  c.font='500 27px sans-serif'
  c.fillText(t.name,0,72,202)
  c.restore()
}
