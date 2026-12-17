/**
 * PLAY MODE contract (stub — the play-mode task replaces the internals, keeping these exports).
 * When play mode is on, pointer input on the 3D model operates the controls (play, cue, pads, faders, jogs)
 * instead of selecting and moving parts, and a small built-in synth engine makes sound.
 *
 * The 3D scene calls press/release/turn with ResolvedPrimitive.key, and reads jogAngle / litOverride /
 * valueOverride every frame (plain functions, not reactive, so no React re-render per frame).
 */
import { create } from 'zustand';

export interface PlayApi {
  enabled: boolean;
  setEnabled(on: boolean): void;
  /** pointer down on a control */
  press(key: string): void;
  /** pointer up */
  release(key: string): void;
  /** drag while pressed: delta as a fraction of full travel for faders / knobs (−1..1), radians for jogs */
  turn(key: string, delta: number): void;
}

export const usePlay = create<PlayApi>((set) => ({
  enabled: false,
  setEnabled: (enabled) => set({ enabled }),
  press: () => {},
  release: () => {},
  turn: () => {},
}));

/** Current platter angle in radians for a deck (spins while that deck plays). */
export function jogAngle(_deck: number): number { return 0; }
/** true / false to force a control's LED on or off while in play mode; undefined = use the design value. */
export function litOverride(_key: string): boolean | undefined { return undefined; }
/** 0..1 position for a fader / knob moved in play mode; undefined = use the design value. */
export function valueOverride(_key: string): number | undefined { return undefined; }
