import { IconMoon, IconSun } from '../icons';
import { toggleDark, useDark } from './theme';

/**
 * The sun and moon switch on the stage toolbar. One press switches the app to its dark theme and darkens the backdrop
 * behind the model. The unit itself looks the same (round 12); only a jog's "Glow under the wheel" shines more. It is
 * a switch (role and state), so a screen reader says "Dark mode, on".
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
