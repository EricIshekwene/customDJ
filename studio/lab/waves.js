// Read the analysis buffer used by the audio engine. The scrolling view and
// the full track overview have different time scales but a common playhead.
const palette={L:'#83ccff',R:'#63e5b8',C:'#ffbf75',D:'#dcb1ff'}
const clock=t=>Math.floor(t/60)+':'+String(Math.floor(t%60)).padStart(2,'0')+'.'+Math.floor(t*10)%10
function sample(track,time,seconds){
 if(track.demo)time=(time%seconds+seconds)%seconds
 if(time<0||time>=seconds)return -1
 return Math.floor(time/seconds*(track.peaks.length/4))*4
}
function wave(c,track,state,color,x,y,w,h,scope,vertical=false){
 const bins=track.peaks,mid=y+h/2
 c.save()
 if(vertical){c.translate(x+w,y);c.rotate(Math.PI/2);[w,h]=[h,w];x=0;y=0}
 const center=vertical?h/2:mid
 const start=scope?state.time-scope/2:0
 const span=scope||state.duration
 c.fillStyle='#141c27';c.fillRect(x,y,w,h)
 const beat=60/Math.max(1,state.baseBpm)
 if(scope)for(let j=Math.ceil((start-state.grid)/beat);j<(start+span-state.grid)/beat;j++){
   c.fillStyle=j%4?'#263648':'#39516d'
   c.fillRect(x+(j*beat+state.grid-start)*w/span,y,1,h)
 }
 for(let i=0;i<w;i+=2){
   const k=sample(track,start+span*i/w,state.duration)
   if(k<0)continue
   const peak=Math.max(bins[k],bins[k+1])
   c.fillStyle=color
   c.fillRect(x+i,center-peak*h*.48,1.9,peak*h*.96+.6)
   const hi=Math.min(peak,bins[k+2]+.05*peak)
   c.fillStyle=bins[k+2]>.32?'#ffac75':'#dbf3ff'
   c.fillRect(x+i,center-hi*h*.38,1.9,hi*h*.76)
 }
 c.fillStyle='#fff';c.fillRect(x+(scope?.5:state.time/state.duration)*w-1.2,y,2.4,h)
 c.restore()
}
export function playerDisplay(canvas,engine,side){
 const c=canvas.getContext('2d'),t=engine.state(side),tr=engine.tracks[side]
 c.save();c.scale(canvas.width/800,canvas.height/448)
 c.fillStyle='#090e16';c.fillRect(0,0,800,448)
 const text=(word,x,y,size,col,width)=>{
   c.fillStyle=col;c.font='600 '+size+'px sans-serif';c.fillText(word,x,y,width)
 }
 const color=palette[side]
 text('0'+(engine.sides.indexOf(side)+1),21,54,36,color,60)
 text(t.name,95,54,35,'white',445)
 text(t.bpm.toFixed(1)+' BPM',564,54,34,color,214)
 wave(c,tr,t,color,18,82,764,184,Math.min(8,t.duration))
 text(t.playing?'PLAY':'CUE',18,320,26,color,87)
 text(clock(t.time),118,320,34,'white',159)
 text('−'+clock(Math.max(0,t.duration-t.time)),300,320,34,'white',159)
 text((100*(t.bpm/t.baseBpm-1)).toFixed(1)+'%',485,320,30,color,135)
 text(t.loop?'LOOP':t.slip?'SLIP':tr.key||'—',672,320,28,color,110)
 wave(c,tr,t,color,18,351,764,75,0)
 c.restore()
}
export function mixerDisplay(canvas,engine){
 const c=canvas.getContext('2d')
 c.save();c.scale(canvas.width/480,canvas.height/600)
 c.fillStyle='#090c12';c.fillRect(0,0,480,600)
 for(const [i,k] of ['L','R'].entries()){
   const key=engine.banks[k]||k,t=engine.state(key),x=14+i*236
   c.fillStyle='white';c.font='bold 46px sans-serif';c.fillText(t.bpm.toFixed(1),x+12,58,185)
   c.fillStyle=palette[key];c.font='bold 21px sans-serif';c.fillText(t.name,x+6,95,202)
   wave(c,engine.tracks[key],t,palette[key],x,116,215,340,5,true)
 }
 c.textAlign='center';c.fillStyle='#fff';c.font='bold 40px sans-serif'
 c.fillText(engine.fxState().name.toUpperCase(),240,520,446)
 c.fillStyle='#84ccfa';c.font='bold 26px sans-serif';c.fillText('CHANNEL FX',240,570)
 c.restore()
}
