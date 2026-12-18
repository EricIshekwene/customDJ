/**
 * PARTS16 (owner's north star): "Use a part from another unit". The same kind of part from every real unit in the
 * library ("Jog wheel in the style of the PERFORMER"), grouped by unit, searchable, each with a picture, its size and
 * what sets it apart. A tap opens the row: what the swap does to the body and the estimate, then one button. The part
 * takes that template's settings through the store's make-room path: it fits, or its look on the part's own size
 * ("Its look, your size"), or, on a body the person set or a real unit's, the button that says "Body grows N mm" is
 * the yes. The part then remembers where it came from (the inspector says "From the PERFORMER style").
 *
 * Opened from the inspector, the right-click menu (`openPartPicker`) and search (`partPickerAction`, id `use-part`).
 * Shown inside the inspector, in place of the options (editing stays on the right).
 * Mobbin (session/DESIGN-REFS.md, PARTS16.picker): Figma's library list, Gentle Monster's lens rows.
 */
import { useEffect, useMemo, useRef, useState } from 'react';
import { create } from 'zustand';
import { mirrorPartnerId } from '../core/links/links';
import { estimateDelta, growText, partName } from '../core/place';
import { getModuleDef } from '../core/registry';
import { useBuilder } from '../core/store';
import type { Build, ParamValue, PlacedModule } from '../core/types';
import { FROM_UNIT, FROM_UNIT_NAME, footprintOf, fromUnitOf, groupByUnit, isSameAs, loadTemplatesFor, planSwap, searchTemplates, swapSteps, templateTitle } from '../core/library/parts';
import { bodyPinned } from '../core/links/pins';
import type { PartTemplate, SwapPlan } from '../core/library/parts';
import { LIBRARY_DISCLAIMER } from '../core/library';
import { jump } from './command/run';
import { IconChevronDown, IconClose } from './icons';
import { PartPicture } from './partPicture';
import { deltaText, estimateMove, grewFirst, showUndoToast } from './Toast';
import { useUi } from './uiState';

/* ------------------------------------------------------------------ */
/* open / close                                                          */
/* ------------------------------------------------------------------ */

export const usePartPicker = create<{ id: string | null; open(id: string): void; close(): void }>((set) => ({
  id: null,
  open: (id) => set({ id }),
  close: () => set({ id: null }),
}));

/** Select the part (its editor opens on the right, the camera flies to it) and show the picker there. */
export function openPartPicker(id: string): void {
  const m = useBuilder.getState().build.modules.find((x) => x.id === id);
  if (!m) return;
  usePartPicker.getState().open(id);
  if (useBuilder.getState().selectedModuleId !== id) jump({ moduleId: id });
}

/** The id of the search action (core/search or ui/command/run: `ui:use-part`). */
export const USE_PART_ACTION_ID = 'use-part';
/** The search action "Use a part from another unit": the selected part's picker, or how to get one. */
export function partPickerAction(): { id: string; title: string; subtitle: string; words: string; run(): void } {
  return {
    id: USE_PART_ACTION_ID,
    title: 'Use a part from another unit',
    subtitle: 'Swap the selected part for the same part from a real unit, such as the tempo fader of the DDJ-FLX4 style',
    words: 'use part from another unit swap replace jog tempo fader pads crossfader real gear style of take borrow copy',
    run: () => {
      const s = useBuilder.getState();
      const id = s.selectedModuleId && s.build.modules.some((m) => m.id === s.selectedModuleId) ? s.selectedModuleId : null;
      if (id) { openPartPicker(id); return; }
      useUi.getState().showToast('Tap a part on the model first, then choose “Use one from another unit”.');
    },
  };
}

/* ------------------------------------------------------------------ */
/* the swap                                                             */
/* ------------------------------------------------------------------ */

/** the part and its mirror partner (both decks' jogs), as the inspector edits them */
export function swapIds(b: Build, id: string): string[] {
  let partner: string | null = null;
  try { partner = mirrorPartnerId(b, id); } catch { partner = null; }
  return partner ? [id, partner] : [id];
}

export interface SwapOutcome { done: boolean; message: string; missed: string[] }

/** CORE16-A's dry run and grow tap, when the store has them (round 16) */
interface Round16Store {
  dryRun?: <T>(fn: () => T, grow?: boolean) => { build: Build; result: T; lastLayout: unknown };
  growAsOffered?: () => boolean;
}
const r16 = (): Round16Store => useBuilder.getState() as unknown as Round16Store;

/** the option `k` of part `id` reads `v` in `b` (unset = the catalog default) */
function landed(b: Build, id: string, k: string, v: unknown): boolean {
  const m = b.modules.find((x) => x.id === id);
  if (!m) return false;
  const def = getModuleDef(m.type);
  return (m.params[k] ?? def?.params.find((p) => p.key === k)?.default) === v;
}

/** the store calls of a swap, one undo step: one option at a time, the look first, the size last, then one more go for any refused on the way */
function applySteps(ids: string[], changes: Array<[string, ParamValue]>, grow: boolean): void {
  useBuilder.getState().batch(() => {
    for (const [k, v] of changes) useBuilder.getState().setParamMakingRoom(ids, k, v, false, grow ? { grow: true } : undefined);
    const left = changes.filter(([k, v]) => !landed(useBuilder.getState().build, ids[0], k, v));
    for (const [k, v] of left) useBuilder.getState().setParamMakingRoom(ids, k, v, false, grow ? { grow: true } : undefined);
  });
}

/**
 * What the tap would do, before the tap, played by the store itself (CORE16-A's `dryRun`) so the line never promises
 * what the store then refuses: the full swap inside the body as it is, its look on the part's own size, and the full
 * swap with the yes to a bigger body. Falls back to the pure plan (`planSwap`) on a store without `dryRun`.
 */
export function previewSwap(id: string, t: PartTemplate, ids: string[]): SwapPlan {
  const b = useBuilder.getState().build;
  const dry = r16().dryRun;
  if (typeof dry !== 'function') return planSwap(b, ids, t);
  const { changes, lookOnly } = swapSteps(b, ids, t);
  const pinned = bodyPinned(b);
  const real = changes.some(([k]) => k !== FROM_UNIT && k !== FROM_UNIT_NAME);
  const base: SwapPlan = { changes, same: !real, fits: true, grows: '', pinned, priceDelta: 0, refused: false, how: 'same' };
  if (!real) return base;
  const all = (out: Build, list: Array<[string, ParamValue]>): boolean => out !== b && list.every(([k, v]) => landed(out, id, k, v));
  const sameBody = (out: Build): boolean => Math.abs(out.chassis.width - b.chassis.width) < 0.01 && Math.abs(out.chassis.depth - b.chassis.depth) < 0.01;
  try {
    const inside = dry(() => applySteps(ids, changes, false)).build;
    if (all(inside, changes) && sameBody(inside)) return { ...base, fits: true, priceDelta: estimateDelta(b, inside), how: 'none' };
    // an unpinned body may grow on its own: that is the fit
    if (!pinned && all(inside, changes)) return { ...base, fits: true, grows: '', priceDelta: estimateDelta(b, inside), how: 'grown' };
    const grown = dry(() => { applySteps(ids, changes, true); const st = r16(); if (useBuilder.getState().build === b && typeof st.growAsOffered === 'function') st.growAsOffered(); }, true).build;
    const grows = all(grown, changes) ? growText(b.chassis, grown.chassis) : '';
    const plan: SwapPlan = { ...base, fits: false, grows, priceDelta: grows ? estimateDelta(b, grown) : 0, refused: !grows, how: grows ? 'grown' : 'refused' };
    if (lookOnly) {
      const look = dry(() => applySteps(ids, lookOnly, false)).build;
      if (all(look, lookOnly) && sameBody(look)) plan.lookOnly = { changes: lookOnly, priceDelta: estimateDelta(b, look) };
    }
    return plan;
  } catch {
    return planSwap(b, ids, t);
  }
}

/**
 * Give the parts in `ids` the template's settings, as ONE undo step, through the store's make-room path
 * (`setParamMakingRoom`, one option at a time: the look first, the size last). `grow` is the yes to a bigger body (the
 * button said "Body grows N mm"); `lookOnly` keeps the part's own size. Says what happened in a toast with Undo.
 */
export function swapPart(id: string, t: PartTemplate, opts: { grow?: boolean; lookOnly?: boolean; ids?: string[]; quiet?: boolean } = {}): SwapOutcome {
  const s = useBuilder.getState();
  const before = s.build;
  const part = before.modules.find((m) => m.id === id);
  if (!part) return { done: false, message: 'That part is no longer there.', missed: [] };
  const ids = opts.ids ?? swapIds(before, id);
  const steps = swapSteps(before, ids, t);
  const changes = opts.lookOnly && steps.lookOnly ? steps.lookOnly : steps.changes;
  applySteps(ids, changes, Boolean(opts.grow));
  // the button said "Body grows N mm": the store took the whole tap back and offers the growth; this tap is the yes
  if (opts.grow && useBuilder.getState().build === before && (useBuilder.getState().lastLayout as { offerGrow?: unknown } | null)?.offerGrow) {
    const st = r16();
    if (typeof st.growAsOffered === 'function') st.growAsOffered();
  }
  const after = useBuilder.getState().build;
  const missed = changes.filter(([k, v]) => k !== FROM_UNIT && k !== FROM_UNIT_NAME && !landed(after, id, k, v)).map(([k]) => k);
  const def = getModuleDef(part.type);
  const name = partName(def?.name ?? 'part', true);
  const plural = ids.length > 1 ? `${name}s` : name;
  const unit = t.unitName.replace(/ style$/, '');
  if (after === before) {
    const why = useBuilder.getState().lastLayout?.message || 'No room for it here.';
    if (!opts.quiet) useUi.getState().showToast(why);
    return { done: false, message: why, missed };
  }
  const labels = missed.map((k) => def?.params.find((p) => p.key === k)?.label.toLowerCase() ?? k);
  const rest = `${plural} now in the style of the ${unit}${opts.lookOnly ? ', on your size' : ''}${labels.length ? ` (kept your ${labels.slice(0, 2).join(' and ')})` : ''}`;
  const grew = grewFirst(before, after, rest);
  const message = grew === rest ? `${rest}${estimateMove(before)}` : grew;
  if (!opts.quiet) showUndoToast(message);
  return { done: true, message, missed };
}

/* ------------------------------------------------------------------ */
/* the picker                                                           */
/* ------------------------------------------------------------------ */

const CSS = `
.part-picker { display: flex; flex-direction: column; gap: 12px; }
.part-picker-head { display: flex; align-items: flex-start; justify-content: space-between; gap: 8px; }
.part-picker-title { font-size: 17px; font-weight: 600; line-height: 1.3; margin: 0; }
.part-picker-sub { font-size: 13px; color: var(--text-2); margin: 2px 0 0; line-height: 1.4; }
.part-picker-search { width: 100%; height: 40px; border-radius: 10px; border: 1px solid var(--border); background: var(--fill); color: var(--text); padding: 0 12px; font: inherit; font-size: 15px; }
.part-picker-search:focus-visible { outline: 2px solid var(--accent); outline-offset: 1px; }
.part-picker-note { font-size: 13px; color: var(--text-2); margin: 0; }
.part-picker-list { display: flex; flex-direction: column; gap: 14px; }
.part-picker-group h5 { display: flex; align-items: baseline; gap: 6px; margin: 0 0 6px; font-size: 13px; font-weight: 600; color: var(--text); }
.part-picker-group h5 span { font-weight: 400; color: var(--text-3, var(--text-2)); }
.part-pick { border: 1px solid var(--border); border-radius: 12px; background: var(--bg); overflow: hidden; }
.part-pick + .part-pick { margin-top: 6px; }
.part-pick[data-open="true"] { border-color: var(--accent); box-shadow: 0 0 0 1px var(--accent) inset; }
.part-pick-row { display: grid; grid-template-columns: 52px 1fr auto; align-items: center; gap: 10px; width: 100%; padding: 8px 10px; text-align: left; background: none; border: 0; color: inherit; font: inherit; cursor: pointer; }
.part-pick-art { width: 52px; height: 52px; border-radius: 8px; background: var(--fill); display: grid; place-items: center; overflow: hidden; }
.part-pick-art svg { max-width: 46px; max-height: 46px; }
.part-pick-name { font-size: 14px; font-weight: 500; line-height: 1.3; }
.part-pick-meta { font-size: 12px; color: var(--text-2); line-height: 1.35; margin-top: 2px; }
.part-pick-tag { font-size: 12px; color: var(--text-2); white-space: nowrap; }
.part-pick-tag[data-kind="yours"] { color: var(--success, var(--text-2)); }
.part-pick-detail { padding: 2px 10px 12px 72px; display: flex; flex-direction: column; gap: 8px; }
.part-pick-line { font-size: 13px; color: var(--text-2); margin: 0; }
.part-pick-line strong { color: var(--text); font-weight: 600; }
.part-pick-actions { display: flex; flex-wrap: wrap; gap: 8px; }
.part-picker-more { align-self: center; }
.part-picker-legal { font-size: 12px; color: var(--text-3, var(--text-2)); margin: 4px 0 0; }
.inspector-from { display: inline-flex; align-items: center; gap: 6px; font-size: 13px; color: var(--text-2); margin-top: 2px; }
.inspector-swap { display: flex; width: 100%; align-items: center; justify-content: space-between; gap: 8px; padding: 10px 12px; margin: 4px 0 12px; border-radius: 12px; border: 1px solid var(--border); background: var(--fill); color: var(--text); font: inherit; font-size: 14px; text-align: left; cursor: pointer; }
.inspector-swap:hover { background: var(--fill-2); }
.inspector-swap span:last-child { color: var(--text-2); font-size: 13px; }
.more-pill { align-self: flex-start; height: 30px; padding: 0 12px; border-radius: 999px; border: 0; background: var(--fill); color: var(--text-2); font: inherit; font-size: 13px; cursor: pointer; margin: 0 0 16px; }
.more-pill:hover { background: var(--fill-2); color: var(--text); }
`;
let styled = false;
/** the picker's styles, once (ui/css belongs to the flow; these few rules travel with the picker) */
export function PartPickerStyle() {
  if (styled && typeof document !== 'undefined' && document.getElementById('parts16-css')) return null;
  styled = true;
  return <style id="parts16-css">{CSS}</style>;
}

const PAGE = 24;

function sizeLine(t: PartTemplate, now: { w: number; d: number }): string {
  if (!(t.w > 0 && t.d > 0)) return '';
  const dw = t.w - now.w; const dd = t.d - now.d;
  const same = Math.abs(dw) < 2 && Math.abs(dd) < 2;
  return `${t.w} × ${t.d} mm${same ? ', your size' : ''}`;
}

function planLine(plan: SwapPlan): string {
  if (plan.same) return 'Your part already has these settings.';
  if (plan.refused) return plan.lookOnly ? 'The full size has no room, even in the largest body.' : 'No room for it, even in the largest body.';
  const price = Math.round(plan.priceDelta) ? ` · ${deltaText(plan.priceDelta)} est.` : '';
  if (plan.fits) return `${plan.how === 'nudged' ? 'Fits: the parts around it move a little' : plan.how === 'tidied' ? 'Fits: the layout is tidied to make room' : 'Fits this body'}${price}`;
  return `Needs the body to grow ${plan.grows}${price}`;
}

/** The picker for one part. `onClose` goes back to the part's options. */
export default function PartPicker({ module, onClose }: { module: PlacedModule; onClose(): void }) {
  const build = useBuilder((s) => s.build);
  const def = getModuleDef(module.type);
  const [list, setList] = useState<PartTemplate[] | null>(null);
  const [failed, setFailed] = useState(false);
  const [query, setQuery] = useState('');
  const [openKey, setOpenKey] = useState<string | null>(null);
  const [limit, setLimit] = useState(PAGE);
  const search = useRef<HTMLInputElement>(null);
  const kindKey = `${module.type}|${String(module.params.function ?? '')}`;
  useEffect(() => {
    let live = true;
    setList(null); setFailed(false);
    loadTemplatesFor(module, useBuilder.getState().build).then((l) => { if (live) setList(l); }).catch(() => { if (live) setFailed(true); });
    return () => { live = false; };
  }, [kindKey]); // eslint-disable-line react-hooks/exhaustive-deps
  useEffect(() => { const t = window.setTimeout(() => search.current?.focus({ preventScroll: true }), 60); return () => window.clearTimeout(t); }, []);
  useEffect(() => {
    const onKey = (e: KeyboardEvent) => { if (e.key === 'Escape') { e.stopPropagation(); onClose(); } };
    window.addEventListener('keydown', onKey, true);
    return () => window.removeEventListener('keydown', onKey, true);
  }, [onClose]);

  const name = partName(def?.name ?? 'part', true);
  const ids = useMemo(() => swapIds(build, module.id), [build, module.id]);
  const now = useMemo(() => {
    const m = build.modules.find((x) => x.id === module.id);
    return m ? footprintOf(m.type, m.params, build, m) : { w: 0, d: 0 };
  }, [build, module.id]);
  const found = useMemo(() => (list ? searchTemplates(list, query) : []), [list, query]);
  const groups = useMemo(() => groupByUnit(found), [found]);
  // the unit this build is in the style of, and the part's own unit, first
  const own = fromUnitOf(module)?.id ?? build.inspiredBy?.id;
  const ordered = useMemo(() => (own ? [...groups.filter((g) => g.unitId === own), ...groups.filter((g) => g.unitId !== own)] : groups), [groups, own]);
  let shown = 0;
  const visible = ordered.filter((g) => { if (shown >= limit) return false; shown += g.templates.length; return true; });
  const total = found.length;

  const open = openKey ? found.find((t) => t.key === openKey) ?? null : null;
  const plan = useMemo(() => (open ? previewSwap(module.id, open, ids) : null), [open, build, ids]); // eslint-disable-line react-hooks/exhaustive-deps

  const take = (t: PartTemplate, how: { grow?: boolean; lookOnly?: boolean }) => {
    const res = swapPart(module.id, t, { ...how, ids });
    if (res.done) { setOpenKey(null); onClose(); }
  };

  return (
    <div className="part-picker" data-part-picker={module.type}>
      <PartPickerStyle />
      <div className="part-picker-head">
        <div>
          <h4 className="part-picker-title">{ids.length > 1 ? `${name}s` : name} from another unit</h4>
          <p className="part-picker-sub">The same part as each real unit has it: its size, its look, its options. {ids.length > 1 ? 'Both decks change together.' : ''}</p>
        </div>
        <button type="button" className="icon-btn" aria-label="Back to the options" title="Back" onClick={onClose}><IconClose size={16} /></button>
      </div>
      <input
        ref={search} className="part-picker-search" type="search" value={query} placeholder="Search units, e.g. FLX4 or Performer"
        aria-label={`Search units for a ${name.toLowerCase()}`} onChange={(e) => { setQuery(e.target.value); setLimit(PAGE); setOpenKey(null); }}
      />
      {!list && !failed && <p className="part-picker-note">Loading the units…</p>}
      {failed && <p className="part-picker-note">The list of units could not be loaded. Check the connection and open this again.</p>}
      {list && total === 0 && (
        <p className="part-picker-note">{list.length === 0 ? `No unit in the library has a ${name.toLowerCase()} like this one.` : `No unit matches “${query}”.`}</p>
      )}
      {list && total > 0 && <p className="part-picker-note">{total === 1 ? '1 version' : `${total} versions`} in {groups.length === 1 ? '1 unit' : `${groups.length} units`}</p>}
      <div className="part-picker-list">
        {visible.map((g) => (
          <section key={g.unitId} className="part-picker-group" aria-label={g.unitName}>
            <h5>{g.unitName}<span>{[g.brand, g.year].filter(Boolean).join(' · ')}{g.unitId === build.inspiredBy?.id ? ' · this unit' : ''}</span></h5>
            {g.templates.map((t) => {
              const isOpen = t.key === openKey;
              const mine = isSameAs(module, t);
              const title = templateTitle(name, t);
              return (
                <div key={t.key} className="part-pick" data-open={isOpen} data-template={t.key}>
                  <button type="button" className="part-pick-row" aria-expanded={isOpen} aria-label={title} onClick={() => setOpenKey(isOpen ? null : t.key)}>
                    <span className="part-pick-art" aria-hidden="true">{def ? <PartPicture def={def} params={t.params} size={46} /> : null}</span>
                    <span>
                      <span className="part-pick-name">{g.templates.length > 1 ? t.summary || title : title}</span>
                      <span className="part-pick-meta" style={{ display: 'block' }}>{[sizeLine(t, now), g.templates.length > 1 ? '' : t.summary, t.count > 1 ? `${t.count} on the unit` : ''].filter(Boolean).join(' · ')}</span>
                    </span>
                    {mine ? <span className="part-pick-tag" data-kind="yours">Yours now</span> : <IconChevronDown size={16} className="chev" data-open={isOpen} />}
                  </button>
                  {isOpen && plan && (
                    <div className="part-pick-detail">
                      <p className="part-pick-line"><strong>{planLine(plan)}</strong></p>
                      {!plan.same && (
                        <div className="part-pick-actions">
                          {plan.fits && <button type="button" className="btn btn-small btn-primary" onClick={() => take(t, {})}>Use this {name.toLowerCase()}</button>}
                          {!plan.fits && plan.lookOnly && (
                            <button type="button" className="btn btn-small btn-primary" onClick={() => take(t, { lookOnly: true })}>
                              Its look, your size{Math.round(plan.lookOnly.priceDelta) ? ` · ${deltaText(plan.lookOnly.priceDelta)} est.` : ''}
                            </button>
                          )}
                          {!plan.fits && !plan.refused && (
                            <button type="button" className={`btn btn-small ${plan.lookOnly ? 'btn-fill' : 'btn-primary'}`} onClick={() => take(t, { grow: true })}>
                              Body grows {plan.grows}{Math.round(plan.priceDelta) ? ` · ${deltaText(plan.priceDelta)} est.` : ''}
                            </button>
                          )}
                        </div>
                      )}
                      {!plan.fits && plan.lookOnly && !plan.refused && <p className="part-pick-line">“Its look, your size” keeps this body as it is.</p>}
                    </div>
                  )}
                </div>
              );
            })}
          </section>
        ))}
      </div>
      {total > shown && <button type="button" className="btn btn-small btn-fill part-picker-more" onClick={() => setLimit((n) => n + PAGE * 2)}>Show more units</button>}
      <p className="part-picker-legal">{LIBRARY_DISCLAIMER}</p>
    </div>
  );
}
