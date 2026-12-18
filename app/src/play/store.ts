/**
 * PLAY MODE — makes the gear on screen playable.
 * When play mode is on, pointer input on the 3D model operates the controls (play, cue, pads, faders, jogs)
 * instead of selecting and moving parts, and a small built-in synth engine (engine.ts) makes sound.
 *
 * The 3D scene calls press/release/turn with ResolvedPrimitive.key, and reads jogAngle / litOverride /
 * valueOverride every frame (plain functions, not reactive, so no React re-render per frame).
 *
 * This file is the control mapping: it finds the primitive behind a key, and turns its `role` into a
 * transport action (transport.ts) or a mixer value (engine.apply). Deck = the module's `placed.deck`,
 * channel = `placed.channel`; deck n plays through channel n.
 */
import { create } from 'zustand';
import { resolveBuild } from '../core/resolve';
import { useBuilder } from '../core/store';
import { bankChannel } from '../core/catalog/extra/banks';
import type { Build } from '../core/types';
import { Engine, PAD_HITS } from './engine';
import * as T from './transport';

export interface PlayApi {
  enabled: boolean;
  setEnabled(on: boolean): void;
  /** pointer down on a control */
  press(key: string): void;
  /** pointer up */
  release(key: string): void;
  /** drag while pressed: delta as a fraction of full travel for faders / knobs (−1..1), radians for jogs */
  turn(key: string, delta: number): void;
  /** round 12 (R10-7): one short sentence about the last press the person may not see on the model ("Sync widened
   *  deck 2's tempo range to ±16% to reach 106.3 BPM"); '' when there is nothing to say. `noteId` grows with each note */
  note: string;
  noteId: number;
}

/* ------------------------------------------------------------------ */
/* Control index: key -> what the control is, cached per build object   */
/* ------------------------------------------------------------------ */

export interface Control {
  key: string;
  role: string;
  kind: string;
  /** scope of the module it sits on */
  scope: string;
  deck: number;
  channel: number;
  /** the primitive's own design value (knobs and faders) */
  init: number | undefined;
  /** trailing number of the role: hotcue-3 -> 3 */
  n: number;
  /** a fader that stands upright (its 1 end is away from the DJ). An upright tempo fader runs backwards: toward the DJ is faster */
  vertical: boolean;
}
interface Index {
  build: Build;
  byKey: Map<string, Control>;
  list: Control[];
  /** decks the DJ can start (they have a play, cue, hot cue or pad control) */
  startable: Set<number>;
  /** decks with dedicated hot cue buttons: their pads are all drum pads */
  hotcueDecks: Set<number>;
  /** mixer-only builds: channels an "external player" keeps playing into */
  autoDecks: Set<number>;
  hasXfader: boolean;
  /** decks with a tempo fader: only these show a tempo that moves (true = the fader stands upright, so toward the DJ is faster) */
  tempoDecks: Map<number, boolean>;
  /** decks with a RANGE key: their tempo fader can be switched between ±6, ±10, ±16 % and wide */
  rangeDecks: Set<number>;
}

const VALUE_KINDS = new Set(['knob', 'fader', 'encoder', 'touchstrip']);
const STARTERS = /^(play|cue|hotcue-\d+|pad-\d+)$/;
/** generic bank cells and unassigned single controls: a pad or button with one of these roles fires a one-shot sound */
const ONE_SHOT = /^(bank-\d+|bank-btn-\d+|custom)$/;
const SPEED = /^tt-(33|45|78)$/;
/** turntable lamps that simply latch on and off */
const LAMPS = new Set(['tt-strobe', 'tt-target-light']);

export function buildIndex(build: Build): Index {
  const idx: Index = { build, byKey: new Map(), list: [], startable: new Set(), hotcueDecks: new Set(), autoDecks: new Set(), hasXfader: false, tempoDecks: new Map(), rangeDecks: new Set() };
  const resolved = resolveBuild(build);
  for (const m of resolved.modules) {
    for (const rp of m.primitives) {
      const role = rp.prim.role;
      if (!role || rp.prim.kind === 'label') continue;
      const c: Control = {
        // a role bank (EQ knobs, channel faders) serves one channel per column
        key: rp.key, role, kind: rp.prim.kind, scope: m.def.scope, deck: m.placed.deck ?? 1, channel: bankChannel(m.layout, rp.prim) ?? m.placed.channel ?? 1,
        init: 'value' in rp.prim ? rp.prim.value : undefined, n: Number(/-(\d+)$/.exec(role)?.[1] ?? 0),
        // a part turned a quarter lays an upright fader down (and the other way round)
        vertical: rp.prim.kind === 'fader' && (rp.prim.orientation === 'vertical') === ((m.placed.rot ?? 0) % 180 === 0),
      };
      idx.byKey.set(c.key, c);
      idx.list.push(c);
      if (STARTERS.test(role)) idx.startable.add(c.deck);
      if (role.startsWith('hotcue-')) idx.hotcueDecks.add(c.deck);
      if (role === 'xfader') idx.hasXfader = true;
      if (role === 'tempo' && VALUE_KINDS.has(c.kind) && !idx.tempoDecks.has(c.deck)) idx.tempoDecks.set(c.deck, c.vertical);
      if (role === 'tempo-range') idx.rangeDecks.add(c.deck);
    }
  }
  // a build with no deck controls at all (a mixer): "external players" feed its channels
  if (idx.startable.size === 0) for (const ch of resolved.channels) if (ch >= 1 && ch <= engine.decks.length) idx.autoDecks.add(ch);
  return idx;
}

/** Which mixer / transport value a knob or fader drives (shared by duplicates of the same control). */
export function paramId(c: Control): string | null {
  if (!VALUE_KINDS.has(c.kind)) return null;
  switch (c.role) {
    case 'channel-fader': return `fader:${c.channel}`;
    case 'trim': case 'filter': case 'eq-hi': case 'eq-himid': case 'eq-mid': case 'eq-lowmid': case 'eq-low': return `${c.role}:${c.channel}`;
    case 'xfader': return 'xfader';
    case 'master-level': return 'master';
    case 'tempo': return `tempo:${c.deck}`;
    case 'fx-depth': return 'fx-wet';
    default:
      if (c.role.startsWith('fx-param-')) return 'fx-wet';
      if (/^stem-\d+$/.test(c.role)) return `stem:${c.deck}:${c.n}`;
      return `raw:${c.key}`; // not wired to sound, but it still moves
  }
}

/** Start position of a value: the design value, except where a sensible playing position matters more. */
export function initialValue(id: string, c: Control | null, idx: Index | null): number {
  const [name, a] = id.split(':');
  if (name === 'fader') return idx && idx.autoDecks.has(Number(a)) && Number(a) > 2 ? 0 : 0.8;
  if (name === 'xfader' || name === 'tempo') return 0.5;
  if (name === 'master') return 0.75;
  if (!c) return name === 'trim' ? 0.55 : name === 'stem' ? 1 : 0.5; // neutral
  return c.init ?? 0.5;
}

/* ------------------------------------------------------------------ */
/* State                                                                */
/* ------------------------------------------------------------------ */

const engine = new Engine();
let index: Index | null = null;
/** value overrides by param id */
const values = new Map<string, number>();
/** latching lights (cue select, mic on ...) by logical id */
const toggles = new Set<string>();
/** keys currently held down */
const held = new Set<string>();

const deckOf = (n: number): T.Deck | undefined => engine.decks[n - 1];

/**
 * Tempo fader position (0..1, as the 3D scene draws it: 1 = the far end of an upright fader, the right end of a lying one)
 * to tempo −1..1. An upright tempo fader runs "backwards", as on every club player and record deck: pulling the cap
 * toward you (position 0) is FASTER. A fader that lies along the top edge is slower to the left, faster to the right.
 */
const tempoSign = (deck: number): number => (index?.tempoDecks.get(deck) === false ? 1 : -1);
const tempoOfFader = (deck: number, v: number): number => tempoSign(deck) * T.tempoFromFader(v);
const faderOfTempo = (deck: number, tempo: number): number => T.faderFromTempo(tempoSign(deck) * tempo);

function applyValue(id: string, v: number): void {
  values.set(id, v);
  const [name, a] = id.split(':');
  if (name === 'tempo') { const d = deckOf(Number(a)); if (d) T.setTempo(d, engine.now(), tempoOfFader(d.n, v)); bpmChanged(); }
  else if (name !== 'raw') engine.apply(id, v);
}
const stemLevel = (deck: number, stem: number): number => values.get(`stem:${deck}:${stem}`) ?? 1;

/** The current control index. Rebuilt when the build object changes; then new controls get their start values. */
function current(): Index {
  const build = useBuilder.getState().build;
  if (index && index.build === build) return index;
  const idx = (index = buildIndex(build));
  if (usePlay.getState().enabled) reconcile(idx);
  return idx;
}

/** Bring the engine in line with the build: start values for new controls, orphaned decks stop. */
function reconcile(idx: Index): void {
  const now = engine.now();
  const live = new Set<string>();
  for (const c of idx.list) {
    const id = paramId(c);
    if (!id || id.startsWith('raw:')) continue; // unwired knobs keep their design position until touched
    live.add(id);
    if (!values.has(id)) applyValue(id, initialValue(id, c, idx));
  }
  for (const id of [...values.keys()]) { // a control was removed from the build: its strip goes back to neutral
    if (live.has(id) || id.startsWith('raw:')) continue;
    applyValue(id, initialValue(id, null, null));
    values.delete(id);
  }
  for (const key of [...held]) if (!idx.byKey.has(key)) held.delete(key);
  // a deck with a RANGE key starts on ±10 %; one that lost its key goes back to the fixed ±8 %
  for (const d of engine.decks) {
    const keyed = idx.rangeDecks.has(d.n);
    const onStep = T.TEMPO_RANGES.some((r) => Math.abs(r - d.range) < 1e-9);
    if (keyed && !onStep) T.setRange(d, now, T.RANGE_START);
    else if (!keyed && d.range !== T.TEMPO_RANGE) T.setRange(d, now, T.TEMPO_RANGE);
  }
  engine.xfActive = idx.hasXfader;
  const master = engine.decks.find((d) => d.playing);
  for (const d of engine.decks) {
    const auto = idx.autoDecks.has(d.n);
    if (d.playing && !auto && !idx.startable.has(d.n)) T.stop(d, now); // its controls are gone
    if (auto && !d.playing) { // a mixer channel without a deck: an external player feeds it, beat-matched
      const ref = master ?? engine.decks.find((x) => x.playing);
      if (ref) T.sync(d, now, ref); else T.setTempo(d, now, (T.BASE_BPM[0] / d.baseBpm - 1) / d.range);
      T.playPress(d, now);
      values.set(`tempo:${d.n}`, faderOfTempo(d.n, d.tempo));
    }
  }
  engine.refresh(stemLevel);
  engine.tick();
  bpmChanged();
}

function otherDeck(d: T.Deck): T.Deck | undefined {
  return engine.decks.find((x) => x !== d && x.playing) ?? undefined;
}

/** a note for the person (PlayApi.note) */
function say(text: string): void { usePlay.setState((s) => ({ note: text, noteId: s.noteId + 1 })); }

/** Pointer down on a control. */
function onPress(c: Control, idx: Index): void {
  const now = engine.now();
  const d = deckOf(c.deck);
  const role = c.role;
  const flip = (id: string): boolean => { if (toggles.has(id)) toggles.delete(id); else toggles.add(id); return toggles.has(id); };
  if (role === 'cue-select') { flip(`cue-select:${c.channel}`); return; }
  if (role === 'mic-on') { flip('mic-on'); return; }
  if (role === 'xfader-reverse') { engine.xfReverse = !engine.xfReverse; engine.refresh(stemLevel); return; }
  if (role === 'fx-on') { engine.echoOn = !engine.echoOn; engine.refresh(stemLevel); return; }
  if (role === 'fx-paddle') { engine.echoHold = true; engine.refresh(stemLevel); return; }
  if (LAMPS.has(role)) { flip(`${role}:${c.deck}`); return; }
  // add-on units and loose pads: every pad or button of a bank has its own one-shot sound, so Play is never dead
  if (ONE_SHOT.test(role) && (c.kind === 'pad' || c.kind === 'button')) {
    engine.hit(0, PAD_HITS[(Math.max(1, c.n) - 1 + (role.startsWith('bank-btn-') ? 4 : 0)) % PAD_HITS.length]);
    return;
  }
  if (!d) return;
  // turntable: 33 / 45 / 78 change the speed of the record, so the pitch follows
  const speed = SPEED.exec(role)?.[1];
  if (speed) { T.setSpeed(d, now, T.RECORD_SPEEDS[speed] ?? 1); engine.tick(); bpmChanged(); return; }
  if (role === 'play') T.playPress(d, now);
  else if (role === 'cue') T.cuePress(d, now);
  else if (role === 'sync') {
    const other = otherDeck(d) ?? engine.decks.find((x) => x !== d && idx.startable.has(x.n));
    if (other) {
      const res = T.sync(d, now, other);
      values.set(`tempo:${d.n}`, faderOfTempo(d.n, d.tempo));
      const target = T.bpm(other).toFixed(1);
      if (!res.reached) say(`Deck ${d.n} cannot reach ${target} BPM: its tempo range ends at ${T.bpm(d).toFixed(1)}`);
      else if (res.widened !== null) say(`Sync widened deck ${d.n}'s tempo range to ${T.rangeLabel(res.widened)} to reach ${target} BPM`);
      bpmChanged();
    }
  }
  else if (role === 'tempo-range') T.nextRange(d, now);
  else if (role === 'pitch-bend-minus') T.setBend(d, now, -T.BEND);
  else if (role === 'pitch-bend-plus') T.setBend(d, now, T.BEND);
  else if (role.startsWith('hotcue-') && c.n >= 1 && c.n <= T.HOT_CUES) T.hotCue(d, now, c.n - 1);
  else if (role.startsWith('pad-') && !role.startsWith('pad-mode') && c.n >= 1) {
    // without dedicated hot cue buttons the first four pads are hot cues; every other pad is a drum pad
    if (!idx.hotcueDecks.has(c.deck) && c.n <= 4) T.hotCue(d, now, c.n - 1);
    else engine.hit(c.deck - 1, PAD_HITS[(c.n - (idx.hotcueDecks.has(c.deck) ? 1 : 5)) % PAD_HITS.length]);
  }
  else if (/^stem-\d+$/.test(role) && c.n >= 1 && c.n <= 4 && !VALUE_KINDS.has(c.kind)) {
    engine.muted[c.deck - 1][c.n - 1] = !engine.muted[c.deck - 1][c.n - 1];
    engine.refresh(stemLevel);
  }
  else if (role === 'loop-auto') T.loopAuto(d, now);
  else if (role === 'loop-in') T.loopIn(d, now);
  else if (role === 'loop-out') T.loopOut(d, now);
  else if (role === 'reloop') T.reloop(d, now);
  else if (role === 'loop-half') T.loopScale(d, now, 0.5);
  else if (role === 'loop-double') T.loopScale(d, now, 2);
  else if (role === 'beatjump-back') T.beatJump(d, now, -4);
  else if (role === 'beatjump-fwd') T.beatJump(d, now, 4);
  else return;
  engine.tick(); // schedule the first notes now, not on the next timer tick
  bpmChanged();
}

function onRelease(c: Control): void {
  const now = engine.now();
  const d = deckOf(c.deck);
  if (c.role === 'fx-paddle') { engine.echoHold = false; engine.refresh(stemLevel); return; }
  if (!d) return;
  if (c.role === 'cue') { T.cueRelease(d, now); engine.tick(); }
  else if (c.role === 'pitch-bend-minus' || c.role === 'pitch-bend-plus') { T.setBend(d, now, 0); bpmChanged(); }
}

function onTurn(c: Control, delta: number): void {
  if (!Number.isFinite(delta)) return;
  if (c.role === 'jog' || c.kind === 'jog') {
    const d = deckOf(c.deck);
    if (!d) return;
    const now = engine.now();
    const before = Math.floor(T.posAt(d, now) * 4);
    T.jogTurn(d, now, delta);
    const after = Math.floor(T.posAt(d, now) * 4);
    if (!d.playing && after !== before) engine.scrub(c.deck - 1, delta > 0 ? after : before); // scrubbing is audible
    return;
  }
  const id = paramId(c);
  if (!id) return;
  applyValue(id, T.clamp((values.get(id) ?? c.init ?? 0.5) + delta, 0, 1));
}

/** Nothing in play mode may ever throw into the 3D scene or the UI. */
function safe(fn: () => void): void {
  try { fn(); } catch (err) { if (import.meta.env.DEV) console.warn('[play]', err); }
}

export const usePlay = create<PlayApi>((set, get) => ({
  enabled: false,
  note: '',
  noteId: 0,
  setEnabled: (on) => {
    if (on === get().enabled) return;
    set({ enabled: on });
    safe(() => {
      if (on) {
        engine.start();
        index = buildIndex(useBuilder.getState().build);
        reconcile(index);
      } else {
        const now = engine.now();
        for (const d of engine.decks) T.stop(d, now);
        engine.stop();
        // back to the design look, and a fresh set of decks for next time
        values.clear(); toggles.clear(); held.clear();
        engine.reset();
        bpmChanged();
      }
    });
  },
  press: (key) => {
    if (!get().enabled) return;
    safe(() => {
      engine.start(); // a press is a user gesture: (re)start the audio if the browser held it back
      const idx = current();
      const c = idx.byKey.get(key);
      if (!c) return;
      held.add(key);
      onPress(c, idx);
    });
  },
  release: (key) => {
    if (!get().enabled) return;
    safe(() => {
      held.delete(key);
      const c = current().byKey.get(key);
      if (c) onRelease(c);
    });
  },
  turn: (key, delta) => {
    if (!get().enabled) return;
    safe(() => {
      const c = current().byKey.get(key);
      if (c) onTurn(c, delta);
    });
  },
}));

/* ------------------------------------------------------------------ */
/* Live BPM (round 8): the tempo follows the tempo fader                */
/* ------------------------------------------------------------------ */

const round1 = (v: number): number => Math.round(v * 10) / 10;
/** The tempo of a deck's demo track with the fader at 0 %. */
export function deckBaseBpm(deck: number): number {
  const n = Math.max(1, Math.round(Number.isFinite(deck) ? deck : 1));
  return deckOf(n)?.baseBpm ?? T.BASE_BPM[(n - 1) % T.BASE_BPM.length];
}
/**
 * The live tempo of a deck, one decimal: base x (1 + tempo fader x range + pitch bend while held) x record speed
 * (33 / 45 / 78 on a turntable). A plain getter for per-frame code (3D screens, the jog display). Outside Play mode it
 * is the base tempo.
 */
export function deckBpm(deck: number): number {
  const d = deckOf(Math.round(deck));
  if (!d || !usePlay.getState().enabled) return deckBaseBpm(deck);
  return round1(T.liveBpm(d));
}
/** The tempo fader range of a deck right now: 0.06, 0.08, 0.1, 0.16 or 1 (wide), and the same as words ("±10%", "Wide"). */
export function deckTempoRange(deck: number): number { return deckOf(Math.round(deck))?.range ?? T.TEMPO_RANGE; }
export function deckTempoRangeLabel(deck: number): string { return T.rangeLabel(deckTempoRange(deck)); }
/** true when the build has a tempo fader for this deck (only then can its tempo be moved by hand) */
export function deckHasTempo(deck: number): boolean {
  try { return current().tempoDecks.has(Math.round(deck)); } catch { return false; }
}

interface BpmState { bpm: number[]; range: number[] }
const readBpm = (): BpmState => ({ bpm: engine.decks.map((d) => deckBpm(d.n)), range: engine.decks.map((d) => d.range) });
/** reactive mirror of the live tempos, refreshed whenever something that moves a tempo happens (never per frame) */
const useBpm = create<BpmState>(() => ({ bpm: T.BASE_BPM.slice(), range: [] }));
function bpmChanged(): void {
  const next = readBpm();
  const now = useBpm.getState();
  if (next.bpm.length === now.bpm.length && next.bpm.every((v, i) => v === now.bpm[i]) && next.range.every((v, i) => v === now.range[i])) return;
  useBpm.setState(next);
}
/** React hook: the live tempo of a deck (see deckBpm). Re-renders only when the number changes. */
export function useDeckBpm(deck: number): number {
  return useBpm((s) => s.bpm[Math.round(deck) - 1] ?? deckBaseBpm(deck));
}
/** React hook: the tempo range of a deck as words ("±8%", "±10%", "Wide"). */
export function useDeckTempoRange(deck: number): string {
  return useBpm((s) => T.rangeLabel(s.range[Math.round(deck) - 1] ?? T.TEMPO_RANGE));
}

/* ------------------------------------------------------------------ */
/* Per-frame reads for the 3D scene                                     */
/* ------------------------------------------------------------------ */

const blink = (hz: number): boolean => (performance.now() / 1000) * hz % 1 < 0.5;

/** Current platter angle in radians for a deck (spins while that deck plays). */
export function jogAngle(deck: number): number {
  if (!usePlay.getState().enabled) return 0;
  const d = deckOf(deck);
  return d ? T.angleAt(d, engine.now()) : 0;
}

/** true / false to force a control's LED on or off while in play mode; undefined = use the design value. */
export function litOverride(key: string): boolean | undefined {
  if (!usePlay.getState().enabled) return undefined;
  try {
    const idx = current();
    const c = idx.byKey.get(key);
    if (!c) return undefined;
    const d = deckOf(c.deck);
    const down = held.has(key);
    const role = c.role;
    switch (role) {
      case 'cue-select': return toggles.has(`cue-select:${c.channel}`);
      case 'mic-on': return toggles.has('mic-on');
      case 'xfader-reverse': return engine.xfReverse;
      case 'fx-on': return engine.echoOn;
      case 'fx-paddle': return engine.echoHold;
      default: break;
    }
    if (LAMPS.has(role)) return toggles.has(`${role}:${c.deck}`) ? true : undefined;
    const speed = SPEED.exec(role)?.[1];
    if (speed && d) return Math.abs(d.speed - (T.RECORD_SPEEDS[speed] ?? 1)) < 1e-6;
    if (d) {
      const now = engine.now();
      switch (role) {
        case 'play': return d.playing ? true : blink(1); // paused: slow blink, ready at the cue point
        case 'cue': return d.playing || T.atCue(d, now) ? true : blink(4);
        case 'sync': return d.synced;
        case 'loop-auto': case 'loop-out': case 'reloop': return d.loop !== null || down;
        case 'loop-in': return d.loop !== null || d.loopIn !== null;
        default: break;
      }
      if (role.startsWith('hotcue-')) return d.hot[c.n - 1] !== undefined || down;
      if (role.startsWith('pad-') && !role.startsWith('pad-mode')) {
        return !idx.hotcueDecks.has(c.deck) && c.n <= 4 ? d.hot[c.n - 1] !== undefined || down : down;
      }
      if (/^stem-\d+$/.test(role) && c.n <= 4 && !VALUE_KINDS.has(c.kind)) return !engine.muted[c.deck - 1][c.n - 1];
    }
    return down ? true : undefined; // anything else simply lights while held
  } catch {
    return undefined;
  }
}

/** 0..1 position for a fader / knob moved in play mode; undefined = use the design value. */
export function valueOverride(key: string): number | undefined {
  if (!usePlay.getState().enabled) return undefined;
  try {
    const c = current().byKey.get(key);
    const id = c ? paramId(c) : null;
    return id ? values.get(id) : undefined;
  } catch {
    return undefined;
  }
}

/* ------------------------------------------------------------------ */
/* What can be played on this build (for the Play banner)               */
/* ------------------------------------------------------------------ */

export interface PlayHints {
  /** short names of the controls this build has that do something in Play mode, in the order a DJ reaches for them */
  controls: string[];
  /** the same as one line: "Start/stop, 33 and 45, platter" */
  text: string;
  /** false when nothing on the build makes or shapes sound: the banner should say so instead of listing controls */
  playable: boolean;
  /** one plain sentence for the banner */
  message: string;
}

/**
 * The Play hint for a build: only controls it really has. A turntable gets "Start/stop, 33 and 45, platter", an add-on
 * pad unit "Pads", a mixer its faders. The tonearm is never listed (it does nothing in Play mode).
 */
export function playHints(build: Build): PlayHints {
  let idx: Index;
  try { idx = buildIndex(build); } catch { return { controls: [], text: '', playable: false, message: 'Nothing to play on this build yet.' }; }
  const has = (test: (c: Control) => boolean): boolean => idx.list.some(test);
  const role = (r: string | RegExp): boolean => has((c) => (typeof r === 'string' ? c.role === r : r.test(c.role)));
  const turntable = role('tt-platter');
  const out: string[] = [];
  if (role('play')) out.push(turntable ? 'Start/stop' : 'Play');
  if (role('cue')) out.push('Cue');
  if (role('sync')) out.push('Sync');
  if (role(SPEED)) out.push(role('tt-78') ? '33, 45 and 78' : '33 and 45');
  if (has((c) => /^pad-\d+$/.test(c.role) || (ONE_SHOT.test(c.role) && c.kind === 'pad'))) out.push('Pads');
  if (role(/^hotcue-\d+$/)) out.push('Hot cues');
  if (has((c) => ONE_SHOT.test(c.role) && c.kind === 'button')) out.push('Buttons');
  if (role(/^(loop-|reloop)/)) out.push('Loops');
  if (role(/^beatjump-/)) out.push('Beat jump');
  if (role(/^stem-\d+$/)) out.push('Stems');
  if (has((c) => c.role === 'tempo' && VALUE_KINDS.has(c.kind))) out.push(turntable ? 'Pitch fader' : 'Tempo');
  if (role(/^pitch-bend-/)) out.push('Pitch bend');
  if (has((c) => c.role === 'channel-fader')) out.push(has((c) => c.role === 'channel-fader' && c.kind === 'fader') ? 'Faders' : 'Volume knobs');
  if (role(/^(eq-|trim$)/)) out.push('EQ');
  if (role('filter')) out.push('Filter');
  if (role('xfader')) out.push('Crossfader');
  if (role('master-level')) out.push('Master');
  if (role(/^fx-(on|paddle|depth|param-\d+)$/)) out.push('Effects');
  if (turntable) out.push('Platter'); else if (has((c) => c.kind === 'jog')) out.push('Jog');
  const moving = has((c) => VALUE_KINDS.has(c.kind));
  const playable = out.length > 0;
  const text = out.join(', ');
  const message = playable
    ? (idx.autoDecks.size > 0 ? 'Music is playing into the channels. Try: ' : 'Try: ') + text
    : moving ? 'The knobs and faders move, but nothing on this build makes sound yet. Add a play button or pads.'
      : 'Nothing to play on this build yet. Add a play button, pads or a fader.';
  return { controls: out, text: text.charAt(0) + text.slice(1).toLowerCase(), playable, message };
}

/* ------------------------------------------------------------------ */
/* Debug / test access                                                  */
/* ------------------------------------------------------------------ */

export const debug = {
  engine,
  /** key of the first control with this role (optionally on one deck / channel) */
  keyFor(role: string, deck?: number): string | undefined {
    return current().list.find((c) => c.role === role && (deck === undefined || (c.scope === 'channel' ? c.channel : c.deck) === deck))?.key;
  },
  /** the per-frame reads, so a test can use this module instance instead of importing a second one */
  lit: litOverride,
  value: valueOverride,
  jog: jogAngle,
  /** the reactive store behind useDeckBpm / useDeckTempoRange (tests read it without React) */
  bpmStore: (): { bpm: number[]; range: number[] } => useBpm.getState(),
  /** RMS of the master output right now */
  rms: (): number => engine.rms(),
  state: () => ({
    context: engine.contextState,
    now: engine.now(),
    decks: engine.decks.map((d) => ({ n: d.n, playing: d.playing, pos: T.posAt(d, engine.now()), bpm: T.bpm(d), liveBpm: deckBpm(d.n), range: d.range, loop: d.loop })),
    values: Object.fromEntries(values),
  }),
};

if (import.meta.env.DEV && typeof window !== 'undefined') {
  (window as unknown as { __play: unknown }).__play = { usePlay, debug };
}
if (import.meta.hot) {
  import.meta.hot.dispose(() => engine.dispose());
}
