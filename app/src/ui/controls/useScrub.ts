import { useEffect, useRef } from 'react';
import { useBuilder } from '../../core/store';

/**
 * Tracks one pointer scrub so a whole drag becomes a single undo step:
 * `start()` on pointer down, then `transient()` opens the gesture on the first change and
 * returns true until the pointer is released. Round 15 (R7-3): letting go closes the gesture (`endGesture`), which
 * settles the last value as a release: every link runs, Simple mode clamps or refuses, Advanced mode keeps overrides,
 * all in the gesture's one history entry.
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
      // the browser can deliver one last value right after the pointer lifts: keep it inside the gesture, then close it
      const end = () => {
        timer = window.setTimeout(() => {
          active.current = false;
          if (begun.current) { begun.current = false; useBuilder.getState().endGesture(); }
        }, 0);
      };
      window.addEventListener('pointerup', end, true);
      window.addEventListener('pointercancel', end, true);
      stop.current = () => {
        window.clearTimeout(timer);
        // a scrub cut short (the control went away mid-drag) still closes its gesture
        if (begun.current && active.current) { begun.current = false; useBuilder.getState().endGesture(); }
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
