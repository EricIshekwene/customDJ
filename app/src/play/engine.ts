/**
 * PLAY MODE — the sound engine. Everything is synthesized with the Web Audio API (no audio files).
 *
 *   deck stems (drums / bass / melody / hats) -> deck bus -> channel strip (trim, EQ, filter, fader)
 *     -> crossfader gain (odd channels side A, even side B) -> mix bus (+ echo send) -> master
 *     -> soft limiter -> analyser -> speakers
 *
 * Deck n always plays through strip n. A strip the build does not have simply stays neutral, so the deck
 * is heard "straight through". Note times come from the pure transport (transport.ts) and are scheduled
 * ahead on the AudioContext clock by a small lookahead timer; setTimeout never decides when a note sounds.
 *
 * If Web Audio is missing or throws, the engine keeps running silently on the performance clock, so the
 * lights, faders and platters of play mode still work.
 */
import {
  beatsPerSec, bpm, createDeck, crossfade, decayNudge, eqDb, faderGain, filterCutoffs, masterGain, stepsBetween, trimDb,
  xfaderSide,
} from './transport';
import type { Deck } from './transport';
import { MAX_DECKS } from '../core/defaults';

/** play mode has as many decks as a build can carry (decks 5 and 6 reuse the grooves of decks 1 and 2) */
export const DECKS = MAX_DECKS;
const LOOKAHEAD_MS = 25;
/** how far ahead notes are queued: 100 ms, stretched (up to 0.6 s) only while the main thread is too busy to tick on time */
const HORIZON = 0.1;
const SMOOTH = 0.015;
/** make-up gain per deck: with the fader at 0.8, the crossfader centred and the master at −8 dB a kick peaks near −10 dBFS */
const DECK_GAIN = 1.8;

/* ------------------------------------------------------------------ */
/* The grooves: one 4-bar pattern per deck, in harmonically friendly keys */
/* ------------------------------------------------------------------ */

interface Style {
  /** bass root, Hz */
  root: number;
  /** one chord per bar: [semitones from the root, minor?] */
  chords: Array<[number, boolean]>;
  /** 16 steps per bar: semitones above the chord root, or null for a rest */
  bass: Array<number | null>;
  bassLen: number;
  /** steps of the bar that play the chord stab */
  stabs: number[];
  stabLen: number;
  snare: boolean;
  hats16: boolean;
  /** extra kicks, as steps of the whole 64-step groove */
  kicks: number[];
}
const _ = null;
const MINOR_LOOP: Style['chords'] = [[0, true], [-4, false], [3, false], [-2, false]];
const STYLES: Style[] = [
  // deck 1 — A minor, off-beat house bass
  { root: 55, chords: MINOR_LOOP, bass: [_, _, 0, _, _, _, 0, _, _, _, 0, _, _, _, 0, 12], bassLen: 0.2, stabs: [3, 6, 11], stabLen: 0.22, snare: false, hats16: false, kicks: [] },
  // deck 2 — C major, rolling bass
  { root: 65.41, chords: [[0, false], [-5, false], [-3, true], [5, false]], bass: [_, 0, 0, 0, _, 0, 0, 7, _, 0, 0, 0, _, 0, 7, 12], bassLen: 0.1, stabs: [0, 7, 10], stabLen: 0.3, snare: true, hats16: true, kicks: [] },
  // deck 3 — E minor, syncopated and roomy
  { root: 82.41, chords: MINOR_LOOP, bass: [0, _, _, 0, _, _, 7, _, 0, _, _, 10, _, _, 7, _], bassLen: 0.26, stabs: [2, 10], stabLen: 0.5, snare: false, hats16: true, kicks: [62] },
  // deck 4 — D minor, dotted stabs
  { root: 73.42, chords: MINOR_LOOP, bass: [_, _, 0, _, _, _, 0, _, _, _, 12, _, _, 7, 0, _], bassLen: 0.16, stabs: [0, 3, 6, 9, 12], stabLen: 0.14, snare: false, hats16: false, kicks: [46, 62] },
];
const semis = (hz: number, n: number): number => hz * 2 ** (n / 12);

export type Hit = 'kick' | 'snare' | 'hat' | 'clap' | 'tom' | 'rim' | 'crash' | 'blip';
export const PAD_HITS: Hit[] = ['kick', 'snare', 'hat', 'clap', 'tom', 'rim', 'crash', 'blip'];
/** stem index of each part: stems-module order DRUMS, BASS, MELODY, and the 4th stem carries the hats */
const DRUMS = 0, BASS = 1, MELODY = 2, HATS = 3;

/* ------------------------------------------------------------------ */
/* Audio graph                                                          */
/* ------------------------------------------------------------------ */

interface Strip {
  trim: GainNode; low: BiquadFilterNode; lowMid: BiquadFilterNode; mid: BiquadFilterNode; hiMid: BiquadFilterNode;
  high: BiquadFilterNode; lowpass: BiquadFilterNode; highpass: BiquadFilterNode; fader: GainNode; xf: GainNode;
}
interface DeckBus { inputs: GainNode[]; stems: GainNode[]; out: GainNode }
interface Graph {
  ctx: AudioContext; noise: AudioBuffer; decks: DeckBus[]; strips: Strip[]; mix: GainNode; master: GainNode;
  send: GainNode; delay: DelayNode; wet: GainNode; analyser: AnalyserNode;
}

function buildGraph(ctx: AudioContext): Graph {
  const gain = (v: number): GainNode => { const g = ctx.createGain(); g.gain.value = v; return g; };
  const biquad = (type: BiquadFilterType, freq: number, q = 0.7): BiquadFilterNode => {
    const f = ctx.createBiquadFilter(); f.type = type; f.frequency.value = freq; f.Q.value = q; return f;
  };
  const chain = (...nodes: AudioNode[]): void => { for (let i = 1; i < nodes.length; i++) nodes[i - 1].connect(nodes[i]); };

  const noise = ctx.createBuffer(1, ctx.sampleRate, ctx.sampleRate);
  const data = noise.getChannelData(0);
  for (let i = 0; i < data.length; i++) data[i] = Math.random() * 2 - 1;

  // master: mix bus -> master gain -> gentle limiter -> analyser tap -> out
  const mix = gain(1), master = gain(0);
  const limiter = ctx.createDynamicsCompressor();
  limiter.threshold.value = -6; limiter.knee.value = 6; limiter.ratio.value = 12; limiter.attack.value = 0.003; limiter.release.value = 0.15;
  const analyser = ctx.createAnalyser();
  analyser.fftSize = 2048;
  chain(mix, master, limiter, analyser, ctx.destination);

  // echo: a send from the mix bus into a filtered feedback delay, returned before the master gain
  const send = gain(0), wet = gain(0.5), feedback = gain(0.45);
  const delay = ctx.createDelay(1.5);
  delay.delayTime.value = 0.36;
  const damp = biquad('lowpass', 3200);
  chain(mix, send, delay, damp, wet, master);
  chain(damp, feedback, delay);

  const strips: Strip[] = [];
  const decks: DeckBus[] = [];
  for (let i = 0; i < DECKS; i++) {
    const s: Strip = {
      trim: gain(1), low: biquad('lowshelf', 220), lowMid: biquad('peaking', 450, 0.9), mid: biquad('peaking', 1000, 0.7),
      hiMid: biquad('peaking', 2400, 0.9), high: biquad('highshelf', 3800), lowpass: biquad('lowpass', 20000, 1.1),
      highpass: biquad('highpass', 20, 1.1), fader: gain(faderGain(0.8)), xf: gain(1),
    };
    chain(s.trim, s.low, s.lowMid, s.mid, s.hiMid, s.high, s.lowpass, s.highpass, s.fader, s.xf, mix);
    strips.push(s);
    const out = gain(DECK_GAIN);
    out.connect(s.trim);
    const stems = [0, 1, 2, 3].map(() => { const g = gain(1); g.connect(out); return g; });
    const inputs = stems.map((stem) => { const g = gain(1); g.connect(stem); return g; });
    decks.push({ inputs, stems, out });
  }
  return { ctx, noise, decks, strips, mix, master, send, delay, wet, analyser };
}

/* ------------------------------------------------------------------ */
/* Voices: oscillators + noise + envelopes                              */
/* ------------------------------------------------------------------ */

/** percussive envelope: fast exponential attack to `peak`, exponential decay to silence */
function env(p: AudioParam, t: number, peak: number, attack: number, decay: number): void {
  p.setValueAtTime(0.0001, t);
  p.exponentialRampToValueAtTime(Math.max(0.0002, peak), t + attack);
  p.exponentialRampToValueAtTime(0.0001, t + attack + decay);
}

function osc(g: Graph, out: AudioNode, type: OscillatorType, t: number, dur: number, f0: number, f1 = f0, sweep = dur): OscillatorNode {
  const o = g.ctx.createOscillator();
  o.type = type;
  o.frequency.setValueAtTime(f0, t);
  if (f1 !== f0) o.frequency.exponentialRampToValueAtTime(f1, t + sweep);
  o.connect(out);
  o.start(t);
  o.stop(t + dur + 0.05);
  return o;
}

/** envelope gain -> out; returns the node to feed */
function amp(g: Graph, out: AudioNode, t: number, peak: number, attack: number, decay: number): GainNode {
  const a = g.ctx.createGain();
  env(a.gain, t, peak, attack, decay);
  a.connect(out);
  return a;
}

function noiseBurst(g: Graph, out: AudioNode, t: number, dur: number, type: BiquadFilterType, freq: number, q = 0.7): void {
  const src = g.ctx.createBufferSource();
  src.buffer = g.noise;
  src.loop = true;
  const f = g.ctx.createBiquadFilter();
  f.type = type; f.frequency.value = freq; f.Q.value = q;
  src.connect(f);
  f.connect(out);
  src.start(t, Math.random() * 0.5);
  src.stop(t + dur + 0.05);
}

function playHit(g: Graph, out: AudioNode, hit: Hit, t: number, vel = 1): void {
  switch (hit) {
    case 'kick':
      osc(g, amp(g, out, t, 0.85 * vel, 0.002, 0.3), 'sine', t, 0.32, 150, 46, 0.1);
      break;
    case 'snare':
      noiseBurst(g, amp(g, out, t, 0.2 * vel, 0.001, 0.14), t, 0.16, 'highpass', 1600);
      osc(g, amp(g, out, t, 0.24 * vel, 0.001, 0.08), 'triangle', t, 0.1, 200, 140);
      break;
    case 'hat':
      noiseBurst(g, amp(g, out, t, 0.09 * vel, 0.001, vel > 1 ? 0.16 : 0.035), t, 0.2, 'highpass', 8200);
      break;
    case 'clap': {
      const a = g.ctx.createGain();
      a.gain.setValueAtTime(0.0001, t);
      for (const dt of [0, 0.011, 0.022]) { // three quick bursts, then the tail
        a.gain.setValueAtTime(0.3 * vel, t + dt);
        a.gain.exponentialRampToValueAtTime(0.06, t + dt + 0.009);
      }
      a.gain.setValueAtTime(0.24 * vel, t + 0.033);
      a.gain.exponentialRampToValueAtTime(0.0001, t + 0.21);
      a.connect(out);
      noiseBurst(g, a, t, 0.22, 'bandpass', 1350, 1.1);
      break;
    }
    case 'tom':
      osc(g, amp(g, out, t, 0.55 * vel, 0.002, 0.28), 'sine', t, 0.3, 210, 95, 0.2);
      break;
    case 'rim':
      osc(g, amp(g, out, t, 0.28 * vel, 0.001, 0.03), 'triangle', t, 0.04, 830);
      osc(g, amp(g, out, t, 0.07 * vel, 0.001, 0.015), 'square', t, 0.03, 1720);
      break;
    case 'crash':
      noiseBurst(g, amp(g, out, t, 0.17 * vel, 0.002, 1.1), t, 1.15, 'highpass', 4600);
      break;
    case 'blip': { // vocal-ish: a saw through a moving formant
      const f = g.ctx.createBiquadFilter();
      f.type = 'bandpass'; f.Q.value = 5;
      f.frequency.setValueAtTime(650, t);
      f.frequency.exponentialRampToValueAtTime(1350, t + 0.09);
      f.frequency.exponentialRampToValueAtTime(820, t + 0.3);
      f.connect(amp(g, out, t, 0.7 * vel, 0.02, 0.3));
      osc(g, f, 'sawtooth', t, 0.34, 220, 262, 0.12);
      break;
    }
  }
}

function playBass(g: Graph, out: AudioNode, t: number, freq: number, dur: number): void {
  const f = g.ctx.createBiquadFilter();
  f.type = 'lowpass'; f.Q.value = 2.5;
  f.frequency.setValueAtTime(650, t);
  f.frequency.exponentialRampToValueAtTime(170, t + dur);
  f.connect(amp(g, out, t, 0.3, 0.006, dur));
  osc(g, f, 'sawtooth', t, dur, freq);
  osc(g, f, 'sine', t, dur, freq);
}

function playStab(g: Graph, out: AudioNode, t: number, freqs: number[], dur: number): void {
  const f = g.ctx.createBiquadFilter();
  f.type = 'lowpass'; f.Q.value = 0.8;
  f.frequency.setValueAtTime(2400, t);
  f.frequency.exponentialRampToValueAtTime(800, t + dur);
  f.connect(amp(g, out, t, 0.055, 0.005, dur));
  for (const hz of freqs) {
    osc(g, f, 'sawtooth', t, dur, hz).detune.value = -6;
    osc(g, f, 'triangle', t, dur, hz).detune.value = 7;
  }
}

/** Everything one deck plays on one 16th note of its groove. */
function playStep(g: Graph, bus: DeckBus, deck: number, index: number, t: number): void {
  const style = STYLES[deck % STYLES.length];
  const bar = (index >> 4) & 3, st = index & 15;
  const [chord, minor] = style.chords[bar];
  if (st % 4 === 0 || style.kicks.includes(index)) playHit(g, bus.inputs[DRUMS], 'kick', t);
  if (st % 8 === 4) playHit(g, bus.inputs[DRUMS], style.snare ? 'snare' : 'clap', t);
  if (st % 4 === 2) playHit(g, bus.inputs[HATS], 'hat', t, 1.2); // open hat on the off-beat
  else if (style.hats16 || st % 2 === 0) playHit(g, bus.inputs[HATS], 'hat', t, st % 2 ? 0.45 : 0.7);
  const note = style.bass[st];
  if (note !== null) playBass(g, bus.inputs[BASS], t, semis(style.root, chord + note), style.bassLen);
  if (style.stabs.includes(st)) {
    const top = semis(style.root, chord + 24);
    playStab(g, bus.inputs[MELODY], t, [top, semis(top, minor ? 3 : 4), semis(top, 7)], style.stabLen);
  }
}

/* ------------------------------------------------------------------ */
/* Engine                                                               */
/* ------------------------------------------------------------------ */

export class Engine {
  decks: Deck[] = Array.from({ length: DECKS }, (_, i) => createDeck(i + 1));
  /** stems[deck][stem]: true = muted */
  muted: boolean[][] = Array.from({ length: DECKS }, () => [false, false, false, false]);
  echoOn = false;
  echoHold = false;
  xfReverse = false;
  /** false = the build has no crossfader: every channel passes straight through */
  xfActive = false;
  /** test hook: replace the clock */
  clock: (() => number) | null = null;

  private graph: Graph | null = null;
  private failed = false;
  private timer: ReturnType<typeof setInterval> | null = null;
  private running = false;
  private xfader = 0.5;
  private masterValue = 0.75;
  /** per deck: clock time up to which notes are scheduled, and the epoch they belong to */
  private schedT = [0, 0, 0, 0];
  private seenEpoch = [-1, -1, -1, -1];
  private lastStep = ['', '', '', ''];
  /** when the timer last fired, and the longest recent gap between two firings (seconds) */
  private lastTimer = 0;
  private lag = 0;

  /** seconds: the audio clock when there is one, the performance clock otherwise */
  now(): number {
    if (this.clock) return this.clock();
    return this.graph ? this.graph.ctx.currentTime : performance.now() / 1000;
  }

  get audible(): boolean { return this.graph !== null && this.graph.ctx.state === 'running'; }
  get contextState(): string { return this.graph ? this.graph.ctx.state : this.failed ? 'unavailable' : 'none'; }

  /** Create / resume the AudioContext. Must be called from a user gesture. Never throws. */
  start(): void {
    this.running = true;
    try {
      if (!this.graph && !this.failed) {
        const w = globalThis as unknown as { AudioContext?: typeof AudioContext; webkitAudioContext?: typeof AudioContext };
        const Ctor = w.AudioContext ?? w.webkitAudioContext;
        if (!Ctor) this.failed = true;
        else {
          const t = this.now();
          this.graph = buildGraph(new Ctor({ latencyHint: 'interactive' }));
          this.rebase(t);
        }
      }
      const g = this.graph;
      if (g) {
        if (g.ctx.state !== 'running') void g.ctx.resume().catch(() => {});
        const t = g.ctx.currentTime;
        g.master.gain.cancelScheduledValues(t);
        g.master.gain.setTargetAtTime(masterGain(this.masterValue), t, 0.03);
      }
    } catch {
      this.failed = true;
      this.graph = null;
    }
    this.timer ??= setInterval(() => {
      const t = performance.now() / 1000;
      this.lag = Math.max(this.lastTimer ? t - this.lastTimer : 0, this.lag * 0.95);
      this.lastTimer = t;
      this.tick();
    }, LOOKAHEAD_MS);
  }

  /** Fade the master out over 80 ms, then suspend the context. */
  stop(): void {
    this.running = false;
    if (this.timer !== null) { clearInterval(this.timer); this.timer = null; }
    this.lastTimer = this.lag = 0;
    const g = this.graph;
    if (!g) return;
    try {
      const t = g.ctx.currentTime;
      g.master.gain.cancelScheduledValues(t);
      g.master.gain.setValueAtTime(g.master.gain.value, t);
      g.master.gain.linearRampToValueAtTime(0, t + 0.08);
      g.send.gain.setTargetAtTime(0, t, SMOOTH);
      for (let i = 0; i < DECKS; i++) this.flush(i);
      setTimeout(() => { if (!this.running) void g.ctx.suspend().catch(() => {}); }, 140);
    } catch { /* stay silent */ }
  }

  /** Fresh decks and toggles for the next session (called after stop). */
  reset(): void {
    this.decks = this.decks.map((d) => createDeck(d.n));
    this.muted = this.muted.map(() => [false, false, false, false]);
    this.echoOn = this.echoHold = this.xfReverse = false;
    this.seenEpoch = [-1, -1, -1, -1];
  }

  /** Close everything (hot module reload). */
  dispose(): void {
    this.stop();
    const g = this.graph;
    this.graph = null;
    if (g) void g.ctx.close().catch(() => {});
  }

  /** The clock switched from performance time to audio time: move every deck anchor across. */
  private rebase(oldNow: number): void {
    const shift = this.now() - oldNow;
    for (const d of this.decks) d.anchorT += shift;
    this.schedT = this.schedT.map((t) => t + shift);
  }

  /** Lookahead scheduler: runs every 25 ms and whenever a control changes the transport. */
  tick(): void {
    try {
      const now = this.now();
      const horizon = Math.min(0.6, Math.max(HORIZON, this.lag * 2 + 0.03));
      const g = this.audible ? this.graph : null;
      let tempoDeck: Deck | null = null;
      for (let i = 0; i < this.decks.length; i++) {
        const d = this.decks[i];
        decayNudge(d, now);
        if (d.epoch !== this.seenEpoch[i]) { // the deck jumped, stopped or started: drop what was queued
          this.seenEpoch[i] = d.epoch;
          this.flush(i);
          this.schedT[i] = now;
          this.lastStep[i] = '';
        }
        if (!d.playing) continue;
        tempoDeck ??= d;
        const from = Math.max(this.schedT[i], now - 0.05);
        for (const step of stepsBetween(d, from, now + horizon)) {
          const id = `${step.index}@${Math.round(step.time * 200)}`;
          if (id === this.lastStep[i]) continue; // a re-anchor must never double a note
          this.lastStep[i] = id;
          if (g) playStep(g, g.decks[i], i, step.index, Math.max(step.time, now));
        }
        this.schedT[i] = Math.max(this.schedT[i], now + horizon);
      }
      // the echo follows the tempo of the first playing deck: 3/4 beat
      if (g && tempoDeck) g.delay.delayTime.setTargetAtTime(Math.min(1.4, 0.75 / beatsPerSec(tempoDeck)), now, 0.05);
    } catch { /* a failed tick must not kill the timer */ }
  }

  /** Silence the notes already queued for a deck by swapping in fresh stem inputs. */
  private flush(i: number): void {
    const g = this.graph;
    if (!g) return;
    const bus = g.decks[i];
    const t = g.ctx.currentTime;
    bus.inputs = bus.inputs.map((old, s) => {
      old.gain.setTargetAtTime(0, t, 0.006);
      setTimeout(() => { try { old.disconnect(); } catch { /* already gone */ } }, 400);
      const fresh = g.ctx.createGain();
      fresh.connect(bus.stems[s]);
      return fresh;
    });
  }

  /** One-shot drum hit on a deck (pads); follows the deck's channel strip but not its stem mutes. */
  hit(deck: number, hit: Hit): void {
    const g = this.audible ? this.graph : null;
    if (!g || !g.decks[deck]) return;
    try { playHit(g, g.decks[deck].out, hit, g.ctx.currentTime + 0.003, 1.15); } catch { /* silent */ }
  }

  /** Scrubbing a paused deck: sound the 16th note under the play head. */
  scrub(deck: number, index: number): void {
    const g = this.audible ? this.graph : null;
    if (!g || !g.decks[deck]) return;
    try { playStep(g, g.decks[deck], deck, ((index % 64) + 64) % 64, g.ctx.currentTime + 0.003); } catch { /* silent */ }
  }

  /**
   * Apply a mixer value (0..1) to the graph. ids: `fader:<ch>`, `trim:<ch>`, `eq-hi|eq-himid|eq-mid|eq-lowmid|eq-low:<ch>`,
   * `filter:<ch>`, `stem:<deck>:<n>`, `xfader`, `master`, `fx-wet`. Unknown ids are ignored.
   */
  apply(id: string, v: number): void {
    const [name, a, b] = id.split(':');
    if (name === 'xfader') this.xfader = v;
    if (name === 'master') this.masterValue = v;
    const g = this.graph;
    if (!g) return;
    try {
      const t = g.ctx.currentTime;
      const set = (p: AudioParam, value: number): void => { p.setTargetAtTime(value, t, SMOOTH); };
      const strip = g.strips[Number(a) - 1];
      switch (name) {
        case 'xfader': this.updateCrossfader(); break;
        case 'master': if (this.running) set(g.master.gain, masterGain(v)); break;
        case 'fx-wet': set(g.wet.gain, v * 0.9); break;
        case 'stem': { const d = g.decks[Number(a) - 1]; const s = Number(b) - 1; if (d?.stems[s]) set(d.stems[s].gain, this.muted[Number(a) - 1][s] ? 0 : faderGain(v)); break; }
        case 'fader': if (strip) set(strip.fader.gain, faderGain(v)); break;
        case 'trim': if (strip) set(strip.trim.gain, 10 ** (trimDb(v) / 20)); break;
        case 'eq-low': if (strip) set(strip.low.gain, eqDb(v)); break;
        case 'eq-lowmid': if (strip) set(strip.lowMid.gain, eqDb(v)); break;
        case 'eq-mid': if (strip) set(strip.mid.gain, eqDb(v)); break;
        case 'eq-himid': if (strip) set(strip.hiMid.gain, eqDb(v)); break;
        case 'eq-hi': if (strip) set(strip.high.gain, eqDb(v)); break;
        case 'filter': if (strip) { const c = filterCutoffs(v); set(strip.lowpass.frequency, c.lowpass); set(strip.highpass.frequency, c.highpass); } break;
        default: break;
      }
    } catch { /* silent */ }
  }

  /** Push the toggles (stem mutes, echo, crossfader reverse / presence) into the graph. */
  refresh(stemLevel: (deck: number, stem: number) => number = () => 1): void {
    const g = this.graph;
    if (!g) return;
    try {
      const t = g.ctx.currentTime;
      g.decks.forEach((d, i) => d.stems.forEach((s, j) => s.gain.setTargetAtTime(this.muted[i][j] ? 0 : faderGain(stemLevel(i + 1, j + 1)), t, SMOOTH)));
      g.send.gain.setTargetAtTime(this.echoOn || this.echoHold ? 1 : 0, t, SMOOTH);
      this.updateCrossfader();
    } catch { /* silent */ }
  }

  private updateCrossfader(): void {
    const g = this.graph;
    if (!g) return;
    const [a, b] = crossfade(this.xfader, this.xfReverse);
    g.strips.forEach((s, i) => s.xf.gain.setTargetAtTime(!this.xfActive ? 1 : xfaderSide(i + 1) === 'A' ? a : b, g.ctx.currentTime, SMOOTH));
  }

  /** RMS of the master output right now (0 when there is no audio). For the smoke test and meters. */
  rms(): number {
    const g = this.graph;
    if (!g) return 0;
    const buf = new Float32Array(g.analyser.fftSize);
    g.analyser.getFloatTimeDomainData(buf);
    let sum = 0;
    for (const x of buf) sum += x * x;
    return Math.sqrt(sum / buf.length);
  }

  /** The tempo the first playing deck runs at, for displays. */
  playingBpm(): number | null {
    const d = this.decks.find((x) => x.playing);
    return d ? bpm(d) : null;
  }
}
