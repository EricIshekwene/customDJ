import { useEffect } from 'react';
import { AnimatePresence, motion } from 'framer-motion';
import { useBuilder } from '../core/store';
import { useUi } from './uiState';

/** Id of the last toast raised through showUndoToast. The shared toast state only carries text. */
let undoableId = 0;

/** Shows a toast that offers "Undo" for the change that was just made. */
export function showUndoToast(text: string): void {
  const ui = useUi.getState();
  ui.showToast(text);
  undoableId = useUi.getState().toast?.id ?? 0;
}

const IconUndoSmall = () => (
  <svg width="14" height="14" viewBox="0 0 20 20" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
    <path d="M7 4 3.5 7.5 7 11" /><path d="M3.5 7.5h8a4.5 4.5 0 0 1 0 9H8" />
  </svg>
);

export default function Toast() {
  const toast = useUi((s) => s.toast);
  const clearToast = useUi((s) => s.clearToast);
  const canUndo = useBuilder((s) => s.past.length > 0);
  // a toast is undoable when it was raised for a change, or when its own text points at undo
  const undoable = !!toast && canUndo && (toast.id === undoableId || /\bundo\b/i.test(toast.text));
  useEffect(() => {
    if (!toast) return;
    const t = window.setTimeout(() => clearToast(toast.id), undoable ? 5000 : 2600);
    return () => window.clearTimeout(t);
  }, [toast, clearToast, undoable]);
  return (
    <div className="toast-layer" role="status" aria-live="polite">
      <AnimatePresence>
        {toast && (
          <motion.div
            key={toast.id} className="toast" data-action={undoable}
            initial={{ opacity: 0, y: 12 }} animate={{ opacity: 1, y: 0 }} exit={{ opacity: 0, y: 12 }}
          >
            <span className="toast-text">{toast.text}</span>
            {undoable && (
              <button type="button" className="toast-action" onClick={() => { useBuilder.getState().undo(); clearToast(toast.id); }}>
                <IconUndoSmall />Undo
              </button>
            )}
          </motion.div>
        )}
      </AnimatePresence>
    </div>
  );
}
