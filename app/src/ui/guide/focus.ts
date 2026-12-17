/**
 * The guide's one door to the 3D camera (three/focus.ts, round 7 contract).
 *
 *   focusStage({ moduleIds, orbit: true })   fly to these parts, then drift slowly around them
 *   focusStage({ face: 'rear' })             look at the back wall
 *   focusStage(null)                         back to the whole unit
 *
 * It adds the manners the stage API leaves to its callers:
 *  - rapid changes are debounced (the last request within 140 ms wins);
 *  - the camera is never moved while the person is dragging on the model: the request waits for the drag to end;
 *  - on a phone the model strip is opened again, so the move is seen.
 */
import { useBuilder } from '../../core/store';
import { useStageFocus } from '../../three/focus';
import type { FocusTarget } from '../../three/focus';
import { PHONE_QUERY, useUi } from '../uiState';

export type { FocusTarget };

let timer = 0;
let pending: FocusTarget | null | undefined;
let waitDrag: (() => void) | null = null;
let lastKey = 'null'; // the stage starts on the whole unit

const keyOf = (t: FocusTarget | null): string => (t ? JSON.stringify([t.moduleIds ?? [], t.rect ?? null, t.face ?? '', !!t.orbit, t.pad ?? null]) : 'null');

function send(): void {
  const t = pending;
  pending = undefined;
  if (t === undefined) return;
  if (useBuilder.getState().dragging) {
    // wait for the drag to end, then fly
    pending = t;
    if (!waitDrag) {
      waitDrag = useBuilder.subscribe((s) => {
        if (s.dragging) return;
        waitDrag?.(); waitDrag = null;
        window.setTimeout(send, 120);
      });
    }
    return;
  }
  lastKey = keyOf(t);
  useStageFocus.getState().setTarget(t);
  // phones: the model strip may be slim while the options are scrolled; open it so the move is seen
  if (typeof window !== 'undefined' && window.matchMedia(PHONE_QUERY).matches && useUi.getState().stageCollapsed) useUi.getState().expandStage();
}

/**
 * Ask the camera to frame a target (or the whole unit with `null`).
 * `again: false` skips the call when the same target was the last one sent and the person has not moved the camera.
 */
export function focusStage(target: FocusTarget | null, opts: { delay?: number; again?: boolean } = {}): void {
  if (typeof window === 'undefined') return;
  if (opts.again === false && keyOf(target) === lastKey && !useStageFocus.getState().userMoved) return;
  pending = target;
  window.clearTimeout(timer);
  timer = window.setTimeout(send, opts.delay ?? 140);
}

/** Drop a request that has not been sent yet (a hover that ended before its 400 ms). */
export function cancelFocus(): void {
  window.clearTimeout(timer);
  pending = undefined;
}

/** True while a guided target is set (so Escape has something to undo). */
export function hasFocus(): boolean {
  return useStageFocus.getState().target !== null;
}

/** A soft "here it is" on the model: the existing highlight outline, shown briefly. */
let glow = 0;
export function glowParts(ids: string[], ms = 1500): void {
  window.clearTimeout(glow);
  const s = useBuilder.getState();
  if (ids.length === 0) { if (s.highlightModuleIds.length) s.setHighlight([]); return; }
  s.setHighlight(ids);
  glow = window.setTimeout(() => {
    const now = useBuilder.getState();
    // only clear what we set: the build check may have put its own highlight there since
    if (now.highlightModuleIds.length === ids.length && now.highlightModuleIds.every((id, i) => id === ids[i])) now.setHighlight([]);
  }, ms);
}
