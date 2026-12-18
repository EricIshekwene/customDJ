/**
 * Build step, Engraving chapter: surface first.
 *
 *  1. "Where do you want it?": the unit unfolded as a small diagram (top, front, back, left, right) with the large
 *     parts as chips. Pick one and the camera turns to face it; or simply tap the model, whatever is under the
 *     pointer is the surface.
 *  2. Tap to place, or use a quick position for that surface. Then type.
 *  3. Every engraving is a card that opens and closes: text, surface, position, size, font and style.
 *
 * Surfaces come from core/defaults (`surfacesOf`): keys, pads, knobs and fader caps are never offered, and a surface
 * that is too small says so. The stage draws and drags what the store holds (three/Stage.tsx).
 */
import { useEffect, useMemo, useRef, useState } from 'react';
import { ENGRAVE_STYLE_WORDS } from '../bodyWords';
import { AnimatePresence, motion } from 'framer-motion';
import { MIN_ENGRAVE_SURFACE, clampToSurface, engravingSizeLimits, surfaceId, surfaceInfo, surfaceOf, surfacesOf } from '../../core/defaults';
import type { SurfaceInfo } from '../../core/defaults';
import { engravingFootprint, useBuilder, useResolved } from '../../core/store';
import type { Build, Engraving } from '../../core/types';
import { Swatches, Switch, TextField } from '../controls/Inputs';
import { Field, Section } from '../controls/Section';
import { Slider } from '../controls/Slider';
import { Tiles } from '../controls/Tiles';
import type { TileOption } from '../controls/Tiles';
import { useEngraveFocus } from '../engraveFocus';
import { IconChevronDown, IconPlus, IconTarget, IconTrash } from '../icons';
import { capital, useTapWord } from '../pointerWords';
import { deltaText, estimateOf, removeEngravingWithToast } from '../Toast';
import { focusStage, viewStage } from './focus';
import { engravingSpots } from './Placement';
import { useGuide } from './state';
import { MoreButton } from '../menu/MoreButton';
import { Segmented } from '../controls/Tiles';
import { ArtThumb, ArtworkPicker, openArtFile } from '../controls/ArtworkPicker';
import { artAspectOf, useArtwork, useArtworkStatus } from '../../core/artwork';
import type { LoadedArt } from '../../core/artwork';
import { clearSpotOn, surfaceObstacles } from '../../core/spots';
import type { EngravingSurface } from '../../core/types';
import { artPriceLine } from '../buildCode';

const FONT_FACES: Record<Engraving['font'], string> = {
  sans: 'var(--font)',
  mono: 'ui-monospace, "SF Mono", Menlo, Consolas, monospace',
  serif: '"New York", Georgia, "Times New Roman", serif',
  script: '"Snell Roundhand", "Brush Script MT", "Segoe Script", cursive',
  stencil: '"Stencil", "Stencil Std", Impact, "Arial Narrow", sans-serif',
};

/** Font tiles show the face itself: a large "Aa" specimen above the name, both set in that font. */
const FONTS: TileOption<Engraving['font']>[] = (
  [['sans', 'Sans'], ['mono', 'Mono'], ['serif', 'Serif'], ['script', 'Script'], ['stencil', 'Stencil']] as const
).map(([value, label]) => ({
  value, label,
  preview: <span className="font-specimen" aria-hidden="true" style={{ fontFamily: FONT_FACES[value] }}>Aa</span>,
  labelStyle: { fontFamily: FONT_FACES[value] },
}));

/** The three ways the workshop can put text on a surface (the store's `style`), in plain words. */
const STYLE_NAMES = ENGRAVE_STYLE_WORDS; // one list of the style words (ui/bodyWords.ts), shared with Review
const STYLES: TileOption<Engraving['style']>[] = [
  { value: 'engraved', label: 'Etched', hint: 'Cut into the surface' },
  { value: 'printed', label: 'Painted', hint: 'Silk-screen ink' },
  { value: 'inlay', label: 'Deep cut', hint: 'Cut deep, filled with colour' },
];

/** Round 11 (D9): the same three styles said for a picture. */
const LOGO_STYLES: TileOption<Engraving['style']>[] = [
  { value: 'engraved', label: 'Etched', hint: 'Its shape cut in, one colour' },
  { value: 'printed', label: 'Painted', hint: 'Printed in full colour' },
  { value: 'inlay', label: 'Deep cut', hint: 'Cut deep, filled with one colour' },
];
const WHAT: Array<{ value: 'text' | 'logo'; label: string }> = [{ value: 'text', label: 'Text' }, { value: 'logo', label: 'Your logo' }];

/**
 * A spot on a surface clear of sockets, wall parts, controls and centre displays (core/spots `clearSpotOn`); `except`
 * = the engraving being moved, so its own old box does not push it away (R6-6). Null when nothing is clear.
 */
export function clearSpot(b: Build, s: EngravingSurface, w: number, h: number, near?: { x: number; y: number }, except?: string): { x: number; y: number } | null {
  try {
    const p = clearSpotOn(b, s, w, h, near, except ? { except } : {});
    return p && Number.isFinite(p.x) && Number.isFinite(p.y) ? { x: p.x, y: p.y } : null;
  } catch { return null; }
}

/** A logo's height on a surface: readable, inside the surface's limits, never wider than half of it. */
export function logoSize(s: { w: number; h: number }, aspect: number, top: boolean): number {
  const [lo, hi] = top ? [3, 40] : engravingSizeLimits({ w: s.w, h: s.h });
  const want = Math.min(top ? 24 : s.h * 0.6, (s.w * 0.5) / Math.max(0.05, aspect));
  return Math.round(Math.min(hi, Math.max(lo, want)) * 2) / 2;
}

/**
 * The stand-in a logo engraving carries in the build (drawn where its picture is not on this device). Never the
 * file's name: that stays on this device (R6-7). Text the person typed before turning it into a logo is kept.
 */
const LOGO_STAND_IN = 'Logo';

/** True when a surface can take text at all. */
const bigEnough = (s: { w: number; h: number }): boolean => s.w >= MIN_ENGRAVE_SURFACE.w && s.h >= MIN_ENGRAVE_SURFACE.h;
const tooSmallLine = (s: SurfaceInfo): string =>
  `${s.label} is too small to engrave: it is ${Math.round(s.w)} by ${Math.round(s.h)} mm and text needs ${MIN_ENGRAVE_SURFACE.w} by ${MIN_ENGRAVE_SURFACE.h} mm.${s.kind === 'wall' || s.kind === 'side' ? ' A taller body (Body, How slim) makes room.' : ''}`;

/** Turns the camera to face a surface. */
export function faceSurface(build: Build, s: SurfaceInfo): void {
  if (s.kind === 'part' && s.part) focusStage({ moduleIds: [s.part], pad: 30 });
  else if (s.id === 'top') viewStage('top');
  else viewStage(s.id as 'front' | 'rear' | 'left' | 'right');
  void build;
}

/** The centre of a text kept on its surface with a small margin, so the whole word stays on it where it can. */
export function keepOnSurface(s: { w: number; h: number; round?: boolean }, e: Pick<Engraving, 'x' | 'y' | 'size' | 'text' | 'letterSpacing'> & Partial<Pick<Engraving, 'font' | 'rot'>>): { x: number; y: number } {
  const box = engravingFootprint(e);
  const edge = Math.min(4, s.h / 8);
  const hw = Math.min(box.w / 2 + edge, s.w / 2), hh = Math.min(box.h / 2 + edge, s.h / 2);
  const x = Math.min(Math.max(e.x, hw), s.w - hw), y = Math.min(Math.max(e.y, hh), s.h - hh);
  const p = clampToSurface(s, x, y);
  return { x: Math.round(p.x * 2) / 2, y: Math.round(p.y * 2) / 2 };
}

interface QuickSpot {
  id: string; label: string; x: number; y: number;
  /** FIX16 (P3): why the spot is not where its name says ("Moved left to clear the sockets"); shown under the chips */
  why?: string;
}

/**
 * FIX16 (P3, user test): a quick spot that had to give way says so, in the surface's own left/right/up/down (the
 * chips' words): "Moved left to clear the sockets". '' when it sits where its name says (within 2 mm).
 */
export function spotWhy(build: Build, surface: EngravingSurface, asked: { x: number; y: number }, got: { x: number; y: number }, box: { w: number; h: number }, except?: string): string {
  const dx = got.x - asked.x, dy = got.y - asked.y;
  if (Math.abs(dx) < 2 && Math.abs(dy) < 2) return '';
  const rect = { x: asked.x - box.w / 2 - 3, y: asked.y - box.h / 2 - 3, w: box.w + 6, h: box.h + 6 };
  const hit = surfaceObstacles(build, surface, { engravings: true }).find((o) => o.engravingId !== except
    && rect.x < o.x + o.w && o.x < rect.x + rect.w && rect.y < o.y + o.h && o.y < rect.y + rect.h);
  const way = Math.abs(dx) >= Math.abs(dy) ? (dx < 0 ? 'left' : 'right') : (dy < 0 ? 'up' : 'down');
  return `Moved ${way} to clear ${hit ? hit.label : 'what is there'}`;
}
/**
 * Quick positions on a surface, in that surface's own words. Off the top panel each one is the clear spot nearest to
 * it (never on the sockets, a wall part, a control, the end caps or a jog's centre display, R10-4); a jog or platter
 * with a centre display offers above and below it instead of its middle. Two that land on the same spot show once.
 */
function quickSpots(build: Build, s: SurfaceInfo, e: Engraving, wheel: { x: number; y: number; w: number; h: number; name: string } | null): QuickSpot[] {
  if (s.id === 'top') return engravingSpots(build, e, wheel);
  const box = engravingFootprint(e);
  const at = (id: string, label: string, x: number, y: number): QuickSpot => {
    const p = keepOnSurface(s, { ...e, x, y });
    const got = clearSpot(build, s.surface, box.w, box.h, p, e.id) ?? p;
    const why = spotWhy(build, s.surface, p, got, box, e.id);
    return { id, label, ...got, ...(why ? { why } : {}) };
  };
  let list: QuickSpot[];
  if (s.round) {
    const middle = surfaceObstacles(build, s.surface, { engravings: false }).find((o) => o.kind === 'display');
    list = middle
      ? [at('u', `Above ${middle.label}`, s.w / 2, s.h * 0.2), at('l', `Below ${middle.label}`, s.w / 2, s.h * 0.8)]
      : [at('c', 'Centre', s.w / 2, s.h / 2), at('u', 'Upper half', s.w / 2, s.h * 0.27), at('l', 'Lower half', s.w / 2, s.h * 0.73)];
  } else if (s.kind === 'side') {
    // a side's own frame runs from one end of the body to the other: say which end in the DJ's words
    const [first, last] = s.id === 'left' ? ['Back end', 'Front end'] : ['Front end', 'Back end'];
    list = [at('a', first, 0, s.h / 2), at('c', 'Centre', s.w / 2, s.h / 2), at('b', last, s.w, s.h / 2)];
  } else if (s.kind === 'wall') list = [at('a', 'Left', 0, s.h / 2), at('c', 'Centre', s.w / 2, s.h / 2), at('b', 'Right', s.w, s.h / 2)];
  else list = [at('c', 'Centre', s.w / 2, s.h / 2), at('u', 'Top edge', s.w / 2, 0), at('l', 'Bottom edge', s.w / 2, s.h)];
  return list.filter((q, i) => !list.slice(0, i).some((o) => Math.abs(o.x - q.x) < 1 && Math.abs(o.y - q.y) < 1));
}

/* ------------------------------------------------------------------ */
/* the unfolded diagram                                                 */
/* ------------------------------------------------------------------ */

/**
 * The body unfolded like a box: the back wall above the top, the front wall below it, the two sides beside it.
 * Each face is a button. The numbers on a face are how many engravings it carries.
 */
/** the smallest face a finger can hit, CSS px (Apple's 44 pt) */
const TAP_PX = 44;

function SurfaceMap({ surfaces, value, counts, hover, onPick }: { surfaces: SurfaceInfo[]; value: string | null; counts: Record<string, number>; hover: string | null; onPick(s: SurfaceInfo): void }) {
  const by = (id: string): SurfaceInfo | undefined => surfaces.find((s) => s.id === id);
  const top = by('top');
  // how wide the diagram is drawn: on a narrow screen the walls and sides get thicker so each is at least 44 px
  const ref = useRef<SVGSVGElement>(null);
  const [px, setPx] = useState(0);
  useEffect(() => {
    const el = ref.current;
    if (!el || typeof ResizeObserver === 'undefined') return;
    const ro = new ResizeObserver(() => setPx(el.getBoundingClientRect().width));
    ro.observe(el);
    setPx(el.getBoundingClientRect().width);
    return () => ro.disconnect();
  }, [Boolean(top)]); // eslint-disable-line react-hooks/exhaustive-deps
  if (!top) return null;
  // to scale, with thin walls drawn at least thick enough to tap
  const VW = 320, gap = 5;
  const thick = px > 0 ? Math.max(26, Math.ceil(((TAP_PX + 2) * VW) / px)) : 26;
  const wall = thick, side = thick;
  const k = Math.min((VW - side * 2 - gap * 2 - 8) / top.w, (190 - 26 * 2 - gap * 2 - 8) / top.h);
  const w = top.w * k, h = top.h * k;
  const VH = Math.round(h + wall * 2 + gap * 2 + 8);
  const x = (VW - w) / 2, y = (VH - h) / 2;
  const cells: Array<{ s: SurfaceInfo | undefined; x: number; y: number; w: number; h: number; short: string }> = [
    { s: by('rear'), x, y: y - gap - wall, w, h: wall, short: 'Back' },
    { s: by('left'), x: x - gap - side, y, w: side, h, short: 'Left' },
    { s: top, x, y, w, h, short: 'Top' },
    { s: by('right'), x: x + w + gap, y, w: side, h, short: 'Right' },
    { s: by('front'), x, y: y + h + gap, w, h: wall, short: 'Front' },
  ];
  const parts = surfaces.filter((s) => s.kind === 'part');
  return (
    <svg ref={ref} className="surface-map" data-thick={thick} viewBox={`0 0 ${VW} ${VH}`} role="group" aria-label="The surfaces of your unit, unfolded">
      {cells.map((c) => {
        if (!c.s) return null;
        const s = c.s;
        const ok = bigEnough(s);
        const on = value === s.id;
        const n = counts[s.id] ?? 0;
        const vertical = c.w < c.h * 0.5;
        return (
          <g
            key={s.id} className="surface-face" role="button" tabIndex={0} aria-pressed={on} aria-disabled={!ok} data-surface={s.id} data-hover={hover === s.id}
            aria-label={`${s.label}, ${Math.round(s.w)} by ${Math.round(s.h)} millimetres${ok ? '' : ', too small to engrave'}${n ? `, ${n} ${n === 1 ? 'engraving' : 'engravings'}` : ''}`}
            onClick={() => onPick(s)}
            onKeyDown={(e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); onPick(s); } }}
          >
            <rect x={c.x} y={c.y} width={c.w} height={c.h} rx={s.id === 'top' ? 6 : 4} />
            <text x={c.x + c.w / 2} y={c.y + c.h / 2 + (s.id === 'top' ? -4 : 4)} textAnchor="middle" transform={vertical ? `rotate(-90 ${c.x + c.w / 2} ${c.y + c.h / 2}) translate(0 0)` : undefined} className="surface-name">{c.short}</text>
            {s.id === 'top' && <text x={c.x + c.w / 2} y={c.y + c.h / 2 + 12} textAnchor="middle" className="surface-size">{Math.round(s.w)} × {Math.round(s.h)} mm</text>}
            {n > 0 && <g className="surface-count"><circle cx={c.x + c.w - 9} cy={c.y + 9} r="7" /><text x={c.x + c.w - 9} y={c.y + 12.5} textAnchor="middle">{n}</text></g>}
          </g>
        );
      })}
      {/* the large parts, drawn where they sit on the top */}
      {parts.map((p) => {
        const on = value === p.id;
        const px = x + (p.x0 ?? 0) * k, py = y + (p.y0 ?? 0) * k, pw = p.w * k, ph = p.h * k;
        return (
          <g key={p.id} className="surface-face surface-part" role="button" tabIndex={0} aria-pressed={on} data-surface={p.id} data-hover={hover === p.id} aria-label={`${p.label}, ${Math.round(p.w)} millimetres ${p.round ? 'across' : `by ${Math.round(p.h)}`}`} onClick={(e) => { e.stopPropagation(); onPick(p); }} onKeyDown={(e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); e.stopPropagation(); onPick(p); } }}>
            {p.round ? <circle cx={px + pw / 2} cy={py + ph / 2} r={Math.max(6, pw / 2)} /> : <rect x={px} y={py} width={pw} height={ph} rx="3" />}
          </g>
        );
      })}
    </svg>
  );
}

/* ------------------------------------------------------------------ */
/* one engraving                                                        */
/* ------------------------------------------------------------------ */

function EngravingCard({ engraving, selected, surfaces }: { engraving: Engraving; selected: boolean; surfaces: SurfaceInfo[] }) {
  const a = useBuilder.getState();
  const id = engraving.id;
  const resolved = useResolved();
  const build = resolved.build;
  const set = (patch: Partial<Engraving>, transient = false): void => a.updateEngraving(id, patch, transient);
  const cardRef = useRef<HTMLLIElement>(null);
  const isEmpty = engraving.text === '';
  const tap = useTapWord();
  const sid = surfaceId(surfaceOf(engraving));
  const info = surfaceInfo(build, surfaceOf(engraving));
  const size = info ?? { w: build.chassis.width, h: build.chassis.depth };
  const [minSize, maxSize] = engravingSizeLimits(info ? { w: info.w, h: info.h } : null);
  const box = engravingFootprint(engraving);
  // the text as typed (not the room kept for a name) against the surface it is on
  const tooLong = info ? engraving.text.length > 0 && engraving.text.length * engraving.size * 0.62 > info.w : false;
  const spots = useMemo(() => {
    if (!selected || !info) return [];
    const wheel = resolved.modules.find((m) => m.face === 'top' && (m.def.type === 'platter' || m.def.type === 'jog'));
    return quickSpots(build, info, engraving, wheel ? { ...wheel.bounds, name: wheel.def.type === 'platter' ? 'platter' : 'jog wheel' } : null);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [selected, resolved, engraving, sid]);
  const moveTo = (x: number, y: number): void => {
    a.updateEngraving(id, { x, y });
    if (sid === 'top') focusStage({ rect: engravingFootprint({ ...engraving, x, y }), face: 'top', pad: 55 });
    else if (info) faceSurface(build, info);
  };
  const moveSurface = (s: SurfaceInfo): void => {
    if (s.id === sid) { faceSurface(build, s); return; }
    // the store puts it in the clear spot nearest the middle of that surface (never on sockets or a display)
    a.moveEngravingToSurface(id, s.surface);
    faceSurface(build, s);
  };
  useEffect(() => {
    if (!selected) return;
    const card = cardRef.current;
    if (isEmpty) card?.querySelector<HTMLInputElement>('.engrave-form input')?.focus({ preventScroll: true });
    const t = window.setTimeout(() => card?.scrollIntoView({ block: 'nearest', behavior: 'smooth' }), 260);
    // an engraving that is not on the top: turn the model to its surface (the stage flies to top engravings itself)
    if (info && sid !== 'top') faceSurface(build, info);
    return () => window.clearTimeout(t);
    // only when the card opens: typing the first letter must not run this again
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [selected]);
  const toggle = (): void => a.selectEngraving(selected ? null : id);
  // round 11: text or your logo
  const logo = useArtwork(engraving.art);
  const logoState = useArtworkStatus(engraving.art);
  const [what, setWhat] = useState<'text' | 'logo'>(engraving.art ? 'logo' : 'text');
  useEffect(() => { if (engraving.art) setWhat('logo'); }, [engraving.art]);
  const isLogo = what === 'logo';
  // a file picked from the chooser the "Your logo" tap opened (R6-15)
  const [incoming, setIncoming] = useState<File | null>(null);
  const applyLogo = (art: LoadedArt): void => {
    const aspect = artAspectOf(art);
    const s = info ?? { w: build.chassis.width, h: build.chassis.depth };
    const nextSize = engraving.art ? engraving.size : logoSize(s, aspect, sid === 'top');
    // its own old box does not count (R6-6): the logo takes the text's place when it fits there
    const spot = clearSpot(build, surfaceOf(engraving), nextSize * aspect, nextSize, { x: engraving.x, y: engraving.y }, id);
    set({ art: art.id, artAspect: aspect, text: engraving.text.trim() ? engraving.text : LOGO_STAND_IN, size: nextSize, ...(engraving.art ? {} : { style: 'printed' as const }), ...(spot ?? {}) });
  };
  const pickWhat = (v: 'text' | 'logo'): void => {
    setWhat(v);
    if (v === 'text' && engraving.art) set({ art: undefined, artAspect: undefined });
    // the chooser opens from this tap itself
    if (v === 'logo' && !engraving.art) void openArtFile().then((f) => { if (f) setIncoming(f); });
  };
  const logoPrice = useMemo(() => (isLogo && engraving.art ? artPriceLine(build, 'logo') : ''), [isLogo, engraving.art, build]);
  return (
    <motion.li ref={cardRef} layout="position" className="module engrave-card" data-selected={selected} initial={{ opacity: 0, y: 8 }} animate={{ opacity: 1, y: 0 }} exit={{ opacity: 0, height: 0 }}>
      <div className="module-row">
        <button type="button" className="module-main" aria-expanded={selected} aria-controls={`engraving-card-${id}`} onClick={toggle}>
          {engraving.art
            ? <span className="module-icon engrave-glyph engrave-logo-glyph" aria-hidden="true">{logo ? <ArtThumb art={logo} className="art-row-thumb" /> : 'Logo'}</span>
            : <span className="module-icon engrave-glyph" aria-hidden="true" style={{ fontFamily: FONT_FACES[engraving.font] }}>Aa</span>}
          <span className="module-text">
            <span className="module-name" style={engraving.art ? undefined : { fontFamily: FONT_FACES[engraving.font] }}>{engraving.art ? (logo ? `Logo: ${logo.name}` : engraving.text && engraving.text !== LOGO_STAND_IN ? `Logo: ${engraving.text}` : 'Your logo') : engraving.text || 'Empty engraving'}</span>
            <span className="module-summary num">{info?.label ?? 'Surface gone'} · {STYLE_NAMES[engraving.style]} · {engraving.size} mm{engraving.art && logoState === 'missing' ? ' · pick the picture again' : ''}</span>
          </span>
          {!engraving.art && <span className="module-meta num">{engraving.text.length}/40</span>}
        </button>
        <div className="module-actions engrave-actions">
          <button type="button" className="icon-btn" data-danger aria-label="Delete engraving" title="Delete" onClick={() => removeEngravingWithToast(id)}><IconTrash size={16} /></button>
        </div>
        {/* the same menu as a right-click on the engraving: edit, move, delete */}
        <MoreButton target={{ kind: 'engraving', id }} name={engraving.text ? `engraving ${engraving.text}` : 'this engraving'} />
        {/* a real button: it opens and closes this card every time (it used to be a picture beside the row's button) */}
        <button
          type="button" className="icon-btn card-toggle" aria-expanded={selected} aria-controls={`engraving-card-${id}`}
          aria-label={selected ? 'Close this engraving' : 'Open this engraving'} title={selected ? 'Close' : 'Open'}
          onClick={(e) => { e.stopPropagation(); toggle(); }}
        >
          <IconChevronDown size={16} className="chev" data-open={selected} />
        </button>
      </div>
      <AnimatePresence initial={false}>
        {selected && (
          <motion.div className="module-inspector" id={`engraving-card-${id}`} initial={{ height: 0, opacity: 0 }} animate={{ height: 'auto', opacity: 1 }} exit={{ height: 0, opacity: 0 }}>
            <div className="inspector engrave-form">
              <div className="engrave-what"><Segmented id={`what-${id}`} label="What it shows" options={WHAT} value={what} onChange={pickWhat} /></div>
              {isLogo ? (
                <div className="engrave-logo" data-param="art">
                  <ArtworkPicker
                    value={engraving.art} label="logo" incoming={incoming}
                    onPick={applyLogo}
                    onRemove={() => { setWhat('text'); set({ art: undefined, artAspect: undefined }); }}
                    note={engraving.style === 'printed' ? 'Painted in full colour. Your picture stays on this device: a build code does not carry it.' : 'Etched and deep cut turn it into a one-colour mark of its shape. Your picture stays on this device.'}
                  />
                  {logoPrice && <p className="option-price num">On the price sheet as “{logoPrice}”.</p>}
                </div>
              ) : (
              <Field label="Text" help="Up to 40 letters, numbers and signs. Emoji cannot be engraved."><TextField label="Engraving text" value={engraving.text} max={40} placeholder="Your name" engravable onChange={(v, t) => set({ text: v }, t)} /></Field>
              )}
              {!info && <p className="engrave-warn" role="status">The part this was on is gone. Pick a surface below to keep it.</p>}
              {tooLong && info && !engraving.art && <p className="engrave-warn" role="status">Too long for the {info.label.toLowerCase()} at this size. Make the text smaller or shorter, or pick a bigger surface.</p>}
              <Field label="Surface" help="Where on the unit it sits.">
                <div className="spot-chips" role="group" aria-label="Surface" data-param="surface">
                  {surfaces.map((s) => (
                    <button key={s.id} type="button" className="chip" aria-pressed={s.id === sid} disabled={!bigEnough(s)} title={bigEnough(s) ? undefined : tooSmallLine(s)} onClick={() => moveSurface(s)}>{s.label}</button>
                  ))}
                </div>
              </Field>
              <Field label="Place" help={`Drag it on the model, pick a spot, or ${tap} a new place.`}>
                <div className="spot-row">
                  <div className="spot-chips" role="group" aria-label="Quick places">
                    {spots.map((sp) => (
                      <button key={sp.id} type="button" className="chip" aria-pressed={Math.abs(engraving.x - sp.x) < 1 && Math.abs(engraving.y - sp.y) < 1} data-adjusted={sp.why ? 'true' : undefined} title={sp.why} onClick={() => moveTo(sp.x, sp.y)}>{sp.label}</button>
                    ))}
                  </div>
                  {(() => {
                    // FIX16: the chosen spot gave way to something on the surface: say why under the choice
                    const on = spots.find((sp) => sp.why && Math.abs(engraving.x - sp.x) < 1 && Math.abs(engraving.y - sp.y) < 1);
                    return on ? <p className="spot-why" role="note">{on.why}</p> : null;
                  })()}
                  <button type="button" className="btn btn-small btn-fill" onClick={() => useGuide.getState().setPlacing({ text: engraving.text, moveId: id, surface: sid })}><IconTarget size={15} />{capital(tap)} a new place</button>
                </div>
              </Field>
              {!engraving.art && <Field label="Font"><div className="font-tiles"><Tiles label="Font" options={FONTS} value={engraving.font} onChange={(v) => set({ font: v })} columns={5} /></div></Field>}
              <Field label="Style"><div className="style-tiles"><Tiles label="Style" options={engraving.art ? LOGO_STYLES : STYLES} value={engraving.style} onChange={(v) => set({ style: v })} columns={3} /></div></Field>
              <Slider label={engraving.art ? 'Height' : 'Size'} help={maxSize < 30 ? `Up to ${maxSize} mm on this surface.` : undefined} value={Math.min(engraving.size, maxSize)} min={minSize} max={Math.max(maxSize, minSize + 0.5)} step={0.5} unit="mm" onChange={(v, t) => set({ size: v }, t)} />
              <Slider label="Rotation" value={engraving.rot} min={-180} max={180} step={1} unit="°" onChange={(v, t) => set({ rot: v }, t)} />
              {!engraving.art && <Slider label="Letter spacing" value={engraving.letterSpacing} min={0} max={0.6} step={0.01} unit="em" onChange={(v, t) => set({ letterSpacing: v }, t)} />}
              <Slider label={sid === 'top' ? 'Position X' : 'Along the surface'} value={Math.round(Math.min(engraving.x, size.w))} min={0} max={Math.round(size.w)} step={1} unit="mm" onChange={(v, t) => set({ x: v }, t)} />
              <Slider label={sid === 'top' ? 'Position Y' : 'Down the surface'} value={Math.round(Math.min(engraving.y, size.h))} min={0} max={Math.round(size.h)} step={1} unit="mm" onChange={(v, t) => set({ y: v }, t)} />
              {engraving.style !== 'engraved' && !(engraving.art && engraving.style === 'printed') && (
                <Field label="Colour"><Swatches label="Engraving colour" value={engraving.color} onChange={(v, t) => set({ color: v }, t)} /></Field>
              )}
              <p className="engrave-foot num">Takes up about {Math.round(box.w)} by {Math.round(box.h)} mm.</p>
            </div>
          </motion.div>
        )}
      </AnimatePresence>
    </motion.li>
  );
}

const PLATTER_MAX = 32;

/** Text around the platter of each jog wheel, edited here so nobody has to hunt for it in a part's advanced options. */
function JogEngravings() {
  const modules = useBuilder((s) => s.build.modules);
  const jogs = useMemo(() => modules.filter((m) => m.type === 'jog').sort((a, b) => (a.deck ?? 1) - (b.deck ?? 1)), [modules]);
  const texts = jogs.map((j) => (typeof j.params.engraving === 'string' ? j.params.engraving : ''));
  const allSame = texts.every((t) => t === texts[0]);
  // one text for every wheel is the usual wish, so it starts on unless the wheels already differ
  const [together, setTogether] = useState(allSame);
  const a = useBuilder.getState();
  if (jogs.length === 0) return null;
  const many = jogs.length > 1;
  const all = many && together;
  const write = (ids: string[], text: string, transient: boolean) => { for (const id of ids) a.setModuleParam(id, 'engraving', text, transient); };
  const setAll = (on: boolean) => {
    setTogether(on);
    if (!on || allSame) return;
    // switching on copies the first text that is filled in to every wheel, as one undo step
    const text = texts.find((t) => t.trim()) ?? '';
    a.beginGesture();
    write(jogs.map((j) => j.id), text, true);
    a.endGesture();
  };
  return (
    <Section title="Round the jog wheels" hint="Text that follows the rim of the platter. Up to 32 characters.">
      <div className="jog-engrave">
        {many && (
          <Field label="Apply to all jog wheels" help="One text on every platter." inline>
            <Switch label="Apply to all jog wheels" checked={together} onChange={setAll} />
          </Field>
        )}
        {all ? (
          <Field label={`All ${jogs.length} jog wheels`}>
            <TextField label="Platter engraving for all jog wheels" value={texts[0]} max={PLATTER_MAX} placeholder="Your name" engravable onChange={(v, t) => write(jogs.map((j) => j.id), v, t)} />
          </Field>
        ) : jogs.map((j, i) => (
          <Field key={j.id} label={`Deck ${j.deck ?? 1} jog wheel`}>
            <TextField label={`Platter engraving, deck ${j.deck ?? 1}`} value={texts[i]} max={PLATTER_MAX} placeholder="Your name" engravable onChange={(v, t) => write([j.id], v, t)} />
          </Field>
        ))}
      </div>
    </Section>
  );
}

/* ------------------------------------------------------------------ */
/* the chapter                                                          */
/* ------------------------------------------------------------------ */

export function EngravingChapter() {
  const resolved = useResolved();
  const build = resolved.build;
  const engravings = build.engravings;
  const selectedId = useBuilder((s) => s.selectedEngravingId);
  const a = useBuilder.getState();
  const placing = useGuide((s) => s.placing);
  const hover = useGuide((s) => s.hoverSurface);
  const tap = useTapWord();
  const surfaces = useMemo(() => surfacesOf(build), [build]);
  const counts = useMemo(() => {
    const out: Record<string, number> = {};
    for (const e of engravings) { const k = surfaceId(surfaceOf(e)); out[k] = (out[k] ?? 0) + 1; }
    return out;
  }, [engravings]);
  // the surface the person picked for the next engraving (null = not yet)
  const [picked, setPicked] = useState<string | null>(null);
  const [refused, setRefused] = useState<string | null>(null);
  const pickedInfo = surfaces.find((s) => s.id === picked) ?? null;

  // One owner: the selected engraving in the build store decides which card is open. The focus store mirrors it
  // for the 3D stage (outline, camera, drag target), and is cleared once the chapter is left.
  const focusId = selectedId && engravings.some((e) => e.id === selectedId) ? selectedId : null;
  useEffect(() => { if (useEngraveFocus.getState().id !== focusId) useEngraveFocus.getState().set(focusId); }, [focusId]);
  useEffect(() => () => useEngraveFocus.getState().set(null), []);
  // The stage writes the engraving that was pressed on the model into the focus store. That is a request:
  // select it, and the mirror above then has nothing left to do, so the two never chase each other.
  useEffect(() => useEngraveFocus.subscribe((f) => {
    const s = useBuilder.getState();
    if (f.id && f.id !== s.selectedEngravingId && s.build.engravings.some((e) => e.id === f.id)) s.selectEngraving(f.id);
  }), []);
  // leaving the chapter ends a placement that is waiting for a tap
  useEffect(() => () => useGuide.getState().setPlacing(null), []);
  // a tap on the model picked the surface: the diagram follows
  const placedOn = placing?.surface ?? null;
  useEffect(() => { if (placedOn && placedOn !== picked) setPicked(placedOn); }, [placedOn]); // eslint-disable-line react-hooks/exhaustive-deps

  // what one more engraving would add to the estimate, from the real engine
  const addPrice = useMemo(() => {
    try {
      const d = estimateOf({ ...build, engravings: [...build.engravings, { id: 'price-probe', text: 'YOUR NAME', x: 0, y: 0, size: 7, rot: 0, font: 'sans', style: 'engraved', color: '#e9e9ee', letterSpacing: 0.12 }] }) - estimateOf(build);
      return deltaText(d);
    } catch { return ''; }
  }, [build]);

  const pick = (s: SurfaceInfo): void => {
    if (!bigEnough(s)) { setRefused(tooSmallLine(s)); return; }
    setRefused(null);
    setPicked(s.id);
    a.selectEngraving(null);
    faceSurface(build, s);
    // the stage now waits for a tap on that surface (any surface under the pointer works)
    useGuide.getState().setPlacing({ text: placing && !placing.moveId ? placing.text : '', surface: s.id });
  };
  const startAnywhere = (): void => { setRefused(null); setLogoMode(false); a.selectEngraving(null); useGuide.getState().setPlacing({ text: '' }); };
  // round 11 (D9): a logo instead of text. The picture is picked first, then it lands in a clear spot of the surface
  // picked (the top when none) and can be dragged, moved with the quick places or a new tap, like text
  const [logoMode, setLogoMode] = useState(false);
  const [logoFile, setLogoFile] = useState<File | null>(null);
  const startLogo = (): void => {
    setRefused(null); setLogoMode(true); setLogoFile(null); a.selectEngraving(null);
    useGuide.getState().setPlacing({ text: '', ...(picked ? { surface: picked } : {}) });
    // the chooser opens from this tap itself (R6-15); closed without a file, the drop box stays with its button
    void openArtFile().then((f) => { if (f) setLogoFile(f); });
  };
  const addLogo = (art: LoadedArt): void => {
    const s = pickedInfo ?? surfaces.find((x) => x.id === 'top') ?? null;
    const aspect = artAspectOf(art);
    const top = !s || s.id === 'top';
    const size = logoSize(s ?? { w: build.chassis.width, h: build.chassis.depth }, aspect, top);
    // the build carries the picture's id and proportions, never its file name (R6-7)
    const base = { text: LOGO_STAND_IN, art: art.id, artAspect: aspect, size, style: 'printed' as const };
    useGuide.getState().setPlacing(null);
    setLogoMode(false); setLogoFile(null); setPicked(null);
    if (top && !pickedInfo) { a.addEngraving(base); return; }
    const sw = s ?? { w: build.chassis.width, h: build.chassis.depth };
    const spot = s ? clearSpot(build, s.surface, size * aspect, size, { x: sw.w / 2, y: sw.h / 2 }) : null;
    a.addEngraving({ ...base, ...(s && !top ? { surface: s.surface } : {}), ...(spot ?? { x: sw.w / 2, y: sw.h / 2 }) });
  };
  /** puts the new engraving on the picked surface at (x, y) of that surface */
  const addAt = (s: SurfaceInfo, x: number, y: number): void => {
    const text = placing?.text ?? '';
    const [lo, hi] = engravingSizeLimits({ w: s.w, h: s.h });
    const size = Math.min(Math.max(10, lo), hi);
    const spot = keepOnSurface(s, { text, size, letterSpacing: 0.12, x, y });
    useGuide.getState().setPlacing(null);
    a.addEngraving({ text, surface: s.surface, size, ...spot });
    setPicked(null);
  };
  const newSpots = pickedInfo ? quickSpots(build, pickedInfo, { id: 'new', text: placing?.text ?? '', x: 0, y: 0, size: Math.min(10, engravingSizeLimits({ w: pickedInfo.w, h: pickedInfo.h })[1]), rot: 0, font: 'sans', style: 'engraved', color: '#fff', letterSpacing: 0.12 }, (() => {
    const wheel = resolved.modules.find((m) => m.face === 'top' && (m.def.type === 'platter' || m.def.type === 'jog'));
    return wheel ? { ...wheel.bounds, name: wheel.def.type === 'platter' ? 'platter' : 'jog wheel' } : null;
  })()) : [];
  const parts = surfaces.filter((s) => s.kind === 'part');
  const adding = Boolean(placing && !placing.moveId);

  return (
    <div className="engraving-chapter">
      <section className="surface-picker" aria-label="Where do you want it?" data-param="surface">
        <header className="body-group-head">
          <div className="body-group-text">
            <h4 className="body-group-title">Where do you want it?</h4>
            <p className="body-group-hint">Pick a surface here, or simply {tap} the model. Most surfaces take text: the top, the walls, the sides and large parts like a platter.</p>
          </div>
        </header>
        <SurfaceMap surfaces={surfaces} value={adding ? picked : null} counts={counts} hover={hover} onPick={pick} />
        {parts.length > 0 && (
          <div className="spot-chips surface-parts" role="group" aria-label="Large parts">
            <span className="surface-parts-label">Large parts</span>
            {parts.map((p) => <button key={p.id} type="button" className="chip" aria-pressed={adding && picked === p.id} data-surface={p.id} onClick={() => pick(p)}>{p.label}</button>)}
          </div>
        )}
        {refused && <p className="engrave-warn" role="status">{refused}</p>}
        <p className="surface-note">Not on keys, pads, knobs or fader caps: they are too small to cut text into.</p>
      </section>

      <AnimatePresence initial={false}>
        {placing && (
          <motion.div key="placing" className="place-card" role="group" aria-label="Place the engraving" initial={{ opacity: 0, y: 8 }} animate={{ opacity: 1, y: 0 }} exit={{ opacity: 0, height: 0, marginBottom: 0, padding: 0 }}>
            <div>
              <p className="place-card-title">{placing.moveId ? 'Where should it move to?' : pickedInfo ? `On the ${pickedInfo.label.toLowerCase()}` : 'Where should it go?'}</p>
              <p className="place-card-text">{capital(tap)} the model to put it there, or use a quick place. You can drag it afterwards.</p>
            </div>
            {!placing.moveId && (
              <div className="engrave-what"><Segmented id="what-new" label="What it shows" options={WHAT} value={logoMode ? 'logo' : 'text'} onChange={(v) => { setLogoMode(v === 'logo'); setLogoFile(null); }} /></div>
            )}
            {!placing.moveId && logoMode && (
              <div className="engrave-logo" data-param="art">
                <ArtworkPicker label="logo" incoming={logoFile} onPick={addLogo} note={`It goes in a clear spot on the ${(pickedInfo?.label ?? 'top panel').toLowerCase()}; drag it or pick a place afterwards. Your picture stays on this device.`} />
              </div>
            )}
            {!placing.moveId && !logoMode && (
              <Field label="Text" help="You can also type it after placing.">
                <TextField label="Engraving text" value={placing.text} max={40} placeholder="Your name" engravable onChange={(v) => useGuide.getState().setPlacing({ ...placing, text: v })} />
              </Field>
            )}
            {!placing.moveId && !logoMode && pickedInfo && (
              <div className="spot-chips" role="group" aria-label={`Quick places on the ${pickedInfo.label.toLowerCase()}`}>
                {newSpots.map((sp) => <button key={sp.id} type="button" className="chip" data-spot={sp.id} onClick={() => addAt(pickedInfo, sp.x, sp.y)}>{sp.label}</button>)}
              </div>
            )}
            <div className="button-row">
              {!placing.moveId && !pickedInfo && !logoMode && <button type="button" className="btn btn-small btn-fill" onClick={() => { const text = placing.text; useGuide.getState().setPlacing(null); a.addEngraving({ text }); }}>Put it in a free spot on top</button>}
              <button type="button" className="btn btn-small btn-quiet" onClick={() => { useGuide.getState().setPlacing(null); setPicked(null); setLogoMode(false); }}>Cancel</button>
            </div>
          </motion.div>
        )}
      </AnimatePresence>

      <Section
        title="Your engravings"
        badge={engravings.length > 0 ? <span className="count num">{engravings.length} added</span> : undefined}
      >
        {engravings.length === 0 && !placing && (
          <div className="engrave-empty">
            <span className="engrave-empty-mark" aria-hidden="true">Aa</span>
            <p className="engrave-empty-title">No engravings yet.</p>
            <p className="engrave-empty-text">Put your name, a crew tag, a date or your own logo on it. Pick a surface above, or start here and {tap} the model.</p>
            <div className="engrave-add-row">
              <button type="button" className="btn btn-primary" onClick={startAnywhere}><IconPlus size={16} />Add an engraving{addPrice && <span className="btn-price num">{addPrice} est.</span>}</button>
              <button type="button" className="btn btn-fill" onClick={startLogo} data-add="logo"><IconPlus size={16} />Add your logo</button>
            </div>
          </div>
        )}
        <ul className="module-list">
          <AnimatePresence initial={false}>
            {engravings.map((e) => <EngravingCard key={e.id} engraving={e} selected={e.id === selectedId} surfaces={surfaces} />)}
          </AnimatePresence>
        </ul>
        {engravings.length > 0 && !placing && (
          <div className="engrave-add-row">
            <button type="button" className="btn btn-fill" onClick={startAnywhere}><IconPlus size={16} />Add an engraving{addPrice && <span className="btn-price num">{addPrice} est.</span>}</button>
            <button type="button" className="btn btn-fill" onClick={startLogo} data-add="logo"><IconPlus size={16} />Add your logo</button>
          </div>
        )}
        {addPrice && <p className="option-price num">Each engraving adds about {addPrice} to the estimate, a little more for longer text.</p>}
      </Section>

      <JogEngravings />
    </div>
  );
}
