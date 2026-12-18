// Build one self-contained viewer page for a device from its dossier.
// usage: node build.mjs <dossier.json> <out.html> [--title "In the style of ..."] [--assets <dir>] [--extend <file.js>]
//   --assets: optional private textures (top.png) that replace the drawn print layer; never use these for a public page.
//   --extend: optional per-device module `export default function (group, dossier, THREE, ctx) {...}` for shapes the engine lacks.
// Run from anywhere; three and esbuild resolve from ENGINE_NODE_MODULES or the engine folder.
import { build } from 'esbuild'; import fs from 'fs'; import path from 'path'; import { fileURLToPath } from 'url';
const here = path.dirname(fileURLToPath(import.meta.url));
const args = process.argv.slice(2); const opt = (k) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : null; };
const [dossierPath, out] = args; if (!dossierPath || !out) { console.error('usage: node build.mjs <dossier.json> <out.html>'); process.exit(1); }
const nodePaths = [process.env.ENGINE_NODE_MODULES, path.join(here, 'node_modules'), '/home/user/engine-dev/node_modules'].filter(Boolean);
const tmp = path.join(path.dirname(path.resolve(out)), '.engine-app.js');
let entry = path.join(here, 'src/main.js'); const ext = opt('--extend');
// The hook is set in its own module, imported before main.js: ES imports run in order, so main.js sees it.
const odir = path.dirname(path.resolve(out)), shim = path.join(odir, '.engine-entry.js'), reg = path.join(odir, '.engine-extend.js');
if (ext) { fs.writeFileSync(reg, `import extend from ${JSON.stringify(path.resolve(ext))}; window.__EXTEND__ = extend;`);
  fs.writeFileSync(shim, `import ${JSON.stringify(reg)}; import ${JSON.stringify(path.join(here, 'src/main.js'))};`); entry = shim; }
await build({ entryPoints: [entry], bundle: true, minify: true, format: 'iife', outfile: tmp, logLevel: 'error', nodePaths });
const js = fs.readFileSync(tmp, 'utf8').replace(/<\/script/g, '<\\/script'); fs.unlinkSync(tmp); if (ext) { fs.unlinkSync(shim); fs.unlinkSync(reg); }
const uri = (f) => `data:${f.endsWith('.png') ? 'image/png' : f.endsWith('.jpg') ? 'image/jpeg' : 'font/woff2'};base64,` + fs.readFileSync(f).toString('base64');
const assets = {}; const adir = opt('--assets'); if (adir && fs.existsSync(path.join(adir, 'top.png'))) assets.top = uri(path.join(adir, 'top.png'));
const d = JSON.parse(fs.readFileSync(dossierPath, 'utf8'));
// the viewer needs geometry only: drop names, sources, brand data and research text
const DROP = new Set(['src', 'notes', 'note', 'name', 'manual_ref', 'conf', 'identity', 'gaps', 'materials_detail', 'io', 'reference_files', 'reference_links', 'internals', 'specs', 'models_3d', 'generated',
  'confidence_tags', 'coordinate_system', 'published', 'function', 'shift_fn', 'print_source', 'underside', 'front_fascia', 'scale_checks', 'conflicts', 'mechanism', 'description', 'counts']);
const strip = (v) => Array.isArray(v) ? v.map(strip) : v && typeof v === 'object' ? Object.fromEntries(Object.entries(v).filter(([k]) => !DROP.has(k)).map(([k, x]) => [k, strip(x)])) : v;
const slim = { ...strip(d), id: 'device' }; slim.materials = (d.materials || []).map((m) => ({ color_hex: m.color_hex && (m.color_hex.v ?? m.color_hex), color: m.color }));
slim.top_panel.panels_and_prints = (slim.top_panel.panels_and_prints || []).filter((p) => p.kind !== 'brand_mark');
for (const s of ['front_panel', 'rear_panel', 'left_panel', 'right_panel']) if (slim[s] && slim[s].prints) slim[s].prints = slim[s].prints.filter((p) => p.kind !== 'brand_mark');
const title = opt('--title') || 'DJ device, built from measured data';
const desc = opt('--desc') || 'An interactive 3D model of a DJ device built procedurally from measured layout data: every key, knob, fader, pad and socket placed from the dossier. Drag to orbit and scroll or pinch to zoom.';
const font = (w) => path.join(here, `assets/BarlowCondensed-${w}.woff2`);
const html = `<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>${title.replace(/</g, '&lt;')}</title><meta name="claude:search" content="${desc.replace(/"/g, '&quot;')}">
<style>@font-face{font-family:"Barlow Condensed";font-weight:600;src:url(${uri(font(600))}) format("woff2")}@font-face{font-family:"Barlow Condensed";font-weight:500;src:url(${uri(font(500))}) format("woff2")}
html,body{margin:0;height:100%;overflow:hidden;background:#fff;font-family:"Barlow Condensed",system-ui,sans-serif}canvas{display:block}#note{position:fixed;left:12px;bottom:10px;color:#555;font-size:15px;letter-spacing:.3px}</style></head>
<body><div id="note">${title.replace(/</g, '&lt;')}. Procedural model from measured data. Drag to orbit, scroll to zoom.</div>
<script>window.__DOSSIER__=${JSON.stringify(slim).replace(/</g, '\\u003c')};window.__ASSETS__=${JSON.stringify(assets)};</script><script>${js}</script></body></html>`;
fs.mkdirSync(path.dirname(path.resolve(out)), { recursive: true }); fs.writeFileSync(out, html); console.log('built', out, (html.length / 1024).toFixed(0), 'KB');
