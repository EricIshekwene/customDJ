// Dossier artwork belongs to the donor, even in a remapped slot. Blank
// strings reserve an intentionally bare face. Lit words count. Bare indicator lamps do not.
// The Performer tooling in model/keys.py prints the two stem selectors
// directly from their tooling IDs, even on earlier dossiers without cap_text.
export function faceText(q,device){
 if(device==='rane-performer'&&/^deck_(left|right)\.(acapella|instrumental)$/.test(q.id))
   return q.id.split('.')[1].toUpperCase()
 return typeof q.cap_text==='string'?q.cap_text:undefined
}
export function capArtwork(q,device){
 if(!['button','performance_pad'].includes(q.type)&&!(q.type==='led_meter'&&['indicator_text','indicator lit_legend'].includes(q.style)))return
 const face=q.cap_face||{}
 return [faceText(q,device),q.cap_icon,face.text,face.icon,q.cap_letter,q.icon_print,q.cap_icon_print].find(v=>typeof v==='string'&&v.trim())?.trim()
}
