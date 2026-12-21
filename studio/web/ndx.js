// Recessed segment display, manual p7. Time is rendered at 75 frames/second.
export function drawNDX(canvas,engine,side){
 const c=canvas.getContext('2d'),t=engine.state(side)
 c.save()
 c.scale(canvas.width/720,canvas.height/177)
 const g=c.createLinearGradient(0,0,0,177)
 g.addColorStop(0,'#0b599c');g.addColorStop(.28,'#087cc4');g.addColorStop(1,'#155ca8')
 c.fillStyle=g;c.fillRect(0,0,720,177)
 function print(s,x,y,size,w,alpha=1){
   c.globalAlpha=alpha;c.fillStyle='#cdfaff';c.font='bold '+size+'px monospace'
   c.fillText(String(s),x,y,w);c.globalAlpha=1
 }
 const pad=n=>String(Math.floor(n)).padStart(2,'0')
 const remaining=t.elapsedMode?t.time:Math.max(0,t.duration-t.time)
 print('TOTAL TRACK',15,19,16,114)
 print(t.trackCount||1,48,60,38,40)
 print('TRACK',134,70,14,70)
 print(pad(t.trackNumber||1),138,110,37,60)
 print(t.elapsedMode?'ELAPSED':'REMAIN',430,18,14,64)
 print('PITCH',610,18,15,72)
 print((100*t.pitch).toFixed(1)+'%',566,62,31,141)
 print(pad(remaining/60)+':'+pad(remaining%60)+':'+pad((remaining%1)*75),221,113,62,308)
 print(t.playing?'PLAY':'CUE',15,144,25,88)
 print(t.loop?'LOOP':'',612,103,19,82)
 print((t.name||'').toUpperCase(),130,165,32,386)
 print(t.bpm.toFixed(1)+' BPM',546,161,22,160)
 const f=t.time/Math.max(.01,t.duration)
 for(let i=0;i<28;i++)print('❯',130+i*14,47,25,14,i>=28*f?1:.18)
 c.restore()
}
