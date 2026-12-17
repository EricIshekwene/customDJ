import { useMemo } from 'react';
import { create } from 'zustand';
import { EDGE_MARGIN, ENGRAVING_MARGIN, GRID, MODULE_GAP, autoArrange, findFreeSpot, fitChassis, layoutReport, sameLayout, snap } from './arrange';
import type { LayoutReport } from './arrange';
import { MAX_CHANNELS, MAX_DECKS, defaultChassis, emptyBuild, uid } from './defaults';
import { priceBuild } from './pricing/engine';
import { getModuleDef } from './registry';
import { rectsOverlap, resolveBuild, resolveModule } from './resolve';
import { sanitizeBuild, sanitizeBuildReport } from './sanitize';
import { validate } from './rules';
import { buildFromTemplate } from './templates';
import type {
  BaseKind, Build, Chassis, Engraving, Fix, Look, Params, ParamValue, PlacedModule, PriceBreakdown,
  Rect, ResolvedBuild, ResolvedModule, SystemSpec, Verdict,
} from './types';

export type StepId = 'base' | 'layout' | 'look' | 'engrave' | 'system' | 'review';
export type ViewMode = 'orbit' | 'top' | 'front' | 'back';
export type DetailMode = 'simple' | 'advanced';

export interface AddModuleOptions {
  deck?: number;
  channel?: number;
  params?: Params;
  x?: number;
  y?: number;
  mirrored?: boolean;
  select?: boolean;
}

export interface BuilderState {
  build: Build;
  past: Build[];
  future: Build[];

  // ui
  step: StepId;
  mode: DetailMode;
  view: ViewMode;
  selectedModuleId: string | null;
  selectedEngravingId: string | null;
  hoveredModuleId: string | null;
  /** id of an issue being hovered in the build-check list: the scene highlights its modules */
  highlightModuleIds: string[];
  dragging: boolean;
  /** bumps whenever the camera should re-frame the whole build */
  frameNonce: number;
  /** bumps whenever the camera should ease in on the selected module */
  focusNonce: number;
  /** studio = bright product-shot stage, club = dark stage with LED glow */
  stage: 'studio' | 'club';

  // build lifecycle
  newBuild(base: BaseKind, templateId?: string): void;
  /** after loading, `loadNotes` lists what had to be changed to make the build safe (empty = loaded as is) */
  loadBuild(build: Build): void;
  /** notes from the last loadBuild: what was clamped or dropped, plain language */
  loadNotes: string[];
  setName(name: string): void;

  // modules
  addModule(type: string, opts?: AddModuleOptions): string | null;
  removeModule(id: string): void;
  duplicateModule(id: string): string | null;
  /** transient=true while dragging: no history entry. Call beginGesture() once before a drag. */
  moveModule(id: string, x: number, y: number, transient?: boolean): void;
  rotateModule(id: string): void;
  setModuleParam(id: string, key: string, value: ParamValue, transient?: boolean): void;
  resetModuleParams(id: string): void;
  setModuleAssign(id: string, patch: { deck?: number; channel?: number; mirrored?: boolean }): void;

  // look / chassis / system
  setChassis(patch: Partial<Chassis>, transient?: boolean): void;
  setSkin(patch: Partial<Chassis['skin']>, transient?: boolean): void;
  setLook(patch: Partial<Look>, transient?: boolean): void;
  setSystem(patch: Partial<SystemSpec>): void;

  // engravings
  addEngraving(partial?: Partial<Engraving>): string;
  updateEngraving(id: string, patch: Partial<Engraving>, transient?: boolean): void;
  removeEngraving(id: string): void;

  // intelligence
  /** applies a one-tap fix; when the plain fix would add errors or warnings it re-flows the layout or grows the body in the same undo step */
  applyFix(fix: Fix): LayoutReport;
  /** what changed, e.g. report.message = "Body widened to 640 mm" */
  autoArrange(): LayoutReport;
  fitChassis(): LayoutReport;
  /** report of the last layout action (auto-arrange, fit, fix, add, duplicate), for a toast */
  lastLayout: LayoutReport | null;

  // history
  /** push the current build on the undo stack once, before a series of transient updates (drag, slider scrub) */
  beginGesture(): void;
  /** close the gesture opened by beginGesture(); if the build ended up exactly where it started, the undo entry is removed again */
  endGesture(): void;
  undo(): void;
  redo(): void;

  // ui actions
  setStep(step: StepId): void;
  setMode(mode: DetailMode): void;
  setView(view: ViewMode): void;
  select(moduleId: string | null): void;
  selectEngraving(id: string | null): void;
  hover(moduleId: string | null): void;
  setHighlight(ids: string[]): void;
  setDragging(d: boolean): void;
  frame(): void;
  /** select a module and ease the camera in on it */
  focusModule(id: string): void;
  setStage(stage: 'studio' | 'club'): void;
}

const STORAGE_KEY = 'gear-builder.build.v1';
const HISTORY_LIMIT = 80;

const SAVE_DELAY_MS = 400;

const storage = (): Storage | null => {
  try { return typeof localStorage === 'undefined' ? null : localStorage; } catch { return null; }
};

function loadSaved(): Build | null {
  try {
    const raw = storage()?.getItem(STORAGE_KEY);
    if (!raw) return null;
    return sanitizeBuild(JSON.parse(raw));
  } catch { return null; }
}

let pendingSave: Build | null = null;
let saveTimer: ReturnType<typeof setTimeout> | null = null;
function flushSave(): void {
  if (saveTimer !== null) { clearTimeout(saveTimer); saveTimer = null; }
  const build = pendingSave;
  pendingSave = null;
  if (!build) return;
  try { storage()?.setItem(STORAGE_KEY, JSON.stringify(build)); } catch { /* storage may be full or unavailable */ }
}
/** trailing debounce: a drag or a colour scrub writes once, shortly after it stops */
function save(build: Build): void {
  if (!storage()) return;
  pendingSave = build;
  if (saveTimer !== null) clearTimeout(saveTimer);
  saveTimer = setTimeout(flushSave, SAVE_DELAY_MS);
}
if (typeof window !== 'undefined' && typeof window.addEventListener === 'function') {
  window.addEventListener('pagehide', flushSave);
}

/** true when every key of the patch already has that value (small JSON values only) */
function patchIsNoop<T extends object>(current: T, patch: Partial<T>): boolean {
  for (const key of Object.keys(patch) as Array<keyof T>) {
    const a = current[key];
    const b = patch[key];
    if (a !== b && JSON.stringify(a) !== JSON.stringify(b)) return false;
  }
  return true;
}


/* ------------------------------------------------------------------ */
/* Pure build operations (no store): used by the store and by tests    */
/* ------------------------------------------------------------------ */

const bbox = (rects: Rect[]): Rect => {
  const x = Math.min(...rects.map((b) => b.x)); const y = Math.min(...rects.map((b) => b.y));
  return { x, y, w: Math.max(...rects.map((b) => b.x + b.w)) - x, h: Math.max(...rects.map((b) => b.y + b.h)) - y };
};
const deckOf = (m: ResolvedModule): number => m.placed.deck ?? 1;
const sameSide = (a: number, b: number): boolean => a % 2 === b % 2;

/** the deck whose matching part a new part on `deck` should look like: the opposite deck first (1 with 2, 3 with 4), then any other */
function siblingOf(r: ResolvedBuild, type: string, deck: number): ResolvedModule | undefined {
  const same = r.modules.filter((m) => m.placed.type === type && m.def.scope === 'deck' && deckOf(m) !== deck);
  const partner = deck % 2 === 1 ? deck + 1 : deck - 1;
  return same.find((m) => deckOf(m) === partner) ?? same.sort((a, b) => Math.abs(deckOf(a) - deck) - Math.abs(deckOf(b) - deck))[0];
}

/** free top-left for a w×h part with its left edge between x0 and x1 (grid steps), nearest to `near`; null when the column is full */
function freeInColumn(others: Rect[], w: number, h: number, x0: number, x1: number, depth: number, near: { x: number; y: number }): { x: number; y: number } | null {
  for (const gap of [MODULE_GAP, MODULE_GAP / 2, 0]) {
    let best: { x: number; y: number } | null = null; let bestDist = Infinity;
    for (let y = EDGE_MARGIN; y + h <= depth - EDGE_MARGIN + 0.01; y += GRID) {
      for (let x = Math.ceil(x0 / GRID) * GRID; x <= x1 + 0.01; x += GRID) {
        const rect = { x, y, w, h };
        if (others.some((o) => rectsOverlap(rect, o, gap - 0.01))) continue;
        const dist = (x + w / 2 - near.x) ** 2 + (y + h / 2 - near.y) ** 2;
        if (dist < bestDist) { bestDist = dist; best = { x, y }; }
      }
    }
    if (best) return best;
  }
  return null;
}

/**
 * Where a new deck part goes: inside its own deck's column, close to where the same part sits on the sibling deck
 * (mirrored when the decks are on opposite sides). A full column, or a deck with no parts yet, grows the body
 * sideways: odd decks to the left of everything, even decks to the right. Never inside another deck.
 */
function deckSpot(r: ResolvedBuild, type: string, deck: number, w: number, h: number, hint?: { x: number; y: number }): { x: number; y: number } {
  const { depth } = r.build.chassis;
  const all = r.modules.map((m) => m.bounds);
  const kin = r.modules.filter((m) => m.def.scope === 'deck' && deckOf(m) === deck);
  const left = deck % 2 === 1;
  if (all.length === 0) return { x: EDGE_MARGIN, y: EDGE_MARGIN };
  const whole = bbox(all);
  const frontY = (): number => snap(Math.max(EDGE_MARGIN, whole.y + whole.h - h));
  if (kin.length === 0) {
    // first part of a deck: beside everything on its own side, at the front edge, growing the body sideways...
    const side = { x: snap(left ? whole.x - MODULE_GAP * 2 - w : whole.x + whole.w + MODULE_GAP * 2), y: frontY() };
    if (whole.w + MODULE_GAP * 2 + w + EDGE_MARGIN * 2 <= WIDE_LIMIT) return side;
    // ...unless that makes the unit too wide to carry: then in a row behind, on its own side of the centre line
    const axis = whole.x + whole.w / 2;
    const freeAt = (x: number, y: number): boolean => !all.some((o) => rectsOverlap({ x, y, w, h }, o, MODULE_GAP - 0.01));
    const scan = (y: number): { x: number; y: number } | null => {
      for (let off = MODULE_GAP; off + w <= whole.w / 2 + 0.01; off += GRID) {
        const x = snap(left ? axis - off - w : axis + off);
        if (freeAt(x, y)) return { x, y };
      }
      return null;
    };
    return scan(snap(whole.y)) ?? { x: snap(left ? axis - MODULE_GAP - w : axis + MODULE_GAP), y: snap(whole.y - MODULE_GAP * 2 - h) };
  }
  const K = bbox(kin.map((m) => m.bounds));
  let near = hint ?? { x: K.x + K.w / 2, y: K.y + K.h / 2 };
  const sib = hint ? undefined : siblingOf(r, type, deck);
  if (sib) {
    const S = bbox(r.modules.filter((m) => m.def.scope === 'deck' && deckOf(m) === deckOf(sib)).map((m) => m.bounds));
    const relX = S.w > 0 ? (sib.bounds.x + sib.bounds.w / 2 - S.x) / S.w : 0.5;
    const fromFront = S.y + S.h - (sib.bounds.y + sib.bounds.h / 2);
    near = { x: K.x + K.w * (sameSide(deck, deckOf(sib)) ? relX : 1 - relX), y: K.y + K.h - fromFront };
  }
  // the column of this deck: the centre of the new part stays over its own deck; inside the current body first
  const x0 = K.x - w / 2; const x1 = K.x + K.w - w / 2;
  const { width } = r.build.chassis;
  const c0 = Math.max(x0, EDGE_MARGIN); const c1 = Math.min(x1, width - EDGE_MARGIN - w);
  const inside = (c1 >= c0 ? freeInColumn(all, w, h, c0, c1, depth, near) : null)
    ?? freeInColumn(all, w, h, Math.max(x0, left ? -Infinity : K.x), Math.min(x1, left ? K.x + K.w - w : Infinity), depth, near);
  if (inside) return inside;
  // full: beside the deck on its outer side when that strip is free, otherwise outside everything on that side
  const y = snap(clampNum(near.y - h / 2, EDGE_MARGIN, Math.max(EDGE_MARGIN, depth - EDGE_MARGIN - h)));
  const beside = { x: snap(left ? K.x - MODULE_GAP - w : K.x + K.w + MODULE_GAP), y, w, h };
  if (!all.some((o) => rectsOverlap(beside, o, MODULE_GAP - 0.01))) return { x: beside.x, y: beside.y };
  return { x: snap(left ? whole.x - MODULE_GAP - w : whole.x + whole.w + MODULE_GAP), y };
}

const clampNum = (v: number, lo: number, hi: number): number => Math.min(Math.max(v, lo), hi);
/** a new deck is not added sideways past this width (wider is hard to carry): it starts a row behind instead */
const WIDE_LIMIT = 900;

/** shift every part and engraving at or right of `fromX` by `by` mm (makes room for a new channel strip) */
function shiftRight(b: Build, r: ResolvedBuild, fromX: number, by: number): Build {
  const moved = new Set(r.modules.filter((m) => m.bounds.x >= fromX - 0.01).map((m) => m.placed.id));
  return {
    ...b,
    modules: b.modules.map((m) => (moved.has(m.id) ? { ...m, x: m.x + by } : m)),
    engravings: b.engravings.map((e) => (e.x >= fromX ? { ...e, x: e.x + by } : e)),
  };
}

/** first deck / channel after `from` (wrapping round) that has no part of this type; undefined when all are taken */
function nextFree(r: ResolvedBuild, type: string, scope: 'deck' | 'channel', from: number): number | undefined {
  const max = scope === 'deck' ? MAX_DECKS : MAX_CHANNELS;
  const taken = new Set(r.modules.filter((m) => m.placed.type === type).map((m) => (scope === 'deck' ? m.placed.deck ?? 1 : m.placed.channel ?? 1)));
  for (let i = 1; i < max; i++) {
    const n = ((from - 1 + i) % max) + 1;
    if (!taken.has(n)) return n;
  }
  return undefined;
}

/**
 * Add a part. Without x and y it lands where a builder would put it: a deck part in its own deck's area, a channel
 * strip in order beside the other strips, shared parts near the other shared parts. The body grows (sideways first)
 * when there is no room. A part copies the settings of the same part on a sibling deck / channel, so it matches.
 * `near` is a faceplate point to land next to (used for duplicates).
 */
export function addModuleToBuild(b: Build, type: string, opts: AddModuleOptions & { near?: { x: number; y: number } } = {}): { build: Build; id: string } | null {
  const def = getModuleDef(type);
  if (!def) return null;
  const r = resolveBuild(b);
  const id = uid('m');
  let deck = opts.deck !== undefined ? clampNum(Math.round(opts.deck), 1, MAX_DECKS) : undefined;
  let channel = opts.channel !== undefined ? clampNum(Math.round(opts.channel), 1, MAX_CHANNELS) : undefined;
  if (def.scope === 'deck' && deck === undefined) {
    // no deck asked for: the first deck of the build that does not have this part yet
    const has = new Set(r.modules.filter((m) => m.placed.type === type).map(deckOf));
    deck = (def.unique ? r.decks.find((d) => !has.has(d)) : undefined) ?? 1;
  }
  if (def.scope === 'channel' && channel === undefined) {
    const has = new Set(r.modules.filter((m) => m.placed.type === type).map((m) => m.placed.channel ?? 1));
    channel = has.size === 0 ? 1 : nextFree(r, type, 'channel', Math.max(...has)) ?? 1;
  }
  // match the same part on the sibling deck / a neighbouring channel
  let params: Params = { ...(opts.params ?? {}) };
  let mirrored = opts.mirrored;
  if (def.scope === 'deck' && deck !== undefined) {
    const sib = siblingOf(r, type, deck);
    if (sib) {
      params = { ...sib.placed.params, ...params };
      if (mirrored === undefined && sib.placed.mirrored !== undefined) mirrored = sameSide(deck, deckOf(sib)) ? sib.placed.mirrored : !sib.placed.mirrored;
    }
  } else if (def.scope === 'channel' && channel !== undefined) {
    const others = r.modules.filter((m) => m.placed.type === type)
      .sort((a, c) => Math.abs((a.placed.channel ?? 1) - channel!) - Math.abs((c.placed.channel ?? 1) - channel!));
    if (others[0]) params = { ...others[0].placed.params, ...params };
  }
  const draft: PlacedModule = { id, type, x: 0, y: 0, rot: 0, params, deck, channel, mirrored };
  const rm = resolveModule(draft, def, b);
  const { w, h } = rm.bounds;
  let base = b;
  let spot: { x: number; y: number } | null = null;
  if (opts.x !== undefined && opts.y !== undefined) spot = { x: opts.x, y: opts.y };
  else if (def.scope === 'deck') spot = deckSpot(r, type, deck ?? 1, w, h, opts.near);
  else if (def.scope === 'channel' && !opts.near) {
    const strips = r.modules.filter((m) => m.def.scope === 'channel').sort((a, c) => (a.placed.channel ?? 1) - (c.placed.channel ?? 1));
    if (strips.length > 0) {
      const before = strips.filter((m) => (m.placed.channel ?? 1) <= (channel ?? 1)).pop();
      const anchor = before ?? strips[0];
      const at = { x: before ? before.bounds.x + before.bounds.w + MODULE_GAP : anchor.bounds.x, y: anchor.bounds.y + anchor.bounds.h - h, w, h };
      if (at.y < EDGE_MARGIN) at.y = anchor.bounds.y;
      const free = (bb: ResolvedBuild): boolean => !bb.modules.some((m) => rectsOverlap(at, m.bounds, MODULE_GAP / 2 - 0.01));
      if (free(r)) spot = { x: at.x, y: at.y };
      else {
        // make room: everything from here to the right moves over by one strip, the body grows sideways
        const shifted = shiftRight(b, r, at.x, snap(w + MODULE_GAP));
        if (free(resolveBuild(shifted))) { base = shifted; spot = { x: at.x, y: at.y }; }
      }
    }
  }
  if (!spot) {
    const rr = base === b ? r : resolveBuild(base);
    // next to its own kind (the channel strips, or the other shared sections), never inside a deck
    const kin = rr.modules.filter((m) => (def.scope === 'channel' ? m.def.scope === 'channel' : m.def.scope === 'global'));
    const near = opts.near ?? (kin.length
      ? { x: kin.reduce((s, m) => s + m.bounds.x + m.bounds.w / 2, 0) / kin.length, y: kin.reduce((s, m) => s + m.bounds.y + m.bounds.h / 2, 0) / kin.length }
      : undefined);
    spot = findFreeSpot(rr, w, h, undefined, near);
  }
  draft.x = snap(spot.x); draft.y = snap(spot.y);
  // grow the body if the new part landed outside it (parts at negative coordinates pull everything back in)
  const next = fitChassis({ ...base, modules: [...base.modules, draft] }, false);
  return { build: next, id };
}

/**
 * Duplicate a part. A deck part goes to the next deck that has none of its kind (mirrored when that deck is on the
 * other side), a channel strip to the next free channel; when none is free the copy stays and lands next to its source.
 */
export function duplicateInBuild(b: Build, id: string): { build: Build; id: string } | null {
  const r = resolveBuild(b);
  const src = r.modules.find((m) => m.placed.id === id);
  if (!src) {
    const raw = b.modules.find((m) => m.id === id);
    return raw ? addModuleToBuild(b, raw.type, { deck: raw.deck, channel: raw.channel, params: { ...raw.params }, mirrored: raw.mirrored }) : null;
  }
  const p = src.placed;
  const params = { ...p.params };
  const beside = { x: src.bounds.x + src.bounds.w / 2, y: src.bounds.y + src.bounds.h / 2 };
  if (src.def.scope === 'deck') {
    const from = p.deck ?? 1;
    const to = nextFree(r, p.type, 'deck', from);
    if (to !== undefined) {
      const flip = !sameSide(from, to);
      const mirrored = flip ? !(p.mirrored ?? false) : p.mirrored;
      const res = addModuleToBuild(b, p.type, { deck: to, params, mirrored });
      if (res && p.rot !== 0) res.build = { ...res.build, modules: res.build.modules.map((m) => (m.id === res.id ? { ...m, rot: p.rot } : m)) };
      return res;
    }
    return addModuleToBuild(b, p.type, { deck: from, params, mirrored: p.mirrored, near: beside });
  }
  if (src.def.scope === 'channel') {
    const from = p.channel ?? 1;
    const to = nextFree(r, p.type, 'channel', from);
    if (to !== undefined) return addModuleToBuild(b, p.type, { channel: to, deck: p.deck, params, mirrored: p.mirrored });
    return addModuleToBuild(b, p.type, { channel: from, deck: p.deck, params, mirrored: p.mirrored, near: beside });
  }
  return addModuleToBuild(b, p.type, { deck: p.deck, channel: p.channel, params, mirrored: p.mirrored, near: beside });
}

/**
 * Change the chassis. When the width or depth changes and the parts still fit, the layout keeps its place between
 * the edges (the new space, or the space taken away, is shared between both sides) instead of all of it landing on
 * one side. A pure shift cannot make parts overlap. Scrubbing a size slider up and back down ends where it started.
 */
export function withChassis(b: Build, patch: Partial<Chassis>): Build {
  if (patchIsNoop(b.chassis, patch)) return b;
  const chassis = { ...b.chassis, ...patch };
  const dw = chassis.width - b.chassis.width; const dd = chassis.depth - b.chassis.depth;
  if ((dw === 0 && dd === 0) || b.modules.length === 0) return { ...b, chassis };
  const r = resolveBuild(b);
  if (r.modules.length === 0) return { ...b, chassis };
  const box = bbox(r.modules.map((m) => m.bounds));
  const shift = (delta: number, start: number, size: number, was: number, now: number): number => {
    const before = start; const after = was - start - size;
    // only for a layout that was on the faceplate and still fits on the new one
    if (delta === 0 || before < 0 || after < 0 || size > now) return 0;
    const target = clampNum(snap((now - size + (before - after)) / 2), 0, now - size);
    return snap(target - start);
  };
  const sx = shift(dw, box.x, box.w, b.chassis.width, chassis.width);
  const sy = shift(dd, box.y, box.h, b.chassis.depth, chassis.depth);
  if (sx === 0 && sy === 0) return { ...b, chassis };
  return {
    ...b, chassis,
    modules: b.modules.map((m) => ({ ...m, x: m.x + sx, y: m.y + sy })),
    engravings: b.engravings.map((e) => ({ ...e, x: e.x + sx, y: e.y + sy })),
  };
}

const patchModuleIn = (b: Build, id: string, fn: (m: PlacedModule) => PlacedModule): Build => {
  let changed = false;
  const modules = b.modules.map((m) => {
    if (m.id !== id) return m;
    const n = fn(m);
    if (n !== m) changed = true;
    return n;
  });
  return changed ? { ...b, modules } : b;
};

/** the plain effect of a fix, nothing else */
export function applyFixToBuild(b: Build, fix: Fix): Build {
  switch (fix.kind) {
    case 'addModule': return addModuleToBuild(b, fix.type, { deck: fix.deck, channel: fix.channel, params: fix.params })?.build ?? b;
    case 'removeModule': return b.modules.some((m) => m.id === fix.moduleId) ? { ...b, modules: b.modules.filter((m) => m.id !== fix.moduleId) } : b;
    case 'moveModule': return patchModuleIn(b, fix.moduleId, (m) => (m.x === snap(fix.x) && m.y === snap(fix.y) ? m : { ...m, x: snap(fix.x), y: snap(fix.y) }));
    case 'setParam': return patchModuleIn(b, fix.moduleId, (m) => (m.params[fix.key] === fix.value ? m : { ...m, params: { ...m.params, [fix.key]: fix.value } }));
    case 'setSystem': return patchIsNoop(b.system, fix.patch) ? b : { ...b, system: { ...b.system, ...fix.patch } };
    case 'setChassis': return withChassis(b, fix.patch);
    case 'autoArrange': { const n = autoArrange(b); return sameLayout(b, n) ? b : n; }
    case 'fitChassis': { const n = fitChassis(b, true); return sameLayout(b, n) ? b : n; }
    case 'assign': {
      const patch = { ...(fix.deck !== undefined ? { deck: fix.deck } : {}), ...(fix.channel !== undefined ? { channel: fix.channel } : {}) };
      return patchModuleIn(b, fix.moduleId, (m) => (patchIsNoop(m, patch) ? m : { ...m, ...patch }));
    }
    case 'updateEngraving': {
      const cur = b.engravings.find((e) => e.id === fix.engravingId);
      if (!cur || patchIsNoop(cur, fix.patch)) return b;
      return { ...b, engravings: b.engravings.map((e) => (e.id === fix.engravingId ? { ...e, ...fix.patch } : e)) };
    }
    default: return b;
  }
}

const tally = (b: Build): { errors: number; total: number } => {
  const v = validate(resolveBuild(b));
  return { errors: v.errors, total: v.errors + v.warnings };
};

/**
 * A one-tap fix that never leaves the build worse. The plain fix is tried on a copy; when it adds errors, or errors
 * plus warnings (a bigger platter now overlapping its neighbours, a new part hanging off the edge), the layout is
 * repaired in the same step: grow the body, trim it, or re-flow everything with the arranger, whichever ends best.
 * When nothing ends "no worse", the best candidate is still returned.
 */
export function applyFixSafely(b: Build, fix: Fix): Build {
  const raw = applyFixToBuild(b, fix);
  if (raw === b) return b;
  const before = tally(b);
  const first = tally(raw);
  if (first.errors <= before.errors && first.total <= before.total) return raw;
  let best = raw; let bestScore = first;
  const repairs: Array<() => Build> = [() => fitChassis(raw, false), () => fitChassis(raw, true), () => autoArrange(raw), () => autoArrange(fitChassis(raw, false))];
  for (const repair of repairs) {
    let cand: Build;
    try { cand = repair(); } catch { continue; }
    if (sameLayout(cand, best) && cand.modules.length === best.modules.length) continue;
    const score = tally(cand);
    if (score.errors < bestScore.errors || (score.errors === bestScore.errors && score.total < bestScore.total)) { best = cand; bestScore = score; }
    if (bestScore.errors <= before.errors && bestScore.total <= before.total) break;
  }
  return best;
}

/** relative luminance 0..1 of a css hex colour (0.5 when it cannot be read) */
function luminance(hex: string): number {
  const m = /^#?([0-9a-f]{3}|[0-9a-f]{6})$/i.exec(hex.trim());
  if (!m) return 0.5;
  const h = m[1].length === 3 ? [...m[1]].map((c) => c + c).join('') : m[1];
  const [r, g, bl] = [0, 2, 4].map((i) => parseInt(h.slice(i, i + 2), 16) / 255);
  return 0.2126 * r + 0.7152 * g + 0.0722 * bl;
}

/** rough footprint of an engraving on the faceplate (centre x, y), mm; an empty or short one keeps room for a name */
function engravingBox(e: Pick<Engraving, 'x' | 'y' | 'size' | 'text' | 'letterSpacing'>): Rect {
  const w = Math.max(12, e.text.length) * e.size * (0.62 + (e.letterSpacing ?? 0));
  const h = e.size * 1.3;
  return { x: e.x - w / 2, y: e.y - h / 2, w, h };
}

/** A new engraving: empty text, readable size, a colour that stands out on this faceplate, placed in free space. */
export function newEngraving(b: Build, partial: Partial<Engraving> = {}): Engraving {
  const dark = luminance(b.chassis.faceColor) < 0.45;
  const e: Engraving = {
    id: uid('e'), text: '', x: b.chassis.width / 2, y: 14, size: 10, rot: 0, font: 'sans', style: 'inlay',
    color: dark ? '#f2f2f5' : '#17171a', letterSpacing: 0.12, ...partial,
  };
  if (partial.x !== undefined && partial.y !== undefined) return e;
  const { width, depth } = b.chassis;
  const taken = [...resolveBuild(b).modules.map((m) => m.bounds), ...b.engravings.map(engravingBox)];
  const box = engravingBox(e);
  const cx = width / 2;
  const free = (x: number, y: number, pad: number): boolean =>
    !taken.some((t) => rectsOverlap({ x: x - box.w / 2, y: y - box.h / 2, w: box.w, h: box.h }, t, pad));
  const x0 = ENGRAVING_MARGIN + box.w / 2; const x1 = width - ENGRAVING_MARGIN - box.w / 2;
  const y0 = ENGRAVING_MARGIN + box.h / 2; const y1 = depth - ENGRAVING_MARGIN - box.h / 2;
  for (const pad of [2, 0]) {
    // back edge first (where a name plate usually goes), then toward the front; the middle of each row first
    for (let y = y0; y <= y1 + 0.01; y += 2) {
      for (let off = 0; cx - off >= x0 - 0.01 || cx + off <= x1 + 0.01; off += 4) {
        for (const x of off === 0 ? [cx] : [cx - off, cx + off]) {
          if (x < x0 - 0.01 || x > x1 + 0.01) continue;
          if (free(x, y, pad)) return { ...e, x: Math.round(x), y: Math.round(y) };
        }
      }
    }
  }
  // no free space at all: at least not on top of the previous engraving
  const n = b.engravings.length;
  return { ...e, x: cx, y: clampNum(14 + n * (box.h + 2), ENGRAVING_MARGIN, Math.max(ENGRAVING_MARGIN, depth - ENGRAVING_MARGIN)) };
}

/** Choosing a skin starts from the colours already on the unit: A = faceplate, B = accent (unless the user set them). */
export function withSkin(b: Build, patch: Partial<Chassis['skin']>): Build {
  const cur = b.chassis.skin;
  const full = { ...patch };
  if (patch.pattern !== undefined && patch.pattern !== 'none' && cur.pattern === 'none') {
    const d = defaultChassis(b.base).skin;
    if (full.colorA === undefined && cur.colorA === d.colorA) full.colorA = b.chassis.faceColor;
    if (full.colorB === undefined && cur.colorB === d.colorB) full.colorB = b.look.accent;
  }
  return patchIsNoop(cur, full) ? b : { ...b, chassis: { ...b.chassis, skin: { ...cur, ...full } } };
}

export const useBuilder = create<BuilderState>((set, get) => {
  /** apply a build change, recording history unless transient */
  const commit = (fn: (b: Build) => Build, transient = false): void => {
    const { build, past } = get();
    const next = fn(build);
    if (next === build) return;
    save(next);
    if (transient) { set({ build: next }); return; }
    // an open gesture that has not changed anything yet already put this build on the stack: reuse that entry
    const reuse = gesture !== null && gesture.base === build && past[past.length - 1] === build;
    gesture = null;
    set({ build: next, past: reuse ? past : [...past.slice(-HISTORY_LIMIT + 1), build], future: [] });
  };
  /** the build as it was when beginGesture() ran, and the redo stack it cleared */
  let gesture: { base: Build; future: Build[] } | null = null;
  /** returns the same build object when the module is missing or fn changed nothing */
  const patchModule = (b: Build, id: string, fn: (m: PlacedModule) => PlacedModule): Build => {
    let changed = false;
    const modules = b.modules.map((m) => {
      if (m.id !== id) return m;
      const n = fn(m);
      if (n !== m) changed = true;
      return n;
    });
    return changed ? { ...b, modules } : b;
  };
  /** drop a selection that points at something the build no longer has */
  const liveSelection = (b: Build): Pick<BuilderState, 'selectedModuleId' | 'selectedEngravingId'> => {
    const { selectedModuleId, selectedEngravingId } = get();
    return {
      selectedModuleId: selectedModuleId && b.modules.some((m) => m.id === selectedModuleId) ? selectedModuleId : null,
      selectedEngravingId: selectedEngravingId && b.engravings.some((e) => e.id === selectedEngravingId) ? selectedEngravingId : null,
    };
  };

  /** run a layout action as one undo step and report what it did */
  const layoutAction = (fn: (b: Build) => Build): LayoutReport => {
    const before = get().build;
    commit(fn);
    const after = get().build;
    const report = layoutReport(before, after);
    set((s) => ({ lastLayout: report, ...(report.changed ? { frameNonce: s.frameNonce + 1 } : {}) }));
    return report;
  };

  return {
    build: loadSaved() ?? buildFromTemplate('controller'),
    loadNotes: [],
    lastLayout: null,
    past: [],
    future: [],
    step: 'base',
    mode: 'simple',
    view: 'orbit',
    selectedModuleId: null,
    selectedEngravingId: null,
    hoveredModuleId: null,
    highlightModuleIds: [],
    dragging: false,
    frameNonce: 0,
    focusNonce: 0,
    stage: 'studio',

    newBuild: (base, templateId) => {
      commit(() => buildFromTemplate(base, templateId));
      set((s) => ({ selectedModuleId: null, selectedEngravingId: null, frameNonce: s.frameNonce + 1 }));
    },
    loadBuild: (build) => {
      const { build: safe, changes } = sanitizeBuildReport(build);
      if (!safe) { set({ loadNotes: ['This is not a build code this app can read.'] }); return; }
      commit(() => safe);
      set((s) => ({ selectedModuleId: null, selectedEngravingId: null, frameNonce: s.frameNonce + 1, loadNotes: changes }));
    },
    setName: (name) => commit((b) => ({ ...b, name })),

    addModule: (type, opts) => {
      let newId: string | null = null;
      const before = get().build;
      commit((b) => {
        const res = addModuleToBuild(b, type, opts);
        if (!res) return b;
        newId = res.id;
        return res.build;
      });
      if (newId && opts?.select !== false) set({ selectedModuleId: newId, selectedEngravingId: null });
      if (newId) set({ lastLayout: layoutReport(before, get().build) });
      return newId;
    },
    removeModule: (id) => {
      commit((b) => (b.modules.some((m) => m.id === id) ? { ...b, modules: b.modules.filter((m) => m.id !== id) } : b));
      if (get().selectedModuleId === id) set({ selectedModuleId: null });
    },
    duplicateModule: (id) => {
      let newId: string | null = null;
      const before = get().build;
      commit((b) => {
        const res = duplicateInBuild(b, id);
        if (!res) return b;
        newId = res.id;
        return res.build;
      });
      if (newId) set({ selectedModuleId: newId, selectedEngravingId: null, lastLayout: layoutReport(before, get().build) });
      return newId;
    },
    moveModule: (id, x, y, transient) =>
      commit((b) => patchModule(b, id, (m) => (m.x === snap(x) && m.y === snap(y) ? m : { ...m, x: snap(x), y: snap(y) })), transient),
    rotateModule: (id) =>
      commit((b) => patchModule(b, id, (m) => ({ ...m, rot: ((m.rot + 90) % 360) as PlacedModule['rot'] }))),
    setModuleParam: (id, key, value, transient) =>
      commit((b) => patchModule(b, id, (m) => (m.params[key] === value ? m : { ...m, params: { ...m.params, [key]: value } })), transient),
    resetModuleParams: (id) => commit((b) => patchModule(b, id, (m) => ({ ...m, params: {} }))),
    setModuleAssign: (id, patch) => commit((b) => patchModule(b, id, (m) => (patchIsNoop(m, patch) ? m : { ...m, ...patch }))),

    setChassis: (patch, transient) => commit((b) => withChassis(b, patch), transient),
    setSkin: (patch, transient) => commit((b) => withSkin(b, patch), transient),
    setLook: (patch, transient) => commit((b) => (patchIsNoop(b.look, patch) ? b : { ...b, look: { ...b.look, ...patch } }), transient),
    setSystem: (patch) => commit((b) => (patchIsNoop(b.system, patch) ? b : { ...b, system: { ...b.system, ...patch } })),

    addEngraving: (partial) => {
      let id = '';
      commit((b) => {
        const e = newEngraving(b, partial);
        id = e.id;
        return { ...b, engravings: [...b.engravings, e] };
      });
      set({ selectedEngravingId: id, selectedModuleId: null });
      return id;
    },
    updateEngraving: (id, patch, transient) =>
      commit((b) => {
        const cur = b.engravings.find((e) => e.id === id);
        if (!cur || patchIsNoop(cur, patch)) return b;
        return { ...b, engravings: b.engravings.map((e) => (e.id === id ? { ...e, ...patch } : e)) };
      }, transient),
    removeEngraving: (id) => {
      commit((b) => (b.engravings.some((e) => e.id === id) ? { ...b, engravings: b.engravings.filter((e) => e.id !== id) } : b));
      if (get().selectedEngravingId === id) set({ selectedEngravingId: null });
    },

    applyFix: (fix) => {
      const before = get().build;
      const report = layoutAction((b) => applyFixSafely(b, fix));
      const after = get().build;
      if (fix.kind === 'addModule' && after !== before) {
        const had = new Set(before.modules.map((m) => m.id));
        const added = after.modules.find((m) => !had.has(m.id));
        if (added) set({ selectedModuleId: added.id, selectedEngravingId: null });
      }
      set(liveSelection(after));
      return report;
    },
    autoArrange: () => layoutAction((b) => { const next = autoArrange(b); return sameLayout(b, next) ? b : next; }),
    fitChassis: () => layoutAction((b) => { const next = fitChassis(b, true); return sameLayout(b, next) ? b : next; }),

    beginGesture: () => {
      const { build, past, future } = get();
      // idempotent while a gesture is open and nothing has changed yet
      if (gesture !== null && gesture.base === build && past[past.length - 1] === build) return;
      gesture = { base: build, future };
      set({ past: [...past.slice(-HISTORY_LIMIT + 1), build], future: [] });
    },
    endGesture: () => {
      const g = gesture;
      gesture = null;
      if (!g) return;
      const { build, past } = get();
      if (past[past.length - 1] !== g.base) return;
      if (build !== g.base && JSON.stringify(build) !== JSON.stringify(g.base)) return;
      // nothing changed: take the entry back and restore the redo stack
      if (build !== g.base) save(g.base);
      set({ build: g.base, past: past.slice(0, -1), future: g.future });
    },
    undo: () => {
      gesture = null;
      const { future, build } = get();
      let { past } = get();
      // skip steps left by a gesture that never changed anything
      while (past.length && past[past.length - 1] === build) past = past.slice(0, -1);
      if (!past.length) { if (past !== get().past) set({ past }); return; }
      const prev = past[past.length - 1];
      save(prev);
      set({ build: prev, past: past.slice(0, -1), future: [build, ...future], ...liveSelection(prev) });
    },
    redo: () => {
      gesture = null;
      const { past, future, build } = get();
      if (!future.length) return;
      const next = future[0];
      save(next);
      set({ build: next, past: [...past, build], future: future.slice(1), ...liveSelection(next) });
    },

    setStep: (step) => set({ step }),
    setMode: (mode) => set({ mode }),
    setView: (view) => set({ view }),
    select: (moduleId) => set({ selectedModuleId: moduleId, selectedEngravingId: moduleId ? null : get().selectedEngravingId }),
    selectEngraving: (id) => set({ selectedEngravingId: id, selectedModuleId: id ? null : get().selectedModuleId }),
    hover: (moduleId) => { if (get().hoveredModuleId !== moduleId) set({ hoveredModuleId: moduleId }); },
    setHighlight: (ids) => set({ highlightModuleIds: ids }),
    setDragging: (dragging) => set({ dragging }),
    frame: () => set((s) => ({ frameNonce: s.frameNonce + 1 })),
    focusModule: (id) => set((s) => ({ selectedModuleId: id, selectedEngravingId: null, focusNonce: s.focusNonce + 1 })),
    setStage: (stage) => set({ stage }),
  };
});

/* ---------- derived hooks (memoised on the build object) ---------- */

export function useResolved(): ResolvedBuild {
  const build = useBuilder((s) => s.build);
  return useMemo(() => resolveBuild(build), [build]);
}

export function useVerdict(): Verdict {
  const r = useResolved();
  return useMemo(() => validate(r), [r]);
}

export function usePrice(): PriceBreakdown {
  const r = useResolved();
  return useMemo(() => priceBuild(r), [r]);
}

export { emptyBuild };
