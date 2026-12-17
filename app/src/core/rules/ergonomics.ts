/** ERGONOMICS AND WORKFLOW — will this feel right under the hands, and does the feature set make sense together? */
import type { Issue, ResolvedBuild, ResolvedModule, Rule } from '../types';
import {
  ALL_BASES, MIN_MOTOR_PLATTER, MIN_PAD, MIN_SCRATCH_JOG, MIN_TEMPO_TRAVEL, hasScratchJog, isStandalone, issue, rule,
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
      subject: m.placed.id, severity: 'warning', category: 'ergonomics', moduleIds: [m.placed.id], deck: m.def.scope === 'deck' ? m.placed.deck ?? 1 : undefined,
      title: `${Math.min(...sizes)} mm pads are too small to play`,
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
    subject: p.key, severity: 'warning', category: 'ergonomics', moduleIds: [p.moduleId], deck: m?.placed.deck,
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
  if (p.prim.kind !== 'jog' || !p.prim.motorized || p.prim.diameter >= MIN_MOTOR_PLATTER) return [];
  const m = moduleById(r, p.moduleId);
  return [issue('ergo.small-motor-platter', {
    subject: p.key, severity: 'warning', category: 'ergonomics', moduleIds: [p.moduleId], deck: m?.placed.deck,
    title: `A ${Math.round(p.prim.diameter)} mm motorized platter is too small`,
    detail: `Spinning platters feel like a turntable from about ${MIN_MOTOR_PLATTER} mm (7 inches) up. Smaller ones have little torque, feel twitchy under the hand and leave no room to scratch.`,
    fix: sevenInchFix(m),
  })];
}));

const shortTempo: Rule = rule('ergo.short-tempo', ALL_BASES, (r) => r.primitives.flatMap((p) => {
  if (p.prim.kind !== 'fader' || p.prim.role !== 'tempo' || p.prim.travel >= MIN_TEMPO_TRAVEL) return [];
  const m = moduleById(r, p.moduleId);
  return [issue('ergo.short-tempo', {
    subject: p.key, severity: 'info', category: 'ergonomics', moduleIds: [p.moduleId], deck: m?.placed.deck,
    title: `A ${Math.round(p.prim.travel)} mm tempo fader is coarse`,
    detail: 'A short tempo fader changes speed in big steps, which makes beatmatching by ear harder. A long-throw fader (100 mm) gives much finer control.',
  })];
}));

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
      subject: p.moduleId, severity: 'warning', category: 'ergonomics', moduleIds: [p.moduleId],
      title: 'This crossfader will wear out from scratching',
      detail: 'Your jogs are set up for scratching, but a standard carbon crossfader gets crackly after heavy cutting. A magnetic (contactless) one lasts for years.',
      fix: magneticFix(moduleById(r, p.moduleId)),
    })];
  });
});

const playTop: Rule = rule('ergo.play-top', ['controller'], (r) => {
  const depth = r.build.chassis.depth;
  const seen = new Set<number>();
  const out: Issue[] = [];
  for (const p of r.primitives) {
    if (p.prim.role !== 'play' || !(p.fy < depth / 3)) continue;
    const m = moduleById(r, p.moduleId);
    const deck = m?.placed.deck ?? 1;
    if (seen.has(deck)) continue;
    seen.add(deck);
    out.push(issue('ergo.play-top', {
      subject: deck, severity: 'info', category: 'ergonomics', moduleIds: [p.moduleId], deck,
      title: `Deck ${deck}'s play button sits at the back`,
      detail: 'Most gear keeps play at the front edge, close to your hand. Placing it at the back is unconventional, and entirely your call.',
    }));
  }
  return out;
});

const stems: Rule = rule('workflow.stems', ALL_BASES, (r) => {
  if (!r.decks.some((d) => r.deckCaps[d].has('deck.stems'))) return [];
  const standalone = isStandalone(r);
  return [issue('workflow.stems', {
    severity: standalone ? 'warning' : 'info', category: 'workflow',
    title: standalone ? 'Stems need serious built-in computing power' : 'Stems need DJ software that supports them',
    detail: standalone
      ? 'Splitting a track into vocals, drums and bass in real time is heavy work for a standalone unit. The built-in computer is part of your price estimate.'
      : 'Stem controls split a track into vocals, drums, bass and melody. They only work with DJ software that can separate stems, so check yours does.',
  })];
});

const duplicateUnique: Rule = rule('workflow.duplicate', ALL_BASES, (r) => {
  const seen = new Map<string, ResolvedModule>();
  const out: Issue[] = [];
  for (const m of r.modules) {
    if (!m.def.unique) continue;
    const scopeKey = m.def.scope === 'deck' ? `d${m.placed.deck ?? 1}` : m.def.scope === 'channel' ? `c${m.placed.channel ?? 1}` : 'g';
    const key = `${m.def.type}|${scopeKey}`;
    if (!seen.has(key)) { seen.set(key, m); continue; }
    const place = m.def.scope === 'deck' ? `Deck ${m.placed.deck ?? 1} has` : m.def.scope === 'channel' ? `Channel ${m.placed.channel ?? 1} has` : 'Your build has';
    out.push(issue('workflow.duplicate', {
      subject: m.placed.id, severity: 'warning', category: 'workflow', moduleIds: [seen.get(key)!.placed.id, m.placed.id],
      deck: m.def.scope === 'deck' ? m.placed.deck ?? 1 : undefined, channel: m.def.scope === 'channel' ? m.placed.channel ?? 1 : undefined,
      title: `${place} two ${m.def.name} sections`,
      detail: 'Both would control the same thing, so the second one adds cost without adding a function. Remove it, or assign it to another deck or channel.',
      fix: { kind: 'removeModule', moduleId: m.placed.id, label: 'Remove the extra one' },
    }));
  }
  return out;
});

const unknownModule: Rule = rule('build.unknown-module', ALL_BASES, (r) => r.unknown.map((m) => issue('build.unknown-module', {
  subject: m.id, severity: 'warning', category: 'workflow', moduleIds: [m.id],
  title: 'A section in this build is not recognised',
  detail: `This design uses a section ("${m.type}") that this version of the builder does not know. It is not drawn or priced. Remove it to clear this message.`,
  fix: { kind: 'removeModule', moduleId: m.id, label: 'Remove it' },
})));

export const ergonomicsRules: Rule[] = [
  smallPads, smallScratchJog, smallMotorPlatter, carbonCrossfader, duplicateUnique, unknownModule, stems, shortTempo, playTop,
];
