/**
 * Build step, Body chapter: the shell, shaped like a product and not filled in like a form.
 * Big picture tiles first, sliders second, and the camera shows what each group changes (side view for thickness
 * and tilt, low from the front for feet, from above for size, corners and panels).
 * The groups, their order and their words come from guide/flows.ts (`bodyCopy`): a turntable starts with its
 * plinth and isolation feet, a mixer with its slanted top and rack ears, an add-on with its stand angle.
 */
import { useEffect, useRef, useState } from 'react';
import type { CSSProperties, ReactNode } from 'react';
import { SECTION_PRESETS, bodyNeeds, sectionPresetOf, slimRange, slimnessOf } from '../../core/body';
import type { SectionPreset } from '../../core/body';
import { BEVEL_LIMITS, SIZE_LIMITS, bodyShape, maxTilt, rearSupport, tiltRise } from '../../core/defaults';
import { bandCuts, bandStops, firstBandStop } from '../../core/links/band';
import { partName } from '../../core/place';
import type { BandStop } from '../../core/links/band';
import { useBuilder, useResolved } from '../../core/store';
import type { BaseKind, Chassis, ResolvedBuild } from '../../core/types';
import { NumberField, Slider } from '../controls/Slider';
import { useScrub } from '../controls/useScrub';
import { bandEdge, edgeCuts } from '../../core/links/edge';
import { forceBand } from '../links';
import { IconCheck, IconFit, IconSparkle, IconTarget } from '../icons';
import { autoArrangeWithToast, fitBodyWithToast, showUndoToast } from '../Toast';
import { feetWords, roundFeetWords } from '../bodyWords';
import type { FeetDrawn } from '../bodyWords';
import { bodyCopy } from './flows';
import type { BodyGroup } from './flows';
import { viewStage } from './focus';
import type { StageView } from './focus';

type PanelPreset = 'one' | 'three' | 'recessed' | 'raised';
/** the picture for each of core's panel presets */
const PRESET_ART: Record<SectionPreset, PanelPreset> = { none: 'one', 'three-panel': 'three', 'mixer-recess': 'recessed', 'decks-raised': 'raised' };

/* ---- small pictures ---- */
const AW = 84, AH = 44;
const Art = ({ children }: { children: ReactNode }) => (
  <svg className="deck-art body-art" width={AW} height={AH} viewBox={`0 0 ${AW} ${AH}`} aria-hidden="true">{children}</svg>
);
const table = <path d={`M4 ${AH - 5.5}H${AW - 4}`} stroke="var(--border-strong)" strokeWidth="1.2" strokeLinecap="round" />;

/** side profile, the back on the left: a slab of height h (px), tilted by `deg` about its front (right) bottom corner */
function SideArt({ h, deg = 0, rear = 'none', feet = 2, support }: { h: number; deg?: number; rear?: 'none' | 'wedge' | 'step'; feet?: number; support?: 'legs' | 'wedge' | 'none' }) {
  const x0 = 14, x1 = AW - 14, base = AH - 6 - feet;
  const rise = Math.tan((deg * Math.PI) / 180) * (x1 - x0);
  const hump = rear === 'none' ? '' : rear === 'step' ? `L${x0 + 20} ${base - h} L${x0 + 20} ${base - h - 7} L${x0} ${base - h - 7}` : `L${x0 + 26} ${base - h} L${x0 + 8} ${base - h - 7} L${x0} ${base - h - 7}`;
  return (
    <Art>
      {table}
      <g transform={`rotate(${deg} ${x1} ${base})`}>
        <path d={`M${x1} ${base} L${x1} ${base - h} ${hump || `L${x0} ${base - h}`} L${x0} ${base} Z`} fill="var(--bg)" stroke="var(--text-2)" strokeWidth="1.3" strokeLinejoin="round" />
      </g>
      {feet > 0 && <rect x={x1 - 9} y={base} width="6" height={feet} rx="1" fill="var(--text-2)" />}
      {feet > 0 && deg === 0 && <rect x={x0 + 3} y={base} width="6" height={feet} rx="1" fill="var(--text-2)" />}
      {deg > 0 && support === 'legs' && <path d={`M${x0 + 5} ${base - rise + 1} L${x0 + 9} ${AH - 6}`} stroke="var(--accent)" strokeWidth="2" strokeLinecap="round" />}
      {deg > 0 && support === 'wedge' && <path d={`M${x0} ${base - rise + 0.5} L${x0} ${AH - 6} L${x1 - 6} ${AH - 6} Z`} fill="var(--accent)" opacity="0.55" />}
    </Art>
  );
}
/** low front view: the body on its feet (round 12: pucks, end caps and blocks drawn as the model draws them) */
function FeetArt({ kind, legs }: { kind: FeetDrawn; legs?: boolean }) {
  const y = kind === 'none' ? AH - 6 : kind === 'tall' ? AH - 15 : AH - 10;
  return (
    <Art>
      {table}
      <rect x="12" y={y - 14} width={AW - 24} height="14" rx="2.5" fill="var(--bg)" stroke="var(--text-2)" strokeWidth="1.3" />
      {kind === 'round' && [18, AW - 26].map((x) => <rect key={x} x={x} y={y} width="8" height="4" rx="2" fill="var(--accent)" />)}
      {kind === 'puck' && [20, AW - 38].map((x) => <rect key={x} x={x} y={y} width="18" height="4" rx="2" fill="var(--accent)" />)}
      {kind === 'blocks' && [15, AW - 29].map((x) => <rect key={x} x={x} y={y} width="14" height="4" rx="1" fill="var(--accent)" />)}
      {kind === 'caps' && [8, AW - 14].map((x) => <rect key={x} x={x} y={y - 16} width="6" height="20" rx="1.5" fill="var(--accent)" />)}
      {kind === 'wedge' && [16, AW - 28].map((x) => <path key={x} d={`M${x} ${y} h12 l-2.5 4 h-7 Z`} fill="var(--accent)" />)}
      {kind === 'tall' && [19, AW - 22].map((x) => <rect key={x} x={x} y={y} width="3.5" height="9" rx="1.2" fill="var(--accent)" />)}
      {legs && <path d={`M22 ${y - 2} L16 ${AH - 6} M${AW - 22} ${y - 2} L${AW - 16} ${AH - 6}`} stroke="var(--accent)" strokeWidth="2" strokeLinecap="round" />}
    </Art>
  );
}
/** top view with what finishes the two ends */
function EndsArt({ kind }: { kind: 'plain' | 'rails' | 'handles' | 'cheeks' }) {
  return (
    <Art>
      <rect x="10" y="7" width={AW - 20} height={AH - 14} rx="3" fill="var(--bg)" stroke="var(--text-2)" strokeWidth="1.3" />
      {kind === 'rails' && [10, AW - 16].map((x) => <rect key={x} x={x} y="7" width="6" height={AH - 14} rx="2" fill="var(--text)" />)}
      {kind === 'handles' && [5, AW - 11].map((x) => <rect key={x} x={x} y="14" width="6" height={AH - 28} rx="3" fill="none" stroke="var(--text)" strokeWidth="1.6" />)}
      {kind === 'cheeks' && [5, AW - 11].map((x) => <rect key={x} x={x} y="6" width="6" height={AH - 12} rx="1.5" fill="#b07a45" />)}
    </Art>
  );
}
function CornerArt({ r }: { r: number }) {
  return <Art><rect x="14" y="7" width={AW - 28} height={AH - 14} rx={r} fill="var(--bg)" stroke="var(--text-2)" strokeWidth="1.3" /></Art>;
}
function PanelsArt({ kind }: { kind: PanelPreset }) {
  const x0 = 8, w = AW - 16, a = x0 + w * 0.355, b = x0 + w * 0.645;
  return (
    <Art>
      <rect x={x0} y="6" width={w} height={AH - 12} rx="3" fill="var(--bg)" stroke="var(--text-2)" strokeWidth="1.3" />
      {kind === 'raised' && [[x0 + 1, a - x0 - 1], [b, x0 + w - b - 1]].map(([x, ww]) => <rect key={x} x={x} y="7" width={ww} height={AH - 14} rx="2" fill="var(--accent)" opacity="0.22" />)}
      {kind !== 'one' && <path d={`M${a} 6V${AH - 6}M${b} 6V${AH - 6}`} stroke="var(--text-2)" strokeWidth="1.1" />}
      {kind === 'recessed' && <rect x={a + 1.5} y={AH * 0.56} width={b - a - 3} height={AH * 0.44 - 7.5} rx="1.5" fill="var(--accent)" opacity="0.35" stroke="var(--accent)" strokeWidth="1" />}
    </Art>
  );
}

/** LINK13: top view of the body (back at the top) with the raised band shaded to its edge */
function BandArt({ share }: { share: number }) {
  const x0 = 14, w = AW - 28, y0 = 5, h = AH - 10;
  return (
    <Art>
      <rect x={x0} y={y0} width={w} height={h} rx="3" fill="var(--bg)" stroke="var(--text-2)" strokeWidth="1.3" />
      <rect x={x0 + 1} y={y0 + 1} width={w - 2} height={Math.max(2, h * share - 1)} rx="2" fill="var(--accent)" opacity="0.3" />
      <path d={`M${x0} ${y0 + h * share}H${x0 + w}`} stroke="var(--accent)" strokeWidth="1.4" />
    </Art>
  );
}

/** LINK13: a tick under the "How far forward" slider (10 % to 60 %) at each stop; a tick jumps to its stop */
function BandTicks({ stops, now, onPick }: { stops: BandStop[]; now: number; onPick(share: number): void }) {
  if (stops.length === 0) return null;
  return (
    <div className="band-ticks" style={{ position: 'relative', height: 16, margin: '-6px 11px 0' }}>
      {stops.map((st) => {
        const on = Math.abs(st.share - now) < 0.0006;
        return (
          <button key={st.share} type="button" title={`${st.label} · ${st.hint}`} aria-label={`Band ends at: ${st.label}`} aria-pressed={on} onClick={() => onPick(st.share)}
            style={{ position: 'absolute', left: `${((st.share * 100 - 10) / 50) * 100}%`, top: 0, width: 16, height: 16, marginLeft: -8, padding: 0, border: 0, background: 'transparent', cursor: 'pointer' }}>
            <span aria-hidden="true" style={{ display: 'block', width: 2, height: 8, margin: '0 auto', borderRadius: 1, background: on ? 'var(--accent)' : 'var(--text-2)' }} />
          </button>
        );
      })}
    </div>
  );
}

/** UI16 (P3): the stop a drag lets go to, in words ("Behind the jogs, 32 %") */
function nearestStopWords(stops: BandStop[], pct: number): string {
  const near = [...stops].sort((a, b) => Math.abs(a.share * 100 - pct) - Math.abs(b.share * 100 - pct))[0];
  if (!near) return 'the nearest stop';
  const label = (near as { label?: unknown }).label;
  return `${typeof label === 'string' && label ? `${label}, ` : ''}${Math.round(near.share * 100)} %`;
}

/** UI14: how long the band slider must rest between two stops before letting go there keeps it there */
export const BAND_HOLD_MS = 600;
/** true when `pct` (10 to 60) sits on one of the stops (within half a step of the slider) */
export const onBandStop = (stops: BandStop[], pct: number): boolean => stops.some((st) => Math.abs(st.share * 100 - pct) < 0.75);

/**
 * UI14 (round 14), Advanced mode: "How far forward" with the stops as ticks. Dragging snaps the edge to the stops
 * (the store's `setRaisedRear`). Holding the thumb still between two stops for 0.6 s lets it rest under the pointer,
 * says which part the edge would cross, and letting go there keeps it there: a forced band (an override, amber on the
 * model). Moving on before letting go goes back to snapping. Keys and taps on the ticks always snap.
 */
function BandSlider({ value, stops, help, r }: { value: number; stops: BandStop[]; help: string; r: ResolvedBuild }) {
  const scrub = useScrub();
  const [held, setHeld] = useState<number | null>(null);
  // UI16 (P3): the pointer's own value while dragging, so the line under the slider says what letting go will do
  const [between, setBetween] = useState<number | null>(null);
  const live = useRef({ raw: null as number | null, held: null as number | null, timer: 0 });
  useEffect(() => () => window.clearTimeout(live.current.timer), []);
  const pctNow = Math.round(value * 100);
  const shown = held ?? pctNow;
  const pct = ((shown - 10) / 50) * 100;
  const crosses = (p: number): string => {
    const edge = bandEdge({ ...r.build.chassis, rearRiseDepth: p / 100 });
    if (edge === null) return '';
    const cut = r.modules.find((m) => !m.placed.face || m.placed.face === 'top' ? edgeCuts(edge, m.bounds.y, m.bounds.h) : false);
    return cut ? partName(cut.def.name) : '';
  };
  const begin = (): void => {
    scrub.start();
    const st = live.current;
    st.raw = null; st.held = null; setHeld(null);
    const done = (keep: boolean): void => {
      window.removeEventListener('pointerup', up, true);
      window.removeEventListener('pointercancel', cancel, true);
      window.clearTimeout(st.timer);
      const h = st.held;
      st.raw = null; st.held = null; setHeld(null); setBetween(null);
      if (keep && h !== null) {
        const before = useBuilder.getState().build;
        const cut = crosses(h);
        forceBand(h / 100);
        const now = useBuilder.getState().build;
        if (now !== before && Math.abs((Number(now.chassis.rearRiseDepth) || 0) - h / 100) < 0.004) showUndoToast(`Band edge kept your way at ${h} %${cut ? `, across the ${cut}` : ''}`);
      }
    };
    const up = (): void => done(true);
    const cancel = (): void => done(false);
    window.addEventListener('pointerup', up, true);
    window.addEventListener('pointercancel', cancel, true);
  };
  const change = (v: number): void => {
    const st = live.current;
    const t = scrub.transient();
    window.clearTimeout(st.timer);
    if (st.held !== null && v !== st.held) { st.held = null; setHeld(null); }
    st.raw = t ? v : null;
    setBetween(t && !onBandStop(stops, v) ? v : null);
    useBuilder.getState().setRaisedRear({ depth: v / 100 }, t);
    if (t && !onBandStop(stops, v)) st.timer = window.setTimeout(() => { if (st.raw === v) { st.held = v; setHeld(v); } }, BAND_HOLD_MS);
  };
  const cut = held !== null ? crosses(held) : '';
  return (
    <div className="slider band-slider" data-held={held !== null || undefined}>
      <div className="slider-head">
        <div className="field-text">
          <span className="field-label">How far forward</span>
          <span className="field-help">{help}</span>
        </div>
        {/* a typed number is taken as asked (forced in Advanced mode, LINKED-PARTS 4.5): what it crosses is set your way */}
        <NumberField label="How far forward" value={shown} min={10} max={60} step={1} unit="%" onCommit={(v) => {
          const before = useBuilder.getState().build;
          const stop = stops.find((st) => Math.abs(st.share * 100 - v) < 0.75);
          if (stop) { useBuilder.getState().setRaisedRear({ depth: stop.share }); return; }
          const cut = crosses(v);
          forceBand(v / 100);
          if (useBuilder.getState().build !== before && cut) showUndoToast(`Band edge kept your way at ${v} %, across the ${cut}`);
        }} />
      </div>
      <input
        type="range" aria-label="How far forward" min={10} max={60} step={1} value={shown}
        style={{ '--pct': `${Math.min(100, Math.max(0, pct))}%` } as CSSProperties}
        onPointerDown={begin}
        onChange={(e) => change(Number(e.target.value))}
      />
      <p className="band-hold" role="status" aria-live="polite">{held !== null
        ? `Let go to keep ${held} %, your way${cut ? `, across the ${cut}` : ''}.`
        : between !== null ? `Let go to snap to ${nearestStopWords(stops, between)}. Hold still to keep ${between} % your way.` : ''}</p>
    </div>
  );
}

interface TileOpt<T> { value: T; label: string; hint?: string; art?: ReactNode; on?: boolean }
/** A row of large picture tiles. One is chosen, unless a tile says for itself whether it is on (`on`). */
function PicTiles<T extends string | number>({ label, help, value, options, onPick, param }: {
  label: string; help?: string; value?: T; options: TileOpt<T>[]; onPick(v: T): void; param: string;
}) {
  return (
    <div className="choice" data-param={param}>
      <div className="choice-head"><span className="choice-label">{label}</span>{help && <span className="choice-help">{help}</span>}</div>
      <div className="choice-tiles" role="group" aria-label={label} data-art="true" data-many={options.length > 4}>
        {options.map((o) => {
          const on = o.on ?? o.value === value;
          return (
            <button key={String(o.value)} type="button" className="choice-tile" aria-pressed={on} onClick={() => onPick(o.value)}>
              {o.art && <span className="choice-art" aria-hidden="true">{o.art}</span>}
              <span className="choice-name">{o.label}</span>
              {o.hint && <span className="choice-hint">{o.hint}</span>}
              <span className="choice-tick" aria-hidden="true"><IconCheck size={12} /></span>
            </button>
          );
        })}
      </div>
    </div>
  );
}

/** One group of the chapter. Touching anything in it turns the model to the view that shows the change. */
function Group({ id, view, title, hint, children }: { id: BodyGroup; view: StageView; title: string; hint: string; children: ReactNode }) {
  const look = (): void => viewStage(view, { again: false });
  // round 12: a choice that changes the body's size makes the stage re-frame the whole unit; turn back to this view after it
  const lookAfter = (e: React.MouseEvent): void => {
    if (!(e.target as Element | null)?.closest?.('.choice-tile, .btn')) return;
    const before = useBuilder.getState().build;
    window.setTimeout(() => { if (useBuilder.getState().build !== before) viewStage(view); }, 420);
  };
  return (
    <section className="body-group" data-group={id} aria-label={title} onPointerDownCapture={look} onFocusCapture={look} onClickCapture={lookAfter}>
      <header className="body-group-head">
        <div className="body-group-text">
          <h4 className="body-group-title">{title}</h4>
          <p className="body-group-hint">{hint}</p>
        </div>
        <button type="button" className="icon-btn" aria-label={`Show ${title.toLowerCase()} on the model`} title="Show on the model" onClick={() => viewStage(view)}><IconTarget size={16} /></button>
      </header>
      <div className="body-group-body">{children}</div>
    </section>
  );
}
const P = ({ k, children }: { k: string; children: ReactNode }) => <div className="body-control" data-param={k}>{children}</div>;

/** The parts on the faceplate as one box, and how the body fits round it. */
function fitOf(r: ResolvedBuild): { any: boolean; x0: number; y0: number; x1: number; y1: number; spare: number } {
  const { width, depth } = r.build.chassis;
  const top = r.modules.filter((m) => (m.face ?? 'top') === 'top');
  if (top.length === 0) return { any: false, x0: 0, y0: 0, x1: 0, y1: 0, spare: Math.min(width, depth) };
  const x0 = Math.min(...top.map((m) => m.bounds.x)), y0 = Math.min(...top.map((m) => m.bounds.y));
  const x1 = Math.max(...top.map((m) => m.bounds.x + m.bounds.w)), y1 = Math.max(...top.map((m) => m.bounds.y + m.bounds.h));
  return { any: true, x0, y0, x1, y1, spare: Math.round(Math.min(x0, y0, width - x1, depth - y1)) };
}

/** Top view to scale: the body, the box the parts take up, and the two numbers. */
function SizeDiagram({ r }: { r: ResolvedBuild }) {
  const { width, depth, corner } = r.build.chassis;
  const fit = fitOf(r);
  const VW = 280, VH = 120, pad = 22;
  const k = Math.min((VW - pad * 2) / width, (VH - pad * 2) / depth);
  const w = width * k, h = depth * k, x = (VW - w) / 2, y = (VH - h) / 2 - 4;
  const ok = fit.spare >= 0;
  return (
    <svg className="body-diagram" viewBox={`0 0 ${VW} ${VH}`} role="img" aria-label={`Top view: ${Math.round(width)} by ${Math.round(depth)} millimetres`}>
      <rect x={x} y={y} width={w} height={h} rx={Math.min(corner * k, w / 2, h / 2)} fill="var(--bg)" stroke="var(--text-2)" strokeWidth="1.4" />
      {fit.any && <rect x={x + fit.x0 * k} y={y + fit.y0 * k} width={(fit.x1 - fit.x0) * k} height={(fit.y1 - fit.y0) * k} rx="2" fill={ok ? 'var(--accent)' : 'var(--error)'} fillOpacity="0.1" stroke={ok ? 'var(--accent)' : 'var(--error)'} strokeWidth="1.2" strokeDasharray="4 3" />}
      <text x={VW / 2} y={y + h + 14} textAnchor="middle" className="body-diagram-num">{Math.round(width)} mm wide</text>
      <text x={x - 6} y={y + h / 2} textAnchor="middle" className="body-diagram-num" transform={`rotate(-90 ${x - 6} ${y + h / 2})`}>{Math.round(depth)} deep</text>
    </svg>
  );
}

/** Side profile to scale, the back on the left like the model's side view: it slants as the tilt slider moves. */
function TiltDiagram({ chassis }: { chassis: Chassis }) {
  const shape = bodyShape(chassis);
  const support = rearSupport(chassis);
  const rise = tiltRise(chassis);
  const VW = 280, VH = 96;
  // room on both sides: the rise in mm on the left and the angle on the right stay inside the picture in a slim panel
  const k = Math.min((VW - 120) / chassis.depth, 0.62);
  const d = chassis.depth * k, h = Math.max(6, chassis.height * k), feet = Math.max(0, shape.feetHeight * k);
  const x1 = VW / 2 + d / 2, x0 = x1 - d, ground = VH - 14, base = ground - feet;
  const lift = rise * k;
  const ghost = Math.min(10, maxTilt({ ...chassis, tilt: 0 }));
  return (
    <svg className="body-diagram tilt-diagram" viewBox={`0 0 ${VW} ${VH}`} role="img" aria-label={chassis.tilt > 0 ? `Side view: the back edge sits ${Math.round(rise)} millimetres higher than the front` : 'Side view: the unit sits flat'} data-tilt={chassis.tilt}>
      <path d={`M10 ${ground}H${VW - 10}`} stroke="var(--border-strong)" strokeWidth="1.4" strokeLinecap="round" />
      {/* flat: a faint outline shows what a slope would do, so the space above the body is not just empty */}
      {chassis.tilt === 0 && ghost > 0 && (
        <g className="tilt-ghost" aria-hidden="true" style={{ transform: `rotate(${ghost}deg)`, transformOrigin: `${x1}px ${base}px` }}>
          <rect x={x0} y={base - h} width={d} height={h} rx="3" fill="none" stroke="var(--border-strong)" strokeWidth="1" strokeDasharray="4 3" />
        </g>
      )}
      <g className="tilt-body" style={{ transform: `rotate(${chassis.tilt}deg)`, transformOrigin: `${x1}px ${base}px` }}>
        <rect x={x0} y={base - h} width={d} height={h} rx="3" fill="var(--bg)" stroke="var(--text)" strokeWidth="1.5" />
        {shape.raised && <rect x={x0} y={base - h - shape.rearRise * k} width={d * shape.rearRiseDepth} height={shape.rearRise * k + 2} rx="2" fill="var(--bg)" stroke="var(--text)" strokeWidth="1.5" />}
        <path d={`M${x0 + 6} ${base - h}H${x1 - 6}`} stroke="var(--accent)" strokeWidth="2.2" strokeLinecap="round" />
      </g>
      {feet > 0.5 && <rect x={x1 - 14} y={base} width="9" height={feet} rx="1.5" fill="var(--text-2)" />}
      {feet > 0.5 && chassis.tilt === 0 && <rect x={x0 + 5} y={base} width="9" height={feet} rx="1.5" fill="var(--text-2)" />}
      {support.kind === 'legs' && <path d={`M${x0 + 8} ${base - lift + 2} L${x0 + 14} ${ground}`} stroke="var(--accent)" strokeWidth="3" strokeLinecap="round" />}
      {support.kind === 'wedge' && <path d={`M${x0} ${base - lift + 1} L${x0} ${ground} L${x1 - 16} ${ground} Z`} fill="var(--accent)" opacity="0.5" />}
      {chassis.tilt > 0 && (
        <g className="tilt-measure">
          <path d={`M${x0 - 10} ${base}V${base - lift}`} stroke="var(--text-2)" strokeWidth="1" strokeDasharray="3 2" />
          <text x={x0 - 14} y={base - lift / 2 + 3} textAnchor="end" className="body-diagram-num">{Math.round(rise)} mm</text>
        </g>
      )}
      <text x={x0 + 2} y={VH - 2} className="body-diagram-cap">Back</text>
      <text x={x1 - 2} y={VH - 2} textAnchor="end" className="body-diagram-cap">Front</text>
      <text x={x1 + 12} y={base - 4} className="body-diagram-deg">{chassis.tilt}°</text>
    </svg>
  );
}

export function BodyChapter() {
  const resolved = useResolved();
  const build = resolved.build;
  const chassis = build.chassis;
  const base: BaseKind = build.base;
  const mode = useBuilder((s) => s.mode);
  const a = useBuilder.getState();
  const copy = bodyCopy(base);
  const shape = bodyShape(chassis);
  const fit = fitOf(resolved);
  const support = rearSupport(chassis);
  const tiltMax = maxTilt({ ...chassis, tilt: 0 });
  // core/body: 1 = as slim as the parts allow, 0 = chunky (120 mm)
  const slim = slimnessOf(build);
  const [slimMin, slimMax] = slimRange(build);
  const needs = bodyNeeds(build);
  const setSlim = (v: number, transient: boolean): void => a.setSlimness(Math.min(1, Math.max(0, v)), transient);
  const preset = sectionPresetOf(build);
  const set = (patch: Partial<Chassis>, transient = false): void => a.setChassis(patch, transient);
  const noFeet = shape.feetHeight === 0;
  // round 12 (R10-7): the tiles name what the model draws: pucks, end caps or blocks under a round foot style
  const feetNow = feetWords(chassis);
  const feetKind: FeetDrawn = feetNow.drawn;
  const roundWords = roundFeetWords(chassis);
  const legsOn = chassis.tilt > 0 && support.kind === 'legs';
  const ends: 'plain' | 'rails' | 'handles' = shape.endCaps === 'none' ? 'plain' : shape.endCaps;
  const cheeks = chassis.sideCheeks !== 'none';
  const slimTiles: Array<[string, number, string]> = base === 'turntable'
    ? [['Thin', 1, 'Light, modern'], ['Classic', 0.6, 'The usual plinth'], ['Heavy', 0.15, 'Steady as a rock']]
    : [['Slim', 1, 'As slim as the parts allow'], ['Standard', 0.65, 'Most gear'], ['Chunky', 0.2, 'Club tank']];
  const heightAt = (v: number): number => Math.round(slimMax - (slimMax - slimMin) * v);
  // LINK13: where the raised band's edge can end without cutting a part, and what it cuts now (a loaded build)
  const bandAt = shape.raised ? bandStops(build, resolved) : [];
  const bandCut = bandCuts(resolved).map((m) => partName(m.def.name));

  const groups: Record<BodyGroup, ReactNode> = {
    size: (
      <Group key="size" id="size" view="top" {...copy.words.size}>
        <SizeDiagram r={resolved} />
        <p className="fit-line" data-ok={fit.spare >= 0} role="status">
          <span className="fit-mark" aria-hidden="true">{fit.spare >= 0 ? <IconCheck size={12} /> : '!'}</span>
          {!fit.any ? 'No parts yet: any size works.' : fit.spare >= 0 ? `Fits your parts, with ${fit.spare} mm to spare at the tightest edge.` : `Too small: your parts hang over the edge by ${-fit.spare} mm.`}
        </p>
        <P k="width"><Slider label="Width" value={Math.round(chassis.width)} min={SIZE_LIMITS.width[0]} max={SIZE_LIMITS.width[1]} step={5} unit="mm" onChange={(v, t) => set({ width: v }, t)} /></P>
        <P k="depth"><Slider label="Depth" value={Math.round(chassis.depth)} min={SIZE_LIMITS.depth[0]} max={SIZE_LIMITS.depth[1]} step={5} unit="mm" onChange={(v, t) => set({ depth: v }, t)} /></P>
        <div className="pill-row" data-param="size">
          <button type="button" className="btn btn-small btn-fill" onClick={fitBodyWithToast}><IconFit size={15} />Fit to parts</button>
          <button type="button" className="btn btn-small btn-fill" onClick={autoArrangeWithToast}><IconSparkle size={15} />Auto-arrange</button>
        </div>
      </Group>
    ),
    slim: (
      <Group key="slim" id="slim" view="side" {...copy.words.slim}>
        <PicTiles
          label={base === 'turntable' ? 'Plinth' : 'Profile'} param="slim"
          options={slimTiles.map(([label, v, hint]) => ({ value: v, label, hint: `${hint} · ${heightAt(v)} mm`, art: <SideArt h={7 + (1 - v) * 20} />, on: Math.abs(slim - v) < 0.08 }))}
          onPick={(v) => setSlim(v, false)}
        />
        <div className="body-control slim-slider" data-param="slimness">
          {/* the slider reads left to right as slim to chunky; core counts the other way (1 = slim) */}
          <Slider label={`${copy.slimEnds[0]} to ${copy.slimEnds[1].toLowerCase()}`} value={Math.round((1 - slim) * 100)} min={0} max={100} step={1} unit="%" onChange={(v, t) => setSlim(1 - v / 100, t)} />
          <div className="slider-ends" aria-hidden="true"><span>{copy.slimEnds[0]}</span><span>{copy.slimEnds[1]}</span></div>
        </div>
        <p className="body-note">It can go down to {slimMin} mm: {needs.reason} {/s$/.test(needs.reason.trim()) ? 'need' : 'needs'} that much room.</p>
        <P k="height"><Slider label="Exact height" help="The shell only: feet and controls come on top." value={Math.round(chassis.height)} min={SIZE_LIMITS.height[0]} max={SIZE_LIMITS.height[1]} step={1} unit="mm" onChange={(v, t) => set({ height: v }, t)} /></P>
      </Group>
    ),
    tilt: (
      <Group key="tilt" id="tilt" view="side" {...copy.words.tilt}>
        <TiltDiagram chassis={chassis} />
        <PicTiles
          label="Slope" param="tiltPreset" value={chassis.tilt}
          options={[
            { value: 0, label: 'Flat', hint: 'Level on the table', art: <SideArt h={12} /> },
            { value: Math.min(5, tiltMax), label: 'Gentle', hint: '5 degrees', art: <SideArt h={12} deg={5} support="legs" /> },
            { value: Math.min(10, tiltMax), label: 'Steep', hint: '10 degrees', art: <SideArt h={12} deg={10} support="legs" /> },
          ].filter((o, i, all) => all.findIndex((x) => x.value === o.value) === i)}
          onPick={(v) => set({ tilt: v })}
        />
        <P k="tilt"><Slider label="Tilt" help={tiltMax < 15 ? `Up to ${tiltMax}° on a body this deep and tall.` : 'The back edge rises, the front edge stays down.'} value={chassis.tilt} min={0} max={Math.max(0.5, tiltMax)} step={0.5} unit="°" onChange={(v, t) => set({ tilt: v }, t)} /></P>
        {chassis.tilt > 0 && (
          <PicTiles
            label="Held up by" param="rearLegs" value={support.kind} help={support.held ? `The back stands ${Math.round(support.height)} mm off the table.` : 'Nothing holds the slope: it only suits a slanted stand.'}
            options={[
              { value: 'legs', label: 'Rear legs', hint: 'Two fold-out legs', art: <SideArt h={12} deg={8} support="legs" /> },
              { value: 'wedge', label: 'Wedge', hint: 'One block, full width', art: <SideArt h={12} deg={8} support="wedge" /> },
              { value: 'none', label: 'Nothing', hint: 'For a slanted stand', art: <SideArt h={12} deg={8} support="none" /> },
            ]}
            onPick={(v) => set({ rearLegs: v })}
          />
        )}
      </Group>
    ),
    feet: (
      <Group key="feet" id="feet" view="front-low" {...copy.words.feet}>
        <PicTiles
          label="Feet" param="feet rearLegs legs"
          options={[
            { value: 'none', label: 'None', hint: 'Sits on the table', art: <FeetArt kind="none" />, on: feetKind === 'none' },
            { value: 'round', label: roundWords.label, hint: roundWords.hint, art: <FeetArt kind={roundWords.drawn} />, on: feetKind === 'round' || feetKind === 'puck' || feetKind === 'caps' || feetKind === 'blocks' },
            { value: 'wedge', label: 'Wedge', hint: 'Wide and grippy', art: <FeetArt kind="wedge" />, on: feetKind === 'wedge' },
            { value: 'tall', label: 'Tall', hint: 'Slim legs', art: <FeetArt kind="tall" />, on: feetKind === 'tall' },
            { value: 'legs', label: 'Rear legs', hint: legsOn ? 'Holding the slope' : 'Prop the back up', art: <FeetArt kind={feetKind === 'none' ? 'round' : feetKind} legs />, on: legsOn },
          ]}
          onPick={(v) => {
            if (v === 'legs') set(legsOn ? { tilt: 0 } : { rearLegs: 'legs', tilt: chassis.tilt > 0 ? chassis.tilt : Math.min(6, tiltMax) });
            else if (v === 'none') set({ feetHeight: 0 });
            else set({ feet: v as Chassis['feet'], feetHeight: noFeet ? (v === 'tall' ? 14 : 4) : v === 'tall' && shape.feetHeight < 10 ? 14 : shape.feetHeight });
          }}
        />
        <P k="feetHeight"><Slider label="Feet height" help="How far the body sits off the table." value={shape.feetHeight} min={0} max={30} step={1} unit="mm" onChange={(v, t) => set({ feetHeight: v }, t)} /></P>
      </Group>
    ),
    rear: (
      <Group key="rear" id="rear" view="side" {...copy.words.rear}>
        <PicTiles
          label="Shape" param="rearRise rearRiseShape" value={shape.raised ? shape.rearRiseShape : 'none'}
          options={[
            { value: 'none', label: 'None', hint: 'One flat top', art: <SideArt h={12} /> },
            { value: 'wedge', label: 'Ramp', hint: 'Slopes up to the back', art: <SideArt h={12} rear="wedge" /> },
            { value: 'step', label: 'Step', hint: 'A raised shelf', art: <SideArt h={12} rear="step" /> },
          ]}
          // LINK13: Ramp and Step start at the first stop (an edge in a gap between rows of parts); the store snaps it
          onPick={(v) => (v === 'none' ? a.setRaisedRear({ rise: 0 }) : a.setRaisedRear({ shape: v as 'wedge' | 'step', rise: shape.rearRise || 18, depth: shape.raised ? shape.rearRiseDepth : firstBandStop(build, resolved) }))}
        />
        {shape.raised && (
          <>
            <P k="rearRiseHeight"><Slider label="How much higher" value={Math.round(shape.rearRise)} min={2} max={80} step={1} unit="mm" onChange={(v, t) => a.setRaisedRear({ rise: v }, t)} /></P>
            {bandCut.length > 0 && <p className="body-note" role="status">The band's edge runs through the {bandCut[0]}. Pick where it ends{mode === 'advanced' ? ': the ticks are the gaps between rows of parts' : ''}.</p>}
            {mode === 'advanced' && bandAt.length > 0 ? (
              <P k="rearRiseDepth">
                <BandSlider value={shape.rearRiseDepth} stops={bandAt} r={resolved} help="It snaps to the gaps between rows of parts. Hold it between two for a moment to keep it there." />
                <BandTicks stops={bandAt} now={shape.rearRiseDepth} onPick={(v) => a.setRaisedRear({ depth: v })} />
              </P>
            ) : mode === 'advanced' || bandAt.length === 0 ? (
              <P k="rearRiseDepth">
                <Slider label="How far forward" help={bandAt.length ? 'It stops in the gaps between rows of parts, so it never runs through one.' : 'Every edge here runs through a part: move the parts or pick None.'} value={Math.round(shape.rearRiseDepth * 100)} min={10} max={60} step={1} unit="%" onChange={(v, t) => a.setRaisedRear({ depth: v / 100 }, t)} />
                <BandTicks stops={bandAt} now={shape.rearRiseDepth} onPick={(v) => a.setRaisedRear({ depth: v })} />
              </P>
            ) : (
              <PicTiles
                label="What sits on the band" param="rearRiseDepth"
                options={bandAt.map((st) => ({ value: st.share, label: st.label, hint: st.hint, art: <BandArt share={st.share} />, on: Math.abs(st.share - shape.rearRiseDepth) < 0.0006 }))}
                onPick={(v) => a.setRaisedRear({ depth: v })}
              />
            )}
          </>
        )}
      </Group>
    ),
    ends: (
      <Group key="ends" id="ends" view="front-low" {...copy.words.ends}>
        <PicTiles
          label="Left and right end" param="endCaps sideCheeks"
          options={[
            { value: 'plain', label: 'Plain', hint: 'Just the shell', art: <EndsArt kind="plain" />, on: ends === 'plain' && !cheeks },
            { value: 'rails', label: 'Rails', hint: base === 'mixer' ? 'Read as rack ears' : 'Black end rails', art: <EndsArt kind="rails" />, on: ends === 'rails' },
            { value: 'handles', label: 'Handles', hint: 'Grab and go', art: <EndsArt kind="handles" />, on: ends === 'handles' },
            { value: 'cheeks', label: 'Wood cheeks', hint: 'Warm side panels', art: <EndsArt kind="cheeks" />, on: cheeks },
          ]}
          onPick={(v) => {
            if (v === 'plain') set({ endCaps: 'none', sideCheeks: 'none' });
            else if (v === 'cheeks') set({ sideCheeks: cheeks ? 'none' : 'wood' });
            else set({ endCaps: ends === v ? 'none' : (v as 'rails' | 'handles') });
          }}
        />
        {cheeks && <p className="body-note">Cheek material and colour are in Finish.</p>}
      </Group>
    ),
    corners: (
      <Group key="corners" id="corners" view="top" {...copy.words.corners}>
        <PicTiles
          label="Corners" param="corners"
          options={[
            { value: 2, label: 'Sharp', hint: 'Like a rack unit', art: <CornerArt r={1} />, on: chassis.corner <= 4 },
            { value: 10, label: 'Soft', hint: 'Easy on the wrists', art: <CornerArt r={5} />, on: chassis.corner > 4 && chassis.corner <= 15 },
            { value: 24, label: 'Round', hint: 'Friendly and bold', art: <CornerArt r={11} />, on: chassis.corner > 15 },
          ]}
          onPick={(v) => set({ corner: v })}
        />
        <P k="corner"><Slider label="Corner radius" value={chassis.corner} min={0} max={40} step={1} unit="mm" onChange={(v, t) => set({ corner: v }, t)} /></P>
        {mode === 'advanced' && (
          <P k="bevel"><Slider label="Top edge chamfer" help="A small cut along the top edges makes a slim body look slimmer." value={Math.round(Number(chassis.bevel ?? 0))} min={BEVEL_LIMITS[0]} max={BEVEL_LIMITS[1]} step={1} unit="mm" onChange={(v, t) => set({ bevel: v }, t)} /></P>
        )}
      </Group>
    ),
    panels: (
      <Group key="panels" id="panels" view="top" {...copy.words.panels}>
        <PicTiles
          label="Top panels" param="sections" value={preset === 'custom' ? undefined : preset}
          help={preset === 'custom' ? `This body has its own ${shape.sections.length} panels. Picking a preset replaces them.` : undefined}
          options={SECTION_PRESETS.map((k) => ({ value: k.id, label: k.label, hint: base === 'controller' ? k.hint : k.hint.replace('Deck, mixer, deck', 'Left, middle, right').replace('both deck panels', 'the two outer panels'), art: <PanelsArt kind={PRESET_ART[k.id]} /> }))}
          onPick={(v) => a.setSectionPreset(v)}
        />
      </Group>
    ),
  };

  return <div className="body-chapter">{copy.order.map((g) => groups[g])}</div>;
}
