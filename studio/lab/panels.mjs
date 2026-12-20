import {reshell} from './reshell.js'
import {join} from 'node:path'
import {readFileSync,writeFileSync} from 'node:fs'
import {study} from '../catalog/export.mjs'
import {build} from '../catalog/build.mjs'
import {recipe,indexCatalog} from './project.js'
const db=indexCatalog(build())
const adapted=process.argv.includes('--adapted')
const plans=adapted?[...db.devices.keys()].map(id=>{const {next,moved,offset}=reshell(db,recipe(id));return {id,plan:{...study(next,db),adaptation:{from:id,moved,offset}},recipe:next}}):[...db.devices.keys()].map(id=>({id,plan:study(recipe(id),db)}))
if(!adapted)for(const id of ['rig-io','motor-four','split-decks','vinyl-pair','ivory','four-decks']){
 const source=join(process.env.OUT,'BuilderV3','examples',id+'.json')
 plans.push({id,plan:study(JSON.parse(readFileSync(source,'utf8')),db)})
}
writeFileSync(join(process.env.SCR,adapted?'adapted.json':'plans.json'),JSON.stringify(plans))
