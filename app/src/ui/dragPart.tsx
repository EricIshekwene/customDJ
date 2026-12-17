/**
 * Drag a part from the options panel onto the 3D model.
 * Pointer events (mouse, pen and touch): a press that moves more than 6px becomes a drag, a plain click is untouched.
 */
import type { PointerEvent as ReactPointerEvent } from 'react';
import { createPortal } from 'react-dom';
import { create } from 'zustand';
import { EDGE_MARGIN, GRID, findFreeSpot, snap } from '../core/arrange';
import { MAX_CHANNELS, MAX_DECKS } from '../core/defaults';
import { rectsOverlap, resolveBuild } from '../core/resolve';
import { dropSpot, planAdd, useBuilder } from '../core/store';
import type { Build, ModuleDef, ResolvedBuild } from '../core/types';
import { estimateMove, plainName, showUndoToast } from './Toast';
import { useUi } from './uiState';

export type DragPayload =
  /** a new part from the catalog; `picked` is the deck or channel the user chose by hand, if any */
  | { kind: 'add'; def: ModuleDef; picked: number | null }
  /** a part that is already on the faceplate */
  | { kind: 'move'; id: string };

interface DragUi {
  active: boolean;
  label: string;
  x: number;
  y: number;
  /** pointer is over the 3D view and the part can land there */
  over: boolean;
  /** landing footprint in client pixels, as an SVG points string */
  poly: string | null;
  /** ok = lands under the pointer, snapped = lands on the nearest free spot (line from the pointer), blocked = no room, the drop is refused */
  state: 'ok' | 'snapped' | 'blocked';
  /** landing position in faceplate millimetres (top-left of the footprint) */
  mm: { x: number; y: number } | null;
  /** centre of the landing footprint in client pixels (end of the snap line) */
  to: { x: number; y: number } | null;
  hint: string;
}
const idle: DragUi = { active: false, label: '', x: 0, y: 0, over: false, poly: null, state: 'ok', mm: null, to: null, hint: '' };
export const usePartDrag = create<DragUi>(() => idle);

const THRESHOLD = 6;
/** touch: hold this long (ms) without moving before a row turns into a drag, so a swipe still scrolls the list */
const LONG_PRESS = 320;

/* the 3D helper lives in the lazy 3D chunk: fetch it on the first press, it is there long before the drop */
type DropMaths = typeof import('../three/drop');
let maths: DropMaths | null = null;
const loadMaths = (): void => { if (!maths) void import('../three/drop').then((m) => { maths = m; }).catch(() => { /* 3D view not available */ }); };

let resolvedFor: Build | null = null;
let resolvedCache: ResolvedBuild | null = null;
function resolvedNow(b: Build): ResolvedBuild {
  if (resolvedFor !== b || !resolvedCache) { resolvedFor = b; resolvedCache = resolveBuild(b); }
  return resolvedCache;
}

const clamp = (v: number, lo: number, hi: number): number => Math.min(Math.max(v, lo), Math.max(lo, hi));

export interface DropPlan {
  x: number; y: number; w: number; h: number; deck?: number; channel?: number;
  state: 'ok' | 'snapped' | 'blocked';
  /** why a blocked plan is refused (shown as the hint and as the toast) */
  reason?: string;
}

/** Decks (or channels) ordered by how close the drop is to the middle of the parts that already belong to each. */
function slotsByDistance(r: ResolvedBuild, scope: 'deck' | 'channel', hx: number, hy: number, W: number): number[] {
  const sum = new Map<number, { x: number; y: number; n: number }>();
  for (const m of r.modules) {
    if (m.def.scope !== scope) continue;
    const n = (scope === 'deck' ? m.placed.deck : m.placed.channel) ?? 1;
    const g = sum.get(n) ?? { x: 0, y: 0, n: 0 };
    g.x += m.bounds.x + m.bounds.w / 2; g.y += m.bounds.y + m.bounds.h / 2; g.n++;
    sum.set(n, g);
  }
  const side = hx < W / 2 ? 1 : 2;
  if (scope === 'deck') {
    // nothing to compare with: left half is deck 1, right half deck 2
    if (sum.size === 0) return [side, side === 1 ? 2 : 1];
    if (sum.size === 1) {
      const [only, g] = [...sum.entries()][0];
      const sameHalf = (g.x / g.n < W / 2) === (hx < W / 2);
      const other = only === 1 ? 2 : 1;
      return sameHalf ? [only, other] : [other, only];
    }
  }
  return [...sum.entries()]
    .map(([n, g]) => ({ n, d: Math.hypot(g.x / g.n - hx, (g.y / g.n - hy) * 0.5) }))
    .sort((a, b) => a.d - b.d)
    .map((e) => e.n);
}

/** Where the dragged part would land for a pointer at (cx, cy): null when the pointer is not over the model or the part cannot be added. */
export function planDrop(p: DragPayload, cx: number, cy: number): DropPlan | null {
  if (!maths) return null;
  const under = document.elementFromPoint(cx, cy);
  if (!under || !under.closest('.stage-canvas')) return null;
  const hit = maths.clientToPlate(cx, cy);
  if (!hit) return null;
  const b = useBuilder.getState().build;
  const r = resolvedNow(b);
  const W = b.chassis.width, D = b.chassis.depth;

  let w: number, h: number, ignore: string | undefined, deck: number | undefined, channel: number | undefined;
  if (p.kind === 'move') {
    const m = r.modules.find((x) => x.placed.id === p.id);
    if (!m) return null;
    w = m.bounds.w; h = m.bounds.h; ignore = p.id;
  } else {
    const def = p.def;
    if (def.scope === 'deck' || def.scope === 'channel') {
      // the deck (or channel) follows the drop position: the nearest group of parts that already belong to one
      const count = def.scope === 'deck' ? MAX_DECKS : MAX_CHANNELS;
      const used = new Set<number>();
      for (const m of b.modules) {
        if (m.type !== def.type) continue;
        const n = def.scope === 'deck' ? m.deck : m.channel;
        if (n) used.add(n);
      }
      const order = slotsByDistance(r, def.scope, hit.x, hit.y, W);
      // one-per-deck part and every deck near the drop has it: a deck chosen by hand on the card may start a new one, nothing else does
      let slot = def.unique ? order.find((n) => !used.has(n)) : order[0];
      if (slot == null && p.picked != null && !used.has(p.picked)) slot = p.picked;
      if (slot == null && order.length === 0) slot = Array.from({ length: count }, (_, i) => i + 1).find((n) => !used.has(n));
      if (slot == null) {
        const noun = def.scope === 'deck' ? 'deck' : 'channel';
        return { x: snap(hit.x - 20), y: snap(hit.y - 20), w: 40, h: 40, state: 'blocked', reason: `Every ${noun} here already has ${plainName(def.name).toLowerCase()}. Pick a new ${noun} on its card first.` };
      }
      if (def.scope === 'deck') deck = slot; else channel = slot;
    } else if (def.unique && b.modules.some((m) => m.type === def.type)) return null;
    // the same plan addModule uses (settings and mirroring copied from the sibling deck or channel), so the
    // outline has the footprint of the part that lands
    const plan = planAdd(b, def.type, { deck, channel }, r);
    if (!plan) return null;
    w = plan.w; h = plan.h; deck = plan.deck; channel = plan.channel;
  }

  // centre the footprint on the pointer, keep it on the faceplate, snap to the grid
  const lo = p.kind === 'add' ? EDGE_MARGIN : 0;
  const x = clamp(snap(hit.x - w / 2), lo, Math.floor((W - w - lo) / GRID) * GRID);
  const y = clamp(snap(hit.y - h / 2), lo, Math.floor((D - h - lo) / GRID) * GRID);
  // a drop never grows the body: a part that is larger than the faceplate is refused
  if (x + w > W || y + h > D) return { x, y, w, h, deck, channel, state: 'blocked', reason: 'Too big for this body. Make the body larger first.' };
  // the landing spot comes from the core (dropSpot), the same check addModule runs on a drop: free, on the plate,
  // snapped to the nearest free spot when that is close by
  const spot = dropSpot(r, w, h, hit.x - w / 2, hit.y - h / 2, ignore, lo);
  if (spot) return { x: spot.x, y: spot.y, w, h, deck, channel, state: spot.snapped ? 'snapped' : 'ok' };
  const others = r.modules.filter((m) => m.placed.id !== ignore).map((m) => m.bounds);
  const free = findFreeSpot(r, w, h, ignore, { x: clamp(hit.x, 0, W), y: clamp(hit.y, 0, D) });
  const inside = free.x >= 0 && free.y >= 0 && free.x + w <= W && free.y + h <= D
    && !others.some((o) => rectsOverlap({ x: free.x, y: free.y, w, h }, o));
  return {
    x, y, w, h, deck, channel, state: 'blocked',
    reason: inside ? 'No room here. Drop on a free area.' : p.kind === 'add' ? 'The faceplate is full. Tap Add and the body grows to fit.' : 'No free space for it on the faceplate.',
  };
}




function outline(plan: DropPlan): string | null {
  if (!maths) return null;
  const pts: string[] = [];
  for (const [px, py] of [[plan.x, plan.y], [plan.x + plan.w, plan.y], [plan.x + plan.w, plan.y + plan.h], [plan.x, plan.y + plan.h]]) {
    const c = maths.plateToClient(px, py);
    if (!c) return null;
    pts.push(`${c.x.toFixed(1)},${c.y.toFixed(1)}`);
  }
  return pts.join(' ');
}

function commitDrop(p: DragPayload, plan: DropPlan): boolean {
  const s = useBuilder.getState();
  if (plan.state === 'blocked') {
    useUi.getState().showToast(plan.reason ?? 'No room here. Drop on a free area.');
    return false;
  }
  if (p.kind === 'move') {
    const name = resolvedNow(s.build).modules.find((m) => m.placed.id === p.id)?.def.name ?? 'Part';
    s.moveModule(p.id, plan.x, plan.y);
    s.select(p.id);
    showUndoToast(`Moved ${plainName(name)}`);
    return true;
  }
  const before = s.build;
  const id = s.addModule(p.def.type, { deck: plan.deck, channel: plan.channel, x: plan.x, y: plan.y });
  if (!id) {
    // the core refused (no room at that spot): say why, nothing was added
    useUi.getState().showToast(useBuilder.getState().lastLayout?.message || 'No room here. Drop on a free area.');
    return false;
  }
  s.setStep('layout');
  const where = plan.deck != null ? ` to deck ${plan.deck}` : plan.channel != null ? ` to channel ${plan.channel}` : '';
  // plain part name, a real minus sign, and no "+$0 est." when the estimate did not move
  showUndoToast(`Added ${plainName(p.def.name)}${where}${estimateMove(before)}`);
  return true;
}

/** swallow the click that the browser sends after a drag ends on its start element */
function swallowClick(): void {
  const stop = (e: Event): void => { e.stopPropagation(); e.preventDefault(); off(); };
  const off = (): void => { window.removeEventListener('click', stop, true); window.clearTimeout(t); };
  const t = window.setTimeout(off, 350);
  window.addEventListener('click', stop, true);
}

/** Call from onPointerDown of anything that stands for a part. Does nothing until the pointer has moved 6px. */
export function beginPartDrag(e: ReactPointerEvent, payload: DragPayload, label: string): void {
  if (e.button !== 0 || !e.isPrimary) return;
  loadMaths();
  const pid = e.pointerId;
  const sx = e.clientX, sy = e.clientY;
  let active = false, cancelled = false, cover = false, raf = 0, lx = sx, ly = sy;
  // touch: a swipe on the row scrolls the list. A drag starts from the drag handle (the icon) or after a long press.
  const touch = e.pointerType === 'touch';
  const onHandle = !!(e.target as HTMLElement).closest?.('.catalog-icon, .module-icon, [data-drag-handle]');
  let armed = !touch || onHandle, timer = 0;

  const refresh = (): void => {
    raf = 0;
    if (!active || cancelled) return;
    const plan = planDrop(payload, lx, ly);
    usePartDrag.setState({
      active: true, label, x: lx, y: ly, over: !!plan && plan.state !== 'blocked', poly: plan ? outline(plan) : null,
      state: plan?.state ?? 'ok', mm: plan ? { x: plan.x, y: plan.y } : null,
      to: plan && plan.state === 'snapped' && maths ? maths.plateToClient(plan.x + plan.w / 2, plan.y + plan.h / 2) : null,
      hint: plan?.reason ?? '',
    });
  };
  const start = (): void => {
    active = true;
    window.getSelection()?.removeAllRanges();
    // a sheet that lies over the model would hide the drop target: fade it for the length of the drag
    const sheet = document.querySelector('.sheet')?.getBoundingClientRect();
    const canvas = document.querySelector('.stage-canvas')?.getBoundingClientRect();
    cover = !!sheet && !!canvas
      && Math.min(sheet.right, canvas.right) - Math.max(sheet.left, canvas.left) > 40
      && Math.min(sheet.bottom, canvas.bottom) - Math.max(sheet.top, canvas.top) > 40;
    document.body.dataset.partDrag = cover ? 'cover' : 'on';
    usePartDrag.setState({ ...idle, active: true, label, x: lx, y: ly });
  };
  // once a touch drag is live the page must not pan under it
  const noPan = (ev: TouchEvent): void => { if (active && !cancelled && ev.cancelable) ev.preventDefault(); };
  const hide = (): void => {
    if (raf) cancelAnimationFrame(raf);
    raf = 0;
    delete document.body.dataset.partDrag;
    usePartDrag.setState(idle);
  };
  const off = (): void => {
    window.clearTimeout(timer);
    window.removeEventListener('touchmove', noPan);
    window.removeEventListener('pointermove', move, true);
    window.removeEventListener('pointerup', up, true);
    window.removeEventListener('pointercancel', abort, true);
    window.removeEventListener('blur', abort);
    window.removeEventListener('keydown', key, true);
  };
  const move = (ev: PointerEvent): void => {
    if (ev.pointerId !== pid || cancelled) return;
    lx = ev.clientX; ly = ev.clientY;
    if (!active) {
      if (Math.hypot(lx - sx, ly - sy) <= THRESHOLD) return;
      // touch that moved before the long press ran out: it is a scroll, leave it to the browser
      if (!armed) { off(); return; }
      start();
    }
    ev.preventDefault();
    if (!raf) raf = requestAnimationFrame(refresh);
  };
  const up = (ev: PointerEvent): void => {
    if (ev.pointerId !== pid) return;
    off();
    if (!active) return;
    swallowClick();
    if (cancelled) return;
    const plan = planDrop(payload, ev.clientX, ev.clientY);
    hide();
    if (plan && commitDrop(payload, plan) && cover) useUi.getState().closeSheets();
  };
  const abort = (): void => { off(); if (active) hide(); };
  const key = (ev: KeyboardEvent): void => {
    if (ev.key !== 'Escape' || !active || cancelled) return;
    // cancel the drag only (the sheet stays open); the pointer is still down, so keep listening for its release
    ev.preventDefault();
    ev.stopImmediatePropagation();
    cancelled = true;
    hide();
  };
  if (touch) {
    window.addEventListener('touchmove', noPan, { passive: false });
    if (!armed) timer = window.setTimeout(() => {
      if (active || cancelled) return;
      armed = true;
      start();
      try { navigator.vibrate?.(8); } catch { /* not supported */ }
      if (!raf) raf = requestAnimationFrame(refresh);
    }, LONG_PRESS);
  }
  window.addEventListener('pointermove', move, true);
  window.addEventListener('pointerup', up, true);
  window.addEventListener('pointercancel', abort, true);
  window.addEventListener('blur', abort);
  window.addEventListener('keydown', key, true);
}

/** Floating chip and landing outline. Mounted once (by the stage area), drawn on document.body. */
export function PartDragLayer() {
  const d = usePartDrag();
  if (!d.active || typeof document === 'undefined') return null;
  return createPortal(
    <div className="part-drag-layer" aria-hidden="true">
      {d.poly && (
        <svg className="part-drag-outline" data-state={d.state} data-x={d.mm?.x} data-y={d.mm?.y} width="100%" height="100%">
          {d.to && <line className="part-drag-link" x1={d.x} y1={d.y} x2={d.to.x} y2={d.to.y} />}
          <polygon points={d.poly} />
          {d.to && <circle className="part-drag-dot" cx={d.to.x} cy={d.to.y} r="3.5" />}
        </svg>
      )}
      <div className="part-drag-chip" data-over={d.over} data-state={d.poly ? d.state : undefined} style={{ transform: `translate3d(${Math.round(d.x + 14)}px, ${Math.round(d.y + 16)}px, 0)` }}>
        {d.label}
      </div>
    </div>,
    document.body,
  );
}

/** Drop state of the 3D view: ring, tint and a short hint. Lives inside .stage. */
export function StageDropState() {
  const active = usePartDrag((s) => s.active);
  const over = usePartDrag((s) => s.over);
  const state = usePartDrag((s) => s.state);
  const hint = usePartDrag((s) => s.hint);
  const shown = usePartDrag((s) => !!s.poly);
  if (!active) return null;
  const blocked = shown && state === 'blocked';
  return (
    <div className="stage-drop" data-over={over} data-state={blocked ? 'blocked' : undefined}>
      <p className="stage-drop-hint" role="status">{blocked ? hint || 'No room here' : over ? (state === 'snapped' ? 'Drop to place in the nearest free spot' : 'Drop to place') : 'Drag onto the model'}</p>
    </div>
  );
}
