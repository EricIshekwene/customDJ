import {capArtwork} from './print-spec.js'
import {existsSync,readFileSync} from 'node:fs'
import {basename} from 'node:path'
import {auditBytes} from './print-check.js'
let required=0,count=0,integral=0,errors=0
for(const path of process.argv.slice(2)){
 const doc=new URL('../../device-dossiers/'+basename(path,'.glb')+'/dossier.json',import.meta.url)
 const dossier=existsSync(doc)?JSON.parse(readFileSync(doc)):null
 const spec=dossier&&['top','left','right','front','rear'].flatMap(k=>dossier[k+'_panel']?.controls||[]).map(q=>({id:q.id,capArtwork:capArtwork(q,basename(path,'.glb'))}))
 const data=readFileSync(path)
 const a=auditBytes(data,spec)
 required+=a.required
 count+=a.count;integral+=a.integral;errors+=a.errors.length
 if(a.errors.length)console.log(basename(path),a.errors.length,a.errors.slice(0,2))
}
console.log({count,required,integral,errors})
if(errors)process.exitCode=1
