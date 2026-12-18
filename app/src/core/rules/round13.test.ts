/**
 * Round 13 (FIX13-RULES): limits are counted as limits, an add-on's pads ask for no play button, sockets fit in rows of
 * their own heights, a wheel face's lift counts its plinth, motorized platters and magnetic line faders are priced from
 * real numbers (knowledge/07 §3.3, §3.5), a strip that nudges and a tempo encoder.
 */
import { beforeAll, describe, expect, it } from 'vitest';
import '../catalog';
import { JOG_BASE, jogTopHeight, packSocketRows, surfaceInfo, wallSize } from '../defaults';
import { buildFromLibrary } from '../library';
import { COST } from '../pricing/costTable';
import { priceBuild, pricePrimitive } from '../pricing/engine';
import { getModuleDef } from '../registry';
import { resolveBuild } from '../resolve';
import { SOCKET_GAP, SOCKET_SIZE, deriveConnectors, socketsFit } from '../system';
import { buildFromTemplate } from '../templates';
import type { Build, FaderPrim, Params } from '../types';
import { checkWords, validate } from './index';

const lay = (type: string, over: Params = {}) => {
  const def = getModuleDef(type)!;
  return def.layout({ ...Object.fromEntries(def.params.map((p) => [p.key, p.default])), ...over }, { base: 'controller', deck: 1 });
};
const REAL = { id: 'some-unit', brand: 'Brand', model: 'Model', approximate: true };

describe('limits are counted as limits, not suggestions', () => {
  it('a real unit with no jog or tempo fader: the summary counts its limits, the suggestions are the other info items', () => {
    const b = buildFromTemplate('controller', 'ctl-essentials');
    const v = validate(resolveBuild({ ...b, modules: b.modules.filter((m) => m.type !== 'jog' && m.type !== 'tempo'), inspiredBy: REAL }));
    const info = v.issues.filter((i) => i.severity === 'info');
    const limited = info.filter((i) => i.limit);
    expect(limited.length).toBeGreaterThan(0);
    expect(v.limitCount).toBe(limited.length);
    expect(v.suggestions).toBe(info.length - limited.length);
    expect(v.headline).toBe('Playable, with limits');
    expect(v.summary).toContain(`${v.limitCount} limit${v.limitCount === 1 ? '' : 's'}`);
    // the status never calls a limit a suggestion
    expect(v.status).toBe(v.suggestions ? `With limits, ${v.suggestions} suggestion${v.suggestions === 1 ? '' : 's'}` : 'With limits');
    // checkWords (pill, sheet, Review) reads the same counts
    expect(checkWords(v).counts).toBe(v.summary.replace(/^Playable, with limits · /, ''));
    expect(checkWords({ errors: 0, warnings: 0, suggestions: 1, tone: 'limits', limitCount: 2 }).counts).toBe('2 limits · 1 suggestion');
  });

  it('the units LIB12 named read their limits as limits (Kontrol S8, Mixtour, DN-HC4500 styles)', async () => {
    for (const id of ['native-instruments-traktor-kontrol-s8', 'reloop-mixtour', 'denon-dj-dn-hc4500']) {
      const v = validate(resolveBuild(await buildFromLibrary(id)));
      if (v.headline !== 'Playable, with limits') continue;
      expect(v.limitCount, id).toBeGreaterThan(0);
      expect(v.summary, id).toContain(`${v.limitCount} limit`);
      expect(v.suggestions, id).toBe(v.issues.filter((i) => i.severity === 'info' && !i.limit).length);
    }
  }, 60_000);
});

describe('deck.play on an add-on', () => {
  it('the DDJ-XP2 style (pads for software decks) is not asked for a play button', async () => {
    const b = await buildFromLibrary('pioneer-dj-ddj-xp2');
    const v = validate(resolveBuild(b));
    expect(v.issues.filter((i) => i.ruleId === 'deck.play')).toEqual([]);
    expect(v.limits.filter((l) => /started/.test(l))).toEqual([]);
  }, 60_000);
});

describe('fit.sockets: rows as tall as their own sockets', () => {
  it('packSocketRows: tall sockets in one row, short ones stacked in the other', () => {
    const xlr = { w: 56, h: 31 }; const rca = { w: 28, h: 12 };
    const list = [xlr, { w: 28, h: 31 }, ...Array.from({ length: 8 }, () => rca)];
    // one row is 56 + 28 + 8 x 28 + 9 gaps = 362 mm: too long for 316 mm
    expect(packSocketRows(list, { width: 316, height: 64 }, 6)).toMatchObject({ rows: 2, fits: true });
    // the old test (two rows only when two of the TALLEST fit: 2 x 31 + 6 = 68 mm) would have said one row
    expect(packSocketRows(list, { width: 316, height: 64 }, 6).width).toBeLessThanOrEqual(316);
    // a wall too low for any second row stays one row, and does not fit
    expect(packSocketRows(list, { width: 316, height: 40 }, 6)).toMatchObject({ rows: 1, fits: false });
    expect(packSocketRows([], { width: 10, height: 10 }, 6)).toEqual({ rows: 0, width: 0, fits: true });
  });

  it('the Xone:92 style has no socket problem; a body too narrow even for two rows still has one', async () => {
    const b = await buildFromLibrary('allen-heath-xone-92');
    expect(socketsFit(b).rear.widthFits).toBe(true); // round 14: socketsFit packs as packSocketRows does (two rows)
    expect(socketsFit(b).rear.rows).toBe(2);
    const v = validate(resolveBuild(b));
    expect(v.issues.filter((i) => i.ruleId === 'fit.sockets')).toEqual([]);
    const sizes = deriveConnectors(b.system, b.base).filter((c) => c.face === 'rear').map((c) => SOCKET_SIZE[c.connector]);
    expect(packSocketRows(sizes, wallSize(b.chassis, 'rear'), SOCKET_GAP).fits).toBe(true);
    const narrow: Build = { ...b, chassis: { ...b.chassis, width: 200 } };
    const n = validate(resolveBuild(narrow)).issues.find((i) => i.ruleId === 'fit.sockets');
    expect(n?.title).toBe('The sockets do not fit along the back of a 200 mm wide body');
    expect(n?.detail).toMatch(/in two rows/);
  }, 60_000);
});

describe('surfaceInfo: a wheel face stands on its plinth', () => {
  it('lift = the wheel height + the 1.2 mm base; a motorized platter at least 22 mm tall', () => {
    expect(JOG_BASE).toBe(1.2);
    expect(jogTopHeight({ height: 18 })).toBe(19.2);
    expect(jogTopHeight({ height: 12, motorized: true })).toBe(23.2);
    const b = buildFromTemplate('controller', 'ctl-essentials');
    const jog = b.modules.find((m) => m.type === 'jog')!;
    const height = Number(jog.params.height ?? getModuleDef('jog')!.params.find((p) => p.key === 'height')!.default);
    const info = surfaceInfo(b, { part: jog.id })!;
    expect(info.lift).toBe(Math.round((height + 1.2) * 100) / 100);
  });
});

describe('prices from real numbers (knowledge/07 §3.3, §3.5)', () => {
  const fader = (over: Partial<FaderPrim>): FaderPrim => ({ id: 'f', kind: 'fader', x: 0, y: 0, travel: 45, orientation: 'vertical', cap: 'line', tech: 'magnetic', ...over } as FaderPrim);
  it('a magnetic line fader is $15 to $20 in parts; a magnetic crossfader keeps its price', () => {
    const line = pricePrimitive(fader({})) - COST.fader.cap.line;
    expect(line).toBeGreaterThanOrEqual(15);
    expect(line).toBeLessThanOrEqual(20);
    expect(pricePrimitive(fader({ travel: 60 })) - COST.fader.cap.line).toBeLessThanOrEqual(20);
    expect(pricePrimitive(fader({ cap: 'cross', orientation: 'horizontal', role: 'xfader' })) - COST.fader.cap.cross).toBeCloseTo(58.1, 2);
  });
  it('a motorized platter adds $80 a deck in parts', () => {
    expect(COST.jog.motorized).toBe(80);
    const r = resolveBuild(buildFromTemplate('controller', 'ctl-battle'));
    const jog = r.primitives.find((p) => p.prim.kind === 'jog' && p.prim.motorized)!.prim;
    expect(pricePrimitive(jog) - pricePrimitive({ ...jog, motorized: false } as typeof jog)).toBeCloseTo(80, 5);
  });
  it('the Performer style no longer costs $800 more than the Rane Four style', async () => {
    const perf = priceBuild(resolveBuild(await buildFromLibrary('rane-performer'))).total;
    const four = priceBuild(resolveBuild(await buildFromLibrary('rane-four'))).total;
    expect(perf).toBeLessThan(3000); // was $3,430
    expect(perf / four).toBeLessThan(1.15); // was 1.31; the real units are about $2,200 and $1,800
  }, 60_000);
});

describe('catalog: a strip that nudges, a tempo encoder', () => {
  beforeAll(() => { expect(getModuleDef('search')).toBeTruthy(); });
  it('the needle strip can nudge: it bends the pitch, so the deck can be pulled into time', () => {
    expect(lay('search', { strip: 'medium' }).provides).not.toContain('deck.pitchBend');
    const l = lay('search', { strip: 'custom', stripMm: 150, stripNudge: true });
    expect(l.provides).toContain('deck.pitchBend');
    expect(l.primitives.find((p) => p.kind === 'touchstrip')).toMatchObject({ legend: 'NUDGE · SEARCH' });
    expect(lay('search', { strip: 'none', stripNudge: true }).provides).not.toContain('deck.pitchBend');
  });
  it('the tempo encoder is a tempo control on a small footprint', () => {
    const fad = lay('tempo');
    const enc = lay('tempo', { control: 'encoder' });
    expect(enc.provides).toContain('deck.tempo');
    expect(enc.primitives.find((p) => p.role === 'tempo')).toMatchObject({ kind: 'encoder', push: true });
    expect(enc.primitives.some((p) => p.kind === 'fader')).toBe(false);
    expect(enc.w * enc.d).toBeLessThan(fad.w * fad.d);
  });
  it('a jogless deck with a nudging strip and a tempo encoder has no jog or tempo limit (S8 and Twitch styles)', () => {
    const b = buildFromTemplate('controller', 'ctl-essentials');
    const set = (bb: Build, type: string, params: Params): Build => ({ ...bb, modules: bb.modules.map((m) => (m.type === type ? { ...m, params: { ...m.params, ...params } } : m)) });
    let s8: Build = { ...b, modules: b.modules.filter((m) => m.type !== 'jog'), inspiredBy: REAL };
    s8 = set(s8, 'tempo', { control: 'encoder' });
    const decks = [...new Set(s8.modules.filter((m) => m.type === 'transport').map((m) => m.deck ?? 1))];
    s8 = { ...s8, modules: [...s8.modules, ...decks.map((d) => ({ id: `nav-${d}`, type: 'search', deck: d, x: 0, y: 0, rot: 0 as const, params: { strip: 'medium', stripNudge: true } }))] };
    const v = validate(resolveBuild(s8));
    expect(v.issues.filter((i) => i.ruleId === 'deck.nudge' || i.ruleId === 'deck.tempo').map((i) => i.title)).toEqual([]);
    // without the nudge the jog is named as missing again
    const plain = validate(resolveBuild(set(s8, 'search', { stripNudge: false })));
    expect(plain.issues.some((i) => i.ruleId === 'deck.nudge')).toBe(true);
  });
});
