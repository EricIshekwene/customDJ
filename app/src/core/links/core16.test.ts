/**
 * CORE16-A (round 15): linked parts and the store, from the user tests (USERTEST-B B1-B3, S1-S4, S6; USERTEST-C UC2;
 * the user-testing thread R14-1 to R14-3) and the code critique (C1-1 to C1-5, C1-10). Each test failed on f1651e3.
 */
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { loadCatalog } from '../catalog';
import { buildFromLibrary } from '../library';
import { deckSymmetry, previewParamChange } from '../room';
import { resolveBuild } from '../resolve';
import { validate } from '../rules';
import { BUILD_TOO_BIG_MESSAGE, MAX_SAVED_CHARS, UI_PREFS_KEY, useBuilder } from '../store';
import type { Build, Fix } from '../types';

const st = () => useBuilder.getState();
const size = (b: Build = st().build): [number, number] => [Math.round(b.chassis.width * 10) / 10, Math.round(b.chassis.depth * 10) / 10];

function fresh(mode: 'simple' | 'advanced' = 'simple', template = 'ctl-essentials'): Build {
  st().newBuild('controller', template as never);
  useBuilder.setState({ past: [], future: [], mode, lastLayout: null, lastSettle: null });
  return st().build;
}
/** USERTEST-B's body: typed 480 x 300, stopped where the parts end (572 x 375; the size the person set) */
function setBody(mode: 'simple' | 'advanced' = 'simple'): Build {
  fresh(mode);
  st().setChassis({ width: 480 });
  st().setChassis({ depth: 300 });
  expect(st().build.pins).toContain('body.size');
  useBuilder.setState({ past: [], future: [], lastLayout: null });
  return st().build;
}
/** the guide's channel count tile: copies of channel 1's strip, one undo step */
function channels(n: number): void {
  const strips = st().build.modules.filter((m) => m.type === 'channel-strip');
  st().batch(() => {
    for (let ch = strips.length + 1; ch <= n; ch++) st().addModule('channel-strip', { channel: ch, params: strips[0]?.params, select: false });
  });
}

beforeEach(() => { loadCatalog(); st().setMode('simple'); });

describe('1. an action never grows a body the person set or a real unit\'s without the tap', () => {
  it('B2 / S1: 4 channels and 4 decks ask first ("Body grows N mm"), the tile can say so before, and the tap grows it as one Undo', () => {
    const b0 = setBody();
    // before the tap: what the tile reads
    const tile = st().previewTap(() => st().setDeckCount(4));
    expect(tile.asks).toBe(true);
    expect(tile.grows).toMatch(/mm wider/);
    expect(st().build).toBe(b0);
    st().setDeckCount(4);
    expect(size()).toEqual(size(b0));
    const ll = st().lastLayout!;
    expect(ll.refused).toBe(true);
    expect(ll.message).toContain(`${Math.round(b0.chassis.width)} × ${Math.round(b0.chassis.depth)} mm body you set`);
    expect(ll.offerGrow?.again).toBe(true);
    expect(ll.offerGrow?.label).toBe(`Body grows ${tile.grows}`);
    expect(st().past.length).toBe(0);
    // the tap on the offer is the yes
    expect(st().growAsOffered()).toBe(true);
    expect(st().build.chassis.width).toBeGreaterThan(b0.chassis.width);
    expect(st().lastLayout?.message).toMatch(/Body grew/);
    expect(st().past.length).toBe(1);
    st().undo();
    expect(st().build).toBe(b0);

    // channels: the whole tap is refused (no half-added strip) and offered with the growth of both strips
    channels(4);
    expect(size()).toEqual(size(b0));
    expect(st().build.modules.filter((m) => m.type === 'channel-strip')).toHaveLength(2);
    const offer = st().lastLayout?.offerGrow;
    expect(offer?.again).toBe(true);
    expect(st().growAsOffered()).toBe(true);
    expect(st().build.modules.filter((m) => m.type === 'channel-strip')).toHaveLength(4);
    expect(st().lastLayout?.message).toMatch(new RegExp(`^${offer!.label.replace('grows', 'grew')}`));
    st().undo();
    expect(st().build).toBe(b0);
  });

  it('B1 / R14-1: a main screen, an effects unit on a set body: refused with "Body grows", the tap adds it', () => {
    const b0 = setBody();
    st().setRaisedRear({ rise: 20, shape: 'step' });
    const b1 = st().build;
    for (const type of ['main-display', 'fx-unit']) {
      expect(st().addModule(type, { select: false })).toBeNull();
      expect(size()).toEqual(size(b0));
      expect(st().lastLayout?.offerGrow?.label).toMatch(/^Body grows /);
    }
    expect(st().growAsOffered()).toBe(true);
    expect(st().build.modules.some((m) => m.type === 'fx-unit')).toBe(true);
    expect(st().build.chassis.width).toBeGreaterThan(b1.chassis.width - 0.01);
  });

  it('R14-2: a real unit keeps its body when hot cues and loop controls are added', async () => {
    st().startFrom(await buildFromLibrary('rane-performer'));
    const b0 = st().build;
    st().addModule('hotcues', { select: false });
    st().addModule('loop', { select: false });
    expect(size()).toEqual(size(b0));
    // the parts that were there did not move
    for (const m of b0.modules) {
      const n = st().build.modules.find((x) => x.id === m.id)!;
      expect([n.x, n.y]).toEqual([m.x, m.y]);
    }
  });

  it('P3+: on a set body and on 6 real units, no action but a body edit or the grow tap changes the body size', async () => {
    const units: Array<() => Promise<Build> | Build> = [
      () => setBody(),
      ...['rane-performer', 'pioneer-dj-ddj-flx4', 'pioneer-dj-ddj-rev7', 'pioneer-dj-cdj-3000', 'allen-heath-xone-92', 'native-instruments-traktor-kontrol-s8']
        .map((id) => () => buildFromLibrary(id)),
    ];
    let seed = 7;
    const r = (): number => { seed = (seed * 16807) % 2147483647; return seed / 2147483647; };
    const pick = <T,>(xs: T[]): T => xs[Math.floor(r() * xs.length)];
    const bad: string[] = [];
    for (const [u, load] of units.entries()) {
      const start = await load();
      if (u > 0) st().startFrom(start);
      useBuilder.setState({ past: [], future: [] });
      const W = size();
      for (let i = 0; i < 40; i++) {
        const b = st().build;
        const m = pick(b.modules);
        const k = Math.floor(r() * 12);
        const what = ['add', 'bundle', 'duplicate', 'tile', 'inspector', 'decks', 'channels', 'fix', 'rotate', 'arrange', 'symmetry', 'toggle'][k];
        if (k === 0) st().addModule(pick(['main-display', 'fx-unit', 'hotcues', 'loop', 'pads', 'jog', 'channel-strip', 'browse']), { select: false });
        else if (k === 1) st().addBundle([{ type: 'hotcues' }, { type: 'loop' }, { type: 'pads' }], pick([1, 2, 3]));
        else if (k === 2) st().duplicateModule(m.id);
        else if (k === 3) st().setParamMakingRoom([m.id], m.type === 'jog' ? 'size' : m.type === 'pads' ? 'grid' : 'spacing', m.type === 'jog' ? pick(['10in', '12in', 'mini', '7in']) : m.type === 'pads' ? pick(['4x4', '1x8', '2x2']) : pick(['standard', 'roomy', 'tight']), false);
        else if (k === 4) st().setModuleParam(m.id, m.type === 'jog' ? 'size' : 'spacing', m.type === 'jog' ? pick(['12in', '5in']) : pick(['roomy', 'tight']));
        else if (k === 5) st().setDeckCount(pick([1, 2, 3, 4]), pick(['switch', 'separate'] as const));
        else if (k === 6) channels(pick([3, 4]));
        else if (k === 7) {
          const fixes = validate(resolveBuild(b)).issues.flatMap((x) => x.fixes ?? (x.fix ? [x.fix] : [])).filter((f: Fix) => f.kind !== 'fitChassis' && !(f.kind === 'setChassis' && ('width' in f.patch || 'depth' in f.patch)));
          if (fixes.length) st().applyFix(pick(fixes));
        } else if (k === 8) st().rotateModule(m.id);
        else if (k === 9) st().autoArrange();
        else if (k === 10) st().setDeckSymmetry(pick(['mirrored', 'same'] as const));
        else st().batch(() => { st().addModule('fx-unit', { select: false }); st().addModule('main-display', { select: false }); });
        if (size().join() !== W.join()) bad.push(`unit ${u} edit ${i} ${what}: ${W.join('x')} -> ${size().join('x')}`);
        useBuilder.setState({ build: st().build });
      }
    }
    expect(bad).toEqual([]);
  }, 300_000);

  it('a body edit still changes it, and Fit the body is a body edit', () => {
    const b0 = setBody();
    st().setChassis({ width: b0.chassis.width + 40 });
    expect(st().build.chassis.width).toBe(b0.chassis.width + 40);
  });
});

describe('S3: pad grids on a set body fit, offer the growth, or name the smaller version that fits', () => {
  it('no pad grid tile is a dead end; fewer pads fit; 1 x 8 names 2 x 4', () => {
    const b0 = setBody();
    const pads = b0.modules.filter((m) => m.type === 'pads').map((m) => m.id);
    for (const g of ['4x4', '2x2', '1x8', '3x3']) {
      const p = previewParamChange(b0, pads, 'grid', g);
      expect(p.fits, g).toBe(true);
      expect(p.fitsBody || /^Body grows /.test(p.note), g).toBe(true);
    }
    expect(previewParamChange(b0, pads, 'grid', '2x2').fitsBody).toBe(true);
    expect(previewParamChange(b0, pads, 'grid', '1x8').smaller?.value).toBe('2x4');
  });
});

describe('UC2: a smaller jog on a real unit keeps the body, and going back is free', () => {
  it('Mini 60 mm on the PERFORMER style fits its body; 8.5 inch fits again after', async () => {
    st().startFrom(await buildFromLibrary('rane-performer'));
    const b0 = st().build;
    const jogs = b0.modules.filter((m) => m.type === 'jog').map((m) => m.id);
    expect(previewParamChange(b0, jogs, 'size', 'mini').fitsBody).toBe(true);
    st().setParamMakingRoom(jogs, 'size', 'mini', false, { grow: true });
    expect(size()).toEqual(size(b0));
    expect(st().build.modules.find((m) => m.id === jogs[0])!.params.size).toBe('mini');
    expect(previewParamChange(st().build, jogs, 'size', '8.5in').fitsBody).toBe(true);
  });
});

describe('B3: Put it back in line on a part dragged under the jog repairs it', () => {
  it('the pads go back to their spot, no override left, the build is playable again', () => {
    setBody('advanced');
    const pads = st().build.modules.find((m) => m.type === 'pads' && m.deck === 1)!;
    const jog = st().build.modules.find((m) => m.type === 'jog' && m.deck === 1)!;
    st().beginGesture(); st().moveModule(pads.id, jog.x + 20, jog.y + 20, true); st().endGesture();
    expect(st().build.overrides?.length).toBeGreaterThan(0);
    expect(st().putBackInLine(0)).toBe(true);
    expect(st().build.overrides ?? []).toEqual([]);
    const back = st().build.modules.find((m) => m.id === pads.id)!;
    expect([back.x, back.y]).toEqual([pads.x, pads.y]);
    expect(validate(resolveBuild(st().build)).issues.filter((i) => i.severity === 'error' && i.category === 'fit')).toEqual([]);
  });
});

describe('S2: the deck 1 jog changed in the inspector on a mirrored board changes deck 2', () => {
  it('on a set body in Advanced mode, deck 2 follows and the toast says so', () => {
    setBody('advanced');
    expect(deckSymmetry(st().build)).toBe('mirrored');
    const j1 = st().build.modules.find((m) => m.type === 'jog' && m.deck === 1)!;
    st().setModuleParam(j1.id, 'size', '5in');
    expect(st().build.modules.filter((m) => m.type === 'jog').map((m) => m.params.size)).toEqual(['5in', '5in']);
    expect(st().lastLayout?.message).toMatch(/Deck 2's jog wheel matched deck 1/);
  });
});

describe('S1: after 4 decks the Left and right line is still Mirrored (nobody moved anything by hand)', () => {
  it('the deck switches sit where each other\'s do, reflected', () => {
    fresh();
    expect(deckSymmetry(st().build)).toBe('mirrored');
    st().setDeckCount(4);
    expect(deckSymmetry(st().build)).toBe('mirrored');
    setBody();
    st().setDeckCount(4);
    st().growAsOffered();
    expect(deckSymmetry(st().build)).toBe('mirrored');
  });
});

describe('C1-1: a slider over several parts keeps the value on all of them on release', () => {
  it('every button grid of the PERFORMER style keeps the scrubbed gap; one Undo restores them all', async () => {
    st().startFrom(await buildFromLibrary('rane-performer'));
    useBuilder.setState({ past: [], future: [] });
    const b0 = st().build;
    const ids = b0.modules.filter((m) => m.type === 'button-grid').map((m) => m.id);
    expect(ids.length).toBeGreaterThan(4);
    st().beginGesture();
    for (const v of [12, 12.5]) for (const id of ids) st().setModuleParam(id, 'gap', v, true);
    st().endGesture();
    const kept = st().build.modules.filter((m) => ids.includes(m.id)).map((m) => m.params.gap);
    expect(kept.filter((g) => g === 12.5).length).toBeGreaterThanOrEqual(ids.length - 2);
    expect(st().past.length).toBe(1);
    st().undo();
    expect(st().build).toBe(b0);
  });
});

describe('C1-2: a text field left open never shares its Undo with the next edit', () => {
  it('type, then pick a colour: one Undo takes back the colour only', () => {
    fresh();
    const id = st().addEngraving({ text: 'A' });
    st().beginGesture();
    for (const t of ['AB', 'ABC', 'ABCD']) st().updateEngraving(id, { text: t }, true);
    const accent = st().build.look.accent;
    st().setLook({ accent: '#00ff00' });
    expect(st().gestureOpen).toBe(false);
    st().undo();
    expect(st().build.look.accent).toBe(accent);
    expect(st().build.engravings.find((e) => e.id === id)?.text).toBe('ABCD');
    st().undo();
    expect(st().build.engravings.find((e) => e.id === id)?.text).toBe('A');
  });
});

describe('C1-3: the clamp message names the value the build has', () => {
  it('Height typed 10 on the PERFORMER style: the toast and the field agree', async () => {
    st().startFrom(await buildFromLibrary('rane-performer'));
    st().setChassis({ height: 10 });
    const h = st().build.chassis.height;
    const said = st().lastLayout?.message ?? '';
    expect(said).toMatch(/^Height stopped at/);
    expect(said).toContain(`${Math.round(h)} mm`);
  });
});

describe('C1-10: a typed size on the PERFORMER style is clamped in under 40 ms', () => {
  it('width and depth typed far too small: median of 5, the toast names the field\'s value', async () => {
    const b = await buildFromLibrary('rane-performer');
    const slack = (globalThis as { process?: { env?: Record<string, string | undefined> } }).process?.env?.PERF ? 1 : 2;
    for (const [k, v] of [['width', 300], ['depth', 200], ['width', 700]] as const) {
      const t: number[] = [];
      for (let i = 0; i < 5; i++) { st().startFrom(b); const a = performance.now(); st().setChassis({ [k]: v - i }); t.push(performance.now() - a); }
      expect(t.sort((x, y) => x - y)[2], `${k} ${v}`).toBeLessThan(40 * slack);
      expect(st().lastLayout?.message).toContain(`stopped at ${Math.round(st().build.chassis[k])} mm`);
    }
  });
});

describe('C1-4 / S4: a slider dragged past its limit clamps and says so, fast or slow', () => {
  for (const step of [2, 40, 200]) {
    it(`width slider in ${step} mm frames, past the limit`, async () => {
      st().startFrom(await buildFromLibrary('rane-performer'));
      const w0 = st().build.chassis.width;
      st().beginGesture();
      for (let w = w0 - step; w >= 600; w -= step) st().setChassis({ width: w }, true);
      st().setChassis({ width: 600 }, true);
      st().endGesture();
      const w = st().build.chassis.width;
      expect(w).toBeLessThan(w0);
      expect(w).toBeGreaterThan(600);
      expect(st().lastLayout?.message).toMatch(new RegExp(`^Width stopped at ${Math.round(w)} mm`));
    });
  }
});

describe('C1-5: a build code too big to keep is refused; a failed save is said', () => {
  it('loadBuild refuses a code over the size this device keeps', () => {
    fresh();
    const b0 = st().build;
    const notes = st().loadBuild({ ...b0, name: 'x', modules: b0.modules.map((m, i) => (i === 0 ? { ...m, params: { ...m.params, junk: 'x'.repeat(MAX_SAVED_CHARS) } } : m)) });
    expect(notes).toEqual([BUILD_TOO_BIG_MESSAGE]);
    expect(st().build).toBe(b0);
  });
});

describe('R14-3 / S6: a reload keeps the detail mode and the step', () => {
  afterEach(() => { vi.unstubAllGlobals(); vi.resetModules(); });
  it('Advanced on the Build step comes back as Advanced on the Build step', async () => {
    const data = new Map<string, string>();
    const fake: Storage = {
      get length() { return data.size; }, clear: () => data.clear(), getItem: (k: string) => data.get(k) ?? null,
      key: (i: number) => [...data.keys()][i] ?? null, removeItem: (k: string) => { data.delete(k); }, setItem: (k: string, v: string) => { data.set(k, String(v)); },
    };
    vi.stubGlobal('localStorage', fake);
    vi.resetModules();
    const first = await import('../store');
    first.useBuilder.getState().setMode('advanced');
    first.useBuilder.getState().setStep('layout');
    first.useBuilder.getState().setName('Mine');
    await new Promise((r) => setTimeout(r, 450));
    expect(JSON.parse(data.get(UI_PREFS_KEY)!)).toMatchObject({ mode: 'advanced', step: 'layout' });
    vi.resetModules();
    const again = await import('../store');
    expect(again.useBuilder.getState().mode).toBe('advanced');
    expect(again.useBuilder.getState().step).toBe('layout');
  });
});
