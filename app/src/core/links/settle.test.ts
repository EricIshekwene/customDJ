/**
 * LINK13, step 2 of LINKED-PARTS.md section 7: the settle pass is a refactor that changes no behaviour. `settle` runs
 * what `commit` ran before (round 12), in the same order; the rest of the suite stays green through the store.
 */
import { describe, expect, it } from 'vitest';
import { withScaledSections } from '../arrange';
import { sectionPreset } from '../body';
import { buildFromLibrary } from '../library';
import { keepEngravings, styleLeft, useBuilder } from '../store';
import { buildFromTemplate } from '../templates';
import type { Build, Edit } from '../types';
import { SETTLE_STEPS, settle } from './index';

/** commit's body before LINK13, word for word */
function oldCommit(before: Build, made: Build, transient: boolean): { build: Build; message?: string } {
  let next = keepEngravings(before, withScaledSections(before, made));
  const style = transient ? null : styleLeft(before, next);
  if (style) next = style.build;
  return { build: next, message: style?.message };
}

const edit: Edit = { kind: 'other' };

describe('settle (round 13: today\'s steps, today\'s order)', () => {
  it('runs panels-follow, engravings, then style-left (on release only)', () => {
    expect(SETTLE_STEPS.map((s) => s.id)).toEqual(['panels-follow', 'engravings', 'style-left']);
    expect(SETTLE_STEPS.find((s) => s.id === 'style-left')!.release).toBe(true);
  });

  it('a no-op edit returns the same object and an empty report', () => {
    const b = buildFromTemplate('controller');
    const out = settle(b, b, edit);
    expect(out.build).toBe(b);
    expect(out.report).toEqual({ changed: [], ids: [], said: '', left: [] });
  });

  it('a body resize: the panels follow exactly as before', () => {
    const b = sectionPreset(buildFromTemplate('controller'), 'mixer-recess');
    const made = { ...b, chassis: { ...b.chassis, width: b.chassis.width + 80 } };
    for (const scrub of [false, true]) {
      const out = settle(b, made, { kind: 'size', scrub });
      expect(out.build).toEqual(oldCommit(b, made, scrub).build);
    }
  });

  it('a part with an engraving on it is removed: the engraving goes to the top panel as before', () => {
    const b0 = buildFromTemplate('controller');
    const jog = b0.modules.find((m) => m.type === 'jog')!;
    const b: Build = { ...b0, engravings: [{ id: 'e1', text: 'KAI', x: 10, y: 10, size: 6, font: 'sans', style: 'engraved', surface: { part: jog.id } } as Build['engravings'][number]] };
    const made = { ...b, modules: b.modules.filter((m) => m.id !== jog.id) };
    const out = settle(b, made, { kind: 'remove', ids: [jog.id] });
    expect(out.build).toEqual(oldCommit(b, made, false).build);
    expect(out.report.changed).toContain('engravings');
  });

  it('a real unit left with under a third of its parts: "no longer in the style of", on release only', async () => {
    const b = await buildFromLibrary('pioneer-dj-cdj-3000');
    styleLeft(b, b); // the store has seen this unit: its own parts are recorded
    const made = { ...b, modules: b.modules.slice(0, 2) };
    const scrub = settle(b, made, { kind: 'remove', scrub: true });
    expect(scrub.build.inspiredBy).toBeDefined();
    const out = settle(b, made, { kind: 'remove' });
    const old = oldCommit(b, made, false);
    expect(out.build).toEqual(old.build);
    expect(out.build.inspiredBy).toBeUndefined();
    expect(out.report.changed).toContain('style-left');
    expect(out.report.said).toBe(old.message);
  });

  it('the store runs settle inside commit: one undo step for an edit and what followed it', () => {
    const st = () => useBuilder.getState();
    st().newBuild('controller');
    st().setSectionPreset('three-panel');
    const before = st().build;
    const n = st().past.length;
    st().setChassis({ width: before.chassis.width + 60 });
    expect(st().past.length).toBe(n + 1);
    expect(st().build).toEqual(oldCommit(before, st().build, false).build);
    st().undo();
    expect(st().build).toBe(before);
  });
});
