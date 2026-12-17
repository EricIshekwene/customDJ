import { useEffect } from 'react';
import { AnimatePresence, motion } from 'framer-motion';
import { useUi } from './uiState';

export default function Toast() {
  const toast = useUi((s) => s.toast);
  const clearToast = useUi((s) => s.clearToast);
  useEffect(() => {
    if (!toast) return;
    const t = window.setTimeout(() => clearToast(toast.id), 2600);
    return () => window.clearTimeout(t);
  }, [toast, clearToast]);
  return (
    <div className="toast-layer" role="status" aria-live="polite">
      <AnimatePresence>
        {toast && (
          <motion.div
            key={toast.id} className="toast"
            initial={{ opacity: 0, y: 12 }} animate={{ opacity: 1, y: 0 }} exit={{ opacity: 0, y: 12 }}
          >
            {toast.text}
          </motion.div>
        )}
      </AnimatePresence>
    </div>
  );
}
