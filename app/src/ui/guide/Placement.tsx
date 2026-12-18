import { useEffect, useRef, useState } from 'react';
import { MIN_ENGRAVE_SURFACE, clampToSurface, engravingSizeLimits, surfaceId, surfaceOf, surfacesOf } from '../../core/defaults';
import type { SurfaceInfo } from '../../core/defaults';
import { engravingFootprint, useBuilder } from '../../core/store';
import type { Build, Engraving } from '../../core/types';
import { clientToSurface } from '../../three/drop';
import { useTapWord, capital } from '../pointerWords';
import { useUi } from '../uiState';
import { focusStage } from './focus';
import { useGuide } from './state';

/** Size and spacing a new engraving starts with (the same as core's newEngraving). */
const NEW = { size: 10, letterSpacing: 0.12 } as const;
const EDGE = 6;

/** Keeps the whole text on the faceplate, a small margin from the edge. */
export function clampToPlate(build: Build, e: Pick<Engraving, 'x' | 'y' | 'size' | 'text' | 'letterSpacing'> & Partial<Pick<Engraving, 'font' | 'rot'>>): { x: number; y: number } {
  const { width, depth } = build.chassis;
  const box = engravingFootprint(e);
  const hw = Math.min(box.w / 2, width / 2 - EDGE), hh = Math.min(box.h / 2, depth / 2 - EDGE);
  const round = (n: number): number => Math.round(n * 2) / 2;
  return {
    x: round(Math.min(Math.max(e.x, EDGE + hw), width - EDGE - hw)),
    y: round(Math.min(Math.max(e.y, EDGE + hh), depth - EDGE - hh)),
  };
}

/** The centre of a text kept on a wall, a side or a part face, the whole word on it where it can be. */
function onSurface(s: { w: number; h: number; round?: boolean }, e: Pick<Engraving, 'x' | 'y' | 'size' | 'text' | 'letterSpacing'> & Partial<Pick<Engraving, 'font' | 'rot'>>): { x: number; y: number } {
  const box = engravingFootprint(e);
  const edge = Math.min(4, s.h / 8);
  const hw = Math.min(box.w / 2 + edge, s.w / 2), hh = Math.min(box.h / 2 + edge, s.h / 2);
  const p = clampToSurface(s, Math.min(Math.max(e.x, hw), s.w - hw), Math.min(Math.max(e.y, hh), s.h - hh));
  return { x: Math.round(p.x * 2) / 2, y: Math.round(p.y * 2) / 2 };
}

export interface Spot { id: string; label: string; x: number; y: number }

/**
 * Quick places for an engraving, worked out from this build: the corners and edges of the faceplate (the far edge
 * is "top", the edge nearest the DJ is "front"), and beside the platter or jog wheel when there is one.
 */
export function engravingSpots(build: Build, e: Engraving, wheel?: { x: number; y: number; w: number; h: number; name: string } | null): Spot[] {
  const { width, depth } = build.chassis;
  const at = (x: number, y: number): { x: number; y: number } => clampToPlate(build, { ...e, x, y });
  const spots: Spot[] = [
    { id: 'tl', label: 'Top left', ...at(0, 0) },
    { id: 'tc', label: 'Top centre', ...at(width / 2, 0) },
    { id: 'tr', label: 'Top right', ...at(width, 0) },
    { id: 'fl', label: 'Front left', ...at(0, depth) },
    { id: 'fc', label: 'Front centre', ...at(width / 2, depth) },
    { id: 'fr', label: 'Front right', ...at(width, depth) },
  ];
  if (wheel) {
    const box = engravingFootprint(e);
    const cx = wheel.x + wheel.w / 2;
    const below = wheel.y + wheel.h + 3 + box.h / 2, above = wheel.y - 3 - box.h / 2;
    // under the wheel when there is room before the front edge, otherwise above it
    const y = below + box.h / 2 + EDGE <= depth ? below : above;
    spots.push({ id: 'wheel', label: `By the ${wheel.name}`, ...at(cx, y) });
  }
  // two spots that land on the same place (a tiny faceplate) are one chip
  return spots.filter((s, i) => spots.findIndex((o) => Math.abs(o.x - s.x) < 1 && Math.abs(o.y - s.y) < 1) === i);
}

/* ---- which surface is under the pointer (round 8) ---- */

interface SurfaceHit { info: SurfaceInfo; x: number; y: number }

/**
 * The surface under a client position and the point on it, in that surface's own millimetres.
 * three/drop.ts answers for the top and the walls (`face`), and for the sides and large parts once the 3D engineer's
 * `surface` field is there; until then a point on the top that lies on a large part (a platter, a jog) is that part.
 */
function surfaceAt(cx: number, cy: number): SurfaceHit | null {
  const build = useBuilder.getState().build;
  const raw = clientToSurface(cx, cy) as ({ face?: string; surface?: unknown; x: number; y: number } | null);
  if (!raw) return null;
  const list = surfacesOf(build);
  const named = raw.surface !== undefined ? surfaceId(surfaceOf({ surface: raw.surface })) : raw.face ?? 'top';
  let info = list.find((s) => s.id === named) ?? null;
  let { x, y } = raw;
  if (!info) return null;
  if (info.id === 'rear' && raw.surface === undefined) x = info.w - x; // the wall frame of drop.ts runs from the DJ's left; an engraving's runs from the viewer's left
  if (info.id === 'top') {
    const { width, depth } = build.chassis;
    if (x < 0 || x > width || y < 0 || y > depth) return null;
    for (const p of list) {
      if (p.kind !== 'part' || p.x0 === undefined || p.y0 === undefined) continue;
      const lx = x - p.x0, ly = y - p.y0;
      const inside = p.round ? Math.hypot(lx - p.w / 2, ly - p.h / 2) <= p.w / 2 : lx >= 0 && lx <= p.w && ly >= 0 && ly <= p.h;
      if (inside) { info = p; x = lx; y = ly; break; }
    }
  }
  if (x < -1 || x > info.w + 1 || y < -1 || y > info.h + 1) return null;
  return { info, x, y };
}

/** Tells the 3D stage which surface to light up (three/shared `useStagePointer.hoverSurface`, when it is there). */
let stagePointer: Promise<{ setState(p: { hoverSurface: unknown }): void } | null> | null = null;
function lightSurface(info: SurfaceInfo | null): void {
  useGuide.getState().setHoverSurface(info ? info.id : null);
  stagePointer ??= import('../../three/shared').then((m) => (m as unknown as { useStagePointer?: { setState(p: { hoverSurface: unknown }): void } }).useStagePointer ?? null).catch(() => null);
  void stagePointer.then((store) => { try { store?.setState({ hoverSurface: info ? info.surface : null }); } catch { /* the stage is not ready */ } });
}

/**
 * Engraving chapter, placement mode: the stage waits for one tap. A ghost of the text follows the pointer over the
 * model and names the surface under it (blue on a surface that takes text, grey off the unit or on one too small);
 * a tap or click puts the engraving there, Escape or Cancel leaves.
 */
export function PlacementLayer() {
  const placing = useGuide((s) => s.placing);
  const tap = useTapWord();
  const ghost = useRef<HTMLDivElement>(null);
  const down = useRef<{ x: number; y: number } | null>(null);
  const [miss, setMiss] = useState('');
  const on = Boolean(placing);
  const wanted = placing?.surface;

  useEffect(() => {
    if (!on) return;
    setMiss('');
    // no surface picked yet: a still view of the whole faceplate. A picked surface already has the camera on it.
    if (!wanted) {
      const { width, depth } = useBuilder.getState().build.chassis;
      focusStage({ rect: { x: 0, y: 0, w: width, h: depth }, face: 'top', pad: 12 });
    }
    useUi.getState().expandStage();
    const onKey = (e: KeyboardEvent): void => {
      if (e.key !== 'Escape') return;
      e.stopPropagation();
      useGuide.getState().setPlacing(null);
    };
    window.addEventListener('keydown', onKey, true);
    return () => { window.removeEventListener('keydown', onKey, true); lightSurface(null); };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [on]);

  if (!placing) return null;
  const text = placing.text.trim() || 'Your text';
  const usable = (h: SurfaceHit | null): boolean => Boolean(h) && h!.info.w >= MIN_ENGRAVE_SURFACE.w && h!.info.h >= MIN_ENGRAVE_SURFACE.h;

  const move = (e: React.PointerEvent): void => {
    const g = ghost.current;
    if (!g) return;
    const hit = surfaceAt(e.clientX, e.clientY);
    g.style.transform = `translate(${e.clientX}px, ${e.clientY}px) translate(-50%, -50%)`;
    g.style.visibility = 'visible';
    g.dataset.on = String(usable(hit));
    g.dataset.where = hit ? hit.info.label : '';
    lightSurface(usable(hit) ? hit!.info : null);
  };
  const place = (cx: number, cy: number): void => {
    const hit = surfaceAt(cx, cy);
    if (!hit) { setMiss(`That is off the unit. ${capital(tap)} a surface of the model.`); return; }
    if (!usable(hit)) { setMiss(`The ${hit.info.label.toLowerCase()} is too small for text. ${capital(tap)} a bigger surface.`); return; }
    const s = useBuilder.getState();
    const g = useGuide.getState();
    const info = hit.info;
    const [lo, hi] = engravingSizeLimits({ w: info.w, h: info.h });
    const moving = placing.moveId ? s.build.engravings.find((x) => x.id === placing.moveId) : null;
    if (moving) {
      const size = Math.min(Math.max(moving.size, lo), hi);
      const spot = info.id === 'top' ? clampToPlate(s.build, { ...moving, x: hit.x, y: hit.y }) : onSurface(info, { ...moving, size, x: hit.x, y: hit.y });
      s.updateEngraving(moving.id, { surface: info.surface, size, ...spot });
      s.selectEngraving(moving.id);
    } else {
      const size = Math.min(Math.max(NEW.size, lo), hi);
      const draft = { ...NEW, size, text: placing.text, x: hit.x, y: hit.y };
      const spot = info.id === 'top' ? clampToPlate(s.build, draft) : onSurface(info, draft);
      s.addEngraving({ ...spot, size, surface: info.surface, text: placing.text });
    }
    g.setPlacing(null);
  };

  return (
    <>
      <div
        className="place-layer" aria-label="Pick the place for the engraving on the model"
        onPointerMove={move}
        onPointerLeave={() => { if (ghost.current) ghost.current.style.visibility = 'hidden'; lightSurface(null); }}
        onPointerDown={(e) => { down.current = { x: e.clientX, y: e.clientY }; move(e); e.stopPropagation(); }}
        onPointerUp={(e) => e.stopPropagation()}
        // the click is the last event of a tap: placing here lets the new card's text field keep the cursor
        onClick={(e) => {
          const d = down.current;
          down.current = null;
          if (!d || Math.hypot(e.clientX - d.x, e.clientY - d.y) < 12) place(e.clientX, e.clientY);
        }}
        onWheel={(e) => e.stopPropagation()}
      />
      <div className="place-hint" role="status" data-miss={Boolean(miss)}>
        <span>{miss || `${capital(tap)} where you want it`}</span>
        <button type="button" className="place-hint-cancel" onClick={() => useGuide.getState().setPlacing(null)}>Cancel</button>
      </div>
      <div ref={ghost} className="place-ghost" data-on="false" style={{ visibility: 'hidden' }} aria-hidden="true">{text}</div>
    </>
  );
}
