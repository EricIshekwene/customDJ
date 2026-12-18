import { beforeAll, describe, expect, it } from 'vitest';
import { estimatePowerW } from '../pricing/engine';
import { COST } from '../pricing/costTable';
import { resolveBuild } from '../resolve';
import { MAX_CHANNELS, MAX_DECKS } from '../defaults';
import { describeBuild } from '../describe';
import type { Build, Engraving, Issue, ResolvedBuild } from '../types';
import { RULES, validate } from './index';
import type { RichIssue, RichVerdict } from './index';

type Verdict = RichVerdict;
import { brandPattern, completeController, deckModules, make, mod, registerTestModules } from './testkit';

beforeAll(() => registerTestModules());

const byRule = (v: Verdict, ruleId: string): RichIssue[] => v.issues.filter((i) => i.ruleId === ruleId);
const one = (v: Verdict, ruleId: string): RichIssue => {
  const found = byRule(v, ruleId);
  expect(found, `expected exactly one ${ruleId} issue, got: ${v.issues.map((i) => i.id).join(', ')}`).toHaveLength(1);
  return found[0];
};
const eng = (id: string, x: number, y: number, more: Partial<Engraving> = {}): Engraving => ({
  id, text: 'MY RIG', x, y, size: 6, rot: 0, font: 'sans', style: 'inlay', color: '#ffffff', letterSpacing: 0.12, ...more,
});
/** what the store does with an updateEngraving fix */
function applyEngravingFix(b: Build, i: Issue): Build {
  const fix = i.fix;
  if (!fix || fix.kind !== 'updateEngraving') throw new Error(`no engraving fix on ${i.id}`);
  return { ...b, engravings: b.engravings.map((e) => (e.id === fix.engravingId ? { ...e, ...fix.patch } : e)) };
}
const errorsOf = (v: Verdict): string[] => v.issues.filter((i) => i.severity === 'error').map((i) => i.id);

const BRANDS = brandPattern();

/** wording and shape checks every verdict must pass */
function checkHygiene(v: RichVerdict): void {
  const ids = v.issues.map((i) => i.id);
  expect(new Set(ids).size).toBe(ids.length);
  const rank = { error: 0, warning: 1, info: 2 } as const;
  for (let i = 1; i < v.issues.length; i++) expect(rank[v.issues[i].severity]).toBeGreaterThanOrEqual(rank[v.issues[i - 1].severity]);
  for (const i of v.issues) {
    expect(i.title.length, i.title).toBeLessThanOrEqual(60);
    expect(i.title.length).toBeGreaterThan(0);
    expect(i.detail.length).toBeGreaterThan(20);
    expect(`${i.title} ${i.detail} ${i.fix?.label ?? ''}`).not.toMatch(BRANDS);
    expect(i.id === i.ruleId || i.id.startsWith(`${i.ruleId}:`)).toBe(true);
    if (i.fix) expect(i.fix.label.length).toBeGreaterThan(0);
  }
  expect(v.errors).toBe(v.issues.filter((i) => i.severity === 'error').length);
  expect(v.warnings).toBe(v.issues.filter((i) => i.severity === 'warning').length);
  expect(v.buildable).toBe(v.errors === 0);
  expect(v.score).toBeGreaterThanOrEqual(0);
  expect(v.score).toBeLessThanOrEqual(100);
  expect(v.checklist.length).toBeGreaterThanOrEqual(6);
  expect(v.checklist.length).toBeLessThanOrEqual(12);
  // never the same headline twice (user testing A3, C3)
  const titles = v.issues.map((i) => `${i.ruleId}|${i.title}`);
  expect(new Set(titles).size, titles.join('\n')).toBe(titles.length);
  // one measure of completeness (A5) and two words for the UI (B10)
  expect(v.done).toBe(v.checklist.filter((c) => c.done).length);
  expect(v.total).toBe(v.checklist.length);
  expect(v.score).toBe(Math.round((v.done / v.total) * 100));
  expect(v.issueCount).toBe(v.errors + v.warnings);
  // round 13: an info item behind a limit is counted as a limit, never as a suggestion
  expect(v.limitCount).toBe(v.issues.filter((i) => i.severity === 'info' && i.limit).length);
  expect(v.suggestions).toBe(v.issues.filter((i) => i.severity === 'info' && !i.limit).length);
  for (const i of v.issues) {
    expect(i.level).toBe(i.severity === 'info' ? 'suggestion' : 'issue');
    if (i.fixes) expect(i.fixes[0]).toEqual(i.fix);
  }
  // real places and plain words only (A4, A9)
  const words = [...v.issues.flatMap((i) => [i.title, i.detail, ...(i.fixes ?? (i.fix ? [i.fix] : [])).map((f) => f.label)]), ...v.checklist.flatMap((c) => [c.label, c.hint, c.fix?.label ?? ''])].join(' | ');
  expect(words).not.toMatch(/system settings|transport section|a transport|\u2014/i);
}

function check(r: ResolvedBuild): RichVerdict {
  const v = validate(r);
  checkHygiene(v);
  return v;
}

describe('rule registry', () => {
  it('has unique rule ids and at least one base per rule', () => {
    const ids = RULES.map((r) => r.id);
    expect(new Set(ids).size).toBe(ids.length);
    for (const r of RULES) expect(r.bases.length).toBeGreaterThan(0);
    expect(RULES).toHaveLength(67); // round 13: fit.band-cuts (LINK13) // keep in step with the count in knowledge/05-validity-rules.md
  });
});

describe('empty build', () => {
  it.each(['controller', 'player', 'mixer'] as const)('%s: one friendly error and nothing else', (base) => {
    const v = check(make(base, []));
    expect(v.issues).toHaveLength(1);
    expect(v.issues[0].ruleId).toBe('build.empty');
    expect(v.issues[0].severity).toBe('error');
    expect(v.buildable).toBe(false);
    expect(v.score).toBe(0);
    expect(v.checklist.every((c) => !c.done)).toBe(true);
  });
});

describe('controller completeness', () => {
  it('a complete 2-deck controller has zero errors and a full checklist', () => {
    const v = check(make('controller', completeController()));
    expect(errorsOf(v)).toEqual([]);
    expect(v.buildable).toBe(true);
    expect(v.checklist.filter((c) => !c.done).map((c) => c.id)).toEqual([]);
    expect(v.score).toBe(100);
    expect(v.checklist.map((c) => c.id)).toEqual(['decks', 'play-cue', 'jog', 'tempo', 'blend', 'headphones', 'master', 'fit', 'system']);
  });

  it('a deck without a play button is an error with an add-transport fix', () => {
    const mods = completeController().filter((m) => !(m.type === 'transport' && m.deck === 2));
    const v = check(make('controller', mods));
    const i = one(v, 'deck.play');
    expect(i.id).toBe('deck.play:2');
    expect(i.severity).toBe('error');
    // play and cue come from the same part: one row with one button, not two rows with the same button
    expect(i.title).toBe('Deck 2 has no play or cue buttons');
    expect(i.deck).toBe(2);
    expect(i.fix).toMatchObject({ kind: 'addModule', type: 'transport', deck: 2 });
    expect(byRule(v, 'deck.cue')).toHaveLength(0);
    // a deck that can play but has no cue still gets the cue warning; one that has cue but no play, the play error
    const noCue = check(make('controller', completeController().map((m) => (m.type === 'transport' && m.deck === 2 ? { ...m, params: { cue: false } } : m))));
    // (the play and cue part is already there, so there is no one-tap fix: it stays "Worth a look" all the same, review R4-2)
    expect(one(noCue, 'deck.cue')).toMatchObject({ severity: 'warning', title: 'Deck 2 has no cue button' });
    expect(one(noCue, 'deck.cue').fix).toBeUndefined();
    expect(noCue.status).toBe('1 worth a look');
    expect(noCue.checklist.find((c) => c.id === 'play-cue')).toMatchObject({ done: false, state: 'missing' });
    expect(byRule(noCue, 'deck.play')).toHaveLength(0);
    const noPlay = check(make('controller', completeController().map((m) => (m.type === 'transport' && m.deck === 2 ? { ...m, params: { play: false } } : m))));
    expect(one(noPlay, 'deck.play').title).toBe('Deck 2 has no play button');
    const item = v.checklist.find((c) => c.id === 'play-cue')!;
    expect(item.done).toBe(false);
    expect(item.fix).toMatchObject({ kind: 'addModule', type: 'transport', deck: 2 });
  });

  it('a transport with play switched off gets the error but no "add another transport" fix', () => {
    const mods = completeController().map((m) => (m.type === 'transport' && m.deck === 1 ? { ...m, params: { play: false } } : m));
    const i = one(check(make('controller', mods)), 'deck.play');
    expect(i.id).toBe('deck.play:1');
    expect(i.fix).toBeUndefined();
  });

  it('modules but no deck: a warning with a fix (mixer-style controllers are real gear)', () => {
    const v = check(make('controller', [mod('crossfader'), mod('master')]));
    expect(one(v, 'controller.needs-deck')).toMatchObject({ severity: 'warning', fix: { kind: 'addModule', type: 'transport', deck: 1 } });
    expect(v.errors).toBe(0);
  });

  it('a deck with no jog and no pitch control at all is an issue with a fix, never an error', () => {
    const v = check(make('controller', [mod('transport', { deck: 1 })]));
    const nudge = one(v, 'deck.nudge');
    expect(nudge.severity).toBe('warning');
    expect(nudge.title).toBe('Deck 1 has no jog and no pitch control');
    expect(nudge.fix).toMatchObject({ kind: 'addModule', type: 'jog', deck: 1 });
    // named once, and that one item holds both rows open: "Tempo control" is never ticked on a deck without one (N19)
    expect(v.issues.filter((i) => i.ruleId === 'deck.tempo')).toEqual([]);
    expect(v.checklist.filter((c) => c.id === 'jog' || c.id === 'tempo').map((c) => c.state)).toEqual(['missing', 'missing']);
    expect(errorsOf(v)).toEqual([]);
    expect(v.status.startsWith('Complete')).toBe(false);
  });

  it('missing tempo and jog on a button-only controller with sync: suggestions on a real unit, "Worth a look" with a fix on our own base', () => {
    const real = { id: 'x', brand: 'B', model: 'M', approximate: true };
    const v = check(make('controller', [mod('transport', { deck: 1, params: { sync: true } })], { inspiredBy: real }));
    // one item speaks for the jog and the tempo fader, and holds both checklist rows
    expect(one(v, 'deck.nudge')).toMatchObject({ severity: 'info', title: 'Deck 1 has no jog and no tempo fader' });
    expect(byRule(v, 'deck.tempo')).toHaveLength(0);
    expect(v.checklist.filter((c) => c.id === 'jog' || c.id === 'tempo').map((c) => c.state)).toEqual(['optional', 'optional']);
    expect(v.issues.filter((i) => i.severity === 'warning').map((i) => i.ruleId)).toEqual([]);
    const own = check(make('controller', [mod('transport', { deck: 1, params: { sync: true } })]));
    expect(one(own, 'deck.nudge')).toMatchObject({ severity: 'warning', fix: { kind: 'addModule', type: 'jog', deck: 1 } });
    expect(one(own, 'deck.nudge').fixes?.map((f) => f.label)).toEqual(['Add a jog wheel to deck 1', 'Add a tempo fader to deck 1']);
    expect(own.checklist.filter((c) => c.id === 'jog' || c.id === 'tempo').map((c) => c.state)).toEqual(['missing', 'missing']);
    expect(one(v, 'deck.hotcues').severity).toBe('info');
    expect(one(v, 'browse.laptop').severity).toBe('info');
    expect(errorsOf(v)).toEqual([]);
  });

  it('two decks with nothing to blend them: warning with a fix; fewer strips than decks: suggestion', () => {
    const v = check(make('controller', [...deckModules(1), ...deckModules(2), mod('master')]));
    const blend = one(v, 'mix.blend');
    expect(blend.severity).toBe('warning');
    expect(blend.fix).toMatchObject({ kind: 'addModule', type: 'crossfader' });
    const strips = one(v, 'mix.channels-per-deck');
    expect(strips.severity).toBe('info');
    expect(strips.fix).toMatchObject({ kind: 'addModule', type: 'channel-strip', channel: 1 });
    expect(one(v, 'mix.headphone-cue').title).toBe("You can't pre-listen in headphones");
  });

  it('two channel faders are enough to blend without a crossfader', () => {
    const mods = completeController().filter((m) => m.type !== 'crossfader');
    expect(byRule(check(make('controller', mods)), 'mix.blend')).toHaveLength(0);
  });

  it('four decks on two channel strips is a suggestion (a common real layout)', () => {
    const mods = [...completeController(), ...deckModules(3), ...deckModules(4)];
    const i = one(check(make('controller', mods)), 'mix.channels-per-deck');
    expect(i.severity).toBe('info');
    expect(i.title).toBe('4 decks share only 2 channel strips');
    expect(i.fix).toMatchObject({ kind: 'addModule', type: 'channel-strip', channel: 3 });
  });

  it('no master level with a sound card is "Worth a look" (a suggestion on a real unit); nothing on a MIDI-only controller', () => {
    const mods = completeController().filter((m) => m.type !== 'master');
    expect(one(check(make('controller', mods)), 'mix.master-level').severity).toBe('warning');
    expect(one(check(make('controller', mods, { inspiredBy: { id: 'x', brand: 'B', model: 'M', approximate: true } })), 'mix.master-level').severity).toBe('info');
    const midi = check(make('controller', mods, { system: { audio: 'none', headphones: [] } }));
    expect(byRule(midi, 'mix.master-level')).toHaveLength(0);
    expect(byRule(midi, 'mix.headphone-cue')).toHaveLength(0);
  });
});

describe('player', () => {
  const full = () => [mod('deck-display', { deck: 1 }), mod('browse'), ...deckModules(1)];

  it('a complete standalone player has zero errors', () => {
    const v = check(make('player', full()));
    expect(errorsOf(v)).toEqual([]);
    expect(v.score).toBe(100);
  });

  it('standalone player without a media slot: error with a setSystem fix', () => {
    const v = check(make('player', full(), { system: { mediaSlots: 0 } }));
    const i = one(v, 'standalone.media');
    expect(i.severity).toBe('error');
    expect(i.fix).toMatchObject({ kind: 'setSystem', patch: { mediaSlots: 1 } });
    expect(v.checklist.find((c) => c.id === 'media')!.done).toBe(false);
  });

  it('standalone player needs a screen, a browse knob and a sound card', () => {
    const v = check(make('player', deckModules(1), { system: { audio: 'none' } }));
    expect(one(v, 'standalone.display').fix).toMatchObject({ kind: 'addModule', type: 'deck-display', deck: 1 });
    expect(one(v, 'standalone.browse').fix).toMatchObject({ kind: 'addModule', type: 'browse' });
    expect(one(v, 'standalone.audio').fix).toMatchObject({ kind: 'setSystem', patch: { audio: '2-out' } });
    expect(v.errors).toBe(3);
  });

  it('missing cue is an error on a player; missing jog and tempo are warnings', () => {
    const v = check(make('player', [mod('deck-display', { deck: 1 }), mod('browse'), mod('transport', { deck: 1, params: { cue: false } })]));
    expect(one(v, 'deck.cue').severity).toBe('error');
    expect(one(v, 'deck.nudge').severity).toBe('warning');
    expect(one(v, 'deck.tempo').severity).toBe('warning');
  });

  it('a player with only global sections still asks for play and cue', () => {
    const v = check(make('player', [mod('browse')]));
    expect(one(v, 'deck.play')).toMatchObject({ id: 'deck.play:1', severity: 'error', title: 'Deck 1 has no play or cue buttons' });
    expect(v.checklist.find((c) => c.id === 'play-cue')).toMatchObject({ done: false, hint: 'Add play and cue buttons.' });
  });

  it('two decks on a player is just a note', () => {
    const v = check(make('player', [...full(), ...deckModules(2)]));
    expect(one(v, 'player.multi-deck').severity).toBe('info');
  });
});

describe('mixer', () => {
  const strips = (n: number) => Array.from({ length: n }, (_, i) => mod('channel-strip', { channel: i + 1 }));

  it('a complete mixer has zero errors', () => {
    const v = check(make('mixer', [...strips(2), mod('master', { params: { booth: true } }), mod('crossfader'), mod('mic')]));
    expect(errorsOf(v)).toEqual([]);
    expect(v.score).toBe(100);
  });

  it('one channel is a suggestion with an add-strip fix; no channel at all is the error', () => {
    const v = check(make('mixer', [...strips(1), mod('master')]));
    const i = one(v, 'mixer.channels');
    expect(i.severity).toBe('info');
    expect(i.fix).toMatchObject({ kind: 'addModule', type: 'channel-strip', channel: 2 });
    expect(v.checklist[0]).toMatchObject({ id: 'channels', label: 'At least one channel', done: true });
    const none = check(make('mixer', [mod('master')]));
    expect(one(none, 'mixer.channels')).toMatchObject({ severity: 'error', title: 'Your mixer has no channels', fix: { kind: 'addModule', type: 'channel-strip', channel: 1 } });
    expect(none.checklist[0].done).toBe(false);
  });

  it('aggregates channels that miss the same control', () => {
    const mods = [
      mod('channel-strip', { channel: 1 }),
      mod('channel-strip', { channel: 2, params: { eq: false, fader: false } }),
      mod('channel-strip', { channel: 3, params: { eq: false, trim: false, cue: false } }),
      mod('master'),
    ];
    const v = check(make('mixer', mods));
    expect(one(v, 'mixer.trim').title).toBe('Channel 3 has no trim');
    expect(one(v, 'mixer.trim').severity).toBe('info');
    expect(one(v, 'mixer.cue').severity).toBe('info');
    // every real channel strip has a fader and EQ, so those two rules are gone
    expect(RULES.map((r) => r.id)).not.toContain('mixer.channel-fader');
    expect(RULES.map((r) => r.id)).not.toContain('mixer.eq');
    expect(byRule(v, 'mixer.channel-fader')).toHaveLength(0);
    expect(byRule(v, 'mixer.eq')).toHaveLength(0);
    expect(v.checklist.map((c) => c.id)).toEqual(['channels', 'trim', 'master', 'headphones', 'io', 'fit', 'system']);
    expect(v.checklist.find((c) => c.id === 'trim')).toMatchObject({ level: 'recommended' });
  });

  it('no master level and no headphone level are warnings with a fix, no crossfader only a note', () => {
    const v = check(make('mixer', strips(2)));
    expect(one(v, 'mix.master-level')).toMatchObject({ severity: 'warning', fix: { kind: 'addModule', type: 'master' } });
    expect(v.errors).toBe(0);
    expect(one(v, 'mix.headphone-level').severity).toBe('warning');
    expect(one(v, 'mixer.no-crossfader').severity).toBe('info');
  });

  it('MIDI-only mixer is a note; a deck on a mixer joins the checklist instead of raising a note', () => {
    const v = check(make('mixer', [...strips(2), mod('master'), mod('transport', { deck: 1 })], { system: { audio: 'none', headphones: [] } }));
    expect(one(v, 'mixer.midi-only')).toMatchObject({ severity: 'info', fix: { kind: 'setSystem', patch: { audio: '4-in-4-out' } } });
    expect(v.errors).toBe(0);
    // the "deck controls on a mixer, that is your call" note is gone: the name and the checklist say it (user testing B2)
    expect(byRule(v, 'mixer.has-decks')).toHaveLength(0);
    expect(v.checklist.map((c) => c.id)).toContain('play-cue');
    // once a mixer carries a deck, that deck is checked like any other (user testing B1)
    expect(byRule(v, 'deck.nudge')).toHaveLength(1);
    expect(v.checklist.filter((c) => c.id === 'jog' || c.id === 'tempo').map((c) => c.state)).toEqual(['missing', 'missing']);
  });

  it('a deck on a mixer base still needs play and cue', () => {
    const v = check(make('mixer', [...strips(2), mod('master'), mod('jog', { deck: 1 }), mod('jog', { deck: 2 })]));
    // one row for both decks, with both named and one fix per deck (user testing A3)
    const play = one(v, 'deck.play');
    expect(play.title).toBe('Decks 1 and 2 have no play or cue buttons');
    expect(play.decks).toEqual([1, 2]);
    expect(play.detail).toContain('those decks');
    expect(play.fixes?.map((f) => f.label)).toEqual(['Add play and cue buttons to deck 1', 'Add play and cue buttons to deck 2']);
    expect(byRule(v, 'deck.cue')).toHaveLength(0);
    expect(v.errors).toBeGreaterThan(0);
  });
});

describe('system rules', () => {
  it('motorized jog on USB bus power: error with a power-adapter fix', () => {
    const mods = completeController().map((m) => (m.type === 'jog' ? { ...m, params: { motorized: true, size: 180 } } : m));
    const v = check(make('controller', mods));
    const i = one(v, 'system.motor-power');
    expect(i.severity).toBe('error');
    expect(i.fix).toMatchObject({ kind: 'setSystem', patch: { power: 'dc-adapter' } });
    expect(byRule(v, 'system.power-budget')).toHaveLength(0);
    const fixed = check(make('controller', mods, { system: { power: 'dc-adapter' } }));
    expect(byRule(fixed, 'system.motor-power')).toHaveLength(0);
  });

  it('power budget follows the cost-table limits', () => {
    const seen = new Set<string>();
    for (const count of [0, 4, 16, 64, 256, 1024, 4096, 16384]) {
      const r = make('controller', [mod('transport', { deck: 1 }), mod('pads', { deck: 1, params: { count } })]);
      const watts = estimatePowerW(r);
      const found = byRule(validate(r), 'system.power-budget');
      if (watts > COST.power.usbCLimit) {
        seen.add('error');
        expect(found).toHaveLength(1);
        expect(found[0].severity).toBe('error');
        expect(found[0].fix).toMatchObject({ kind: 'setSystem', patch: { power: 'dc-adapter' } });
      } else if (watts > COST.power.usb2BusLimit) {
        seen.add('info');
        expect(found).toHaveLength(1);
        expect(found[0].severity).toBe('info');
      } else {
        seen.add('ok');
        expect(found).toHaveLength(0);
      }
      const onAdapter = make('controller', [mod('transport', { deck: 1 }), mod('pads', { deck: 1, params: { count } })], { system: { power: 'dc-adapter' } });
      expect(byRule(validate(onAdapter), 'system.power-budget')).toHaveLength(0);
    }
    expect(seen.has('error')).toBe(true);
  });

  it('headphone, mic, booth and master-output mismatches', () => {
    const mods = [...completeController().filter((m) => m.type !== 'master'), mod('master', { params: { booth: true } }), mod('mic')];
    const v = check(make('controller', mods, { system: { headphones: [], micInputs: 0, boothOut: false, masterOut: [] } }));
    expect(one(v, 'system.headphone-socket')).toMatchObject({ severity: 'warning', fix: { kind: 'setSystem' } });
    expect(one(v, 'system.mic-input')).toMatchObject({ severity: 'warning', fix: { kind: 'setSystem', patch: { micInputs: 1 } } });
    expect(one(v, 'system.booth-out')).toMatchObject({ severity: 'warning', fix: { kind: 'setSystem', patch: { boothOut: true } } });
    expect(one(v, 'system.master-out')).toMatchObject({ severity: 'error', fix: { kind: 'setSystem', patch: { masterOut: ['rca'] } } });
  });

  it('sockets without controls are only notes', () => {
    const v = check(make('controller', completeController(), { system: { boothOut: true, micInputs: 1, link: true } }));
    expect(one(v, 'system.mic-control').severity).toBe('info');
    expect(one(v, 'system.booth-control').severity).toBe('info');
    expect(one(v, 'system.link-controller').severity).toBe('info');
  });

  it('MIDI-only controller: headphone sockets are only a note, nothing above info', () => {
    const base = check(make('controller', completeController()));
    expect(base.errors + base.warnings).toBe(0);
    const v = check(make('controller', completeController(), { system: { audio: 'none' } }));
    const i = one(v, 'system.headphones-no-audio');
    expect(i).toMatchObject({ severity: 'info', title: 'Headphone sockets do nothing without a sound card', fix: { kind: 'setSystem', patch: { headphones: [] }, label: 'Remove the headphone sockets' } });
    expect(v.issues.filter((x) => x.severity !== 'info').map((x) => x.id)).toEqual([]);
    expect(v.buildable).toBe(true);
    expect(v.score).toBe(100);
    const cleared = check(make('controller', completeController(), { system: { audio: 'none', headphones: [] } }));
    expect(byRule(cleared, 'system.headphones-no-audio')).toHaveLength(0);
  });

  it('MIDI-only with every socket and control still present: nothing above info, on every base', () => {
    const sys = { audio: 'none' as const, boothOut: true, micInputs: 2, lineInputs: 2, phonoInputs: 2, link: true };
    const ctl = check(make('controller', [...completeController(), mod('mic'), mod('master', { id: 'm2', params: { booth: true } })].filter((m, _, all) => m.type !== 'master' || m.id === 'm2' || !all.some((x) => x.id === 'm2')), { system: sys }));
    expect(ctl.issues.filter((x) => x.severity !== 'info').map((x) => x.id)).toEqual([]);
    const mix = check(make('mixer', [mod('channel-strip', { channel: 1 }), mod('channel-strip', { channel: 2 }), mod('master', { params: { booth: true } }), mod('mic')], { system: sys }));
    expect(mix.issues.filter((x) => x.severity !== 'info').map((x) => x.id)).toEqual([]);
    expect(mix.score).toBe(100);
  });

  it('inputs on a sound card without inputs: warning; with no sound card: note', () => {
    for (const audio of ['2-out', '4-out'] as const) {
      const v = check(make('controller', completeController(), { system: { audio, lineInputs: 1, phonoInputs: 1 } }));
      expect(one(v, 'system.inputs-no-audio-in')).toMatchObject({ severity: 'warning', fix: { kind: 'setSystem', patch: { audio: '4-in-4-out' } } });
    }
    const ok = check(make('controller', completeController(), { system: { audio: '4-in-4-out', lineInputs: 2 } }));
    expect(byRule(ok, 'system.inputs-no-audio-in')).toHaveLength(0);
    const none = check(make('controller', completeController(), { system: { audio: '2-out' } }));
    expect(byRule(none, 'system.inputs-no-audio-in')).toHaveLength(0);
    const midi = check(make('controller', completeController(), { system: { audio: 'none', phonoInputs: 2 } }));
    expect(one(midi, 'system.inputs-no-audio-in')).toMatchObject({ severity: 'info', fix: { kind: 'setSystem', patch: { lineInputs: 0, phonoInputs: 0 } } });
  });

  it('USB power note talks about a power source in standalone mode, a port in controller mode', () => {
    let checked = 0;
    for (const count of [16, 64, 256, 1024]) {
      const mods = () => [mod('transport', { deck: 1 }), mod('pads', { deck: 1, params: { count } })];
      const solo = byRule(validate(make('controller', mods(), { system: { mode: 'standalone' } })), 'system.power-budget')[0];
      const laptop = byRule(validate(make('controller', mods())), 'system.power-budget')[0];
      if (solo?.severity === 'info') {
        checked += 1;
        expect(solo.title).toBe('Needs a USB-C power source');
        expect(solo.detail).toContain('a USB-C power source');
        expect(`${solo.title} ${solo.detail}`).not.toMatch(/port|laptop/i);
      }
      if (laptop?.severity === 'info') expect(laptop.title).toBe('Plug it into a USB-C port');
      if (solo?.severity === 'error') expect(solo.detail).toContain('USB-C power source');
    }
    expect(checked).toBeGreaterThan(0);
  });

  it('standalone: a touch screen counts as a way to browse', () => {
    const noBrowse = completeController().filter((m) => m.type !== 'browse');
    const sys = { mode: 'standalone' as const, power: 'dc-adapter' as const, mediaSlots: 1 };
    const touch = check(make('controller', [...noBrowse, mod('main-display')], { system: sys }));
    expect(byRule(touch, 'standalone.browse')).toHaveLength(0);
    expect(byRule(touch, 'standalone.display')).toHaveLength(0);
    // a screen without touch does not count
    const plain = check(make('controller', [...noBrowse, mod('deck-display', { deck: 1 })], { system: sys }));
    expect(one(plain, 'standalone.browse')).toMatchObject({ severity: 'error', fix: { kind: 'addModule', type: 'browse' } });
    expect(one(plain, 'standalone.browse').detail).toContain('touch screen');
  });

  it('external inputs without channel strips: warning', () => {
    const v = check(make('controller', [...deckModules(1)], { system: { phonoInputs: 2 } }));
    expect(one(v, 'system.inputs-no-channels')).toMatchObject({ severity: 'warning', fix: { kind: 'addModule', type: 'channel-strip', channel: 1 } });
  });

  it('standalone controller needs screen, browse, media and audio', () => {
    const mods = completeController().filter((m) => m.type !== 'browse');
    const v = check(make('controller', mods, { system: { mode: 'standalone', power: 'dc-adapter' } }));
    expect(errorsOf(v).sort()).toEqual(['standalone.browse', 'standalone.display', 'standalone.media']);
    expect(one(v, 'standalone.display').fix).toMatchObject({ kind: 'addModule', type: 'main-display' });
    expect(byRule(v, 'browse.laptop')).toHaveLength(0);
  });
});

describe('fit rules', () => {
  it('overlapping sections: one error per pair with a tidy-up fix', () => {
    const mods = [mod('transport', { id: 'a', deck: 1, x: 20, y: 20 }), mod('tempo', { id: 'b', deck: 1, x: 40, y: 30 }), mod('jog', { id: 'c', deck: 1, x: 300, y: 20 })];
    const v = check(make('controller', mods, { arrange: false }));
    const i = one(v, 'fit.overlap');
    expect(i.id).toBe('fit.overlap:a+b');
    expect(i.severity).toBe('error');
    expect(i.moduleIds).toEqual(['a', 'b']);
    expect(i.fix).toMatchObject({ kind: 'autoArrange' });
    expect(v.checklist.find((c) => c.id === 'fit')).toMatchObject({ done: false, fix: { kind: 'autoArrange' } });
  });

  it('a section outside the chassis: error with a fit-chassis fix', () => {
    const mods = [mod('transport', { id: 'a', deck: 1, x: 640, y: 20 }), mod('tempo', { id: 'b', deck: 1, x: 20, y: 20 })];
    const v = check(make('controller', mods, { arrange: false }));
    const i = one(v, 'fit.out-of-bounds');
    expect(i.id).toBe('fit.out-of-bounds:a');
    expect(i.severity).toBe('error');
    expect(i.fix).toMatchObject({ kind: 'fitChassis' });
  });

  it('sections that touch without overlapping raise nothing (footprints already include padding)', () => {
    const mods = [mod('transport', { id: 'a', deck: 1, x: 20, y: 20 }), mod('tempo', { id: 'b', deck: 1, x: 100, y: 20, params: { travel: 10 } }), mod('stems', { id: 'c', deck: 1, x: 20, y: 60 })];
    const v = check(make('controller', mods, { arrange: false }));
    expect(byRule(v, 'fit.overlap')).toHaveLength(0);
    expect(byRule(v, 'fit.tight')).toHaveLength(0);
    expect(RULES.map((r) => r.id)).not.toContain('fit.tight');
  });

  it('oversized chassis and a chassis much bigger than the content are notes; both offer the shrink fix', () => {
    const v = check(make('controller', [mod('transport', { deck: 1, x: 20, y: 20 }), mod('tempo', { deck: 1, x: 200, y: 20 }), mod('stems', { deck: 1, x: 300, y: 20 })], { arrange: false, chassis: { width: 1000, depth: 520 } }));
    expect(one(v, 'fit.too-big')).toMatchObject({ severity: 'info', fix: { kind: 'fitChassis' } });
    expect(one(v, 'fit.unused-space')).toMatchObject({ severity: 'info', fix: { kind: 'fitChassis' } });
  });

  it('a sparse but tight layout gets no unused-space note', () => {
    // auto-arranged: the chassis is already exactly what the fit fix would produce
    const sparse = make('controller', [mod('jog', { deck: 1, params: { size: 300 } }), mod('transport', { deck: 1 }), mod('stems', { deck: 1 }), mod('tempo', { deck: 2, params: { travel: 20 } }), mod('transport', { deck: 2 })]);
    const v = check(sparse);
    expect(byRule(v, 'fit.unused-space')).toHaveLength(0);
    // 10 % more area than needed: still quiet
    const { width, depth } = sparse.build.chassis;
    const slightly = check(make('controller', sparse.build.modules, { arrange: false, chassis: { width: Math.round(width * 1.1), depth } }));
    expect(byRule(slightly, 'fit.unused-space')).toHaveLength(0);
    // 30 % more: note, with a fix that really shrinks
    const roomy = check(make('controller', sparse.build.modules, { arrange: false, chassis: { width: Math.round(width * 1.3), depth } }));
    expect(one(roomy, 'fit.unused-space')).toMatchObject({ severity: 'info', fix: { kind: 'fitChassis' } });
  });

  it('too big but already tight: a note without a do-nothing fix', () => {
    // one part that is wider than a flight case on its own, so no arrangement can make the unit smaller
    const mods = [mod('transport', { deck: 1 }), mod('pads', { deck: 1, params: { size: 240, count: 4 } })];
    const r = make('controller', mods);
    expect(r.build.chassis.width).toBeGreaterThan(900);
    const i = one(check(r), 'fit.too-big');
    expect(i.severity).toBe('info');
    expect(i.fix).toBeUndefined();
    expect(byRule(validate(r), 'fit.unused-space')).toHaveLength(0);
  });

  it('an engraving that leaves the faceplate: warning with a fix that brings it back', () => {
    const b = make('controller', completeController()).build;
    const inside = check(resolveBuild({ ...b, engravings: [eng('e1', b.chassis.width / 2, b.chassis.depth - 8)] }));
    expect(byRule(inside, 'fit.engraving-off-plate')).toHaveLength(0);
    const off = check(resolveBuild({ ...b, engravings: [eng('e1', b.chassis.width / 2, b.chassis.depth - 8), eng('e2', b.chassis.width + 40, 20, { text: 'TWO' }), eng('e3', 20, -5, { text: 'THREE' }), eng('e4', 4, 30, { text: 'FOUR' })] }));
    const found = byRule(off, 'fit.engraving-off-plate');
    expect(found.map((i) => i.id)).toEqual(['fit.engraving-off-plate:e2', 'fit.engraving-off-plate:e3', 'fit.engraving-off-plate:e4']);
    for (const i of found) {
      expect(i.severity).toBe('warning');
      expect(i.step).toBe('engrave');
      expect(i.fix).toMatchObject({ kind: 'updateEngraving', label: 'Move it back onto the faceplate' });
      expect(i.detail).toContain('Build, Engraving');
    }
    // pressing every fix leaves nothing off the plate
    let fixed = off;
    let build = { ...b, engravings: [eng('e1', b.chassis.width / 2, b.chassis.depth - 8), eng('e2', b.chassis.width + 40, 20, { text: 'TWO' }), eng('e3', 20, -5, { text: 'THREE' }), eng('e4', 4, 30, { text: 'FOUR' })] };
    for (const i of found) build = applyEngravingFix(build, i);
    fixed = check(resolveBuild(build));
    expect(byRule(fixed, 'fit.engraving-off-plate')).toHaveLength(0);
  });

  it('a very heavy build gets a note', () => {
    const v = check(make('controller', completeController(), { chassis: { width: 1800, depth: 1200, material: 'steel', faceMaterial: 'steel' } }));
    expect(one(v, 'fit.heavy').severity).toBe('info');
  });
});

describe('ergonomics and workflow', () => {
  it('tiny pads, tiny scratch jogs, small motor platters, short tempo faders', () => {
    const mods = [
      mod('transport', { deck: 1 }), mod('pads', { deck: 1, params: { size: 18 } }), mod('jog', { deck: 1, params: { size: 100, top: 'vinyl' } }), mod('tempo', { deck: 1, params: { travel: 45 } }),
      mod('transport', { deck: 2 }), mod('jog', { deck: 2, params: { size: 150, motorized: true } }),
    ];
    const v = check(make('controller', mods, { system: { power: 'dc-adapter' } }));
    // real gear ships with all of these, so they are suggestions (round 5)
    expect(one(v, 'ergo.small-pads').severity).toBe('info');
    expect(one(v, 'ergo.small-scratch-jog')).toMatchObject({ severity: 'info', deck: 1 });
    const motor = one(v, 'ergo.small-motor-platter');
    expect(motor).toMatchObject({ severity: 'info', deck: 2, fix: { kind: 'setParam', key: 'size', label: 'Make it a 7 inch platter' } });
    expect(one(v, 'ergo.short-tempo').severity).toBe('info');
  });

  it('a motorized platter under 178 mm always gets the note, even a tiny one, and 178 mm is fine', () => {
    for (const size of [90, 127, 152, 177]) {
      const v = check(make('controller', [mod('transport', { deck: 1 }), mod('jog', { id: 'j', deck: 1, params: { size, motorized: true } })], { system: { power: 'dc-adapter' } }));
      expect(one(v, 'ergo.small-motor-platter')).toMatchObject({ id: 'ergo.small-motor-platter:j:jog', severity: 'info', moduleIds: ['j'] });
      expect(byRule(v, 'ergo.small-scratch-jog')).toHaveLength(0);
    }
    const ok = check(make('controller', [mod('transport', { deck: 1 }), mod('jog', { deck: 1, params: { size: 178, motorized: true } })], { system: { power: 'dc-adapter' } }));
    expect(byRule(ok, 'ergo.small-motor-platter')).toHaveLength(0);
  });

  it('carbon crossfader on a scratch build: a note with a setParam fix', () => {
    const mods = completeController().map((m) => (m.type === 'crossfader' ? { ...m, id: 'xf', params: { tech: 'carbon' } } : m.type === 'jog' ? { ...m, params: { top: 'vinyl' } } : m));
    const i = one(check(make('controller', mods)), 'ergo.carbon-crossfader');
    expect(i.severity).toBe('info');
    expect(i.fix).toMatchObject({ kind: 'setParam', moduleId: 'xf', key: 'tech', value: 'magnetic' });
    const noScratch = completeController().map((m) => (m.type === 'crossfader' ? { ...m, params: { tech: 'carbon' } } : m));
    expect(byRule(check(make('controller', noScratch)), 'ergo.carbon-crossfader')).toHaveLength(0);
  });

  it('play button at the back of a controller is allowed, with a note', () => {
    const mods = [mod('transport', { id: 't', deck: 1, x: 20, y: 10 }), mod('jog', { deck: 1, x: 20, y: 150 })];
    const v = check(make('controller', mods, { arrange: false }));
    expect(one(v, 'ergo.play-top')).toMatchObject({ severity: 'info', deck: 1 });
    expect(byRule(v, 'deck.play')).toHaveLength(0);
  });

  it('stems: a note in controller mode and in standalone (it has no one-tap fix, so it is never an issue: B10)', () => {
    const mods = [...completeController(), mod('stems', { deck: 1 })];
    expect(one(check(make('controller', mods)), 'workflow.stems').severity).toBe('info');
    expect(one(check(make('controller', mods, { system: { mode: 'standalone', power: 'dc-adapter', mediaSlots: 1 } })), 'workflow.stems').severity).toBe('info');
  });

  it('C2 / R3-2: a second copy on one deck offers "move it" only to a deck the build has and that lacks the part, else "remove"', () => {
    // deck 3 exists (it has a jog) and has no transport: the move is offered first, then "remove"
    const mods = [...completeController(), mod('jog', { deck: 3 }), mod('transport', { id: 'extra', deck: 2 })];
    const i = one(check(make('controller', mods)), 'workflow.duplicate');
    expect(i.id).toBe('workflow.duplicate:extra');
    expect(i.severity).toBe('warning');
    expect(i.title).toBe('Deck 2 has 2 transports');
    expect(i.fix).toMatchObject({ kind: 'assign', moduleId: 'extra', deck: 3, label: 'Move one to deck 3' });
    expect(i.fixes?.[1]).toMatchObject({ kind: 'removeModule', moduleId: 'extra', label: 'Remove the extra one' });
    // R3-2: no deck 3 in the build: a move there would start an empty deck, so only "remove" is on offer
    const alone = one(check(make('controller', [...completeController(), mod('transport', { id: 'extra', deck: 2 })])), 'workflow.duplicate');
    expect(alone.fix).toMatchObject({ kind: 'removeModule', moduleId: 'extra', label: 'Remove the extra one' });
    expect(alone.fixes).toHaveLength(1);
    // no deck left: only "remove" is on offer
    const full = Array.from({ length: MAX_DECKS }, (_, d) => mod('transport', { deck: d + 1 }));
    const none = one(check(make('controller', [...full, mod('transport', { id: 'x', deck: 1 })])), 'workflow.duplicate');
    expect(none.fix).toMatchObject({ kind: 'removeModule', moduleId: 'x' });
    // a second master section cannot move anywhere
    expect(one(check(make('controller', [...completeController(), mod('master', { id: 'm2' })])), 'workflow.duplicate').fix).toMatchObject({ kind: 'removeModule', moduleId: 'm2' });
  });

  it('C3: five jog wheels on deck 1 are ONE warning with the right count', () => {
    const extras = [1, 2, 3, 4].map((n) => mod('jog', { id: `j${n}`, deck: 1 }));
    const v = check(make('controller', [...completeController(), mod('transport', { deck: 3 }), ...extras]));
    const i = one(v, 'workflow.duplicate');
    expect(i.title).toBe('Deck 1 has 5 jog wheels');
    expect(i.moduleIds).toHaveLength(5);
    expect(i.deck).toBe(1);
    expect(i.fix).toMatchObject({ kind: 'assign', moduleId: 'j4', deck: 3, label: 'Move one to deck 3' });
    expect(i.fixes?.[1]).toMatchObject({ kind: 'removeModule', label: 'Remove one of the extras' });
  });

  it('A3: the same note on two decks is one note that names both decks and has an action', () => {
    const mods = completeController().map((m) => (m.type === 'tempo' ? { ...m, params: { travel: 45 } } : m.type === 'pads' ? { ...m, params: { size: 18 } } : m));
    const v = check(make('controller', mods));
    const tempo = one(v, 'ergo.short-tempo');
    expect(tempo.title).toBe('Decks 1 and 2 have a 45 mm tempo fader');
    expect(tempo.level).toBe('suggestion');
    expect(tempo.moduleIds).toHaveLength(2);
    expect(tempo.fix).toMatchObject({ kind: 'setParam', key: 'travel', value: 100, label: 'Use a 100 mm fader on deck 1' });
    expect(tempo.fixes).toHaveLength(2);
    // any other rule that reports once per part is merged the same way
    const pads = one(v, 'ergo.small-pads');
    expect(pads.title).toBe('Decks 1 and 2: 18 mm pads are small for finger drumming');
    expect(pads.moduleIds).toHaveLength(2);
    // one deck only: named, no "decks"
    const single = one(check(make('controller', completeController().map((m) => (m.type === 'tempo' && m.deck === 2 ? { ...m, params: { travel: 45 } } : m)))), 'ergo.short-tempo');
    expect(single).toMatchObject({ title: 'Deck 2 has a 45 mm tempo fader', deck: 2, fix: { label: 'Use a longer fader' } });
  });

  it('unknown section types are reported, not dropped silently', () => {
    const v = check(make('controller', [...completeController(), mod('hologram', { id: 'h1' })]));
    expect(one(v, 'build.unknown-module')).toMatchObject({ severity: 'warning', fix: { kind: 'removeModule', moduleId: 'h1' } });
  });
});

describe('checklist and score', () => {
  it('score never drops while a controller is completed in build order', () => {
    const centre = [mod('crossfader'), mod('master'), mod('channel-strip', { channel: 1 }), mod('channel-strip', { channel: 2 })];
    const steps = [
      [],
      centre,
      [...centre, mod('transport', { deck: 1 }), mod('transport', { deck: 2 })],
      [...centre, mod('transport', { deck: 1 }), mod('transport', { deck: 2 }), mod('jog', { deck: 1 }), mod('jog', { deck: 2 })],
      [...centre, mod('transport', { deck: 1 }), mod('transport', { deck: 2 }), mod('jog', { deck: 1 }), mod('jog', { deck: 2 }), mod('tempo', { deck: 1 }), mod('tempo', { deck: 2 })],
    ];
    const scores = steps.map((mods) => check(make('controller', mods)).score);
    for (let i = 1; i < scores.length; i++) expect(scores[i], `scores: ${scores.join(' → ')}`).toBeGreaterThanOrEqual(scores[i - 1]);
    expect(scores[0]).toBe(0);
    expect(scores[scores.length - 1]).toBe(100);
    expect(new Set(scores).size).toBeGreaterThan(2);
  });

  it('info notes never lower the score: no errors and no warnings means 100', () => {
    // play at the back, booth and mic sockets without controls, link in controller mode, no browse knob
    const mods = completeController().filter((m) => m.type !== 'browse');
    const v = check(make('controller', mods, { system: { boothOut: true, micInputs: 1, link: true, audio: 'none' } }));
    expect(v.errors + v.warnings).toBe(0);
    expect(v.issues.length).toBeGreaterThanOrEqual(2);
    expect(v.issues.every((i) => i.severity === 'info')).toBe(true);
    expect(v.score).toBe(100);
    expect(v.checklist.every((c) => c.done && c.fix === undefined)).toBe(true);
  });

  it('A5: the score is the checklist: 7 of 9 done is 78, whatever the level of the open rows', () => {
    // (no master section: no headphone level knob and no master level knob, two warnings with a fix, two rows open)
    const v = check(make('controller', completeController().filter((m) => m.type !== 'master')));
    const open = v.checklist.filter((c) => !c.done);
    expect(open.map((c) => c.id)).toEqual(['headphones', 'master']);
    expect(open.map((c) => c.state)).toEqual(['missing', 'missing']);
    expect(open[0].level).toBe('recommended');
    expect([v.done, v.total]).toEqual([7, 9]);
    expect(v.score).toBe(78);
    const required = check(make('controller', completeController(), { system: { masterOut: [] } }));
    expect(required.checklist.filter((c) => !c.done).map((c) => c.id)).toEqual(['master']);
    expect(required.score).toBe(89);
  });

  it('every base has an ordered 6–9 item checklist with hints', () => {
    for (const base of ['controller', 'player', 'mixer'] as const) {
      const v = validate(make(base, []));
      expect(v.checklist.length).toBeGreaterThanOrEqual(6);
      expect(v.checklist.length).toBeLessThanOrEqual(9);
      for (const c of v.checklist) { expect(c.label.length).toBeGreaterThan(3); expect(c.hint.length).toBeGreaterThan(10); }
    }
  });
});

describe('user testing round 1', () => {
  const strips = (n: number) => Array.from({ length: n }, (_, i) => mod('channel-strip', { channel: i + 1 }));
  const fullDeck = (deck: number) => [mod('transport', { deck }), mod('jog', { deck }), mod('tempo', { deck })];

  it('A4: checklist hints name real steps of the app', () => {
    for (const base of ['controller', 'player', 'mixer'] as const) {
      const v = validate(make(base, []));
      const system = v.checklist.find((c) => c.id === 'system')!;
      expect(system.hint).toBe('Open the Connect step and check the power source and the sockets.');
      expect(system.step).toBe('system');
      for (const c of v.checklist) expect(c.hint).not.toMatch(/settings/i);
    }
    const media = validate(make('player', [mod('transport', { deck: 1 })], { system: { mediaSlots: 0 } })).checklist.find((c) => c.id === 'media')!;
    expect(media.hint).toContain('Connect step');
  });

  it('A9: a missing play button is asked for in plain words, with the deck named', () => {
    const mods = completeController().filter((m) => !(m.type === 'transport' && m.deck === 1));
    const v = check(make('controller', mods));
    const row = v.checklist.find((c) => c.id === 'play-cue')!;
    expect(row.done).toBe(false);
    expect(row.hint).toBe('Add play and cue buttons to deck 1.');
    expect(row.fix).toMatchObject({ kind: 'addModule', type: 'transport', deck: 1, label: 'Add play and cue buttons to deck 1' });
    const both = check(make('controller', completeController().filter((m) => m.type !== 'transport')));
    expect(both.checklist.find((c) => c.id === 'play-cue')!.hint).toBe('Add play and cue buttons to decks 1 and 2.');
  });

  it('B2: a mixer that carries full decks is an all-in-one, and its checklist covers the decks', () => {
    const plain = make('mixer', [...strips(4), mod('master')]);
    expect(describeBuild(plain)).toMatchObject({ kind: 'mixer', label: 'Mixer', summary: '4 channels', changed: false });
    expect(validate(plain).checklist.map((c) => c.id)).not.toContain('play-cue');

    const r = make('mixer', [...strips(4), mod('master'), ...fullDeck(1), ...fullDeck(2)]);
    expect(describeBuild(r)).toMatchObject({ kind: 'all-in-one', label: 'All-in-one', summary: '2 decks + 4 channels', title: 'All-in-one, 2 decks + 4 channels', changed: true });
    const v = check(r);
    expect(v.checklist.map((c) => c.id)).toEqual(['channels', 'trim', 'play-cue', 'jog', 'tempo', 'master', 'headphones', 'io', 'fit', 'system']);
    expect(v.errors + v.warnings).toBe(0);
    // no "deck controls on a mixer, that is your call" note: nothing to act on, so nothing is shown
    expect(byRule(v, 'mixer.has-decks')).toHaveLength(0);
    expect(v.issues.map((i) => `${i.title} ${i.detail}`).join(' ')).not.toMatch(/your call/i);

    // a deck that is not finished keeps its own row open, with the deck named
    const partial = check(make('mixer', [...strips(4), mod('master'), ...fullDeck(1), mod('jog', { deck: 2 })]));
    const tempo = partial.checklist.find((c) => c.id === 'play-cue')!;
    expect(tempo).toMatchObject({ done: false, hint: 'Add play and cue buttons to deck 2.', fix: { kind: 'addModule', type: 'transport', deck: 2 } });
    expect(partial.score).toBeLessThan(100);

    // decks without a matching channel: the note offers the strip that deck needs
    const short = one(check(make('mixer', [...strips(2), mod('master'), ...fullDeck(1), ...fullDeck(4)])), 'mixer.has-decks');
    expect(short).toMatchObject({ severity: 'info', title: 'Deck 4 has no channel strip of its own', deck: 4 });
    expect(short.fix).toMatchObject({ kind: 'addModule', type: 'channel-strip', channel: 4, label: 'Add a channel strip for deck 4' });
  });

  it('B2: players and controllers are named after their parts too', () => {
    expect(describeBuild(make('player', fullDeck(1))).kind).toBe('player');
    expect(describeBuild(make('player', [...fullDeck(1), ...fullDeck(2)]))).toMatchObject({ kind: 'multi-player', summary: '2 decks, no mixer section' });
    expect(describeBuild(make('player', [...fullDeck(1), ...fullDeck(2), ...strips(2)]))).toMatchObject({ kind: 'all-in-one', title: 'All-in-one, 2 decks + 2 channels' });
    expect(describeBuild(make('controller', completeController()))).toMatchObject({ kind: 'controller', summary: '2 decks + 2 channels', changed: false });
    // a controller with no mixer section says so, in the name and in the checklist
    const bare = make('controller', [...fullDeck(1), ...fullDeck(2)]);
    expect(describeBuild(bare).summary).toBe('2 decks, no mixer section');
    expect(validate(bare).checklist.find((c) => c.id === 'blend')!.hint).toContain('no mixer section');
    // a mixer with a jog but no play button is not an all-in-one yet
    expect(describeBuild(make('mixer', [...strips(2), mod('jog', { deck: 1 })])).kind).toBe('mixer');
  });

  it('B8: no "control messages only is a valid choice" note next to "standalone needs a sound card"', () => {
    const mods = [...strips(2), mod('master'), mod('main-display')];
    for (const mode of ['standalone', 'hybrid'] as const) {
      const v = check(make('mixer', mods, { system: { mode, audio: 'none', headphones: [], mediaSlots: 1 } }));
      expect(one(v, 'standalone.audio').severity).toBe('error');
      expect(byRule(v, 'mixer.midi-only')).toHaveLength(0);
      expect(v.issues.map((i) => i.detail).join(' ')).not.toMatch(/valid choice/i);
    }
    expect(one(check(make('mixer', mods, { system: { mode: 'controller', audio: 'none', headphones: [] } })), 'mixer.midi-only').severity).toBe('info');
  });

  it('B9: "no way to choose a track" says what the screens on the build can do', () => {
    const sys = { system: { mode: 'standalone' as const, mediaSlots: 1 } };
    const base = [...strips(2), mod('master'), ...fullDeck(1), ...fullDeck(2)];
    const none = one(check(make('mixer', base, sys)), 'standalone.browse');
    expect(none.title).toBe('No way to choose a track');
    // the catch-all checklist row says what is wrong and where to fix it
    expect(check(make('mixer', [...base, mod('deck-display', { deck: 1 })], sys)).checklist.find((c) => c.id === 'system'))
      .toMatchObject({ done: false, step: 'layout', hint: 'No way to choose a track: the screen is not touch. Fix it in Build, All parts.' });
    expect(check(make('mixer', base, sys)).checklist.find((c) => c.id === 'system')!.hint).toBe('Standalone playback needs a screen, and 1 more. Fix them in Build, All parts.');
    expect(none.detail).toContain('browse knob or a touch screen');
    const two = one(check(make('mixer', [...base, mod('deck-display', { id: 's1', deck: 1 }), mod('deck-display', { id: 's2', deck: 2 })], sys)), 'standalone.browse');
    expect(two.title).toBe('No way to choose a track: the screens are not touch');
    expect(two.detail).toContain('Your 2 screens show the track but are not touch screens');
    expect(two.moduleIds).toEqual(['s1', 's2']);
    expect(two.fix).toMatchObject({ kind: 'addModule', type: 'browse', label: 'Add a browse knob' });
    // a touch screen or a browse knob settles it
    expect(byRule(check(make('mixer', [...base, mod('main-display')], sys)), 'standalone.browse')).toHaveLength(0);
    expect(byRule(check(make('mixer', [...base, mod('deck-display', { deck: 1 }), mod('browse')], sys)), 'standalone.browse')).toHaveLength(0);
  });

  it('B10: a build whose only items are notes has zero issues and reads as complete', () => {
    const mods = completeController().filter((m) => m.type !== 'browse');
    const v = check(make('controller', mods, { system: { audio: 'none', headphones: [] } }));
    expect(v.issues.length).toBeGreaterThan(0);
    expect(v.issues.every((i) => i.level === 'suggestion')).toBe(true);
    expect(v.issueCount).toBe(0);
    expect(v.suggestions + v.limitCount).toBe(v.issues.length);
    // round 8 (B10): the pill uses the headline's words, "With limits" when the headline says "Playable, with limits"
    // round 13: the suggestions it counts are the info items that are not limits
    expect(v.status).toBe(`${v.tone === 'limits' ? 'With limits' : 'Complete'}${v.suggestions ? `, ${v.suggestions} suggestion${v.suggestions === 1 ? '' : 's'}` : ''}`);
    expect(v.tone === 'limits').toBe(v.headline === 'Playable, with limits');
    expect(v.score).toBe(100);
    const broken = check(make('controller', mods.filter((m) => m.type !== 'transport')));
    expect(broken.issueCount).toBeGreaterThan(0);
    expect(broken.status).toBe([broken.errors ? `${broken.errors} to fix` : '', broken.warnings ? `${broken.warnings} worth a look` : ''].filter(Boolean).join(', '));
    expect(broken.status).not.toMatch(/issue/);
    expect(validate(make('controller', [])).status).toBe('Nothing here yet, 1 to fix');
  });

  it('C1: six decks and six channels pass every rule that is not about size', () => {
    const decks = Array.from({ length: MAX_DECKS }, (_, i) => i + 1);
    const mods = [...decks.flatMap((d) => deckModules(d)), ...strips(MAX_CHANNELS), mod('master'), mod('crossfader'), mod('browse')];
    const r = make('controller', mods);
    expect(r.decks).toEqual(decks);
    const v = check(r);
    expect(v.issues.filter((i) => i.severity !== 'info' && i.category !== 'fit').map((i) => i.id)).toEqual([]);
    expect(v.checklist.filter((c) => !c.done && c.id !== 'fit').map((c) => c.id)).toEqual([]);
    expect(describeBuild(r).summary).toBe(`6 decks + ${MAX_CHANNELS} channels`);
    // six decks on a mixer base work the same way
    const mixer = check(make('mixer', [...decks.flatMap((d) => deckModules(d)), ...strips(MAX_CHANNELS), mod('master')]));
    expect(mixer.issues.filter((i) => i.severity !== 'info' && i.category !== 'fit').map((i) => i.id)).toEqual([]);
    // the "decks share strips" wording counts the decks it sees
    const five = one(check(make('controller', [...[1, 2, 3, 4, 5].flatMap((d) => deckModules(d)), ...strips(2), mod('master'), mod('crossfader')])), 'mix.channels-per-deck');
    expect(five.title).toBe('5 decks share only 2 channel strips');
    expect(five.detail).toContain('5 decks on 2 channel strips');
    expect(five.fix).toMatchObject({ channel: 3 });
    // every strip taken: no fix that would ask for channel 7
    const fullStrips = check(make('controller', [...deckModules(1), ...deckModules(2), ...strips(MAX_CHANNELS).map((m) => ({ ...m, params: { cue: false } })), mod('master')]));
    expect(one(fullStrips, 'mix.headphone-cue').fix).toBeUndefined();
  });

  it('C5: the channel strip on offer follows the deck that needs it', () => {
    const mods = [...deckModules(1), ...deckModules(2), ...deckModules(4), ...strips(2), mod('master'), mod('crossfader')];
    const i = one(check(make('controller', mods)), 'mix.channels-per-deck');
    expect(i.title).toBe('Deck 4 has no channel strip');
    expect(i.deck).toBe(4);
    expect(i.fix).toMatchObject({ kind: 'addModule', type: 'channel-strip', channel: 4, label: 'Add a channel strip for deck 4' });
  });

  it('D2: 40 characters at 30 mm run off the faceplate even with the centre in the middle', () => {
    const r = make('controller', completeController());
    const { width, depth } = r.build.chassis;
    const long = eng('big', width / 2, depth / 2, { text: 'DJ LOVD '.repeat(5).trim().padEnd(40, 'X'), size: 30 });
    expect([...long.text]).toHaveLength(40);
    const b = { ...r.build, engravings: [long] };
    const v = check(resolveBuild(b));
    const off = one(v, 'fit.engraving-off-plate');
    expect(off).toMatchObject({ severity: 'warning', level: 'issue', fix: { kind: 'updateEngraving', engravingId: 'big', label: 'Shrink it to fit' } });
    expect(off.detail).toMatch(/about \d+ mm long/);
    // text that runs off the faceplate does not fit: the "Everything fits" row is open for as long as the issue is listed (R4-3)
    expect(v.checklist.filter((c) => !c.done).map((c) => [c.id, c.state])).toEqual([['fit', 'missing']]);
    expect(v.status).toMatch(/worth a look/);
    const after = check(resolveBuild(applyEngravingFix(b, off)));
    expect(byRule(after, 'fit.engraving-off-plate')).toHaveLength(0);
  });

  it('D2: an engraving under a control is reported with the part named and a "move to free space" fix', () => {
    const r0 = make('controller', completeController());
    // room at the front for the text to move to
    const r = make('controller', r0.build.modules, { arrange: false, chassis: { depth: r0.build.chassis.depth + 60 } });
    const knob = r.primitives.find((p) => p.prim.kind === 'encoder')!;
    const b = { ...r.build, engravings: [eng('under', knob.fx, knob.fy)] };
    const v = check(resolveBuild(b));
    const hidden = one(v, 'fit.engraving-hidden');
    expect(hidden.title).toBe('"MY RIG" is hidden under Browse');
    expect(hidden.moduleIds).toEqual([knob.moduleId]);
    expect(hidden.fix).toMatchObject({ kind: 'updateEngraving', engravingId: 'under', label: 'Move it to free space' });
    const after = check(resolveBuild(applyEngravingFix(b, hidden)));
    expect(after.issues.filter((i) => i.ruleId.includes('engraving')).map((i) => i.id)).toEqual([]);
    // text in the open gap beside the controls of a section is fine
    const jog = r.modules.find((m) => m.placed.type === 'jog')!;
    const corner = check(resolveBuild({ ...r.build, engravings: [eng('c', jog.bounds.x + 6, jog.bounds.y + 5, { text: 'A', size: 4 })] }));
    expect(byRule(corner, 'fit.engraving-hidden')).toHaveLength(0);
  });

  it('D5: text too close to the colour under it is flagged with a contrasting colour as the fix', () => {
    const r = make('controller', completeController());
    const at = { x: r.build.chassis.width / 2, y: r.build.chassis.depth - 8 };
    const on = (faceColor: string, e: Partial<Engraving>, skin?: Build['chassis']['skin']): { b: Build; v: Verdict } => {
      const b: Build = { ...r.build, chassis: { ...r.build.chassis, faceColor, ...(skin ? { skin } : {}) }, engravings: [eng('e', at.x, at.y, e)] };
      return { b, v: check(resolveBuild(b)) };
    };
    // white print on a white faceplate
    const white = on('#ffffff', { style: 'printed', color: '#e9e9ee' });
    const w = one(white.v, 'look.engraving-contrast');
    expect(w).toMatchObject({ severity: 'warning', fix: { kind: 'updateEngraving', patch: { color: '#161618' }, label: 'Use a dark colour' } });
    expect(byRule(check(resolveBuild(applyEngravingFix(white.b, w))), 'look.engraving-contrast')).toHaveLength(0);
    // dark inlay on a black faceplate
    expect(one(on('#000000', { style: 'inlay', color: '#101012' }).v, 'look.engraving-contrast').fix).toMatchObject({ patch: { color: '#f2f2f4' }, label: 'Use a light colour' });
    // a plain engraving on black: suggest an inlay with a light fill
    const black = on('#000000', { style: 'engraved', color: '#ffffff' });
    const e = one(black.v, 'look.engraving-contrast');
    expect(e).toMatchObject({ severity: 'info', level: 'suggestion', fix: { patch: { style: 'inlay', color: '#f2f2f4' }, label: 'Fill it with a light colour' } });
    expect(byRule(check(resolveBuild(applyEngravingFix(black.b, e))), 'look.engraving-contrast')).toHaveLength(0);
    // fine: light print on dark, a plain engraving on a light plate, and the surface is the skin colour when a skin is on
    expect(byRule(on('#1c1c1f', { style: 'printed', color: '#e9e9ee' }).v, 'look.engraving-contrast')).toHaveLength(0);
    expect(byRule(on('#d8d8dc', { style: 'engraved' }).v, 'look.engraving-contrast')).toHaveLength(0);
    const skinned = on('#1c1c1f', { style: 'printed', color: '#e9e9ee' }, { pattern: 'two-tone', colorA: '#f4f4f4', colorB: '#ff5a1f', scale: 1 });
    expect(one(skinned.v, 'look.engraving-contrast').severity).toBe('warning');
  });
});

describe('engraving size estimate', () => {
  it('follows characters, size and letter spacing the way the faceplate texture draws them', async () => {
    const { engravingSize, engravingRect } = await import('./util');
    const base = { text: 'YOUR NAME', x: 100, y: 50, size: 7, rot: 0, font: 'sans', letterSpacing: 0 };
    const plain = engravingSize(base);
    // 9 characters at 7 mm cap height (font size 9.7 mm): between 50 and 70 mm wide
    expect(plain.w).toBeGreaterThan(50);
    expect(plain.w).toBeLessThan(70);
    expect(plain.h).toBeCloseTo(8.4, 5);
    // letter spacing is in em and sits between letters: 8 gaps of 0.12 × 9.72 mm
    expect(engravingSize({ ...base, letterSpacing: 0.12 }).w - plain.w).toBeCloseTo(8 * 0.12 * (7 / 0.72), 5);
    // width scales with size and with the number of characters
    expect(engravingSize({ ...base, size: 14 }).w).toBeCloseTo(plain.w * 2, 5);
    expect(engravingSize({ ...base, text: 'YOUR NAMEYOUR NAME' }).w).toBeCloseTo(plain.w * 2, 5);
    expect(engravingSize({ ...base, text: '   ' })).toEqual({ w: 0, h: 0 });
    // turned a quarter, width and height swap
    const turned = engravingRect({ ...base, rot: 90 });
    expect(turned.w).toBeCloseTo(plain.h, 5);
    expect(turned.h).toBeCloseTo(plain.w, 5);
    expect(turned.x + turned.w / 2).toBeCloseTo(100, 5);
  });
});
