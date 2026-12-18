import { useEffect, useLayoutEffect, useRef } from 'react';
import { AnimatePresence, motion } from 'framer-motion';
import { priceBuild } from '../core/pricing/engine';
import { growText, partName } from '../core/place';
import { getModuleDef } from '../core/registry';
import { resolveBuild } from '../core/resolve';
import { useBuilder } from '../core/store';
import type { Build, Fix } from '../core/types';
import { usePlay } from '../play/store';
import ToolsLayer from './command/ToolsLayer';
import { create } from 'zustand';
import type { SettleReport } from '../core/types';
import { canKeep, flashReport, keepMyWay, keepable, lastSettleOf, mergeLine } from './links';
import type { Keepable } from './links';
import { removeComponent, useUi, usd } from './uiState';

/** Id of the last toast raised through showUndoToast. The shared toast state only carries text. */
let undoableId = 0;

/** Id of a toast that stays longer: a whole build was replaced, and Undo is the only way back to the old one. */
let longId = 0;
/** How long a toast with Undo stays, and how long after a build was replaced (a real unit, a template, a build code). */
const UNDO_MS = 7000;
export const LOAD_UNDO_MS = 9000;

/** Shows a toast that offers "Undo" for the change that was just made. `long` keeps it for 9 seconds (after a load: at least 8). */
export function showUndoToast(text: string, long = false): void {
  const ui = useUi.getState();
  ui.showToast(text);
  undoableId = useUi.getState().toast?.id ?? 0;
  if (long) longId = undoableId;
}

/**
 * A part's name inside a sentence: "Play & Cue" reads "Play and cue", "XY touch pad" keeps its capitals.
 * The rules live in core/place (`partName`), so the toast, the catalog and the search all say the same.
 */
export function plainName(name: string): string {
  return partName(name, true);
}

const totals = new WeakMap<Build, number>();
/** The estimate for a build, kept per build object so asking twice costs nothing. */
export function estimateOf(build: Build): number {
  let t = totals.get(build);
  if (t === undefined) {
    try { t = priceBuild(resolveBuild(build)).total; } catch { t = 0; }
    totals.set(build, t);
  }
  return t;
}
/** "+$300" or "-$40" (a real minus sign), or '' when the estimate did not move. */
export function deltaText(delta: number): string {
  const d = Math.round(delta);
  if (!d) return '';
  return `${d > 0 ? '+' : '\u2212'}${usd(Math.abs(d))}`;
}
/** The move of the estimate since `before`, ready to append to a toast: " · +$200 est." or ''. */
export function estimateMove(before: Build): string {
  const d = deltaText(estimateOf(useBuilder.getState().build) - estimateOf(before));
  return d ? ` · ${d} est.` : '';
}

/**
 * The one way to delete a part (keyboard, toolbar, phone Part menu, parts list, inspector): removes it and says so,
 * with the move of the estimate and Undo one tap away. Says nothing when nothing was removed.
 */
export function removeWithToast(id: string): void {
  const before = useBuilder.getState().build;
  const part = before.modules.find((m) => m.id === id);
  if (!part) return;
  const name = getModuleDef(part.type)?.name ?? 'part';
  removeComponent(id);
  if (useBuilder.getState().build !== before) showUndoToast(`Removed ${plainName(name)}${estimateMove(before)}`);
}

/**
 * Round 13: the one way to duplicate a part (toolbar, Part menu, parts list, right-click), saying what the store did.
 * A copy that joined another deck or channel says so in the store's own words (`lastLayout.message`: "Copied to deck
 * 3, a new deck. Body grew 40 mm wider"), and so does a body that changed size; a refusal says why, without Undo.
 * `hint` is added after the sentence (the parts list: "Pick another deck in its options"). Returns the copy's id.
 */
export function duplicateWithToast(id: string, hint = ''): string | null {
  const s = useBuilder.getState();
  const before = s.build;
  const src = before.modules.find((m) => m.id === id);
  if (!src) return null;
  // inside the sentence the name is lower case: "Copied jog wheel to deck 3"
  const name = partName(getModuleDef(src.type)?.name ?? 'part');
  const copy = s.duplicateModule(id);
  const report = useBuilder.getState().lastLayout;
  const said = messageOf(report);
  if (!copy) { useUi.getState().showToast(said || 'No room for a copy. Remove a part first.'); return null; }
  const text = /^Copied\b/.test(said) ? said.replace(/^Copied\b/, `Copied ${name}`)
    : `Copied ${name}${said && resized(report) ? `. ${said}` : ''}`;
  showUndoToast(`${text}${hint ? `. ${hint}` : ''}${estimateMove(before)}`);
  return copy;
}

/** The same for an engraving. */
export function removeEngravingWithToast(id: string): void {
  const before = useBuilder.getState().build;
  useBuilder.getState().removeEngraving(id);
  if (useBuilder.getState().build !== before) showUndoToast('Removed engraving');
}

/** What the store hands back from a layout action. Older stores return nothing, so every field is optional. */
const messageOf = (report: unknown): string => {
  if (typeof report !== 'object' || report === null) return '';
  const m = (report as { message?: unknown }).message;
  return typeof m === 'string' ? m.trim() : '';
};

/** True when the report says the body got bigger or smaller: the one thing a fix does that the user did not ask for. */
const resized = (report: unknown): boolean => {
  if (typeof report !== 'object' || report === null) return false;
  const r = report as { grew?: unknown; shrank?: unknown };
  return r.grew === true || r.shrank === true;
};

/**
 * Runs a layout action (auto-arrange, fit body, a one-tap fix) and tells the user what it did.
 * Changed: the store's own sentence ("Body widened to 1016 mm"), or `done` when it has none, with the move of the
 * estimate and Undo. Nothing changed: the store's reason when it gives one, else `idle`, and no Undo.
 * With `sizeOnly` the store's sentence is used only when the body changed size, because its "Layout tidied" line
 * says nothing about a fix that added a part or changed a setting; `done` names the fix instead.
 * Returns true when the build changed.
 */
function announce(action: () => unknown, done: string, idle: string, sizeOnly = false): boolean {
  const before = useBuilder.getState().build;
  const report = action();
  const message = messageOf(report);
  const changed = useBuilder.getState().build !== before;
  if (changed) showUndoToast(`${(sizeOnly && !resized(report) ? '' : message) || done}${estimateMove(before)}`);
  else useUi.getState().showToast(message || idle);
  return changed;
}

/** "Add a channel strip" becomes "Done: add a channel strip", so the toast reads as a result and not as a request. */
const doneLabel = (label: string): string => {
  const text = label.trim();
  if (!text) return 'Fixed';
  return `Done: ${/^[A-Z][a-z ]/.test(text) ? text.charAt(0).toLowerCase() + text.slice(1) : text}`;
};

/** Applies a one-tap fix and reports it. Every fix button in the app goes through here. */
export function applyFixWithToast(fix: Fix & { label?: string }): boolean {
  const changed = announce(() => useBuilder.getState().applyFix(fix), doneLabel(fix.label ?? ''), 'This fix could not be applied here. Nothing was changed.', true);
  // a fix can add and select a part; outside the Layout step nothing shows the selection, so let go of it
  const s = useBuilder.getState();
  if (s.step !== 'layout' && s.selectedModuleId) s.select(null);
  return changed;
}
export function autoArrangeWithToast(): boolean {
  return announce(() => useBuilder.getState().autoArrange(), 'Layout tidied', 'Already tidy. Nothing to move.');
}
export function fitBodyWithToast(): boolean {
  return announce(() => useBuilder.getState().fitChassis(), 'Body fitted to the layout', 'The body already fits the layout.');
}

/** True when the store just stepped back through its history (an undo), not forward or sideways. */
export function isUndo(s: { build: Build; future: Build[] }, prev: { build: Build; future: Build[] }): boolean {
  return s.build !== prev.build && s.future.length > prev.future.length && s.future[0] === prev.build;
}

/** Changes of this size or more are announced, so a $300 option never slips by unnoticed. */
const BIG_JUMP = 100;
let watching = false;
/** Watches committed changes (not drags, not undo, not a new starting point) and announces a big move of the estimate. */
function watchBigJumps(): void {
  if (watching) return;
  watching = true;
  useBuilder.subscribe((s, prev) => {
    if (s.build === prev.build || s.past === prev.past) return; // nothing changed, or a transient drag
    if (s.future.length > prev.future.length || prev.future[0] === s.build) return; // undo or redo
    if (s.build.base !== prev.build.base || s.build.templateId !== prev.build.templateId || s.build.id !== prev.build.id) return;
    const delta = estimateOf(s.build) - estimateOf(prev.build);
    if (Math.abs(delta) < BIG_JUMP) return;
    showUndoToast(`Estimate ${delta > 0 ? 'up' : 'down'} ${usd(Math.abs(delta))}, now ${usd(estimateOf(s.build))}`);
  });
}

/** UI14: the toast that carries "Keep it my way" (Advanced mode, after a repair) and the report it would keep */
export const useKeepable = create<{ keep: Keepable | null }>(() => ({ keep: null }));

let watchingSettle = false;
/** true while "Keep it my way" runs: its own toast says what happened, the re-settled report is not said again */
let keeping = false;
/**
 * UI14 (round 14): one toast, one line, one Undo per edit. When the settle pass reports a sentence for a committed
 * edit (`SettleReport.said`), the toast says it; when the action already raised its own toast for that edit, the
 * sentence is added to it, never said twice. The parts the pass moved are outlined for about 1.2 s. In Advanced mode a
 * real repair (not the silent bookkeeping steps) puts "Keep it my way" on that toast.
 */
export function watchSettle(): void {
  if (watchingSettle) return;
  watchingSettle = true;
  useBuilder.subscribe((s, prev) => {
    const entry = lastSettleOf(s);
    if (!entry || entry.report === lastSettleOf(prev)?.report || keeping) return;
    // a scrub (an open gesture) or a drag in progress says nothing yet: the model and the slider's stops show it
    if (s.gestureOpen || s.dragging || entry.edit?.scrub) return;
    if (isUndo(s, prev)) return;
    if (!entry.refused) flashReport(entry.report);
    const was = useUi.getState().toast;
    // after the action's own toast (raised right after the store call returns, in the same task), and after a clamp
    // marks the entry (`clamped`, with "Stopped at ..." in lastLayout)
    queueMicrotask(() => sayReport(entry.report, was));
  });
}
function sayReport(r: SettleReport, was: { id: number; text: string } | null): void {
  const s = useBuilder.getState();
  const entry = lastSettleOf(s);
  const now = useUi.getState().toast;
  const own = now && now !== was ? now.text : null;
  const note = typeof s.lastLayout?.message === 'string' ? s.lastLayout.message.trim() : '';
  if (entry?.report === r && entry.refused) {
    // nothing changed: the reason, without Undo, unless the action already said something
    if (!own && (note || r.said.trim())) useUi.getState().showToast(note || r.said.trim());
    useKeepable.setState({ keep: null });
    return;
  }
  const line = entry?.report === r && entry.clamped && note ? note : r.said;
  if (line.trim()) {
    const text = mergeLine(own, line);
    if (own !== text || !own) showUndoToast(text);
  }
  const keep = entry?.report === r && keepable(entry, s.mode) && canKeep() && !!useUi.getState().toast;
  useKeepable.setState({ keep: keep ? { toastId: useUi.getState().toast?.id ?? 0, report: r } : null });
}

/**
 * R7-4 (round 15): the store's offer to grow the body for an edit it would not make on a body the person set
 * (`lastLayout.offerGrow`, CORE15: "Body grows 48 mm"). The toast that says why carries it as one action; that tap is
 * the yes (`setParamMakingRoom(..., { grow: true })`), the same as tapping a "Body grows N mm" tile.
 */
export interface GrowOffer {
  ids: string[]; key: string; value: unknown; label: string; price?: string;
  /** FIX16: an add the body had no room for (a real unit's body, a size the person set): the tap adds it, growing the body */
  add?: { type: string; opts?: Record<string, unknown> };
}
/** the offer a store report carries, or null */
export function growOfferOf(layout: unknown): GrowOffer | null {
  const o = (layout as { offerGrow?: unknown } | null)?.offerGrow as Partial<GrowOffer> | undefined;
  if (!o || typeof o.label !== 'string' || !o.label.trim()) return null;
  const price = typeof o.price === 'string' && o.price.trim() ? { price: o.price.trim() } : {};
  const add = o.add && typeof o.add === 'object' && typeof o.add.type === 'string' && o.add.type ? o.add : null;
  if (add) return { ids: [], key: '', value: undefined, label: o.label.trim(), add: { type: add.type, opts: add.opts && typeof add.opts === 'object' ? { ...add.opts } : {} }, ...price };
  if (!Array.isArray(o.ids) || o.ids.length === 0 || typeof o.key !== 'string') return null;
  return { ids: o.ids, key: o.key, value: o.value, label: o.label.trim(), ...price };
}
/** FIX16: "Body grew 56 mm wider · +$85 est." said first, before what the edit did ('' when the body did not grow) */
export function grewFirst(before: Build, after: Build, rest: string): string {
  const grew = growText(before.chassis, after.chassis);
  if (!grew) return rest;
  const d = deltaText(estimateOf(after) - estimateOf(before));
  const tail = rest.trim().replace(/\.$/, '');
  return `Body grew ${grew}${d ? ` · ${d} est.` : '.'}${tail ? ` ${tail}.` : ''}`;
}
/** the offer on screen and the toast it belongs to */
export const useGrowOffer = create<{ offer: (GrowOffer & { toastId: number }) | null }>(() => ({ offer: null }));
/** the tap on the offer: grow the body for that edit (one Undo), and say what it did */
export function takeGrowOffer(offer: GrowOffer): void {
  useGrowOffer.setState({ offer: null });
  const before = useBuilder.getState().build;
  if (offer.add) {
    const def = getModuleDef(offer.add.type);
    const id = useBuilder.getState().addModule(offer.add.type, { ...(offer.add.opts ?? {}), grow: true });
    const after = useBuilder.getState().build;
    if (!id || after === before) { useUi.getState().showToast(messageOf(useBuilder.getState().lastLayout) || 'No room for that. Nothing was changed.'); return; }
    showUndoToast(grewFirst(before, after, `Added ${partName(def?.name ?? 'part')}`));
    return;
  }
  const res = useBuilder.getState().setParamMakingRoom(offer.ids, offer.key, offer.value as never, false, { grow: true });
  const after = useBuilder.getState().build;
  if (res.how === 'refused' || after === before) {
    const why = messageOf(useBuilder.getState().lastLayout) || res.message;
    if (why) useUi.getState().showToast(why);
    return;
  }
  const grew = growText(before.chassis, after.chassis);
  showUndoToast(`${grew ? `Body grew ${grew}` : 'The parts around it moved'} to make room${estimateMove(before)}`);
}
let watchingGrow = false;
/** puts the store's offer on the toast that says why (raised by the action or the settle pass), or raises one */
export function watchGrowOffers(): void {
  if (watchingGrow) return;
  watchingGrow = true;
  useBuilder.subscribe((s, prev) => {
    if (s.lastLayout === prev.lastLayout) return;
    const offer = growOfferOf(s.lastLayout);
    if (!offer) { if (useGrowOffer.getState().offer) useGrowOffer.setState({ offer: null }); return; }
    const layout = s.lastLayout;
    const was = useUi.getState().toast;
    // after the action's own toast and the settle pass's (both in the same task)
    queueMicrotask(() => {
      if (useBuilder.getState().lastLayout !== layout) return;
      let t = useUi.getState().toast;
      const said = messageOf(layout);
      if ((!t || t === was) && said) { useUi.getState().showToast(said); t = useUi.getState().toast; }
      useGrowOffer.setState({ offer: t ? { ...offer, toastId: t.id } : null });
    });
  });
}

/** edits that set the body itself: the person asked for its size, so a toast needs not say it grew */
const BODY_EDITS = new Set(['size', 'chassis', 'height', 'tilt', 'band', 'sections', 'load']);
/** FIX16: a toast line with its body-growth clauses and estimate tails taken out (grewFirst puts them first, once) */
export function withoutGrowth(text: string): string {
  return text
    .replace(/\s*·\s*body grew[^·]*/gi, '')
    .replace(/(^|[.,]\s*)Body grew [^.·]*?(?=$|\.|·)/g, '$1')
    .replace(/\s*·\s*[+\u2212]\$[\d,]+ est\.?/g, '')
    .replace(/^[\s.,·]+/, '')
    .replace(/[\s,·.]+$/, '')
    .replace(/\.\s*\./g, '.')
    .trim();
}
let watchingGrowth = false;
/** the build before the edits of this task, while their check is queued */
let growthBase: Build | null = null;
/**
 * FIX16 (P3, user test): every edit that grows the body says so first, with the size and the move of the estimate
 * ("Body grew 56 mm wider · +$85 est. Added effects unit."): adds, duplicates, guide tiles, inspector edits and fixes.
 * Runs after the action's own toast and the settle pass's line (same task) and rewrites that toast, or raises one.
 * Not for edits of the body itself (its sliders and tiles), undo and redo, scrubs, or a new starting point.
 */
export function watchGrowth(): void {
  if (watchingGrowth) return;
  watchingGrowth = true;
  useBuilder.subscribe((s, prev) => {
    if (s.build === prev.build || s.past === prev.past || s.gestureOpen) return;
    if (isUndo(s, prev) || prev.future[0] === s.build) return;
    if (s.build.base !== prev.build.base || s.build.templateId !== prev.build.templateId || s.build.id !== prev.build.id) return;
    const kind = lastSettleOf(s)?.edit?.kind;
    if (kind && BODY_EDITS.has(kind)) return;
    if (growthBase) return;
    growthBase = prev.build;
    const was = useUi.getState().toast;
    queueMicrotask(() => {
      const base = growthBase; growthBase = null;
      const now = useBuilder.getState().build;
      if (!base || !growText(base.chassis, now.chassis)) return;
      const t = useUi.getState().toast;
      const own = t && t !== was ? t.text : '';
      if (/^Body grew\b[^.]*\best\./.test(own)) return;
      const text = grewFirst(base, now, withoutGrowth(own));
      const keep = useKeepable.getState().keep;
      showUndoToast(text);
      if (keep && t && keep.toastId === t.id) useKeepable.setState({ keep: { ...keep, toastId: useUi.getState().toast?.id ?? 0 } });
    });
  });
}

/**
 * FIX16 (R13-1): what the saved build needed when the page opened (`loadNotes` at start: an engraving whose part is
 * gone moved to the top panel), as one calm line, or '' when it opened as saved.
 */
export function savedBuildNote(notes: readonly unknown[]): string {
  const list = [...new Set(notes.filter((n): n is string => typeof n === 'string' && n.trim().length > 0).map((n) => n.trim().replace(/\.$/, '')))];
  if (!list.length) return '';
  // engravings first: text that moved is what the person sees changed
  list.sort((a, b) => Number(/engraving/i.test(b)) - Number(/engraving/i.test(a)));
  const more = list.length > 1 ? ` (and ${list.length - 1} more ${list.length === 2 ? 'change' : 'changes'})` : '';
  return `Opened your saved build. ${list[0]}${more}.`;
}
let saidSaved = false;
/** says the saved build's notes once, when the page opens */
function saySavedNotes(): void {
  if (saidSaved) return;
  saidSaved = true;
  const text = savedBuildNote(useBuilder.getState().loadNotes ?? []);
  if (text) useUi.getState().showToast(text);
}

const IconUndoSmall = () => (
  <svg width="14" height="14" viewBox="0 0 20 20" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
    <path d="M7 4 3.5 7.5 7 11" /><path d="M3.5 7.5h8a4.5 4.5 0 0 1 0 9H8" />
  </svg>
);

/** The part a finished drag on the model moved, or null: same parts, same body, and only positions differ. */
function movedPart(before: Build, after: Build): string | null {
  if (before === after || before.modules.length !== after.modules.length) return null;
  if (before.chassis.width !== after.chassis.width || before.chassis.depth !== after.chassis.depth) return null;
  let found: string | null = null;
  let count = 0;
  for (let i = 0; i < after.modules.length; i++) {
    const a = before.modules[i], b = after.modules[i];
    if (a === b) continue;
    if (a.id !== b.id || a.type !== b.type || a.rot !== b.rot || a.params !== b.params) return null;
    if (a.x === b.x && a.y === b.y) continue;
    count += 1;
    found = found ?? b.type;
  }
  if (!found) return null;
  return count > 1 ? `${count} parts` : plainName(getModuleDef(found)?.name ?? 'part');
}
let watchingMoves = false;
/** The build the last "Moved ..." toast was shown for: one toast per finished drag, whichever signal comes first. */
let announcedMove: Build | null = null;
/**
 * A part dragged on the 3D model: say so, with Undo. Three signals, the first one wins: the store's own report
 * (`lastLayout` with `drag` and the part's name in `moved`), the end of a gesture, and the end of a drag on the model
 * (the 3D view lowers `dragging` when the pointer lets go). Only a change of positions counts.
 */
function watchMoves(): void {
  if (watchingMoves) return;
  watchingMoves = true;
  const say = (build: Build, name: string): void => {
    if (announcedMove === build) return;
    announcedMove = build;
    showUndoToast(`Moved ${name}`);
  };
  useBuilder.subscribe((s, prev) => {
    const report = s.lastLayout as (null | { drag?: unknown; moved?: unknown });
    if (report && report !== (prev.lastLayout as unknown) && report.drag === true) {
      say(s.build, typeof report.moved === 'string' && report.moved.trim() ? plainName(report.moved) : 'part');
      return;
    }
    const gestureEnded = prev.gestureOpen && !s.gestureOpen;
    const dragEnded = prev.dragging && !s.dragging;
    if (!gestureEnded && !dragEnded) return;
    const base = s.past[s.past.length - 1];
    if (!base) return;
    const name = movedPart(base, s.build);
    if (name) say(s.build, name);
  });
}

/**
 * Stage controls a toast may never cover: Design / Play, the toolbars and their buttons, the play pill, the placing
 * hint and the orbit hint. Whatever the window size, the toast sits 8 px above the highest of them that lies along the
 * bottom of the stage (user test: the toast covered Design / Play at 800 x 600).
 */
const KEEP_CLEAR = '.stage .tool-play, .stage .toolbar, .stage .tool, .viewbar, .stage .play-pill, .stage .place-hint, .stage .stage-hint';
function placeToast(layer: HTMLElement | null): void {
  if (!layer || typeof window === 'undefined') return;
  layer.style.bottom = '';
  // the phone layout has its own home above the footer bar (css/25-phone.css)
  if (window.innerWidth < 720) return;
  const h = window.innerHeight;
  const area = layer.getBoundingClientRect();
  let top = Infinity;
  for (const el of Array.from(document.querySelectorAll<HTMLElement>(KEEP_CLEAR))) {
    const r = el.getBoundingClientRect();
    if (r.width === 0 || r.height === 0 || r.top < h * 0.5) continue;
    if (r.right <= area.left || r.left >= area.right) continue;
    top = Math.min(top, r.top);
  }
  if (!Number.isFinite(top)) return;
  const css = parseFloat(window.getComputedStyle(layer).bottom) || 0;
  const need = Math.ceil(h - top + 8);
  if (need > css) layer.style.bottom = `${need}px`;
}

export default function Toast() {
  const toast = useUi((s) => s.toast);
  const layer = useRef<HTMLDivElement>(null);
  useLayoutEffect(() => { if (toast) placeToast(layer.current); }, [toast]);
  useEffect(() => {
    const again = () => placeToast(layer.current);
    window.addEventListener('resize', again);
    return () => window.removeEventListener('resize', again);
  }, []);
  const clearToast = useUi((s) => s.clearToast);
  const canUndo = useBuilder((s) => s.past.length > 0);
  useEffect(watchBigJumps, []);
  useEffect(watchMoves, []);
  useEffect(watchSettle, []);
  useEffect(watchGrowOffers, []);
  useEffect(watchGrowth, []);
  useEffect(saySavedNotes, []);
  const keep = useKeepable((s) => s.keep);
  const grow = useGrowOffer((s) => s.offer);
  const growing = !!toast && !!grow && grow.toastId === toast.id;
  const advanced = useBuilder((s) => s.mode === 'advanced');
  // round 13: Play mode's one-line note about a press the model cannot show ("Sync widened deck 2's tempo range to
  // ±10% to reach 114.1 BPM", play/store `note`), once per note
  useEffect(() => usePlay.subscribe((s, prev) => {
    if (s.noteId !== prev.noteId && s.note.trim()) useUi.getState().showToast(s.note.trim());
  }), []);
  // R10-7: a toast that offers Undo closes once its change is undone, whichever way (its own button, Ctrl+Z, the
  // toolbar, the search palette): it would otherwise stay on screen announcing a change that is gone
  useEffect(() => useBuilder.subscribe((s, prev) => {
    if (!isUndo(s, prev)) return;
    const t = useUi.getState().toast;
    if (t && (t.id === undoableId || /\bundo\b/i.test(t.text))) useUi.getState().clearToast(t.id);
  }), []);
  // a toast is undoable when it was raised for a change, or when its own text points at undo
  const undoable = !!toast && canUndo && (toast.id === undoableId || /\bundo\b/i.test(toast.text));
  useEffect(() => {
    if (!toast) return;
    // a note without Undo stays long enough to read: a long sentence (a Play note, a refusal) gets more time
    const t = window.setTimeout(() => clearToast(toast.id), undoable || growing ? (toast.id === longId || /^(Started from|Started over|Build loaded|Loaded|Opened)\b/.test(toast.text) ? LOAD_UNDO_MS : UNDO_MS) : toast.text.length > 48 ? 4500 : 2600);
    return () => window.clearTimeout(t);
  }, [toast, clearToast, undoable, growing]);
  return (
    <>
    <ToolsLayer />
    <div className="toast-layer" role="status" aria-live="polite" ref={layer}>
      <AnimatePresence>
        {toast && (
          <motion.div
            key={toast.id} className="toast" data-action={undoable || growing}
            initial={{ opacity: 0, y: 12 }} animate={{ opacity: 1, y: 0 }} exit={{ opacity: 0, y: 12 }}
          >
            <span className="toast-text">{toast.text}</span>
            {undoable && advanced && keep && keep.toastId === toast.id && (
              <button type="button" className="toast-action toast-keep" title="Keep what you set and leave the linked parts as they were. Put it back in line from Review."
                onClick={() => {
                  useKeepable.setState({ keep: null });
                  clearToast(toast.id);
                  keeping = true;
                  let kept = false;
                  try { kept = keepMyWay(); } finally { keeping = false; }
                  if (kept) showUndoToast('Kept your way. Review lists it with Put it back in line');
                }}>
                Keep it my way
              </button>
            )}
            {growing && grow && (
              <button type="button" className="toast-action toast-grow" title={`Make the body bigger so this fits${grow.price ? ` (${grow.price})` : ''}. Undo takes it back.`}
                onClick={() => { clearToast(toast.id); takeGrowOffer(grow); }}>
                {grow.label}{grow.price && <span className="toast-grow-price num">{grow.price}</span>}
              </button>
            )}
            {undoable && (
              <button type="button" className="toast-action" onClick={() => { useBuilder.getState().undo(); clearToast(toast.id); }}>
                <IconUndoSmall />Undo
              </button>
            )}
          </motion.div>
        )}
      </AnimatePresence>
    </div>
    </>
  );
}
