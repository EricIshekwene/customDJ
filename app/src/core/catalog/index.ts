import { registerModules } from '../registry';
import { deckModules } from './deck';
import { extraModules } from './extra';
import { mixerModules } from './mixer';

let done = false;
/** Idempotent: registers the whole catalog. Call once at app start (and in tests). */
export function loadCatalog(): void {
  if (done) return;
  registerModules([...deckModules, ...mixerModules, ...extraModules]);
  done = true;
}
