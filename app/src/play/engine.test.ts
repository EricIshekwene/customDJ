import { afterEach, describe, expect, it } from 'vitest';
import { buildFromTemplate, TEMPLATES } from '../core/templates';
import type { Build } from '../core/types';
import { loadCatalog } from '../core/catalog';
import { MAX_DECKS } from '../core/defaults';
import { addModuleToBuild, useBuilder } from '../core/store';
import { Engine } from './engine';
import { buildIndex, debug, initialValue, jogAngle, litOverride, paramId, usePlay, valueOverride } from './store';
import * as T from './transport';

const deck = (n = 1): T.Deck => T.createDeck(n);
const BPS = 124 / 60;

describe('transport: play / pause / position', () => {
  it('runs at the base tempo while playing and holds while paused', () => {
    const d = deck();
    expect(T.posAt(d, 5)).toBe(0);
    T.playPress(d, 10);
    expect(d.playing).toBe(true);
    expect(T.posAt(d, 11)).toBeCloseTo(BPS, 9);
    T.playPress(d, 12);
    expect(d.playing).toBe(false);
    expect(T.posAt(d, 99)).toBeCloseTo(2 * BPS, 9);
    T.playPress(d, 100);
    expect(T.posAt(d, 101)).toBeCloseTo(3 * BPS, 9);
  });
  it('gives each deck its own base tempo', () => {
    expect([1, 2, 3, 4].map((n) => deck(n).baseBpm)).toEqual([124, 126, 122, 128]);
  });
  it('bumps the epoch on start, stop and jump so queued notes are dropped', () => {
    const d = deck();
    const e0 = d.epoch;
    T.playPress(d, 0);
    T.jump(d, 1, 8);
    T.playPress(d, 2);
    expect(d.epoch).toBe(e0 + 3);
  });
});

describe('transport: tempo', () => {
  it('maps the fader to ±8 % around the base tempo, centre = 0', () => {
    expect(T.tempoFromFader(0.5)).toBe(0);
    expect(T.tempoFromFader(1)).toBe(1);
    expect(T.tempoFromFader(0)).toBe(-1);
    expect(T.tempoFromFader(7)).toBe(1);
    const d = deck();
    T.setTempo(d, 0, T.tempoFromFader(1));
    expect(T.bpm(d)).toBeCloseTo(124 * 1.08, 9);
    T.setTempo(d, 0, T.tempoFromFader(0));
    expect(T.bpm(d)).toBeCloseTo(124 * 0.92, 9);
    expect(T.faderFromTempo(T.tempoFromFader(0.3))).toBeCloseTo(0.3, 9);
  });
  it('keeps the position continuous when the tempo changes mid-play', () => {
    const d = deck();
    T.playPress(d, 0);
    const before = T.posAt(d, 3);
    T.setTempo(d, 3, 1);
    expect(T.posAt(d, 3)).toBeCloseTo(before, 9);
    expect(T.posAt(d, 4) - before).toBeCloseTo(BPS * 1.08, 9);
  });
  it('pitch bend is a momentary ∓4 %', () => {
    const d = deck();
    T.playPress(d, 0);
    T.setBend(d, 1, T.BEND);
    expect(T.rateRatio(d)).toBeCloseTo(1.04, 9);
    T.setBend(d, 2, -T.BEND);
    expect(T.rateRatio(d)).toBeCloseTo(0.96, 9);
    T.setBend(d, 3, 0);
    expect(T.posAt(d, 3)).toBeCloseTo(BPS * (1 + 1.04 + 0.96), 9);
  });
});

describe('transport: cue', () => {
  it('playing: jumps to the cue point and stops', () => {
    const d = deck();
    T.playPress(d, 0);
    T.cuePress(d, 2);
    expect(d.playing).toBe(false);
    expect(T.posAt(d, 3)).toBe(0);
    T.cueRelease(d, 3);
    expect(d.playing).toBe(false);
  });
  it('paused: plays from the cue point while held, returns and stops on release', () => {
    const d = deck();
    T.cuePress(d, 10);
    expect(d.playing).toBe(true);
    expect(d.cueHeld).toBe(true);
    expect(T.posAt(d, 11)).toBeCloseTo(BPS, 9);
    T.cueRelease(d, 11);
    expect(d.playing).toBe(false);
    expect(T.posAt(d, 12)).toBe(0);
    expect(T.atCue(d, 12)).toBe(true);
  });
  it('paused away from the cue point: sets a new cue point there (nearest 16th)', () => {
    const d = deck();
    T.playPress(d, 0);
    T.playPress(d, 1); // paused at 2.0667 beats
    expect(T.atCue(d, 1)).toBe(false);
    T.cuePress(d, 1);
    expect(d.cue).toBe(2);
    T.cueRelease(d, 1.5);
    expect(T.posAt(d, 2)).toBe(2);
  });
  it('pressing play while cue is held keeps the deck playing after release', () => {
    const d = deck();
    T.cuePress(d, 0);
    T.playPress(d, 0.5);
    T.cueRelease(d, 1);
    expect(d.playing).toBe(true);
    expect(T.posAt(d, 1)).toBeCloseTo(BPS, 9);
  });
});

describe('transport: hot cues, loops, beat jump', () => {
  it('first press stores the position quantized to a 16th, later presses jump there', () => {
    const d = deck();
    T.playPress(d, 0);
    expect(T.hotCue(d, 1, 0)).toBe('set'); // 2.0667 beats -> 2.0
    expect(d.hot[0]).toBe(2);
    expect(T.posAt(d, 1)).toBeCloseTo(BPS, 9); // storing does not move the play head
    expect(T.hotCue(d, 5, 0)).toBe('jump');
    expect(T.posAt(d, 5)).toBe(2);
    expect(T.posAt(d, 6)).toBeCloseTo(2 + BPS, 9);
  });
  it('a hot cue on a paused deck starts it', () => {
    const d = deck();
    d.hot[2] = 8;
    T.hotCue(d, 0, 2);
    expect(d.playing).toBe(true);
    expect(T.posAt(d, 0)).toBe(8);
  });
  it('quantizes to the nearest 16th', () => {
    expect(T.quantize16(1.1)).toBe(1);
    expect(T.quantize16(1.13)).toBe(1.25);
    expect(T.quantize16(3.99)).toBe(4);
  });
  it('auto loop wraps the position inside 4 beats from the current beat', () => {
    const d = deck();
    T.playPress(d, 0);
    T.loopAuto(d, 1); // at 2.0667 -> loop 2..6
    expect(d.loop).toEqual({ start: 2, len: 4 });
    for (const t of [1.5, 3, 7.3, 20, 61.7]) {
      const p = T.posAt(d, t);
      expect(p).toBeGreaterThanOrEqual(2);
      expect(p).toBeLessThan(6);
    }
    const raw = T.rawAt(d, 20);
    expect(T.posAt(d, 20)).toBeCloseTo(2 + ((raw - 2) % 4), 9);
  });
  it('wrapLoop leaves positions before the loop end alone', () => {
    expect(T.wrapLoop(1, { start: 4, len: 4 })).toBe(1);
    expect(T.wrapLoop(7.5, { start: 4, len: 4 })).toBe(7.5);
    expect(T.wrapLoop(8, { start: 4, len: 4 })).toBe(4);
    expect(T.wrapLoop(13.25, { start: 4, len: 4 })).toBe(5.25);
    expect(T.wrapLoop(13.25, null)).toBe(13.25);
  });
  it('half / double change the loop length; leaving the loop carries on from the heard position', () => {
    const d = deck();
    T.playPress(d, 0);
    T.loopAuto(d, 0);
    T.loopScale(d, 0, 0.5);
    expect(d.loop?.len).toBe(2);
    T.loopScale(d, 0, 2);
    T.loopScale(d, 0, 2);
    expect(d.loop?.len).toBe(8);
    const heard = T.posAt(d, 30);
    T.loopAuto(d, 30);
    expect(d.loop).toBeNull();
    expect(T.posAt(d, 30)).toBeCloseTo(heard, 9);
    expect(T.posAt(d, 31)).toBeCloseTo(heard + BPS, 9);
  });
  it('manual loop in / out, then reloop', () => {
    const d = deck();
    T.playPress(d, 0);
    T.loopIn(d, 1); // 2.07 -> 2.0
    T.loopOut(d, 2); // 4.13 -> 4.25
    expect(d.loop).toEqual({ start: 2, len: 2.25 });
    expect(T.posAt(d, 2.2)).toBeLessThan(4.25);
    T.loopOut(d, 3);
    expect(d.loop).toBeNull();
    T.reloop(d, 9);
    expect(d.loop).toEqual({ start: 2, len: 2.25 });
    expect(T.posAt(d, 9)).toBe(2);
  });
  it('beat jump moves 4 beats and stays inside an active loop', () => {
    const d = deck();
    T.jump(d, 0, 10);
    T.beatJump(d, 0, 4);
    expect(T.posAt(d, 0)).toBe(14);
    T.beatJump(d, 0, -4);
    expect(T.posAt(d, 0)).toBe(10);
    T.loopAuto(d, 0); // 10..14
    T.beatJump(d, 0, 4);
    expect(T.posAt(d, 0)).toBe(10);
    expect(d.loop).not.toBeNull();
  });
});

describe('transport: sync and jog', () => {
  it('sync matches the tempo and aligns the beat phase by the shortest shift', () => {
    const a = deck(1), b = deck(2);
    T.playPress(a, 0);
    T.playPress(b, 0.37);
    T.sync(b, 5, a);
    expect(T.bpm(b)).toBeCloseTo(124, 9);
    expect(b.synced).toBe(true);
    const frac = (x: number): number => x - Math.floor(x);
    for (const t of [5, 6.3, 20]) {
      const diff = Math.abs(frac(T.posAt(a, t)) - frac(T.posAt(b, t)));
      expect(Math.min(diff, 1 - diff)).toBeLessThan(1e-6);
    }
    expect(b.playing).toBe(true);
  });
  it('sync moves the play head by at most half a beat', () => {
    const a = deck(1), b = deck(2);
    T.playPress(a, 0);
    T.playPress(b, 0.2);
    const before = T.posAt(b, 3);
    T.sync(b, 3, a);
    expect(Math.abs(T.posAt(b, 3) - before)).toBeLessThanOrEqual(0.5);
  });
  it('moving the tempo fader drops sync', () => {
    const a = deck(1), b = deck(2);
    T.sync(b, 0, a);
    T.setTempo(b, 1, 0);
    expect(b.synced).toBe(false);
  });
  it('jog nudges while playing (and the nudge decays), scrubs while paused', () => {
    const d = deck();
    T.jogTurn(d, 0, T.JOG_RAD_PER_SEC); // one second of platter travel
    expect(T.posAt(d, 0)).toBeCloseTo(BPS, 9);
    expect(T.angleAt(d, 0)).toBeCloseTo(T.JOG_RAD_PER_SEC, 9);
    T.playPress(d, 0);
    T.jogTurn(d, 1, 0.2);
    expect(d.nudge).toBeCloseTo(0.1, 9);
    expect(T.rateRatio(d)).toBeCloseTo(1.1, 9);
    for (let i = 0; i < 40; i++) T.decayNudge(d, 1 + i * 0.025);
    expect(d.nudge).toBe(0);
    expect(T.rateRatio(d)).toBe(1);
  });
  it('the platter turns at 33⅓ rpm scaled by the tempo', () => {
    const d = deck();
    T.playPress(d, 0);
    expect(T.angleAt(d, 1.8)).toBeCloseTo(2 * Math.PI, 9);
    T.setTempo(d, 1.8, 1);
    expect(T.angleAt(d, 2.8) - 2 * Math.PI).toBeCloseTo(T.JOG_RAD_PER_SEC * 1.08, 9);
  });
});

describe('scheduling', () => {
  it('consecutive windows yield every 16th exactly once, on time', () => {
    const d = deck();
    T.playPress(d, 1);
    const steps: T.Step[] = [];
    for (let t = 1; t < 9; t += 0.025) steps.push(...T.stepsBetween(d, t, t + 0.025));
    const per16 = 60 / 124 / 4;
    steps.slice(0, 64).forEach((s, i) => {
      expect(s.index).toBe(i % 64);
      expect(s.time).toBeCloseTo(1 + i * per16, 9);
    });
    expect(steps.length).toBe(Math.ceil((8 - 1e-9) / per16));
    expect(steps[64].index).toBe(0); // the 4-bar groove loops for ever
  });
  it('follows the loop wrap and stays silent when paused', () => {
    const d = deck();
    expect(T.stepsBetween(d, 0, 1)).toEqual([]);
    T.playPress(d, 0);
    T.loopAuto(d, 0);
    T.loopScale(d, 0, 0.25); // 1-beat loop
    const idx = T.stepsBetween(d, 0, 4 * (60 / 124)).map((s) => s.index);
    expect(idx).toEqual([0, 1, 2, 3, 0, 1, 2, 3, 0, 1, 2, 3, 0, 1, 2, 3]);
  });
});

describe('mixer maths', () => {
  it('crossfader is constant power, with odd channels on A and even on B', () => {
    for (const x of [0, 0.1, 0.25, 0.5, 0.8, 1]) {
      const [a, b] = T.crossfade(x);
      expect(a * a + b * b).toBeCloseTo(1, 9);
    }
    expect(T.crossfade(0)[0]).toBeCloseTo(1, 9);
    expect(T.crossfade(0)[1]).toBeCloseTo(0, 9);
    expect(T.crossfade(1)[0]).toBeCloseTo(0, 9);
    expect(T.crossfade(0.5)[0]).toBeCloseTo(Math.SQRT1_2, 9);
    expect(T.crossfade(0.2, true)).toEqual(T.crossfade(0.8));
    expect([1, 2, 3, 4].map(T.xfaderSide)).toEqual(['A', 'B', 'A', 'B']);
  });
  it('EQ, trim, fader, master and filter curves are neutral where they should be', () => {
    expect(T.eqDb(0.5)).toBe(0);
    expect(T.eqDb(1)).toBe(6);
    expect(T.eqDb(0)).toBe(-30);
    expect(T.trimDb(0.55)).toBe(0);
    expect(T.faderGain(1)).toBe(1);
    expect(T.faderGain(0)).toBe(0);
    expect(20 * Math.log10(T.masterGain(0.75))).toBeCloseTo(-8, 1);
    expect(T.masterGain(1)).toBeLessThan(0.72);
    expect(T.filterCutoffs(0.5)).toEqual({ lowpass: 20000, highpass: 20 });
    expect(T.filterCutoffs(0).lowpass).toBeCloseTo(180, 6);
    expect(T.filterCutoffs(0.2).highpass).toBe(20);
    expect(T.filterCutoffs(1).highpass).toBeCloseTo(6000, 6);
    expect(T.filterCutoffs(0.3).lowpass).toBeLessThan(T.filterCutoffs(0.4).lowpass);
  });
});

describe('engine without Web Audio (node)', () => {
  it('runs silently and never throws', () => {
    const e = new Engine();
    let now = 0;
    e.clock = () => now;
    e.start();
    expect(e.audible).toBe(false);
    T.playPress(e.decks[0], now);
    now = 0.5;
    e.tick();
    e.apply('fader:1', 0.3);
    e.apply('nonsense:9', 2);
    e.hit(0, 'kick');
    e.refresh();
    expect(e.rms()).toBe(0);
    expect(T.posAt(e.decks[0], now)).toBeCloseTo(0.5 * BPS, 9);
    e.stop();
  });
});

describe('role mapping through the store', () => {
  afterEach(() => usePlay.getState().setEnabled(false));
  const load = (): void => { useBuilder.getState().loadBuild(templateWithDecks()); };
  const key = (role: string, n?: number): string => {
    const k = debug.keyFor(role, n);
    if (!k) throw new Error(`no control with role ${role}`);
    return k;
  };

  it('does nothing and overrides nothing while play mode is off', () => {
    load();
    const play = key('play', 1);
    usePlay.getState().press(play);
    expect(debug.engine.decks[0].playing).toBe(false);
    expect(litOverride(play)).toBeUndefined();
    expect(valueOverride(key('tempo', 1))).toBeUndefined();
    expect(jogAngle(1)).toBe(0);
  });

  it('maps play, cue, tempo, crossfader and unknown keys', () => {
    load();
    const p = usePlay.getState();
    p.setEnabled(true);
    const play1 = key('play', 1), play2 = key('play', 2);
    expect(play1).not.toBe(play2);
    p.press(play1); p.release(play1);
    expect(debug.engine.decks[0].playing).toBe(true);
    expect(debug.engine.decks[1].playing).toBe(false);
    expect(litOverride(play1)).toBe(true);
    p.press(play2); p.release(play2);
    expect(debug.engine.decks[1].playing).toBe(true);

    const tempo = key('tempo', 2);
    expect(valueOverride(tempo)).toBe(0.5);
    p.turn(tempo, 0.25);
    expect(valueOverride(tempo)).toBe(0.75);
    // round 8: an upright tempo fader runs backwards (toward the DJ is faster), over the deck's range
    expect(T.bpm(debug.engine.decks[1])).toBeCloseTo(126 * (1 - 0.5 * debug.engine.decks[1].range), 9);
    p.turn(tempo, 5);
    expect(valueOverride(tempo)).toBe(1);

    const cue = key('cue', 1);
    p.press(cue);
    expect(debug.engine.decks[0].playing).toBe(false);
    p.release(cue);
    expect(litOverride(cue)).toBe(true);

    const xf = debug.keyFor('xfader');
    if (xf) {
      expect(valueOverride(xf)).toBe(0.5);
      p.turn(xf, -1);
      expect(valueOverride(xf)).toBe(0);
    }
    const fader = debug.keyFor('channel-fader', 1);
    if (fader) expect(valueOverride(fader)).toBe(0.8);

    expect(() => { p.press('nope:nothing'); p.turn('nope:nothing', 1); p.release('nope:nothing'); }).not.toThrow();
    expect(litOverride('nope:nothing')).toBeUndefined();
  });

  it('survives the build changing under it: orphaned decks stop, overrides clear on disable', () => {
    load();
    const p = usePlay.getState();
    p.setEnabled(true);
    const play1 = key('play', 1);
    p.press(play1); p.release(play1);
    expect(debug.engine.decks[0].playing).toBe(true);
    const b = useBuilder.getState().build;
    useBuilder.getState().loadBuild({ ...b, modules: b.modules.filter((m) => (m.deck ?? 1) !== 1 || m.channel !== undefined) });
    expect(() => litOverride(play1)).not.toThrow();
    expect(litOverride(play1)).toBeUndefined();
    expect(debug.engine.decks[0].playing).toBe(false);
    p.press(play1);
    p.setEnabled(false);
    expect(debug.engine.decks.every((d) => !d.playing)).toBe(true);
    expect(valueOverride(key('tempo', 2))).toBeUndefined();
  });

  it('a mixer-only build gets beat-matched external players on its channels', () => {
    const mixer = TEMPLATES.find((t) => t.base === 'mixer');
    if (!mixer) return;
    const build = buildFromTemplate(mixer.base, mixer.id);
    const idx = buildIndex(build);
    if (idx.startable.size > 0 || idx.autoDecks.size === 0) return;
    useBuilder.getState().loadBuild(build);
    usePlay.getState().setEnabled(true);
    const playing = debug.engine.decks.filter((d) => d.playing);
    expect(playing.length).toBe(idx.autoDecks.size);
    for (const d of playing) expect(T.bpm(d)).toBeCloseTo(124, 6);
  });

  it('gives shared values to duplicated controls and sensible start positions', () => {
    load();
    const idx = buildIndex(useBuilder.getState().build);
    const fader = idx.list.find((c) => c.role === 'channel-fader');
    if (fader) {
      expect(paramId(fader)).toBe(`fader:${fader.channel}`);
      expect(initialValue(paramId(fader)!, fader, idx)).toBe(0.8);
    }
    const tempo = idx.list.find((c) => c.role === 'tempo')!;
    expect(paramId(tempo)).toBe(`tempo:${tempo.deck}`);
    expect(initialValue('tempo:1', tempo, idx)).toBe(0.5);
    expect(initialValue('master', null, null)).toBe(0.75);
    expect(initialValue('xfader', null, null)).toBe(0.5);
  });
});

describe('R3-14: play mode covers every deck a build can have', () => {
  afterEach(() => usePlay.getState().setEnabled(false));

  it('the engine has one deck state and one stem-mute row per possible deck', () => {
    expect(MAX_DECKS).toBe(6);
    expect(new Engine().decks).toHaveLength(MAX_DECKS);
    expect(new Engine().muted).toHaveLength(MAX_DECKS);
    expect(debug.engine.decks.map((d) => d.n)).toEqual([1, 2, 3, 4, 5, 6]);
  });

  it('play, cue and a pad on decks 5 and 6 work and light', () => {
    loadCatalog();
    let b = buildFromTemplate('controller', 'ctl-essentials');
    for (const d of [5, 6]) for (const type of ['transport', 'pads']) b = addModuleToBuild(b, type, { deck: d })!.build;
    useBuilder.getState().loadBuild(b);
    const p = usePlay.getState();
    p.setEnabled(true);
    for (const d of [5, 6]) {
      const play = debug.keyFor('play', d)!; const cue = debug.keyFor('cue', d)!; const pad = debug.keyFor('pad-1', d)!;
      expect([d, !!play, !!cue, !!pad]).toEqual([d, true, true, true]);
      p.press(play); p.release(play);
      expect(debug.engine.decks[d - 1].playing).toBe(true);
      expect(litOverride(play)).toBe(true);
      p.press(play); p.release(play);
      expect(debug.engine.decks[d - 1].playing).toBe(false);
      p.press(cue);
      expect(litOverride(cue)).toBe(true);
      p.release(cue);
      p.press(pad);
      expect(litOverride(pad)).toBe(true);
      p.release(pad);
    }
    // decks 1 to 4 were not touched
    expect(debug.engine.decks.slice(0, 4).every((d) => !d.playing)).toBe(true);
  });
});

/** first template that has a play button and a tempo fader on decks 1 and 2 */
function templateWithDecks(): Build {
  for (const t of TEMPLATES) {
    const build = buildFromTemplate(t.base, t.id);
    const idx = buildIndex(build);
    const plays = idx.list.filter((c) => c.role === 'play').map((c) => c.deck);
    if (plays.includes(1) && plays.includes(2) && idx.list.some((c) => c.role === 'tempo' && c.deck === 2)) return build;
  }
  throw new Error('no two-deck template');
}
