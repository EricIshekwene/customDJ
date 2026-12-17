/**
 * Second half of the library conversion. Builds every record of data.json with the real engine, writes the final
 * body size, part count and fidelity back into data.json and writes session/LIBRARY-COVERAGE.md.
 *   cd app && npx vite-node ../tools/library/finalize.ts      (convert.mjs runs this by itself when it can)
 */
import { readFileSync, writeFileSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { buildRecord, layoutIsClean } from '../../app/src/core/library/index';
import type { LibraryRecord } from '../../app/src/core/library/index';
import { priceBuild } from '../../app/src/core/pricing/engine';
import { getModuleDef } from '../../app/src/core/registry';
import { resolveBuild } from '../../app/src/core/resolve';
import { validate } from '../../app/src/core/rules';
import { applyFixChecked } from '../../app/src/core/store';

const HERE = dirname(fileURLToPath(import.meta.url));
const DATA = resolve(HERE, '../../app/src/core/library/data.json');
const STATS = resolve(HERE, 'convert-stats.json');
const OUT = resolve(HERE, '../../session/LIBRARY-COVERAGE.md');

const recs = JSON.parse(readFileSync(DATA, 'utf8')) as LibraryRecord[];
const stats = JSON.parse(readFileSync(STATS, 'utf8')) as {
  phase: number;
  types: Record<string, { rows: number; mapped: number; approximated: number; dropped: number; targets: Record<string, number> }>;
  models: Record<string, { rows: number; mapped: number; flags: string[]; msrp: number | null; size: string | null }>;
};

const grown: string[] = [];
const disagreements = new Map<string, { title: string; models: string[]; fixes: Set<string> }>();
const failing: string[] = [];
const unknownTypes = new Map<string, number>();
const warnings = new Map<string, number>();
const prices: Array<{ id: string; msrp: number; est: number; ratio: number }> = [];
const assumed = new Map<string, number>();
let fixedModels = 0;
let byRows = 0; let grewOnly = 0;
const growW: number[] = []; const growD: number[] = [];
const med = (a: number[]): number => (a.length ? [...a].sort((x, y) => x - y)[Math.floor(a.length / 2)] : 1);
const threw = new Map<string, number>();
let threwMsg = '';

/**
 * Layout-only choices the research does not record (play and cue stacked or side by side, master and mic knobs in a
 * column or a row, narrow channel spacing). When a body would grow, the combination that grows it least is kept.
 */
const clone = (r: LibraryRecord): LibraryRecord => JSON.parse(JSON.stringify(r)) as LibraryRecord;
const excessOf = (r: LibraryRecord): number => {
  const { build, report } = buildRecord(r);
  if (report.remaining.length || report.threw || !layoutIsClean(build)) return Infinity;
  return Math.max(0, build.chassis.width - r.x.tw) + Math.max(0, build.chassis.depth - r.x.td);
};
let compacted = 0;
function compact(rec: LibraryRecord): void {
  if (!(rec.x.tw > 0 && rec.x.td > 0)) return;
  let best = excessOf(rec);
  if (best <= 2) return;
  let bestRec: LibraryRecord | null = null;
  for (let mask = 1; mask < 8; mask++) {
    const v = clone(rec);
    let changed = false;
    if (mask & 1) for (const m of v.x.dk) if (m[0] === 'transport' && m[1].arrangement === undefined) { m[1].arrangement = 'horizontal'; changed = true; }
    if (mask & 2) for (const m of v.x.g) if ((m[0] === 'master' || m[0] === 'mic') && m[1].layout === undefined) { m[1].layout = 'row'; changed = true; }
    if (mask & 4 && v.x.st && v.x.st[0] >= 3 && v.x.st[1].width === undefined) { v.x.st[1].width = '38'; changed = true; }
    if (!changed) continue;
    const e = excessOf(v);
    if (e < best - 3) { best = e; bestRec = v; }
  }
  if (bestRec) { rec.x = bestRec.x; compacted += 1; }
}

for (const rec of recs) {
  compact(rec);
  const first = buildRecord(rec);
  let { build, report } = first.report.remaining.length ? buildRecord(rec, applyFixChecked) : first;
  if (report.fixData.length) {
    // bake the engine's fixes into the record, so opening it in the app never needs a fix round
    for (const f of report.fixData) {
      if (f.kind === 'setSystem') Object.assign(rec.x.sy, f.patch);
      else if (f.kind === 'addModule') (getModuleDef(f.type)?.scope === 'deck' ? rec.x.dk : rec.x.g).push([f.type, f.params ?? {}]);
    }
    if (rec.x.pd === 0 && rec.x.dk.length) rec.x.pd = 1;
    const again = buildRecord(rec);
    if (again.report.remaining.length === 0) { build = again.build; report = { ...again.report, errors: report.errors, fixes: report.fixes, grew: again.report.grew }; }
  }
  const r = resolveBuild(build);
  let verdict: { errors: number; issues: Array<{ severity: string; ruleId: string }> } = { errors: 0, issues: [] };
  try { verdict = validate(r, { vet: false }); } catch (e) { threw.set(rec.s, (threw.get(rec.s) ?? 0) + 1); threwMsg = e instanceof Error ? e.message : String(e); }
  const tw = rec.x.tw; const td = rec.x.td;
  rec.w = build.chassis.width; rec.dp = build.chassis.depth; rec.h = build.chassis.height;
  rec.p = build.modules.length;
  if (rec.f === 1) byRows += 1;
  if (rec.f === 1 && report.grew && report.fixes.length === 0) grewOnly += 1;
  if (report.grew && tw > 0 && td > 0) { growW.push(rec.w / tw); growD.push(rec.dp / td); }
  if (report.grew) { rec.f = 0; grown.push(`${rec.b} ${rec.m}: real ${tw} x ${td} mm, parts need ${report.needWidth} x ${report.needDepth} mm, built at ${rec.w} x ${rec.dp} mm`); }
  if (report.fixes.length) { rec.f = 0; fixedModels += 1; }
  // sizeKnown means: the listed width and depth are the real, published ones. A grown body is not.
  if (tw === 0 || td === 0 || report.grew) rec.k = 0;
  for (const u of report.unknown) unknownTypes.set(u, (unknownTypes.get(u) ?? 0) + 1);
  for (const e of report.errors) {
    const d = disagreements.get(e.ruleId) ?? { title: e.title, models: [], fixes: new Set<string>() };
    d.models.push(rec.i);
    disagreements.set(e.ruleId, d);
  }
  if (report.errors.length) for (const f of report.fixes) disagreements.get(report.errors[0].ruleId)?.fixes.add(f);
  if (verdict.errors > 0 || !layoutIsClean(build)) failing.push(`${rec.i}: ${report.remaining.join('; ') || 'layout not clean'}`);
  for (const i of verdict.issues) if (i.severity === 'warning') warnings.set(i.ruleId, (warnings.get(i.ruleId) ?? 0) + 1);
  const msrp = stats.models[rec.i]?.msrp;
  const est = priceBuild(r).total;
  if (msrp && msrp > 0 && Number.isFinite(est)) prices.push({ id: rec.i, msrp, est, ratio: est / msrp });
  for (const f of stats.models[rec.i]?.flags ?? []) { const key = f.replace(/^\d+ channels shown as \d+$/, 'more than 6 channels shown as 6'); assumed.set(key, (assumed.get(key) ?? 0) + 1); }
}

writeFileSync(DATA, JSON.stringify(recs));

const cats = ['controller', 'all-in-one', 'mixer', 'player', 'turntable', 'pads', 'effects', 'modular', 'other'];
const lines: string[] = [];
const total = recs.length;
const detailed = recs.filter((r) => r.f === 1).length;
lines.push('# Library coverage', '');
lines.push(`Written by tools/library/finalize.ts (after tools/library/convert.mjs, phase ${stats.phase}). ${total} models, ${detailed} detailed, ${total - detailed} approximate, ${failing.length} failing. data.json is ${(Buffer.byteLength(JSON.stringify(recs)) / 1024).toFixed(0)} kB.`, '');
lines.push('A model is detailed when at least 8 of its component rows were mapped to builder parts, its body did not have to grow and no engine fix was needed. Everything else is approximate.', '');
lines.push('## Counts by category and fidelity', '', '| Category | Base | Models | Detailed | Approximate | Size published |', '|---|---|---|---|---|---|');
for (const c of cats) {
  const list = recs.filter((r) => r.c === c);
  if (!list.length) continue;
  lines.push(`| ${c} | ${[...new Set(list.map((r) => r.s))].join(', ')} | ${list.length} | ${list.filter((r) => r.f === 1).length} | ${list.filter((r) => r.f !== 1).length} | ${list.filter((r) => r.k === 1).length} |`);
}
lines.push(`| all | | ${total} | ${detailed} | ${total - detailed} | ${recs.filter((r) => r.k === 1).length} |`, '');
lines.push('## Library component type to builder part', '', '| Library type | Rows | Mapped | Approximated | Dropped | Goes to |', '|---|---|---|---|---|---|');
for (const [type, t] of Object.entries(stats.types).sort((a, b) => b[1].rows - a[1].rows)) {
  const targets = Object.entries(t.targets).sort((a, b) => b[1] - a[1]).map(([k, n]) => `${k} (${n})`).join(', ');
  lines.push(`| ${type} | ${t.rows} | ${t.mapped} | ${t.approximated} | ${t.dropped} | ${targets || 'nothing'} |`);
}
lines.push('', 'Mapped = the row became a builder part or a param of one. Approximated = the part exists but with a rounded size, a nearest grid or fewer pieces than the real unit. Dropped = no builder part shows it (indicator lights, feet, covers, dust lids, batteries, and controls on add-on units that need a deck).', '');
lines.push('## Parts filled in where the research lists few or no components', '');
for (const [k, n] of [...assumed].sort((a, b) => b[1] - a[1])) lines.push(`- ${k}: ${n} models`);
if (unknownTypes.size) { lines.push('', '## Module types in data.json that the catalog does not have (skipped)', ''); for (const [k, n] of unknownTypes) lines.push(`- ${k}: ${n} models`); }
lines.push('', `## Models whose body had to grow (${grown.length})`, '', `Before a body grows, the layout-only choices the research does not record are tried (play and cue side by side, master and mic knobs in a row, narrow channel spacing) and the combination that grows the body least is kept: ${compacted} models use one.`, '', `${byRows} models have 8 or more mapped component rows. ${grewOnly} of them are marked approximate only because the body grew (rule of the brief: a grown body is approximate). Median growth where the real size is known: width x${med(growW).toFixed(2)}, depth x${med(growD).toFixed(2)}. To count a small growth as detailed, change the one line \`if (report.grew)\` in tools/library/finalize.ts.`, '', 'The arranged parts did not fit in the real body, so the body was made larger and the entry is marked approximate. Main causes: the builder modules carry their own padding and a 6 mm gap, the arranger puts play and cue beside the pads, and small units pack controls tighter than any builder part allows.', '');
for (const g of grown) lines.push(`- ${g}`);
lines.push('', '## Engine disagreements', '', `Rules that fired as an error on a conversion that follows the research data. ${fixedModels} models needed the engine's own fixes. Each line: rule, headline, how many models, fixes applied, first models.`, '');
if (disagreements.size === 0) lines.push('None.');
for (const [rule, d] of [...disagreements].sort((a, b) => b[1].models.length - a[1].models.length)) {
  lines.push(`- \`${rule}\` "${d.title}": ${d.models.length} models. Fixes applied: ${[...d.fixes].join('; ') || 'none'}. For example ${d.models.slice(0, 6).join(', ')}.`);
}
lines.push('', '### Warnings left on converted builds (not errors, listed so the rules can be checked)', '');
for (const [k, n] of [...warnings].sort((a, b) => b[1] - a[1])) lines.push(`- \`${k}\`: ${n} models`);
if (threw.size) lines.push('', `### The rules engine threw (could not check): ${[...threw].map(([k, n]) => `${n} builds on base ${k}`).join(', ')}. Message: ${threwMsg}`);
lines.push('', `### Still failing after fixes (${failing.length})`, '');
lines.push(...(failing.length ? failing.map((f) => `- ${f}`) : ['None.']));
prices.sort((a, b) => a.ratio - b.ratio);
const median = prices.length ? prices[Math.floor(prices.length / 2)].ratio : 0;
lines.push('', '## Price estimate against list price (information only)', '');
lines.push(`${prices.length} models have a list price in the research. Median of our estimate divided by list price: ${median.toFixed(2)}. Our estimate is a made-to-order price, so it is expected to sit above mass-produced gear.`, '');
const worst = [...prices].sort((a, b) => Math.abs(Math.log(b.ratio / median)) - Math.abs(Math.log(a.ratio / median))).slice(0, 10);
lines.push('Ten furthest from the median:', '', '| Model | List price USD | Our estimate USD | Ratio |', '|---|---|---|---|');
for (const p of worst) lines.push(`| ${p.id} | ${Math.round(p.msrp)} | ${Math.round(p.est)} | ${p.ratio.toFixed(2)} |`);
lines.push('');
const NOTES = resolve(HERE, 'coverage-notes.md');
try { lines.push(readFileSync(NOTES, 'utf8')); } catch { /* no hand-written notes */ }
writeFileSync(OUT, lines.join('\n'));
const summary = `finalize: ${compacted} compacted, ${total} models, ${detailed} detailed, ${total - detailed} approximate, ${failing.length} failing, ${grown.length} grew, ${fixedModels} needed fixes, data.json ${(Buffer.byteLength(JSON.stringify(recs)) / 1024).toFixed(0)} kB`;
writeFileSync(resolve(HERE, 'finalize-summary.txt'), `${summary}\n`);
console.log(summary);
if (failing.length) console.log(failing.slice(0, 30).join('\n'));
console.log([...disagreements].map(([k, d]) => `${k}: ${d.models.length} [${[...d.fixes].join('; ')}] e.g. ${d.models.slice(0, 4).join(', ')}`).join('\n'));
console.log(`rows>=8: ${byRows}, approximate only because grown: ${grewOnly}, median growth w x${med(growW).toFixed(2)} d x${med(growD).toFixed(2)}`);
console.log('warnings', JSON.stringify([...warnings]));
console.log('unknown', JSON.stringify([...unknownTypes]));
console.log('engine threw', JSON.stringify([...threw]), threwMsg);
