/**
 * Dark mode (round 8). The state lives in ui/uiState.ts (`dark`, `setDark`, `toggleDark`, remembered under
 * localStorage `gear-builder.dark.v1`). This file is the one door the tools use: the toolbar switch, the search
 * palette's "Dark mode" action and the keyboard shortcut all go through `toggleDark()` here.
 * The root element carries `data-theme`; every dark colour is in css/33-dark.css.
 */
import { useEffect } from 'react';
import { useBuilder } from '../../core/store';
import { useUi } from '../uiState';

interface DarkUi { dark?: boolean; setDark?(v: boolean): void; toggleDark?(): void }
const ui = (): DarkUi => useUi.getState() as unknown as DarkUi;

/** Is the dark theme on? Falls back to the old club lighting when the ui state has no `dark` yet. */
export function isDark(): boolean {
  const u = ui();
  return typeof u.dark === 'boolean' ? u.dark : useBuilder.getState().stage === 'club';
}

function applyRoot(dark: boolean): void {
  if (typeof document === 'undefined') return;
  const want = dark ? 'dark' : 'light';
  if (document.documentElement.getAttribute('data-theme') !== want) document.documentElement.setAttribute('data-theme', want);
}

export function setDark(dark: boolean): void {
  const u = ui();
  if (typeof u.setDark === 'function') u.setDark(dark);
  else {
    const b = useBuilder.getState();
    if ((b.stage === 'club') !== dark) b.setStage(dark ? 'club' : 'studio');
  }
  applyRoot(dark);
}

/** Flips the theme and returns the new state. */
export function toggleDark(): boolean {
  const next = !isDark();
  setDark(next);
  return next;
}

/** Live value for components. Also keeps `data-theme` on the root in step, so sheets drawn outside the app follow. */
export function useDark(): boolean {
  const fromUi = useUi((s) => (s as unknown as DarkUi).dark);
  const club = useBuilder((s) => s.stage === 'club');
  const dark = typeof fromUi === 'boolean' ? fromUi : club;
  useEffect(() => { applyRoot(dark); }, [dark]);
  return dark;
}
