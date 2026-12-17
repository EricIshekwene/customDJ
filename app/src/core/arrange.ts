import { getModuleDef } from './registry';
import { resolveBuild } from './resolve';
import type { Build, PlacedModule, ResolvedBuild } from './types';

/** Gap kept between modules and to the chassis edge, mm. */
export const MODULE_GAP = 6;
export const EDGE_MARGIN = 10;
export const GRID = 2;

export const snap = (v: number, grid = GRID): number => Math.round(v / grid) * grid;

/** Margin kept between an engraving centre and the faceplate edge, mm. */
export const ENGRAVING_MARGIN = 6;

/**
 * A free top-left position for a w×h footprint inside the current chassis, on the 2 mm grid.
 * With `near` (a point on the faceplate) the free spot whose centre is closest to it wins, otherwise the first
 * one scanning rows from the back-left. The usual gap to neighbours is tried first, then tighter fits, so a
 * module dropped back into the exact hole it came from always lands there.
 * Only when nothing fits inside the chassis: below everything (the caller grows the chassis).
 */
export function findFreeSpot(
  r: ResolvedBuild, w: number, h: number, ignoreId?: string, near?: { x: number; y: number },
): { x: number; y: number } {
  const { width, depth } = r.build.chassis;
  const others = r.modules.filter((m) => m.placed.id !== ignoreId).map((m) => m.bounds);
  const x0 = Math.ceil(EDGE_MARGIN / GRID) * GRID;
  for (const gap of [MODULE_GAP, MODULE_GAP / 2, 0]) {
    let best: { x: number; y: number } | null = null;
    let bestDist = Infinity;
    for (let y = x0; y + h <= depth - EDGE_MARGIN; y += GRID) {
      // neighbours that can touch this row at all
      const rowHits = others.filter((o) => y < o.y + o.h + gap && y + h + gap > o.y);
      for (let x = x0; x + w <= width - EDGE_MARGIN; x += GRID) {
        const hit = rowHits.find((o) => x < o.x + o.w + gap && x + w + gap > o.x);
        if (hit) {
          // jump past the blocking neighbour, staying on the grid
          const skip = Math.ceil((hit.x + hit.w + gap - x) / GRID) * GRID;
          if (skip > GRID) x += skip - GRID;
          continue;
        }
        if (!near) return { x, y };
        const dist = (x + w / 2 - near.x) ** 2 + (y + h / 2 - near.y) ** 2;
        if (dist < bestDist) { bestDist = dist; best = { x, y }; }
      }
    }
    if (best) return best;
  }
  const bottom = others.reduce((m, o) => Math.max(m, o.y + o.h), EDGE_MARGIN - MODULE_GAP);
  return { x: x0, y: snap(bottom + MODULE_GAP) };
}

const clamp = (v: number, lo: number, hi: number): number => Math.min(Math.max(v, lo), Math.max(lo, hi));

/** Grow (never shrink below content) the chassis so every module fits with the edge margin; also shifts modules that sit at negative coords. Engravings move with the modules and are kept on the faceplate. */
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
    engravings: (build.engravings ?? []).map((e) => {
      const x = clamp(e.x + dx, ENGRAVING_MARGIN, width - ENGRAVING_MARGIN);
      const y = clamp(e.y + dy, ENGRAVING_MARGIN, depth - ENGRAVING_MARGIN);
      return x === e.x && y === e.y ? e : { ...e, x, y };
    }),
  };
}

/** true when two builds have the same chassis size, module positions and rotations, and engraving positions */
export function sameLayout(a: Build, b: Build): boolean {
  if (a === b) return true;
  if (a.chassis.width !== b.chassis.width || a.chassis.depth !== b.chassis.depth) return false;
  if (a.modules.length !== b.modules.length || a.engravings.length !== b.engravings.length) return false;
  for (let i = 0; i < a.modules.length; i++) {
    const m = a.modules[i]; const n = b.modules[i];
    if (m.id !== n.id || m.x !== n.x || m.y !== n.y || m.rot !== n.rot) return false;
  }
  for (let i = 0; i < a.engravings.length; i++) {
    const e = a.engravings[i]; const f = b.engravings[i];
    if (e.id !== f.id || e.x !== f.x || e.y !== f.y) return false;
  }
  return true;
}

interface Item { m: PlacedModule; w: number; h: number }
interface RowSpec { items: Item[]; wrap: boolean; valign: 'top' | 'bottom' | 'center' }
interface Packed { w: number; h: number; at: Map<string, { x: number; y: number }> }

function measure(build: Build, m: PlacedModule): Item {
  const def = getModuleDef(m.type);
  if (!def) return { m, w: 40, h: 40 };
  const params: Record<string, string | number | boolean> = {};
  for (const p of def.params) params[p.key] = m.params[p.key] ?? p.default;
  const l = def.layout(params, { base: build.base, deck: m.deck, channel: m.channel, mirrored: m.mirrored });
  return m.rot === 90 || m.rot === 270 ? { m, w: l.d, h: l.w } : { m, w: l.w, h: l.d };
}

const rowWidth = (items: Item[]): number => items.reduce((s, i) => s + i.w, 0) + MODULE_GAP * Math.max(0, items.length - 1);

/** Pack rows top to bottom into a zone. Non-wrapping rows set the zone width; wrapping rows break into lines that fit it. */
function packZone(rows: RowSpec[]): Packed {
  const live = rows.filter((r) => r.items.length > 0);
  const at = new Map<string, { x: number; y: number }>();
  if (live.length === 0) return { w: 0, h: 0, at };
  const fixed = live.filter((r) => !r.wrap).map((r) => rowWidth(r.items));
  const widest = Math.max(...live.flatMap((r) => r.items.map((i) => i.w)));
  const W = Math.max(widest, ...fixed);
  let y = 0;
  for (const row of live) {
    const lines: Item[][] = [];
    if (!row.wrap) lines.push(row.items);
    else {
      let line: Item[] = [];
      for (const it of row.items) {
        if (line.length && rowWidth([...line, it]) > W + 0.5) { lines.push(line); line = []; }
        line.push(it);
      }
      if (line.length) lines.push(line);
    }
    for (const line of lines) {
      const lh = Math.max(...line.map((i) => i.h));
      let x = (W - rowWidth(line)) / 2;
      for (const it of line) {
        const dy = row.valign === 'top' ? 0 : row.valign === 'bottom' ? lh - it.h : (lh - it.h) / 2;
        at.set(it.m.id, { x, y: y + dy });
        x += it.w + MODULE_GAP;
      }
      y += lh + MODULE_GAP;
    }
  }
  return { w: W, h: y - MODULE_GAP, at };
}

const row = (wrap: boolean, valign: RowSpec['valign'] = 'center'): RowSpec => ({ items: [], wrap, valign });

/**
 * Conventional auto-layout, the way real gear is laid out:
 *  - decks on the outside (odd decks left, even decks right), mixer in the middle;
 *  - inside a deck: screen on top, then hot cues / search / loop, then jog with the tempo fader on its right,
 *    then stems, then play/cue bottom-left with the pads beside them;
 *  - inside the mixer: screen, browse and FX on top, channel strips side by side, crossfader centred at the front;
 *  - a player keeps its browse knob and screen with the deck;
 *  - zones are aligned at the front edge, then the body is fitted around everything.
 */
export function autoArrange(build: Build): Build {
  const deckItems = new Map<number, Item[]>();
  let center: Item[] = [];
  for (const m of build.modules) {
    const def = getModuleDef(m.type);
    const it = measure(build, m); // rotated modules keep their rotation and are measured as rotated
    if (def?.scope === 'deck') {
      const d = m.deck ?? 1;
      if (!deckItems.has(d)) deckItems.set(d, []);
      deckItems.get(d)!.push(it);
    } else center.push(it);
  }
  const decks = [...deckItems.keys()].sort((a, b) => a - b);

  // a player keeps browse / screen / single controls with its (first) deck
  const withDeck: Item[] = [];
  if (build.base === 'player' && decks.length > 0) {
    const stays = (t: string): boolean => t === 'browse' || t === 'main-display' || t.startsWith('single-');
    withDeck.push(...center.filter((i) => stays(i.m.type)));
    center = center.filter((i) => !stays(i.m.type));
  }

  const packDeck = (items: Item[], extra: Item[]): Packed => {
    const rows = [row(true, 'bottom'), row(true, 'center'), row(false, 'bottom'), row(true, 'center'), row(false, 'bottom'), row(true, 'center')];
    const tallTransport = items.some((i) => i.m.type === 'transport' && i.h > i.w * 1.5);
    const hasPads = items.some((i) => i.m.type === 'pads');
    const by = (t: string): Item[] => items.filter((i) => i.m.type === t);
    rows[0].items.push(...by('deck-display'), ...extra.filter((i) => i.m.type === 'main-display'), ...extra.filter((i) => i.m.type === 'browse'));
    rows[1].items.push(...by('hotcues'), ...by('search'), ...by('loop'), ...by('deck-select'), ...by('tempo').filter((i) => i.w > i.h));
    // a tall (stacked) play/cue column sits to the left of the jog when there are no pads to sit beside
    if (tallTransport && !hasPads) rows[2].items.push(...by('transport'));
    rows[2].items.push(...by('jog'), ...by('tempo').filter((i) => i.w <= i.h));
    rows[3].items.push(...by('stems'));
    if (!(tallTransport && !hasPads)) rows[4].items.push(...by('transport'));
    rows[4].items.push(...by('pads'));
    const known = new Set(['deck-display', 'hotcues', 'search', 'loop', 'deck-select', 'tempo', 'jog', 'stems', 'transport', 'pads']);
    rows[5].items.push(...items.filter((i) => !known.has(i.m.type)), ...extra.filter((i) => i.m.type.startsWith('single-')));
    return packZone(rows);
  };

  const packCenter = (items: Item[]): Packed => {
    const rows = [row(true, 'bottom'), row(true, 'center'), row(false, 'bottom'), row(false, 'center'), row(true, 'center')];
    const by = (t: string): Item[] => items.filter((i) => i.m.type === t);
    const tall = (i: Item): boolean => i.h > 110;
    rows[0].items.push(...by('main-display'));
    rows[1].items.push(...by('browse'), ...by('fx-unit').filter((i) => !tall(i)), ...by('mic').filter((i) => !tall(i) && i.w > i.h));
    const strips = by('channel-strip').sort((a, b) => (a.m.channel ?? 0) - (b.m.channel ?? 0));
    const fxTall = by('fx-unit').filter(tall);
    rows[2].items.push(...by('mic').filter((i) => !(i.w > i.h)), ...strips, ...by('master'), ...by('master-meter'), ...fxTall);
    rows[3].items.push(...by('crossfader'));
    const known = new Set(['main-display', 'browse', 'fx-unit', 'mic', 'channel-strip', 'master', 'master-meter', 'crossfader']);
    rows[4].items.push(...items.filter((i) => !known.has(i.m.type)));
    return packZone(rows);
  };

  const left = decks.filter((d) => d % 2 === 1).sort((a, b) => b - a); // 3, 1
  const right = decks.filter((d) => d % 2 === 0); // 2, 4
  const zones: Packed[] = [];
  left.forEach((d) => zones.push(packDeck(deckItems.get(d)!, d === decks[0] ? withDeck : [])));
  if (center.length) zones.push(packCenter(center));
  right.forEach((d) => zones.push(packDeck(deckItems.get(d)!, d === decks[0] ? withDeck : [])));

  const maxH = Math.max(0, ...zones.map((z) => z.h));
  const pos = new Map<string, { x: number; y: number }>();
  let cursorX = EDGE_MARGIN;
  for (const z of zones) {
    if (z.w === 0) continue;
    const oy = EDGE_MARGIN + (maxH - z.h); // align zones at the front edge
    for (const [id, p] of z.at) pos.set(id, { x: cursorX + p.x, y: oy + p.y });
    cursorX += z.w + MODULE_GAP * 2;
  }
  const modules = build.modules.map((m) => {
    const p = pos.get(m.id);
    return p ? { ...m, x: snap(p.x), y: snap(p.y) } : m;
  });
  return fitChassis({ ...build, modules }, true);
}
