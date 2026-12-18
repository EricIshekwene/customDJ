/**
 * Round 13 (FIX13-UI): the Build step's store step and open chapter settle (ART12's loop), limits listed apart from
 * suggestions, the turntable's USB out choices, the Duplicate toast. Browser pictures: /tmp/fix13ui-agent/.
 */
import { beforeAll, describe, expect, it } from 'vitest';
import { loadCatalog } from '../core/catalog';
import { useBuilder } from '../core/store';
import { buildFromTemplate } from '../core/templates';
import { MAX_CHANNELS } from '../core/defaults';
import type { StepId } from '../core/store';
import { ENGRAVING, FINISH } from './guide/flows';
import { reconcilePlace, stepOfChapter } from './guide/useChapters';
import type { BuildPlace } from './guide/useChapters';
import { connectPlan } from './steps/connectPlan';

beforeAll(() => { loadCatalog(); });

/**
 * Panel.tsx in miniature: after every "render" it hands reconcilePlace what it drew before and applies the answer.
 * `chapters` is the stored chapter per build; a build with none opens on `first`. Returns the renders it took.
 */
function settle(start: { step: StepId; key: string }, chapters: Record<string, string>, was: BuildPlace | null, first = 'body'): { renders: number; place: BuildPlace } {
  let step = start.step;
  let drawn = was;
  for (let renders = 1; renders <= 20; renders++) {
    const now: BuildPlace = { step, key: start.key, chapter: chapters[start.key] ?? first };
    const fix = reconcilePlace(now, drawn);
    drawn = now;
    if (!fix.step && !fix.chapter) return { renders, place: now };
    if (fix.chapter) chapters[start.key] = fix.chapter === 'home' ? 'all' : fix.chapter;
    if (fix.step) step = fix.step;
  }
  return { renders: 99, place: drawn! };
}

describe('Build step: the store step and the open chapter settle (round 13, ART12 loop)', () => {
  it('loading a real unit with Engraving open lands on its first chapter and stops', () => {
    const was: BuildPlace = { step: 'engrave', key: 'old', chapter: ENGRAVING };
    const chapters: Record<string, string> = { old: ENGRAVING };
    const out = settle({ step: 'engrave', key: 'new' }, chapters, was);
    expect(out.renders).toBeLessThanOrEqual(2);
    expect(out.place).toMatchObject({ step: 'layout', chapter: 'body' });
  });
  it('an undo back to a build left on Engraving opens Engraving, and the reverse', () => {
    expect(settle({ step: 'layout', key: 'a' }, { a: ENGRAVING }, { step: 'layout', key: 'b', chapter: 'jogs' }).place).toMatchObject({ step: 'engrave', chapter: ENGRAVING });
    expect(settle({ step: 'engrave', key: 'b' }, { b: 'jogs' }, { step: 'engrave', key: 'a', chapter: ENGRAVING }).place).toMatchObject({ step: 'layout', chapter: 'jogs' });
  });
  it('a step set from outside opens its chapter: engrave opens Engraving, layout leaves it, look opens Finish', () => {
    const was = (step: StepId, chapter: string): BuildPlace => ({ step, key: 'a', chapter });
    expect(settle({ step: 'engrave', key: 'a' }, { a: 'jogs' }, was('layout', 'jogs')).place).toMatchObject({ step: 'engrave', chapter: ENGRAVING });
    expect(settle({ step: 'layout', key: 'a' }, { a: ENGRAVING }, was('engrave', ENGRAVING)).place).toMatchObject({ step: 'layout', chapter: 'all' });
    expect(settle({ step: 'look', key: 'a' }, { a: 'jogs' }, was('layout', 'jogs')).place).toMatchObject({ step: 'layout', chapter: FINISH });
  });
  it('a chapter opened from outside sets its step; outside the Build step nothing moves', () => {
    expect(settle({ step: 'layout', key: 'a' }, { a: ENGRAVING }, { step: 'layout', key: 'a', chapter: 'jogs' }).place.step).toBe('engrave');
    expect(reconcilePlace({ step: 'base', key: 'a', chapter: ENGRAVING }, { step: 'engrave', key: 'b', chapter: ENGRAVING })).toEqual({});
    expect(reconcilePlace({ step: 'system', key: 'a', chapter: ENGRAVING }, null)).toEqual({});
  });
  it('every mix of step, chapter and build change settles within two renders', () => {
    const steps: StepId[] = ['layout', 'engrave', 'look'];
    const chs = ['body', 'jogs', ENGRAVING, FINISH, 'all'];
    for (const s0 of steps) for (const c0 of chs) for (const s1 of steps) for (const c1 of chs) for (const other of [false, true]) {
      const was: BuildPlace = { step: s0, key: other ? 'x' : 'a', chapter: c0 };
      const out = settle({ step: s1, key: 'a' }, { a: c1 }, was);
      expect(out.renders, `${s0}/${c0} -> ${s1}/${c1}${other ? ' (other build)' : ''}`).toBeLessThanOrEqual(3);
      expect(out.place.step).toBe(stepOfChapter(out.place.chapter));
    }
  });
});

describe('Connect: a turntable offers only the USB outs it can have (R10-7)', () => {
  it('USB out is none or 2-out; a build that already has more keeps its own choice on offer', () => {
    const tt = buildFromTemplate('turntable', 'tt-direct');
    expect(connectPlan(tt, MAX_CHANNELS).audioOptions).toEqual(['none', '2-out']);
    const odd = { ...tt, system: { ...tt.system, audio: '4-out' as const } };
    expect(connectPlan(odd, MAX_CHANNELS).audioOptions).toEqual(['none', '2-out', '4-out']);
    expect(connectPlan(buildFromTemplate('controller'), MAX_CHANNELS).audioOptions).toEqual(['none', '2-out', '4-out', '4-in-4-out']);
  });
});

describe('Build check: limits are listed apart from suggestions (round 13, Issue.limit)', () => {
  it('the Kontrol S8 style lists its missing jogs under Limits and the rest under Suggestions', async () => {
    const { buildFromLibrary } = await import('../core/library');
    const { resolveBuild } = await import('../core/resolve');
    const { validate } = await import('../core/rules');
    const { issueGroupOf, limitOf } = await import('./BuildCheck');
    const v = validate(resolveBuild((await buildFromLibrary('native-instruments-traktor-kontrol-s8'))!));
    const limits = v.issues.filter((i) => issueGroupOf(i) === 'limit');
    expect(limits.length).toBeGreaterThan(0);
    for (const i of limits) expect(limitOf(i)).toBe((i as { limit?: string }).limit);
    expect(v.issues.filter((i) => issueGroupOf(i) === 'info').every((i) => !limitOf(i))).toBe(true);
    // a limit is never a warning or an error, and those keep their own groups
    expect(v.issues.every((i) => i.severity === 'info' || issueGroupOf(i) === i.severity)).toBe(true);
  });
});

describe('Duplicate says where the copy went (round 13, lastLayout.message)', () => {
  it('a jog copied to a new deck says "a new deck"; a plain copy names the part; Undo takes it back', async () => {
    const { duplicateWithToast } = await import('./Toast');
    const { useUi } = await import('./uiState');
    useBuilder.getState().newBuild('controller');
    const jog = useBuilder.getState().build.modules.find((m) => m.type === 'jog-wheel' || /jog/.test(m.type))!;
    const n = useBuilder.getState().build.modules.length;
    expect(duplicateWithToast(jog.id)).toBeTruthy();
    expect(useBuilder.getState().build.modules.length).toBe(n + 1);
    expect(useUi.getState().toast?.text).toMatch(/^Copied jog wheel to deck 3, a new deck/i);
    expect(useUi.getState().toast?.text).not.toMatch(/Layout tidied/);
    useBuilder.getState().undo();
    const plain = useBuilder.getState().build.modules.find((m) => !m.deck && !m.channel)!;
    expect(duplicateWithToast(plain.id)).toBeTruthy();
    expect(useUi.getState().toast?.text).toMatch(/^Copied /);
    expect(useUi.getState().toast?.text).not.toMatch(/Layout tidied/);
  });
});
