import { beforeAll, describe, expect, it } from 'vitest';
import { estimatePowerW } from '../pricing/engine';
import { COST } from '../pricing/costTable';
import { resolveBuild } from '../resolve';
import type { Build, Issue, ResolvedBuild, Verdict } from '../types';
import { RULES, validate } from './index';
import { brandPattern, completeController, deckModules, make, mod, registerTestModules } from './testkit';

beforeAll(() => registerTestModules());

const byRule = (v: Verdict, ruleId: string): Issue[] => v.issues.filter((i) => i.ruleId === ruleId);
const one = (v: Verdict, ruleId: string): Issue => {
  const found = byRule(v, ruleId);
  expect(found, `expected exactly one ${ruleId} issue, got: ${v.issues.map((i) => i.id).join(', ')}`).toHaveLength(1);
  return found[0];
};
const errorsOf = (v: Verdict): string[] => v.issues.filter((i) => i.severity === 'error').map((i) => i.id);

const BRANDS = brandPattern();

/** wording and shape checks every verdict must pass */
function checkHygiene(v: Verdict): void {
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
  expect(v.checklist.length).toBeLessThanOrEqual(9);
}

function check(r: ResolvedBuild): Verdict {
  const v = validate(r);
  checkHygiene(v);
  return v;
}

describe('rule registry', () => {
  it('has unique rule ids and at least one base per rule', () => {
    const ids = RULES.map((r) => r.id);
    expect(new Set(ids).size).toBe(ids.length);
    for (const r of RULES) expect(r.bases.length).toBeGreaterThan(0);
    expect(RULES).toHaveLength(51); // keep in step with the count in knowledge/05-validity-rules.md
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
    expect(i.title).toBe('Deck 2 has no play button');
    expect(i.deck).toBe(2);
    expect(i.fix).toMatchObject({ kind: 'addModule', type: 'transport', deck: 2 });
    expect(one(v, 'deck.cue').severity).toBe('warning');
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

  it('modules but no deck: error', () => {
    const v = check(make('controller', [mod('crossfader'), mod('master')]));
    expect(one(v, 'controller.needs-deck').severity).toBe('error');
  });

  it('missing tempo, jog and pads are warnings / info, never errors', () => {
    const v = check(make('controller', [mod('transport', { deck: 1 })]));
    expect(one(v, 'deck.tempo').severity).toBe('warning');
    expect(one(v, 'deck.nudge').severity).toBe('warning');
    expect(one(v, 'deck.hotcues').severity).toBe('info');
    expect(one(v, 'browse.laptop').severity).toBe('info');
    expect(errorsOf(v)).toEqual([]);
  });

  it('two decks with nothing to blend them: error with a fix; fewer strips than decks: warning', () => {
    const v = check(make('controller', [...deckModules(1), ...deckModules(2), mod('master')]));
    const blend = one(v, 'mix.blend');
    expect(blend.severity).toBe('error');
    expect(blend.fix).toMatchObject({ kind: 'addModule', type: 'crossfader' });
    const strips = one(v, 'mix.channels-per-deck');
    expect(strips.severity).toBe('warning');
    expect(strips.fix).toMatchObject({ kind: 'addModule', type: 'channel-strip', channel: 1 });
    expect(one(v, 'mix.headphone-cue').title).toBe("You can't pre-listen in headphones");
  });

  it('two channel faders are enough to blend without a crossfader', () => {
    const mods = completeController().filter((m) => m.type !== 'crossfader');
    expect(byRule(check(make('controller', mods)), 'mix.blend')).toHaveLength(0);
  });

  it('four decks on two channel strips is a warning', () => {
    const mods = [...completeController(), ...deckModules(3), ...deckModules(4)];
    const i = one(check(make('controller', mods)), 'mix.channels-per-deck');
    expect(i.severity).toBe('warning');
    expect(i.title).toBe('4 decks share only 2 channel strips');
    expect(i.fix).toMatchObject({ kind: 'addModule', type: 'channel-strip', channel: 3 });
  });

  it('no master level with a sound card is a warning; fine on a MIDI-only controller', () => {
    const mods = completeController().filter((m) => m.type !== 'master');
    expect(one(check(make('controller', mods)), 'mix.master-level').severity).toBe('warning');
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
    expect(one(v, 'deck.play').id).toBe('deck.play:1');
    expect(one(v, 'deck.cue').severity).toBe('error');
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

  it('one channel is an error with an add-strip fix', () => {
    const v = check(make('mixer', [...strips(1), mod('master')]));
    const i = one(v, 'mixer.channels');
    expect(i.severity).toBe('error');
    expect(i.fix).toMatchObject({ kind: 'addModule', type: 'channel-strip', channel: 2 });
    expect(v.checklist[0].done).toBe(false);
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
    expect(one(v, 'mixer.trim').severity).toBe('warning');
    expect(one(v, 'mixer.cue').severity).toBe('warning');
    // every real channel strip has a fader and EQ, so those two rules are gone
    expect(RULES.map((r) => r.id)).not.toContain('mixer.channel-fader');
    expect(RULES.map((r) => r.id)).not.toContain('mixer.eq');
    expect(byRule(v, 'mixer.channel-fader')).toHaveLength(0);
    expect(byRule(v, 'mixer.eq')).toHaveLength(0);
    expect(v.checklist.map((c) => c.id)).toEqual(['channels', 'trim', 'master', 'headphones', 'io', 'fit', 'system']);
    expect(v.checklist.find((c) => c.id === 'trim')).toMatchObject({ done: false, level: 'recommended' });
  });

  it('no master level is an error, no headphone level a warning, no crossfader only a note', () => {
    const v = check(make('mixer', strips(2)));
    expect(one(v, 'mix.master-level').severity).toBe('error');
    expect(one(v, 'mix.headphone-level').severity).toBe('warning');
    expect(one(v, 'mixer.no-crossfader').severity).toBe('info');
  });

  it('MIDI-only mixer is a note; deck sections on a mixer are a note', () => {
    const v = check(make('mixer', [...strips(2), mod('master'), mod('transport', { deck: 1 })], { system: { audio: 'none', headphones: [] } }));
    expect(one(v, 'mixer.midi-only')).toMatchObject({ severity: 'info', fix: { kind: 'setSystem', patch: { audio: '4-in-4-out' } } });
    expect(v.errors).toBe(0);
    expect(one(v, 'mixer.has-decks').severity).toBe('info');
    // once a mixer carries a deck, that deck is checked like any other (user testing B1)
    expect(byRule(v, 'deck.tempo')).toHaveLength(1);
  });

  it('a deck on a mixer base still needs play and cue', () => {
    const v = check(make('mixer', [...strips(2), mod('master'), mod('jog', { deck: 1 }), mod('jog', { deck: 2 })]));
    expect(byRule(v, 'deck.play')).toHaveLength(2);
    expect(byRule(v, 'deck.cue')).toHaveLength(2);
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

  it('oversized chassis: warning; chassis much bigger than the content: note; both offer the shrink fix', () => {
    const v = check(make('controller', [mod('transport', { deck: 1, x: 20, y: 20 }), mod('tempo', { deck: 1, x: 200, y: 20 }), mod('stems', { deck: 1, x: 300, y: 20 })], { arrange: false, chassis: { width: 1000, depth: 520 } }));
    expect(one(v, 'fit.too-big')).toMatchObject({ severity: 'warning', fix: { kind: 'fitChassis' } });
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

  it('too big but already tight: warning without a do-nothing fix', () => {
    const mods = [1, 2, 3, 4].flatMap((d) => deckModules(d, { size: 240 }));
    const r = make('controller', mods);
    expect(r.build.chassis.width).toBeGreaterThan(900);
    const i = one(check(r), 'fit.too-big');
    expect(i.severity).toBe('warning');
    expect(i.fix).toBeUndefined();
    expect(byRule(validate(r), 'fit.unused-space')).toHaveLength(0);
  });

  it('an engraving centred off the faceplate: warning without a fix', () => {
    const b = make('controller', completeController()).build;
    const eng = (id: string, x: number, y: number) => ({ id, text: 'MY RIG', x, y, size: 6, rot: 0, font: 'sans' as const, style: 'engraved' as const, color: '#ffffff' });
    const inside = check(resolveBuild({ ...b, engravings: [eng('e1', b.chassis.width / 2, b.chassis.depth - 1)] as Build['engravings'] }));
    expect(byRule(inside, 'fit.engraving-off-plate')).toHaveLength(0);
    const off = check(resolveBuild({ ...b, engravings: [eng('e1', 20, 20), eng('e2', b.chassis.width + 40, 20), eng('e3', 20, -5)] as Build['engravings'] }));
    const found = byRule(off, 'fit.engraving-off-plate');
    expect(found.map((i) => i.id)).toEqual(['fit.engraving-off-plate:e2', 'fit.engraving-off-plate:e3']);
    for (const i of found) {
      expect(i.severity).toBe('warning');
      expect(i.fix).toBeUndefined();
      expect(i.detail).toContain('Engrave step');
    }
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
    expect(one(v, 'ergo.small-pads').severity).toBe('warning');
    expect(one(v, 'ergo.small-scratch-jog')).toMatchObject({ severity: 'warning', deck: 1 });
    const motor = one(v, 'ergo.small-motor-platter');
    expect(motor).toMatchObject({ severity: 'warning', deck: 2, fix: { kind: 'setParam', key: 'size', label: 'Make it a 7 inch platter' } });
    expect(one(v, 'ergo.short-tempo').severity).toBe('info');
  });

  it('a motorized platter under 178 mm always warns, even a tiny one, and 178 mm is fine', () => {
    for (const size of [90, 127, 152, 177]) {
      const v = check(make('controller', [mod('transport', { deck: 1 }), mod('jog', { id: 'j', deck: 1, params: { size, motorized: true } })], { system: { power: 'dc-adapter' } }));
      expect(one(v, 'ergo.small-motor-platter')).toMatchObject({ id: 'ergo.small-motor-platter:j:jog', severity: 'warning', moduleIds: ['j'] });
      expect(byRule(v, 'ergo.small-scratch-jog')).toHaveLength(0);
    }
    const ok = check(make('controller', [mod('transport', { deck: 1 }), mod('jog', { deck: 1, params: { size: 178, motorized: true } })], { system: { power: 'dc-adapter' } }));
    expect(byRule(ok, 'ergo.small-motor-platter')).toHaveLength(0);
  });

  it('carbon crossfader on a scratch build: warning with a setParam fix', () => {
    const mods = completeController().map((m) => (m.type === 'crossfader' ? { ...m, id: 'xf', params: { tech: 'carbon' } } : m.type === 'jog' ? { ...m, params: { top: 'vinyl' } } : m));
    const i = one(check(make('controller', mods)), 'ergo.carbon-crossfader');
    expect(i.severity).toBe('warning');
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

  it('stems: note in controller mode, warning in standalone', () => {
    const mods = [...completeController(), mod('stems', { deck: 1 })];
    expect(one(check(make('controller', mods)), 'workflow.stems').severity).toBe('info');
    expect(one(check(make('controller', mods, { system: { mode: 'standalone', power: 'dc-adapter', mediaSlots: 1 } })), 'workflow.stems').severity).toBe('warning');
  });

  it('two unique sections on the same deck: warning with a remove fix for the extra', () => {
    const mods = [...completeController(), mod('transport', { id: 'extra', deck: 2 })];
    const i = one(check(make('controller', mods)), 'workflow.duplicate');
    expect(i.id).toBe('workflow.duplicate:extra');
    expect(i.severity).toBe('warning');
    expect(i.fix).toMatchObject({ kind: 'removeModule', moduleId: 'extra' });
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

  it('required items weigh double', () => {
    const v = check(make('controller', completeController().filter((m) => m.type !== 'tempo')));
    const open = v.checklist.filter((c) => !c.done);
    expect(open.map((c) => c.id)).toEqual(['tempo']);
    expect(open[0].level).toBe('recommended');
    const total = v.checklist.reduce((s, c) => s + (c.level === 'required' ? 2 : 1), 0);
    expect(v.score).toBe(Math.round(((total - 1) / total) * 100));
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
