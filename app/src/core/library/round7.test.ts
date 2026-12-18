/**
 * Round 7: the honest list, real sizes, entries that tell the truth, search and loader behaviour, data hygiene.
 * library.test.ts checks the data of all 369 records; this file checks what a person sees and loads.
 */
import { afterAll, beforeAll, describe, expect, it } from 'vitest';
import { resolveBuild } from '../resolve';
import { validate } from '../rules';
import { sanitizeBuildReport } from '../sanitize';
import { applyFixChecked } from '../store';
import type { Build } from '../types';
import {
  __setLibrarySource, buildRecord, layoutIsClean, loadLibrary, loadLibraryRecords, searchLibrary, searchLibraryDetailed, styleName,
} from './index';
import type { LibraryEntry, LibraryRecord } from './index';

let visible: LibraryEntry[] = [];
let all: LibraryEntry[] = [];
let records: LibraryRecord[] = [];
const builds = new Map<string, Build>();

beforeAll(async () => {
  visible = await loadLibrary();
  all = await loadLibrary({ includeHidden: true });
  records = await loadLibraryRecords();
  for (const rec of records) {
    const first = buildRecord(rec);
    builds.set(rec.i, (first.report.remaining.length ? buildRecord(rec, applyFixChecked) : first).build);
  }
}, 60_000);
afterAll(() => __setLibrarySource());

const SOFTWARE_CHIPS = ['Laptop DJ software (MIDI)', 'Open-source DJ software', 'Tablet and phone DJ apps', 'Stems-capable software'];
const area = (r: LibraryRecord): number => (r.w * r.dp) / (r.x.tw * r.x.td);
const within3 = (r: LibraryRecord): boolean => r.x.tw > 0 && r.x.td > 0 && Math.abs(r.w / r.x.tw - 1) <= 0.0301 && Math.abs(r.dp / r.x.td - 1) <= 0.0301;
const rec = (id: string): LibraryRecord => records.find((r) => r.i === id)!;
/** JSON with sorted keys: two builds are identical when every field has the same value, whatever the key order */
const canon = (v: unknown): string => JSON.stringify(v, (_k, val: unknown) => (val && typeof val === 'object' && !Array.isArray(val) ? Object.fromEntries(Object.entries(val as Record<string, unknown>).sort(([a], [b]) => (a < b ? -1 : 1))) : val));
const names = (list: LibraryEntry[]): string[] => list.map((e) => `${e.brand} ${e.model}`);

describe('round 7: honest list', () => {
  it('things that are not units are hidden with a reason, kept in the data and never listed', () => {
    expect(all).toHaveLength(369);
    const hidden = all.filter((e) => e.hidden);
    expect(hidden.length).toBe(12);
    for (const e of hidden) expect(e.hiddenReason?.length ?? 0, e.id).toBeGreaterThan(10);
    for (const id of ['ortofon-concorde-mkii', 'mwm-phase', 'audio-innovate-innofader-pro-2', 'audio-innovate-mini-innofader-innobender', 'reloop-tape', 'reloop-tape-2', 'teenage-engineering-tp-7']) {
      expect(hidden.some((e) => e.id === id), id).toBe(true);
    }
    expect(visible).toHaveLength(369 - hidden.length);
    expect(visible.some((e) => e.hidden)).toBe(false);
    // the picker passes whatever list it has: search drops hidden entries too, unless asked
    expect(searchLibrary(all, 'concorde')).toEqual([]);
    expect(searchLibrary(all, 'concorde', { includeHidden: true })).toHaveLength(1);
    expect(searchLibrary(all, '').length).toBe(visible.length);
    // a saved build that names a hidden unit can still be rebuilt
    expect(builds.get('ortofon-concorde-mkii')?.modules.length).toBeGreaterThan(0);
  });

  it('units are built as what they are: no jog, deck, crossfader or mixer by inference', () => {
    const types = (id: string): string[] => builds.get(id)!.modules.map((m) => m.type);
    // the knob and fader strips: add-on surfaces with their own four faders, no jog, no deck parts
    for (const id of ['allen-heath-xone-k1', 'allen-heath-xone-k2', 'allen-heath-xone-k3']) {
      expect(rec(id).s, id).toBe('addon');
      expect(types(id).filter((t) => ['jog', 'tempo', 'transport', 'crossfader', 'channel-strip'].includes(t)), id).toEqual([]);
      expect(builds.get(id)!.modules.find((m) => m.type === 'fader-bank')?.params.count, id).toBe(4);
      expect([rec(id).w, rec(id).dp], id).toEqual([135, 358]);
    }
    // a pocket mixer is not a club mixer
    expect(rec('teenage-engineering-tx-6').s).toBe('addon');
    expect(types('teenage-engineering-tx-6')).not.toContain('crossfader');
    expect(rec('teenage-engineering-tx-6').w).toBeLessThan(200);
    // a motorised control platter with no tonearm
    expect(types('rane-twelve-mkii')).not.toContain('tonearm');
    // units whose records list no jog get none; an add-on keeps the crossfader its record lists as a plain fader
    for (const id of ['faderfox-dj3', 'stanton-scs-3m-damix', 'reloop-mixtour-pro', 'novation-twitch', 'akai-afx']) expect(types(id), id).not.toContain('jog');
    expect(types('stanton-scs-3m-damix')).toContain('single-fader');
    // every add-on in the library: no deck parts, no mixer parts
    for (const r of records) {
      if (r.s !== 'addon' || r.x.hl) continue;
      expect(types(r.i).filter((t) => ['jog', 'platter', 'tonearm', 'tempo', 'transport', 'crossfader', 'channel-strip', 'master'].includes(t)), r.i).toEqual([]);
    }
    // a launch grid: one 8 x 8 grid and its buttons as rows and columns around it, not a second block
    const lp = builds.get('novation-launchpad-pro-mk3')!.modules.filter((m) => m.type === 'button-grid').map((m) => `${m.params.rows}x${m.params.cols}`);
    expect(lp.filter((g) => g === '8x8')).toHaveLength(1);
    expect(lp).toContain('1x8');
    expect(lp.filter((g) => g === '8x1')).toHaveLength(2);
    // eight strips: buttons in rows of eight, not a 6 x 6 block
    const nano = builds.get('korg-nanokontrol2')!.modules.filter((m) => m.type === 'button-grid').map((m) => `${m.params.rows}x${m.params.cols}`);
    expect(nano).toContain('3x8');
    expect(nano).not.toContain('6x6');
  });

  it('no unit is turned the wrong way against its real size', () => {
    const swapped = records.filter((r) => !r.hd && r.x.tw > 0 && r.x.td > 0 && ((r.x.tw > r.x.td * 1.15 && r.w < r.dp * 0.87) || (r.x.td > r.x.tw * 1.15 && r.dp < r.w * 0.87)));
    expect(swapped.map((r) => r.i)).toEqual([]);
  });
});

describe('round 7: every visible unit loads clean', () => {
  it('zero errors and zero warnings under the full rules, no overlaps, every part on the body', { timeout: 120_000 }, () => {
    const bad: string[] = [];
    for (const e of visible) {
      const b = builds.get(e.id)!;
      const v = validate(resolveBuild(b));
      const loud = v.issues.filter((i) => i.severity === 'error' || i.severity === 'warning');
      if (loud.length) bad.push(`${e.id}: ${loud.map((i) => `${i.ruleId} (${i.severity})`).join(', ')}`);
      if (!layoutIsClean(b, !!e.handLaid)) bad.push(`${e.id}: layout`);
      if (b.modules.length === 0) bad.push(`${e.id}: empty`);
    }
    expect(bad).toEqual([]);
  });

  it('round trip through sanitize (what startFrom runs) is identical with zero notes, for all 369', { timeout: 60_000 }, () => {
    const bad: string[] = [];
    for (const r of records) {
      const b = builds.get(r.i)!;
      const rep = sanitizeBuildReport(JSON.parse(JSON.stringify(b)));
      if (!rep.build) { bad.push(`${r.i}: rejected`); continue; }
      if (rep.changes.length) bad.push(`${r.i}: notes ${rep.changes.slice(0, 2).join(' | ')}`);
      if (canon(rep.build) !== canon(b)) {
        const moved = rep.build.modules.filter((m, i) => m.x !== b.modules[i]?.x || m.y !== b.modules[i]?.y).length;
        bad.push(`${r.i}: changed${moved ? ` (${moved} parts moved)` : rep.build.name !== b.name ? ' (name)' : canon(rep.build.chassis) !== canon(b.chassis) ? ' (chassis)' : canon(rep.build.system) !== canon(b.system) ? ' (system)' : ''}`);
      }
    }
    expect(bad).toEqual([]);
  });

  it('build names are short, software is only the builder\'s own chips', () => {
    for (const r of records) {
      const b = builds.get(r.i)!;
      expect(b.name.length, r.i).toBeLessThan(60);
      expect(b.name.endsWith(' style'), r.i).toBe(true);
      // cut at a word boundary: the name is the start of the model, and the model goes on with a space or bracket
      const stem = b.name.slice(0, -' style'.length);
      expect(r.m.startsWith(stem), r.i).toBe(true);
      if (stem.length < r.m.length) expect(/[\s,;:(/-]/.test(r.m[stem.length]), `${r.i}: "${stem}"`).toBe(true);
      for (const s of b.system.software) expect(SOFTWARE_CHIPS, `${r.i}: ${s}`).toContain(s);
    }
    expect(styleName('PMC-05Pro III (PMC-05 Pro family: 05Pro, 05ProII, 05ProSL, 05ProD)')).toBe('PMC-05Pro III style');
    expect(styleName('DDJ-FLX10')).toBe('DDJ-FLX10 style');
  });
});

describe('round 7: sizes', () => {
  /** over 1.3 times the real footprint, each with its reason in session/LIBRARY-COVERAGE.md ("Still off size") */
  const OVERSIZE_KNOWN = [
    'teenage-engineering-tx-6', 'monster-go-dj', 'intech-studio-grid', 'reloop-mixtour-pro', 'hercules-djcontrol-mix', 'hercules-djcontrol-starlight',
    'korg-kaoss-dj', 'novation-dicer', 'numark-dj2go2-touch', 'numark-dj2go2', 'stokyo-record-mate',
  ];
  it('published or third-party size: at least 90% of the visible units build within 3%', () => {
    const known = records.filter((r) => !r.hd && (r.x.sz === 'pub' || r.x.sz === '3p'));
    expect(known.length).toBeGreaterThanOrEqual(110);
    const kept = known.filter(within3);
    expect(kept.length / known.length, `${kept.length} of ${known.length}`).toBeGreaterThanOrEqual(0.9);
    const listed = records.filter((r) => !r.hd && (r.x.sz === 'pub' || r.x.sz === '3p' || r.x.sz === 'est'));
    expect(listed.filter(within3).length / listed.length).toBeGreaterThanOrEqual(0.9);
  });
  it('no visible unit with a listed size is over 1.3 times its real footprint, except the listed ones', () => {
    const over = records.filter((r) => !r.hd && (r.x.sz === 'pub' || r.x.sz === '3p' || r.x.sz === 'est') && area(r) > 1.3).map((r) => r.i);
    expect(over.filter((id) => !OVERSIZE_KNOWN.includes(id))).toEqual([]);
    expect(over.length).toBeLessThanOrEqual(OVERSIZE_KNOWN.length);
    // none of them is more than 2.6 times (the worst was 12 times)
    for (const r of records) if (!r.hd && r.x.sz !== 'sib' && r.x.tw > 0) expect(area(r), r.i).toBeLessThan(2.7);
  });
  it('the built size in the list is the size that loads', () => {
    for (const r of records) {
      const c = builds.get(r.i)!.chassis;
      expect([c.width, c.depth, c.height], r.i).toEqual([r.w, r.dp, r.h]);
    }
  });
});

describe('round 7: entries tell the truth', () => {
  it('real size beside built size, with the source', () => {
    for (const e of all) {
      const r = rec(e.id);
      expect([e.width, e.depth, e.height], e.id).toEqual([r.w, r.dp, r.h]);
      if (r.x.sz === 'sib') {
        // no size in the research: nothing is passed off as the real one
        expect([e.realWidth, e.realDepth, e.realSizeSource], e.id).toEqual([undefined, undefined, undefined]);
      } else {
        expect(e.realWidth, e.id).toBe(r.x.tw);
        expect(e.realDepth, e.id).toBe(r.x.td);
        expect(['published', 'third-party', 'estimate'], e.id).toContain(e.realSizeSource);
      }
      if (e.realHeight !== undefined) expect(e.realHeight, e.id).toBeGreaterThan(5);
      expect(e.handLaid === true, e.id).toBe(Boolean(r.x.hl));
    }
    const flx4 = all.find((e) => e.id === 'pioneer-dj-ddj-flx4')!;
    // the real DDJ-FLX4 is 482 x 272.4 mm; the row used to print the built 614 x 368 as if it were the unit's
    expect(flx4.realWidth).toBe(482);
    expect(Math.abs(flx4.realDepth! - 272)).toBeLessThanOrEqual(1);
    expect(all.filter((e) => e.realHeight !== undefined).length).toBeGreaterThan(250);
  });
  it('decks and channels in a row are what loads', () => {
    for (const e of all) {
      const b = builds.get(e.id)!;
      const decks = e.base === 'mixer' || e.base === 'addon' ? 0 : new Set(b.modules.filter((m) => m.deck).map((m) => m.deck)).size;
      const strips = b.modules.filter((m) => m.type === 'channel-strip').length;
      expect([e.builtDecks, e.builtChannels], e.id).toEqual([decks, strips]);
      expect([e.decks, e.channels], e.id).toEqual([decks, strips]);
      if (decks > 0 && e.category !== 'turntable') expect(e.blurb, e.id).toContain(`${decks} deck`);
      if (strips > 0) expect(e.blurb, e.id).toContain(`${strips} channel`);
    }
    // two jogs that switch between four software decks, four channel strips: the row says exactly that
    const d1000 = all.find((e) => e.id === 'pioneer-dj-ddj-1000')!;
    expect([d1000.builtDecks, d1000.builtChannels, d1000.switchableDecks]).toEqual([2, 4, 4]);
    expect(d1000.blurb).toMatch(/2 decks \(switch to 4\), 4 channels/);
    expect(searchLibrary(visible, '4 deck').some((e) => e.id === 'pioneer-dj-ddj-1000')).toBe(true);
  });
});

describe('round 7: search (R4-13)', () => {
  it('a query with no letters or digits returns nothing and says why', () => {
    for (const q of ['(', '.*', '日本語', '   ?!  ', '***']) {
      const res = searchLibraryDetailed(visible, q);
      expect(res.entries, q).toEqual([]);
      expect(res.empty, q).toBe('unsearchable');
    }
    expect(searchLibraryDetailed(visible, 'zzzz nothing').empty).toBe('none');
    expect(searchLibraryDetailed(visible, '').entries).toHaveLength(visible.length);
    expect(searchLibraryDetailed(visible, '   ').entries).toHaveLength(visible.length);
    // full-width letters are letters
    expect(searchLibrary(visible, 'ｐｉｏｎｅｅｒ').length).toBeGreaterThan(20);
    expect(searchLibrary(visible, 'x'.repeat(100_000))).toEqual([]);
  });
  it('every visible unit is found by its own name, first', () => {
    const missed: string[] = [];
    for (const e of visible) {
      const res = searchLibrary(visible, e.model);
      if (!res.some((x) => x.id === e.id)) missed.push(e.model);
    }
    expect(missed).toEqual([]);
    expect(names(searchLibrary(visible, 'slate')).some((n) => /Slate/.test(n))).toBe(true);
    expect(searchLibrary(visible, 'Slate (and 4-channel Slate 4)')[0].model).toMatch(/Slate/);
  });
  it('whole words and word starts rank above matches inside a word', () => {
    const s4 = searchLibrary(visible, 's4');
    expect(s4[0].model).toMatch(/\bS4\b/);
    const ns4 = s4.findIndex((e) => /NS4FX/.test(e.model));
    const kontrol = s4.findIndex((e) => /Kontrol S4/.test(e.model));
    expect(kontrol).toBeGreaterThanOrEqual(0);
    if (ns4 >= 0) expect(kontrol).toBeLessThan(ns4);
    // one and two letters must start a word of the name: "ch" no longer matches every "4ch" in the search words
    expect(searchLibrary(visible, 'ch').length).toBeLessThan(40);
    expect(searchLibrary(visible, 'decks').length).toBeGreaterThan(50);
    expect(searchLibrary(visible, 'cdj3000')[0].model).toMatch(/CDJ-3000/);
    expect(searchLibrary(visible, 'sl1200')[0].model).toMatch(/SL-12[01]0/);
    expect(searchLibrary(visible, 'xone 96')[0].model).toMatch(/96/);
  });
  it('one typo is forgiven in words of five letters or more', () => {
    const res = searchLibraryDetailed(visible, 'pionner');
    expect(res.corrected).toBe(true);
    expect(res.entries.length).toBeGreaterThan(20);
    expect(res.entries.every((e) => /pioneer/i.test(e.brand) && e.match === 'typo')).toBe(true);
    expect(searchLibrary(visible, 'tecnics').length).toBeGreaterThan(0);
    expect(searchLibrary(visible, 'pionner ddj 400')[0].model).toBe('DDJ-400');
    // short words are not guessed
    expect(searchLibrary(visible, 'rnae')).toEqual([]);
  });
  it('software names list the units made for them, marked as compatibility matches, never as a brand', () => {
    const res = searchLibraryDetailed(visible, 'serato');
    expect(res.entries.length).toBeGreaterThan(40);
    expect(res.compatibility).toBe(res.entries.filter((e) => e.match === 'compatibility').length);
    expect(res.compatibility).toBeGreaterThan(40);
    for (const e of res.entries) if (!/serato/i.test(`${e.brand} ${e.model}`)) expect(e.match, e.id).toBe('compatibility');
    expect(searchLibrary(visible, 'rekordbox').length).toBeGreaterThan(20);
    // a name match comes before a compatibility match
    const tr = searchLibrary(visible, 'traktor');
    const firstCompat = tr.findIndex((e) => e.match === 'compatibility');
    const lastName = tr.map((e) => e.match).lastIndexOf(undefined);
    expect(lastName).toBeGreaterThanOrEqual(0);
    if (firstCompat >= 0) expect(lastName).toBeLessThan(firstCompat);
    // software is not a search word of the entry itself, and no entry carries it as a brand
    for (const e of visible) expect(e.brand, e.id).not.toMatch(/serato|rekordbox/i);
    expect(searchLibrary(visible, 'serato 4 channel').every((e) => e.channels === 4)).toBe(true);
  });
});

describe('round 7: loader (R4-17)', () => {
  it('a failed or an empty load is not cached: loadLibrary can be called again', async () => {
    let calls = 0;
    __setLibrarySource(() => { calls += 1; return Promise.reject(new Error('offline')); });
    await expect(loadLibrary()).rejects.toThrow('offline');
    await expect(loadLibrary()).rejects.toThrow('offline');
    expect(calls).toBe(2);
    __setLibrarySource(() => { calls += 1; return Promise.resolve({ default: [] }); });
    expect(await loadLibrary()).toEqual([]);
    expect(await loadLibrary()).toEqual([]);
    expect(calls).toBe(4);
    // then the real data arrives: the same call now answers, and from here on it is cached
    let good = 0;
    __setLibrarySource(() => { good += 1; return Promise.resolve({ default: records }); });
    expect((await loadLibrary()).length).toBe(visible.length);
    expect((await loadLibrary({ includeHidden: true })).length).toBe(369);
    expect(await loadLibrary()).toBe(await loadLibrary());
    expect(good).toBe(1);
    __setLibrarySource();
    expect((await loadLibrary()).length).toBe(visible.length);
  });
});

describe('round 7: likeness from data', () => {
  it('converted units carry traits of their own: rims, round screens, rainbow pads, panels, family colours', () => {
    const conv = records.filter((r) => !r.x.hl && !r.hd);
    const params = (r: LibraryRecord): Array<Record<string, unknown>> => [...r.x.dk, ...r.x.g].map((m) => m[1] as Record<string, unknown>);
    expect(conv.filter((r) => r.x.dk.some((m) => m[0] === 'jog' && m[1].rim)).length).toBeGreaterThan(20);
    expect(conv.filter((r) => r.x.dk.some((m) => m[0] === 'pads' && m[1].led === 'rainbow')).length).toBeGreaterThan(30);
    expect(conv.filter((r) => r.x.lk?.accent).length).toBeGreaterThan(200);
    expect(conv.filter((r) => params(r).some((q) => q.knobCap || q.knobColor || q.capColor)).length).toBeGreaterThan(100);
    // three panels: deck, mixer, deck, side by side, covering the faceplate, mirror-symmetric, never cutting a deck part
    const paneled = conv.filter((r) => r.x.ch.sections?.length);
    expect(paneled.length).toBeGreaterThan(40);
    for (const r of paneled) {
      const b = builds.get(r.i)!; const s = b.chassis.sections!;
      expect(s.map((q) => q.id), r.i).toEqual(['deck-left', 'mixer', 'deck-right']);
      expect(s[0].x, r.i).toBe(0);
      expect(s[0].w, r.i).toBeCloseTo(s[1].x, 1);
      expect(s[1].x + s[1].w, r.i).toBeCloseTo(s[2].x, 1);
      expect(s[2].x + s[2].w, r.i).toBeCloseTo(b.chassis.width, 1);
      expect(s[0].w, r.i).toBeCloseTo(s[2].w, 1);
      for (const m of resolveBuild(b).modules) {
        if (!m.placed.deck) continue;
        const cx = m.bounds.x + m.bounds.w / 2;
        expect(cx < s[1].x || cx > s[1].x + s[1].w, `${r.i} ${m.placed.type}`).toBe(true);
      }
    }
    // the units the user test could not tell apart no longer share one look
    const look = (id: string): string => { const b = builds.get(id)!; const j = b.modules.find((m) => m.type === 'jog'); const p = b.modules.find((m) => m.type === 'pads'); return JSON.stringify([b.chassis.width, b.chassis.depth, b.look.accent, j?.params.size, j?.params.diameter, j?.params.rim, j?.params.center, p?.params.grid, p?.params.led, b.modules.length]); };
    const ids = ['pioneer-dj-ddj-flx4', 'pioneer-dj-ddj-400', 'pioneer-dj-ddj-1000', 'pioneer-dj-ddj-flx10', 'native-instruments-traktor-kontrol-s4-mk3', 'denon-dj-prime-4-plus', 'pioneer-dj-xdj-rx3', 'pioneer-dj-opus-quad', 'pioneer-dj-xdj-xz', 'denon-dj-mcx8000', 'hercules-djcontrol-inpulse-500'];
    expect(new Set(ids.map(look)).size).toBe(ids.length);
  });
});
