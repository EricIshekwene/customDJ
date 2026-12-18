import type { LibraryEntry } from '../../core/library';

/** "{brand} {model}", without saying the brand twice when the model name already starts with it. */
export function gearTitle(e: { brand: string; model: string }): string {
  const brand = e.brand.trim();
  const model = e.model.trim();
  if (!brand) return model;
  return model.toLowerCase().startsWith(`${brand.toLowerCase()} `) ? model : `${brand} ${model}`;
}

export const plural = (n: number, one: string, many: string): string => `${n} ${n === 1 ? one : many}`;

/** Said wherever an estimate stands beside the name of a real unit. */
export const ESTIMATE_ORIGIN_NOTE = 'Custom-build estimate for this layout, not the retail price of the real unit.';

const positive = (v: unknown): number => (typeof v === 'number' && Number.isFinite(v) && v > 0 ? v : 0);
/** Reads the first of these fields that holds a number above zero. The data file grows; older ones lack the newer fields. */
function field(e: object, ...names: string[]): number {
  const o = e as Record<string, unknown>;
  for (const n of names) { const v = positive(o[n]); if (v) return v; }
  return 0;
}

/**
 * "2018 · 2 decks, 2 channels · real unit 482 × 272 mm". Parts that are not known are left out.
 * Decks and channels are what the layout loads with (the built counts, when the list carries them).
 * The size is the published size of the real unit when the list has one. Without one, the size of our layout is
 * shown and named as ours: a built size is never passed off as the unit's.
 * When the list carries a `sizeNote` (top and overall size differ), the full line shows it in place of the one size.
 * `short` is for rows too slim to hold the whole line.
 */
export function gearMeta(e: LibraryEntry, short = false): string {
  const bits: string[] = [];
  if (e.year) bits.push(String(e.year));
  const decks = field(e, 'builtDecks', 'loadDecks') || e.decks;
  const channels = field(e, 'builtChannels', 'loadChannels') || e.channels;
  const layout = [decks > 0 ? plural(decks, 'deck', 'decks') : '', channels > 0 ? plural(channels, 'channel', 'channels') : ''].filter(Boolean).join(', ');
  if (layout) bits.push(layout);
  const rw = field(e, 'realWidth'), rd = field(e, 'realDepth');
  // a hand-laid unit built to its faceplate says both sizes, so the two never seem to disagree (R4-7, R7-6)
  const note = typeof e.sizeNote === 'string' ? e.sizeNote.trim() : '';
  if (note && !short) bits.push(`real unit ${note}`);
  else if (rw && rd) bits.push(`${short ? 'real' : 'real unit'} ${Math.round(rw)} × ${Math.round(rd)} mm`);
  else if (e.width > 0 && e.depth > 0) bits.push(`${short ? 'ours' : 'our layout'} ${short ? '' : 'about '}${Math.round(e.width)} × ${Math.round(e.depth)} mm`);
  return bits.join(' · ');
}
