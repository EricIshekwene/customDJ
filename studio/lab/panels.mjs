import {join} from 'node:path'
import {readFileSync,writeFileSync} from 'node:fs'
import {study} from '../catalog/export.mjs'
import {build} from '../catalog/build.mjs'
import {recipe,indexCatalog} from './project.js'
const db=indexCatalog(build())
const plans=[...db.devices.keys()].map(id=>({id,plan:study(recipe(id),db)}))
for(const id of ['rig-io','motor-four','split-decks']){
 const source=join(process.env.OUT,'BuilderV3','examples',id+'.json')
 plans.push({id,plan:study(JSON.parse(readFileSync(source,'utf8')),db)})
}
writeFileSync(join(process.env.SCR,'plans.json'),JSON.stringify(plans))
