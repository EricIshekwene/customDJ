import { useEffect, useRef } from 'react';
import { useBuilder } from '../../core/store';

/**
 * Tracks one pointer scrub so a whole drag becomes a single undo step:
 * `start()` on pointer down, then `transient()` opens the gesture on the first change and
 * returns true until the pointer is released. Nothing is committed at the end.
 */
export function useScrub() {
  const active = useRef(false);
  const begun = useRef(false);
  const stop = useRef<(() => void) | null>(null);
  useEffect(() => () => stop.current?.(), []);
  return {
    start() {
      stop.current?.();
      active.current = true;
      begun.current = false;
      let timer = 0;
      // the browser can deliver one last value right after the pointer lifts: keep it inside the gesture
      const end = () => { timer = window.setTimeout(() => { active.current = false; }, 0); };
      window.addEventListener('pointerup', end, true);
      window.addEventListener('pointercancel', end, true);
      stop.current = () => {
        window.clearTimeout(timer);
        window.removeEventListener('pointerup', end, true);
        window.removeEventListener('pointercancel', end, true);
        active.current = false;
        stop.current = null;
      };
    },
    transient(): boolean {
      if (!active.current) return false;
      if (!begun.current) { useBuilder.getState().beginGesture(); begun.current = true; }
      return true;
    },
  };
}
