/**
 * Guided size choices that make room for themselves (user test R7-1).
 *
 * A bigger platter, a longer fader or bigger pads picked in a chapter must never leave parts on top of each other or
 * off the edge. Before the tap, each size tile shows what it costs and whether the body grows (CORE's
 * `previewParamChange`, core/room.ts); the tap goes through the store's `setParamMakingRoom` (nudges the
 * neighbours, re-tidies or grows the body, one undo step) and a toast says what happened.
 */
import { previewParamChange } from '../../core/room';
import type { ParamPreview } from '../../core/room';
import { useBuilder } from '../../core/store';
import type { Build, ParamValue } from '../../core/types';
import { growText } from '../../core/place';
import { deltaText, estimateOf, showUndoToast } from '../Toast';

/** Option keys that change how much room a part takes: only these get the make-room treatment and a cost line. */
export const SIZE_KEYS: ReadonlySet<string> = new Set(['size', 'padSize', 'grid', 'travel', 'length', 'diameter', 'padMm', 'width', 'count', 'rows', 'cols', 'padShape', 'displaySize']);

export type SizePreview = ParamPreview;

/** What a size option would do, before the tap (remembered per build object by CORE). */
export function previewSize(b: Build, ids: string[], key: string, value: ParamValue): SizePreview {
  return previewParamChange(b, ids, key, value);
}

/** Applies a size choice to every part in `ids` as one undo step, making room when it needs it, and says so. */
export function applySize(ids: string[], key: string, value: ParamValue): void {
  const before = useBuilder.getState().build;
  const res = useBuilder.getState().setParamMakingRoom(ids, key, value);
  if (res.how === 'refused') { if (res.message) showUndoToast(res.message, true); return; }
  if (res.how === 'none' || res.how === 'same') return;
  // the same words and the same number as the tile showed before the tap: how far the whole estimate moved
  const after = useBuilder.getState().build;
  const grew = growText(before.chassis, after.chassis);
  const price = deltaText(estimateOf(after) - estimateOf(before));
  showUndoToast(`${grew ? `Body grew ${grew}` : 'The parts around it moved'} to make room${price ? ` · ${price} est.` : ''}`);
}

/** "Mini 60 mm" -> 60, "12 inch (332 mm)" -> 332, "Medium 26 mm" -> 26; null when an option names no size. */
export function mmOf(label: string): number | null {
  const m = /(\d+(?:\.\d+)?)\s*mm\b/.exec(label);
  return m ? Number(m[1]) : null;
}
