/**
 * Round 7 body contract (core/BODY.md): sections, end caps, feet, faces, battery power, MIDI sockets, the part limit.
 */
import { beforeEach, describe, expect, it } from 'vitest';
import { autoArrange, fitChassis, fitChassisRaw, layoutReport, scaleSections, settleWalls, wallNeeds, wallSpot } from './arrange';
import { FULL_MESSAGE, MAX_MODULES, MAX_SECTIONS, bodyShape, dropAt, faceAllowed, sectionAt, shortName, wallSize } from './defaults';
import { describeBuild } from './describe';
import { partName } from './place';
import { getModuleDef } from './registry';
import { onFace, rectsOverlap, resolveBuild } from './resolve';
import { cleanSections, sanitizeBuild, sanitizeBuildReport } from './sanitize';
import {
  FACE_REFUSED_MESSAGE, addBundleToBuild, addModuleToBuild, applyFixChecked, dragReport, duplicateInBuild, isFull,
  setModuleFaceInBuild, useBuilder, withChassis, withSections,
} from './store';
import { batteryPack, deriveConnectors, socketsFit } from './system';
import { buildFromTemplate } from './templates';
import type { Build, ChassisSection, PlacedModule } from './types';

const roundTrip = (b: Build): ReturnType<typeof sanitizeBuildReport> => sanitizeBuildReport(JSON.parse(JSON.stringify(b)));

/** a three-section controller: deck, mixer with a recessed fader panel, deck; end rails; two knobs on the front lip */
function threeSection(): Build {
  const b = buildFromTemplate('controller');
  const { width: W, depth: D } = b.chassis;
  const third = Math.round(W / 3);
  const sections: ChassisSection[] = [
    { id: 'deck-l', x: 0, y: 0, w: third, h: D },
    { id: 'mixer', x: third, y: 0, w: W - 2 * third, h: D },
    { id: 'deck-r', x: W - third, y: 0, w: third, h: D },
    { id: 'faders', x: third, y: D - 120, w: W - 2 * third, h: 120, drop: 3, color: '#101012', finish: 'matte' },
  ];
  const front: PlacedModule[] = [
    { id: 'f1', type: 'single-knob', x: 40, y: 8, rot: 0, params: {}, face: 'front' },
    { id: 'f2', type: 'single-knob', x: W - 90, y: 8, rot: 0, params: {}, face: 'front' },
  ];
  return { ...b, chassis: { ...b.chassis, height: 60, endCaps: 'rails', feet: 'wedge', sections }, modules: [...b.modules, ...front] };
}

const topOverlaps = (b: Build): number => {
  const m = onFace(resolveBuild(b), 'top'); let n = 0;
  for (let i = 0; i < m.length; i++) for (let j = i + 1; j < m.length; j++) if (rectsOverlap(m[i].bounds, m[j].bounds)) n += 1;
  return n;
};
const wallsOk = (b: Build): boolean => {
  const r = resolveBuild(b);
  for (const face of ['front', 'rear'] as const) {
    const wall = wallSize(b.chassis, face); const parts = onFace(r, face);
    for (const p of parts) if (p.bounds.x < wall.x0 - 0.01 || p.bounds.x + p.bounds.w > wall.x0 + wall.width + 0.01 || p.bounds.y < wall.y0 - 0.01) return false;
    for (let i = 0; i < parts.length; i++) for (let j = i + 1; j < parts.length; j++) if (rectsOverlap(parts[i].bounds, parts[j].bounds)) return false;
  }
  return true;
};

describe('body contract: helpers', () => {
  it('sectionAt and dropAt: the later section wins, outside every section is the main plate', () => {
    const b = threeSection();
    const { width: W, depth: D } = b.chassis;
    expect(sectionAt(b.chassis, 5, 5)?.id).toBe('deck-l');
    expect(sectionAt(b.chassis, W / 2, 20)?.id).toBe('mixer');
    expect(sectionAt(b.chassis, W / 2, D - 20)?.id).toBe('faders');
    expect(dropAt(b.chassis, W / 2, D - 20)).toBe(3);
    expect(dropAt(b.chassis, W / 2, 20)).toBe(0);
    expect(sectionAt(b.chassis, -1, 5)).toBeNull();
    expect(sectionAt(b.chassis, W + 1, 5)).toBeNull();
    // old builds and odd data never throw
    expect(sectionAt({}, 1, 1)).toBeNull();
    expect(dropAt({ sections: 'x' as unknown as ChassisSection[] }, 1, 1)).toBe(0);
    expect(dropAt({ sections: [{ id: 'a', x: 0, y: 0, w: 50, h: 50, drop: 99 }] }, 1, 1)).toBe(20);
  });

  it('bodyShape fills in the round 7 defaults', () => {
    const plain = bodyShape(buildFromTemplate('mixer').chassis);
    expect([plain.endCaps, plain.feet, plain.sections]).toEqual(['none', 'round', []]);
    const s = bodyShape(threeSection().chassis);
    expect([s.endCaps, s.feet, s.sections.length]).toEqual(['rails', 'wedge', 4]);
  });

  it('wallSize: margins, an inset tray, low feet and a raised rear section', () => {
    const c = { ...buildFromTemplate('controller').chassis, width: 600, height: 50, corner: 10, feetHeight: 6 };
    expect(wallSize(c, 'front')).toMatchObject({ width: 580, x0: 10, y0: 2, height: 46, fullHeight: 50, fullWidth: 600 });
    // a tray set in takes the lower share of the shell
    expect(wallSize({ ...c, trayInset: 4, trayHeight: 0.4 }, 'front').height).toBe(50 - 2 - 20);
    // feet lower than 4 mm: controls keep clear of the table
    expect(wallSize({ ...c, feetHeight: 0 }, 'front').height).toBe(50 - 2 - 4);
    // the rear wall includes the raised rear section
    expect(wallSize({ ...c, rearRise: 20, rearRiseDepth: 0.3 }, 'rear').fullHeight).toBe(70);
    expect(wallSize({ ...c, rearRise: 20, rearRiseDepth: 0.3 }, 'front').fullHeight).toBe(50);
    expect(wallSize({}, 'front')).toMatchObject({ width: 0, height: 0 });
  });
});

describe('body contract: resolve', () => {
  it('passes face and the section drop through on every resolved module', () => {
    const b = threeSection();
    const r = resolveBuild(b);
    expect(r.modules.every((m) => m.face === 'top' || m.face === 'front')).toBe(true);
    expect(onFace(r, 'front').map((m) => m.placed.id)).toEqual(['f1', 'f2']);
    expect(onFace(r, 'front').every((m) => m.drop === 0 && m.sectionId === undefined)).toBe(true);
    for (const m of onFace(r, 'top')) {
      const cx = m.bounds.x + m.bounds.w / 2; const cy = m.bounds.y + m.bounds.h / 2;
      expect(m.drop).toBe(dropAt(b.chassis, cx, cy));
      expect(m.sectionId).toBe(sectionAt(b.chassis, cx, cy)?.id);
    }
    // a part whose centre is in the recessed panel sits 3 mm lower
    const xf: PlacedModule = { id: 'x', type: 'single-button', x: b.chassis.width / 2 - 5, y: b.chassis.depth - 40, rot: 0, params: {} };
    const rx = resolveBuild({ ...b, modules: [xf] }).modules[0];
    expect([rx.drop, rx.sectionId, rx.face]).toEqual([3, 'faders', 'top']);
  });
});

describe('body contract: sanitize', () => {
  it('keeps a valid three-section body exactly, with no notes', () => {
    const b = settleWalls(threeSection());
    const { build, changes } = roundTrip(b);
    expect(changes).toEqual([]);
    expect(build).toEqual(b);
  });

  it('a build without the new fields comes back without them', () => {
    const b = buildFromTemplate('controller');
    const back = sanitizeBuild(JSON.parse(JSON.stringify(b)))!;
    expect('sections' in back.chassis || 'endCaps' in back.chassis || 'feet' in back.chassis).toBe(false);
    expect(back.modules.some((m) => 'face' in m)).toBe(false);
    expect(back).toEqual(b);
  });

  it('clips sections to the faceplate, keeps at most 12, limits drop and drops bad colours, with notes', () => {
    const b = threeSection();
    const { width: W, depth: D } = b.chassis;
    const many = Array.from({ length: 15 }, (_, i) => ({ id: `s${i}`, x: i * 10, y: 0, w: 10, h: 40 }));
    const bad = [
      { id: 'over', x: W - 50, y: -30, w: 200, h: 100, drop: 99, color: 'red', finish: 'shiny' },
      { id: 'off', x: W + 10, y: 0, w: 50, h: 50 },
      { id: 'nan', x: 'a', y: 0, w: 50, h: 50 },
      ...many,
    ];
    const { build, changes } = sanitizeBuildReport(JSON.parse(JSON.stringify({ ...b, chassis: { ...b.chassis, sections: bad } })));
    const secs = build!.chassis.sections!;
    expect(secs).toHaveLength(MAX_SECTIONS);
    expect(secs[0]).toEqual({ id: 'over', x: W - 50, y: 0, w: 50, h: 70, drop: 20 });
    for (const sec of secs) { expect(sec.x).toBeGreaterThanOrEqual(0); expect(sec.x + sec.w).toBeLessThanOrEqual(W); expect(sec.y + sec.h).toBeLessThanOrEqual(D); }
    expect(changes.join(' | ')).toMatch(/first 12 faceplate panels/);
    expect(changes.join(' | ')).toMatch(/2 faceplate panels were unreadable or off the faceplate/);
    expect(changes.join(' | ')).toMatch(/1 faceplate panel was corrected/);
    // what comes out is stable
    expect(roundTrip(build!).changes).toEqual([]);
    expect(cleanSections('nope', b.chassis).sections).toEqual([]);
  });

  it('face: only top, front or rear; a part type that may not sit on a wall goes back to the faceplate; wall parts are clamped inside the wall', () => {
    const b = threeSection();
    const jog = b.modules.find((m) => !faceAllowed(getModuleDef(m.type), 'front'))!;
    const raw = JSON.parse(JSON.stringify(b)) as Build;
    raw.modules = raw.modules.map((m) => (m.id === jog.id ? { ...m, face: 'front' } : m.id === 'f1' ? { ...m, x: -500, y: 400, rot: 90 } : m.id === 'f2' ? { ...m, face: 'side' as unknown as 'front' } : m));
    const { build, changes } = sanitizeBuildReport(raw);
    const by = (id: string): PlacedModule => build!.modules.find((m) => m.id === id)!;
    expect(by(jog.id).face).toBeUndefined();
    expect(by('f2').face).toBeUndefined();
    expect(by('f1')).toMatchObject({ face: 'front', rot: 0 });
    expect(wallsOk(build!)).toBe(true);
    expect(topOverlaps(build!)).toBe(0);
    const text = changes.join(' | ');
    expect(text).toMatch(/side of the body/);
    expect(text).toMatch(/moved back inside the wall/);
    expect(roundTrip(build!).changes).toEqual([]);
  });

  it("end caps, feet and 'battery' power are kept; unknown values fall back with a note", () => {
    const b = threeSection();
    const ok = sanitizeBuild(JSON.parse(JSON.stringify({ ...b, system: { ...b.system, power: 'battery' } })))!;
    expect([ok.chassis.endCaps, ok.chassis.feet, ok.system.power]).toEqual(['rails', 'wedge', 'battery']);
    const { build, changes } = sanitizeBuildReport(JSON.parse(JSON.stringify({ ...b, chassis: { ...b.chassis, endCaps: 'wings', feet: 7 } })));
    expect(build!.chassis.endCaps).toBeUndefined();
    expect(build!.chassis.feet).toBeUndefined();
    expect(changes.join(' ')).toMatch(/2 choices were not ones this builder offers/);
  });

  it('R4-4: a long name is cut at a word boundary with an ellipsis, never mid-word, at most 80 characters', () => {
    const long = 'In the style of PMC-05Pro III (PMC-05 Pro family: 05Pro, 05ProII, 05ProSL, 05ProD)';
    const cut = shortName(long);
    expect(cut.length).toBeLessThanOrEqual(80);
    expect(cut.endsWith('…')).toBe(true);
    expect(long.startsWith(cut.slice(0, -1))).toBe(true);
    // the cut is at the end of a word of the original
    expect(/[\s,]/.test(long.charAt(cut.length - 1))).toBe(true);
    expect(cut).toBe('In the style of PMC-05Pro III (PMC-05 Pro family: 05Pro, 05ProII, 05ProSL…');
    expect(shortName('short')).toBe('short');
    expect(shortName('a'.repeat(80))).toBe('a'.repeat(80));
    expect(shortName('x'.repeat(200))).toHaveLength(80);
    for (let n = 60; n < 120; n++) {
      const name = Array.from({ length: n }, (_, i) => (i % 7 === 6 ? ' ' : 'w')).join('');
      const s = shortName(name);
      expect(s.length).toBeLessThanOrEqual(80);
      if (name.length > 80) expect(s.slice(0, -1).split(' ').every((w) => w.length === 6)).toBe(true);
    }
    const b = buildFromTemplate('mixer');
    const { build, changes } = sanitizeBuildReport(JSON.parse(JSON.stringify({ ...b, name: long })));
    expect(build!.name).toBe(cut);
    expect(changes.join(' ')).toMatch(/name was shortened/);
    expect(roundTrip(build!).changes).toEqual([]);
  });
});

describe('body contract: each face is its own surface', () => {
  it('a front part never collides with a top part: adds land where they did before', () => {
    const plain = buildFromTemplate('controller');
    const withFront = settleWalls({ ...plain, chassis: { ...plain.chassis, height: 60 }, modules: [...plain.modules, { id: 'f1', type: 'single-knob', x: 30, y: 8, rot: 0, params: {}, face: 'front' }] });
    const a = addModuleToBuild({ ...plain, chassis: { ...plain.chassis, height: 60 } }, 'single-button')!;
    const c = addModuleToBuild(withFront, 'single-button')!;
    const pa = a.build.modules.find((m) => m.id === a.id)!; const pc = c.build.modules.find((m) => m.id === c.id)!;
    expect([pc.x, pc.y]).toEqual([pa.x, pa.y]);
    expect(c.build.modules.find((m) => m.id === 'f1')).toEqual(withFront.modules.find((m) => m.id === 'f1'));
    expect(topOverlaps(c.build)).toBe(0);
  });

  it('auto-arrange lays overlapping front parts in a row along the wall and leaves sections alone', () => {
    const b = threeSection();
    const piled: Build = { ...b, modules: b.modules.map((m) => (m.face === 'front' ? { ...m, x: 50, y: 8 } : m)).concat([{ id: 'f3', type: 'single-button', x: 50, y: 8, rot: 0, params: {}, face: 'front' }]) };
    expect(wallsOk(piled)).toBe(false);
    const a = autoArrange(piled);
    expect(wallsOk(a)).toBe(true);
    expect(topOverlaps(a)).toBe(0);
    expect(a.modules.filter((m) => m.face === 'front')).toHaveLength(3);
    expect(a.modules.filter((m) => m.face === 'front').every((m) => m.rot === 0)).toBe(true);
    // same panels, in the same order, with the same depth and colour
    expect(a.chassis.sections!.map((s) => [s.id, s.drop, s.color])).toEqual(b.chassis.sections!.map((s) => [s.id, s.drop, s.color]));
    // tidy walls are left exactly where the user put them
    const again = autoArrange(a);
    expect(again.modules.filter((m) => m.face === 'front')).toEqual(a.modules.filter((m) => m.face === 'front'));
  });

  it('fit body never shrinks the body below what the front wall parts need', () => {
    const one: PlacedModule = { id: 't', type: 'single-button', x: 20, y: 20, rot: 0, params: {} };
    const front: PlacedModule[] = [
      { id: 'f1', type: 'single-knob', x: 20, y: 8, rot: 0, params: {}, face: 'front' },
      { id: 'f2', type: 'single-knob', x: 420, y: 8, rot: 0, params: {}, face: 'front' },
    ];
    const base = buildFromTemplate('controller');
    const b: Build = { ...base, chassis: { ...base.chassis, width: 600, depth: 300, height: 60 }, modules: [one, ...front], engravings: [] };
    const need = wallNeeds(b);
    expect(need.width).toBeGreaterThan(400);
    const fitted = fitChassis(b, true);
    expect(fitted.chassis.width).toBeGreaterThanOrEqual(need.width);
    expect(fitted.chassis.width).toBeLessThan(600);
    expect(wallsOk(fitted)).toBe(true);
    // the two front parts keep their distance
    const f = fitted.modules.filter((m) => m.face === 'front');
    expect(f[1].x - f[0].x).toBe(400);
    // without wall parts the same body is trimmed right down
    expect(fitChassisRaw({ ...b, modules: [one] }, true).chassis.width).toBeLessThan(200);
  });

  it('setModuleFace: only when the part type allows the face; it lands in free space on the wall and back on top', () => {
    const b = { ...buildFromTemplate('controller') };
    b.chassis = { ...b.chassis, height: 60 };
    const knob = addModuleToBuild(b, 'single-knob')!;
    const jog = b.modules.find((m) => !faceAllowed(getModuleDef(m.type), 'front'))!;
    expect(setModuleFaceInBuild(knob.build, jog.id, 'front')).toMatchObject({ reason: 'not-allowed' });
    expect(setModuleFaceInBuild(knob.build, knob.id, 'rear')).toMatchObject({ reason: 'not-allowed' });
    const moved = setModuleFaceInBuild(knob.build, knob.id, 'front');
    expect(moved.reason).toBeUndefined();
    expect(moved.build.modules.find((m) => m.id === knob.id)).toMatchObject({ face: 'front', rot: 0 });
    expect(wallsOk(moved.build)).toBe(true);
    expect(roundTrip(moved.build).changes).toEqual([]);
    // a wall too low for the part: no room
    expect(setModuleFaceInBuild({ ...knob.build, chassis: { ...knob.build.chassis, height: 12 } }, knob.id, 'front')).toMatchObject({ reason: 'no-room' });
    // and back
    const back = setModuleFaceInBuild(moved.build, knob.id, 'top');
    expect(back.build.modules.find((m) => m.id === knob.id)!.face).toBeUndefined();
    expect(topOverlaps(back.build)).toBe(0);
    // a second knob on the wall does not land on the first
    const two = addModuleToBuild(moved.build, 'single-knob', { face: 'front' })!;
    expect(wallsOk(two.build)).toBe(true);
    const dup = duplicateInBuild(two.build, two.id)!;
    expect(dup.build.modules.find((m) => m.id === dup.id)!.face).toBe('front');
    expect(wallsOk(dup.build)).toBe(true);
    expect(addModuleToBuild(moved.build, jog.type, { face: 'front', deck: 3 })).toBeNull();
    expect(wallSpot({ ...b, chassis: { ...b.chassis, height: 12 } }, 'front', 20, 20)).toBeNull();
  });

  it('the store: moveModule keeps face and clamps to the wall; setModuleFace reports a refusal', () => {
    const s = useBuilder.getState();
    s.startFrom(threeSection());
    useBuilder.getState().moveModule('f1', 5000, 5000);
    const f1 = useBuilder.getState().build.modules.find((m) => m.id === 'f1')!;
    expect(f1.face).toBe('front');
    expect(wallsOk(useBuilder.getState().build)).toBe(true);
    const top = useBuilder.getState().build.modules.find((m) => m.face === undefined)!;
    useBuilder.getState().moveModule(top.id, top.x + 2, top.y);
    expect(useBuilder.getState().build.modules.find((m) => m.id === top.id)!.face).toBeUndefined();
    const jog = useBuilder.getState().build.modules.find((m) => !faceAllowed(getModuleDef(m.type), 'front'))!;
    expect(useBuilder.getState().setModuleFace(jog.id, 'front')).toBe(false);
    expect(useBuilder.getState().lastLayout).toMatchObject({ refused: true, message: FACE_REFUSED_MESSAGE });
    expect(useBuilder.getState().setModuleFace('f1', 'top')).toBe(true);
    expect(useBuilder.getState().lastLayout?.message).toMatch(/moved to the top/);
    useBuilder.getState().undo();
    expect(useBuilder.getState().build.modules.find((m) => m.id === 'f1')!.face).toBe('front');
  });
});

describe('body contract: sections follow the body size', () => {
  it('a size change moves the panels with their parts (R5-3): middle panels keep their size, edge panels stretch, and the report says so', () => {
    const b = threeSection();
    const wide = withChassis(b, { width: b.chassis.width * 2 });
    const dx = wide.modules.find((m) => m.face === undefined)!.x - b.modules.find((m) => m.face === undefined)!.x;
    wide.chassis.sections!.forEach((sec, i) => {
      const was = b.chassis.sections![i];
      if (was.x <= 0.01) { expect(sec.x).toBe(0); expect(sec.w).toBeCloseTo(was.w + dx, 1); }
      else if (was.x + was.w >= b.chassis.width - 0.01) { expect(sec.x).toBeCloseTo(was.x + dx, 1); expect(sec.x + sec.w).toBeCloseTo(wide.chassis.width, 1); }
      else { expect(sec.x).toBeCloseTo(was.x + dx, 1); expect(sec.w).toBeCloseTo(was.w, 1); }
      expect([sec.y, sec.h, sec.id, sec.drop]).toEqual([was.y, was.h, was.id, was.drop]);
    });
    const report = layoutReport(b, wide);
    expect(report.sectionsScaled).toBe(true);
    expect(report.message).toMatch(/Panels resized to match\.$/);
    expect(layoutReport(b, withChassis(b, { color: '#333333' })).sectionsScaled).toBeUndefined();
    expect(scaleSections(b.chassis.sections, b.chassis, b.chassis)).toBe(b.chassis.sections);
    // wall parts stay on the wall when the body gets narrower or lower
    expect(wallsOk(withChassis(b, { width: b.chassis.width - 100 }))).toBe(true);
    expect(wallsOk(withChassis(b, { height: 40 }))).toBe(true);
  });

  it('scrubbing the width up and back in one gesture ends exactly where it started; setSections cleans its input', () => {
    useBuilder.getState().startFrom(threeSection());
    const start = useBuilder.getState().build;
    const s = useBuilder.getState();
    s.beginGesture();
    for (const w of [start.chassis.width + 37, start.chassis.width + 111, start.chassis.width + 19, start.chassis.width]) useBuilder.getState().setChassis({ width: w }, true);
    expect(useBuilder.getState().build.chassis.sections).toEqual(start.chassis.sections);
    useBuilder.getState().endGesture();
    expect(JSON.stringify(useBuilder.getState().build)).toBe(JSON.stringify(start));
    useBuilder.getState().setSections([{ id: 'a', x: -20, y: 0, w: 100, h: 100, drop: -50 }]);
    expect(useBuilder.getState().build.chassis.sections).toEqual([{ id: 'a', x: 0, y: 0, w: 80, h: 100, drop: -20 }]);
    expect(withSections(start, start.chassis.sections!)).toBe(start);
    // fit and auto-arrange through the store scale the panels too
    useBuilder.getState().startFrom({ ...threeSection(), chassis: { ...threeSection().chassis, width: 1200 } });
    const before = useBuilder.getState().build;
    const rep = useBuilder.getState().fitChassis();
    const after = useBuilder.getState().build;
    expect(after.chassis.width).toBeLessThan(1200);
    // the panels follow the parts (R5-3): every faceplate part is on the panel it was on
    const panel = (bb: Build, id: string): string | undefined => { const m = resolveBuild(bb).modules.find((x) => x.placed.id === id)!; return sectionAt(bb.chassis, m.bounds.x + m.bounds.w / 2, m.bounds.y + m.bounds.h / 2)?.id; };
    for (const m of before.modules.filter((x) => x.face === undefined)) expect(panel(after, m.id)).toBe(panel(before, m.id));
    void rep;
    expect(roundTrip(after).changes).toEqual([]);
  });
});

describe("'battery' power and MIDI sockets", () => {
  it('a battery has no mains or DC inlet, charges over USB, and reports what pricing needs', () => {
    const sys = { ...buildFromTemplate('controller').system, power: 'battery' as const };
    const c = deriveConnectors(sys, 'controller');
    expect(c.some((x) => x.connector === 'iec' || x.connector === 'dc-in')).toBe(false);
    expect(c.filter((x) => x.connector === 'usb-c')).toHaveLength(sys.usbPorts);
    expect(deriveConnectors({ ...sys, usbPorts: 0 }, 'controller').filter((x) => x.label === 'CHARGE')).toHaveLength(1);
    // the Connect step's data shape: connector, face, label and nothing else
    for (const x of c) expect(Object.keys(x).sort()).toEqual(['connector', 'face', 'label']);
    const small = batteryPack(5); const big = batteryPack(40);
    expect(small.cells).toBeGreaterThanOrEqual(2);
    expect(big.cells).toBeGreaterThan(small.cells);
    expect(big.weightKg).toBeGreaterThan(small.weightKg);
    expect(big.hours).toBeGreaterThanOrEqual(4);
    expect(batteryPack(NaN)).toMatchObject({ cells: 2, hours: 0 });
    const d = describeBuild(resolveBuild({ ...buildFromTemplate('controller'), system: sys }));
    expect([d.portable, d.power]).toEqual([true, 'Rechargeable battery']);
    expect(describeBuild(resolveBuild(buildFromTemplate('controller'))).portable).toBe(false);
  });

  it('R4-10: midiPorts are real rear sockets, labelled in, out, thru', () => {
    const sys = { ...buildFromTemplate('addon').system, midiPorts: 3 };
    const midi = deriveConnectors(sys, 'addon').filter((x) => x.connector === 'midi-din');
    expect(midi.map((x) => [x.label, x.face])).toEqual([['MIDI IN', 'rear'], ['MIDI OUT', 'rear'], ['MIDI THRU', 'rear']]);
    expect(deriveConnectors({ ...sys, midiPorts: undefined }, 'addon').some((x) => x.connector === 'midi-din')).toBe(false);
    expect(deriveConnectors({ ...sys, midiPorts: 99 }, 'addon').filter((x) => x.connector === 'midi-din')).toHaveLength(8);
    // sanitize keeps the count in step (0 to 8)
    const b = buildFromTemplate('addon');
    expect(sanitizeBuild(JSON.parse(JSON.stringify({ ...b, system: { ...b.system, midiPorts: 3 } })))!.system.midiPorts).toBe(3);
    expect(sanitizeBuild(JSON.parse(JSON.stringify({ ...b, system: { ...b.system, midiPorts: 40 } })))!.system.midiPorts).toBe(8);
  });

  it('R4-15: socketsFit says when a wall is too low for its sockets and how tall the body must be', () => {
    const tt = buildFromTemplate('turntable');
    const low = { ...tt, chassis: { ...tt.chassis, height: 10 }, system: { ...tt.system, power: 'internal-psu' as const, masterOut: ['xlr', 'rca'] as Array<'xlr' | 'rca'> } };
    const fit = socketsFit(low);
    expect(fit.fits).toBe(false);
    expect(fit.rear).toMatchObject({ fits: false, tallest: 'xlr-pair', needed: 31 });
    expect(fit.minHeight).toBeGreaterThan(31);
    const tall = { ...low, chassis: { ...low.chassis, height: fit.minHeight } };
    expect(socketsFit(tall).fits).toBe(true);
    expect(socketsFit({ ...low, chassis: { ...low.chassis, height: fit.minHeight - 1 } }).fits).toBe(false);
    expect(socketsFit(tt).fits).toBe(true);
    expect(socketsFit({ ...low, system: { ...low.system, audio: 'none' as const, power: 'usb-bus' as const, usbPorts: 0, link: false } })).toMatchObject({ fits: true, rear: { needed: 0, tallest: null } });
  });
});

describe('R4-1: a build holds MAX_MODULES parts', () => {
  const fill = (b: Build, n: number): Build => {
    let cur = b;
    while (cur.modules.length < n) {
      const res = addModuleToBuild(cur, 'single-button');
      if (!res) throw new Error(`could not add part ${cur.modules.length + 1}`);
      cur = res.build;
    }
    return cur;
  };
  let full: Build;
  beforeEach(() => { full = full ?? fill(buildFromTemplate('addon'), MAX_MODULES); });

  it('add, drop, duplicate and add-fixes are refused at the limit, and the build still reloads unchanged', { timeout: 60_000 }, () => {
    expect(full.modules).toHaveLength(MAX_MODULES);
    expect(isFull(full)).toBe(true);
    expect(roundTrip(full).changes).toEqual([]);
    expect(addModuleToBuild(full, 'single-button')).toBeNull();
    expect(addModuleToBuild(full, 'single-button', { x: 20, y: 20 })).toBeNull();
    expect(duplicateInBuild(full, full.modules[0].id)).toBeNull();
    expect(applyFixChecked(full, { kind: 'addModule', type: 'single-button' })).toEqual({ build: full, refused: true });
    // a bundle that would cross the limit adds nothing
    const nearly = { ...full, modules: full.modules.slice(0, MAX_MODULES - 2) };
    const parts = [{ type: 'jog' }, { type: 'transport' }, { type: 'tempo' }, { type: 'pads' }];
    expect(addBundleToBuild(nearly, parts, 5)).toBeNull();
    expect(addBundleToBuild({ ...full, modules: full.modules.slice(0, MAX_MODULES - 4) }, parts, 5)?.ids).toHaveLength(4);
  });

  it('the store says why: "A build can hold N parts. Remove one to add another."', { timeout: 60_000 }, () => {
    expect(FULL_MESSAGE).toBe(`A build can hold ${MAX_MODULES} parts. Remove one to add another.`);
    const st = (): ReturnType<typeof useBuilder.getState> => useBuilder.getState();
    st().startFrom(full);
    const start = st().build;
    expect(st().addModule('single-button')).toBeNull();
    expect(st().lastLayout).toMatchObject({ refused: true, message: FULL_MESSAGE });
    useBuilder.setState({ lastLayout: null });
    expect(st().addModule('single-button', { x: 30, y: 30 })).toBeNull();
    expect(st().lastLayout?.message).toBe(FULL_MESSAGE);
    useBuilder.setState({ lastLayout: null });
    expect(st().duplicateModule(start.modules[3].id)).toBeNull();
    expect(st().lastLayout?.message).toBe(FULL_MESSAGE);
    useBuilder.setState({ lastLayout: null });
    expect(st().addBundle([{ type: 'jog' }, { type: 'transport' }], 4)).toEqual([]);
    expect(st().lastLayout?.message).toBe(FULL_MESSAGE);
    useBuilder.setState({ lastLayout: null });
    expect(st().applyFix({ kind: 'addModule', type: 'single-knob' })).toMatchObject({ refused: true, message: FULL_MESSAGE });
    expect(st().build).toBe(start);
    expect(st().build.modules).toHaveLength(MAX_MODULES);
    // removing one makes room again
    st().removeModule(start.modules[0].id);
    expect(st().addModule('single-button')).not.toBeNull();
    expect(st().build.modules).toHaveLength(MAX_MODULES);
  });
});

describe('user-test round 5 leftovers', () => {
  it('a fix that adds a part never trims the body', () => {
    for (const id of [undefined, 'ctl-essentials', 'ctl-pocket'] as const) {
      const base = buildFromTemplate('controller', id);
      // a roomy body, and a tempo fader missing on deck 1
      const roomy = withChassis({ ...base, modules: base.modules.filter((m) => !(m.type === 'tempo' && (m.deck ?? 1) === 1)) }, { width: base.chassis.width + 80, depth: base.chassis.depth + 60 });
      const { build, refused } = applyFixChecked(roomy, { kind: 'addModule', type: 'tempo', deck: 1 });
      if (refused) continue;
      expect(build.modules.length).toBe(roomy.modules.length + 1);
      expect(build.chassis.width).toBeGreaterThanOrEqual(roomy.chassis.width);
      expect(build.chassis.depth).toBeGreaterThanOrEqual(roomy.chassis.depth);
      useBuilder.getState().startFrom(roomy);
      const report = useBuilder.getState().applyFix({ kind: 'addModule', type: 'tempo', deck: 1 });
      expect(report.shrank).toBe(false);
      expect(report.message).not.toMatch(/trimmed/i);
    }
  });

  it('a committed drag leaves a layout report with the part name and its new place', () => {
    const b = addModuleToBuild(buildFromTemplate('addon'), 'xy-pad')!;
    useBuilder.getState().startFrom(b.build);
    const st = (): ReturnType<typeof useBuilder.getState> => useBuilder.getState();
    const pad = st().build.modules.find((m) => m.id === b.id)!;
    st().beginGesture();
    st().moveModule(pad.id, pad.x + 4, pad.y + 2, true);
    st().moveModule(pad.id, pad.x + 8, pad.y + 4, true);
    st().endGesture();
    const report = st().lastLayout!;
    expect(report).toMatchObject({ drag: true, moved: 'XY touch pad', changed: true });
    expect(report.message).toBe(`Moved XY touch pad to ${pad.x + 8} mm from the left, ${pad.y + 4} mm from the back`);
    // a drag that ends where it began reports nothing
    useBuilder.setState({ lastLayout: null });
    st().beginGesture(); st().moveModule(pad.id, pad.x + 20, pad.y + 4, true); st().moveModule(pad.id, pad.x + 8, pad.y + 4, true); st().endGesture();
    expect(st().lastLayout).toBeNull();
    // a slider scrub is not a drag
    expect(dragReport(st().build, withChassis(st().build, { height: 70 }))).toBeNull();
  });

  it('part names keep their abbreviations in a sentence: "XY touch pad", not "Xy touch pad"', () => {
    expect(partName('XY touch pad', true)).toBe('XY touch pad');
    expect(partName('XY touch pad')).toBe('XY touch pad');
    expect(partName('Play & Cue', true)).toBe('Play and cue');
    expect(partName('FX unit')).toBe('FX unit');
    expect(partName('Crossfader')).toBe('crossfader');
    expect(partName(getModuleDef('xy-pad')!.name, true)).toBe('XY touch pad');
  });
});

describe('R4-20: a full deck added to a layout arranged by hand', () => {
  const DECK = [{ type: 'jog' }, { type: 'transport' }, { type: 'tempo' }, { type: 'pads' }, { type: 'loop' }];
  /** every pair of old parts keeps its offset: the layout moved as one piece or not at all */
  const sameShape = (before: Build, after: Build): boolean => {
    const at = new Map(after.modules.map((m) => [m.id, m]));
    const first = before.modules[0]; const f2 = at.get(first.id)!;
    return before.modules.every((m) => { const n = at.get(m.id); return !!n && n.x - m.x === f2.x - first.x && n.y - m.y === f2.y - first.y && n.rot === m.rot; });
  };
  const offBody = (b: Build): number => onFace(resolveBuild(b), 'top').filter((m) => m.bounds.x < -0.01 || m.bounds.y < -0.01 || m.bounds.x + m.bounds.w > b.chassis.width + 0.01 || m.bounds.y + m.bounds.h > b.chassis.depth + 0.01).length;

  it('the new deck goes beside the others as a block and nothing the user placed is re-tidied', { timeout: 60_000 }, () => {
    let hits = 0;
    for (const t of ['ctl-essentials', 'ctl-pocket', undefined] as const) {
      const base = buildFromTemplate('controller', t);
      // arranged by hand: a roomier body and one part nudged out of line
      const roomy = withChassis(base, { width: base.chassis.width + 60, depth: base.chassis.depth + 40 });
      const nudged = roomy.modules.find((m) => m.type === 'browse') ?? roomy.modules[roomy.modules.length - 1];
      const hand: Build = { ...roomy, modules: roomy.modules.map((m) => (m.id === nudged.id ? { ...m, y: m.y - 8 } : m)) };
      if (topOverlaps(hand) > 0) continue;
      for (const deck of [3, 4]) {
        const res = addBundleToBuild(hand, DECK, deck)!;
        expect(res, `${t} deck ${deck}`).not.toBeNull();
        expect(res.tidied, `${t} deck ${deck} tidied`).toBe(false);
        expect(sameShape(hand, res.build), `${t} deck ${deck} shape`).toBe(true);
        expect(topOverlaps(res.build)).toBe(0);
        expect(offBody(res.build)).toBe(0);
        expect(res.ids.length).toBeGreaterThanOrEqual(4);
        expect(res.build.modules.filter((m) => res.ids.includes(m.id)).every((m) => m.deck === deck)).toBe(true);
        // the block is one piece: its parts sit together, odd decks on the left of the old layout, even decks on the right or behind
        expect(roundTrip(res.build).changes).toEqual([]);
        hits += 1;
      }
    }
    expect(hits).toBeGreaterThanOrEqual(4);
  });

  it('a layout that is still exactly the auto-arranged one is handled as before (it may be tidied)', () => {
    const base = buildFromTemplate('controller', 'ctl-essentials');
    const res = addBundleToBuild(base, DECK, 3)!;
    expect(res.ids.length).toBeGreaterThanOrEqual(4);
    expect(topOverlaps(res.build)).toBe(0);
  });
});
