import { useEffect, useState } from 'react';
import { AnimatePresence, motion } from 'framer-motion';
import { IconClose } from './icons';
import { SLOW } from './uiState';

const KEY = 'gear-builder.welcome.v1';

function wasDismissed(): boolean {
  try { return localStorage.getItem(KEY) === '1'; } catch { return false; }
}
function rememberDismissal(): void {
  try { localStorage.setItem(KEY, '1'); } catch { /* storage may be unavailable */ }
}

/**
 * First-visit note. A small card in a corner of the stage on desktop, a one-line strip over the top of the stage on a phone.
 * It never blocks the app and never pushes the options away: the first tap, click, scroll or key press anywhere closes it.
 */
export default function Welcome() {
  const [open, setOpen] = useState(() => !wasDismissed());
  const dismiss = () => { rememberDismissal(); setOpen(false); };
  useEffect(() => {
    if (!open) return;
    const close = () => { rememberDismissal(); setOpen(false); };
    // capture phase: the 3D canvas keeps its own pointer events, and a press on the model must close the card too
    const onPointer = (e: Event) => { if (!(e.target as HTMLElement | null)?.closest?.('.welcome')) close(); };
    const onKey = (e: KeyboardEvent) => {
      if (e.key === 'Tab' || e.key === 'Shift' || e.key === 'Control' || e.key === 'Alt' || e.key === 'Meta') return;
      if ((e.target as HTMLElement | null)?.closest?.('.welcome') && e.key !== 'Escape') return;
      close();
    };
    window.addEventListener('pointerdown', onPointer, true);
    window.addEventListener('wheel', onPointer, { capture: true, passive: true });
    window.addEventListener('keydown', onKey, true);
    return () => {
      window.removeEventListener('pointerdown', onPointer, true);
      window.removeEventListener('wheel', onPointer, true);
      window.removeEventListener('keydown', onKey, true);
    };
  }, [open]);
  return (
    <AnimatePresence>
      {open && (
        <div key="welcome" className="welcome-layer">
          <motion.section
            className="welcome" aria-label="Welcome"
            initial={{ opacity: 0, y: 8 }} animate={{ opacity: 1, y: 0 }} exit={{ opacity: 0, y: 8 }} transition={SLOW}
          >
            <div className="welcome-copy">
              <h2 className="welcome-title">Design your own DJ gear</h2>
              <p className="welcome-text">Pick a kind of gear and a starting layout, then press Next to build it part by part. The model follows every choice.</p>
            </div>
            {/* UI16 (D-10): no second blue button beside the footer's "Next: Build" (it only closed the card) */}
            <button type="button" className="icon-btn welcome-close" aria-label="Close welcome" title="Close" onClick={dismiss}><IconClose size={16} /></button>
          </motion.section>
        </div>
      )}
    </AnimatePresence>
  );
}
