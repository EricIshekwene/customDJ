import { useMedia } from './uiState';

/** A device whose main pointer is a finger: instructions say "tap" there and "click" with a mouse. */
export const TOUCH_QUERY = '(hover: none), (pointer: coarse)';

/** "tap" on touch devices, "click" with a mouse. For code outside React. */
export function tapWord(): 'tap' | 'click' {
  try { return typeof window !== 'undefined' && window.matchMedia(TOUCH_QUERY).matches ? 'tap' : 'click'; } catch { return 'click'; }
}

/** The same word, live: follows the device (a tablet that gets a mouse plugged in). */
export function useTapWord(): 'tap' | 'click' {
  return useMedia(TOUCH_QUERY) ? 'tap' : 'click';
}

/** Sentence start: "Tap" or "Click". */
export const capital = (word: string): string => word.charAt(0).toUpperCase() + word.slice(1);
