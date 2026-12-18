import { beforeAll, beforeEach, describe, expect, it } from 'vitest';
import { loadCatalog } from './catalog';
import { resolveBuild } from './resolve';
import { checkWords, validate } from './rules';
import { useBuilder } from './store';

const st = () => useBuilder.getState();

beforeEach(() => {
  loadCatalog();
  st().newBuild('controller', 'ctl-essentials');
  useBuilder.setState({ past: [], future: [], selectedModuleId: null, selectedEngravingId: null });
});

describe('R5-5: batch() makes one history entry', () => {
  it('several adds on several decks undo in one step, exactly', () => {
    const before = st().build;
    const n = before.modules.length;
    const ids = st().batch(() => [1, 2].map((deck) => st().addModule('single-button', { deck })));
    expect(ids.filter(Boolean)).toHaveLength(2);
    expect(st().build.modules.length).toBe(n + 2);
    expect(st().past).toHaveLength(1);
    st().undo();
    expect(JSON.stringify(st().build)).toBe(JSON.stringify(before));
    st().redo();
    expect(st().build.modules.length).toBe(n + 2);
  });
  it('adds and removals mixed, nested batches join the outer one, and no-op batches leave no entry', () => {
    const before = st().build;
    st().batch(() => {
      st().addModule('single-button', { deck: 1 });
      st().batch(() => st().removeModule(before.modules[0].id));
      st().setDeckCount(4);
    });
    expect(st().past).toHaveLength(1);
    st().undo();
    expect(JSON.stringify(st().build)).toBe(JSON.stringify(before));
    useBuilder.setState({ past: [], future: [] });
    st().batch(() => undefined);
    expect(st().past).toHaveLength(0);
  });
});

describe('checkWords: one set of words for the pill, the sheet and Review', () => {
  it('reads the verdict and never says "issue"', () => {
    for (const t of ['ctl-essentials', undefined]) {
      st().newBuild('controller', t);
      const v = validate(resolveBuild(st().build), { vet: false });
      const w = checkWords(v);
      expect(w.headline).toBe(v.headline);
      expect(w.line).toBe(v.summary);
      expect(w.status).toBe(v.status);
      expect(`${w.headline} ${w.counts} ${w.line} ${w.status}`).not.toMatch(/issue/i);
    }
    const w = checkWords({ errors: 0, warnings: 1, suggestions: 2, tone: 'warn' });
    expect(w.counts).toBe('1 worth a look · 2 suggestions');
    expect(w.status).toBe('1 worth a look');
  });
});

/* ---------- R5-1: adding one part never re-lays a real or hand-arranged layout ---------- */
import { addModuleToBuild, keepsLayout, useBuilder as store9, NO_ROOM_KEEP_MESSAGE } from './store';
import { buildRecord, loadLibraryRecords } from './library';
import type { LibraryRecord } from './library';
import type { Build } from './types';

const SMALL = ['single-button', 'single-knob', 'text-display', 'single-encoder', 'single-fader', 'single-pad'];
/** every part that was there keeps its place relative to the others; the offset is 0 unless the body grew at the left or back */
function movedParts(before: Build, after: Build): string[] {
  const at = new Map(after.modules.map((m) => [m.id, m]));
  const first = before.modules.find((m) => (m.face ?? 'top') === 'top');
  const ref = first && at.get(first.id);
  const dx = ref ? ref.x - first!.x : 0; const dy = ref ? ref.y - first!.y : 0;
  const grewLeftOrBack = dx !== 0 || dy !== 0 ? after.chassis.width > before.chassis.width || after.chassis.depth > before.chassis.depth : true;
  const out: string[] = [];
  if (!grewLeftOrBack) out.push('whole board shifted without the body growing');
  for (const m of before.modules) {
    const n = at.get(m.id);
    if (!n) { out.push(`${m.id} gone`); continue; }
    const top = (m.face ?? 'top') === 'top';
    const ex = m.x + dx; const ey = top ? m.y + dy : m.y;
    if (Math.abs(n.x - ex) > 0.01 || Math.abs(n.y - ey) > 0.01 || n.rot !== m.rot) out.push(`${m.type} ${m.id}`);
  }
  return out;
}

describe('R5-1: one add on a real unit moves no part that is already there', () => {
  let recs: LibraryRecord[] = [];
  beforeAll(async () => { loadCatalog(); recs = await loadLibraryRecords(); });

  it('every hand-laid unit, each small part type: nothing moves, the body only grows at one edge, or the add is refused', () => {
    const hand = recs.filter((r) => r.x.hl);
    expect(hand.length).toBeGreaterThan(5);
    const bad: string[] = [];
    let added = 0; let refused = 0;
    for (const rec of hand) {
      const b = buildRecord(rec).build;
      expect(keepsLayout(b)).toBe(true);
      for (const type of SMALL) {
        const res = addModuleToBuild(b, type, {});
        if (!res) { refused += 1; continue; }
        added += 1;
        expect(res.tidied).toBeFalsy();
        const moved = movedParts(b, res.build);
        if (moved.length) bad.push(`${rec.i} + ${type}: ${moved.slice(0, 3).join(', ')}${moved.length > 3 ? ` (+${moved.length - 3})` : ''}`);
        const grewW = res.build.chassis.width - b.chassis.width; const grewD = res.build.chassis.depth - b.chassis.depth;
        if (grewW > 0.01 && grewD > 0.01) bad.push(`${rec.i} + ${type}: grew on two edges`);
      }
    }
    expect(bad).toEqual([]);
    expect(added).toBeGreaterThan(refused * 5);
  }, 60000);

  it('a sample of other library units keeps its layout too', () => {
    const others = recs.filter((r) => !r.x.hl).filter((_, i) => i % 12 === 0);
    const bad: string[] = [];
    for (const rec of others) {
      const b = buildRecord(rec).build;
      for (const type of ['single-button', 'single-knob']) {
        const res = addModuleToBuild(b, type, {});
        if (!res) continue;
        const moved = movedParts(b, res.build);
        if (moved.length) bad.push(`${rec.i} + ${type}: ${moved.length} moved`);
      }
    }
    expect(bad).toEqual([]);
  }, 60000);

  it('a refusal on a kept layout says how to make room', () => {
    const rec = recs.find((r) => r.i === 'rane-performer') ?? recs.find((r) => r.x.hl)!;
    const b = buildRecord(rec).build;
    // as large as a body gets, packed: still nothing moves; the store says what to do when it cannot add
    const full: Build = { ...b, chassis: { ...b.chassis, width: 1600, depth: 700 } };
    store9.setState({ build: { ...full, modules: b.modules }, past: [], future: [] });
    const filled = addModuleToBuild(full, 'single-button', {});
    expect(filled === null || movedParts(full, filled.build).length === 0).toBe(true);
    expect(NO_ROOM_KEEP_MESSAGE).toMatch(/^No room here: make the body bigger or drag it where you want it$/);
  });
});

describe('R5-1: a layout placed by hand is kept too', () => {
  it('a drag marks the layout; an add then moves nothing; auto arrange clears the mark', () => {
    store9.getState().newBuild('controller', 'ctl-essentials');
    const s = store9.getState;
    expect(keepsLayout(s().build)).toBe(false);
    const m = s().build.modules[0];
    s().beginGesture(); s().moveModule(m.id, m.x + 4, m.y, true); s().endGesture();
    if (s().build.modules[0].x === m.x) { s().moveModule(m.id, m.x - 4, m.y); }
    expect(s().build.handArranged).toBe(true);
    expect(keepsLayout(s().build)).toBe(true);
    const before = s().build;
    for (const type of SMALL) {
      const res = addModuleToBuild(before, type, {});
      if (res) expect(movedParts(before, res.build)).toEqual([]);
    }
    s().autoArrange();
    if (s().build !== before) expect(s().build.handArranged).toBeUndefined();
    s().undo();
    expect(s().build.handArranged).toBe(true);
  });
});

/* ---------- R5-3: sections move with their parts ---------- */
import { sectionAt } from './defaults';
import { autoArrange as arrangeAll } from './arrange';

const sectionIds = (b: Build): Map<string, string | null> => {
  const r = resolveBuild(b);
  return new Map(r.modules.filter((m) => (m.placed.face ?? 'top') === 'top').map((m) => [m.placed.id, sectionAt(b.chassis, m.bounds.x + m.bounds.w / 2, m.bounds.y + m.bounds.h / 2)?.id ?? null]));
};
function changedSections(before: Build, after: Build): string[] {
  const a = sectionIds(before); const c = sectionIds(after);
  const out: string[] = [];
  // a part left off the body (a body made narrower than its parts) is in no panel: the rules flag that on their own
  const on = new Set(resolveBuild(after).modules.filter((m) => { const cx = m.bounds.x + m.bounds.w / 2; const cy = m.bounds.y + m.bounds.h / 2; return cx >= 0 && cy >= 0 && cx < after.chassis.width && cy < after.chassis.depth; }).map((m) => m.placed.id));
  for (const [id, s] of a) if (c.has(id) && on.has(id) && c.get(id) !== s) out.push(`${id}: ${s} -> ${c.get(id)}`);
  return out;
}

describe('R5-3: no part changes panel when the body or the layout changes', () => {
  let recs: LibraryRecord[] = [];
  beforeAll(async () => { loadCatalog(); recs = await loadLibraryRecords(); });
  const UNITS = ['rane-performer', 'pioneer-dj-ddj-flx6', 'denon-dj-prime-4', 'denon-dj-prime-4-plus'];

  it('resize, add, bundle and auto arrange on the Performer, FLX6 and Prime 4 style units', () => {
    const bad: string[] = [];
    let withSections = 0;
    for (const id of UNITS) {
      const rec = recs.find((r) => r.i === id);
      if (!rec) { bad.push(`${id} missing`); continue; }
      const start = buildRecord(rec).build;
      if ((start.chassis.sections ?? []).length > 1) withSections += 1;
      const s = store9.getState;
      const run = (label: string, act: () => void): void => {
        store9.setState({ build: start, past: [], future: [] });
        act();
        const moved = changedSections(start, s().build);
        if (moved.length) bad.push(`${id} ${label}: ${moved.length} (${moved.slice(0, 2).join('; ')})`);
      };
      run('wider', () => s().setChassis({ width: start.chassis.width + 120 }));
      run('narrower', () => s().setChassis({ width: start.chassis.width - 40 }));
      run('deeper', () => s().setChassis({ depth: start.chassis.depth + 60 }));
      run('scrub', () => { s().beginGesture(); for (const dw of [10, 40, 90, 120, 60, 20]) s().setChassis({ width: start.chassis.width + dw }, true); s().endGesture(); });
      run('add', () => { s().addModule('single-button'); s().addModule('single-knob', { deck: 2 }); });
      run('bundle', () => s().addBundle([{ type: 'jog' }, { type: 'transport' }, { type: 'tempo' }, { type: 'pads' }], 3));
      run('auto arrange', () => s().autoArrange());
    }
    expect(withSections).toBeGreaterThanOrEqual(2);
    expect(bad).toEqual([]);
  }, 60000);

  it('scrubbing the width up and back: the panels move with their parts and are never scaled', () => {
    const rec = recs.find((r) => r.i === 'rane-performer')!;
    const start = buildRecord(rec).build;
    const s = store9.getState;
    store9.setState({ build: start, past: [], future: [] });
    s().beginGesture();
    for (const dw of [20, 80, 160, 60, 0]) s().setChassis({ width: start.chassis.width + dw }, true);
    s().endGesture();
    // the panels moved with the parts (the layout re-centres, so it may end a few mm over): same sizes inside, no part changed panel
    const after = s().build.chassis.sections!;
    const mid = (list: typeof after) => list.filter((c) => c.x > 0.01 && c.x + c.w < s().build.chassis.width - 0.01).map((c) => [c.id, c.w, c.h]);
    expect(mid(after)).toEqual(mid(start.chassis.sections!));
    expect(changedSections(start, s().build)).toEqual([]);
    const dx = s().build.modules[0].x - start.modules[0].x;
    expect(after.find((c) => c.id === 'mixer')!.x).toBeCloseTo(start.chassis.sections!.find((c) => c.id === 'mixer')!.x + dx, 2);
    void arrangeAll;
  });
});

/* ---------- R5-6: the fix check is lazy and cached ---------- */
import { cachedVettedVerdict, quickVerdict, vettedVerdict } from './store';

describe('R5-6: the list first, the fix check later', () => {
  let recs: LibraryRecord[] = [];
  beforeAll(async () => { loadCatalog(); recs = await loadLibraryRecords(); });
  it('validate without the fix check stays under 30 ms on the Performer (and on it with parts taken off)', () => {
    const b = buildRecord(recs.find((r) => r.i === 'rane-performer')!).build;
    const cut: Build = { ...b, modules: b.modules.filter((m, i) => i % 3 !== 0) };
    for (const x of [b, cut]) {
      validate(resolveBuild(x), { vet: false });
      const times: number[] = [];
      for (let i = 0; i < 7; i++) { const t = performance.now(); validate(resolveBuild(x), { vet: false }); times.push(performance.now() - t); }
      times.sort((p, q) => p - q);
      expect(times[3]).toBeLessThan(30);
    }
  });
  it('the checked verdict is cached by fingerprint; the quick one has the same words and counts', () => {
    const b = buildRecord(recs.find((r) => r.i === 'rane-performer')!).build;
    const cut: Build = { ...b, modules: b.modules.filter((m, i) => i % 3 !== 0) };
    const r = resolveBuild(cut);
    const quick = quickVerdict(r);
    expect(cachedVettedVerdict(cut)).toBeUndefined();
    const full = vettedVerdict(r);
    for (const k of ['status', 'headline', 'summary', 'errors', 'warnings', 'suggestions', 'done', 'total'] as const) expect(quick[k]).toEqual(full[k]);
    // an equal build (a reload, an undo) finds it again without checking anything
    const copy = JSON.parse(JSON.stringify(cut)) as Build;
    expect(cachedVettedVerdict(copy)).toBe(full);
    expect(quickVerdict(resolveBuild(copy))).toBe(full);
  });
});

/* ---------- R5-7: sockets checked along the wall too ---------- */
import { SOCKET_GAP, SOCKET_SIZE, deriveConnectors, socketsFit } from './system';
import { TEMPLATES, buildFromTemplate } from './templates';
import { applyFixToBuild } from './store';

describe('R5-7: the back wall must be wide enough for its sockets', () => {
  it('every template fits its sockets (one or two rows as the height allows) and the three mixers read without a socket problem', () => {
    for (const t of TEMPLATES) {
      const b = buildFromTemplate(t.base, t.id);
      const f = socketsFit(b);
      expect([t.id, f.fits]).toEqual([t.id, true]);
      const rear = deriveConnectors(b.system, b.base).filter((c) => c.face === 'rear').map((c) => SOCKET_SIZE[c.connector].w);
      // the width needed is at least half the cut-outs and gaps (two rows), at most all of them (one row)
      if (rear.length) {
        const oneRow = rear.reduce((a, w) => a + w, 0) + (rear.length - 1) * SOCKET_GAP;
        expect(f.rear.neededWidth).toBeLessThanOrEqual(oneRow + 0.01);
        expect(f.rear.neededWidth).toBeGreaterThanOrEqual(oneRow / 2 - SOCKET_GAP);
      }
      expect(validate(resolveBuild(b)).issues.filter((i) => i.ruleId === 'fit.sockets')).toEqual([]);
    }
  });
  it('a narrow body with many sockets is flagged with "wider" and "fewer outputs" fixes that both work', () => {
    const b0 = buildFromTemplate('mixer', 'mix-club');
    const b: Build = { ...b0, chassis: { ...b0.chassis, width: 240, height: 40 } };
    const f = socketsFit(b);
    expect(f.rear.rows).toBe(1);
    expect(f.rear.widthFits).toBe(false);
    const item = validate(resolveBuild(b), { vet: false }).issues.find((i) => i.ruleId === 'fit.sockets')!;
    expect(item.title).toMatch(/do not fit along the back/);
    const labels = (item.fixes ?? []).map((x) => x.label);
    expect(labels[0]).toMatch(/^Make the body \d+ mm wider$/);
    expect(labels).toContain('Fewer outputs');
    const wider = applyFixToBuild(b, item.fixes![0]);
    expect(socketsFit(wider).rear.widthFits).toBe(true);
  });
});

/* ---------- R5-13 and R4-14 ---------- */
import { sanitizeBuild, MAX_SOFTWARE } from './sanitize';
import { allModuleDefs, getModuleDef } from './registry';

describe('R5-13: sanitize checks colours and software, and is idempotent', () => {
  it('a colour param that is not a css hex goes back to its default; a good one stays', () => {
    loadCatalog();
    const def = allModuleDefs().find((d) => d.params.some((p) => p.type === 'color'))!;
    const key = def.params.find((p) => p.type === 'color')!.key;
    const b0 = buildFromTemplate('controller', 'ctl-essentials');
    const m = { id: 'cx', type: def.type, x: 20, y: 20, rot: 0, params: { [key]: 'url(javascript:alert(1))'.repeat(50) } };
    const ok = { id: 'cy', type: def.type, x: 200, y: 20, rot: 0, params: { [key]: '#a0b1c2' } };
    const out = sanitizeBuild({ ...b0, modules: [...b0.modules, m, ok] })!;
    expect(out.modules.find((x) => x.id === 'cx')!.params[key]).toBeUndefined();
    expect(out.modules.find((x) => x.id === 'cy')!.params[key]).toBe('#a0b1c2');
  });
  it('software is a short list of short names', () => {
    const b0 = buildFromTemplate('controller', 'ctl-essentials');
    const out = sanitizeBuild({ ...b0, system: { ...b0.system, software: [...Array.from({ length: 500 }, (_, i) => `app ${i}`), 'x'.repeat(5000), 42 as unknown as string] } })!;
    expect(out.system.software.length).toBeLessThanOrEqual(MAX_SOFTWARE);
    expect(out.system.software.every((v) => typeof v === 'string' && v.length <= 40)).toBe(true);
  });
  it('sanitize twice is sanitize once, also with odd panels and parts off the body (200 random builds)', () => {
    let seed = 7;
    const rnd = (): number => { seed = (seed * 16807) % 2147483647; return seed / 2147483647; };
    const types = ['jog', 'pads', 'single-button', 'single-knob', 'channel-strip', 'crossfader', 'text-display'];
    for (let n = 0; n < 200; n++) {
      const b0 = buildFromTemplate('controller', 'ctl-essentials');
      const W = 200 + Math.round(rnd() * 1200); const D = 120 + Math.round(rnd() * 500);
      const sections = Array.from({ length: 1 + Math.floor(rnd() * 5) }, (_, i) => ({ id: `s${i}`, x: Math.round(rnd() * W) - 20, y: Math.round(rnd() * D) - 20, w: 2 + Math.round(rnd() * W), h: 2 + Math.round(rnd() * D), drop: Math.round(rnd() * 8) - 4 }));
      const modules = Array.from({ length: Math.floor(rnd() * 30) }, (_, i) => ({ id: `r${i}`, type: types[i % types.length], x: Math.round(rnd() * (W + 400)) - 200, y: Math.round(rnd() * (D + 300)) - 150, rot: 0, params: {}, deck: 1 + (i % 2), channel: 1 + (i % 3) }));
      const once = sanitizeBuild({ ...b0, chassis: { ...b0.chassis, width: W, depth: D, sections }, modules });
      if (!once) continue;
      const twice = sanitizeBuild(JSON.parse(JSON.stringify(once)));
      expect(JSON.stringify(twice), `build ${n}`).toBe(JSON.stringify(once));
    }
  }, 60000);
});

describe('R4-14: a real unit with most of its parts gone is no longer "in the style of" it', () => {
  let recs: LibraryRecord[] = [];
  beforeAll(async () => { loadCatalog(); recs = await loadLibraryRecords(); });
  it('inspiredBy is cleared, with a note, when fewer than a third of the original parts remain; undo brings it back', () => {
    const b = buildRecord(recs.find((r) => r.i === 'rane-performer')!).build;
    const s = store9.getState;
    s().startFrom(b);
    expect(s().build.inspiredBy).toBeDefined();
    const ids = s().build.modules.map((m) => m.id);
    for (const id of [...ids].reverse()) {
      s().removeModule(id);
      if (!s().build.inspiredBy) break;
    }
    const left = s().build.modules.filter((m) => ids.includes(m.id)).length;
    expect(left * 3).toBeLessThan(ids.length);
    expect(left * 3).toBeGreaterThanOrEqual(ids.length - 3);
    expect(s().build.inspiredBy).toBeUndefined();
    expect(s().build.handArranged).toBe(true);
    expect(s().lastLayout?.message).toMatch(/^No longer in the style of the .+: fewer than a third of its parts are left/);
    s().undo();
    expect(s().build.inspiredBy).toBeDefined();
  });
});

/* ---------- round 8 leftovers ---------- */
describe('leftovers: old jog settings are upgraded where builds come in', () => {
  let recs: LibraryRecord[] = [];
  beforeAll(async () => { loadCatalog(); recs = await loadLibraryRecords(); });
  it('templates, startFrom and loadBuild give jogs a real centre display and no old `center`; "Nothing" removes it', () => {
    for (const t of TEMPLATES) for (const m of buildFromTemplate(t.base, t.id).modules) expect(m.params.center, `${t.id} ${m.type}`).toBeUndefined();
    const rec = recs.find((r) => r.i === 'alphatheta-cdj-3000x') ?? recs.find((r) => buildRecord(r).build.modules.some((m) => m.params.center !== undefined))!;
    let raw = buildRecord(rec).build;
    // round 10: the library is upgraded at conversion time, so a unit may no longer carry the old setting: give it one
    if (!raw.modules.some((m) => m.type === 'jog' && m.params.center !== undefined)) raw = { ...raw, modules: raw.modules.map((m) => (m.type === 'jog' ? { ...m, params: { ...m.params, center: 'lcd' } } : m)) };
    const jog0 = raw.modules.find((m) => m.type === 'jog' && m.params.center !== undefined)!;
    expect(jog0).toBeDefined();
    const s = store9.getState;
    s().startFrom(raw);
    const jog = s().build.modules.find((m) => m.type === 'jog' && m.deck === jog0.deck)!;
    expect(jog.params.center).toBeUndefined();
    if (jog0.params.center !== 'none') expect(jog.params.display).toBeDefined();
    s().setModuleParam(jog.id, 'display', 'none');
    const prim = resolveBuild(s().build).primitives.find((p) => p.moduleId === jog.id && p.prim.kind === 'jog')?.prim;
    expect(prim).toBeDefined();
    expect(jogDisplay(prim as Parameters<typeof jogDisplay>[0])).toBeNull();
    s().loadBuild(raw);
    expect(s().build.modules.find((m) => m.type === 'jog' && m.deck === jog0.deck)!.params.center).toBeUndefined();
  });
});

import { previewParamChange } from './room';
describe('leftovers: the make-room toast quotes the same price as the tile', () => {
  it('bigger jogs on the essentials controller: message price = preview priceDelta', () => {
    store9.getState().newBuild('controller', 'ctl-essentials');
    const s = store9.getState;
    const before = s().build;
    const ids = before.modules.filter((m) => m.type === 'jog').map((m) => m.id);
    const pre = previewParamChange(before, ids, 'size', '7in');
    s().setParamMakingRoom(ids, 'size', '7in');
    const msg = s().lastLayout?.message ?? '';
    const said = /([+\u2212])\$([\d,]+) est\./.exec(msg);
    expect(said, msg).not.toBeNull();
    expect(Number(said![2].replace(/,/g, '')) * (said![1] === '+' ? 1 : -1)).toBe(Math.round(pre.priceDelta));
    expect(pre.note).toContain(`$${Math.round(Math.abs(pre.priceDelta)).toLocaleString('en-US')} est.`);
  });
});

describe('leftovers: no status word says "issue"', () => {
  let recs: LibraryRecord[] = [];
  beforeAll(async () => { loadCatalog(); recs = await loadLibraryRecords(); });
  it('templates, a third of the library and broken variants: status, headline, summary, titles and fix labels', () => {
    const builds: Build[] = TEMPLATES.map((t) => buildFromTemplate(t.base, t.id));
    for (const rec of recs.filter((_, i) => i % 3 === 0)) builds.push(buildRecord(rec).build);
    for (const b of builds.slice(0, 40)) builds.push({ ...b, modules: b.modules.filter((_, i) => i % 2 === 0), inspiredBy: undefined });
    const said: string[] = [];
    for (const b of builds) {
      const v = validate(resolveBuild(b), { vet: false });
      const w = checkWords(v);
      for (const text of [w.headline, w.counts, w.line, w.status, ...v.limits, ...v.issues.flatMap((i) => [i.title, ...(i.fixes ?? []).map((f) => f.label)]), ...v.checklist.map((c) => c.label)]) {
        if (/\bissues?\b/i.test(text)) said.push(`${b.name}: ${text}`);
      }
    }
    expect(said).toEqual([]);
  }, 60000);
});

import { platterWords } from './describe';
import { jogDisplay } from './catalog/deck/jog';
import { buildSearchIndex, searchBuild } from './search';
describe('leftovers: honest platter sizes and part names in search', () => {
  it('a 332 mm platter is a 12 inch platter, never "13 inch"; odd sizes read in mm', () => {
    expect(platterWords(332)).toBe('12 inch platter (332 mm)');
    expect(platterWords(280)).toBe('10 inch platter (280 mm)');
    expect(platterWords(200)).toBe('7 inch platter (200 mm)');
    expect(platterWords(240)).toBe('240 mm platter');
    const t = buildFromTemplate('turntable', 'tt-direct');
    const text = JSON.stringify(validate(resolveBuild(t), { vet: false }));
    expect(text).not.toMatch(/13 inch/);
  });
  it('every setting found in search names its part as the subtitle', () => {
    const b = buildFromTemplate('controller', 'ctl-essentials');
    const hits = searchBuild(buildSearchIndex(b), 'colour').filter((h) => h.kind === 'setting' && h.moduleId && b.modules.some((m) => m.id === h.moduleId));
    expect(hits.length).toBeGreaterThan(0);
    for (const h of hits) {
      const m = b.modules.find((x) => x.id === h.moduleId)!;
      expect(h.subtitle).toContain(getModuleDef(m.type)!.name);
    }
  });
});
