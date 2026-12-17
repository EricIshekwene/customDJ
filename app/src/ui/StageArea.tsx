import { Component, Suspense, lazy, useState } from 'react';
import type { ReactNode } from 'react';
import { useBuilder } from '../core/store';
import Toolbar from './Toolbar';

const Stage = lazy(() => import('../three/Stage'));

const Placeholder = () => <div className="stage-placeholder">3D preview loading</div>;

/** Keeps the options panel usable whatever the 3D stage does. Retries a few times in case it recovers. */
class StageBoundary extends Component<{ children: ReactNode }, { failed: boolean; tries: number }> {
  state = { failed: false, tries: 0 };
  timer = 0;

  static getDerivedStateFromError() {
    return { failed: true };
  }

  componentDidCatch() {
    if (this.state.tries >= 3) return;
    this.timer = window.setTimeout(() => this.setState((s) => ({ failed: false, tries: s.tries + 1 })), 4000);
  }

  componentWillUnmount() {
    window.clearTimeout(this.timer);
  }

  render() {
    return this.state.failed ? <Placeholder /> : this.props.children;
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
  const touch = touched ? undefined : () => setTouched(true);
  return (
    <div className="stage" data-club={club} onPointerDownCapture={touch} onWheelCapture={touch}>
      <div className="stage-canvas">
        <StageBoundary>
          <Suspense fallback={<Placeholder />}>
            <Stage />
          </Suspense>
        </StageBoundary>
      </div>
      <div className="stage-brand">
        <span className="wordmark">Custom DJ Gear</span>
        <BuildName />
      </div>
      <p className="stage-hint" data-hidden={touched}>Drag to orbit · Scroll to zoom · Drag a part to move it</p>
      <Toolbar />
    </div>
  );
}
