import { useTools } from '../command/state';
import type { MenuTarget } from '../command/state';
import { cancelFocus } from '../guide/focus';

const Dots = () => (
  <svg width="18" height="18" viewBox="0 0 20 20" fill="currentColor" aria-hidden="true">
    <circle cx="4.5" cy="10" r="1.5" /><circle cx="10" cy="10" r="1.5" /><circle cx="15.5" cy="10" r="1.5" />
  </svg>
);

/** Opens the menu for a target at an element (a "more" button, or a focused row with Shift+F10). */
export function openMenuAt(target: MenuTarget, el: HTMLElement): void {
  const r = el.getBoundingClientRect();
  useTools.getState().openMenu(target, r.right - 8, r.bottom + 4, el, false);
}

/**
 * The "more" button (three dots) for a part row or an engraving card: the same menu as a right-click on the model.
 * `name` is read out: "More for performance pads".
 */
export function MoreButton({ target, name }: { target: MenuTarget; name?: string }) {
  const openFor = useTools((s) => (s.menu && s.menu.target.kind === target.kind && s.menu.target.id === target.id && !s.menu.stage));
  return (
    <button
      type="button" className="icon-btn more-btn" aria-label={name ? `More for ${name}` : 'More'} title="More" aria-haspopup="menu" aria-expanded={Boolean(openFor)}
      data-menu-kind={target.kind} data-menu-id={target.id ?? ''}
      onClick={(e) => { e.stopPropagation(); cancelFocus(); if (openFor) useTools.getState().closeMenu(); else openMenuAt(target, e.currentTarget); }}
      // a row's hover flight that is still waiting would move the camera and close the menu it opens: cancel it
      onPointerDown={(e) => { e.stopPropagation(); cancelFocus(); }}
    >
      <Dots />
    </button>
  );
}
