import {readFileSync, writeFileSync, existsSync} from 'node:fs'
import {join} from 'node:path'
const read=p=>JSON.parse(readFileSync(p,'utf8'))
const esc=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;')
const num=n=>Number.isFinite(n)?n.toLocaleString('en-US'):'—'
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
 plan.done.forEach(match)
 const demo=rows.find(m=>m.id==='studio-mix')
 const has=p=>existsSync(join(site,p))
 const dispatch='checks/studio-mix.interaction.json'
 const controls=has(dispatch)?read(join(site,dispatch))[0]:null
 const active=controls?.rows.filter(p=>p.role).length
 const baseline=['rane-performer','rane-four','reloop-ready'].map(k=>byId.get(k)).filter(Boolean)
 const differences={
   'rane-performer':'I moved the overhead light off the reflective lens in the inspection scene. The circular display and its geometry stayed the same.',
   'rane-four':'SCALE DN, SAVE and RESET are back on the panel. The two BEAT markings clear the joystick dots.',
   'reloop-ready':'The parameter keys now share one caption per function. Six FX selectors have separate printed strips.'
 }
 const fileLink=(path,title)=>has(path)?`<a download href="${path}">${title}</a>`:''
 function pair(m){
   const path='progress/'+m.id
   return has(path+'-before-crop.png')&&has(path+'-after-crop.png')?`<section class="pair">${['before','after'].map(k=>`<figure><figcaption>${k==='before'?'Earlier view':'Current view'}</figcaption><a href="${path}-${k}-crop.png"><img loading="lazy" alt="${esc(m.title)} ${k}" src="${path}-${k}-crop.png"></a></figure>`).join('')}</section>`:''
 }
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
 <title>CustomDJ · Build review</title>
 <style>
 *{box-sizing:border-box}body{background:#f6f7fa;color:#161c28;margin:0;font:16px/1.5 -apple-system,BlinkMacSystemFont,sans-serif}main{height:100dvh;overflow:auto;scroll-padding-top:14px}article{max-width:1040px;margin:auto;padding:24px clamp(16px,5vw,56px) 80px}
 nav,section{display:flex;gap:18px;flex-wrap:wrap}nav b{margin-right:auto}a{color:#214ec3;text-underline-offset:3px}h1{font-size:clamp(32px,5vw,50px);letter-spacing:-.045em;margin:42px 0 4px;line-height:1.1}h2{margin:36px 0 10px;letter-spacing:-.025em}p{margin:10px 0 18px;color:#445065}
 section{margin:24px 0;gap:10px}div{background:white;padding:16px;border-radius:13px;flex:1 1 150px}small{font-size:14px;color:#445065}strong{display:block;font-size:26px;margin:6px 0 0}i{font-style:normal;font-size:18px;color:#5c6878}aside{margin-top:8px;background:#e9edf5;border-radius:8px;overflow:hidden}aside b{display:block;height:6px;background:#2752cd}
 li{margin:12px 0}ol{padding-left:1.3em}details{border-top:1px solid #d7dce5}summary{cursor:pointer;padding:12px 0;font-weight:550}span{float:right;color:#46546d;font-weight:400;font-variant-numeric:tabular-nums}details[open]{clear:both}details p{clear:both}summary:hover{color:#214ec3}
 figure{margin:0;flex:1 1 210px}figure img,.hero{display:block;width:100%;border-radius:10px}figcaption{color:#445065;font-size:14px;margin:4px 0}section.pair{margin:8px 0 20px}.demo{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);align-items:center;padding:0;background:#151c27;color:#fff;overflow:hidden;border-radius:18px}.demo img{border-radius:0;object-fit:cover;height:100%}.demo div{background:none;padding:22px}.demo h2{margin:0}.demo p{font-size:15px;color:#d7dfef}.demo a{color:#eff4ff}.demo a.primary{background:#bdf9dd;color:#11291d;text-decoration:none;font-weight:600;padding:10px 16px;display:inline-block;border-radius:9px;margin-right:12px}summary{overflow:auto}details[open] summary{color:#163f9e}.downloads{gap:10px 20px;margin:14px 0;font-size:15px} @media(max-width:760px){.demo{grid-template-columns:1fr}.demo img{max-height:260px}span{float:none;display:block}}
 </style><body><main><article><nav><b>CustomDJ &nbsp; / &nbsp; V3</b><a href="./">Builder</a><a href="inspect.html">Inspect</a><a href="#catalog">Catalog</a></nav>
 <h1>Build review</h1><p>Local build · ${num(cat.counts.templates)} part templates from ${byId.size} presets, plus ${hybrids.length} custom assemblies. Counts refresh when the inspection index is rebuilt.</p>
 ${demo&&demo.folder?`<div class="demo"><a href="./#studio-mix"><img class="hero" src="${demo.folder}/front-left.jpg" alt="Studio Mix from the front left"></a><div><h2>Studio Mix</h2><p>Performer decks, FLX4 transport keys and an S11 mixer on one panel, with two raised CDJ displays.</p><a class="primary" href="./#studio-mix">Open builder</a> ${link(demo)}</div></div>`:''}
 <section>${metric('Camera views captured',views,10*rows.length)}${metric('Parts inspected',count,parts)}${metric('Assemblies inspected',rows.length-pending.length,rows.length)}${metric('Roadmap entries built',matched,total)}</section>
 <p>Each installation counts separately. An inspection records what the reviewer saw. Issues can remain open after all parts have been viewed.</p>
 <h2>Phase 1 · Reference models</h2>
 <p>${sum(baseline,inspected)} of ${sum(baseline,m=>m.parts||0)} mounted parts inspected. Expand a row for matching close-ups. Each model has three independent reference checks.</p>
 ${baseline.map(m=>`<details><summary>${esc(m.title)} <span>${current(m)?.viewsPassed??0}/3 views passed · ${current(m)?.topP90mm??'—'} mm</span></summary><p>${differences[m.id]}</p>${pair(m)}<p><a href="./#preset/${m.id}">Open preset</a> · ${link(m)} inspection · ${num(inspected(m))} parts inspected</p></details>`).join('')}
 <p>Millimetres show the 90th percentile error in the top view. This measures the marked locations. It does not guarantee exact dimensions or finishes.</p>
 <h2>Phase 2 · Build and play</h2>
 ${controls?`<p>Studio Mix has ${num(controls.summary.total)} parts. ${num(controls.summary.routed)} operate controls, ${num(active-controls.summary.routed)} have display assignments and ${num(controls.summary.total-active)} are visual only. The two platters also contain live displays. ${controls.summary.layout?'The layout passes the clearance checks.':'Review layout warnings.'}</p>`:''}
 <p>Choose <b>Play</b>, then <b>Top</b>. Use Browse above either large display to load a local track. Click its lower waveform to seek. Use the matching platter, cue key, pitch slider and crossfader. Edit or swap parts in Design. The 3D file shows a fixed example track. Open the editable design for playback.</p>
 <nav class="downloads"><a href="./#studio-mix">Play or edit</a><a href="./#blank">Start blank</a><a href="./#preset/rane-performer">Start from Performer</a>${['json','glb','blend','step','display.step','wall.step'].map((ext,i)=>fileLink('examples/studio-mix.'+ext,['Design JSON','3D model','Blender','Case STEP','Display STEP','Walls STEP'][i])).join('')}</nav>
 <p>These CAD studies include inferred openings. Check against hardware and engineering drawings before fabrication.</p>
 <details><summary>Studio Mix · Assembly views</summary><section class="pair">${[['shell','Empty case'],['surface','Machined panels'],['hero','Assembled'],['back','Rear connections']].map(([k,label])=>`<figure><figcaption>${label}</figcaption><a href="progress/studio-mix-${k}.jpg"><img loading="lazy" alt="${label}" src="progress/studio-mix-${k}.jpg"></a></figure>`).join('')}</section></details>
 <details><summary>Where the models still differ</summary>
 <p>In the wider catalog, dark rear sockets and pale keys can be hard to read at an angle. The ONE lacks two switch headings. The Seventy-Two MKII echo knob is gray where the reference shows blue. The Xone lacks some slot screws and filter symbols. The Inpulse 200 cable ends at the case.</p>
 <p>On turntables, the clamp covers the spindle and the tonearm obscures its lock and rest from some angles. Use the parts list to select these fittings. All installed controls have inspection views. Only assigned controls drive playback.</p>
 <p>See the per-model notes below for details. ${has('checks/phase-review.json')?'<a href="checks/phase-review.json">Download inspection data</a>':''}</p></details>
 <h2>Remaining project work</h2><ol start="3">
 <li><b>Finish the editor.</b> Test trackpad navigation, linked edits, custom dimensions, finishes, skins, engraving and one-click repairs. Mark visual-only controls clearly. Check earlier saved designs and the handoff of a design to another DJ.</li>
 <li><b>Expand in batches.</b> Give every new donor the same placement, artwork, playback and mounted-part checks. Retest shared parts inside a mixed build. Keep private references local.</li>
 <li><b>Prepare a demo.</b> Test a clean browser session on Mac, including loading time and memory, and package a versioned rollback. Keep estimates separate from quotes. Physical manufacturing needs independent engineering checks.</li></ol>
 <h2>Reference checks · ${misses.length} to investigate</h2>
 <p>${sum(rows.filter(m=>m.stock),m=>current(m)?.viewsPassed||0)} of ${3*byId.size} reference views passed. Camera calibration, top placement and test landmarks are checked separately. Expand a row for the failed criteria.</p>
 ${misses.map(m=>`<details><summary>${esc(m.title)} <span>${current(m)?.viewsPassed||0} / 3</span></summary><p>${current(m)?.views.filter(v=>!v.passed).map(v=>esc(v.name)+' · '+v.rmsPx+' px against '+v.limitPx+' px · '+esc(v.failures.join(', '))).join('<br>')||'Check current reference evidence.'}</p><p>${link(m)} ↗</p></details>`).join('')}
 ${hidden.map(m=>'<p>Inspect under cover or in an exploded view on '+link(m)+' · '+m.hidden+' hidden.</p>').join('')}
 <h2>Awaiting inspection · ${pending.length}</h2><p>Expand a model to open its inspection page. The count shows installed parts reviewed on the current model.</p>
 ${queue(pending.sort((a,b)=>Number(a.stock)-Number(b.stock)))}
 <h2>Inspection notes · ${rows.length-pending.length}</h2>${queue(rows.filter(complete))}
 <h2 id="catalog">Original catalog · ${total-matched} remaining</h2>
 <p>The plan lists ${plan.done.length} original benchmarks and ${plan.devices.length} additional entries. The final batch includes individual parts. Linked entries have a current model.</p>
 ${backlog.join('')}</article></main></body></html>`)
}
