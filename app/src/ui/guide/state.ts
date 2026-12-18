import { create } from 'zustand';
import { readUiPrefs, useBuilder, writeUiPrefs } from '../../core/store';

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

/**
 * UI16 (R14-3): the open chapter and the ticks of the build on screen are kept across a reload (the store keeps the
 * build, the step and the detail mode under the same key, core/store `UI_PREFS_KEY`). Only the build that is open is
 * kept: another build starts at its own first chapter.
 */
function savedPlace(): { chapter: Record<string, string>; done: Record<string, true>; stepsDone: Record<string, true> } {
  const out = { chapter: {} as Record<string, string>, done: {} as Record<string, true>, stepsDone: {} as Record<string, true> };
  try {
    const p = readUiPrefs();
    const id = typeof p.chapterBuild === 'string' ? p.chapterBuild : '';
    if (!id) return out;
    if (typeof p.chapter === 'string' && p.chapter) out.chapter[id] = p.chapter;
    const keys = (v: unknown): string[] => (Array.isArray(v) ? v.filter((k): k is string => typeof k === 'string' && k.startsWith(`${id}:`)) : []);
    for (const k of keys(p.guideDone)) out.done[k] = true;
    for (const k of keys(p.stepsDone)) out.stepsDone[k] = true;
  } catch { /* nothing kept: start fresh */ }
  return out;
}
const kept = savedPlace();

export const useGuide = create<GuideState>((set, get) => ({
  chapter: kept.chapter,
  seen: {},
  done: kept.done,
  markDone: (key, id) => { if (!get().done[`${key}:${id}`]) set({ done: { ...get().done, [`${key}:${id}`]: true } }); },
  stepsDone: kept.stepsDone,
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

// keep the place of the build that is open whenever it changes (a few small keys, merged into the store's own prefs)
if (typeof window !== 'undefined') {
  useGuide.subscribe((g, prev) => {
    if (g.chapter === prev.chapter && g.done === prev.done && g.stepsDone === prev.stepsDone) return;
    const id = useBuilder.getState().build.id;
    const mine = (r: Record<string, true>): string[] => Object.keys(r).filter((k) => k.startsWith(`${id}:`));
    writeUiPrefs({ chapterBuild: id, chapter: g.chapter[id] ?? '', guideDone: mine(g.done), stepsDone: mine(g.stepsDone) });
  });
}
