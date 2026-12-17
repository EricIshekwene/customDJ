import { create } from 'zustand';

/**
 * Which engraving the user is working on right now (its card is open in the Engrave step).
 * The Engrave step sets it; the 3D stage reads it to outline that engraving, fly the camera to it
 * and make it the thing a drag on the model moves.
 */
export const useEngraveFocus = create<{ id: string | null; set(id: string | null): void }>((set) => ({
  id: null,
  set: (id) => set({ id }),
}));
