// Manufacturer prefixes differ between dossiers and the reference library.
// Only match a complete slug, once, with known name changes called out explicitly.
export function matchRoadmap(plan,ids){
 const aliases={'native-instruments-traktor-kontrol-s4-mk3':'traktor-s4-mk3','hercules-djcontrol-inpulse-500':'inpulse-500'}
 const options=[...ids].sort((a,b)=>b.length-a.length)
 const matched=new Map(),used=new Set()
 for(const id of [...plan.done,...plan.devices.map(d=>d.id)]){
   const key=aliases[id]||options.find(v=>id===v||id.endsWith('-'+v))
   if(!key||!options.includes(key)||used.has(key))continue
   matched.set(id,key);used.add(key)
 }
 return matched
}
