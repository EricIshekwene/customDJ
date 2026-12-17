import { useEffect } from 'react';
import { useBuilder } from '../core/store';
import { removeComponent, useUi } from './uiState';

const TEXT_INPUTS = new Set(['text', 'search', 'number', 'email', 'url', 'tel', 'password', '']);

function isTyping(target: EventTarget | null): boolean {
  if (!(target instanceof HTMLElement)) return false;
  if (target.isContentEditable || target instanceof HTMLTextAreaElement || target instanceof HTMLSelectElement) return true;
  return target instanceof HTMLInputElement && TEXT_INPUTS.has(target.type);
}

/** Delete/Backspace removes, Cmd/Ctrl+Z undo, Shift+Cmd/Ctrl+Z redo, R rotates, Esc closes sheets or deselects. */
export function useShortcuts(): void {
  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      const s = useBuilder.getState();
      const ui = useUi.getState();
      if (e.key === 'Escape') {
        if (ui.catalogOpen || ui.issuesOpen) ui.closeSheets();
        else if (isTyping(e.target)) (e.target as HTMLElement).blur();
        else { s.select(null); s.selectEngraving(null); }
        return;
      }
      if (isTyping(e.target)) return;
      const mod = e.metaKey || e.ctrlKey;
      if (mod && e.key.toLowerCase() === 'z') {
        e.preventDefault();
        if (e.shiftKey) s.redo(); else s.undo();
        return;
      }
      if (mod || e.altKey || !s.selectedModuleId) return;
      if (e.key === 'Delete' || e.key === 'Backspace') {
        e.preventDefault();
        removeComponent(s.selectedModuleId);
      } else if (e.key.toLowerCase() === 'r') {
        s.rotateModule(s.selectedModuleId);
      }
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, []);
}

/** Selecting a part (in the 3D view or anywhere else) brings its options into view on the Layout step. */
export function useFollowSelection(): void {
  useEffect(() => useBuilder.subscribe((s, prev) => {
    if (s.selectedModuleId && s.selectedModuleId !== prev.selectedModuleId && s.step !== 'layout') s.setStep('layout');
  }), []);
}
