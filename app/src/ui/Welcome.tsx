import { useState } from 'react';
import type { ReactNode } from 'react';
import { AnimatePresence, motion } from 'framer-motion';
import { useBuilder } from '../core/store';
import type { BaseKind } from '../core/types';
import { ArtController, ArtMixer, ArtPlayer, IconClose } from './icons';
import { SLOW } from './uiState';

const KEY = 'gear-builder.welcome.v1';

function wasDismissed(): boolean {
  try { return localStorage.getItem(KEY) === '1'; } catch { return false; }
}
function rememberDismissal(): void {
  try { localStorage.setItem(KEY, '1'); } catch { /* storage may be unavailable */ }
}

const STARTS: Array<{ id: BaseKind; name: string; line: string; art: ReactNode }> = [
  { id: 'controller', name: 'Controller', line: 'All-in-one, for a laptop or tablet', art: <ArtController className="welcome-art" /> },
  { id: 'player', name: 'Player', line: 'Club-style deck, plays on its own', art: <ArtPlayer className="welcome-art" /> },
  { id: 'mixer', name: 'Mixer', line: 'The centre of a modular setup', art: <ArtMixer className="welcome-art" /> },
];

/** First-visit card. Floats centred over the stage on desktop, sits under it on small screens. Never blocks the app. */
export default function Welcome() {
  const [open, setOpen] = useState(() => !wasDismissed());
  const dismiss = () => { rememberDismissal(); setOpen(false); };
  const seeStartingPoints = () => {
    dismiss();
    useBuilder.getState().setStep('base');
    window.setTimeout(() => document.getElementById('starting-points')?.scrollIntoView({ block: 'start', behavior: 'smooth' }), 320);
  };
  /** Same call as the Base step. A build that already has edits is never replaced from here: the Base step asks first. */
  const startFrom = (base: BaseKind) => {
    const s = useBuilder.getState();
    dismiss();
    s.setStep('base');
    if (base !== s.build.base && s.past.length === 0) s.newBuild(base);
  };
  return (
    <AnimatePresence>
      {open && (
        <div key="welcome" className="welcome-layer">
          <motion.section
            className="welcome" aria-label="Welcome"
            initial={{ opacity: 0, y: 8, scale: 0.98 }} animate={{ opacity: 1, y: 0, scale: 1 }} exit={{ opacity: 0, y: 8, scale: 0.98 }} transition={SLOW}
          >
            <header className="welcome-head">
              <div>
                <h2 className="welcome-title">Design your own DJ gear</h2>
                <p className="welcome-text">Pick a place to start. Every part can change later.</p>
              </div>
              <button type="button" className="icon-btn welcome-close" aria-label="Close welcome" title="Close" onClick={dismiss}><IconClose size={16} /></button>
            </header>
            <div className="welcome-tiles" role="group" aria-label="Start from">
              {STARTS.map((b) => (
                <button key={b.id} type="button" className="welcome-tile" onClick={() => startFrom(b.id)}>
                  {b.art}
                  <span className="welcome-tile-name">{b.name}</span>
                  <span className="welcome-tile-line">{b.line}</span>
                </button>
              ))}
            </div>
            <div className="welcome-actions">
              <button type="button" className="link" onClick={seeStartingPoints}>See the starting points</button>
              <button type="button" className="btn btn-small btn-fill" onClick={dismiss}>Start building</button>
            </div>
          </motion.section>
        </div>
      )}
    </AnimatePresence>
  );
}
