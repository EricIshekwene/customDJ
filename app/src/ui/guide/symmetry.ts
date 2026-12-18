/**
 * "Mirrored" or "Same both sides" for the Decks chapter (user test R7-3): what the board really is, from where the
 * parts sit (CORE's `deckSymmetry`, core/room.ts), and a change that really moves the parts (the store's
 * `setDeckSymmetry`: the right-hand decks are reflected about their own centre line, or copied, as one undo step).
 */
import { deckSymmetry } from '../../core/room';
import type { DeckSymmetry } from '../../core/room';
import { useBuilder } from '../../core/store';
import type { Build } from '../../core/types';

export type { DeckSymmetry };

/** What the board is now. */
export function deckSymmetryOf(build: Build): DeckSymmetry {
  try { return deckSymmetry(build); } catch { return 'custom'; }
}

/** Lays the board out as `mode`, as one undo step. Returns the sentence for the toast, and whether it moved anything. */
export function applyDeckSymmetry(mode: 'mirrored' | 'same'): { ok: boolean; message: string } {
  const s = useBuilder.getState();
  const before = s.build;
  const ok = s.setDeckSymmetry(mode);
  const message = useBuilder.getState().lastLayout?.message ?? '';
  return { ok: ok && useBuilder.getState().build !== before, message };
}
