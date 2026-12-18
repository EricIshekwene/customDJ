/**
 * Round 8: engraving surfaces (core/BODY.md "Engraving surfaces").
 */
import { beforeEach, describe, expect, it } from 'vitest';
import { loadCatalog } from './catalog';
import {
  BODY_SURFACES, clampToSurface, engravingLimits, engravingSizeLimits, partSurface, surfaceFrame, surfaceFromId, surfaceId, surfaceInfo,
  surfaceOf, surfaceSize, surfacesOf,
} from './defaults';
import { registerModules } from './registry';
import { resolveBuild } from './resolve';
import { engravingRect, validate } from './rules';
import { engravingCovers } from './spots';
import { sanitizeBuildReport } from './sanitize';
import { engravingFootprint, engravingsToTop, newEngraving, placeOnSurface, useBuilder } from './store';
import { buildFromTemplate } from './templates';
import type { Build, Engraving, EngravingSurface, ModuleDef } from './types';

const PLATE: ModuleDef & { engravable: boolean } = {
  type: 'test-plate', name: 'Test plate', category: 'mixer', scope: 'global', blurb: 'Test.', origin: 'test',
  suggestedFor: ['controller'], unique: false, params: [], engravable: true,
  layout: () => ({ w: 80, d: 40, primitives: [{ id: 'b', kind: 'button', x: 20, y: 20, w: 12, h: 12, shape: 'round', style: 'rubber', led: 'none' }], provides: [] }),
};
const TINY: ModuleDef & { engravable: boolean } = { ...PLATE, type: 'test-tiny', name: 'Test tiny', layout: () => ({ w: 28, d: 28, primitives: [], provides: [] }) };

const st = () => useBuilder.getState();
const reload = (b: Build): ReturnType<typeof sanitizeBuildReport> => sanitizeBuildReport(JSON.parse(JSON.stringify(b)));
const text = (over: Partial<Engraving>): Engraving => ({ id: 'e1', text: 'DJ KAI', x: 10, y: 10, size: 6, rot: 0, font: 'sans', style: 'inlay', color: '#ffffff', letterSpacing: 0.12, ...over });

beforeEach(() => {
  loadCatalog();
  registerModules([PLATE, TINY]);
  st().newBuild('controller', 'ctl-essentials');
  useBuilder.setState({ past: [], future: [], selectedModuleId: null, selectedEngravingId: null, lastLayout: null });
});

describe('surfacesOf and surfaceSize', () => {
  it('lists the five body surfaces with their sizes, then every large part face', () => {
    const b = st().build;
    const list = surfacesOf(b);
    expect(list.slice(0, 5).map((s) => s.id)).toEqual([...BODY_SURFACES]);
    const c = b.chassis;
    expect(surfaceSize(b, 'top')).toEqual({ w: c.width, h: c.depth });
    expect(surfaceSize(b, 'front')).toEqual({ w: c.width, h: c.height });
    expect(surfaceSize(b, 'left')).toEqual({ w: c.depth, h: c.height });
    expect(surfaceSize(b, 'right')).toEqual({ w: c.depth, h: c.height });
    const jogs = b.modules.filter((m) => m.type === 'jog');
    expect(jogs.length).toBeGreaterThan(0);
    const parts = list.filter((s) => s.kind === 'part');
    expect(parts.map((s) => s.part)).toEqual(jogs.map((j) => j.id));
    for (const s of parts) { expect(s.round).toBe(true); expect(s.w).toBe(s.h); expect(s.label).toMatch(/deck \d/); }
  });

  it('the rear wall includes a raised rear section', () => {
    const b = st().build;
    const raised = { ...b, chassis: { ...b.chassis, rearRise: 30, rearRiseDepth: 0.3 } };
    expect(surfaceSize(raised, 'rear')!.h).toBe(b.chassis.height + 30);
    expect(surfaceSize(raised, 'front')!.h).toBe(b.chassis.height);
  });

  it('a jog disc sits where the resolved jog is, and follows the part', () => {
    const b = st().build;
    const jog = b.modules.find((m) => m.type === 'jog')!;
    const prim = resolveBuild(b).primitives.find((p) => p.moduleId === jog.id && p.prim.kind === 'jog')!;
    const s = partSurface(b, jog)!;
    expect(s.x0! + s.w / 2).toBeCloseTo(prim.fx, 5);
    expect(s.y0! + s.h / 2).toBeCloseTo(prim.fy, 5);
    const turned = partSurface(b, { ...jog, rot: 90 })!;
    const prim90 = resolveBuild({ ...b, modules: b.modules.map((m) => (m.id === jog.id ? { ...m, rot: 90 as const } : m)) }).primitives.find((p) => p.moduleId === jog.id && p.prim.kind === 'jog')!;
    expect(turned.x0! + turned.w / 2).toBeCloseTo(prim90.fx, 5);
    expect(turned.y0! + turned.h / 2).toBeCloseTo(prim90.fy, 5);
  });

  it('only large, marked faces qualify: no knobs, no pads, nothing under 30 x 12 mm, no wall parts', () => {
    const b = st().build;
    for (const m of b.modules) if (m.type !== 'jog') expect(partSurface(b, m)).toBeNull();
    const plate = { id: 'p1', type: 'test-plate', x: 10, y: 10, rot: 0 as const, params: {} };
    expect(partSurface(b, plate)).toMatchObject({ w: 80, h: 40, x0: 10, y0: 10, kind: 'part' });
    expect(partSurface(b, { ...plate, rot: 90 })).toMatchObject({ w: 40, h: 80 });
    expect(partSurface(b, { ...plate, type: 'test-tiny' })).toBeNull();
    expect(partSurface(b, { ...plate, face: 'front' })).toBeNull();
    expect(surfaceSize(b, { part: 'nope' })).toBeNull();
  });

  it('ids convert both ways and unreadable values read as the top', () => {
    for (const s of ['top', 'front', 'rear', 'left', 'right', { part: 'm1' }] as EngravingSurface[]) expect(surfaceFromId(surfaceId(s))).toEqual(s);
    expect(surfaceOf({})).toBe('top');
    expect(surfaceOf({ surface: 'bottom' })).toBe('top');
    expect(surfaceOf({ surface: { part: 7 } })).toBe('top');
  });

  it('text size limits scale with the surface', () => {
    const b = st().build;
    expect(engravingLimits(b, 'top')).toEqual([3, 40]);
    expect(engravingLimits(b, 'front')[1]).toBe(Math.min(40, Math.floor(b.chassis.height * 0.6)));
    expect(engravingSizeLimits({ w: 30, h: 12 })[1]).toBe(7);
  });

  it('frames: every u is the viewer\'s right when facing the surface from outside (n x up = -u)', () => {
    const b = st().build;
    for (const s of ['front', 'rear', 'left', 'right'] as const) {
      const f = surfaceFrame(b, s)!;
      // right-hand rule for a viewer looking along -n with +Y up: right = up x n... checked as u = (0,1,0) x n
      const cross = [1 * f.n[2] - 0 * f.n[1], 0 * f.n[0] - 0 * f.n[2], 0 * f.n[1] - 1 * f.n[0]];
      expect(f.u).toEqual(cross.map((v) => v + 0));
      expect(f.v).toEqual([0, -1, 0]);
    }
    const c = b.chassis;
    expect(surfaceFrame(b, 'rear')!.origin).toEqual([c.width / 2, c.height, -c.depth / 2]);
    expect(surfaceFrame(b, 'left')!.origin).toEqual([-c.width / 2, c.height, -c.depth / 2]);
  });

  it('clampToSurface keeps a point in the rectangle, and in the circle on a disc', () => {
    expect(clampToSurface({ w: 100, h: 40 }, 140, -5)).toEqual({ x: 100, y: 0 });
    const p = clampToSurface({ w: 100, h: 100, round: true }, 100, 100);
    expect(Math.hypot(p.x - 50, p.y - 50)).toBeCloseTo(50, 1);
  });
});

describe('round trip for every surface', () => {
  it('an engraving on each surface survives a reload exactly, with no notes', () => {
    let b = st().build;
    const all = surfacesOf(b);
    expect(all.length).toBeGreaterThan(5);
    b = { ...b, engravings: all.map((s, i) => newEngraving(b, { id: `e${i}`, text: 'KAI', surface: s.surface })) };
    for (const [i, s] of all.entries()) {
      const e = b.engravings[i];
      expect(surfaceId(surfaceOf(e))).toBe(s.id);
      // round 11: centred, unless the sockets, a wall part or a control are there: then the nearest clear spot
      if (s.id !== 'top') {
        const centred = { ...e, x: s.w / 2, y: s.h / 2 };
        if (engravingCovers(b, centred).length === 0) { expect(e.x).toBe(s.w / 2); expect(e.y).toBe(s.h / 2); } else expect(engravingCovers(b, e)).toEqual([]);
      }
      const [lo, hi] = engravingLimits(b, s.surface);
      expect(e.size).toBeGreaterThanOrEqual(lo); expect(e.size).toBeLessThanOrEqual(hi);
    }
    const back = reload(b);
    expect(back.changes).toEqual([]);
    expect(back.build!.engravings).toEqual(b.engravings);
  });

  it('old engravings (no surface) stay as they are and read as top', () => {
    const b = { ...st().build, engravings: [text({ x: 100, y: 20 })] };
    const back = reload(b);
    expect(back.changes).toEqual([]);
    expect(back.build!.engravings[0]).toEqual(b.engravings[0]);
    expect('surface' in back.build!.engravings[0]).toBe(false);
    expect(surfaceOf(back.build!.engravings[0])).toBe('top');
  });
});

describe('sanitize', () => {
  it('clamps an engraving onto its surface and its text into the surface limits, with a note', () => {
    const b = st().build;
    const back = reload({ ...b, engravings: [text({ surface: 'front', x: 5000, y: -40, size: 40 })] });
    const e = back.build!.engravings[0];
    expect(e.surface).toBe('front');
    expect(e.x).toBe(b.chassis.width); expect(e.y).toBe(0);
    expect(e.size).toBe(engravingLimits(b, 'front')[1]);
    expect(back.changes.join(' ')).toMatch(/1 engraving was moved or resized to stay on its surface/);
  });

  it('an engraving on a part that is gone falls back to the top panel, with a note', () => {
    const b = st().build;
    const back = reload({ ...b, engravings: [text({ surface: { part: 'deleted' }, x: 30, y: 30 })] });
    const e = back.build!.engravings[0];
    expect(surfaceOf(e)).toBe('top');
    expect('surface' in e).toBe(false);
    expect(e.x).toBe(b.chassis.width / 2); expect(e.y).toBe(b.chassis.depth / 2);
    expect(back.changes).toContain('1 engraving was on a part that is gone and was moved to the top panel');
  });

  it('an engraving on a part that cannot be engraved lands on the top where that part is', () => {
    const b = st().build;
    const pads = b.modules.find((m) => m.type !== 'jog')!;
    const back = reload({ ...b, engravings: [text({ surface: { part: pads.id }, x: 12, y: 8 })] });
    const e = back.build!.engravings[0];
    expect(surfaceOf(e)).toBe('top');
    expect(e.x).toBe(pads.x + 12); expect(e.y).toBe(pads.y + 8);
  });

  it('an unknown surface value reads as the top', () => {
    const b = st().build;
    const back = reload({ ...b, engravings: [{ ...text({ x: 100, y: 20 }), surface: 'bottom' as unknown as 'top' }] });
    expect(surfaceOf(back.build!.engravings[0])).toBe('top');
  });
});

describe('store actions', () => {
  it('addEngraving({ surface, x, y }) lands there, clamped, selected, undoable', () => {
    const b = st().build;
    const id = st().addEngraving({ surface: 'rear', x: 40, y: 9999, text: 'BACK' });
    const e = st().build.engravings.find((x) => x.id === id)!;
    // round 11: clamped onto the wall, then the nearest clear spot: the whole text on the wall, off the sockets
    const box = engravingRect(e); const wall = surfaceSize(b, 'rear')!;
    expect(e.surface).toBe('rear'); expect(Math.abs(e.x - 40)).toBeLessThan(30);
    expect(box.x).toBeGreaterThanOrEqual(0); expect(box.y).toBeGreaterThanOrEqual(0);
    expect(box.x + box.w).toBeLessThanOrEqual(wall.w); expect(box.y + box.h).toBeLessThanOrEqual(wall.h);
    expect(e.y).toBeGreaterThan(wall.h / 2);
    expect(engravingCovers(st().build, e)).toEqual([]);
    expect(st().selectedEngravingId).toBe(id);
    st().undo();
    expect(st().build.engravings).toHaveLength(0);
  });

  it('addEngraving with no surface behaves as before (top, free space, no surface key)', () => {
    const id = st().addEngraving();
    const e = st().build.engravings.find((x) => x.id === id)!;
    expect('surface' in e).toBe(false);
    expect(validate(resolveBuild(st().build)).issues.filter((i) => i.ruleId.startsWith('fit.engraving'))).toEqual([]);
  });

  it('updateEngraving keeps a wall engraving on the wall', () => {
    const id = st().addEngraving({ surface: 'left', text: 'SIDE' });
    st().updateEngraving(id, { x: -50, size: 99 });
    const e = st().build.engravings.find((x) => x.id === id)!;
    expect(e.x).toBe(0);
    expect(e.size).toBe(engravingLimits(st().build, 'left')[1]);
  });

  it('moveEngravingToSurface moves between every surface and refuses one that cannot be engraved', () => {
    const id = st().addEngraving({ text: 'KAI' });
    for (const s of surfacesOf(st().build)) {
      expect(st().moveEngravingToSurface(id, s.surface)).toBe(true);
      const e = st().build.engravings.find((x) => x.id === id)!;
      expect(surfaceId(surfaceOf(e))).toBe(s.id);
      const size = surfaceSize(st().build, s.surface)!;
      expect(e.x).toBeGreaterThanOrEqual(0); expect(e.x).toBeLessThanOrEqual(size.w);
      expect(e.y).toBeGreaterThanOrEqual(0); expect(e.y).toBeLessThanOrEqual(size.h);
    }
    const pads = st().build.modules.find((m) => m.type !== 'jog')!;
    const before = st().build;
    expect(st().moveEngravingToSurface(id, { part: pads.id })).toBe(false);
    expect(st().lastLayout).toMatchObject({ refused: true, message: 'Too small to engrave' });
    expect(st().build).toBe(before);
    expect(st().moveEngravingToSurface(id, 'top', { x: 33, y: 44 })).toBe(true);
    expect(st().build.engravings[0]).toMatchObject({ x: 33, y: 44 });
    expect('surface' in st().build.engravings[0]).toBe(false);
  });

  it('deleting a part asks nothing, moves its engravings to the top at the same spot and says so', () => {
    const jog = st().build.modules.find((m) => m.type === 'jog')!;
    const face = surfaceInfo(st().build, { part: jog.id })!;
    const id = st().addEngraving({ surface: { part: jog.id }, text: 'SPIN' });
    const was = st().build.engravings.find((x) => x.id === id)!;
    st().removeModule(jog.id);
    const e = st().build.engravings.find((x) => x.id === id)!;
    expect(surfaceOf(e)).toBe('top');
    expect(e.x).toBeCloseTo(face.x0! + was.x, 2); expect(e.y).toBeCloseTo(face.y0! + was.y, 2);
    expect(st().lastLayout?.message).toBe('Moved 1 engraving from jog wheel to the top panel.');
    expect(st().lastLayout?.engravingsMoved).toBe(1);
    st().undo();
    expect(st().build.modules.some((m) => m.id === jog.id)).toBe(true);
    expect(surfaceOf(st().build.engravings.find((x) => x.id === id)!)).toEqual({ part: jog.id });
  });

  it('a remove fix moves the engravings too', () => {
    const jog = st().build.modules.find((m) => m.type === 'jog')!;
    st().addEngraving({ surface: { part: jog.id }, text: 'SPIN' });
    const report = st().applyFix({ kind: 'removeModule', moduleId: jog.id });
    if (!report.refused) {
      expect(st().build.engravings.every((e) => surfaceOf(e) === 'top')).toBe(true);
      expect(st().lastLayout?.message).toMatch(/Moved 1 engraving from jog wheel to the top panel\./);
    } else expect(st().build.modules.some((m) => m.id === jog.id)).toBe(true);
  });

  it('moving a part carries its engraving (relative coordinates), shrinking the body keeps wall text on the wall', () => {
    const jog = st().build.modules.find((m) => m.type === 'jog')!;
    const id = st().addEngraving({ surface: { part: jog.id }, text: 'SPIN' });
    const was = { ...st().build.engravings.find((x) => x.id === id)! };
    st().moveModule(jog.id, jog.x + 20, jog.y);
    expect(st().build.engravings.find((x) => x.id === id)).toEqual(was);
    const wall = st().addEngraving({ surface: 'front', text: 'FRONT', x: st().build.chassis.width - 1, y: 5 });
    st().setChassis({ height: 12 });
    const e = st().build.engravings.find((x) => x.id === wall)!;
    expect(e.y).toBeLessThanOrEqual(12);
    expect(e.size).toBeLessThanOrEqual(engravingLimits(st().build, 'front')[1]);
  });

  it('engravingFootprint is in the frame of the engraving\'s own surface', () => {
    const b = st().build;
    const e = placeOnSurface(b, text({}), 'front')!;
    const box = engravingFootprint(e);
    expect(box.x + box.w / 2).toBeCloseTo(e.x, 5); expect(box.y + box.h / 2).toBeCloseTo(e.y, 5);
  });

  it('engravingsToTop is pure and names the parts', () => {
    const b = st().build;
    const jog = b.modules.find((m) => m.type === 'jog')!;
    const withText = { ...b, engravings: [placeOnSurface(b, text({}), { part: jog.id })!] };
    const out = engravingsToTop(withText, { ...withText, modules: withText.modules.filter((m) => m.id !== jog.id) });
    expect(out.moved).toBe(1); expect(out.from).toEqual(['Jog wheel']);
    expect(withText.engravings[0].surface).toEqual({ part: jog.id });
  });
});

describe('rules', () => {
  it('an engraving over controls is checked on the top only', () => {
    const b = st().build;
    const pads = resolveBuild(b).modules.find((m) => m.def.type !== 'jog')!;
    const at = { x: pads.bounds.x + pads.bounds.w / 2, y: pads.bounds.y + pads.bounds.h / 2 };
    const ids = (build: Build): string[] => validate(resolveBuild(build)).issues.map((i) => i.ruleId);
    expect(ids({ ...b, engravings: [text({ ...at, size: 12 })] })).toContain('fit.engraving-hidden');
    const onWall = ids({ ...b, engravings: [text({ ...at, surface: 'left', size: 12 })] });
    expect(onWall).not.toContain('fit.engraving-hidden');
    expect(onWall).not.toContain('fit.engraving-off-plate');
  });
});
