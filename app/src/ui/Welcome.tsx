import { useState } from 'react';
import { AnimatePresence, motion } from 'framer-motion';
import { useBuilder } from '../core/store';
import { IconClose } from './icons';
import { SLOW } from './uiState';

const KEY = 'gear-builder.welcome.v1';

function wasDismissed(): boolean {
  try { return localStorage.getItem(KEY) === '1'; } catch { return false; }
}
function rememberDismissal(): void {
  try { localStorage.setItem(KEY, '1'); } catch { /* storage may be unavailable */ }
}

/** First-visit card. Floats over the stage on desktop, sits under it on small screens. Never blocks the app. */
export default function Welcome() {
  const [open, setOpen] = useState(() => !wasDismissed());
  const dismiss = () => { rememberDismissal(); setOpen(false); };
  const seeStartingPoints = () => {
    dismiss();
    useBuilder.getState().setStep('base');
    window.setTimeout(() => document.getElementById('starting-points')?.scrollIntoView({ block: 'start', behavior: 'smooth' }), 320);
  };
  return (
    <AnimatePresence>
      {open && (
        <motion.section
          key="welcome" className="welcome" aria-label="Welcome"
          initial={{ opacity: 0, y: -8 }} animate={{ opacity: 1, y: 0 }} exit={{ opacity: 0, y: -8 }} transition={SLOW}
        >
          <button type="button" className="icon-btn welcome-close" aria-label="Close welcome" onClick={dismiss}><IconClose size={16} /></button>
          <h2 className="welcome-title">Design your own DJ gear</h2>
          <p className="welcome-text">
            Start from a controller, a player or a mixer, then move, swap and restyle every part. The price and the build check update as you go.
          </p>
          <div className="welcome-actions">
            <button type="button" className="btn btn-primary" onClick={dismiss}>Start building</button>
            <button type="button" className="link" onClick={seeStartingPoints}>See the starting points</button>
          </div>
        </motion.section>
      )}
    </AnimatePresence>
  );
}
