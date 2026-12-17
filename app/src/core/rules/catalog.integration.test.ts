/** Integration: the real catalog, default params, conventional 2-deck controller → no errors. */
import { beforeAll, describe, expect, it } from 'vitest';
import { autoArrange, fitChassis } from '../arrange';
import { loadCatalog } from '../catalog';
import { emptyBuild } from '../defaults';
import { priceBuild } from '../pricing/engine';
import { getModuleDef } from '../registry';
import { resolveBuild } from '../resolve';
import { TEMPLATES, buildFromTemplate } from '../templates';
import type { PlacedModule } from '../types';
import { validate } from './index';

beforeAll(() => loadCatalog());

const m = (type: string, where: { deck?: number; channel?: number } = {}): PlacedModule =>
  ({ id: `${type}-${where.deck ?? where.channel ?? 'g'}`, type, x: 0, y: 0, rot: 0, params: {}, ...where });

describe('real catalog', () => {
  it('a default 2-deck controller validates with zero errors and prices sensibly', () => {
    const types = ['jog', 'transport', 'tempo', 'pads', 'channel-strip', 'crossfader', 'master', 'browse'];
    for (const t of types) expect(getModuleDef(t), `catalog is missing "${t}"`).toBeDefined();
    const b = emptyBuild('controller');
    b.modules = [
      ...[1, 2].flatMap((deck) => [m('jog', { deck }), m('transport', { deck }), m('tempo', { deck }), m('pads', { deck })]),
      m('channel-strip', { channel: 1 }), m('channel-strip', { channel: 2 }), m('crossfader'), m('master'), m('browse'),
    ];
    const r = resolveBuild(autoArrange(b));
    const v = validate(r);
    expect(v.issues.filter((i) => i.severity === 'error').map((i) => `${i.id}: ${i.title}`)).toEqual([]);
    expect(v.buildable).toBe(true);
    for (const i of v.issues) expect(i.title.length).toBeLessThanOrEqual(60);
    const p = priceBuild(r);
    expect(Number.isFinite(p.total)).toBe(true);
    expect(p.total).toBeGreaterThan(0);
    expect(p.total % 10).toBe(0);
    console.log('2-deck default controller:', { total: p.total, low: p.low, high: p.high, kg: p.weightKg, W: p.powerW, score: v.score,
      issues: v.issues.map((i) => `${i.severity[0]} ${i.id} — ${i.title}`), open: v.checklist.filter((c) => !c.done).map((c) => c.id) });
  });

  const loud = (ids: ReturnType<typeof validate>): string[] => ids.issues.filter((i) => i.severity !== 'info').map((i) => `${i.severity} ${i.id}`).sort();

  it('every starting template is free of errors and warnings', () => {
    expect(TEMPLATES.length).toBeGreaterThan(0);
    for (const t of TEMPLATES) {
      const v = validate(resolveBuild(buildFromTemplate(t.base, t.id)));
      expect(loud(v), `template ${t.id}`).toEqual([]);
      expect(v.score, `template ${t.id}`).toBe(100);
      // an auto-arranged template is already tight: no "empty faceplate" note and no do-nothing shrink button
      expect(v.issues.filter((i) => i.ruleId === 'fit.unused-space' || i.fix?.kind === 'fitChassis').map((i) => i.id), `template ${t.id}`).toEqual([]);
    }
  });

  it('a shrink fix is only offered when it changes the chassis', () => {
    const b = buildFromTemplate('controller');
    const roomy = { ...b, chassis: { ...b.chassis, width: b.chassis.width + 200, depth: b.chassis.depth + 80 } };
    const note = validate(resolveBuild(roomy)).issues.find((i) => i.ruleId === 'fit.unused-space');
    expect(note).toMatchObject({ severity: 'info', fix: { kind: 'fitChassis' } });
    const after = fitChassis(roomy, true);
    expect([after.chassis.width, after.chassis.depth]).toEqual([b.chassis.width, b.chassis.depth]);
    expect(validate(resolveBuild(after)).issues.filter((i) => i.ruleId === 'fit.unused-space')).toEqual([]);
  });

  it('picking sound card "None" on any template raises nothing above info', () => {
    for (const t of TEMPLATES) {
      const b = buildFromTemplate(t.base, t.id);
      const v = validate(resolveBuild({ ...b, system: { ...b.system, audio: 'none' } }));
      // the one exception: a unit that plays music by itself cannot work without a sound card
      const standalone = b.system.mode !== 'controller' || t.base === 'turntable';
      // (a turntable is the same: no sound output, nothing to hear)
      expect(loud(v), `template ${t.id}`).toEqual(t.base === 'turntable' ? ['error tt.output'] : standalone ? ['error standalone.audio'] : []);
      if (!standalone) {
        expect(v.buildable, `template ${t.id}`).toBe(true);
        expect(v.score, `template ${t.id}`).toBe(100);
      }
      for (const i of v.issues) expect(i.title.length, i.title).toBeLessThanOrEqual(60);
    }
  });

  it('a touch screen lets a standalone build browse without a knob; a plain screen does not', () => {
    const b = buildFromTemplate('player');
    expect(b.system.mode).not.toBe('controller');
    const rest = b.modules.filter((x) => x.type !== 'browse' && x.type !== 'main-display' && x.type !== 'deck-display');
    const browseIssues = (touch: boolean): string[] => {
      const r = resolveBuild(autoArrange({ ...b, modules: [...rest, { ...m('main-display'), params: { touch } }] }));
      expect(r.globalCaps.has('display.touch')).toBe(touch);
      return validate(r).issues.filter((i) => i.ruleId === 'standalone.browse').map((i) => i.severity);
    };
    expect(browseIssues(true)).toEqual([]);
    expect(browseIssues(false)).toEqual(['error']);
  });

  it('a motorized 6 inch platter warns and offers the 7 inch preset', () => {
    const b = emptyBuild('controller');
    b.system = { ...b.system, power: 'dc-adapter' };
    b.modules = [{ ...m('jog', { deck: 1 }), params: { size: '6in', motorized: true } }, m('transport', { deck: 1 })];
    const r = resolveBuild(autoArrange(b));
    const jog = r.primitives.find((p) => p.prim.kind === 'jog');
    const found = validate(r).issues.filter((i) => i.ruleId === 'ergo.small-motor-platter');
    expect(jog?.prim).toMatchObject({ kind: 'jog', motorized: true, diameter: 152 });
    expect(found).toHaveLength(1);
    // a suggestion since round 5: small motorized platters ship on real gear
    expect(found[0]).toMatchObject({ severity: 'info', fix: { kind: 'setParam', moduleId: 'jog-1', key: 'size', value: '7in', label: 'Make it a 7 inch platter' } });
    const fixed = resolveBuild(autoArrange({ ...b, modules: b.modules.map((x) => (x.type === 'jog' ? { ...x, params: { ...x.params, size: '7in' } } : x)) }));
    expect(validate(fixed).issues.filter((i) => i.ruleId === 'ergo.small-motor-platter')).toEqual([]);
  });
});

describe('real catalog: user testing round 1', () => {
  const template = (id: string) => {
    const info = TEMPLATES.find((t) => t.id === id)!;
    return buildFromTemplate(info.base, id);
  };

  it('A3: the pocket controller has ONE note about its short tempo faders, with the decks named and a fix', () => {
    const v = validate(resolveBuild(template('ctl-pocket')));
    const notes = v.issues.filter((i) => i.ruleId === 'ergo.short-tempo');
    expect(notes).toHaveLength(1);
    expect(notes[0].title).toBe('Decks 1 and 2 have a 45 mm tempo fader');
    expect(notes[0].moduleIds).toHaveLength(2);
    expect(notes[0].fix).toMatchObject({ kind: 'setParam', key: 'travel', value: 'long', label: 'Use a 100 mm fader on deck 1' });
    expect(v.issueCount).toBe(0);
    expect(v.status).toMatch(/^Complete, \d+ suggestions?$/);
  });

  it('A3, A4, A9: no template shows a headline twice or uses words the app does not have', () => {
    for (const t of TEMPLATES) {
      const v = validate(resolveBuild(buildFromTemplate(t.base, t.id)));
      const titles = v.issues.map((i) => i.title);
      expect(new Set(titles).size, `${t.id}: ${titles.join(' | ')}`).toBe(titles.length);
      const words = [...v.issues.flatMap((i) => [i.title, i.detail, i.fix?.label ?? '']), ...v.checklist.flatMap((c) => [c.label, c.hint])].join(' | ');
      expect(words, t.id).not.toMatch(/system settings|transport section|a transport|\u2014/i);
      expect(v.score).toBe(Math.round((v.done / v.total) * 100));
    }
  });

  it('B9: real deck screens are not touch by default, and the rule says so and offers to switch one', () => {
    const b = template('mix-club');
    b.system = { ...b.system, mode: 'standalone', mediaSlots: 1 };
    b.modules = [...b.modules.filter((x) => x.type !== 'browse' && x.type !== 'main-display'), ...[1, 2].flatMap((deck) => [m('transport', { deck }), m('jog', { deck }), m('tempo', { deck }), m('deck-display', { deck })])];
    const r = resolveBuild(autoArrange(b));
    const v = validate(r);
    const browse = v.issues.filter((i) => i.ruleId === 'standalone.browse');
    expect(r.globalCaps.has('browse.encoder')).toBe(false);
    expect(browse).toHaveLength(1);
    expect(browse[0].title).toBe('No way to choose a track: the screens are not touch');
    expect(browse[0].fixes?.map((f) => f.label)).toEqual(['Add a browse knob', 'Make the screen a touch screen']);
    const touch = browse[0].fixes![1];
    if (touch.kind !== 'setParam') throw new Error('expected a setParam fix');
    const fixed = { ...autoArrange(b) };
    fixed.modules = fixed.modules.map((x) => (x.id === touch.moduleId ? { ...x, params: { ...x.params, [touch.key]: touch.value } } : x));
    expect(validate(resolveBuild(fixed)).issues.filter((i) => i.ruleId === 'standalone.browse')).toHaveLength(0);
  });

  it('D2: the tester\'s engraving (40 characters at 30 mm) is caught on a real template and the fixes clear it', () => {
    let b = template('ctl-essentials');
    b = { ...b, engravings: [{ id: 'e1', text: 'DJ LOVD THE NIGHT SHIFT CREW FROM BERLIN', x: b.chassis.width / 2, y: 14, size: 30, rot: 0, font: 'sans', style: 'inlay', color: '#e9e9ee', letterSpacing: 0.12 }] };
    expect([...b.engravings[0].text]).toHaveLength(40);
    const before = validate(resolveBuild(b));
    expect(before.issues.filter((i) => i.ruleId === 'fit.engraving-off-plate')).toHaveLength(1);
    // press the first engraving fix until none is left (never more than a few taps)
    for (let n = 0; n < 4; n++) {
      const next = validate(resolveBuild(b)).issues.find((i) => i.ruleId.includes('engraving') && i.severity !== 'info' && i.fix?.kind === 'updateEngraving');
      if (!next || next.fix?.kind !== 'updateEngraving') break;
      const { engravingId, patch } = next.fix;
      b = { ...b, engravings: b.engravings.map((e) => (e.id === engravingId ? { ...e, ...patch } : e)) };
    }
    const left = validate(resolveBuild(b)).issues.filter((i) => i.ruleId.includes('engraving') && i.severity !== 'info');
    console.log('D2 after fixes:', b.engravings[0], left.map((i) => `${i.id} ${i.title}`));
    expect(left.filter((i) => i.ruleId === 'fit.engraving-off-plate')).toHaveLength(0);
  });
});
