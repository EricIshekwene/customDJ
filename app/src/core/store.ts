import { useEffect, useMemo, useState } from 'react';
import { create } from 'zustand';
import { EDGE_MARGIN, ENGRAVING_MARGIN, GRID, MODULE_GAP, arrangeInSections, arrangeKeepingBody, autoArrange, layoutFits, findFreeSpot, fitChassis, fitChassisRaw, joinFaces, layoutReport, overLimits, sameLayout, settleWalls, snap, topOnly, tryArrange, wallSpot, withScaledSections } from './arrange';
import type { LayoutReport } from './arrange';
import { BEVEL_LIMITS, MAX_OVERALL_HEIGHT, REAR_LEGS, TILT_LIMITS, maxTilt, tiltForRise, FULL_MESSAGE, MAX_CHANNELS, MAX_DECKS, MAX_MODULES, SIZE_LIMITS, clampToSurface, defaultChassis, emptyBuild, engravingLimits, faceAllowed, faceOf, onTopSurface, sameSurface, shortName, surfaceInfo, surfaceOf, uid, wallSize } from './defaults';
import { priceBuild } from './pricing/engine';
import { addCost, addCostNote, dropLanding, estimateDelta, growText, partName, placeTidy, tidiedMessage } from './place';
import type { AddCost } from './place';
import { smallerVersions } from './fitpart';
import type { SmallerVersion } from './fitpart';
import { getModuleDef } from './registry';
import { rectsOverlap, resolveBuild, resolveModule } from './resolve';
import { cleanSections, sanitizeBuild, sanitizeBuildReport, settleEngravings, upgradeBuild } from './sanitize';
import { engravingRect, setFixVetter, validate } from './rules';
import { controlsCollide } from './rules/fit';
import { buildFromTemplate } from './templates';
import { loadCatalog } from './catalog';
import { choiceResizes, deckSymmetry, isTidy, paramMakingRoom, scopeOf, withDeckSymmetry } from './room';
import { clearSpotOn, engravingBox } from './spots';
import type { RoomOpts, RoomResult } from './room';
import { sectionPreset as presetSections, setSlimness as slimBuild } from './body';
import { LINKS, breachesOf, runs, settle } from './links';
import { mirrorPartnerId } from './links/links';
import { bodyPinned, editTargets, isPinned, isRequiredLink, partPin, settleCtx, overridesOf, pruneOverrides, withLivePins, withOverrides, withPins, withoutLayoutPins, withoutOverrides, withoutPins } from './links/pins';
import { firstBandStop, snapBand } from './links/band';
import type { SectionPreset } from './body';
import type {
  BaseKind, Build, Chassis, ChassisSection, Engraving, EngravingSurface, Fix, Look, ModuleFace, Params, ParamValue, PlacedModule, PriceBreakdown,
  ModuleDef, Rect, ResolvedBuild, ResolvedModule, SystemSpec, Verdict, Edit, Override, SettleReport,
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
  /** add the part on the front or rear wall (only when its ModuleDef `faces` allows it). With `x` it lands near that wall x. */
  face?: ModuleFace;
  /**
   * FIX16: the yes to grow a body the person chose (a real unit's, a size they set). Without it an add that only fits
   * by growing that body is refused, and `lastLayout.offerGrow` offers "Body grows N mm" (with `add` to repeat it).
   */
  grow?: boolean;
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
  /** true between beginGesture() and the end of that gesture (a drag, a slider scrub) */
  gestureOpen: boolean;
  /** bumps whenever the camera should re-frame the whole build */
  frameNonce: number;
  /** bumps whenever the camera should ease in on the selected module */
  focusNonce: number;
  /** studio = bright product-shot stage, club = dark stage with LED glow */
  stage: 'studio' | 'club';
  /**
   * PINS14: what the settle pass did after the last edit that was not a scrub (the toast line is `report.said`, the
   * parts to light up `report.ids`). `refused`: Simple mode refused the edit (`lastLayout.message` says why);
   * `clamped`: the value was stopped at the nearest buildable one. null before the first edit.
   */
  lastSettle: { report: SettleReport; edit: Edit; refused?: boolean; clamped?: boolean } | null;
  /** C1-5: set when the build could not be saved on this device (show it once as a toast); null once a save works */
  saveFailed: string | null;

  // build lifecycle
  newBuild(base: BaseKind, templateId?: string): void;
  /** after loading, `loadNotes` lists what had to be changed to make the build safe (empty = loaded as is) */
  loadBuild(build: Build): string[];
  /** replace the build (a library unit, a starting point) as ONE undoable step: clears selection, highlights and lastLayout, keeps the step */
  startFrom(build: Build): void;
  /** notes from the last loadBuild: what was clamped or dropped, plain language */
  loadNotes: string[];
  setName(name: string): void;

  // modules
  addModule(type: string, opts?: AddModuleOptions): string | null;
  /** a full-deck bundle as one block and one undo step; returns the ids of the parts that were added */
  addBundle(parts: Array<{ type: string; params?: Params }>, deck: number): string[];
  removeModule(id: string): void;
  duplicateModule(id: string): string | null;
  /** transient=true while dragging: no history entry. Call beginGesture() once before a drag. */
  moveModule(id: string, x: number, y: number, transient?: boolean): void;
  rotateModule(id: string): void;
  setModuleParam(id: string, key: string, value: ParamValue, transient?: boolean): void;
  resetModuleParams(id: string): void;
  setModuleAssign(id: string, patch: { deck?: number; channel?: number; mirrored?: boolean }): void;
  /**
   * R7-1: set one option on several parts (both decks' jogs) as ONE undo step and make room for the result: the
   * neighbours are nudged, the layout re-tidied or the body grown, so the choice never leaves a new layout problem.
   * `lastLayout.message` says what happened ("Body grew 40 mm wider, +$30 est."); refused (nothing changes) when there
   * is no room even in the largest body. See `previewParamChange` (core/room) for the cost before the tap.
   */
  setParamMakingRoom(ids: string[], key: string, value: ParamValue, transient?: boolean, opts?: RoomOpts): RoomResult;
  /** R7-2: n decks (1 to 6) as one undo step; reversible: 2 -> 4 -> 1 -> 2 gives back the same layout, body and price.
   *  Round 12 (R10-5): 4 decks = two jogs with a deck switch each ('switch', the default); 'separate' gives every deck
   *  its own jog side by side (the message says when they do not all fit). Count the decks with `deckSetupOf` */
  setDeckCount(n: number, layout?: DeckLayout): LayoutReport;
  /** R7-3: the right-hand decks mirror the left ('mirrored') or copy them ('same'); false when it would not fit */
  setDeckSymmetry(mode: 'mirrored' | 'same'): boolean;
  /** move a part to the top, front or rear face. false (and `lastLayout.message` says why) when its type may not sit there or there is no room */
  setModuleFace(id: string, face: ModuleFace): boolean;
  /** replace the faceplate panels (chassis.sections); cleaned the way sanitize does */
  setSections(sections: ChassisSection[], transient?: boolean): void;

  // look / chassis / system
  setChassis(patch: Partial<Chassis>, transient?: boolean): void;
  setSkin(patch: Partial<Chassis['skin']>, transient?: boolean): void;
  setLook(patch: Partial<Look>, transient?: boolean): void;
  setSystem(patch: Partial<SystemSpec>): void;

  // body, edited like a product (round 8, core/BODY.md). Each is one undo step; `transient` for sliders
  /** 0 = chunky, 1 = as slim as the parts allow: sets shell height, tray share and bevel together */
  setSlimness(v: number, transient?: boolean): void;
  /** tilt in degrees (0 to 15); clamped so the rear edge stays under the overall height limit (`lastLayout.message` says so) */
  setTilt(deg: number, transient?: boolean): void;
  /** the same tilt, set as millimetres the rear edge is lifted ("rear leg height") */
  setRearLift(mm: number, transient?: boolean): void;
  setRearLegs(kind: NonNullable<Chassis['rearLegs']>): void;
  setFeet(patch: { style?: NonNullable<Chassis['feet']>; height?: number }, transient?: boolean): void;
  /** the raised rear section: `rise` mm (0 = none), `depth` share of the body from the back (0 to 0.6), `shape` */
  setRaisedRear(patch: { rise?: number; depth?: number; shape?: 'wedge' | 'step' }, transient?: boolean): void;
  setEndCaps(kind: NonNullable<Chassis['endCaps']>): void;
  setCorner(mm: number, transient?: boolean): void;
  setBevel(mm: number, transient?: boolean): void;
  /** faceplate panels from a preset, generated from where the parts are */
  setSectionPreset(preset: SectionPreset): void;

  // engravings
  /** a new engraving; `surface` picks where (default the top panel, in free space). With `x`, `y` it lands there, clamped onto the surface */
  addEngraving(partial?: Partial<Engraving>): string;
  /** x, y and size are kept on the engraving's surface (the faceplate keeps its old freedom: the rules flag text off the plate) */
  updateEngraving(id: string, patch: Partial<Engraving>, transient?: boolean): void;
  /** move an engraving to another surface (centred there, or at `at`). false, with `lastLayout.message`, when that surface cannot be engraved */
  moveEngravingToSurface(id: string, surface: EngravingSurface, at?: { x: number; y: number }): boolean;
  removeEngraving(id: string): void;

  // intelligence
  /** applies a one-tap fix; when the plain fix would add errors or warnings it re-flows the layout or grows the body in the same undo step */
  applyFix(fix: Fix): LayoutReport;
  /** what changed, e.g. report.message = "Body widened to 640 mm" */
  autoArrange(): LayoutReport;
  fitChassis(): LayoutReport;
  /**
   * report of the last layout action (auto-arrange, fit, fix, add, duplicate, a finished drag), for a toast;
   * `tidied` = an add arranged the whole layout; `drag` + `moved` (the part's name) = a part was dragged to a new place
   */
  lastLayout: (LayoutReport & { tidied?: boolean; drag?: boolean; moved?: string; engravingsMoved?: number; styleCleared?: boolean; offerGrow?: OfferGrow }) | null;

  // history
  /** push the current build on the undo stack once, before a series of transient updates (drag, slider scrub) */
  beginGesture(): void;
  /** close the gesture opened by beginGesture(); if the build ended up exactly where it started, the undo entry is removed again */
  endGesture(): void;
  /**
   * R5-5: run several store actions (adds, removals, deck or channel counts, param changes) as ONE history entry, so
   * one Undo gives back the build exactly as it was before `fn`. Nested batches join the outer one. Returns what `fn`
   * returns. Nothing is recorded when the build ends up unchanged. `lastLayout` is whatever the last action inside set.
   */
  batch<T>(fn: () => T): T;
  /**
   * PINS14: run store actions as forced edits (Advanced mode only; in Simple mode `fn` runs as usual): a typed
   * number, a slider held between stops. What they break is kept as an override (`build.overrides`). A drag on the
   * model (`moveModule`) is forced in Advanced mode without this. Returns what `fn` returns.
   */
  forcing<T>(fn: () => T): T;
  /**
   * PINS14 "Keep it my way" (Advanced mode, the toast after a repair): the last edit is kept exactly as made, what the
   * settle pass repaired is undone and kept as overrides. Replaces the build in place (the same undo step). false when
   * the last edit had nothing repaired, something changed since, or in Simple mode.
   */
  keepItMyWay(): boolean;
  /**
   * PINS14 "Put it back in line": drops override `which` (its index in `build.overrides`, or the override) and lets
   * the settle pass repair it, as one undo step. false when there is no such override.
   */
  putBackInLine(which: number | Override): boolean;
  undo(): void;
  redo(): void;
  /**
   * CORE16-A: play store actions on a copy of the state and hand back the build they made (nothing saved, nothing
   * shown, no history). `grow`: as if the person had said yes to a bigger body.
   */
  dryRun<T>(fn: () => T, grow?: boolean): { build: Build; result: T; lastLayout: BuilderState['lastLayout'] };
  /**
   * CORE16-A: what a tap would do, for its tile before the tap ("Body grows 119 mm wider", "+$150 est."): `fn` runs on
   * a copy of the state with the yes to grow. `asks`: the body the person chose (or a real unit's) would grow, so the
   * tile must read "Body grows {grows}" and its tap goes through growAsOffered or the action with `grow`.
   */
  previewTap(fn: () => unknown): { build: Build; grows: string; price?: string; refused: boolean; message: string; asks?: boolean };
  /**
   * CORE16-A: the "Body grows N mm" tap on any offer (`lastLayout.offerGrow`: an add, a part's option, or `again`, the
   * refused action run again with the yes). One Undo. false when nothing changed (the build moved on since).
   */
  growAsOffered(): boolean;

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

/**
 * The build saved by the last visit, read as a build code is, with what had to change (`notes`).
 * FIX16 (R13-1): the catalog is registered first. The store is imported (App) before main.tsx registers the catalog,
 * so the saved build used to be read with no parts known: every part face looked gone and its engravings went to the
 * top panel ("Top panel · Deep cut" under the jog after a reload).
 */
function loadSaved(): { build: Build; notes: string[] } | null {
  try {
    const raw = storage()?.getItem(STORAGE_KEY);
    if (!raw) return null;
    loadCatalog();
    const { build, changes } = sanitizeBuildReport(JSON.parse(raw));
    return build ? { build: upgradeBuild(build), notes: changes } : null;
  } catch { return null; }
}

let pendingSave: Build | null = null;
let saveTimer: ReturnType<typeof setTimeout> | null = null;
/** CORE16-A: while a dry run plays actions on a copy of the state, nothing is saved */
let saveMuted = 0;
/** C1-5: said when the build could not be kept on this device (storage full or blocked) */
export const SAVE_FAILED_MESSAGE = 'This build is too big to keep on this device. Copy its build code to keep it.';
/** C1-5: the largest build this app keeps (characters of JSON); a build code over it is refused when it is read */
export const MAX_SAVED_CHARS = 4_000_000;
export const BUILD_TOO_BIG_MESSAGE = 'This build code is too big to open here. Nothing was changed.';
function flushSave(): void {
  if (saveTimer !== null) { clearTimeout(saveTimer); saveTimer = null; }
  const build = pendingSave;
  pendingSave = null;
  if (!build) return;
  const st = storage();
  if (!st) return;
  // C1-5: a write that fails (storage full, a build too big) is said, once, instead of losing every later edit silently
  let ok = true;
  try {
    const json = JSON.stringify(build);
    if (json.length > MAX_SAVED_CHARS) ok = false;
    else st.setItem(STORAGE_KEY, json);
  } catch { ok = false; }
  const was = useBuilder.getState().saveFailed;
  if (!ok && !was) useBuilder.setState({ saveFailed: SAVE_FAILED_MESSAGE });
  else if (ok && was) useBuilder.setState({ saveFailed: null });
}
/** trailing debounce: a drag or a colour scrub writes once, shortly after it stops */
function save(build: Build): void {
  if (saveMuted > 0 || !storage()) return;
  pendingSave = build;
  if (saveTimer !== null) clearTimeout(saveTimer);
  saveTimer = setTimeout(flushSave, SAVE_DELAY_MS);
}
if (typeof window !== 'undefined' && typeof window.addEventListener === 'function') {
  window.addEventListener('pagehide', flushSave);
}

/**
 * R14-3 / S6: what the page keeps across a reload besides the build: the detail mode and the step (the store writes
 * both), and anything the UI adds (the chapter: `writeUiPrefs({ chapter })`). One key, merged on every write.
 */
export const UI_PREFS_KEY = 'gear-builder.ui.v1';
export interface UiPrefs { mode?: DetailMode; step?: StepId; chapter?: string; [k: string]: unknown }
export function readUiPrefs(): UiPrefs {
  try {
    const raw = storage()?.getItem(UI_PREFS_KEY);
    const v = raw ? JSON.parse(raw) as unknown : null;
    return v && typeof v === 'object' && !Array.isArray(v) ? v as UiPrefs : {};
  } catch { return {}; }
}
export function writeUiPrefs(patch: Partial<UiPrefs>): void {
  if (saveMuted > 0) return;
  try { storage()?.setItem(UI_PREFS_KEY, JSON.stringify({ ...readUiPrefs(), ...patch })); } catch { /* storage may be full or unavailable */ }
}
const STEPS: readonly StepId[] = ['base', 'layout', 'look', 'engrave', 'system', 'review'];
const savedMode = (): DetailMode => (readUiPrefs().mode === 'advanced' ? 'advanced' : 'simple');
const savedStep = (): StepId => { const s = readUiPrefs().step; return typeof s === 'string' && (STEPS as readonly string[]).includes(s) ? s as StepId : 'base'; };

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
    engravings: b.engravings.map((e) => (onTopSurface(e) && e.x >= fromX ? { ...e, x: e.x + by } : e)),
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

/** What `addModule` will add for this type and these options: the deck or channel it picks, the settings and mirroring it copies, and the footprint. */
export interface AddPlan {
  def: ModuleDef;
  deck?: number;
  channel?: number;
  params: Params;
  mirrored?: boolean;
  /** footprint on the faceplate, mm (not rotated) */
  w: number;
  h: number;
}

/** shown when a part cannot be added because the body is already as large as it gets */
export const NO_ROOM_MESSAGE = 'No room left. The body is at its largest size.';
export const NO_ROOM_HERE_MESSAGE = 'No room here. Drop on a free area.';
export const FIX_REFUSED_MESSAGE = 'That fix would not help here';
export const FACE_REFUSED_MESSAGE = 'This part cannot sit on that side of the body.';
/** R5-1: an add to a layout someone arranged (a real unit, a hand-laid board) found no free spot and the body cannot grow */
export const NO_ROOM_KEEP_MESSAGE = 'No room here: make the body bigger or drag it where you want it';
/** a free spot this far (mm) from where the part belongs still counts as "local" on a hand-arranged layout */
const KEEP_REACH = 160;
/**
 * R5-1: true when an add must keep every part where it is: the build is a real unit (`inspiredBy`) or a person placed
 * parts by hand (`handArranged`, set by drags and moves), i.e. the layout is not the arranger's own. Such a layout is
 * never re-laid by an add: the new part takes the tidy-place spot only when it is free, else a free spot near its own
 * deck or section, else the body grows at one edge (the drop path's grow), else the add is refused
 * (NO_ROOM_KEEP_MESSAGE, or NO_ROOM_MESSAGE at the size limit).
 */
export const keepsLayout = (b: Build): boolean => !!b.inspiredBy || !!b.handArranged;
export const WALL_FULL_MESSAGE = 'No room on that side of the body. Make the body taller or wider, or move a part.';
export { FULL_MESSAGE };
/** true when the build holds as many parts as a build can (MAX_MODULES): every add is refused with FULL_MESSAGE */
export const isFull = (b: Build): boolean => b.modules.length >= MAX_MODULES;

/**
 * The one place that decides what a new part looks like. `addModule` uses it, and so must anything that previews
 * an add (the drag outline), so the outline and the part that lands have the same footprint.
 */
export function planAdd(b: Build, type: string, opts: Pick<AddModuleOptions, 'deck' | 'channel' | 'params' | 'mirrored'> = {}, resolved?: ResolvedBuild): AddPlan | null {
  const def = getModuleDef(type);
  if (!def) return null;
  const r = resolved ?? resolveBuild(b);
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
  const probe: PlacedModule = { id: '__plan', type, x: 0, y: 0, rot: 0, params, deck, channel, mirrored };
  const { w, h } = resolveModule(probe, def, b).bounds;
  return { def, deck, channel, params, mirrored, w, h };
}

/**
 * Add a part. Without x and y it lands where a tidy layout would put it (core/place.ts): next to its own deck's or
 * channel's parts, a new deck as a block beside the others, mirrored decks on the far side of the mixer. The body
 * grows only when no free fitting spot exists, never past SIZE_LIMITS; when the result would be clearly worse than
 * a full auto-arrange the whole layout is tidied instead (`tidied` is true) and when even that does not fit the add
 * is refused (null). A part copies the settings of the same part on a sibling deck / channel (see planAdd).
 * With x and y (a drop) it lands there, or on the nearest spot where it fits, or the body grows on the nearest
 * edge (dropLanding); a drop is refused only at the size limit. `near` is a point to land next to (duplicates).
 */
export function addModuleToBuild(b: Build, type: string, opts: AddModuleOptions & { near?: { x: number; y: number } } = {}): { build: Build; id: string; tidied?: boolean; smaller?: SmallerVersion } | null {
  // a build holds MAX_MODULES parts: one more would be lost on the next reload
  if (isFull(b)) return null;
  if (opts.face === 'front' || opts.face === 'rear') return addToWall(b, type, opts, opts.face);
  // the faceplate is its own surface: parts on the walls take no part in the placement and are put back after
  const top = topOnly(b);
  const res = addToTop(top, type, opts, keepsLayout(b));
  if (!res) return null;
  return { ...res, build: withScaledSections(b, top === b ? res.build : joinFaces(b, res.build)) };
}

/** a new part on the front or rear wall: in the free stretch nearest to opts.x (default the middle), null when it may not sit there or nothing is free */
function addToWall(b: Build, type: string, opts: AddModuleOptions, face: 'front' | 'rear'): { build: Build; id: string } | null {
  const plan = planAdd(b, type, opts);
  if (!plan || !faceAllowed(plan.def, face)) return null;
  const spot = wallSpot(b, face, plan.w, plan.h, typeof opts.x === 'number' && Number.isFinite(opts.x) ? opts.x : undefined);
  if (!spot) return null;
  const id = uid('m');
  const part: PlacedModule = { id, type, x: spot.x, y: spot.y, rot: 0, params: plan.params, deck: plan.deck, channel: plan.channel, mirrored: plan.mirrored, face };
  return { build: { ...b, modules: [...b.modules, part] }, id };
}

/** every part of `before` sits in `after` at the same place relative to the others (the whole board may shift by one offset) */
function keepsPlaces(before: Build, after: Build): boolean {
  const at = new Map(after.modules.map((m) => [m.id, m]));
  let dx: number | null = null; let dy = 0;
  for (const m of before.modules) {
    const n = at.get(m.id);
    if (!n || n.rot !== m.rot) return false;
    if (dx === null) { dx = n.x - m.x; dy = n.y - m.y; continue; }
    if (Math.abs(n.x - m.x - dx) > 0.01 || Math.abs(n.y - m.y - dy) > 0.01) return false;
  }
  return true;
}

function addToTop(b: Build, type: string, opts: AddModuleOptions & { near?: { x: number; y: number } } = {}, keep = false): { build: Build; id: string; tidied?: boolean; smaller?: SmallerVersion } | null {
  // R5-1: a layout somebody arranged is never re-laid: the tidy-place search may only put the part in a free spot
  if (keep && (opts.near || (opts.x !== undefined && opts.y !== undefined))) return addKeeping(b, type, opts);
  const r = resolveBuild(b);
  const plan = planAdd(b, type, opts, r);
  if (!plan) return null;
  const { deck, channel, params, mirrored, w, h } = plan;
  const id = uid('m');
  const draft: PlacedModule = { id, type, x: 0, y: 0, rot: 0, params, deck, channel, mirrored };
  if (opts.x !== undefined && opts.y !== undefined && Number.isFinite(opts.x) && Number.isFinite(opts.y)) {
    // a drop lands exactly where the drag preview (dropLanding) shows it; round 12: when the body must grow it grows
    // where that adds the least faceplate (R10-3: "Add a part here" no longer adds a 132 mm wing for 9 mm)
    const at = dropLanding(b, r, w, h, opts.x, opts.y);
    if (!at) return null;
    return { build: { ...at.build, modules: [...at.build.modules, { ...draft, x: at.x, y: at.y }] }, id };
  }
  const local0 = localAdd(b, r, plan, { ...draft }, opts.near);
  // on a kept layout the local rule counts only when it moved nothing (no strips shifted over, no re-arrange)
  const local = keep && local0 && !keepsPlaces(b, local0) ? null : local0;
  if (opts.near) return local ? { build: local, id } : null;
  const placed = placeTidy(b, draft, local, keep);
  if (placed) return { build: placed.build, id, tidied: placed.tidied };
  return keep ? addKeeping(b, type, opts) : null;
}

/**
 * R5-1: an add that moves no part that is already there (a real unit, a hand-arranged board). The new part goes to
 * the free spot nearest to where it belongs (its own deck's column, beside its channel strips, near the other shared
 * parts; or `near`), then the body grows at the edge nearest to that place, as a drop there would; at the size limit
 * any free spot on the body is taken; else null (NO_ROOM_KEEP_MESSAGE). When the body grows at the left or back edge
 * every part keeps its place relative to the others (the whole board shifts by the same amount).
 */
function addKeeping(b: Build, type: string, opts: AddModuleOptions & { near?: { x: number; y: number } } = {}): { build: Build; id: string; smaller?: SmallerVersion } | null {
  const r = resolveBuild(b);
  const plan = planAdd(b, type, opts, r);
  if (!plan) return null;
  const { def, deck, channel, params, mirrored, w, h } = plan;
  const id = uid('m');
  const draft: PlacedModule = { id, type, x: 0, y: 0, rot: 0, params, deck, channel, mirrored };
  const put = (base: Build, x: number, y: number, v?: SmallerVersion): { build: Build; id: string; smaller?: SmallerVersion } =>
    ({ build: { ...base, modules: [...base.modules, { ...draft, x, y, ...(v ? { params: v.params } : {}) }] }, id, ...(v ? { smaller: v } : {}) });
  const smaller = (): SmallerVersion[] => smallerVersions(b, def, params, { deck, channel, mirrored });
  if (opts.x !== undefined && opts.y !== undefined && Number.isFinite(opts.x) && Number.isFinite(opts.y)) {
    const at = dropLanding(b, r, w, h, opts.x, opts.y);
    return at ? put(at.build, at.x, at.y) : null;
  }
  const { width, depth } = b.chassis;
  const all = r.modules.map((m) => m.bounds);
  const free = (x: number, y: number, gap: number): boolean => !all.some((o) => rectsOverlap({ x, y, w, h }, o, gap - 0.01));
  const inBody = (x: number, y: number): boolean => x >= EDGE_MARGIN - 0.01 && y >= EDGE_MARGIN - 0.01 && x + w <= width - EDGE_MARGIN + 0.01 && y + h <= depth - EDGE_MARGIN + 0.01;
  // where it belongs: the local rule's spot (it may lie outside the body: then the body grows towards it)
  let want: { x: number; y: number };
  if (opts.near) want = { x: opts.near.x - w / 2, y: opts.near.y - h / 2 };
  else if (def.scope === 'deck') want = deckSpot(r, type, deck ?? 1, w, h);
  else {
    const strips = r.modules.filter((m) => m.def.scope === 'channel').sort((a, c) => (a.placed.channel ?? 1) - (c.placed.channel ?? 1));
    const before = def.scope === 'channel' ? strips.filter((m) => (m.placed.channel ?? 1) <= (channel ?? 1)).pop() : undefined;
    const kin = r.modules.filter((m) => (def.scope === 'channel' ? m.def.scope === 'channel' : m.def.scope === 'global'));
    if (before) want = { x: before.bounds.x + before.bounds.w + MODULE_GAP, y: before.bounds.y + before.bounds.h - h };
    else if (kin.length) want = { x: kin.reduce((s, m) => s + m.bounds.x + m.bounds.w / 2, 0) / kin.length - w / 2, y: kin.reduce((s, m) => s + m.bounds.y + m.bounds.h / 2, 0) / kin.length - h / 2 };
    else want = { x: width / 2 - w / 2, y: depth / 2 - h / 2 };
  }
  want = { x: snap(want.x), y: snap(want.y) };
  // 1. that spot, or the free spot nearest to it, on the body as it is
  for (const gap of [MODULE_GAP, MODULE_GAP / 2]) if (inBody(want.x, want.y) && free(want.x, want.y, gap)) return put(b, want.x, want.y);
  const centreOf = { x: want.x + w / 2, y: want.y + h / 2 };
  const near = findFreeSpot(r, w, h, undefined, centreOf);
  const nearOk = inBody(near.x, near.y) && free(near.x, near.y, 0);
  if (nearOk && Math.hypot(near.x - want.x, near.y - want.y) <= KEEP_REACH) return put(b, near.x, near.y);
  // round 12 (R10-3): a smaller version of the part (the same controls in two rows, smaller keys...) in a free spot
  // near where it belongs, before the body of a real unit grows
  // where it belongs on the body as it is: the spot asked for, or (when that lies outside, a full deck column) the
  // middle of its own deck's parts
  const kinDeck = def.scope === 'deck' ? r.modules.filter((m) => m.def.scope === 'deck' && (m.placed.deck ?? 1) === (deck ?? 1) && m.face === 'top').map((m) => m.bounds) : [];
  const K = kinDeck.length ? kinDeck.reduce((a, o) => ({ x0: Math.min(a.x0, o.x), y0: Math.min(a.y0, o.y), x1: Math.max(a.x1, o.x + o.w), y1: Math.max(a.y1, o.y + o.h) }), { x0: Infinity, y0: Infinity, x1: -Infinity, y1: -Infinity }) : null;
  const home = inBody(want.x, want.y) || !K ? centreOf : { x: (K.x0 + K.x1) / 2, y: (K.y0 + K.y1) / 2 };
  for (const v of smaller()) {
    const at = { x: snap(home.x - v.w / 2), y: snap(home.y - v.h / 2) };
    const fits = (x: number, y: number, gap: number): boolean => x >= EDGE_MARGIN - 0.01 && y >= EDGE_MARGIN - 0.01 && x + v.w <= width - EDGE_MARGIN + 0.01
      && y + v.h <= depth - EDGE_MARGIN + 0.01 && !all.some((o) => rectsOverlap({ x, y, w: v.w, h: v.h }, o, gap - 0.01));
    if (fits(at.x, at.y, MODULE_GAP / 2)) return put(b, at.x, at.y, v);
    const s2 = findFreeSpot(r, v.w, v.h, undefined, home);
    if (fits(s2.x, s2.y, 0) && Math.hypot(s2.x - at.x, s2.y - at.y) <= KEEP_REACH) return put(b, s2.x, s2.y, v);
  }
  // 2. the body grows where it adds the least faceplate, the part staying next to where it belongs (place.dropLanding)
  const grown = dropLanding(b, r, w, h, home.x - w / 2, home.y - h / 2, EDGE_MARGIN, true);
  if (grown) return put(grown.build, grown.x, grown.y);
  // 3. the body is as large as it gets: any free spot on it still moves nothing
  return nearOk ? put(b, near.x, near.y) : null;
}

/** The older, local rule: own deck column, in order beside the channel strips, near the other shared parts. */
function localAdd(b: Build, r: ResolvedBuild, plan: AddPlan, draft: PlacedModule, nearPoint?: { x: number; y: number }): Build | null {
  const { def, deck, channel, w, h } = plan;
  const type = draft.type;
  let base = b;
  let spot: { x: number; y: number } | null = null;
  if (def.scope === 'deck') spot = deckSpot(r, type, deck ?? 1, w, h, nearPoint);
  else if (def.scope === 'channel' && !nearPoint) {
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
    const near = nearPoint ?? (kin.length
      ? { x: kin.reduce((s, m) => s + m.bounds.x + m.bounds.w / 2, 0) / kin.length, y: kin.reduce((s, m) => s + m.bounds.y + m.bounds.h / 2, 0) / kin.length }
      : undefined);
    spot = findFreeSpot(rr, w, h, undefined, near);
  }
  draft.x = snap(spot.x); draft.y = snap(spot.y);
  // grow the body if the new part landed outside it (parts at negative coordinates pull everything back in)
  const next = fitChassisRaw({ ...base, modules: [...base.modules, draft] }, false);
  if (!overLimits(next.chassis)) return next;
  // it would pass the largest body: re-arrange everything in wrapped rows, and refuse when even that does not fit
  return tryArrange({ ...b, modules: [...b.modules, draft] });
}

/**
 * Add several parts to one deck at once (a full-deck bundle) as one block. Parts the deck already has (one-per-deck
 * parts) are skipped. The parts are placed one after the other by the tidy rule; when the finished block still
 * needs clearly more faceplate than a full auto-arrange, the layout is tidied once at the end.
 */
export function addBundleToBuild(b: Build, parts: Array<{ type: string; params?: Params }>, deck: number): { build: Build; ids: string[]; tidied: boolean } | null {
  // all or nothing at the part limit: a bundle that would pass it adds nothing
  if (b.modules.length + bundleCount(b, parts, deck) > MAX_MODULES) return null;
  let cur = b; const ids: string[] = []; let tidied = false;
  // a layout arranged by hand keeps its shape: the new deck goes beside it as one block when there is room
  const block = addDeckBlock(b, parts, deck);
  if (block) { cur = block.build; ids.push(...block.ids); }
  for (const part of parts) {
    const def = getModuleDef(part.type);
    if (!def) continue;
    if (block && def.scope === 'deck') continue;
    if (def.unique && cur.modules.some((m) => m.type === part.type && (def.scope !== 'deck' || (m.deck ?? 1) === deck))) continue;
    const res = addModuleToBuild(cur, part.type, { deck: def.scope === 'deck' ? deck : undefined, params: part.params });
    if (!res) continue;
    cur = res.build; ids.push(res.id); tidied = tidied || !!res.tidied;
  }
  if (ids.length === 0) return null;
  if (!tidied && !block && !keepsLayout(b) && (cur.chassis.width > b.chassis.width || cur.chassis.depth > b.chassis.depth)) {
    const tidy = tryArrange(cur);
    if (tidy && cur.chassis.width * cur.chassis.depth > tidy.chassis.width * tidy.chassis.depth * 1.1) { cur = tidy; tidied = true; }
  }
  return { build: cur, ids, tidied };
}

/** how many parts a bundle would add to this deck (one-per-deck parts the deck already has are skipped) */
export function bundleCount(b: Build, parts: Array<{ type: string; params?: Params }>, deck: number): number {
  const seen = new Set<string>();
  let n = 0;
  for (const part of parts) {
    const def = getModuleDef(part.type);
    if (!def) continue;
    if (def.unique && (seen.has(part.type) || b.modules.some((m) => m.type === part.type && (def.scope !== 'deck' || (m.deck ?? 1) === deck)))) continue;
    seen.add(part.type); n += 1;
  }
  return n;
}

/** the parts a new deck starts with when the build has no deck to copy */
export const DEFAULT_DECK: Array<{ type: string; params?: Params }> = [{ type: 'jog' }, { type: 'transport' }, { type: 'tempo' }, { type: 'pads' }];

/** the deck numbers that have at least one part, lowest first */
export const decksIn = (b: Build): number[] => [...new Set(b.modules.filter((m) => scopeOf(m.type) === 'deck').map((m) => m.deck ?? 1))].sort((a, c) => a - c);
/** the channel numbers that have at least one channel-strip part, lowest first */
const channelsIn = (b: Build): number[] => [...new Set(b.modules.filter((m) => scopeOf(m.type) === 'channel').map((m) => m.channel ?? 1))].sort((a, c) => a - c);

export interface DeckCountResult {
  build: Build; decks: number[]; stripsAdded: number[]; stripsRemoved: number[];
  /** round 12: the decks are played on two jogs, each with a deck switch (decks 1/3 on the left, 2/4 on the right) */
  switched?: boolean;
}

/** round 12 (R10-5): how a build plays its decks. `jogs` = decks with parts of their own; each deck with a deck
 *  switch also runs a second deck (1/3, 2/4), so `decks` = jogs + switched sides (at most MAX_DECKS) */
export interface DeckSetup { decks: number; jogs: number; switched: boolean }
export function deckSetupOf(b: Build): DeckSetup {
  const jogs = decksIn(b);
  const sw = new Set(b.modules.filter((m) => m.type === 'deck-select').map((m) => m.deck ?? 1));
  const switchedSides = jogs.filter((d) => sw.has(d)).length;
  return { decks: Math.min(MAX_DECKS, jogs.length + switchedSides), jogs: jogs.length, switched: switchedSides > 0 };
}
/** 'switch': four decks on two jogs with a deck switch each (the default, how real four-deck controllers work);
 *  'separate': every deck gets its own jog, laid out side by side (null build change when they cannot fit) */
export type DeckLayout = 'switch' | 'separate';

/**
 * R7-2. The build with n decks. Removing keeps the lowest-numbered decks; when every deck had a channel strip of its
 * own, the strips of the removed decks go too. Adding copies the first deck (options included) to the next free
 * deck numbers and, when every deck has a strip, copies the first strip to the new decks' channels (up to
 * MAX_CHANNELS; otherwise the rule mix.channels-per-deck says what is missing). A layout that was exactly what
 * auto-arrange gives is arranged again (so 2 -> 4 -> 1 -> 2 comes back to the same layout, body and price); a layout
 * arranged by hand keeps its shape: new decks go beside it as a block, removed decks give their space back (the
 * body is trimmed to the parts).
 */
export function withDeckCount(b: Build, want: number, layout: DeckLayout = 'switch'): DeckCountResult {
  const n = Math.max(1, Math.min(MAX_DECKS, Math.round(want)));
  const setup = deckSetupOf(b);
  // round 12 (R10-5): four decks on two jogs with a deck switch each, or back from that
  const out = setup.switched || (n === 4 && layout === 'switch') ? switchedDeckCount(b, n, layout) : separateDeckCount(b, n);
  // S1 (CORE16-A): decks that mirrored (or matched) before still do: a deck switch is placed on deck 2 where deck 1's
  // sits, reflected, so the Left and right line never says the decks were moved by hand when nobody moved them
  const was = deckSymmetry(b);
  if (out.build !== b && was !== 'custom' && deckSymmetry(out.build) === 'custom') {
    const matched = matchDeckParts(out.build, 'deck-select', was);
    if (matched !== out.build && deckSymmetry(matched) !== 'custom') return { ...out, build: matched };
  }
  return out;
}

/** S1: the parts of `type` on even decks moved to where their odd deck's sits, reflected about the jogs (or copied) when that spot is free */
function matchDeckParts(b: Build, type: string, mode: 'mirrored' | 'same'): Build {
  const r = resolveBuild(b);
  const jogOf = (d: number): Rect | undefined => r.modules.find((m) => m.placed.type === 'jog' && (m.placed.deck ?? 1) === d)?.bounds;
  let next = b;
  for (const m of r.modules) {
    const d = m.placed.deck ?? 1;
    if (m.placed.type !== type || d % 2 !== 0) continue;
    const l = r.modules.find((x) => x.placed.type === type && (x.placed.deck ?? 1) === d - 1);
    const jl = jogOf(d - 1); const jr = jogOf(d);
    if (!l || !jl || !jr) continue;
    const dx = l.bounds.x + l.bounds.w / 2 - (jl.x + jl.w / 2);
    const cx = jr.x + jr.w / 2 + (mode === 'mirrored' ? -dx : dx);
    const bx = cx - m.bounds.w / 2; const by = jr.y + (l.bounds.y - jl.y);
    const box = { x: bx, y: by, w: m.bounds.w, h: m.bounds.h };
    if (bx < 0 || by < 0 || bx + box.w > b.chassis.width || by + box.h > b.chassis.depth) continue;
    if (r.modules.some((o) => o.placed.id !== m.placed.id && faceOf(o.placed) === 'top' && rectsOverlap(box, o.bounds))) continue;
    const x = m.placed.x + (bx - m.bounds.x); const y = m.placed.y + (by - m.bounds.y);
    next = { ...next, modules: next.modules.map((p) => (p.id === m.placed.id ? { ...p, x, y } : p)) };
  }
  return next;
}

/** the deck switches and the channel strips of the switched decks (3 and 4) come or go; the jogs stay two */
function switchedDeckCount(b: Build, n: number, layout: DeckLayout): DeckCountResult {
  const setup = deckSetupOf(b);
  const tidy = isTidy(b);
  const want = n === 4 && layout === 'switch';
  if (want && setup.switched && setup.jogs === 2 && setup.decks === 4) return { build: b, decks: [1, 2, 3, 4], stripsAdded: [], stripsRemoved: [], switched: true };
  const jogDecks = decksIn(b);
  const chans = channelsIn(b);
  // the strips of the switched decks go with the switches when every played deck had its own strip
  const played = Array.from({ length: setup.decks }, (_, i) => i + 1);
  const stripPerDeck = setup.switched && played.every((d) => chans.includes(d));
  let cur = b; const stripsRemoved: number[] = [];
  if (setup.switched) {
    const extra = new Set(played.filter((d) => !jogDecks.includes(d)));
    if (stripPerDeck) stripsRemoved.push(...[...extra].filter((c) => chans.includes(c)));
    const gone = new Set(stripsRemoved);
    cur = { ...cur, modules: cur.modules.filter((m) => m.type !== 'deck-select' && !(scopeOf(m.type) === 'channel' && gone.has(m.channel ?? 1))) };
    if (!want) {
      // back to plain decks: n jogs (each with its own deck), the body trimmed or re-tidied
      const out = separateDeckCount(tidy ? (tryArrange(cur) ?? fitChassisRaw(cur, true)) : fitChassisRaw(cur, true), n);
      return { ...out, stripsRemoved: [...stripsRemoved, ...out.stripsRemoved] };
    }
  }
  // two jogs first (four separate decks become two; one deck gets its partner)
  const two = separateDeckCount(cur, 2);
  cur = two.build;
  const chans2 = channelsIn(cur);
  const strips = decksIn(cur).every((d) => chans2.includes(d)) && chans2.length > 0;
  const stripSrc = chans2[0];
  const strip = strips ? cur.modules.filter((m) => scopeOf(m.type) === 'channel' && (m.channel ?? 1) === stripSrc).map((m) => ({ type: m.type, params: m.params })) : [];
  for (const d of decksIn(cur)) {
    if (cur.modules.some((m) => m.type === 'deck-select' && (m.deck ?? 1) === d)) continue;
    const res = addModuleToBuild(cur, 'deck-select', { deck: d });
    if (!res) return { build: b, decks: decksIn(b), stripsAdded: [], stripsRemoved: [] };
    cur = res.build;
  }
  const stripsAdded: number[] = [];
  for (const ch of [3, 4]) {
    if (!strip.length || channelsIn(cur).includes(ch)) continue;
    let added = false;
    for (const part of strip) { const r = addModuleToBuild(cur, part.type, { channel: ch, params: part.params }); if (r) { cur = r.build; added = true; } }
    if (added) stripsAdded.push(ch);
  }
  if (tidy && cur !== b) { try { cur = tryArrange(cur) ?? cur; } catch { /* keep the layout */ } }
  return { build: cur, decks: [1, 2, 3, 4], stripsAdded: [...two.stripsAdded, ...stripsAdded], stripsRemoved: [], switched: true };
}

/** R7-2: n decks, each with its own jog (see withDeckCount) */
function separateDeckCount(b: Build, n: number): DeckCountResult {
  const decks = decksIn(b);
  if (n === decks.length || (decks.length === 0 && n === 0)) return { build: b, decks, stripsAdded: [], stripsRemoved: [] };
  const tidy = isTidy(b);
  const chans = channelsIn(b);
  const stripPerDeck = chans.length > 0 && decks.length > 0 && decks.every((d) => chans.includes(d));
  if (n < decks.length) {
    const drop = new Set(decks.slice(n));
    const stripsRemoved = stripPerDeck ? chans.filter((c) => drop.has(c)) : [];
    const gone = new Set(stripsRemoved);
    const cut: Build = { ...b, modules: b.modules.filter((m) => {
      const scope = scopeOf(m.type);
      return !(scope === 'deck' && drop.has(m.deck ?? 1)) && !(scope === 'channel' && gone.has(m.channel ?? 1));
    }) };
    let out: Build | null = null;
    if (tidy) { try { out = tryArrange(cut); } catch { out = null; } }
    if (!out) out = fitChassisRaw(cut, true);
    return { build: out, decks: decks.slice(0, n), stripsAdded: [], stripsRemoved };
  }
  const src = decks[0];
  const copy = src === undefined ? DEFAULT_DECK : b.modules.filter((m) => scopeOf(m.type) === 'deck' && (m.deck ?? 1) === src).map((m) => ({ type: m.type, params: m.params }));
  const stripSrc = chans[0];
  const strip = stripPerDeck ? b.modules.filter((m) => scopeOf(m.type) === 'channel' && (m.channel ?? 1) === stripSrc).map((m) => ({ type: m.type, params: m.params })) : [];
  let cur = b; const now = [...decks]; const stripsAdded: number[] = [];
  let next = 1;
  for (let i = decks.length; i < n; i++) {
    while (now.includes(next)) next++;
    const res = addBundleToBuild(cur, copy.length ? copy : DEFAULT_DECK, next);
    if (!res) break;
    cur = res.build; now.push(next);
    if (strip.length > 0 && next <= MAX_CHANNELS && !chans.includes(next) && !stripsAdded.includes(next)) {
      let added = false;
      for (const part of strip) {
        const r = addModuleToBuild(cur, part.type, { channel: next, params: part.params });
        if (r) { cur = r.build; added = true; }
      }
      if (added) stripsAdded.push(next);
    }
  }
  if (tidy && cur !== b) { try { cur = tryArrange(cur) ?? cur; } catch { /* keep the block layout */ } }
  return { build: cur, decks: now.sort((a, c) => a - c), stripsAdded, stripsRemoved: [] };
}

/**
 * R4-20. A full deck for a build the user arranged by hand: the deck's parts are laid out as one tidy block and the
 * block is put beside what is there (a free area on the body first, then growing the body on the deck's own side,
 * then behind), so nothing the user placed moves apart from the shift a body growing to the left or back brings.
 * null (the caller falls back to the part-by-part rule, which may tidy everything) when the layout is still exactly
 * what auto-arrange gives, when the deck already has parts, or when the block fits nowhere inside the size limits.
 */
function addDeckBlock(b: Build, parts: Array<{ type: string; params?: Params }>, deck: number): { build: Build; ids: string[] } | null {
  const top = topOnly(b);
  const r = resolveBuild(top);
  if (r.modules.length === 0 || r.modules.some((m) => m.def.scope === 'deck' && deckOf(m) === deck)) return null;
  const tidy = tryArrange(top);
  if (!tidy || sameLayout(top, tidy)) return null;
  const drafts: PlacedModule[] = [];
  for (const part of parts) {
    const def = getModuleDef(part.type);
    if (!def || def.scope !== 'deck' || (def.unique && drafts.some((d) => d.type === part.type))) continue;
    const plan = planAdd(top, part.type, { deck, params: part.params }, r);
    if (plan) drafts.push({ id: uid('m'), type: part.type, x: 0, y: 0, rot: 0, params: plan.params, deck, channel: plan.channel, mirrored: plan.mirrored });
  }
  if (drafts.length < 2) return null;
  const laid = tryArrange({ ...top, chassis: { ...top.chassis, sections: undefined }, modules: drafts, engravings: [] });
  if (!laid) return null;
  const box = bbox(resolveBuild(laid).modules.map((m) => m.bounds));
  const whole = bbox(r.modules.map((m) => m.bounds));
  const left = deck % 2 === 1;
  const put = (x: number, y: number): Build => ({ ...top, modules: [...top.modules, ...laid.modules.map((m) => ({ ...m, x: snap(m.x - box.x + x), y: snap(m.y - box.y + y) }))] });
  const clean = (cand: Build): boolean => {
    if (overLimits(cand.chassis)) return false;
    const rects = resolveBuild(cand).modules.map((m) => m.bounds);
    const old = rects.slice(0, r.modules.length); const fresh = rects.slice(r.modules.length);
    return fresh.every((f) => f.x >= -0.01 && f.y >= -0.01 && f.x + f.w <= cand.chassis.width + 0.01 && f.y + f.h <= cand.chassis.depth + 0.01 && !old.some((o) => rectsOverlap(f, o)));
  };
  const frontY = snap(Math.max(EDGE_MARGIN, whole.y + whole.h - box.h));
  const cands: Array<() => Build> = [];
  // 1. a free area on the body as it is, on the deck's own side
  const free = findFreeSpot(r, box.w, box.h, undefined, { x: left ? 0 : top.chassis.width, y: whole.y + whole.h - box.h / 2 });
  if (free.x >= 0 && free.y >= 0 && free.x + box.w <= top.chassis.width + 0.01 && free.y + box.h <= top.chassis.depth + 0.01) cands.push(() => put(free.x, free.y));
  // 2. beside everything on its own side (odd decks left, even decks right), front edges in line
  const beside = (): Build => fitChassisRaw(put(snap(left ? whole.x - MODULE_GAP * 2 - box.w : whole.x + whole.w + MODULE_GAP * 2), frontY), false);
  // 3. in a row behind, on its own side
  const behind = (): Build => fitChassisRaw(put(snap(left ? whole.x : Math.max(whole.x, whole.x + whole.w - box.w)), snap(whole.y - MODULE_GAP * 2 - box.h)), false);
  const wide = whole.w + MODULE_GAP * 2 + box.w + EDGE_MARGIN * 2 > Math.max(WIDE_LIMIT, top.chassis.width);
  cands.push(...(wide ? [behind, beside] : [beside, behind]));
  for (const make of cands) {
    const cand = make();
    if (!clean(cand)) continue;
    return { build: withScaledSections(b, top === b ? cand : joinFaces(b, cand)), ids: drafts.map((d) => d.id) };
  }
  return null;
}

let estimateFor: Build | null = null;
let estimateCache = new Map<string, AddCost>();
/**
 * What tapping Add on this part would do to the estimate, for the catalog cards: `part` is the part alone, `body`
 * what a bigger body adds, `total` exactly how far the estimate moves, `grows` whether the body has to grow.
 * Memoised per build object, so every card can call it on every render. A part that cannot be added costs nothing.
 */
export function estimateAdd(build: Build, type: string, opts: Pick<AddModuleOptions, 'deck' | 'channel' | 'params' | 'mirrored'> = {}): AddCost {
  if (estimateFor !== build) { estimateFor = build; estimateCache = new Map(); }
  const key = `${type}|${opts.deck ?? ''}|${opts.channel ?? ''}|${opts.mirrored ?? ''}|${opts.params ? JSON.stringify(opts.params) : ''}`;
  let hit = estimateCache.get(key);
  if (!hit) {
    const res = addModuleToBuild(build, type, { deck: opts.deck, channel: opts.channel, params: opts.params, mirrored: opts.mirrored });
    hit = res ? addCost(build, res.build) : { part: 0, body: 0, total: 0, grows: false };
    estimateCache.set(key, hit);
  }
  return hit;
}
export { addCost, addCostNote, growText };
export type { AddCost };

/**
 * Where a w x h part dropped with its top-left at (x, y) lands: on the grid, on the faceplate, clear of every
 * other part. A taken spot snaps to the nearest free one when that is close by. null = no room here (a drop never
 * grows the body). The drag preview (ui/dragPart) and addModule both use this, so the outline is where it lands.
 */
export function dropSpot(r: ResolvedBuild, w: number, h: number, x: number, y: number, ignoreId?: string, lo = 0): { x: number; y: number; snapped: boolean } | null {
  const { width: W, depth: D } = r.build.chassis;
  if (w > W - 2 * lo + 0.01 || h > D - 2 * lo + 0.01) return null;
  const px = clampNum(snap(x), lo, Math.floor((W - w - lo) / GRID) * GRID);
  const py = clampNum(snap(y), lo, Math.floor((D - h - lo) / GRID) * GRID);
  const others = r.modules.filter((m) => m.placed.id !== ignoreId && faceOf(m.placed) === 'top').map((m) => m.bounds);
  if (!others.some((o) => rectsOverlap({ x: px, y: py, w, h }, o))) return { x: px, y: py, snapped: false };
  const centre = { x: clampNum(x + w / 2, 0, W), y: clampNum(y + h / 2, 0, D) };
  const spot = findFreeSpot(r, w, h, ignoreId, centre);
  const inside = spot.x >= 0 && spot.y >= 0 && spot.x + w <= W && spot.y + h <= D
    && !others.some((o) => rectsOverlap({ x: spot.x, y: spot.y, w, h }, o));
  const far = Math.hypot(spot.x + w / 2 - centre.x, spot.y + h / 2 - centre.y);
  return inside && far <= Math.max(w, h) / 2 + DROP_SNAP_REACH ? { x: spot.x, y: spot.y, snapped: true } : null;
}
/** how far (mm, beyond half the part) the landing spot may sit from the pointer before the drop is refused instead */
export const DROP_SNAP_REACH = 90;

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
  // a part on the front or rear wall is copied onto the same wall, in the nearest free stretch
  if (src.face !== 'top') return addModuleToBuild(b, p.type, { deck: p.deck, channel: p.channel, params, mirrored: p.mirrored, face: src.face, x: src.bounds.x + src.bounds.w * 1.5 + MODULE_GAP });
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
export function withChassis(b: Build, patch: Partial<Chassis>, origin?: Build | Chassis): Build {
  const next = withChassisTop(b, patch);
  if (next === b) return b;
  // faceplate panels scale with the body (from `origin`, the body as a slider scrub began, when given); wall parts stay on their wall
  return settleWalls(withScaledSections(b, next, origin));
}
function withChassisTop(b: Build, patch: Partial<Chassis>): Build {
  // the size controls and SIZE_LIMITS are one limit: no patch takes the body past it
  const limited = { ...patch };
  for (const key of ['width', 'depth', 'height'] as const) {
    const v = limited[key];
    if (typeof v === 'number') limited[key] = Number.isFinite(v) ? clampNum(v, SIZE_LIMITS[key][0], SIZE_LIMITS[key][1]) : b.chassis[key];
  }
  if (typeof limited.bevel === 'number') limited.bevel = Number.isFinite(limited.bevel) ? clampNum(limited.bevel, BEVEL_LIMITS[0], BEVEL_LIMITS[1]) : b.chassis.bevel;
  if (typeof limited.tilt === 'number') limited.tilt = Number.isFinite(limited.tilt) ? clampNum(limited.tilt, TILT_LIMITS[0], TILT_LIMITS[1]) : b.chassis.tilt;
  // a tilt lifts the rear edge: whatever the patch changes (tilt, depth, height, feet, raised rear), the rear edge stays under the overall limit
  const tiltRoom = maxTilt({ ...b.chassis, ...limited });
  if (({ ...b.chassis, ...limited }).tilt > tiltRoom) limited.tilt = tiltRoom;
  patch = limited;
  if (patchIsNoop(b.chassis, patch)) return b;
  const chassis = { ...b.chassis, ...patch };
  const dw = chassis.width - b.chassis.width; const dd = chassis.depth - b.chassis.depth;
  if ((dw === 0 && dd === 0) || b.modules.length === 0) return { ...b, chassis };
  const r = resolveBuild(topOnly(b));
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
    modules: b.modules.map((m) => (faceOf(m) === 'top' ? { ...m, x: m.x + sx, y: m.y + sy } : sx ? { ...m, x: m.x + sx } : m)),
    engravings: b.engravings.map((e) => (onTopSurface(e) ? { ...e, x: e.x + sx, y: e.y + sy } : e)),
  };
}

/**
 * Where a part ends up when it is moved to (x, y): on the faceplate the 2 mm grid as always; on the front or rear
 * wall inside that wall (x from the body's left edge, y down from the wall's top edge), half-millimetre steps.
 */
export function moveTarget(b: Build, m: PlacedModule, x: number, y: number): { x: number; y: number } {
  const face = faceOf(m);
  if (face === 'top') return { x: snap(x), y: snap(y) };
  const def = getModuleDef(m.type);
  const half = (v: number): number => Math.round(v * 2) / 2;
  if (!def) return { x: half(x), y: half(y) };
  const wall = wallSize(b.chassis, face);
  const size = resolveModule(m, def, b).bounds;
  return {
    x: half(clampNum(x, wall.x0, Math.max(wall.x0, wall.x0 + wall.width - size.w))),
    y: half(clampNum(y, wall.y0, Math.max(wall.y0, wall.y0 + wall.height - size.h))),
  };
}

/**
 * Move a part to another face. `reason` says why nothing changed: 'same' (already there, or no such part),
 * 'not-allowed' (its ModuleDef `faces` does not list the face), 'no-room' (the wall is too low or full, or the
 * faceplate cannot take it inside the size limits). The part lands in free space on the new face, as near as
 * possible to where it was along the width; on a wall its rotation is set to 0.
 */
export function setModuleFaceInBuild(b: Build, id: string, face: ModuleFace): { build: Build; reason?: 'same' | 'not-allowed' | 'no-room' } {
  const cur = b.modules.find((m) => m.id === id);
  const def = cur ? getModuleDef(cur.type) : undefined;
  if (!cur || !def || faceOf(cur) === face) return { build: b, reason: 'same' };
  if (!faceAllowed(def, face)) return { build: b, reason: 'not-allowed' };
  const size = resolveModule({ ...cur, rot: face === 'top' ? cur.rot : 0 }, def, b).bounds;
  const centreX = cur.x + size.w / 2;
  if (face !== 'top') {
    const spot = wallSpot(b, face, size.w, size.h, centreX, id);
    if (!spot) return { build: b, reason: 'no-room' };
    return { build: { ...b, modules: b.modules.map((m) => (m.id === id ? { ...m, rot: 0, face, x: spot.x, y: spot.y } : m)) } };
  }
  const rest = topOnly({ ...b, modules: b.modules.filter((m) => m.id !== id) });
  const spot = findFreeSpot(resolveBuild(rest), size.w, size.h, undefined, { x: centreX, y: faceOf(cur) === 'front' ? b.chassis.depth : 0 });
  const moved: PlacedModule = { ...cur, x: snap(spot.x), y: snap(spot.y) };
  delete moved.face;
  const placed = fitChassisRaw({ ...b, modules: b.modules.map((m) => (m.id === id ? moved : m)) }, false);
  return overLimits(placed.chassis) ? { build: b, reason: 'no-room' } : { build: placed };
}

/** the faceplate panels of a build replaced by `sections`, cleaned the way sanitize does; the same build when nothing changes */
export function withSections(b: Build, sections: ChassisSection[]): Build {
  const clean = cleanSections(sections, b.chassis).sections;
  if (JSON.stringify(clean) === JSON.stringify(b.chassis.sections ?? [])) return b;
  return { ...b, chassis: { ...b.chassis, sections: clean } };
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
    case 'moveModule': return patchModuleIn(b, fix.moduleId, (m) => { const at = moveTarget(b, m, fix.x, fix.y); return m.x === at.x && m.y === at.y ? m : { ...m, ...at }; });
    case 'setParam': return patchModuleIn(b, fix.moduleId, (m) => (m.params[fix.key] === fix.value ? m : { ...m, params: { ...m.params, [fix.key]: fix.value } }));
    case 'setSystem': return patchIsNoop(b.system, fix.patch) ? b : { ...b, system: { ...b.system, ...fix.patch } };
    case 'setChassis': return withChassis(b, fix.patch);
    case 'autoArrange': { const n = autoArrange(b); return sameLayout(b, n) ? b : n; }
    case 'fitChassis': { const n = fitChassis(b, true); return sameLayout(b, n) ? b : n; }
    case 'assign': {
      const patch = { ...(fix.deck !== undefined ? { deck: fix.deck } : {}), ...(fix.channel !== undefined ? { channel: fix.channel } : {}) };
      const cur = b.modules.find((m) => m.id === fix.moduleId);
      if (!cur || patchIsNoop(cur, patch)) return b;
      const plain = patchModuleIn(b, fix.moduleId, (m) => ({ ...m, ...patch }));
      const def = getModuleDef(cur.type);
      if (!def || def.scope !== 'deck' || fix.deck === undefined) return plain;
      // a part that changes deck also moves into that deck's area, where addModule would have put it
      const rest = { ...b, modules: b.modules.filter((m) => m.id !== cur.id) };
      const moved: PlacedModule = { ...cur, ...patch };
      const { w, h } = resolveModule(moved, def, rest).bounds;
      if (faceOf(cur) !== 'top') return plain;
      const spot = deckSpot(resolveBuild(topOnly(rest)), cur.type, fix.deck, w, h);
      const placed = fitChassisRaw({ ...b, modules: b.modules.map((m) => (m.id === cur.id ? { ...moved, x: snap(spot.x), y: snap(spot.y) } : m)) }, false);
      return overLimits(placed.chassis) ? plain : placed;
    }
    case 'updateEngraving': {
      const cur = b.engravings.find((e) => e.id === fix.engravingId);
      if (!cur || patchIsNoop(cur, fix.patch)) return b;
      return patchEngraving(b, fix.engravingId, fix.patch);
    }
    default: return b;
  }
}

interface Tally {
  errors: number; total: number;
  /** every error and warning by id: true when it is about the layout (fit, ergonomics), which a fix can cause */
  problems: Map<string, boolean>;
  /** errors and errors + warnings among the layout problems only */
  layoutErrors: number; layoutTotal: number;
}
const tally = (b: Build): Tally => {
  // a body past the size limits is never an acceptable result
  if (overLimits(b.chassis)) return { errors: Infinity, total: Infinity, problems: new Map(), layoutErrors: Infinity, layoutTotal: Infinity };
  const v = validate(resolveBuild(b), { vet: false });
  const problems = new Map<string, boolean>();
  let layoutErrors = 0; let layoutTotal = 0;
  for (const i of v.issues) {
    if (i.severity === 'info') continue;
    const layout = i.category === 'fit' || i.category === 'ergonomics';
    problems.set(i.id, layout);
    if (layout) { layoutTotal += 1; if (i.severity === 'error') layoutErrors += 1; }
  }
  return { errors: v.errors, total: v.errors + v.warnings, problems, layoutErrors, layoutTotal };
};

/**
 * Is the build after a fix no worse than before? By count, as always: no more errors, no more errors plus warnings.
 * And, for a fix that ADDS something (a part, a socket), by the SET of problems: when the fix removed a problem
 * that was there and every problem that is new is about something missing (never about the layout), it is accepted
 * even when the count went up. Such a "new" problem was already true: a deck with no jog and no tempo fader shows
 * one merged warning, and adding the jog leaves the tempo warning standing on its own beside whatever else the
 * jog's deck now has to answer for. Layout problems (overlap, off the body, crowding) are never let through.
 */
function noWorse(before: Tally, after: Tally, adds: boolean): boolean {
  if (after.errors <= before.errors && after.total <= before.total) return true;
  if (!adds || !Number.isFinite(after.total) || !Number.isFinite(before.total)) return false;
  if (after.layoutErrors > before.layoutErrors || after.layoutTotal > before.layoutTotal) return false;
  let removed = false;
  for (const id of before.problems.keys()) if (!after.problems.has(id)) { removed = true; break; }
  if (!removed) return false;
  for (const [id, layout] of after.problems) if (layout && !before.problems.has(id)) return false;
  return true;
}

/**
 * A one-tap fix that never leaves the build worse. The plain fix is tried on a copy; when it adds errors, or errors
 * plus warnings (a bigger platter now overlapping its neighbours, a new part hanging off the edge), the layout is
 * repaired in the same step: grow the body, trim it, or re-flow everything with the arranger (wrapped rows
 * included), whichever ends best. When nothing ends "no worse", the fix is refused: the build comes back unchanged
 * and `refused` is true, so the UI can say "That fix would not help here".
 */
export function applyFixChecked(b: Build, fix: Fix): { build: Build; refused: boolean } {
  const adds = fix.kind === 'addModule';
  // a full build takes no more parts: the fix is refused (and so not offered)
  if (adds && isFull(b) && getModuleDef(fix.type)) return { build: b, refused: true };
  // a fix that adds a part never trims the body: the user did not ask for a smaller unit
  const keep = (n: Build): Build => (adds ? keepBodySize(b, n) : n);
  const raw = keep(applyFixToBuild(b, fix));
  if (raw === b) return { build: b, refused: false };
  const before = tally(b);
  const surfaces = adds || fix.kind === 'setSystem';
  const ok = (t: Tally): boolean => noWorse(before, t, surfaces);
  if (ok(tally(raw))) return { build: raw, refused: false };
  const repairs: Array<() => Build | null> = [() => fitChassisRaw(raw, false), ...(adds ? [] : [() => fitChassisRaw(raw, true)]), () => tryArrange(raw), () => tryArrange(fitChassisRaw(raw, false))];
  for (const repair of repairs) {
    let cand: Build | null;
    try { cand = repair(); } catch { continue; }
    if (cand) cand = keep(cand);
    if (!cand || sameLayout(cand, raw)) continue;
    if (ok(tally(cand))) return { build: cand, refused: false };
  }
  return { build: b, refused: true };
}

/** `next` with a body at least as wide and deep as `before`'s (the layout keeps its place between the edges) */
function keepBodySize(before: Build, next: Build): Build {
  if (next === before) return next;
  const width = Math.max(next.chassis.width, before.chassis.width); const depth = Math.max(next.chassis.depth, before.chassis.depth);
  if (width === next.chassis.width && depth === next.chassis.depth) return next;
  // the panels are scaled from the body before the fix, so a trim that is taken back leaves them as they were
  const grown = withChassis({ ...next, chassis: { ...next.chassis, sections: before.chassis.sections } }, { width, depth }, before.chassis);
  return grown;
}

/** applyFixChecked without the flag: the fixed build, or the same build object when the fix does nothing or would not help */
export function applyFixSafely(b: Build, fix: Fix): Build {
  return applyFixChecked(b, fix).build;
}

// the rules only offer fixes that would be applied: a fix this function refuses is taken off its issue
setFixVetter((build, fix) => !applyFixChecked(build, fix).refused);

/** relative luminance 0..1 of a css hex colour (0.5 when it cannot be read) */
function luminance(hex: string): number {
  const m = /^#?([0-9a-f]{3}|[0-9a-f]{6})$/i.exec(hex.trim());
  if (!m) return 0.5;
  const h = m[1].length === 3 ? [...m[1]].map((c) => c + c).join('') : m[1];
  const [r, g, bl] = [0, 2, 4].map((i) => parseInt(h.slice(i, i + 2), 16) / 255);
  return 0.2126 * r + 0.7152 * g + 0.0722 * bl;
}

/** the text a new, still empty engraving keeps room for: a 12-letter name in capitals */
const NAME_ROOM = 'MMMMMMMMMMMM';

/**
 * Footprint of an engraving, mm, in the frame of ITS OWN surface (the faceplate for a 'top' engraving, the wall, side
 * or part face otherwise): the same formula the rules use (`engravingRect`), so "free space" here means "no
 * hidden-under warning" there. An empty or short text keeps room for a 12-letter name.
 */
export function engravingFootprint(e: Pick<Engraving, 'x' | 'y' | 'size' | 'text' | 'letterSpacing'> & Partial<Pick<Engraving, 'font' | 'rot' | 'art' | 'artAspect'>>): Rect {
  // round 12 (R6-2): a logo is its height by its picture's width (`artAspect`), never the box of its stand-in name
  if (e.art) return engravingBox(e);
  const real = engravingRect(e);
  const room = engravingRect({ ...e, text: NAME_ROOM });
  return real.w >= room.w ? real : room;
}

const overlapArea = (a: Rect, b: Rect): number =>
  Math.max(0, Math.min(a.x + a.w, b.x + b.w) - Math.max(a.x, b.x)) * Math.max(0, Math.min(a.y + a.h, b.y + b.h) - Math.max(a.y, b.y));

/**
 * A new engraving: empty text, readable size, a colour that stands out on this faceplate, placed in free space.
 * When nothing is free at the default size, smaller sizes are tried; when nothing is free at all, it goes where it
 * covers the least of the parts and the other engravings.
 */
export function newEngraving(b: Build, partial: Partial<Engraving> = {}): Engraving {
  const dark = luminance(b.chassis.faceColor) < 0.45;
  const e: Engraving = {
    id: uid('e'), text: '', x: b.chassis.width / 2, y: 14, size: 10, rot: 0, font: 'sans', style: 'inlay',
    color: dark ? '#f2f2f5' : '#17171a', letterSpacing: 0.12, ...partial,
  };
  const surface = surfaceOf(e);
  if (surface !== 'top') {
    // a wall, a side or a part face: where the person pointed (or the middle), with text that fits that surface
    const info = surfaceInfo(b, surface);
    if (info) {
      const [lo, hi] = engravingLimits(b, surface);
      const at = clampToSurface(info, partial.x ?? info.w / 2, partial.y ?? info.h / 2);
      const onBody = info.kind === 'wall' || info.kind === 'side';
      // round 12: on a wheel the ink stands out on the wheel's own top (a silver top takes dark ink, a record light)
      const darkHere = onBody ? luminance(b.chassis.color) < 0.45 : info.kind === 'part' && info.round ? wheelTopDark(b, info.part) : dark;
      const made: Engraving = { ...e, surface, x: at.x, y: at.y, size: clampNum(partial.size ?? Math.min(10, hi), lo, hi), color: partial.color ?? (darkHere ? '#f2f2f5' : '#17171a') };
      // round 11: never on the sockets, a wall part or a control: the nearest clear spot to where it was asked for
      return { ...made, ...clearSpotFor(b, made) };
    }
    delete e.surface; // that surface is not there (a part that is gone or too small): the top panel instead
    if (partial.x !== undefined && partial.y !== undefined) { const { surface: _s, x: _x, y: _y, ...rest } = partial; return newEngraving(b, { ...rest, id: e.id }); }
  } else if (e.surface !== undefined && partial.surface === undefined) delete e.surface;
  if (partial.x !== undefined && partial.y !== undefined) return e;
  const { width, depth } = b.chassis;
  const taken = [...resolveBuild(topOnly(b)).modules.map((m) => m.bounds), ...b.engravings.filter(onTopSurface).map((x) => engravingFootprint(x))];
  const cx = width / 2;
  const sizes = partial.size !== undefined ? [e.size] : [10, 9, 8, 7, 6, 5];
  let least: { x: number; y: number; size: number; area: number } | null = null;
  for (const size of sizes) {
    const box = engravingFootprint({ ...e, size });
    // the whole text stays on the faceplate, a margin away from the edge
    const x0 = ENGRAVING_MARGIN + box.w / 2; const x1 = width - ENGRAVING_MARGIN - box.w / 2;
    const y0 = ENGRAVING_MARGIN + box.h / 2; const y1 = depth - ENGRAVING_MARGIN - box.h / 2;
    if (x1 < x0 - 0.01 || y1 < y0 - 0.01) continue;
    for (const pad of [2, 0.5]) {
      // back edge first (where a name plate usually goes), then toward the front; the middle of each row first
      for (let y = Math.ceil(y0); y <= y1 + 0.01; y += 2) {
        for (let off = 0; cx - off >= x0 - 0.01 || cx + off <= x1 + 0.01; off += 4) {
          for (const x of off === 0 ? [cx] : [cx - off, cx + off]) {
            if (x < x0 - 0.01 || x > x1 + 0.01) continue;
            const rect = { x: Math.round(x) - box.w / 2, y: Math.round(y) - box.h / 2, w: box.w, h: box.h };
            if (rect.x < ENGRAVING_MARGIN - 1 || rect.x + rect.w > width - ENGRAVING_MARGIN + 1) continue;
            if (!taken.some((t) => rectsOverlap(rect, t, pad))) return { ...e, size, x: Math.round(x), y: Math.round(y) };
            if (pad === 2 && size === sizes[sizes.length - 1]) {
              const area = taken.reduce((sum, t) => sum + overlapArea(rect, t), 0);
              if (!least || area < least.area - 0.01) least = { x: Math.round(x), y: Math.round(y), size, area };
            }
          }
        }
      }
    }
  }
  // no free space at all: where it covers the least
  if (least) return { ...e, size: least.size, x: least.x, y: least.y };
  return { ...e, x: cx, y: clampNum(14, ENGRAVING_MARGIN, Math.max(ENGRAVING_MARGIN, depth - ENGRAVING_MARGIN)) };
}

/**
 * True when the top of a round part (a jog or platter face) is dark, as three/Surfaces.tsx `surfaceBase` draws it: a
 * coloured platter by its colour, a record, glass or a textured top dark, a metal touch top silver (light).
 */
function wheelTopDark(b: Build, partId: string | undefined): boolean {
  const m = b.modules.find((x) => x.id === partId);
  if (!m) return true;
  const pc = m.params?.platterColor;
  if (typeof pc === 'string' && /^#[0-9a-f]{3,6}$/i.test(pc)) return luminance(pc) < 0.45;
  const top = m.params?.top;
  return m.type === 'platter' || m.params?.motorized === true || top === 'vinyl' || top === 'glass' || top === 'textured';
}

/** shown when an engraving is sent to a surface that cannot take one */
export const NO_SURFACE_MESSAGE = 'Too small to engrave';

/**
 * An engraving put on another surface of this build: centred there (or at `at`, clamped onto the surface) with its
 * text size inside that surface's limits. On the top panel without `at` it lands in free space. null when the surface
 * does not exist or cannot be engraved (a small part, a part that is gone).
 */
export function placeOnSurface(b: Build, e: Engraving, surface: EngravingSurface, at?: { x: number; y: number }): Engraving | null {
  const target = surfaceOf({ surface });
  const info = surfaceInfo(b, target);
  if (!info) return null;
  const { surface: _was, ...bare } = e;
  if (target === 'top') {
    if (at) return { ...bare, x: Math.round(at.x * 100) / 100, y: Math.round(at.y * 100) / 100 };
    const { x: _x, y: _y, ...rest } = bare;
    return newEngraving({ ...b, engravings: b.engravings.filter((o) => o.id !== e.id) }, rest);
  }
  const [lo, hi] = engravingLimits(b, target);
  const p = clampToSurface(info, at?.x ?? info.w / 2, at?.y ?? info.h / 2);
  const placed: Engraving = { ...bare, surface: target, x: p.x, y: p.y, size: clampNum(e.size, lo, hi) };
  // round 11: never on the sockets, a wall part or a control: the nearest clear spot to where it was asked for
  return { ...placed, ...clearSpotFor(b, placed) };
}

/**
 * Round 11: where an engraving on a wall, a side or a part face lands so it sits on no socket, wall part, control or
 * centre display, nor on another engraving: the nearest clear spot to where it is (`clearSpotOn`, core/spots), at its
 * own size or, when nothing is clear, a smaller one down to the surface's smallest text. When nothing is clear at
 * any size it stays where it is (the build check then says so, with a fix). An empty text keeps room for a name.
 */
export function clearSpotFor(b: Build, e: Engraving): Pick<Engraving, 'x' | 'y' | 'size'> {
  const surface = surfaceOf(e);
  const lo = engravingLimits(b, surface)[0];
  for (const scale of [1, 0.8, 0.65, 0.5]) {
    const size = scale === 1 ? e.size : Math.round(e.size * scale * 10) / 10;
    if (scale < 1 && size < lo) break;
    const box = e.art || e.text.trim() ? engravingBox({ ...e, size }) : engravingFootprint({ ...e, size });
    const spot = clearSpotOn(b, surface, box.w, box.h, { x: e.x, y: e.y }, { except: e.id });
    if (spot) return { x: spot.x, y: spot.y, size };
  }
  return { x: e.x, y: e.y, size: e.size };
}

/**
 * One engraving changed. On a wall, a side or a part its centre stays on the surface and its size inside that
 * surface's limits; a patch that names another `surface` moves it there (to `x`, `y` when the patch has both,
 * otherwise the middle). The same build when nothing changes.
 */
export function patchEngraving(b: Build, id: string, patch: Partial<Engraving>): Build {
  const cur = b.engravings.find((e) => e.id === id);
  if (!cur || patchIsNoop(cur, patch)) return b;
  let next: Engraving = { ...cur, ...patch };
  if ('surface' in patch && !sameSurface(surfaceOf(cur), surfaceOf(next))) {
    const moved = placeOnSurface(b, { ...next, surface: cur.surface }, surfaceOf(next), patch.x !== undefined && patch.y !== undefined ? { x: patch.x, y: patch.y } : undefined);
    if (!moved) return b;
    next = moved;
  } else {
    if ('surface' in patch) next.surface = cur.surface;
    if (next.surface === undefined) delete next.surface;
    const surface = surfaceOf(next);
    const info = surface === 'top' ? null : surfaceInfo(b, surface);
    if (info) {
      const at = clampToSurface(info, next.x, next.y);
      const [lo, hi] = engravingLimits(b, surface);
      next = { ...next, x: at.x, y: at.y, size: clampNum(next.size, lo, hi) };
    }
  }
  if (patchIsNoop(cur, next) && Object.keys(next).length === Object.keys(cur).length) return b;
  return { ...b, engravings: b.engravings.map((e) => (e.id === id ? next : e)) };
}

/**
 * The engravings of parts that `after` no longer has, moved to the top panel at the spot the part's face was in
 * `before` (round 8: deleting a part asks nothing). `moved` counts them and `from` names the parts.
 */
export function engravingsToTop(before: Build, after: Build): { build: Build; moved: number; from: string[] } {
  const here = new Set(after.modules.map((m) => m.id));
  const from: string[] = [];
  let moved = 0;
  const engravings = after.engravings.map((e) => {
    const s = surfaceOf(e);
    if (typeof s !== 'object' || here.has(s.part)) return e;
    moved += 1;
    const info = surfaceInfo(before, s);
    const part = before.modules.find((m) => m.id === s.part);
    const name = partName(getModuleDef(part?.type ?? '')?.name ?? 'part', true);
    if (!from.includes(name)) from.push(name);
    const { surface: _gone, ...rest } = e;
    const x = info ? (info.x0 ?? 0) + e.x : after.chassis.width / 2;
    const y = info ? (info.y0 ?? 0) + e.y : after.chassis.depth / 2;
    return { ...rest, x: Math.round(clampNum(x, 0, after.chassis.width) * 100) / 100, y: Math.round(clampNum(y, 0, after.chassis.depth) * 100) / 100 };
  });
  return moved ? { build: { ...after, engravings }, moved, from } : { build: after, moved: 0, from };
}

/** "Moved 1 engraving from Jog wheel to the top panel." */
export function engravingsMovedMessage(moved: number, from: string[]): string {
  if (!moved) return '';
  const what = moved === 1 ? '1 engraving' : `${moved} engravings`;
  return `Moved ${what} from ${from.length === 1 ? partName(from[0]) : 'the removed parts'} to the top panel.`;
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

/**
 * The report of a finished drag: when the only difference between two builds is where parts sit, the name of the
 * moved part (or "3 parts") and its new place. null when anything else changed (a slider scrub, a colour).
 */
export function dragReport(before: Build, after: Build): (LayoutReport & { drag: true; moved: string }) | null {
  if (before.modules.length !== after.modules.length) return null;
  // PINS14: the pin a drag writes is not a change of its own
  const strip = (b: Build): string => JSON.stringify({ ...b, pins: undefined, modules: b.modules.map((m) => ({ ...m, x: 0, y: 0 })) });
  const moved = after.modules.filter((m, i) => before.modules[i].id === m.id && (before.modules[i].x !== m.x || before.modules[i].y !== m.y));
  if (moved.length === 0 || strip(before) !== strip(after)) return null;
  const one = moved[0];
  const name = moved.length > 1 ? `${moved.length} parts` : partName(getModuleDef(one.type)?.name ?? 'part');
  const face = faceOf(one);
  const where = moved.length > 1 ? ''
    : face === 'top' ? ` to ${Math.round(one.x)} mm from the left, ${Math.round(one.y)} mm from the back`
      : ` to ${Math.round(one.x)} mm from the left on the ${face === 'front' ? 'front' : 'back'}`;
  return { ...layoutReport(before, after), drag: true, moved: name, message: `Moved ${name}${where}` };
}

/** after any change: engravings of parts that are gone go to the top panel, every other one stays on its surface */
/** commit's step "engravings" (core/links SETTLE_STEPS): the engravings of a part that is gone go to the top panel */
export function keepEngravings(before: Build, made: Build): Build {
  if (!made.engravings.some((e) => !onTopSurface(e))) return made;
  return settleEngravings(engravingsToTop(before, made).build);
}

/** the ids of a real unit's own parts, per `inspiredBy` object (the parts the build had when it was first seen) */
const ownParts = new WeakMap<object, Set<string>>();
/**
 * R4-14: when fewer than a third of the unit's own parts remain, `inspiredBy` is cleared (the layout then counts as
 * placed by hand, `handArranged`) and the message says so. Own parts are the parts the build had when this store
 * first saw its `inspiredBy` (a load, a start from the library, a reload). null when nothing changes.
 */
export function styleLeft(before: Build, after: Build): { build: Build; message: string } | null {
  const ref = after.inspiredBy;
  if (!ref || before.inspiredBy !== ref) return null;
  let own = ownParts.get(ref);
  if (!own) { own = new Set(before.modules.map((m) => m.id)); ownParts.set(ref, own); }
  if (own.size === 0) return null;
  const left = after.modules.filter((m) => own!.has(m.id)).length;
  if (left * 3 >= own.size) return null;
  const next: Build = { ...after, handArranged: true };
  delete next.inspiredBy;
  return { build: next, message: `No longer in the style of the ${ref.brand} ${ref.model}: fewer than a third of its parts are left` };
}

/**
 * R7-4: a part edit that only fits a bigger body (the body is pinned, or a real unit's): the toast's action. Its tap
 * is the yes: `setParamMakingRoom(offerGrow.ids, offerGrow.key, offerGrow.value, false, { grow: true })`.
 * `label` "Body grows 52 mm wider", `price` "+$30 est." (absent when the estimate does not move).
 */
export interface OfferGrow {
  ids: string[]; key: string; value: ParamValue; label: string; price?: string;
  /** FIX16: the offer is for an add (ids empty): the tap is `addModule(add.type, { ...add.opts, grow: true })` */
  add?: { type: string; opts: AddModuleOptions };
  /**
   * CORE16-A: any other action (a deck or channel count, a guide tile that adds several parts, a bundle, a duplicate,
   * a fix): the tap is `growAsOffered()`, which runs it again with the yes. ids empty, no `add`.
   */
  again?: true;
}

/** R7-11: a settle the clamp's probe already ran, for commit to reuse (same build, same change) */
interface Presettled { from: Build; made0: Build; res: { next: Build; made: Build; e: Edit; report: SettleReport; bad: SettleReport['left'] } }

/** R7-12: how a clamped number is named in the toast ("Jog wheel width", "235 mm") */
interface NumberLabel { name: string; unit?: string; show?: (v: number) => string; /** C1-3: the field as the committed build has it */ read?: (b: Build) => unknown }
const lowerFirst = (s: string): string => s.charAt(0).toLowerCase() + s.slice(1);
/** the toast's name and unit for a part's option ("Jog wheel width", mm) */
function paramLabel(type: string, key: string): NumberLabel {
  const def = getModuleDef(type);
  const pd = def?.params.find((p) => p.key === key);
  return { name: `${partName(def?.name ?? 'part', true)} ${(pd?.label ?? key).toLowerCase()}`, unit: pd?.unit };
}
/** the toast's name and unit for a body field */
function chassisLabel(k: string, depth: number): NumberLabel {
  const names: Record<string, string> = { width: 'Width', depth: 'Depth', height: 'Height', corner: 'Corner radius', tilt: 'Tilt', rearRise: 'Band height', feetHeight: 'Feet height', bevel: 'Bevel' };
  const read = (b: Build): unknown => (b.chassis as unknown as Record<string, unknown>)[k];
  if (k === 'rearRiseDepth') return { name: 'Band edge', show: (v) => `${Math.round(v * depth)} mm from the back`, read };
  if (k === 'tilt') return { name: 'Tilt', show: (v) => `${Math.round(v * 10) / 10}°`, read };
  return { name: names[k] ?? k, unit: 'mm', read };
}

/** PINS14: the Edit of a chassis patch: 'size' for width / depth, 'band', 'height', 'tilt', else 'chassis'; field = its keys */
export function chassisEdit(patch: Partial<Chassis>): Edit {
  const keys = Object.keys(patch);
  const kind: Edit['kind'] = keys.some((k) => k === 'width' || k === 'depth') ? 'size'
    : keys.some((k) => k.startsWith('rearRise')) ? 'band'
    : keys.includes('height') ? 'height'
    : keys.includes('tilt') ? 'tilt' : 'chassis';
  return { kind, field: keys.join(',') };
}

/** PINS14: a build as JSON without its pins (a slider out and back, or a batch that changed nothing else, is no change) */
const withoutPinsJson = (b: Build): string => (b.pins ? JSON.stringify({ ...b, pins: undefined }) : JSON.stringify(b));
/** FIX14: a gesture that ends where it started leaves no pins or overrides of its own */
const withoutMarksJson = (b: Build): string => (b.pins || b.overrides ? JSON.stringify({ ...b, pins: undefined, overrides: undefined }) : JSON.stringify(b));

/**
 * FIX14 (P5): the frames of one control during a scrub: edits whose frames set an absolute value (a body slider,
 * the band, a part's option, a drag, the panels). Each such frame is made from the build the scrub of that control
 * began with. Engraving, look and unnamed edits (a frame may patch only some fields) build on the last frame.
 */
const REBASED: ReadonlySet<Edit['kind']> = new Set(['size', 'band', 'height', 'tilt', 'chassis', 'move', 'param', 'sections']);
function frameSig(edit: Edit | undefined): string | null {
  if (!edit || !REBASED.has(edit.kind) || (edit.kind === 'chassis' && !edit.field)) return null;
  return JSON.stringify([edit.kind, edit.ids ?? [], edit.field ?? '']);
}

/** CORE16-A: edits that may change a body's size the person chose: a body edit (width, depth, a body fix, Fit body) and a load */
/** C1-2: which control an edit came from (kind, parts, field) */
const ctlOf = (e: Edit | undefined): string => JSON.stringify([e?.kind ?? 'other', e?.ids ?? [], e?.field ?? '']);
const bodyFree = (e: Edit): boolean => e.kind === 'size' || e.kind === 'load' || e.field === 'fit-body';
const sizeMoved = (a: Build, b: Build): boolean => Math.abs(a.chassis.width - b.chassis.width) > 0.01 || Math.abs(a.chassis.depth - b.chassis.depth) > 0.01;
const grewBody = (a: Build, b: Build): boolean => b.chassis.width > a.chassis.width + 0.01 || b.chassis.depth > a.chassis.depth + 0.01;
/** "No room for that inside this 573 × 375 mm body" (a real unit: "the PERFORMER style's body") */
function bodyKeptWhy(b: Build): string {
  const size = `${Math.round(b.chassis.width)} \u00d7 ${Math.round(b.chassis.depth)} mm`;
  return b.inspiredBy ? `No room for that inside the ${size} body of the ${b.inspiredBy.model ?? 'real unit'} style without making it bigger` : `No room for that inside the ${size} body you set without making it bigger`;
}

/** FIX14: overrides of required links whose breach is gone (repaired, or put back in line with another) are dropped */
function withoutStaleOverrides(b: Build): Build {
  if (!b.overrides?.some((o) => isRequiredLink(o.link))) return b;
  const now = breachesOf(b);
  return withoutOverrides(b, (o) => isRequiredLink(o.link)
    && !now.some((x) => x.link === o.link && (o.ids.length === 0 || x.ids.every((id) => o.ids.includes(id)))));
}

export const useBuilder = create<BuilderState>((rawSet, rawGet) => {
  /**
   * CORE16-A: a dry run (`dryRun`) plays store actions on a copy of the state: `set` and `get` read and write that copy
   * and nothing is saved, so a tile can say what a tap would do ("Body grows 119 mm wider") before the tap.
   */
  let sandbox: BuilderState | null = null;
  const get = (): BuilderState => sandbox ?? rawGet();
  const set = (p: Partial<BuilderState> | ((s: BuilderState) => Partial<BuilderState>)): void => {
    if (sandbox) { const patch = typeof p === 'function' ? p(sandbox) : p; sandbox = { ...sandbox, ...patch }; return; }
    rawSet(p);
  };
  /**
   * apply a build change, recording history unless transient. LINK13: the settle pass (core/links `settle`) runs
   * inside, so every action gets the same linked behaviour and one undo step; `edit` says what the action changed
   * (actions that pass none settle as `{ kind: 'other' }`).
   */
  /**
   * PINS14: the edit as commit settles it: the action's edit, `scrub` from `transient`, `forced` only in Advanced
   * mode (a `forcing()` call or the action's own flag); then the person's pins are written, overrides on the parts
   * the edit changed end, and settle runs. `bad`: required breaches left that the person did not force.
   */
  const settleEdit = (build: Build, made0: Build, edit: Edit | undefined, transient: boolean, cheap = false): { next: Build; made: Build; e: Edit; report: SettleReport; bad: SettleReport['left'] } => {
    const advanced = get().mode === 'advanced';
    const e: Edit = { ...(edit ?? { kind: 'other' }), scrub: transient };
    if (advanced && forcingDepth > 0) e.forced = true;
    if (!advanced) delete e.forced;
    // R7-5: pins are written on a release only (a non-transient commit, or a gesture's release), never on a frame
    const made = withLivePins(transient ? pruneOverrides(made0, e) : withPins(pruneOverrides(made0, e), editTargets(e)));
    const settled = settle(build, made, e, settleCtx(build, made, e, { simple: !advanced }), cheap ? { cheap: true } : undefined);
    let next = settled.build;
    const report = settled.report;
    // settle itself refuses an edit that leaves a required breach nothing could repair (it hands back `before`)
    if (next === build) return { next, made, e, report, bad: report.left.length ? report.left : [{ link: 'settle', ids: [], says: report.said || 'That would not fit here' }] };
    // a forced edit keeps what it breaks: each breach left becomes an override
    if (e.forced && report.left.length) next = withOverrides(next, report.left.map((x) => ({ link: x.link, ids: x.ids })));
    // FIX14: an override whose breach is gone (put back in line, or repaired with another one) goes with it
    if (!transient && e.kind !== 'load') next = withoutStaleOverrides(next);
    // R7-13: settle itself refuses any edit that is not forced and leaves a new required breach (above); what it
    // leaves otherwise is forced or overridden, so nothing more is judged here
    return { next, made, e, report, bad: [] };
  };
  /**
   * apply a build change, recording history unless transient. LINK13: the settle pass (core/links `settle`) runs
   * inside, so every action gets the same linked behaviour and one undo step; `edit` says what the action changed
   * (actions that pass none settle as `{ kind: 'other' }`). PINS14: returns 'same' (nothing changed), 'refused'
   * (Simple mode: the edit would leave a required breach; nothing changes and `lastLayout` says why) or 'done'.
   */
  const commit = (fn: (b: Build) => Build, transient = false, edit?: Edit, quiet = false, pre?: Presettled): 'same' | 'done' | 'refused' => {
    // C1-2: a gesture left open by a control that never closed it (a text or colour field) ends before an edit of
    // another control, so that edit is its own Undo, never shared with the typing before it
    if (!transient && gesture !== null && gestureCtl !== null && !releasing && batchDepth === 0 && ctlOf(edit) !== gestureCtl) get().endGesture();
    const hook = releaseHook;
    releaseHook = null;
    const { build, past } = get();
    // FIX14 (P5): the frames of one control's scrub are each made and settled from the build that scrub began with
    // (a slider's frames are absolute values), so the 2 mm grid never drifts frame to frame and a scrub out and back
    // ends on exactly that build, with no pins or overrides of its own
    const sig = transient && gesture !== null ? frameSig(edit) : null;
    const from = sig !== null && frame !== null && frame.sig === sig && frame.to === build ? frame.from : build;
    if (!transient) frame = null;
    let made0 = fn(from);
    // CORE16-A: a body the person chose is not trimmed by an edit that is not a body edit (fewer decks keep the body)
    if (made0 !== from && growDepth === 0 && edit && !bodyFree(edit) && bodyPinned(from) && sizeMoved(from, made0) && !grewBody(from, made0)) made0 = keepBodySize(from, made0);
    if (from !== build && made0 === from) {
      frame = { sig: sig!, from, to: from };
      // back where the scrub began: the release has nothing to settle for this control
      releases.delete(sig!);
      refusedSigs.delete(sig!);
      save(from);
      set({ build: from });
      return 'done';
    }
    if (made0 === build) {
      frame = sig !== null ? { sig, from, to: build } : null;
      // C1-4: the hand came back to what the build has: a refused frame of this control no longer asks for a clamp
      if (refusedSigs.delete(sig ?? '')) releases.delete(sig ?? '');
      return 'same';
    }
    // R7-11: the clamp's probe already settled exactly this (same build, same change, no other follow link runs)
    const settled = pre && !transient && pre.from === from && pre.made0 === made0 ? pre.res : settleEdit(from, made0, edit, transient);
    const { made, e, report, bad } = settled;
    let { next } = settled;
    // C1-4 / S4: a refused frame still says where the hand went: the release runs the clamp to that value (the
    // furthest buildable one, and why), however fast the slider moved
    const askedPast = (): void => { if (gesture !== null && hook) { releases.set(sig ?? '', hook); refusedSigs.add(sig ?? ''); } };
    if (transient && from !== build && next === from) {
      // a refused frame keeps the last good one (the slider stops there)
      frame = { sig: sig!, from, to: build };
      askedPast();
      return 'refused';
    }
    if (transient && next === from && bad.length) askedPast();
    // CORE16-A: a body the person chose (a size they set, a real unit's) changes size only on a body edit or the
    // grow tap: an edit that would grow it is refused (the action's end offers "Body grows N mm"), and one that would
    // trim it keeps the body as it was
    let nextKept = next;
    if (growDepth === 0 && !bodyFree(e) && bodyPinned(from) && sizeMoved(from, next)) {
      if (grewBody(from, next)) {
        // a scrub frame stops short (no offer per frame); its release asks
        if (transient) { frame = sig !== null ? { sig, from, to: build } : null; askedPast(); return 'refused'; }
        if (!growBlocked) growBlocked = { from, next };
        refusedWhy = bodyKeptWhy(from);
        if (!quiet) set({ lastSettle: { report, edit: e, refused: true }, lastLayout: { ...layoutReport(build, build), refused: true, message: refusedWhy } });
        return 'refused';
      }
      nextKept = keepBodySize(from, next);
      if (nextKept !== next) nextKept = settleEdit(from, nextKept, edit, transient).next;
    }
    if (bad.length && !transient) {
      refusedWhy = bad[0].says || report.said.replace(/^Not done: /, '');
      if (!quiet) set({ lastSettle: { report, edit: e, refused: true }, lastLayout: { ...layoutReport(build, build), refused: true, message: next === build && report.said ? report.said : bad[0].says } });
      return 'refused';
    }
    const style = report.changed.includes('style-left');
    next = nextKept;
    save(next);
    lastEdit = { before: from, made, edit: e, result: next, report };
    if (transient) {
      if (gesture !== null) gestureCtl = ctlOf(edit);
      frame = sig !== null ? { sig, from, to: next } : null;
      // R7-3: what the gesture's release settles: this frame's action again, not transient, from the gesture's base
      // C1-1: one release per control (per part, for a slider that sets every part of a kind), all run at the end
      if (gesture !== null && next !== from) { releases.set(sig ?? '', hook ?? (() => { commit(fn, false, edit); })); refusedSigs.delete(sig ?? ''); }
      set({ build: next });
      return 'done';
    }
    // an open gesture already put its base on the stack: this commit goes into that entry (R7-8: also after its
    // frames, so a forced value at the end of a drag is one Undo with the drag)
    const reuse = gesture !== null && past[past.length - 1] === gesture.base;
    // B3: where a part dragged into an override was before the drag ("Put it back in line" takes it back there)
    if (e.kind === 'move' && e.forced && next.overrides?.length) {
      for (const id of e.ids ?? []) {
        const was = (gesture?.base ?? from).modules.find((m) => m.id === id);
        if (was && next.overrides.some((o) => o.ids.includes(id))) dragFrom.set(id, { x: was.x, y: was.y });
      }
    }
    gesture = null;
    releases = new Map();
    set({ build: next, past: reuse ? past : [...past.slice(-HISTORY_LIMIT + 1), build], future: [], gestureOpen: false, lastSettle: { report, edit: e } });
    if (style) set({ lastLayout: { ...layoutReport(build, next), changed: true, styleCleared: true, message: report.said } });
    return 'done';
  };
  /** depth of open forcing() calls */
  let forcingDepth = 0;
  /** CORE16-A: > 0 while the person's yes to a bigger body is being carried out (the grow tap, a dry run of it) */
  let growDepth = 0;
  /** CORE16-A: an edit of the running action was refused because it would grow a body the person chose */
  let growBlocked: { from: Build; next: Build } | null = null;
  /** CORE16-A: the action the person called (not the ones it calls), for the grow tap to run again */
  let actionDepth = 0;
  let topCall: { name: string; args: unknown[]; base: Build; past: Build[]; future: Build[] } | null = null;
  /** CORE16-A: the call behind the offer on screen (`offerGrow.again`) and the build it was made on */
  let offered: { name: string; args: unknown[]; base: Build } | null = null;
  /**
   * R7-3: the release of the open gesture: the last accepted frame's action, run again not transient (an action with
   * its own release path, e.g. the Simple-mode clamp of a number, sets `releaseHook` before its frame's commit)
   */
  let releases = new Map<string, () => void>();
  /** C1-2: the control the open gesture's frames came from (`ctlOf`), null before its first frame */
  let gestureCtl: string | null = null;
  /** C1-2: true while endGesture runs the release hooks (their commits belong to the gesture) */
  let releasing = false;
  /** B3: where each part moved by hand into an override sat before (this session only) */
  const dragFrom = new Map<string, { x: number; y: number }>();
  /** C1-4: a frame of the open gesture was refused (the release must still run, to clamp and say why) */
  let refusedSigs = new Set<string>();
  /** why commit last refused an edit (the first breach left), for the clamp's toast */
  let refusedWhy = '';
  let releaseHook: (() => void) | null = null;
  /** FIX14: the last scrub frame: its control (`frameSig`), the build its scrub began with, and what it made */
  let frame: { sig: string; from: Build; to: Build } | null = null;
  /** the last edit commit applied: Keep it my way settles it again as forced */
  let lastEdit: { before: Build; made: Build; edit: Edit; result: Build; report: SettleReport } | null = null;
  /**
   * PINS14 clamp: set a number from `from` to `to` (`at` makes the build for a value). In Simple mode, when `to`
   * would leave a required breach, the furthest buildable value between them is used instead and the toast says
   * so; when none is, the edit is refused with the reason.
   */
  const commitNumber = (at: (b: Build, v: number) => Build, from: number, to: number, transient: boolean, edit: Edit, round = (v: number): number => v, label?: NumberLabel, guess?: number): void => {
    if (!Number.isFinite(from) || !Number.isFinite(to)) return;
    const start = get().build;
    // R7-11: the value asked is probed first with the cheap links (geometry, release semantics; a failing repair is
    // tried once), and only committed in full when that passes. The search between `from` and `to` probes the same
    // way, at most 6 steps; only the value it ends on is settled in full (and when a non-cheap link refuses that
    // one, the search runs again with every link)
    const val = (t: number): number => round(from + (to - from) * t);
    // a probe that passes is the full settle when no follow link that is not cheap runs for this edit
    const same = !LINKS.some((l) => l.strength === 'follow' && !l.cheap && runs(l, edit));
    const pres = new Map<number, Presettled>();
    const probe = (v: number, cheap: boolean): { ok: boolean; why: string } => {
      const made0 = at(start, v);
      if (made0 === start) return { ok: true, why: '' };
      const r = settleEdit(start, made0, edit, false, cheap);
      const ok = r.bad.length === 0;
      if (ok && (same || !cheap)) pres.set(v, { from: start, made0, res: r });
      return { ok, why: r.bad[0]?.says || r.report.said.replace(/^Not done: /, '') };
    };
    // the same value made again is the same object only through this: remember what `at` made for the probe
    const made = new Map<number, Build>();
    const at0 = at;
    at = (b: Build, v: number): Build => {
      if (b !== start) return at0(b, v);
      let m = made.get(v);
      if (!m) { m = at0(b, v); made.set(v, m); }
      return m;
    };
    const search = (lo0: number, cheap: boolean, hi0: number): number => {
      let lo = lo0; let hi = hi0;
      // C1-10: stops early once the two ends round to the same value (no probe can tell them apart)
      for (let i = 0; i < 6 && val(lo) !== val(hi); i++) { const mid = (lo + hi) / 2; if (probe(val(mid), cheap).ok) lo = mid; else hi = mid; }
      return lo;
    };
    let reason = '';
    const asked = probe(to, true);
    let top = 1;
    if (asked.ok) {
      if (commit((b) => at(b, to), transient, edit, true, pres.get(to)) !== 'refused') return;
      reason = refusedWhy;
    } else {
      reason = asked.why;
      top = -1;
      // C1-10: a guess of where the limit is (a body's width: the span of its parts) is checked first, with the
      // value one step either side, so a typed size usually costs three probes, not seven
      const span = Math.abs(to - from);
      if (guess !== undefined && Number.isFinite(guess) && span > 0) {
        const unit = Math.max(round(1) - round(0), 1e-9) / span;
        const tg = (round(guess) - from) / (to - from);
        if (tg > 0 && tg < 1) {
          if (probe(val(tg), true).ok) top = tg + unit < 1 && probe(val(tg + unit), true).ok ? search(tg + unit, true, 1) : tg;
          else if (tg - unit > 0 && probe(val(tg - unit), true).ok) top = tg - unit;
          else if (tg - unit > 0) top = search(0, true, tg - unit);
        }
      }
      if (top < 0) top = search(0, true, 1);
    }
    let lo = top < 1 ? top : 0;
    let v = val(lo);
    let done = lo > 0 && v !== from && commit((b) => at(b, v), transient, edit, true, pres.get(v)) === 'done';
    if (!done && (top > 0)) {
      lo = search(0, false, top);
      v = val(lo);
      done = lo > 0 && v !== from && commit((b) => at(b, v), transient, edit, true, pres.get(v)) === 'done';
    }
    if (!done) {
      set({ lastSettle: { report: { changed: [], ids: [], said: reason, left: [] }, edit, refused: true }, lastLayout: { ...layoutReport(start, start), refused: true, message: reason ? `Not done: ${lowerFirst(reason)}` : 'Not done' } });
      return;
    }
    // R7-12: the field's name and unit ("Jog wheel width stopped at 235 mm: ...")
    // C1-3: the number the build really has (a repair may have moved the same field again, e.g. the height a part needs)
    const had = label?.read?.(get().build);
    const real = typeof had === 'number' && Number.isFinite(had) ? had : v;
    const shown = label?.show ? label.show(real) : `${Math.round(real * 100) / 100}${label?.unit ? ` ${label.unit}` : ''}`;
    const said = `${label?.name ?? 'Value'} stopped at ${shown}${reason ? `: ${lowerFirst(reason)}` : ''}`;
    set((st) => ({ lastSettle: st.lastSettle ? { ...st.lastSettle, clamped: true } : null, lastLayout: { ...layoutReport(start, get().build), message: said } }));
  };
  /** the build as it was when beginGesture() ran, and the redo stack it cleared */
  let gesture: { base: Build; future: Build[] } | null = null;
  /** depth of open batch() calls: the outermost one rewrites the history to one entry when it closes */
  let batchDepth = 0;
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

  /**
   * R7-4 / R7-6: a choice that makes room for itself (a guide tile; the inspector's choices that change a part's
   * room). `paramMakingRoom` runs the ladder inside `commit`, so settle checks what it made. Refused by the ladder on
   * a pinned body: `lastLayout.offerGrow` is the toast's "Body grows N mm" action. Refused by settle: `how` is
   * 'refused' and commit's reason stays in `lastLayout`. A body that grew says so first, with the price.
   */
  const makeRoom = (ids: string[], key: string, value: ParamValue, opts: RoomOpts, edit: Edit): RoomResult => {
    const before = get().build;
    let res: RoomResult = { build: before, how: 'same', message: '' };
    const out = commit((b) => { res = paramMakingRoom(b, ids, key, value, opts); return res.build; }, false, edit);
    if (out === 'refused') return { ...res, build: before, how: 'refused', message: get().lastLayout?.message ?? res.message };
    if (res.how === 'refused') {
      if (res.needsGrow && !growBlocked) growBlocked = { from: before, next: before };
      const offerGrow: OfferGrow | undefined = res.needsGrow ? { ids: [...ids], key, value, label: `Body grows ${res.needsGrow}`, ...(res.price ? { price: res.price } : {}) } : undefined;
      set({ lastLayout: { ...layoutReport(before, before), refused: true, message: res.message, ...(offerGrow ? { offerGrow } : {}) } });
      return res;
    }
    const after = get().build;
    if (after === before) return res;
    // the inspector made room for the mirrored partner too: "Keep it my way" keeps the edit as the person made it
    // (their part only) and undoes the rest, as a repair
    const mine0 = edit.ids ?? [];
    if (lastEdit && lastEdit.result === after && ids.some((x) => !mine0.includes(x))) {
      const want = new Set(mine0);
      const raw: Build = { ...before, modules: before.modules.map((m) => (want.has(m.id) && m.params[key] !== value ? { ...m, params: { ...m.params, [key]: value } } : m)) };
      lastEdit = { ...lastEdit, made: withLivePins(withPins(pruneOverrides(raw, lastEdit.edit), editTargets(lastEdit.edit))) };
    }
    // the partner the inspector set with it (mirror-partner had nothing left to do), then what settle said
    const lines: string[] = [];
    if (res.message) lines.push(res.message);
    const mine = edit.ids ?? [];
    for (const pid of get().lastSettle?.report.changed.includes('mirror-partner') ? [] : ids.filter((x) => !mine.includes(x))) {
      const p = after.modules.find((m) => m.id === pid); const m = after.modules.find((x) => x.id === mine[0]);
      if (p && m) lines.push(`Deck ${p.deck ?? 1}'s ${partName(getModuleDef(p.type)?.name ?? 'part')} matched deck ${m.deck ?? 1}`);
    }
    const said = get().lastSettle?.report.said ?? '';
    if (said && !lines.includes(said)) lines.push(said);
    const message = lines.length > 1 ? `${lines[0]}, and ${lines.slice(1).map(lowerFirst).join(', ')}` : lines[0] ?? '';
    set((st) => ({
      lastSettle: st.lastSettle && message ? { ...st.lastSettle, report: { ...st.lastSettle.report, said: message } } : st.lastSettle,
      lastLayout: { ...layoutReport(before, after), message, ...(res.how === 'tidied' ? { tidied: true } : {}) },
      ...(res.how === 'tidied' ? { frameNonce: st.frameNonce + 1 } : {}),
    }));
    return { ...res, build: after, message };
  };

  /** run a layout action as one undo step and report what it did */
  const layoutAction = (fn: (b: Build) => Build, edit?: Edit): LayoutReport => {
    const before = get().build;
    const out = commit(fn, false, edit);
    // R7-6: settle refused it: commit's lastLayout (refused, with the reason) is the report
    if (out === 'refused') {
      const why = get().lastLayout;
      return { ...layoutReport(before, before), changed: false, refused: true, message: why?.message ?? FIX_REFUSED_MESSAGE };
    }
    const after = get().build;
    const report = layoutReport(before, after);
    set((s) => ({ lastLayout: report, ...(report.changed ? { frameNonce: s.frameNonce + 1 } : {}) }));
    return report;
  };

  /**
   * CORE16-A: play `fn` (store actions) on a copy of the state and hand back what it made; nothing is saved, nothing
   * on screen changes, the history is untouched. `grow`: as if the person had tapped "Body grows".
   */
  const dryRun = <T,>(fn: () => T, grow = false): { state: BuilderState; result: T } => {
    const keep = { gesture, gestureCtl, releasing, refusedSigs: new Set(refusedSigs), frame, releases: new Map(releases), releaseHook, refusedWhy, lastEdit, batchDepth, growBlocked, topCall, offered, actionDepth, growDepth };
    const outer = sandbox;
    sandbox = { ...get() };
    saveMuted += 1;
    actionDepth = 0;
    if (grow) growDepth += 1;
    try {
      const result = fn();
      return { state: sandbox, result };
    } finally {
      sandbox = outer;
      saveMuted -= 1;
      ({ gesture, gestureCtl, releasing, refusedSigs, frame, releases, releaseHook, refusedWhy, lastEdit, batchDepth, growBlocked, topCall, offered, actionDepth, growDepth } = keep);
    }
  };
  /** the person's call again (`offered`), by name */
  const replay = (call: { name: string; args: unknown[] }): unknown => (get() as unknown as Record<string, (...a: unknown[]) => unknown>)[call.name](...call.args);
  /** "+$150 est." for the move of the shown estimate ('' when it does not move) */
  const priceMove = (before: Build, after: Build): string => {
    const d = after === before ? 0 : Math.round(estimateDelta(before, after));
    return d ? `${d > 0 ? '+' : '\u2212'}$${Math.abs(d).toLocaleString('en-US')} est.` : '';
  };
  /**
   * CORE16-A: the end of an action the person called that was refused because it would grow a body they chose.
   * Inside a batch (a guide tile that adds several parts, a channel count) the whole tap is taken back, so nothing
   * half-done stays; the toast's "Body grows N mm" (`offerGrow.again`) is measured on a dry run of the same call
   * with the yes. An action that made its own offer (one add, one part's option) keeps it.
   */
  const offerGeneric = (call: NonNullable<typeof topCall>): void => {
    const own = get().lastLayout?.offerGrow;
    if (own && (call.name === 'addModule' || call.name === 'setParamMakingRoom' || call.name === 'setModuleParam')) { offered = null; return; }
    if (get().build !== call.base) {
      // a number that was stopped at the furthest value that fits keeps it (its toast says why); a batch that did
      // part of what was asked is taken back whole, so the tap either fits or asks
      if (call.name !== 'batch') { offered = null; return; }
      save(call.base);
      set({ build: call.base, past: call.past, future: call.future, gestureOpen: false, ...liveSelection(call.base) });
    }
    const base = call.base;
    let grown: Build = base;
    try { grown = dryRun(() => { replay(call); return null; }, true).state.build; } catch { grown = base; }
    const grows = growText(base.chassis, grown.chassis);
    const message = bodyKeptWhy(base);
    if (!grows || overLimits(grown.chassis)) {
      offered = null;
      set({ lastLayout: { ...layoutReport(base, base), refused: true, message } });
      return;
    }
    const price = priceMove(base, grown);
    const offerGrow: OfferGrow = { ids: [], key: '', value: '', label: `Body grows ${grows}`, again: true, ...(price ? { price } : {}) };
    offered = { name: call.name, args: call.args, base };
    set({ lastLayout: { ...layoutReport(base, base), refused: true, message, offerGrow } });
  };
  /** CORE16-A: the action the person called: remembered for the grow tap, and finished with offerGeneric when refused for the body */
  const top = <A extends unknown[], R>(name: string, f: (...a: A) => R) => (...args: A): R => {
    if (actionDepth > 0) return f(...args);
    const { build, past, future } = get();
    topCall = { name, args, base: build, past, future };
    growBlocked = null;
    actionDepth += 1;
    let out: R;
    try { out = f(...args); } finally { actionDepth -= 1; }
    const call = topCall;
    topCall = null;
    if (growBlocked && growDepth === 0 && call) {
      growBlocked = null;
      offerGeneric(call);
    }
    return out;
  };

  const saved = loadSaved();
  const api: BuilderState = {
    build: saved?.build ?? buildFromTemplate('controller'),
    // FIX16: what the saved build needed to open (an engraving whose part is gone moved to the top panel); ui/Toast says it once
    loadNotes: saved?.notes ?? [],
    lastLayout: null,
    past: [],
    future: [],
    // R14-3 / S6: a reload keeps the detail mode and the step (only when a saved build came back with them)
    step: saved ? savedStep() : 'base',
    mode: savedMode(),
    saveFailed: null,
    view: 'orbit',
    selectedModuleId: null,
    selectedEngravingId: null,
    hoveredModuleId: null,
    highlightModuleIds: [],
    dragging: false,
    gestureOpen: false,
    frameNonce: 0,
    focusNonce: 0,
    stage: 'studio',
    lastSettle: null,

    newBuild: (base, templateId) => {
      commit(() => buildFromTemplate(base, templateId), false, { kind: 'load' });
      set((s) => ({ selectedModuleId: null, selectedEngravingId: null, frameNonce: s.frameNonce + 1 }));
    },
    loadBuild: (build) => {
      // C1-5: a build code bigger than this device keeps is refused before it is read (it could never be saved)
      let size = 0;
      try { size = JSON.stringify(build)?.length ?? 0; } catch { size = Infinity; }
      if (size > MAX_SAVED_CHARS) { const notes = [BUILD_TOO_BIG_MESSAGE]; set({ loadNotes: notes }); return notes; }
      const { build: read, changes } = sanitizeBuildReport(build);
      if (!read) { const notes = ['This is not a build code this app can read.']; set({ loadNotes: notes }); return notes; }
      const safe = upgradeBuild(read);
      commit(() => safe, false, { kind: 'load' });
      set((s) => ({ selectedModuleId: null, selectedEngravingId: null, frameNonce: s.frameNonce + 1, loadNotes: changes }));
      return changes;
    },
    startFrom: (build) => {
      const read = sanitizeBuild(build);
      if (!read) return;
      const safe = upgradeBuild(read);
      commit(() => safe, false, { kind: 'load' });
      set((s) => ({ selectedModuleId: null, selectedEngravingId: null, hoveredModuleId: null, highlightModuleIds: [], lastLayout: null, frameNonce: s.frameNonce + 1 }));
    },
    // at most 80 characters, cut at a word like a reload would, so a saved name never changes on the next load
    setName: (name) => commit((b) => { const n = shortName(String(name ?? '')); return n === b.name ? b : { ...b, name: n }; }, false, { kind: 'look', field: 'name' }),

    addModule: (type, opts) => {
      // CORE16-A: the yes to grow (`grow: true`) also lets the body grow through commit's guard; so does a drop at a
      // place (FIX16: the outline is where it lands, and the drag's preview showed the body it needs)
      if ((opts?.grow === true || (opts?.x !== undefined && opts?.y !== undefined && opts?.face !== 'front' && opts?.face !== 'rear')) && growDepth === 0) {
        growDepth += 1;
        try { return get().addModule(type, opts); } finally { growDepth -= 1; }
      }
      let newId: string | null = null;
      let tidied = false;
      const before = get().build;
      let smaller: SmallerVersion | undefined;
      const edit: Edit = { kind: 'add', ids: [] };
      // FIX16 (P3): a body the person chose (a real unit's, a size they set) is fitted around first (a free spot, a
      // smaller version, a tidy inside it); an add that would still grow it waits for the yes ("Body grows N mm").
      // A drop at a place is that place's own choice (it grows where the preview showed it).
      const dropped = opts?.x !== undefined && opts?.y !== undefined;
      const askGrow = bodyPinned(before) && opts?.grow !== true && growDepth === 0 && !dropped && opts?.face !== 'front' && opts?.face !== 'rear';
      let wouldGrow: Build | null = null;
      const out = commit((b) => {
        const res = addModuleToBuild(b, type, opts);
        if (!res) return b;
        if (askGrow && growText(b.chassis, res.build.chassis)) { wouldGrow = res.build; return b; }
        newId = res.id; tidied = !!res.tidied; smaller = res.smaller;
        edit.ids = [res.id];
        return res.build;
      }, false, edit);
      // R7-6: settle refused it (commit's lastLayout says why): nothing was added, nothing is selected
      if (out === 'refused') return null;
      if (newId && opts?.select !== false) set({ selectedModuleId: newId, selectedEngravingId: null });
      if (newId) {
        const after = get().build;
        const report = layoutReport(before, after);
        const added = after.modules.find((m) => m.id === newId);
        // say it when the whole layout was tidied, or by how much the body grew
        const grew = growText(before.chassis, after.chassis);
        const fitted = smaller ? `Added with ${(smaller as SmallerVersion).label} so it fits` : added && scopeOf(added.type) === 'deck' && !decksIn(before).includes(added.deck ?? 1) && decksIn(before).length > 0 ? `Added as deck ${added.deck ?? 1}, a new deck` : '';
        const message = tidied && added ? tidiedMessage(added) : grew ? (fitted ? `${fitted}. Body grew ${grew}` : `Body grew ${grew} to fit`) : fitted || report.message;
        set((s) => ({ lastLayout: { ...report, message, tidied }, ...(tidied ? { frameNonce: s.frameNonce + 1 } : {}) }));
      }
      else if (wouldGrow) {
        const grown: Build = wouldGrow;
        if (!growBlocked) growBlocked = { from: before, next: grown };
        const grows = growText(before.chassis, grown.chassis);
        const d = Math.round(estimateDelta(before, grown));
        const name = partName(getModuleDef(type)?.name ?? 'part');
        const offerGrow: OfferGrow = {
          ids: [], key: '', value: '', label: `Body grows ${grows}`, add: { type, opts: { ...(opts ?? {}) } },
          ...(d ? { price: `${d > 0 ? '+' : '\u2212'}$${Math.abs(d).toLocaleString('en-US')} est.` } : {}),
        };
        set({ lastLayout: { ...layoutReport(before, before), refused: true, message: `No room for the ${name} inside this body without moving your parts`, offerGrow } });
      }
      // refused: the build is full, the part may not sit on that wall or the wall is full, or the body is as large as it gets
      else if (getModuleDef(type)) {
        const wall = opts?.face === 'front' || opts?.face === 'rear';
        const atLimit = before.chassis.width >= SIZE_LIMITS.width[1] - GRID && before.chassis.depth >= SIZE_LIMITS.depth[1] - GRID;
        const message = isFull(before) ? FULL_MESSAGE : wall ? (faceAllowed(getModuleDef(type), opts!.face!) ? WALL_FULL_MESSAGE : FACE_REFUSED_MESSAGE) : keepsLayout(before) && !atLimit ? NO_ROOM_KEEP_MESSAGE : NO_ROOM_MESSAGE;
        set({ lastLayout: { ...layoutReport(before, before), refused: true, message } });
      }
      return newId;
    },
    addBundle: (parts, deck) => {
      let ids: string[] = []; let tidied = false;
      const before = get().build;
      const edit: Edit = { kind: 'add', ids: [] };
      const out = commit((b) => {
        const res = addBundleToBuild(b, parts, deck);
        if (!res) return b;
        ids = res.ids; tidied = res.tidied;
        edit.ids = [...res.ids];
        return res.build;
      }, false, edit);
      // R7-6: refused by settle (commit's lastLayout says why): nothing was added
      if (out === 'refused') return [];
      if (ids.length) {
        const after = get().build;
        const report = layoutReport(before, after);
        const grew = growText(before.chassis, after.chassis);
        set((s) => ({ lastLayout: { ...report, tidied, message: tidied ? `Tidied the layout to fit deck ${deck}` : grew ? `Body grew ${grew} to fit` : report.message }, frameNonce: s.frameNonce + 1 }));
      } else {
        const full = before.modules.length + bundleCount(before, parts, deck) > MAX_MODULES;
        set({ lastLayout: { ...layoutReport(before, before), refused: true, message: full ? FULL_MESSAGE : NO_ROOM_MESSAGE } });
      }
      return ids;
    },
    removeModule: (id) => {
      const before = get().build;
      commit((b) => (b.modules.some((m) => m.id === id) ? { ...b, modules: b.modules.filter((m) => m.id !== id) } : b), false, { kind: 'remove', ids: [id] });
      if (get().selectedModuleId === id) set({ selectedModuleId: null });
      // nothing is asked: the part's engravings went to the top panel (commit did it), and the report says so
      const gone = engravingsToTop(before, { ...before, modules: get().build.modules });
      const styleNote = get().lastLayout?.styleCleared && before.inspiredBy && !get().build.inspiredBy ? `${get().lastLayout!.message}. ` : '';
      if (gone.moved && get().build !== before) set({ lastLayout: { ...layoutReport(before, get().build), changed: true, engravingsMoved: gone.moved, message: `${styleNote}${engravingsMovedMessage(gone.moved, gone.from)}`, ...(styleNote ? { styleCleared: true } : {}) } });
    },
    duplicateModule: (id) => {
      let newId: string | null = null;
      const before = get().build;
      // FIX14: a duplicate says so (deck-has-strip: a copy that makes a new deck gives it its channel strip)
      const edit: Edit = { kind: 'add', ids: [], field: 'duplicate' };
      const out = commit((b) => {
        const res = duplicateInBuild(b, id);
        if (!res) return b;
        newId = res.id;
        edit.ids = [res.id];
        return res.build;
      }, false, edit);
      // R7-6: refused by settle (commit's lastLayout says why): no copy, nothing selected
      if (out === 'refused') return null;
      if (newId) {
        // round 12 (R10-7): a copy that lands on another deck or channel says so ("Duplicate" on a jog makes deck 3)
        const after = get().build;
        const src = before.modules.find((m) => m.id === id);
        const copy = after.modules.find((m) => m.id === newId);
        const scope = copy ? scopeOf(copy.type) : undefined;
        let message = '';
        if (src && copy && scope === 'deck' && (copy.deck ?? 1) !== (src.deck ?? 1)) {
          const fresh = !decksIn(before).includes(copy.deck ?? 1);
          // FIX14: deck-has-strip gave the new deck its channel strip (the settle pass, field 'duplicate')
          const strip = fresh && !!get().lastSettle?.report.changed.includes('deck-has-strip');
          message = `Copied to deck ${copy.deck ?? 1}${fresh ? ', a new deck' : ''}${strip ? ', with its channel strip' : ''}`;
        } else if (src && copy && scope === 'channel' && (copy.channel ?? 1) !== (src.channel ?? 1)) message = `Copied to channel ${copy.channel ?? 1}`;
        const grew = growText(before.chassis, after.chassis);
        if (message && grew) message += `. Body grew ${grew}`;
        const report = layoutReport(before, after);
        set({ selectedModuleId: newId, selectedEngravingId: null, lastLayout: message ? { ...report, message } : report });
      }
      else if (before.modules.some((m) => m.id === id && getModuleDef(m.type))) {
        const src = before.modules.find((m) => m.id === id);
        const message = isFull(before) ? FULL_MESSAGE : src && faceOf(src) !== 'top' ? WALL_FULL_MESSAGE : NO_ROOM_MESSAGE;
        set({ lastLayout: { ...layoutReport(before, before), refused: true, message } });
      }
      return newId;
    },
    // only x and y change: `face` (and everything else) is kept; a wall part stays inside its wall
    moveModule: (id, x, y, transient) =>
      commit((b) => {
        // FIX14: asked exactly where it is (a drag back to its start), it stays there, off the 2 mm grid or not
        const next = patchModule(b, id, (m) => { if (m.x === x && m.y === y) return m; const at = moveTarget(b, m, x, y); return m.x === at.x && m.y === at.y ? m : { ...m, x: at.x, y: at.y }; });
        // a part placed by hand: from now on an add never re-lays this layout (R5-1); a drag marks it when it ends
        return next === b || transient || next.handArranged ? next : { ...next, handArranged: true };
        // PINS14: a drag on the model is forced in Advanced mode (Simple mode never forces)
      }, transient, { kind: 'move', ids: [id], forced: true }),
    rotateModule: (id) =>
      commit((b) => patchModule(b, id, (m) => ({ ...m, rot: ((m.rot + 90) % 360) as PlacedModule['rot'] })), false, { kind: 'rotate', ids: [id] }),
    setModuleParam: (id, key, value, transient) => {
      const edit: Edit = { kind: 'param', ids: [id], field: key };
      // FIX14: a key left at its value (unset: what the part resolves to) set to that same value changes nothing (a
      // slider out and back)
      const same = (b: Build, m: PlacedModule, v: ParamValue): boolean => {
        if (m.params[key] === v) return true;
        if (m.params[key] !== undefined) return false;
        const def = getModuleDef(m.type);
        return !!def && resolveModule(m, def, b).params[key] === v;
      };
      const set1 = (b: Build, v: ParamValue): Build => patchModule(b, id, (m) => (same(b, m, v) ? m : { ...m, params: { ...m.params, [key]: v } }));
      const b0 = get().build;
      const m0 = b0.modules.find((m) => m.id === id);
      const def0 = m0 ? getModuleDef(m0.type) : undefined;
      const was = m0 ? (m0.params[key] ?? (def0 ? resolveModule(m0, def0, b0).params[key] : undefined)) : undefined;
      if (transient) {
        // R7-3: a slider's release runs this again, not transient, from where the gesture began
        releaseHook = () => { get().setModuleParam(id, key, value, false); };
        commit((b) => set1(b, value), true, edit);
        return;
      }
      // R7-4: a choice that changes the room the part takes goes through the make-room ladder, like a guide tile,
      // without growing a body the person set (or a real unit's): retidy inside it, else refuse and offer the growth
      const pd = def0?.params.find((p) => p.key === key);
      if (m0 && !same(b0, m0, value) && choiceResizes(b0, [id], key, value)) {
        const partner = mirrorPartnerId(b0, id);
        const ids = partner && !isPinned(b0, partPin(partner, key)) ? [id, partner] : [id];
        if (typeof value !== 'number' || typeof was !== 'number') { makeRoom(ids, key, value, { grow: growDepth > 0 }, edit); return; }
        // a number (an exact width): settle's repairs are its ladder (push apart inside the body, tidy inside it), and
        // the clamp stops it at the furthest value that fits (R7-11: the search is cheap); on a body the person set
        // (or a real unit's) the toast also offers the growth the value asked for needs
        const step = pd?.step ?? 1;
        commitNumber((b, v) => set1(b, v), was, value, false, edit, (v) => (step > 0 ? Math.round(v / step) * step : v), { ...paramLabel(m0.type, key), read: (b) => b.modules.find((m) => m.id === id)?.params[key] });
        const now = get().build.modules.find((m) => m.id === id)?.params[key];
        if (now !== value && bodyPinned(b0)) {
          const raw: Build = { ...b0, modules: b0.modules.map((m) => (ids.includes(m.id) ? { ...m, params: { ...m.params, [key]: value } } : m)) };
          const grown = fitChassisRaw(raw, false);
          const grows = growText(b0.chassis, grown.chassis);
          if (grows && !overLimits(grown.chassis)) {
            const d = Math.round(estimateDelta(b0, grown));
            const offerGrow: OfferGrow = { ids, key, value, label: `Body grows ${grows}`, ...(d ? { price: `${d > 0 ? '+' : '\u2212'}$${Math.abs(d).toLocaleString('en-US')} est.` } : {}) };
            set((st) => ({ lastLayout: st.lastLayout ? { ...st.lastLayout, offerGrow } : { ...layoutReport(b0, get().build), offerGrow } }));
          }
        }
        return;
      }
      // PINS14: a number is clamped to the nearest buildable value in Simple mode (search between old and new)
      if (typeof value === 'number' && typeof was === 'number') {
        const step = pd?.step ?? 1;
        commitNumber((b, v) => set1(b, v), was, value, false, edit, (v) => (step > 0 ? Math.round(v / step) * step : v), m0 ? { ...paramLabel(m0.type, key), read: (b) => b.modules.find((m) => m.id === id)?.params[key] } : undefined);
        return;
      }
      commit((b) => set1(b, value), false, edit);
    },
    resetModuleParams: (id) => commit((b) => withoutPins(patchModule(b, id, (m) => ({ ...m, params: {} })), (t) => t.startsWith(`part:${id}.`) && !t.endsWith('.place')), false, { kind: 'param', ids: [id] }),
    setModuleAssign: (id, patch) => commit((b) => patchModule(b, id, (m) => (patchIsNoop(m, patch) ? m : { ...m, ...patch })), false, { kind: 'assign', ids: [id], field: Object.keys(patch).join(',') }),
    setParamMakingRoom: (ids, key, value, transient, opts) => {
      // the guide tile's tap is the yes to growing a pinned body ("Body grows N mm" on the tile, `previewParamChange`);
      // R7-16: without that yes (`grow` left out) a pinned body never grows
      const edit: Edit = { kind: 'param', ids: [...ids], field: key };
      if (transient) {
        releaseHook = () => { get().setParamMakingRoom(ids, key, value, false, opts); };
        let res: RoomResult = { build: get().build, how: 'same', message: '' };
        commit((b) => { res = paramMakingRoom(b, ids, key, value, { grow: opts?.grow ?? growDepth > 0 }); return res.build; }, true, edit);
        return res;
      }
      // the tap's own yes (`grow: true`) lets the body grow through commit's guard too
      if (opts?.grow === true) { growDepth += 1; try { return makeRoom(ids, key, value, { grow: true }, edit); } finally { growDepth -= 1; } }
      return makeRoom(ids, key, value, { grow: opts?.grow ?? growDepth > 0 }, edit);
    },
    setDeckCount: (n, layout = 'switch') => {
      const before = get().build;
      let res: DeckCountResult | null = null;
      commit((b) => { res = withDeckCount(b, n, layout); return res.build; }, false, { kind: 'decks' });
      const after = get().build;
      const report = layoutReport(before, after);
      if (after === before || !res) {
        // more decks asked for and none added: the build is full or there is no room even in the largest body
        if (n > deckSetupOf(before).decks || (layout === 'separate' && n > deckSetupOf(before).jogs)) {
          const no: LayoutReport = { ...report, changed: false, refused: true, message: isFull(before) ? FULL_MESSAGE : NO_ROOM_MESSAGE };
          set({ lastLayout: no });
          return no;
        }
        return report;
      }
      const r: DeckCountResult = res;
      const setup = deckSetupOf(after);
      const count = setup.decks;
      const grew = growText(before.chassis, after.chassis);
      // R10-7 (round 14): say what really happened. Strips that went and came back (4 on a switch -> 4 separate) were
      // kept, not added; decks that got a jog of their own say so
      const chansBefore = new Set(channelsIn(before));
      const stripsNew = channelsIn(after).filter((c) => !chansBefore.has(c) && r.stripsAdded.includes(c));
      const jogsBefore = new Set(decksIn(before));
      const ownJogs = decksIn(after).filter((d) => !jogsBefore.has(d));
      const was = deckSetupOf(before);
      const strips = stripsNew.length ? `, with ${stripsNew.length === 1 ? 'a channel strip' : 'channel strips'} for deck ${stripsNew.join(' and ')}` : '';
      const kept = r.stripsAdded.filter((c) => chansBefore.has(c));
      const regrouped = was.decks === setup.decks && was.switched !== setup.switched
        ? setup.switched
          ? `. Decks ${[3, 4].join(' and ')} now play on the jogs of decks 1 and 2${kept.length ? ', and their channel strips stay' : ''}`
          : `. ${ownJogs.length === 1 ? 'Deck' : 'Decks'} ${ownJogs.join(' and ')} got ${ownJogs.length === 1 ? 'a jog' : 'jogs'} of ${ownJogs.length === 1 ? 'its' : 'their'} own in place of the deck switches${kept.length ? `, and ${kept.length === 1 ? 'its channel strip stays' : 'their channel strips stay'}` : ''}`
        : '';
      const body = grew ? `. Body grew ${grew}` : report.shrank ? `. Body trimmed to ${Math.round(after.chassis.width)} \u00d7 ${Math.round(after.chassis.depth)} mm` : '';
      // round 12 (R10-7): the move of the shown estimate (rounded to $10), the number the header moves by
      const cost = Math.round(estimateDelta(before, after));
      const note = cost ? `${cost > 0 ? '+' : '\u2212'}$${Math.abs(cost).toLocaleString('en-US')} est.` : '';
      const how = setup.switched ? ` on 2 jogs with a deck switch` : was.switched && regrouped ? ', each on its own jog' : '';
      const short = layout === 'separate' && setup.jogs < n ? `. Only ${setup.jogs} separate jogs fit side by side in the largest body` : '';
      const message = `Now ${count} ${count === 1 ? 'deck' : 'decks'}${how}${strips}${regrouped}${body}${short}${note ? ` · ${note}` : ''}`;
      const told = { ...report, message };
      set((s) => ({ lastLayout: told, ...liveSelection(after), frameNonce: s.frameNonce + 1 }));
      return told;
    },
    setDeckSymmetry: (mode) => {
      const before = get().build;
      let res: { build: Build; ok: boolean; message: string } = { build: before, ok: false, message: '' };
      const out = commit((b) => { res = withDeckSymmetry(b, mode); return res.build; }, false, { kind: 'symmetry' });
      // R7-6: settle refused it (commit's lastLayout says why)
      if (out === 'refused') return false;
      const after = get().build;
      if (!res.ok) { if (res.message) set({ lastLayout: { ...layoutReport(before, before), refused: true, message: res.message } }); return false; }
      set({ lastLayout: { ...layoutReport(before, after), message: res.message } });
      return true;
    },
    setModuleFace: (id, face) => {
      const before = get().build;
      let reason: 'same' | 'not-allowed' | 'no-room' | undefined;
      commit((b) => { const res = setModuleFaceInBuild(b, id, face); reason = res.reason; return res.build; }, false, { kind: 'move', ids: [id], field: 'face' });
      const after = get().build;
      if (after !== before) {
        const moved = after.modules.find((m) => m.id === id);
        const name = partName(getModuleDef(moved?.type ?? '')?.name ?? 'part', true);
        const where = face === 'top' ? 'the top' : face === 'front' ? 'the front' : 'the back';
        const grew = growText(before.chassis, after.chassis);
        set({ lastLayout: { ...layoutReport(before, after), message: `${name} moved to ${where}${grew ? `. Body grew ${grew} to fit` : ''}` } });
        return true;
      }
      if (reason === 'not-allowed' || reason === 'no-room') set({ lastLayout: { ...layoutReport(before, before), refused: true, message: reason === 'not-allowed' ? FACE_REFUSED_MESSAGE : face === 'top' ? NO_ROOM_MESSAGE : WALL_FULL_MESSAGE } });
      return false;
    },
    setSections: (sections, transient) => commit((b) => withSections(b, sections), transient, { kind: 'sections' }),

    // during a slider scrub the panels are scaled from the body as the scrub began, so up and back ends where it started
    setChassis: (patch, transient) => {
      const edit = chassisEdit(patch);
      const keys = Object.keys(patch) as Array<keyof Chassis>;
      const k = keys[0];
      const was = k ? get().build.chassis[k] : undefined;
      // R7-3: a slider's release runs this again, not transient, from where the gesture began
      if (transient) releaseHook = () => { get().setChassis(patch, false); };
      // PINS14: one number (a body slider) is clamped to the nearest buildable value in Simple mode
      if (keys.length === 1 && typeof patch[k] === 'number' && typeof was === 'number' && !transient) {
        const base = gesture?.base;
        // mm to the whole millimetre, shares (the band's depth) to 4 decimals; the search only ever keeps a value it checked
        const step = Math.abs(was) > 2 || Math.abs(patch[k] as number) > 2 ? 1 : 0.0001;
        // C1-10: a smaller width or depth stops about where the parts' span ends: the clamp checks there first
        let guess: number | undefined;
        if ((k === 'width' || k === 'depth') && (patch[k] as number) < was) {
          const top = resolveBuild(get().build).modules.filter((m) => m.face === 'top');
          if (top.length) guess = Math.ceil(k === 'width' ? Math.max(...top.map((m) => m.bounds.x + m.bounds.w)) - Math.min(...top.map((m) => m.bounds.x)) : Math.max(...top.map((m) => m.bounds.y + m.bounds.h)) - Math.min(...top.map((m) => m.bounds.y)));
        }
        commitNumber((b, v) => withChassis(b, { [k]: v } as Partial<Chassis>, base), was, patch[k] as number, false, edit, (v) => Math.round(v / step) * step, chassisLabel(String(k), get().build.chassis.depth), guess);
        return;
      }
      commit((b) => withChassis(b, patch, gesture?.base), transient, edit);
    },
    setSlimness: (v, transient) => commit((b) => settleWalls(slimBuild(b, v)), transient, { kind: 'height', field: 'slimness' }),
    setTilt: (deg, transient) => {
      const before = get().build;
      if (transient) releaseHook = () => { get().setTilt(deg, false); };
      commit((b) => withChassis(b, { tilt: Math.round(clampNum(Number.isFinite(deg) ? deg : 0, TILT_LIMITS[0], TILT_LIMITS[1]) * 2) / 2 }, gesture?.base), transient, { kind: 'tilt', field: 'tilt' });
      const room = maxTilt(before.chassis);
      if (!transient && deg > room + 0.01) set({ lastLayout: { ...layoutReport(before, get().build), message: `Tilt limited to ${room}° so the rear edge stays under ${MAX_OVERALL_HEIGHT} mm` } });
    },
    setRearLift: (mm, transient) => get().setTilt(tiltForRise(get().build.chassis, mm), transient),
    setRearLegs: (kind) => commit((b) => withChassis(b, { rearLegs: (REAR_LEGS as readonly string[]).includes(kind) ? kind : 'auto' }), false, { kind: 'chassis', field: 'rearLegs' }),
    setFeet: (patch, transient) => commit((b) => withChassis(b, {
      ...(patch.style !== undefined ? { feet: patch.style === 'wedge' || patch.style === 'tall' ? patch.style : 'round' } : {}),
      ...(typeof patch.height === 'number' && Number.isFinite(patch.height) ? { feetHeight: clampNum(Math.round(patch.height), 0, 30) } : {}),
    }, gesture?.base), transient, { kind: 'chassis', field: 'feet' }),
    // LINK13: the band carries whole parts. Its edge snaps to a gap between rows of parts (core/links/band): a clean
    // edge is kept as asked, one that would cut a part goes to the next stop in the direction it moved
    setRaisedRear: (patch, transient) => commit((b) => {
      const p: Partial<Chassis> = {};
      if (typeof patch.rise === 'number' && Number.isFinite(patch.rise)) p.rearRise = clampNum(Math.round(patch.rise), 0, 80);
      const was = Number(b.chassis.rearRiseDepth) || 0;
      // FIX14: a forced band (Advanced mode, held between stops) is kept as asked, and settle makes what it cuts an
      // override; asking for the depth it already has changes nothing (a scrub out and back)
      const forced = get().mode === 'advanced' && forcingDepth > 0;
      if (typeof patch.depth === 'number' && Number.isFinite(patch.depth)) {
        const d = clampNum(patch.depth, 0, 0.6);
        p.rearRiseDepth = forced || Math.abs(d - was) < 1e-9 ? d : snapBand(b, d, was);
      }
      if (patch.shape === 'wedge' || patch.shape === 'step') p.rearRiseShape = patch.shape;
      // a band switched on with no depth asked starts at the first stop (the band carries as little as it can)
      const wasOn = (Number(b.chassis.rearRise) || 0) > 0 && was > 0;
      if ((p.rearRise ?? 0) > 0 && p.rearRiseDepth === undefined && !wasOn) p.rearRiseDepth = firstBandStop(b);
      return withChassis(b, p, gesture?.base);
    }, transient, { kind: 'band', field: 'rearRiseDepth' }),
    setEndCaps: (kind) => commit((b) => withChassis(b, { endCaps: kind === 'rails' || kind === 'handles' ? kind : 'none' }), false, { kind: 'chassis', field: 'endCaps' }),
    setCorner: (mm, transient) => {
      const edit: Edit = { kind: 'chassis', field: 'corner' };
      const at = (b: Build, v: number): Build => withChassis(b, { corner: clampNum(Number.isFinite(v) ? Math.round(v) : b.chassis.corner, 0, 60) }, gesture?.base);
      // PINS14: a round corner that would clip a part stops at the largest that does not (Simple mode)
      if (!transient && Number.isFinite(mm)) { commitNumber(at, get().build.chassis.corner, mm, false, edit, Math.round, chassisLabel('corner', 0)); return; }
      // R7-3: a slider's release runs this again, not transient
      releaseHook = () => { get().setCorner(mm, false); };
      commit((b) => at(b, mm), transient, edit);
    },
    setBevel: (mm, transient) => commit((b) => withChassis(b, { bevel: Number.isFinite(mm) ? mm : 0 }, gesture?.base), transient, { kind: 'chassis', field: 'bevel' }),
    setSectionPreset: (preset) => commit((b) => presetSections(b, preset), false, { kind: 'sections' }),
    setSkin: (patch, transient) => commit((b) => withSkin(b, patch), transient, { kind: 'look', field: 'skin' }),
    setLook: (patch, transient) => commit((b) => (patchIsNoop(b.look, patch) ? b : { ...b, look: { ...b.look, ...patch } }), transient, { kind: 'look' }),
    setSystem: (patch) => commit((b) => (patchIsNoop(b.system, patch) ? b : { ...b, system: { ...b.system, ...patch } }), false, { kind: 'system' }),

    addEngraving: (partial) => {
      let id = '';
      const edit: Edit = { kind: 'engraving', ids: [] };
      commit((b) => {
        const e = newEngraving(b, partial);
        id = e.id;
        edit.ids = [e.id];
        return { ...b, engravings: [...b.engravings, e] };
      }, false, edit);
      set({ selectedEngravingId: id, selectedModuleId: null });
      return id;
    },
    updateEngraving: (id, patch, transient) => commit((b) => patchEngraving(b, id, patch), transient, { kind: 'engraving', ids: [id] }),
    moveEngravingToSurface: (id, surface, at) => {
      const before = get().build;
      const cur = before.engravings.find((e) => e.id === id);
      if (!cur) return false;
      if (sameSurface(surfaceOf(cur), surface) && !at) return true;
      const moved = placeOnSurface(before, cur, surface, at);
      if (!moved) { set({ lastLayout: { ...layoutReport(before, before), refused: true, message: NO_SURFACE_MESSAGE } }); return false; }
      commit((b) => ({ ...b, engravings: b.engravings.map((e) => (e.id === id ? moved : e)) }), false, { kind: 'engraving', ids: [id] });
      set({ selectedEngravingId: id, selectedModuleId: null });
      return true;
    },
    removeEngraving: (id) => {
      commit((b) => (b.engravings.some((e) => e.id === id) ? { ...b, engravings: b.engravings.filter((e) => e.id !== id) } : b), false, { kind: 'engraving', ids: [id] });
      if (get().selectedEngravingId === id) set({ selectedEngravingId: null });
    },

    applyFix: (fix) => {
      const before = get().build;
      let refused = false;
      // CORE16-A: a fix that sets the body's size ("Make the body 600 mm wide", "Fit the body") is a body edit
      const bodyFix = fix.kind === 'fitChassis' || (fix.kind === 'setChassis' && ('width' in fix.patch || 'depth' in fix.patch));
      const report = layoutAction((b) => { const res = applyFixChecked(b, fix); refused = res.refused; return res.build; }, bodyFix ? { kind: 'size', field: 'fix' } : { kind: 'other', field: 'fix' });
      // R7-6: settle refused the fix (the report carries its reason)
      if (report.refused && !refused) { set({ lastLayout: report }); return report; }
      if (refused) {
        // every way of applying it would leave the build worse (or the build is full): nothing changes and the report says so
        const full = fix.kind === 'addModule' && isFull(before);
        const no: LayoutReport = { ...report, changed: false, refused: true, message: full ? FULL_MESSAGE : FIX_REFUSED_MESSAGE };
        set({ lastLayout: no });
        return no;
      }
      const after = get().build;
      if (fix.kind === 'addModule' && after !== before) {
        const had = new Set(before.modules.map((m) => m.id));
        const added = after.modules.find((m) => !had.has(m.id));
        if (added) set({ selectedModuleId: added.id, selectedEngravingId: null });
        // an add never trims the body, so the report only ever speaks of growth; otherwise it names nothing
        // ("Layout tidied" would be wrong for a part that simply landed in free space)
        const grew = growText(before.chassis, after.chassis);
        const others = before.modules.some((m) => { const n = after.modules.find((x) => x.id === m.id); return !n || n.x !== m.x || n.y !== m.y; });
        const fixed: LayoutReport = { ...report, message: grew ? `Body grew ${grew} to fit${report.sectionsScaled ? '. Panels resized to match.' : ''}` : others && added ? tidiedMessage(added) : '' };
        set({ lastLayout: fixed, ...liveSelection(after) });
        return fixed;
      }
      set(liveSelection(after));
      // a fix that removed a part: its engravings went to the top panel, and the report says so
      const gone = after !== before ? engravingsToTop(before, { ...before, modules: after.modules }) : null;
      if (gone?.moved) {
        const told: LayoutReport & { engravingsMoved: number } = { ...report, engravingsMoved: gone.moved, message: [report.message, engravingsMovedMessage(gone.moved, gone.from)].filter(Boolean).join('. ').replace(/\.\. /g, '. ') };
        set({ lastLayout: told });
        return told;
      }
      return report;
    },
    autoArrange: () => {
      let tooBig = false;
      let how = 'arranged' as 'arranged' | 'kept' | 'grown';
      const start = get().build;
      const report = layoutAction((b) => {
        const sameBody = (n: Build): boolean => Math.abs(n.chassis.width - b.chassis.width) < 0.01 && Math.abs(n.chassis.depth - b.chassis.depth) < 0.01;
        // round 10: a layout that fits its body keeps the body (a real unit keeps its real size): arranged inside it,
        // the panels with their parts. Only parts that truly do not fit make the body grow, and the message says so
        const fits = layoutFits(b, controlsCollide);
        // R5-3: panels side by side keep their own parts: each is arranged on its own when that works
        const usual = arrangeInSections(b) ?? tryArrange(b);
        let next: Build | null = usual;
        if (fits && !(usual && sameBody(usual))) {
          next = arrangeKeepingBody(b);
          // the arranger cannot lay these parts out any better in this body: they fit where they are, so they stay
          if (!next) { how = 'kept'; return b; }
        } else if (!fits && usual && !sameBody(usual)) how = 'grown';
        if (!next) { tooBig = true; return b; }
        // auto-arrange mirrors the right-hand decks; a board set to "Same both sides" stays that way (R7-3)
        if (deckSymmetry(b) === 'same' && deckSymmetry(next) !== 'same') { const same = withDeckSymmetry(next, 'same'); if (same.ok && (!fits || sameBody(same.build))) next = same.build; }
        if (sameLayout(b, next)) return b;
        // the arranger laid it out: adds may tidy it again (R5-1)
        if (next.handArranged) { next = { ...next }; delete next.handArranged; }
        // PINS14: where the parts sat is no longer the person's choice
        return withoutLayoutPins(next);
      }, { kind: 'arrange' });
      const size = `${Math.round(start.chassis.width)} \u00d7 ${Math.round(start.chassis.depth)} mm`;
      if (how === 'kept') {
        // round 12 (R10-7): a real unit says why nothing moved
        const real = start.inspiredBy ? 'This is laid out like the real unit and ' : '';
        const kept: LayoutReport = { ...report, changed: false, message: `${real}${real ? 'every' : 'Every'} part already fits the ${size} body, so the layout was kept. Make the body bigger first to arrange it from scratch.` };
        set({ lastLayout: kept });
        return kept;
      }
      if (how === 'grown' && report.changed) {
        const grown: LayoutReport = { ...report, message: `${report.message.replace(/\.$/, '')}. The parts did not fit the ${size} body.` };
        set({ lastLayout: grown });
        return grown;
      }
      if (!tooBig) return report;
      const no: LayoutReport = { ...report, changed: false, refused: true, message: 'These parts do not fit in the largest body. The layout was left as it is.' };
      set({ lastLayout: no });
      return no;
    },
    fitChassis: () => {
      let tooBig = false;
      const report = layoutAction((b) => {
        const next = fitChassisRaw(b, true);
        if (overLimits(next.chassis)) { tooBig = true; return b; }
        return sameLayout(b, next) ? b : next;
        // CORE16-A: "Fit the body" is a body edit (it may grow or trim a body the person set)
      }, { kind: 'arrange', field: 'fit-body' });
      if (!tooBig) return report;
      const no: LayoutReport = { ...report, changed: false, refused: true, message: 'These parts do not fit in the largest body. Move or remove parts first.' };
      set({ lastLayout: no });
      return no;
    },

    beginGesture: () => {
      frame = null;
      if (gesture === null) { gestureCtl = null; refusedSigs = new Set(); }
      const { build, past, future } = get();
      // idempotent while a gesture is open and nothing has changed yet
      if (gesture !== null && gesture.base === build && past[past.length - 1] === build) return;
      gesture = { base: build, future };
      set({ past: [...past.slice(-HISTORY_LIMIT + 1), build], future: [], gestureOpen: true });
    },
    endGesture: () => {
      gestureCtl = null;
      const g = gesture;
      // C1-1: every control the gesture moved (each part a slider set) is released, in the order first moved
      const hooks = [...releases.values()];
      releases = new Map();
      frame = null;
      let { build } = get();
      const { past } = get();
      const ours = g !== null && past[past.length - 1] === g.base;
      // PINS14: a scrub that wrote only a pin (out and back) changed nothing; FIX14: nor one that left an override
      let changed = ours && build !== g.base && withoutMarksJson(build) !== withoutMarksJson(g.base);
      const refused = refusedSigs.size > 0;
      refusedSigs = new Set();
      if ((changed || (refused && ours)) && hooks.length && g) {
        // R7-3: the release settle. The frames ran the cheap links only; the last value is settled again from the
        // gesture's base with every link (the Simple-mode clamp or refusal, overrides in Advanced mode), into the
        // gesture's own history entry (commit reuses it while the gesture is open)
        save(g.base);
        set({ build: g.base });
        releasing = true;
        try { for (const h of hooks) { gesture = g; h(); } } finally { gesture = null; releasing = false; }
        build = get().build;
        changed = build !== g.base && withoutMarksJson(build) !== withoutMarksJson(g.base);
      }
      gesture = null;
      // a committed drag: say which part went where, for the toast (in the same update that closes the gesture)
      const drag = g && changed ? dragReport(g.base, build) : null;
      // a part dragged to a new place: the layout is now arranged by hand (R5-1)
      const marked = drag && !build.handArranged ? { ...build, handArranged: true } : null;
      if (marked) save(marked);
      if (get().gestureOpen || drag) set({ gestureOpen: false, ...(drag ? { lastLayout: drag } : {}), ...(marked ? { build: marked } : {}) });
      if (!g || !ours || changed) return;
      // nothing changed (or the release was refused): take the entry back and restore the redo stack
      if (build !== g.base) save(g.base);
      set({ build: g.base, past: past.slice(0, -1), future: g.future });
    },
    batch: (fn) => {
      if (batchDepth > 0) return fn();
      const { build: base, past, future } = get();
      batchDepth += 1;
      try {
        return fn();
      } finally {
        batchDepth -= 1;
        const after = get().build;
        const changed = after !== base && withoutPinsJson(after) !== withoutPinsJson(base);
        if (changed) set({ past: [...past.slice(-HISTORY_LIMIT + 1), base], future: [], gestureOpen: false });
        else {
          if (after !== base) save(base);
          set({ build: base, past, future, gestureOpen: false, ...liveSelection(base) });
        }
      }
    },
    forcing: (fn) => {
      forcingDepth += 1;
      try { return fn(); } finally { forcingDepth -= 1; }
    },
    keepItMyWay: () => {
      const { build, mode } = get();
      const last = lastEdit;
      if (mode !== 'advanced' || !last || last.result !== build || last.edit.scrub) return false;
      const repaired = last.report.changed.filter((l) => l !== 'panels-follow' && l !== 'engravings' && l !== 'style-left');
      if (repaired.length === 0 && last.report.ids.length === 0) return false;
      const e: Edit = { ...last.edit, forced: true };
      // FIX14: what was repaired is now the person's: the links that moved things become overrides FIRST, so the
      // forced settle skips them (a follow link leaves the parts an override covers alone) and the edit stays as made
      const ids = [...new Set([...(last.edit.ids ?? []), ...last.report.ids])].sort();
      const made = withOverrides(last.made, repaired.map((link) => ({ link, ids })));
      const res = settle(last.before, made, e, settleCtx(last.before, made, e));
      // and the breaches the forced settle leaves
      const next = withoutStaleOverrides(withOverrides(res.build, res.report.left.map((x) => ({ link: x.link, ids: x.ids }))));
      if (next === build) return false;
      save(next);
      lastEdit = { ...last, edit: e, result: next, report: res.report };
      set({ build: next, lastSettle: { report: res.report, edit: e }, lastLayout: { ...layoutReport(last.before, next), message: 'Kept your way' } });
      return true;
    },
    putBackInLine: (which) => {
      const list = overridesOf(get().build);
      const i = typeof which === 'number' ? which : list.findIndex((o) => o.link === which.link && o.ids.length === which.ids.length && o.ids.every((id) => which.ids.includes(id)));
      if (!Number.isInteger(i) || i < 0 || i >= list.length) return false;
      const o = list[i];
      // B3: a part dragged onto others made one override per part it overlaps: they are put back together
      const joined = (x: Override, j: number): boolean => j === i || (o.ids.length > 0 && x.link === o.link && x.ids.some((id) => o.ids.includes(id)));
      const ids = [...new Set(list.filter(joined).flatMap((x) => x.ids))].sort();
      const field = `override:${o.link}`;
      const res = commit((b) => withoutOverrides(b, joined), false, { kind: 'other', ids, field });
      if (res === 'done') return true;
      if (!o.ids.length) return false;
      // B3: when the parts cannot make room around it, the part that was moved by hand goes back to where it was
      // before the drag (or, after a reload, to the nearest free spot), so "Put it back in line" never does nothing
      const b0 = get().build;
      const pins = b0.pins ?? [];
      const rankPin = (id: string): number => pins.lastIndexOf(`part:${id}.place`);
      const mover = dragFrom.has(ids.find((id) => dragFrom.has(id)) ?? '') ? ids.find((id) => dragFrom.has(id))! : [...ids].sort((a, c) => rankPin(c) - rankPin(a))[0];
      const r0 = resolveBuild(b0);
      const rm = r0.modules.find((m) => m.placed.id === mover);
      if (!rm || faceOf(rm.placed) !== 'top') return false;
      const { w, h } = rm.bounds;
      const back = dragFrom.get(mover);
      const want = back ? { x: rm.bounds.x + (back.x - rm.placed.x), y: rm.bounds.y + (back.y - rm.placed.y) } : { x: rm.bounds.x, y: rm.bounds.y };
      let spot: { x: number; y: number } | null = dropSpot(r0, w, h, want.x, want.y, mover);
      if (!spot) {
        const f = findFreeSpot(r0, w, h, mover, { x: want.x + w / 2, y: want.y + h / 2 });
        const others = r0.modules.filter((m) => m.placed.id !== mover && faceOf(m.placed) === 'top').map((m) => m.bounds);
        spot = f.x >= 0 && f.y >= 0 && f.x + w <= b0.chassis.width && f.y + h <= b0.chassis.depth && !others.some((x) => rectsOverlap({ x: f.x, y: f.y, w, h }, x)) ? f : null;
      }
      if (!spot) return false;
      const at = { x: rm.placed.x + (spot.x - rm.bounds.x), y: rm.placed.y + (spot.y - rm.bounds.y) };
      const res2 = commit((b) => withoutOverrides(patchModule(b, mover, (m) => ({ ...m, x: at.x, y: at.y })), joined), false, { kind: 'move', ids: [mover], field });
      if (res2 !== 'done') return false;
      dragFrom.delete(mover);
      const name = partName(getModuleDef(rm.placed.type)?.name ?? 'part', true);
      set({ lastLayout: { ...layoutReport(b0, get().build), message: `${name} put back in line` } });
      return true;
    },
    undo: () => {
      gesture = null;
      gestureCtl = null;
      frame = null;
      const { future, build } = get();
      let { past } = get();
      // skip steps left by a gesture that never changed anything
      while (past.length && past[past.length - 1] === build) past = past.slice(0, -1);
      if (!past.length) { if (past !== get().past) set({ past }); return; }
      const prev = past[past.length - 1];
      save(prev);
      set({ build: prev, past: past.slice(0, -1), future: [build, ...future], gestureOpen: false, ...liveSelection(prev) });
    },
    redo: () => {
      gesture = null;
      gestureCtl = null;
      frame = null;
      const { past, future, build } = get();
      if (!future.length) return;
      const next = future[0];
      save(next);
      set({ build: next, past: [...past, build], future: future.slice(1), gestureOpen: false, ...liveSelection(next) });
    },

    setStep: (step) => { if (!sandbox) writeUiPrefs({ step }); set({ step }); },
    setMode: (mode) => { if (!sandbox) writeUiPrefs({ mode }); set({ mode }); },
    setView: (view) => set({ view }),
    select: (moduleId) => set({ selectedModuleId: moduleId, selectedEngravingId: moduleId ? null : get().selectedEngravingId }),
    selectEngraving: (id) => set({ selectedEngravingId: id, selectedModuleId: id ? null : get().selectedModuleId }),
    hover: (moduleId) => { if (get().hoveredModuleId !== moduleId) set({ hoveredModuleId: moduleId }); },
    setHighlight: (ids) => set({ highlightModuleIds: ids }),
    setDragging: (dragging) => set({ dragging }),
    frame: () => set((s) => ({ frameNonce: s.frameNonce + 1 })),
    focusModule: (id) => set((s) => ({ selectedModuleId: id, selectedEngravingId: null, focusNonce: s.focusNonce + 1 })),
    setStage: (stage) => set({ stage }),

    dryRun: (fn, grow) => {
      const { state, result } = dryRun(fn, grow ?? false);
      return { build: state.build, result, lastLayout: state.lastLayout };
    },
    previewTap: (fn) => {
      const before = get().build;
      let res: { state: BuilderState; result: unknown };
      try { res = dryRun(fn, true); } catch { return { build: before, grows: '', refused: true, message: '' }; }
      const after = res.state.build;
      const grows = growText(before.chassis, after.chassis);
      const price = priceMove(before, after);
      const ll = res.state.lastLayout;
      return {
        build: after, grows, ...(price ? { price } : {}),
        refused: after === before || !!ll?.refused, message: ll?.message ?? '',
        // the body the person chose would grow: the tile reads "Body grows N mm" and its tap is the yes
        asks: !!grows && bodyPinned(before),
      };
    },
    growAsOffered: () => {
      const st = get();
      const o = st.lastLayout?.offerGrow;
      if (!o) return false;
      const before = st.build;
      if (o.add) { st.addModule(o.add.type, { ...o.add.opts, grow: true }); }
      else if (o.again) {
        const call = offered;
        if (!call || call.base !== before) { set({ lastLayout: { ...layoutReport(before, before), refused: true, message: 'The build changed since. Try that again.' } }); return false; }
        offered = null;
        growDepth += 1;
        try { get().batch(() => replay(call)); } finally { growDepth -= 1; }
      } else if (o.ids.length) { st.setParamMakingRoom(o.ids, o.key, o.value, false, { grow: true }); }
      const after = get().build;
      if (after === before) return false;
      const grew = growText(before.chassis, after.chassis);
      const said = get().lastLayout?.message ?? '';
      // the whole tap's growth, said first with the price (an inner add's own "Body grew 50 mm wider to fit" is replaced)
      if (grew && (!/Body grew/.test(said) || /^Body grew/.test(said))) {
        const price = priceMove(before, after);
        const rest = /^Body grew/.test(said) ? '' : said;
        set((s) => ({ lastLayout: { ...layoutReport(before, after), ...(s.lastLayout ?? {}), refused: false, offerGrow: undefined, message: `Body grew ${grew}${price ? ` \u00b7 ${price}` : ''}${rest ? `. ${rest}` : ''}` } }));
      }
      return true;
    },
  };
  const GUARDED = ['addModule', 'addBundle', 'removeModule', 'duplicateModule', 'moveModule', 'rotateModule', 'setModuleParam', 'resetModuleParams',
    'setModuleAssign', 'setParamMakingRoom', 'setDeckCount', 'setDeckSymmetry', 'setModuleFace', 'setSections', 'setChassis', 'setSlimness', 'setTilt',
    'setRearLift', 'setRearLegs', 'setFeet', 'setRaisedRear', 'setEndCaps', 'setCorner', 'setBevel', 'setSectionPreset', 'applyFix', 'autoArrange',
    'fitChassis', 'batch', 'putBackInLine', 'keepItMyWay', 'growAsOffered'] as const;
  const table = api as unknown as Record<string, (...a: unknown[]) => unknown>;
  for (const name of GUARDED) table[name] = top(name, table[name]);
  return api;
});

/* ---------- derived hooks (memoised on the build object) ---------- */

export function useResolved(): ResolvedBuild {
  const build = useBuilder((s) => s.build);
  return useMemo(() => resolveBuild(build), [build]);
}

/* ---------- the build check: listed at once, offered fixes checked lazily (R5-6) ---------- */

type RichVerdict = ReturnType<typeof validate>;
/** vetted verdicts by build fingerprint (the build's JSON), newest last; a few are enough for undo and redo */
const vetted = new Map<string, RichVerdict>();
const VET_CACHE = 24;
const fingerprints = new WeakMap<Build, string>();
const fingerprint = (b: Build): string => {
  let f = fingerprints.get(b);
  if (f === undefined) { f = JSON.stringify(b); fingerprints.set(b, f); }
  return f;
};
/** the verdict with every offered fix checked (each fix that would be refused taken off), if it was already worked out */
export function cachedVettedVerdict(b: Build): RichVerdict | undefined {
  return vetted.get(fingerprint(b));
}
/** the verdict with every offered fix checked: from the cache, or worked out now and remembered by build fingerprint */
export function vettedVerdict(r: ResolvedBuild): RichVerdict {
  const key = fingerprint(r.build);
  let v = vetted.get(key);
  if (v) { vetted.delete(key); vetted.set(key, v); return v; }
  v = validate(r, { vet: true });
  vetted.set(key, v);
  while (vetted.size > VET_CACHE) vetted.delete(vetted.keys().next().value as string);
  return v;
}
/** the quick verdict (no fix check): the list, the counts, the status and the checklist, which are the same either way */
export function quickVerdict(r: ResolvedBuild): RichVerdict {
  return cachedVettedVerdict(r.build) ?? validate(r, { vet: false });
}

type Idle = (cb: () => void, opts?: { timeout: number }) => number;
const idle = (cb: () => void): (() => void) => {
  const g = globalThis as unknown as { requestIdleCallback?: Idle; cancelIdleCallback?: (h: number) => void };
  if (typeof g.requestIdleCallback === 'function') { const h = g.requestIdleCallback(cb, { timeout: 1200 }); return () => g.cancelIdleCallback?.(h); }
  const h = setTimeout(cb, 120);
  return () => clearTimeout(h);
};

/**
 * The verdict of the current build, with every field the UI needs (status, issueCount, suggestions, done, total,
 * issue.level / step / fixes). R5-6: listed at once without checking the offered fixes (a few ms even on the largest
 * units); the fixes are checked in idle time (never during a drag or a slider scrub) and the verdict is replaced by the
 * checked one, cached by build fingerprint so undo, redo and a re-render cost nothing. Words and counts never change
 * between the two; only a fix that would be refused disappears (its item then says how to do it by hand).
 */
export function useVerdict(): RichVerdict {
  const r = useResolved();
  const busy = useBuilder((s) => s.dragging || s.gestureOpen);
  const quick = useMemo(() => quickVerdict(r), [r]);
  const [late, setLate] = useState<{ build: Build; v: RichVerdict } | null>(null);
  useEffect(() => {
    if (busy || cachedVettedVerdict(r.build)) return undefined;
    return idle(() => setLate({ build: r.build, v: vettedVerdict(r) }));
  }, [r, busy]);
  return late && late.build === r.build ? late.v : quick;
}

/** the verdict with every offered fix checked now (cached): for the build-check sheet when it opens and for Review */
export function useVettedVerdict(): RichVerdict {
  const r = useResolved();
  const busy = useBuilder((s) => s.dragging || s.gestureOpen);
  return useMemo(() => (busy ? quickVerdict(r) : vettedVerdict(r)), [r, busy]);
}

export function usePrice(): PriceBreakdown {
  const r = useResolved();
  return useMemo(() => priceBuild(r), [r]);
}

export { emptyBuild };
/** round 11: the nearest clear spot for a text or picture box on any engraving surface (core/spots) */
export { clearSpotOn, surfaceObstacles } from './spots';
