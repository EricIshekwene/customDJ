/**
 * The round-trip guarantee: a build the app makes is unchanged by a reload.
 * For every unit of the reference library and every template,
 * `sanitizeBuild(JSON.parse(JSON.stringify(build)))` returns a deep-equal build and no notes.
 * (This caught a real bug: a 2 mm snap in sanitize moved hand-laid parts.)
 *
 * A unit that fails because of its DATA goes on DATA_ALLOW below, with the reason, for the library engineer to fix;
 * the test then fails as soon as the list and the real failures differ in either direction, so the list cannot rot.
 */
import { describe, expect, it } from 'vitest';
import { BASE_KINDS } from './defaults';
import { buildFromLibrary, loadLibraryRecords } from './library';
import { sanitizeBuildReport } from './sanitize';
import { TEMPLATES, buildFromTemplate } from './templates';
import type { Build } from './types';

/** unit id -> why its data does not survive a reload. Keep this empty; every entry is a library data bug. */
const DATA_ALLOW: Record<string, string> = {};

/** JSON with sorted keys: two values are deep-equal exactly when their canon text is the same */
const canon = (v: unknown): string => JSON.stringify(v, (_k, val: unknown) => (val && typeof val === 'object' && !Array.isArray(val)
  ? Object.fromEntries(Object.entries(val as Record<string, unknown>).sort(([x], [y]) => (x < y ? -1 : x > y ? 1 : 0))) : val));

/** '' when the build survives a reload exactly, else a short reason */
function reloadProblem(build: Build): string {
  const { build: back, changes } = sanitizeBuildReport(JSON.parse(JSON.stringify(build)));
  if (!back) return 'not readable';
  if (changes.length) return `notes: ${changes.join(' / ')}`;
  const a = build as unknown as Record<string, unknown>; const b = back as unknown as Record<string, unknown>;
  for (const key of new Set([...Object.keys(a), ...Object.keys(b)])) {
    if (canon(a[key]) === canon(b[key])) continue;
    if (key === 'modules') {
      const am = build.modules; const bm = back.modules;
      const i = am.findIndex((m, k) => canon(m) !== canon(bm[k]));
      return `modules differ (${am.length} -> ${bm.length}) at ${i}: ${canon(am[i])} -> ${canon(bm[i])}`.slice(0, 300);
    }
    return `${key} differs: ${canon(a[key])} -> ${canon(b[key])}`.slice(0, 300);
  }
  try { expect(back).toEqual(build); } catch { return 'not deep-equal'; }
  return '';
}

describe('round trip: a reload never changes a build the app made', () => {
  it('every template', () => {
    const bad: string[] = [];
    for (const base of BASE_KINDS) {
      const p = reloadProblem(buildFromTemplate(base));
      if (p) bad.push(`${base} default: ${p}`);
    }
    for (const t of TEMPLATES) {
      const p = reloadProblem(buildFromTemplate(t.base, t.id));
      if (p) bad.push(`${t.id}: ${p}`);
    }
    expect(bad).toEqual([]);
  });

  it('every unit in the library', { timeout: 120_000 }, async () => {
    const records = await loadLibraryRecords();
    expect(records.length).toBeGreaterThan(300);
    const failed: Record<string, string> = {};
    for (const rec of records) {
      let build: Build;
      try { build = await buildFromLibrary(rec.i); } catch (e) { failed[rec.i] = `does not build: ${String(e).slice(0, 120)}`; continue; }
      const p = reloadProblem(build);
      if (p) failed[rec.i] = p;
    }
    const ids = Object.keys(failed).sort();
    if (ids.length) {
      // for the library engineer: these units do not survive a reload because of their data
      console.log(`ROUND TRIP: ${ids.length} of ${records.length} library units change on reload:\n${ids.map((id) => `  ${id}: ${failed[id]}`).join('\n')}`);
    }
    // the reasons ride along in the failure message (the test runner hides console output)
    expect(ids, ids.map((id) => `${id}: ${failed[id]}`).join('\n')).toEqual(Object.keys(DATA_ALLOW).sort());
  });
});
