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
  // phones: the model strip may be slim while the options are scrolled. Open it FIRST and frame once it has grown
  // (round 12): framed inside the slim strip, the part came out small and far away once the strip opened
  if (typeof window !== 'undefined' && window.matchMedia(PHONE_QUERY).matches && useUi.getState().stageCollapsed && !opened) {
    useUi.getState().expandStage();
    opened = true;
    pending = t;
    window.clearTimeout(timer);
    timer = window.setTimeout(send, STRIP_MS);
    return;
  }
  opened = false;
  lastKey = keyOf(t);
  useStageFocus.getState().setTarget(t);
}
/** how long the phone's model strip takes to open (css/20-mobile.css: 280 ms), and a frame for the stage to measure it */
const STRIP_MS = 320;
let opened = false;

/**
 * Ask the camera to frame a target (or the whole unit with `null`).
 * `again: false` skips the call when the same target was the last one sent and the person has not moved the camera.
 */
export function focusStage(target: FocusTarget | null, opts: { delay?: number; again?: boolean } = {}): void {
  if (typeof window === 'undefined') return;
  if (opts.again === false && lastView === '' && keyOf(target) === lastKey && !useStageFocus.getState().userMoved) return;
  window.clearTimeout(viewTimer);
  lastView = '';
  pending = target;
  window.clearTimeout(timer);
  timer = window.setTimeout(send, opts.delay ?? 140);
}

/* ---- whole-unit views for the Body, Finish and Engraving chapters (round 8) ---- */

/**
 * A view of the whole unit that shows what a control changes:
 *  'side'       level with the table from the DJ's left: thickness, tilt, a raised rear (the back is on the left of the picture)
 *  'front-low'  low from the front: feet, legs and the ends
 *  'top'        from above: size, corners and panels
 *  'drift'      a slow turn round the unit: materials and colours
 *  'front' 'rear' 'left' 'right'   straight at one wall (engraving surfaces)
 */
export type StageView = 'side' | 'front-low' | 'top' | 'drift' | 'front' | 'rear' | 'left' | 'right';

let viewTimer = 0;
let lastView = '';
const D2R = Math.PI / 180;
/** azimuth and polar angle (degrees) of the views the stage's focus contract has no face for */
const ANGLES: Partial<Record<StageView, [number, number]>> = { side: [-82, 83], left: [-90, 78], right: [90, 78] };

/** Ask for one of the whole-unit views. `again: false` skips it when that view is already up and untouched. */
export function viewStage(view: StageView, opts: { again?: boolean } = {}): void {
  if (typeof window === 'undefined') return;
  if (opts.again === false && lastView === view && !useStageFocus.getState().userMoved) return;
  const { width: W, depth: D, height: H } = useBuilder.getState().build.chassis;
  const angles = ANGLES[view];
  if (!angles) {
    if (view === 'top') focusStage({ rect: { x: 0, y: 0, w: W, h: D }, face: 'top', pad: 24 });
    else if (view === 'drift') focusStage({ rect: { x: 0, y: 0, w: W, h: D }, face: 'top', orbit: true, pad: 40 });
    else if (view === 'front-low' || view === 'front') focusStage({ rect: { x: 0, y: 0, w: W, h: H }, face: 'front', pad: view === 'front' ? 24 : 60 });
    else focusStage({ rect: { x: 0, y: 0, w: W, h: H }, face: 'rear', pad: 24 });
    lastView = view;
    return;
  }
  // the stage has no side face to fly to: frame the whole unit first (that also ends a drift), then turn to the side
  const home = keyOf(null) === lastKey && pending === undefined && !useStageFocus.getState().target;
  if (!home) focusStage(null);
  lastView = view;
  window.clearTimeout(viewTimer);
  viewTimer = window.setTimeout(() => {
    void import('../../three/shared').then(({ stageHandles }) => {
      if (lastView !== view || useBuilder.getState().dragging) return;
      const c = stageHandles.controls;
      if (!c) return;
      const still = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
      // the shortest way round from where the camera is now
      let az = angles[0] * D2R;
      const cur = c.azimuthAngle;
      while (az - cur > Math.PI) az -= Math.PI * 2;
      while (az - cur < -Math.PI) az += Math.PI * 2;
      void c.rotateTo(az, angles[1] * D2R, !still);
      stageHandles.invalidate(90);
      if (window.matchMedia(PHONE_QUERY).matches && useUi.getState().stageCollapsed) useUi.getState().expandStage();
    }).catch(() => { /* the 3D view is not there: nothing to turn */ });
  }, home ? 120 : 980);
}

/** Drop a request that has not been sent yet (a hover that ended before its 400 ms). */
export function cancelFocus(): void {
  window.clearTimeout(timer);
  window.clearTimeout(viewTimer);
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
