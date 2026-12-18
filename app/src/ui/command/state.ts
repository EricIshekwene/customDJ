import { create } from 'zustand';

/** A spot on the model picked from the right-click menu: the next part added from the catalog lands there. */
export interface PlaceSpot { x: number; y: number; face?: 'top' | 'front' | 'rear' }

/** What the right-click menu is about. `x`, `y` are mm on that surface; `clientX`, `clientY` where to draw the menu. */
export interface MenuTarget {
  kind: 'part' | 'body' | 'engraving';
  id?: string;
  surface?: unknown;
  x?: number;
  y?: number;
}

interface ToolsState {
  /** the search palette */
  paletteOpen: boolean;
  /** text to start the palette with (a search button can seed it) */
  seed: string;
  openPalette(seed?: string): void;
  closePalette(): void;
  /** the context menu, drawn at a window point */
  menu: { target: MenuTarget; clientX: number; clientY: number; from?: HTMLElement | null; stage?: boolean } | null;
  openMenu(target: MenuTarget, clientX: number, clientY: number, from?: HTMLElement | null, stage?: boolean): void;
  closeMenu(): void;
  /** set by "Add a part here": used once by the catalog sheet */
  spot: PlaceSpot | null;
  setSpot(spot: PlaceSpot | null): void;
  /** the option a search result pointed at: the part editor opens the group that holds it and marks the control */
  want: { moduleId?: string; param: string; n: number } | null;
  setWant(moduleId: string | undefined, param: string): void;
}

export const useTools = create<ToolsState>((set) => ({
  paletteOpen: false,
  seed: '',
  openPalette: (seed = '') => set({ paletteOpen: true, seed, menu: null }),
  closePalette: () => set({ paletteOpen: false }),
  menu: null,
  openMenu: (target, clientX, clientY, from = null, stage = false) => set({ menu: { target, clientX, clientY, from, stage }, paletteOpen: false }),
  closeMenu: () => set({ menu: null }),
  spot: null,
  setSpot: (spot) => set({ spot }),
  want: null,
  setWant: (moduleId, param) => set({ want: { moduleId, param, n: Date.now() } }),
}));

/** "⌘K" on Apple devices, "Ctrl K" elsewhere. */
export function searchKeys(): string {
  try { return /Mac|iPhone|iPad/i.test(navigator.platform || navigator.userAgent) ? '⌘K' : 'Ctrl K'; } catch { return 'Ctrl K'; }
}
