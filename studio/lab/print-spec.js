// Dossier artwork belongs to the donor, even in a remapped slot. Blank
// strings reserve an intentionally bare face. Lit words count. Bare indicator lamps do not.
export function capArtwork(q){
 if(!['button','performance_pad'].includes(q.type)&&!(q.type==='led_meter'&&['indicator_text','indicator lit_legend'].includes(q.style)))return
 const face=q.cap_face||{}
 return [q.cap_text,q.cap_icon,face.text,face.icon,q.cap_letter,q.icon_print,q.cap_icon_print].find(v=>typeof v==='string'&&v.trim())?.trim()
}
