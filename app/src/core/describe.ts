import { overallHeight, rearSupport } from './defaults';
import { isControl } from './primitives';
import { POWER_LABEL } from './system';
import type { Build, Capability, ResolvedBuild } from './types';

export type BuildKind = 'controller' | 'player' | 'mixer' | 'all-in-one' | 'multi-player' | 'turntable' | 'addon';

export interface BuildDescription {
  kind: BuildKind;
  /** "All-in-one", "Controller", ... for titles */
  label: string;
  /** "2 decks + 4 channels", "2 decks, no mixer section" */
  summary: string;
  /** `${label}, ${summary}`: "All-in-one, 2 decks + 4 channels" */
  title: string;
  /** true when the parts have outgrown the base the build started from (a mixer or player that is now an all-in-one) */
  changed: boolean;
  /** one plain sentence saying why, for the Review step. Empty when nothing changed. */
  note: string;
  /** true when the unit runs from its own battery (system.power 'battery'): it plays with no mains or adapter */
  portable: boolean;
  /** plain name of the power choice: "Rechargeable battery", "USB bus power" ... */
  power: string;
}

const LABEL: Record<BuildKind, string> = {
  controller: 'Controller', player: 'Player', mixer: 'Mixer', 'all-in-one': 'All-in-one', 'multi-player': 'Multi-deck player',
  turntable: 'Turntable', addon: 'Add-on unit',
};

const count = (n: number, noun: string): string => `${n} ${noun}${n === 1 ? '' : 's'}`;

/**
 * What the build has actually become, whatever base it started from. The name follows the parts:
 *   - a mixer that carries a deck you can play (it has a play button) is an all-in-one
 *   - a player with a mixer section (channel strips or a crossfader) is an all-in-one
 *   - a player with two or more decks and no mixer section is a multi-deck player
 *   - a controller that plays on its own (standalone or hybrid) with decks and a mixer section is an all-in-one
 *   - a controller with no mixer section stays a controller, and the summary says so
 * UI uses this for titles ("ALL-IN-ONE · 2 decks + 4 channels") so the name never contradicts the build.
 */
export function describeBuild(r: ResolvedBuild): BuildDescription {
  const base = r.build.base;
  const decks = r.decks.length;
  const channels = r.channels.length;
  const has = (deck: number, cap: Capability): boolean => r.deckCaps[deck]?.has(cap) ?? false;
  const playable = r.decks.filter((d) => has(d, 'deck.play')).length;
  const mixerSection = channels > 0 || r.globalCaps.has('mix.crossfader');
  const standalone = r.build.system.mode !== 'controller';
  const portable = r.build.system.power === 'battery';
  const power = POWER_LABEL[r.build.system.power] ?? '';

  if (base === 'turntable' || base === 'addon') {
    // these two never turn into something else: the summary says what is on them
    const controls = r.primitives.filter((p) => isControl(p.prim)).length;
    const jog = r.primitives.find((p) => p.prim.kind === 'jog');
    const summary = base === 'turntable'
      ? [jog && jog.prim.kind === 'jog' ? platterWords(jog.prim.diameter) : '', jog && jog.prim.kind === 'jog' && jog.prim.record ? `${jog.prim.drive === 'belt' ? 'belt' : 'direct'} drive` : ''].filter(Boolean).join(', ')
      : controls ? count(controls, 'control') : '';
    const label = LABEL[base];
    return { kind: base, label, summary, title: summary ? `${label}, ${summary}` : label, changed: false, note: '', portable, power };
  }
  let kind: BuildKind = base;
  if (base === 'mixer' && playable > 0) kind = 'all-in-one';
  else if (base === 'player' && decks > 0 && mixerSection) kind = 'all-in-one';
  else if (base === 'player' && decks > 1) kind = 'multi-player';
  else if (base === 'controller' && standalone && playable > 0 && mixerSection) kind = 'all-in-one';

  const parts: string[] = [];
  if (decks) parts.push(count(decks, 'deck'));
  if (channels) parts.push(count(channels, 'channel'));
  let summary = parts.join(' + ');
  if (decks > 0 && !mixerSection && (base === 'controller' || kind === 'multi-player')) summary = `${summary}, no mixer section`;
  else if (decks > 0 && channels === 0 && mixerSection) summary = `${summary} + crossfader`;
  if (base === 'mixer' && decks > 0 && playable === 0) summary = `${summary}, deck controls without play`;

  const changed = kind !== base;
  const label = LABEL[kind];
  const note = !changed ? ''
    : kind === 'multi-player' ? `This started as a player and now has ${count(decks, 'deck')}, so it is a multi-deck player.`
      : `This started as a ${base} and now has ${[decks ? count(decks, 'deck') : '', mixerSection ? 'a mixer section' : ''].filter(Boolean).join(' and ')}, so it is an all-in-one.`;
  return { kind, label, summary, title: summary ? `${label}, ${summary}` : label, changed, note, portable, power };
}

export interface SizeDescription {
  /** "680 × 360 mm" */
  footprint: string;
  /** "52 mm tall at the front" (feet + shell) */
  front: string;
  /** "Rear sits 38 mm higher" for a tilted or raised-rear unit, '' when the top is level */
  rear: string;
  /** what holds a tilted unit up: "on rear legs", "on a wedge", '' */
  support: string;
  /** all of it in one line: "680 × 360 mm, 52 mm tall at the front. Rear sits 38 mm higher, on rear legs." */
  text: string;
  /** mm: front edge, rear edge and how far the rear edge is above the front (tilt rise plus a raised rear) */
  frontHeight: number;
  rearHeight: number;
  rearHigher: number;
}

/** The size of the body in plain words, slope included: a tilted unit is taller at the back and the text says so. */
export function describeSize(build: Pick<Build, 'chassis'>): SizeDescription {
  const c = build.chassis;
  const h = overallHeight(c);
  const higher = Math.round(h.rear - h.front);
  const support = rearSupport(c);
  const footprint = `${Math.round(c.width)} × ${Math.round(c.depth)} mm`;
  const front = `${Math.round(h.front)} mm tall at the front`;
  const rear = higher > 0 ? `Rear sits ${higher} mm higher` : '';
  const held = support.kind === 'legs' ? 'on rear legs' : support.kind === 'wedge' ? 'on a wedge' : '';
  return {
    footprint, front, rear, support: held,
    text: `${footprint}, ${front}.${rear ? ` ${rear}${held ? `, ${held}` : ''}.` : ''}`,
    frontHeight: h.front, rearHeight: h.rear, rearHigher: higher,
  };
}

/** record sizes a platter is made for: [record inches, smallest and largest platter diameter in mm for it] */
const RECORD_CLASSES: Array<[number, number, number]> = [[12, 300, 345], [10, 255, 299], [7, 170, 215]];
/**
 * How a platter's size reads (round 9): by the record it plays when it is one of the usual sizes, with the true
 * diameter beside it ("12 inch platter (332 mm)": a 332 mm platter is not "13 inch"), else in millimetres.
 */
export function platterWords(diameter: number): string {
  const d = Math.round(diameter);
  const cls = RECORD_CLASSES.find(([, lo, hi]) => d >= lo && d <= hi);
  return cls ? `${cls[0]} inch platter (${d} mm)` : `${d} mm platter`;
}
