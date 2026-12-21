import {createHash} from 'node:crypto'
import {matchRoadmap} from './roadmap.js'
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
 const used=matchRoadmap(plan,byId.keys())
 const match=id=>byId.get(used.get(id))
 const byVersion=new Map(cat.devices.map(d=>[d.id,d.earlier]))
 const additions=Array.from(byId.values()).filter(m=>byVersion.has(m.id)&&byVersion.get(m.id)!=='original')
 const rig=rows.find(m=>m.id==='highline')
 const late=rows.find(m=>m.id==='afterhours')
 const demo=rows.find(m=>m.id==='studio-mix')
 const has=p=>existsSync(join(site,p))
 const archive=has('archive/index.json')?read(join(site,'archive/index.json')):[]
 const editable=archive.filter(r=>r.parts)
 const results=has('checks/studies.json')?new Map(read(join(site,'checks/studies.json')).map(r=>[r.id,r])):new Map()
 const tested=editable.length>0&&editable.every(r=>results.get(r.id)?.components===r.parts&&results.get(r.id)?.layout)
 const picker=has('checks/picker.json')?read(join(site,'checks/picker.json'))?.totals:null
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
   if(has(path+'-change.jpg'))return `<figure><a href="${path}-change.jpg"><img style="width:100%" loading="lazy" alt="${esc(m.title)} comparison" src="${path}-change.jpg"></a></figure>`
   return has(path+'-before-crop.png')&&has(path+'-after-crop.png')?`<section class="pair">${['before','after'].map(k=>`<figure><figcaption>${k==='before'?'Earlier view':'Current view'}</figcaption><a href="${path}-${k}-crop.png"><img loading="lazy" alt="${esc(m.title)} ${k}" src="${path}-${k}-crop.png"></a></figure>`).join('')}</section>`:''
 }
 const batches=Object.groupBy(plan.devices,d=>d.batch)
 const studies=new Map(archive.map(d=>[d.id,d]))
 const started=editable.filter(s=>s.start)
 const studyChecks=has('checks/study-views.json')?read(join(site,'checks/study-views.json')):{}
 const checkedStarts=started.filter(d=>studyChecks[d.id]&&studyChecks[d.id].recipe===createHash('sha256').update(readFileSync(join(site,'archive',d.id+'.json'))).digest('hex'))
 const inventory=has('checks/sources.json')?read(join(site,'checks/sources.json')):null
 const scan=inventory&&archive.length===inventory.totals.remaining&&archive.every(d=>inventory.entries[d.id])?inventory.totals:null
 const backlog=Object.entries(batches).map(([batch,list])=>{
  const entries=list.map(d=>({...d,row:match(d.id)}))
  const ready=entries.filter(d=>d.row).length
  return `<details><summary>${batch} · ${esc(list[0].theme)} <span>${ready} / ${list.length}</span></summary><p>${entries.map(d=>d.row?link(d.row):studies.get(d.id)?.parts?`<a href="./#study/${d.id}">${esc(d.model)} study</a>`:esc(d.model)+' (reference)').join(' · ')}</p></details>`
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
 .rack{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(164px,100%),1fr))}.rack a{padding:10px;background:#fff;border-radius:14px;text-decoration:none}.rack img{width:100%;height:132px;object-fit:contain;display:block;margin-bottom:8px}.rack small{display:block}.rack a:hover{box-shadow:0 0 0 2px #6084eb} .rack b{font-size:15px}
 </style><body><main><article><nav><b>CustomDJ &nbsp; / &nbsp; V3</b><a href="./">Builder</a><a href="inspect.html">Inspect</a><a href="#library">Library</a><a href="#editor">Editor</a><a href="#catalog">Catalog</a></nav>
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
 ${rows.some(m=>m.alternate)?`<p>In <a href="inspect.html#${rows.find(m=>m.alternate&&m.id==='ddj-flx10')?.id||rows.find(m=>m.alternate).id}">Inspect</a>, ${rows.filter(m=>m.alternate).length} assemblies let you switch between the Blender render and the browser view of the same part. The numbered sheets identify the reviewed camera set.</p>`:''}
 <h2 id="library">Phase 3 · Measured library</h2>
 <p>${matched} of ${total} entries have a 3D preset. The builder uses the modeled parts from each measured preset. Choose a model to see the changes and measurements.</p>
 <section class="rack">${additions.map(m=>`<a href="./#preset/${m.id}"><img loading="lazy" src="thumbs/${m.id}-hero.webp" alt=""><b>${esc(m.title)}</b><small>${m.parts} parts</small></a>`).join('')}</section>
 ${additions.map(m=>`<details><summary>${esc(m.title)} <span>${current(m)?.viewsPassed??0} reference views · ${current(m)?.topP90mm??'—'} mm</span></summary>${pair(m)}<p>${num(inspected(m))} of ${m.parts} mounted parts inspected in groups of twelve. The millimetre figure is the 90th percentile error in the top view.</p><nav class="downloads"><a href="./#preset/${m.id}">Edit</a>${link(m)}${byVersion.get(m.id)==='draft'?'<a href="review.html#compare/'+m.id+'">Compare Blender passes</a>':''}${fileLink('blender/'+m.id+'.blend','Blender')}${fileLink('cad/'+m.id+'.step','CAD study')}${fileLink('checks/'+m.id+'.json','Measurements')}</nav></details>`).join('')}
 <h3>Original layout studies</h3>
 <p>${editable.length} layouts use substitute parts. ${tested?'Each passed an assembly test in the editor engine. ':''}These layouts still need independent measurements and visual inspection. The other ${archive.length-editable.length} entries are reference only. Only the measured library supplies parts.</p>
 <nav class="downloads"><a href="./#studies">Browse layout studies</a><a href="#catalog">See the full roadmap</a>${fileLink('progress/denon-dj-prime-4-guides.jpg','PRIME 4 lettering changes')}${fileLink('Plan.md','Build plan')}${tested?fileLink('checks/studies.json','Assembly checks'):''}</nav>
 ${started.length?`<h3 id="in-progress">First measurements · ${started.length} studies</h3>
 <p>The case width, depth and jog centers have been updated using specifications and scaled top views. Other positions are approximate. The diagrams show the parts that fit now, including substitute jogs. Open a study to review the fitted parts before editing.</p>
 <section class="rack">${started.map(d=>`<a href="./#study/${d.id}"><img loading="lazy" src="archive/${d.id}.webp" alt=""><b>${esc(d.model)}</b><small>${d.width} × ${d.depth} mm · ${d.start.tag==='pub'?'maker':'third party'}</small></a>`).join('')}</section>
 <details><summary>How the positions were checked</summary><p>Each jog center was fitted independently to a circular edge. Dimensions below are millimetres from the upper left of the case. The T10 manual gives 950 × 353 mm, correcting an earlier 800 × 400 mm estimate. The Party Mix Live reserves space at the back for its speaker grille.</p>
 ${started.map(d=>`<p><b>${esc(d.model)}</b> · ${d.start.jogs.map(([x,y],i)=>(i?'Right':'Left')+' ('+x+', '+y+')').join(' · ')}</p>`).join('')}</details>`:''}
 ${checkedStarts.length?`<details id="study-shots"><summary>Mounted parts · ${sum(checkedStarts,d=>d.parts)} in ${checkedStarts.length} studies</summary>
 <p>Open a numbered sheet to see each part from three directions. Each study has ten full views. The pictures show how substitute parts fit together. These studies remain outside the measured library.</p>
 ${checkedStarts.map(d=>{
   const r=studyChecks[d.id]
   return `<details><summary>${esc(d.model)} <span>${d.parts} parts</span></summary><p>${esc(r.notes)}</p><section class="pair">${['top','rear'].map(k=>`<figure><a href="${r.folder}/${k}.jpg"><img loading="lazy" src="${r.folder}/${k}.jpg" alt="${esc(d.model)} ${k}"></a></figure>`).join('')}</section>
   <nav class="downloads"><b>Parts</b>${r.pages.map((src,i)=>`<a href="${src}">${1+12*i}–${Math.min(12*i+12,d.parts)}</a>`).join('')}</nav>
   <nav class="downloads"><b>Views</b>${r.views.map(k=>`<a href="${r.folder}/${k}.jpg">${k.replace('-',' ')}</a>`).join('')}</nav></details>`
 }).join('')}</details>`:''}
 ${scan?`<p>${scan.indexed} of the ${scan.remaining} remaining entries have indexed local sources, including ${scan.manuals} with manuals and ${scan.topAndAngle} with images tagged as top and angled views. Each image still needs a visual check for the correct model, variant and angle. <a href="checks/sources.json">Source counts</a></p>`:''}
 <h2 id="editor">Phase 4 · Customize and share</h2>
 ${picker?.models===byId.size?`<div class="demo"><a href="./#pick/ddj-flx4"><img class="hero" loading="lazy" src="thumbs/ddj-flx4-top.webp" alt="Pick controls directly on the FLX4"></a><div><h2>Pick on model</h2><p>Start with a blank case. Click a control to add the full-size part. Choose a control by name or double-click it to zoom in. Use Focus part after picking a control on the image. Fit returns to the whole panel.</p><a class="primary" href="./#pick/ddj-flx4">Pick your first part</a></div></div>
 <p>In Inspect, select a component on any assembly and choose Pick for a new design. In an existing build, choose Add a part or Swap part, then Pick on model. Choose Save part to keep a control in Saved parts in this browser. A swap keeps the original assignment and checks the new footprint. All ${num(picker.parts)} installed parts across ${picker.models} source models are selectable. <a href="checks/picker.json">View checks</a>.</p>`:''}
 ${late?`<div class="demo"><a href="./#afterhours"><img class="hero" src="progress/afterhours-hero.jpg" alt="Afterhours with two FLX4 decks and a DJM-450"></a><div><h2>Afterhours</h2><p>A compact two-deck design with the 450 mixer and 250MK2 ports. Its cable hook needs a separate bracket and is omitted. The panel has a custom contour pattern.</p><a class="primary" href="./#afterhours">Try Afterhours</a> ${link(late)}</div></div>`:''}
 <nav class="downloads">${['html','json','glb','blend','step','wall.step'].map((ext,i)=>fileLink('examples/afterhours.'+ext,['Offline player','Editable design','3D model','Blender','Case STEP','Walls STEP'][i])).join('')}</nav>
 <p>In Design, pick a deck key and link A + B to paint, swap or move both controls together. Use Advanced for assignments and positions. In Play, Option-click a part to focus on it, then press Escape to return. Inspect locks the controls while you look around.</p>
 <p>Share saves a self-contained HTML player with demo tracks. Local music and MIDI settings stay on your Mac. The recipient can save an editable JSON file. Prices are estimates and playback supports four decks. Only assigned controls drive audio.</p>
 <details><summary>Afterhours · Assembly views</summary><section class="pair">${[['surface','Panel'],['top','Assembled'],['back','Rear']].map(([k,label])=>`<figure><figcaption>${label}</figcaption><a href="progress/afterhours-${k}.jpg"><img loading="lazy" alt="${label}" src="progress/afterhours-${k}.jpg"></a></figure>`).join('')}</section></details>
 ${rig?`<div class="demo"><a href="./#highline"><img class="hero" src="progress/highline-hero.jpg" alt="Highline assembly"></a><div><h2>Highline</h2><p>Two CDJ-3000 players and a DJM-A7 share a case. All 254 parts travel with their panels, including 46 front and rear fittings. In Combine, select Whole panel for each unit and check Include front and rear connections.</p><a class="primary" href="./#highline">Open Highline</a> ${link(rig)}</div></div>
 <nav class="downloads">${['html','json','glb','blend','step','wall.step','display.step'].map((ext,i)=>fileLink('examples/highline.'+ext,['Offline player','Editable design','3D model','Blender','Case STEP','Walls STEP','Screens STEP'][i])).join('')}</nav>
 <details><summary>Highline · Assembly views</summary><section class="pair">${[['first','Before label clearance'],['surface','Panel'],['top','Assembled'],['back','Rear']].map(([k,label])=>`<figure><figcaption>${label}</figcaption><a href="progress/highline-${k}.jpg"><img loading="lazy" alt="${label}" src="progress/highline-${k}.jpg"></a></figure>`).join('')}</section></details>`:''}
 <h2>Remaining project work</h2><ul>
 <li>Measure and inspect the remaining ${total-matched} entries, including individual components. Check the new parts again in mixed designs.</li>
 <li>Resolve outstanding reference discrepancies and test browser navigation with a physical trackpad. Review saved designs on a second machine.</li>
 <li>Prepare a versioned public demo after performance and compatibility testing. Manufacturing requires independent engineering checks.</li></ul>
 <h2>Reference checks · ${misses.length} to investigate</h2>
 <p>${sum(rows.filter(m=>m.stock),m=>current(m)?.viewsPassed||0)} of ${sum(rows.filter(m=>m.stock),m=>Math.max(3,current(m)?.views?.length||0))} reference views passed. Camera calibration, top placement and test landmarks are checked separately. Expand a row for the failed criteria.</p>
 ${misses.map(m=>`<details><summary>${esc(m.title)} <span>${current(m)?.viewsPassed||0} / 3</span></summary><p>${current(m)?.views.filter(v=>!v.passed).map(v=>esc(v.name)+' · '+v.rmsPx+' px against '+v.limitPx+' px · '+esc(v.failures.join(', '))).join('<br>')||'Check current reference evidence.'}</p><p>${link(m)} ↗</p></details>`).join('')}
 ${hidden.map(m=>'<p>Inspect under cover or in an exploded view on '+link(m)+' · '+m.hidden+' hidden.</p>').join('')}
 <h2>Awaiting inspection · ${pending.length}</h2><p>Expand a model to open its inspection page. The count shows installed parts reviewed on the current model.</p>
 ${queue(pending.sort((a,b)=>Number(a.stock)-Number(b.stock)))}
 <h2>Inspection notes · ${rows.length-pending.length}</h2>${queue(rows.filter(complete))}
 <h2 id="catalog">Original catalog · ${total-matched} remaining</h2>
 <p>The plan lists ${plan.done.length} original benchmarks and ${plan.devices.length} additional entries. The final batch includes individual parts. Preset links open inspection views. Study links open editable layouts with substitute parts.</p>
 ${backlog.join('')}</article></main></body></html>`)
}
