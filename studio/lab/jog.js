// Two independent, clock-aligned waveforms. The center line is the sample
// under the playhead. The second lane is the other active side of the mixer.
export function flxDisplay(canvas,engine,side){
 const ctx=canvas.getContext('2d'),own=engine.state(side)
 const partner=engine.banks[['L','C'].includes(side)?'R':'L']||(['L','C'].includes(side)?'R':'L')
 const deck=k=>({L:'1',R:'2',C:'3',D:'4'})[k]
 ctx.save()
 ctx.scale(canvas.width/520,canvas.height/520)
 ctx.fillStyle='#050507';ctx.fillRect(0,0,520,520)
 function text(s,x,y,size,col='#fff',width=448,align='center'){
   ctx.fillStyle=col;ctx.font='600 '+size+'px "Barlow Condensed", sans-serif';ctx.textAlign=align;ctx.fillText(s,x,y,width)
 }
 const color=own.reverse?'#fe7951':own.loop?'#f5ad32':'#6bbefa'
 ctx.fillStyle='#161a23';ctx.fillRect(0,0,520,82)
 text(own.name,260,67,32,'#e7f2ff',267)
 text(own.bpm.toFixed(2),260,154,78,'#ffffff',195)
 text('DECK '+deck(side),96,124,23,color)
 text(own.quantize?'QUANTIZE':own.slip?'SLIP':'BPM',96,151,22)
 text('±'+Math.round(own.range*100)+'%',423,122,23,'#ff7054')
 text((own.pitch>=0?'+':'')+(own.pitch*100).toFixed(1)+'%',423,153,31)
 for(const [lane,s] of [side,partner].entries()){
    const mid=211+lane*83,t=lane?engine.state(s):own
    const peak=engine.tracks[s].peaks,n=peak.length/4
    ctx.fillStyle='#10141a';ctx.fillRect(0,mid-38,520,76)
    const step=60/t.baseBpm,px=95/step
    const origin=(t.time-(t.grid||0))/step
    for(let beat=Math.floor(origin)-3;beat<=origin+3;beat++){
       const x=260+(beat-origin)*95
       ctx.fillStyle=beat%4===0?'#80504a':'#303c50';ctx.fillRect(x,mid-38,1.8,76)
    }
    for(let x=0;x<520;x+=2){
      const k=4*Math.floor((t.time+(x-260)/px)*n/t.duration)
      if(k<0||k>=peak.length)continue
      const h=Math.min(33,2+35*Math.max(peak[k],peak[k+1]))
      ctx.fillStyle=peak[k+2]>.31?'#ff9e38':lane?'#52acf9':'#88d1fc'
      ctx.fillRect(x,mid-h,2,h*2)
      ctx.fillStyle='#fafafa';ctx.fillRect(x,mid-h*.42,2,h*.84)
    }
    ctx.fillStyle='#0c0d11dd';ctx.fillRect(9,mid-34,51,26)
    text('D'+deck(s),35,mid-12,22,lane?'#68bfff':'#ffcb83')
    for(const cue of t.cues){
       if(cue==null)continue
       const pos=260+(cue-t.time)*px
       ctx.fillStyle='#ff544c';ctx.fillRect(pos,mid-37,2,74)
    }
 }
 ctx.fillStyle='#fff';ctx.fillRect(259,163,2,178)
 const rem=Math.max(0,own.duration-own.time)
 text('−'+String(Math.floor(rem/60)).padStart(2,'0')+':'+String(Math.floor(rem%60)).padStart(2,'0')+'.'+Math.floor(rem*10)%10,260,415,70)
 const status=own.reverse?'SLIP REVERSE':own.loop?'LOOP · '+Number(own.beats.toFixed(2)):own.playing?'PLAY':own.held?'HOLD':'CUE'
 ctx.fillStyle=color;ctx.fillRect(144,429,232,38)
 text(status,260,456,26,'#070a0d')
 ctx.lineWidth=7;ctx.strokeStyle=color;ctx.beginPath()
 ctx.arc(260,260,255,-Math.PI/2,-Math.PI/2+Math.PI*2*own.time/own.duration);ctx.stroke()
 ctx.restore()
}
