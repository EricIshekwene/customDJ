/**
 * POLICY — how strictly a build is judged, and which decks the deck rules look at. One place, no scattered conditions.
 *
 * STRICTNESS
 *   'beginner'  = the build was started from one of our bases or templates (no `build.inspiredBy`). It is held to the
 *                 beginner standard: every deck can be started, cued, beat-matched by hand (jog and tempo fader) and
 *                 pre-listened in headphones. A missing one of those is "Worth a look" (a warning) with a fix.
 *   'reference' = the build was started from a real unit (`build.inspiredBy` is set). It is judged against what that
 *                 unit is: real button-only units ship without a jog, a tempo fader, a crossfader or a cue section, so
 *                 those are suggestions there. What cannot work on any unit (no play button on a deck that has a jog,
 *                 no output, no power for a motor, parts that collide) is an error at both levels.
 *
 * Severity depends ONLY on the problem and the strictness. It never depends on whether a one-tap fix exists, was
 * refused, or on how much else is missing (review R4-2, user test N19b).
 */
import type { Build, Capability, ResolvedBuild, Severity } from '../types';

export type Strictness = 'beginner' | 'reference';

/** The standard a build is held to. See the file comment. */
export function strictness(build: Pick<Build, 'inspiredBy'>): Strictness {
  return build.inspiredBy ? 'reference' : 'beginner';
}

/** Severity of a "beginner essential": `beginner` on our own bases and templates, `reference` on a real unit. */
export function severityFor(r: ResolvedBuild, beginner: Severity, reference: Severity): Severity {
  return strictness(r.build) === 'reference' ? reference : beginner;
}

/**
 * Does a part ON THIS DECK provide the capability? `deckCaps` holds the deck.* capabilities; the turntable ones
 * (tt.*) are filed build-wide by the resolver, so they are read from the parts of the deck here. This is what stops
 * a second platter from passing on the first deck's tonearm (review R4-5).
 */
export function deckProvides(r: ResolvedBuild, deck: number, cap: Capability): boolean {
  if (r.deckCaps[deck]?.has(cap)) return true;
  return r.modules.some((m) => (m.placed.deck ?? 1) === deck && (m.layout.provides ?? []).includes(cap));
}

/** decks that carry a record platter or a tonearm, read from the parts (a tonearm alone gives a deck no deck.* capability) */
export function recordDecks(r: ResolvedBuild): number[] {
  const out = new Set<number>();
  for (const m of r.modules) if ((m.layout.provides ?? []).some((c) => c === 'tt.platter' || c === 'tt.tonearm')) out.add(m.placed.deck ?? 1);
  return [...out].sort((a, b) => a - b);
}
const has = deckProvides;

/** parts that trigger things on a deck without playing it: pads, hot cues, loops, samples */
const TRIGGER: Capability[] = ['deck.pads', 'deck.hotcues', 'deck.loop', 'deck.sampler', 'deck.beatjump', 'deck.stems'];

export interface DeckDuties {
  /** decks that must have a play control: missing it is an error */
  start: number[];
  /** decks with only pads, loop or hot cue controls on a turntable: they need a play control to be a deck (a warning, a suggestion on a real unit). Never on an add-on (round 13) */
  soft: number[];
  /** decks that are checked for a tempo control and a jog */
  steer: number[];
}

/**
 * Which decks the deck rules look at. The rules follow the PARTS, not the base (review R4-5):
 *   controller, player  every deck (a player is one deck even before the first deck part is placed)
 *   mixer               decks with a jog, a tempo fader, a cue or a play button (an all-in-one). Pads or loop controls
 *                       alone steer decks that live in other gear (a battle mixer), so nothing is asked of them.
 *   turntable, add-on   none until deck parts are added. A deck with a record platter or a tonearm is a record deck and
 *                       belongs to the tt.* rules. Any other deck with a jog, a cue or a play button is a real deck
 *                       (start). A tempo fader alone asks for nothing. A deck with only pads, loop or hot cues is `soft`
 *                       on a turntable; on an add-on it asks for nothing (round 13): an add-on's pads steer decks that
 *                       live in software or in other gear, which start them (a pad add-on of the DDJ-XP2 kind).
 */
export function deckDuties(r: ResolvedBuild): DeckDuties {
  const base = r.build.base;
  const all = r.decks.length > 0 ? r.decks : base === 'player' && r.build.modules.length > 0 ? [1] : [];
  if (base === 'controller' || base === 'player') return { start: all, soft: [], steer: all };
  if (base === 'mixer') {
    return { start: all.filter((d) => has(r, d, 'deck.jog') || has(r, d, 'deck.tempo') || has(r, d, 'deck.cue')), soft: [], steer: all.filter((d) => has(r, d, 'deck.play')) };
  }
  // a tempo fader alone is the pitch fader of a record deck (or of a deck in other gear): it asks for nothing
  const own = (d: number): boolean => has(r, d, 'deck.play') || has(r, d, 'deck.cue') || has(r, d, 'deck.jog');
  const plain = all.filter((d) => !has(r, d, 'tt.platter') && !has(r, d, 'tt.tonearm'));
  return {
    start: plain.filter(own),
    // an add-on's trigger-only decks are played from elsewhere: nothing to start them is asked of the add-on itself
    soft: base === 'addon' ? [] : plain.filter((d) => !own(d) && TRIGGER.some((c) => has(r, d, c))),
    steer: plain.filter((d) => has(r, d, 'deck.play')),
  };
}

/** true when any deck rule applies to this build: the checklist shows the deck rows only then */
export function hasDeckDuties(r: ResolvedBuild): boolean {
  const d = deckDuties(r);
  return d.start.length + d.soft.length + d.steer.length > 0;
}
