import test from 'node:test'
import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'
import {createCanvas} from '@napi-rs/canvas'
import {build} from '../catalog/build.mjs'
import {compile,validate,indexCatalog,recipe} from './project.js'
import {edition} from './editions.js'
import {delivery,sharePage} from './handoff.js'
import {statusOf,pigment,patterns,linkedEdit} from './personalize.js'
import {opposite} from './paired.js'
import {capFits} from './key-art.js'
import {matchRoadmap} from './roadmap.js'
import {checkLayout} from '../catalog/fit.js'
import {openings} from './plate.js'
import {verticalPanels} from '../catalog/panels.js'
const db=indexCatalog(build())
const reload=design=>compile(db,validate(db,JSON.parse(JSON.stringify(design))))
const panel=edition(db,'afterhours')

test('Afterhours fits the three measured sources, screen, wall connectors and patterned faceplate',()=>{
 const b=reload(panel)
 assert.equal(b.parts.length,120)
 assert.deepEqual(statusOf(b.parts),{Playable:62,Display:1,'Visual only':57})
 assert.ok(checkLayout(b).ok)
 assert.equal(b.look.pattern,'Contour')
 assert.equal(opposite(b,b.parts.find(p=>p.role==='deck_left.cue')).role,'deck_right.cue')
 assert.equal(b.parts.filter(p=>p.face!=='top').length,22)
 assert.deepEqual([openings(b),...verticalPanels(b)].flatMap(plan=>plan.skipped),[])
 assert.deepEqual(delivery(db,panel).paths.sort(),['models/ddj-flx4.glb','models/djm-250mk2.glb','models/djm-450.glb'])
})

test('paired moves preserve offsets and collisions cannot partially change a design',()=>{
 const b=reload(panel),p=b.parts.find(p=>p.role==='deck_left.cue'),q=opposite(b,p)
 const prev=JSON.stringify(panel)
 const c=linkedEdit(db,panel,b,p,{paint:'Mint',x:p.x+.3,y:p.y+.2},true)
 const d=reload(c)
 const [a,z]=[p,q].map(x=>d.parts.find(v=>v.id===x.id))
 assert.equal(a.paint,'Mint')
 assert.equal(z.paint,'Mint')
 assert.ok(Math.abs(z.x-q.x+.3)<.01&&Math.abs(z.y-q.y-.2)<.01)
 const wheel=b.parts.find(p=>p.role==='deck_left.jog')
 assert.throws(()=>linkedEdit(db,panel,b,p,{x:wheel.x,y:wheel.y},true))
 assert.equal(JSON.stringify(panel),prev)
})

test('panel finishes produce distinct pixels, reject unsafe or invalid style values and reload old designs',()=>{
 const renders=new Set()
 for(const pattern of patterns){
   const d=reload({...panel,look:{...panel.look,pattern}})
   const c=createCanvas(280,180),ctx=c.getContext('2d')
   pigment(ctx,280,180,d)
   renders.add(c.toBuffer('image/png').toString('base64'))
 }
 assert.equal(renders.size,patterns.length)
 for(const patch of [{scale:Infinity},{scale:0},{pattern:'unavailable'},{accent:'red'},{accent:'#fff000000'},{url:'x'}])
  assert.throws(()=>validate(db,{...panel,look:{...panel.look,...patch}}))
 const old=recipe('ddj-flx4')
 delete old.look
 assert.equal(reload(old).id,'ddj-flx4')
 assert.throws(()=>validate(db,{...old,look:panel.look}))
})

test('portable handoff escapes captions, embeds only referenced models, and reconstructs exact slots',async()=>{
 const next={...panel,name:'</script><i>demo</i>',song:'not for handoff'}
 const seen=[]
 const read=p=>{
   seen.push(p)
   if(['index.html','ui.css'].includes(p))return readFileSync('lab/'+p)
   if(p==='player.js')return Buffer.from('/* </script> */')
   return new Uint8Array(25005).fill(241)
 }
 const html=await (await sharePage(db,next,read)).text()
 assert.ok(!html.includes(next.name)&&!html.includes(next.song))
 assert.doesNotMatch(html,/<script[^>]* src=|stylesheet" href=/)
 assert.equal(seen.filter(p=>p.endsWith('.glb')).length,3)
 const manifest=JSON.parse(Buffer.from(html.match(/id="handoff">([^<]+)</)[1],'base64'))
 assert.equal(manifest.design.name,next.name)
 const local=indexCatalog(manifest)
 const b=compile(local,validate(local,manifest.design))
 assert.deepEqual(b.parts.map(p=>[p.id,p.role]),reload(panel).parts.map(p=>[p.id,p.role]))
 assert.deepEqual(Buffer.from(html.match(/id="donor1">([^<]+)</)[1],'base64'),Buffer.alloc(25005,241))
})

test('generic MIDI keys reject transport graphics and silent relabeling of molded caps',()=>{
 assert.equal(capFits({capArtwork:'CUE'},'bank-1',''),false)
 assert.equal(capFits({capArtwork:'MENU'},'IN','deck_left.loop_in'),false)
 assert.equal(capFits({capArtwork:'play_pause'},'PLAY','deck_left.start_stop'),true)
 assert.equal(capFits({capArtwork:'VINYL'},'CUE','deck_right.cue'),false)
 assert.equal(capFits({capArtwork:'headphones'},'CUE','mixer.cue_ch1'),true)
 assert.equal(capFits({},'PLAY','deck_left.start_stop'),true)
})

test('the roadmap matches each available donor once, keeping variants independent',()=>{
 const plan=JSON.parse(readFileSync('../device-dossiers/roadmap/roadmap.json'))
 const measured=matchRoadmap(plan,db.devices.keys())
 assert.deepEqual(new Set(measured.values()),new Set(db.devices.keys()))
 assert.equal(measured.get('pioneer-dj-djm-v10-lf'),'djm-v10-lf')
 assert.equal(measured.get('pioneer-dj-djm-v10'),'djm-v10')
})

import {pairedSwap,swapFit} from './paired.js'
import {recolorKey} from './key-finish.js'
import {paints} from './project.js'

test('both halves of a swap must agree with their own fixed markings',()=>{
 const b=reload(panel),cue=b.parts.find(p=>p.role==='deck_left.cue')
 const mate=opposite(b,cue),donor=db.devices.get('ddj-flx4').byId.get('deck_left.cue')
 const bad={...b,parts:b.parts.map(p=>p===mate?{...p,src:{...p.src},caption:'SHIFT'}:p)}
 assert.equal(swapFit(db,b,cue,donor,true).ok,true)
 assert.equal(swapFit(db,bad,cue,donor).ok,true)
 assert.equal(swapFit(db,bad,cue,donor,true).ok,false)
 assert.throws(()=>pairedSwap(db,panel,bad,cue,donor),/fixed marking/)
})
test('paint preserves contrasting glyphs, transparent edges and bevel shading',()=>{
 for(const color of Object.values(paints).filter(Boolean)){
   const bytes=new Uint8ClampedArray(Array.from({length:100},(_,i)=>i<80?[22,23,26,255]:i<90?[36,37,40,255]:i<99?[220,232,243,255]:[0,0,0,0]).flat())
   assert.ok(recolorKey(bytes,color))
   assert.ok(Math.max(...[0,1,2].map(j=>Math.abs(bytes[j]-bytes[360+j])))>105)
   assert.notDeepEqual(bytes.slice(0,3),bytes.slice(320,323))
   assert.equal(bytes.at(-1),0)
 }
})

import {joinedCase} from './rack.js'
test('Highline positions 46 fittings and both tilted hoods on the same frame as their sources',()=>{
 const d=reload(edition(db,'highline'))
 assert.deepEqual([d.width,d.depth,d.height],[1069,480,96])
 assert.equal(d.parts.length,254)
 const walls=d.parts.filter(p=>p.face!=='top')
 assert.equal(walls.length,46)
 assert.equal(walls.filter(p=>p.face==='front').length,1)
 const mounts=openings(d)
 assert.equal(mounts.auxiliary.length,2)
 assert.ok(mounts.auxiliary.every(p=>p.rear>0&&p.front<d.depth))
 assert.equal([mounts,...mounts.auxiliary,...verticalPanels(d)].flatMap(p=>p.skipped).length,0)
 assert.ok(checkLayout(d).ok)
 assert.throws(()=>joinedCase(db,[{device:'rane-four',section:'Left deck'}]),/Whole panel/)
})
