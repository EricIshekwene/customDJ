import {readFileSync} from 'node:fs'
import {wallOpening} from './walls.js'
// One independent snapshot per reviewed device. Tuple entries are the template,
// installed part, resolved wall opening and unresolved wall control counts.
export const inventory=JSON.parse(readFileSync(new URL('inventory.json',import.meta.url)))
export function inventoryRow(d){
 const wall=d.parts.filter(p=>p.face!=='top')
 const resolved=wall.filter(p=>wallOpening(p)).length
 return [d.templateCount,d.parts.length,resolved,wall.length-resolved]
}
const sum=i=>Object.values(inventory).reduce((n,a)=>n+a[i],0)
export const counts={devices:Object.keys(inventory).length,templates:sum(0),parts:sum(1)}
export const openingsExpected=sum(2),unsupportedExpected=sum(3)
