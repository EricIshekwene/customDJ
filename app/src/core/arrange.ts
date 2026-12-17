import { getModuleDef } from './registry';
import { resolveBuild, rectsOverlap } from './resolve';
import type { Build, PlacedModule, Rect, ResolvedBuild } from './types';

/** Gap kept between modules and to the chassis edge, mm. */
export const MODULE_GAP = 6;
export const EDGE_MARGIN = 10;
export const GRID = 2;

export const snap = (v: number, grid = GRID): number => Math.round(v / grid) * grid;

/** First free top-left position for a w×h footprint, scanning rows; falls back to below everything. */
export function findFreeSpot(r: ResolvedBuild, w: number, h: number, ignoreId?: string): { x: number; y: number } {
  const { width, depth } = r.build.chassis;
  const others = r.modules.filter((m) => m.placed.id !== ignoreId).map((m) => m.bounds);
  const step = 10;
  for (let y = EDGE_MARGIN; y + h <= depth - EDGE_MARGIN; y += step) {
    for (let x = EDGE_MARGIN; x + w <= width - EDGE_MARGIN; x += step) {
      const rect: Rect = { x, y, w, h };
      if (!others.some((o) => rectsOverlap(rect, o, MODULE_GAP))) return { x: snap(x), y: snap(y) };
    }
  }
  const bottom = others.reduce((m, o) => Math.max(m, o.y + o.h), EDGE_MARGIN);
  return { x: EDGE_MARGIN, y: snap(bottom + MODULE_GAP) };
}

/** Grow (never shrink below content) the chassis so every module fits with the edge margin; also shifts modules that sit at negative coords. */
export function fitChassis(build: Build, shrink = true): Build {
  const r = resolveBuild(build);
  if (r.modules.length === 0) return build;
  const minX = Math.min(...r.modules.map((m) => m.bounds.x));
  const minY = Math.min(...r.modules.map((m) => m.bounds.y));
  const dx = minX < EDGE_MARGIN || shrink ? EDGE_MARGIN - minX : 0;
  const dy = minY < EDGE_MARGIN || shrink ? EDGE_MARGIN - minY : 0;
  const maxX = Math.max(...r.modules.map((m) => m.bounds.x + m.bounds.w)) + dx;
  const maxY = Math.max(...r.modules.map((m) => m.bounds.y + m.bounds.h)) + dy;
  const width = snap(shrink ? maxX + EDGE_MARGIN : Math.max(build.chassis.width, maxX + EDGE_MARGIN), 2);
  const depth = snap(shrink ? maxY + EDGE_MARGIN : Math.max(build.chassis.depth, maxY + EDGE_MARGIN), 2);
  return {
    ...build,
    chassis: { ...build.chassis, width, depth },
    modules: build.modules.map((m) => ({ ...m, x: snap(m.x + dx), y: snap(m.y + dy) })),
  };
}

interface Zone { key: string; modules: PlacedModule[] }

/**
 * Conventional auto-layout: decks on the outside, mixer in the middle (controllers),
 * each zone packed top-to-bottom in a sensible order, then the chassis is fitted around it.
 */
export function autoArrange(build: Build): Build {
  const order = (m: PlacedModule): number => {
    const t = m.type;
    const table: Record<string, number> = {
      'main-display': 0, 'deck-display': 1, browse: 2, 'fx-unit': 3, 'deck-select': 4, search: 5, loop: 6, hotcues: 7,
      jog: 10, tempo: 11, stems: 20, pads: 21, transport: 22,
      mic: 30, master: 31, 'master-meter': 32, 'channel-strip': 40, crossfader: 50,
    };
    return table[t] ?? 25;
  };
  const deckZones = new Map<number, Zone>();
  const center: Zone = { key: 'center', modules: [] };
  for (const m of build.modules) {
    const def = getModuleDef(m.type);
    if (def?.scope === 'deck') {
      const d = m.deck ?? 1;
      if (!deckZones.has(d)) deckZones.set(d, { key: `deck${d}`, modules: [] });
      deckZones.get(d)!.modules.push(m);
    } else center.modules.push(m);
  }
  const decks = [...deckZones.keys()].sort((a, b) => a - b);
  const left = decks.filter((d) => d % 2 === 1).sort((a, b) => b - a); // 3,1
  const right = decks.filter((d) => d % 2 === 0); // 2,4
  const zones: Zone[] = [...left.map((d) => deckZones.get(d)!), center, ...right.map((d) => deckZones.get(d)!)].filter((z) => z.modules.length);

  const sizeOf = (m: PlacedModule): { w: number; h: number } => {
    const def = getModuleDef(m.type);
    if (!def) return { w: 40, h: 40 };
    const params: Record<string, string | number | boolean> = {};
    for (const p of def.params) params[p.key] = m.params[p.key] ?? p.default;
    const l = def.layout(params, { base: build.base, deck: m.deck, channel: m.channel, mirrored: m.mirrored });
    return m.rot === 90 || m.rot === 270 ? { w: l.d, h: l.w } : { w: l.w, h: l.d };
  };

  const placed: PlacedModule[] = [];
  let cursorX = EDGE_MARGIN;
  for (const zone of zones) {
    const mods = [...zone.modules].sort((a, b) => order(a) - order(b));
    const isCenter = zone.key === 'center';
    // centre zone: channel strips side by side in one row; everything else stacked in rows that wrap at zone width
    const sizes = mods.map(sizeOf);
    const strips = mods.filter((m) => m.type === 'channel-strip').sort((a, b) => (a.channel ?? 0) - (b.channel ?? 0));
    const stripW = strips.reduce((s, m) => s + sizeOf(m).w + MODULE_GAP, 0);
    const zoneW = Math.max(...sizes.map((s) => s.w), isCenter ? stripW - MODULE_GAP : 0, 60);
    let x = cursorX; let y = EDGE_MARGIN; let rowH = 0;
    for (const m of mods) {
      const s = sizeOf(m);
      if (x > cursorX && x + s.w > cursorX + zoneW + 0.5) { x = cursorX; y += rowH + MODULE_GAP; rowH = 0; }
      placed.push({ ...m, x: snap(x), y: snap(y) });
      x += s.w + MODULE_GAP; rowH = Math.max(rowH, s.h);
    }
    cursorX += zoneW + MODULE_GAP * 2;
  }
  return fitChassis({ ...build, modules: placed }, true);
}
