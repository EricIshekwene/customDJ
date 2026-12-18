/**
 * Round 12 (ART12): what an engraving keeps clear of, for logos (R6-2: a logo is as wide as its picture), the
 * round 11 likeness details on the walls (R6-3) and the faces of a jog (R10-4).
 */
import { beforeAll, describe, expect, it } from 'vitest';
import { loadCatalog } from './catalog';
import { surfaceInfo } from './defaults';
import { flagshipToBuild } from './library/flagship';
import { resolveBuild } from './resolve';
import { validate } from './rules';
import { engravingBox, engravingCovers, likenessObstacles, socketStrip, surfaceObstacles, clearSpotOn } from './spots';
import { engravingFootprint, useBuilder } from './store';
import { buildFromTemplate } from './templates';
import type { Build, Engraving } from './types';
import performer from '../../../tools/library/flagships/controllers/rane-performer.json';
import four from '../../../tools/library/flagships/controllers/rane-four.json';

type F = Parameters<typeof flagshipToBuild>[0];
const ART = 'art-0000000000000a';
const logo = (over: Partial<Engraving> = {}): Engraving => ({
  id: 'logo1', text: 'Logo', x: 100, y: 20, size: 20, rot: 0, font: 'sans', style: 'printed', color: '#ffffff', letterSpacing: 0.12, art: ART, artAspect: 4, ...over,
});
const overlap = (a: { x: number; y: number; w: number; h: number }, b: { x: number; y: number; w: number; h: number }): number =>
  Math.max(0, Math.min(a.x + a.w, b.x + b.w) - Math.max(a.x, b.x)) * Math.max(0, Math.min(a.y + a.h, b.y + b.h) - Math.max(a.y, b.y));
const hidden = (b: Build) => validate(resolveBuild(b), { vet: false }).issues.filter((i) => i.ruleId === 'fit.engraving-hidden');

beforeAll(() => { loadCatalog(); });

describe('R6-2: a logo is as wide as its picture', () => {
  it('its box is its height by height x artAspect, turned with it; an old logo without one is square', () => {
    expect(engravingBox(logo())).toEqual({ x: 60, y: 10, w: 80, h: 20 });
    const turned = engravingBox(logo({ rot: 90 }));
    expect(turned.w).toBeCloseTo(20, 6); expect(turned.h).toBeCloseTo(80, 6);
    expect(engravingBox(logo({ artAspect: undefined }))).toEqual({ x: 90, y: 10, w: 20, h: 20 });
    // the store's footprint is the same box (not the box of its stand-in name)
    expect(engravingFootprint(logo())).toEqual(engravingBox(logo()));
  });

  it('a 4:1 logo moved to the back wall of the controller starter clears the socket strip; one put over it is flagged', () => {
    const b0 = buildFromTemplate('controller');
    const strip = socketStrip(b0, 'rear')!;
    const e = logo({ size: 12 });
    useBuilder.setState({ build: { ...b0, engravings: [e] }, past: [], future: [] });
    expect(useBuilder.getState().moveEngravingToSurface(e.id, 'rear', { x: strip.x + strip.w / 2, y: b0.chassis.height / 2 })).toBe(true);
    const moved = useBuilder.getState().build.engravings[0];
    expect(moved.surface).toBe('rear');
    expect(overlap(engravingBox(moved), strip)).toBe(0);
    expect(hidden(useBuilder.getState().build)).toEqual([]);
    // the same logo forced over the strip: flagged, with a fix that clears it
    const over = { ...moved, x: strip.x - 20, y: b0.chassis.height / 2 };
    expect(overlap(engravingBox(over), strip)).toBeGreaterThan(0);
    const [issue] = hidden({ ...b0, engravings: [over] });
    expect(issue.title).toBe('Your logo sits on the sockets');
    useBuilder.setState({ build: { ...b0, engravings: [over] }, past: [], future: [] });
    useBuilder.getState().applyFix(issue.fix!);
    expect(hidden(useBuilder.getState().build)).toEqual([]);
  });

  it('a new 4:1 logo on the top panel lands clear of every part', () => {
    const b0 = buildFromTemplate('controller');
    useBuilder.setState({ build: b0, past: [], future: [] });
    useBuilder.getState().addEngraving({ text: 'Logo', art: ART, artAspect: 4, size: 18, style: 'printed' });
    const b = useBuilder.getState().build;
    const e = b.engravings[b.engravings.length - 1];
    const box = engravingBox(e);
    expect(box.w).toBeCloseTo(e.size * 4, 6);
    for (const m of resolveBuild(b).modules) expect(overlap(box, m.bounds), m.def.name).toBe(0);
    expect(hidden(b)).toEqual([]);
  });
});

describe('R6-3: the round 11 likeness details on the walls', () => {
  const perf = (): Build => flagshipToBuild(performer as unknown as F);
  const rane4 = (): Build => flagshipToBuild(four as unknown as F);

  it('Performer: text under an end cap is flagged; text on a rib panel is not (it is drawn on the ribs)', () => {
    const b = perf();
    const caps = likenessObstacles(b, 'front').filter((o) => o.label === 'the end cap');
    expect(caps).toHaveLength(2);
    expect(likenessObstacles(b, 'left').filter((o) => o.label === 'the end cap')).toHaveLength(2);
    const atEnd: Engraving = { ...logo(), art: undefined, artAspect: undefined, id: 't1', text: 'KAI', surface: 'front', x: 12, y: b.chassis.height / 2, size: 8, style: 'inlay' };
    expect(engravingCovers(b, atEnd).map((o) => o.label)).toContain('the end cap');
    // the middle of the left deck front (ribbed, no part there): clear
    const onRibs = { ...atEnd, x: 214.75 };
    expect(engravingCovers(b, onRibs)).toEqual([]);
    // wedge feet: no brackets, no end caps in the way
    const wedge = { ...b, chassis: { ...b.chassis, feet: 'wedge' as const } };
    expect(likenessObstacles(wedge, 'front').filter((o) => o.label === 'the end cap')).toHaveLength(0);
  });

  it('Rane Four: the lit strip and the framed plates are obstacles, and new text lands clear of them', () => {
    const b = rane4();
    const obs = likenessObstacles(b, 'front');
    expect(obs.filter((o) => o.label === 'the light strip')).toHaveLength(1);
    expect(obs.filter((o) => o.label === 'the front plate')).toHaveLength(2);
    const plate = obs.find((o) => o.label === 'the front plate')!;
    const e: Engraving = { ...logo(), art: undefined, artAspect: undefined, id: 't2', text: 'KAI', surface: 'front', x: plate.x + 4, y: plate.y + plate.h / 2, size: 6, style: 'inlay' };
    expect(engravingCovers(b, e).map((o) => o.label)).toContain('the front plate');
    const spot = clearSpotOn(b, 'front', engravingBox(e).w, engravingBox(e).h, { x: e.x, y: e.y }, { except: e.id });
    expect(spot).not.toBeNull();
    expect(engravingCovers(b, { ...e, ...spot! })).toEqual([]);
  });
});

describe('R10-4: a jog face keeps its centre display, marker and buttons clear', () => {
  it('the centre display and the position marker are obstacles; the nearest clear spot to the middle is off both', () => {
    const b0 = buildFromTemplate('controller');
    const jog = b0.modules.find((m) => m.type === 'jog')!;
    const b: Build = { ...b0, modules: b0.modules.map((m) => (m.id === jog.id ? { ...m, params: { ...m.params, display: 'screen-round', displaySize: 40, marker: 'sticker' } } : m)) };
    const face = surfaceInfo(b, { part: jog.id })!;
    const obs = surfaceObstacles(b, { part: jog.id });
    const disp = obs.find((o) => o.kind === 'display')!;
    const mark = obs.find((o) => o.label === 'the position marker')!;
    expect(disp).toBeTruthy();
    expect(mark).toBeTruthy();
    // the sticker sits at 12 o'clock, 85 % of the way out
    expect(mark.x + mark.w / 2).toBeCloseTo(face.w / 2, 3);
    expect(face.h / 2 - (mark.y + mark.h / 2)).toBeCloseTo(face.w / 2 * 0.85, 3);
    const e: Engraving = { ...logo(), art: undefined, artAspect: undefined, id: 'j1', text: 'SPIN', surface: { part: jog.id }, x: face.w / 2, y: face.h / 2, size: 6, style: 'inlay' };
    expect(engravingCovers(b, e).map((o) => o.label)).toContain('the centre display');
    const box = engravingBox(e);
    const spot = clearSpotOn(b, { part: jog.id }, box.w, box.h, { x: e.x, y: e.y }, { except: e.id })!;
    expect(spot).not.toBeNull();
    expect(engravingCovers(b, { ...e, ...spot })).toEqual([]);
    // a new engraving asked for at the middle of the wheel lands off the display
    useBuilder.setState({ build: b, past: [], future: [] });
    useBuilder.getState().addEngraving({ text: 'SPIN', surface: { part: jog.id }, x: face.w / 2, y: face.h / 2, size: 6 });
    const after = useBuilder.getState().build;
    expect(engravingCovers(after, after.engravings[after.engravings.length - 1])).toEqual([]);
  });
});

describe('FIX14: the two-row socket strip is as wide as core socketRows splits it', () => {
  it('engravings keep clear of the strip the 3D draws: the widest row of socketRows, measured as the strip draws it', async () => {
    const { buildFromLibrary } = await import('./library');
    const { deriveConnectors, socketRows, socketsFit } = await import('./system');
    const { stripSocketWidth } = await import('./spots');
    const builds: Array<[string, Build]> = [
      ['mix-club', buildFromTemplate('mixer', 'mix-club')],
      ['mix-rotary', buildFromTemplate('mixer', 'mix-rotary')],
      ['allen-heath-xone-92', await buildFromLibrary('allen-heath-xone-92')],
      ['pioneer-dj-djm-900nxs2', await buildFromLibrary('pioneer-dj-djm-900nxs2')],
    ];
    let differs = 0;
    for (const [name, b] of builds) {
      expect(socketsFit(b).rear.rows, name).toBe(2);
      const split = socketRows(b, 'rear');
      const rows = [0, 1].map((r) => split.slots.filter((s) => s.row === r).reduce((a, s) => a + stripSocketWidth(s.connector), 0));
      const widest = Math.max(...rows);
      const ch = b.chassis;
      const maxW = Math.max(60, ch.width - Math.max(0, ch.corner) * 2 - 10);
      const cap = maxW > 260 ? maxW - 40 : maxW;
      const w = Math.round(Math.min(cap, Math.max(80, widest * 1.25)));
      expect(socketStrip(b, 'rear')!.w, name).toBe(w + (maxW - w >= 40 ? 20 : 0));
      // the round 10 split (the first sockets up to half the width) gave another width on some of these walls
      const list = deriveConnectors(b.system, b.base).filter((c) => c.face === 'rear');
      const total = list.reduce((a, s) => a + stripSocketWidth(s), 0);
      let acc = 0;
      for (const s of list) { if (acc + stripSocketWidth(s) / 2 > total / 2) break; acc += stripSocketWidth(s); }
      if (Math.abs(Math.max(acc, total - acc) - widest) > 0.5) differs++;
    }
    expect(differs).toBeGreaterThan(0);
  });
});
