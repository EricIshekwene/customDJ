/**
 * Linked parts (LINK13, round 13): the settle pass that runs after every edit, inside the store's `commit`.
 * Design: session/LINKED-PARTS.md. Contract: core/BODY.md section 26, "Linked parts".
 *
 * PUBLISHED FOR ROUND 14 (links, pins and priority, UI and 3D), with their files:
 *   Edit, EditKind, SettleReport, Breach        core/types.ts            (re-exported here and from ./types)
 *   Link, Strength, Watch, SettleCtx, SettleStep core/links/types.ts
 *   settle(before, made, edit), SETTLE_STEPS    core/links/index.ts      (this file)
 *   bandStops, firstBandStop, snapBand,          core/links/band.ts       (needs resolve; never imported by resolve)
 *   bandCuts, nearestBandStop, BandStop
 *   bandEdge, bandLiftAt, panelUnderBand,        core/links/edge.ts       (pure chassis maths; resolve and 3D read it)
 *   wholeOnBand, edgeCuts, BAND_MARGIN, BAND_SHARE
 *   ResolvedModule.onBand / .lift                core/types.ts, filled by core/resolve.ts `resolveModule`
 *
 * ROUND 14 (LINKS14): the named links (core/links/links.ts `LINKS`, `WATCHED`, `runs`, `breachesOf`, `breachKey`,
 * `symmetryOf`), `defaultCtx`, `cornerClip` (./edge) and `partCornerClip` (./corner); `settle` takes PINS14's ctx as
 * a 4th argument. Contract: core/BODY.md section 26, "The links (round 14)".
 *
 * Round 13 is a refactor that changes no behaviour: `settle` runs exactly the steps `commit` ran before, in the same
 * order (panels follow their parts, engravings of a gone part go to the top panel, a real unit with under a third of
 * its parts left is no longer "in the style of" it). Round 14 adds the links of LINKED-PARTS 4.1 to SETTLE_STEPS.
 *
 * NOTE: this file imports `keepEngravings` and `styleLeft` from core/store, which imports `settle` from here. Both
 * are only used at call time, so the cycle is safe; keep it that way (no top-level use of either side). Files that
 * the store or the rules import (resolve, rules/fit) read ./edge and ./band directly, never this index.
 */
import { withScaledSections } from '../arrange';
import { keepEngravings, styleLeft } from '../store';
import type { Breach, Build, Edit, SettleReport } from '../types';
import { LINKS, breachKey, breachesOf, runs } from './links';
import type { LinkSpec } from './links';
import { overridden } from './pins';
import type { SettleCtx, SettleStep } from './types';

export type { Breach, Edit, EditKind, SettleReport } from '../types';
export type { Link, SettleCtx, SettleStep, Strength, Watch } from './types';
export { BAND_EPS, BAND_MARGIN, BAND_SHARE, bandEdge, bandLiftAt, edgeCuts, panelUnderBand, wholeOnBand } from './edge';
export { bandCuts, bandStops, firstBandStop, nearestBandStop, snapBand } from './band';
export type { BandStop } from './band';
export { cornerClip } from './edge';
export { partCornerClip } from './corner';
export { LINKS, WATCHED, breachKey, breachesOf, runs, symmetryOf } from './links';
export type { LinkSpec } from './links';

/** today's pass, in commit's order (round 12) */
export const SETTLE_STEPS: readonly SettleStep[] = [
  // whatever changed the body size, the faceplate panels follow it (a no-op when the action already did it)
  { id: 'panels-follow', run: (before, made) => ({ build: withScaledSections(before, made) }) },
  // engravings of a part that is gone move to the top panel, the others stay on their own surface
  { id: 'engravings', run: (before, made) => ({ build: keepEngravings(before, made) }) },
  // R4-14: a real unit with fewer than a third of its own parts left is no longer "in the style of" it (on release)
  { id: 'style-left', release: true, run: (before, made) => { const s = styleLeft(before, made); return s ? { build: s.build, said: s.message } : { build: made }; } },
];

/**
 * The ctx settle uses when the caller gives none (round 13 callers, tests): nothing is pinned, the current edit is
 * protected (its parts and, for a body edit, the body), overrides in the build and a forced edit are left alone.
 * PINS14's `settleCtx` (core/links/pins.ts) is the real one; the store passes it.
 */
export function defaultCtx(before: Build, edit: Edit, made: Build = before): SettleCtx {
  const ids = new Set(edit.ids ?? []);
  const bodyEdit = edit.kind === 'size' || edit.kind === 'chassis' && (edit.field === 'width' || edit.field === 'depth');
  return {
    before, edit,
    protects: (b, target) => {
      if ((b.pins ?? []).includes(target)) return true;
      if (target === 'body.size') return bodyEdit;
      if (target === 'body.band') return edit.kind === 'band';
      if (target === 'body.height') return edit.kind === 'height';
      if (target === 'body.tilt') return edit.kind === 'tilt';
      const m = /^part:([^.]+)/.exec(target);
      return !!m && ids.has(m[1]) && b.modules.some((x) => x.id === m[1]);
    },
    rankOf: (target) => {
      const m = /^part:([^.]+)/.exec(target);
      if (m && ids.has(m[1])) return 1000;
      return target.startsWith('body.') ? 0 : 1e6;
    },
    forced: (linkId, list) => (!!edit.forced && list.some((id) => ids.has(id))) || coveredBy(made, linkId, list),
  };
}

/**
 * FIX14: true when an override on `b` covers a breach of `link` on these parts (every one of them; an override with
 * no parts covers the whole link). The same test as PINS14's `overridden` (core/links/pins).
 */
export function coveredBy(b: Build, link: string, ids: readonly string[]): boolean {
  return overridden(b, link, ids);
}

/**
 * R7-11 / R7-19: `cheap` runs the required links and the cheap follow links, with release semantics, trying one repair
 * per round and no layout search (`ctx.quick`): the store's clamp search probes with it, and a probe that passes gives
 * what the full settle gives when no other follow link runs. `only` keeps the links it accepts (the tile preview).
 */
export interface SettleOpts { cheap?: boolean; only?: (l: LinkSpec) => boolean }

/** what a required link still breaks after the repairs: settle refuses the edit (Simple mode) or keeps it (forced) */
const ROUNDS = 4;

/**
 * Settle one edit: `before` is the build the edit started from, `made` what the action made of it. Returns the
 * build to store and what happened. A no-op edit (`made === before`) comes back as the same object.
 *
 * Round 14 (LINKS14): after round 13's steps, the follow links that watch what changed keep dependents in step
 * (mirror-partner, deck-group, strip-set, deck-has-strip, band-hugs), then the required links repair every breach
 * that is new since `before` (at most 4 rounds), never touching what `ctx.protects`. A breach that is forced
 * (`ctx.forced`, an override) is left and listed in `report.left`. A new required breach nothing could repair, on an
 * edit that is not forced, refuses the edit: `build` is `before` itself and `report.left` / `report.said` say why.
 * A `load` edit is never changed. During a scrub only the cheap (geometric) links run.
 */
export function settle(before: Build, made: Build, edit: Edit, ctx0?: SettleCtx, opts?: SettleOpts): { build: Build; report: SettleReport } {
  const report: SettleReport = { changed: [], ids: [], said: '', left: [] };
  if (made === before) return { build: made, report };
  const ctx0b = ctx0 ?? defaultCtx(before, edit, made);
  const ctx: SettleCtx = opts?.cheap ? { ...ctx0b, quick: true } : ctx0b;
  let next = made;
  const lines: string[] = [];
  const steps = (): void => {
    for (const step of SETTLE_STEPS) {
      if (step.release && edit.scrub) continue;
      const out = step.run(before, next, edit);
      if (out.build !== next) report.changed.push(step.id);
      if (out.said) report.said = out.said;
      next = out.build;
    }
  };
  // a loaded build is never changed by itself: round 13's steps only
  if (edit.kind === 'load') { steps(); return { build: next, report }; }
  // a cheap probe keeps every required link (height-needs is a quick sum) and drops the follow links that are not cheap
  const active = LINKS.filter((l) => runs(l, edit) && (!opts?.cheap || l.cheap || l.strength === 'required') && (!opts?.only || opts.only(l)));
  const note = (id: string, said: string, ids: string[]): void => {
    if (!report.changed.includes(id)) report.changed.push(id);
    for (const x of ids) if (!report.ids.includes(x)) report.ids.push(x);
    if (said && !lines.includes(said)) lines.push(said);
  };
  const required = active.filter((l) => l.strength === 'required');
  // FIX14: a breach an override covered in `before` but no longer in `made` ("Put it back in line", or a later edit
  // of those parts ended it) counts as new, so it is repaired now
  const freed = (x: Breach): boolean => coveredBy(before, x.link, x.ids) && !coveredBy(made, x.link, x.ids);
  const had = new Set(required.length ? breachesOf(before, required).filter((x) => !freed(x)).map(breachKey) : []);
  const fresh = (b: Build): Breach[] => (required.length ? breachesOf(b, required).filter((x) => !had.has(breachKey(x)) && !ctx.forced(x.link, x.ids)) : []);
  let open: Breach[] = [];
  // rounds of: the follow links act on the change (before -> now), then the required links repair what is new since
  // `before`; until nothing changes (a repair can move what a follow link keeps in step: a clamped drag's partner)
  for (let round = 0; round < ROUNDS; round++) {
    const start = next;
    for (const l of active) {
      if (!l.follow) continue;
      let out: ReturnType<NonNullable<typeof l.follow>> = null;
      try { out = l.follow(before, next, ctx); } catch { out = null; }
      if (!out || out.build === next) continue;
      // FIX14: a follow link leaves alone the parts an override of it covers ("Keep it my way": deck 2's jog stays
      // as it was, now and on later edits); one that moves no part (band-hugs) is off while any override of it stands
      if (out.ids.length > 0 ? ctx.forced(l.id, out.ids) : coveredBy(made, l.id, [])) continue;
      next = out.build;
      note(l.id, out.said, out.ids);
    }
    open = fresh(next);
    for (let fix = 0; fix < ROUNDS * 2 && open.length > 0; fix++) {
      let fixed = false;
      // R7-11: a cheap probe (the clamp's search) tries the first open breach only: a failing repair is what costs
      for (const x of opts?.cheap ? open.slice(0, 1) : open) {
        const l = required.find((k) => k.id === x.link)!;
        let out: { build: Build; said: string } | null = null;
        try { out = l.repair(next, x, ctx); } catch { out = null; }
        if (!out || out.build === next) continue;
        const moved = changedIds(next, out.build);
        next = out.build;
        note(l.id, out.said, moved);
        fixed = true;
        break; // breaches move with the build: look again
      }
      open = fresh(next);
      if (!fixed) break;
    }
    if (next === start || open.length > 0) break;
  }
  if (required.length > 0) {
    // forced breaches stay as the person set them
    report.left.push(...breachesOf(next, required).filter((x) => !had.has(breachKey(x)) && ctx.forced(x.link, x.ids)));
    if (open.length > 0) {
      report.left.push(...open);
      if (!edit.forced) {
        return { build: before, report: { changed: [], ids: [], said: `Not done: ${lower(open[0].says)}`, left: report.left } };
      }
    }
  }
  // round 13's steps last, on what the links made: the panels follow every part that moved (the mirrored deck too)
  steps();
  if (lines.length > 0 && !report.said) report.said = lines.length === 1 ? lines[0] : `${lines[0]}, and ${lines.length - 1} more`;
  else if (lines.length > 0) report.said = `${report.said}. ${lines[0]}${lines.length > 1 ? `, and ${lines.length - 1} more` : ''}`;
  return { build: next, report };
}

const lower = (s: string): string => s.charAt(0).toLowerCase() + s.slice(1);

/** the parts whose place, size or options differ between two builds */
function changedIds(a: Build, b: Build): string[] {
  const was = new Map(a.modules.map((m) => [m.id, m]));
  return b.modules.filter((m) => { const o = was.get(m.id); return !!o && o !== m && (o.x !== m.x || o.y !== m.y || o.rot !== m.rot || o.params !== m.params); }).map((m) => m.id);
}
