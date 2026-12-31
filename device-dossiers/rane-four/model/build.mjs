import { build } from 'esbuild'; import fs from 'fs';
const dossier = process.argv[2];
await build({ entryPoints: ['src/main.js'], bundle: true, minify: true, format: 'iife', outfile: 'dist/app.js', logLevel: 'error' });
const b64 = (f) => fs.readFileSync(f).toString('base64');
const js = fs.readFileSync('dist/app.js', 'utf8').replace(/<\/script/g, '<\\/script');
const d = JSON.parse(fs.readFileSync(dossier, 'utf8'));
// the viewer only needs geometry data: drop the long source lists to keep the page small
const DROP = new Set(['src', 'notes', 'note', 'name', 'manual_ref', 'conf', 'identity', 'gaps', 'materials', 'io', 'reference_files', 'reference_links', 'internals', 'specs', 'models_3d', 'generated', 'confidence_tags', 'coordinate_system', 'published']);
const strip = (v) => Array.isArray(v) ? v.map(strip) : v && typeof v === 'object' ? Object.fromEntries(Object.entries(v).filter(([k]) => !DROP.has(k)).map(([k, x]) => [k, strip(x)])) : v;
const slim = { ...strip(d), id: 'four-channel-stems-controller' };
const html = `<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Four-channel controller, built from the dossier</title><meta name="claude:search" content="An interactive 3D model of a four-channel DJ controller with two jog wheels, a central mixer, performance pads and faders, built procedurally from measured layout data. Drag to orbit and scroll or pinch to zoom. Dark charcoal hardware on a white background with lit coloured keys and pads; a product viewer or turntable-style 3D preview.">
<style>@font-face{font-family:"Barlow Condensed";font-weight:600;src:url(data:font/woff2;base64,${b64('assets/BarlowCondensed-600.woff2')}) format("woff2")}@font-face{font-family:"Barlow Condensed";font-weight:500;src:url(data:font/woff2;base64,${b64('assets/BarlowCondensed-500.woff2')}) format("woff2")}
html,body{margin:0;height:100%;overflow:hidden;background:#fff;font-family:"Barlow Condensed",sans-serif}canvas{display:block}#note{position:fixed;left:12px;bottom:10px;color:#555;font-size:15px;letter-spacing:.3px}</style></head>
<body><div id="note">Procedural model built from measured data. In the style of a four-channel stems controller. Drag to orbit, scroll to zoom.</div>
<script>window.__DOSSIER__=${JSON.stringify(slim).replace(/</g, '\\u003c')};</script><script>${js}</script></body></html>`;
fs.writeFileSync('dist/index.html', html); console.log('built', (html.length / 1024).toFixed(0), 'KB');
