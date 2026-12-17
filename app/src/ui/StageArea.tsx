import { Component, Suspense, lazy, useState } from 'react';
import type { ReactNode } from 'react';
import { AnimatePresence, motion } from 'framer-motion';
import { useBuilder } from '../core/store';
import { usePlay } from '../play/store';
import { PartDragLayer, StageDropState } from './dragPart';
import Toolbar from './Toolbar';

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
    <input
      className="build-name" aria-label="Build name" value={draft} maxLength={40} spellCheck={false}
      size={Math.max(6, draft.length + 1)}
      onChange={(e) => setDraft(e.target.value)}
      onBlur={commit}
      onKeyDown={(e) => { if (e.key === 'Enter') e.currentTarget.blur(); }}
    />
  );
}

/** Keyed by the stored name so undo, redo and new builds reset the field. */
function BuildName() {
  const name = useBuilder((s) => s.build.name);
  return <BuildNameField key={name} name={name} />;
}

export default function StageArea() {
  const [touched, setTouched] = useState(false);
  const club = useBuilder((s) => s.stage === 'club');
  const playing = usePlay((s) => s.enabled);
  const [attempt, setAttempt] = useState(0);
  const touch = touched ? undefined : () => setTouched(true);
  // a failed lazy import stays failed, so a reload needs a fresh one
  const reload = () => { Stage = lazy(loadStage); setAttempt((n) => n + 1); };
  return (
    <div className="stage" data-club={club} onPointerDownCapture={touch} onWheelCapture={touch}>
      <div className="stage-canvas">
        <StageBoundary onReload={reload}>
          <Suspense fallback={<Placeholder />}>
            <Stage key={attempt} />
          </Suspense>
        </StageBoundary>
      </div>
      <div className="stage-brand">
        <span className="wordmark eyebrow">Custom DJ Gear</span>
        <BuildName />
      </div>
      <AnimatePresence>
        {playing && (
          <motion.div
            key="play" className="play-pill" role="status"
            initial={{ opacity: 0, y: -8 }} animate={{ opacity: 1, y: 0 }} exit={{ opacity: 0, y: -8 }}
          >
            <span className="play-pill-title"><span className="play-dot" />Play mode: click the controls. Sound on.</span>
            <span className="play-pill-hint">Play, cue, pads, faders, crossfader, jog</span>
          </motion.div>
        )}
      </AnimatePresence>
      <p className="stage-hint" data-hidden={touched || playing}>Drag to orbit · Scroll to zoom · Click a part, then drag to move it</p>
      <Toolbar />
      <StageDropState />
      <PartDragLayer />
    </div>
  );
}
