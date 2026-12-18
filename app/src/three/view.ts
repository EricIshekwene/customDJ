/** Round 10: the visible part of the 3D stage (pure apart from reading the DOM when no rectangles are given). */
import { stageHandles } from './shared';

/**
 * R7-4, round 10: the part of the stage canvas the person actually sees, in canvas pixels: the canvas clipped by the
 * stage (on a phone the model strip can be slimmer than the canvas), minus the floating pieces that lie over it (the
 * build title and play note along the top, the view toolbar along the bottom, any panel card that floats over a side)
 * and the faded right edge. Every framing (focus, Fit, Top, Front, Back) is centred in it through the camera's view
 * offset and sized to it. Falls back to the whole canvas when the DOM is not there or nothing sensible is left.
 */
export interface VisibleArea { x: number; y: number; w: number; h: number; W: number; H: number }
export const OVERLAYS = ['.stage-brand', '.play-pill', '.toolbar', '.tool-play', '.tool-selection', '.viewbar', '.panel-head', '.panel-main', '.panel-foot'];
export function visibleArea(canvas: { getBoundingClientRect(): DOMRect; closest?(sel: string): Element | null } | null = stageHandles.canvas, overlays: Array<{ getBoundingClientRect(): DOMRect; hidden?: boolean }> | null = null): VisibleArea {
  if (!canvas) return { x: 0, y: 0, w: 1, h: 1, W: 1, H: 1 };
  const r = canvas.getBoundingClientRect();
  const all: VisibleArea = { x: 0, y: 0, w: Math.max(1, r.width), h: Math.max(1, r.height), W: Math.max(1, r.width), H: Math.max(1, r.height) };
  if (r.width < 50 || r.height < 50) return all;
  let l = r.left, t = r.top, rt = r.right, b = r.bottom;
  const st = canvas.closest?.('.stage')?.getBoundingClientRect();
  if (st && st.width > 1 && st.height > 1) { l = Math.max(l, st.left); t = Math.max(t, st.top); rt = Math.min(rt, st.right); b = Math.min(b, st.bottom); }
  const list = overlays ?? (typeof document === 'undefined' ? [] : OVERLAYS.flatMap((sel) => [...document.querySelectorAll<HTMLElement>(sel)].map((el) => {
    const cs = getComputedStyle(el);
    return { getBoundingClientRect: () => el.getBoundingClientRect(), hidden: cs.visibility === 'hidden' || cs.display === 'none' || Number(cs.opacity) < 0.05 };
  })));
  for (const o of list) {
    if (o.hidden) continue;
    const q = o.getBoundingClientRect();
    if (q.width < 1 || q.height < 1 || q.right <= l + 4 || q.left >= rt - 4 || q.bottom <= t + 4 || q.top >= b - 4) continue; // not over what is left
    const H = b - t, W = rt - l;
    if (q.top <= t + 64 && q.bottom < t + H * 0.5) t = Math.max(t, q.bottom + 8); // along the top (title, play note)
    else if (q.bottom >= b - 64 && q.top > t + H * 0.5) b = Math.min(b, q.top - 8); // along the bottom (view toolbar)
    else if (q.left > l + W * 0.4) rt = Math.min(rt, q.left - 8); // a card floating on the right
    else if (q.right < l + W * 0.6) l = Math.max(l, q.right + 8);
  }
  // the stage's right edge fades into the backdrop beside the panel (27-float.css): keep clear of the fade
  if (r.width >= 400 && rt >= r.right - 1) rt -= 20;
  if (rt - l < r.width * 0.35 || b - t < r.height * 0.3) return all;
  return { x: l - r.left, y: t - r.top, w: rt - l, h: b - t, W: r.width, H: r.height };
}
