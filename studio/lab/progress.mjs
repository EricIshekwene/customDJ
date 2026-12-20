import {readFileSync, writeFileSync} from 'node:fs'
import {join} from 'node:path'
const read=p=>JSON.parse(readFileSync(p,'utf8'))
const esc=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;')
const num=n=>n.toLocaleString('en-US')
const sum=(a,f)=>a.reduce((s,x)=>s+f(x),0)
export function progress(site,rows){
 const plan=read(new URL('../../device-dossiers/roadmap/roadmap.json',import.meta.url))
 const cat=read(join(site,'catalog.json'))
 const grades=read(join(site,'checks/index.json'))
 const byId=new Map(rows.filter(m=>m.stock).map(m=>[m.id,m]))
 const aliases={'native-instruments-traktor-kontrol-s4-mk3':'traktor-s4-mk3','hercules-djcontrol-inpulse-500':'inpulse-500'}
 const used=new Set()
 function match(id){
  const k=aliases[id]||[...byId.keys()].filter(v=>id===v||id.endsWith('-'+v)).sort((a,b)=>b.length-a.length)[0]
  if(!byId.has(k)||used.has(k))return
  used.add(k)
  return byId.get(k)
 }
 const benchmarks=plan.done.map(match).filter(Boolean)
 const batches=Object.groupBy(plan.devices,d=>d.batch)
 const backlog=Object.entries(batches).map(([batch,list])=>{
  const entries=list.map(d=>({...d,row:match(d.id)}))
  const ready=entries.filter(d=>d.row).length
  return `<details><summary>${batch} · ${esc(list[0].theme)} <span>${ready} / ${list.length}</span></summary><p>${entries.map(d=>d.row?link(d.row):esc(d.model)).join(' · ')}</p></details>`
 })
 const matched=used.size,total=plan.devices.length+plan.done.length
 const inspected=m=>m.sheets?.count||0
 const complete=m=>!!m.parts&&inspected(m)===m.parts
 const current=m=>m.hash&&grades[m.id]?.modelSha256===m.hash?grades[m.id]:null
 const misses=rows.filter(m=>m.stock&&(!current(m)||current(m).viewsPassed<3))
 const hidden=rows.filter(m=>m.hidden>0)
 const pending=rows.filter(m=>!complete(m))
 const hybrids=rows.filter(m=>!m.stock)
 function link(m){return `<a href="inspect.html#${encodeURIComponent(m.id)}">${esc(m.title)}</a>`}
 function queue(list){return list.map(m=>`<details><summary>${esc(m.title)} <span>${num(inspected(m))} / ${num(m.parts||0)}</span></summary>
 <p>${m.stock?'Preset':'Custom assembly'} · ${m.views?.length||0} angles · ${m.hidden||0} hidden · ${link(m)} ↗</p>
 ${(m.sheets?.notes||[]).map(n=>'<p>'+esc(n.observation)+'</p>').join('')}</details>`).join('')}
 const views=sum(rows,m=>m.views?.length||0),count=sum(rows,inspected),parts=sum(rows,m=>m.parts||0)
 const metric=(name,n,max)=>`<div><small>${name}</small><strong>${num(n)} <i>/ ${num(max)}</i></strong><aside aria-hidden="true"><b style="width:${100*n/Math.max(max,1)}%"></b></aside></div>`
 writeFileSync(join(site,'progress.html'),`<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
 <title>CustomDJ · Completion plan</title>
 <style>
 *{box-sizing:border-box}body{background:#f6f7fa;color:#161c28;margin:0;font:16px/1.5 -apple-system,BlinkMacSystemFont,sans-serif}main{height:100dvh;overflow:auto;scroll-padding-top:14px}article{max-width:1040px;margin:auto;padding:24px clamp(16px,5vw,56px) 80px}
 nav,section{display:flex;gap:18px;flex-wrap:wrap}nav b{margin-right:auto}a{color:#214ec3;text-underline-offset:3px}h1{font-size:clamp(32px,5vw,50px);letter-spacing:-.045em;margin:42px 0 4px;line-height:1.1}h2{margin:36px 0 10px;letter-spacing:-.025em}p{margin:10px 0 18px;color:#445065}
 section{margin:24px 0;gap:10px}div{background:white;padding:16px;border-radius:13px;flex:1 1 150px}small{font-size:14px;color:#445065}strong{display:block;font-size:26px;margin:6px 0 0}i{font-style:normal;font-size:18px;color:#5c6878}aside{margin-top:8px;background:#e9edf5;border-radius:8px;overflow:hidden}aside b{display:block;height:6px;background:#2752cd}
 li{margin:12px 0}ol{padding-left:1.3em}details{border-top:1px solid #d7dce5}summary{cursor:pointer;padding:12px 0;font-weight:550}span{float:right;color:#46546d;font-weight:400;font-variant-numeric:tabular-nums}details[open]{clear:both}details p{clear:both}summary:hover{color:#214ec3}
 </style><body><main><article><nav><b>CustomDJ &nbsp; / &nbsp; V3</b><a href="./">Builder</a><a href="inspect.html">Inspect</a><a href="#catalog">Catalog</a></nav>
 <h1>Completion plan</h1><p>Local build · ${num(cat.counts.templates)} part templates from ${byId.size} presets, plus ${hybrids.length} custom assemblies. Counts refresh when the inspection index is rebuilt.</p>
 <section>${metric('Camera views captured',views,10*rows.length)}${metric('Parts inspected',count,parts)}${metric('Assemblies inspected',rows.length-pending.length,rows.length)}${metric('Roadmap entries built',matched,total)}</section>
 <p>Each installation counts separately. An inspection records what the reviewer saw. Issues can remain open after all parts have been viewed.</p>
 <h2>First inspection findings</h2>
 <p>Both Performer displays were visible from above in the <a href="./#preset/rane-performer">live editor</a>. The exported model showed white reflections in the overhead test. Compare the lighting and lens materials before changing the screen geometry. The Ready needs shared captions for the parameter arrows and clearer FX labels. On the Four, correct SCALE ON to SCALE DN and separate the BEAT labels from the joystick markings.</p>
 <h2>What to finish first</h2><ol>
 <li><b>Check the reference models.</b> Review ${benchmarks.concat(byId.get('rane-performer')).filter(Boolean).map(link).join(', ')}. Compare the assembled controls with source photos, including pressed buttons and active displays. Fix shared parts first and recheck every affected build.</li>
 <li><b>Prove a custom build works.</b> Start with a blank panel and repeat from a preset. Combine Performer platters, a DJM-S11 mixer section and FLX4 transport keys. Check clearance, cost, undo and assignments. Load music and test cue, jog, tempo, displays and the mix. Save, reopen and compare the exported model with the editor.</li>
 <li><b>Finish the editor.</b> Test trackpad navigation, linked edits, custom dimensions, finishes, skins, engraving and one-click repairs. Mark visual-only controls clearly. Check earlier saved designs and the handoff of a design to another DJ.</li>
 <li><b>Expand in batches.</b> Give every new donor the same placement, artwork, playback and mounted-part checks. Retest shared parts inside a mixed build. Keep private references local.</li>
 <li><b>Prepare a demo.</b> Test a clean browser session on Mac, including loading time and memory, and package a versioned rollback. Keep estimates separate from quotes. Physical manufacturing needs independent engineering checks.</li></ol>
 <h2>Reference checks · ${misses.length} to investigate</h2>
 <p>Check camera alignment and lens distortion before moving controls. Numbers show views within tolerance.</p>
 ${misses.map(m=>`<details><summary>${esc(m.title)} <span>${current(m)?.viewsPassed||0} / 3</span></summary><p>${current(m)?.views.filter(v=>!v.passed).map(v=>esc(v.name)+' · '+v.rmsPx+' px against '+v.limitPx+' px').join('<br>')||'Check current reference evidence.'}</p><p>${link(m)} ↗</p></details>`).join('')}
 ${hidden.map(m=>'<p>Inspect under cover or in an exploded view on '+link(m)+' · '+m.hidden+' hidden.</p>').join('')}
 <h2>Awaiting inspection · ${pending.length}</h2><p>Expand a model to open its inspection page. The count shows installed parts reviewed on the current model.</p>
 ${queue(pending.sort((a,b)=>Number(a.stock)-Number(b.stock)))}
 <h2>Inspection notes · ${rows.length-pending.length}</h2>${queue(rows.filter(complete))}
 <h2 id="catalog">Original catalog · ${total-matched} remaining</h2>
 <p>The plan lists ${plan.done.length} original benchmarks and ${plan.devices.length} additional entries. The final batch includes individual parts. Linked entries have a current model.</p>
 ${backlog.join('')}</article></main></body></html>`)
}
