/**
 * Round 8: tilt is the slope of the whole unit, rear legs, and the body edited like a product (core/BODY.md).
 */
import { beforeEach, describe, expect, it } from 'vitest';
import { bodyNeeds, sectionPreset, sectionPresetOf, sectionsForPreset, setSlimness, slimRange, slimnessOf } from './body';
import { loadCatalog } from './catalog';
import { MAX_OVERALL_HEIGHT, bodyShape, maxTilt, overallHeight, rearSupport, shellHeightFrom, tiltForRise, tiltRise } from './defaults';
import { describeSize } from './describe';
import { resolveBuild } from './resolve';
import { validate } from './rules';
import { sanitizeBuildReport } from './sanitize';
import { useBuilder } from './store';
import type { Build } from './types';
import { firstBandStop } from './links/band';

const st = () => useBuilder.getState();
const reload = (b: Build): ReturnType<typeof sanitizeBuildReport> => sanitizeBuildReport(JSON.parse(JSON.stringify(b)));

beforeEach(() => {
  loadCatalog();
  st().newBuild('controller', 'ctl-essentials');
  useBuilder.setState({ past: [], future: [], lastLayout: null });
});

describe('tilt', () => {
  it('tiltRise is depth x tan(tilt): the mm the rear edge is lifted', () => {
    expect(tiltRise({ depth: 360, tilt: 0 })).toBe(0);
    expect(tiltRise({ depth: 360, tilt: 6 })).toBeCloseTo(360 * Math.tan((6 * Math.PI) / 180), 1);
    expect(tiltRise({ depth: 360, tilt: 99 })).toBe(tiltRise({ depth: 360, tilt: 15 }));
    expect(tiltForRise({ depth: 360 }, tiltRise({ depth: 360, tilt: 6 }))).toBe(6);
    expect(bodyShape({ depth: 360, tilt: 6 }).tiltRise).toBe(tiltRise({ depth: 360, tilt: 6 }));
  });

  it('overall height and the size text include the slope', () => {
    const c = { ...st().build.chassis, tilt: 6, feetHeight: 4 };
    const h = overallHeight(c, 18);
    expect(h.front).toBe(c.height + 4);
    expect(h.rear).toBeCloseTo(h.front + tiltRise(c), 1);
    expect(h.overall).toBeCloseTo(h.rear + 18, 1);
    const d = describeSize({ chassis: c });
    expect(d.rear).toBe(`Rear sits ${Math.round(tiltRise(c))} mm higher`);
    expect(d.text).toMatch(/mm tall at the front\. Rear sits \d+ mm higher, on rear legs\.$/);
    expect(describeSize({ chassis: { ...c, tilt: 0 } }).rear).toBe('');
    expect(shellHeightFrom(120, { tallest: 18, feet: 5, tiltRise: 30 })).toBe(shellHeightFrom(90, { tallest: 18, feet: 5 }));
  });

  it('a tilt that would push the rear edge past the limit is clamped, with a note', () => {
    const tall = { ...st().build, chassis: { ...st().build.chassis, depth: 700, height: 200, tilt: 15 } };
    const room = maxTilt(tall.chassis);
    expect(room).toBeLessThan(15);
    expect(overallHeight({ ...tall.chassis, tilt: room }).rear).toBeLessThanOrEqual(MAX_OVERALL_HEIGHT);
    const back = reload(tall);
    expect(back.build!.chassis.tilt).toBe(room);
    expect(back.changes.join(' ')).toMatch(/Tilt limited to .* so the rear edge stays under 330 mm/);
    expect(reload({ ...tall, chassis: { ...tall.chassis, tilt: 40 } }).build!.chassis.tilt).toBeLessThanOrEqual(15);
  });

  it('the store clamps tilt the same way and says so', () => {
    st().setChassis({ depth: 700, height: 200 });
    st().setTilt(15);
    expect(st().build.chassis.tilt).toBe(maxTilt(st().build.chassis));
    expect(st().lastLayout?.message).toMatch(/Tilt limited to/);
    st().setTilt(3);
    expect(st().build.chassis.tilt).toBe(3);
    st().setChassis({ tilt: 99 });
    expect(st().build.chassis.tilt).toBeLessThanOrEqual(15);
  });

  it('rear legs fit themselves when tilted; switching them off raises a rule with fixes', () => {
    const b = st().build;
    expect(rearSupport(b.chassis)).toMatchObject({ kind: 'none', needed: false, height: 0 });
    const tilted = { ...b, chassis: { ...b.chassis, tilt: 8 } };
    expect(rearSupport(tilted.chassis)).toMatchObject({ kind: 'legs', held: true, height: Math.round((tiltRise(tilted.chassis) + 4) * 10) / 10 });
    const ids = (x: Build): string[] => validate(resolveBuild(x)).issues.map((i) => i.ruleId);
    expect(ids(tilted)).not.toContain('body.tilt-support');
    const bare = { ...tilted, chassis: { ...tilted.chassis, rearLegs: 'none' as const } };
    const issue = validate(resolveBuild(bare)).issues.find((i) => i.ruleId === 'body.tilt-support')!;
    expect(issue.fixes!.map((f) => f.label)).toEqual(['Add rear legs', 'Use a wedge', 'Make it flat']);
    useBuilder.getState().loadBuild(bare);
    st().applyFix(issue.fix!);
    expect(st().build.chassis.rearLegs).toBe('legs');
    expect(ids(st().build)).not.toContain('body.tilt-support');
    expect(rearSupport({ ...tilted.chassis, rearLegs: 'wedge' }).kind).toBe('wedge');
  });

  it('rearLegs and bevel survive a reload; odd values are dropped', () => {
    const b = { ...st().build, chassis: { ...st().build.chassis, tilt: 5, rearLegs: 'wedge' as const, bevel: 4 } };
    const back = reload(b);
    expect(back.changes).toEqual([]);
    expect(back.build!.chassis).toEqual(b.chassis);
    const odd = reload({ ...b, chassis: { ...b.chassis, rearLegs: 'stilts' as unknown as 'legs', bevel: 99 } });
    expect(odd.build!.chassis.rearLegs).toBeUndefined();
    expect(odd.build!.chassis.bevel).toBe(12);
  });
});

describe('how slim', () => {
  it('maps 0..1 onto height, tray share and bevel, never below what the parts need', () => {
    const b = st().build;
    const [lo, hi] = slimRange(b);
    expect(lo).toBe(bodyNeeds(b).minHeight);
    const slim = setSlimness(b, 1); const chunky = setSlimness(b, 0);
    expect(slim.chassis.height).toBe(lo); expect(chunky.chassis.height).toBe(hi);
    expect(slim.chassis.trayHeight).toBe(0.3); expect(chunky.chassis.trayHeight).toBe(0.5);
    expect(slim.chassis.bevel).toBe(2); expect(chunky.chassis.bevel).toBe(8);
    expect(slimnessOf(slim)).toBe(1); expect(slimnessOf(chunky)).toBe(0);
    expect(slimnessOf(setSlimness(b, 0.5))).toBeCloseTo(0.5, 1);
    expect(setSlimness(slim, 1)).toBe(slim);
    // the slimmest body still passes the sockets rule
    expect(validate(resolveBuild(slim)).issues.map((i) => i.ruleId)).not.toContain('fit.sockets');
  });

  it('a mains inlet and XLR outputs keep the slim body taller', () => {
    const b = st().build;
    const pro = { ...b, system: { ...b.system, power: 'internal-psu' as const, masterOut: ['xlr' as const] } };
    expect(bodyNeeds(pro).minHeight).toBeGreaterThan(bodyNeeds({ ...b, system: { ...b.system, power: 'usb-bus', masterOut: [], headphones: [], micInputs: 0 } }).minHeight);
    expect(bodyNeeds(pro).reason).toBe('the sockets on the back');
  });

  it('store actions are undoable and sliders can scrub', () => {
    const h0 = st().build.chassis.height;
    st().beginGesture();
    st().setSlimness(0.2, true); st().setSlimness(0.9, true);
    st().endGesture();
    expect(st().past).toHaveLength(1);
    st().undo();
    expect(st().build.chassis.height).toBe(h0);
    st().setFeet({ style: 'tall', height: 99 });
    expect(st().build.chassis).toMatchObject({ feet: 'tall', feetHeight: 30 });
    // LINK13: a band with no depth yet starts at the first stop (an edge in a gap between rows of parts), not at 0.3
    const first = firstBandStop(st().build);
    st().setRaisedRear({ rise: 25 });
    expect(st().build.chassis).toMatchObject({ rearRise: 25, rearRiseDepth: first });
    st().setEndCaps('rails'); st().setCorner(999); st().setRearLegs('wedge'); st().setBevel(5); st().setRearLift(30);
    expect(st().build.chassis).toMatchObject({ endCaps: 'rails', corner: 60, rearLegs: 'wedge', bevel: 5 });
    expect(st().build.chassis.tilt).toBe(tiltForRise(st().build.chassis, 30));
    const n = st().past.length;
    st().undo();
    expect(st().past.length).toBe(n - 1);
  });
});

describe('panel presets', () => {
  it('three panels follow the parts: every deck part in a deck panel, every mixer part in the mixer panel', () => {
    const b = sectionPreset(st().build, 'three-panel');
    const s = b.chassis.sections!;
    expect(s.map((x) => x.id)).toEqual(['deck-l', 'mixer', 'deck-r']);
    expect(s[0].w + s[1].w + s[2].w).toBe(b.chassis.width);
    for (const m of resolveBuild(b).modules) {
      const cx = m.bounds.x + m.bounds.w / 2;
      if (m.def.scope === 'deck') expect(m.sectionId).toMatch(/^deck-/);
      else expect(cx >= s[1].x && cx <= s[1].x + s[1].w ? 'mixer' : m.sectionId).toBe('mixer');
    }
    expect(sectionPresetOf(b)).toBe('three-panel');
    expect(reloadClean(b)).toBe(true);
  });

  it('mixer recess sinks the faders, raised decks lift the deck panels, none clears', () => {
    const recess = sectionPreset(st().build, 'mixer-recess');
    const faders = recess.chassis.sections!.find((x) => x.id === 'faders')!;
    expect(faders.drop).toBe(3);
    const xf = resolveBuild(recess).modules.find((m) => m.def.type === 'crossfader');
    if (xf) expect(xf.drop).toBe(3);
    const raised = sectionsForPreset(st().build, 'decks-raised');
    expect(raised.filter((x) => x.drop === -2).map((x) => x.id)).toEqual(['deck-l', 'deck-r']);
    st().setSectionPreset('mixer-recess');
    expect(sectionPresetOf(st().build)).toBe('mixer-recess');
    st().setSectionPreset('none');
    expect(st().build.chassis.sections).toEqual([]);
    st().undo();
    expect(st().build.chassis.sections).toHaveLength(4);
    expect(sectionsForPreset({ ...st().build, modules: [] }, 'three-panel')).toHaveLength(3);
  });
});

function reloadClean(b: Build): boolean {
  const back = reload(b);
  return back.changes.length === 0 && JSON.stringify(back.build!.chassis.sections) === JSON.stringify(b.chassis.sections);
}
