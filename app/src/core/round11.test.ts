/**
 * Round 11 (CORE11): guide choices that silently break the build, engravings that sit on sockets, artwork prices.
 */
import { beforeAll, describe, expect, it, vi } from 'vitest';
import { loadCatalog } from './catalog';
import { buildRecord, loadLibraryRecords } from './library';
import type { LibraryRecord } from './library';
import { resolveBuild } from './resolve';
import { validate } from './rules';
import { useBuilder } from './store';
import { buildFromTemplate } from './templates';
import type { BaseKind, Build, ParamDef, ParamValue } from './types';
import { FLOWS } from '../ui/guide/flows';
import { surfaceInfo, surfacesOf } from './defaults';
import { getModuleDef } from './registry';
import { CLEAR_GAP, clearSpotOn, engravingCovers, socketStrip, stripSocketWidth } from './spots';
import { deriveConnectors, socketRows, socketsFit } from './system';
import { COST } from './pricing/costTable';
import { priceBuild } from './pricing/engine';

vi.mock('../ui/Toast', async (importOriginal) => {
  const real = await importOriginal<typeof import('../ui/Toast')>();
  return { ...real, showUndoToast: () => undefined };
});
const { applyChoice, previewChoice } = await import('../ui/guide/sizing');

/** errors and warnings by id, with their titles */
const loud = (b: Build): Map<string, string> => new Map(validate(resolveBuild(b), { vet: false }).issues.filter((i) => i.severity !== 'info').map((i) => [i.id, i.title]));
const layoutIds = (b: Build): Set<string> => new Set(validate(resolveBuild(b), { vet: false }).issues.filter((i) => i.severity !== 'info' && (i.category === 'fit' || i.category === 'ergonomics')).map((i) => i.id));
/** what the walk saw, for the report: taps that say "No room", taps whose tile names a problem first */
const seen = { refused: [] as string[], warned: [] as string[] };

interface Tap { start: string; chapter: string; type: string; key: string; value: ParamValue; label: string }

/** every tile of every part chapter of the build's flow, as ChapterView and PartChoices show them */
function tilesOf(b: Build): Array<{ chapter: string; type: string; ids: string[]; p: ParamDef; values: Array<[ParamValue, string]> }> {
  const r = resolveBuild(b);
  const out: ReturnType<typeof tilesOf> = [];
  for (const ch of FLOWS[b.base].chapters) {
    for (const [type, keys] of Object.entries(ch.choices)) {
      const mods = r.modules.filter((m) => m.def.type === type);
      if (mods.length === 0) continue;
      const first = mods[0];
      for (const k of keys) {
        const p = first.def.params.find((x) => x.key === k);
        if (!p || (p.visibleIf && !p.visibleIf.in.includes(first.params[p.visibleIf.key]))) continue;
        let values: Array<[ParamValue, string]> = [];
        if (p.type === 'select') values = (p.options ?? []).map((o) => [o.value, o.label]);
        else if (p.type === 'toggle') values = [[!(first.params[k] ?? p.default), `${p.label} ${first.params[k] ?? p.default ? 'off' : 'on'}`]];
        values = values.filter(([v]) => v !== (first.params[k] ?? p.default));
        if (values.length) out.push({ chapter: ch.id, type, ids: mods.map((m) => m.placed.id), p, values });
      }
    }
  }
  return out;
}

/** taps every tile once from `start` and lists the taps that added an error or warning the tile did not name first */
function silentBreaks(name: string, start: Build): { taps: number; silent: string[] } {
  const before = loud(start);
  const beforeLayout = layoutIds(start);
  const silent: string[] = [];
  let taps = 0;
  for (const t of tilesOf(start)) {
    for (const [value, label] of t.values) {
      taps++;
      const tap: Tap = { start: name, chapter: t.chapter, type: t.type, key: t.p.key, value, label };
      const pv = previewChoice(start, t.ids, t.p.key, value);
      useBuilder.setState({ build: start, past: [], future: [] });
      applyChoice(t.ids, t.p.key, value);
      const after = useBuilder.getState().build;
      if (!pv.fits) {
        // the tile is disabled and says "No room": a tap changes nothing
        if (after !== start) silent.push(`${fmt(tap)}: refused on the tile but the tap changed the build`);
        seen.refused.push(fmt(tap));
        continue;
      }
      // a choice never leaves a new layout problem, said or not
      const newLayout = [...layoutIds(after)].filter((id) => !beforeLayout.has(id));
      if (newLayout.length) silent.push(`${fmt(tap)}: new layout problem ${newLayout.join(', ')}`);
      if (pv.newIssues.length) seen.warned.push(`${fmt(tap)}: ${pv.newIssues.join('; ')}`);
      const added = [...loud(after)].filter(([id]) => !before.has(id));
      const unsaid = added.filter(([, title]) => !pv.newIssues.includes(title));
      if (unsaid.length) silent.push(`${fmt(tap)}: ${unsaid.map(([id, title]) => `${id} (${title})`).join('; ')}`);
    }
  }
  return { taps, silent };
}
const fmt = (t: Tap): string => `${t.start} > ${t.chapter} > ${t.type}.${t.key} = ${String(t.value)} (${t.label})`;

describe('round 11: no guide choice breaks the build without saying so', () => {
  let recs: LibraryRecord[] = [];
  beforeAll(async () => { loadCatalog(); recs = await loadLibraryRecords(); });

  it('every option of every chapter, on every base starter and three real units', () => {
    const starts: Array<[string, Build]> = (Object.keys(FLOWS) as BaseKind[]).map((base) => [`${base} starter`, buildFromTemplate(base)]);
    for (const id of ['rane-performer', 'pioneer-dj-ddj-flx4', 'pioneer-dj-cdj-3000']) {
      const rec = recs.find((r) => r.i === id);
      expect(rec, id).toBeTruthy();
      starts.push([id, buildRecord(rec!).build]);
    }
    const all: string[] = [];
    let taps = 0;
    for (const [name, b] of starts) {
      const r = silentBreaks(name, b);
      taps += r.taps;
      all.push(...r.silent);
    }
    expect(taps).toBeGreaterThan(200);
    // what the walk saw (run with ROUND11_LIST=1 to print it): every tile that names a problem first, every "No room"
    if (import.meta.env?.ROUND11_LIST) console.log(JSON.stringify({ taps, ...seen }, null, 1));
    expect(all).toEqual([]);
  }, 240000);
});

/* ------------------------------------------------------------------ */
/* 2. engravings never sit on sockets, wall parts or controls           */
/* ------------------------------------------------------------------ */

describe('round 11: engravings keep clear of sockets and controls on every surface', () => {
  let recs: LibraryRecord[] = [];
  beforeAll(async () => { loadCatalog(); recs = await loadLibraryRecords(); });
  const st = () => useBuilder.getState();
  const hidden = (b: Build) => validate(resolveBuild(b), { vet: false }).issues.filter((i) => i.ruleId === 'fit.engraving-hidden');
  const unit = (id: string): Build => buildRecord(recs.find((r) => r.i === id)!).build;

  it('the socket strips are where the 3D scene draws them (same width as three/textures)', async () => {
    const { socketsNaturalWidth } = await import('../three/textures');
    for (const b of [buildFromTemplate('controller'), buildFromTemplate('mixer'), buildFromTemplate('player'), unit('rane-performer'), unit('pioneer-dj-cdj-3000')]) {
      for (const face of ['front', 'rear'] as const) {
        const list = deriveConnectors(b.system, b.base).filter((c) => c.face === face);
        const strip = socketStrip(b, face);
        if (!list.length) { expect(strip).toBeNull(); continue; }
        const ch = b.chassis; const maxW = Math.max(60, ch.width - ch.corner * 2 - 10);
        const rows = socketsFit(b)[face].rows === 2 && list.length > 1 ? 2 : 1;
        // FIX14: two rows are as wide as the widest row of core `socketRows` (the split the 3D strip draws); three's
        // `socketsNaturalWidth` still sizes a two-row strip by the round 10 half split until UI14 moves it over
        const cap = face === 'rear' && maxW > 260 ? maxW - 40 : maxW;
        const widest = Math.max(...[0, 1].map((r) => socketRows(b, face).slots.filter((x) => x.row === r).reduce((a, x) => a + stripSocketWidth(x.connector), 0)));
        const w = rows === 2 ? Math.round(Math.min(cap, Math.max(80, widest * 1.25))) : Math.round(socketsNaturalWidth(list, cap, rows));
        expect(strip!.w - (face === 'rear' && maxW - w >= 40 ? 20 : 0), `${b.name} ${face}`).toBe(w);
        // the rear strip is centred; the front strip ends 14 mm inside the right-hand corner
        if (face === 'rear') expect(strip!.x + w / 2).toBeCloseTo(ch.width / 2, 5);
        else expect(strip!.x + strip!.w).toBeCloseTo(ch.width - ch.corner - 14, 5);
      }
    }
  });

  it('text on the back wall over the sockets is flagged, and the fix moves it to a clear spot', () => {
    const b0 = buildFromTemplate('controller');
    const strip = socketStrip(b0, 'rear')!;
    const e = { id: 'e1', text: 'DJ KAI', surface: 'rear' as const, x: strip.x + strip.w / 2, y: b0.chassis.height / 2, size: 8, rot: 0, font: 'sans' as const, style: 'inlay' as const, color: '#f2f2f5', letterSpacing: 0.12 };
    const b = { ...b0, engravings: [e] };
    const [issue] = hidden(b);
    expect(issue.title).toBe('"DJ KAI" sits on the sockets');
    expect(issue.fix?.label).toBe('Move it to a clear spot');
    useBuilder.setState({ build: b, past: [], future: [] });
    st().applyFix(issue.fix!);
    const after = st().build;
    expect(hidden(after)).toEqual([]);
    expect(engravingCovers(after, after.engravings[0])).toEqual([]);
    expect(after.engravings[0].surface).toBe('rear');
  });

  it('text on a jog over its centre screen, and on the front wall over a front part, is flagged and fixed', () => {
    const b0 = unit('rane-performer');
    const jog = b0.modules.find((m) => m.type === 'jog')!;
    const face = surfaceInfo(b0, { part: jog.id })!;
    const onJog = { id: 'j1', text: 'SPIN', surface: { part: jog.id }, x: face.w / 2, y: face.h / 2, size: 8, rot: 0, font: 'sans' as const, style: 'inlay' as const, color: '#f2f2f5', letterSpacing: 0.12 };
    const front = b0.modules.find((m) => m.face === 'front');
    const engravings: Build['engravings'] = [onJog];
    if (front) {
      const fb = resolveBuild(b0).modules.find((m) => m.placed.id === front.id)!.bounds;
      engravings.push({ ...onJog, id: 'f1', text: 'FRONT', surface: 'front', x: fb.x + fb.w / 2, y: Math.min(fb.y + fb.h / 2, b0.chassis.height - 6), size: 6 });
    }
    const b = { ...b0, engravings };
    const issues = hidden(b);
    expect(issues.map((i) => i.title)).toEqual(['"SPIN" sits on the centre display', ...(front ? [`"FRONT" sits on ${getModuleDef(front.type)!.name}`] : [])]);
    useBuilder.setState({ build: b, past: [], future: [] });
    for (const i of issues) st().applyFix(i.fix!);
    expect(hidden(st().build)).toEqual([]);
  });

  it('text on the front wall over a part moved there (mic or headphones) is flagged, and new text lands beside it', () => {
    useBuilder.setState({ build: buildFromTemplate('controller'), past: [], future: [] });
    const had = new Set(st().build.modules.map((m) => m.id));
    st().addModule('headphones', { face: 'front' });
    const hp = st().build.modules.find((m) => !had.has(m.id))!;
    expect(hp.face).toBe('front');
    const b0 = st().build;
    const fb = resolveBuild(b0).modules.find((m) => m.placed.id === hp.id)!.bounds;
    const e = { id: 'f1', text: 'FRONT', surface: 'front' as const, x: fb.x + fb.w / 2, y: fb.y + fb.h / 2, size: 6, rot: 0, font: 'sans' as const, style: 'inlay' as const, color: '#f2f2f5', letterSpacing: 0.12 };
    const [issue] = hidden({ ...b0, engravings: [e] });
    expect(issue.title).toBe(`"FRONT" sits on ${getModuleDef(hp.type)!.name}`);
    expect(issue.moduleIds).toEqual([hp.id]);
    const id = st().addEngraving({ text: 'FRONT', surface: 'front', x: e.x, y: e.y });
    const placed = st().build.engravings.find((x) => x.id === id)!;
    expect(engravingCovers(st().build, placed)).toEqual([]);
    expect(Math.abs(placed.x - e.x)).toBeLessThan(fb.w / 2 + 60);
  });

  it('adding or moving text to any surface lands on its nearest clear spot (three units and every starter)', () => {
    const starts = [...(Object.keys(FLOWS) as BaseKind[]).map((base) => buildFromTemplate(base)), unit('rane-performer'), unit('pioneer-dj-ddj-flx4'), unit('pioneer-dj-cdj-3000')];
    const bad: string[] = [];
    let checked = 0;
    for (const b of starts) {
      useBuilder.setState({ build: b, past: [], future: [], selectedEngravingId: null });
      const top = st().addEngraving({ text: 'DJ KAI' });
      for (const s of surfacesOf(st().build)) {
        // straight onto the surface, centred (or at the middle of the sockets on a wall)
        const strip = s.kind === 'wall' ? socketStrip(st().build, s.id as 'front' | 'rear') : null;
        const id = st().addEngraving({ text: 'DJ KAI', surface: s.surface, ...(strip ? { x: strip.x + strip.w / 2, y: s.h / 2 } : {}) });
        st().moveEngravingToSurface(top, s.surface);
        for (const eid of [id, top]) {
          const e = st().build.engravings.find((x) => x.id === eid)!;
          checked++;
          const over = engravingCovers(st().build, e);
          // a surface too small for the text anywhere clear keeps it, and the check says so with a fix (or none)
          if (over.length && clearSpotOn(st().build, s.surface, 10, 6, undefined, { engravings: false })) bad.push(`${b.name} ${s.label}: ${over.map((o) => o.label).join(', ')}`);
        }
        st().moveEngravingToSurface(top, 'top');
        st().removeEngraving(id);
      }
    }
    expect(checked).toBeGreaterThan(40);
    expect(bad).toEqual([]);
  });

  it('clearSpotOn: the point itself when clear, null when nothing fits', () => {
    const b = buildFromTemplate('controller');
    expect(clearSpotOn(b, 'left', 20, 8, { x: 50, y: 20 })).toEqual({ x: 50, y: 20 });
    expect(clearSpotOn(b, 'left', 5000, 8)).toBeNull();
    const strip = socketStrip(b, 'rear')!;
    const spot = clearSpotOn(b, 'rear', 40, 8, { x: strip.x + strip.w / 2, y: 10 })!;
    expect(spot.x + 20 <= strip.x - CLEAR_GAP + 0.01 || spot.x - 20 >= strip.x + strip.w + CLEAR_GAP - 0.01).toBe(true);
  });
});

/* ------------------------------------------------------------------ */
/* 3. prices: own picture skin, picture engravings, the jog table       */
/* ------------------------------------------------------------------ */

describe('round 11: artwork prices and the knowledge/07 jog table', () => {
  beforeAll(() => { loadCatalog(); });
  const lines = (b: Build) => priceBuild(resolveBuild(b)).lines;
  const pic = (over: Partial<Build['engravings'][number]>): Build['engravings'][number] => ({ id: 'p1', text: 'My logo with a long name', x: 100, y: 20, size: 20, rot: 0, font: 'sans', style: 'engraved', color: '#ffffff', letterSpacing: 0, art: 'art-abc123', ...over });

  it('an artwork skin is a UV print priced by the top panel area; no picture, no line', () => {
    const b = buildFromTemplate('controller');
    const area = (b.chassis.width * b.chassis.depth) / 100;
    const withArt = { ...b, chassis: { ...b.chassis, skin: { ...b.chassis.skin, pattern: 'artwork' as const, art: 'art-abc123' } } };
    const line = lines(withArt).find((l) => l.id === 'finish:artwork-skin')!;
    expect(line.label).toBe('Your picture, UV printed on the top panel');
    expect(line.cost).toBeCloseTo(COST.chassis.artworkSkin.setup + COST.chassis.artworkSkin.perCm2 * area, 1);
    expect(lines(withArt).some((l) => l.id === 'finish:skin')).toBe(false);
    const noArt = { ...b, chassis: { ...b.chassis, skin: { ...b.chassis.skin, pattern: 'artwork' as const } } };
    expect(lines(noArt).some((l) => l.id.startsWith('finish:artwork') || l.id === 'finish:skin')).toBe(false);
    // a bigger top costs more
    const big = { ...withArt, chassis: { ...withArt.chassis, width: withArt.chassis.width + 200 } };
    expect(lines(big).find((l) => l.id === 'finish:artwork-skin')!.cost).toBeGreaterThan(line.cost);
  });

  it('a picture engraving is priced by style, never by the letters of its name', () => {
    const b = buildFromTemplate('controller');
    const P = COST.chassis.engraving.picture; const setup = COST.chassis.engraving.setup;
    for (const [style, label] of [['engraved', 'Your picture, laser-cut'], ['inlay', 'Your picture, laser-cut'], ['printed', 'Your picture, UV printed']] as const) {
      const ls = lines({ ...b, engravings: [pic({ style })] });
      const line = ls.find((l) => l.id === 'finish:engraving-art')!;
      expect(line.label).toBe(label);
      expect(line.cost).toBeCloseTo(setup + P[style], 2);
      expect(ls.some((l) => l.id === 'finish:engraving')).toBe(false);
    }
    // with text as well: the set-up is paid once (by the text), a picture on another surface adds that surface's set-up
    const both = lines({ ...b, engravings: [pic({ surface: 'front' }), { ...pic({ id: 't1' }), art: undefined, text: 'KAI' }] });
    expect(both.find((l) => l.id === 'finish:engraving')!.cost).toBeCloseTo(setup + COST.chassis.engraving.perChar * 3, 2);
    expect(both.find((l) => l.id === 'finish:engraving-art')!.cost).toBeCloseTo(P.engraved + COST.chassis.engraving.extraSurface, 2);
    const two = lines({ ...b, engravings: [pic({}), pic({ id: 'p2', style: 'printed' })] }).find((l) => l.id === 'finish:engraving-art')!;
    expect(two).toMatchObject({ qty: 2, label: 'Your pictures, laser-cut and printed' });
  });

  it('knowledge/07 §3.5 quotes the jog cost table as it is', async () => {
    const doc = (await import('../../../knowledge/07-pricing-and-costs.md?raw')).default as string;
    const row = (key: string): string[] => {
      const line = doc.split('\n').find((l: string) => l.startsWith(`| \`${key}\``))!;
      expect(line, key).toBeTruthy();
      return line.split('|').map((c: string) => c.trim());
    };
    const nums = (cell: string): number[] => (cell.match(/[−-]?\d+(?:\.\d+)?/g) ?? []).map((v) => Number(v.replace('−', '-')));
    const asm = row('jog.assembly');
    expect(nums(asm[1])).toEqual(COST.jog.assembly.map((p) => p.diameter));
    expect(nums(asm[2])).toEqual(COST.jog.assembly.map((p) => p.cost));
    for (const k of ['top', 'side', 'ring', 'center', 'rim'] as const) {
      const r = row(`jog.${k}.*`);
      const keys = r[1].replace(/^`[^`]+`\s*/, '').split(' / ').map((x) => x.trim());
      expect(nums(r[2]), k).toEqual(keys.map((x) => (COST.jog[k] as Record<string, number>)[x]));
    }
    expect(nums(row('jog.motorized')[2])).toEqual([COST.jog.motorized, COST.jog.torqueLow]);
    expect(nums(row('jog.tensionAdjust')[2])).toEqual([COST.jog.tensionAdjust]);
    expect(nums(row('artworkSkin')[2])).toEqual([COST.chassis.artworkSkin.setup, COST.chassis.artworkSkin.perCm2]);
    const P3 = COST.chassis.engraving.picture;
    expect(nums(row('engraving.picture')[2]).slice(0, 3)).toEqual([P3.engraved, P3.inlay, P3.printed]);
  });
});
