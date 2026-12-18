import { useEffect, useMemo, useState } from 'react';
import { createPortal } from 'react-dom';
import type { ReactNode } from 'react';
import { AnimatePresence, motion } from 'framer-motion';
import { priceBuild } from '../../core/pricing/engine';
import { resolveBuild } from '../../core/resolve';
import { useBuilder } from '../../core/store';
import { TEMPLATES, buildFromTemplate } from '../../core/templates';
import type { TemplateInfo } from '../../core/templates';
import type { BaseKind, Build } from '../../core/types';
import { Section, StepTitle } from '../controls/Section';
import { ArtController, ArtMixer, ArtPlayer } from '../icons';
import { GearPicker } from '../library/GearPicker';
import { ArtAddon, ArtTurntable } from '../library/art';
import { usd, useUi } from '../uiState';
import { Segmented } from '../controls/Tiles';
import { LoadNotes } from '../LoadCode';
import { flowFor } from '../guide/flows';
import { focusStage } from '../guide/focus';

const BASES: Array<{ id: BaseKind; name: string; blurb: string; art: ReactNode }> = [
  { id: 'controller', name: 'Controller', blurb: 'All-in-one surface for a laptop or tablet', art: <ArtController className="base-art" /> },
  { id: 'player', name: 'Player', blurb: 'Club-style media player, one deck', art: <ArtPlayer className="base-art" /> },
  { id: 'mixer', name: 'Mixer', blurb: 'The centre of a modular setup', art: <ArtMixer className="base-art" /> },
  { id: 'turntable', name: 'Turntable', blurb: 'Plays vinyl, with a platter and a tonearm', art: <ArtTurntable className="base-art" /> },
  { id: 'addon', name: 'Add-on', blurb: 'Pads or effects to sit beside your setup', art: <ArtAddon className="base-art" /> },
];

/** "From $960" per starting point. Priced once per template with the real engine, then kept for the session. */
const fromCache = new Map<string, string>();
function fromPrice(t: TemplateInfo): string {
  let label = fromCache.get(t.id);
  if (label === undefined) {
    try {
      label = `From ${usd(priceBuild(resolveBuild(buildFromTemplate(t.base, t.id))).total)}`;
    } catch {
      label = '';
    }
    fromCache.set(t.id, label);
  }
  return label;
}

interface Pending { base: BaseKind; templateId?: string; label: string }

/** JSON with sorted keys, so two builds made along different paths still compare equal. */
function stable(v: unknown): string {
  if (Array.isArray(v)) return `[${v.map(stable).join(',')}]`;
  if (v && typeof v === 'object') {
    const o = v as Record<string, unknown>;
    return `{${Object.keys(o).filter((k) => o[k] !== undefined).sort().map((k) => `${JSON.stringify(k)}:${stable(o[k])}`).join(',')}}`;
  }
  return JSON.stringify(typeof v === 'number' ? Math.round(v * 100) / 100 : v) ?? 'null';
}
/** Everything the user can change, without the random ids. */
const fingerprint = (b: Build): string => stable({
  ...b, id: '', modules: b.modules.map((m) => ({ ...m, id: '' })), engravings: b.engravings.map((e) => ({ ...e, id: '' })),
});
/** True while the build is still exactly the starting point it came from: replacing it loses nothing, so nothing is asked. */
export function isUntouched(build: Build): boolean {
  try {
    // a layout loaded from the real-gear list and not changed since: nothing of the user's to lose either
    if (build.inspiredBy && gearLoaded === fingerprint(build)) return true;
    return fingerprint(buildFromTemplate(build.base, build.templateId)) === fingerprint(build);
  } catch {
    return false;
  }
}

/** Fingerprint of the build as it was right after a real-gear layout was loaded. */
let gearLoaded = '';
export const noteGearLoaded = (): void => { gearLoaded = fingerprint(useBuilder.getState().build); };

const isPhone = (): boolean => typeof window !== 'undefined' && window.matchMedia('(max-width: 719.98px)').matches;

/**
 * A new base arrives with a gentle turn: the camera swings to the front of the unit and settles back on the
 * whole-unit view, so the person sees what they just picked from two sides. No turn when less motion is asked for.
 */
function previewTurn(): void {
  if (typeof window === 'undefined' || window.matchMedia('(prefers-reduced-motion: reduce)').matches) { focusStage(null); return; }
  const { width, height } = useBuilder.getState().build.chassis;
  focusStage({ rect: { x: 0, y: 0, w: width, h: height }, face: 'front', pad: 90 }, { delay: 80 });
  window.setTimeout(() => { if (useBuilder.getState().step === 'base') focusStage(null); }, 950);
}

export default function BaseStep() {
  const base = useBuilder((s) => s.build.base);
  const templateId = useBuilder((s) => s.build.templateId);
  const startBuild = useBuilder((s) => s.newBuild);
  const newBuild = (b: BaseKind, t?: string): void => { startBuild(b, t); previewTurn(); };
  // the guide promise under the cards follows the card under the pointer or the keyboard, then falls back to the choice
  const [peek, setPeek] = useState<BaseKind | null>(null);
  const flow = flowFor(peek ?? base);
  const flowName = BASES.find((b) => b.id === (peek ?? base))?.name.toLowerCase() ?? 'build';
  const [pending, setPending] = useState<Pending | null>(null);
  const [sheet, setSheet] = useState(false);

  const start = (next: Pending) => {
    // ask only when there is real work to lose: the build differs from the starting point it came from
    if (isUntouched(useBuilder.getState().build)) { setPending(null); newBuild(next.base, next.templateId); return; }
    setSheet(isPhone());
    setPending(next);
  };
  useEffect(() => {
    if (!pending) return;
    const onKey = (e: KeyboardEvent) => { if (e.key === 'Escape') setPending(null); };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [pending]);
  const question = pending && (
    <div className="confirm-inner">
      <div>
        <p className="confirm-title">Replace your current build?</p>
        <p className="confirm-text">Starting {pending.label} clears “{useBuilder.getState().build.name}”, the build you have now. You can undo it afterwards.</p>
      </div>
      <div className="button-row">
        <button type="button" className="btn btn-small btn-fill" onClick={() => setPending(null)}>Keep my build</button>
        <button type="button" className="btn btn-small btn-primary" onClick={() => { newBuild(pending.base, pending.templateId); setPending(null); }}>Replace</button>
      </div>
    </div>
  );
  // a build that came from a real unit opens on the gear list, any other on the ready-made layouts
  const inspired = useBuilder((s) => Boolean(s.build.inspiredBy));
  const [source, setSource] = useState<'templates' | 'gear'>(() => (inspired ? 'gear' : 'templates'));
  const templates = useMemo(
    () => TEMPLATES.filter((t) => t.base === base).map((t) => ({ ...t, from: fromPrice(t) })),
    [base],
  );

  const shown = templates.length > 0 ? source : 'gear';
  return (
    <>
      <StepTitle lead="Start." tail="Which kind of gear?" sub="Every part can go on any base, so pick the one closest to how you play." />

      <div className="base-cards" role="group" aria-label="Base" data-count={BASES.length}>
        {BASES.map((b) => (
          <button
            key={b.id} type="button" className="base-card" aria-pressed={b.id === base}
            onClick={() => { if (b.id !== base) start({ base: b.id, label: `a new ${b.name.toLowerCase()}` }); }}
            onPointerEnter={(e) => { if (e.pointerType === 'mouse') setPeek(b.id); }} onPointerLeave={() => setPeek(null)}
            onFocus={() => setPeek(b.id)} onBlur={() => setPeek(null)}
            aria-describedby="base-promise"
          >
            <span className="base-art-wrap">{b.art}</span>
            <span className="base-name">{b.name}</span>
            <span className="base-blurb">{b.blurb}</span>
          </button>
        ))}
      </div>

      <div className="base-promise" id="base-promise">
        <div>
          <strong>Next, the guide for your {flowName}.</strong> {flow.promise}
          <div className="base-promise-steps" aria-hidden="true">
            {flow.chapters.map((c, i) => <span key={c.id} className="base-promise-step"><span className="num">{i + 1}</span>{c.title}</span>)}
          </div>
        </div>
      </div>

      <AnimatePresence initial={false}>
        {pending && !sheet && (
          <motion.div
            className="confirm" role="alertdialog" aria-label="Replace current build" initial={{ height: 0, opacity: 0 }} animate={{ height: 'auto', opacity: 1 }} exit={{ height: 0, opacity: 0 }}
            // the question opens under the cards: bring all of it into view, or the tap looks dead on a short window
            onAnimationComplete={(def) => { if (typeof def === 'object' && def !== null && 'opacity' in def && def.opacity === 1) document.querySelector('.confirm')?.scrollIntoView({ block: 'center', behavior: 'smooth' }); }}
          >
            {question}
          </motion.div>
        )}
      </AnimatePresence>
      {/* on a phone the question is a sheet at the bottom of the screen, so all of it is visible wherever the tap was */}
      {pending && sheet && createPortal(
        <div className="confirm-layer" onClick={(e) => { if (e.target === e.currentTarget) setPending(null); }}>
          <div className="confirm confirm-sheet" role="alertdialog" aria-modal="true" aria-label="Replace current build">{question}</div>
        </div>,
        document.body,
      )}

      {/* UI16 (D-10): one decision at a time: ready-made layouts OR real gear, behind one segmented control, so the step
          fits in one screen; and a build code from before opens from here too (SF-5) */}
      <div className="start-source">
        <Segmented
          id="start-source" label="Begin from" value={source} onChange={(v: string) => setSource(v === 'gear' ? 'gear' : 'templates')}
          options={templates.length > 0
            ? [{ value: 'templates', label: 'Starting points' }, { value: 'gear', label: 'Gear you know' }]
            : [{ value: 'gear', label: 'Gear you know' }]}
        />
        <button type="button" className="link start-load" onClick={() => useUi.getState().setLoadOpen(true)}>Have a build code? Load it</button>
      </div>
      <LoadNotes />

      {templates.length > 0 && shown === 'templates' && (
        <Section title="Starting points" hint="Pick a layout to begin with, then change anything. Prices are estimates.">
          <div className="tiles model-rows" id="starting-points" role="group" aria-label="Starting points" data-cols={1} style={{ ['--cols' as string]: 1 }}>
            {templates.map((t) => (
              <button
                key={t.id} type="button" className="tile model-row" aria-pressed={t.id === templateId}
                onClick={() => start({ base, templateId: t.id, label: `from “${t.name}”` })}
              >
                <span className="tile-label">{t.name}</span>
                <span className="tile-hint">{t.blurb}</span>
                {t.from && <span className="tile-meta num">{t.from}</span>}
              </button>
            ))}
          </div>
        </Section>
      )}

      {shown === 'gear' && (
        <Section title="Start from gear you know" hint="Pick a real unit and we lay out something similar for you to change. Sizes and positions are approximations.">
          <GearPicker onLoaded={() => { noteGearLoaded(); previewTurn(); }} />
        </Section>
      )}
    </>
  );
}
