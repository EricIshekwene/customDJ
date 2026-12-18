import { create } from 'zustand';

/**
 * Where the person is in the guided Build step. Kept outside the step so leaving and coming back lands on the
 * same chapter, and so the footer (Panel.tsx) can move through chapters before it leaves the step.
 */
/** `moveId`: an engraving that is already there is being put somewhere else (otherwise a new one is added) */
/** `surface`: the surface id the person picked for it ('top', 'front', 'rear', 'left', 'right', 'part:<id>'); a tap on the model may still land on another one */
export interface Placing { text: string; moveId?: string; surface?: string }

interface GuideState {
  /** current chapter id per build id ('all' = the free-form parts list): a new build starts at its first chapter, undo comes back to where it was */
  chapter: Record<string, string>;
  /** chapters the person has opened, as `${build id}:${chapter id}` */
  seen: Record<string, true>;
  /**
   * chapters the person has worked through, as `${build id}:${chapter id}`: left with Next, or changed something
   * while it was open. Opening a chapter, or jumping past it, does not count (user test R7-4).
   */
  done: Record<string, true>;
  markDone(buildId: string, id: string): void;
  /** steps of the step bar the person has finished, as `${build id}:${step key}` ('build', 'connect'): left with Next */
  stepsDone: Record<string, true>;
  markStepDone(buildId: string, step: string): void;
  /** +1 forward, -1 back: the direction the chapter content slides */
  dir: 1 | -1;
  setChapter(buildId: string, id: string, dir?: 1 | -1): void;
  /** Engrave step: waiting for a tap on the model to place a new engraving */
  placing: Placing | null;
  setPlacing(p: Placing | null): void;
  /** placement mode: the surface under the pointer right now (the diagram and the stage light it up) */
  hoverSurface: string | null;
  setHoverSurface(id: string | null): void;
}

export const useGuide = create<GuideState>((set, get) => ({
  chapter: {},
  seen: {},
  done: {},
  markDone: (key, id) => { if (!get().done[`${key}:${id}`]) set({ done: { ...get().done, [`${key}:${id}`]: true } }); },
  stepsDone: {},
  markStepDone: (key, step) => { if (!get().stepsDone[`${key}:${step}`]) set({ stepsDone: { ...get().stepsDone, [`${key}:${step}`]: true } }); },
  dir: 1,
  setChapter: (key, id, dir = 1) => {
    const s = get();
    if (s.chapter[key] === id && s.seen[`${key}:${id}`]) return;
    set({ chapter: { ...s.chapter, [key]: id }, seen: { ...s.seen, [`${key}:${id}`]: true }, dir });
  },
  placing: null,
  setPlacing: (placing) => set(placing ? { placing } : { placing, hoverSurface: null }),
  hoverSurface: null,
  setHoverSurface: (hoverSurface) => { if (get().hoverSurface !== hoverSurface) set({ hoverSurface }); },
}));
