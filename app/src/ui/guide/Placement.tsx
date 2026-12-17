import { useEffect, useRef, useState } from 'react';
import { engravingFootprint, useBuilder } from '../../core/store';
import type { Build, Engraving } from '../../core/types';
import { clientToPlate } from '../../three/drop';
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

/**
 * Engrave step, placement mode: the stage waits for one tap. A ghost of the text follows the pointer over the
 * model (blue on the faceplate, grey off it), a tap or click puts the engraving there, Escape or Cancel leaves.
 * Engravings live on the faceplate (the top) only: the store has no wall for them, so a tap on a wall is refused
 * with a word of explanation.
 */
export function PlacementLayer() {
  const placing = useGuide((s) => s.placing);
  const tap = useTapWord();
  const ghost = useRef<HTMLDivElement>(null);
  const down = useRef<{ x: number; y: number } | null>(null);
  const [miss, setMiss] = useState(false);
  const on = Boolean(placing);

  useEffect(() => {
    if (!on) return;
    setMiss(false);
    // a still view of the whole faceplate, and on a phone the model at full size
    const { width, depth } = useBuilder.getState().build.chassis;
    focusStage({ rect: { x: 0, y: 0, w: width, h: depth }, face: 'top', pad: 12 });
    useUi.getState().expandStage();
    const onKey = (e: KeyboardEvent): void => {
      if (e.key !== 'Escape') return;
      e.stopPropagation();
      useGuide.getState().setPlacing(null);
    };
    window.addEventListener('keydown', onKey, true);
    return () => window.removeEventListener('keydown', onKey, true);
  }, [on]);

  if (!placing) return null;
  const text = placing.text.trim() || 'Your text';

  const plateAt = (cx: number, cy: number): { x: number; y: number } | null => {
    const p = clientToPlate(cx, cy);
    if (!p) return null;
    const { width, depth } = useBuilder.getState().build.chassis;
    return p.x >= 0 && p.x <= width && p.y >= 0 && p.y <= depth ? p : null;
  };
  const move = (e: React.PointerEvent): void => {
    const g = ghost.current;
    if (!g) return;
    g.style.transform = `translate(${e.clientX}px, ${e.clientY}px) translate(-50%, -50%)`;
    g.style.visibility = 'visible';
    g.dataset.on = String(Boolean(plateAt(e.clientX, e.clientY)));
  };
  const place = (cx: number, cy: number): void => {
    const p = plateAt(cx, cy);
    if (!p) { setMiss(true); return; }
    const s = useBuilder.getState();
    const g = useGuide.getState();
    const moving = placing.moveId ? s.build.engravings.find((x) => x.id === placing.moveId) : null;
    if (moving) {
      s.updateEngraving(moving.id, clampToPlate(s.build, { ...moving, x: p.x, y: p.y }));
      s.selectEngraving(moving.id);
    } else {
      const spot = clampToPlate(s.build, { ...NEW, text: placing.text, x: p.x, y: p.y });
      s.addEngraving({ ...spot, text: placing.text });
    }
    g.setPlacing(null);
  };

  return (
    <>
      <div
        className="place-layer" aria-label="Pick the place for the engraving on the model"
        onPointerMove={move}
        onPointerLeave={() => { if (ghost.current) ghost.current.style.visibility = 'hidden'; }}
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
      <div className="place-hint" role="status" data-miss={miss}>
        <span>{miss ? `That is off the faceplate. ${capital(tap)} the top of the unit.` : `${capital(tap)} where you want it`}</span>
        <button type="button" className="place-hint-cancel" onClick={() => useGuide.getState().setPlacing(null)}>Cancel</button>
      </div>
      <div ref={ghost} className="place-ghost" data-on="false" style={{ visibility: 'hidden' }} aria-hidden="true">{text}</div>
    </>
  );
}
