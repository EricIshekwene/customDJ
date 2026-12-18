/**
 * PINS14 (round 14): pins, flow rank, overrides, clamp or refuse (session/LINKED-PARTS.md 4.2, 4.5; tests P2, P3,
 * P6, P7 of section 6, and "body first, then a 10 inch jog").
 */
import { beforeEach, describe, expect, it } from 'vitest';
import { useBuilder } from './store';
import { sanitizeBuild } from './sanitize';
import { paramMakingRoom, previewParamChange } from './room';
import { PIN_BAND, PIN_SIZE, RANK_EDIT, RANK_FREE, editTargets, isPinned, overrideText, partPin, placePin, pruneOverrides, rankOn, settleCtx, withOverrides, withPins, withoutLayoutPins } from './links/pins';
import { buildCodeText, parseBuildCode } from '../ui/buildCode';
import { SIZE_LIMITS } from './defaults';
import type { Build, Edit } from './types';
import { getModuleDef } from './registry';
import { resolveBuild } from './resolve';
import { bandCuts, bandStops } from './links/band';

const st = () => useBuilder.getState();
const fresh = (base: Build['base'], id: string): Build => {
  st().newBuild(base, id);
  useBuilder.setState({ past: [], future: [], mode: 'simple', lastLayout: null, lastSettle: null });
  return st().build;
};
/** a tiny seeded random (mulberry32) */
const rng = (seed: number) => () => { seed |= 0; seed = (seed + 0x6d2b79f5) | 0; let t = Math.imul(seed ^ (seed >>> 15), 1 | seed); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };

beforeEach(() => { fresh('controller', 'ctl-essentials'); });

describe('pins: written by the person, never by a template', () => {
  it('a template, a new build and a loaded old build have no pins or overrides (old builds behave as before)', () => {
    expect(st().build.pins).toBeUndefined();
    expect(st().build.overrides).toBeUndefined();
    const old = JSON.parse(JSON.stringify(st().build)) as Build;
    st().loadBuild(old);
    expect(st().build.pins).toBeUndefined();
    expect(st().build.overrides).toBeUndefined();
  });

  it('body controls, the inspector and guide tiles pin what they set; Start over clears; auto-arrange clears layout pins', () => {
    const b = st().build;
    const jog = b.modules.find((m) => m.type === 'jog')!;
    st().setChassis({ width: b.chassis.width + 20 });
    expect(st().build.pins).toEqual([PIN_SIZE]);
    st().setModuleParam(jog.id, 'ring', true);
    expect(isPinned(st().build, partPin(jog.id, 'ring'))).toBe(true);
    st().moveModule(jog.id, jog.x, jog.y + 2);
    st().rotateModule(jog.id);
    expect(isPinned(st().build, placePin(jog.id))).toBe(true);
    st().autoArrange();
    expect(isPinned(st().build, placePin(jog.id))).toBe(false);
    expect(isPinned(st().build, PIN_SIZE)).toBe(true);
    st().newBuild('controller', 'ctl-essentials');
    expect(st().build.pins).toBeUndefined();
  });

  it('a pin set again moves to the end; a removed part drops its pins', () => {
    const b = st().build;
    const [a, c] = b.modules;
    let x = withPins(b, [partPin(a.id, 'size'), partPin(c.id, 'size')]);
    x = withPins(x, [partPin(a.id, 'size')]);
    expect(x.pins).toEqual([partPin(c.id, 'size'), partPin(a.id, 'size')]);
    expect(withPins(x, [partPin(a.id, 'size')])).toBe(x);
    st().setModuleParam(a.id, 'ring', true);
    st().removeModule(a.id);
    expect((st().build.pins ?? []).some((t) => t.includes(a.id))).toBe(false);
  });

  it('edit targets: body fields map to body pins, params and moves to the part', () => {
    expect(editTargets({ kind: 'size', field: 'width,depth' })).toEqual([PIN_SIZE]);
    expect(editTargets({ kind: 'band', field: 'rearRiseDepth' })).toEqual([PIN_BAND]);
    expect(editTargets({ kind: 'param', ids: ['a', 'b'], field: 'size' })).toEqual(['part:a.size', 'part:b.size']);
    expect(editTargets({ kind: 'move', ids: ['a'] })).toEqual(['part:a.place']);
    expect(editTargets({ kind: 'other' })).toEqual([]);
    expect(editTargets({ kind: 'load' })).toEqual([]);
  });
});

describe('rank: Body first, then the part chapters in flow order; the more recent wins inside a chapter', () => {
  it('ranks', () => {
    const b = st().build;
    const jog = b.modules.find((m) => m.type === 'jog')!;
    const pads = b.modules.find((m) => m.type === 'pads')!;
    const jog2 = b.modules.find((m) => m.type === 'jog' && m.id !== jog.id)!;
    const x = withPins(b, [partPin(pads.id, 'grid'), partPin(jog.id, 'size'), PIN_SIZE, partPin(jog2.id, 'size')]);
    const body = rankOn(x, PIN_SIZE);
    const j1 = rankOn(x, partPin(jog.id, 'size'));
    const j2 = rankOn(x, partPin(jog2.id, 'size'));
    const p = rankOn(x, partPin(pads.id, 'grid'));
    expect(body).toBeLessThan(j1); // Body beats every part, though set later
    expect(j2).toBeLessThan(j1); // inside the jog chapter the more recent pin wins
    expect(j1).toBeLessThan(p); // jogs come before pads in the controller flow
    const e: Edit = { kind: 'param', ids: [pads.id], field: 'padSize' };
    expect(rankOn(b, partPin(pads.id, 'padSize'), e)).toBe(RANK_EDIT);
    expect(rankOn(b, partPin(pads.id, 'padSize'))).toBe(RANK_FREE);
    const ctx = settleCtx(b, x, e);
    expect(ctx.protects(x, PIN_SIZE)).toBe(true);
    expect(ctx.protects(x, placePin(pads.id))).toBe(true); // the current edit's part
    expect(ctx.protects(x, PIN_BAND)).toBe(false);
    expect(ctx.protects(x, 'part:gone.size')).toBe(false);
    expect(ctx.rankOf(PIN_SIZE)).toBe(body);
  });
});

describe('body first, then a 10 inch jog: the smaller jog is offered, the body never grows without the tap', () => {
  for (const [base, id] of [['controller', 'ctl-essentials'], ['player', 'ply-club']] as const) {
    it(id, () => {
      const b0 = fresh(base, id);
      st().setChassis({ width: b0.chassis.width + 10 });
      const pinned = st().build;
      expect(isPinned(pinned, PIN_SIZE)).toBe(true);
      const jogs = pinned.modules.filter((m) => m.type === 'jog').map((m) => m.id);
      const big = ['10in', '12in'].find((v) => paramMakingRoom(pinned, jogs, 'size', v, { grow: false }).needsGrow)!;
      expect(big).toBeDefined();
      // Simple mode, no yes: refused, nothing changes, the smaller version that fits is named
      const res = paramMakingRoom(pinned, jogs, 'size', big, { grow: false });
      expect(res.how).toBe('refused');
      expect(res.build).toBe(pinned);
      expect(res.smaller).toBeDefined();
      expect(res.message).toMatch(/needs? the body to grow .* fits this body/);
      // the tiles: the big one reads "Body grows N mm", the smaller one "Fits this body"
      const tile = previewParamChange(pinned, jogs, 'size', big);
      expect(tile.bodyPinned).toBe(true);
      expect(tile.note).toMatch(/^Body grows /);
      const small = previewParamChange(pinned, jogs, 'size', res.smaller!.value);
      expect(small.fitsBody).toBe(true);
      if (small.resizes) expect(small.note).toMatch(/^Fits this body/);
      // every later part edit that is not the tap leaves the body as it is
      st().setParamMakingRoom(jogs, 'size', big, false, { grow: false });
      expect(st().build.chassis.width).toBe(pinned.chassis.width);
      expect(st().build.chassis.depth).toBe(pinned.chassis.depth);
      // the tap on "Body grows N mm" is the yes: the body grows and is no longer pinned
      // R7-16: the tap passes its yes (a call without it never grows a pinned body)
      const tapped = st().setParamMakingRoom(jogs, 'size', big, false, { grow: true });
      expect(tapped.how).not.toBe('refused');
      const after = st().build;
      expect(after.chassis.width * after.chassis.depth).toBeGreaterThan(pinned.chassis.width * pinned.chassis.depth);
      expect(isPinned(after, PIN_SIZE)).toBe(false);
      // one undo gives the pinned body back (P6)
      st().undo();
      expect(st().build).toBe(pinned);
    });
  }

  it('an unpinned body (an old build) still grows as before', () => {
    const b = st().build;
    const jogs = b.modules.filter((m) => m.type === 'jog').map((m) => m.id);
    const res = paramMakingRoom(b, jogs, 'size', '12in');
    expect(res.how).not.toBe('refused');
    expect(res.needsGrow).toBeUndefined();
  });
});

describe('P3: a pinned body changes only on a body edit or a grow tile', () => {
  it('30 seeds x 20 random part edits on two starters', () => {
    for (const [base, id] of [['controller', 'ctl-essentials'], ['player', 'ply-club']] as const) {
      for (let seed = 1; seed <= 30; seed++) {
        const r = rng(seed * 7919);
        const b0 = fresh(base, id);
        st().setChassis({ depth: b0.chassis.depth + 10 });
        const W = st().build.chassis.width; const D = st().build.chassis.depth;
        for (let i = 0; i < 20; i++) {
          const b = st().build;
          const m = b.modules[Math.floor(r() * b.modules.length)];
          const pick = r();
          if (pick < 0.35) {
            const key = m.type === 'jog' ? 'size' : m.type === 'pads' ? 'padSize' : 'ring';
            const vals = m.type === 'jog' ? ['5in', '7in', 'club', '10in', '12in'] : m.type === 'pads' ? ['small', 'large'] : [true, false];
            st().setParamMakingRoom([m.id], key, vals[Math.floor(r() * vals.length)], false, { grow: false });
          } else if (pick < 0.55) {
            const key = m.type === 'jog' ? 'size' : 'ring';
            const vals = m.type === 'jog' ? ['7in', '10in'] : [true, false];
            st().setModuleParam(m.id, key, vals[Math.floor(r() * vals.length)]);
          } else if (pick < 0.8) {
            st().moveModule(m.id, m.x + Math.round((r() - 0.5) * 60), m.y + Math.round((r() - 0.5) * 60));
          } else if (pick < 0.9) {
            st().rotateModule(m.id);
          } else {
            st().setLook({ accent: r() < 0.5 ? '#ff0000' : '#00ff00' });
          }
          expect([seed, i, st().build.chassis.width, st().build.chassis.depth]).toEqual([seed, i, W, D]);
        }
      }
    }
  });
});

describe('P2: the edited field ends at the value asked, or the nearest stop or limit', () => {
  it('body width and tilt', () => {
    const r = rng(42);
    for (let i = 0; i < 12; i++) {
      const was = st().build.chassis.width;
      const ask = Math.round(SIZE_LIMITS.width[0] + r() * (SIZE_LIMITS.width[1] - SIZE_LIMITS.width[0]));
      st().setChassis({ width: ask });
      const now = st().build.chassis.width;
      const s = st().lastSettle;
      // as asked (or the body's own limit), or clamped / refused between the old value and the new
      if (s?.refused) expect(now).toBe(was);
      else if (s?.clamped) expect(Math.min(was, ask) <= now && now <= Math.max(was, ask)).toBe(true);
      else expect(Math.abs(now - Math.min(Math.max(ask, SIZE_LIMITS.width[0]), SIZE_LIMITS.width[1]))).toBeLessThan(GRID_TOL);
    }
    st().setTilt(89);
    expect(st().build.chassis.tilt).toBeLessThanOrEqual(89);
    expect(st().lastLayout?.message ?? '').toMatch(/Tilt limited|^$/);
  });
});
const GRID_TOL = 10.01;

describe('P6: one Undo restores the build before the edit', () => {
  it('every kind of edit', () => {
    const b = st().build;
    const jog = b.modules.find((m) => m.type === 'jog')!;
    const steps: Array<() => void> = [
      () => st().setChassis({ width: st().build.chassis.width + 30 }),
      () => st().setChassis({ depth: st().build.chassis.depth + 20, width: st().build.chassis.width + 10 }),
      () => st().setModuleParam(jog.id, 'ring', true),
      () => st().setParamMakingRoom([jog.id], 'size', '7in'),
      () => st().moveModule(jog.id, jog.x + 8, jog.y),
      () => st().rotateModule(jog.id),
      () => st().setRaisedRear({ rise: 20 }),
      () => st().setTilt(4),
      () => st().setDeckCount(4),
      () => st().autoArrange(),
    ];
    for (const step of steps) {
      const before = st().build;
      step();
      if (st().build === before) continue;
      st().undo();
      expect(st().build).toBe(before);
      st().redo();
    }
  });
});

describe('P7: pins and overrides survive sanitize, a reload and the build code', () => {
  it('kept as they were; junk dropped; parts that are gone drop theirs', () => {
    const b = st().build;
    const [a, c] = b.modules;
    let x = withPins(b, [PIN_SIZE, partPin(a.id, 'size'), placePin(c.id)]);
    x = withOverrides(x, [{ link: 'band-whole-parts', ids: [a.id] }, { link: 'on-body', ids: [c.id, a.id] }]);
    const back = sanitizeBuild(JSON.parse(JSON.stringify(x)))!;
    expect(back.pins).toEqual(x.pins);
    expect(back.overrides).toEqual(x.overrides);
    const code = parseBuildCode(buildCodeText(x));
    expect(code.ok).toBe(true);
    st().loadBuild(JSON.parse(buildCodeText(x)) as Build);
    expect(st().build.pins).toEqual(x.pins);
    expect(st().build.overrides).toEqual(x.overrides);
    const junk = { ...JSON.parse(JSON.stringify(x)), pins: [7, 'body.size', 'part:nope.size', '<script>', PIN_SIZE], overrides: [{ link: 'x', ids: ['nope'] }, null, { link: 'Bad Link', ids: [] }, { link: 'on-body', ids: [a.id] }] };
    const clean = sanitizeBuild(junk)!;
    expect(clean.pins).toEqual([PIN_SIZE]);
    expect(clean.overrides).toEqual([{ link: 'on-body', ids: [a.id] }]);
  });
});

describe('overrides (Advanced mode)', () => {
  it('a forced edit keeps what it breaks; Simple mode never forces; a later edit of those parts ends it', () => {
    const b = st().build;
    const jog = b.modules.find((m) => m.type === 'jog')!;
    // Simple mode: forcing() changes nothing about the edit
    st().forcing(() => st().moveModule(jog.id, jog.x + 4, jog.y));
    expect(st().lastSettle?.edit.forced).toBeUndefined();
    useBuilder.setState({ mode: 'advanced' });
    st().forcing(() => st().setModuleParam(jog.id, 'ring', true));
    expect(st().lastSettle?.edit.forced).toBe(true);
    // pruning: an override ends when a later (not forced) edit changes its parts
    const o = withOverrides(st().build, [{ link: 'controls-clear', ids: [jog.id] }]);
    expect(pruneOverrides(o, { kind: 'param', ids: [jog.id], field: 'size' }).overrides).toBeUndefined();
    expect(pruneOverrides(o, { kind: 'param', ids: [jog.id], field: 'size', forced: true })).toBe(o);
    expect(pruneOverrides(o, { kind: 'other', ids: [jog.id], field: 'override:on-body' })).toBe(o);
  });

  it('"Put it back in line" drops the override as one undo step', () => {
    useBuilder.setState({ mode: 'advanced' });
    const b = st().build;
    const jog = b.modules.find((m) => m.type === 'jog')!;
    const x = withOverrides(b, [{ link: 'band-whole-parts', ids: [jog.id] }]);
    st().loadBuild(x);
    const before = st().build;
    expect(st().build.overrides).toHaveLength(1);
    expect(st().putBackInLine(0)).toBe(true);
    expect(st().build.overrides).toBeUndefined();
    expect(st().putBackInLine(0)).toBe(false);
    st().undo();
    expect(st().build).toBe(before);
  });

  it('"Keep it my way" needs Advanced mode and a repair to keep', () => {
    const jog = st().build.modules.find((m) => m.type === 'jog')!;
    st().setModuleParam(jog.id, 'ring', true);
    expect(st().keepItMyWay()).toBe(false); // Simple mode
    useBuilder.setState({ mode: 'advanced' });
    st().setLook({ accent: '#123456' });
    expect(st().keepItMyWay()).toBe(false); // nothing was repaired
  });

  it('Advanced mode: a band forced through a part stays there as an override; Simple mode moves it to a clean edge', () => {
    fresh('player', 'ply-club');
    st().setRaisedRear({ rise: 20, shape: 'step' });
    st().setChassis({ rearRiseDepth: 0.2 });
    expect(st().build.chassis.rearRiseDepth).not.toBe(0.2);
    expect(st().build.overrides).toBeUndefined();
    useBuilder.setState({ mode: 'advanced' });
    st().forcing(() => st().setChassis({ rearRiseDepth: 0.2 }));
    expect(st().build.chassis.rearRiseDepth).toBe(0.2);
    const kept = st().build.overrides ?? [];
    expect(kept.length).toBeGreaterThan(0);
    expect(kept.every((o) => o.link === 'band-whole-parts')).toBe(true);
    expect(overrideText(st().build, kept[0])).toMatch(/^Band edge runs through: /);
    // a later band edit that is not forced ends the band's overrides
    useBuilder.setState({ mode: 'simple' });
    st().setRaisedRear({ depth: 0.5 });
    expect(st().build.overrides).toBeUndefined();
  });

  it('Simple mode: a body made too narrow stops at the narrowest buildable width, or is refused with the reason', () => {
    const w0 = st().build.chassis.width;
    st().setChassis({ width: SIZE_LIMITS.width[0] });
    const s = st().lastSettle!;
    const w = st().build.chassis.width;
    if (w !== SIZE_LIMITS.width[0]) {
      expect(s.clamped || s.refused).toBe(true);
      expect(w).toBeLessThanOrEqual(w0);
      expect(st().lastLayout?.message ?? '').not.toBe('');
    }
  });

  it('auto-arrange keeps the body pin and drops only layout pins', () => {
    const b = withPins(st().build, [PIN_SIZE, placePin('a'), partPin('a', 'size')]);
    expect(withoutLayoutPins(b).pins).toEqual([PIN_SIZE, partPin('a', 'size')]);
  });
});

describe('R10-7 leftover: 4 decks on a switch -> 4 separate says what really happened', () => {
  it('no "strips added" for strips that were already there', () => {
    st().setDeckCount(4);
    const r = st().setDeckCount(4, 'separate');
    if (!r.changed) return; // does not fit side by side in this body: nothing to say
    expect(r.message).not.toMatch(/with channel strips for deck 3 and 4/);
    expect(r.message).toMatch(/Now 4 decks, each on its own jog/);
    expect(r.message).toMatch(/Decks 3 and 4 got jogs of their own in place of the deck switches, and their channel strips stay/);
    const back = st().setDeckCount(4, 'switch');
    expect(back.message).not.toMatch(/with channel strips for deck 3 and 4/);
    expect(back.message).toMatch(/Decks 3 and 4 now play on the jogs of decks 1 and 2, and their channel strips stay/);
  });
});

/* ------------------------------------------------------------------ */
/* FIX14: integration defects found when the three parts met            */
/* ------------------------------------------------------------------ */

describe('FIX14 integration', () => {
  const jogs = (b: Build) => {
    const j = b.modules.filter((m) => m.type === 'jog');
    return { j1: j.find((m) => (m.deck ?? 1) === 1)!, j2: j.find((m) => m.deck === 2)! };
  };
  const byId = (b: Build, id: string) => b.modules.find((m) => m.id === id)!;

  it('a. "Keep it my way" keeps the edit as made, undoes the repair, and the partner stays put on later edits', () => {
    useBuilder.setState({ mode: 'advanced' });
    const b = st().build;
    const { j1, j2 } = jogs(b);
    const size = getModuleDef('jog')!.params.find((p) => p.key === 'size')!;
    const v = size.options!.map((o) => o.value).find((x) => x !== (j1.params.size ?? size.default))!;
    st().setModuleParam(j1.id, 'size', v);
    expect(byId(st().build, j2.id).params.size).toBe(v); // deck 2 matched deck 1
    expect(st().lastSettle?.report.changed).toContain('mirror-partner');
    expect(st().keepItMyWay()).toBe(true);
    const kept = st().build;
    expect(byId(kept, j1.id).params.size).toBe(v);
    expect(byId(kept, j2.id)).toEqual(j2); // the repair undone: deck 2's jog as it was
    expect((kept.overrides ?? []).some((o) => o.link === 'mirror-partner' && o.ids.includes(j2.id))).toBe(true);
    // later edits leave the kept pair alone: a drag of deck 1's jog (forced in Advanced mode), a look change
    const at = byId(kept, j1.id);
    st().moveModule(j1.id, at.x + 4, at.y);
    expect(byId(st().build, j1.id).x).toBe(at.x + 4);
    expect(byId(st().build, j2.id).params.size).toBe(j2.params.size);
    expect(byId(st().build, j2.id).x).toBe(j2.x);
    st().setLook({ accent: '#123456' });
    expect(byId(st().build, j2.id).params.size).toBe(j2.params.size);
  });

  it('b. "Put it back in line" repairs what the override covered: the band snaps to the nearest stop', () => {
    fresh('player', 'ply-club');
    st().setRaisedRear({ rise: 20, shape: 'step' });
    useBuilder.setState({ mode: 'advanced' });
    st().forcing(() => st().setChassis({ rearRiseDepth: 0.22 }));
    expect(st().build.chassis.rearRiseDepth).toBe(0.22);
    const stops = bandStops(st().build);
    const edge = 0.22 * st().build.chassis.depth;
    const nearest = stops.reduce((a, s) => (Math.abs(s.edge - edge) < Math.abs(a.edge - edge) ? s : a), stops[0]);
    expect(st().build.overrides?.length).toBeGreaterThan(0);
    expect(st().putBackInLine(0)).toBe(true);
    expect(st().build.chassis.rearRiseDepth).toBe(nearest.share);
    expect(bandCuts(resolveBuild(st().build))).toEqual([]);
    // the other band overrides went with the cut they covered
    expect((st().build.overrides ?? []).filter((o) => o.link === 'band-whole-parts')).toEqual([]);
  });

  it('c. setRaisedRear inside forcing() in Advanced mode keeps the value and makes it an override (Simple mode snaps)', () => {
    fresh('player', 'ply-club');
    st().setRaisedRear({ rise: 20, shape: 'step' });
    st().forcing(() => st().setRaisedRear({ depth: 0.22 }));
    expect(st().build.chassis.rearRiseDepth).not.toBe(0.22);
    useBuilder.setState({ mode: 'advanced' });
    st().forcing(() => st().setRaisedRear({ depth: 0.22 }));
    expect(st().build.chassis.rearRiseDepth).toBe(0.22);
    expect((st().build.overrides ?? []).some((o) => o.link === 'band-whole-parts')).toBe(true);
  });

  it('e. Duplicate passes field "duplicate": a jog copied to a new deck gives that deck its channel strip', () => {
    const b = st().build;
    const chans = (x: Build) => new Set(x.modules.filter((m) => getModuleDef(m.type)?.scope === 'channel').map((m) => m.channel ?? 1));
    expect(chans(b).has(3)).toBe(false);
    st().duplicateModule(jogs(b).j1.id);
    expect(st().lastSettle?.edit.field).toBe('duplicate');
    expect(chans(st().build).has(3)).toBe(true);
  });
});
