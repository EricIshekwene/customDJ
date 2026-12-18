/**
 * LINK13: the shapes of linked parts (session/LINKED-PARTS.md 4.1). `Edit`, `SettleReport` and `Breach` live in
 * core/types (the store and the UI use them); `Link` and its context live here.
 */
import type { Breach, Build, Edit, ResolvedBuild } from '../types';

export type { Breach, Edit, EditKind, SettleReport } from '../types';

/** required = the unit stays buildable; follow = keeps things in step */
export type Strength = 'required' | 'follow';

/** what a link watches: the settle pass runs only the links that watch what an edit changed (round 14) */
export type Watch = 'size' | 'band' | 'panels' | 'parts' | 'params' | 'walls' | 'height' | 'engravings' | 'decks';

/** what a repair may not touch: the build before the edit, the edit itself (and in round 14 the pins and overrides) */
export interface SettleCtx {
  before: Build;
  edit: Edit;
}

/** one relationship, stateless: it spots its own breaches and repairs one at a time */
export interface Link {
  id: string;
  strength: Strength;
  watches: ReadonlyArray<Watch>;
  breaches(b: Build, r: ResolvedBuild): Breach[];
  /** repair one breach without touching what ctx protects; null = cannot */
  repair(b: Build, breach: Breach, ctx: SettleCtx): { build: Build; said: string } | null;
}

/**
 * One step of today's pass: what `commit` always ran, in its order, before links existed. Round 14 turns each into a
 * `Link` (panels-follow is LINKED-PARTS' `panels-follow`, engravings its `engravings`).
 */
export interface SettleStep {
  id: string;
  /** skipped during a slider scrub */
  release?: boolean;
  run(before: Build, made: Build, edit: Edit): { build: Build; said?: string };
}

/* ------------------------------------------------------------------ */
/* PINS14 (round 14): pins, flow rank, overrides. Code: core/links/pins.ts */
/* ------------------------------------------------------------------ */

import type { Override, PinTarget } from '../types';
export type { Override, PinTarget };
/** a pin is a target the person set themselves (see `PinTarget`) */
export type Pin = PinTarget;

/**
 * PINS14: what a repair may not touch and who gives way (LINKED-PARTS 4.2). Merged into `SettleCtx` above, so a
 * ctx has `before`, `edit`, and these. Build one with `settleCtx(before, made, edit)` from core/links/pins.ts.
 *
 * Targets: 'body.size' (width and depth), 'body.band' (rearRiseDepth / rearRise / rearRiseShape), 'body.feet',
 * 'body.height', 'body.tilt', 'part:<id>.<param>' (one param of a part), 'part:<id>.place' (x, y, rot, face),
 * 'part:<id>' (anything about that part).
 */
export interface SettleCtx {
  /**
   * true when a repair must not change `target`: it is what the current edit changed, or a pin (a pin is never moved
   * by a repair; only a visible yes, e.g. the "Body grows N mm" tile, unpins it). `build` is the build the repair is
   * working on (a part that is gone protects nothing).
   */
  protects(build: Build, target: PinTarget): boolean;
  /**
   * Who gives way: LOWER wins. Pins rank by flow order (Body 0, then the part chapters in ui/guide/flows.ts order,
   * then Finish, then Engraving; inside a chapter the more recent pin wins), the current edit next (`RANK_EDIT`),
   * anything the person did not choose last (`RANK_FREE`). A repair moves the target with the HIGHEST rank.
   */
  rankOf(target: PinTarget): number;
  /** true when the person forced `linkId` on these parts: an override in the build or the current forced edit */
  forced(linkId: string, ids: string[]): boolean;
  /** R7-11: a cheap probe (the store's clamp search): repairs skip their layout searches (arrangeKeepingBody) */
  quick?: boolean;
}
