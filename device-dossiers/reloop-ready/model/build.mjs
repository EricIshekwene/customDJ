import { build } from 'esbuild'; import fs from 'fs'; import path from 'path';
const dossier = process.argv[2];
await build({ entryPoints: ['src/main.js'], bundle: true, minify: true, format: 'iife', outfile: 'dist/app.js', logLevel: 'error' });
const uri = (f) => `data:${f.endsWith('.png') ? 'image/png' : 'font/woff2'};base64,` + fs.readFileSync(f).toString('base64');
const caps = Object.fromEntries(fs.readdirSync('assets/caps').filter((f) => f.endsWith('.png')).map((f) => [path.basename(f, '.png'), uri('assets/caps/' + f)]));
const assets = { top: uri('assets/top.png'), left: uri('assets/left.png'), right: uri('assets/right.png'), jog: uri('assets/jog_top.png'), caps };
const js = fs.readFileSync('dist/app.js', 'utf8').replace(/<\/script/g, '<\\/script');
const d = JSON.parse(fs.readFileSync(dossier, 'utf8'));
// the viewer only needs geometry: drop names, sources, brand data and long lists
const DROP = new Set(['src', 'notes', 'note', 'name', 'manual_ref', 'conf', 'identity', 'gaps', 'materials', 'io', 'reference_files', 'reference_links', 'internals', 'specs', 'models_3d', 'generated', 'confidence_tags', 'coordinate_system', 'published', 'function', 'shift_fn', 'print_source', 'underside', 'front_fascia', 'seams', 'modules', 'scale_checks', 'conflicts']);
const strip = (v) => Array.isArray(v) ? v.map(strip) : v && typeof v === 'object' ? Object.fromEntries(Object.entries(v).filter(([k]) => !DROP.has(k)).map(([k, x]) => [k, strip(x)])) : v;
const slim = { ...strip(d), id: 'compact-two-deck-controller' };
slim.top_panel.panels_and_prints = slim.top_panel.panels_and_prints.filter((p) => p.kind !== 'brand_mark');
const html = `<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Compact two-deck controller, built from the dossier</title><meta name="claude:search" content="An interactive 3D model of a compact two-deck DJ controller with two small jog wheels, a two-channel mixer in the middle, sixteen RGB performance pads, lit keys and side-mounted volume knobs, built procedurally from measured layout data. Drag to orbit and scroll or pinch to zoom. Matte black hardware on a white background with coloured pads; a product viewer or turntable-style 3D preview.">
<style>@font-face{font-family:"Barlow Condensed";font-weight:600;src:url(${uri('assets/BarlowCondensed-600.woff2')}) format("woff2")}
html,body{margin:0;height:100%;overflow:hidden;background:#fff;font-family:"Barlow Condensed",system-ui,sans-serif}canvas{display:block}#note{position:fixed;left:12px;bottom:10px;color:#555;font-size:15px;letter-spacing:.3px}</style></head>
<body><div id="note">Procedural model built from measured data. In the style of a compact two-deck controller. Drag to orbit, scroll to zoom.</div>
<script>window.__DOSSIER__=${JSON.stringify(slim).replace(/</g, '\\u003c')};window.__ASSETS__=${JSON.stringify(assets)};</script><script>${js}</script></body></html>`;
fs.mkdirSync('dist', { recursive: true }); fs.writeFileSync('dist/index.html', html); console.log('built', (html.length / 1024).toFixed(0), 'KB');
