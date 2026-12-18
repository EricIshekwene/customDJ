import { useSyncExternalStore } from 'react';
import { create } from 'zustand';
import { useBuilder } from '../core/store';
import { copiedToast } from './buildCode';

/** Transient UI niceties only (sheets, toast). The build itself lives in core/store. */
interface UiState {
  catalogOpen: boolean;
  issuesOpen: boolean;
  toast: { id: number; text: string } | null;
  /** phones: the model strip is slim while the options are scrolled */
  stageCollapsed: boolean;
  setStageCollapsed(v: boolean): void;
  /** until this time (performance.now) scrolling does not shrink the model again: set when the user taps it open */
  stageHold: number;
  expandStage(): void;
  openCatalog(): void;
  openIssues(): void;
  closeSheets(): void;
  /** UI16 (SF-5): the "Load a build code" sheet over the panel (Start, Review and search open it) */
  loadOpen: boolean;
  setLoadOpen(v: boolean): void;
  /** what the last load changed or could not bring (missing pictures), until the person says "Got it" */
  loadNotes: string[];
  setLoadNotes(notes: string[]): void;
  /** UI16 (UC7): a question before something replaces an edited build (search loading a real unit) */
  ask: { title: string; text: string; yes: string; run: () => void } | null;
  setAsk(a: UiState['ask']): void;
  showToast(text: string): void;
  clearToast(id: number): void;
  /**
   * Dark mode (round 8): the room goes dark, every light on the unit glows, and the app chrome switches to its dark
   * theme. One switch, remembered under localStorage `gear-builder.dark.v1`; the first visit follows the system.
   * The document root carries `data-theme="dark" | "light"` (set in Panel.tsx). The 3D stage's old "club" lighting
   * (`useBuilder.stage`) is kept in step with it, both ways, so either switch turns the same thing on.
   */
  dark: boolean;
  setDark(v: boolean): void;
  toggleDark(): void;
}

export const DARK_KEY = 'gear-builder.dark.v1';
function initialDark(): boolean {
  if (typeof window === 'undefined') return false;
  try {
    const saved = window.localStorage.getItem(DARK_KEY);
    if (saved === '1' || saved === 'true') return true;
    if (saved === '0' || saved === 'false') return false;
  } catch { /* private mode: fall through to the system setting */ }
  try { return window.matchMedia?.('(prefers-color-scheme: dark)').matches ?? false; } catch { return false; }
}

export const useUi = create<UiState>((set, get) => ({
  catalogOpen: false,
  issuesOpen: false,
  toast: null,
  stageCollapsed: false,
  stageHold: 0,
  expandStage: () => set({ stageCollapsed: false, stageHold: performance.now() + 600 }),
  setStageCollapsed: (v) => { if (get().stageCollapsed !== v) set({ stageCollapsed: v }); },
  openCatalog: () => set({ catalogOpen: true, issuesOpen: false, loadOpen: false }),
  openIssues: () => set({ issuesOpen: true, catalogOpen: false, loadOpen: false }),
  closeSheets: () => set({ catalogOpen: false, issuesOpen: false, loadOpen: false }),
  loadOpen: false,
  setLoadOpen: (v) => set(v ? { loadOpen: true, catalogOpen: false, issuesOpen: false } : { loadOpen: false }),
  loadNotes: [],
  setLoadNotes: (loadNotes) => set({ loadNotes }),
  ask: null,
  setAsk: (ask) => set({ ask }),
  showToast: (text) => set({ toast: { id: Date.now(), text } }),
  clearToast: (id) => { if (get().toast?.id === id) set({ toast: null }); },
  dark: initialDark(),
  setDark: (v) => {
    const dark = Boolean(v);
    try { window.localStorage.setItem(DARK_KEY, dark ? '1' : '0'); } catch { /* not remembered, still works */ }
    if (get().dark !== dark) set({ dark });
    // the stage's lighting follows (three/Stage reads `stage === 'club'`)
    const b = useBuilder.getState();
    if ((b.stage === 'club') !== dark) b.setStage(dark ? 'club' : 'studio');
  },
  toggleDark: () => get().setDark(!get().dark),
}));

/** Jump straight to a place in the Build step (search palette, right-click menu). See guide/goTo.ts. */
export { goTo } from './guide/goTo';
export type { GoTo } from './guide/goTo';

export const EASE = [0.25, 0.1, 0.25, 1] as const;
export const FAST = { duration: 0.18, ease: EASE };
export const BASE = { duration: 0.22, ease: EASE };
export const SLOW = { duration: 0.26, ease: EASE };

export const usd = (n: number): string => `$${Math.round(n).toLocaleString('en-US')}`;

/** Puts the build on the clipboard as text and says how it went. */
export async function copyBuildCode(): Promise<void> {
  let ok = false;
  try {
    await navigator.clipboard.writeText(JSON.stringify(useBuilder.getState().build));
    ok = true;
  } catch { /* blocked by the browser */ }
  // round 11: a build with the person's own picture says the picture stays on this device (the code only names it)
  useUi.getState().showToast(ok ? copiedToast(useBuilder.getState().build) : 'Could not reach the clipboard. The browser blocked the copy.');
}

/** Removes a component. If the camera was zoomed in on it, pull back so the model is not left out of frame. */
export function removeComponent(id: string): void {
  const s = useBuilder.getState();
  const wasSelected = s.selectedModuleId === id;
  s.removeModule(id);
  if (wasSelected) s.frame();
}

/** Phone portrait: the layout stacks (model on top, options below). */
export const PHONE_QUERY = '(max-width: 719.98px)';
/** The toolbar leaves the model and becomes one compact row under it: phones, and short landscape windows. */
export const BAR_QUERY = '(max-width: 719.98px), (max-height: 520px)';
/** Slim or short options panel: one-row header, Simple/Advanced moves into the step body. Up to 1240px wide: above 1100 the full header still had no room for a long status beside a five-digit estimate. */
export const COMPACT_QUERY = '(max-width: 1240px), (max-height: 600px)';

/** Live media query match. */
export function useMedia(query: string): boolean {
  return useSyncExternalStore(
    (notify) => {
      const mq = window.matchMedia(query);
      mq.addEventListener('change', notify);
      return () => mq.removeEventListener('change', notify);
    },
    () => window.matchMedia(query).matches,
    () => false,
  );
}
