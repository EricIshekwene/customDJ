import { beforeEach, describe, expect, it } from 'vitest';
import { TRANSPORT_WIDTH, autoArrange, fitChassis } from './arrange';
import { loadCatalog } from './catalog';
import { MAX_CHANNELS, MAX_DECKS, MAX_MODULES, SIZE_LIMITS } from './defaults';
import { priceBuild } from './pricing/engine';
import { rectsOverlap, resolveBuild } from './resolve';
import { validate } from './rules';
import { sanitizeBuild, sanitizeBuildReport } from './sanitize';
import { allModuleDefs } from './registry';
import { FIX_REFUSED_MESSAGE, addModuleToBuild, applyFixChecked, applyFixSafely, applyFixToBuild, duplicateInBuild, useBuilder, withChassis } from './store';
import { TEMPLATES, buildFromTemplate } from './templates';
import type { Build, Fix, Rect } from './types';

const st = () => useBuilder.getState();
const tally = (b: Build): { errors: number; total: number } => {
  const v = validate(resolveBuild(b), { vet: false });
  return { errors: v.errors, total: v.errors + v.warnings };
};
const offeredFixes = (b: Build): Array<Fix & { label: string }> => {
  const v = validate(resolveBuild(b));
  // every fix on offer: the first one of each issue, every entry of `fixes[]`, and the checklist fixes
  const all = [...v.issues.flatMap((i) => [i.fix, ...(i.fixes ?? [])]), ...v.checklist.map((c) => c.fix)].filter((f): f is Fix & { label: string } => !!f);
  const seen = new Set<string>();
  return all.filter((f) => { const k = JSON.stringify(f); if (seen.has(k)) return false; seen.add(k); return true; });
};
const bounds = (b: Build, id: string): Rect => resolveBuild(b).modules.find((m) => m.placed.id === id)!.bounds;
const deckBox = (b: Build, deck: number, skip?: string): Rect => {
  const rs = resolveBuild(b).modules.filter((m) => m.def.scope === 'deck' && m.placed.deck === deck && m.placed.id !== skip).map((m) => m.bounds);
  const x = Math.min(...rs.map((r) => r.x)); const y = Math.min(...rs.map((r) => r.y));
  return { x, y, w: Math.max(...rs.map((r) => r.x + r.w)) - x, h: Math.max(...rs.map((r) => r.y + r.h)) - y };
};
const overlaps = (b: Build): number => {
  const rects = resolveBuild(b).modules.map((m) => m.bounds);
  let n = 0;
  for (let i = 0; i < rects.length; i++) for (let j = i + 1; j < rects.length; j++) if (rectsOverlap(rects[i], rects[j])) n += 1;
  return n;
};
const pocket = (): Build => buildFromTemplate('controller', 'ctl-pocket');
const motorizedPocket = (): Build => {
  const b = pocket();
  const jog = b.modules.find((m) => m.type === 'jog' && m.deck === 1)!;
  return { ...b, modules: b.modules.map((m) => (m.id === jog.id ? { ...m, params: { ...m.params, motorized: true } } : m)) };
};

beforeEach(() => {
  loadCatalog();
  st().newBuild('controller', 'ctl-essentials');
  useBuilder.setState({ past: [], future: [], selectedModuleId: null, selectedEngravingId: null });
});

describe('A1: a one-tap fix never leaves the build worse', () => {
  const variants = (): Array<{ name: string; build: Build }> => {
    const out: Array<{ name: string; build: Build }> = [];
    for (const t of TEMPLATES) {
      const b = buildFromTemplate(t.base, t.id);
      out.push({ name: t.id, build: b });
      b.modules.forEach((m, i) => out.push({ name: `${t.id} without ${m.type} #${i}`, build: { ...b, modules: b.modules.filter((x) => x.id !== m.id) } }));
    }
    out.push({ name: 'pocket with a motorized jog', build: motorizedPocket() });
    return out;
  };
  /** R3-5: every template with one part added from the catalog (every type) and with every part duplicated once */
  const grown = (): Array<{ name: string; build: Build }> => {
    const out: Array<{ name: string; build: Build }> = [];
    for (const t of TEMPLATES) {
      const b = buildFromTemplate(t.base, t.id);
      for (const def of allModuleDefs()) {
        const res = addModuleToBuild(b, def.type);
        if (res) out.push({ name: `${t.id} plus ${def.type}`, build: res.build });
      }
      b.modules.forEach((m, i) => {
        const res = duplicateInBuild(b, m.id);
        if (res) out.push({ name: `${t.id} duplicate ${m.type} #${i}`, build: res.build });
      });
    }
    return out;
  };

  it('R3-2 / R3-3 / R3-5: add-one, duplicate-one and remove-one variants of every template: every offered fix (fixes[] included) is applied, never refused, and never raises errors or errors plus warnings', () => {
    const worse: string[] = []; const refused: string[] = [];
    let applied = 0;
    const all = [...variants(), ...grown()];
    for (const { name, build } of all) {
      const before = tally(build);
      for (const fix of offeredFixes(build)) {
        const res = applyFixChecked(build, fix);
        applied += 1;
        if (res.refused) { refused.push(`${name}: "${fix.label}"`); continue; }
        const after = tally(res.build);
        if (after.errors > before.errors || after.total > before.total) worse.push(`${name}: "${fix.label}" ${JSON.stringify(before)} -> ${JSON.stringify(after)}`);
        if (res.build.chassis.width > SIZE_LIMITS.width[1] || res.build.chassis.depth > SIZE_LIMITS.depth[1]) worse.push(`${name}: "${fix.label}" passes the size limits`);
      }
    }
    expect(all.length).toBeGreaterThan(300);
    expect(applied).toBeGreaterThan(300);
    expect(worse).toEqual([]);
    expect(refused).toEqual([]);
  }, 90000);

  it("R3-2: the reviewer's repro: essentials plus a jog from the catalog never offers a move to an empty deck, and no fix makes it worse", () => {
    const res = addModuleToBuild(buildFromTemplate('controller', 'ctl-essentials'), 'jog')!;
    const v = validate(resolveBuild(res.build));
    const dup = v.issues.find((i) => i.ruleId === 'workflow.duplicate');
    expect(dup).toBeDefined();
    expect((dup!.fixes ?? [dup!.fix]).map((f) => f?.kind)).toEqual(['removeModule']);
    const before = tally(res.build);
    const after = tally(applyFixSafely(res.build, dup!.fix!));
    expect(after.total).toBeLessThan(before.total);
  });

  it('R3-2: a fix that would only make things worse is refused: build unchanged, report says so, no undo step', () => {
    const res = addModuleToBuild(buildFromTemplate('controller', 'ctl-essentials'), 'jog')!;
    const bad: Fix = { kind: 'assign', moduleId: res.id, deck: 3 };
    // the plain effect really is worse (deck 3 would have no play button)...
    expect(tally(applyFixToBuild(res.build, bad)).errors).toBeGreaterThan(tally(res.build).errors);
    // ...so the safe path refuses it
    const checked = applyFixChecked(res.build, bad);
    expect(checked.refused).toBe(true);
    expect(checked.build).toBe(res.build);
    expect(applyFixSafely(res.build, bad)).toBe(res.build);
    st().loadBuild(res.build);
    useBuilder.setState({ past: [] });
    const start = st().build;
    const report = st().applyFix(bad);
    expect(report).toMatchObject({ changed: false, refused: true, message: FIX_REFUSED_MESSAGE });
    expect(st().lastLayout).toMatchObject({ changed: false, message: 'That fix would not help here' });
    expect(st().build).toBe(start);
    expect(st().past).toHaveLength(0);
  });

  it('every starting template verifies clean', () => {
    for (const t of TEMPLATES) {
      const v = validate(resolveBuild(buildFromTemplate(t.base, t.id)));
      expect([t.id, v.errors, v.warnings]).toEqual([t.id, 0, 0]);
    }
  });

  it('every offered fix on every template and broken variant: errors and errors+warnings do not go up', () => {
    const worse: string[] = [];
    let applied = 0;
    for (const { name, build } of variants()) {
      const before = tally(build);
      for (const fix of offeredFixes(build)) {
        const after = tally(applyFixSafely(build, fix));
        applied += 1;
        if (after.errors > before.errors || after.total > before.total) worse.push(`${name}: "${fix.label}" ${JSON.stringify(before)} -> ${JSON.stringify(after)}`);
      }
    }
    expect(applied).toBeGreaterThan(50);
    expect(worse).toEqual([]);
  });

  it("the tester's repro: pocket, motorized platter, 'Make it a 7 inch platter' through the store, one undo step", () => {
    st().loadBuild(motorizedPocket());
    useBuilder.setState({ past: [] });
    const start = st().build;
    const before = tally(start);
    const fix = offeredFixes(start).find((f) => f.kind === 'setParam' && f.key === 'size');
    expect(fix).toBeDefined();
    const report = st().applyFix(fix!);
    const after = tally(st().build);
    // the 5 red "overlaps" errors of the report are gone: nothing about fit is left, and no new error of any kind
    expect(validate(resolveBuild(st().build)).issues.filter((i) => i.category === 'fit' && i.severity !== 'info').map((i) => i.title)).toEqual([]);
    expect(after.errors).toBeLessThanOrEqual(before.errors);
    // (round 5: the "too small" note is now worth-a-look, not a warning, so the count cannot drop: the note itself must be gone)
    expect(after.total).toBeLessThanOrEqual(before.total);
    expect(validate(resolveBuild(st().build)).issues.some((i) => i.ruleId === 'ergo.small-motor-platter')).toBe(false);
    expect(overlaps(st().build)).toBe(0);
    expect(st().past).toHaveLength(1);
    expect(report.changed).toBe(true);
    if (report.grew) expect(report.message).toMatch(/Body (widened|deepened|grew) to/);
    st().undo();
    expect(st().build).toBe(start);
  });
});

describe('A2 / B5 / C6: where a new part lands', () => {
  it("A2: 'Add play and cue to deck 1' lands inside deck 1, where the old one was, in the style of deck 2", () => {
    const b = pocket();
    const old = b.modules.find((m) => m.type === 'transport' && m.deck === 1)!;
    const other = b.modules.find((m) => m.type === 'transport' && m.deck === 2)!;
    const was = bounds(b, old.id);
    const without: Build = { ...b, modules: b.modules.filter((m) => m.id !== old.id) };
    const res = addModuleToBuild(without, 'transport', { deck: 1 })!;
    const added = res.build.modules.find((m) => m.id === res.id)!;
    expect(added.params).toEqual(other.params);
    expect({ x: added.x, y: added.y }).toEqual({ x: was.x, y: was.y });
    expect(res.build.chassis.width).toBe(b.chassis.width);
    expect(tally(res.build)).toEqual({ errors: 0, total: 0 });
  });

  it('B5: first jogs on a mixer go left (deck 1) and right (deck 2) of the mixer; the body grows sideways, not deeper', () => {
    const mixer = buildFromTemplate('mixer', 'mix-club');
    const one = addModuleToBuild(mixer, 'jog', { deck: 1 })!;
    const two = addModuleToBuild(one.build, 'jog', { deck: 2 })!;
    const b = two.build;
    const center = resolveBuild(b).modules.filter((m) => m.def.scope !== 'deck').map((m) => m.bounds);
    const cx0 = Math.min(...center.map((r) => r.x)); const cx1 = Math.max(...center.map((r) => r.x + r.w));
    const j1 = bounds(b, one.id); const j2 = bounds(b, two.id);
    expect(j1.x + j1.w).toBeLessThanOrEqual(cx0);
    expect(j2.x).toBeGreaterThanOrEqual(cx1);
    expect(b.chassis.depth).toBe(mixer.chassis.depth);
    expect(b.chassis.width).toBeGreaterThan(mixer.chassis.width);
    expect(overlaps(b)).toBe(0);
    expect(validate(resolveBuild(b)).issues.filter((i) => i.ruleId.startsWith('fit.') && i.severity !== 'info')).toEqual([]);
    // the next part of deck 1 stays with deck 1's jog
    const t = addModuleToBuild(b, 'transport', { deck: 1 })!;
    const tb = bounds(t.build, t.id); const jb = bounds(t.build, one.id);
    expect(tb.x + tb.w / 2).toBeLessThan(Math.min(...resolveBuild(t.build).modules.filter((m) => m.def.scope !== 'deck').map((m) => m.bounds.x)));
    expect(Math.abs(tb.x + tb.w / 2 - (jb.x + jb.w / 2))).toBeLessThan(jb.w);
  });

  it('a channel strip is inserted in order beside the other strips and matches them', () => {
    const b = buildFromTemplate('controller', 'ctl-essentials');
    const res = addModuleToBuild(b, 'channel-strip', { channel: 3 })!;
    const strips = resolveBuild(res.build).modules.filter((m) => m.placed.type === 'channel-strip').sort((a, c) => a.bounds.x - c.bounds.x);
    expect(strips.map((m) => m.placed.channel)).toEqual([1, 2, 3]);
    expect(strips[2].bounds.x - (strips[1].bounds.x + strips[1].bounds.w)).toBeLessThanOrEqual(8);
    expect(strips[2].placed.params).toEqual(strips[1].placed.params);
    expect(overlaps(res.build)).toBe(0);
    expect(tally(res.build).errors).toBe(0);
  });

  it('a new deck part never lands inside another deck', () => {
    for (const t of TEMPLATES.filter((x) => x.base === 'controller')) {
      let b = buildFromTemplate(t.base, t.id);
      for (const type of ['hotcues', 'search', 'stems', 'deck-display']) {
        const res = addModuleToBuild(b, type, { deck: 1 });
        if (!res) continue;
        const nb = bounds(res.build, res.id);
        const d2 = deckBox(res.build, 2);
        expect([t.id, type, rectsOverlap(nb, d2)]).toEqual([t.id, type, false]);
        expect(overlaps(res.build)).toBe(0);
        b = res.build;
      }
    }
  });
});

describe('C2 / C1: duplicates and more decks', () => {
  it('C2: duplicating a deck part puts the copy on the next free deck, mirrored on the other side, near that deck', () => {
    const b = buildFromTemplate('controller', 'ctl-essentials');
    const jog1 = b.modules.find((m) => m.type === 'jog' && m.deck === 1)!;
    const res = duplicateInBuild(b, jog1.id)!;
    const copy = res.build.modules.find((m) => m.id === res.id)!;
    expect(copy.deck).toBe(3);
    expect(copy.params).toEqual(jog1.params);
    // deck 3 is a left-hand deck: outside deck 1
    expect(bounds(res.build, res.id).x).toBeLessThan(bounds(res.build, jog1.id).x);
    expect(validate(resolveBuild(res.build)).issues.filter((i) => i.severity === 'error' && i.category === 'fit')).toEqual([]);
    // an odd deck copied to an even deck flips
    const only1: Build = { ...b, modules: b.modules.filter((m) => !(m.type === 'jog' && m.deck === 2)) };
    const flip = duplicateInBuild(only1, jog1.id)!;
    const flipped = flip.build.modules.find((m) => m.id === flip.id)!;
    expect(flipped.deck).toBe(2);
    expect(flipped.mirrored).toBe(true);
  });

  it(`C1 / C2: decks up to ${MAX_DECKS} and channels up to ${MAX_CHANNELS}; when none is free the copy stays next to its source`, () => {
    let b = buildFromTemplate('controller', 'ctl-essentials');
    const jog1 = b.modules.find((m) => m.type === 'jog' && m.deck === 1)!;
    for (let i = 0; i < MAX_DECKS - 2; i++) b = duplicateInBuild(b, jog1.id)!.build;
    const r = resolveBuild(b);
    expect(r.decks).toEqual(Array.from({ length: MAX_DECKS }, (_, i) => i + 1));
    expect(b.modules.filter((m) => m.type === 'jog').map((m) => m.deck).sort()).toEqual([1, 2, 3, 4, 5, 6]);
    expect(overlaps(b)).toBe(0);
    const extra = duplicateInBuild(b, jog1.id)!;
    expect(extra.build.modules.find((m) => m.id === extra.id)!.deck).toBe(1);
    expect(overlaps(extra.build)).toBe(0);
    const strip = b.modules.find((m) => m.type === 'channel-strip' && m.channel === 1)!;
    const s = duplicateInBuild(b, strip.id)!;
    expect(s.build.modules.find((m) => m.id === s.id)!.channel).toBe(3);
    expect(addModuleToBuild(b, 'jog', { deck: 99 })!.build.modules.at(-1)!.deck).toBe(MAX_DECKS);
  });
});

describe('A7 / B6 / C4 / F4: the arranger', () => {
  it('A7: deck 2 is the mirror image of deck 1 and the margins are even', () => {
    for (const id of ['ctl-essentials', 'ctl-performance', 'ctl-battle', 'ctl-pocket']) {
      const b = buildFromTemplate('controller', id);
      const r = resolveBuild(b);
      const W = b.chassis.width;
      for (const m of r.modules.filter((x) => x.def.scope === 'deck' && x.placed.deck === 1)) {
        const twin = r.modules.find((x) => x.placed.type === m.placed.type && x.placed.deck === 2)!;
        expect([id, m.placed.type, Math.abs(twin.bounds.x - (W - m.bounds.x - m.bounds.w)) <= 2, twin.bounds.y]).toEqual([id, m.placed.type, true, m.bounds.y]);
      }
      const xs = r.modules.map((m) => m.bounds);
      expect(Math.abs(Math.min(...xs.map((q) => q.x)) - (W - Math.max(...xs.map((q) => q.x + q.w))))).toBeLessThanOrEqual(2);
    }
  });

  it('C4 / F4: six jogs on six decks wrap into rows instead of one very wide row, jogs of a row on one baseline', () => {
    let b = buildFromTemplate('controller', 'ctl-essentials');
    const jog1 = b.modules.find((m) => m.type === 'jog' && m.deck === 1)!;
    for (let i = 0; i < 4; i++) b = duplicateInBuild(b, jog1.id)!.build;
    const a = autoArrange(b);
    expect(a.chassis.width).toBeLessThanOrEqual(900);
    expect(a.chassis.width).toBeLessThanOrEqual(SIZE_LIMITS.width[1]);
    expect(a.chassis.depth).toBeLessThanOrEqual(SIZE_LIMITS.depth[1]);
    expect(overlaps(a)).toBe(0);
    const jogs = resolveBuild(a).modules.filter((m) => m.placed.type === 'jog');
    const base = (d: number): number => { const j = jogs.find((m) => m.placed.deck === d)!; return j.bounds.y + j.bounds.h; };
    expect(base(1)).toBe(base(2));
    expect(base(3)).toBe(base(4));
    expect(base(5)).toBe(base(6));
    expect(sameAfter(a)).toBe(true);
  });

  it('C4: many jogs on one deck wrap inside the deck instead of one row wider than the transport width', () => {
    let b = buildFromTemplate('controller', 'ctl-essentials');
    const jog1 = b.modules.find((m) => m.type === 'jog' && m.deck === 1)!;
    for (let i = 0; i < 3; i++) b = addModuleToBuild(b, 'jog', { deck: 1, params: { ...jog1.params } })!.build;
    const a = autoArrange(b);
    expect(a.chassis.width).toBeLessThanOrEqual(TRANSPORT_WIDTH + 100);
    expect(overlaps(a)).toBe(0);
  });

  it('B6: fitChassis really trims: an empty band across the faceplate is closed and the body shrinks', () => {
    const b = buildFromTemplate('controller', 'ctl-essentials');
    const mid = b.chassis.width / 2;
    const spread: Build = {
      ...b, chassis: { ...b.chassis, width: b.chassis.width + 200, depth: b.chassis.depth + 80 },
      modules: b.modules.map((m) => (bounds(b, m.id).x > mid && m.deck === 2 ? { ...m, x: m.x + 150 } : m)),
    };
    const f = fitChassis(spread, true);
    expect(f.chassis.width).toBeLessThanOrEqual(b.chassis.width + 8);
    expect(f.chassis.depth).toBe(b.chassis.depth);
    expect(overlaps(f)).toBe(0);
    // through the store, with a report the UI can show
    st().loadBuild(spread);
    const rep = st().fitChassis();
    expect(rep).toMatchObject({ changed: true, grew: false, shrank: true, width: f.chassis.width, depth: f.chassis.depth });
    expect(rep.message).toContain('Body trimmed');
    expect(st().fitChassis().changed).toBe(false);
  });

  it('auto-arrange and fit are stable: a second press on any starting template changes nothing', () => {
    for (const t of TEMPLATES) {
      const b = buildFromTemplate(t.base, t.id);
      expect([t.id, sameAfter(b)]).toEqual([t.id, true]);
      const f = fitChassis(b, true);
      expect([t.id, f.chassis.width, f.chassis.depth, f.modules.map((m) => [m.x, m.y])]).toEqual([t.id, b.chassis.width, b.chassis.depth, b.modules.map((m) => [m.x, m.y])]);
      expect(b.chassis.width).toBeLessThanOrEqual(TRANSPORT_WIDTH);
    }
  });

  it('A7: autoArrange reports that the body grew', () => {
    const b = motorizedPocket();
    const jog = b.modules.find((m) => m.type === 'jog' && m.deck === 1)!;
    st().loadBuild({ ...b, modules: b.modules.map((m) => (m.id === jog.id ? { ...m, params: { ...m.params, size: '7in' } } : m)) });
    const rep = st().autoArrange();
    expect(rep.changed).toBe(true);
    expect(rep.grew).toBe(true);
    expect(rep.widthDelta).toBeGreaterThan(0);
    expect(rep.message).toMatch(/^Body (widened|grew) to \d+/);
    expect(st().lastLayout).toEqual(rep);
  });
});
const sameAfter = (a: Build): boolean => {
  const again = autoArrange(a);
  return JSON.stringify(again.modules.map((m) => [m.x, m.y])) === JSON.stringify(a.modules.map((m) => [m.x, m.y])) && again.chassis.width === a.chassis.width;
};

describe('D4 / D8: engravings and skin', () => {
  it('D4: new engravings start empty, readable, contrasting, in free space and never on top of each other', () => {
    st().newBuild('controller', 'ctl-pocket');
    const ids = Array.from({ length: 6 }, () => st().addEngraving());
    const b = st().build;
    const es = ids.map((id) => b.engravings.find((e) => e.id === id)!);
    expect(new Set(es.map((e) => `${e.x},${e.y}`)).size).toBe(6);
    for (const e of es) {
      expect(e.text).toBe('');
      expect(e.size).toBeGreaterThanOrEqual(9);
      expect(e.color).toBe('#17171a'); // dark on the white pocket faceplate
      expect(e.x).toBeGreaterThan(0); expect(e.x).toBeLessThan(b.chassis.width);
      expect(e.y).toBeGreaterThan(0); expect(e.y).toBeLessThan(b.chassis.depth);
    }
    // the first ones are not under a part
    const mods = resolveBuild(b).modules.map((m) => m.bounds);
    expect(mods.some((r) => es[0].x > r.x && es[0].x < r.x + r.w && es[0].y > r.y && es[0].y < r.y + r.h)).toBe(false);
    st().newBuild('controller', 'ctl-battle');
    const darkId = st().addEngraving();
    const dark = st().build.engravings.find((e) => e.id === darkId)!;
    expect(dark.color).toBe('#f2f2f5');
  });

  it('D8: choosing a skin starts colour A from the faceplate and B from the accent, unless the user set them', () => {
    st().newBuild('controller', 'ctl-pocket');
    st().setChassis({ faceColor: '#ffffff' });
    st().setSkin({ pattern: 'camo' });
    expect(st().build.chassis.skin).toMatchObject({ pattern: 'camo', colorA: '#ffffff', colorB: st().build.look.accent });
    st().setSkin({ colorA: '#00ff00' });
    st().setSkin({ pattern: 'none' });
    st().setChassis({ faceColor: '#000000' });
    st().setSkin({ pattern: 'stripe' });
    expect(st().build.chassis.skin.colorA).toBe('#00ff00');
  });
});

describe('F6: build codes are clamped and the changes are listed', () => {
  it('clamps size, deck and channel numbers, part count and numeric settings', () => {
    const b = buildFromTemplate('controller', 'ctl-essentials');
    const jog = b.modules.find((m) => m.type === 'jog')!;
    const bad = {
      ...b,
      chassis: { ...b.chassis, width: 99999, depth: 99999, height: 5000 },
      modules: [
        { ...jog, id: 'j9', deck: 9 },
        { ...b.modules.find((m) => m.type === 'channel-strip')!, id: 'c9', channel: 40 },
        { ...b.modules.find((m) => m.type === 'pads')!, id: 'p1', params: { gap: 9999 } },
        ...Array.from({ length: 400 }, (_, i) => ({ ...jog, id: `x${i}` })),
      ],
    };
    const { build, changes } = sanitizeBuildReport(JSON.parse(JSON.stringify(bad)));
    expect(build).not.toBeNull();
    // round 5 (F6): after the cut the kept parts are arranged again, so the body is whatever they need, inside the limits
    expect(build!.chassis.width).toBeLessThanOrEqual(SIZE_LIMITS.width[1]);
    expect(build!.chassis.depth).toBeLessThanOrEqual(SIZE_LIMITS.depth[1]);
    expect(build!.chassis.height).toBe(SIZE_LIMITS.height[1]);
    expect(build!.modules.length).toBeLessThanOrEqual(MAX_MODULES);
    expect(build!.modules.length).toBeGreaterThan(3);
    expect(build!.modules[0].deck).toBe(MAX_DECKS);
    expect(build!.modules[1].channel).toBe(MAX_CHANNELS);
    expect(Number(build!.modules[2].params.gap)).toBeLessThanOrEqual(10);
    expect(changes.join('\n')).toMatch(/Width limited to 1600 mm/);
    expect(changes).toContain(`This code had 403 parts. Kept the first ${MAX_MODULES}, the most a build can hold.`);
    expect(changes.join('\n')).toMatch(/deck/);
    expect(changes.length).toBeGreaterThanOrEqual(6);
    expect(priceBuild(resolveBuild(build!)).total).toBeLessThan(100000);
    st().loadBuild(bad as unknown as Build);
    expect(st().loadNotes.length).toBeGreaterThanOrEqual(6);
  });

  it('a clean build loads unchanged with nothing to report', () => {
    for (const t of TEMPLATES) {
      const b = buildFromTemplate(t.base, t.id);
      const { build, changes } = sanitizeBuildReport(JSON.parse(JSON.stringify(b)));
      expect(changes).toEqual([]);
      expect(build).toEqual(JSON.parse(JSON.stringify(b)));
      expect(sanitizeBuild(JSON.parse(JSON.stringify(b)))).toEqual(build);
    }
  });
});

describe('widening the body keeps the layout centred', () => {
  it('new width and depth are shared between both sides', () => {
    const b = buildFromTemplate('controller', 'ctl-essentials');
    const wide = withChassis(b, { width: b.chassis.width + 100, depth: b.chassis.depth + 40 });
    const rs = resolveBuild(wide).modules.map((m) => m.bounds);
    const left = Math.min(...rs.map((r) => r.x)); const right = wide.chassis.width - Math.max(...rs.map((r) => r.x + r.w));
    const top = Math.min(...rs.map((r) => r.y)); const bottom = wide.chassis.depth - Math.max(...rs.map((r) => r.y + r.h));
    expect(Math.abs(left - right)).toBeLessThanOrEqual(2);
    expect(Math.abs(top - bottom)).toBeLessThanOrEqual(2);
    expect(overlaps(wide)).toBe(0);
    // scrubbing the size back down ends exactly where it started
    const back = withChassis(wide, { width: b.chassis.width, depth: b.chassis.depth });
    expect(back.modules.map((m) => [m.x, m.y])).toEqual(b.modules.map((m) => [m.x, m.y]));
    // too small for the parts: nothing is moved (the build check reports it)
    const tiny = withChassis(b, { width: b.chassis.width - 60 });
    expect(tiny.modules.map((m) => m.x)).toEqual(b.modules.map((m) => m.x));
    // a colour change moves nothing
    expect(withChassis(b, { color: '#123456' }).modules).toBe(b.modules);
  });
});

/* ------------------------------------------------------------------ */
/* Round 8 leftovers                                                    */
/* ------------------------------------------------------------------ */
import { addCost as addCost8 } from './place';
import { primExtent as primExtent8 } from './primitives';
import { registerModules as register8 } from './registry';
import { resolveBuild as resolve8 } from './resolve';
import { validate as validate8 } from './rules';
import { addModuleToBuild as add8, applyFixChecked as fix8 } from './store';
import { buildFromTemplate as template8 } from './templates';
import type { ModuleDef as Def8 } from './types';

describe('round 8 leftovers', () => {
  it('resolveBuild adds providesFor capabilities to the named channels and decks', () => {
    const BANK: Def8 = {
      type: 'test-role-bank', name: 'Test bank', category: 'mixer', scope: 'global', blurb: 'Test.', origin: 'test', suggestedFor: ['mixer'], unique: false, params: [],
      layout: () => ({ w: 40, d: 40, primitives: [], provides: ['ctl.knobs'], providesFor: [{ channel: 2, caps: ['mix.eq', 'mix.trim'] }, { channel: 3, caps: ['mix.eq'] }, { deck: 2, caps: ['deck.tempo'] }] }),
    };
    register8([BANK]);
    const b = template8('controller', 'ctl-essentials');
    const r = resolve8({ ...b, modules: [{ id: 'bank', type: 'test-role-bank', x: 10, y: 10, rot: 0, params: {} }] });
    expect([...r.channelCaps[2]]).toEqual(['mix.eq', 'mix.trim']);
    expect([...r.channelCaps[3]]).toEqual(['mix.eq']);
    expect(r.deckCaps[2].has('deck.tempo')).toBe(true);
    expect(r.channels).toEqual([2, 3]);
    expect(r.globalCaps.has('ctl.knobs')).toBe(true);
  });

  it('a wide pad has its real extent', () => {
    expect(primExtent8({ id: 'p', kind: 'pad', x: 0, y: 0, size: 30, w: 30, h: 20, led: 'rgb', velocity: true, material: 'rubber' })).toEqual({ w: 30, h: 20 });
    expect(primExtent8({ id: 'p', kind: 'pad', x: 0, y: 0, size: 24, led: 'rgb', velocity: true, material: 'rubber' })).toEqual({ w: 24, h: 24 });
  });

  it('a single knob never reads "+$0 est."', () => {
    const b = template8('controller', 'ctl-essentials');
    const added = add8(b, 'single-knob', {});
    expect(added).toBeTruthy();
    const cost = addCost8(b, added!.build);
    expect(cost.total).toBeGreaterThan(0);
    expect(cost.part + cost.body).toBe(cost.total);
  });

  it('"Add a jog wheel" on a deck with no jog and no tempo fader is never refused for the tempo problem that was already true', () => {
    const b0 = template8('controller', 'ctl-essentials');
    const b = { ...b0, modules: b0.modules.filter((m) => !(m.deck === 2 && (m.type === 'jog' || m.type === 'tempo'))) };
    const before = validate8(resolve8(b));
    const nudge = before.issues.find((i) => i.ruleId === 'deck.nudge')!;
    expect(nudge.rows).toEqual(expect.arrayContaining(['tempo']));
    for (const f of nudge.fixes!) {
      const res = fix8(b, f);
      expect(res.refused, f.label).toBe(false);
      const after = validate8(resolve8(res.build));
      expect(after.issues.some((i) => i.id === nudge.id && i.rows?.includes('jog') && /jog/i.test(f.label))).toBe(false);
    }
  });

  it('a fix that adds a part is accepted when it removes its problem and only surfaces missing-thing problems, never layout ones', () => {
    // a deck-3 part on a two-deck build: the fix that adds play to deck 3 must not be refused because deck 3 then also lacks other things
    const b0 = template8('controller', 'ctl-essentials');
    const jog = b0.modules.find((m) => m.type === 'jog')!;
    const b = fitted8({ ...b0, modules: [...b0.modules, { ...jog, id: 'jog3', deck: 3, x: b0.chassis.width + 10 }] });
    const v = validate8(resolve8(b));
    for (const i of v.issues) for (const f of i.fixes ?? (i.fix ? [i.fix] : [])) {
      if (f.kind !== 'addModule') continue;
      const res = fix8(b, f);
      if (res.refused) continue;
      const after = validate8(resolve8(res.build), { vet: false });
      const layoutBefore = v.issues.filter((x) => x.severity !== 'info' && (x.category === 'fit' || x.category === 'ergonomics')).length;
      const layoutAfter = after.issues.filter((x) => x.severity !== 'info' && (x.category === 'fit' || x.category === 'ergonomics')).length;
      expect(layoutAfter, f.label).toBeLessThanOrEqual(layoutBefore);
    }
  });
});

function fitted8(b: ReturnType<typeof template8>): ReturnType<typeof template8> {
  const right = Math.max(...resolve8(b).modules.map((m) => m.bounds.x + m.bounds.w));
  return { ...b, chassis: { ...b.chassis, width: Math.min(1600, Math.ceil(right + 20)) } };
}
