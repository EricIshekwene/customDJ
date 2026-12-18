/**
 * Second half of the library conversion. Builds every record of data.json with the real engine, writes the final
 * body size, part count and fidelity back into data.json and writes session/LIBRARY-COVERAGE.md.
 *   cd app && npx vitest run --config ../tools/library/vitest.gen.config.mjs finalize      (convert.mjs runs this by itself)
 */
import { existsSync, readFileSync, writeFileSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { fitRecord, positionsOf } from '../../app/src/core/library/fit';
import type { FitResult } from '../../app/src/core/library/fit';
import { flagshipToBuild, layoutProblems, validateFlagship } from '../../app/src/core/library/flagship';
import type { FlagshipFile } from '../../app/src/core/library/flagship';
import { assembleRecord, buildRecord, layoutIsClean, upgradeRecord } from '../../app/src/core/library/index';
import type { LibraryRecord } from '../../app/src/core/library/index';
import type { Build } from '../../app/src/core/types';
import { SIZE_LIMITS, defaultChassis, defaultSystem } from '../../app/src/core/defaults';
import { priceBuild } from '../../app/src/core/pricing/engine';
import { getModuleDef } from '../../app/src/core/registry';
import { resolveBuild } from '../../app/src/core/resolve';
import { validate } from '../../app/src/core/rules';
import { applyFixChecked } from '../../app/src/core/store';
import { sanitizeBuild } from '../../app/src/core/sanitize';

const HERE = dirname(fileURLToPath(import.meta.url));
const SIZE_LIMITS_W = SIZE_LIMITS.width; const SIZE_LIMITS_D = SIZE_LIMITS.depth;
const DATA = resolve(HERE, '../../app/src/core/library/data.json');
const STATS = resolve(HERE, 'convert-stats.json');
const OUT = resolve(HERE, '../../session/LIBRARY-COVERAGE.md');

const recs = JSON.parse(readFileSync(DATA, 'utf8')) as LibraryRecord[];
const stats = JSON.parse(readFileSync(STATS, 'utf8')) as {
  phase: number;
  types: Record<string, { rows: number; mapped: number; approximated: number; dropped: number; targets: Record<string, number> }>;
  models: Record<string, { rows: number; mapped: number; flags: string[]; msrp: number | null; size: string | null; untraits?: string[]; rules?: string[] }>;
};
/** round 6 result per unit (base, physical decks, built width and depth, decks, channels), for the before and after lists */
const beforeFile = resolve(HERE, 'round6-before.json');
const before6 = (existsSync(beforeFile) ? JSON.parse(readFileSync(beforeFile, 'utf8')) : {}) as Record<string, [string, number, number, number, number, number]>;
const likeness = new Map<string, { score: number; missing: string[] }>();
const warned: string[] = [];
const sanitized: string[] = [];
let sectioned = 0;

// position hints from the research (written by convert.mjs beside the stats): only used here, never shipped
const hintsFile = resolve(HERE, 'hints.json');
const hints = (existsSync(hintsFile) ? JSON.parse(readFileSync(hintsFile, 'utf8')) : {}) as Record<string, Pick<LibraryRecord['x'], 'dh' | 'gh' | 'sh'>>;
for (const rec of recs) { const h = hints[rec.i]; if (h && !rec.x.hl) Object.assign(rec.x, h); }
// round 10: every part's settings as today's (ModuleDef.upgrade: a jog's old `center` becomes its centre display), so
// data.json holds upgraded settings and a library build round-trips sanitize unchanged
for (let k = 0; k < recs.length; k++) recs[k] = upgradeRecord(recs[k]);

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
const flagshipOk: string[] = []; const flagshipBad: string[] = []; const flagshipRaised: string[] = [];
const heightOnly = new Set<string>();
const fits = new Map<string, FitResult>();
const fallback: string[] = [];
const spacingUse: Record<string, number> = { standard: 0, compact: 0, tight: 0 };
const applyFit = (rec: LibraryRecord): FitResult | null => {
  delete rec.x.ps; delete rec.x.sp; delete rec.x.gr; delete rec.x.stk;
  const fit = fitRecord(rec);
  if (!fit) return null;
  if (fit.spacing !== 'standard') rec.x.sp = fit.spacing;
  rec.x.ps = positionsOf(fit.build);
  if (fit.stacked) rec.x.stk = 1;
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
      parts: fl.parts.map(([type, params, x, y, rot, slot, mirrored, face]) => {
        const scope = getModuleDef(type)?.scope;
        return { type, params, x, y, rot: rot as 0 | 90 | 180 | 270, ...(scope === 'deck' ? { deck: slot } : {}), ...(scope === 'channel' ? { channel: slot } : {}), ...(mirrored ? { mirrored: true } : {}), ...(face === 1 ? { face: 'front' as const } : face === 2 ? { face: 'rear' as const } : {}) };
      }),
    };
    const why: string[] = validateFlagship(file, rec.i).slice(0, 3);
    if (why.length === 0) {
      try {
        const fb = flagshipToBuild(file, { base: rec.s, brand: rec.b, model: rec.m });
        const lp = layoutProblems(fb);
        if (lp.overlaps.length) why.push(`${lp.overlaps.length} overlapping pairs`);
        if (lp.outside.length) why.push(`${lp.outside.length} parts outside the body`);
        let v = validate(resolveBuild(fb), { vet: false });
        // a body too low for its sockets (a rule newer than the file): the engine's own fix raises the shell, the layout is untouched
        for (let round = 0; round < 3 && v.errors > 0; round++) {
          const fx = v.issues.filter((i) => i.severity === 'error').map((i) => i.fix).find((f) => f && f.kind === 'setChassis' && Object.keys(f.patch).every((k) => k === 'height'));
          if (!fx || fx.kind !== 'setChassis' || typeof fx.patch.height !== 'number') break;
          flagshipRaised.push(`${rec.i}: body shell ${fl.body.height} -> ${fx.patch.height} mm so the sockets fit`);
          fl.body = { ...fl.body, height: fx.patch.height };
          v = validate(resolveBuild(flagshipToBuild({ ...file, body: fl.body }, { base: rec.s, brand: rec.b, model: rec.m })), { vet: false });
        }
        if (v.errors > 0) why.push(`engine errors: ${v.issues.filter((i) => i.severity === 'error').map((i) => i.ruleId).join(', ')}`);
      } catch (e) { why.push(`does not build: ${e instanceof Error ? e.message : String(e)}`); }
    }
    if (why.length === 0) {
      rec.x.hl = fl.parts;
      if (fl.base) rec.s = fl.base;
      rec.x.ch = { ...rec.x.ch, ...fl.body };
      if (fl.look) rec.x.lk = { ...(rec.x.lk ?? {}), ...fl.look };
      if (fl.system) rec.x.sy = { ...rec.x.sy, ...fl.system };
      // a hand-laid file may name the maker's software: a saved build carries only the builder's own chips (R4-16)
      if (Array.isArray(rec.x.sy.software)) {
        const CHIPS = ['Laptop DJ software (MIDI)', 'Open-source DJ software', 'Tablet and phone DJ apps', 'Stems-capable software'];
        const own = rec.x.sy.software.filter((q) => CHIPS.includes(q));
        rec.x.sy.software = own.length || rec.x.sy.software.length === 0 ? own : [CHIPS[0]];
      }
      rec.x.dk = []; rec.x.g = []; delete rec.x.st; delete rec.x.dh; delete rec.x.gh; delete rec.x.sh; delete rec.x.mr;
      rec.x.pd = Math.max(0, ...file.parts.map((q) => q.deck ?? 0));
      flagshipOk.push(rec.i);
    } else flagshipBad.push(`${rec.i}: ${why.join('; ')}`);
  }
  /* RING RULE, sizes: pads and ring buttons as large as the real body allows, measured with the catalog's real footprints */
  {
    const rg0 = (rec.x as { rg?: Record<string, number> }).rg;
    if (rg0 && !rec.x.hl && rec.x.tw > 0 && rec.x.td > 0 && rec.x.g[rg0.grid]) {
      const SIZE_MM: Record<string, number> = { mini: 8, small: 11, medium: 15, large: 22, pad: 28, 'big-pad': 34 };
      const gp = rec.x.g[rg0.grid][1];
      let mm = gp.size === 'custom' ? Number(gp.sizeMm) : SIZE_MM[String(gp.size ?? 'pad')] ?? 28;
      const minGap = getModuleDef('button-grid')?.params.find((q) => q.key === 'gap')?.min ?? 1.5;
      for (let tries = 0; tries < 16 && mm >= 8; tries++) {
        for (const i of Object.values(rg0)) if (rec.x.g[i]) Object.assign(rec.x.g[i][1], { size: 'custom', sizeMm: mm, gap: minGap });
        const rm = resolveBuild(assembleRecord(rec, 'tight').build).modules;
        const sz = (i: number | undefined): { w: number; h: number } => (i === undefined || !rm[i] ? { w: 0, h: 0 } : { w: rm[i].bounds.w, h: rm[i].bounds.h });
        const G = sz(rg0.grid);
        const needW = sz(rg0.left).w + G.w + sz(rg0.right).w + 2; const needH = sz(rg0.top).h + G.h + sz(rg0.bottom).h + 2;
        if (needW <= rec.x.tw && needH <= rec.x.td) break;
        mm -= 1;
      }
    }
  }
  let fit = rec.x.hl ? null : applyFit(rec);
  /* RING RULE, second half: the pad grid with its button rows and columns set out as one block, centred on the body */
  const rg = (rec.x as { rg?: Record<string, number> }).rg; delete (rec.x as { rg?: Record<string, number> }).rg;
  const ringLayout = (): void => {
  if (rg && rec.x.ps && rec.x.pd === 0 && !rec.x.st) {
    const keep = [...rec.x.ps]; const keepSize: [number, number] = [rec.w, rec.dp]; const keepGr = rec.x.gr;
    // the block is set out on the real body when it fits there, even if the generic fit had to grow the body
    if (rec.x.tw >= SIZE_LIMITS_W[0] && rec.x.td >= SIZE_LIMITS_D[0]) { rec.w = Math.round(rec.x.tw); rec.dp = Math.round(rec.x.td); }
    const b0 = buildRecord(rec).build; const rm = resolveBuild(b0).modules;
    const size = (i: number | undefined): { w: number; h: number } => (i === undefined || i < 0 || !rm[i] ? { w: 0, h: 0 } : { w: rm[i].bounds.w, h: rm[i].bounds.h });
    const G = size(rg.grid); const T = size(rg.top); const Rr = size(rg.right); const L = size(rg.left); const B = size(rg.bottom);
    const gapR = 1;
    const totalW = L.w + G.w + Rr.w + (L.w ? gapR : 0) + (Rr.w ? gapR : 0); const totalH = T.h + G.h + B.h + (T.h ? gapR : 0) + (B.h ? gapR : 0);
    const W = b0.chassis.width; const D = b0.chassis.depth;
    if (G.w > 0 && totalW <= W && totalH <= D) {
      const half2 = (q: number): number => Math.round(q * 2) / 2;
      const x0 = half2((W - totalW) / 2); const y0 = half2((D - totalH) / 2);
      const gx = x0 + (L.w ? L.w + gapR : 0); const gy = y0 + (T.h ? T.h + gapR : 0);
      const put = (i: number | undefined, x: number, y: number): void => { if (i === undefined || i < 0) return; rec.x.ps![i * 3] = half2(x); rec.x.ps![i * 3 + 1] = half2(y); rec.x.ps![i * 3 + 2] = 0; };
      put(rg.grid, gx, gy); put(rg.top, gx + (G.w - T.w) / 2, y0); put(rg.left, x0, gy + (G.h - L.h) / 2); put(rg.right, gx + G.w + gapR, gy + (G.h - Rr.h) / 2); put(rg.bottom, gx + (G.w - B.w) / 2, gy + G.h + gapR);
      // whatever else the unit has keeps its fitted place when that is still free, else takes the first free corner
      const ringIdx = new Set(Object.values(rg));
      let ok = layoutIsClean(buildRecord(rec).build);
      if (!ok) {
        for (let i = 0; i < rm.length && !ok; i++) {
          if (ringIdx.has(i)) continue;
          for (const [cx, cy] of [[W - rm[i].bounds.w - 1, D - rm[i].bounds.h - 1], [1, D - rm[i].bounds.h - 1], [W - rm[i].bounds.w - 1, 1], [1, 1]] as Array<[number, number]>) {
            rec.x.ps![i * 3] = half2(cx); rec.x.ps![i * 3 + 1] = half2(cy); rec.x.ps![i * 3 + 2] = 0;
            if (layoutIsClean(buildRecord(rec).build)) { ok = true; break; }
          }
        }
      }
      if (!ok) { rec.x.ps = keep; [rec.w, rec.dp] = keepSize; } else if (within3(rec.w, rec.dp, rec.x.tw, rec.x.td)) delete rec.x.gr;
    } else { [rec.w, rec.dp] = keepSize; if (keepGr) rec.x.gr = keepGr; }
  }
  };
  if (fit) ringLayout();
  let { build, report } = buildRecord(rec);
  if (report.remaining.length && !rec.x.hl) {
    // completeness errors: learn the engine's own fixes on the arranged build, bake them into the record, fit again
    delete rec.x.ps; delete rec.x.sp;
    ({ build, report } = buildRecord(rec, applyFixChecked));
  }
  if (report.fixData.length) {
    if (report.fixData.every((f) => f.kind === 'setChassis' && Object.keys(f.patch).every((k) => k === 'height'))) heightOnly.add(rec.i);
    for (const f of report.fixData) {
      if (f.kind === 'setSystem') Object.assign(rec.x.sy, f.patch);
      else if (f.kind === 'setChassis') Object.assign(rec.x.ch, f.patch);
      else if (f.kind === 'addModule') {
        const deckScope = getModuleDef(f.type)?.scope === 'deck';
        (deckScope ? rec.x.dk : rec.x.g).push([f.type, f.params ?? {}]);
        if (deckScope && rec.x.dh) rec.x.dh.push(0); else if (!deckScope && rec.x.gh) rec.x.gh.push(0);
      }
    }
    if (rec.x.pd === 0 && rec.x.dk.length) rec.x.pd = 1;
    fit = applyFit(rec);
    if (fit) ringLayout();
    const again = buildRecord(rec);
    if (again.report.remaining.length === 0) { build = again.build; report = { ...again.report, errors: report.errors, fixes: report.fixes, grew: again.report.grew }; }
  }
  if (!rec.x.hl && (!fit || !rec.x.ps)) fallback.push(rec.i);
  if (fit && rec.x.ps) { fits.set(rec.i, fit); spacingUse[fit.spacing] += 1; }
  /* three faceplate panels (deck, mixer, deck) measured off the fitted layout, when the converter asked for them */
  const wantSec = (rec.x as { sec?: number }).sec; delete (rec.x as { sec?: number }).sec;
  if (wantSec && !rec.x.hl && !rec.x.stk) {
    const rm = resolveBuild(build).modules;
    const stripsB = rm.filter((m) => m.placed.type === 'channel-strip').map((m) => m.bounds);
    if (stripsB.length) {
      const W = build.chassis.width; const D = build.chassis.depth;
      let L = Math.min(...stripsB.map((q) => q.x)); let R = Math.max(...stripsB.map((q) => q.x + q.w));
      // the mixer panel takes the global parts that stand against the strips; it never cuts through a deck part
      const deckB = rm.filter((m) => m.placed.deck).map((m) => m.bounds);
      const leftLimit = Math.max(0, ...deckB.filter((q) => q.x + q.w / 2 < W / 2 && q.x + q.w <= L + 0.5).map((q) => q.x + q.w));
      const rightLimit = Math.min(W, ...deckB.filter((q) => q.x + q.w / 2 > W / 2 && q.x >= R - 0.5).map((q) => q.x));
      L = Math.round(((L + leftLimit) / 2) * 2) / 2; R = Math.round(((R + rightLimit) / 2) * 2) / 2;
      // symmetric about the centre line
      const half = Math.min(W / 2 - L, R - W / 2);
      if (half >= 20 && W / 2 - half >= 40) {
        L = W / 2 - half; R = W / 2 + half;
        const sections = [
          { id: 'deck-left', x: 0, y: 0, w: L, h: D },
          { id: 'mixer', x: L, y: 0, w: R - L, h: D, ...(wantSec === 2 ? { drop: 1.5 } : {}) },
          { id: 'deck-right', x: R, y: 0, w: W - R, h: D },
        ];
        const clean = sanitizeBuild({ ...build, chassis: { ...build.chassis, sections } })?.chassis.sections;
        if (clean && clean.length === 3) { rec.x.ch = { ...rec.x.ch, sections: clean }; build = { ...build, chassis: { ...build.chassis, sections: clean } }; sectioned += 1; }
      }
    }
  }
  /* what loads must survive the app's own sanitize unchanged (startFrom runs it): body fields it corrects are stored corrected */
  {
    const clean = sanitizeBuild(JSON.parse(JSON.stringify(build)));
    if (clean) {
      const cc = clean.chassis as unknown as Record<string, unknown>; const bc = build.chassis as unknown as Record<string, unknown>;
      const keys = [...new Set([...Object.keys(cc), ...Object.keys(bc)])].filter((k) => JSON.stringify(cc[k]) !== JSON.stringify(bc[k]));
      if (keys.length) {
        const ch = rec.x.ch as Record<string, unknown>;
        for (const k of keys) { if (cc[k] === undefined) delete ch[k]; else ch[k] = cc[k]; }
        build = { ...build, chassis: clean.chassis };
        sanitized.push(`${rec.i}: ${keys.join(', ')}`);
      }
    }
  }
  const r = resolveBuild(build);
  /* likeness from data: which recognisable traits this build carries (0 to 8) */
  {
    const fa = (rec.x as { fa?: number }).fa; delete (rec.x as { fa?: number }).fa;
    const mods = build.modules; const missing: string[] = [];
    let sc = 0;
    const tick = (ok: boolean, what: string, pts = 1): void => { if (ok) sc += pts; else missing.push(what); };
    tick(within3(build.chassis.width, build.chassis.depth, rec.x.tw, rec.x.td) && rec.x.sz !== 'sib', rec.x.sz === 'sib' || !rec.x.tw ? 'no real size in the research' : 'body not at the real size', 2);
    tick(Boolean(rec.x.lk?.accent) && !fa, fa ? 'light colour taken from the family' : 'no light colour in the record');
    tick(Boolean(build.chassis.sections?.length || build.chassis.endCaps || build.chassis.sideCheeks && build.chassis.sideCheeks !== 'none' || (rec.x.ch.color && rec.x.ch.color !== '#1f1f22')), 'plain one-panel black body');
    const jog = mods.find((m) => m.type === 'jog' || m.type === 'platter');
    tick(!jog || Boolean(jog.params.rim || jog.params.color || jog.params.center || jog.params.ringColor || jog.params.motorized || jog.type === 'platter' || jog.params.size === 'custom'), 'jog with no trait of its own');
    const pads = mods.find((m) => m.type === 'pads' || (m.type === 'button-grid'));
    tick(!pads || Boolean(pads.params.led || pads.params.padColor || pads.params.color || pads.params.size), 'pads with no colour of their own');
    tick(Boolean(rec.x.lk?.capColor || rec.x.lk?.buttonColor || mods.some((m) => m.params.knobCap || m.params.knobColor || m.params.cap || m.params.capColor)), 'caps at the catalog default');
    tick((stats.models[rec.i]?.mapped ?? 0) >= 8, 'fewer than 8 control groups in the research');
    likeness.set(rec.i, { score: rec.x.hl ? 9 : sc, missing });
  }
  let verdict: { errors: number; issues: Array<{ severity: string; ruleId: string }> } = { errors: 0, issues: [] };
  try { verdict = validate(r, { vet: false }); } catch (e) { threw.set(rec.s, (threw.get(rec.s) ?? 0) + 1); threwMsg = e instanceof Error ? e.message : String(e); }
  const tw = rec.x.tw; const td = rec.x.td;
  rec.w = build.chassis.width; rec.dp = build.chassis.depth; rec.h = build.chassis.height;
  rec.p = build.modules.length;
  // what loads: decks that carry parts (a battle mixer's pad blocks are not decks) and channel strips; the row says the same
  rec.bd = rec.s === 'mixer' || rec.s === 'addon' ? 0 : new Set(build.modules.filter((m) => m.deck).map((m) => m.deck)).size;
  rec.bn = build.modules.filter((m) => m.type === 'channel-strip').length;
  rec.d = rec.bd; rec.n = rec.bn;
  if (rec.ld && rec.ld <= rec.bd) delete rec.ld;
  {
    const words = [rec.t.split(',')[0]];
    if (rec.bd > 0 && rec.c !== 'turntable') words.push(`${rec.bd} deck${rec.bd === 1 ? '' : 's'}${rec.ld ? ` (switch to ${rec.ld})` : ''}`);
    if (rec.bn > 0) words.push(`${rec.bn} channel${rec.bn === 1 ? '' : 's'}`);
    if (rec.y) words.push(String(rec.y));
    rec.t = words.join(', ');
  }
  const realSize = rec.x.sz === 'pub' || rec.x.sz === '3p' || rec.x.sz === 'est';
  const kept = within3(rec.w, rec.dp, tw, td);
  if (rowsOk) byRows += 1;
  if (rowsOk && !kept && report.fixes.length === 0) grewOnly += 1;
  if (!kept && tw > 0 && td > 0) { growW.push(rec.w / tw); growD.push(rec.dp / td); grown.push(`${rec.b} ${rec.m}: real ${tw} x ${td} mm${rec.x.sz === 'sib' ? ' (from a sibling)' : ''}, built at ${rec.w} x ${rec.dp} mm`); }
  if (report.fixes.length) fixedModels += 1;
  // detailed: hand-laid, or real size kept within 3 %, at least 8 component rows mapped and no engine fix needed
  rec.f = rec.x.hl || (rowsOk && kept && realSize && (report.fixes.length === 0 || heightOnly.has(rec.i))) ? 1 : 0;
  // sizeKnown: the listed width and depth are the published (or third-party) ones and the build keeps them
  rec.k = (rec.x.sz === 'pub' || rec.x.sz === '3p') && kept ? 1 : 0;
  for (const u of report.unknown) unknownTypes.set(u, (unknownTypes.get(u) ?? 0) + 1);
  for (const e of report.errors) {
    const d = disagreements.get(e.ruleId) ?? { title: e.title, models: [], fixes: new Set<string>() };
    d.models.push(rec.i);
    disagreements.set(e.ruleId, d);
  }
  if (report.errors.length) for (const f of report.fixes) disagreements.get(report.errors[0].ruleId)?.fixes.add(f);
  if (verdict.errors > 0 || !layoutIsClean(build, !!rec.x.hl)) failing.push(`${rec.i}: ${report.remaining.join('; ') || 'layout not clean'}`);
  for (const i of verdict.issues) if (i.severity === 'warning') warnings.set(i.ruleId, (warnings.get(i.ruleId) ?? 0) + 1);
  try { const vv = validate(r); const ws = vv.issues.filter((i) => i.severity === 'warning' || i.severity === 'error'); if (ws.length && !rec.hd) warned.push(`${rec.i}: ${ws.map((i) => `${i.ruleId} (${i.severity})`).join(', ')}`); } catch { /* counted above */ }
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
{
  // round 16 (LIKE16): USERTEST-C UC4 (CDJ-3000 style) and UC5 (Xone:92 style), read back from this run's data
  const built = (id: string): Build | undefined => { const q = recs.find((x) => x.i === id); try { return q ? buildRecord(q).build : undefined; } catch { return undefined; } };
  const issuesOf = (b: Build): string => { const v = validate(resolveBuild(b), { vet: false }); return v.issues.length ? v.issues.map((i) => `${i.severity} ${i.ruleId}`).join(', ') : 'none'; };
  lines.push('## Round 16: the CDJ-3000 and Xone:92 styles read as the real units (LIKE16)', '');
  const cdj = built('pioneer-dj-cdj-3000');
  if (cdj) {
    const jog = cdj.modules.find((m) => m.type === 'jog');
    const tr = cdj.modules.find((m) => m.type === 'transport');
    const slots = cdj.modules.filter((m) => m.type === 'media-slot' && (m.face ?? 'top') === 'top').map((m) => String(m.params.media).toUpperCase());
    lines.push(`- **CDJ-3000 style (UC4)**, compared with the maker's top and three-quarter renders: jog top ${jog?.params.top} in ${jog?.params.platterColor} (was a touch-metal plate, which the top camera draws as a mirror of the white studio, so it read light silver), rim ${jog?.params.rimFinish} ${jog?.params.rimColor}, side ${jog?.params.side}; feet ${cdj.chassis.feet} ${cdj.chassis.feetHeight} mm with ${cdj.chassis.puckFeet} mm pucks (the real feet are 40 mm tall metal pucks, the engine stops at 30; was 6 mm round feet), shell ${cdj.chassis.height} mm so the top stays near the real 87 mm; CUE and PLAY lit ${tr?.params.keyLight === 'edge' ? 'round the edge on dark keys' : 'as whole keys'}; media slots on the top left of the screen: ${slots.join(' and ') || 'none'}. Issues on load: ${issuesOf(cdj)}.`);
  }
  const xone = built('allen-heath-xone-92'); const mk2 = built('allen-heath-xone-92-mk2');
  if (xone) {
    const mic = xone.modules.find((m) => m.type === 'fader-bank');
    const filt = xone.modules.filter((m) => m.type === 'single-knob' && m.params.legend === 'FREQ').map((m) => m.x).sort((a, b) => a - b);
    const strips = xone.modules.filter((m) => m.type === 'channel-strip').map((m) => m.x).sort((a, b) => a - b);
    lines.push(`- **Xone:92 style (UC5)**, laid out again from the reference top view of the silver original: faceplate ${xone.chassis.faceColor} ${xone.chassis.faceMaterial ?? ''} ${xone.chassis.faceFinish} with dark legends (was slate blue #454e5c); ${mic ? `${mic.params.count} MIC/RTN faders bottom left at x ${mic.x} mm` : 'no MIC/RTN faders'}; filter columns at x ${filt.join(' and ')} mm either side of the four strips (x ${strips[0]} to ${strips[strips.length - 1]} mm), each with LFO depth, LFO on, tap, resonance, HPF/BPF/LPF, FREQ and FILTER ON; ${xone.modules.length} parts. Issues on load: ${issuesOf(xone)}.`);
  }
  if (mk2) {
    const one = recs.find((x) => x.i === 'allen-heath-xone-92'); const two = recs.find((x) => x.i === 'allen-heath-xone-92-mk2');
    lines.push(`- **Xone:92 MK2 style**: hand-laid with the same layout, dark (faceplate ${mk2.chassis.faceColor}, black MIC/RTN and master insets, light legends), so the list counts both alike: "${one?.t}" and "${two?.t}" (the MK2 said 6 channels because the converter built the two MIC/RTN channels as strips). Issues on load: ${issuesOf(mk2)}.`);
  }
  lines.push('- **Not expressible yet** (asked of the 3D and core owners): metal (chrome) feet, a wide polished ring between a jog top and its side (`rim: plain` draws a 1 mm line), a dark touch-metal jog top seen from above, media slots placed on the top still also drawn on the front wall by the system sockets, printed panel outlines and red legends on a light faceplate, the DUCK / FILTER / XFADE toggles under each Xone strip, a headphone socket on the top.');
  lines.push('');
}
{
  // round 12 (LIB12): the round 10 user test's real-unit findings, counted from this run's data
  const byId = (id: string): LibraryRecord | undefined => recs.find((q) => q.i === id);
  const glossTops = recs.filter((q) => q.x.ch?.faceFinish === 'gloss').map((q) => q.i);
  lines.push('## Round 12: real units look like the real thing (LIB12)', '');
  lines.push(`- **Colour (Kontrol S8 style read light grey)**: the converter took "glossy display windows" for a gloss top plate, and the stage draws a gloss top as a mirror of the white studio from the top camera (a black top reads grey, a red one pink). A gloss on a display, window, strip or key no longer counts; a real gloss top is drawn satin, in plastic when the unit is plastic. Units with a gloss top plate now: ${glossTops.length}${glossTops.length ? ` (${glossTops.join(', ')})` : ''}. Every unit's top colour was checked against the first colour of its record: the only difference is rane-one-mkii (record "white", black on purpose since the round 7 user test).`);
  const relaid: Array<[string, number]> = [['numark-ns7', 11], ['rane-sixty-one', 4], ['native-instruments-traktor-kontrol-z2', 4]];
  lines.push(`- **Sparse units hand-laid** (from memory and the carried size, no picture): ${relaid.map(([id, was]) => { const q = byId(id); return q ? `${id} ${was} -> ${q.p} parts at ${q.w} x ${q.dp} mm` : `${id} missing`; }).join('; ')}.`);
  const tx = byId('teenage-engineering-tx-6');
  if (tx) lines.push(`- **TX-6 at its carried size**: ${tx.w} x ${tx.dp} mm (carried ${tx.x.tw} x ${tx.x.td}), six mini faders (core/BODY.md section 22) at 11 mm pitch under three knob rows.`);
  lines.push('- **Xone:92 and Xone:96**: the knob column above each fader-only strip is that channel\'s gain, EQ and sends (knob bank role `eq`), so the build knows every channel has a trim: no more "Channels 1 to 4 have no trim" under four full strips.');
  const limited: string[] = [];
  for (const q of recs.filter((x) => !x.hd)) {
    try { const v = validate(resolveBuild(buildRecord(q).build), { vet: false }); if (v.tone === 'limits') limited.push(`${q.i} (${v.limits.length ? v.limits.join('; ') : 'an optional row: ' + v.checklist.filter((c) => c.state === 'optional').map((c) => c.id).join(', ')})`); } catch { /* reported below */ }
  }
  lines.push(`- **"Playable, with limits"** with only suggestions in the list (${limited.length} units): ${limited.join('; ')}. Each is what the real unit lacks (no jog or no pitch fader, no mixer on a deck controller, no play key on an add-on), so the data stays, with two catalog gaps: the S8 and Twitch strips do nudge (their records say "replaces the jog wheel: slide to nudge") but the needle-search strip cannot say so, and their tempo encoders have no part that counts as tempo control. The headline and the list disagree because the rules file a limit under "suggestions" (reported to the rules owner).`);
  // the Performer and Four styles are near-identical boards: where their estimates part
  const priced = (['rane-performer', 'rane-four'] as const).map((id) => { const q = byId(id); return q ? priceBuild(resolveBuild(buildRecord(q).build)) : undefined; });
  if (priced[0] && priced[1]) {
    const line = (pb: NonNullable<typeof priced[0]>, re: RegExp): number => pb.lines.filter((l) => re.test(l.label)).reduce((t, l) => t + l.cost, 0);
    const drivers = [['motorised platters against jog wheels', /platter|jog wheel/i], ['magnetic against standard line faders', /line faders/i], ['top panels', /top panel/i]] as const;
    lines.push(`- **Price, Performer style against Four style** (information; pricing is not the library's): $${priced[0].total.toLocaleString("en-US")} against $${priced[1].total.toLocaleString("en-US")} est. (the real ones list about $2,200 and $1,800). Parts differ by $${Math.round(priced[0].parts - priced[1].parts)} and the margin roughly doubles that: ${drivers.map(([what, re]) => `${what} ${Math.round(line(priced[0]!, re) - line(priced[1]!, re)) >= 0 ? '+' : '−'}$${Math.abs(Math.round(line(priced[0]!, re) - line(priced[1]!, re)))}`).join(', ')}.`);
  }
  lines.push('');
}
{
  // round 8: what the hand-laid units carry now (counted from this run's data)
  const hand = recs.filter((q) => q.x.hl);
  const withPanels = hand.filter((q) => (q.x.ch.sections?.length ?? 0) > 0);
  const withWall = hand.filter((q) => q.x.hl!.some((p) => (p[7] ?? 0) > 0));
  const wallParts = hand.reduce((t, q) => t + q.x.hl!.filter((p) => (p[7] ?? 0) > 0).length, 0);
  const withFeet = hand.filter((q) => q.x.ch.feet !== undefined || q.x.ch.endCaps !== undefined);
  let tuckedUnits = 0; let tuckedPairs = 0;
  for (const q of hand) { try { const t = layoutProblems(buildRecord(q).build).tucked.length; if (t) { tuckedUnits += 1; tuckedPairs += t; } } catch { /* reported below as failing */ } }
  lines.push('## Round 8: hand-laid units carry the body blocks, wall parts and real control footprints', '');
  lines.push('| Measure | Round 7 | Now |', '|---|---|---|');
  lines.push(`| Hand-laid units | 47 | ${hand.length} |`);
  lines.push(`| Hand-laid units with faceplate panels and seams (\`chassis.sections\`) | 1 | **${withPanels.length}** (${withPanels.map((q) => q.i).join(', ')}) |`);
  lines.push(`| Hand-laid units with parts on the front wall (\`face: 'front'\`) | 0 (the loader dropped \`face\`) | **${withWall.length}** units, ${wallParts} parts (${withWall.map((q) => q.i).join(', ')}) |`);
  lines.push(`| Hand-laid units that say their feet or end caps | 9 | **${withFeet.length}** |`);
  lines.push(`| Units with a control tucked inside another part's rectangle (key beside a round platter, meter between knob columns) | 0 (rectangles had to clear) | ${tuckedUnits} units, ${tuckedPairs} pairs |`);
  lines.push('');
  lines.push('- **Overlap test**: `layoutProblems` (app/src/core/library/flagship.ts) and this finalize step now test real control footprints with the engine\'s `controlsCollide` (1 mm between controls) instead of part rectangles; parts on a wall are compared with that wall only and must stay inside `wallSize`. `layoutIsClean(build, true)` is the same test for the library tests.');
  lines.push('- **`face` pass-through**: `FlagshipPart.face`, an optional 8th entry in the compact `hl` list (1 = front, 2 = rear), `validateFlagship` checks the catalog allows the wall. Body fields `sections`, `endCaps`, `feet`, `feetHeight` are validated and carried as given.');
  lines.push('- **Measured dossiers**: `tools/library/flagships/gen-from-dossier.cjs` turns a device dossier into a flagship file (FORMAT.md, "From a measured dossier"). First unit: `rane-four` (153 top controls and 14 front parts -> 80 parts, scorecard in tools/library/flagships/controllers/NOTES-rane-four.md).');
  lines.push('- **Older hand-laid units**: `tools/library/flagships/apply-blocks.cjs` added panels with seams, feet, the jog centre display or platter look and a few front-wall parts to pioneer-dj-ddj-flx10, pioneer-dj-ddj-rev7, pioneer-dj-cdj-3000, pioneer-dj-djm-900nxs2, technics-sl-1200mk7, rane-one-mkii, rane-one, alphatheta-xdj-az, denon-dj-sc6000-prime, pioneer-dj-ddj-flx4 and allen-heath-xone-96. No existing part was moved.');
  lines.push('- **The flat top views** (topview.mjs, check-flagship.mjs) draw the panel seams and show front-wall parts on a strip under the faceplate.');
  lines.push('- **Round 7 user test, real gear**: new hand-laid files for ableton-push-3 (one 8 x 8 grid, screen and encoders across the top), allen-heath-xone-k2 (faders above the key matrix) and reloop-mixtour-pro (narrow 129 x 310, no jogs), all three laid out from memory and the published size, no picture. rane-one-mkii is black, the pads of pioneer-dj-djm-s11, pioneer-dj-djm-s7 and rane-seventy-two-mkii light in cue colours. `SIZE_FIX` in convert.mjs gives real sizes to units whose size was missing or borrowed from a sibling of another kind: numark-ns7 (762 x 403, a shop\'s spec page), and from memory, read as estimates: rane-sixty-one and rane-sixty-two (254 x 363), the Kontrol Z2 (320 x 355), xdj-aero (620 x 341), xdj-r1 (617 x 354), dn-hc4500 (482 x 133, rack width), the Jogvision (530 x 275); reloop-mixtour loses the jogs inferred for an empty record, intech-studio-grid is one 16-encoder module. Still too big for their real size (parts that do not fit, not fixed this round): teenage-engineering-tx-6, monster-go-dj, korg-kaoss-dj, hercules-djcontrol-mix and -starlight, numark-dj2go2-touch.');
  lines.push('- **R7-6**: a hand-laid unit whose faceplate is smaller than its published size carries `LibraryEntry.sizeNote` ("top 783 × 376 mm, overall 783 × 402 mm with what sticks out") for the picker row.');
  lines.push('');
}
{
  const vis = recs.filter((q) => !q.hd); const hid = recs.filter((q) => q.hd);
  const pubV = vis.filter((q) => q.x.sz === 'pub' || q.x.sz === '3p');
  const listedV = vis.filter((q) => q.x.sz === 'pub' || q.x.sz === '3p' || q.x.sz === 'est');
  const areaOf = (q: LibraryRecord): number => (q.x.tw > 0 && q.x.td > 0 ? (q.w * q.dp) / (q.x.tw * q.x.td) : 1);
  const swapped = vis.filter((q) => q.x.tw > 0 && q.x.td > 0 && ((q.x.tw > q.x.td * 1.15 && q.w < q.dp * 0.87) || (q.x.td > q.x.tw * 1.15 && q.dp < q.w * 0.87)));
  const accents = recs.filter((q) => q.x.lk?.accent).length;
  lines.push('## Round 7: honest list, real sizes, likeness (before = round 6 data, after = this run)', '');
  lines.push('| Measure | Before | After |', '|---|---|---|');
  lines.push(`| Units listed in the picker | 369 | **${vis.length}** (${hid.length} hidden: not units you can build on) |`);
  lines.push(`| Published or third-party size, built within 3% | 103 of 119 (86.6%) | **${keptOf(pubV)} of ${pubV.length} (${pct(keptOf(pubV), pubV.length)})** |`);
  lines.push(`| Published or third-party size, built over 1.3 times the real footprint | 10 | **${pubV.filter((q) => areaOf(q) > 1.3).length}** |`);
  lines.push(`| Any listed size (incl. the researcher's estimates), built within 3% | 248 of 292 | ${keptOf(listedV)} of ${listedV.length} (${pct(keptOf(listedV), listedV.length)}) |`);
  lines.push(`| Any listed size, built over 1.3 times the real footprint | 26 | ${listedV.filter((q) => areaOf(q) > 1.3).length} |`);
  lines.push(`| Units turned the wrong way (wide where the real one is tall) | 0 (26 in the user test, one version earlier) | ${swapped.length} |`);
  lines.push(`| Units with a light colour of their own or their family's | 146 | ${accents} |`);
  lines.push(`| Converted controllers with three faceplate panels (deck, mixer, deck) | 0 | ${sectioned} |`);
  lines.push(`| Units that load with a warning or error under the full rules (visible units) | 2 | ${warned.length} |`);
  lines.push(`| \`system.software\` | maker strings cut at 28 characters | only the builder's own four chips; names kept as search words in \`sw\` |`, '');
  lines.push(`### Hidden: kept in data.json with a reason, never listed (${hid.length})`, '');
  for (const q of hid) lines.push(`- ${q.b} ${q.m} (\`${q.i}\`): ${q.hd}`);
  lines.push('', '### Reclassified by a rule (what the unit is built as changed)', '', '| Unit | Round 6 | Now | Rule |', '|---|---|---|---|');
  let nRe = 0;
  for (const q of recs) {
    const b = before6[q.i]; const rules = stats.models[q.i]?.rules ?? [];
    const baseChanged = b && (b[0] !== q.s || b[1] !== q.x.pd);
    if (!baseChanged && rules.length === 0) continue;
    nRe += 1;
    lines.push(`| ${q.i}${q.hd ? ' (hidden)' : ''} | ${b ? `${b[0]}, ${b[1]} deck${b[1] === 1 ? '' : 's'}, ${b[2]} x ${b[3]}` : 'n/a'} | ${q.s}, ${q.x.pd} deck${q.x.pd === 1 ? '' : 's'}, ${q.w} x ${q.dp} | ${rules.join('; ') || 'row and build now agree'} |`);
  }
  lines.push('', `${nRe} units. The rules are in tools/library/convert.mjs (search for RULE): jog, add-on, pocket mixer, ring, strip, screen, deck and section.`, '');
  const off = vis.filter((q) => (q.x.sz === 'pub' || q.x.sz === '3p' || q.x.sz === 'est') && !within3(q.w, q.dp, q.x.tw, q.x.td)).sort((a, b) => areaOf(b) - areaOf(a));
  lines.push(`### Still off size (${off.length} visible units with a listed size; * = published or third-party)`, '', '| Unit | Real | Built | Footprint | Why |', '|---|---|---|---|---|');
  for (const q of off) {
    const why = q.x.hl ? 'hand-laid file at its own size' : q.c === 'turntable' ? 'the shortest tonearm and its rest need more depth than this portable deck has'
      : q.s === 'addon' ? 'banks at their smallest pitch (faders 18 mm apart, knobs 3 mm apart) are still larger than the real, denser panel'
        : q.x.td < 130 ? 'a body this shallow has its controls side by side in one row; our strips, jogs and pads stack front to back'
          : q.x.tw < 200 ? 'narrower than two of our deck blocks beside a mixer; parts are stacked and still need the room'
            : 'at tight spacing with pocket options the parts still need this much';
    lines.push(`| ${q.i}${q.x.sz === 'est' ? '' : ' *'} | ${q.x.tw} x ${q.x.td} | ${q.w} x ${q.dp} | x${areaOf(q).toFixed(2)} | ${why} |`);
  }
  const worstL = vis.filter((q) => !q.x.hl).map((q) => ({ q, l: likeness.get(q.i) ?? { score: 0, missing: [] } })).sort((a, b) => a.l.score - b.l.score || areaOf(b.q) - areaOf(a.q) || (a.q.i < b.q.i ? -1 : 1)).slice(0, 25);
  lines.push('', '### Worst 25 for likeness', '', 'Score 0 to 8 from the data alone: real size kept (2), a light colour of its own, a body that is not a plain black one-panel box, a jog with a trait of its own, pads with their own light, caps that are not the catalog default, 8 or more control groups in the research. Hand-laid units are not ranked. These are the next candidates for a hand-laid file.', '', '| Unit | Score | Missing |', '|---|---|---|');
  for (const w of worstL) lines.push(`| ${w.q.i} | ${w.l.score} | ${w.l.missing.join('; ')} |`);
  const hist = [0, 0, 0, 0, 0, 0, 0, 0, 0];
  for (const q of vis) if (!q.x.hl) hist[Math.min(8, likeness.get(q.i)?.score ?? 0)] += 1;
  lines.push('', `Likeness score spread over the ${vis.filter((q) => !q.x.hl).length} converted visible units (score 0 to 8): ${hist.map((n, i) => `${i}: ${n}`).join(', ')}.`, '');
  const stk = vis.filter((q) => q.x.stk);
  lines.push(`### Decks stacked instead of beside the mixer (${stk.length})`, '', `The real body is too small for one of our deck blocks on each side of the mixer, so deck parts take the free places nearest to their research positions (\`x.stk\`): ${stk.map((q) => q.i).join(', ') || 'none'}.`, '');
  lines.push('### Pictures', '', 'In the app (3D): session/shots/round7-library/ (DDJ-FLX6 and DDJ-REV5 with three panels, DDJ-800 with round jog screens and rainbow pads, Kontrol S3, Launchpad Pro with its ring, Xone:K2, TX-6). Flat top views in mm of any unit: `node tools/library/topview.mjs <id>` writes tools/library/topviews/.', '');
  lines.push(`### Visible units that load with a warning or error under the full rules (${warned.length})`, '', ...(warned.length ? warned.map((w) => `- ${w}`) : ['None.']), '');
}
lines.push(`Written by tools/library/finalize.ts (after tools/library/convert.mjs, phase ${stats.phase}). ${total} models, ${detailed} detailed, ${total - detailed} approximate, ${failing.length} failing. data.json is ${kB} kB. The round 5 report is kept in tools/library/coverage-before.md.`, '');
lines.push('A model is **detailed** when it was laid out by hand (a flagship file), or when its real size is kept within 3%, at least 8 of its component rows were mapped to builder parts and no engine fix was needed. Everything else is approximate.', '');
lines.push('## Earlier: before and after (round 5 -> this run)', '', '| Measure | Round 5 | Round 6 |', '|---|---|---|');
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
if (flagshipRaised.length) lines.push(`Merged with the body shell raised by the engine's own fix (the file is unchanged; its owner should set the height): ${flagshipRaised.join('; ')}.`, '');
if (sanitized.length) lines.push(`Body fields the app's sanitize corrects on load, stored corrected so a loaded unit is identical after a save and reload (the source file or rule should be fixed by its owner): ${sanitized.join('; ')}.`, '');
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
