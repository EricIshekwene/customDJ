/** Round 6: spacing is accepted by the rules, and a beginner is still told clearly when something is missing. */
import { describe, expect, it } from 'vitest';
import { autoArrange, withSpacingAll } from '../arrange';
import { loadCatalog } from '../catalog';
import { BASE_KINDS, emptyBuild, uid } from '../defaults';
import { priceBuild } from '../pricing/engine';
import { allModuleDefs } from '../registry';
import { resolveBuild } from '../resolve';
import { TEMPLATES, buildFromTemplate } from '../templates';
import type { BaseKind, Build, Params, PlacedModule } from '../types';
import { validate } from './index';
import type { RichVerdict } from './index';

loadCatalog();
interface Spec { type: string; deck?: number; channel?: number; params?: Params }
const made = (base: BaseKind, specs: Spec[]): Build => {
  const b = emptyBuild(base);
  b.modules = specs.map((s): PlacedModule => ({ id: uid('m'), type: s.type, x: 0, y: 0, rot: 0, deck: s.deck, channel: s.channel, params: s.params ?? {} }));
  return autoArrange(b);
};
const check = (b: Build): RichVerdict => validate(resolveBuild(b));
const ids = (v: RichVerdict, severity: 'error' | 'warning' | 'info'): string[] => v.issues.filter((i) => i.severity === severity).map((i) => i.ruleId);

describe('spacing and the rules', () => {
  it('the templates at standard spacing: same price as before spacing existed, zero issues, Complete', () => {
    for (const t of TEMPLATES) {
      const b = buildFromTemplate(t.base, t.id);
      expect(b.modules.every((m) => m.params.spacing === undefined), t.id).toBe(true);
      const explicit = withSpacingAll(b, 'standard');
      expect(priceBuild(resolveBuild(explicit)).total, t.id).toBe(priceBuild(resolveBuild(b)).total);
      expect(JSON.stringify(resolveBuild(explicit).primitives.map((p) => [p.fx, p.fy, p.prim]))).toBe(JSON.stringify(resolveBuild(b).primitives.map((p) => [p.fx, p.fy, p.prim])));
      const v = check(b);
      expect([v.errors, v.warnings], t.id).toEqual([0, 0]);
      expect(v.status.startsWith('Complete'), `${t.id}: ${v.status}`).toBe(true);
    }
  });

  it('compact is accepted silently: no error, no warning, no note about spacing', () => {
    for (const t of TEMPLATES) {
      const b = autoArrange(buildFromTemplate(t.base, t.id), { spacing: 'compact', gap: 2, edge: 4 });
      const v = check(b);
      expect([v.errors, v.warnings], `${t.id}: ${v.issues.filter((i) => i.severity !== 'info').map((i) => i.id).join(', ')}`).toEqual([0, 0]);
      expect(v.issues.filter((i) => i.ruleId === 'ergo.tight-spacing')).toEqual([]);
      expect(v.status.startsWith('Complete')).toBe(true);
    }
  });

  it('tight is flagged once, as a suggestion, never as an issue', () => {
    for (const t of TEMPLATES) {
      const b = autoArrange(buildFromTemplate(t.base, t.id), { spacing: 'tight', gap: 2, edge: 4 });
      const v = check(b);
      expect([v.errors, v.warnings], `${t.id}: ${v.issues.filter((i) => i.severity !== 'info').map((i) => i.id).join(', ')}`).toEqual([0, 0]);
      const notes = v.issues.filter((i) => i.ruleId === 'ergo.tight-spacing');
      expect(notes).toHaveLength(1);
      expect(notes[0].severity).toBe('info');
      expect(notes[0].level).toBe('suggestion');
      expect(notes[0].title).toBe('The controls are packed tight');
      expect(v.status.startsWith('Complete')).toBe(true);
    }
  });

  it('a compact build costs the same parts and a little less body', () => {
    const t = buildFromTemplate('controller', 'ctl-essentials');
    const c = autoArrange(t, { spacing: 'compact', gap: 2, edge: 4 });
    const count = (b: Build): number => resolveBuild(b).primitives.filter((p) => p.prim.kind !== 'label').length;
    expect(count(c)).toBe(count(t));
    expect(priceBuild(resolveBuild(c)).total).toBeLessThanOrEqual(priceBuild(resolveBuild(t)).total);
  });
});

describe('a beginner is told what is missing', () => {
  it('an empty build of any base never reads Complete', () => {
    for (const base of BASE_KINDS) {
      const v = check(emptyBuild(base));
      expect(v.status, base).toBe('Nothing here yet, 1 to fix');
      expect(v.buildable).toBe(false);
    }
  });

  it('a nearly empty build never reads Complete: one lone control of any kind on any base is an issue', () => {
    for (const base of BASE_KINDS) for (const type of ['single-button', 'single-knob', 'single-fader', 'single-pad', 'single-encoder', 'single-switch', 'single-screen', 'single-meter', 'tonearm']) {
      const v = check(made(base, [{ type, deck: type === 'tonearm' ? 1 : undefined }]));
      expect(v.status.startsWith('Complete'), `${base} + ${type}: ${v.status}`).toBe(false);
      expect(v.issueCount, `${base} + ${type}`).toBeGreaterThan(0);
      expect(v.status).toMatch(/to fix|worth a look/);
      expect(v.status).not.toMatch(/issue/);
    }
  });

  it('a controller with any single part on it never reads Complete', () => {
    for (const def of allModuleDefs()) {
      const v = check(made('controller', [{ type: def.type, deck: def.scope === 'deck' ? 1 : undefined, channel: def.scope === 'channel' ? 1 : undefined }]));
      expect(v.status.startsWith('Complete'), `${def.type}: ${v.status}`).toBe(false);
    }
  });

  it('a controller with only play and cue is told it has barely started, with a one-tap next step', () => {
    const v = check(made('controller', [{ type: 'transport', deck: 1 }]));
    const sparse = v.issues.find((i) => i.ruleId === 'build.sparse')!;
    expect(sparse.severity).toBe('warning');
    expect(sparse.title).toBe('Only 3 controls so far');
    expect(sparse.fix).toMatchObject({ kind: 'addModule', type: 'jog', deck: 1 });
    // held to the beginner standard: the missing jog and tempo fader are named too, each with its own fix (N19)
    expect(ids(v, 'warning').sort()).toEqual(['build.sparse', 'deck.nudge', 'mix.master-level']);
    expect(v.checklist.filter((c) => c.id === 'jog' || c.id === 'tempo').map((c) => c.state)).toEqual(['missing', 'missing']);
    expect(v.status).toBe('3 worth a look');
    expect(v.headline).toBe('Not ready to mix yet');
  });

  it('controller: a deck with no way to start a track is an error with a fix', () => {
    const v = check(made('controller', [{ type: 'jog', deck: 1 }, { type: 'tempo', deck: 1 }, { type: 'pads', deck: 1 }]));
    const play = v.issues.find((i) => i.ruleId === 'deck.play')!;
    expect(play.severity).toBe('error');
    expect(play.title).toBe('Deck 1 has no play or cue buttons');
    expect(play.fix).toMatchObject({ kind: 'addModule', type: 'transport', deck: 1 });
    expect(v.buildable).toBe(false);
  });

  const buttonOnly = (sync: boolean): Build => made('controller', [
    { type: 'transport', deck: 1, params: { sync } }, { type: 'transport', deck: 2, params: { sync } },
    { type: 'hotcues', deck: 1 }, { type: 'hotcues', deck: 2 }, { type: 'crossfader' }, { type: 'browse', params: { loads: '2' } },
  ]);

  it('controller: no jog and no pitch control at all is a warning with a fix', () => {
    const v = check(buttonOnly(false));
    const nudge = v.issues.filter((i) => i.ruleId === 'deck.nudge');
    expect(nudge).toHaveLength(1);
    expect(nudge[0].severity).toBe('warning');
    expect(nudge[0].level).toBe('issue');
    expect(nudge[0].title).toBe('Decks 1 and 2 have no jog and no pitch control');
    expect(nudge[0].fixes?.map((f) => f.label)).toEqual(['Add a jog wheel to deck 1', 'Add a tempo fader to deck 1', 'Add a jog wheel to deck 2', 'Add a tempo fader to deck 2']);
    expect(nudge[0].fix).toMatchObject({ kind: 'addModule', type: 'jog', deck: 1 });
    expect(ids(v, 'info')).not.toContain('deck.tempo');
    expect(v.checklist.find((c) => c.id === 'tempo')?.done).toBe(false); // "Tempo control" is never ticked without one
    expect(v.errors).toBe(0);
    expect(v.status.startsWith('Complete')).toBe(false);
  });

  it('controller: a button-only real unit with sync passes, as a suggestion only; on our own base it is worth a look', () => {
    const v = check({ ...buttonOnly(true), inspiredBy: { id: 'x', brand: 'B', model: 'M', approximate: true } });
    // one item speaks for the jog and the tempo fader ("cannot be beat-matched by hand"), and holds both rows open
    const own = check(buttonOnly(true));
    expect(ids(own, 'warning').filter((id) => id.startsWith('deck.'))).toEqual(['deck.nudge']);
    expect(own.checklist.filter((c) => c.id === 'jog' || c.id === 'tempo').map((c) => c.state)).toEqual(['missing', 'missing']);
    expect(v.checklist.filter((c) => c.id === 'jog' || c.id === 'tempo').map((c) => c.state)).toEqual(['optional', 'optional']);
    for (const id of ['deck.nudge']) {
      const found = v.issues.filter((i) => i.ruleId === id);
      expect(found, id).toHaveLength(1);
      expect(found[0].level, id).toBe('suggestion');
    }
    expect(ids(v, 'warning').filter((id) => id.startsWith('deck.'))).toEqual([]);
    expect(v.errors).toBe(0);
  });

  it('pitch bend buttons or a tempo fader alone are enough to stop the warning', () => {
    const v = check(made('controller', [{ type: 'transport', deck: 1, params: { sync: false } }, { type: 'tempo', deck: 1 }, { type: 'hotcues', deck: 1 }]));
    // a tempo fader takes the deck out of "no pitch control at all"; the jog is still asked for on our own base
    expect(v.issues.filter((i) => i.ruleId === 'deck.nudge').map((i) => i.title)).toEqual(['Deck 1 has no jog or pitch bend']);
    expect(v.issues.filter((i) => i.ruleId === 'deck.tempo')).toEqual([]);
  });
});
