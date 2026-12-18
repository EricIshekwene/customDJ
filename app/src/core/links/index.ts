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
import type { Build, Edit, SettleReport } from '../types';
import type { SettleStep } from './types';

export type { Breach, Edit, EditKind, SettleReport } from '../types';
export type { Link, SettleCtx, SettleStep, Strength, Watch } from './types';
export { BAND_EPS, BAND_MARGIN, BAND_SHARE, bandEdge, bandLiftAt, edgeCuts, panelUnderBand, wholeOnBand } from './edge';
export { bandCuts, bandStops, firstBandStop, nearestBandStop, snapBand } from './band';
export type { BandStop } from './band';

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
 * Settle one edit: `before` is the build the edit started from, `made` what the action made of it. Returns the
 * build to store and what happened. A no-op edit (`made === before`) comes back as the same object.
 */
export function settle(before: Build, made: Build, edit: Edit): { build: Build; report: SettleReport } {
  const report: SettleReport = { changed: [], ids: [], said: '', left: [] };
  if (made === before) return { build: made, report };
  let next = made;
  for (const step of SETTLE_STEPS) {
    if (step.release && edit.scrub) continue;
    const out = step.run(before, next, edit);
    if (out.build !== next) report.changed.push(step.id);
    if (out.said) report.said = out.said;
    next = out.build;
  }
  return { build: next, report };
}
