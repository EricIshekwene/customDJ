/** ERGONOMICS AND WORKFLOW — will this feel right under the hands, and does the feature set make sense together? */
import type { Issue, ResolvedBuild, ResolvedModule, Rule } from '../types';
import { MAX_CHANNELS, MAX_DECKS } from '../defaults';
import {
  ALL_BASES, MIN_MOTOR_PLATTER, MIN_PAD, MIN_SCRATCH_JOG, MIN_TEMPO_TRAVEL, hasScratchJog, isStandalone, issue, rule, subjectHave, withFixes,
} from './util';
import type { LabelledFix } from './util';

const moduleById = (r: ResolvedBuild, id: string): ResolvedModule | undefined => r.modules.find((m) => m.placed.id === id);

/** "Pads on deck 2" / "Jog" — a short human name for where a section is */
function where(m: ResolvedModule | undefined): string {
  if (!m) return 'This section';
  if (m.def.scope === 'deck') return `${m.def.name} on deck ${m.placed.deck ?? 1}`;
  if (m.def.scope === 'channel') return `${m.def.name} on channel ${m.placed.channel ?? 1}`;
  return m.def.name;
}

const smallPads: Rule = rule('ergo.small-pads', ALL_BASES, (r) => {
  const out: Issue[] = [];
  for (const m of r.modules) {
    const sizes = m.primitives.flatMap((p) => (p.prim.kind === 'pad' && p.prim.size < MIN_PAD ? [p.prim.size] : []));
    if (sizes.length === 0) continue;
    out.push(issue('ergo.small-pads', {
      subject: m.placed.id, severity: 'info', category: 'ergonomics', moduleIds: [m.placed.id], deck: m.def.scope === 'deck' ? m.placed.deck ?? 1 : undefined,
      title: `${Math.min(...sizes)} mm pads are small for finger drumming`,
      detail: `${where(m)} has pads under ${MIN_PAD} mm. That is smaller than a fingertip, so fast finger drumming and cue juggling will miss. Go for ${MIN_PAD} mm or more.`,
    }));
  }
  return out;
});

const smallScratchJog: Rule = rule('ergo.small-scratch-jog', ALL_BASES, (r) => r.primitives.flatMap((p) => {
  // a motorized platter of any small size is covered by ergo.small-motor-platter, which has a one-click fix
  if (p.prim.kind !== 'jog' || p.prim.motorized || p.prim.diameter >= MIN_SCRATCH_JOG || p.prim.top !== 'vinyl') return [];
  const m = moduleById(r, p.moduleId);
  return [issue('ergo.small-scratch-jog', {
    subject: p.key, severity: 'info', category: 'ergonomics', moduleIds: [p.moduleId], deck: m?.placed.deck,
    title: `A ${Math.round(p.prim.diameter)} mm jog is too small to scratch on`,
    detail: `A vinyl-style platter is made for scratching, but under ${MIN_SCRATCH_JOG} mm there is no room for your hand. Pick a larger jog or a simpler top.`,
  })];
}));

/** find the size param on a jog module, so the fix can set it to the 7 inch preset (or 178 mm on a plain number param) */
function sevenInchFix(m: ResolvedModule | undefined): LabelledFix | undefined {
  if (!m) return undefined;
  const param = m.def.params.find((p) => p.key === 'size');
  if (!param) return undefined;
  const label = 'Make it a 7 inch platter';
  if (param.type === 'select' && (param.options ?? []).some((o) => o.value === '7in')) {
    return { kind: 'setParam', moduleId: m.placed.id, key: 'size', value: '7in', label };
  }
  if (param.type === 'range' && (param.max === undefined || param.max >= MIN_MOTOR_PLATTER)) {
    return { kind: 'setParam', moduleId: m.placed.id, key: 'size', value: MIN_MOTOR_PLATTER, label };
  }
  return undefined;
}

const smallMotorPlatter: Rule = rule('ergo.small-motor-platter', ALL_BASES, (r) => r.primitives.flatMap((p) => {
  if (p.prim.kind !== 'jog' || !p.prim.motorized || p.prim.record || p.prim.diameter >= MIN_MOTOR_PLATTER) return [];
  const m = moduleById(r, p.moduleId);
  return [issue('ergo.small-motor-platter', {
    subject: p.key, severity: 'info', category: 'ergonomics', moduleIds: [p.moduleId], deck: m?.placed.deck,
    title: `A ${Math.round(p.prim.diameter)} mm motorized platter is too small`,
    detail: `Spinning platters feel like a turntable from about ${MIN_MOTOR_PLATTER} mm (7 inches) up. Smaller ones have little torque, feel twitchy under the hand and leave no room to scratch.`,
    fix: sevenInchFix(m),
  })];
}));

/** The setting that makes a tempo fader long (100 mm): a "long" preset, or a plain travel number. */
function longFaderFix(m: ResolvedModule | undefined, label: string): LabelledFix | undefined {
  if (!m) return undefined;
  const param = m.def.params.find((p) => p.key === 'travel');
  if (!param) return undefined;
  if (param.type === 'select' && (param.options ?? []).some((o) => o.value === 'long')) {
    return { kind: 'setParam', moduleId: m.placed.id, key: 'travel', value: 'long', label };
  }
  if (param.type === 'range' && (param.max === undefined || param.max >= 100)) {
    return { kind: 'setParam', moduleId: m.placed.id, key: 'travel', value: 100, label };
  }
  return undefined;
}

/** One note for every short tempo fader on the build, with the decks named, never one note per deck. */
const shortTempo: Rule = rule('ergo.short-tempo', ALL_BASES, (r) => {
  const short = r.primitives.filter((p) => p.prim.kind === 'fader' && p.prim.role === 'tempo' && p.prim.travel < MIN_TEMPO_TRAVEL);
  if (short.length === 0) return [];
  const mods = [...new Set(short.map((p) => p.moduleId))].map((id) => moduleById(r, id)).filter((m): m is ResolvedModule => m !== undefined);
  const decks = [...new Set(mods.flatMap((m) => (m.def.scope === 'deck' ? [m.placed.deck ?? 1] : [])))].sort((a, b) => a - b);
  const travels = [...new Set(short.map((p) => (p.prim.kind === 'fader' ? Math.round(p.prim.travel) : 0)))];
  const what = travels.length === 1 ? `a ${travels[0]} mm tempo fader` : 'a short tempo fader';
  const title = decks.length > 0 ? `${subjectHave('Deck', decks)} ${what}` : travels.length === 1 ? `A ${travels[0]} mm tempo fader is short` : 'The tempo faders are short';
  const many = mods.length > 1;
  const base = issue('ergo.short-tempo', {
    subject: mods[0]?.placed.id, severity: 'info', category: 'ergonomics', moduleIds: mods.map((m) => m.placed.id), deck: decks.length === 1 ? decks[0] : undefined,
    title,
    detail: `A short tempo fader changes speed in big steps, which makes matching two tracks by ear harder. A 100 mm fader gives much finer control${many ? ' on each deck' : ''}.`,
  });
  return [withFixes(base, mods.map((m) => longFaderFix(m, many && m.def.scope === 'deck' ? `Use a 100 mm fader on deck ${m.placed.deck ?? 1}` : 'Use a longer fader')))];
});

/** find the param on a module that selects the fader technology, so the fix can switch it to magnetic */
function magneticFix(m: ResolvedModule | undefined): LabelledFix | undefined {
  if (!m) return undefined;
  const param = m.def.params.find((p) => p.type === 'select' && m.params[p.key] === 'carbon' && (p.options ?? []).some((o) => o.value === 'magnetic'));
  if (!param) return undefined;
  return { kind: 'setParam', moduleId: m.placed.id, key: param.key, value: 'magnetic', label: 'Switch to a magnetic crossfader' };
}

const carbonCrossfader: Rule = rule('ergo.carbon-crossfader', ALL_BASES, (r) => {
  if (!hasScratchJog(r)) return [];
  return r.primitives.flatMap((p) => {
    if (p.prim.kind !== 'fader' || p.prim.role !== 'xfader' || p.prim.tech !== 'carbon') return [];
    return [issue('ergo.carbon-crossfader', {
      subject: p.moduleId, severity: 'info', category: 'ergonomics', moduleIds: [p.moduleId],
      title: 'This crossfader will wear out from scratching',
      detail: 'Your jogs are set up for scratching, but a standard carbon crossfader gets crackly after heavy cutting. A magnetic (contactless) one lasts for years.',
      fix: magneticFix(moduleById(r, p.moduleId)),
    })];
  });
});

const playTop: Rule = rule('ergo.play-top', ['controller'], (r) => {
  const depth = r.build.chassis.depth;
  const decks = new Set<number>();
  const ids = new Set<string>();
  for (const p of r.primitives) {
    if (p.prim.role !== 'play' || !(p.fy < depth / 3)) continue;
    decks.add(moduleById(r, p.moduleId)?.placed.deck ?? 1);
    ids.add(p.moduleId);
  }
  if (decks.size === 0) return [];
  const list = [...decks].sort((a, b) => a - b);
  return [issue('ergo.play-top', {
    subject: list.join('+'), severity: 'info', category: 'ergonomics', moduleIds: [...ids], deck: list.length === 1 ? list[0] : undefined,
    title: list.length === 1 ? `Deck ${list[0]}'s play button sits at the back` : `${subjectHave('Deck', list)} play at the back`,
    detail: 'Most gear keeps play at the front edge, close to your hand. Placing it at the back is unusual but allowed, and it is your choice.',
  })];
});

const stems: Rule = rule('workflow.stems', ALL_BASES, (r) => {
  if (!r.decks.some((d) => r.deckCaps[d].has('deck.stems'))) return [];
  const standalone = isStandalone(r);
  return [issue('workflow.stems', {
    // a note about what the unit needs inside (and pays for), with nothing to fix: a suggestion in both modes
    severity: 'info', category: 'workflow',
    title: standalone ? 'Stems need serious built-in computing power' : 'Stems need DJ software that supports them',
    detail: standalone
      ? 'Splitting a track into vocals, drums and bass in real time is heavy work for a standalone unit. The built-in computer is part of your price estimate.'
      : 'Stem controls split a track into vocals, drums, bass and melody. They only work with DJ software that can separate stems, so check yours does.',
  })];
});

/** "jog wheels", "sets of performance pads", "Play & Cue sections" */
function pluralName(name: string): string {
  if (/&| and /.test(name) || /ion$/i.test(name)) return `${name} sections`;
  const lower = name.charAt(0).toLowerCase() + name.slice(1);
  return /s$/i.test(name) ? `sets of ${lower}` : `${lower}s`;
}

/**
 * A part that can only be there once per deck / channel / build, placed more than once.
 * ONE issue per deck and part, with the real count ("Deck 1 has 5 jog wheels"), never one per copy.
 * First action: move one copy to the next deck (or channel) that has none. Second: remove one.
 */
const duplicateUnique: Rule = rule('workflow.duplicate', ALL_BASES, (r) => {
  const groups = new Map<string, ResolvedModule[]>();
  for (const m of r.modules) {
    if (!m.def.unique) continue;
    const scopeKey = m.def.scope === 'deck' ? `d${m.placed.deck ?? 1}` : m.def.scope === 'channel' ? `c${m.placed.channel ?? 1}` : 'g';
    const key = `${m.def.type}|${scopeKey}`;
    groups.set(key, [...(groups.get(key) ?? []), m]);
  }
  const out: Issue[] = [];
  // numbers handed out by a "move" fix earlier in this pass, so two issues never point at the same free deck
  const taken = new Map<string, number[]>();
  for (const group of groups.values()) {
    if (group.length < 2) continue;
    const [first, ...extras] = group;
    const { def } = first;
    const last = extras[extras.length - 1];
    const deck = def.scope === 'deck' ? first.placed.deck ?? 1 : undefined;
    const channel = def.scope === 'channel' ? first.placed.channel ?? 1 : undefined;
    const place = deck !== undefined ? `Deck ${deck} has` : channel !== undefined ? `Channel ${channel} has` : 'Your build has';
    const noun = deck !== undefined ? 'deck' : 'channel';
    let move: LabelledFix | undefined;
    if (def.scope !== 'global') {
      // only onto a deck (or channel) the build already has and that lacks this part: a move to an empty deck would
      // start a deck with no play button, no tempo, no channel, and leave the build worse than the duplicate did
      const same = r.modules.filter((m) => m.placed.type === def.type);
      const used = new Set([...same.map((m) => (deck !== undefined ? m.placed.deck ?? 1 : m.placed.channel ?? 1)), ...(taken.get(`${def.type}|${noun}`) ?? [])]);
      const free = (deck !== undefined ? r.decks : r.channels).find((n) => !used.has(n) && n <= (deck !== undefined ? MAX_DECKS : MAX_CHANNELS));
      if (free !== undefined) {
        taken.set(`${def.type}|${noun}`, [...(taken.get(`${def.type}|${noun}`) ?? []), free]);
        move = { kind: 'assign', moduleId: last.placed.id, [noun]: free, label: `Move one to ${noun} ${free}` } as LabelledFix;
      }
    }
    const remove: LabelledFix = { kind: 'removeModule', moduleId: last.placed.id, label: extras.length === 1 ? 'Remove the extra one' : 'Remove one of the extras' };
    const others = def.scope === 'global' ? '' : ` Move ${extras.length === 1 ? 'it' : 'them'} to ${extras.length === 1 ? `another ${noun}` : `other ${noun}s`}, or remove ${extras.length === 1 ? 'it' : 'them'}.`;
    const base = issue('workflow.duplicate', {
      subject: extras[0].placed.id, severity: 'warning', category: 'workflow', moduleIds: group.map((m) => m.placed.id), deck, channel,
      title: `${place} ${group.length} ${pluralName(def.name)}`,
      detail: `${group.length === 2 ? 'Both' : `All ${group.length}`} would control the same thing, so the extra${extras.length === 1 ? '' : 's'} add${extras.length === 1 ? 's' : ''} cost without adding a function.${others || ' Remove what you do not need.'}`,
    });
    out.push(withFixes(base, [move, remove]));
  }
  return out;
});

const unknownModule: Rule = rule('build.unknown-module', ALL_BASES, (r) => r.unknown.map((m) => issue('build.unknown-module', {
  subject: m.id, severity: 'warning', category: 'workflow', moduleIds: [m.id],
  title: 'A section in this build is not recognised',
  detail: `This design uses a section ("${m.type}") that this version of the builder does not know. It is not drawn or priced. Remove it to clear this message.`,
  fix: { kind: 'removeModule', moduleId: m.id, label: 'Remove it' },
})));

/**
 * Spacing. 'compact' is the pitch real gear ships at and needs no note. 'tight' is real too (pocket units), but the
 * controls sit a finger apart and their labels are on the caps or gone: one suggestion for the whole build, never an issue.
 */
const tightSpacing: Rule = rule('ergo.tight-spacing', ALL_BASES, (r) => {
  const tight = r.modules.filter((m) => m.params.spacing === 'tight' && m.primitives.filter((p) => p.prim.kind !== 'label').length > 1);
  if (tight.length === 0) return [];
  const all = r.modules.every((m) => m.params.spacing === 'tight');
  return [issue('ergo.tight-spacing', {
    severity: 'info', category: 'ergonomics', moduleIds: tight.map((m) => m.placed.id),
    title: all ? 'The controls are packed tight' : tight.length === 1 ? `${where(tight[0])} is packed tight` : `${tight.length} parts are packed tight`,
    detail: 'Tight spacing is what pocket-size gear uses: the controls sit about a finger apart, and labels are printed on the caps or left off. It works, but big hands and dark booths will want compact or standard spacing.',
  })];
});

export const ergonomicsRules: Rule[] = [
  tightSpacing,
  smallPads, smallScratchJog, smallMotorPlatter, carbonCrossfader, duplicateUnique, unknownModule, stems, shortTempo, playTop,
];
