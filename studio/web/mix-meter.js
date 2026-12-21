// A needle for each measured channel and a pair of master peak meters.
// The visual scale is normalized to the monitor's -54 dBFS noise floor.
export function drawMixMeter(c, engine, h, label, fx, tempo) {
  const readings = engine.monitorMeters()
  const bg = '#181518'
  const ink = '#34261e'
  const accents = ['#375fb0', '#bd6631', '#357758', '#a44183']
  c.fillStyle = bg
  c.fillRect(0, 0, 600, h)
  label(fx.name.toUpperCase(), 23, .115, 29, 207)
  label('AUTO', 299, .115, 16, 63, 'right')
  label(tempo.toFixed(1), 365, .115, 28, 97, 'center')
  label('BPM', 422, .115, 16, 44)
  const left = 17, y = .212*h, w = 434, bottom = h - 11
  c.save()
  c.beginPath()
  c.roundRect(left, y, w, bottom - y, 10)
  c.clip()
  const paper = c.createLinearGradient(0, y, 0, bottom)
  paper.addColorStop(0, '#eac696')
  paper.addColorStop(1, '#916957')
  c.fillStyle = paper
  c.fillRect(left, y, w, bottom-y)
  const cx = 234, cy = bottom + 110
  const angle = f => -Math.PI * .5 + (f - .5)*1.434
  for(const [radius,color,thick,u,v] of [[295,'#ffe8ba',8,0,.83],[295,'#704944',8,.83,1],[266,ink,2,0,1],[266,'#94372a',5,.87,1]]){
    c.strokeStyle=color
    c.lineWidth=thick
    c.beginPath()
    c.arc(cx,cy,radius,angle(u),angle(v))
    c.stroke()
  }
  function ray(a, r1, r2, thickness, color) {
    c.beginPath()
    c.moveTo(cx+Math.cos(a)*r1, cy+Math.sin(a)*r1)
    c.lineTo(cx+Math.cos(a)*r2, cy+Math.sin(a)*r2)
    c.strokeStyle=color
    c.lineWidth=thickness
    c.stroke()
  }
  for(let i=0;i<=40;i++)ray(angle(i/40),266,i%5?271:281,i%5?1:2,ink)
  for(let i=0;i<4;i++){
    const color=accents[i]
    const level=readings.channels[i]?.level??0
    const a=angle(Math.max(0,Math.min(1,level)))
    c.fillStyle=color
    c.fillRect(31+i*15,y+10,9,12)
    label(String(i+1),35+i*15,.303,13,12,'center',ink)
    if (level > 0 || !i) {
      ray(a,0,256,1.9,ink)
      ray(a,222,282,5,color)
    }
  }
  c.restore()
  for(let i=0;i<2;i++){
    const db=readings.main[i]?.peak ?? -Infinity
    const x=481+i*42
    for(let n=0;n<24;n++){
      c.fillStyle= db > -48 + n*2 ? n>=22?'#e1232d':n>=18?'#fff5ed':'#d99228':'#342e32'
      c.fillRect(x,bottom-35-n*8.48,31,7.64)
    }
  }
  const max = Math.max(...readings.main.map(v=>v.peak))
  label((Number.isFinite(max)?max.toFixed(1):'−∞')+' dB',518,.246,17,95,'center')
  label('MASTER',518,.937,17,90,'center')
}
