/**
 * PARTS16 (owner's north star: "every component is user-made or picked from an existing device, the tempo slider
 * from the FLX4"). The parts of the real units in the library as templates for ONE part of the person's build:
 * "Jog wheel in the style of the PERFORMER", "Tempo fader in the style of the DDJ-FLX4".
 *
 * Pure functions over the library records (data.json, `loadLibraryRecords`), plus the plan of a swap: what the part
 * becomes, whether it fits the body as it is, the smaller version that does ("its look, your size"), or how far the
 * body must grow (the tap on a tile that says so is the yes, as with the guide's size tiles).
 *
 * The part remembers where it came from in two params of its own (`fromUnit`, `fromUnitName`): sanitize keeps them,
 * the mirror-partner link copies them with the rest, "Reset options" clears them.
 *
 * Real units are "in the style of", never affiliated: names come from the library (`styleName`), no logos.
 */
import { loadCatalog } from '../catalog';
import { getModuleDef } from '../registry';
import { fillParams, resolveModule } from '../resolve';
import { estimateDelta, growText } from '../place';
import { choiceResizes, roomLadder } from '../room';
import type { RoomResult } from '../room';
import { bodyPinned } from '../links/pins';
import type { Build, ModuleDef, ParamValue, Params, PlacedModule } from '../types';
import { loadLibraryRecords, normalize, styleName } from './index';
import type { LibCategory, LibraryRecord } from './index';

/** the params a swapped part keeps to say where it came from */
export const FROM_UNIT = 'fromUnit';
export const FROM_UNIT_NAME = 'fromUnitName';
/** params that belong to the unit's packing, not to the part: the person's part keeps its own */
const LAYOUT_ONLY = new Set(['spacing']);
/** generic single controls: the same kind means the same job ("SYNC" is not "SHIFT") */
const BY_FUNCTION = new Set(['single-button', 'single-knob', 'single-switch', 'single-encoder', 'single-fader', 'single-screen', 'single-strip', 'single-meter']);

export interface PartTemplate {
  /** stable key: `${unitId}#${n}` */
  key: string;
  unitId: string;
  /** "PERFORMER style" (the library's display name) */
  unitName: string;
  /** the maker's name as the library spells it, for the grey line and search only (never a logo) */
  brand: string;
  model: string;
  year?: number;
  category: LibCategory;
  /** laid out by hand from reference top views: the closest to the real one */
  handLaid: boolean;
  type: string;
  /** the part's settings in that unit (layout-only keys left out) */
  params: Params;
  /** how many of this part the unit has with these settings (2: one per deck) */
  count: number;
  /** footprint on the faceplate, mm */
  w: number;
  d: number;
  /** "216 mm · Motorized · Round screen": what sets it apart, from its own options */
  summary: string;
}

/** The kind a part is matched by: its type, and for a generic single control its job too. */
export function partKind(type: string, params: Params): string {
  if (!BY_FUNCTION.has(type)) return type;
  const fn = params.function;
  return typeof fn === 'string' && fn && fn !== 'custom' ? `${type}:${fn}` : type;
}

/** [type, params] of every part of a record, in its own order */
function partsOf(rec: LibraryRecord): Array<[string, Params]> {
  const x = rec.x;
  if (x.hl) return x.hl.map((s) => [s[0], s[1]]);
  const out: Array<[string, Params]> = [];
  for (let d = 1; d <= Math.max(1, x.pd); d++) for (const [t, p] of x.dk) out.push([t, p]);
  if (x.st) for (let c = 1; c <= x.st[0]; c++) out.push(['channel-strip', x.st[1]]);
  for (const [t, p] of x.g) out.push([t, p]);
  return out;
}

function cleanParams(p: Params): Params {
  const out: Params = {};
  for (const [k, v] of Object.entries(p)) if (!LAYOUT_ONLY.has(k) && k !== FROM_UNIT && k !== FROM_UNIT_NAME) out[k] = v;
  return out;
}

const SKIP_IN_SUMMARY = new Set(['color', 'text']);
/** What sets these settings apart: up to `max` option values that are not the default, basic options first. */
export function describeParams(def: ModuleDef, params: Params, max = 3): string {
  const full = fillParams(def, params);
  const visible = def.params.filter((p) => !p.visibleIf || p.visibleIf.in.includes(full[p.visibleIf.key]));
  const ordered = [...visible.filter((p) => p.level === 'basic'), ...visible.filter((p) => p.level !== 'basic')];
  const out: string[] = [];
  for (const p of ordered) {
    if (out.length >= max) break;
    if (SKIP_IN_SUMMARY.has(p.type) || params[p.key] === undefined || params[p.key] === p.default) continue;
    const v = params[p.key];
    if (p.type === 'select') {
      const o = p.options?.find((x) => x.value === String(v));
      if (o && !/^custom$/i.test(o.label)) out.push(o.label);
    } else if (p.type === 'toggle') {
      if (v === true) out.push(p.label);
    } else if (p.type === 'range' && typeof v === 'number') {
      out.push(`${p.label} ${Math.round(v * 10) / 10}${p.unit ? ` ${p.unit}` : ''}`);
    }
  }
  return out.join(' · ');
}

/** footprint of a part with these settings, mm (0 x 0 when the catalog cannot lay it out) */
export function footprintOf(type: string, params: Params, build: Build, at?: Pick<PlacedModule, 'deck' | 'channel' | 'mirrored'>): { w: number; d: number } {
  const def = getModuleDef(type);
  if (!def) return { w: 0, d: 0 };
  try {
    const r = resolveModule({ id: 'template', type, x: 0, y: 0, rot: 0, params, ...(at ?? {}) }, def, build);
    return { w: Math.round(r.bounds.w), d: Math.round(r.bounds.h) };
  } catch { return { w: 0, d: 0 }; }
}

/**
 * Every template of the same kind of part as `part` in the library: one per unit and distinct settings, hidden units
 * left out. Hand-laid units first (closest to the real one), then the newest. `build` sizes the previews.
 */
export function templatesFor(records: readonly LibraryRecord[], part: Pick<PlacedModule, 'type' | 'params' | 'deck' | 'channel'>, build: Build): PartTemplate[] {
  loadCatalog();
  const def = getModuleDef(part.type);
  if (!def) return [];
  const kind = partKind(part.type, part.params);
  const out: PartTemplate[] = [];
  for (const rec of records) {
    if (rec.hd) continue;
    const seen = new Map<string, PartTemplate>();
    let n = 0;
    for (const [type, raw] of partsOf(rec)) {
      if (type !== part.type || partKind(type, raw) !== kind) continue;
      const params = cleanParams(raw);
      const sig = JSON.stringify(Object.entries(params).sort(([a], [b]) => a.localeCompare(b)));
      const had = seen.get(sig);
      if (had) { had.count += 1; continue; }
      const size = footprintOf(type, params, build, { deck: part.deck, channel: part.channel });
      const t: PartTemplate = {
        key: `${rec.i}#${n++}`, unitId: rec.i, unitName: styleName(rec.m), brand: rec.b, model: rec.m, ...(rec.y ? { year: rec.y } : {}),
        category: rec.c, handLaid: Boolean(rec.x.hl), type, params, count: 1, w: size.w, d: size.d, summary: describeParams(def, params),
      };
      seen.set(sig, t);
      out.push(t);
    }
  }
  return out.sort((a, b) => Number(b.handLaid) - Number(a.handLaid) || (b.year ?? 0) - (a.year ?? 0) || a.unitName.localeCompare(b.unitName));
}

/** The templates of a part, loading the library first (its own chunk). */
export async function loadTemplatesFor(part: Pick<PlacedModule, 'type' | 'params' | 'deck' | 'channel'>, build: Build): Promise<PartTemplate[]> {
  return templatesFor(await loadLibraryRecords(), part, build);
}

/** Every word must match the unit (name, maker, year, kind of gear) or what sets the part apart. */
export function searchTemplates(list: readonly PartTemplate[], query: string): PartTemplate[] {
  const words = normalize(query).split(' ').filter(Boolean);
  if (words.length === 0) return [...list];
  return list.filter((t) => {
    const hay = ` ${normalize(`${t.unitName} ${t.brand} ${t.model} ${t.model.replace(/[^a-z0-9]/gi, '')} ${t.year ?? ''} ${t.category} ${t.summary}`)} `;
    return words.every((w) => hay.includes(` ${w}`) || (w.length >= 3 && hay.includes(w)));
  });
}

export interface TemplateGroup { unitId: string; unitName: string; brand: string; year?: number; category: LibCategory; handLaid: boolean; templates: PartTemplate[] }
/** Grouped by unit, in the order of the list. */
export function groupByUnit(list: readonly PartTemplate[]): TemplateGroup[] {
  const groups = new Map<string, TemplateGroup>();
  for (const t of list) {
    let g = groups.get(t.unitId);
    if (!g) { g = { unitId: t.unitId, unitName: t.unitName, brand: t.brand, ...(t.year ? { year: t.year } : {}), category: t.category, handLaid: t.handLaid, templates: [] }; groups.set(t.unitId, g); }
    g.templates.push(t);
  }
  return [...groups.values()];
}

/* ------------------------------------------------------------------ */
/* the swap                                                             */
/* ------------------------------------------------------------------ */

/**
 * The settings a part takes from a template, as a list of changes to make one by one (the store sets one option at a
 * time): every option of the template, the part's own options the template leaves at their default set back to it,
 * and where it came from. Layout-only options (spacing) stay the part's own.
 */
export function swapChanges(part: PlacedModule, t: Pick<PartTemplate, 'params' | 'unitId' | 'unitName'>, opts: { keep?: ReadonlySet<string> } = {}): Array<[string, ParamValue]> {
  const def = getModuleDef(part.type);
  if (!def) return [];
  const want = new Map<string, ParamValue>();
  for (const p of def.params) {
    if (LAYOUT_ONLY.has(p.key) || opts.keep?.has(p.key)) continue;
    want.set(p.key, t.params[p.key] ?? p.default);
  }
  const now = fillParams(def, part.params);
  const out: Array<[string, ParamValue]> = [];
  for (const [k, v] of want) if (now[k] !== v) out.push([k, v]);
  if (part.params[FROM_UNIT] !== t.unitId) out.push([FROM_UNIT, t.unitId]);
  if (part.params[FROM_UNIT_NAME] !== t.unitName) out.push([FROM_UNIT_NAME, t.unitName]);
  return out;
}

/** the build with the changes made on every part in `ids` (nothing moved, no room made) */
export function withChanges(b: Build, ids: readonly string[], changes: ReadonlyArray<[string, ParamValue]>): Build {
  if (changes.length === 0) return b;
  const want = new Set(ids);
  return { ...b, modules: b.modules.map((m) => (want.has(m.id) ? { ...m, params: { ...m.params, ...Object.fromEntries(changes) } } : m)) };
}

/**
 * The options among `changes` that change how much room the part takes (a bigger wheel, a long fader). Order: the
 * ones that do not resize first, so the store sets the look and then the size (the last step is the one that may
 * need room).
 */
export function sizeKeys(b: Build, ids: readonly string[], changes: ReadonlyArray<[string, ParamValue]>): Set<string> {
  const out = new Set<string>();
  for (const [k, v] of changes) {
    if (k === FROM_UNIT || k === FROM_UNIT_NAME) continue;
    try { if (choiceResizes(b, [...ids], k, v)) out.add(k); } catch { out.add(k); }
  }
  // a size that only resizes together with another key (size "custom" + diameter) counts as one
  if (out.size === 0) {
    const all = withChanges(b, ids, changes);
    const was = footprintOfPart(b, ids[0]); const now = footprintOfPart(all, ids[0]);
    if (Math.abs(was.w - now.w) > 0.5 || Math.abs(was.d - now.d) > 0.5) for (const [k] of changes) if (k !== FROM_UNIT && k !== FROM_UNIT_NAME) out.add(k);
  }
  return out;
}
function footprintOfPart(b: Build, id: string | undefined): { w: number; d: number } {
  const m = b.modules.find((x) => x.id === id);
  return m ? footprintOf(m.type, m.params, b, m) : { w: 0, d: 0 };
}

/**
 * The steps of a swap, cheap (no room is made): every change in the order the store sets them (the look first, the
 * size last), the options among them that change the room the part takes, and the look-only version (the part keeps
 * its own size; null when the template does not change the size, or when its look is the part's already).
 */
export function swapSteps(b: Build, ids: readonly string[], t: Pick<PartTemplate, 'params' | 'unitId' | 'unitName'>): { changes: Array<[string, ParamValue]>; sizes: Set<string>; lookOnly: Array<[string, ParamValue]> | null } {
  const part = b.modules.find((m) => m.id === ids[0]);
  if (!part) return { changes: [], sizes: new Set(), lookOnly: null };
  const all = swapChanges(part, t);
  const sizes = sizeKeys(b, ids, all);
  const changes = [...all.filter(([k]) => !sizes.has(k)), ...all.filter(([k]) => sizes.has(k))];
  const look = sizes.size > 0 ? swapChanges(part, t, { keep: sizes }) : null;
  const lookOnly = look && look.some(([k]) => k !== FROM_UNIT && k !== FROM_UNIT_NAME) ? look : null;
  return { changes, sizes, lookOnly };
}

export interface SwapPlan {
  /** what the tap sets, in order (the look first, then the size) */
  changes: Array<[string, ParamValue]>;
  /** nothing to change: the part already has these settings */
  same: boolean;
  /** the result fits the body as it is (nothing grows) */
  fits: boolean;
  /** the body has to grow ("20 mm wider"): on a body the person set or a real unit's, the tile says so and its tap is the yes */
  grows: string;
  /** the body is the person's (or a real unit's): it never grows without a tap that says so */
  pinned: boolean;
  /** how far the estimate moves (the change of the shown total) */
  priceDelta: number;
  /** no room even in the largest body */
  refused: boolean;
  /** the smaller version: the template's look on the part's own size, when the full one does not fit this body */
  lookOnly?: { changes: Array<[string, ParamValue]>; priceDelta: number };
  /** how the room would be made ('none', 'nudged', 'tidied', 'grown') */
  how: RoomResult['how'];
}

const planCache = new WeakMap<Build, Map<string, SwapPlan>>();

/**
 * What swapping the parts in `ids` (a part and its mirror partner) to a template would do, before the tap. The same
 * ladder the store runs (`roomLadder`): fit inside the body, then the smaller version (its look, the part's size),
 * then growth, which on a pinned body only the tap on a tile that says "Body grows N mm" may make.
 */
export function planSwap(b: Build, ids: readonly string[], t: Pick<PartTemplate, 'params' | 'unitId' | 'unitName' | 'key'>): SwapPlan {
  const memoKey = `${ids.join(',')}|${t.unitId}|${JSON.stringify(t.params)}`;
  let memo = planCache.get(b);
  const hit = memo?.get(memoKey);
  if (hit) return hit;
  const part = b.modules.find((m) => m.id === ids[0]);
  const pinned = bodyPinned(b);
  const none: SwapPlan = { changes: [], same: true, fits: true, grows: '', pinned, priceDelta: 0, refused: false, how: 'same' };
  if (!part) return none;
  const { changes, sizes } = swapSteps(b, ids, t);
  const real = changes.filter(([k]) => k !== FROM_UNIT && k !== FROM_UNIT_NAME);
  let plan: SwapPlan;
  if (real.length === 0) plan = { ...none, changes, same: true };
  else {
    const raw = withChanges(b, ids, changes);
    const inside = safeLadder(b, raw, ids, false);
    if (inside.how !== 'refused') plan = { changes, same: false, fits: true, grows: '', pinned, priceDelta: estimateDelta(b, inside.build), refused: false, how: inside.how };
    else {
      const grown = safeLadder(b, raw, ids, true);
      const grows = grown.how === 'refused' ? '' : growText(b.chassis, grown.build.chassis) || 'a little';
      plan = { changes, same: false, fits: false, grows, pinned, priceDelta: grown.how === 'refused' ? 0 : estimateDelta(b, grown.build), refused: grown.how === 'refused', how: grown.how };
      if (sizes.size > 0) {
        const look = swapChanges(part, t, { keep: sizes });
        const lookRaw = withChanges(b, ids, look);
        const lookFit = look.some(([k]) => k !== FROM_UNIT && k !== FROM_UNIT_NAME) ? safeLadder(b, lookRaw, ids, false) : null;
        if (lookFit && lookFit.how !== 'refused') plan.lookOnly = { changes: look, priceDelta: estimateDelta(b, lookFit.build) };
      }
    }
  }
  if (!memo) { memo = new Map(); planCache.set(b, memo); }
  memo.set(memoKey, plan);
  return plan;
}

function safeLadder(b: Build, raw: Build, ids: readonly string[], grow: boolean): RoomResult {
  try { return roomLadder(b, raw, [...ids], grow); } catch { return { build: b, how: 'refused', message: '' }; }
}

/** The settings the part has now are the template's (everything but where it came from and the layout-only keys). */
export function isSameAs(part: PlacedModule, t: Pick<PartTemplate, 'params' | 'unitId' | 'unitName'>): boolean {
  return swapChanges(part, t).every(([k]) => k === FROM_UNIT || k === FROM_UNIT_NAME);
}

/** Where a part came from ("DDJ-FLX4 style"), or null for a part the person made. */
export function fromUnitOf(part: Pick<PlacedModule, 'params'>): { id: string; name: string } | null {
  const id = part.params[FROM_UNIT]; const name = part.params[FROM_UNIT_NAME];
  return typeof id === 'string' && id && typeof name === 'string' && name ? { id, name } : null;
}

/** "Jog wheel in the style of the PERFORMER" */
export function templateTitle(partName: string, t: Pick<PartTemplate, 'unitName'>): string {
  return `${partName} in the style of the ${t.unitName.replace(/ style$/, '')}`;
}
