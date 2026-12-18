import { useEffect, useLayoutEffect, useMemo, useRef, useState } from 'react';
import type { ReactNode } from 'react';
import { useBuilder } from '../../core/store';
import { usePlay } from '../../play/store';
import * as shared from '../../three/shared';
import { stageHandles } from '../../three/shared';
import { useTools } from '../command/state';
import type { MenuTarget } from '../command/state';
import { IconDuplicate, IconFit, IconFront, IconPencil, IconPlus, IconRotate, IconSparkle, IconTarget, IconTop, IconTrash } from '../icons';
import { itemsFor, roleOf, runItem, titleFor } from './items';
import type { MenuItem, Role } from './items';

const IconText = () => (
  <svg width="18" height="18" viewBox="0 0 20 20" fill="none" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
    <path d="M5 15.500 10 4l5 11.500M6.800 11.500h6.400" />
  </svg>
);
const IconGrid = () => (
  <svg width="18" height="18" viewBox="0 0 20 20" fill="none" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
    <path d="M3.500 7.500h13M3.500 12.500h13M7.500 3.500v13M12.500 3.500v13" />
  </svg>
);
const IconMove = () => (
  <svg width="18" height="18" viewBox="0 0 20 20" fill="none" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
    <path d="M10 3v14M3 10h14M10 3 8 5M10 3l2 2M10 17l-2-2M10 17l2-2M3 10l2-2M3 10l2 2M17 10l-2-2M17 10l-2 2" />
  </svg>
);
function iconOf(role: Role, id: string): ReactNode {
  switch (role) {
    case 'edit': return <IconPencil size={18} />;
    case 'duplicate': return <IconDuplicate size={18} />;
    case 'delete': return <IconTrash size={18} />;
    case 'arrange': return <IconSparkle size={18} />;
    case 'fit': return <IconFit size={18} />;
    case 'add': return <IconPlus size={18} />;
    case 'engrave': return <IconText />;
    case 'view': return <IconTarget size={18} />;
    case 'rotate': return <IconRotate size={18} />;
    case 'nudge': return <IconGrid />;
    case 'face': return /top/.test(id) ? <IconTop size={18} /> : <IconFront size={18} />;
    case 'move': return <IconMove />;
    default: return <IconSparkle size={18} />;
  }
}

/** The 3D engineer's store (three/shared.ts): `context` is set on right-click and long-press, the UI clears it. */
interface StageContext { kind: MenuTarget['kind']; id?: string; surface?: unknown; x: number; y: number; clientX: number; clientY: number }
interface PointerStore {
  getState(): { context: StageContext | null };
  setState(patch: { context: null }): void;
  subscribe(fn: (s: { context: StageContext | null }) => void): () => void;
}
const stagePointer = (): PointerStore | null => {
  const s = (shared as unknown as { useStagePointer?: unknown }).useStagePointer as PointerStore | undefined;
  return s && typeof s.subscribe === 'function' ? s : null;
};
function clearStageContext(): void {
  const s = stagePointer();
  try { if (s && s.getState().context) s.setState({ context: null }); } catch { /* nothing to clear */ }
}

/**
 * Wires the model to the menu. With the 3D store: its `context` opens the menu. Always: the browser's own menu never
 * opens over the canvas. If the 3D view does not answer a right-click or a long press, the menu opens for the part
 * under the pointer (the hovered one), else for the body.
 */
export function useStageMenu(): void {
  useEffect(() => {
    const store = stagePointer();
    const openFrom = (c: StageContext | null) => {
      if (!c || usePlay.getState().enabled) return;
      useTools.getState().openMenu({ kind: c.kind, id: c.id, surface: c.surface, x: c.x, y: c.y }, c.clientX, c.clientY, null, true);
    };
    // only a new context opens the menu: the store also changes while a surface is hovered
    let last: StageContext | null = store?.getState().context ?? null;
    const off = store ? store.subscribe((s) => { if (s.context === last) return; last = s.context; openFrom(s.context); }) : null;
    const onCanvas = (t: EventTarget | null) => t instanceof Element && t.closest('.stage-canvas') !== null;
    // the 3D view answers first (it knows the exact part and surface point); if it stays silent, the part under
    // the pointer (the hovered one) or the body gets the menu
    const fallback = (x: number, y: number, wait = 80) => {
      window.setTimeout(() => {
        if (useTools.getState().menu || stagePointer()?.getState().context || usePlay.getState().enabled) return;
        const b = useBuilder.getState();
        const id = b.hoveredModuleId;
        useTools.getState().openMenu(id ? { kind: 'part', id } : { kind: 'body', surface: 'top' }, x, y, null, true);
      }, wait);
    };
    const onContext = (e: MouseEvent) => {
      if (!onCanvas(e.target)) return; // everywhere else the browser's own menu opens as usual
      e.preventDefault();
      fallback(e.clientX, e.clientY);
    };
    // long press (touch), only until the 3D store takes over
    let timer = 0;
    let from: { x: number; y: number } | null = null;
    const down = (e: PointerEvent) => {
      if (e.pointerType !== 'touch' || !onCanvas(e.target)) return;
      from = { x: e.clientX, y: e.clientY };
      window.clearTimeout(timer);
      timer = window.setTimeout(() => { if (from) fallback(from.x, from.y, 200); from = null; }, 600);
    };
    const move = (e: PointerEvent) => { if (from && Math.hypot(e.clientX - from.x, e.clientY - from.y) > 8) { from = null; window.clearTimeout(timer); } };
    const up = () => { from = null; window.clearTimeout(timer); };
    document.addEventListener('contextmenu', onContext);
    document.addEventListener('pointerdown', down, true);
    document.addEventListener('pointermove', move, true);
    document.addEventListener('pointerup', up, true);
    document.addEventListener('pointercancel', up, true);
    return () => {
      off?.();
      window.clearTimeout(timer);
      document.removeEventListener('contextmenu', onContext);
      document.removeEventListener('pointerdown', down, true);
      document.removeEventListener('pointermove', move, true);
      document.removeEventListener('pointerup', up, true);
      document.removeEventListener('pointercancel', up, true);
    };
  }, []);
}

function MenuInner({ menu }: { menu: NonNullable<ReturnType<typeof useTools.getState>['menu']> }) {
  const build = useBuilder((s) => s.build);
  const root = useRef<HTMLDivElement>(null);
  const [pos, setPos] = useState<{ left: number; top: number } | null>(null);
  const items = useMemo(() => itemsFor(build, menu.target), [build, menu.target]);
  const title = titleFor(build, menu.target);
  const close = (refocus: boolean) => {
    useTools.getState().closeMenu();
    clearStageContext();
    if (refocus && menu.from?.isConnected) menu.from.focus({ preventScroll: true });
  };

  // kept inside the window, opening up or to the left when the point is near an edge
  useLayoutEffect(() => {
    const el = root.current;
    if (!el) return;
    const w = el.offsetWidth, h = el.offsetHeight, pad = 8;
    let left = menu.from ? menu.clientX - w + 8 : menu.clientX;
    let top = menu.clientY;
    if (left + w > window.innerWidth - pad) left = Math.max(pad, menu.clientX - w);
    if (top + h > window.innerHeight - pad) top = Math.max(pad, (menu.from ? menu.from.getBoundingClientRect().top - 4 : menu.clientY) - h);
    setPos({ left: Math.max(pad, left), top: Math.max(pad, top) });
  }, [menu, items.length]);
  useEffect(() => {
    if (!pos) return;
    root.current?.querySelector<HTMLElement>('.ctx-item:not([aria-disabled="true"])')?.focus({ preventScroll: true });
  }, [pos === null]); // eslint-disable-line react-hooks/exhaustive-deps

  useEffect(() => {
    let armed = false;
    const away = (e: Event) => { if (!root.current?.contains(e.target as Node)) close(false); };
    // a scroll closes the menu only when it moved what the menu hangs from (or, opened on the model, once it has
    // settled): a panel that nudges itself while focus moves into the menu must not close it on the spot (round 9)
    const at = menu.from?.getBoundingClientRect();
    const scrolled = (e: Event) => {
      if (root.current?.contains(e.target as Node)) return;
      if (menu.from && at) {
        const now = menu.from.getBoundingClientRect();
        if (Math.abs(now.top - at.top) < 2 && Math.abs(now.left - at.left) < 2) return;
      } else if (!armed) return;
      close(false);
    };
    const gone = () => close(false);
    const key = (e: KeyboardEvent) => { if (e.key === 'Escape') { e.preventDefault(); e.stopPropagation(); close(true); } };
    document.addEventListener('pointerdown', away, true);
    document.addEventListener('wheel', away, { capture: true, passive: true });
    document.addEventListener('scroll', scrolled, true);
    document.addEventListener('keydown', key, true);
    window.addEventListener('resize', gone);
    window.addEventListener('blur', gone);
    // a camera move (orbit, zoom, a guided flight) closes it: the point it was opened at is no longer under it
    const controls = stageHandles.controls;
    const arm = window.setTimeout(() => { armed = true; }, 250);
    const cam = () => { if (armed) close(false); };
    controls?.addEventListener('controlstart', cam);
    const offView = useBuilder.subscribe((s, prev) => { if (s.view !== prev.view || s.frameNonce !== prev.frameNonce || s.focusNonce !== prev.focusNonce) close(false); });
    return () => {
      window.clearTimeout(arm);
      document.removeEventListener('pointerdown', away, true);
      document.removeEventListener('wheel', away, true);
      document.removeEventListener('scroll', scrolled, true);
      document.removeEventListener('keydown', key, true);
      window.removeEventListener('resize', gone);
      window.removeEventListener('blur', gone);
      controls?.removeEventListener('controlstart', cam);
      offView();
    };
  }, []); // eslint-disable-line react-hooks/exhaustive-deps

  const onKeyDown = (e: React.KeyboardEvent) => {
    const all = Array.from(root.current?.querySelectorAll<HTMLElement>('.ctx-item') ?? []);
    if (!all.length) return;
    const at = all.indexOf(document.activeElement as HTMLElement);
    let next = -1;
    if (e.key === 'ArrowDown') next = (at + 1) % all.length;
    else if (e.key === 'ArrowUp') next = (at + all.length - 1) % all.length;
    else if (e.key === 'Home') next = 0;
    else if (e.key === 'End') next = all.length - 1;
    else if (e.key === 'Tab') { e.preventDefault(); close(true); return; }
    if (next < 0) return;
    e.preventDefault();
    all[next]?.focus();
  };
  const choose = (item: MenuItem) => {
    if (!item.enabled) return; // the reason is on the row
    close(roleOf(item.id) !== 'edit' && roleOf(item.id) !== 'add');
    runItem(item, menu.target);
  };
  const firstDanger = items.findIndex((i) => i.danger);
  return (
    <div
      ref={root} className="ctx-menu" role="menu" aria-label={title} onKeyDown={onKeyDown} onContextMenu={(e) => e.preventDefault()}
      style={pos ? { left: pos.left, top: pos.top } : { left: 0, top: 0, visibility: 'hidden' }}
    >
      <div className="ctx-title" aria-hidden="true">{title}</div>
      {items.map((item, i) => (
        <div key={`${item.id}:${i}`} role="none">
          {i > 0 && (i === firstDanger || item.divider) && <div className="ctx-rule" role="separator" />}
          {item.heading ? <div className="ctx-title ctx-sub" aria-hidden="true">{item.label}</div> : (
            <button
              type="button" role="menuitem" className="ctx-item" data-danger={item.danger || undefined} data-item={item.id}
              aria-disabled={!item.enabled || undefined} tabIndex={-1} onClick={() => choose(item)}
            >
              <span className="ctx-icon" aria-hidden="true">{iconOf(roleOf(item.id), item.id)}</span>
              <span className="ctx-text">
                <span className="ctx-label">{item.label}</span>
                {!item.enabled && item.reason && <span className="ctx-reason">{item.reason}</span>}
              </span>
              {item.keys && item.enabled && <kbd className="kbd" aria-hidden="true">{item.keys}</kbd>}
            </button>
          )}
        </div>
      ))}
    </div>
  );
}

/** The right-click menu: one component for the model, a row's "more" button and the keyboard. */
export default function ContextMenu() {
  const menu = useTools((s) => s.menu);
  useStageMenu();
  if (!menu) return null;
  return <MenuInner key={`${menu.target.kind}:${menu.target.id ?? ''}:${menu.clientX}:${menu.clientY}`} menu={menu} />;
}
