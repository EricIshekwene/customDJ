import { useEffect } from 'react';
import { AnimatePresence, motion } from 'framer-motion';
import { priceBuild } from '../core/pricing/engine';
import { resolveBuild } from '../core/resolve';
import { useBuilder } from '../core/store';
import type { Build } from '../core/types';
import { removeComponent, useUi, usd } from './uiState';

/** Id of the last toast raised through showUndoToast. The shared toast state only carries text. */
let undoableId = 0;

/** Shows a toast that offers "Undo" for the change that was just made. */
export function showUndoToast(text: string): void {
  const ui = useUi.getState();
  ui.showToast(text);
  undoableId = useUi.getState().toast?.id ?? 0;
}

/** "Play & Cue" reads "Play and cue" in a sentence: plain words, sentence case. */
export function plainName(name: string): string {
  const words = name.replace(/\s*&\s*/g, ' and ').trim();
  return words.charAt(0).toUpperCase() + words.slice(1).toLowerCase();
}

const totals = new WeakMap<Build, number>();
/** The estimate for a build, kept per build object so asking twice costs nothing. */
export function estimateOf(build: Build): number {
  let t = totals.get(build);
  if (t === undefined) {
    try { t = priceBuild(resolveBuild(build)).total; } catch { t = 0; }
    totals.set(build, t);
  }
  return t;
}
/** "+$300" or "-$40" (a real minus sign), or '' when the estimate did not move. */
export function deltaText(delta: number): string {
  const d = Math.round(delta);
  if (!d) return '';
  return `${d > 0 ? '+' : '\u2212'}${usd(Math.abs(d))}`;
}
/** The move of the estimate since `before`, ready to append to a toast: " · +$200 est." or ''. */
export function estimateMove(before: Build): string {
  const d = deltaText(estimateOf(useBuilder.getState().build) - estimateOf(before));
  return d ? ` · ${d} est.` : '';
}

/** Removes a part and says so, with Undo one tap away. */
export function removeWithToast(id: string, name: string): void {
  const before = useBuilder.getState().build;
  removeComponent(id);
  if (useBuilder.getState().build !== before) showUndoToast(`Removed ${plainName(name)}${estimateMove(before)}`);
}

/** Changes of this size or more are announced, so a $300 option never slips by unnoticed. */
const BIG_JUMP = 100;
let watching = false;
/** Watches committed changes (not drags, not undo, not a new starting point) and announces a big move of the estimate. */
function watchBigJumps(): void {
  if (watching) return;
  watching = true;
  useBuilder.subscribe((s, prev) => {
    if (s.build === prev.build || s.past === prev.past) return; // nothing changed, or a transient drag
    if (s.future.length > prev.future.length || prev.future[0] === s.build) return; // undo or redo
    if (s.build.base !== prev.build.base || s.build.templateId !== prev.build.templateId || s.build.id !== prev.build.id) return;
    const delta = estimateOf(s.build) - estimateOf(prev.build);
    if (Math.abs(delta) < BIG_JUMP) return;
    showUndoToast(`Estimate ${delta > 0 ? 'up' : 'down'} ${usd(Math.abs(delta))}, now ${usd(estimateOf(s.build))}`);
  });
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
  useEffect(watchBigJumps, []);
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
