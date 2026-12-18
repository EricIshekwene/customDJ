import { useEffect } from 'react';
import { GRID } from '../core/arrange';
import { useBuilder } from '../core/store';
import { usePlay } from '../play/store';
import { useTools } from './command/state';
import { openMenuAt } from './menu/MoreButton';
import { toggleDark } from './theme/theme';
import { removeWithToast } from './Toast';
import { useUi } from './uiState';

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

/**
 * With a part selected and focus outside a text field: Delete/Backspace removes (with undo), arrows nudge one grid step
 * (2 mm, the smallest move the store keeps), Shift+arrows 10 mm, R rotates. Cmd/Ctrl+K or / opens search, D switches dark mode,
 * the menu key or Shift+F10 opens the part menu. Always: Cmd/Ctrl+Z undo, Shift+Cmd/Ctrl+Z redo, Esc closes sheets or deselects.
 */
export function useShortcuts(): void {
  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      const s = useBuilder.getState();
      const ui = useUi.getState();
      const tools = useTools.getState();
      const mod = e.metaKey || e.ctrlKey;
      // search to edit: Cmd/Ctrl+K anywhere, "/" when no field has focus
      if ((mod && !e.altKey && !e.shiftKey && e.key.toLowerCase() === 'k') || (e.key === '/' && !mod && !e.altKey && !isTyping(e.target))) {
        e.preventDefault();
        if (tools.paletteOpen) tools.closePalette(); else tools.openPalette();
        return;
      }
      if (tools.paletteOpen) return; // the palette owns the keyboard while it is open
      // the menu key, or Shift+F10: the same menu as a right-click, for the focused row or the selected part
      if (e.key === 'ContextMenu' || (e.shiftKey && e.key === 'F10')) {
        const el = e.target instanceof HTMLElement ? e.target : null;
        const row = el?.closest<HTMLElement>('[data-menu-kind]');
        const kind = row?.dataset.menuKind;
        if (row && (kind === 'part' || kind === 'engraving' || kind === 'body')) {
          e.preventDefault();
          openMenuAt({ kind, id: row.dataset.menuId || undefined }, row);
        } else if (el && s.selectedModuleId && !isTyping(el) && el.closest('.stage-canvas, .inspector, .panel-body')) {
          e.preventDefault();
          openMenuAt({ kind: 'part', id: s.selectedModuleId }, el.closest<HTMLElement>('.stage-canvas') ? el : (el.closest<HTMLElement>('button, [tabindex]') ?? el));
        } else if (el?.closest('.stage-canvas')) {
          e.preventDefault();
          openMenuAt({ kind: 'body', surface: 'top' }, el);
        }
        return;
      }
      if (tools.menu) return; // the open menu handles its own keys
      if (e.key === 'Escape') {
        if (e.defaultPrevented) return;
        if (ui.catalogOpen || ui.issuesOpen) ui.closeSheets();
        else if (isTyping(e.target)) (e.target as HTMLElement).blur();
        else { s.select(null); s.selectEngraving(null); }
        return;
      }
      if (isTyping(e.target)) return;
      if (mod && e.key.toLowerCase() === 'z') {
        e.preventDefault();
        if (e.shiftKey) s.redo(); else s.undo();
        return;
      }
      // D: dark mode (the old club lighting key), unless Play mode is using the keyboard
      if (!mod && !e.altKey && !e.shiftKey && e.key.toLowerCase() === 'd' && !usePlay.getState().enabled && !usesArrows(e.target)) {
        toggleDark();
        return;
      }
      const id = s.selectedModuleId;
      if (mod || e.altKey || !id || usePlay.getState().enabled) return;
      if (e.key === 'Delete' || e.key === 'Backspace') {
        e.preventDefault();
        removeWithToast(id);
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
