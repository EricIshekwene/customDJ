/**
 * Reference library: 369 real units as starting points for a build ("In the style of ...").
 *
 * data.json (written by tools/library/convert.mjs, sizes and part counts filled in by tools/library/finalize.ts)
 * is loaded with a dynamic import, so it is its own chunk and the first paint never waits for it.
 * A record is a list of the builder's own modules with params plus chassis, look and system patches.
 * buildFromLibrary assembles it, auto-arranges it, fits it in the real body (the body grows only when the parts
 * do not fit) and applies the engine's own one-tap fixes until validate reports no errors.
 */
import { EDGE_MARGIN, MODULE_GAP, autoArrange, findFreeSpot, fitChassisRaw, snap } from '../arrange';
import { loadCatalog } from '../catalog';
import { SIZE_LIMITS, emptyBuild, uid } from '../defaults';
import { getModuleDef } from '../registry';
import { resolveBuild } from '../resolve';
import { validate } from '../rules';
import type { BaseKind, Build, Chassis, Fix, Look, Params, PlacedModule, SystemSpec, Verdict } from '../types';
import { handLaidModules } from './flagship';
import type { HandLaidSpec } from './flagship';

export type LibCategory = 'controller' | 'all-in-one' | 'mixer' | 'player' | 'turntable' | 'pads' | 'effects' | 'modular' | 'other';

export interface LibraryEntry {
  id: string;
  brand: string;
  model: string;
  year?: number;
  category: LibCategory;
  base: BaseKind;
  decks: number;
  channels: number;
  width: number;
  depth: number;
  height: number;
  sizeKnown: boolean;
  fidelity: 'detailed' | 'approximate';
  parts: number;
  blurb: string;
  search: string;
  /** true when the unit was laid out by hand from reference top views (tools/library/flagships) */
  handLaid?: boolean;
}

export const LIBRARY_DISCLAIMER =
  'Reference layouts are our own approximations from public information. Not affiliated with, endorsed by or made by any brand named here.';

/* ------------------------------------------------------------------ */
/* data                                                                 */
/* ------------------------------------------------------------------ */

/** [type, params, leftover?]: leftover = 1 marks a generic part made from a row no dedicated module covers */
type ModSpec = [type: string, params: Params, leftover?: number];

/** one record of data.json (short keys keep the chunk small) */
export interface LibraryRecord {
  /** id, brand, model, year */
  i: string; b: string; m: string; y?: number;
  /** category, base */
  c: LibCategory; s: BaseKind;
  /** decks, channels */
  d: number; n: number;
  /** body width, depth, height in mm (0 = not known before the build is arranged) */
  w: number; dp: number; h: number;
  /** size is published (1) or estimated (0); fidelity detailed (1) or approximate (0); part count */
  k: number; f: number; p: number;
  /** blurb and extra search words */
  t: string; kw: string;
  x: {
    /** physical decks; modules of one deck; global modules; channel strips [count, params] */
    pd: number; dk: ModSpec[]; g: ModSpec[]; st?: [number, Params];
    ch: Partial<Chassis>; lk?: Partial<Look>; sy: Partial<SystemSpec>;
    /** the real body width and depth in mm (0 = not known: the body is fitted around the parts) */
    tw: number; td: number;
    /** hand-laid unit (a flagship file): every part with its position. When set, dk / g / st are not used and nothing is arranged */
    hl?: HandLaidSpec[];
    /** a flagship file as the converter read it; finalize turns it into `hl` when it builds cleanly, and removes it either way */
    fl?: { base?: BaseKind; body: Partial<Chassis> & { width: number; depth: number; height: number }; look?: Partial<Look>; system?: Partial<SystemSpec>; parts: HandLaidSpec[] };
    /** position hints from the research, as normalised centres on the faceplate (0 = none): per entry of dk (left deck), per entry of g, and the channel faders */
    dh?: Array<[number, number] | 0>; gh?: Array<[number, number] | 0>; sh?: [number, number];
    /** decks mirrored (1) or the same way round (0) */
    mr?: number;
    /** where tw / td come from: pub, 3p, est (the researcher's estimate) or sib (closest sibling, id in sb) */
    sz?: 'pub' | '3p' | 'est' | 'sib'; sb?: string;
    /** the spacing every part was fitted with (absent = standard) */
    sp?: 'compact' | 'tight';
    /** fitted layout, written by finalize: x, y, flags (bit 0 = mirrored, bit 1 = turned 90 degrees) for every part in assemble order */
    ps?: number[];
    /** how far the body had to grow past the real size to fit, as [width mm, depth mm] (absent = it did not) */
    gr?: [number, number];
  };
}

const CATEGORY_WORDS: Record<LibCategory, string> = {
  controller: 'controller dj controller',
  'all-in-one': 'all in one allinone standalone controller system',
  mixer: 'mixer',
  player: 'player media player deck cdj',
  turntable: 'turntable record player vinyl deck',
  pads: 'pad controller pads grid',
  effects: 'effects fx unit effect',
  modular: 'modular controller add-on addon',
  other: 'other add-on addon accessory',
};

/** lower case, accents removed, punctuation to spaces */
export function normalize(s: string): string {
  return s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();
}

function toEntry(r: LibraryRecord): LibraryEntry {
  const model = normalize(r.m);
  const brand = normalize(r.b);
  const search = [
    brand, model, model.replace(/ /g, ''), brand.replace(/ /g, ''), r.y ?? '', CATEGORY_WORDS[r.c] ?? '', normalize(r.kw ?? ''),
    r.d > 0 ? `${r.d}deck ${r.d} deck` : '', r.n > 0 ? `${r.n}ch ${r.n} channel` : '',
  ].filter((x) => x !== '').join(' ');
  return {
    id: r.i, brand: r.b, model: r.m, ...(r.y ? { year: r.y } : {}), category: r.c, base: r.s, decks: r.d, channels: r.n,
    width: r.w, depth: r.dp, height: r.h, sizeKnown: r.k === 1, fidelity: r.f === 1 ? 'detailed' : 'approximate',
    parts: r.p, blurb: r.t, search, ...(r.x.hl ? { handLaid: true } : {}),
  };
}

let recordsP: Promise<LibraryRecord[]> | null = null;
let entriesP: Promise<LibraryEntry[]> | null = null;

/** the raw records (lazy chunk, cached) */
export function loadLibraryRecords(): Promise<LibraryRecord[]> {
  recordsP ??= import('./data.json')
    .then((mod) => (mod.default ?? mod) as unknown as LibraryRecord[])
    // a failed download (offline, a new deploy) must not stick: the next call tries again
    .catch((e: unknown) => { recordsP = null; entriesP = null; throw e; });
  return recordsP;
}

export function loadLibrary(): Promise<LibraryEntry[]> {
  entriesP ??= loadLibraryRecords().then((list) => list.map(toEntry)).catch((e: unknown) => { entriesP = null; throw e; });
  return entriesP;
}

/* ------------------------------------------------------------------ */
/* search                                                               */
/* ------------------------------------------------------------------ */

/**
 * Case and accent insensitive. Every word of the query must match (brand, model, year, kind of gear, "4 channel",
 * "2 deck", words such as rotary, standalone, battle). Ranked: exact model first, then models that contain the
 * whole query, then newer first, then by brand and model.
 */
export function searchLibrary(
  list: LibraryEntry[], query: string, filter?: { category?: LibCategory; brand?: string },
): LibraryEntry[] {
  const brand = filter?.brand ? normalize(filter.brand) : '';
  let pool = list;
  if (filter?.category) pool = pool.filter((e) => e.category === filter.category);
  if (brand) pool = pool.filter((e) => normalize(e.brand) === brand);
  let q = normalize(query ?? '');
  // "4 channel", "4ch", "2 decks" are one token, so the 4 does not match a year or a model number
  const tokens: string[] = [];
  q = q.replace(/(\d+)\s*(channels?|ch|decks?)\b/g, (_m, n: string, unit: string) => {
    tokens.push(`${n}${unit.startsWith('d') ? 'deck' : 'ch'}`);
    return ' ';
  });
  // plural kinds of gear match the singular ("mixers" finds mixers)
  const words = q.split(' ').filter(Boolean).map((w) => (PLURALS.has(w) ? w.slice(0, -1) : w));
  const qFull = normalize(query ?? '');
  const qTight = qFull.replace(/ /g, '');
  const hits = pool.filter((e) => {
    const padded = ` ${e.search} `;
    return tokens.every((t) => padded.includes(` ${t} `)) && words.every((w) => e.search.includes(w));
  });
  if (!qFull) return [...hits].sort(byNewest);
  const rank = (e: LibraryEntry): number => {
    const model = normalize(e.model);
    const tight = model.replace(/ /g, '');
    const full = `${normalize(e.brand)} ${model}`;
    if (model === qFull || tight === qTight || full === qFull) return 0;
    if (model.startsWith(qFull) || tight.startsWith(qTight)) return 1;
    if (model.includes(qFull) || tight.includes(qTight) || full.includes(qFull)) return 2;
    return 3;
  };
  return hits.map((e) => ({ e, r: rank(e) })).sort((a, b) => a.r - b.r || byNewest(a.e, b.e)).map((x) => x.e);
}

const PLURALS = new Set(['mixers', 'controllers', 'turntables', 'players', 'pads', 'units', 'effects', 'jogs', 'faders', 'platters']);

function byNewest(a: LibraryEntry, b: LibraryEntry): number {
  return (b.year ?? 0) - (a.year ?? 0) || a.brand.localeCompare(b.brand) || a.model.localeCompare(b.model);
}

/* ------------------------------------------------------------------ */
/* build                                                                */
/* ------------------------------------------------------------------ */

/** What happened while a record was turned into a valid build (used by the coverage report). */
export interface LibraryBuildReport {
  /** arranged size the parts need, before the real body is applied */
  needWidth: number;
  needDepth: number;
  /** the body had to be wider or deeper than the real unit */
  grew: boolean;
  /** module types of the record that the catalog does not know (skipped) */
  unknown: string[];
  /** every error the rules engine raised on the conversion, before fixes */
  errors: Array<{ ruleId: string; title: string }>;
  /** fixes of the engine that were applied, as their button labels */
  fixes: string[];
  /** the same fixes as data */
  fixData: Fix[];
  /** errors left after the fixes (should be empty) */
  remaining: string[];
  /** the rules engine threw on this build (message), so it could not be checked */
  threw?: string;
}

const clampTo = (v: number, [lo, hi]: readonly [number, number]): number => Math.min(Math.max(v, lo), hi);

export function assembleRecord(rec: LibraryRecord, spacing: 'standard' | 'compact' | 'tight' | undefined = rec.x.sp): { build: Build; unknown: string[]; extras: Set<string> } {
  loadCatalog();
  const b = emptyBuild(rec.s);
  const x = rec.x;
  b.name = `${rec.m} style`;
  b.chassis = { ...b.chassis, ...x.ch };
  b.chassis.skin = { ...b.chassis.skin, colorA: b.chassis.faceColor };
  b.look = { ...b.look, ...(x.lk ?? {}) };
  b.system = { ...b.system, ...x.sy };
  const unknown: string[] = [];
  const modules: PlacedModule[] = [];
  const extras = new Set<string>();
  const add = (type: string, params: Params, deck?: number, channel?: number, leftover = false): void => {
    const def = getModuleDef(type);
    if (!def) { if (!unknown.includes(type)) unknown.push(type); return; }
    const id = uid('m');
    if (leftover) extras.add(id);
    modules.push({
      id, type, x: 0, y: 0, rot: 0,
      ...(def.scope === 'deck' ? { deck: deck ?? 1 } : {}),
      ...(def.scope === 'channel' ? { channel: channel ?? 1 } : {}),
      params: spacing && spacing !== 'standard' ? { ...params, spacing } : { ...params },
    });
  };
  for (let d = 1; d <= x.pd; d++) for (const [type, params] of x.dk) add(type, params, d);
  if (x.st) for (let c = 1; c <= x.st[0]; c++) add('channel-strip', x.st[1], undefined, c);
  for (const [type, params, leftover] of x.g) add(type, params, undefined, undefined, leftover === 1);
  b.modules = modules;
  return { build: b, unknown, extras };
}

/** true when every part sits on the faceplate and no two overlap */
export function layoutIsClean(build: Build): boolean {
  const r = resolveBuild(build);
  const { width, depth } = build.chassis;
  const eps = 0.01;
  for (let i = 0; i < r.modules.length; i++) {
    const a = r.modules[i].bounds;
    if (a.x < -eps || a.y < -eps || a.x + a.w > width + eps || a.y + a.h > depth + eps) return false;
    for (let j = i + 1; j < r.modules.length; j++) {
      const c = r.modules[j].bounds;
      if (a.x < c.x + c.w - eps && a.x + a.w > c.x + eps && a.y < c.y + c.h - eps && a.y + a.h > c.y + eps) return false;
    }
  }
  return true;
}

/** deepest a unit gets before leftover parts go beside the layout instead of in front of it, mm */
const DEEP = 500;

/** footprint of every module of a build, by id (positions ignored) */
function sizes(build: Build): Map<string, { w: number; h: number }> {
  const out = new Map<string, { w: number; h: number }>();
  for (const m of resolveBuild(build).modules) out.set(m.placed.id, { w: m.bounds.w, h: m.bounds.h });
  return out;
}

/** Rows of parts, left to right, wrapped at maxW; each row is bottom-aligned. Returns the modules with positions. */
function shelfPack(mods: PlacedModule[], size: Map<string, { w: number; h: number }>, maxW: number, x0: number, y0: number): PlacedModule[] {
  const out: PlacedModule[] = [];
  let row: PlacedModule[] = []; let x = 0; let y = y0;
  const flush = (): void => {
    if (!row.length) return;
    const h = Math.max(...row.map((m) => size.get(m.id)?.h ?? 40));
    let cx = x0;
    for (const m of row) {
      const s = size.get(m.id) ?? { w: 40, h: 40 };
      out.push({ ...m, x: snap(cx), y: snap(y + h - s.h) });
      cx += s.w + MODULE_GAP;
    }
    y = snap(y + h + MODULE_GAP) + 2; row = []; x = 0;
  };
  for (const m of mods) {
    const w = size.get(m.id)?.w ?? 40;
    if (row.length && x + w > maxW + 0.5) flush();
    row.push(m); x += w + MODULE_GAP;
  }
  flush();
  return out;
}

/**
 * Lay a library build out. The dedicated parts go through the builder's own auto-arrange (decks outside, mixer in
 * the middle). Generic leftover parts (banks, single controls) then take free room on the real faceplate, and
 * only when there is none do they go in rows in front of everything, which makes the body deeper.
 * A build of generic parts only (pad grids, knob boxes) and any build auto-arrange cannot place is packed in rows.
 * The result is fitted tightly around the parts; fitToBody then applies the real body.
 */
function place(raw: Build, extras: Set<string>, targetW: number, targetD: number): Build {
  const size = sizes(raw);
  const core = raw.modules.filter((m) => !extras.has(m.id));
  const rest = raw.modules.filter((m) => extras.has(m.id));
  const widest = Math.max(0, ...raw.modules.map((m) => size.get(m.id)?.w ?? 0));
  const inner = (w: number): number => Math.max(widest, w - EDGE_MARGIN * 2);
  let b: Build = { ...raw, modules: core };
  if (core.length > 0) {
    let a = autoArrange(b);
    if (!layoutIsClean(a)) {
      // auto-arrange has no place for these parts (or they pass the largest body): one row, wrapped at the real width
      const sum = core.reduce((t, m) => t + (size.get(m.id)?.w ?? 0) + MODULE_GAP, -MODULE_GAP);
      const maxW = raw.base === 'turntable' ? Math.max(sum, inner(targetW)) : inner(targetW || Math.max(320, Math.sqrt(sum * 200)));
      a = fitChassisRaw({ ...b, modules: shelfPack(core, size, maxW, EDGE_MARGIN, EDGE_MARGIN) }, true);
    }
    b = fitToBody(a, targetW, targetD);
  } else {
    const area = rest.reduce((t, m) => t + ((size.get(m.id)?.w ?? 0) + MODULE_GAP) * ((size.get(m.id)?.h ?? 0) + MODULE_GAP), 0);
    const maxW = inner(targetW || Math.sqrt(area * 1.6) + EDGE_MARGIN * 2);
    const packed = fitChassisRaw({ ...b, modules: shelfPack(rest, size, maxW, EDGE_MARGIN, EDGE_MARGIN) }, true);
    return packed;
  }
  if (rest.length === 0) return fitChassisRaw(b, true);
  const overflow: PlacedModule[] = [];
  for (const m of rest) {
    const s = size.get(m.id) ?? { w: 40, h: 40 };
    const spot = findFreeSpot(resolveBuild(b), s.w, s.h);
    const inside = spot.x + s.w <= b.chassis.width - EDGE_MARGIN + 0.5 && spot.y + s.h <= b.chassis.depth - EDGE_MARGIN + 0.5;
    if (inside) b = { ...b, modules: [...b.modules, { ...m, x: spot.x, y: spot.y }] };
    else overflow.push(m);
  }
  if (overflow.length > 0) {
    const bounds = resolveBuild(b).modules.map((m) => m.bounds);
    const top = Math.min(...bounds.map((r) => r.y));
    const bottom = Math.max(...bounds.map((r) => r.y + r.h));
    const left = Math.min(...bounds.map((r) => r.x));
    const right = Math.max(...bounds.map((r) => r.x + r.w));
    const wide = Math.max(...overflow.map((m) => size.get(m.id)?.w ?? 0));
    const maxW = Math.max(wide, right - left, b.chassis.width - EDGE_MARGIN * 2);
    const bottomOf = (list: PlacedModule[]): number => Math.max(...list.map((m) => m.y + (size.get(m.id)?.h ?? 0)));
    let packed = shelfPack(overflow, size, maxW, Math.min(left, EDGE_MARGIN), snap(bottom + MODULE_GAP) + 2);
    // in front of everything would make the unit too deep to carry: stand the leftovers beside the layout instead
    if (bottomOf(packed) + EDGE_MARGIN > Math.max(targetD, DEEP)) {
      for (let cols = 1; cols <= 5; cols++) {
        packed = shelfPack(overflow, size, cols * wide + (cols - 1) * MODULE_GAP, snap(right + MODULE_GAP) + 2, top);
        if (bottomOf(packed) <= Math.max(bottom, DEEP - EDGE_MARGIN)) break;
      }
    }
    b = { ...b, modules: [...b.modules, ...packed] };
  }
  // keep the order of the record (core parts and leftovers interleave by id order of `raw`)
  const at = new Map(b.modules.map((m) => [m.id, m]));
  b = { ...b, modules: raw.modules.map((m) => at.get(m.id) ?? m) };
  return fitChassisRaw(b, true);
}

/** Put the arranged parts in the real body: centred when it is larger, the body grows when it is smaller. */
function fitToBody(arranged: Build, targetW: number, targetD: number): Build {
  const needW = arranged.chassis.width; const needD = arranged.chassis.depth;
  const width = clampTo(Math.max(Math.round(targetW) || needW, needW), SIZE_LIMITS.width);
  const depth = clampTo(Math.max(Math.round(targetD) || needD, needD), SIZE_LIMITS.depth);
  const dx = snap((width - needW) / 2); const dy = snap((depth - needD) / 2);
  return {
    ...arranged,
    chassis: { ...arranged.chassis, width, depth },
    modules: dx === 0 && dy === 0 ? arranged.modules : arranged.modules.map((m) => ({ ...m, x: m.x + dx, y: m.y + dy })),
  };
}

/** The synchronous core of buildFromLibrary, with a report of what was needed. `applyFix` is the store's applyFixChecked. */
export function buildRecord(
  rec: LibraryRecord,
  applyFix?: (b: Build, fix: Fix) => { build: Build; refused: boolean },
): { build: Build; report: LibraryBuildReport } {
  const { build: raw, unknown, extras } = assembleRecord(rec);
  const targetW = rec.x.tw || 0; const targetD = rec.x.td || 0;
  let build: Build | null = null;
  let fitted = false;
  if (rec.x.hl) {
    // hand-laid: the positions and the body are the file's own
    const hand = handLaidModules(rec.x.hl);
    unknown.push(...hand.unknown);
    build = { ...raw, modules: hand.modules };
    fitted = true;
  } else if (rec.x.ps && rec.x.ps.length === raw.modules.length * 3 && rec.w > 0 && rec.dp > 0) {
    // fitted by finalize to the real body: positions are data. If the catalog changed since, fall back to arranging
    const ps = rec.x.ps;
    const laid: Build = {
      ...raw, chassis: { ...raw.chassis, width: rec.w, depth: rec.dp },
      modules: raw.modules.map((m, i) => ({ ...m, x: ps[i * 3], y: ps[i * 3 + 1], ...(ps[i * 3 + 2] & 2 ? { rot: 90 as const } : {}), ...(ps[i * 3 + 2] & 1 ? { mirrored: true } : {}) })),
    };
    if (layoutIsClean(laid)) { build = laid; fitted = true; }
  }
  if (!build) {
    const loose = rec.x.sp ? assembleRecord(rec, 'standard').build : raw;
    build = place(rec.x.sp ? { ...loose, modules: loose.modules.map((m, i) => ({ ...m, id: raw.modules[i].id })) } : raw, extras, targetW, targetD);
  }
  const needWidth = build.chassis.width; const needDepth = build.chassis.depth;
  if (!fitted) build = fitToBody(build, targetW, targetD);
  // more than 3 % past the real size counts as grown
  const grew = (targetW > 0 && build.chassis.width > targetW * 1.0301 + 0.5) || (targetD > 0 && build.chassis.depth > targetD * 1.0301 + 0.5);
  build.chassis.height = clampTo(build.chassis.height, SIZE_LIMITS.height);
  build.inspiredBy = { id: rec.i, brand: rec.b, model: rec.m, approximate: rec.x.hl ? false : rec.f !== 1 || grew };

  const errors: LibraryBuildReport['errors'] = [];
  const fixes: string[] = [];
  const fixData: Fix[] = [];
  let threw: string | undefined;
  const check = (b: Build): { issues: Verdict['issues']; errors: number } => {
    try { return validate(resolveBuild(b), { vet: false }); } catch (e) { threw = e instanceof Error ? e.message : String(e); return { issues: [], errors: 0 }; }
  };
  let verdict = check(build);
  for (const i of verdict.issues) if (i.severity === 'error') errors.push({ ruleId: i.ruleId, title: i.title });
  for (let round = 0; round < 16 && verdict.errors > 0 && applyFix; round++) {
    let applied = false;
    for (const issue of verdict.issues) {
      if (issue.severity !== 'error') continue;
      for (const fix of issue.fixes ?? (issue.fix ? [issue.fix] : [])) {
        const res = applyFix(build, fix);
        if (res.refused || res.build === build) continue;
        build = res.build;
        fixes.push(fix.label);
        fixData.push(fix);
        applied = true;
        break;
      }
      if (applied) break;
    }
    if (!applied) break;
    verdict = check(build);
  }
  if (fixes.length > 0 && !fitted) {
    // a fix adds its part in the first free spot: arrange once more so the result reads like real gear
    const again = fitToBody(place(build, extras, targetW, targetD), targetW, targetD);
    if (layoutIsClean(again) && check(again).errors === 0) build = again;
    verdict = check(build);
  }
  const remaining = verdict.issues.filter((i) => i.severity === 'error').map((i) => `${i.ruleId}: ${i.title}`);
  if (fixes.length > 0 && build.inspiredBy) build.inspiredBy = { ...build.inspiredBy, approximate: true };
  return { build, report: { needWidth, needDepth, grew, unknown, errors, fixes, fixData, remaining, ...(threw ? { threw } : {}) } };
}

/** A complete, arranged, valid build in the style of a library model. Rejects when the id is not in the library. */
export async function buildFromLibrary(id: string): Promise<Build> {
  const list = await loadLibraryRecords();
  const rec = list.find((r) => r.i === id);
  if (!rec) throw new Error(`Library entry not found: ${id}`);
  let { build, report } = buildRecord(rec);
  if (report.remaining.length > 0) {
    // rare: the conversion needs the engine's own one-tap fixes (they live with the store)
    const { applyFixChecked } = await import('../store');
    ({ build, report } = buildRecord(rec, applyFixChecked));
  }
  return build;
}
