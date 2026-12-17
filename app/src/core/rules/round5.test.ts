/**
 * Round 5: real gear must validate. Hand-written replicas of five real layouts (generic, no brand names), the
 * template price lock, and the three user-test findings that live in the rules (B10, N14, N15).
 */
import { beforeAll, describe, expect, it } from 'vitest';
import { autoArrange } from '../arrange';
import { loadCatalog } from '../catalog';
import { emptyBuild, uid } from '../defaults';
import { describeBuild } from '../describe';
import { priceBuild } from '../pricing/engine';
import { resolveBuild } from '../resolve';
import { deriveConnectors } from '../system';
import { TEMPLATES, buildFromTemplate } from '../templates';
import type { BaseKind, Build, Params, PlacedModule, SystemSpec } from '../types';
import { runRules, validate } from '.';

beforeAll(() => loadCatalog());

interface Spec { type: string; deck?: number; channel?: number; params?: Params }
function replica(base: BaseKind, specs: Spec[], system: Partial<SystemSpec> = {}): Build {
  const b = emptyBuild(base);
  b.system = { ...b.system, ...system };
  b.modules = specs.map((s): PlacedModule => ({ id: uid('m'), type: s.type, x: 0, y: 0, rot: 0, deck: s.deck, channel: s.channel, params: s.params ?? {} }));
  return autoArrange(b);
}
const loud = (b: Build, severity: 'error' | 'warning'): string[] =>
  validate(resolveBuild(b)).issues.filter((i) => i.severity === severity).map((i) => `${i.id}: ${i.title}`);
const layoutWarnings = (b: Build): string[] =>
  validate(resolveBuild(b)).issues.filter((i) => i.severity !== 'info' && (i.category === 'fit' || i.category === 'ergonomics')).map((i) => i.id);

const REPLICAS: Record<string, () => Build> = {
  'a two-channel rotary mixer': () => replica('mixer', [
    { type: 'channel-strip', channel: 1, params: { level: 'rotary', eq: 'isolator', filter: false, knobCap: 'aluminum', width: '50' } },
    { type: 'channel-strip', channel: 2, params: { level: 'rotary', eq: 'isolator', filter: false, knobCap: 'aluminum', width: '50' } },
    { type: 'master', params: { booth: true, knobCap: 'aluminum' } },
  ], { micInputs: 0, lineInputs: 2, phonoInputs: 2, headphones: ['6.35'] }),
  'a battle mixer without EQ on the mic': () => replica('mixer', [
    { type: 'channel-strip', channel: 1, params: { travel: '45', faderTech: 'magnetic', filter: true, xfAssign: false } },
    { type: 'channel-strip', channel: 2, params: { travel: '45', faderTech: 'magnetic', filter: true, xfAssign: false } },
    { type: 'crossfader', params: { tech: 'magnetic', reverse: true, cutIn: true } },
    { type: 'mic', params: { eq: false } },
    { type: 'master' },
    { type: 'pads', deck: 1, params: { grid: '2x4', modes: '4' } },
    { type: 'pads', deck: 2, params: { grid: '2x4', modes: '4' } },
    { type: 'fx-unit', params: { variant: 'paddles', paddles: '2' } },
  ], { micInputs: 1, lineInputs: 2, phonoInputs: 2 }),
  'a 12 inch direct-drive turntable': () => replica('turntable', [
    { type: 'platter', deck: 1, params: { size: '12in', drive: 'direct', buttons: 'start-33-45' } },
    { type: 'tonearm', deck: 1, params: { shape: 's', length: '230' } },
    { type: 'tempo', deck: 1, params: { travel: 'long', keylock: false, rangeButton: false, reset: true } },
  ]),
  'an 8 x 8 clip launcher with 9 faders': () => replica('addon', [
    { type: 'button-grid', params: { rows: 8, cols: 8, style: 'rubber', size: 'medium', shape: 'wide', led: 'rgb' } },
    { type: 'button-grid', params: { rows: 1, cols: 8, style: 'rubber', size: 'small', shape: 'round', led: 'single' } },
    { type: 'button-grid', params: { rows: 8, cols: 1, style: 'rubber', size: 'small', shape: 'round', led: 'single' } },
    { type: 'fader-bank', params: { count: 9, travel: '45' } },
  ]),
  'a button-only pocket controller': () => replica('controller', [
    { type: 'transport', deck: 1, params: { style: 'controller-rect', arrangement: 'horizontal' } },
    { type: 'transport', deck: 2, params: { style: 'controller-rect', arrangement: 'horizontal' } },
    { type: 'hotcues', deck: 1 },
    { type: 'hotcues', deck: 2 },
    { type: 'button-grid', params: { rows: 2, cols: 6, style: 'tact', size: 'small', led: 'single' } },
    { type: 'browse', params: { loads: '2' } },
  ], { audio: 'none', headphones: [], micInputs: 0, masterOut: [] }),
};

describe('replicas of real layouts validate', () => {
  for (const [name, make] of Object.entries(REPLICAS)) {
    it(`${name}: zero errors, zero layout warnings, every part known, a price`, () => {
      const b = make();
      const r = resolveBuild(b);
      expect(r.unknown).toEqual([]);
      expect(loud(b, 'error')).toEqual([]);
      expect(layoutWarnings(b)).toEqual([]);
      expect(validate(r).buildable).toBe(true);
      expect(priceBuild(r).total).toBeGreaterThan(50);
    });
  }

  it('the rotary mixer, the battle mixer, the turntable and the clip launcher have no issue of any kind', () => {
    for (const name of ['a two-channel rotary mixer', 'a battle mixer without EQ on the mic', 'a 12 inch direct-drive turntable', 'an 8 x 8 clip launcher with 9 faders']) {
      const b = REPLICAS[name]();
      expect(loud(b, 'warning'), name).toEqual([]);
      const v = validate(resolveBuild(b));
      expect(v.status.startsWith('Complete'), `${name}: ${v.status}`).toBe(true);
      expect([v.done, v.total], name).toEqual([v.total, v.total]);
    }
  });

  it('the button-only controller is told once that it cannot blend, with a fix, and nothing about tempo, jogs or pads is an issue', () => {
    const b = REPLICAS['a button-only pocket controller']();
    const v = validate(resolveBuild(b));
    expect(v.issues.filter((i) => i.severity === 'warning').map((i) => i.ruleId)).toEqual(['mix.blend']);
    expect(v.issues.find((i) => i.ruleId === 'mix.blend')?.fix).toMatchObject({ kind: 'addModule', type: 'crossfader' });
    for (const id of ['deck.tempo', 'deck.nudge']) expect(v.issues.find((i) => i.ruleId === id)?.level, id).toBe('suggestion');
  });

  it('mixers: one to eight channels, rotary or fader, with or without a crossfader, are never an error', () => {
    for (let n = 1; n <= 8; n++) for (const level of ['fader', 'rotary']) for (const eq of ['none', '2', '3', '4']) {
      const b = replica('mixer', [
        ...Array.from({ length: n }, (_, i): Spec => ({ type: 'channel-strip', channel: i + 1, params: { level, eq, width: '38' } })),
        { type: 'master' },
      ], { lineInputs: Math.min(n, 4), phonoInputs: 0 });
      expect(loud(b, 'error'), `${n} channels ${level} eq ${eq}`).toEqual([]);
      expect(loud(b, 'warning'), `${n} channels ${level} eq ${eq}`).toEqual([]);
      expect(resolveBuild(b).channels).toHaveLength(n);
    }
  });

  it('turntable: the name, the sockets and what is missing', () => {
    const b = REPLICAS['a 12 inch direct-drive turntable']();
    expect(describeBuild(resolveBuild(b))).toMatchObject({ kind: 'turntable', label: 'Turntable', changed: false });
    const sockets = deriveConnectors(b.system, b.base);
    expect(sockets.map((c) => c.connector)).toEqual(expect.arrayContaining(['rca-pair', 'ground-post']));
    expect(sockets.find((c) => c.connector === 'rca-pair')?.label).toBe('PHONO / LINE');
    const bare = replica('turntable', [{ type: 'tempo', deck: 1 }]);
    expect(validate(resolveBuild(bare)).issues.filter((i) => i.severity === 'error').map((i) => i.ruleId)).toEqual(['tt.platter', 'tt.tonearm', 'tt.start']);
    // each has a one-tap fix, and pressing them leads to a complete deck
    for (const i of validate(resolveBuild(bare)).issues.filter((x) => x.severity === 'error')) expect(i.fix, i.id).toBeDefined();
    const noButtons = replica('turntable', [{ type: 'platter', deck: 1, params: { buttons: 'none' } }, { type: 'tonearm', deck: 1 }]);
    const v = validate(resolveBuild(noButtons));
    expect(v.issues.find((i) => i.ruleId === 'tt.start')).toMatchObject({ severity: 'error', fix: { kind: 'setParam', key: 'buttons', value: 'start-33-45' } });
    expect(v.issues.find((i) => i.ruleId === 'tt.speed')).toMatchObject({ severity: 'warning' });
    // a turntable is never asked for decks, cue, a mixer, a master knob, headphones, a screen or a media slot
    const ids = validate(resolveBuild(b)).issues.map((i) => i.ruleId).join(' ');
    expect(ids).not.toMatch(/deck\.|mix\.|standalone\.|mixer\.|controller\./);
    // a belt-drive deck can run from USB power, a direct-drive one cannot
    const usb = (drive: string): string[] => loud({ ...b, system: { ...b.system, power: 'usb-bus' }, modules: b.modules.map((m) => (m.type === 'platter' ? { ...m, params: { ...m.params, drive } } : m)) }, 'error');
    expect(usb('belt')).toEqual([]);
    expect(usb('direct').join(' ')).toContain('system.motor-power');
  });

  it('add-on: needs a control and a way to connect, and nothing else', () => {
    const b = REPLICAS['an 8 x 8 clip launcher with 9 faders']();
    expect(describeBuild(resolveBuild(b))).toMatchObject({ kind: 'addon', label: 'Add-on unit', changed: false });
    const cut = validate(resolveBuild({ ...b, system: { ...b.system, usbPorts: 0 } }));
    expect(cut.issues.filter((i) => i.severity === 'error').map((i) => i.ruleId)).toEqual(['addon.connection']);
    expect(cut.issues[0].fix).toMatchObject({ kind: 'setSystem', patch: { usbPorts: 1 } });
    // MIDI sockets or audio in and out (an effects unit) are a connection too
    expect(loud({ ...b, system: { ...b.system, usbPorts: 0, midiPorts: 2 } }, 'error')).toEqual([]);
    const fx = replica('addon', [{ type: 'xy-pad', params: { size: 'large' } }, { type: 'knob-bank', params: { rows: 1, cols: 3 } }],
      { usbPorts: 0, audio: '4-in-4-out', masterOut: ['rca'], lineInputs: 1, power: 'dc-adapter' });
    expect(loud(fx, 'error')).toEqual([]);
    expect(loud(fx, 'warning')).toEqual([]);
    const screenOnly = replica('addon', [{ type: 'main-display', params: { touch: false } }]);
    expect(validate(resolveBuild(screenOnly)).issues.filter((i) => i.severity === 'error').map((i) => i.ruleId)).toEqual(['addon.control']);
    expect(validate(resolveBuild(b)).issues.map((i) => i.ruleId).join(' ')).not.toMatch(/deck\.|mix\.|standalone\.|mixer\.|controller\./);
  });
});

describe('the built-in templates are untouched', () => {
  const PRICES: Record<string, number> = {
    'ctl-essentials': 960, 'ctl-performance': 1750, 'ctl-battle': 2100, 'ctl-pocket': 570, 'ply-club': 1110, 'ply-compact': 810,
    'mix-club': 900, 'mix-battle': 890, 'mix-rotary': 710,
  };
  for (const [id, price] of Object.entries(PRICES)) {
    it(`${id}: same price estimate as before round 5 and no issue`, () => {
      const info = TEMPLATES.find((t) => t.id === id)!;
      const r = resolveBuild(buildFromTemplate(info.base, id));
      expect(priceBuild(r).total).toBe(price);
      const v = validate(r);
      expect([v.errors, v.warnings]).toEqual([0, 0]);
      expect(v.score).toBe(100);
    });
  }
});

describe('user-test findings', () => {
  it('N14: a body far too small gives ONE row that says how many parts hang off, with the fit fix', () => {
    const b = buildFromTemplate('controller', 'ctl-performance');
    const small: Build = { ...b, chassis: { ...b.chassis, width: 100 } };
    const rows = validate(resolveBuild(small)).issues.filter((i) => i.ruleId === 'fit.out-of-bounds');
    expect(rows).toHaveLength(1);
    expect(rows[0].title).toMatch(/^\d+ parts hang off the faceplate$/);
    expect(Number(rows[0].title.split(' ')[0])).toBe(rows[0].moduleIds!.length);
    expect(rows[0].moduleIds!.length).toBeGreaterThan(10);
    expect(rows[0].fix).toMatchObject({ kind: 'fitChassis', label: 'Resize the chassis to fit' });
    expect(rows[0].fixes ?? [rows[0].fix]).toHaveLength(1);
    // one part off the edge still names that part
    const first = b.modules[0];
    const one = validate(resolveBuild({ ...b, modules: b.modules.map((m) => (m.id === first.id ? { ...m, x: -40 } : m)) })).issues.filter((i) => i.ruleId === 'fit.out-of-bounds');
    expect(one).toHaveLength(1);
    expect(one[0].id).toBe(`fit.out-of-bounds:${first.id}`);
    expect(one[0].title).toMatch(/hangs off the faceplate$/);
  });

  it('N15: six decks on two channel strips with a crossfader: the checklist and the status agree', () => {
    const b = buildFromTemplate('controller', 'ctl-essentials');
    const deck = (d: number): PlacedModule[] => ['jog', 'transport', 'tempo', 'pads'].map((type) => ({ id: uid('m'), type, x: 0, y: 0, rot: 0 as const, deck: d, params: {} }));
    const six = autoArrange({ ...b, modules: [...b.modules, ...[3, 4, 5, 6].flatMap(deck)] });
    const r = resolveBuild(six);
    expect(r.decks).toHaveLength(6);
    expect(r.channels).toHaveLength(2);
    const v = validate(r);
    expect(v.errors).toBe(0);
    expect(v.checklist.find((c) => c.id === 'blend')).toMatchObject({ done: true });
    expect(v.issues.find((i) => i.ruleId === 'mix.channels-per-deck')).toMatchObject({ level: 'suggestion' });
    // nothing essential is shown as missing while the build is playable
    expect(v.checklist.filter((c) => c.level === 'required' && !c.done).map((c) => c.id)).toEqual([]);
  });

  it('N15, in general: when there is no error, no required row is open; when nothing is an issue, every row is done', () => {
    const variants: Build[] = [];
    for (const t of TEMPLATES) {
      const b = buildFromTemplate(t.base, t.id);
      variants.push(b);
      for (const m of b.modules) variants.push({ ...b, modules: b.modules.filter((x) => x.id !== m.id) });
      variants.push({ ...b, system: { ...b.system, audio: 'none' } }, { ...b, system: { ...b.system, headphones: [] } }, { ...b, system: { ...b.system, masterOut: [] } });
    }
    expect(variants.length).toBeGreaterThan(100);
    for (const b of variants) {
      const v = validate(resolveBuild(b));
      const tag = `${b.templateId} (${b.modules.length} parts)`;
      if (v.errors === 0) expect(v.checklist.filter((c) => c.level === 'required' && !c.done).map((c) => c.id), tag).toEqual([]);
      if (v.issueCount === 0 && b.modules.length > 0) expect(v.done, tag).toBe(v.total);
      // B10: whatever counts as an issue to fix has a fix; a note with no fix is a suggestion
      for (const i of v.issues.filter((x) => x.severity === 'warning')) expect(i.fix, `${tag}: ${i.id} is a warning with no fix`).toBeDefined();
      expect(v.status.includes('issue'), tag).toBe(v.issueCount > 0);
    }
  });

  it('B10: a "worth a look" note with no fix is a suggestion: it is not counted and the status stays "Complete"', () => {
    // stem buttons on a standalone unit: the rule calls it a warning, but there is nothing to tap, so it must not be an issue
    const t = buildFromTemplate('controller', 'ctl-essentials');
    const b = autoArrange({
      ...t,
      system: { ...t.system, mode: 'standalone', power: 'dc-adapter', mediaSlots: 1 },
      modules: [...t.modules, { id: uid('m'), type: 'stems', x: 0, y: 0, rot: 0, deck: 1, params: {} }, { id: uid('m'), type: 'main-display', x: 0, y: 0, rot: 0, params: { touch: true } }],
    });
    const r = resolveBuild(b);
    const raw = runRules(r).find((i) => i.ruleId === 'workflow.stems');
    expect(raw).toMatchObject({ severity: 'warning' });
    expect(raw?.fix).toBeUndefined();
    const v = validate(r);
    expect(v.issues.find((i) => i.ruleId === 'workflow.stems')).toMatchObject({ severity: 'info', level: 'suggestion' });
    expect(v.issueCount).toBe(0);
    expect(v.warnings).toBe(0);
    expect(v.status.startsWith('Complete')).toBe(true);
    expect(v.done).toBe(v.total);
    // suggestions come after issues in the list
    expect(v.issues.map((i) => i.severity)).toEqual([...v.issues.map((i) => i.severity)].sort((x, y) => ['error', 'warning', 'info'].indexOf(x) - ['error', 'warning', 'info'].indexOf(y)));
    // a body over the flight-case size is a note about carrying it, with or without a shrink fix
    const wide = validate(resolveBuild({ ...t, chassis: { ...t.chassis, width: 1000 } }));
    expect(wide.issues.find((i) => i.ruleId === 'fit.too-big')).toMatchObject({ level: 'suggestion' });
    expect(wide.issueCount).toBe(0);
    // a warning that loses its only fix (the part is already there, configured without the control) becomes a suggestion too
    const strips = replica('mixer', [1, 2].map((c): Spec => ({ type: 'channel-strip', channel: c, params: { trim: false, cue: false } })).concat([{ type: 'master' }]));
    const w = validate(resolveBuild(strips));
    expect(w.warnings).toBe(0);
    expect(w.issues.filter((i) => i.ruleId === 'mixer.trim' || i.ruleId === 'mixer.cue').every((i) => i.level === 'suggestion')).toBe(true);
  });
});
