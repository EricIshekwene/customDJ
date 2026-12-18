/** Round 8: the BPM follows the tempo fader ("the bpm should change with tempo sliders"). */
import { afterEach, beforeAll, describe, expect, it } from 'vitest';
import { loadCatalog } from '../core/catalog';
import { emptyBuild } from '../core/defaults';
import { useBuilder } from '../core/store';
import { buildFromTemplate } from '../core/templates';
import type { Build, PlacedModule } from '../core/types';
import { debug, deckBaseBpm, deckBpm, deckHasTempo, deckTempoRange, deckTempoRangeLabel, useDeckBpm, usePlay, valueOverride } from './store';
import * as T from './transport';
import * as api from './index';

beforeAll(() => loadCatalog());
afterEach(() => usePlay.getState().setEnabled(false));

const mod = (id: string, type: string, x: number, y: number, params: PlacedModule['params'] = {}, deck = 1): PlacedModule => ({ id, type, x, y, rot: 0, deck, params });
function deckBuild(tempoParams: PlacedModule['params'] | null, base: Build['base'] = 'controller'): Build {
  const b = emptyBuild(base);
  b.chassis.width = 700; b.chassis.depth = 400;
  b.modules = [mod('t1', 'transport', 20, 20), mod('t2', 'transport', 400, 20, {}, 2)];
  if (tempoParams) b.modules.push(mod('p1', 'tempo', 150, 20, tempoParams), mod('p2', 'tempo', 550, 20, tempoParams, 2));
  return b;
}
const play = (b: Build): void => { useBuilder.getState().loadBuild(b); usePlay.getState().setEnabled(true); };
const key = (role: string, deck?: number): string => { const k = debug.keyFor(role, deck); if (!k) throw new Error(`no ${role}`); return k; };
const P = (): ReturnType<typeof usePlay.getState> => usePlay.getState();
/** move a fader to an absolute position */
const setFader = (k: string, v: number): void => { P().turn(k, -5); P().turn(k, v); };

describe('live BPM', () => {
  it('fader at the centre = the base tempo of each deck', () => {
    play(deckBuild({}));
    expect(valueOverride(key('tempo', 1))).toBe(0.5);
    expect(deckBpm(1)).toBe(124);
    expect(deckBpm(2)).toBe(126);
    expect(deckBaseBpm(1)).toBe(124);
    expect(deckHasTempo(1)).toBe(true);
  });

  it('runs backwards as on real gear: pulling an upright fader toward you (down) is faster, by exactly the range', () => {
    play(deckBuild({ rangeButton: false }));
    const k = key('tempo', 1);
    expect(deckTempoRange(1)).toBe(0.08); // no range key: the fixed ±8 %
    setFader(k, 0); // bottom end, toward the DJ
    expect(deckBpm(1)).toBeCloseTo(124 * 1.08, 1);
    setFader(k, 1); // top end, away from the DJ
    expect(deckBpm(1)).toBeCloseTo(124 * 0.92, 1);
    setFader(k, 0.25);
    expect(deckBpm(1)).toBeCloseTo(124 * 1.04, 1);
    expect(deckBpm(2)).toBe(126); // the other deck did not move
  });

  it('a fader lying along the top edge is slower to the left and faster to the right', () => {
    play(deckBuild({ orientation: 'horizontal', rangeButton: false }));
    const k = key('tempo', 1);
    setFader(k, 1);
    expect(deckBpm(1)).toBeCloseTo(124 * 1.08, 1);
    setFader(k, 0);
    expect(deckBpm(1)).toBeCloseTo(124 * 0.92, 1);
  });

  it('the RANGE key steps ±10, ±16, wide, ±6 and the ends follow: base x (1 ± range)', () => {
    play(deckBuild({ rangeButton: true }));
    const k = key('tempo', 1);
    const rangeKey = key('tempo-range', 1);
    expect(deckTempoRange(1)).toBe(0.1);
    expect(deckTempoRangeLabel(1)).toBe('±10%');
    setFader(k, 0);
    const seen: number[] = [];
    for (const want of [0.1, 0.16, 1, 0.06]) {
      expect(deckTempoRange(1)).toBe(want);
      expect(deckBpm(1)).toBeCloseTo(124 * (1 + want), 1);
      seen.push(deckBpm(1));
      P().press(rangeKey); P().release(rangeKey);
    }
    expect(deckTempoRange(1)).toBe(0.1); // round again
    expect(new Set(seen).size).toBe(4);
    setFader(k, 1);
    expect(deckBpm(1)).toBeCloseTo(124 * 0.9, 1);
    expect(deckTempoRange(2)).toBe(0.1); // the other deck keeps its own range
  });

  it('pitch bend moves the tempo only while the key is held', () => {
    play(deckBuild({ pitchBend: true, rangeButton: false }));
    const plus = key('pitch-bend-plus', 1);
    P().press(plus);
    expect(deckBpm(1)).toBeCloseTo(124 * (1 + T.BEND), 1);
    P().release(plus);
    expect(deckBpm(1)).toBe(124);
    const minus = key('pitch-bend-minus', 1);
    P().press(minus);
    expect(deckBpm(1)).toBeCloseTo(124 * (1 - T.BEND), 1);
    P().release(minus);
    expect(deckBpm(1)).toBe(124);
  });

  it('the sound follows: the synth schedules its beats faster and slower with the fader', () => {
    play(deckBuild({ rangeButton: false }));
    const d = debug.engine.decks[0];
    const k = key('tempo', 1);
    P().press(key('play', 1)); P().release(key('play', 1));
    expect(T.beatsPerSec(d)).toBeCloseTo(124 / 60, 9);
    setFader(k, 0);
    expect(T.beatsPerSec(d)).toBeCloseTo((124 * 1.08) / 60, 9);
    const t = debug.engine.now();
    expect(T.posAt(d, t + 10) - T.posAt(d, t)).toBeCloseTo((124 * 1.08 * 10) / 60, 6); // ten seconds of music really are 8 % more beats
    setFader(k, 1);
    expect(T.beatsPerSec(d)).toBeCloseTo((124 * 0.92) / 60, 9);
  });

  it('a deck without a tempo fader never shows a moving BPM', () => {
    play(deckBuild(null));
    expect(deckHasTempo(1)).toBe(false);
    for (const c of ['play', 'cue']) { P().press(key(c, 1)); P().release(key(c, 1)); }
    expect(deckBpm(1)).toBe(124);
    expect(deckBpm(2)).toBe(126);
    expect(debug.keyFor('tempo', 1)).toBeUndefined();
    expect(debug.keyFor('tempo-range', 1)).toBeUndefined();
    expect(debug.engine.decks.every((d) => d.tempo === 0 && d.range === T.TEMPO_RANGE)).toBe(true);
  });

  it('a turntable: the pitch fader and the 33 / 45 switch both move the BPM', () => {
    play(buildFromTemplate('turntable'));
    expect(deckBpm(1)).toBe(124);
    const k45 = key('tt-45'); P().press(k45); P().release(k45);
    expect(deckBpm(1)).toBeCloseTo(124 * 1.35, 1);
    const k33 = key('tt-33'); P().press(k33); P().release(k33);
    expect(deckBpm(1)).toBe(124);
    const pitch = debug.keyFor('tempo', 1);
    expect(pitch).toBeDefined(); // the record deck template has its pitch fader
    setFader(pitch!, 0); expect(deckBpm(1)).toBeGreaterThan(124); setFader(pitch!, 1); expect(deckBpm(1)).toBeLessThan(124);
    // 45 with the pitch fader pulled down: both at once
    P().press(k45); P().release(k45); setFader(pitch!, 0);
    expect(deckBpm(1)).toBeGreaterThan(124 * 1.35);
  });

  it('outside Play mode every deck reads its base tempo, and the hook store follows the getter', () => {
    useBuilder.getState().loadBuild(deckBuild({ rangeButton: false }));
    expect(deckBpm(1)).toBe(124);
    expect(deckBpm(3)).toBe(122);
    expect(deckBpm(99)).toBe(deckBaseBpm(99));
    expect(typeof useDeckBpm).toBe('function');
    usePlay.getState().setEnabled(true);
    setFader(key('tempo', 2), 0);
    expect(debug.state().decks[1].liveBpm).toBeCloseTo(126 * 1.08, 1);
    // the store behind the React hook holds the same number the getter gives, for every deck
    expect(debug.bpmStore().bpm[1]).toBe(deckBpm(2));
    expect(debug.bpmStore().bpm[0]).toBe(124);
    expect(debug.bpmStore().range[1]).toBe(0.08);
    usePlay.getState().setEnabled(false);
    expect(deckBpm(2)).toBe(126);
    expect(debug.bpmStore().bpm[1]).toBe(126);
  });

  it('the public play API (app/src/play) gives the same BPM functions', () => {
    expect(api.useDeckBpm).toBe(useDeckBpm);
    expect(api.deckBpm).toBe(deckBpm);
    expect(api.deckTempoRangeLabel).toBe(deckTempoRangeLabel);
    expect(api.deckTempoRange).toBe(deckTempoRange);
  });
});
