import { Component, Suspense, lazy, useEffect, useMemo, useState } from 'react';
import type { ReactNode } from 'react';
import { AnimatePresence, motion } from 'framer-motion';
import { useBuilder } from '../core/store';
import { buildFromTemplate } from '../core/templates';
import type { Build } from '../core/types';
import { usePlay } from '../play/store';
import { PartDragLayer, StageDropState } from './dragPart';
import Toolbar from './Toolbar';
import { capital, useTapWord } from './pointerWords';
import { BAR_QUERY, useMedia, useUi } from './uiState';
import { PlacementLayer } from './guide/Placement';
import { useGuide } from './guide/state';

const loadStage = () => import('../three/Stage');
let Stage = lazy(loadStage);

const Placeholder = () => <div className="stage-placeholder">Loading the 3D view</div>;

/** Keeps the options panel usable whatever the 3D stage does. Retries a few times, and offers a manual reload. */
class StageBoundary extends Component<{ children: ReactNode; onReload(): void }, { failed: boolean; tries: number }> {
  state = { failed: false, tries: 0 };
  timer = 0;

  static getDerivedStateFromError() {
    return { failed: true };
  }

  componentDidCatch() {
    if (this.state.tries >= 3) return;
    this.timer = window.setTimeout(this.retry, 4000);
  }

  componentWillUnmount() {
    window.clearTimeout(this.timer);
  }

  retry = () => {
    window.clearTimeout(this.timer);
    this.props.onReload();
    this.setState((s) => ({ failed: false, tries: s.tries + 1 }));
  };

  reload = () => {
    window.clearTimeout(this.timer);
    this.props.onReload();
    this.setState({ failed: false, tries: 0 });
  };

  render() {
    if (!this.state.failed) return this.props.children;
    return (
      <div className="stage-placeholder">
        <p>The 3D view stopped. Your build is safe.</p>
        <button type="button" className="btn btn-small btn-fill stage-reload" onClick={this.reload}>Reload 3D view</button>
      </div>
    );
  }
}

function BuildNameField({ name }: { name: string }) {
  const setName = useBuilder((s) => s.setName);
  const [draft, setDraft] = useState(name);
  const commit = () => {
    const next = draft.trim();
    if (next && next !== name) setName(next); else setDraft(name);
  };
  return (
    // the hidden copy of the text (css ::after) sizes the field exactly, so "(edited)" sits right after the name
    <span className="build-name-fit" data-value={draft}>
      <input
        className="build-name" aria-label="Build name" value={draft} maxLength={40} spellCheck={false} size={1}
        onChange={(e) => setDraft(e.target.value)}
        onBlur={commit}
        onKeyDown={(e) => { if (e.key === 'Enter') e.currentTarget.blur(); }}
      />
    </span>
  );
}

/** Keyed by the stored name so undo, redo and new builds reset the field. */
function BuildName() {
  const name = useBuilder((s) => s.build.name);
  return <BuildNameField key={name} name={name} />;
}

/* ---- "(edited)": has the build changed since it was started from a template or a real unit? ---- */
const stable = (v: unknown): string => {
  if (Array.isArray(v)) return `[${v.map(stable).join(',')}]`;
  if (v && typeof v === 'object') {
    const o = v as Record<string, unknown>;
    return `{${Object.keys(o).filter((k) => o[k] !== undefined).sort().map((k) => `${k}:${stable(o[k])}`).join(',')}}`;
  }
  return JSON.stringify(typeof v === 'number' ? Math.round(v * 100) / 100 : v) ?? 'null';
};
/** Everything the user can change except the name, without the random ids. */
const fingerprint = (b: Build): string => stable({
  ...b, id: '', name: '', modules: b.modules.map((m) => ({ ...m, id: '' })), engravings: b.engravings.map((e) => ({ ...e, id: '' })),
});
/** Starting points seen so far, by origin: one fingerprint each, worked out once. */
const origins = new Map<string, string | null>();
let firstBuildSeen = false;

function useEdited(build: Build): boolean {
  const key = build.inspiredBy ? `lib:${build.inspiredBy.id}` : build.templateId ? `tpl:${build.base}:${build.templateId}` : '';
  const [, bump] = useState(0);
  const print = useMemo(() => (key ? fingerprint(build) : ''), [key, build]);
  if (key && !origins.has(key)) {
    if (!build.inspiredBy) {
      // a built-in template: build it once and keep its fingerprint
      try { origins.set(key, fingerprint(buildFromTemplate(build.base, build.templateId))); } catch { origins.set(key, null); }
    } else if (firstBuildSeen) {
      // a real unit picked just now: this is the starting point
      origins.set(key, print);
    } else {
      // restored from the last visit, possibly already changed: look the starting point up once (effect below)
      origins.set(key, null);
    }
  }
  firstBuildSeen = true;
  const libId = build.inspiredBy?.id;
  useEffect(() => {
    if (!libId || origins.get(`lib:${libId}`) != null) return;
    let live = true;
    import('../core/library').then((lib) => lib.buildFromLibrary(libId)).then((b) => {
      if (origins.get(`lib:${libId}`) == null) origins.set(`lib:${libId}`, fingerprint(b));
      if (live) bump((n) => n + 1);
    }).catch(() => { /* unknown starting point: say nothing */ });
    return () => { live = false; };
  }, [libId]);
  const origin = key ? origins.get(key) : null;
  return origin != null && origin !== print;
}

/** The real unit a build follows, in words only (no logos): never presented as the unit itself. */
function basedOn(o: NonNullable<Build['inspiredBy']>): string {
  const brand = (o.brand ?? '').trim(), model = (o.model ?? '').trim();
  // some models already carry the brand ("Pioneer DJ DDJ-400"): say it once
  const unit = model.toLowerCase().startsWith(brand.toLowerCase()) ? model : `${brand} ${model}`.trim();
  return `Based on the ${unit}${o.approximate ? ' · our own approximation' : ''}`;
}

/** Title block: wordmark, the build name (with "(edited)" once it has changed), and the real unit it follows, if any. */
function StageTitle() {
  const build = useBuilder((s) => s.build);
  const edited = useEdited(build);
  const origin = build.inspiredBy;
  return (
    <div className="stage-brand">
      <span className="wordmark eyebrow">Custom DJ Gear</span>
      <div className="build-title">
        <BuildName />
        {edited && <span className="build-edited">(edited)</span>}
      </div>
      {origin && <p className="stage-origin" title={basedOn(origin)}>{basedOn(origin)}</p>}
    </div>
  );
}

export default function StageArea() {
  const [touched, setTouched] = useState(false);
  const club = useBuilder((s) => s.stage === 'club');
  const playing = usePlay((s) => s.enabled);
  const [attempt, setAttempt] = useState(0);
  const bar = useMedia(BAR_QUERY);
  const collapsed = useUi((s) => s.stageCollapsed);
  const tap = useTapWord();
  const placing = useGuide((s) => Boolean(s.placing));
  // any press on the model wakes it: the first one hides the hint, and on a phone a slim strip grows back
  const touch = touched && !collapsed ? undefined : () => { setTouched(true); if (collapsed) useUi.getState().expandStage(); };
  // a failed lazy import stays failed, so a reload needs a fresh one
  const reload = () => { Stage = lazy(loadStage); setAttempt((n) => n + 1); };
  return (
    <>
    <div className="stage" data-club={club} data-collapsed={collapsed} data-placing={placing || undefined} onPointerDownCapture={touch} onWheelCapture={touch}>
      <div
        className="stage-canvas" role="application" tabIndex={0}
        aria-label={`3D model of your build. Drag to turn it, scroll or pinch to zoom, ${tap} a part to select it. With a part selected: arrow keys move it 2 mm at a time (10 mm with Shift), R rotates it, Delete removes it, Escape lets go.`}
      >
        <StageBoundary onReload={reload}>
          <Suspense fallback={<Placeholder />}>
            <Stage key={attempt} />
          </Suspense>
        </StageBoundary>
      </div>
      {/* the title block and the play-mode note share one wrapping row, so the note can never sit on the name */}
      <div className="stage-top">
        <StageTitle />
        <AnimatePresence>
          {playing && (
            <motion.div
              key="play" className="play-pill" role="status"
              initial={{ opacity: 0, y: -8 }} animate={{ opacity: 1, y: 0 }} exit={{ opacity: 0, y: -8 }}
            >
              <span className="play-pill-title"><span className="play-dot" />Play mode: {tap} the controls. Sound on.</span>
              <span className="play-pill-hint">Play, cue, pads, faders, crossfader, jog</span>
            </motion.div>
          )}
        </AnimatePresence>
      </div>
      <p className="stage-hint" data-hidden={touched || playing || placing}>Drag to orbit · {tap === 'tap' ? 'Pinch' : 'Scroll'} to zoom · {capital(tap)} a part, then drag to move it</p>
      {!bar && <Toolbar />}
      <StageDropState />
      <PartDragLayer />
      {/* Engrave step: one tap on the model places a new engraving */}
      <PlacementLayer />
    </div>
    {bar && <Toolbar bar />}
    </>
  );
}
