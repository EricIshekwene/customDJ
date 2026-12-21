import {compile,validate,editPart,round,finishes} from './project.js'
import {checkLayout} from '../catalog/fit.js'
import {opposite} from './paired.js'

export {patterns} from './project.js'
// Apply pigment before printing the legends. Coordinates are in mm and cover the
// actual cut panel. No additional faces or planes are created.
export function pigment(ctx,w,h,d){
 const {pattern='Plain',accent='#66c9ef',scale=1}=d.look||{}
 ctx.fillStyle=finishes[d.finish]||'#28292e'
 ctx.fillRect(0,0,w,h)
 if(pattern==='Plain')return
 ctx.save()
 ctx.scale(scale,scale)
 w/=scale;h/=scale
 ctx.strokeStyle=ctx.fillStyle=accent
 ctx.globalAlpha=.17
 if(pattern==='Diagonal'){
   for(let x=-h;x<w;x+=48){
     ctx.beginPath();ctx.moveTo(x,0);ctx.lineTo(x+18,0);ctx.lineTo(x+h+18,h);ctx.lineTo(x+h,h);ctx.fill()
   }
 }else if(pattern==='Contour'){
   ctx.lineWidth=.82
   for(let y=-43;y<h+44;y+=6){
     ctx.beginPath()
     for(let x=0;x<=w+3;x+=3)ctx.lineTo(x,y+25*Math.sin(x/95+y/79)+12*Math.sin(x/39-y/54))
     ctx.stroke()
   }
 }else if(pattern==='Orbit'){
   ctx.lineWidth=1.25
   for(const x of [w*.18,w*.82]){
     for(let r=18;r<Math.hypot(w*.34,h*.63);r+=9){
       ctx.beginPath();ctx.arc(x,h*.47,r,0,Math.PI*2);ctx.stroke()
     }
   }
 }else if(pattern==='Weave'){
   for(let x=0;x<w;x+=9)for(let y=0;y<h;y+=9){
     if((x+y)%18)ctx.fillRect(x+3,y,3,8)
     else ctx.fillRect(x,y+3,8,3)
   }
 }
 ctx.restore()
}
export function linkedEdit(db,c,d,p,change,both){
 const other=both&&opposite(d,p)
 if(both&&!other)throw Error('Choose a control with one matching deck assignment.')
 const copy=structuredClone(c)
 editPart(copy,p.id,change)
 if(other){
   const patch={}
   if('paint' in change)patch.paint=change.paint
   // Keep each deck's original offset. Many decks are not perfect mirrors.
   if('x' in change)patch.x=round(other.x-(change.x-p.x))
   if('y' in change)patch.y=round(other.y+(change.y-p.y))
   editPart(copy,other.id,patch)
 }
 const after=compile(db,validate(db,copy))
 const problem=checkLayout(after).issues.find(i=>i.severity==='error'&&i.ids.some(id=>id===p.id||id===other?.id))
 if(problem)throw Error(problem.message)
 return copy
}
export const kindOf=p=>!p.role?'Visual only':/\.(?:screen|pads)$/.test(p.role)?'Display':'Playable'
export const statusOf=parts=>{
 const n={'Visual only':0,Playable:0,Display:0}
 for(const p of parts)n[kindOf(p)]++
 return n
}
