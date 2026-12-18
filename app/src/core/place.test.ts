/** Round 5: where added parts land (N8), fixes that add parts (N11), drops (N10), what an add costs (N9), cut build codes (F6). */
import { beforeEach, describe, expect, it } from 'vitest';
import { overLimits, tryArrange } from './arrange';
import { loadCatalog } from './catalog';
import { MAX_MODULES, SIZE_LIMITS } from './defaults';
import { addCostNote, dropLanding, layoutScore } from './place';
import { priceBuild } from './pricing/engine';
import { addedPrice } from './pricing/partPrice';
import { allModuleDefs } from './registry';
import { rectsOverlap, resolveBuild } from './resolve';
import { validate } from './rules';
import { sanitizeBuild, sanitizeBuildReport } from './sanitize';
import { addBundleToBuild, addModuleToBuild, applyFixChecked, estimateAdd, planAdd, useBuilder } from './store';
import { TEMPLATES, buildFromTemplate } from './templates';
import type { Build, Fix, Rect } from './types';

loadCatalog();
const st = () => useBuilder.getState();
const total = (b: Build): number => priceBuild(resolveBuild(b)).total;
const bounds = (b: Build, id: string): Rect => resolveBuild(b).modules.find((m) => m.placed.id === id)!.bounds;
const overlaps = (b: Build): number => {
  const rects = resolveBuild(b).modules.map((m) => m.bounds);
  let n = 0;
  for (let i = 0; i < rects.length; i++) for (let j = i + 1; j < rects.length; j++) if (rectsOverlap(rects[i], rects[j])) n += 1;
  return n;
};
const offBody = (b: Build): number => resolveBuild(b).modules.filter((m) => m.bounds.x < 0 || m.bounds.y < 0 || m.bounds.x + m.bounds.w > b.chassis.width || m.bounds.y + m.bounds.h > b.chassis.depth).length;
const area = (b: Build): number => b.chassis.width * b.chassis.depth;
const tally = (b: Build): { errors: number; total: number } => {
  const v = validate(resolveBuild(b), { vet: false });
  return { errors: v.errors, total: v.errors + v.warnings };
};
const rng = (seed: number) => () => {
  seed |= 0; seed = (seed + 0x6d2b79f5) | 0;
  let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
  t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
  return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
};
/** the catalog's full-deck bundles (ui/CatalogSheet) */
const CLUB_DECK = [{ type: 'jog', params: { size: 'club' } }, { type: 'transport' }, { type: 'tempo' }, { type: 'hotcues' }, { type: 'loop' }, { type: 'deck-display' }];
const CONTROLLER_DECK = [{ type: 'jog' }, { type: 'transport' }, { type: 'tempo' }, { type: 'pads' }, { type: 'loop' }];
/** the way the catalog adds a bundle today: one addModule per part */
const tapBundle = (parts: Array<{ type: string; params?: Record<string, string> }>, deck: number): string[] => {
  const said: string[] = [];
  for (const p of parts) {
    const has = st().build.modules.some((m) => m.type === p.type && (m.deck ?? 1) === deck);
    if (!has && st().addModule(p.type, { deck, params: p.params, select: false })) said.push(st().lastLayout?.message ?? '');
  }
  return said;
};
/** furthest a deck part sits from the middle of its own deck, mm */
const worstDeckSpread = (b: Build): number => Math.max(0, ...resolveBuild(b).modules.filter((m) => m.def.scope === 'deck').map((m) => layoutScore(b, m.placed.id).spread));

beforeEach(() => { useBuilder.setState({ past: [], future: [], lastLayout: null }); });

/** a new part may sit this far (mm) from the middle of its own deck or section: a wide deck with a screen row is about 440 x 400 mm */
const SPREAD_LIMIT = 330;

describe('N8: a tapped Add lands where a tidy layout would put the part', () => {
  it('every template (new bases included) x every catalog part x every sensible deck or channel: no overlap, on the body, near its own deck, body within 12% of a full auto-arrange', () => {
    const bad: string[] = []; const noTidy: string[] = []; let adds = 0;
    for (const t of TEMPLATES) {
      const b = buildFromTemplate(t.base, t.id);
      for (const def of allModuleDefs()) {
        const slots = def.scope === 'deck' ? [1, 2, 3, 4] : def.scope === 'channel' ? [1, 2, 3, 4, 5] : [0];
        for (const slot of slots) {
          const has = b.modules.some((m) => m.type === def.type && (def.scope === 'deck' ? (m.deck ?? 1) === slot : def.scope === 'channel' ? (m.channel ?? 1) === slot : true));
          if (def.unique && has) continue;
          const res = addModuleToBuild(b, def.type, def.scope === 'deck' ? { deck: slot } : def.scope === 'channel' ? { channel: slot } : {});
          const name = `${t.id} + ${def.type} ${slot || ''}`;
          if (!res) { bad.push(`${name}: refused`); continue; }
          adds += 1;
          const score = layoutScore(res.build, res.id);
          // (a few of the new record-deck parts have no auto-arrange that fits yet: then the add is compared with itself)
          const tidy = tryArrange(res.build) ?? res.build;
          if (tidy === res.build) noTidy.push(name);
          const tidySpread = layoutScore(tidy, res.id).spread;
          if (overlaps(res.build) > 0) bad.push(`${name}: overlap`);
          if (offBody(res.build) > 0 || overLimits(res.build.chassis)) bad.push(`${name}: off the body`);
          if (score.spread > Math.max(SPREAD_LIMIT, tidySpread + 80)) bad.push(`${name}: ${Math.round(score.spread)} mm from its own parts (tidy ${Math.round(tidySpread)})`);
          if (area(res.build) > area(tidy) * 1.12) bad.push(`${name}: body ${res.build.chassis.width} x ${res.build.chassis.depth}, tidy ${tidy.chassis.width} x ${tidy.chassis.depth}`);
          // one more part never brings a layout error (overlap, off the faceplate)
          const fitErrors = (x: Build): number => validate(resolveBuild(x), { vet: false }).issues.filter((i) => i.ruleId.startsWith('fit.') && i.severity === 'error').length;
          if (fitErrors(res.build) > fitErrors(b)) bad.push(`${name}: new layout errors`);
        }
      }
    }
    expect(bad).toEqual([]);
    expect(adds).toBeGreaterThan(400);
    expect(noTidy.length).toBeLessThan(adds * 0.1);
  }, 60000);

  it("the tester's repro 1: Four-channel club mixer + Club deck to deck 1, then deck 2: deck 2 sits right of the mixer, mirrored, not above it", () => {
    st().newBuild('mixer', 'mix-club');
    const start = st().build;
    tapBundle(CLUB_DECK, 1); tapBundle(CLUB_DECK, 2);
    const b = st().build;
    const r = resolveBuild(b);
    const centre = r.modules.filter((m) => m.def.scope !== 'deck').map((m) => m.bounds);
    const cx0 = Math.min(...centre.map((c) => c.x)); const cx1 = Math.max(...centre.map((c) => c.x + c.w));
    for (const m of r.modules.filter((x) => x.def.scope === 'deck')) {
      if (m.placed.deck === 1) expect(m.bounds.x + m.bounds.w).toBeLessThanOrEqual(cx0);
      else expect(m.bounds.x).toBeGreaterThanOrEqual(cx1);
    }
    // mirror image: each deck 2 part is as far right of the centre line as its deck 1 twin is left of it
    const axis = b.chassis.width / 2;
    for (const type of CLUB_DECK.map((p) => p.type)) {
      const a = r.modules.find((m) => m.placed.type === type && m.placed.deck === 1)!.bounds;
      const c = r.modules.find((m) => m.placed.type === type && m.placed.deck === 2)!.bounds;
      expect(Math.abs((axis - (a.x + a.w)) - (c.x - axis))).toBeLessThanOrEqual(4);
      expect(c.y).toBe(a.y);
    }
    const tidy = tryArrange(b)!;
    expect(area(b)).toBeLessThanOrEqual(area(tidy) * 1.12);
    // the tester saw 934 x 622
    expect(b.chassis.depth).toBeLessThan(622);
    expect(overlaps(b)).toBe(0);
    expect(worstDeckSpread(b)).toBeLessThanOrEqual(SPREAD_LIMIT);
    expect(tally(b).errors).toBe(0);
    expect(start.modules.length + 12).toBe(b.modules.length);
  });

  it("the tester's repro 2: Two-deck essentials + Controller deck to decks 3, 4, 5, 6: every deck is one block, pads next to their jog", () => {
    st().newBuild('controller', 'ctl-essentials');
    const messages: string[] = [];
    for (const d of [3, 4, 5, 6]) messages.push(...tapBundle(CONTROLLER_DECK, d));
    const b = st().build;
    const r = resolveBuild(b);
    expect(overlaps(b)).toBe(0);
    expect(offBody(b)).toBe(0);
    const tidyNow = resolveBuild(tryArrange(b)!);
    const padsToJog = (rr: typeof r, d: number): number => {
      const jog = rr.modules.find((m) => m.placed.type === 'jog' && m.placed.deck === d)!.bounds;
      const pads = rr.modules.find((m) => m.placed.type === 'pads' && m.placed.deck === d)!.bounds;
      expect(pads.y).toBeGreaterThanOrEqual(jog.y + jog.h);
      return Math.hypot(pads.x + pads.w / 2 - jog.x - jog.w / 2, pads.y + pads.h / 2 - jog.y - jog.h / 2);
    };
    // pads in front of their own jog, as close as a full auto-arrange puts them (the tester saw them far away)
    for (const d of [1, 2, 3, 4, 5, 6]) expect(padsToJog(r, d)).toBeLessThanOrEqual(padsToJog(tidyNow, d) + 20);
    expect(worstDeckSpread(b)).toBeLessThanOrEqual(SPREAD_LIMIT);
    const tidy = tryArrange(b)!;
    expect(area(b)).toBeLessThanOrEqual(area(tidy) * 1.12);
    expect(tally(b).errors).toBe(0);
    // when the whole layout had to be arranged again, the report says so
    expect(messages.some((m) => /^Tidied the layout to fit deck \d$/.test(m))).toBe(true);
  });

  it('a full-deck bundle through addBundle is one block and one undo step, and the report says when the layout was tidied', () => {
    st().newBuild('controller', 'ctl-essentials');
    const before = st().build;
    const steps = st().past.length;
    const ids = st().addBundle(CONTROLLER_DECK, 3);
    expect(ids).toHaveLength(CONTROLLER_DECK.length);
    expect(st().past.length).toBe(steps + 1);
    const b = st().build;
    const rects = ids.map((id) => bounds(b, id));
    const x0 = Math.min(...rects.map((q) => q.x)); const x1 = Math.max(...rects.map((q) => q.x + q.w));
    const y0 = Math.min(...rects.map((q) => q.y)); const y1 = Math.max(...rects.map((q) => q.y + q.h));
    // no part of another deck inside the block
    const block = { x: x0, y: y0, w: x1 - x0, h: y1 - y0 };
    expect(resolveBuild(b).modules.filter((m) => !ids.includes(m.placed.id) && rectsOverlap(block, m.bounds)).map((m) => m.placed.type)).toEqual([]);
    expect(overlaps(b)).toBe(0);
    expect(area(b)).toBeLessThanOrEqual(area(tryArrange(b)!) * 1.12);
    if (st().lastLayout?.tidied) expect(st().lastLayout!.message).toBe('Tidied the layout to fit deck 3');
    st().undo();
    expect(st().build).toBe(before);
    const pure = addBundleToBuild(before, CONTROLLER_DECK, 4)!;
    expect(pure.ids).toHaveLength(CONTROLLER_DECK.length);
  });
});

describe('N11: a fix that adds a part uses the same placement', () => {
  const offered = (b: Build): Array<Fix & { label: string }> => {
    const v = validate(resolveBuild(b));
    const all = [...v.issues.flatMap((i) => [i.fix, ...(i.fixes ?? [])]), ...v.checklist.map((c) => c.fix)].filter((f): f is Fix & { label: string } => !!f);
    return all.filter((f) => f.kind === 'addModule');
  };

  it('a removed jog comes back to its own free spot and a removed crossfader to its place under the faders: the body does not grow', () => {
    for (const t of TEMPLATES) {
      const b = buildFromTemplate(t.base, t.id);
      for (const type of ['jog', 'crossfader', 'transport', 'tempo']) {
        const old = b.modules.find((m) => m.type === type && (m.deck ?? 1) === 1);
        if (!old) continue;
        const was = bounds(b, old.id);
        const without: Build = { ...b, modules: b.modules.filter((m) => m.id !== old.id) };
        const res = addModuleToBuild(without, type, { deck: old.deck, params: old.params });
        expect(res, `${t.id} ${type}`).not.toBeNull();
        const now = bounds(res!.build, res!.id);
        expect([t.id, type, now.x, now.y]).toEqual([t.id, type, was.x, was.y]);
        expect([res!.build.chassis.width, res!.build.chassis.depth]).toEqual([b.chassis.width, b.chassis.depth]);
      }
    }
  });

  it('every part of every template, removed and added again, lands exactly where it was: no growth, no tidy-up', () => {
    const moved: string[] = []; let n = 0;
    for (const t of TEMPLATES) {
      const b = buildFromTemplate(t.base, t.id);
      for (const old of b.modules) {
        const without: Build = { ...b, modules: b.modules.filter((m) => m.id !== old.id) };
        const res = addModuleToBuild(without, old.type, { deck: old.deck, channel: old.channel, params: old.params, mirrored: old.mirrored });
        n += 1;
        const now = res?.build.modules.find((m) => m.id === res.id);
        if (!res || !now || now.x !== old.x || now.y !== old.y || res.tidied || res.build.chassis.width !== b.chassis.width || res.build.chassis.depth !== b.chassis.depth) moved.push(`${t.id} ${old.type}`);
      }
    }
    expect(moved).toEqual([]);
    expect(n).toBeGreaterThan(80);
  });

  it("the tester's repro: essentials minus crossfader, strips, master, deck 1 play and cue, tempo, jog and browse, then every fix: crossfader front centre, jog back in deck 1, body no wider than it was", () => {
    const start = buildFromTemplate('controller', 'ctl-essentials');
    const gone = (m: Build['modules'][number]): boolean => ['crossfader', 'channel-strip', 'master', 'browse'].includes(m.type) || (['transport', 'tempo', 'jog'].includes(m.type) && (m.deck ?? 1) === 1);
    const pads1 = start.modules.find((m) => m.type === 'pads' && (m.deck ?? 1) === 1)!;
    const oldJog = bounds(start, start.modules.find((m) => m.type === 'jog' && (m.deck ?? 1) === 1)!.id);
    const oldPads = bounds(start, pads1.id);
    let b: Build = { ...start, modules: start.modules.filter((m) => !gone(m)) };
    let counts = tally(b).total;
    for (let guard = 0; guard < 30; guard++) {
      const fix = offered(b)[0];
      if (!fix) break;
      const res = applyFixChecked(b, fix);
      expect(res.refused).toBe(false);
      if (res.build === b) break;
      b = res.build;
      // a fix never leaves the build worse
      expect(tally(b).total).toBeLessThanOrEqual(counts);
      counts = tally(b).total;
      expect(overLimits(b.chassis)).toBe(false);
    }
    const r = resolveBuild(b);
    expect(overlaps(b)).toBe(0);
    const xf = r.modules.find((m) => m.placed.type === 'crossfader');
    const strips = r.modules.filter((m) => m.placed.type === 'channel-strip');
    if (xf && strips.length) {
      const sx = strips.reduce((s, m) => s + m.bounds.x + m.bounds.w / 2, 0) / strips.length;
      // front centre, under the channel faders (the tester saw it in the top-left corner at the back)
      expect(Math.abs(xf.bounds.x + xf.bounds.w / 2 - sx)).toBeLessThan(80);
      expect(xf.bounds.y + xf.bounds.h).toBeGreaterThan(b.chassis.depth * 0.7);
      expect(xf.bounds.y).toBeGreaterThanOrEqual(Math.max(...strips.map((m) => m.bounds.y)));
    }
    const jog = r.modules.find((m) => m.placed.type === 'jog' && (m.placed.deck ?? 1) === 1);
    expect(jog).toBeDefined();
    // the tester saw the body grow 110 mm for the jog, and end 752 mm wide where the template is 592
    // back in the free spot of its own deck block: the same place next to deck 1's pads as in the template
    const pads = bounds(b, pads1.id);
    expect(Math.abs((jog!.bounds.x - pads.x) - (oldJog.x - oldPads.x)) + Math.abs((jog!.bounds.y - pads.y) - (oldJog.y - oldPads.y))).toBeLessThanOrEqual(12);
    expect(b.chassis.width).toBeLessThanOrEqual(Math.max(start.chassis.width, tryArrange(b)!.chassis.width * 1.06));
  });
});

describe('N10: a big part dropped on a full template lands, and the body grows when it must', () => {
  it("the tester's repro: a jog wheel dropped on Two-deck essentials is added to the deck that was chosen and the body grows on the nearest edge", () => {
    st().newBuild('controller', 'ctl-essentials');
    const before = st().build;
    const plan = planAdd(before, 'jog', { deck: 3 })!;
    expect(plan.deck).toBe(3);
    // near the right edge
    const x = before.chassis.width - 60; const y = before.chassis.depth / 2 - plan.h / 2;
    const land = dropLanding(before, resolveBuild(before), plan.w, plan.h, x, y)!;
    expect(land).not.toBeNull();
    const id = st().addModule('jog', { deck: 3, x, y });
    expect(id).not.toBeNull();
    const after = st().build;
    const part = after.modules.find((m) => m.id === id)!;
    expect(part.deck).toBe(3);
    // the preview (dropLanding) and the landing are the same spot and the same body
    expect([part.x, part.y]).toEqual([land.x, land.y]);
    expect([after.chassis.width, after.chassis.depth]).toEqual([land.build.chassis.width, land.build.chassis.depth]);
    expect(overlaps(after)).toBe(0);
    expect(offBody(after)).toBe(0);
    if (land.grow) {
      expect(land.grow.edge).toBe('right');
      expect(after.chassis.width).toBeGreaterThan(before.chassis.width);
      expect(st().lastLayout!.message).toMatch(/^(Added as deck \d, a new deck\. Body grew \d+ mm wider|Body grew \d+ mm wider to fit)$/);
      expect(addCostNote(before, after, { size: true })).toMatch(/ · body grew \d+ mm wider, \+\$\d+ est\.$/);
    }
    // the old parts did not move
    for (const m of before.modules) expect(after.modules.find((o) => o.id === m.id)).toMatchObject({ x: m.x, y: m.y });
    st().undo();
    expect(st().build).toBe(before);
  });

  it('a drop near each edge of a full faceplate grows the body on that edge; at the size limit it is refused with a reason', () => {
    const b = buildFromTemplate('controller', 'ctl-essentials');
    const r = resolveBuild(b);
    const { w, h } = planAdd(b, 'jog', { deck: 3 })!;
    const W = b.chassis.width; const D = b.chassis.depth;
    let grew = 0;
    for (const [edge, x, y] of [['left', -w / 2, D / 2 - h / 2], ['right', W - w / 2, D / 2 - h / 2], ['back', W / 2 - w / 2, -h / 2], ['front', W / 2 - w / 2, D - h / 2]] as const) {
      const land = dropLanding(b, r, w, h, x, y)!;
      expect(land, edge).not.toBeNull();
      if (!land.grow) continue;
      grew += 1;
      expect(land.grow.edge).toBe(edge);
      const sideways = edge === 'left' || edge === 'right';
      expect(sideways ? land.build.chassis.depth : land.build.chassis.width).toBe(sideways ? D : W);
      const res = addModuleToBuild(b, 'jog', { deck: 3, x, y })!;
      expect(overlaps(res.build)).toBe(0);
      expect(offBody(res.build)).toBe(0);
    }
    expect(grew).toBeGreaterThan(0);
    // a body at its largest size that is full: refused
    let full: Build = { ...b, chassis: { ...b.chassis, width: 200, depth: 120 }, modules: [] };
    for (let i = 0; i < 200; i++) {
      const res = addModuleToBuild(full, 'jog', { deck: 1 + (i % 6), x: 0, y: 0 });
      if (!res) break;
      full = res.build;
      expect(overLimits(full.chassis)).toBe(false);
    }
    expect(addModuleToBuild(full, 'jog', { deck: 1, x: 0, y: 0 })).toBeNull();
    st().loadBuild(full);
    expect(st().addModule('jog', { deck: 1, x: 0, y: 0 })).toBeNull();
    expect(st().lastLayout).toMatchObject({ refused: true, message: 'No room left. The body is at its largest size.' });
  }, 30000);
});

describe('N9: the card price is the price charged', () => {
  it('estimateAdd equals the real move of the estimate for 30 random adds, and splits it into part and body', () => {
    const rand = rng(5);
    const defs = allModuleDefs();
    let checked = 0; let grown = 0;
    while (checked < 30) {
      const t = TEMPLATES[Math.floor(rand() * TEMPLATES.length)];
      const def = defs[Math.floor(rand() * defs.length)];
      const slot = 1 + Math.floor(rand() * 4);
      const opts = def.scope === 'deck' ? { deck: slot } : def.scope === 'channel' ? { channel: slot } : {};
      st().newBuild(t.base, t.id);
      const before = st().build;
      const est = estimateAdd(before, def.type, opts);
      // memoised for the current build
      expect(estimateAdd(before, def.type, opts)).toBe(est);
      const id = st().addModule(def.type, opts);
      if (!id) { expect(est.total).toBe(0); continue; }
      const after = st().build;
      // round 8: the move of the estimate from the unrounded numbers (pricing `addedPrice`), so a single knob never reads "+$0 est."
      const real = addedPrice(priceBuild(resolveBuild(before)), priceBuild(resolveBuild(after)));
      expect([t.id, def.type, est.total]).toEqual([t.id, def.type, real]);
      expect(Math.abs(est.total - (total(after) - total(before)))).toBeLessThanOrEqual(10);
      expect(est.total).not.toBe(0);
      expect(est.part + est.body).toBe(est.total);
      const bigger = after.chassis.width > before.chassis.width || after.chassis.depth > before.chassis.depth;
      expect(est.grows).toBe(bigger);
      if (!bigger && after.chassis.width === before.chassis.width && after.chassis.depth === before.chassis.depth) expect(est.body).toBe(0);
      if (bigger) grown += 1;
      const note = addCostNote(before, after);
      if (bigger && Math.round(est.body) > 0) expect(note).toMatch(/ · body grew, \+\$[\d,]+ est\.$/);
      else if (Math.round(est.total) > 0 && !bigger) expect(note).toMatch(/^ · \+\$[\d,]+ est\.$/);
      checked += 1;
    }
    expect(grown).toBeGreaterThan(0);
  }, 30000);
});

describe('F6: a build code with far too many parts', () => {
  it('400 jog wheels: a clear note, at most MAX_MODULES parts, arranged so they fit, and a short issue list', () => {
    const b = buildFromTemplate('controller', 'ctl-essentials');
    const jog = b.modules.find((m) => m.type === 'jog')!;
    const bad = { ...b, modules: Array.from({ length: 400 }, (_, i) => ({ ...jog, id: `x${i}` })) };
    const { build, changes } = sanitizeBuildReport(JSON.parse(JSON.stringify(bad)));
    expect(changes[0]).toBe(`This code had 400 parts. Kept the first ${MAX_MODULES}, the most a build can hold.`);
    expect(build!.modules.length).toBeLessThanOrEqual(MAX_MODULES);
    expect(build!.modules.length).toBeGreaterThan(10);
    expect(overLimits(build!.chassis)).toBe(false);
    expect(overlaps(build!)).toBe(0);
    expect(offBody(build!)).toBe(0);
    if (build!.modules.length < MAX_MODULES) expect(changes.join('\n')).toMatch(new RegExp(`Only ${build!.modules.length} of them fit on the largest body`));
    else expect(changes).toContain('The kept parts were arranged again so they fit.');
    const v = validate(resolveBuild(build!), { vet: false });
    // the tester saw 1,901 issues
    expect(v.issues.length).toBeLessThan(120);
    // loading the result again changes nothing
    const again = sanitizeBuildReport(JSON.parse(JSON.stringify(build)));
    expect(again.changes).toEqual([]);
    expect(JSON.stringify(again.build)).toBe(JSON.stringify(build));
  }, 30000);

  it('a mixed code with 200 parts that would fit keeps the first MAX_MODULES and arranges them', () => {
    const b = buildFromTemplate('controller', 'ctl-essentials');
    const small = b.modules.find((m) => m.type === 'loop') ?? b.modules[0];
    const bad = { ...b, modules: [...b.modules, ...Array.from({ length: 200 }, (_, i) => ({ ...small, id: `s${i}` }))] };
    const { build, changes } = sanitizeBuildReport(JSON.parse(JSON.stringify(bad)));
    expect(changes[0]).toBe(`This code had ${b.modules.length + 200} parts. Kept the first ${MAX_MODULES}, the most a build can hold.`);
    expect(overlaps(build!)).toBe(0);
    expect(offBody(build!)).toBe(0);
    expect(overLimits(build!.chassis)).toBe(false);
  });
});

describe('startFrom and inspiredBy', () => {
  it('startFrom replaces the build as one undoable step, clears selection, highlights and lastLayout, keeps the step, and sanitizes', () => {
    st().newBuild('controller', 'ctl-essentials');
    const before = st().build;
    st().setStep('look');
    st().select(before.modules[0].id);
    st().setHighlight([before.modules[0].id]);
    st().autoArrange();
    const steps = st().past.length;
    const next: Build = { ...buildFromTemplate('mixer', 'mix-club'), inspiredBy: { id: 'x-1', brand: 'Brand', model: 'Model 2', approximate: true } };
    st().startFrom({ ...next, chassis: { ...next.chassis, width: 99999 } });
    expect(st().past.length).toBe(steps + 1);
    expect(st().step).toBe('look');
    expect(st().selectedModuleId).toBeNull();
    expect(st().highlightModuleIds).toEqual([]);
    expect(st().lastLayout).toBeNull();
    expect(st().build.base).toBe('mixer');
    expect(st().build.chassis.width).toBeLessThanOrEqual(SIZE_LIMITS.width[1]);
    expect(st().build.inspiredBy).toEqual({ id: 'x-1', brand: 'Brand', model: 'Model 2', approximate: true });
    st().undo();
    expect(st().build).toBe(before);
  });

  it('sanitizeBuild keeps a well formed inspiredBy, drops a malformed one, and accepts the two new bases', () => {
    const b = buildFromTemplate('controller', 'ctl-essentials');
    const ok = { id: 'a', brand: 'B', model: 'M', approximate: false };
    expect(sanitizeBuild(JSON.parse(JSON.stringify({ ...b, inspiredBy: ok })))!.inspiredBy).toEqual(ok);
    for (const bad of [{ ...ok, brand: 'x'.repeat(80) }, { ...ok, approximate: 'yes' }, { ...ok, id: 3 }, 'text', null, { id: 'a' }]) {
      expect(sanitizeBuild(JSON.parse(JSON.stringify({ ...b, inspiredBy: bad })))!.inspiredBy).toBeUndefined();
    }
    for (const base of ['turntable', 'addon']) {
      const out = sanitizeBuild(JSON.parse(JSON.stringify({ ...b, base, modules: [] })));
      expect(out).not.toBeNull();
      expect(out!.base).toBe(base);
    }
    // reload is a no-op for app-made builds
    for (const t of TEMPLATES) {
      const made = buildFromTemplate(t.base, t.id);
      expect(sanitizeBuildReport(JSON.parse(JSON.stringify(made))).changes).toEqual([]);
    }
  });
});
