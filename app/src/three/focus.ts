/**
 * Camera focus for guided editing (round 7 contract).
 *
 *   useStageFocus.getState().setTarget({ moduleIds: ['pads-1'], orbit: true })   // fly to the pads, then drift around them
 *   useStageFocus.getState().setTarget({ rect: { x: 300, y: 250, w: 216, h: 150 } }) // a faceplate area in mm
 *   useStageFocus.getState().setTarget({ face: 'front' })                          // look at the whole front wall
 *   useStageFocus.getState().setTarget(null)                                       // back to the whole unit
 *
 * The stage (CameraRig in Stage.tsx) flies there in about 700 ms (eased, no overshoot; a jump when the person
 * prefers reduced motion), keeps the unit upright, and when `orbit` is true drifts slowly around the target until
 * the person touches the model. Any manual camera move stops the drift and sets `userMoved`.
 * Every setTarget call re-frames, also with an equal target (pass a fresh object to re-fly after the person moved).
 *
 * Round 13: a body resize keeps the guided target. The stage flies on to the same parts (or the same whole face, see
 * `whole`) at the new size instead of re-framing the whole unit; with no target (or after the person moved the
 * camera) it re-frames the whole unit from the camera's current angle. Callers need no re-focus after a resize.
 *
 * Round 15 (D-1): a view of deck parts frames their partners on every other deck too (see `partners`), inside the
 * stage area left of the panel, with both ends of the unit in the picture. A body that GREW under a part close-up is
 * shown whole for about 1.5 s (flight plus GROWN_HOLD_MS), then the camera goes back to the parts.
 */
import { create } from 'zustand';

export interface FocusTarget {
  /** placed-module ids; the camera frames the box around all of them (ids that do not exist are ignored) */
  moduleIds?: string[];
  /** a rectangle in mm on `face` (top: from the faceplate's top-left; front / rear: x from the DJ's left, y down from the wall's top edge) */
  rect?: { x: number; y: number; w: number; h: number };
  /** which side to look at (default: the face the modules sit on, otherwise 'top') */
  face?: 'top' | 'front' | 'rear';
  /** drift slowly around the target after arriving */
  orbit?: boolean;
  /** margin around the target in mm (default 45) */
  pad?: number;
  /** round 13: frame the whole face (`face`, default top), whatever size the body has now or later. A `rect` that
   *  covers the whole face is read the same way, so a body resize keeps framing the whole face */
  whole?: boolean;
  /** round 15 (D-1): also frame the same kind of part on every other deck (its deck partners), since a choice applies
   *  to all decks. Default: on for guided views with room around them (pad 30 mm or more, or none given), off for the
   *  inspector's tight close-ups. Pass false to look at exactly the parts named */
  partners?: boolean;
}

export interface StageFocusState {
  target: FocusTarget | null;
  /** the person moved the camera by hand since the last setTarget */
  userMoved: boolean;
  /** counts setTarget calls, so an equal target flies again */
  nonce: number;
  setTarget(t: FocusTarget | null): void;
  /** called by the stage when the person moves the camera */
  markUserMoved(): void;
}

export const useStageFocus = create<StageFocusState>((set, get) => ({
  target: null,
  userMoved: false,
  nonce: 0,
  setTarget: (t) => set({ target: t ? { ...t } : null, userMoved: false, nonce: get().nonce + 1 }),
  markUserMoved: () => { if (!get().userMoved) set({ userMoved: true }); },
}));

/** the body sizes a focus target is measured against (mm) */
export interface FocusBody { width: number; depth: number; height: number }

/** the size of a face of the body in its own mm (top: width x depth; front and rear walls: width x height) */
export function faceSize(body: FocusBody, face: FocusTarget['face'] = 'top'): { w: number; h: number } {
  return { w: body.width, h: face === 'front' || face === 'rear' ? body.height : body.depth };
}

/**
 * Round 13: the target to keep framing after the body changed size from `before` to `after`. Part ids follow their
 * parts by themselves; a whole-face target (`whole`, or a `rect` that covered the whole face of the old body, as the
 * guide's "top" and "front" views send) grows or shrinks with the body; any other rect stays where it is.
 * Returns the same object when nothing changes.
 */
export function refitTarget(t: FocusTarget, before: FocusBody, after: FocusBody): FocusTarget {
  if (!t.rect && !t.whole) return t;
  const was = faceSize(before, t.face), now = faceSize(after, t.face);
  const r = t.rect;
  const coversOld = !!r && Math.abs(r.x) < 0.5 && Math.abs(r.y) < 0.5 && Math.abs(r.w - was.w) < 0.5 && Math.abs(r.h - was.h) < 0.5;
  if (!t.whole && !coversOld) return t;
  if (r && r.x === 0 && r.y === 0 && r.w === now.w && r.h === now.h) return t;
  return { ...t, rect: { x: 0, y: 0, w: now.w, h: now.h } };
}

/**
 * Round 13: what the stage does when the body changes size. 'focus' = fly on to the guided target (refitted), so a
 * Body or part choice that resizes the unit keeps the camera on what is being edited; 'whole' = re-frame the whole
 * unit from the angle the camera has now (a side or top view stays a side or top view).
 */
export function resizeFraming(s: Pick<StageFocusState, 'target' | 'userMoved'>): 'focus' | 'whole' {
  return s.target && !s.userMoved ? 'focus' : 'whole';
}

/** the little of a placed part the framing reads */
export interface FocusPart { placed: { id: string; type?: string; deck?: number }; def: { scope?: string; type?: string }; face?: string }

/**
 * Round 15 (D-1): the parts a target frames. The ids named, plus (see `partners`) every part of the same kind on the
 * other decks, on the same face, so "Choices apply to both decks" shows both decks and no deck partner is left under
 * the panel or past the edge of the stage. Ids that do not exist are dropped.
 */
export function focusParts<T extends FocusPart>(t: FocusTarget, modules: T[]): T[] {
  const named = t.moduleIds?.length ? modules.filter((m) => t.moduleIds!.includes(m.placed.id)) : [];
  const pad = Number.isFinite(t.pad) ? (t.pad as number) : 45;
  if (!named.length || !(t.partners ?? pad >= 30)) return named;
  const kind = (m: FocusPart): string => m.placed.type ?? m.def.type ?? '';
  const wall = (m: FocusPart): string => m.face ?? 'top';
  const want = new Set(named.filter((m) => m.def.scope === 'deck').map((m) => `${kind(m)}@${wall(m)}`));
  if (!want.size) return named;
  return modules.filter((m) => named.includes(m) || (m.def.scope === 'deck' && want.has(`${kind(m)}@${wall(m)}`)));
}

/** a body size in mm, as the stage reads it for a resize */
export type BodySize = FocusBody;
/**
 * Round 15 (D-1): a body that just grew while the camera was close on a part is shown whole for a moment (the change
 * the toast announces is then seen), and the camera goes back to the part. A shrink, or a change under 2 mm, is not.
 */
export function grewBody(before: BodySize, after: BodySize): boolean {
  return after.width - before.width >= 2 || after.depth - before.depth >= 2 || after.height - before.height >= 2;
}
/** how long the whole grown body stays on screen before the camera goes back to the part (ms, after the 700 ms flight) */
export const GROWN_HOLD_MS = 850;

/** true when the person asked the system for less motion */
export function reducedMotion(): boolean {
  return typeof window !== 'undefined' && typeof window.matchMedia === 'function' && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
}

if (import.meta.env?.DEV && typeof window !== 'undefined') (window as unknown as { __focus: typeof useStageFocus }).__focus = useStageFocus;
