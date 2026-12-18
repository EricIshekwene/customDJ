/**
 * Round 8, user test R7-5 and B10: the pill and the sheet use the same words, role banks on channels 2+ count as
 * channel strips, and a headphone section on the front wall counts as headphone cue.
 */
import { beforeAll, describe, expect, it } from 'vitest';
import '../catalog';
import { addModuleToBuild } from '../store';
import { buildRecord, loadLibraryRecords } from '../library';
import type { LibraryRecord } from '../library';
import { resolveBuild } from '../resolve';
import { buildFromTemplate } from '../templates';
import type { Build, VerdictTone } from '../types';
import { HEADLINES, statusLine, validate } from './index';

const check = (b: Build) => validate(resolveBuild(b));
const without = (b: Build, ...types: string[]): Build => ({ ...b, modules: b.modules.filter((m) => !types.includes(m.type)) });
const essentials = (): Build => buildFromTemplate('controller', 'ctl-essentials');

describe('B10 / R7-5: one status line, in the words of the headline', () => {
  const line = (errors: number, warnings: number, suggestions: number, tone: VerdictTone, extra: { empty?: boolean; missing?: number } = {}) =>
    statusLine({ errors, warnings, suggestions, tone, ...extra });

  it('every case, never the word "issue"', () => {
    expect(line(1, 0, 0, 'bad', { empty: true })).toEqual({ text: 'Nothing here yet, 1 to fix', main: 'Nothing here yet', extra: '1 to fix' });
    expect(line(0, 0, 0, 'bad', { empty: true }).text).toBe('Nothing here yet');
    expect(line(2, 1, 3, 'bad')).toEqual({ text: '2 to fix, 1 worth a look', main: '2 to fix', extra: '1 worth a look' });
    expect(line(0, 1, 4, 'warn')).toEqual({ text: '1 worth a look', main: '1 worth a look', extra: '' });
    expect(line(0, 0, 0, 'bad', { missing: 2 }).text).toBe('2 essentials to add');
    expect(line(0, 0, 4, 'limits')).toEqual({ text: 'With limits, 4 suggestions', main: 'With limits', extra: '4 suggestions' });
    expect(line(0, 0, 1, 'ok')).toEqual({ text: 'Complete, 1 suggestion', main: 'Complete', extra: '1 suggestion' });
    expect(line(0, 0, 0, 'ok').text).toBe('Complete');
  });

  it('the verdict status agrees with its headline and summary on builds that used to disagree', () => {
    // a real deck-only unit: suggestions only, but it cannot blend: the headline says "Playable, with limits"
    const real = { ...without(essentials(), 'crossfader', 'channel-strip', 'master'), inspiredBy: { id: 'x', brand: 'B', model: 'M', approximate: true } };
    const v = check(real);
    expect(v.issueCount).toBe(0);
    expect(v.headline).toBe(HEADLINES.limits);
    expect(v.status).toMatch(/^With limits/);
    // one worth a look: the pill never says "issue"
    const noTempo = check(without(essentials(), 'tempo'));
    expect(noTempo.warnings).toBeGreaterThan(0);
    expect(noTempo.errors).toBe(0);
    expect(noTempo.status).toBe(`${noTempo.warnings} worth a look`);
    expect(noTempo.summary).toContain(`${noTempo.warnings} worth a look`);
    // the clean template
    const ok = check(essentials());
    expect([ok.status.startsWith('Complete'), ok.headline, ok.tone]).toEqual([true, HEADLINES.ok, 'ok']);
  });
});

describe('R7-5: channel strips and headphone cue counted where they are', () => {
  it('role banks on channels 1 to 4 count as four channel strips: no deck is told it has no strip', () => {
    let b = without(essentials(), 'channel-strip');
    expect(check(b).issues.map((i) => i.ruleId)).toContain('mix.channels-per-deck');
    for (const [type, params] of [
      ['knob-bank', { role: 'eq', rows: 4, cols: 4 }],
      ['fader-bank', { role: 'channel-faders', count: 4, buttons: 'below' }],
    ] as const) {
      const res = addModuleToBuild(b, type, { params: { ...params } });
      expect(res, type).toBeTruthy();
      b = res!.build;
    }
    const r = resolveBuild(b);
    expect(r.channels).toEqual([1, 2, 3, 4]);
    const v = validate(r);
    expect(v.issues.filter((i) => i.ruleId === 'mix.channels-per-deck' || /no channel strip/.test(i.title))).toEqual([]);
    expect(v.issues.map((i) => i.ruleId)).not.toContain('mix.headphone-cue');
    expect(v.checklist.find((c) => c.id === 'headphones')?.state).toBe('done');
  });

  it('a headphone section on the front wall gives the headphone level: headphone cue is met', () => {
    // no master section: the cue buttons are on the strips but nothing sets the headphone level
    const bare = without(essentials(), 'master');
    expect(check(bare).issues.map((i) => i.ruleId)).toContain('mix.headphone-cue');
    const res = addModuleToBuild(bare, 'headphones', { face: 'front' });
    expect(res).toBeTruthy();
    expect(res!.build.modules.find((m) => m.id === res!.id)?.face).toBe('front');
    const v = check(res!.build);
    expect(v.issues.map((i) => i.ruleId)).not.toContain('mix.headphone-cue');
    expect(v.checklist.find((c) => c.id === 'headphones')?.state).toBe('done');
    expect(v.limits).not.toContain('You cannot pre-listen to the next track in headphones');
  });
});

describe('R7-5: the Performer passes its own check', () => {
  let records: LibraryRecord[] = [];
  beforeAll(async () => { records = await loadLibraryRecords(); }, 60_000);

  it('loads complete, every essential in place, four strips, headphone cue met, and the pill agrees with the sheet', () => {
    const rec = records.find((r) => r.i === 'rane-performer');
    expect(rec).toBeTruthy();
    const { build } = buildRecord(rec!);
    const r = resolveBuild(build);
    expect(r.channels).toEqual([1, 2, 3, 4]);
    const v = validate(r);
    expect(v.issues.filter((i) => i.severity !== 'info').map((i) => i.title)).toEqual([]);
    expect([v.done, v.total]).toEqual([v.total, v.total]);
    expect(v.checklist.find((c) => c.id === 'headphones')?.state).toBe('done');
    expect(v.issues.filter((i) => /no channel strip/.test(i.title))).toEqual([]);
    expect(v.status.startsWith(v.tone === 'limits' ? 'With limits' : 'Complete')).toBe(true);
    expect(v.headline).toBe(v.tone === 'limits' ? HEADLINES.limits : HEADLINES.ok);
  });
});
