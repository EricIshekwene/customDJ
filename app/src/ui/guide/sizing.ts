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
import { bodyPinned } from '../../core/links/pins';
import { deltaText, showUndoToast } from '../Toast';
import { useUi } from '../uiState';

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

/**
 * R7-19 (round 15): why the tap on a tile would be refused by the settle pass, though the room was there (CORE15's
 * `previewParamChange` returns `refused`: "The body is too low for the motor under the platter"), or ''. Such a tile
 * is marked with the reason and does nothing, as a "No room on this body" tile does.
 */
export function refusedOf(p: SizePreview | undefined): string {
  const r = (p as { refused?: unknown } | undefined)?.refused;
  return typeof r === 'string' ? r.trim() : '';
}

/**
 * UI14 (round 14): the growth a choice needs on a body the person set themselves (a pinned size, PINS14's
 * `previewParamChange`: `bodyPinned`, `growText`): "52 mm wider", or '' when the body is not pinned or the choice fits
 * it. The tile then reads "Body grows 52 mm wider" and the tap is the yes (`applyChoice(..., { grow: true })`).
 */
export function pinnedGrowth(b: Build, p: SizePreview | undefined): string {
  if (!p || !p.fits || refusedOf(p)) return '';
  let pinned = typeof p.bodyPinned === 'boolean' ? p.bodyPinned : false;
  if (typeof p.bodyPinned !== 'boolean') { try { pinned = bodyPinned(b); } catch { pinned = false; } }
  if (!pinned) return '';
  return (p.growText || p.grows || '').trim();
}

/**
 * UI14: of a row of size options on a pinned body, the one to offer instead of the ones that would grow it: the
 * largest option before the first that grows, when it fits as it is. Its tile reads "Fits this body". -1 = none.
 */
export function fitsThisBodyIndex(b: Build, previews: Array<SizePreview | undefined>, chosen: number): number {
  const first = previews.findIndex((p) => !!pinnedGrowth(b, p));
  if (first <= 0) return -1;
  for (let i = first - 1; i >= 0; i--) {
    if (i === chosen) return -1;
    const p = previews[i];
    if (p && p.fits && !refusedOf(p) && !pinnedGrowth(b, p) && (p.fitsBody ?? !p.grows)) return i;
  }
  return -1;
}

/** true when the option changes the room its parts take (cheap): its tile says what it costs instead of trying it on the model */
export function resizesOn(b: Build, ids: string[], key: string, value: ParamValue): boolean {
  try { return choiceResizes(b, ids, key, value); } catch { return false; }
}

/**
 * The path every choice tile tap takes (round 11): one undo step for every part in `ids`, making room when the
 * choice needs it; refused (nothing changes, a toast says why) when there is no room even in the largest body.
 */
export function applyChoice(ids: string[], key: string, value: ParamValue, opts?: { grow?: boolean }): void {
  applySize(ids, key, value, opts);
}

/**
 * Applies a choice to every part in `ids` as one undo step, making room when it needs it, and says so.
 * R7-6 (round 15): when the store refused it (`how: 'refused'`, or nothing changed at all) nothing is said about
 * making room: the toast keeps the store's own reason (`lastLayout.message`), without Undo, since there is nothing to
 * take back. Returns what the store did.
 */
export function applySize(ids: string[], key: string, value: ParamValue, opts?: { grow?: boolean }): string {
  const before = useBuilder.getState().build;
  // UI14: only a tap on a "Body grows N mm" tile is the yes that lets a pinned body grow (PINS14's `grow`); any other
  // tap on a pinned body fits inside it or is refused with the smaller version that fits ("8 inch fits this body")
  const res = useBuilder.getState().setParamMakingRoom(ids, key, value, false, { grow: !!opts?.grow });
  const after = useBuilder.getState().build;
  if (res.how === 'refused' || (after === before && res.how !== 'none' && res.how !== 'same')) {
    const layout = useBuilder.getState().lastLayout as { message?: unknown; refused?: unknown } | null;
    const said = typeof layout?.message === 'string' && layout.message.trim() ? layout.message.trim() : (res.message ?? '').trim();
    // the settle pass may already have said it (Toast's watchSettle); say it once, never with Undo
    if (said && useUi.getState().toast?.text !== said) useUi.getState().showToast(said);
    return 'refused';
  }
  if (res.how === 'none' || res.how === 'same') return res.how;
  // the same words and the same number as the tile showed before the tap: how far the whole estimate moved
  const grew = growText(before.chassis, after.chassis);
  const price = deltaText(estimateDelta(before, after));
  showUndoToast(`${grew ? `Body grew ${grew}` : 'The parts around it moved'} to make room${price ? ` · ${price} est.` : ''}`);
  return res.how;
}

/** "Mini 60 mm" -> 60, "12 inch (332 mm)" -> 332, "Medium 26 mm" -> 26; null when an option names no size. */
export function mmOf(label: string): number | null {
  const m = /(\d+(?:\.\d+)?)\s*mm\b/.exec(label);
  return m ? Number(m[1]) : null;
}

