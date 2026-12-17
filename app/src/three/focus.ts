/**
 * Camera focus for guided editing (round 7 contract).
 *
 *   useStageFocus.getState().setTarget({ moduleIds: ['pads-1'], orbit: true })   // fly to the pads, then drift around them
 *   useStageFocus.getState().setTarget({ rect: { x: 300, y: 250, w: 216, h: 150 } }) // a faceplate area in mm
 *   useStageFocus.getState().setTarget({ face: 'front' })                          // look at the whole front wall
 *   useStageFocus.getState().setTarget(null)                                       // back to the whole unit
 *
 * The stage (CameraRig in Stage.tsx) flies there in about 700 ms (eased, no overshoot; a jump when the person
 * prefers reduced motion), keeps the unit upright, and when `orbit` is true drifts slowly around the target until
 * the person touches the model. Any manual camera move stops the drift and sets `userMoved`.
 * Every setTarget call re-frames, also with an equal target (pass a fresh object to re-fly after the person moved).
 */
import { create } from 'zustand';

export interface FocusTarget {
  /** placed-module ids; the camera frames the box around all of them (ids that do not exist are ignored) */
  moduleIds?: string[];
  /** a rectangle in mm on `face` (top: from the faceplate's top-left; front / rear: x from the DJ's left, y down from the wall's top edge) */
  rect?: { x: number; y: number; w: number; h: number };
  /** which side to look at (default: the face the modules sit on, otherwise 'top') */
  face?: 'top' | 'front' | 'rear';
  /** drift slowly around the target after arriving */
  orbit?: boolean;
  /** margin around the target in mm (default 45) */
  pad?: number;
}

export interface StageFocusState {
  target: FocusTarget | null;
  /** the person moved the camera by hand since the last setTarget */
  userMoved: boolean;
  /** counts setTarget calls, so an equal target flies again */
  nonce: number;
  setTarget(t: FocusTarget | null): void;
  /** called by the stage when the person moves the camera */
  markUserMoved(): void;
}

export const useStageFocus = create<StageFocusState>((set, get) => ({
  target: null,
  userMoved: false,
  nonce: 0,
  setTarget: (t) => set({ target: t ? { ...t } : null, userMoved: false, nonce: get().nonce + 1 }),
  markUserMoved: () => { if (!get().userMoved) set({ userMoved: true }); },
}));

/** true when the person asked the system for less motion */
export function reducedMotion(): boolean {
  return typeof window !== 'undefined' && typeof window.matchMedia === 'function' && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
}

if (import.meta.env?.DEV && typeof window !== 'undefined') (window as unknown as { __focus: typeof useStageFocus }).__focus = useStageFocus;
