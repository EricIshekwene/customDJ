import {prefix,roles,sides,validRoles} from './project.js'
// In the archive, a generic bank is a MIDI layout with no hardware function.
// Map in reading order for audition only. Leave every extra control unassigned.
export function audition(db,preview){
 const {recipe:c,stats,notes}=preview
 if(c.extra.some(p=>p.role&&!p.role.endsWith('.screen')))return false
 let added=0
 const jobs={
   pad:sides.flatMap(k=>Array.from({length:8},(_,i)=>prefix(k)+'pad_'+(i+1))),
   button:sides.flatMap(k=>['start_stop','cue','sync','loop_on'].map(s=>prefix(k)+s)),
   fader:[1,2,3,4].map(n=>'mixer.fader_ch'+n),
   knob:['level','fx','high','mid','low'].flatMap(s=>[1,2,3,4].map(n=>'mixer.ch'+n+'_'+s))
 }
 for(const e of [...c.extra].sort((a,b)=>a.y-b.y||a.x-b.x)){
   const p=db.lookup(e)
   if(e.role||p.face!=='top'||!/^bank-\d+$/.test(c.edits[e.uid]?.caption||''))continue
   const queue=jobs[p.type==='performance_pad'?'pad':/fader/.test(p.type)?'fader':/knob|encoder/.test(p.type)?'knob':p.type]
   if(!queue?.length||!validRoles(p).some(([r])=>r===queue[0]))continue
   e.role=queue.shift()
   const label=roles[e.role].split(' · ').at(-1)
   c.edits[e.uid].caption=label.replace('Play / pause','PLAY').replace('Hot cue ','CUE ').slice(0,28)
   stats.connected++;added++
   const part=notes.find(n=>n.kind==='part'&&n.message.startsWith(e.uid+' · '))
   if(part)part.message=part.message.replace('→ Visual only.', '→ '+roles[e.role]+' (demo).')
 }
 if(!added)return false
 notes.unshift({kind:'change',path:'Demo mapping',message:'Generic controls use CustomDJ hot cues, transport or mixer assignments. These are editable demonstration settings. They do not reproduce the original firmware.'})
 return true
}
