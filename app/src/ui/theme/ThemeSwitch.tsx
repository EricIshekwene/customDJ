import { IconMoon, IconSun } from '../icons';
import { toggleDark, useDark } from './theme';

/**
 * The sun and moon switch on the stage toolbar. One press turns the room dark, lets every light on the unit glow
 * and switches the app to its dark theme. It is a switch (role and state), so a screen reader says "Dark mode, on".
 */
export function ThemeSwitch({ text }: { text?: boolean }) {
  const dark = useDark();
  const label = dark ? 'Dark mode is on. Switch to light' : 'Switch to dark mode';
  return (
    <button
      type="button" className="tool theme-switch" role="switch" aria-checked={dark} aria-label="Dark mode"
      title={`${label} (D)`} data-theme-switch onClick={() => toggleDark()}
    >
      <span className="theme-switch-art" data-dark={dark} aria-hidden="true">
        <IconSun size={18} /><IconMoon size={18} />
      </span>
      {text && <span className="tool-text">{dark ? 'Dark' : 'Light'}</span>}
    </button>
  );
}
