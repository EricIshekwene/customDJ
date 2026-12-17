import { useRef } from 'react';
import { useBuilder } from '../../core/store';

/**
 * Tracks one pointer scrub so a whole drag becomes a single undo step:
 * `transient()` opens the gesture on the first change and returns true while the pointer is down.
 */
export function useScrub() {
  const active = useRef(false);
  const begun = useRef(false);
  const end = () => { active.current = false; };
  return {
    start() {
      active.current = true;
      begun.current = false;
      window.addEventListener('pointerup', end, { once: true });
      window.addEventListener('pointercancel', end, { once: true });
    },
    end,
    transient(): boolean {
      if (!active.current) return false;
      if (!begun.current) { useBuilder.getState().beginGesture(); begun.current = true; }
      return true;
    },
  };
}
