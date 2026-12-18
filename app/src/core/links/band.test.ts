/**
 * LINK13, step 1 of LINKED-PARTS.md section 7: the raised band's edge never runs through a part.
 * The owner's example: Club-style player, Body, Raised screen band, Step, drag "How far forward": the edge crossed
 * the middle of the waveform screen.
 */
import { beforeEach, describe, expect, it } from 'vitest';
import { buildFromLibrary } from '../library';
import { resolveBuild } from '../resolve';
import { validate } from '../rules';
import { useBuilder } from '../store';
import { buildFromTemplate } from '../templates';
import type { Build } from '../types';
import { bandCuts, bandStops, firstBandStop, snapBand } from './band';
import { bandEdge, bandLiftAt } from './edge';

const club = (): Build => buildFromTemplate('player', 'ply-club');
const withBand = (b: Build, share: number, shape: 'step' | 'wedge' = 'step'): Build => ({ ...b, chassis: { ...b.chassis, rearRise: 18, rearRiseDepth: share, rearRiseShape: shape } });
const st = () => useBuilder.getState();
const cutNames = (b: Build): string[] => bandCuts(resolveBuild(b)).map((m) => m.def.name);

describe('band stops', () => {
  it('the Club-style player: 151 mm the screen, 180 mm screen and hot cues, 229 mm everything behind the jog', () => {
    const stops = bandStops(club());
    expect(stops.map((s) => Math.round(s.edge))).toEqual([151, 180, 229]);
    expect(stops.map((s) => s.label)).toEqual(['The deck screen', 'Deck screen and hot cue buttons', 'Everything behind the jog wheel']);
    for (const s of stops) expect(cutNames(withBand(club(), s.share))).toEqual([]);
    expect(firstBandStop(club())).toBe(stops[0].share);
  });

  it('before LINK13 the tile\'s 28 % cut the screen; snapping takes it to a stop', () => {
    expect(cutNames(withBand(club(), 0.28))).toContain('Deck screen');
    const snapped = snapBand(club(), 0.28);
    expect(cutNames(withBand(club(), snapped))).toEqual([]);
    expect(snapped).toBe(bandStops(club())[0].share);
  });

  it('a clean edge is kept as asked; no band stays no band; no parts gives one stop at 30 %', () => {
    expect(snapBand(club(), 0.3895)).toBe(0.3895); // 180 mm: between hot cues and navigation, 2 mm clear of each
    expect(snapBand(club(), 0.39)).toBe(0.3885); // 180.2 mm is 1.8 mm from the navigation: to the stop
    expect(snapBand(club(), 0)).toBe(0);
    const empty = { ...club(), modules: [] };
    expect(bandStops(empty).map((s) => s.share)).toEqual([0.3]);
    expect(snapBand(empty, 0.45)).toBe(0.45);
  });
});

describe('the store snaps the band (setRaisedRear)', () => {
  beforeEach(() => { st().newBuild('player', 'ply-club'); });

  it('Step starts at the first stop, not at a fixed 28 %', () => {
    st().setRaisedRear({ shape: 'step', rise: 18 });
    expect(st().build.chassis.rearRiseDepth).toBe(bandStops(st().build)[0].share);
    expect(cutNames(st().build)).toEqual([]);
  });

  for (const shape of ['step', 'wedge'] as const) {
    it(`sweep 10 % to 60 % and back as a slider scrub (${shape}): no value cuts a part`, () => {
      st().setRaisedRear({ shape, rise: 18 });
      const seen = new Set<number>();
      st().beginGesture();
      const values = [...Array.from({ length: 51 }, (_, i) => 10 + i), ...Array.from({ length: 51 }, (_, i) => 60 - i)];
      for (const v of values) {
        st().setRaisedRear({ depth: v / 100 }, true);
        expect(cutNames(st().build), `at ${v} %`).toEqual([]);
        seen.add(st().build.chassis.rearRiseDepth!);
      }
      st().endGesture();
      // every stop is reached on the way
      for (const s of bandStops(st().build)) expect(seen.has(s.share)).toBe(true);
    });
  }

  it('arrow keys step from stop to stop (one percent past a stop goes to the next one)', () => {
    st().setRaisedRear({ shape: 'step', rise: 18 });
    const stops = bandStops(st().build).map((s) => s.share);
    const pct = (): number => Math.round(st().build.chassis.rearRiseDepth! * 100);
    st().setRaisedRear({ depth: (pct() + 1) / 100 });
    expect(st().build.chassis.rearRiseDepth).toBe(stops[1]);
    st().setRaisedRear({ depth: (pct() + 1) / 100 });
    expect(st().build.chassis.rearRiseDepth).toBe(stops[2]);
    st().setRaisedRear({ depth: (pct() - 1) / 100 });
    expect(st().build.chassis.rearRiseDepth).toBe(stops[1]);
  });
});

describe('resolve: onBand and lift (the 3D view draws from them, no centre test)', () => {
  it('a step lifts whole parts on the band by its rise; parts in front stay on the plate', () => {
    const stop = bandStops(club())[0];
    const r = resolveBuild(withBand(club(), stop.share));
    const screen = r.modules.find((m) => m.def.name === 'Deck screen')!;
    const jog = r.modules.find((m) => m.def.name === 'Jog wheel')!;
    expect(screen).toMatchObject({ onBand: true, lift: 18 });
    expect(jog).toMatchObject({ onBand: false, lift: -jog.drop });
  });

  it('a ramp lifts a part by the ramp height under its back edge', () => {
    const b = withBand(club(), bandStops(club())[2].share, 'wedge');
    const r = resolveBuild(b);
    const cues = r.modules.find((m) => m.def.name === 'Hot cue buttons')!;
    const edge = bandEdge(b.chassis)!;
    expect(cues.onBand).toBe(true);
    expect(cues.lift).toBeCloseTo(18 * (edge - cues.bounds.y) / edge, 6);
    expect(cues.lift).toBeCloseTo(bandLiftAt(b.chassis, cues.bounds.y), 6);
  });

  it('a part cut by the edge is not on the band; the rule names it with a fix that moves the edge to a stop', () => {
    const b = withBand(club(), 0.28);
    const r = resolveBuild(b);
    expect(r.modules.find((m) => m.def.name === 'Deck screen')!.onBand).toBe(false);
    const i = validate(r).issues.find((x) => x.ruleId === 'fit.band-cuts')!;
    expect(i).toMatchObject({ severity: 'warning', title: "The raised band's edge cuts deck screen (deck 1) and 1 more" });
    expect(i.fix).toMatchObject({ kind: 'setChassis', label: 'Move the band edge to 151 mm' });
    const fixed = withBand(club(), (i.fix as { patch: { rearRiseDepth: number } }).patch.rearRiseDepth);
    expect(validate(resolveBuild(fixed)).issues.some((x) => x.ruleId === 'fit.band-cuts')).toBe(false);
  });

  it('the panel drop is kept under a band: a recessed panel in front of the edge still lowers its parts', () => {
    const b0 = club();
    const jog = resolveBuild(b0).modules.find((m) => m.def.name === 'Jog wheel')!;
    const sections = [{ id: 'well', x: 0, y: jog.bounds.y - 2, w: b0.chassis.width, h: b0.chassis.depth - jog.bounds.y + 2, drop: 3 }];
    const banded = withBand({ ...b0, chassis: { ...b0.chassis, sections } }, bandStops(b0)[0].share);
    expect(resolveBuild(banded).modules.find((m) => m.def.name === 'Jog wheel')).toMatchObject({ drop: 3, lift: -3, onBand: false });
    // a panel that reaches under the band is drawn flush, so its parts in front of the edge sit at 0
    const under = withBand({ ...b0, chassis: { ...b0.chassis, sections: [{ ...sections[0], y: 0, h: b0.chassis.depth }] } }, bandStops(b0)[0].share);
    expect(resolveBuild(under).modules.find((m) => m.def.name === 'Jog wheel')).toMatchObject({ drop: 3, lift: 0 });
  });
});

describe('library units with a band (for the library engineer)', () => {
  it('CDJ-3000, CDJ-2000NXS2 and SC6000 styles cut a part; the XDJ-1000MK2 style is clean', async () => {
    const cuts: Record<string, string[]> = {};
    for (const id of ['pioneer-dj-cdj-3000', 'pioneer-dj-cdj-2000nxs2', 'denon-dj-sc6000-prime', 'pioneer-dj-xdj-1000mk2']) {
      cuts[id] = [...new Set(cutNames(await buildFromLibrary(id)))];
    }
    console.log('LINK13 library band cuts', JSON.stringify(cuts));
    expect(cuts['pioneer-dj-xdj-1000mk2']).toEqual([]);
    expect(cuts['pioneer-dj-cdj-3000'].length + cuts['pioneer-dj-cdj-2000nxs2'].length + cuts['denon-dj-sc6000-prime'].length).toBeGreaterThan(0);
  });
});
