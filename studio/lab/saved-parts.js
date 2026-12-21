// The control identity is stable across rebuilds. Resolve against the current
// catalog so obsolete or incomplete donors never appear in a new assembly.
export function savedParts(devices,read,write){
 const key=p=>p.device+'/'+p.id
 const available=new Map(devices.flatMap(d=>d.parts.map(p=>[key(p),p])))
 function keys(){
  const saved=read()
  return new Set(Array.isArray(saved)?saved.filter(k=>available.has(k)):[])
 }
 return {
  get:()=>[...keys()].map(k=>available.get(k)),
  has:p=>!!p&&keys().has(key(p)),
  toggle(p){
   if(!p||!available.has(key(p)))return false
   const next=keys(),id=key(p)
   if(next.has(id))next.delete(id)
   else return write([id,...next])
   return write([...next])
  },
 }
}
