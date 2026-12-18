/**
 * Runs inside vitest (tools/library/flagship.gen.test.ts through tools/library/vitest.gen.config.mjs), started by check-flagship.mjs or topview.mjs.
 * LIB_FLAGSHIP_ID = library id; LIB_FLAGSHIP_MODE = 'check' (a hand-laid flagship file) or 'topview' (the converted unit).
 * Writes <out>/<id>.svg and <out>/<id>.txt (the report the .mjs prints).
 */
import { existsSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { flagshipToBuild, layoutProblems, topViewSvg, validateFlagship } from '../../app/src/core/library/flagship';
import type { FlagshipFile } from '../../app/src/core/library/flagship';
import { buildRecord } from '../../app/src/core/library/index';
import type { LibraryRecord } from '../../app/src/core/library/index';
import { priceBuild } from '../../app/src/core/pricing/engine';
import { resolveBuild } from '../../app/src/core/resolve';
import { validate } from '../../app/src/core/rules';
import type { Build } from '../../app/src/core/types';

const HERE = dirname(fileURLToPath(import.meta.url));
const env = process.env;
const id = env.LIB_FLAGSHIP_ID ?? '';
const mode = env.LIB_FLAGSHIP_MODE === 'topview' ? 'topview' : 'check';
const outDir = resolve(HERE, mode === 'check' ? 'flagships/out' : 'topviews');
mkdirSync(outDir, { recursive: true });
const lines: string[] = [];
const say = (s = ''): void => { lines.push(s); };
let ok = true;

const recs = JSON.parse(readFileSync(resolve(HERE, '../../app/src/core/library/data.json'), 'utf8')) as LibraryRecord[];
const rec = recs.find((r) => r.i === id);
if (!rec) {
  const near = recs.filter((r) => r.i.includes(id) || id.split('-').filter((w) => w.length > 2).every((w) => r.i.includes(w))).slice(0, 12).map((r) => r.i);
  say(`"${id}" is not a library id.${near.length ? ` Did you mean: ${near.join(', ')}` : ''}`);
  ok = false;
}

let build: Build | null = null;
if (rec && mode === 'check') {
  const file = ['controllers', 'other', 'example'].map((d) => resolve(HERE, 'flagships', d, `${id}.json`)).find((p) => existsSync(p));
  if (!file) { say(`No flagship file: expected tools/library/flagships/controllers/${id}.json or tools/library/flagships/other/${id}.json`); ok = false; }
  else {
    let raw: unknown = null;
    try { raw = JSON.parse(readFileSync(file, 'utf8')); } catch (e) { say(`JSON does not parse: ${e instanceof Error ? e.message : String(e)}`); ok = false; }
    if (raw) {
      const problems = validateFlagship(raw, id);
      say(`File: ${file}`);
      say(problems.length ? `FORMAT PROBLEMS (${problems.length}):` : 'Format: ok');
      for (const p of problems) say(`  - ${p}`);
      if (problems.length) ok = false;
      try { build = flagshipToBuild(raw as FlagshipFile, { base: rec.s, brand: rec.b, model: rec.m }); } catch (e) { say(`Could not build: ${e instanceof Error ? e.message : String(e)}`); ok = false; }
    }
  }
} else if (rec) {
  build = buildRecord(rec).build;
}

if (rec && build) {
  const r = resolveBuild(build);
  const c = build.chassis;
  const tw = rec.x.tw; const td = rec.x.td;
  say(`${rec.b} ${rec.m} (${rec.c}, base ${build.base})${mode === 'topview' ? (rec.x.hl ? ' [hand-laid]' : ' [converted]') : ''}`);
  say(`Body: ${c.width} x ${c.depth} mm, shell ${c.height} mm.${tw && td ? ` Library size: ${tw} x ${td} mm (${((c.width / tw - 1) * 100).toFixed(1)}% wide, ${((c.depth / td - 1) * 100).toFixed(1)}% deep).` : ' Library has no size for this unit.'}`);
  if (tw && td && (Math.abs(c.width / tw - 1) > 0.03 || Math.abs(c.depth / td - 1) > 0.03)) say('  NOTE: more than 3% away from the library size.');
  say(`Parts: ${r.modules.length}${r.unknown.length ? ` (+${r.unknown.length} of unknown type, skipped)` : ''}`);
  say('  #  type                deck ch   x      y      w      d    rot');
  r.modules.forEach((m, i) => {
    const p = m.placed;
    say(`  ${String(i).padStart(2)} ${p.type.padEnd(19)} ${String(p.deck ?? '-').padStart(3)} ${String(p.channel ?? '-').padStart(3)} ${String(p.x).padStart(6)} ${String(p.y).padStart(6)} ${String(Math.round(m.bounds.w * 10) / 10).padStart(6)} ${String(Math.round(m.bounds.h * 10) / 10).padStart(6)} ${String(p.rot).padStart(4)}${p.mirrored ? ' mirrored' : ''}`);
  });
  const lp = layoutProblems(build);
  say(lp.overlaps.length ? `OVERLAPS (${lp.overlaps.length}):` : 'Overlaps: none');
  for (const o of lp.overlaps) say(`  - #${o.a} ${o.aType} and #${o.b} ${o.bType} share ${o.w} x ${o.h} mm`);
  if (lp.tucked.length) say(`Tucked (footprints overlap, controls clear, allowed): ${lp.tucked.length} pairs, for example ${lp.tucked.slice(0, 3).map((o) => `#${o.a} ${o.aType} / #${o.b} ${o.bType}`).join('; ')}`);
  say(lp.outside.length ? `OUTSIDE THE BODY (${lp.outside.length}):` : 'Outside the body: none');
  for (const o of lp.outside) say(`  - #${o.index} ${o.type}: ${[o.left && `${o.left} mm past the left edge`, o.right && `${o.right} mm past the right edge`, o.back && `${o.back} mm past the back edge`, o.front && `${o.front} mm past the front edge`].filter(Boolean).join(', ')}`);
  let errors = 0;
  try {
    const v = validate(r, { vet: false });
    errors = v.errors;
    const order = { error: 0, warning: 1, info: 2 } as Record<string, number>;
    const issues = [...v.issues].sort((a, b) => (order[a.severity] ?? 3) - (order[b.severity] ?? 3));
    say(`Engine issues: ${v.errors} errors, ${issues.filter((i) => i.severity === 'warning').length} warnings, ${issues.filter((i) => i.severity !== 'error' && i.severity !== 'warning').length} suggestions`);
    for (const i of issues) say(`  [${i.severity}] ${i.ruleId}: ${i.title}`);
  } catch (e) { say(`The rules engine threw: ${e instanceof Error ? e.message : String(e)}`); ok = false; }
  try { say(`Price estimate: $${Math.round(priceBuild(r).total)}`); } catch { say('Price estimate: could not be computed'); ok = false; }
  if (lp.overlaps.length || lp.outside.length || errors > 0 || r.unknown.length) ok = false;
  const svg = topViewSvg(build, `${mode === 'check' ? 'Flagship' : rec.x.hl ? 'Hand-laid' : 'Converted'}: ${rec.m} style (${id})`);
  writeFileSync(resolve(outDir, `${id}.svg`), svg);
  say(`Top view: ${resolve(outDir, `${id}.svg`)}`);
  if (mode === 'topview' && env.LIB_FLAGSHIP_STARTER === '1') {
    const starter: FlagshipFile = {
      id, base: build.base,
      body: { width: c.width, depth: c.depth, height: c.height, corner: c.corner, material: c.material, finish: c.finish, color: c.color, faceColor: c.faceColor, faceMaterial: c.faceMaterial, faceFinish: c.faceFinish, ...(c.sections?.length ? { sections: c.sections } : {}), ...(c.endCaps ? { endCaps: c.endCaps } : {}), ...(c.feet ? { feet: c.feet } : {}), ...(c.feetHeight !== undefined ? { feetHeight: c.feetHeight } : {}) },
      look: build.look, system: build.system,
      parts: build.modules.map((m) => ({ type: m.type, ...(m.deck ? { deck: m.deck } : {}), ...(m.channel ? { channel: m.channel } : {}), params: m.params, x: m.x, y: m.y, ...(m.rot ? { rot: m.rot } : {}), ...(m.mirrored ? { mirrored: true } : {}), ...(m.face && m.face !== 'top' ? { face: m.face } : {}) })),
      notes: 'Starter written by topview.mjs --starter from the converted unit. Move the parts to match the reference.',
    };
    writeFileSync(resolve(outDir, `${id}.starter.json`), JSON.stringify(starter, null, 1));
    say(`Starter flagship file: ${resolve(outDir, `${id}.starter.json`)}`);
  }
}
say(mode === 'check' ? (ok ? 'RESULT: PASS' : 'RESULT: FAIL') : '');
writeFileSync(resolve(outDir, `${id || 'unknown'}.txt`), `${lines.join('\n')}\n`);
