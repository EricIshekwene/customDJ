/** R4-9: Play mode on the new bases (turntable, add-on), role banks, and a hint that only lists what the build has. */
import { afterEach, beforeAll, describe, expect, it, vi } from 'vitest';
import { loadCatalog } from '../core/catalog';
import { emptyBuild } from '../core/defaults';
import { useBuilder } from '../core/store';
import { buildFromTemplate } from '../core/templates';
import type { Build } from '../core/types';
import { buildIndex, debug, playHints, usePlay } from './store';
import * as T from './transport';

beforeAll(() => loadCatalog());
afterEach(() => { usePlay.getState().setEnabled(false); vi.restoreAllMocks(); });

const play = (b: Build): void => { useBuilder.getState().loadBuild(b); usePlay.getState().setEnabled(true); };
const key = (role: string): string => debug.keyFor(role)!;
const tap = (k: string): void => { usePlay.getState().press(k); usePlay.getState().release(k); };

describe('turntable base', () => {
  it('start/stop spins the platter and plays; 33 and 45 change the speed and the pitch; the tonearm does nothing', () => {
    play(buildFromTemplate('turntable'));
    const d = debug.engine.decks[0];
    expect(d.playing).toBe(false);
    tap(key('play'));
    expect(d.playing).toBe(true);
    const t0 = debug.engine.now();
    const rate33 = T.rateRatio(d);
    expect(T.angleAt(d, t0 + 1) - T.angleAt(d, t0)).toBeCloseTo(T.JOG_RAD_PER_SEC, 6);
    expect(debug.lit(key('tt-33'))).toBe(true);
    expect(debug.lit(key('tt-45'))).toBe(false);
    tap(key('tt-45'));
    expect(T.rateRatio(d) / rate33).toBeCloseTo(1.35, 6);
    const t1 = debug.engine.now();
    expect(T.angleAt(d, t1 + 1) - T.angleAt(d, t1)).toBeCloseTo(T.JOG_RAD_PER_SEC * 1.35, 6);
    expect([debug.lit(key('tt-33')), debug.lit(key('tt-45'))]).toEqual([false, true]);
    tap(key('tt-33'));
    expect(T.rateRatio(d)).toBeCloseTo(rate33, 9);
    // the tonearm: a press changes nothing and throws nothing
    const before = JSON.stringify(debug.state().decks);
    const arm = key('tt-tonearm');
    expect(arm).toBeTruthy();
    usePlay.getState().press(arm); usePlay.getState().turn(arm, 0.3); usePlay.getState().release(arm);
    const after = debug.state().decks;
    expect(after[0].playing).toBe(true);
    expect(JSON.parse(before)[0].bpm).toBe(after[0].bpm);
    tap(key('play'));
    expect(d.playing).toBe(false);
  });

  it('the hint names the turntable controls and never the tonearm', () => {
    const h = playHints(buildFromTemplate('turntable'));
    expect(h.controls).toEqual(expect.arrayContaining(['Start/stop', '33 and 45', 'Platter']));
    expect(h.controls).not.toContain('Jog');
    expect(h.controls).not.toContain('Crossfader');
    expect(`${h.text} ${h.message}`).not.toMatch(/tonearm|cue|pads/i);
    expect(h.playable).toBe(true);
  });
});

describe('add-on base', () => {
  it('every bank pad lights while held and fires its own one-shot', () => {
    const b = buildFromTemplate('addon');
    play(b);
    const hit = vi.spyOn(debug.engine, 'hit');
    const pads = buildIndex(b).list.filter((c) => c.kind === 'pad' || c.kind === 'button');
    expect(pads.length).toBeGreaterThan(0);
    for (const c of pads) {
      usePlay.getState().press(c.key);
      expect(debug.lit(c.key), c.role).toBe(true);
      usePlay.getState().release(c.key);
    }
    expect(hit).toHaveBeenCalledTimes(pads.length);
    // neighbouring pads do not share a sound
    expect(hit.mock.calls[0][1]).not.toBe(hit.mock.calls[1][1]);
    expect(playHints(b).controls).toContain('Pads');
    expect(playHints(b).playable).toBe(true);
    expect(playHints(b).controls).not.toContain('Play');
  });

  it('a build with nothing that sounds says so', () => {
    const none = playHints(emptyBuild('addon'));
    expect(none).toMatchObject({ controls: [], playable: false });
    expect(none.message).toMatch(/Nothing to play/);
    const knobs = playHints({ ...emptyBuild('addon'), modules: [{ id: 'k', type: 'knob-bank', x: 10, y: 10, rot: 0, params: {} }] });
    expect(knobs.playable).toBe(false);
    expect(knobs.message).toMatch(/knobs and faders move/);
  });
});

describe('hints follow the build', () => {
  it('a controller template lists play, cue, pads, faders, crossfader and jog; a mixer lists no deck control', () => {
    const ctl = playHints(buildFromTemplate('controller'));
    expect(ctl.controls).toEqual(expect.arrayContaining(['Play', 'Cue', 'Faders', 'Crossfader', 'Jog']));
    const mix = playHints(buildFromTemplate('mixer'));
    expect(mix.controls).toEqual(expect.arrayContaining(['Faders', 'EQ']));
    for (const word of ['Play', 'Cue', 'Jog', 'Pads', 'Platter']) expect(mix.controls).not.toContain(word);
    expect(mix.message).toMatch(/^Music is playing into the channels/);
  });
});

describe('role banks in Play mode', () => {
  it('each column of an EQ bank and each fader of a channel-fader bank drives its own channel', () => {
    const b: Build = {
      ...emptyBuild('mixer'),
      modules: [
        { id: 'eq', type: 'knob-bank', x: 10, y: 10, rot: 0, params: { role: 'eq', rows: 4, cols: 4 } },
        { id: 'vol', type: 'fader-bank', x: 10, y: 150, rot: 0, params: { role: 'channel-faders', count: 4, buttons: 'below' } },
      ],
    };
    const idx = buildIndex(b);
    const of = (k: string): number => idx.byKey.get(k)!.channel;
    expect([1, 2, 3, 4].map((n) => of(`eq:knob-${n}`))).toEqual([1, 2, 3, 4]);
    expect([5, 6, 7, 8].map((n) => of(`eq:knob-${n}`))).toEqual([1, 2, 3, 4]);
    expect(idx.byKey.get('eq:knob-7')).toMatchObject({ role: 'eq-hi', channel: 3 });
    expect([1, 2, 3, 4].map((n) => of(`vol:fader-${n}`))).toEqual([1, 2, 3, 4]);
    expect(idx.byKey.get('vol:btn-3')).toMatchObject({ role: 'cue-select', channel: 3 });
    play(b);
    // round 8: resolveBuild routes the bank to four channels, so this is a four-channel mixer: channels 3 and 4 start closed
    usePlay.getState().turn('vol:fader-2', -0.3);
    expect(debug.state().values['fader:2']).toBeCloseTo(debug.state().values['fader:1'] - 0.3, 6);
    expect(debug.state().values['fader:3']).toBe(0);
    usePlay.getState().turn('vol:fader-3', 0.4);
    expect(debug.state().values['fader:3']).toBeCloseTo(0.4, 6);
    expect(debug.state().values['fader:4']).toBe(0);
  });
});
