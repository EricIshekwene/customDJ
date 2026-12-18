/**
 * LINKS14 (round 14): the named links of LINKED-PARTS.md 4.1, one example each, and the socket rows the 3D rear
 * strip draws (`socketRows`, the split `socketsFit` and `packSocketRows` use).
 */
import { describe, expect, it } from 'vitest';
import { packSocketRows, wallSize } from '../defaults';
import { buildFromLibrary } from '../library';
import { getModuleDef } from '../registry';
import { resolveBuild } from '../resolve';
import { validate } from '../rules';
import { addModuleToBuild } from '../store';
import { SOCKET_GAP, SOCKET_SIZE, deriveConnectors, socketRows, socketsFit } from '../system';
import { buildFromTemplate } from '../templates';
import type { Build, Edit } from '../types';
import { bandCuts, bandStops } from './band';
import { cornerClip } from './edge';
import { partCornerClip } from './corner';
import { LINKS, breachesOf, runs, symmetryOf } from './links';
import { settle } from './index';

const moved = (b: Build, id: string, dx: number, dy: number): Build => ({ ...b, modules: b.modules.map((m) => (m.id === id ? { ...m, x: m.x + dx, y: m.y + dy } : m)) });
const param = (b: Build, id: string, key: string, v: string | number | boolean): Build => ({ ...b, modules: b.modules.map((m) => (m.id === id ? { ...m, params: { ...m.params, [key]: v } } : m)) });

describe('the links', () => {
  it('are named as in LINKED-PARTS 4.1, required first', () => {
    expect(LINKS.map((l) => `${l.id}:${l.strength}`)).toEqual([
      'on-body:required', 'controls-clear:required', 'walls:required', 'band-whole-parts:required', 'height-needs:required', 'tilt-limit:required', 'engravings:required',
      'mirror-partner:follow', 'deck-group:follow', 'strip-set:follow', 'deck-has-strip:follow', 'band-hugs:follow',
    ]);
  });

  it('only the links that watch what changed run; a scrub runs only the cheap ones', () => {
    const ids = (e: Edit): string[] => LINKS.filter((l) => runs(l, e)).map((l) => l.id);
    expect(ids({ kind: 'look' })).toEqual([]);
    expect(ids({ kind: 'load' })).toEqual([]);
    expect(ids({ kind: 'band', field: 'rearRiseDepth' })).toEqual(['controls-clear', 'walls', 'band-whole-parts', 'height-needs', 'tilt-limit']);
    expect(ids({ kind: 'param', ids: ['x'], field: 'size', scrub: true })).not.toContain('height-needs');
    expect(ids({ kind: 'param', ids: ['x'], field: 'size' })).toContain('height-needs');
  });
});

describe('mirror-partner and deck-group', () => {
  const b = buildFromTemplate('controller', 'ctl-essentials');
  const jog1 = b.modules.find((m) => m.type === 'jog' && (m.deck ?? 1) === 1)!;
  const jog2 = b.modules.find((m) => m.type === 'jog' && m.deck === 2)!;

  it('an inspector change on deck 1 happens on deck 2, mirrored', () => {
    expect(symmetryOf(b)).toBe('mirrored');
    const size = getModuleDef('jog')!.params.find((p) => p.key === 'size')!;
    const v = size.options!.map((o) => o.value).find((x) => x !== (jog1.params.size ?? size.default))!;
    const out = settle(b, param(b, jog1.id, 'size', v), { kind: 'param', ids: [jog1.id], field: 'size' });
    const j2 = out.build.modules.find((m) => m.id === jog2.id)!;
    expect(j2.params.size).toBe(v);
    expect(out.report.changed).toContain('mirror-partner');
    expect(out.report.ids).toContain(jog2.id);
    expect(out.report.said).toMatch(/^Deck 2's jog wheel matched deck 1/);
    expect(symmetryOf(out.build)).toBe('mirrored');
  });

  it('a drag on deck 1 happens on deck 2, mirrored, and each jog takes its deck with it; back again ends where it began', () => {
    const one = settle(b, moved(b, jog1.id, 10, 6), { kind: 'move', ids: [jog1.id], scrub: true });
    const at = (x: Build, id: string) => x.modules.find((m) => m.id === id)!;
    expect(at(one.build, jog2.id).x).toBe(jog2.x - 10);
    expect(at(one.build, jog2.id).y).toBe(jog2.y + 6);
    for (const m of b.modules.filter((x) => x.deck === 1 && x.id !== jog1.id && getModuleDef(x.type)?.scope === 'deck')) {
      expect([at(one.build, m.id).x, at(one.build, m.id).y]).toEqual([m.x + 10, m.y + 6]);
    }
    for (const m of b.modules.filter((x) => x.deck === 2 && x.id !== jog2.id && getModuleDef(x.type)?.scope === 'deck')) {
      expect([at(one.build, m.id).x, at(one.build, m.id).y]).toEqual([m.x - 10, m.y + 6]);
    }
    const back = settle(one.build, { ...one.build, modules: one.build.modules.map((m) => (m.id === jog1.id ? { ...m, x: jog1.x, y: jog1.y } : m)) }, { kind: 'move', ids: [jog1.id], scrub: true });
    expect(back.build.modules).toEqual(b.modules);
  });

  it('a part dragged onto another stops short (Simple: refused); forced (Advanced) it is kept and listed', () => {
    const pads = b.modules.find((m) => m.type === 'pads' && (m.deck ?? 1) === 1)!;
    const made = moved(b, pads.id, jog1.x - pads.x + 20, jog1.y - pads.y + 20);
    const simple = settle(b, made, { kind: 'move', ids: [pads.id] });
    expect(simple.build).toBe(b);
    expect(simple.report.left.map((x) => x.link)).toContain('controls-clear');
    const forced = settle(b, made, { kind: 'move', ids: [pads.id], forced: true });
    expect(forced.build).not.toBe(b);
    expect(forced.report.left.some((x) => x.link === 'controls-clear' && x.ids.includes(pads.id))).toBe(true);
  });
});

describe('strip-set and deck-has-strip', () => {
  it('channel strips share their options; the crossfader stays centred under them', () => {
    const b = buildFromTemplate('mixer', 'mix-club');
    const strips = b.modules.filter((m) => m.type === 'channel-strip');
    expect(strips.length).toBeGreaterThan(1);
    const p = getModuleDef('channel-strip')!.params.find((x) => x.type === 'select' && (x.options?.length ?? 0) > 1 && x.level === 'basic')!;
    const v = p.options!.map((o) => o.value).find((x) => x !== (strips[0].params[p.key] ?? p.default))!;
    const out = settle(b, param(b, strips[0].id, p.key, v), { kind: 'param', ids: [strips[0].id], field: p.key });
    expect(out.report.changed).toContain('strip-set');
    for (const s of out.build.modules.filter((m) => m.type === 'channel-strip')) expect(s.params[p.key]).toBe(v);
  });

  it('Duplicate on a jog makes deck 3, and deck 3 gets its channel strip (R10-7)', () => {
    const b = buildFromTemplate('controller', 'ctl-essentials');
    const chans = (x: Build) => new Set(x.modules.filter((m) => getModuleDef(m.type)?.scope === 'channel').map((m) => m.channel ?? 1));
    expect(chans(b).has(3)).toBe(false);
    const add = addModuleToBuild(b, 'jog', { deck: 3 })!;
    const plain = settle(b, add.build, { kind: 'add', ids: [add.id] });
    expect(chans(plain.build).has(3)).toBe(false); // a part from the catalog stays what the add preview showed
    const dup = settle(b, add.build, { kind: 'add', ids: [add.id], field: 'duplicate' });
    expect(chans(dup.build).has(3)).toBe(true);
    expect(dup.report.said).toBe('Deck 3 got its channel strip');
  });
});

describe('the band hugs whole parts', () => {
  const club = (): Build => {
    const b0 = buildFromTemplate('player', 'ply-club');
    const stop = bandStops(b0)[0];
    return { ...b0, chassis: { ...b0.chassis, rearRise: 20, rearRiseShape: 'step', rearRiseDepth: stop.share } };
  };

  it('a part on the band that moves forward takes the edge with it (band-hugs)', () => {
    const b = club();
    const carried = bandStops(b)[0].ids;
    const id = carried[0];
    const out = settle(b, moved(b, id, 0, 8), { kind: 'move', ids: [id] });
    expect(out.report.changed).toContain('band-hugs');
    expect(bandCuts(resolveBuild(out.build))).toEqual([]);
    expect(out.build.chassis.rearRiseDepth).toBeGreaterThan(b.chassis.rearRiseDepth!);
  });

  it('a band edge set through a part goes to the nearest stop (band-whole-parts)', () => {
    const b = club();
    const made = { ...b, chassis: { ...b.chassis, rearRiseDepth: 0.2 } };
    expect(bandCuts(resolveBuild(made)).length).toBeGreaterThan(0);
    const out = settle(b, made, { kind: 'band', field: 'rearRiseDepth' });
    expect(bandCuts(resolveBuild(out.build))).toEqual([]);
    expect(bandStops(b).map((s) => s.share)).toContain(out.build.chassis.rearRiseDepth);
  });
});

describe('on-body: a round corner never clips a part', () => {
  it('cornerClip measures how far a box reaches past the round corner', () => {
    const c = { width: 400, depth: 300, corner: 40 };
    expect(cornerClip(c, { x: 40, y: 40, w: 10, h: 10 })).toBe(0);
    expect(cornerClip(c, { x: 0, y: 0, w: 10, h: 10 })).toBeCloseTo(Math.hypot(40, 40) - 40, 5);
    expect(cornerClip({ ...c, corner: 0 }, { x: 0, y: 0, w: 10, h: 10 })).toBe(0);
  });

  it('a big corner over a part: the rule says so; a corner scrub stops, a release moves the layout in', () => {
    const t = buildFromTemplate('controller', 'ctl-essentials');
    const pads = t.modules.find((m) => m.type === 'pads')!;
    // the pad grid alone, in the back-left corner, 10 mm in from both edges
    const b: Build = { ...t, modules: [{ ...pads, x: 10, y: 10 }], engravings: [], chassis: { ...t.chassis, corner: 8, sections: undefined } };
    const big = { ...b, chassis: { ...b.chassis, corner: 60 } };
    const r = resolveBuild(big);
    const clipped = r.modules.filter((m) => m.face === 'top' && partCornerClip(big.chassis, m) > 0.01);
    expect(clipped.length).toBeGreaterThan(0);
    const rows = validate(r).issues.filter((i) => i.ruleId === 'fit.out-of-bounds');
    expect(rows.some((i) => i.title.startsWith('The round corner clips') && i.severity === 'error')).toBe(true);
    expect(rows[0].fix).toMatchObject({ kind: 'setChassis', label: 'Make the corner smaller' });
    expect(breachesOf(big).some((x) => x.link === 'on-body')).toBe(true);
    // a scrub frame that would clip is refused (the slider stops there); on release the layout moves in to clear it
    expect(settle(b, big, { kind: 'chassis', field: 'corner', scrub: true }).build).toBe(b);
    const out = settle(b, big, { kind: 'chassis', field: 'corner' });
    expect(out.build.chassis.corner).toBe(60);
    expect(breachesOf(out.build)).toEqual([]);
  });

  it('a part dragged off the body is clamped back onto it (the nearest buildable place)', () => {
    const b = buildFromTemplate('controller', 'ctl-essentials');
    const m = b.modules[0];
    const out = settle(b, moved(b, m.id, -400, 0), { kind: 'move', ids: [m.id] });
    expect(out.build).not.toBe(b);
    expect(breachesOf(out.build).filter((x) => x.link === 'on-body')).toEqual([]);
  });
});

describe('height-needs and tilt-limit', () => {
  it('a height below what the parts need is set to the lowest that works', () => {
    const b = buildFromTemplate('controller', 'ctl-essentials');
    const out = settle(b, { ...b, chassis: { ...b.chassis, height: 10 } }, { kind: 'height', field: 'height' });
    expect(out.build.chassis.height).toBeGreaterThan(10);
    expect(breachesOf(out.build)).toEqual([]);
    expect(out.report.said).toMatch(/^Body set to \d+ mm tall/);
  });

  it('a tilt past the limit is clamped', () => {
    const b = buildFromTemplate('controller', 'ctl-essentials');
    const out = settle(b, { ...b, chassis: { ...b.chassis, tilt: 15, height: 120 } }, { kind: 'tilt', field: 'tilt' });
    expect(breachesOf(out.build).filter((x) => x.link === 'tilt-limit')).toEqual([]);
  });
});

describe('engravings', () => {
  it('text pushed off the top panel comes back onto it, the least it can', () => {
    const b0 = buildFromTemplate('controller', 'ctl-essentials');
    const b: Build = { ...b0, engravings: [{ id: 'e1', text: 'DJ KAI', x: 100, y: 40, size: 8, rot: 0, font: 'sans', style: 'inlay', color: '#f2f2f5', letterSpacing: 0.12 }] };
    const made: Build = { ...b, engravings: [{ ...b.engravings[0], x: -30 }] };
    const out = settle(b, made, { kind: 'engraving', ids: ['e1'] });
    expect(breachesOf(out.build).filter((x) => x.link === 'engravings')).toEqual([]);
    expect(out.build.engravings[0].x).toBeGreaterThan(0);
    expect(out.build.engravings[0].x).toBeLessThan(60);
  });
});

describe('socketsFit and socketRows: the sockets in one or two rows', () => {
  it('the Xone:92 style: two rows; row 1 holds only sockets short enough to stack; the same rows and width as packSocketRows', async () => {
    const b = await buildFromLibrary('allen-heath-xone-92');
    const rows = socketRows(b, 'rear');
    const fit = socketsFit(b);
    expect(rows.rows).toBe(2);
    expect(fit.rear.rows).toBe(2);
    expect(fit.rear.widthFits).toBe(true);
    const list = deriveConnectors(b.system, b.base).filter((c) => c.face === 'rear' && SOCKET_SIZE[c.connector]);
    expect(rows.slots).toHaveLength(list.length);
    const wall = wallSize(b.chassis, 'rear');
    const packed = packSocketRows(list.map((c) => SOCKET_SIZE[c.connector]), wall, SOCKET_GAP);
    expect([rows.rows, rows.width]).toEqual([packed.rows, packed.width]);
    const tallest = Math.max(...rows.slots.map((s) => s.h));
    for (const s of rows.slots.filter((x) => x.row === 1)) expect(s.h).toBeLessThanOrEqual(wall.height - tallest - SOCKET_GAP + 0.01);
    // each row is centred on the wall and fits it; row 1 sits under row 0
    for (const row of [0, 1]) {
      const r = rows.slots.filter((s) => s.row === row);
      const x0 = Math.min(...r.map((s) => s.x)), x1 = Math.max(...r.map((s) => s.x + s.w));
      expect((x0 + x1) / 2).toBeCloseTo(wall.fullWidth / 2, 5);
      expect(x1 - x0).toBeLessThanOrEqual(wall.width + 0.01);
    }
    expect(rows.slots.find((s) => s.row === 1)!.y).toBeGreaterThan(rows.slots.find((s) => s.row === 0)!.y);
  });

  it('sockets that fit side by side stay in one row; minWidth is the narrowest packing', () => {
    const b = buildFromTemplate('controller', 'ctl-essentials');
    const rows = socketRows(b, 'rear');
    expect(rows.rows).toBe(1);
    expect(new Set(rows.slots.map((s) => s.row))).toEqual(new Set([0]));
    expect(socketsFit(b).minWidth).toBeLessThanOrEqual(b.chassis.width);
  });
});
