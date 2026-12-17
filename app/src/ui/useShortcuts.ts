import { useEffect } from 'react';
import { GRID } from '../core/arrange';
import { getModuleDef } from '../core/registry';
import { useBuilder } from '../core/store';
import { usePlay } from '../play/store';
import { showUndoToast } from './Toast';
import { removeComponent, useUi } from './uiState';

const TEXT_INPUTS = new Set(['text', 'search', 'number', 'email', 'url', 'tel', 'password', '']);

function isTyping(target: EventTarget | null): boolean {
  if (!(target instanceof HTMLElement)) return false;
  if (target.isContentEditable || target instanceof HTMLTextAreaElement || target instanceof HTMLSelectElement) return true;
  return target instanceof HTMLInputElement && TEXT_INPUTS.has(target.type);
}

/** Arrow keys belong to sliders, radios, menus and the like when one of them has focus. */
function usesArrows(target: EventTarget | null): boolean {
  if (!(target instanceof HTMLElement)) return false;
  if (target instanceof HTMLInputElement) return true;
  return target.closest('[role="menu"], [role="slider"], [role="radiogroup"], [role="listbox"], [role="tablist"]') !== null;
}

const ARROWS: Record<string, [number, number]> = {
  ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1],
};

/** Name of a placed part for messages ("Removed Jog wheel"). */
export function partName(id: string): string {
  const m = useBuilder.getState().build.modules.find((x) => x.id === id);
  return (m && getModuleDef(m.type)?.name) || 'part';
}

/** Removes a part and offers to bring it back. */
export function removeWithUndo(id: string): void {
  const name = partName(id);
  removeComponent(id);
  showUndoToast(`Removed ${name}`);
}

/**
 * With a part selected and focus outside a text field: Delete/Backspace removes (with undo), arrows nudge one grid step,
 * Shift+arrows 10 mm, R rotates. Always: Cmd/Ctrl+Z undo, Shift+Cmd/Ctrl+Z redo, Esc closes sheets or deselects.
 */
export function useShortcuts(): void {
  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      const s = useBuilder.getState();
      const ui = useUi.getState();
      if (e.key === 'Escape') {
        if (e.defaultPrevented) return;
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
      const id = s.selectedModuleId;
      if (mod || e.altKey || !id || usePlay.getState().enabled) return;
      if (e.key === 'Delete' || e.key === 'Backspace') {
        e.preventDefault();
        removeWithUndo(id);
      } else if (e.key.toLowerCase() === 'r') {
        s.rotateModule(id);
      } else if (e.key in ARROWS && !usesArrows(e.target)) {
        const m = s.build.modules.find((x) => x.id === id);
        if (!m) return;
        e.preventDefault();
        const [dx, dy] = ARROWS[e.key];
        // positions snap to the layout grid (2 mm), so that is the smallest nudge that moves in every direction
        const step = e.shiftKey ? 10 : GRID;
        s.moveModule(id, m.x + dx * step, m.y + dy * step);
      }
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, []);
}

/**
 * The step only changes when the user changes it. Selecting a part outside the Layout step (a click on the model,
 * an undo) leaves the step alone, and leaving the Layout step lets go of the selected part so its tag does not
 * float over the model on Look or Engrave.
 */
export function useFollowSelection(): void {
  useEffect(() => useBuilder.subscribe((s, prev) => {
    if (s.step !== prev.step && s.step !== 'layout' && s.selectedModuleId) {
      s.select(null);
      s.frame();
    }
  }), []);
}
