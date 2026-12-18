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
import { handLaidModules, layoutProblems } from './flagship';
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
  /**
   * `width`, `depth` and `height` above are what the builder makes (height = the body shell only). These are the real
   * unit's overall size in mm, when the research has one, and where it comes from. Show these as "the real one".
   */
  realWidth?: number;
  realDepth?: number;
  realHeight?: number;
  /**
   * published = the maker's own figure, third-party = a shop or review, estimate = the researcher's. Units whose size
   * the research does not have carry no real size at all (their layout is fitted to the closest sibling's body).
   */
  realSizeSource?: 'published' | 'third-party' | 'estimate';
  /**
   * Round 8 (user test R7-6): set when the published size and the layout differ for a reason, so the two never seem
   * to disagree. Today: a hand-laid unit whose faceplate is measured smaller than the published size, because the
   * published size counts what sticks out (bumpers, the front knobs, rear sockets). Example:
   * "top 783 × 376 mm, overall 783 × 402 mm with what sticks out". Show it in place of "real unit W × D mm".
   */
  sizeNote?: string;
  /** what actually loads: decks that have parts on the board, and channel strips. `decks` and `channels` agree with these */
  builtDecks: number;
  builtChannels: number;
  /** the software decks the real unit can switch its physical decks to, when that is more than `builtDecks` */
  switchableDecks?: number;
  /** not a unit you can build on (a cartridge, a spare fader, a recorder): never listed by loadLibrary or searchLibrary unless asked */
  hidden?: boolean;
  hiddenReason?: string;
  /** short lower-case names of software the research lists the unit as made for. For "works with" search only, never a brand claim */
  software?: string[];
  /** set by searchLibrary on a result: why it matched when it was not the name. compatibility = the query named software the unit is made for; typo = one letter off */
  match?: 'compatibility' | 'typo';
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
    /** 1 = the decks did not fit beside the mixer, so their parts are stacked where there is room (pocket and portrait units) */
    stk?: number;
  };
  /** hidden: why this is not a unit to build on (absent = listed) */
  hd?: string;
  /** software names for compatibility search */
  sw?: string[];
  /** the real overall height in mm; built decks and channel strips (written by finalize); software decks when switchable */
  rh?: number; bd?: number; bn?: number; ld?: number;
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

/** lower case, accents removed, full-width and other compatibility forms folded, punctuation to spaces */
export function normalize(s: string): string {
  return s.normalize('NFKD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();
}

const SIZE_SOURCE = { pub: 'published', '3p': 'third-party', est: 'estimate', sib: 'sibling' } as const;

/** `{model} style`, under 60 characters: the model up to its first bracket or slash, else cut at a word boundary */
export function styleName(model: string): string {
  const MAX = 59 - ' style'.length;
  let m = model.trim();
  if (m.length > MAX) m = m.split(/ \(| \/ /)[0].trim();
  if (m.length > MAX) { const cut = m.slice(0, MAX + 1); m = cut.slice(0, Math.max(cut.lastIndexOf(' '), 12)).replace(/[\s,;:(\/-]+$/, ''); }
  return `${m} style`;
}

/** a listed unit built more than this many times its real top area is a size outlier (round 10) */
export const OUTLIER = 1.3;
/**
 * "top 783 × 376 mm, overall 783 × 402 mm with what sticks out" for a hand-laid unit built smaller than its published size;
 * "90 × 62 mm, ours 145 × 99 mm: our parts are bigger than its own" for a size outlier (round 10).
 */
export function sizeNoteOf(r: LibraryRecord, known: boolean): string {
  if (!known || !(r.w > 0) || !(r.dp > 0)) return '';
  const mm = (v: number): number => Math.round(v);
  // round 10: a unit our parts cannot fit (built over OUTLIER times the real top area) says so, never just the real size
  if (r.w * r.dp > r.x.tw * r.x.td * OUTLIER) return `${mm(r.x.tw)} × ${mm(r.x.td)} mm, ours ${mm(r.w)} × ${mm(r.dp)} mm: our parts are bigger than its own`;
  if (!r.x.hl) return '';
  const off = (a: number, b: number): boolean => b - a > b * 0.03;
  if (!off(r.w, r.x.tw) && !off(r.dp, r.x.td)) return '';
  return `top ${mm(r.w)} × ${mm(r.dp)} mm, overall ${mm(r.x.tw)} × ${mm(r.x.td)} mm with what sticks out`;
}

function toEntry(r: LibraryRecord): LibraryEntry {
  const model = normalize(r.m);
  const brand = normalize(r.b);
  const search = [
    brand, model, model.replace(/ /g, ''), brand.replace(/ /g, ''), r.y ?? '', CATEGORY_WORDS[r.c] ?? '', normalize(r.kw ?? ''),
    r.d > 0 ? `${r.d}deck ${r.d} deck` : '', r.ld ? `${r.ld}deck ${r.ld} deck` : '', r.n > 0 ? `${r.n}ch ${r.n} channel` : '',
  ].filter((x) => x !== '').join(' ');
  const src = r.x.sz ? SIZE_SOURCE[r.x.sz] : undefined;
  const known = Boolean(src) && src !== 'sibling' && r.x.tw > 0 && r.x.td > 0;
  const builtDecks = r.bd ?? r.d; const builtChannels = r.bn ?? r.n;
  return {
    id: r.i, brand: r.b, model: r.m, ...(r.y ? { year: r.y } : {}), category: r.c, base: r.s, decks: builtDecks, channels: builtChannels,
    width: r.w, depth: r.dp, height: r.h, sizeKnown: r.k === 1, fidelity: r.f === 1 ? 'detailed' : 'approximate',
    parts: r.p, blurb: r.t, search, ...(r.x.hl ? { handLaid: true } : {}),
    // a size borrowed from a sibling model is what the layout was fitted to, not this unit's real size: it is not passed off as one
    ...(known ? { realWidth: r.x.tw, realDepth: r.x.td, realSizeSource: src } : {}), ...(r.rh ? { realHeight: r.rh } : {}),
    ...(sizeNoteOf(r, known) ? { sizeNote: sizeNoteOf(r, known) } : {}),
    builtDecks, builtChannels, ...(r.ld && r.ld > builtDecks ? { switchableDecks: r.ld } : {}),
    ...(r.hd ? { hidden: true, hiddenReason: r.hd } : {}), ...(r.sw?.length ? { software: r.sw } : {}),
  };
}

let recordsP: Promise<LibraryRecord[]> | null = null;
let entriesP: Promise<LibraryEntry[]> | null = null;

/** where the records come from; tests swap it with `__setLibrarySource` */
let source: () => Promise<unknown> = () => import('./data.json');
/** test hook: replace the data source (pass nothing to restore the real one) and forget what was loaded */
export function __setLibrarySource(fn?: () => Promise<unknown>): void {
  source = fn ?? (() => import('./data.json'));
  recordsP = null; entriesP = null;
}

/**
 * The raw records (lazy chunk). Only a list with records in it is cached: a failed download (offline, a new deploy)
 * rejects, an empty list resolves to [], and in both cases the next call asks again.
 */
export function loadLibraryRecords(): Promise<LibraryRecord[]> {
  if (recordsP) return recordsP;
  const p: Promise<LibraryRecord[]> = source()
    .then((mod) => {
      const raw = (mod as { default?: unknown })?.default ?? mod;
      const list = Array.isArray(raw) ? (raw as LibraryRecord[]) : [];
      if (list.length === 0 && recordsP === p) { recordsP = null; entriesP = null; }
      return list;
    })
    .catch((e: unknown) => { if (recordsP === p) { recordsP = null; entriesP = null; } throw e; });
  recordsP = p;
  return p;
}

/**
 * The units a build can start from. Entries that are not units (see `hidden`) are left out unless
 * `includeHidden` is set. Can be called again after a failed or empty load.
 */
export function loadLibrary(opts?: { includeHidden?: boolean }): Promise<LibraryEntry[]> {
  if (!entriesP) {
    const p: Promise<LibraryEntry[]> = loadLibraryRecords().then((list) => {
      if (list.length === 0 && entriesP === p) entriesP = null;
      return list.map(toEntry);
    }).catch((e: unknown) => { if (entriesP === p) entriesP = null; throw e; });
    entriesP = p;
  }
  const all = entriesP;
  return opts?.includeHidden ? all : all.then((list) => { visibleCache ??= new WeakMap(); let v = visibleCache.get(list); if (!v) { v = list.filter((e) => !e.hidden); visibleCache.set(list, v); } return v; });
}
let visibleCache: WeakMap<LibraryEntry[], LibraryEntry[]> | null = null;

/* ------------------------------------------------------------------ */
/* search                                                               */
/* ------------------------------------------------------------------ */

const PLURALS = new Set(['mixers', 'controllers', 'turntables', 'players', 'pads', 'units', 'effects', 'jogs', 'faders', 'platters', 'decks', 'channels']);

/** what a person may type for software a unit is made for -> the short name in `LibraryEntry.software` */
const SOFTWARE_WORDS: Record<string, string> = {
  serato: 'serato', rekordbox: 'rekordbox', recordbox: 'rekordbox', traktor: 'traktor', virtualdj: 'virtualdj', vdj: 'virtualdj',
  djay: 'djay', algoriddim: 'djay', engine: 'engine', enginedj: 'engine', ableton: 'ableton', mixxx: 'mixxx', djuced: 'djuced',
  crossdj: 'crossdj', mixvibes: 'crossdj', maschine: 'maschine', mpc: 'mpc', edjing: 'edjing', bitwig: 'bitwig', flstudio: 'flstudio',
};

function byNewest(a: LibraryEntry, b: LibraryEntry): number {
  return (b.year ?? 0) - (a.year ?? 0) || a.brand.localeCompare(b.brand) || a.model.localeCompare(b.model);
}

/** one edit apart (a letter changed, added, dropped, or two neighbours swapped) */
function oneTypo(a: string, b: string): boolean {
  const la = a.length; const lb = b.length;
  if (Math.abs(la - lb) > 1) return false;
  let i = 0;
  while (i < la && i < lb && a[i] === b[i]) i++;
  if (i === la && i === lb) return true;
  if (la === lb) return a.slice(i + 1) === b.slice(i + 1) || (a[i] === b[i + 1] && a[i + 1] === b[i] && a.slice(i + 2) === b.slice(i + 2));
  return la > lb ? a.slice(i + 1) === b.slice(i) : a.slice(i) === b.slice(i + 1);
}

interface Indexed { e: LibraryEntry; name: string[]; nameTight: string; model: string; modelTight: string; full: string; padded: string }
const indexCache = new WeakMap<LibraryEntry, Indexed>();
function indexOf(e: LibraryEntry): Indexed {
  let x = indexCache.get(e);
  if (!x) {
    const model = normalize(e.model); const brand = normalize(e.brand);
    x = { e, name: `${brand} ${model}`.split(' ').filter(Boolean), nameTight: `${brand.replace(/ /g, '')} ${model.replace(/ /g, '')}`, model, modelTight: model.replace(/ /g, ''), full: `${brand} ${model}`, padded: ` ${e.search} ` };
    indexCache.set(e, x);
  }
  return x;
}

export interface LibrarySearch {
  /** matches, best first. A result that matched through software or a corrected typo carries `match` */
  entries: LibraryEntry[];
  /**
   * why `entries` is empty, for the empty state: 'unsearchable' = the typed text has no letters or digits we can
   * search for (symbols, another script): say so and offer to clear; 'none' = nothing matched. null when there are results.
   */
  empty: 'unsearchable' | 'none' | null;
  /** how many results matched only because the query names software they are made for */
  compatibility: number;
  /** true when the results come from correcting one typo in a word of five letters or more */
  corrected: boolean;
}

/**
 * Case and accent insensitive (full-width letters too). Every word of the query must match a unit: its brand, model,
 * year, kind of gear, "4 channel", "2 deck", words such as rotary, standalone, battle; or software the research
 * lists it as made for ("serato"), which is marked as a compatibility match and ranked after name matches.
 * Whole words and word starts rank above matches inside a word; one and two letter words must start a word of the
 * name. When nothing matches, words of five letters or more may be one typo off ("pionner"). A query with no
 * letters or digits returns nothing (`empty: 'unsearchable'`), never the whole list. Hidden entries are left out
 * unless `filter.includeHidden`.
 */
export function searchLibraryDetailed(
  list: LibraryEntry[], query: string, filter?: { category?: LibCategory; brand?: string; includeHidden?: boolean },
): LibrarySearch {
  const brand = filter?.brand ? normalize(filter.brand) : '';
  let pool = filter?.includeHidden ? list : list.filter((e) => !e.hidden);
  if (filter?.category) pool = pool.filter((e) => e.category === filter.category);
  if (brand) pool = pool.filter((e) => normalize(e.brand) === brand);
  const raw = String(query ?? '');
  const qFull = normalize(raw);
  if (!qFull) {
    // nothing typed lists everything; symbols or a script we cannot search list nothing
    if (raw.trim() !== '') return { entries: [], empty: 'unsearchable', compatibility: 0, corrected: false };
    const all = [...pool].sort(byNewest);
    return { entries: all, empty: all.length ? null : 'none', compatibility: 0, corrected: false };
  }
  const qTight = qFull.replace(/ /g, '');
  const parse = (counts: boolean): { tokens: string[]; words: string[] } => {
    const tokens: string[] = [];
    let q = qFull;
    // "4 channel", "4ch", "2 decks" are one token, so the 4 does not match a year or a model number
    if (counts) q = q.replace(/(\d+)\s*(channels?|ch|decks?)\b/g, (_m, n: string, unit: string) => { tokens.push(`${n}${unit.startsWith('d') ? 'deck' : 'ch'}`); return ' '; });
    // plural kinds of gear match the singular ("mixers" finds mixers)
    return { tokens, words: q.split(' ').filter(Boolean).map((w) => (PLURALS.has(w) ? w.slice(0, -1) : w)) };
  };
  /** 3 = a whole word of the name, 2 = starts a word of the name, 1.5 = whole word elsewhere, 1 = inside a word, 0.6 = software, 0.4 = one typo, 0 = no */
  const wordScore = (x: Indexed, w: string, fuzzy: boolean): number => {
    if (x.name.includes(w)) return 3;
    if (x.name.some((n) => n.startsWith(w))) return 2;
    if (w.length <= 2 && !/\d/.test(w)) return 0;
    if (x.padded.includes(` ${w} `)) return 1.5;
    if (x.e.search.includes(w)) return 1;
    const sw = SOFTWARE_WORDS[w];
    if (sw && x.e.software?.includes(sw)) return 0.6;
    if (fuzzy && w.length >= 5 && !/\d/.test(w) && x.name.some((n) => n.length >= 4 && oneTypo(w, n))) return 0.4;
    return 0;
  };
  const run = (counts: boolean, fuzzy: boolean): Array<{ e: LibraryEntry; score: number; tier: number; how: LibraryEntry['match'] }> => {
    const { tokens, words } = parse(counts);
    const out: Array<{ e: LibraryEntry; score: number; tier: number; how: LibraryEntry['match'] }> = [];
    for (const e of pool) {
      const x = indexOf(e);
      if (!tokens.every((t) => x.padded.includes(` ${t} `))) continue;
      let score = 0; let ok = true; let how: LibraryEntry['match'];
      for (const w of words) {
        const s = wordScore(x, w, fuzzy);
        if (s === 0) { ok = false; break; }
        if (s === 0.6) how = 'compatibility'; else if (s === 0.4 && !how) how = 'typo';
        score += s;
      }
      if (!ok) continue;
      // the old tiers: the model is the query, starts with it, contains it
      const tier = x.model === qFull || x.modelTight === qTight || x.full === qFull ? 0
        : x.model.startsWith(qFull) || x.modelTight.startsWith(qTight) ? 1
          : x.model.includes(` ${qFull} `) || x.model.endsWith(` ${qFull}`) || x.full.includes(qFull) ? 2 : 3;
      out.push({ e, score: words.length ? score / words.length : 1, tier: how === 'compatibility' ? 9 : tier, how });
    }
    return out;
  };
  let hits = run(true, false);
  // "Slate (and 4-channel Slate 4)" is a name, not a wish for four channels: plain words when the count finds nothing
  if (hits.length === 0) hits = run(false, false);
  let corrected = false;
  if (hits.length === 0) { hits = run(true, true); if (hits.length === 0) hits = run(false, true); corrected = hits.length > 0; }
  hits.sort((a, b) => a.tier - b.tier || b.score - a.score || byNewest(a.e, b.e));
  const entries = hits.map((h) => (h.how ? { ...h.e, match: h.how } : h.e));
  return { entries, empty: entries.length ? null : 'none', compatibility: hits.filter((h) => h.how === 'compatibility').length, corrected };
}

/** The matches of `searchLibraryDetailed`, best first (see there for the rules and for the empty state flag). */
export function searchLibrary(
  list: LibraryEntry[], query: string, filter?: { category?: LibCategory; brand?: string; includeHidden?: boolean },
): LibraryEntry[] {
  return searchLibraryDetailed(list, query, filter).entries;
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
  b.name = styleName(rec.m);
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

/**
 * true when every part sits on the faceplate and no two overlap (part RECTANGLES: the arranged layouts keep them apart).
 * `handLaid` = a hand-laid unit: parts may sit on the walls, and footprints may overlap as long as the controls stay
 * clear (a key tucked beside a round platter), exactly as the flagship checker allows.
 */
export function layoutIsClean(build: Build, handLaid = false): boolean {
  if (handLaid) { const lp = layoutProblems(build); return lp.overlaps.length === 0 && lp.outside.length === 0; }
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

/** one part's settings as today's (ModuleDef.upgrade: a jog's old `center` becomes its centre display); same object when nothing changes */
function upgradeParams(type: string, params: Params): Params {
  loadCatalog();
  return getModuleDef(type)?.upgrade?.(params) ?? params;
}

/**
 * Round 10: a library record with every part's settings read as today's (`ModuleDef.upgrade`), so a library jog shows
 * its real centre display in the editor and "Nothing" removes it. tools/library/finalize.ts runs it at conversion time,
 * so data.json already holds upgraded settings and a library build round-trips sanitize unchanged. Pure: returns the
 * same record when nothing changes.
 */
export function upgradeRecord(rec: LibraryRecord): LibraryRecord {
  let changed = false;
  const up = <T extends [string, Params, ...unknown[]]>(spec: T): T => {
    const p = upgradeParams(spec[0], spec[1]);
    if (p === spec[1]) return spec;
    changed = true;
    const out = [...spec] as T; out[1] = p; return out;
  };
  const x = rec.x;
  const dk = x.dk.map(up); const g = x.g.map(up);
  const st0 = x.st ? upgradeParams('channel-strip', x.st[1]) : undefined;
  if (x.st && st0 !== x.st[1]) changed = true;
  const hl = x.hl?.map(up);
  const fl = x.fl ? { ...x.fl, parts: x.fl.parts.map(up) } : undefined;
  if (!changed) return rec;
  return { ...rec, x: { ...x, dk, g, ...(x.st ? { st: [x.st[0], st0!] as [number, Params] } : {}), ...(hl ? { hl } : {}), ...(fl ? { fl } : {}) } };
}

/** The synchronous core of buildFromLibrary, with a report of what was needed. `applyFix` is the store's applyFixChecked. */
export function buildRecord(
  rec: LibraryRecord,
  applyFix?: (b: Build, fix: Fix) => { build: Build; refused: boolean },
): { build: Build; report: LibraryBuildReport } {
  // data.json is upgraded at conversion time; this keeps an older data file reading the same way (a no-op otherwise)
  rec = upgradeRecord(rec);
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
