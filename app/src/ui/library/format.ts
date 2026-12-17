import type { LibraryEntry } from '../../core/library';

/** "{brand} {model}", without saying the brand twice when the model name already starts with it. */
export function gearTitle(e: { brand: string; model: string }): string {
  const brand = e.brand.trim();
  const model = e.model.trim();
  if (!brand) return model;
  return model.toLowerCase().startsWith(`${brand.toLowerCase()} `) ? model : `${brand} ${model}`;
}

export const plural = (n: number, one: string, many: string): string => `${n} ${n === 1 ? one : many}`;

/**
 * "2018 · 2 decks, 2 channels · about 482 × 272 mm". Parts that are not known are left out.
 * `short` drops the "about", for rows too slim to hold the whole line (the section text already says sizes are approximations).
 */
export function gearMeta(e: LibraryEntry, short = false): string {
  const bits: string[] = [];
  if (e.year) bits.push(String(e.year));
  const layout = [e.decks > 0 ? plural(e.decks, 'deck', 'decks') : '', e.channels > 0 ? plural(e.channels, 'channel', 'channels') : ''].filter(Boolean).join(', ');
  if (layout) bits.push(layout);
  if (e.width > 0 && e.depth > 0) bits.push(`${e.sizeKnown || short ? '' : 'about '}${Math.round(e.width)} × ${Math.round(e.depth)} mm`);
  return bits.join(' · ');
}
