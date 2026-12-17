/**
 * Second half of the library conversion. Builds every record of data.json with the real engine, writes the final
 * body size, part count and fidelity back into data.json and writes session/LIBRARY-COVERAGE.md.
 *   cd app && npx vite-node ../tools/library/finalize.ts      (convert.mjs runs this by itself when it can)
 */
import { existsSync, readFileSync, writeFileSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { fitRecord, positionsOf } from '../../app/src/core/library/fit';
import type { FitResult } from '../../app/src/core/library/fit';
import { flagshipToBuild, layoutProblems, validateFlagship } from '../../app/src/core/library/flagship';
import type { FlagshipFile } from '../../app/src/core/library/flagship';
import { buildRecord, layoutIsClean } from '../../app/src/core/library/index';
import type { LibraryRecord } from '../../app/src/core/library/index';
import { defaultChassis, defaultSystem } from '../../app/src/core/defaults';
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
  models: Record<string, { rows: number; mapped: number; flags: string[]; msrp: number | null; size: string | null; untraits?: string[] }>;
};

// position hints from the research (written by convert.mjs beside the stats): only used here, never shipped
const hintsFile = resolve(HERE, 'hints.json');
const hints = (existsSync(hintsFile) ? JSON.parse(readFileSync(hintsFile, 'utf8')) : {}) as Record<string, Pick<LibraryRecord['x'], 'dh' | 'gh' | 'sh'>>;
for (const rec of recs) { const h = hints[rec.i]; if (h && !rec.x.hl) Object.assign(rec.x, h); }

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

/** within 3 % of the real width and depth (a couple of mm of rounding allowed) */
const within3 = (w: number, d: number, tw: number, td: number): boolean => tw > 0 && td > 0 && Math.abs(w / tw - 1) <= 0.0301 && Math.abs(d / td - 1) <= 0.0301;
const flagshipOk: string[] = []; const flagshipBad: string[] = [];
const fits = new Map<string, FitResult>();
const fallback: string[] = [];
const spacingUse: Record<string, number> = { standard: 0, compact: 0, tight: 0 };
const applyFit = (rec: LibraryRecord): FitResult | null => {
  delete rec.x.ps; delete rec.x.sp; delete rec.x.gr;
  const fit = fitRecord(rec);
  if (!fit) return null;
  if (fit.spacing !== 'standard') rec.x.sp = fit.spacing;
  rec.x.ps = positionsOf(fit.build);
  rec.w = fit.build.chassis.width; rec.dp = fit.build.chassis.depth;
  if (!within3(rec.w, rec.dp, rec.x.tw, rec.x.td)) rec.x.gr = [Math.round(fit.grewW), Math.round(fit.grewD)];
  return fit;
};

for (const rec of recs) {
  const rowsOk = rec.f === 1;
  /* a hand-laid flagship file replaces the converter's result, when it builds cleanly */
  if (rec.x.fl) {
    const fl = rec.x.fl; delete rec.x.fl;
    const file: FlagshipFile = {
      id: rec.i, ...(fl.base ? { base: fl.base } : {}), body: fl.body, ...(fl.look ? { look: fl.look } : {}), ...(fl.system ? { system: fl.system } : {}),
      parts: fl.parts.map(([type, params, x, y, rot, slot, mirrored]) => {
        const scope = getModuleDef(type)?.scope;
        return { type, params, x, y, rot: rot as 0 | 90 | 180 | 270, ...(scope === 'deck' ? { deck: slot } : {}), ...(scope === 'channel' ? { channel: slot } : {}), ...(mirrored ? { mirrored: true } : {}) };
      }),
    };
    const why: string[] = validateFlagship(file, rec.i).slice(0, 3);
    if (why.length === 0) {
      try {
        const fb = flagshipToBuild(file, { base: rec.s, brand: rec.b, model: rec.m });
        const lp = layoutProblems(fb);
        if (lp.overlaps.length) why.push(`${lp.overlaps.length} overlapping pairs`);
        if (lp.outside.length) why.push(`${lp.outside.length} parts outside the body`);
        const v = validate(resolveBuild(fb), { vet: false });
        if (v.errors > 0) why.push(`engine errors: ${v.issues.filter((i) => i.severity === 'error').map((i) => i.ruleId).join(', ')}`);
      } catch (e) { why.push(`does not build: ${e instanceof Error ? e.message : String(e)}`); }
    }
    if (why.length === 0) {
      rec.x.hl = fl.parts;
      if (fl.base) rec.s = fl.base;
      rec.x.ch = { ...rec.x.ch, ...fl.body };
      if (fl.look) rec.x.lk = { ...(rec.x.lk ?? {}), ...fl.look };
      if (fl.system) rec.x.sy = { ...rec.x.sy, ...fl.system };
      rec.x.dk = []; rec.x.g = []; delete rec.x.st; delete rec.x.dh; delete rec.x.gh; delete rec.x.sh; delete rec.x.mr;
      rec.x.pd = Math.max(0, ...file.parts.map((q) => q.deck ?? 0));
      flagshipOk.push(rec.i);
    } else flagshipBad.push(`${rec.i}: ${why.join('; ')}`);
  }
  let fit = rec.x.hl ? null : applyFit(rec);
  let { build, report } = buildRecord(rec);
  if (report.remaining.length && !rec.x.hl) {
    // completeness errors: learn the engine's own fixes on the arranged build, bake them into the record, fit again
    delete rec.x.ps; delete rec.x.sp;
    ({ build, report } = buildRecord(rec, applyFixChecked));
  }
  if (report.fixData.length) {
    for (const f of report.fixData) {
      if (f.kind === 'setSystem') Object.assign(rec.x.sy, f.patch);
      else if (f.kind === 'addModule') {
        const deckScope = getModuleDef(f.type)?.scope === 'deck';
        (deckScope ? rec.x.dk : rec.x.g).push([f.type, f.params ?? {}]);
        if (deckScope && rec.x.dh) rec.x.dh.push(0); else if (!deckScope && rec.x.gh) rec.x.gh.push(0);
      }
    }
    if (rec.x.pd === 0 && rec.x.dk.length) rec.x.pd = 1;
    fit = applyFit(rec);
    const again = buildRecord(rec);
    if (again.report.remaining.length === 0) { build = again.build; report = { ...again.report, errors: report.errors, fixes: report.fixes, grew: again.report.grew }; }
  }
  if (!rec.x.hl && (!fit || !rec.x.ps)) fallback.push(rec.i);
  if (fit && rec.x.ps) { fits.set(rec.i, fit); spacingUse[fit.spacing] += 1; }
  const r = resolveBuild(build);
  let verdict: { errors: number; issues: Array<{ severity: string; ruleId: string }> } = { errors: 0, issues: [] };
  try { verdict = validate(r, { vet: false }); } catch (e) { threw.set(rec.s, (threw.get(rec.s) ?? 0) + 1); threwMsg = e instanceof Error ? e.message : String(e); }
  const tw = rec.x.tw; const td = rec.x.td;
  rec.w = build.chassis.width; rec.dp = build.chassis.depth; rec.h = build.chassis.height;
  rec.p = build.modules.length;
  const realSize = rec.x.sz === 'pub' || rec.x.sz === '3p' || rec.x.sz === 'est';
  const kept = within3(rec.w, rec.dp, tw, td);
  if (rowsOk) byRows += 1;
  if (rowsOk && !kept && report.fixes.length === 0) grewOnly += 1;
  if (!kept && tw > 0 && td > 0) { growW.push(rec.w / tw); growD.push(rec.dp / td); grown.push(`${rec.b} ${rec.m}: real ${tw} x ${td} mm${rec.x.sz === 'sib' ? ' (from a sibling)' : ''}, built at ${rec.w} x ${rec.dp} mm`); }
  if (report.fixes.length) fixedModels += 1;
  // detailed: hand-laid, or real size kept within 3 %, at least 8 component rows mapped and no engine fix needed
  rec.f = rec.x.hl || (rowsOk && kept && realSize && report.fixes.length === 0) ? 1 : 0;
  // sizeKnown: the listed width and depth are the published (or third-party) ones and the build keeps them
  rec.k = (rec.x.sz === 'pub' || rec.x.sz === '3p') && kept ? 1 : 0;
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

for (const rec of recs) { delete rec.x.dh; delete rec.x.gh; delete rec.x.sh; delete rec.x.fl; }
// patches that only repeat the base's defaults are dropped (the build is the same, the chunk is smaller)
{
  const same = (p: unknown, q: unknown): boolean => JSON.stringify(p) === JSON.stringify(q);
  for (const rec of recs) {
    const ds = defaultSystem(rec.s) as unknown as Record<string, unknown>; const dc = defaultChassis(rec.s) as unknown as Record<string, unknown>;
    const sy = rec.x.sy as Record<string, unknown>; const ch = rec.x.ch as Record<string, unknown>;
    for (const k of Object.keys(sy)) if (same(sy[k], ds[k])) delete sy[k];
    for (const k of Object.keys(ch)) if (k !== 'width' && k !== 'depth' && k !== 'height' && same(ch[k], dc[k])) delete ch[k];
  }
}
writeFileSync(DATA, JSON.stringify(recs));

/* ------------------------------------------------------------------ */
/* report                                                               */
/* ------------------------------------------------------------------ */
const cats = ['controller', 'all-in-one', 'mixer', 'player', 'turntable', 'pads', 'effects', 'modular', 'other'];
/** round 5 numbers (tools/library/coverage-before.md), for the before and after tables */
const BEFORE = {
  detailed: { controller: 6, 'all-in-one': 0, mixer: 10, player: 1, turntable: 0, pads: 1, effects: 0, modular: 1, other: 0 } as Record<string, number>,
  kept: 19, grew: 264, growW: 1.11, growD: 1.19, detailedAll: 19, kB: 341,
};
const lines: string[] = [];
const total = recs.length;
const detailed = recs.filter((r) => r.f === 1).length;
const keptOf = (list: LibraryRecord[]): number => list.filter((r) => within3(r.w, r.dp, r.x.tw, r.x.td)).length;
const pub = recs.filter((r) => r.x.sz === 'pub' || r.x.sz === '3p');
const listed = recs.filter((r) => r.x.sz === 'pub' || r.x.sz === '3p' || r.x.sz === 'est');
const sib = recs.filter((r) => r.x.sz === 'sib');
const pct = (n: number, d: number): string => (d ? `${((n / d) * 100).toFixed(1)}%` : 'n/a');
const kB = (Buffer.byteLength(JSON.stringify(recs)) / 1024).toFixed(0);
const moves = [...fits.values()].filter((f) => f.hinted > 0).map((f) => f.moved);
const avgMoves = [...fits.values()].filter((f) => f.hinted > 0).map((f) => f.avgMoved);
const heights = (base: string): string => { const a = recs.filter((r) => r.s === base).map((r) => r.h).sort((x, y) => x - y); return a.length ? `${a[0]} / ${a[Math.floor(a.length / 2)]} / ${a[a.length - 1]}` : 'n/a'; };

lines.push('# Library coverage', '');
lines.push(`Written by tools/library/finalize.ts (after tools/library/convert.mjs, phase ${stats.phase}). ${total} models, ${detailed} detailed, ${total - detailed} approximate, ${failing.length} failing. data.json is ${kB} kB. The round 5 report is kept in tools/library/coverage-before.md.`, '');
lines.push('A model is **detailed** when it was laid out by hand (a flagship file), or when its real size is kept within 3%, at least 8 of its component rows were mapped to builder parts and no engine fix was needed. Everything else is approximate.', '');
lines.push('## Before and after (round 5 -> round 6)', '', '| Measure | Round 5 | Round 6 |', '|---|---|---|');
lines.push(`| Units with a published or third-party size that build at that size (within 3%) | 12 of ${pub.length} | **${keptOf(pub)} of ${pub.length} (${pct(keptOf(pub), pub.length)})** |`);
lines.push(`| Units with any listed size (published, third-party or the researcher's estimate) that build at it | ${BEFORE.kept} of ${listed.length} | ${keptOf(listed)} of ${listed.length} (${pct(keptOf(listed), listed.length)}) |`);
lines.push(`| Units with no size in the research: sized from the closest sibling, and built at that size | 0 of ${sib.length} (fitted around a roomy arrange) | ${keptOf(sib)} of ${sib.length} |`);
lines.push(`| Bodies that had to grow | ${BEFORE.grew} | ${grown.length} |`);
lines.push(`| Median growth of the bodies that grew | width x${BEFORE.growW.toFixed(2)}, depth x${BEFORE.growD.toFixed(2)} | width x${med(growW).toFixed(2)}, depth x${med(growD).toFixed(2)} |`);
lines.push(`| Detailed | ${BEFORE.detailedAll} | ${detailed} (${recs.filter((r) => r.x.hl).length} hand-laid) |`);
lines.push('| Body height | the published overall height | the shell only: overall minus the tallest control and the feet |');
lines.push('| Arrangement | generic auto-arrange | each part at the free place nearest to its research position, decks matched, or hand-laid |');
lines.push(`| data.json | ${BEFORE.kB} kB | ${kB} kB |`, '');
lines.push(`Spacing used by the fitted units: standard ${spacingUse.standard}, compact ${spacingUse.compact}, tight ${spacingUse.tight}. ${fallback.length} units could not be fitted and use the roomy auto-arrange${fallback.length ? ` (${fallback.slice(0, 12).join(', ')})` : ''}. Distance of parts from their research positions (the positions are rough estimates of control centres, and the sanity rules move parts on purpose: decks matched, screens at the back, crossfader front centre, one mixer block): the average part of a unit ends ${med(avgMoves)} mm away (median over ${moves.length} units with position hints), the furthest part of a unit ${med(moves)} mm.`, '');
lines.push(`Shell height by base, mm (lowest / median / highest): controller ${heights('controller')}, mixer ${heights('mixer')}, player ${heights('player')}, turntable ${heights('turntable')}, add-on ${heights('addon')}.`, '');
lines.push('## Counts by category and fidelity', '', '| Category | Base | Models | Detailed before | Detailed now | Hand-laid | Approximate | Real size kept (of units with a listed size) |', '|---|---|---|---|---|---|---|---|');
for (const c of cats) {
  const list = recs.filter((r) => r.c === c);
  if (!list.length) continue;
  const ls = list.filter((r) => listed.includes(r));
  lines.push(`| ${c} | ${[...new Set(list.map((r) => r.s))].join(', ')} | ${list.length} | ${BEFORE.detailed[c] ?? 0} | ${list.filter((r) => r.f === 1).length} | ${list.filter((r) => r.x.hl).length} | ${list.filter((r) => r.f !== 1).length} | ${keptOf(ls)} of ${ls.length} |`);
}
lines.push(`| all | | ${total} | ${BEFORE.detailedAll} | ${detailed} | ${flagshipOk.length} | ${total - detailed} | ${keptOf(listed)} of ${listed.length} |`, '');

lines.push('## Hand-laid flagship files', '', `Merged (${flagshipOk.length}): ${flagshipOk.join(', ') || 'none'}.`, '');
lines.push(flagshipBad.length ? `Not merged, the converter's own result is used (${flagshipBad.length}):` : 'Every flagship file present passed the checks.', ...flagshipBad.map((f) => `- ${f}`), '');

/* worst 25 for the next pass */
const worst = recs.filter((r) => !r.x.hl && r.x.tw > 0).map((r) => {
  const f = fits.get(r.i);
  const area = (r.w * r.dp) / (r.x.tw * r.x.td);
  return { r, area, moved: f?.moved ?? 999, sp: f?.spacing ?? 'auto-arrange', score: (area - 1) * 100 + (f ? Math.min(f.moved, 300) / 6 : 60) + (f?.spacing === 'tight' ? 4 : 0) };
}).sort((a, b) => b.score - a.score).slice(0, 25);
lines.push('## Worst 25 for the next pass', '', 'Ranked by how far the body grew past the real size, then by how far parts ended from their research positions. These are the first candidates for a flagship file or a new part.', '', '| Unit | Real size | Built | Area | Spacing | Largest move | Parts |', '|---|---|---|---|---|---|---|');
for (const w of worst) lines.push(`| ${w.r.i} | ${w.r.x.tw} x ${w.r.x.td}${w.r.x.sz === 'sib' ? ' (sibling)' : ''} | ${w.r.w} x ${w.r.dp} | x${w.area.toFixed(2)} | ${w.sp} | ${w.moved === 999 ? 'n/a' : `${w.moved} mm`} | ${w.r.p} |`);
lines.push('');

/* looks */
const traits = new Map<string, string[]>();
for (const [id, m] of Object.entries(stats.models)) for (const t of m.untraits ?? []) traits.set(t, [...(traits.get(t) ?? []), id]);
lines.push('## The look: what is taken from the research', '', '- Body: colour and face colour from the first finish named (black plastics are dark grey #1f1f22 / #28282c, gloss black a shade darker, never pure black); silver units get an aluminium body and a brushed or anodized face; steel and aluminium chassis from the materials line; body finish matte, satin or gloss; wooden or aluminium side cheeks; corner radius from the corner style.');
lines.push('- Jog: top plate colour (silver or white plates), top material (touch metal, vinyl, textured, acrylic), ring or halo and its colour when one colour is named, centre display, LED marker or logo plate, side pattern, height above the panel, tension knob, vinyl and slip buttons.');
lines.push('- Pads: grid, size, velocity, RGB, single colour (with the colour) or unlit, pad material (rubber, translucent, hard), light pad colour for white pads. Play and cue: button style and light colours when named.');
lines.push('- Knobs and faders: cap style (aluminum, slim, fat, pointer, chroma) and cap colour on channel strips, master, mic and effects; fader cap style and colour; crossfader cap and colour; tempo cap colour; browse knob cap.');
lines.push('- Screens: count, size and touch. Turntables: strobe, target light, platter colour, mat, tonearm shape and colour.');
lines.push(`- Accent colour in \`look\`: the light colour the unit's controls name most often (${recs.filter((r) => r.x.lk?.accent).length} units have one; RGB and multi-colour lights do not count, the rest keep the builder's accent). Cap, button and pad colours in \`look\` when most rows agree; dark legends on light bodies.`, '');
lines.push('### Appearance traits the catalog cannot express yet', '', 'Found in the research text (body lines, component materials, colours, lighting, profile and tags). Each line: the trait, how many units mention it, examples.', '');
for (const [t, ids] of [...traits].sort((a, b) => b[1].length - a[1].length)) lines.push(`- ${t}: ${ids.length} units (${ids.slice(0, 4).join(', ')})`);
lines.push('- a short tonearm for portable record decks (the shortest arm needs 294 mm of depth; Reloop Spin, RP-7, Stokyo Record Mate and Numark PT01 are 216 to 302 mm deep)', '- a channel strip with 12 mm knobs and a 30 to 40 mm fader for pocket controllers (the tight strip is 25 to 29 mm wide and 134 to 189 mm long; DJControl Inpulse 200, Mix Ultra, Reloop Ready and Buddy, KAOSS DJ need about 20 x 120 mm)', '- a screen with a thin bezel (a 7 inch main display is 166 x 109 mm at tight spacing; on Mixstream Pro and Prime Go the screen and the strips share the centre column and are 30 mm too deep together)', '- bodies under 60 mm deep (two spare-part units, 13 and 14 mm, are built at the 60 mm minimum)');
lines.push('- per-control light colours that differ inside one part (a red cue beside a green play is covered; a strip of buttons with five fixed colours is not)', '- jog ring that changes colour with the deck or stem (drawn in one colour or the accent)', '- the exact legend text and typeface of the real unit (legends are our own generic words; brand and trade names are never printed)', '- body shapes that are not a rounded rectangle (cut corners, a waist, round units)', '- a second finish colour sold as a variant (only the first finish is built)', '');

lines.push('## Library component type to builder part', '', '| Library type | Rows | Mapped | Approximated | Dropped | Goes to |', '|---|---|---|---|---|---|');
for (const [type, t] of Object.entries(stats.types).sort((a, b) => b[1].rows - a[1].rows)) {
  const targets = Object.entries(t.targets).sort((a, b) => b[1] - a[1]).map(([k, n]) => `${k} (${n})`).join(', ');
  lines.push(`| ${type} | ${t.rows} | ${t.mapped} | ${t.approximated} | ${t.dropped} | ${targets || 'nothing'} |`);
}
lines.push('', 'Mapped = the row became a builder part or a param of one. Approximated = the part exists but with a rounded size, a nearest grid or fewer pieces than the real unit. Dropped = no builder part shows it (indicator lights, feet, covers, dust lids, batteries, and controls on add-on units that need a deck).', '');
lines.push('## Parts filled in where the research lists few or no components', '');
for (const [k, n] of [...assumed].sort((a, b) => b[1] - a[1])) lines.push(`- ${k}: ${n} models`);
if (unknownTypes.size) { lines.push('', '## Module types in data.json that the catalog does not have (skipped)', ''); for (const [k, n] of unknownTypes) lines.push(`- ${k}: ${n} models`); }
lines.push('', `## Models whose body is more than 3% away from the real size (${grown.length})`, '', `Fitting order: standard spacing when no part has to move far from its research position, then compact, then tight with smaller gaps; only when tight does not fit does the body grow (one side first, then both), and \`x.gr\` in data.json records by how many mm. ${byRows} models have 8 or more mapped component rows; ${grewOnly} of them are approximate only because the body grew.`, '');
for (const g of grown) lines.push(`- ${g}`);
lines.push('', '## Engine disagreements', '', `Rules that fired as an error on a conversion that follows the research data. ${fixedModels} models needed the engine's own fixes (baked into data.json). Each line: rule, headline, how many models, fixes applied, first models.`, '');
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
writeFileSync(OUT, lines.join('\n'));
const summary = `finalize: ${total} models, ${detailed} detailed (${recs.filter((r) => r.x.hl).length} hand-laid), ${total - detailed} approximate, ${failing.length} failing; real size kept: published ${keptOf(pub)}/${pub.length} (${pct(keptOf(pub), pub.length)}), any listed ${keptOf(listed)}/${listed.length} (${pct(keptOf(listed), listed.length)}), sibling ${keptOf(sib)}/${sib.length}; ${grown.length} off size, median growth w x${med(growW).toFixed(2)} d x${med(growD).toFixed(2)}; spacing ${JSON.stringify(spacingUse)}; ${fallback.length} fallback; ${fixedModels} needed fixes; flagships bad ${flagshipBad.length}; data.json ${kB} kB`;
writeFileSync(resolve(HERE, 'finalize-summary.txt'), `${summary}\n`);
console.log(summary);
if (failing.length) console.log(failing.slice(0, 30).join('\n'));
if (flagshipBad.length) console.log(`flagship files not merged:\n${flagshipBad.join('\n')}`);
console.log([...disagreements].map(([k, d]) => `${k}: ${d.models.length} [${[...d.fixes].join('; ')}] e.g. ${d.models.slice(0, 4).join(', ')}`).join('\n'));
console.log('warnings', JSON.stringify([...warnings]));
console.log('unknown', JSON.stringify([...unknownTypes]));
console.log('engine threw', JSON.stringify([...threw]), threwMsg);
