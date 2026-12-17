/**
 * Drag a part from the options panel onto the 3D model.
 * Pointer events (mouse, pen and touch): a press that moves more than 6px becomes a drag, a plain click is untouched.
 */
import type { PointerEvent as ReactPointerEvent } from 'react';
import { createPortal } from 'react-dom';
import { create } from 'zustand';
import { EDGE_MARGIN, GRID, findFreeSpot, snap } from '../core/arrange';
import { rectsOverlap, resolveBuild, resolveModule } from '../core/resolve';
import { useBuilder } from '../core/store';
import type { Build, ModuleDef, PlacedModule, ResolvedBuild } from '../core/types';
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
}
const idle: DragUi = { active: false, label: '', x: 0, y: 0, over: false, poly: null };
export const usePartDrag = create<DragUi>(() => idle);

const THRESHOLD = 6;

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

export interface DropPlan { x: number; y: number; w: number; h: number; deck?: number; channel?: number }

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
      // same rule as the Add button (chosen slot, else the first free one), except that an unchosen deck follows the side of the drop
      const count = def.scope === 'deck' ? 4 : 6;
      const used = new Set<number>();
      for (const m of b.modules) {
        if (m.type !== def.type) continue;
        const n = def.scope === 'deck' ? m.deck : m.channel;
        if (n) used.add(n);
      }
      const firstFree = Array.from({ length: count }, (_, i) => i + 1).find((n) => !used.has(n)) ?? 1;
      let slot = p.picked;
      if (slot == null) {
        const side = hit.x < W / 2 ? 1 : 2;
        slot = def.scope === 'deck' && !(def.unique && used.has(side)) ? side : firstFree;
      }
      if (def.unique && used.has(slot)) return null;
      if (def.scope === 'deck') deck = slot; else channel = slot;
    } else if (def.unique && b.modules.some((m) => m.type === def.type)) return null;
    const draft: PlacedModule = { id: '__drop', type: def.type, x: 0, y: 0, rot: 0, params: {}, deck, channel };
    const bounds = resolveModule(draft, def, b).bounds;
    w = bounds.w; h = bounds.h;
  }

  // centre the footprint on the pointer, keep it on the faceplate, snap to the grid
  const lo = p.kind === 'add' ? EDGE_MARGIN : 0;
  let x = clamp(snap(hit.x - w / 2), lo, Math.floor((W - w - lo) / GRID) * GRID);
  let y = clamp(snap(hit.y - h / 2), lo, Math.floor((D - h - lo) / GRID) * GRID);
  const others = r.modules.filter((m) => m.placed.id !== ignore).map((m) => m.bounds);
  if (others.some((o) => rectsOverlap({ x, y, w, h }, o))) {
    const spot = findFreeSpot(r, w, h, ignore, { x: clamp(hit.x, 0, W), y: clamp(hit.y, 0, D) });
    // no room left: a new part may grow the body (the store does that), a moved part stays where it was
    if (p.kind === 'move' && (spot.x + w > W || spot.y + h > D)) return null;
    x = spot.x; y = spot.y;
  }
  return { x, y, w, h, deck, channel };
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
  if (p.kind === 'move') {
    s.moveModule(p.id, plan.x, plan.y);
    s.select(p.id);
    return true;
  }
  const id = s.addModule(p.def.type, { deck: plan.deck, channel: plan.channel, x: plan.x, y: plan.y });
  if (!id) return false;
  s.setStep('layout');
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

  const refresh = (): void => {
    raf = 0;
    if (!active || cancelled) return;
    const plan = planDrop(payload, lx, ly);
    usePartDrag.setState({ active: true, label, x: lx, y: ly, over: !!plan, poly: plan ? outline(plan) : null });
  };
  const hide = (): void => {
    if (raf) cancelAnimationFrame(raf);
    raf = 0;
    delete document.body.dataset.partDrag;
    usePartDrag.setState(idle);
  };
  const off = (): void => {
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
      active = true;
      window.getSelection()?.removeAllRanges();
      // a sheet that lies over the model would hide the drop target: fade it for the length of the drag
      const sheet = document.querySelector('.sheet')?.getBoundingClientRect();
      const canvas = document.querySelector('.stage-canvas')?.getBoundingClientRect();
      cover = !!sheet && !!canvas
        && Math.min(sheet.right, canvas.right) - Math.max(sheet.left, canvas.left) > 40
        && Math.min(sheet.bottom, canvas.bottom) - Math.max(sheet.top, canvas.top) > 40;
      document.body.dataset.partDrag = cover ? 'cover' : 'on';
      usePartDrag.setState({ active: true, label, x: lx, y: ly, over: false, poly: null });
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
        <svg className="part-drag-outline" width="100%" height="100%">
          <polygon points={d.poly} />
        </svg>
      )}
      <div className="part-drag-chip" data-over={d.over} style={{ transform: `translate3d(${Math.round(d.x + 14)}px, ${Math.round(d.y + 16)}px, 0)` }}>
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
  if (!active) return null;
  return (
    <div className="stage-drop" data-over={over}>
      <p className="stage-drop-hint" role="status">{over ? 'Drop to place' : 'Drag onto the model'}</p>
    </div>
  );
}
