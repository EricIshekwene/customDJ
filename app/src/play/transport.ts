/**
 * PLAY MODE — pure transport logic. No Web Audio in here: every function takes the clock value `t`
 * (seconds) so the whole deck state machine can be unit-tested in node.
 *
 * A deck's position is measured in BEATS. `anchorBeat` is the raw position at clock time `anchorT`;
 * while playing the raw position runs on linearly at the current rate, and an active loop folds it back
 * (wrapLoop). Any rate change "re-anchors" first so the position stays continuous.
 */

/** tempo fader range of a deck without a range key: ±8 % (the fixed range of a record deck's pitch fader) */
export const TEMPO_RANGE = 0.08;
/** the ranges a RANGE key steps through, as on club players: ±6 %, ±10 %, ±16 % and wide (±100 %) */
export const TEMPO_RANGES = [0.06, 0.1, 0.16, 1] as const;
/** a deck with a RANGE key starts on ±10 % */
export const RANGE_START = 0.1;
export const rangeLabel = (range: number): string => (range >= 1 ? 'Wide' : `±${Math.round(range * 100)}%`);
/** momentary pitch bend buttons: ∓4 % */
export const BEND = 0.04;
/** base tempo per deck, different on purpose so beatmatching is a real thing to try */
export const BASE_BPM = [124, 126, 122, 128];
/** the groove is 4 bars long */
export const GROOVE_BEATS = 16;
/** platter speed at 0 % tempo: 33⅓ rpm in radians per second */
export const JOG_RAD_PER_SEC = (100 / 3 / 60) * 2 * Math.PI;
export const HOT_CUES = 8;

export interface Loop { start: number; len: number }

export interface Deck {
  n: number;
  baseBpm: number;
  playing: boolean;
  /** raw position in beats at clock time anchorT */
  anchorBeat: number;
  anchorT: number;
  /** tempo fader, −1..1: −1 = slowest, +1 = fastest (maps to ± `range`) */
  tempo: number;
  /** how far the tempo fader reaches at its ends, as a share of the base tempo: 0.08, or one of TEMPO_RANGES */
  range: number;
  /** pitch bend buttons, a rate offset (±0.04) */
  bend: number;
  /** jog nudge, a decaying rate offset */
  nudge: number;
  /** cue point in beats */
  cue: number;
  /** true while the cue button is held and the deck previews from the cue point */
  cueHeld: boolean;
  hot: Array<number | undefined>;
  loop: Loop | null;
  lastLoop: Loop | null;
  /** length used by the next auto loop, beats */
  loopLen: number;
  loopIn: number | null;
  synced: boolean;
  /** platter angle (radians) at anchorT */
  angle: number;
  /** record speed as a multiple of 33 1/3 rpm (turntable 33 / 45 / 78 buttons): 1, 1.35 or 2.34 */
  speed: number;
  /** bumped on every jump / stop / start: the audio engine drops already-scheduled notes when it changes */
  epoch: number;
}

export function createDeck(n: number): Deck {
  return {
    n, baseBpm: BASE_BPM[(n - 1) % BASE_BPM.length], playing: false, anchorBeat: 0, anchorT: 0,
    tempo: 0, range: TEMPO_RANGE, bend: 0, nudge: 0, cue: 0, cueHeld: false, hot: new Array<number | undefined>(HOT_CUES).fill(undefined),
    loop: null, lastLoop: null, loopLen: 4, loopIn: null, synced: false, angle: 0, speed: 1, epoch: 0,
  };
}

export const clamp = (v: number, lo: number, hi: number): number => Math.min(hi, Math.max(lo, v));
const mod = (a: number, n: number): number => ((a % n) + n) % n;

/* ---------- rate and position ---------- */

const rangeOf = (d: Deck): number => (d.range > 0 && Number.isFinite(d.range) ? d.range : TEMPO_RANGE);
/** fader position 0..1 (centre 0.5) -> tempo −1..1 */
export const tempoFromFader = (v: number): number => clamp((v - 0.5) * 2, -1, 1);
export const faderFromTempo = (tempo: number): number => clamp(tempo / 2 + 0.5, 0, 1);
/** playback speed relative to the base tempo (1 = original) */
export const rateRatio = (d: Deck): number => Math.max(0.05, (1 + rangeOf(d) * d.tempo + d.bend + d.nudge) * (d.speed > 0 ? d.speed : 1));
/** record speeds of a turntable, as a multiple of 33 1/3 rpm */
export const RECORD_SPEEDS: Record<string, number> = { '33': 1, '45': 45 / (100 / 3), '78': 78 / (100 / 3) };
/** Switch the record speed (33 / 45 / 78): the platter turns faster and the music plays faster and higher, as on a real deck. */
export function setSpeed(d: Deck, t: number, speed: number): void { reanchor(d, t); d.speed = speed > 0 && Number.isFinite(speed) ? speed : 1; d.synced = false; }
/** the tempo the fader is set to (bend and nudge not included) */
export const bpm = (d: Deck): number => d.baseBpm * (1 + rangeOf(d) * d.tempo);
/**
 * The tempo a DJ would read off the deck right now: base x (1 + tempo fader x range + pitch bend) x record speed.
 * The jog nudge is left out (it decays in a blink and would make the number flicker). Never below 5 % of the base.
 */
export const liveBpm = (d: Deck): number => d.baseBpm * Math.max(0.05, (1 + rangeOf(d) * d.tempo + d.bend) * (d.speed > 0 ? d.speed : 1));
export const beatsPerSec = (d: Deck): number => (d.baseBpm * rateRatio(d)) / 60;

/** fold a raw position into the loop once it has passed the loop end */
export function wrapLoop(raw: number, loop: Loop | null): number {
  if (!loop || raw < loop.start + loop.len) return raw;
  return loop.start + mod(raw - loop.start, loop.len);
}
export const rawAt = (d: Deck, t: number): number => (d.playing ? d.anchorBeat + (t - d.anchorT) * beatsPerSec(d) : d.anchorBeat);
/** the position the DJ hears, in beats */
export const posAt = (d: Deck, t: number): number => wrapLoop(rawAt(d, t), d.loop);
export const angleAt = (d: Deck, t: number): number =>
  d.angle + (d.playing ? (t - d.anchorT) * JOG_RAD_PER_SEC * rateRatio(d) : 0);

/** nearest 16th note */
export const quantize16 = (beats: number): number => Math.round(beats * 4) / 4;

/** Make `t` the new anchor without moving anything (call before every rate or loop change). */
export function reanchor(d: Deck, t: number): void {
  const pos = posAt(d, t);
  d.angle = angleAt(d, t);
  d.anchorBeat = pos;
  d.anchorT = t;
}

/** Move the play head. A jump that lands outside the active loop leaves the loop. */
export function jump(d: Deck, t: number, pos: number): void {
  reanchor(d, t);
  d.anchorBeat = pos;
  if (d.loop && (pos < d.loop.start || pos >= d.loop.start + d.loop.len)) { d.lastLoop = d.loop; d.loop = null; }
  d.epoch++;
}

function start(d: Deck, t: number): void { reanchor(d, t); d.playing = true; d.epoch++; }
export function stop(d: Deck, t: number): void {
  reanchor(d, t);
  d.playing = false; d.cueHeld = false; d.bend = 0; d.nudge = 0;
  d.epoch++;
}

/* ---------- transport buttons ---------- */

/** PLAY: toggle. Pressed while CUE is held, the preview simply keeps running. */
export function playPress(d: Deck, t: number): void {
  if (d.cueHeld) { d.cueHeld = false; return; }
  if (d.playing) stop(d, t); else start(d, t);
}

/** CUE down. Playing: back to the cue point and stop. Paused: (set the cue point here, then) preview from it while held. */
export function cuePress(d: Deck, t: number): void {
  if (d.cueHeld) return;
  if (d.playing) { stop(d, t); jump(d, t, d.cue); return; }
  const pos = posAt(d, t);
  if (Math.abs(pos - d.cue) > 1e-3) d.cue = quantize16(pos);
  jump(d, t, d.cue);
  start(d, t);
  d.cueHeld = true;
}

/** CUE up: the preview ends, back to the cue point. */
export function cueRelease(d: Deck, t: number): void {
  if (!d.cueHeld) return;
  stop(d, t);
  jump(d, t, d.cue);
}

export const atCue = (d: Deck, t: number): boolean => Math.abs(posAt(d, t) - d.cue) < 1e-3;

/** Hot cue: an empty slot stores the current position (nearest 16th); a stored one jumps there and plays. */
export function hotCue(d: Deck, t: number, slot: number): 'set' | 'jump' {
  const stored = d.hot[slot];
  if (stored === undefined) { d.hot[slot] = quantize16(posAt(d, t)); return 'set'; }
  jump(d, t, stored);
  if (!d.playing) start(d, t);
  return 'jump';
}

/* ---------- tempo ---------- */

export function setTempo(d: Deck, t: number, tempo: number): void { reanchor(d, t); d.tempo = clamp(tempo, -1, 1); d.synced = false; }
export function setBend(d: Deck, t: number, bend: number): void { reanchor(d, t); d.bend = bend; }
/** Change how far the tempo fader reaches. The fader stays where it is, so the tempo jumps, as on a club player. */
export function setRange(d: Deck, t: number, range: number): void { reanchor(d, t); d.range = range > 0 && Number.isFinite(range) ? range : TEMPO_RANGE; d.synced = false; }
/** The RANGE key: step to the next range (6, 10, 16, wide, and round again). */
export function nextRange(d: Deck, t: number): void {
  const i = TEMPO_RANGES.findIndex((r) => Math.abs(r - d.range) < 1e-9);
  setRange(d, t, TEMPO_RANGES[(i + 1) % TEMPO_RANGES.length]);
}

/**
 * SYNC: match the other deck's tempo and line the beats up. Round 12 (R10-7): when the other deck's tempo lies past
 * this deck's range the range widens to the next one that reaches it (6, 10, 16 %, wide), as club players do; the
 * result says so (`widened`, the new range) and whether the tempo was reached at all.
 */
export function sync(d: Deck, t: number, other: Deck): { widened: number | null; reached: boolean } {
  const need = bpm(other) / d.baseBpm - 1;
  let widened: number | null = null;
  if (Math.abs(need) > rangeOf(d) + 1e-9) {
    const wider = TEMPO_RANGES.find((r) => r > rangeOf(d) && Math.abs(need) <= r + 1e-9) ?? TEMPO_RANGES[TEMPO_RANGES.length - 1];
    if (wider > rangeOf(d)) { setRange(d, t, wider); widened = wider; }
  }
  setTempo(d, t, need / rangeOf(d));
  const mine = posAt(d, t);
  const delta = mod(posAt(other, t) - mine + 0.5, 1) - 0.5; // shortest way to the other deck's beat phase
  if (Math.abs(delta) > 1e-4) jump(d, t, mine + delta);
  d.synced = true;
  return { widened, reached: Math.abs(need) <= rangeOf(d) + 1e-9 };
}

/* ---------- jog ---------- */

/** Playing: a temporary speed-up / slow-down. Paused: scrub the play head. The platter always follows the hand. */
export function jogTurn(d: Deck, t: number, radians: number): void {
  reanchor(d, t);
  d.angle += radians;
  if (d.playing) d.nudge = clamp(d.nudge + radians * 0.5, -0.5, 0.5);
  else d.anchorBeat += (radians / JOG_RAD_PER_SEC) * (d.baseBpm / 60);
}

/** Called on every scheduler tick: the nudge dies away once the hand lets go. */
export function decayNudge(d: Deck, t: number, factor = 0.8): void {
  if (d.nudge === 0) return;
  reanchor(d, t);
  d.nudge = Math.abs(d.nudge) < 0.004 ? 0 : d.nudge * factor;
}

/* ---------- loops and beat jump ---------- */

export function exitLoop(d: Deck, t: number): void {
  if (!d.loop) return;
  reanchor(d, t); // the anchor now holds the heard position, so playback carries on from where it is
  d.lastLoop = d.loop;
  d.loop = null;
}

/** AUTO LOOP: toggle a loop of loopLen beats starting on the current beat. */
export function loopAuto(d: Deck, t: number): void {
  if (d.loop) { exitLoop(d, t); return; }
  reanchor(d, t);
  d.loop = { start: Math.floor(d.anchorBeat + 1e-6), len: d.loopLen };
}

/** ½ / ×2: change the loop length (1/4 beat .. 16 beats). */
export function loopScale(d: Deck, t: number, factor: number): void {
  d.loopLen = clamp(d.loopLen * factor, 0.25, GROOVE_BEATS);
  if (!d.loop) return;
  reanchor(d, t);
  d.loop = { start: d.loop.start, len: clamp(d.loop.len * factor, 0.25, GROOVE_BEATS) };
}

export function loopIn(d: Deck, t: number): void {
  exitLoop(d, t);
  d.loopIn = quantize16(posAt(d, t));
}

/** LOOP OUT: close the manual loop (or leave the loop when one is running). */
export function loopOut(d: Deck, t: number): void {
  if (d.loop) { exitLoop(d, t); return; }
  if (d.loopIn === null) return;
  reanchor(d, t);
  const end = quantize16(d.anchorBeat);
  d.loop = { start: d.loopIn, len: end > d.loopIn ? end - d.loopIn : d.loopLen };
}

/** RELOOP: leave the loop, or go back into the last one. */
export function reloop(d: Deck, t: number): void {
  if (d.loop) { exitLoop(d, t); return; }
  if (!d.lastLoop) return;
  const loop = d.lastLoop;
  jump(d, t, loop.start);
  d.loop = loop;
}

/** Jump by a number of beats; inside a loop the jump stays inside it. */
export function beatJump(d: Deck, t: number, beats: number): void {
  let pos = posAt(d, t) + beats;
  if (d.loop) pos = d.loop.start + mod(pos - d.loop.start, d.loop.len);
  jump(d, t, pos);
}

/* ---------- scheduling ---------- */

export interface Step {
  /** index of the 16th note inside the 4-bar groove, 0..63 */
  index: number;
  /** clock time at which it sounds */
  time: number;
}

/** Every 16th note whose time falls in [t0, t1). The lookahead scheduler calls this with consecutive windows. */
export function stepsBetween(d: Deck, t0: number, t1: number): Step[] {
  if (!d.playing || t1 <= t0) return [];
  const rate = beatsPerSec(d);
  const p0 = rawAt(d, t0);
  const p1 = rawAt(d, t1);
  const out: Step[] = [];
  for (let k = Math.ceil(p0 * 4 - 1e-9); k / 4 < p1 - 1e-9 / 4; k++) {
    const heard = wrapLoop(k / 4, d.loop);
    out.push({ index: mod(Math.round(heard * 4), GROOVE_BEATS * 4), time: d.anchorT + (k / 4 - d.anchorBeat) / rate });
  }
  return out;
}

/* ---------- mixer maths ---------- */

/** Constant-power crossfader. x: 0 = side A only, 1 = side B only. Returns [gainA, gainB]. */
export function crossfade(x: number, reverse = false): [number, number] {
  const p = clamp(reverse ? 1 - x : x, 0, 1);
  return [Math.cos((p * Math.PI) / 2), Math.sin((p * Math.PI) / 2)];
}
/** odd channels sit on side A, even channels on side B */
export const xfaderSide = (channel: number): 'A' | 'B' => (channel % 2 === 1 ? 'A' : 'B');

/** EQ knob 0..1 (centre = flat) -> dB: up to +6 dB boost, down to a −30 dB cut */
export const eqDb = (v: number): number => (v >= 0.5 ? (v - 0.5) * 12 : (v - 0.5) * 60);
/** trim knob -> dB (0.55 = unity, the knob's design position) */
export const trimDb = (v: number): number => (v - 0.55) * 24;
/** fader position -> gain with an audio taper */
export const faderGain = (v: number): number => clamp(v, 0, 1) ** 2;
/** master knob -> gain: −8 dB at the 0.75 start position, never above −3 dB */
export const masterGain = (v: number): number => 0.4 * (clamp(v, 0, 1) / 0.75) ** 2;

/** Filter knob: below centre a low-pass sweeps down, above centre a high-pass sweeps up. Returns cutoff Hz. */
export function filterCutoffs(v: number): { lowpass: number; highpass: number } {
  const x = clamp(v, 0, 1);
  return {
    lowpass: x < 0.48 ? 180 * 110 ** (x / 0.48) : 20000,
    highpass: x > 0.52 ? 20 * 300 ** ((x - 0.52) / 0.48) : 20,
  };
}
