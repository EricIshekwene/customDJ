import { create } from 'zustand';

/**
 * Where the person is in the guided Layout step. Kept outside the step so leaving and coming back lands on the
 * same chapter, and so the footer (Panel.tsx) can move through chapters before it leaves the step.
 */
/** `moveId`: an engraving that is already there is being put somewhere else (otherwise a new one is added) */
export interface Placing { text: string; moveId?: string }

interface GuideState {
  /** current chapter id per build id ('all' = the free-form parts list): a new build starts at its first chapter, undo comes back to where it was */
  chapter: Record<string, string>;
  /** chapters the person has opened, as `${build id}:${chapter id}` */
  seen: Record<string, true>;
  /** +1 forward, -1 back: the direction the chapter content slides */
  dir: 1 | -1;
  setChapter(buildId: string, id: string, dir?: 1 | -1): void;
  /** Engrave step: waiting for a tap on the model to place a new engraving */
  placing: Placing | null;
  setPlacing(p: Placing | null): void;
}

export const useGuide = create<GuideState>((set, get) => ({
  chapter: {},
  seen: {},
  dir: 1,
  setChapter: (key, id, dir = 1) => {
    const s = get();
    if (s.chapter[key] === id && s.seen[`${key}:${id}`]) return;
    set({ chapter: { ...s.chapter, [key]: id }, seen: { ...s.seen, [`${key}:${id}`]: true }, dir });
  },
  placing: null,
  setPlacing: (placing) => set({ placing }),
}));
