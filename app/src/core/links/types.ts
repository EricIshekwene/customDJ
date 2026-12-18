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
