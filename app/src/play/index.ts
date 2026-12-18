/**
 * Play mode, public API for the 3D scene and the UI. The live BPM (round 8): base tempo x the tempo fader within its
 * range (pulling an upright fader toward you is faster), plus pitch bend while held and the 33 / 45 switch.
 * `useDeckBpm(deck)` in React (re-renders only when the rounded value changes), `deckBpm(deck)` in per-frame code.
 */
export {
  deckBaseBpm, deckBpm, deckHasTempo, deckTempoRange, deckTempoRangeLabel, playHints, useDeckBpm, useDeckTempoRange, usePlay,
} from './store';
