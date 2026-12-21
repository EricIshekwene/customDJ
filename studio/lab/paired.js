// Pair by the assigned deck action, not by index in a donor layout. Two
// transports are changed in one history step, or neither if any fit fails.
import {mapping,ref,editPart,validate,compile} from './project.js'
import {checkSwap,checkLayout} from '../catalog/fit.js'
const reflect=role=>/^deck_(left|right)\./.test(role)?role.replace(/^deck_(left|right)/,(_,s)=>s==='left'?'deck_right':'deck_left'):''
export function opposite(build,target){
 const r=reflect(target.role)
 if(!r||target.face!=='top')return
 const match=build.parts.filter(p=>p.role===r&&p.type===target.type&&p.face===target.face)
 if(match.length===1)return match[0]
}
export function pairedSwap(db,c,build,target,donor){
 const mate=opposite(build,target),model=db.devices.get(donor.device)
 if(!mate||!model)throw Error('This control needs a matching A/B assignment.')
 const original=mapping(donor,model),mirror=reflect(original)
 const matches=mirror?model.parts.filter(p=>p.face===donor.face&&p.type===donor.type&&mapping(p,model)===mirror):[]
 const second=matches.length===1?matches[0]:donor
 const flipped=second!==donor&&target.role===mirror
 // Keep each asymmetric left/right pair on the correct side even when the
 // first search result happens to be the right-hand component.
 const replacements=[[target,flipped?second:donor],[mate,flipped?donor:second]]
 const next=structuredClone(c)
 for(const [p,src] of replacements){
   const test=checkSwap(build,p.id,src)
   if(!test.ok)throw Error(test.issues.find(i=>i.severity==='error').message)
   editPart(next,p.id,p.original===src?{device:undefined,part:undefined}:ref(src))
 }
 const after=compile(db,validate(db,next))
 const fit=checkLayout(after)
 if(!fit.ok)throw Error(fit.issues.find(i=>i.severity==='error').message)
 return next
}
