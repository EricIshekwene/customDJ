/**
 * Guided choices that make room for themselves (user test R7-1, round 11).
 *
 * A bigger platter, a longer fader, bigger pads, and since round 11 ANY option that changes how much room a part
 * takes (play and cue side by side, a tempo fader turned sideways, 8 pad modes, a 4-band EQ, an effects touch pad)
 * must never leave parts on top of each other or off the edge. Before the tap, such a tile shows what it costs and
 * whether the body grows (CORE's `previewParamChange`, core/room.ts), and every tile names the problems it would
 * add (`newIssues`, "No cue button"); every tap goes through the store's `setParamMakingRoom` (nudges the
 * neighbours, re-tidies or grows the body, one undo step) and a toast says what happened.
 */
import { choiceResizes, previewParamChange } from '../../core/room';
import type { ParamPreview } from '../../core/room';
import { useBuilder } from '../../core/store';
import type { Build, ParamValue } from '../../core/types';
import { estimateDelta, growText } from '../../core/place';
import { deltaText, showUndoToast } from '../Toast';

/** Option keys that are sizes: drawn to scale on their tiles. Any other option that changes a part's footprint is
 *  found by `choiceResizes` and gets the same make-room treatment and cost line. */
export const SIZE_KEYS: ReadonlySet<string> = new Set(['size', 'padSize', 'grid', 'travel', 'length', 'diameter', 'padMm', 'width', 'count', 'rows', 'cols', 'padShape', 'displaySize']);

export type SizePreview = ParamPreview;

/** What a size option would do, before the tap (remembered per build object by CORE). */
export function previewSize(b: Build, ids: string[], key: string, value: ParamValue): SizePreview {
  return previewParamChange(b, ids, key, value);
}

/** What a tile's option would do, before the tap: cost, body growth, "No room" and the problems it adds. */
export function previewChoice(b: Build, ids: string[], key: string, value: ParamValue): SizePreview {
  return previewParamChange(b, ids, key, value);
}

/** true when the option changes the room its parts take (cheap): its tile says what it costs instead of trying it on the model */
export function resizesOn(b: Build, ids: string[], key: string, value: ParamValue): boolean {
  try { return choiceResizes(b, ids, key, value); } catch { return false; }
}

/**
 * The path every choice tile tap takes (round 11): one undo step for every part in `ids`, making room when the
 * choice needs it; refused (nothing changes, a toast says why) when there is no room even in the largest body.
 */
export function applyChoice(ids: string[], key: string, value: ParamValue): void {
  applySize(ids, key, value);
}

/** Applies a choice to every part in `ids` as one undo step, making room when it needs it, and says so. */
export function applySize(ids: string[], key: string, value: ParamValue): void {
  const before = useBuilder.getState().build;
  const res = useBuilder.getState().setParamMakingRoom(ids, key, value);
  if (res.how === 'refused') { if (res.message) showUndoToast(res.message, true); return; }
  if (res.how === 'none' || res.how === 'same') return;
  // the same words and the same number as the tile showed before the tap: how far the whole estimate moved
  const after = useBuilder.getState().build;
  const grew = growText(before.chassis, after.chassis);
  const price = deltaText(estimateDelta(before, after));
  showUndoToast(`${grew ? `Body grew ${grew}` : 'The parts around it moved'} to make room${price ? ` · ${price} est.` : ''}`);
}

/** "Mini 60 mm" -> 60, "12 inch (332 mm)" -> 332, "Medium 26 mm" -> 26; null when an option names no size. */
export function mmOf(label: string): number | null {
  const m = /(\d+(?:\.\d+)?)\s*mm\b/.exec(label);
  return m ? Number(m[1]) : null;
}

