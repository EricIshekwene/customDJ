import { create } from 'zustand';
import { useBuilder } from '../core/store';

/** Transient UI niceties only (sheets, toast). The build itself lives in core/store. */
interface UiState {
  catalogOpen: boolean;
  issuesOpen: boolean;
  toast: { id: number; text: string } | null;
  openCatalog(): void;
  openIssues(): void;
  closeSheets(): void;
  showToast(text: string): void;
  clearToast(id: number): void;
}

export const useUi = create<UiState>((set, get) => ({
  catalogOpen: false,
  issuesOpen: false,
  toast: null,
  openCatalog: () => set({ catalogOpen: true, issuesOpen: false }),
  openIssues: () => set({ issuesOpen: true, catalogOpen: false }),
  closeSheets: () => set({ catalogOpen: false, issuesOpen: false }),
  showToast: (text) => set({ toast: { id: Date.now(), text } }),
  clearToast: (id) => { if (get().toast?.id === id) set({ toast: null }); },
}));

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
  useUi.getState().showToast(ok ? 'Build code copied to the clipboard' : 'Could not reach the clipboard. The browser blocked the copy.');
}

/** Removes a component. If the camera was zoomed in on it, pull back so the model is not left out of frame. */
export function removeComponent(id: string): void {
  const s = useBuilder.getState();
  const wasSelected = s.selectedModuleId === id;
  s.removeModule(id);
  if (wasSelected) s.frame();
}
