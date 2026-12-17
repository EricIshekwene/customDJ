import { memo } from 'react';
import type { ReactElement } from 'react';
import { fillParams } from '../core/resolve';
import type { ModuleDef, Params, Primitive } from '../core/types';

/** One flat shape of a part picture, in the part's own millimetres. `tone`: plate grey, control grey, dark, or the one accent. */
export type PictureTone = 'soft' | 'mid' | 'dark' | 'accent';
export type PictureShape =
  | { t: 'circle'; cx: number; cy: number; r: number; tone: PictureTone }
  | { t: 'rect'; x: number; y: number; w: number; h: number; rx: number; tone: PictureTone };

const quarter = (rot?: number): boolean => Math.abs((((rot ?? 0) % 180) + 180) % 180 - 90) < 1;
const box = (cx: number, cy: number, w: number, h: number, rx: number, tone: PictureTone, rot?: number): PictureShape => {
  const [bw, bh] = quarter(rot) ? [h, w] : [w, h];
  return { t: 'rect', x: cx - bw / 2, y: cy - bh / 2, w: bw, h: bh, rx: Math.min(rx, bw / 2, bh / 2), tone };
};

/**
 * A part's primitives as a flat top view: circles for jogs, knobs and round buttons, rounded rects for pads,
 * buttons, screens and fader slots. Pure: same primitives in, same shapes out. One shape carries the accent.
 */
export function partShapes(primitives: readonly Primitive[]): PictureShape[] {
  const out: PictureShape[] = [];
  // the one accent goes on the most telling control: a jog's centre, else a pad, a button, a fader cap, a knob's marker
  const order: Array<Primitive['kind']> = ['jog', 'pad', 'button', 'fader', 'knob', 'encoder', 'xypad', 'screen', 'meter', 'touchstrip', 'switch'];
  const accentKind = order.find((k) => primitives.some((p) => p.kind === k));
  const many = primitives.filter((p) => p.kind === accentKind).length > 1;
  let accentLeft = 1;
  const wantsAccent = (kind: Primitive['kind']): boolean => {
    if (kind !== accentKind || accentLeft === 0) return false;
    accentLeft -= 1;
    return true;
  };
  for (const p of primitives) {
    switch (p.kind) {
      case 'jog': {
        const r = p.diameter / 2;
        out.push({ t: 'circle', cx: p.x, cy: p.y, r, tone: 'dark' });
        out.push({ t: 'circle', cx: p.x, cy: p.y, r: r * 0.8, tone: 'mid' });
        out.push({ t: 'circle', cx: p.x, cy: p.y, r: Math.max(r * 0.22, 3), tone: wantsAccent('jog') ? 'accent' : 'soft' });
        break;
      }
      case 'knob': case 'encoder': {
        const r = p.diameter / 2;
        out.push({ t: 'circle', cx: p.x, cy: p.y, r, tone: 'dark' });
        // the pointer mark near the top edge
        out.push({ t: 'circle', cx: p.x, cy: p.y - r * 0.5, r: r * 0.24, tone: wantsAccent(p.kind) ? 'accent' : 'soft' });
        break;
      }
      case 'button': {
        const accent = wantsAccent('button');
        const whole = accent && many;
        if (p.shape === 'round') out.push({ t: 'circle', cx: p.x, cy: p.y, r: Math.min(p.w, p.h) / 2, tone: whole ? 'accent' : 'dark' });
        else out.push(box(p.x, p.y, p.w, p.h, p.shape === 'pill' ? Math.min(p.w, p.h) / 2 : 2, whole ? 'accent' : 'dark', p.rot));
        // a lone button keeps its grey cap and shows a small light instead
        if (accent && !many) out.push({ t: 'circle', cx: p.x, cy: p.y, r: Math.min(p.w, p.h) * 0.16, tone: 'accent' });
        break;
      }
      case 'pad': {
        const accent = wantsAccent('pad');
        out.push(box(p.x, p.y, p.size, p.size, p.size * 0.14, accent && many ? 'accent' : 'dark'));
        if (accent && !many) out.push(box(p.x, p.y - p.size * 0.3, p.size * 0.5, p.size * 0.12, p.size * 0.06, 'accent'));
        break;
      }
      case 'fader': {
        const vertical = (p.orientation === 'vertical') !== quarter(p.rot);
        const slot = 4;
        const cap = { long: Math.max(10, p.travel * 0.2), wide: 14 };
        out.push(box(p.x, p.y, vertical ? slot : p.travel, vertical ? p.travel : slot, 2, 'mid'));
        out.push(box(p.x, p.y, vertical ? cap.wide : cap.long, vertical ? cap.long : cap.wide, 2, wantsAccent('fader') ? 'accent' : 'dark'));
        break;
      }
      case 'screen':
        out.push(box(p.x, p.y, p.w, p.h, 3, 'dark', p.rot));
        out.push(box(p.x, p.y, Math.max(1, p.w - 2 * Math.max(2, p.bezel)), Math.max(1, p.h - 2 * Math.max(2, p.bezel)), 2, 'mid', p.rot));
        // one bright line, like a waveform
        if (wantsAccent('screen')) out.push(box(p.x, p.y, p.w * 0.6, Math.max(2, p.h * 0.08), 1, 'accent', p.rot));
        break;
      case 'meter': {
        const vertical = (p.orientation === 'vertical') !== quarter(p.rot);
        const [w, h] = vertical === (p.h >= p.w) ? [p.w, p.h] : [p.h, p.w];
        out.push(box(p.x, p.y, w, h, 1.5, 'dark'));
        // the lit end of the ladder
        if (wantsAccent('meter')) out.push(vertical ? box(p.x, p.y + h * 0.3, w * 0.6, h * 0.3, 1, 'accent') : box(p.x - w * 0.3, p.y, w * 0.3, h * 0.6, 1, 'accent'));
        break;
      }
      case 'touchstrip': {
        const vertical = (p.orientation === 'vertical') !== quarter(p.rot);
        out.push(box(p.x, p.y, vertical ? p.w : p.length, vertical ? p.length : p.w, Math.min(p.w, p.length) / 2, 'dark'));
        if (wantsAccent('touchstrip')) out.push({ t: 'circle', cx: p.x, cy: p.y, r: Math.min(p.w, p.length) * 0.3, tone: 'accent' });
        break;
      }
      case 'switch':
        out.push(box(p.x, p.y, p.w, p.h, 2, 'dark', p.rot));
        if (wantsAccent('switch')) out.push({ t: 'circle', cx: p.x, cy: p.y, r: Math.min(p.w, p.h) * 0.22, tone: 'accent' });
        break;
      case 'xypad':
        out.push(box(p.x, p.y, p.w, p.h, 4, 'dark', p.rot));
        out.push({ t: 'circle', cx: p.x, cy: p.y, r: Math.max(3, Math.min(p.w, p.h) * 0.08), tone: wantsAccent('xypad') ? 'accent' : 'soft' });
        break;
      case 'tonearm': {
        const base = Math.max(8, p.baseDiameter / 2);
        // parked arm: a thin tube from the pivot away from the player, with a headshell at its end
        out.push(box(p.x, p.y - p.length / 2, 5, p.length, 2.5, 'mid'));
        out.push(box(p.x, p.y - p.length, 12, 18, 2, 'dark'));
        out.push({ t: 'circle', cx: p.x, cy: p.y, r: base, tone: 'dark' });
        break;
      }
      default:
        break; // labels and anything new: no text and nothing guessed
    }
  }
  return out;
}

const FILL: Record<PictureTone, string> = { soft: '#f5f5f7', mid: '#aeaeb2', dark: '#48484a', accent: 'var(--accent, #0071e3)' };

const cache = new Map<string, ReactElement | null>();

function draw(def: ModuleDef, params: Params | undefined, size: number): ReactElement | null {
  const layout = def.layout(fillParams(def, params ?? {}), { base: 'controller', deck: 1, channel: 1, mirrored: false });
  const shapes = partShapes(layout.primitives);
  if (shapes.length === 0 || !(layout.w > 0) || !(layout.d > 0)) return null;
  // nothing thinner than about one screen pixel: small buttons and slots stay visible at card size
  const min = Math.max(layout.w, layout.d) / size * 2.4;
  return (
    <svg className="part-picture" width={size} height={size} viewBox={`0 0 ${layout.w} ${layout.d}`} preserveAspectRatio="xMidYMid meet" aria-hidden="true" focusable="false">
      <rect x={0} y={0} width={layout.w} height={layout.d} rx={Math.min(layout.w, layout.d) * 0.06} fill="#e3e3e8" />
      {shapes.map((s, i) => s.t === 'circle'
        ? <circle key={i} cx={s.cx} cy={s.cy} r={Math.max(s.r, min / 2)} fill={FILL[s.tone]} />
        : (
          <rect
            key={i} x={s.x - Math.max(0, min - s.w) / 2} y={s.y - Math.max(0, min - s.h) / 2}
            width={Math.max(s.w, min)} height={Math.max(s.h, min)} rx={s.rx} fill={FILL[s.tone]}
          />
        ))}
    </svg>
  );
}

/** The picture of a part for its catalog card. Drawn once per part type and options, then reused. */
export function partPicture(def: ModuleDef, params?: Params, size = 64): ReactElement | null {
  const key = `${def.type}|${size}|${params ? JSON.stringify(Object.keys(params).sort().map((k) => [k, params[k]])) : ''}`;
  if (!cache.has(key)) {
    let el: ReactElement | null = null;
    try { el = draw(def, params, size); } catch { el = null; }
    cache.set(key, el);
  }
  return cache.get(key) ?? null;
}

export const PartPicture = memo(function PartPicture({ def, params, size }: { def: ModuleDef; params?: Params; size?: number }) {
  return partPicture(def, params, size);
});
