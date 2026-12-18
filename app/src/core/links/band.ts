/**
 * LINK13 (LINKED-PARTS.md 4.4): the raised band at the back carries whole parts. Its edge sits only in the gaps
 * between rows of parts, 2 mm clear of each (`BAND_MARGIN`).
 *
 *   bandStops(build)            the edge positions that cut nothing, named by what the band then carries
 *   snapBand(build, share, from) the share to store for a band edge asked at `share` (the slider, a tile, a fix)
 *   firstBandStop(build)        where Ramp and Step start
 *   bandCuts(resolved)          the parts the edge runs through now (rule `fit.band-cuts`)
 *
 * Shares are `chassis.rearRiseDepth` (0.1 to 0.6 of the depth), kept to 4 decimals so a stop stays inside its gap.
 */
import { partName } from '../place';
import { onFace, resolveBuild } from '../resolve';
import type { Build, ResolvedBuild, ResolvedModule } from '../types';
import { BAND_MARGIN, BAND_SHARE, bandEdge, edgeCuts, wholeOnBand } from './edge';

export interface BandStop {
  /** mm from the back edge to the band's edge */
  edge: number;
  /** the same as a share of the depth: the `chassis.rearRiseDepth` to set */
  share: number;
  /** what sits on the band: "The deck screen", "Screen and hot cues", "Everything behind the jog wheel", "Nothing" */
  label: string;
  /** "Ends 151 mm from the back" */
  hint: string;
  /** the top parts the band carries at this stop */
  ids: string[];
}

const round4 = (v: number): number => Math.round(v * 1e4) / 1e4;
const clamp = (v: number, lo: number, hi: number): number => Math.min(Math.max(v, lo), hi);

/** the depth ranges taken by the top parts, merged where no edge fits between them (gap under two margins) */
function rows(top: ResolvedModule[], depth: number): Array<[number, number]> {
  const spans = top.map((m) => [clamp(m.bounds.y, 0, depth), clamp(m.bounds.y + m.bounds.h, 0, depth)] as [number, number])
    .filter(([a, b]) => b > a).sort((p, q) => p[0] - q[0]);
  const out: Array<[number, number]> = [];
  for (const s of spans) {
    const last = out[out.length - 1];
    if (last && s[0] < last[1] + BAND_MARGIN * 2) last[1] = Math.max(last[1], s[1]);
    else out.push([s[0], s[1]]);
  }
  return out;
}

/** the stretches where an edge cuts nothing and keeps its margin, inside the range the controls offer */
function cleanRanges(top: ResolvedModule[], depth: number): Array<{ lo: number; hi: number; mid: number }> {
  const lo = depth * BAND_SHARE[0], hi = depth * BAND_SHARE[1];
  const r = rows(top, depth);
  const gaps: Array<{ lo: number; hi: number; mid: number }> = [];
  if (r.length === 0) return [{ lo, hi, mid: depth * 0.3 }];
  // behind every part (a bare shelf), between two rows, in front of every part
  gaps.push({ lo: 0, hi: r[0][0] - BAND_MARGIN, mid: r[0][0] - BAND_MARGIN });
  for (let i = 1; i < r.length; i++) gaps.push({ lo: r[i - 1][1] + BAND_MARGIN, hi: r[i][0] - BAND_MARGIN, mid: (r[i - 1][1] + r[i][0]) / 2 });
  gaps.push({ lo: r[r.length - 1][1] + BAND_MARGIN, hi: depth, mid: r[r.length - 1][1] + BAND_MARGIN });
  const out: Array<{ lo: number; hi: number; mid: number }> = [];
  for (const g of gaps) {
    const a = Math.max(g.lo, lo), b = Math.min(g.hi, hi);
    if (b < a) continue;
    out.push({ lo: a, hi: b, mid: clamp(g.mid, a, b) });
  }
  return out;
}

const topParts = (r: ResolvedBuild): ResolvedModule[] => onFace(r, 'top');

/** names what the band carries at `edge`: each row of parts it carries by its biggest part */
function nameStop(top: ResolvedModule[], edge: number): { label: string; ids: string[] } {
  const on = top.filter((m) => wholeOnBand(edge, m.bounds.y, m.bounds.h));
  const ids = on.map((m) => m.placed.id);
  if (on.length === 0) return { label: 'Nothing', ids };
  const names: string[] = [];
  for (const [a, b] of rows(on, Infinity)) {
    const row = on.filter((m) => m.bounds.y >= a - 1e-6 && m.bounds.y + m.bounds.h <= b + 1e-6);
    const big = row.sort((p, q) => q.bounds.w * q.bounds.h - p.bounds.w * p.bounds.h)[0];
    const n = big ? partName(big.def.name) : '';
    if (n && !names.includes(n)) names.push(n);
  }
  if (names.length === 1) return { label: `The ${names[0]}`, ids };
  if (names.length === 2) return { label: partName(`${names[0]} and ${names[1]}`, true), ids };
  const next = top.filter((m) => m.bounds.y >= edge).sort((a, b) => a.bounds.y - b.bounds.y || b.bounds.w - a.bounds.w)[0];
  return { label: next ? `Everything behind the ${partName(next.def.name)}` : 'Every part', ids };
}

/**
 * The band edges that cut no part, back to front: one per gap between rows of top parts (its middle, kept inside
 * 10 % to 60 % of the depth), plus a bare shelf behind the parts when there is room for one. A body with no top parts
 * gets one stop at 30 %. Empty when every edge in that range runs through a part.
 */
export function bandStops(build: Build, r: ResolvedBuild = resolveBuild(build)): BandStop[] {
  const depth = build.chassis.depth;
  if (!(depth > 0)) return [];
  const top = topParts(r);
  return cleanRanges(top, depth).map((g) => {
    const share = round4(g.mid / depth);
    const edge = share * depth;
    const { label, ids } = nameStop(top, edge);
    return { edge: Math.round(edge * 10) / 10, share, label, hint: `Ends ${Math.round(edge)} mm from the back`, ids };
  });
}

/** where Ramp and Step start: the first stop (the band carries as little as it can), 0.3 when no edge is clean */
export function firstBandStop(build: Build, r?: ResolvedBuild): number {
  return bandStops(build, r)[0]?.share ?? 0.3;
}

/**
 * The share to store when the band's edge is asked at `share`. A clean edge is kept as asked (4 decimals); an edge
 * that would cut a part goes to a stop: the next one in the direction it moved from `from` (so arrow keys step from
 * stop to stop), else the nearest. 0 (no band) is kept. When no edge is clean, the share is kept as asked and
 * `fit.band-cuts` names the part.
 */
export function snapBand(build: Build, share: number, from?: number, r?: ResolvedBuild): number {
  if (!(share > 0)) return 0;
  const depth = build.chassis.depth;
  const want = clamp(share, 0, BAND_SHARE[1]) * depth;
  const res = r ?? resolveBuild(build);
  const ranges = cleanRanges(topParts(res), depth);
  if (ranges.length === 0) return round4(want / depth);
  if (ranges.some((g) => want >= g.lo - 1e-6 && want <= g.hi + 1e-6)) return round4(want / depth);
  const stops = bandStops(build, res).map((s) => s.share);
  const ask = want / depth, was = typeof from === 'number' && from > 0 ? from : null;
  let pick: number | undefined;
  if (was !== null && ask > was + 1e-6) pick = stops.find((v) => v >= ask);
  else if (was !== null && ask < was - 1e-6) pick = [...stops].reverse().find((v) => v <= ask);
  if (pick === undefined) pick = stops.reduce((best, v) => (Math.abs(v - ask) < Math.abs(best - ask) ? v : best), stops[0]);
  return pick;
}

/** the top parts the band's edge runs through (none without a band) */
export function bandCuts(r: ResolvedBuild): ResolvedModule[] {
  const edge = bandEdge(r.build.chassis);
  if (edge === null) return [];
  return topParts(r).filter((m) => edgeCuts(edge, m.bounds.y, m.bounds.h));
}

/** the stop nearest the band's edge now (for the fix that moves it), or null */
export function nearestBandStop(build: Build, r?: ResolvedBuild): BandStop | null {
  const edge = bandEdge(build.chassis);
  const stops = bandStops(build, r);
  if (edge === null || stops.length === 0) return null;
  return stops.reduce((best, s) => (Math.abs(s.edge - edge) < Math.abs(best.edge - edge) ? s : best), stops[0]);
}
