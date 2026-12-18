/**
 * Round 7: honest checklist rows (N19), strictness by where the build started (policy.ts), no demotion (R4-2, N19b),
 * rows and issues agree (R4-3), deck rules follow the parts (R4-5), one source for the counts (B10), walls and
 * control footprints (R4-15 and the new body), and tests that measure with their own yardstick (R4-12).
 */
import { beforeAll, describe, expect, it } from 'vitest';
import '../catalog';
import { autoArrange } from '../arrange';
import { emptyBuild, uid } from '../defaults';
import { buildFromLibrary, loadLibraryRecords } from '../library';
import { resolveBuild, rectsOverlap } from '../resolve';
import { applyFixChecked } from '../store';
import { TEMPLATES, buildFromTemplate } from '../templates';
import type { BaseKind, Build, Capability, PlacedModule, ResolvedBuild } from '../types';
import { HEADLINES, OPTIONAL_NOTE, checklistRules, controlsCollide, runRules, setFixVetter, strictness, validate } from './index';
import type { RichVerdict } from './index';

const REAL = { id: 'some-unit', brand: 'Brand', model: 'Model', approximate: true };
type Spec = { type: string; deck?: number; channel?: number; params?: PlacedModule['params'] };
const part = (s: Spec): PlacedModule => ({ id: uid('m'), type: s.type, x: 0, y: 0, rot: 0, deck: s.deck, channel: s.channel, params: s.params ?? {} });
const made = (base: BaseKind, specs: Spec[], patch: Partial<Build> = {}): Build => autoArrange({ ...emptyBuild(base), ...patch, modules: specs.map(part) });
const withParts = (b: Build, specs: Spec[]): Build => autoArrange({ ...b, modules: [...b.modules, ...specs.map(part)] });
const without = (b: Build, ...types: string[]): Build => ({ ...b, modules: b.modules.filter((m) => !types.includes(m.type)) });
const check = (b: Build): RichVerdict => validate(resolveBuild(b));
const sev = (v: RichVerdict, ruleId: string): string[] => v.issues.filter((i) => i.ruleId === ruleId).map((i) => i.severity);
const row = (v: RichVerdict, id: string) => v.checklist.find((c) => c.id === id);
const essentials = (): Build => buildFromTemplate('controller', 'ctl-essentials');

/* ------------------------------------------------------------------ */
/* Independent yardsticks: facts read from the parts, not from the rules */
/* ------------------------------------------------------------------ */

const dHas = (r: ResolvedBuild, d: number, c: Capability): boolean => r.deckCaps[d]?.has(c) ?? false;
const typesOn = (r: ResolvedBuild, deck: number): string[] => r.modules.filter((m) => m.def.scope === 'deck' && (m.placed.deck ?? 1) === deck).map((m) => m.placed.type);

/** What must be true of the build for a ticked row to be honest. Only rows whose meaning can be read straight off the parts. */
const TRUE_WHEN: Record<string, (r: ResolvedBuild) => boolean> = {
  'play-cue': (r) => (r.build.base === 'controller' || r.build.base === 'player' ? r.decks : r.decks.filter((d) => dHas(r, d, 'deck.jog') && !typesOn(r, d).includes('platter')))
    .every((d) => dHas(r, d, 'deck.play') && (dHas(r, d, 'deck.cue') || (r.build.base === 'turntable' && typesOn(r, d).includes('platter')))),
  jog: (r) => (r.build.base === 'controller' ? r.decks.every((d) => dHas(r, d, 'deck.jog') || dHas(r, d, 'deck.pitchBend')) : r.build.base === 'player' ? r.decks.every((d) => dHas(r, d, 'deck.jog')) : true),
  tempo: (r) => (r.build.base === 'controller' || r.build.base === 'player' ? r.decks.every((d) => dHas(r, d, 'deck.tempo')) : true),
  decks: (r) => r.decks.length > 0,
  blend: (r) => r.globalCaps.has('mix.crossfader') || r.channels.filter((c) => r.channelCaps[c]?.has('mix.channelFader')).length >= 2,
  headphones: (r) => (r.build.base !== 'controller' ? true
    : r.channels.some((c) => r.channelCaps[c]?.has('mix.cue')) && r.globalCaps.has('mix.headphoneLevel') && r.build.system.headphones.length > 0),
  master: (r) => r.globalCaps.has('mix.masterLevel') && (r.build.base !== 'controller' || r.build.system.masterOut.length > 0),
  platter: (r) => r.modules.some((m) => m.placed.type === 'platter') || r.build.inspiredBy !== undefined,
  tonearm: (r) => r.decks.filter((d) => typesOn(r, d).includes('platter')).every((d) => typesOn(r, d).includes('tonearm')) && (r.modules.some((m) => m.placed.type === 'tonearm') || r.build.inspiredBy !== undefined),
  fit: (r) => layoutProblems(r) === 0,
};

/** parts off the faceplate plus pairs of parts whose controls collide, counted with our own geometry */
function layoutProblems(r: ResolvedBuild): number {
  const { width, depth } = r.build.chassis;
  const top = r.modules.filter((m) => (m as { face?: string }).face === undefined || (m as { face?: string }).face === 'top');
  let n = top.filter((m) => m.bounds.x < -0.01 || m.bounds.y < -0.01 || m.bounds.x + m.bounds.w > width + 0.01 || m.bounds.y + m.bounds.h > depth + 0.01).length;
  for (let i = 0; i < top.length; i++) for (let j = i + 1; j < top.length; j++) if (rectsOverlap(top[i].bounds, top[j].bounds, -0.01) && controlsCollide(top[i], top[j])) n += 1;
  return n;
}

/** The claims every verdict must keep, checked against the raw rule output and the parts. Returns what is broken. */
function broken(b: Build): string[] {
  const r = resolveBuild(b);
  const v = validate(r);
  const raw = b.modules.length === 0 ? runRules(r).filter((i) => i.ruleId === 'build.empty') : runRules(r);
  const out: string[] = [];
  const loud = raw.filter((i) => i.severity !== 'info');
  // counts come from the rules' own severities: nothing is promoted or demoted on the way to the verdict
  if (v.errors !== raw.filter((i) => i.severity === 'error').length) out.push(`errors ${v.errors}`);
  if (v.warnings !== raw.filter((i) => i.severity === 'warning').length) out.push(`warnings ${v.warnings}`);
  if (v.issueCount !== loud.length || v.suggestions + v.limitCount !== raw.length - loud.length) out.push('counts');
  // round 13: the items behind the limits are counted as limits, never as suggestions
  if (v.limitCount !== v.issues.filter((i) => i.severity === 'info' && i.limit).length) out.push(`limit count ${v.limitCount}`);
  if (v.limitCount > 0 && !v.summary.includes(`${v.limitCount} limit`)) out.push(`summary without its limits: ${v.summary}`);
  // round 8 (B10, R7-5): never "issue"; "to fix" exactly with errors, "worth a look" exactly with warnings; "Complete" only
  // with tone ok and "With limits" only with tone limits, so the pill can never contradict the headline
  if (/issue/i.test(v.status)) out.push(`status "${v.status}" says issue`);
  if (/to fix/.test(v.status) !== v.errors > 0) out.push(`status "${v.status}" with ${v.errors} errors`);
  if (/worth a look/.test(v.status) !== v.warnings > 0) out.push(`status "${v.status}" with ${v.warnings} warnings`);
  if (v.status.includes('Complete') && (loud.length > 0 || v.checklist.some((c) => c.state === 'missing'))) out.push(`"${v.status}" with a row missing`);
  if (v.status.startsWith('Complete') !== (v.tone === 'ok' && b.modules.length > 0)) out.push(`"${v.status}" with tone ${v.tone}`);
  if (v.status.startsWith('With limits') !== (v.tone === 'limits')) out.push(`"${v.status}" with tone ${v.tone}`);
  if (v.tone === 'limits' && v.headline !== 'Playable, with limits') out.push(`tone limits with headline "${v.headline}"`);
  if (loud.length === 0 && b.modules.length > 0 && !/^(Complete|With limits)/.test(v.status)) out.push(`no issue but "${v.status}"`);
  if (v.done !== v.checklist.filter((c) => c.state === 'done').length) out.push('done count');
  if (v.tone === 'ok' && (v.done !== v.total || loud.length > 0 || v.limits.length > 0)) out.push('tone ok with something open');
  if ((v.headline === HEADLINES.ok) !== (v.tone === 'ok')) out.push(`headline "${v.headline}" with tone ${v.tone}`);
  if ((v.tone === 'bad' || v.tone === 'warn') !== loud.length > 0) out.push(`tone ${v.tone} with ${loud.length} loud`);
  const rules = checklistRules(r);
  for (const c of v.checklist) {
    if (c.done !== (c.state === 'done')) out.push(`${c.id}: done flag`);
    const named = loud.filter((i) => rules[c.id]?.includes(i.ruleId) || ((i as { rows?: string[] }).rows ?? []).includes(c.id));
    // rows and issues agree, both ways (R4-3)
    if (c.state === 'done' && named.length > 0) out.push(`${c.id} ticked but ${named[0].ruleId} is listed`);
    if (named.length > 0 && c.state !== 'missing') out.push(`${named[0].ruleId} listed but ${c.id} is ${c.state}`);
    if (c.state === 'optional' && (c.note !== OPTIONAL_NOTE || !raw.some((i) => i.severity === 'info' && (rules[c.id]?.includes(i.ruleId) || ((i as { rows?: string[] }).rows ?? []).includes(c.id))))) out.push(`${c.id} optional without a suggestion`);
    // a ticked row is TRUE of the build (N19): read from the parts, not from the rules
    const fact = TRUE_WHEN[c.id];
    if (c.state === 'done' && fact && !fact(r)) out.push(`${c.id} ticked but not true`);
  }
  for (const i of loud) {
    const owner = Object.entries(rules).find(([, ids]) => ids.includes(i.ruleId));
    if (owner && !v.checklist.some((c) => c.id === owner[0] && c.state === 'missing')) out.push(`${i.ruleId} has no open row`);
  }
  return out;
}

/** small seeded generator so the random builds are the same on every run */
function rng(seed: number): () => number {
  let s = seed >>> 0;
  return () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; };
}

let library: Build[] = [];
let libraryIds: string[] = [];
beforeAll(async () => {
  const recs = await loadLibraryRecords();
  libraryIds = recs.map((x) => x.i);
  library = await Promise.all(libraryIds.map((id) => buildFromLibrary(id)));
}, 120000);

/* ------------------------------------------------------------------ */

describe('N19: a row is ticked only when it is true', () => {
  it('two-deck essentials with both jogs and all tempo faders removed, held to the beginner standard', () => {
    const v = check(without(essentials(), 'jog', 'tempo'));
    expect(v.status).toBe('1 worth a look');
    expect(v.status).not.toMatch(/Complete/);
    expect([v.done, v.total]).toEqual([7, 9]);
    expect(row(v, 'jog')).toMatchObject({ done: false, state: 'missing' });
    expect(row(v, 'tempo')).toMatchObject({ done: false, state: 'missing' });
    // one "Worth a look" item names both needs and both decks, with a fix for each part on each deck
    const item = v.issues.find((i) => i.ruleId === 'deck.nudge')!;
    expect(item).toMatchObject({ severity: 'warning', title: 'Decks 1 and 2 have no jog and no tempo fader' });
    expect(item.fixes?.map((f) => f.label)).toEqual(['Add a jog wheel to deck 1', 'Add a tempo fader to deck 1', 'Add a jog wheel to deck 2', 'Add a tempo fader to deck 2']);
    // each row offers the fix for its own part
    expect([row(v, 'jog')?.fix, row(v, 'tempo')?.fix]).toMatchObject([{ type: 'jog', deck: 1 }, { type: 'tempo', deck: 1 }]);
    expect(item.detail).toMatch(/^There is no way to beat-match those decks by hand/);
    // only one of the two missing: its own item, its own row
    const noTempo = check(without(essentials(), 'tempo'));
    expect([sev(noTempo, 'deck.tempo'), row(noTempo, 'tempo')?.state, row(noTempo, 'jog')?.state, noTempo.done]).toEqual([['warning'], 'missing', 'done', 8]);
    expect(v.headline).toBe('Playable, with limits');
    expect(v.tone).toBe('warn');
    expect(v.limits).toEqual(['Decks 1 and 2 cannot be beat-matched by hand (a jog wheel or a tempo fader is missing)']);
  });

  it('the same build started from a real button-only unit: optional rows in grey, 7 of 9, no praise', () => {
    const v = check({ ...without(essentials(), 'jog', 'tempo'), inspiredBy: REAL });
    // round 13: the jog and tempo items are limits, so they are not counted as suggestions
    expect(v.status).toMatch(/^With limits(, \d suggestions?)?$/);
    expect(v.summary).toMatch(/^Playable, with limits · \d limits?( · \d suggestions?)?$/);
    expect(v.issueCount).toBe(0);
    expect([v.done, v.total]).toEqual([7, 9]);
    expect(row(v, 'jog')).toMatchObject({ done: false, state: 'optional', note: 'Optional, not fitted', level: 'recommended' });
    expect(row(v, 'tempo')).toMatchObject({ done: false, state: 'optional', note: 'Optional, not fitted' });
    expect(v.optional).toBe(2);
    expect(v.tone).toBe('limits');
    expect(v.headline).toBe('Playable, with limits');
    expect(v.headline).not.toBe(HEADLINES.ok);
    expect(v.summary.startsWith('Playable, with limits · ')).toBe(true);
  });

  it('the untouched template is the only kind of build that is praised', () => {
    const v = check(essentials());
    expect([v.status, v.headline, v.tone, v.done, v.total, v.limits]).toEqual(['Complete', 'Playable as is', 'ok', 9, 9, []]);
    expect(v.summary).toBe('Playable as is');
  });

  it('rows that do not apply are left out instead of ticked', () => {
    // no sound card: nothing to say about a master output or headphone cue, so neither row is shown
    const midi = check({ ...essentials(), system: { ...essentials().system, audio: 'none', headphones: [], masterOut: [] } });
    expect(midi.checklist.map((c) => c.id)).toEqual(['decks', 'play-cue', 'jog', 'tempo', 'blend', 'fit', 'system']);
    // a battle mixer's pads steer decks in other gear: no deck rows; the add-on has none until deck parts are added
    expect(check(buildFromTemplate('mixer', 'mix-battle')).checklist.map((c) => c.id)).not.toContain('play-cue');
    expect(check(buildFromTemplate('addon', 'add-pads')).checklist.map((c) => c.id)).toEqual(['controls', 'connection', 'fit', 'system']);
    // an empty controller still shows the whole guide, every row open
    const empty = check(emptyBuild('controller'));
    expect(empty.checklist.length).toBeGreaterThanOrEqual(8);
    expect(empty.checklist.every((c) => c.state === 'missing')).toBe(true);
    expect(empty.status).toBe('Nothing here yet, 1 to fix');
  });
});

describe('strictness: where the build started decides the standard', () => {
  it('is one documented function', () => {
    expect(strictness(essentials())).toBe('beginner');
    expect(strictness(emptyBuild('controller'))).toBe('beginner');
    expect(strictness({ inspiredBy: REAL })).toBe('reference');
    expect(check(essentials()).strictness).toBe('beginner');
  });

  it.each([
    ['deck.nudge', (b: Build) => without(b, 'jog')],
  ['deck.nudge', (b: Build) => without(b, 'jog', 'tempo')],
    ['deck.tempo', (b: Build) => without(b, 'tempo')],
    ['mix.headphone-cue', (b: Build) => without(b, 'master')],
    ['mix.master-level', (b: Build) => without(b, 'master')],
    ['mix.blend', (b: Build) => without(b, 'crossfader', 'channel-strip')],
    ['controller.needs-deck', (b: Build) => ({ ...b, modules: b.modules.filter((m) => m.deck === undefined) })],
  ] as const)('%s: worth a look with a fix on our template, a suggestion on a real unit', (ruleId, strip) => {
    const own = check(strip(essentials()));
    expect(sev(own, ruleId)).toEqual(['warning']);
    expect(own.issues.find((i) => i.ruleId === ruleId)?.fix, 'a fix that works').toBeDefined();
    expect(sev(check({ ...strip(essentials()), inspiredBy: REAL }), ruleId)).toEqual(['info']);
  });

  it('what cannot work is an error at both levels', () => {
    for (const patch of [{}, { inspiredBy: REAL }]) {
      const v = check({ ...without(essentials(), 'transport'), ...patch });
      expect(sev(v, 'deck.play')).toEqual(['error']);
      expect(v.headline).toBe('Not playable yet');
      expect(v.tone).toBe('bad');
    }
  });
});

describe('R4-2 and N19b: a problem is never quieter because its fix is refused or more is missing', () => {
  const noMaster = (): Build => without(essentials(), 'master');
  const noStrips = (): Build => without(essentials(), 'master', 'channel-strip');

  it('the headphone and master items keep their severity as the build gets worse', () => {
    for (const b of [noMaster(), noStrips()]) {
      const v = check(b);
      expect(sev(v, 'mix.headphone-cue')).toEqual(['warning']);
      expect(sev(v, 'mix.master-level')).toEqual(['warning']);
    }
    expect(check(noStrips()).issueCount).toBeGreaterThanOrEqual(check(noMaster()).issueCount);
  });

  it('a two-deck controller with no channel strips, no master and no cue buttons is not usable for mixing', () => {
    const b = noStrips();
    expect(b.system.audio).not.toBe('none');
    expect(b.modules.some((m) => m.type === 'crossfader')).toBe(true);
    const v = check(b);
    expect(v.status).toMatch(/^\d worth a look$/);
    expect(v.headline).toBe('Not ready to mix yet');
    expect(row(v, 'headphones')).toMatchObject({ done: false, state: 'missing' });
    expect(row(v, 'master')).toMatchObject({ done: false, state: 'missing' });
    expect(v.done).toBeLessThan(v.total);
    // the same answer whether or not the fixes were tried out (the pill cannot change during a drag)
    const plain = validate(resolveBuild(b), { vet: false });
    expect([plain.status, plain.issueCount, plain.done]).toEqual([v.status, v.issueCount, v.done]);
  });

  it('the offered fixes work, one tap each, and lead to a complete build', () => {
    let b = noStrips();
    const first = check(b).issues.find((i) => i.ruleId === 'mix.headphone-cue')!;
    expect(first.fixes?.map((f) => f.label)).toEqual(['Add master and headphone level knobs', 'Add a channel strip with a cue button']);
    // no booth output on this build: the master section comes without a booth knob, so the fix adds no new issue
    expect(first.fix).toMatchObject({ kind: 'addModule', type: 'master', params: { booth: false } });
    for (let step = 0; step < 12; step++) {
      const v = check(b);
      const next = v.issues.find((i) => i.severity !== 'info' && i.fix);
      if (!next?.fix) break;
      const res = applyFixChecked(b, next.fix);
      expect(res.refused, `${next.id}: ${next.fix.label}`).toBe(false);
      expect(runRules(resolveBuild(res.build)).filter((i) => i.severity !== 'info').length, next.fix.label).toBeLessThan(v.issueCount);
      b = res.build;
    }
    const end = check(b);
    expect(end.status).toMatch(/^(Complete|With limits)/);
    expect(sev(end, 'system.booth-out')).toEqual([]);
    expect(row(end, 'headphones')?.state).toBe('done');
  });

  it('when every one-tap fix is refused the item stays worth a look and says what to do in words', () => {
    const b = noMaster();
    const before = check(b);
    setFixVetter(() => false);
    try {
      const v = check(b);
      const item = v.issues.find((i) => i.ruleId === 'mix.master-level')!;
      expect(item.severity).toBe('warning');
      expect(item.fix).toBeUndefined();
      expect(item.detail).toMatch(/do it by hand in Build, All parts: add a master level knob\.$/);
      expect([v.status, v.issueCount, v.warnings, v.tone]).toEqual([before.status, before.issueCount, before.warnings, before.tone]);
      expect(v.checklist.map((c) => c.state)).toEqual(before.checklist.map((c) => c.state));
    } finally { setFixVetter((build, fix) => !applyFixChecked(build, fix).refused); }
  });
});

describe('R4-5: deck rules follow the parts on every base', () => {
  const turntable = (): Build => buildFromTemplate('turntable', 'tt-direct');
  const addon = (): Build => buildFromTemplate('addon', 'add-pads');

  it('a second platter without a tonearm does not pass on the first deck\'s tonearm', () => {
    const v = check(withParts(turntable(), [{ type: 'platter', deck: 2 }]));
    const arm = v.issues.find((i) => i.ruleId === 'tt.tonearm')!;
    expect(arm).toMatchObject({ severity: 'error', title: 'Deck 2 has a platter but no tonearm', fix: { kind: 'addModule', type: 'tonearm', deck: 2 } });
    expect(v.status).not.toMatch(/Complete/);
    expect(row(v, 'tonearm')?.state).toBe('missing');
    expect(check(withParts(turntable(), [{ type: 'platter', deck: 2 }, { type: 'tonearm', deck: 2 }])).errors).toBe(0);
    // and a tonearm with no platter under it
    expect(check(withParts(turntable(), [{ type: 'tonearm', deck: 2 }])).issues.find((i) => i.ruleId === 'tt.platter')).toMatchObject({ severity: 'error', title: 'Deck 2 has a tonearm but no platter' });
  });

  it('a jog on a turntable or an add-on with nothing to start its deck is an error there too', () => {
    for (const b of [turntable(), addon()]) {
      const v = check(withParts(b, [{ type: 'jog', deck: 3 }, { type: 'pads', deck: 3 }]));
      expect(v.issues.find((i) => i.ruleId === 'deck.play'), b.base).toMatchObject({ severity: 'error', title: 'Deck 3 has no play or cue buttons', fix: { kind: 'addModule', type: 'transport', deck: 3 } });
      expect(row(v, 'play-cue')?.state, b.base).toBe('missing');
      const fixed = check(withParts(b, [{ type: 'jog', deck: 3 }, { type: 'pads', deck: 3 }, { type: 'transport', deck: 3 }]));
      expect(fixed.errors, b.base).toBe(0);
      // the deck can play now, so it is held to the tempo standard like any deck
      expect(fixed.issues.find((i) => i.ruleId === 'deck.tempo'), b.base).toMatchObject({ severity: 'warning', title: 'Deck 3 has no tempo control' });
      expect(row(fixed, 'play-cue')?.state, b.base).toBe('done');
    }
  });

  it('pads alone on a turntable: worth a look with a fix, a suggestion on a real unit; nothing on an add-on or a battle mixer', () => {
    // round 13 (DDJ-XP2 style): an add-on's pads steer decks that software starts, so nothing asks the add-on for play
    for (const b of [addon(), { ...addon(), inspiredBy: REAL }]) {
      const v = check(withParts(b, [{ type: 'pads', deck: 2 }]));
      expect(sev(v, 'deck.play'), b.inspiredBy ? 'real' : 'own').toEqual([]);
      expect(v.limits.filter((l) => /started/.test(l))).toEqual([]);
    }
    for (const b of [turntable()]) {
      const v = check(withParts(b, [{ type: 'pads', deck: 2 }]));
      expect(v.issues.find((i) => i.ruleId === 'deck.play'), b.base).toMatchObject({ severity: 'warning', title: 'Deck 2 has controls but no play button', fix: { kind: 'addModule', type: 'transport', deck: 2 } });
      expect(row(v, 'play-cue')?.state, b.base).toBe('missing');
      expect(sev(check({ ...withParts(b, [{ type: 'pads', deck: 2 }]), inspiredBy: REAL }), 'deck.play'), b.base).toEqual(['info']);
    }
    expect(sev(check(buildFromTemplate('mixer', 'mix-battle')), 'deck.play')).toEqual([]);
    // the untouched add-on has no deck requirement at all
    expect(check(addon()).issues.filter((i) => i.ruleId.startsWith('deck.'))).toEqual([]);
  });
});

describe('B10: one source of truth for the counts', () => {
  it('a two-deck unit with no crossfader and no channel faders is real gear: a suggestion on a real unit, worth a look with a fix otherwise', () => {
    const b = without(essentials(), 'crossfader', 'channel-strip', 'master');
    const real = check({ ...b, inspiredBy: REAL });
    expect(real.issues.find((i) => i.ruleId === 'mix.blend')).toMatchObject({ severity: 'info', level: 'suggestion', title: 'No way to blend between your decks' });
    expect(real.issueCount).toBe(0);
    expect(real.status).toMatch(real.tone === 'limits' ? /^With limits/ : /^Complete/);
    expect(['limits', 'ok']).toContain(real.tone);
    const own = check(b).issues.find((i) => i.ruleId === 'mix.blend')!;
    expect(own).toMatchObject({ severity: 'warning', level: 'issue', fix: { kind: 'addModule', type: 'crossfader' } });
  });

  it('the two real units that used to load with an orange issue load with none', () => {
    for (const id of ['akai-afx', 'denon-dj-dn-hc4500']) {
      const at = libraryIds.indexOf(id);
      if (at < 0) continue; // the library owner may drop a unit: the rule above covers the case
      const v = check(library[at]);
      expect([id, v.issueCount, /^(Complete|With limits)/.test(v.status), v.tone === 'bad' || v.tone === 'warn']).toEqual([id, 0, true, false]);
    }
  });
});

describe('walls, sockets and real control footprints', () => {
  const onWall = (b: Build, face: 'front' | 'rear', spots: Array<[number, number]>): Build => ({
    ...b, modules: [...b.modules, ...spots.map(([x, y]) => ({ ...part({ type: 'single-button' }), x, y, face } as PlacedModule))],
  });

  it('parts on a wall are checked against that wall only: each other, and the wall\'s width and height', () => {
    const b = essentials();
    // a part on the front wall at the coordinates of the parts on top: not an overlap, the wall is another surface
    const top = b.modules[0];
    const lone = check(onWall(b, 'front', [[Math.max(4, top.x + 4), 4]]));
    expect(lone.issues.filter((i) => i.ruleId === 'fit.overlap' || i.ruleId === 'fit.out-of-bounds')).toEqual([]);
    // two parts on the same wall on top of each other
    const two = check(onWall(b, 'front', [[40, 4], [44, 4]]));
    const hit = two.issues.filter((i) => i.ruleId === 'fit.overlap');
    expect(hit).toHaveLength(1);
    expect(hit[0]).toMatchObject({ severity: 'error' });
    expect(hit[0].detail).toMatch(/front wall/);
    // the same two spots on different walls do not meet
    const split = onWall(onWall(b, 'front', [[40, 4]]), 'rear', [[44, 4]]);
    expect(check(split).issues.filter((i) => i.ruleId === 'fit.overlap')).toEqual([]);
    // past the end of the wall, and below its bottom edge
    for (const [x, y] of [[b.chassis.width + 30, 4], [40, b.chassis.height + 30]] as Array<[number, number]>) {
      const off = check(onWall(b, 'rear', [[x, y]])).issues.filter((i) => i.ruleId === 'fit.wall-bounds');
      expect(off, `${x},${y}`).toHaveLength(1);
      expect(off[0]).toMatchObject({ severity: 'error', category: 'fit' });
      expect(off[0].title).toMatch(/rear wall/);
    }
    expect(row(check(onWall(b, 'rear', [[b.chassis.width + 30, 4]])), 'fit')?.state).toBe('missing');
  });

  it('R4-15: a 10 mm tall turntable with a mains inlet and XLR outputs is told the sockets do not fit, with a fix that works', () => {
    const t = buildFromTemplate('turntable', 'tt-direct');
    const b: Build = { ...t, chassis: { ...t.chassis, height: 10 }, system: { ...t.system, power: 'internal-psu', masterOut: ['xlr', 'rca'] } };
    const v = check(b);
    const item = v.issues.find((i) => i.ruleId === 'fit.sockets')!;
    expect(item).toMatchObject({ severity: 'error', title: 'The sockets do not fit a 10 mm tall body' });
    expect(item.fix?.label).toMatch(/^Make the body \d+ mm tall$/);
    expect(v.status).not.toMatch(/Complete/);
    expect(row(v, 'fit')?.state).toBe('missing');
    const fixed = applyFixChecked(b, item.fix!);
    expect(fixed.refused).toBe(false);
    expect(fixed.build.chassis.height).toBeGreaterThanOrEqual(28);
    expect(check(fixed.build).issues.filter((i) => i.ruleId === 'fit.sockets')).toEqual([]);
    // on a real unit the shell height is our estimate of a body that exists: a note, never an issue
    expect(sev(check({ ...b, inspiredBy: REAL }), 'fit.sockets')).toEqual(['info']);
  });

  it('keys tucked into the corner beside a round platter share space without colliding: a suggestion at most', () => {
    const b = essentials();
    const r = resolveBuild(b);
    const jog = r.modules.find((m) => m.placed.type === 'jog')!;
    const disc = jog.primitives.find((p) => p.prim.kind === 'jog')!;
    const rad = disc.prim.kind === 'jog' ? disc.prim.diameter / 2 : 0;
    // a small key in each place: the corner of the jog's rectangle (clear of the disc), and the middle of the disc
    const key = resolveBuild({ ...b, modules: [{ ...part({ type: 'single-button' }), x: 0, y: 0 }] }).modules[0];
    const cap = key.primitives.find((p) => p.prim.kind === 'button')!;
    const capHalf = cap.prim.kind === 'button' ? { w: cap.prim.w / 2, h: cap.prim.h / 2 } : { w: 0, h: 0 };
    // put the key's CAP centre at (cx, cy)
    const place = (cx: number, cy: number): Build => ({ ...b, modules: [b.modules.find((m) => m.id === jog.placed.id)!, { ...part({ type: 'single-button' }), x: cx - cap.fx, y: cy - cap.fy }] });
    const pair = (x: Build) => { const rx = resolveBuild(x); return [rx.modules.find((m) => m.placed.type === 'jog')!, rx.modules.find((m) => m.placed.type === 'single-button')!] as const; };
    const d = (rad + Math.hypot(capHalf.w, capHalf.h) + 2) / Math.SQRT2;
    const corner = place(disc.fx - d, disc.fy - d);
    const [a, k] = pair(corner);
    expect(rectsOverlap(a.bounds, k.bounds, -0.01), 'the two part rectangles do overlap').toBe(true);
    expect(controlsCollide(a, k)).toBe(false);
    const v = check(corner);
    expect(v.issues.filter((i) => i.ruleId === 'fit.overlap')).toEqual([]);
    expect(v.issues.find((i) => i.ruleId === 'fit.shared-space')).toMatchObject({ severity: 'info' });
    expect(v.issues.find((i) => i.ruleId === 'fit.shared-space')?.detail).toMatch(/^These parts share space\. Fine if it is what you want\./);
    const middle = check(place(disc.fx, disc.fy));
    expect(middle.issues.filter((i) => i.ruleId === 'fit.overlap').map((i) => i.severity)).toEqual(['error']);
    expect(middle.issues.filter((i) => i.ruleId === 'fit.shared-space')).toEqual([]);
    // closer than the 1 mm clearance counts as a collision; 1.5 mm away does not
    expect(controlsCollide(...pair(place(disc.fx - rad - capHalf.w - 0.5, disc.fy)))).toBe(true);
    expect(controlsCollide(...pair(place(disc.fx - rad - capHalf.w - 1.5, disc.fy)))).toBe(false);
  });
});

describe('real gear passes and our templates are complete', () => {
  it('all eleven templates read "Complete" with zero issues and every row ticked', () => {
    expect(TEMPLATES).toHaveLength(11);
    for (const t of TEMPLATES) {
      const v = check(buildFromTemplate(t.base, t.id));
      expect([t.id, v.status.startsWith('Complete'), v.issueCount, v.done, v.tone, v.headline]).toEqual([t.id, true, 0, v.total, 'ok', 'Playable as is']);
    }
  });

  it('every library unit: zero errors and at most suggestions', { timeout: 120000 }, () => {
    expect(library.length).toBeGreaterThan(300);
    const exceptions: string[] = [];
    library.forEach((b, n) => {
      const v = check(b);
      // round 13 (LINK13): a raised band whose edge cuts a part is "worth a look" on a loaded build by design (fit.band-cuts)
      const loud = v.issues.filter((i) => i.severity !== 'info' && i.ruleId !== 'fit.band-cuts');
      if (loud.length > 0 || (!/^(Complete|With limits)/.test(v.status) && !v.issues.some((i) => i.ruleId === 'fit.band-cuts'))) exceptions.push(`${libraryIds[n]}: ${v.status}: ${loud.map((i) => `[${i.severity}] ${i.ruleId} ${i.title}`).join('; ')}`);
    });
    expect(exceptions).toEqual([]);
  });
});

describe('R4-3: checklist rows and the issue list always agree', () => {
  it('on every template, 60 library units and 300 random mutations, and every ticked row is true of the build', () => {
    const rand = rng(7);
    const pick = <T,>(list: T[]): T => list[Math.floor(rand() * list.length)];
    const seeds: Build[] = [...TEMPLATES.map((t) => buildFromTemplate(t.base, t.id)), ...Array.from({ length: 60 }, (_, n) => library[Math.floor((n * library.length) / 60)])];
    const cases: Array<[string, Build]> = seeds.map((b) => [b.name, b]);
    const audio = ['none', '2-out', '4-out', '4-in-4-out'] as const;
    for (let n = 0; n < 300; n++) {
      let b = pick(seeds);
      const steps = 1 + Math.floor(rand() * 3);
      const how: string[] = [];
      for (let s = 0; s < steps; s++) {
        const k = Math.floor(rand() * 9);
        how.push(String(k));
        if (k <= 2 && b.modules.length > 0) { const gone = pick(b.modules); b = { ...b, modules: b.modules.filter((m) => m.id !== gone.id) }; }
        else if (k === 3 && b.modules.length > 0) { const type = pick(b.modules).type; b = { ...b, modules: b.modules.filter((m) => m.type !== type) }; }
        else if (k === 4) b = { ...b, system: { ...b.system, audio: pick([...audio]) } };
        else if (k === 5) b = { ...b, system: { ...b.system, headphones: [], masterOut: rand() < 0.5 ? [] : b.system.masterOut } };
        else if (k === 6) b = b.inspiredBy ? { ...b, inspiredBy: undefined } : { ...b, inspiredBy: REAL };
        else if (k === 7 && b.modules.length > 0) { const m = pick(b.modules); b = { ...b, modules: b.modules.map((x) => (x.id === m.id ? { ...x, x: Math.round(rand() * b.chassis.width), y: Math.round(rand() * b.chassis.depth) } : x)) }; }
        else if (k === 8) b = { ...b, modules: [...b.modules, part({ type: pick(['jog', 'pads', 'transport', 'platter', 'tonearm', 'tempo', 'crossfader', 'master', 'channel-strip']), deck: 1 + Math.floor(rand() * 3), channel: 1 + Math.floor(rand() * 3) })] };
      }
      cases.push([`#${n} ${b.name} [${how.join(',')}]`, b]);
    }
    expect(cases.length).toBe(TEMPLATES.length + 60 + 300);
    const bad = cases.flatMap(([name, b]) => broken(b).map((what) => `${name}: ${what}`));
    expect(bad).toEqual([]);
    // the yardstick is not blind: it sees a ticked row that is false and a count that was tampered with
    const lying = without(essentials(), 'jog', 'tempo');
    expect(TRUE_WHEN.tempo(resolveBuild(lying))).toBe(false);
    expect(TRUE_WHEN.headphones(resolveBuild(without(essentials(), 'master')))).toBe(false);
  }, 120000);
});

describe('the rulebook', () => {
  it('knowledge/05-validity-rules.md names every rule id, and no rule id that is not in the code', async () => {
    const text = (await import('../../../../knowledge/05-validity-rules.md?raw')).default as string;
    const { RULES } = await import('./index');
    const ids = [...new Set(RULES.map((x) => x.id))];
    expect(ids.filter((id) => !text.includes(`| \`${id}\` |`))).toEqual([]);
    const tabled = [...text.matchAll(/^\| `([a-z]+\.[a-z-]+)` \|/gm)].map((m) => m[1]);
    expect([...new Set(tabled)].filter((id) => !ids.includes(id))).toEqual([]);
    expect(text).toContain(`${RULES.length} rules.`);
    for (const h of Object.values(HEADLINES)) expect(text, h).toContain(`\`${h}\``);
  });
});

describe('R4-12: one-tap fixes, measured with an independent yardstick', () => {
  it('no offered fix is refused or leaves more errors, more issues or more layout problems, and fixes do repair things', () => {
    const measure = (b: Build) => {
      const r = resolveBuild(b);
      const raw = runRules(r);
      return { errors: raw.filter((i) => i.severity === 'error').length, loud: raw.filter((i) => i.severity !== 'info').length, layout: layoutProblems(r) };
    };
    const variants: Build[] = [];
    for (const t of TEMPLATES) {
      const b = buildFromTemplate(t.base, t.id);
      for (const m of b.modules) variants.push({ ...b, modules: b.modules.filter((x) => x.id !== m.id) });
      variants.push({ ...b, system: { ...b.system, masterOut: [] } }, { ...b, system: { ...b.system, headphones: [] } });
    }
    for (let n = 0; n < 20; n++) { const b = library[Math.floor((n * library.length) / 20)]; if (b.modules.length > 1) variants.push({ ...b, modules: b.modules.slice(1) }); }
    const worse: string[] = [];
    let applied = 0; let repaired = 0;
    for (const b of variants) {
      const before = measure(b);
      for (const i of check(b).issues) for (const fix of i.fixes ?? (i.fix ? [i.fix] : [])) {
        const res = applyFixChecked(b, fix);
        const tag = `${b.name}: ${i.id}: ${fix.label}`;
        if (res.refused) { worse.push(`${tag}: offered but refused`); continue; }
        if (res.build === b) continue;
        applied += 1;
        const after = measure(res.build);
        if (after.errors > before.errors || after.loud > before.loud || after.layout > before.layout) worse.push(`${tag}: ${JSON.stringify(before)} -> ${JSON.stringify(after)}`);
        if (i.severity !== 'info' && after.loud < before.loud) repaired += 1;
      }
    }
    expect(worse).toEqual([]);
    expect(applied).toBeGreaterThan(150);
    expect(repaired).toBeGreaterThan(60);
  }, 120000);
});
