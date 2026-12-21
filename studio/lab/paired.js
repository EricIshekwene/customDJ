// Pair by the assigned deck action, not by index in a donor layout. Two
// transports are changed in one history step, or neither if any fit fails.
import {capFits} from "./key-art.js"
import {mapping,roles,ref,editPart,validate,compile} from './project.js'
import {checkSwap,checkLayout} from '../catalog/fit.js'
const reflect=role=>/^deck_(left|right)\./.test(role)?role.replace(/^deck_(left|right)/,(_,s)=>s==='left'?'deck_right':'deck_left'):''
export function opposite(build,target){
 const r=reflect(target.role)
 if(!r||target.face!=='top')return
 const match=build.parts.filter(p=>p.role===r&&p.type===target.type&&p.face===target.face)
 if(match.length===1)return match[0]
}
function pairFor(db,build,target,donor){
 const mate=opposite(build,target),model=db.devices.get(donor.device)
 if(!mate||!model)throw Error('This control needs a matching A/B assignment.')
 const original=mapping(donor,model),mirror=reflect(original)
 const matches=mirror?model.parts.filter(p=>p.face===donor.face&&p.type===donor.type&&mapping(p,model)===mirror):[]
 const second=matches.length===1?matches[0]:donor
 const flipped=second!==donor&&target.role===mirror
 // Keep each asymmetric left/right pair on the correct side even when the
 // first search result happens to be the right-hand component.
 return [[target,flipped?second:donor],[mate,flipped?donor:second]]
}
export function swapFit(db,build,target,donor,both=false){
 const replacements=both?pairFor(db,build,target,donor):[[target,donor]]
 for(const [p,src] of replacements){
   const label=p.caption||p.src.capText||p.src.capArtwork||p.label||roles[p.role]?.split(' · ').at(-1)
   if(src!==p.src&&(p.role||p.caption)&&!capFits(src,label,p.role))
     return {ok:false,issues:[{severity:'error',message:'The fixed marking on this key conflicts with '+(p.role?roles[p.role]:'the panel label')+'.'}]}
   const fit=checkSwap(build,p.id,src)
   if(!fit.ok)return fit
 }
 return {ok:true,issues:[],replacements}
}
export function pairedSwap(db,c,build,target,donor){
 const test=swapFit(db,build,target,donor,true)
 if(!test.ok)throw Error(test.issues.find(i=>i.severity==='error').message)
 const next=structuredClone(c)
 for(const [p,src] of test.replacements){
   editPart(next,p.id,p.original===src?{device:undefined,part:undefined}:ref(src))
 }
 const after=compile(db,validate(db,next))
 const fit=checkLayout(after)
 if(!fit.ok)throw Error(fit.issues.find(i=>i.severity==='error').message)
 return next
}
