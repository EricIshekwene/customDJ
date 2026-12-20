// Dossier artwork belongs to the donor, even in a remapped slot. Blank
// strings reserve an intentionally bare face. Indicator lamps are distinct.
export function capArtwork(q){
 if(!['button','performance_pad'].includes(q.type))return
 const face=q.cap_face||{}
 return [q.cap_text,q.cap_icon,face.text,face.icon,q.cap_letter].find(v=>typeof v==='string'&&v.trim())?.trim()
}
