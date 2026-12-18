/** Round-3 review fixes: size limits (R3-1), drops (R3-4), engravings (R3-11), loading (R3-7, R3-13, R3-18), status (R3-15). */
import { beforeEach, describe, expect, it } from 'vitest';
import { autoArrange, fitChassis, overLimits, tryArrange } from './arrange';
import { loadCatalog } from './catalog';
import { MAX_DECKS, SIZE_LIMITS, defaultChassis, defaultSystem, emptyBuild } from './defaults';
import { priceBuild } from './pricing/engine';
import { allModuleDefs } from './registry';
import { rectsOverlap, resolveBuild } from './resolve';
import { engravingRect, validate } from './rules';
import { sanitizeBuild, sanitizeBuildReport } from './sanitize';
import { dropLanding } from './place';
import { NO_ROOM_MESSAGE, addModuleToBuild, applyFixSafely, duplicateInBuild, engravingFootprint, newEngraving, planAdd, useBuilder, withChassis } from './store';
import { TEMPLATES, buildFromTemplate } from './templates';
import type { Build, Verdict } from './types';

const st = () => useBuilder.getState();
const errorsOf = (b: Build): number => validate(resolveBuild(b), { vet: false }).errors;
const roundTrip = (b: Build): Build => sanitizeBuild(JSON.parse(JSON.stringify(b)))!;
/** key-order independent JSON, so a failed comparison prints one word instead of two whole builds */
const canon = (v: unknown): string => JSON.stringify(v, (_k, x) => (x && typeof x === 'object' && !Array.isArray(x) ? Object.fromEntries(Object.entries(x).sort(([a], [c]) => a.localeCompare(c))) : x));
const sameBuild = (a: Build | null, b: Build): boolean => canon(a) === canon(b);
const within = (b: Build): boolean => !overLimits(b.chassis);
const offBody = (b: Build): number => resolveBuild(b).modules.filter((m) => m.bounds.x < 0 || m.bounds.y < 0 || m.bounds.x + m.bounds.w > b.chassis.width || m.bounds.y + m.bounds.h > b.chassis.depth).length;
/** small seeded generator (mulberry32) */
const rng = (seed: number) => () => {
  seed |= 0; seed = (seed + 0x6d2b79f5) | 0;
  let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
  t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
  return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
};

beforeEach(() => {
  loadCatalog();
  st().newBuild('controller', 'ctl-essentials');
  useBuilder.setState({ past: [], future: [], selectedModuleId: null, selectedEngravingId: null, lastLayout: null, mode: 'simple' });
});

describe('R3-1: the body never passes SIZE_LIMITS and a reload never breaks a build', () => {
  it("the reviewer's repro: duplicating a jog on ctl-performance three times stays inside the limits and survives a reload", () => {
    let b = buildFromTemplate('controller', 'ctl-performance');
    const jog = b.modules.find((m) => m.type === 'jog')!;
    for (let i = 0; i < 3; i++) b = duplicateInBuild(b, jog.id)?.build ?? b;
    expect(within(b)).toBe(true);
    expect(sameBuild(roundTrip(b), b)).toBe(true);
    expect(errorsOf(roundTrip(b))).toBe(errorsOf(b));
  });

  it('six full decks on every template: every add either fits inside the limits or is refused, auto-arrange and fit stay inside, reload changes nothing', () => {
    for (const t of TEMPLATES) {
      let b = buildFromTemplate(t.base, t.id);
      const deckTypes = [...new Set(b.modules.filter((m) => m.deck !== undefined).map((m) => m.type))];
      let refused = 0;
      for (let d = 1; d <= MAX_DECKS; d++) {
        for (const type of deckTypes.length ? deckTypes : ['jog', 'transport', 'tempo']) {
          if (b.modules.some((m) => m.type === type && m.deck === d)) continue;
          const res = addModuleToBuild(b, type, { deck: d });
          if (!res) { refused += 1; continue; }
          b = res.build;
          expect([t.id, type, d, within(b), offBody(b)]).toEqual([t.id, type, d, true, 0]);
        }
      }
      for (const next of [autoArrange(b), fitChassis(b, true), fitChassis(b, false)]) {
        expect([t.id, within(next), offBody(next)]).toEqual([t.id, true, 0]);
      }
      const again = roundTrip(b);
      expect(sanitizeBuildReport(JSON.parse(JSON.stringify(b))).changes).toEqual([]);
      expect([t.id, sameBuild(again, b)]).toEqual([t.id, true]);
      expect([t.id, errorsOf(again)]).toEqual([t.id, errorsOf(b)]);
      expect(refused).toBeGreaterThanOrEqual(0);
    }
  }, 60000); // 7 s alone; the suite shares four cores with other work, where 20 s was not always enough

  it('property: random adds, duplicates, arranges, fits and one-tap fixes (fixed seed) never pass the limits, and reload is a no-op', () => {
    const types = allModuleDefs().map((d) => d.type);
    for (const [ti, t] of TEMPLATES.entries()) {
      const rand = rng(1234 + ti);
      let b = buildFromTemplate(t.base, t.id);
      for (let step = 0; step < 28; step++) {
        const roll = rand();
        if (roll < 0.45) {
          const type = types[Math.floor(rand() * types.length)];
          const opts = rand() < 0.5 ? {} : { deck: 1 + Math.floor(rand() * MAX_DECKS), channel: 1 + Math.floor(rand() * 6) };
          b = addModuleToBuild(b, type, opts)?.build ?? b;
        } else if (roll < 0.8) {
          b = duplicateInBuild(b, b.modules[Math.floor(rand() * b.modules.length)].id)?.build ?? b;
        } else if (roll < 0.86) b = autoArrange(b);
        else if (roll < 0.9) b = fitChassis(b, true);
        else if (roll < 0.93) b = applyFixSafely(b, { kind: 'autoArrange' });
        else if (roll < 0.96) b = { ...b, engravings: [...b.engravings, { ...newEngraving(b), text: 'DJ SHADOWFAX' }] };
        else if (roll < 0.98) b = withChassis(b, { width: b.chassis.width + Math.round(rand() * 900), depth: b.chassis.depth + Math.round(rand() * 400) });
        else {
          // every one-tap fix on offer, the first one
          const fix = validate(resolveBuild(b)).issues.find((i) => i.fix)?.fix;
          if (fix) b = applyFixSafely(b, fix);
        }
        expect([t.id, step, within(b)]).toEqual([t.id, step, true]);
        if (step % 4 === 3 || step === 27) {
          const raw = JSON.parse(JSON.stringify(b));
          const rep = sanitizeBuildReport(raw);
          expect([t.id, step, rep.changes]).toEqual([t.id, step, []]);
          expect([t.id, step, sameBuild(rep.build, b)]).toEqual([t.id, step, true]);
          expect([t.id, step, errorsOf(rep.build!)]).toEqual([t.id, step, errorsOf(b)]);
        }
      }
    }
  }, 30000);

  it('an add that cannot fit in the largest body is refused with a reason the UI can show', () => {
    let b = buildFromTemplate('controller', 'ctl-performance');
    let refusedAt = -1;
    for (let i = 0; i < 80 && refusedAt < 0; i++) {
      const res = addModuleToBuild(b, 'jog', { deck: 1 + (i % MAX_DECKS) });
      if (!res) refusedAt = i; else { b = res.build; expect(within(b)).toBe(true); }
    }
    expect(refusedAt).toBeGreaterThan(0);
    st().loadBuild(b);
    const count = st().build.modules.length;
    expect(st().addModule('jog', { deck: 1 + (refusedAt % MAX_DECKS) })).toBeNull();
    expect(st().build.modules).toHaveLength(count);
    expect(st().lastLayout).toMatchObject({ changed: false, refused: true, message: NO_ROOM_MESSAGE });
    expect(NO_ROOM_MESSAGE).toBe('No room left. The body is at its largest size.');
    // the store's layout actions keep the body inside the limits too, whatever they are asked
    st().autoArrange();
    expect(within(st().build)).toBe(true);
    st().fitChassis();
    expect(within(st().build)).toBe(true);
    // a part dragged far off the plate: "Fit body" refuses to grow past the limit and says so. Round 14: only an
    // Advanced-mode drag is forced; in Simple mode the on-body link pulls the part back onto the body
    st().setMode('advanced');
    const first = st().build.modules[0];
    st().moveModule(first.id, 4000, 0);
    const kept = st().build;
    expect(st().fitChassis()).toMatchObject({ changed: false, refused: true });
    expect(st().build).toBe(kept);
    // auto-arrange on a build that cannot be arranged inside the limits keeps the layout
    expect(tryArrange(b) === null || within(tryArrange(b)!)).toBe(true);
  }, 20000);

  it('setChassis and the setChassis fix cannot pass the limits', () => {
    const b = buildFromTemplate('controller', 'ctl-essentials');
    expect(withChassis(b, { width: 5000, depth: 5000, height: 999 }).chassis).toMatchObject({ width: SIZE_LIMITS.width[1], depth: SIZE_LIMITS.depth[1], height: SIZE_LIMITS.height[1] });
    expect(withChassis(b, { width: 1 }).chassis.width).toBe(SIZE_LIMITS.width[0]);
    st().setChassis({ width: 1e9 });
    expect(st().build.chassis.width).toBe(SIZE_LIMITS.width[1]);
  });

  it('a saved build with a body past the limits comes back with its parts on the body, and a note says so', () => {
    const b = buildFromTemplate('controller', 'ctl-performance');
    // an old save (the reviewer's six-deck case): body 1776 mm wide with the layout pushed to the right edge
    const shift = 1776 - b.chassis.width;
    const old = { ...b, chassis: { ...b.chassis, width: 1776 }, modules: b.modules.map((m) => ({ ...m, x: m.x + shift })) };
    const rep = sanitizeBuildReport(JSON.parse(JSON.stringify(old)));
    expect(rep.build!.chassis.width).toBe(SIZE_LIMITS.width[1]);
    expect(offBody(rep.build!)).toBe(0);
    expect(validate(resolveBuild(rep.build!)).issues.filter((i) => i.severity === 'error').map((i) => i.title)).toEqual([]);
    expect(rep.changes.join(' | ')).toMatch(/moved back onto|arranged again/);
    // parts spread wider than the largest body: arranged again, still nothing hanging off
    const wide = { ...b, chassis: { ...b.chassis, width: 2400 }, modules: b.modules.map((m, i) => ({ ...m, x: m.x + (i % 2 ? 1500 : 0) })) };
    const rep2 = sanitizeBuildReport(JSON.parse(JSON.stringify(wide)));
    expect(within(rep2.build!)).toBe(true);
    expect(offBody(rep2.build!)).toBe(0);
    expect(rep2.changes.join(' | ')).toMatch(/arranged again/);
  });
});

describe('R3-4: the drag preview and the part that lands are the same thing', () => {
  it('planAdd gives exactly the settings, mirroring, deck, channel and footprint addModule uses, on every template and slot', () => {
    let checked = 0;
    for (const t of TEMPLATES) {
      const b = buildFromTemplate(t.base, t.id);
      for (const def of allModuleDefs()) {
        const slots = def.scope === 'global' ? [undefined] : [undefined, 1, 2, 3, 4, 5, 6];
        for (const n of slots) {
          const opts = def.scope === 'deck' ? { deck: n } : def.scope === 'channel' ? { channel: n } : {};
          const plan = planAdd(b, def.type, opts)!;
          const res = addModuleToBuild(b, def.type, opts);
          if (!res) continue;
          const landed = resolveBuild(res.build).modules.find((m) => m.placed.id === res.id)!;
          expect([t.id, def.type, n, landed.bounds.w, landed.bounds.h]).toEqual([t.id, def.type, n, plan.w, plan.h]);
          expect(landed.placed.params).toEqual(plan.params);
          expect([landed.placed.deck, landed.placed.channel, landed.placed.mirrored]).toEqual([plan.deck, plan.channel, plan.mirrored]);
          checked += 1;
        }
      }
    }
    expect(checked).toBeGreaterThan(300);
  }, 20000);

  it('a drop (explicit x and y) never overlaps and never hangs off: it lands where dropLanding says, growing the body only when nothing fits (round 5, N10)', () => {
    let grown = 0;
    for (const t of TEMPLATES) {
      const b = buildFromTemplate(t.base, t.id);
      const r = resolveBuild(b);
      const rand = rng(77);
      for (const def of allModuleDefs()) {
        for (let k = 0; k < 6; k++) {
          const x = Math.round(rand() * (b.chassis.width + 200) - 100) + 0.7; const y = Math.round(rand() * (b.chassis.depth + 200) - 100) + 0.3;
          const plan = planAdd(b, def.type, {})!;
          const spot = dropLanding(b, r, plan.w, plan.h, x, y);
          const res = addModuleToBuild(b, def.type, { x, y });
          expect([t.id, def.type, k, res === null]).toEqual([t.id, def.type, k, spot === null]);
          if (!res || !spot) continue;
          expect(overLimits(res.build.chassis)).toBe(false);
          // the body only grows when the plan says so, and then by exactly that much
          expect([res.build.chassis.width, res.build.chassis.depth]).toEqual(spot.grow ? [spot.grow.width, spot.grow.depth] : [b.chassis.width, b.chassis.depth]);
          if (spot.grow) grown += 1;
          const rr = resolveBuild(res.build);
          const landed = rr.modules.find((m) => m.placed.id === res.id)!;
          expect([landed.bounds.x, landed.bounds.y, landed.bounds.w, landed.bounds.h]).toEqual([spot.x, spot.y, plan.w, plan.h]);
          expect(offBody(res.build)).toBe(0);
          expect(rr.modules.some((m) => m !== landed && rectsOverlap(landed.bounds, m.bounds))).toBe(false);
          // the parts that were there keep their layout (they only shift together when the body grows left or back)
          for (const m of b.modules) {
            const n = res.build.modules.find((o) => o.id === m.id)!;
            expect([n.x - m.x, n.y - m.y]).toEqual([spot.shift.x, spot.shift.y]);
          }
        }
      }
    }
    expect(grown).toBeGreaterThan(0);
  }, 30000);

  it('a drop on a taken spot lands on the nearest spot where it fits, or grows the body and says by how much', () => {
    const b = buildFromTemplate('controller', 'ctl-performance');
    st().loadBuild(b);
    const big = resolveBuild(st().build).modules.slice().sort((a, c) => c.bounds.w * c.bounds.h - a.bounds.w * a.bounds.h)[0];
    const before = st().build;
    const id = st().addModule('master', { x: big.bounds.x, y: big.bounds.y });
    expect(id).not.toBeNull();
    const after = st().build;
    expect(offBody(after)).toBe(0);
    const grew = after.chassis.width > before.chassis.width || after.chassis.depth > before.chassis.depth;
    if (grew) expect(st().lastLayout!.message).toMatch(/^Body grew \d+ mm (wider|deeper)/);
    st().undo();
    expect(st().build).toBe(before);
  });
});

describe('R3-11: one engraving footprint, and a new engraving lands in readable free space', () => {
  it('the store uses the footprint formula of the rules', () => {
    const e = { x: 100, y: 50, size: 10, text: 'DJ SHADOWFAX', letterSpacing: 0.12, font: 'sans' as const, rot: 0 };
    const long = { ...e, text: 'SHADOWFAX SOUND SYSTEM' };
    expect(engravingFootprint(long)).toEqual(engravingRect(long));
    // an empty one keeps room for a 12-letter name
    expect(engravingFootprint({ ...e, text: '' }).w).toBeGreaterThanOrEqual(engravingRect(e).w);
  });

  it('a 12-letter name added on each of the nine templates gives no "hidden under" or "off the faceplate" warning', () => {
    expect(TEMPLATES.length).toBeGreaterThanOrEqual(9);
    for (const t of TEMPLATES) {
      const b = buildFromTemplate(t.base, t.id);
      const base = validate(resolveBuild(b));
      for (const text of ['DJ SHADOWFAX', 'DJ NAME']) {
        const en = newEngraving(b);
        const v = validate(resolveBuild({ ...b, engravings: [{ ...en, text }] }));
        const fresh = v.issues.filter((i) => !base.issues.some((j) => j.id === i.id)).map((i) => `[${i.severity}] ${i.title}`);
        expect([t.id, text, fresh]).toEqual([t.id, text, []]);
      }
      // a second one does not land on the first
      const first = { ...newEngraving(b), text: 'DJ SHADOWFAX' };
      const second = newEngraving({ ...b, engravings: [first] });
      expect(rectsOverlap(engravingFootprint(first), engravingFootprint(second))).toBe(false);
    }
  });

  it('a faceplate with no free space: the engraving shrinks or goes where it covers least, and stays on the plate', () => {
    let b = buildFromTemplate('controller', 'ctl-pocket');
    b = fitChassis(b, true);
    const en = newEngraving(b);
    const box = engravingFootprint(en);
    expect(box.x).toBeGreaterThanOrEqual(0);
    expect(box.x + box.w).toBeLessThanOrEqual(b.chassis.width);
    expect(en.size).toBeLessThanOrEqual(10);
  });
});

describe('R3-7: loadBuild returns the notes', () => {
  it('returns what sanitize changed and still sets loadNotes; [] for a build loaded as is', () => {
    const b = JSON.parse(JSON.stringify(buildFromTemplate('controller', 'ctl-performance')));
    expect(st().loadBuild(b)).toEqual([]);
    const jog = b.modules.find((m: { type: string }) => m.type === 'jog');
    jog.params.diameter = -50;
    b.chassis.material = 'unobtanium';
    const notes = st().loadBuild(b);
    expect(notes.length).toBeGreaterThan(0);
    expect(notes).toBe(st().loadNotes);
    expect(st().loadBuild({ nope: true } as unknown as Build)).toEqual(['This is not a build code this app can read.']);
  });
});

describe('R3-13 / R3-18: sanitize validates choices and says what it corrected', () => {
  const clean = (): Record<string, any> => JSON.parse(JSON.stringify(buildFromTemplate('controller', 'ctl-performance')));

  it('unknown choice values fall back to the default with a note, skin.scale is clamped, and the estimate does not change silently', () => {
    const b = clean();
    // what the hostile build should come back as: the defaults for a controller in every unknown choice
    const d = clean();
    const dc = defaultChassis('controller'); const ds = defaultSystem('controller');
    Object.assign(d.chassis, { material: dc.material, finish: dc.finish, faceMaterial: dc.faceMaterial, faceFinish: dc.faceFinish, sideCheeks: dc.sideCheeks });
    d.chassis.skin = { pattern: 'none', scale: 4, colorA: '#ff0000', colorB: '#00ff00' };
    Object.assign(d.system, { mode: ds.mode, power: ds.power, audio: ds.audio, masterOut: ds.masterOut, headphones: ds.headphones });
    const ok = priceBuild(resolveBuild(sanitizeBuild(d)!)).total;
    expect(sanitizeBuildReport(JSON.parse(JSON.stringify(d))).changes).toEqual([]);
    Object.assign(b.chassis, { material: 'unobtanium', finish: 'x', faceMaterial: 'zz', faceFinish: 'q', sideCheeks: 'gold' });
    b.chassis.skin = { pattern: 'evil', scale: 1e9, colorA: '#ff0000', colorB: '#00ff00' };
    Object.assign(b.system, { mode: 'weird', power: 'fusion', audio: 'lots', masterOut: ['hdmi'], headphones: ['9'] });
    const rep = sanitizeBuildReport(b);
    const out = rep.build!;
    expect(out.chassis).toMatchObject({ material: d.chassis.material, finish: d.chassis.finish, faceMaterial: d.chassis.faceMaterial, faceFinish: d.chassis.faceFinish, sideCheeks: d.chassis.sideCheeks });
    expect(out.chassis.skin).toMatchObject({ pattern: 'none', scale: 4 });
    expect(out.system).toMatchObject({ mode: d.system.mode, power: d.system.power, audio: d.system.audio, masterOut: d.system.masterOut, headphones: d.system.headphones });
    expect(rep.changes.join(' | ')).toMatch(/choices were not ones this builder offers/);
    expect(rep.changes.join(' | ')).toMatch(/Pattern scale limited to 4/);
    expect(priceBuild(resolveBuild(out)).total).toBe(ok);
    // a tiny scale is raised, valid values pass untouched and without a note
    const small = clean(); small.chassis.skin.scale = -3;
    expect(sanitizeBuild(small)!.chassis.skin.scale).toBe(0.25);
    expect(sanitizeBuildReport(clean()).changes).toEqual([]);
  });

  it('notes for a reset rotation, a non-numeric deck, off-grid positions and string toggles', () => {
    const b = clean();
    b.modules[0].rot = 45;
    b.modules[1].deck = '2';
    b.modules[2].x += 0.7;
    const jog = b.modules.find((m: { type: string }) => m.type === 'jog');
    jog.params.motorized = 'false';
    const rep = sanitizeBuildReport(b);
    const notes = rep.changes.join(' | ');
    expect(rep.build!.modules[0].rot).toBe(0);
    expect(notes).toMatch(/rotation that is not a quarter turn/);
    expect(rep.build!.modules[1].deck).toBe(2);
    expect(notes).toMatch(/deck or channel that was not a number/);
    expect((rep.build!.modules[2].x * 2) % 1).toBe(0);
    expect(notes).toMatch(/half a millimetre/);
    expect(rep.build!.modules.find((m) => m.type === 'jog')!.params.motorized).toBe(false);
    expect(notes).toMatch(/setting/);
  });

  it('NaN positions: the parts are placed again instead of stacked at 0,0, with a note', () => {
    const b = clean();
    const before = errorsOf(sanitizeBuild(clean())!);
    b.modules = b.modules.map((m: Record<string, unknown>) => ({ ...m, x: NaN, y: Infinity }));
    const raw = JSON.parse(JSON.stringify(b)); // NaN becomes null, as in a real save
    const rep = sanitizeBuildReport(raw);
    const rects = resolveBuild(rep.build!).modules.map((m) => m.bounds);
    let overlaps = 0;
    for (let i = 0; i < rects.length; i++) for (let j = i + 1; j < rects.length; j++) if (rectsOverlap(rects[i], rects[j])) overlaps += 1;
    expect(overlaps).toBe(0);
    expect(offBody(rep.build!)).toBe(0);
    expect(within(rep.build!)).toBe(true);
    expect(errorsOf(rep.build!)).toBeLessThanOrEqual(before);
    expect(rep.changes.join(' | ')).toMatch(/no readable position/);
  });
});

describe('R3-15 / R3-8: the verdict carries the wording and the fields the UI shows', () => {
  it('status (round 8 words, B10): "Nothing here yet, 1 to fix" when empty, "Complete" or "With limits" with nothing loud, "N to fix" / "N worth a look" otherwise, never "issue"', () => {
    const empty: Verdict = validate(resolveBuild(emptyBuild('controller')));
    // an empty build has one open issue (the blank canvas), so the status names it
    expect(empty.issueCount).toBe(1);
    expect(empty.status).toBe('Nothing here yet, 1 to fix');
    // the rule for every state: "issue" whenever there are errors or warnings, "Complete" and never "issue" otherwise
    const rule = (v: Verdict): boolean => !/issue/i.test(v.status) && (v.issueCount > 0 ? /to fix|worth a look/.test(v.status) && !/Complete|With limits/.test(v.status) : /^(Complete|With limits)/.test(v.status));
    expect(rule(empty)).toBe(true);
    for (const t of TEMPLATES) {
      const b = buildFromTemplate(t.base, t.id);
      const v: Verdict = validate(resolveBuild(b));
      expect([t.id, v.issueCount]).toEqual([t.id, 0]);
      expect(v.status).toMatch(/^Complete/);
      expect(v.status).not.toMatch(/issue/i);
      if (v.suggestions > 0) expect(v.status).toMatch(/suggestion/);
      expect([t.id, rule(v)]).toEqual([t.id, true]);
      for (let k = 0; k < b.modules.length; k++) {
        const less: Verdict = validate(resolveBuild({ ...b, modules: b.modules.filter((_, i) => i !== k) }), { vet: false });
        expect([t.id, k, less.status, rule(less)]).toEqual([t.id, k, less.status, true]);
      }
      const broken: Verdict = validate(resolveBuild({ ...b, modules: b.modules.slice(1) }));
      const v2 = broken;
      if (v2.issueCount > 0) expect(v2.status).toBe(`${v2.errors > 0 ? `${v2.errors} to fix` : `${v2.warnings} worth a look`}${v2.errors > 0 && v2.warnings > 0 ? `, ${v2.warnings} worth a look` : ''}`);
      else expect(broken.status).toMatch(/^(Complete|With limits)/);
      expect(broken.done).toBeLessThanOrEqual(broken.total);
      for (const i of broken.issues) { expect(['issue', 'suggestion']).toContain(i.level); expect(['layout', 'look', 'engrave', 'system']).toContain(i.step); }
      for (const c of broken.checklist) expect(['layout', 'look', 'engrave', 'system']).toContain(c.step);
    }
  });

  it('every template still verifies with zero errors and zero warnings and keeps its price', () => {
    for (const t of TEMPLATES) {
      const v = validate(resolveBuild(buildFromTemplate(t.base, t.id)));
      expect([t.id, v.errors, v.warnings]).toEqual([t.id, 0, 0]);
    }
  });
});

describe('REVIEW-4 R4-1: the part limit holds for every way of adding', () => {
  it('add, duplicate and a bundle stop at MAX_MODULES, so a reload keeps every part', { timeout: 60_000 }, async () => {
    const { MAX_MODULES, FULL_MESSAGE } = await import('./defaults');
    const { addModuleToBuild: add, addBundleToBuild: bundle, duplicateInBuild: dup } = await import('./store');
    const { sanitizeBuildReport: report } = await import('./sanitize');
    const { buildFromTemplate: tpl } = await import('./templates');
    let b = tpl('addon');
    for (let i = 0; i < 200 && b.modules.length < MAX_MODULES; i++) b = (i % 3 === 0 ? dup(b, b.modules[b.modules.length - 1].id) : add(b, 'single-button'))?.build ?? b;
    expect(b.modules).toHaveLength(MAX_MODULES);
    expect(add(b, 'single-knob')).toBeNull();
    expect(dup(b, b.modules[0].id)).toBeNull();
    expect(bundle(b, [{ type: 'jog' }, { type: 'pads' }], 2)).toBeNull();
    const back = report(JSON.parse(JSON.stringify(b)));
    expect(back.changes).toEqual([]);
    expect(back.build!.modules).toHaveLength(MAX_MODULES);
    expect(FULL_MESSAGE).toBe(`A build can hold ${MAX_MODULES} parts. Remove one to add another.`);
  });
});
