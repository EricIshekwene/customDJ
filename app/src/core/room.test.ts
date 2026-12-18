/**
 * Round 8, user test R7-1 to R7-3: guided choices make room for themselves, the deck count is reversible, and
 * "Mirrored" / "Same both sides" really move the parts.
 */
import { beforeAll, beforeEach, describe, expect, it } from 'vitest';
import { buildRecord, loadLibraryRecords } from './library';
import type { LibraryRecord } from './library';
import { MAX_MODULES } from './defaults';
import { getModuleDef } from './registry';
import { resolveBuild } from './resolve';
import { NO_ROOM_FOR_CHOICE, deckSymmetry, isTidy, paramMakingRoom, previewParamChange, withDeckSymmetry } from './room';
import { validate } from './rules';
import { decksIn, useBuilder, withDeckCount } from './store';
import { buildFromTemplate } from './templates';
import { priceBuild } from './pricing/engine';
import type { Build } from './types';

const layoutIds = (b: Build): string[] => validate(resolveBuild(b), { vet: false }).issues
  .filter((i) => i.severity !== 'info' && (i.category === 'fit' || i.category === 'ergonomics')).map((i) => i.id).sort();
const loud = (b: Build): number => { const v = validate(resolveBuild(b), { vet: false }); return v.errors + v.warnings; };
const ofType = (b: Build, type: string) => b.modules.filter((m) => m.type === type);
const signature = (b: Build): string[] => b.modules.map((m) => `${m.type}|${m.deck ?? ''}|${m.channel ?? ''}|${m.face ?? 'top'}|${m.x}|${m.y}|${m.rot}|${JSON.stringify(m.params)}`).sort();
const price = (b: Build): number => priceBuild(resolveBuild(b)).total;
const essentials = (): Build => buildFromTemplate('controller', 'ctl-essentials');

beforeEach(() => { useBuilder.getState().startFrom(essentials()); });

describe('R7-1: a guided size choice makes room for itself', () => {
  it('the template starts tidy and clean', () => {
    const b = essentials();
    expect(isTidy(b)).toBe(true);
    expect(layoutIds(b)).toEqual([]);
  });

  it('a 7 inch jog on both decks: no new problem, the body grows and the store says so, one undo step', () => {
    const s = useBuilder.getState();
    const before = s.build;
    const ids = ofType(before, 'jog').map((m) => m.id);
    const raw: Build = { ...before, modules: before.modules.map((m) => (ids.includes(m.id) ? { ...m, params: { ...m.params, size: '7in' } } : m)) };
    // the plain change breaks the layout (the round 7 finding) ...
    expect(layoutIds(raw).length).toBeGreaterThan(0);
    // ... the preview tells the cost before the tap ...
    const pre = previewParamChange(before, ids, 'size', '7in');
    expect(pre.fits).toBe(true);
    expect(pre.grows).toMatch(/^\d+ mm wider/);
    expect(pre.priceDelta).toBeGreaterThan(0);
    expect(pre.note).toMatch(/^\+\$\d+ est\., body grows \d+ mm wider/);
    expect(layoutIds(pre.build)).toEqual([]);
    // ... and the store makes room
    const res = s.setParamMakingRoom(ids, 'size', '7in');
    const after = useBuilder.getState().build;
    expect(res.how).not.toBe('refused');
    expect(ofType(after, 'jog').every((m) => m.params.size === '7in')).toBe(true);
    expect(layoutIds(after)).toEqual([]);
    expect(loud(after)).toBeLessThanOrEqual(loud(before));
    expect(after.chassis.width).toBeGreaterThan(before.chassis.width);
    expect(useBuilder.getState().lastLayout?.message).toMatch(/^Body grew \d+ mm wider(, \+\$\d+ est\.)?/);
    expect(signature(after)).toEqual(signature(pre.build));
    expect(price(after) - price(before)).toBeCloseTo(Math.round(pre.priceDelta / 10) * 10, -1);
    useBuilder.getState().undo();
    expect(useBuilder.getState().build).toBe(before);
  });

  it('going back to the smaller size gives the space back on a tidy layout', () => {
    const s = useBuilder.getState();
    const start = s.build;
    const ids = ofType(start, 'jog').map((m) => m.id);
    s.setParamMakingRoom(ids, 'size', '8in');
    useBuilder.getState().setParamMakingRoom(ids, 'size', '6in');
    const end = useBuilder.getState().build;
    expect([end.chassis.width, end.chassis.depth]).toEqual([start.chassis.width, start.chassis.depth]);
    expect(signature(end)).toEqual(signature(start));
  });

  it('every size option of the guided jog, tempo and pad choices leaves no new layout problem on every controller template', () => {
    const SIZE_KEYS: Array<[string, string]> = [['jog', 'size'], ['tempo', 'travel'], ['pads', 'padSize'], ['pads', 'grid']];
    const out: string[] = [];
    for (const id of ['ctl-essentials', 'ctl-performance', 'ctl-battle', 'ctl-pocket']) {
      const b = buildFromTemplate('controller', id);
      const had = new Set(layoutIds(b));
      for (const [type, key] of SIZE_KEYS) {
        const ids = ofType(b, type).map((m) => m.id);
        if (ids.length === 0) continue;
        for (const o of getModuleDef(type)!.params.find((p) => p.key === key)?.options ?? []) {
          const res = paramMakingRoom(b, ids, key, o.value);
          if (res.how === 'refused') continue;
          const added = layoutIds(res.build).filter((x) => !had.has(x));
          if (added.length) out.push(`${id} ${type}.${key}=${String(o.value)} (${res.how}): ${added.join(', ')}`);
        }
      }
    }
    expect(out).toEqual([]);
  });

  it('a layout arranged by hand keeps its shape: the neighbours are nudged, nothing else moves far', () => {
    const s = useBuilder.getState();
    // move the browse section by hand so the layout is no longer what auto-arrange gives
    const browse = ofType(s.build, 'browse')[0];
    s.moveModule(browse.id, browse.x, browse.y + 2);
    const hand = useBuilder.getState().build;
    expect(isTidy(hand)).toBe(false);
    const ids = ofType(hand, 'jog').map((m) => m.id);
    const res = paramMakingRoom(hand, ids, 'size', '7in');
    // CORE16-A (UC2): a part that changes size keeps its centre, so the bigger jog may now fit where it is ('none')
    expect(['none', 'nudged', 'grown', 'tidied']).toContain(res.how);
    expect(layoutIds(res.build)).toEqual(layoutIds(hand));
    if (res.how === 'nudged') {
      // the mixer parts keep their order left to right
      const xs = (b: Build) => b.modules.filter((m) => m.type === 'channel-strip').sort((a, c) => (a.channel ?? 0) - (c.channel ?? 0)).map((m) => m.x);
      const after = xs(res.build);
      expect([...after].sort((a, c) => a - c)).toEqual(after);
    }
  });

  describe('a hand-laid real unit', () => {
    let records: LibraryRecord[] = [];
    beforeAll(async () => { records = await loadLibraryRecords(); }, 60_000);
    it('10 inch platters on the Performer: the neighbours are nudged (no full re-arrange), nothing new overlaps', () => {
      const { build } = buildRecord(records.find((r) => r.i === 'rane-performer')!);
      expect(isTidy(build)).toBe(false);
      const ids = ofType(build, 'jog').map((m) => m.id);
      // R7-4: a real unit's body is the person's: without the yes it is refused and the growth offered
      const no = paramMakingRoom(build, ids, 'size', '10in');
      expect(no.how).toBe('refused');
      expect(no.needsGrow).toBeTruthy();
      const res = paramMakingRoom(build, ids, 'size', '10in', { grow: true });
      expect(res.how).toBe('nudged');
      expect(layoutIds(res.build).filter((x) => !layoutIds(build).includes(x))).toEqual([]);
      expect(res.message).toMatch(/^Body grew \d+ mm wider and \d+ mm deeper, \+\$\d+ est\.$/);
      // the wall parts stay on their wall and the parts keep their order across the board
      expect(res.build.modules.filter((m) => m.face === 'front').length).toBe(build.modules.filter((m) => m.face === 'front').length);
      const order = (b: Build) => b.modules.filter((m) => (m.face ?? 'top') === 'top' && m.type === 'jog').sort((a, c) => a.x - c.x).map((m) => m.deck);
      expect(order(res.build)).toEqual(order(build));
    });
  });

  it('a choice with no room anywhere is refused and changes nothing', () => {
    // six decks of 12 inch platters do not fit even the largest body
    const four = withDeckCount(essentials(), 6).build;
    const ids = ofType(four, 'jog').map((m) => m.id);
    const res = paramMakingRoom(four, ids, 'size', '12in');
    expect(res).toEqual({ build: four, how: 'refused', message: NO_ROOM_FOR_CHOICE });
    const pre = previewParamChange(four, ids, 'size', '12in');
    expect([pre.fits, pre.note]).toEqual([false, 'No room']);
    expect(pre.issuesAfter).toBeGreaterThan(loud(four));
    useBuilder.getState().startFrom(four);
    const held = useBuilder.getState().build;
    useBuilder.getState().setParamMakingRoom(ids, 'size', '12in');
    expect(useBuilder.getState().build).toBe(held);
    expect(useBuilder.getState().lastLayout).toMatchObject({ refused: true, message: NO_ROOM_FOR_CHOICE });
  });
});

describe('R7-2: the deck count is reversible', () => {
  it('2 -> 4 -> 1 -> 2 returns the same layout, body and price; 4 decks brings channel strips 3 and 4', () => {
    const start = essentials();
    const four = withDeckCount(start, 4, 'separate');
    expect(decksIn(four.build)).toEqual([1, 2, 3, 4]);
    expect(four.stripsAdded).toEqual([3, 4]);
    expect(ofType(four.build, 'channel-strip').map((m) => m.channel).sort()).toEqual([1, 2, 3, 4]);
    expect(layoutIds(four.build)).toEqual([]);
    const v4 = validate(resolveBuild(four.build));
    expect(v4.issues.map((i) => i.ruleId)).not.toContain('mix.channels-per-deck');
    const one = withDeckCount(four.build, 1);
    expect(decksIn(one.build)).toEqual([1]);
    expect(one.build.chassis.width).toBeLessThan(start.chassis.width);
    const two = withDeckCount(one.build, 2);
    expect(signature(two.build)).toEqual(signature(start));
    expect([two.build.chassis.width, two.build.chassis.depth]).toEqual([start.chassis.width, start.chassis.depth]);
    expect(price(two.build)).toBe(price(start));
  });

  it('the store action is one undo step each and says what happened', () => {
    const s = useBuilder.getState();
    const start = s.build;
    const r = s.setDeckCount(4, 'separate');
    expect(r.message).toMatch(/^Now 4 decks, with channel strips for deck 3 and 4\. Body grew \d+ mm wider( and \d+ mm deeper)? · \+\$[\d,]+ est\.$/);
    expect(useBuilder.getState().setDeckCount(2).message).toMatch(/^Now 2 decks/);
    expect(signature(useBuilder.getState().build)).toEqual(signature(start));
    useBuilder.getState().undo();
    expect(decksIn(useBuilder.getState().build)).toEqual([1, 2, 3, 4]);
  });

  it('a full build cannot take another deck: nothing changes and the report says why', () => {
    const s = useBuilder.getState();
    const b = essentials();
    const filler = Array.from({ length: MAX_MODULES - b.modules.length }, (_, i) => ({ id: `f${i}`, type: 'single-button', x: 0, y: 0, rot: 0 as const, params: {} }));
    s.startFrom({ ...b, modules: [...b.modules, ...filler] });
    const full = useBuilder.getState().build;
    const r = useBuilder.getState().setDeckCount(4);
    expect(useBuilder.getState().build).toBe(full);
    expect(r).toMatchObject({ refused: true, message: `A build can hold ${MAX_MODULES} parts. Remove one to add another.` });
  });

  it('a layout arranged by hand gets its space back when a deck goes', () => {
    const s = useBuilder.getState();
    s.setDeckCount(4, 'separate');
    const four = useBuilder.getState().build;
    const browse = ofType(four, 'browse')[0];
    s.moveModule(browse.id, browse.x, browse.y + 2);
    const hand = useBuilder.getState().build;
    const res = withDeckCount(hand, 2);
    expect(decksIn(res.build)).toEqual([1, 2]);
    expect(res.build.chassis.width).toBeLessThan(hand.chassis.width);
    expect(layoutIds(res.build)).toEqual([]);
  });
});

describe('R7-3: mirrored or the same on both sides', () => {
  const jogTempoGap = (b: Build, deck: number): number => {
    const r = resolveBuild(b);
    const at = (type: string) => r.modules.find((m) => m.placed.type === type && m.placed.deck === deck)!.bounds;
    return at('tempo').x + at('tempo').w / 2 - (at('jog').x + at('jog').w / 2);
  };

  it('a tidy template reads as mirrored: the tempo faders sit on the outside of both jogs', () => {
    const b = essentials();
    expect(deckSymmetry(b)).toBe('mirrored');
    expect(Math.sign(jogTempoGap(b, 1))).toBe(-Math.sign(jogTempoGap(b, 2)));
  });

  it('"Same both sides" moves deck 2 to a straight copy of deck 1, and "Mirrored" moves it back', () => {
    const s = useBuilder.getState();
    const start = s.build;
    expect(s.setDeckSymmetry('same')).toBe(true);
    const same = useBuilder.getState().build;
    expect(deckSymmetry(same)).toBe('same');
    expect(jogTempoGap(same, 2)).toBeCloseTo(jogTempoGap(same, 1), 0);
    // the parts really moved
    const moved = same.modules.filter((m) => { const w = start.modules.find((x) => x.id === m.id)!; return w.x !== m.x || w.y !== m.y; });
    expect(moved.length).toBeGreaterThan(2);
    expect(moved.every((m) => m.deck === 2)).toBe(true);
    expect(layoutIds(same)).toEqual([]);
    expect(useBuilder.getState().lastLayout?.message).toBe('Every deck now has the same layout');
    expect(useBuilder.getState().setDeckSymmetry('mirrored')).toBe(true);
    const back = useBuilder.getState().build;
    expect(deckSymmetry(back)).toBe('mirrored');
    expect(jogTempoGap(back, 2)).toBeCloseTo(-jogTempoGap(back, 1), 0);
    expect(layoutIds(back)).toEqual([]);
  });

  it('"Tidy the layout" keeps a board that is the same on both sides the same', () => {
    const s = useBuilder.getState();
    s.setDeckSymmetry('same');
    useBuilder.getState().autoArrange();
    const after = useBuilder.getState().build;
    expect(deckSymmetry(after)).toBe('same');
    expect(layoutIds(after)).toEqual([]);
  });

  it('a single deck or a layout with no matching parts reads as custom', () => {
    expect(deckSymmetry(withDeckCount(essentials(), 1).build)).toBe('custom');
    const b = essentials();
    const jog2 = b.modules.find((m) => m.type === 'jog' && m.deck === 2)!;
    const off: Build = { ...b, modules: b.modules.map((m) => (m.id === jog2.id ? { ...m, y: m.y + 20 } : m)) };
    expect(deckSymmetry(off)).toBe('custom');
    expect(withDeckSymmetry(off, 'mirrored').ok).toBe(true);
  });

  it('four decks: decks 3 and 4 follow the same choice', () => {
    const four = withDeckCount(essentials(), 4, 'separate').build;
    const same = withDeckSymmetry(four, 'same');
    expect(same.ok).toBe(true);
    expect(deckSymmetry(same.build)).toBe('same');
    expect(jogTempoGap(same.build, 4)).toBeCloseTo(jogTempoGap(same.build, 3), 0);
  });
});
