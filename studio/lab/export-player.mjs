import {readFile,writeFile} from 'node:fs/promises'
import {join} from 'node:path'
import {sharePage} from './handoff.js'
import {indexCatalog} from './project.js'
const site=join(process.env.OUT||'dist','BuilderV3')
const file=p=>readFile(join(site,p))
const [id='studio-mix',output=join(site,'examples',id+'.html')]=process.argv.slice(2)
const design=JSON.parse(await file('examples/'+id+'.json'))
const page=await sharePage(indexCatalog(JSON.parse(await file('catalog.json'))),design,file)
await writeFile(output,new Uint8Array(await page.arrayBuffer()))
console.log(id,page.size,'bytes')
