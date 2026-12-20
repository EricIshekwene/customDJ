// FLX10 FX selector. Center is relative to each detachable key. Retain it
// as the user moves a key independently or transfers it to another plate.
export function sectorKey(p){
 const source=p.src||p
 if(source.device!=='ddj-flx10')return
 const a={'fx.part_inst':30,'fx.part_drums':150,'fx.part_vocal':-90}[source.id]
 if(a==null)return
 return {cx:449.67-source.x,cy:183.3-source.y,angle:a}
}
export function sectorCut(p){
 const k=sectorKey(p)
 if(!k)return
 const a0=k.angle-30.6,a1=k.angle+30.6
 const radial=[8.96,17.44],theta=[a0,a1,...[-90,0,90,180].filter(q=>q>a0&&q<a1)]
 const bounds=f=>{
  const v=radial.flatMap(r=>theta.map(t=>r*f(t*Math.PI/180)))
  const l=Math.min(...v),h=Math.max(...v)
  return [(l+h)/2,h-l]
 }
 const [x,w]=bounds(Math.cos),[y,d]=bounds(Math.sin)
 return {shape:'sector',r:0,w,d,dx:k.cx+x,dy:k.cy+y,est:true,basis:'FX key, estimated edge clearance',arc:{cx:-x,cy:-y,start:a0,end:a1,inner:radial[0],outer:radial[1]}}
}
export function sectorSVG(h){
 const {cx,cy,start,end,outer,inner}=h.arc
 const at=(r,t)=>[h.x+cx+r*Math.cos(t*Math.PI/180),h.y+cy+r*Math.sin(t*Math.PI/180)].map(x=>x.toFixed(4)).join(' ')
 return '<path stroke="#1662dd" d="M'+at(outer,start)+' A '+outer+' '+outer+' 0 0 1 '+at(outer,end)+' L '+at(inner,end)+' A '+inner+' '+inner+' 0 0 0 '+at(inner,start)+' Z"/>'
}
