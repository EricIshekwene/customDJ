/**
 * LINKS14 (round 14): the named links of LINKED-PARTS.md 4.1. Each one is stateless: it spots its own breaches and
 * repairs one at a time, or (follow links) keeps a dependent in step with the change itself.
 *
 *   required: on-body (corners counted), controls-clear, band-whole-parts, walls, height-needs, tilt-limit
 *   follow:   band-hugs, mirror-partner, deck-group, strip-set, deck-has-strip
 *   steps:    panels-follow, engravings, style-left (round 13's SETTLE_STEPS, kept as they were, in core/links/index)
 *
 * A repair never changes what `ctx.protects` names (the current edit and the pins) and moves the target with the
 * HIGHEST `ctx.rankOf` (the lowest priority). Repairs and follows are called from `settle` (core/links/index.ts).
 *
 * NOTE: imports from core/store are call-time only (the store imports `settle`): never use them at the top level.
 */
import { arrangeKeepingBody, fitChassisRaw, settleWalls, snap } from '../arrange';
import { bodyNeeds } from '../body';
import { MAX_CHANNELS, maxTilt, onTopSurface, wallSize } from '../defaults';
import { getModuleDef } from '../registry';
import { pushApart } from '../room';
import { engravingBox } from '../spots';
import { controlsCollide } from '../rules/fit';
import { rectsOverlap, resolveBuild, resolveModule } from '../resolve';
import { addModuleToBuild } from '../store';
import type { Breach, Build, Edit, EditKind, PlacedModule, Rect, ResolvedBuild, ResolvedModule } from '../types';
import { bandCuts, bandStops } from './band';
import { partCornerClip } from './corner';
import { bandEdge, wholeOnBand } from './edge';
import type { Link, SettleCtx, Watch } from './types';

/** a link as settle runs it: `cheap` ones also run during a slider scrub; `follow` acts on the change (before -> made) */
export interface LinkSpec extends Link {
  /** geometry only (no rules, no layout search): runs on every scrub frame */
  cheap?: boolean;
  /** only for these edit kinds (default: whenever it watches what changed) */
  on?: ReadonlyArray<EditKind>;
  /** follow links: keep the dependents in step with what the edit changed; null = nothing to do */
  follow?(before: Build, made: Build, ctx: SettleCtx): { build: Build; said: string; ids: string[] } | null;
}

/* ------------------------------------------------------------------ */
/* Shared helpers                                                       */
/* ------------------------------------------------------------------ */

const EPS = 0.01;
const resolvedCache = new WeakMap<Build, ResolvedBuild>();
/** resolveBuild, remembered per build object (settle asks for the same build several times) */
export function resolved(b: Build): ResolvedBuild {
  let r = resolvedCache.get(b);
  if (!r) { r = resolveBuild(b); resolvedCache.set(b, r); }
  return r;
}

const top = (r: ResolvedBuild): ResolvedModule[] => r.modules.filter((m) => m.face === 'top');
const scope = (type: string): string | undefined => getModuleDef(type)?.scope;
const nameOf = (r: ResolvedBuild, id: string): string => {
  const m = r.modules.find((x) => x.placed.id === id);
  if (!m) return 'A part';
  let d = m.def.scope === 'deck' ? ` (deck ${m.placed.deck ?? 1})` : m.def.scope === 'channel' ? ` (channel ${m.placed.channel ?? 1})` : '';
  // R7-12: two parts of the same name read as two ("button grid (1) runs into the button grid (2)")
  if (!d) {
    const same = r.modules.filter((x) => x.placed.type === m.placed.type);
    if (same.length > 1) {
      d = m.placed.deck !== undefined ? ` (deck ${m.placed.deck})` : m.placed.channel !== undefined ? ` (channel ${m.placed.channel})` : ` (${same.indexOf(m) + 1})`;
    }
  }
  return `${m.def.name}${d}`;
};
const lower = (s: string): string => s.charAt(0).toLowerCase() + s.slice(1);

/** move parts by (dx, dy) each; the same build when nothing moves */
function shift(b: Build, moves: Map<string, { dx: number; dy: number }>): Build {
  let changed = false;
  const modules = b.modules.map((m) => {
    const d = moves.get(m.id);
    if (!d || (Math.abs(d.dx) < EPS && Math.abs(d.dy) < EPS)) return m;
    changed = true;
    return { ...m, x: snapHalf(m.x + d.dx), y: snapHalf(m.y + d.dy) };
  });
  return changed ? { ...b, modules } : b;
}
const snapHalf = (v: number): number => Math.round(v * 2) / 2;

/**
 * the part may be moved by a repair: not the current edit's part, not a pinned place (R7-1: only where it sits counts;
 * a pin of its colour or size never stops it moving, and a place pinned in a later chapter gives way: `settleCtx`)
 */
const movable = (b: Build, ctx: SettleCtx, id: string): boolean => !ctx.protects(b, `part:${id}.place`);
/** R7-2: the edit is "Put it back in line" on an override */
const isPutBack = (e: Edit): boolean => !!e.field?.startsWith('override:');
/** the body's width and depth may change */
const bodyFree = (b: Build, ctx: SettleCtx): boolean => !ctx.protects(b, 'body.size');
const sameSize = (a: Build, b: Build): boolean => Math.abs(a.chassis.width - b.chassis.width) < EPS && Math.abs(a.chassis.depth - b.chassis.depth) < EPS;
const editHas = (e: Edit, id: string): boolean => !!e.ids?.includes(id);
/** the edit changes the body's outline (width, depth, corner) */
const bodyEdit = (e: Edit): boolean => e.kind === 'size' || (e.kind === 'chassis' && ['width', 'depth', 'corner'].includes(e.field ?? ''));

/** the parts whose place an edit changed (bounds moved, or resized): id -> [before, after] */
function movedParts(before: Build, made: Build): Map<string, [Rect, Rect]> {
  const out = new Map<string, [Rect, Rect]>();
  const r0 = resolved(before); const r1 = resolved(made);
  const was = new Map(r0.modules.map((m) => [m.placed.id, m]));
  for (const m of r1.modules) {
    const o = was.get(m.placed.id);
    if (!o || o.placed === m.placed) continue;
    const a = o.bounds, c = m.bounds;
    if (Math.abs(a.x - c.x) > EPS || Math.abs(a.y - c.y) > EPS || Math.abs(a.w - c.w) > EPS || Math.abs(a.h - c.h) > EPS) out.set(m.placed.id, [a, c]);
  }
  return out;
}

/* ------------------------------------------------------------------ */
/* Required links: the unit stays buildable                             */
/* ------------------------------------------------------------------ */

/** the room a top part has: the faceplate less its rounded corners */
function offBody(m: ResolvedModule, b: Build): boolean {
  const { width, depth } = b.chassis;
  const { x, y, w, h } = m.bounds;
  if (x < -EPS || y < -EPS || x + w > width + EPS || y + h > depth + EPS) return true;
  return partCornerClip(b.chassis, m) > EPS;
}

/** where a part goes to be back on the body: the nearest place inside, clear of the rounded corners */
function insideSpot(b: Build, m: ResolvedModule): { dx: number; dy: number } {
  const rect = m.bounds;
  const { width, depth } = b.chassis;
  let dx = 0, dy = 0;
  if (rect.x < 0) dx = -rect.x; else if (rect.x + rect.w > width) dx = width - rect.x - rect.w;
  if (rect.y < 0) dy = -rect.y; else if (rect.y + rect.h > depth) dy = depth - rect.y - rect.h;
  // a round corner: step in along both axes until it clears (at most the radius)
  for (let i = 0; i < 64; i++) {
    const r = { ...rect, x: rect.x + dx, y: rect.y + dy };
    const at = { bounds: r, primitives: m.primitives.map((p) => ({ ...p, fx: p.fx + dx, fy: p.fy + dy })) };
    if (partCornerClip(b.chassis, at) <= EPS) break;
    const cx = r.x + r.w / 2 < width / 2 ? 1 : -1; const cy = r.y + r.h / 2 < depth / 2 ? 1 : -1;
    dx += cx; dy += cy;
  }
  return { dx, dy };
}

/** the faceplate panels and the top engravings follow a shift of the whole layout */
function shiftPanels(b: Build, dx: number, dy: number): Build {
  const { width, depth } = b.chassis;
  const along = (pos: number, size: number, d: number, full: number): [number, number] => {
    const lo = pos <= EPS, hi = pos + size >= full - EPS;
    if (lo && hi) return [pos, size];
    if (lo) return [pos, Math.max(1, size + d)];
    if (hi) return [pos + d, Math.max(1, size - d)];
    return [pos + d, size];
  };
  const sections = b.chassis.sections?.map((c) => {
    const [x, w] = along(c.x, c.w, dx, width); const [y, h] = along(c.y, c.h, dy, depth);
    return x === c.x && y === c.y && w === c.w && h === c.h ? c : { ...c, x, y, w, h };
  });
  const engravings = b.engravings.map((e) => (onTopSurface(e) ? { ...e, x: e.x + dx, y: e.y + dy } : e));
  return { ...b, chassis: { ...b.chassis, sections }, engravings };
}

/** every top part moved together (at most `most` mm each way) so the layout is back on the body; null when it cannot be */
/** mm a scrub frame may shift the whole layout to keep it on the body (the 2 mm grid's drift when it re-centres) */
const SCRUB_DRIFT = 4;
function shiftInside(b: Build, r: ResolvedBuild, ctx: SettleCtx, most = Infinity): { build: Build; said: string } | null {
  const parts = top(r);
  if (parts.length === 0 || parts.some((m) => !movable(b, ctx, m.placed.id))) return null;
  const x0 = Math.min(...parts.map((m) => m.bounds.x)), y0 = Math.min(...parts.map((m) => m.bounds.y));
  const x1 = Math.max(...parts.map((m) => m.bounds.x + m.bounds.w)), y1 = Math.max(...parts.map((m) => m.bounds.y + m.bounds.h));
  const { width, depth } = b.chassis;
  if (x1 - x0 > width + EPS || y1 - y0 > depth + EPS) return null;
  // the smallest shift (half-mm steps) that clears the edges and the round corners, within the room the box has
  const lo = { x: -x0, y: -y0 }, hi = { x: width - x1, y: depth - y1 };
  const cands: Array<[number, number]> = [];
  const span = (a: number, c: number): number[] => {
    const out: number[] = [];
    const z0 = Math.min(Math.max(0, a), c);
    const z = z0 < 0 ? Math.floor(z0 * 2) / 2 : Math.ceil(z0 * 2) / 2;
    for (let d = 0; d <= 40; d += 0.5) { for (const v of d ? [z + d, z - d] : [z]) if (v >= a - EPS && v <= c + EPS) out.push(v); }
    return out;
  };
  for (const dx of span(lo.x, hi.x)) for (const dy of span(lo.y, hi.y)) cands.push([dx, dy]);
  cands.sort((p, q) => Math.abs(p[0]) + Math.abs(p[1]) - Math.abs(q[0]) - Math.abs(q[1]));
  for (const [dx, dy] of cands.slice(0, 400)) {
    if ((dx === 0 && dy === 0) || Math.abs(dx) > most || Math.abs(dy) > most) continue;
    const clear = parts.every((m) => {
      const at = { bounds: { ...m.bounds, x: m.bounds.x + dx, y: m.bounds.y + dy }, primitives: m.primitives.map((p) => ({ ...p, fx: p.fx + dx, fy: p.fy + dy })) };
      const q = at.bounds;
      return q.x >= -EPS && q.y >= -EPS && q.x + q.w <= width + EPS && q.y + q.h <= depth + EPS && partCornerClip(b.chassis, at) <= EPS;
    });
    if (!clear) continue;
    const moved = shift(b, new Map(parts.map((m) => [m.placed.id, { dx, dy }])));
    if (moved === b || resolved(moved).modules.some((m) => m.face === 'top' && offBody(m, moved))) continue;
    // the panels move with their parts (a panel at an edge keeps that edge and stretches), top engravings too
    const ddx = moved.modules.find((m) => parts[0].placed.id === m.id)!.x - parts[0].placed.x;
    const ddy = moved.modules.find((m) => parts[0].placed.id === m.id)!.y - parts[0].placed.y;
    return { build: shiftPanels(moved, ddx, ddy), said: 'The parts moved over to stay on the body' };
  }
  return null;
}

const onBody: LinkSpec = {
  id: 'on-body', strength: 'required', cheap: true, watches: ['size', 'parts', 'params'],
  breaches(b, r) {
    const off = top(r).filter((m) => offBody(m, b)).map((m) => m.placed.id).sort();
    return off.map((id) => ({ link: 'on-body', ids: [id], says: `${nameOf(r, id)} hangs off the body` }));
  },
  repair(b, breach, ctx) {
    const id = breach.ids[0];
    const r = resolved(b);
    const m = r.modules.find((x) => x.placed.id === id);
    if (!m) return null;
    // a body edit (width, depth, corner): on release the whole layout shifts back inside when it still fits; during
    // a scrub only the few mm the re-centring drifts (SCRUB_DRIFT), so a frame that would leave a part off is refused
    // (the slider stops there and a scrub out and back stays reversible); otherwise the caller clamps or refuses it
    if (bodyEdit(ctx.edit)) return ctx.edit.scrub && ctx.edit.field === 'corner' ? null : shiftInside(b, r, ctx, ctx.edit.scrub ? SCRUB_DRIFT : Infinity);
    // a drag is clamped onto the body: the nearest buildable value of the edit itself; "Put it back in line" on a part
    // that hangs off brings it back on the same way (R7-2)
    const isEditMove = (ctx.edit.kind === 'move' && editHas(ctx.edit, id)) || (isPutBack(ctx.edit) && editHas(ctx.edit, id));
    // a scrub frame never grows the body or moves another part (it would not come back): the frame is refused
    if (ctx.edit.scrub && !isEditMove) return null;
    // the body grows to hold a part that changed (a bigger jog at the edge), unless the person set the body
    if (!isEditMove && bodyFree(b, ctx)) {
      const grown = fitChassisRaw(b, false);
      if (grown !== b && !resolved(grown).modules.some((x) => x.face === 'top' && offBody(x, grown))) {
        return { build: grown, said: `The body grew to hold the ${lower(nameOf(r, id))}` };
      }
    }
    // otherwise a part that is free to move comes back on, at the nearest place inside
    if (!isEditMove && !movable(b, ctx, id)) return null;
    const d = insideSpot(b, m);
    const out = shift(b, new Map([[id, d]]));
    return out === b ? null : { build: out, said: `${nameOf(r, id)} moved back onto the body` };
  },
};

/** two parts whose controls collide (walls: whose rectangles overlap), lowest id first */
function clashes(r: ResolvedBuild): Array<[string, string]> {
  const out: Array<[string, string]> = [];
  for (const face of ['top', 'front', 'rear'] as const) {
    const list = r.modules.filter((m) => m.face === face);
    for (let i = 0; i < list.length; i++) for (let j = i + 1; j < list.length; j++) {
      const a = list[i], c = list[j];
      if (!rectsOverlap(a.bounds, c.bounds, -EPS)) continue;
      if (face === 'top' && !controlsCollide(a, c)) continue;
      out.push(a.placed.id < c.placed.id ? [a.placed.id, c.placed.id] : [c.placed.id, a.placed.id]);
    }
  }
  return out;
}

/**
 * R7-11: settle tries the repair of every open breach on the same build in one fix round; the layout searches behind
 * it (pushApart, arrangeKeepingBody) give the same answer for the same build, so they are remembered per build object.
 */
const arrangedCache = new WeakMap<Build, Build | null>();
function arrangedKeeping(b: Build): Build | null {
  if (arrangedCache.has(b)) return arrangedCache.get(b)!;
  let out: Build | null = null;
  try { out = arrangeKeepingBody(b); } catch { out = null; }
  arrangedCache.set(b, out);
  return out;
}
const pushedCache = new WeakMap<Build, WeakMap<Build, Map<string, Build | null>>>();
function pushedApart(from: Build, b: Build, ids: string[]): Build | null {
  let byFrom = pushedCache.get(b);
  if (!byFrom) { byFrom = new WeakMap(); pushedCache.set(b, byFrom); }
  let memo = byFrom.get(from);
  if (!memo) { memo = new Map(); byFrom.set(from, memo); }
  const key = ids.join(',');
  if (memo.has(key)) return memo.get(key)!;
  let out: Build | null = null;
  try { out = pushApart(from, b, ids); } catch { out = null; }
  memo.set(key, out);
  return out;
}

const controlsClear: LinkSpec = {
  id: 'controls-clear', strength: 'required', cheap: true, watches: ['parts', 'params', 'walls', 'height', 'band'],
  breaches(_b, r) {
    return clashes(r).map(([a, c]) => ({ link: 'controls-clear', ids: [a, c], says: `${nameOf(r, a)} runs into the ${lower(nameOf(r, c))}` }));
  },
  repair(b, breach, ctx) {
    const [a, c] = breach.ids;
    // a dragged part stops short of another part (nothing is pushed around under the pointer), and so does any
    // slider frame: pushing parts apart is a release-time repair (the scrub stays cheap; the frame is refused)
    if (ctx.edit.scrub || (ctx.edit.kind === 'move' && (editHas(ctx.edit, a) || editHas(ctx.edit, c)))) return null;
    const ma = movable(b, ctx, a), mc = movable(b, ctx, c);
    if (!ma && !mc) return null;
    // the one that stays: the one a repair may not move, else the one with the lower rank (the higher priority)
    const keep = !ma ? a : !mc ? c : ctx.rankOf(`part:${a}`) <= ctx.rankOf(`part:${c}`) ? a : c;
    const mover = keep === a ? c : a;
    const r = resolved(b);
    // two parts on a wall (a lower body squeezed them): the wall parts are laid again inside the wall
    const wall = r.modules.find((m) => m.placed.id === a)?.face;
    if (wall === 'front' || wall === 'rear') {
      for (const relay of [false, true]) {
        let out: Build | null = null;
        try { out = settleWalls(b, relay); } catch { out = null; }
        if (out && out !== b && !clashes(resolved(out)).some(([x, y]) => x === a && y === c) && (bodyFree(b, ctx) || sameSize(out, b))) {
          return { build: out, said: 'Parts on the walls moved apart' };
        }
      }
      return null;
    }
    let out: Build | null = null;
    // the parts the edit changed grow about their centre (a bigger jog), the others give way ("Put it back in line"
    // changed none: only the one that stays keeps its place)
    const edited = isPutBack(ctx.edit) ? [] : (ctx.edit.ids ?? []);
    const changed = [...new Set([keep, ...edited.filter((id) => b.modules.some((m) => m.id === id))])];
    // "Put it back in line" (R7-2): the pair was already overlapping before, which pushApart would leave alone; it
    // makes room as if the part that gives way had just arrived
    const from = isPutBack(ctx.edit) ? { ...b, modules: b.modules.filter((m) => m.id !== mover) } : ctx.before;
    out = pushedApart(from, b, changed);
    // a body the person set keeps its size: tidy inside it instead
    if (out && !sameSize(out, b) && !bodyFree(b, ctx)) out = ctx.quick ? null : arrangedKeeping(b);
    if (!out || out === b) return null;
    // the repair may not move a protected part
    const r1 = resolved(out);
    const was = new Map(r.modules.map((m) => [m.placed.id, m.bounds]));
    for (const m of r1.modules) {
      const o = was.get(m.placed.id);
      if (!o || (Math.abs(o.x - m.bounds.x) <= EPS && Math.abs(o.y - m.bounds.y) <= EPS)) continue;
      // a part the edit resized keeps its centre (that is still the value asked); any other protected part stays put
      if (ctx.edit.kind === 'param' && editHas(ctx.edit, m.placed.id)) continue;
      if (!movable(b, ctx, m.placed.id)) return null;
    }
    return { build: out, said: `The ${lower(nameOf(r, mover))} moved to make room` };
  },
};

const walls: LinkSpec = {
  id: 'walls', strength: 'required', cheap: true, watches: ['walls', 'size', 'parts', 'height', 'params', 'band'],
  breaches(b, r) {
    const out: Breach[] = [];
    for (const face of ['front', 'rear'] as const) {
      const parts = r.modules.filter((m) => m.face === face);
      if (parts.length === 0) continue;
      const s = wallSize(b.chassis, face);
      for (const m of parts) {
        const { x, y, w, h } = m.bounds;
        if (x >= s.x0 - EPS && y >= s.y0 - EPS && x + w <= s.x0 + s.width + EPS && y + h <= s.y0 + s.height + EPS) continue;
        out.push({ link: 'walls', ids: [m.placed.id], says: `${nameOf(r, m.placed.id)} runs off the ${face} wall` });
      }
    }
    return out;
  },
  repair(b, _breach, ctx) {
    const out = settleWalls(b);
    if (out === b || (!bodyFree(b, ctx) && !sameSize(out, b))) return null;
    return { build: out, said: 'Parts on the walls moved back inside' };
  },
};

const heightNeeds: LinkSpec = {
  id: 'height-needs', strength: 'required', watches: ['height', 'params', 'parts', 'walls', 'band'],
  breaches(b) {
    const need = bodyNeeds(b);
    return b.chassis.height + 0.5 < need.minHeight ? [{ link: 'height-needs', ids: [], says: `The body is too low for ${need.reason}` }] : [];
  },
  repair(b, _breach, ctx) {
    // the height the person asked for gives way to the nearest buildable one; a pinned height set earlier does not
    if (ctx.protects(b, 'body.height') && ctx.edit.kind !== 'height' && ctx.edit.field !== 'height') return null;
    const need = bodyNeeds(b).minHeight;
    if (!(need > b.chassis.height)) return null;
    return { build: { ...b, chassis: { ...b.chassis, height: need } }, said: `Body set to ${need} mm tall, what the parts need` };
  },
};

const tiltLimit: LinkSpec = {
  id: 'tilt-limit', strength: 'required', cheap: true, watches: ['height', 'size', 'band'],
  breaches(b) {
    const t = b.chassis.tilt ?? 0;
    return t > maxTilt(b.chassis) + 1e-6 ? [{ link: 'tilt-limit', ids: [], says: 'The tilted rear edge is too high' }] : [];
  },
  repair(b, _breach, ctx) {
    if (ctx.protects(b, 'body.tilt') && ctx.edit.kind !== 'tilt') return null;
    const t = maxTilt(b.chassis);
    return { build: { ...b, chassis: { ...b.chassis, tilt: t } }, said: `Tilt set to ${t}°, the most this body takes` };
  },
};

/** the stop that carries every part of `want` still in the build, and as little else as it can; null if none */
function stopCarrying(b: Build, want: Set<string>): number | null {
  const here = new Set(b.modules.map((m) => m.id));
  const need = [...want].filter((id) => here.has(id));
  if (need.length === 0) return null;
  const fits = bandStops(b, resolved(b)).filter((s) => need.every((id) => s.ids.includes(id)));
  return fits.length ? fits.reduce((best, s) => (s.ids.length < best.ids.length ? s : best), fits[0]).share : null;
}
/** the top parts the band carries */
function carried(b: Build): Set<string> {
  const edge = bandEdge(b.chassis);
  if (edge === null) return new Set();
  return new Set(top(resolved(b)).filter((m) => wholeOnBand(edge, m.bounds.y, m.bounds.h)).map((m) => m.placed.id));
}
const withShare = (b: Build, share: number): Build => (Math.abs((b.chassis.rearRiseDepth ?? 0) - share) < 1e-6 ? b : { ...b, chassis: { ...b.chassis, rearRiseDepth: share } });

const bandWholeParts: LinkSpec = {
  id: 'band-whole-parts', strength: 'required', cheap: true, watches: ['band', 'parts', 'params', 'size'],
  breaches(_b, r) {
    return bandCuts(r).map((m) => ({ link: 'band-whole-parts', ids: [m.placed.id], says: `The band edge cuts the ${lower(nameOf(r, m.placed.id))}` }));
  },
  repair(b, _breach, ctx) {
    // FIX14: "Put it back in line" on the band is the person's yes: the edge goes to the nearest stop
    const putBack = ctx.edit.field === 'override:band-whole-parts';
    const isBandEdit = putBack || ctx.edit.kind === 'band' || ctx.edit.field === 'rearRiseDepth';
    // a band the person set (or is setting) moves only to the stop that carries what it carried before
    const keepSet = putBack ? new Set<string>() : carried(ctx.before);
    const same = keepSet.size > 0 ? stopCarrying(b, keepSet) : null;
    let share: number | null = same;
    if (share === null && (isBandEdit || !ctx.protects(b, 'body.band'))) {
      const stops = bandStops(b, resolved(b));
      if (stops.length === 0) return null;
      const edge = bandEdge(b.chassis) ?? 0;
      share = stops.reduce((best, s) => (Math.abs(s.edge - edge) < Math.abs(best.edge - edge) ? s : best), stops[0]).share;
    }
    if (share === null) return null;
    const out = withShare(b, share);
    return out === b ? null : { build: out, said: `Band now ends ${Math.round((share) * b.chassis.depth)} mm from the back, clear of the parts` };
  },
};

/** text on the top panel stays on the plate (the rule `fit.engraving-off-plate`): moved back in, the least it can */
const engravingsLink: LinkSpec = {
  id: 'engravings', strength: 'required', cheap: true, watches: ['engravings', 'size', 'parts', 'decks'],
  breaches(b) {
    const { width, depth } = b.chassis;
    const out: Breach[] = [];
    for (const e of b.engravings ?? []) {
      if (!onTopSurface(e)) continue;
      const box = engravingBox(e);
      if (box.x < -EPS || box.y < -EPS || box.x + box.w > width + EPS || box.y + box.h > depth + EPS) {
        out.push({ link: 'engravings', ids: [e.id], says: `"${e.text.length > 14 ? `${e.text.slice(0, 13)}…` : e.text}" runs off the top panel` });
      }
    }
    return out;
  },
  repair(b, breach, ctx) {
    const e = b.engravings.find((x) => x.id === breach.ids[0]);
    if (!e || ctx.protects(b, `engraving:${e.id}`) && !(ctx.edit.kind === 'engraving' && editHas(ctx.edit, e.id))) return null;
    const box = engravingBox(e);
    const { width, depth } = b.chassis;
    if (box.w > width || box.h > depth) return null;
    const dx = box.x < 0 ? -box.x : box.x + box.w > width ? width - box.x - box.w : 0;
    const dy = box.y < 0 ? -box.y : box.y + box.h > depth ? depth - box.y - box.h : 0;
    // to a tenth of a mm, rounded inwards so it ends on the plate
    const tenth = (v: number, d: number): number => (d > 0 ? Math.ceil(v * 10 - 1e-6) / 10 : d < 0 ? Math.floor(v * 10 + 1e-6) / 10 : v);
    const fx = tenth(e.x + dx, dx), fy = tenth(e.y + dy, dy);
    if (fx === e.x && fy === e.y) return null;
    return { build: { ...b, engravings: b.engravings.map((x0) => (x0.id === e.id ? { ...x0, x: fx, y: fy } : x0)) }, said: 'The text moved back onto the top panel' };
  },
};

/* ------------------------------------------------------------------ */
/* Follow links: keep things in step with the change                    */
/* ------------------------------------------------------------------ */

const bandHugs: LinkSpec = {
  id: 'band-hugs', strength: 'follow', cheap: true, watches: ['parts', 'params', 'size'],
  breaches() { return []; },
  repair() { return null; },
  follow(before, made) {
    // the band edge follows what it carries when the screen grows or a part on it moves (never on a band edit)
    if (bandEdge(before.chassis) === null || bandEdge(made.chassis) === null) return null;
    if (before.chassis.rearRiseDepth !== made.chassis.rearRiseDepth) return null;
    const here = new Set(made.modules.map((m) => m.id));
    const was = new Set([...carried(before)].filter((id) => here.has(id)));
    if (was.size === 0) return null;
    const now = carried(made);
    const cut = bandCuts(resolved(made)).length > 0;
    if (!cut && [...was].every((id) => now.has(id))) return null;
    // the stop that carries everything it carried, and as little else as it can
    const fits = bandStops(made, resolved(made)).filter((s) => [...was].every((id) => s.ids.includes(id)));
    if (fits.length === 0) return null;
    const share = fits.reduce((best, s) => (s.ids.length < best.ids.length ? s : best), fits[0]).share;
    const out = withShare(made, share);
    return out === made ? null : { build: out, said: `Band now ends ${Math.round(share * made.chassis.depth)} mm from the back, with its parts`, ids: [] };
  },
};

/** decks 1 and 2, 3 and 4, 5 and 6: the partner deck of `d` */
const partnerDeck = (d: number): number => (d % 2 === 1 ? d + 1 : d - 1);
/** the partner of a deck part: the part of the same type, at the same index among that type, on the partner deck */
function partnerOf(b: Build, m: PlacedModule): PlacedModule | null {
  if (scope(m.type) !== 'deck' || (m.face && m.face !== 'top')) return null;
  const d = m.deck ?? 1, p = partnerDeck(d);
  const mine = b.modules.filter((x) => x.type === m.type && (x.deck ?? 1) === d && (!x.face || x.face === 'top'));
  const theirs = b.modules.filter((x) => x.type === m.type && (x.deck ?? 1) === p && (!x.face || x.face === 'top'));
  const i = mine.findIndex((x) => x.id === m.id);
  return i >= 0 ? theirs[i] ?? null : null;
}

/** 'mirrored' / 'same' / null: how deck 2 follows deck 1 (call-time import: room imports the store's world) */
export function symmetryOf(b: Build): 'mirrored' | 'same' | null {
  const decks = new Set(b.modules.filter((m) => scope(m.type) === 'deck').map((m) => m.deck ?? 1));
  if (!decks.has(1) || !decks.has(2)) return null;
  // cheap test on the parts' places: every matched pair sits mirrored about the body's centre line, or copied
  const r = resolved(b);
  const byId = new Map(r.modules.map((m) => [m.placed.id, m.bounds]));
  let mirrored = true, same = true, pairs = 0;
  const L = b.modules.filter((m) => scope(m.type) === 'deck' && (m.deck ?? 1) === 1 && (!m.face || m.face === 'top'));
  const lb = L.map((m) => byId.get(m.id)).filter((x): x is Rect => !!x);
  const R = b.modules.filter((m) => scope(m.type) === 'deck' && (m.deck ?? 1) === 2 && (!m.face || m.face === 'top'));
  const rb = R.map((m) => byId.get(m.id)).filter((x): x is Rect => !!x);
  if (lb.length === 0 || rb.length === 0) return null;
  const lx = Math.min(...lb.map((q) => q.x)), rx = Math.min(...rb.map((q) => q.x));
  const lx2 = Math.max(...lb.map((q) => q.x + q.w)), rx2 = Math.max(...rb.map((q) => q.x + q.w));
  const ly = Math.min(...lb.map((q) => q.y)), ry = Math.min(...rb.map((q) => q.y));
  for (const m of L) {
    const p = partnerOf(b, m);
    if (!p) continue;
    const a = byId.get(m.id), c = byId.get(p.id);
    if (!a || !c) continue;
    pairs++;
    const tol = 2.01;
    if (Math.abs((a.y - ly) - (c.y - ry)) > tol + Math.abs(a.h - c.h)) { mirrored = false; same = false; break; }
    if (Math.abs((lx2 - (a.x + a.w)) - (c.x - rx) ) > tol + Math.abs(a.w - c.w)) mirrored = false;
    if (Math.abs((a.x - lx) - (c.x - rx)) > tol + Math.abs(a.w - c.w)) same = false;
    void rx2;
  }
  if (pairs < 2) return null;
  if (mirrored && same) return b.modules.some((m) => (m.deck ?? 1) === 2 && m.mirrored) ? 'mirrored' : 'same';
  return mirrored ? 'mirrored' : same ? 'same' : null;
}

/**
 * R7-4: the part that mirror-partner would keep in step with `id` (same type, same index on the paired deck) while
 * the decks are mirrored or the same, or null. The inspector makes room for both at once.
 */
export function mirrorPartnerId(b: Build, id: string): string | null {
  const m = b.modules.find((x) => x.id === id);
  if (!m || !symmetryOf(b)) return null;
  const p = partnerOf(b, m);
  return p && p.id !== id ? p.id : null;
}

/** R7-2: the pair of a put-back mirror-partner override matched again: the odd deck's part leads, its partner follows */
function rematch(made: Build, ids: string[], ctx: SettleCtx): { build: Build; said: string; ids: string[] } | null {
  let out = made; const moved: string[] = []; let said = '';
  for (const id of ids) {
    const m = out.modules.find((x) => x.id === id);
    if (!m || (m.deck ?? 1) % 2 === 0) continue;
    const p = partnerOf(out, m);
    if (!p || !ids.includes(p.id)) continue;
    const keys = [...new Set([...Object.keys(m.params), ...Object.keys(p.params)])]
      .filter((k) => m.params[k] !== p.params[k] && !ctx.protects(out, `part:${p.id}.${k}`));
    if (keys.length === 0) continue;
    const params = { ...p.params };
    for (const k of keys) { if (m.params[k] === undefined) delete params[k]; else params[k] = m.params[k]; }
    out = { ...out, modules: out.modules.map((x) => (x.id === p.id ? { ...p, params } : x)) };
    moved.push(p.id);
    said = `Deck ${p.deck ?? 2}'s ${lower(nameOf(resolved(made), p.id).replace(/ \(deck \d\)$/, ''))} matched deck ${m.deck ?? 1} again`;
  }
  return moved.length ? { build: out, said, ids: moved } : null;
}

const mirrorPartner: LinkSpec = {
  id: 'mirror-partner', strength: 'follow', cheap: true, watches: ['params', 'parts'], on: ['param', 'move', 'rotate', 'other'],
  breaches() { return []; },
  repair() { return null; },
  follow(before, made, ctx) {
    const ids = ctx.edit.ids ?? [];
    // R7-2: "Put it back in line" on a kept pair: the partner (deck 2) takes deck 1's options again
    if (ctx.edit.field === 'override:mirror-partner') return rematch(made, ids, ctx);
    // only an edit of one side (a guide tile that sets both decks already did it)
    if (ids.length !== 1) return null;
    const m = made.modules.find((x) => x.id === ids[0]);
    const was = before.modules.find((x) => x.id === ids[0]);
    if (!m || !was || m === was) return null;
    const mode = symmetryOf(before);
    if (!mode) return null;
    const p = partnerOf(made, m);
    if (!p || p.id === m.id || ids.includes(p.id)) return null;
    // R7-7: only the options that changed (the edit's field), and never one the person set on the partner itself
    const keys = (ctx.edit.field ? ctx.edit.field.split(',').map((k) => k.trim()) : Object.keys({ ...was.params, ...m.params }))
      .filter((k) => k && m.params[k] !== was.params[k] && p.params[k] !== m.params[k] && !ctx.protects(made, `part:${p.id}.${k}`));
    let params = p.params;
    if (keys.length) {
      params = { ...p.params };
      for (const k of keys) { if (m.params[k] === undefined) delete params[k]; else params[k] = m.params[k]; }
    }
    // where the partner sits follows only when a repair may move it
    const place = movable(made, ctx, p.id);
    const rot = mode === 'mirrored' && m.rot !== was.rot ? (((360 - m.rot) % 360) as PlacedModule['rot']) : m.rot;
    let next: PlacedModule = { ...p, params, rot: m.rot === was.rot || !place ? p.rot : rot };
    // the mirrored place: the edited part's edges moved by these, so the partner's mirrored edges move the same way
    const def = getModuleDef(m.type);
    if (!def) return null;
    const ea = resolveModule(was, def, before).bounds, eb = resolveModule(m, def, made).bounds;
    const p0 = before.modules.find((x) => x.id === p.id) ?? p;
    const pa = resolveModule(p0, def, before).bounds;
    const pb = resolveModule(next, def, made).bounds;
    // mirrored: deck 1's left edge moving right moves deck 2's right edge left (and the other way round)
    const tx = mode === 'mirrored' ? pa.x - ((eb.x + eb.w) - (ea.x + ea.w)) : pa.x + (eb.x - ea.x);
    const ty = pa.y + (eb.y - ea.y);
    if (place) next = { ...next, x: snapHalf(next.x + tx - pb.x), y: snapHalf(next.y + ty - pb.y) };
    if (next.x === p.x && next.y === p.y && next.rot === p.rot && next.params === p.params) return null;
    const out: Build = { ...made, modules: made.modules.map((x) => (x.id === p.id ? next : x)) };
    const r = resolved(made);
    return { build: out, said: `Deck ${p.deck ?? 1}'s ${lower(nameOf(r, p.id).replace(/ \(deck \d\)$/, ''))} matched deck ${m.deck ?? 1}`, ids: [p.id] };
  },
};

const deckGroup: LinkSpec = {
  id: 'deck-group', strength: 'follow', cheap: true, watches: ['parts'], on: ['move', 'other'],
  breaches() { return []; },
  repair() { return null; },
  follow(before, made, ctx) {
    // a moved jog takes its deck's parts with it (one offset); a part dragged on its own moves alone
    if (ctx.edit.kind !== 'move' || ctx.edit.field === 'face') return null;
    // every jog that moved (the dragged one, and its mirrored partner when mirror-partner moved it)
    const was = new Map(before.modules.map((m) => [m.id, m]));
    const jogs = made.modules.filter((m) => m.type === 'jog' && (!m.face || m.face === 'top') && was.has(m.id)
      && (was.get(m.id)!.x !== m.x || was.get(m.id)!.y !== m.y) && was.get(m.id)!.rot === m.rot);
    if (jogs.length === 0) return null;
    const movedAlready = new Set(made.modules.filter((m) => { const w = was.get(m.id); return !!w && (w.x !== m.x || w.y !== m.y); }).map((m) => m.id));
    const moves = new Map<string, { dx: number; dy: number }>();
    for (const j of jogs) {
      const w = was.get(j.id)!;
      const dx = j.x - w.x, dy = j.y - w.y;
      for (const m of made.modules) {
        if (movedAlready.has(m.id) || scope(m.type) !== 'deck' || (m.deck ?? 1) !== (j.deck ?? 1) || (m.face && m.face !== 'top')) continue;
        if (!movable(made, ctx, m.id)) continue;
        moves.set(m.id, { dx, dy });
      }
    }
    const out = shift(made, moves);
    return out === made ? null : { build: out, said: '', ids: [...moves.keys()] };
  },
};

const stripSet: LinkSpec = {
  id: 'strip-set', strength: 'follow', watches: ['params', 'parts'], on: ['param', 'other'],
  breaches() { return []; },
  repair() { return null; },
  follow(before, made, ctx) {
    const ids = ctx.edit.ids ?? [];
    if (ids.length !== 1 || !ctx.edit.field) return null;
    const m = made.modules.find((x) => x.id === ids[0]);
    const was = before.modules.find((x) => x.id === ids[0]);
    if (!m || !was || m.type !== 'channel-strip') return null;
    const key = ctx.edit.field;
    if (m.params[key] === was.params[key]) return null;
    // strips share their options: the others that matched this one before take the new value
    const peers = made.modules.filter((x) => x.type === 'channel-strip' && x.id !== m.id && x.params[key] === was.params[key] && movable(made, ctx, x.id) && !ctx.protects(made, `part:${x.id}.${key}`));
    if (peers.length === 0) return null;
    const set = new Set(peers.map((x) => x.id));
    let out: Build = { ...made, modules: made.modules.map((x) => (set.has(x.id) ? { ...x, params: { ...x.params, [key]: m.params[key] } } : x)) };
    out = recentreCrossfader(before, out, ctx) ?? out;
    return { build: out, said: peers.length === 1 ? 'The other channel strip matched' : `The other ${peers.length} channel strips matched`, ids: [...set] };
  },
};

/** the crossfader re-centred under the strips when it was centred under them before */
function recentreCrossfader(before: Build, made: Build, ctx: SettleCtx): Build | null {
  const span = (b: Build): { mid: number } | null => {
    const r = resolved(b);
    const strips = top(r).filter((m) => m.placed.type === 'channel-strip');
    if (strips.length === 0) return null;
    const x0 = Math.min(...strips.map((m) => m.bounds.x)), x1 = Math.max(...strips.map((m) => m.bounds.x + m.bounds.w));
    return { mid: (x0 + x1) / 2 };
  };
  const s0 = span(before), s1 = span(made);
  if (!s0 || !s1) return null;
  const xf = resolved(made).modules.find((m) => m.placed.type === 'crossfader' && m.face === 'top');
  const xf0 = xf && resolved(before).modules.find((m) => m.placed.id === xf.placed.id);
  if (!xf || !xf0 || !movable(made, ctx, xf.placed.id)) return null;
  if (Math.abs(xf0.bounds.x + xf0.bounds.w / 2 - s0.mid) > 2.01) return null;
  const dx = snap(s1.mid - (xf.bounds.x + xf.bounds.w / 2));
  return dx === 0 ? null : shift(made, new Map([[xf.placed.id, { dx, dy: 0 }]]));
}

const deckHasStrip: LinkSpec = {
  id: 'deck-has-strip', strength: 'follow', watches: ['decks', 'parts'], on: ['add', 'other'],
  breaches() { return []; },
  repair() { return null; },
  follow(before, made, ctx) {
    // a new deck made by Duplicate (Duplicate on a jog makes deck 3) gets its channel strip when every deck had one
    // before. Only a duplicate: a part added to a new deck from the catalog stays what the add preview showed.
    if (ctx.edit.field !== 'duplicate') return null;
    const decks = (b: Build): number[] => [...new Set(b.modules.filter((m) => scope(m.type) === 'deck').map((m) => m.deck ?? 1))];
    const chans = (b: Build): number[] => [...new Set(b.modules.filter((m) => scope(m.type) === 'channel').map((m) => m.channel ?? 1))];
    const d0 = decks(before), d1 = decks(made), c0 = chans(before);
    if (d0.length === 0 || c0.length === 0 || !d0.every((d) => c0.includes(d))) return null;
    const fresh = d1.filter((d) => !d0.includes(d) && d <= MAX_CHANNELS && !chans(made).includes(d));
    if (fresh.length === 0) return null;
    // switched decks (3 and 4 on a deck switch) have no jog of their own: never here
    const src = c0[0];
    const strip = before.modules.filter((m) => scope(m.type) === 'channel' && (m.channel ?? 1) === src && (!m.face || m.face === 'top'));
    let out = made; const added: string[] = [];
    for (const d of fresh) {
      for (const part of strip) {
        const res = addModuleToBuild(out, part.type, { channel: d, params: part.params });
        if (res) { out = res.build; added.push(res.id); }
      }
    }
    return added.length ? { build: out, said: fresh.length === 1 ? `Deck ${fresh[0]} got its channel strip` : `Decks ${fresh.join(' and ')} got their channel strips`, ids: added } : null;
  },
};

/** the links settle runs, required first (repaired in this order), then the follow links (run on the change) */
export const LINKS: readonly LinkSpec[] = [
  onBody, controlsClear, walls, bandWholeParts, heightNeeds, tiltLimit, engravingsLink,
  mirrorPartner, deckGroup, stripSet, deckHasStrip, bandHugs,
];

/** the Watch values an edit kind touches; 'all' for an edit that names nothing (round 13 actions) */
export const WATCHED: Readonly<Record<EditKind, ReadonlyArray<Watch> | 'all'>> = {
  chassis: 'all', band: ['band'], size: ['size', 'panels', 'walls', 'band'], height: ['height', 'walls'], tilt: ['height'],
  sections: ['panels'], param: ['params', 'parts', 'band', 'height', 'walls'], move: ['parts', 'band', 'walls'], rotate: ['parts', 'band'],
  assign: ['parts', 'decks', 'params'], add: ['parts', 'decks', 'engravings', 'band', 'height', 'walls'], remove: ['parts', 'decks', 'engravings', 'band'],
  decks: ['decks', 'parts', 'band', 'height', 'walls'], symmetry: ['parts', 'band'], arrange: ['parts', 'band', 'walls', 'size'],
  engraving: ['engravings'], look: [], system: ['walls', 'height'], load: [], other: 'all',
};

/** true when settle runs this link for this edit: it watches what changed, and (during a scrub) it is cheap */
export function runs(link: LinkSpec, edit: Edit): boolean {
  if (edit.kind === 'load') return false;
  if (edit.scrub && !link.cheap) return false;
  if (link.on && !link.on.includes(edit.kind)) return false;
  const w = WATCHED[edit.kind] ?? 'all';
  return w === 'all' || link.watches.some((x) => w.includes(x));
}

/** the required breaches of a build (every required link, or the ones given), remembered per build object */
const breachCache = new WeakMap<Build, Map<string, Breach[]>>();
export function breachesOf(b: Build, links: readonly LinkSpec[] = LINKS.filter((l) => l.strength === 'required')): Breach[] {
  let memo = breachCache.get(b);
  if (!memo) { memo = new Map(); breachCache.set(b, memo); }
  const out: Breach[] = [];
  for (const l of links) {
    if (l.strength !== 'required') continue;
    let got = memo.get(l.id);
    if (!got) {
      try { got = l.breaches(b, resolved(b)); } catch { got = []; }
      memo.set(l.id, got);
    }
    out.push(...got);
  }
  return out;
}
/** a breach's identity: its link and its parts */
export const breachKey = (x: Breach): string => `${x.link}|${[...x.ids].sort().join(',')}`;
