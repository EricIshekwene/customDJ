/**
 * Guide actions that add or remove several parts with one tap (R5-5). Each one runs inside the store's `batch`, so
 * the whole tap is ONE history entry and the toast's single Undo gives the build back exactly as it was.
 * Pure store calls (no React, no toast): the chapter widgets show the returned sentence, and tests call these directly.
 */
import { useBuilder } from '../../core/store';
import { getModuleDef } from '../../core/registry';
import type { Params, SystemSpec } from '../../core/types';

const isChannelPart = (type: string): boolean => getModuleDef(type)?.scope === 'channel';

/** What a guide action did: the sentence for the toast, and whether it was refused (nothing changed). */
export interface GuideResult { message: string; refused?: boolean }

/**
 * R7-6 (round 15): true only for a part that is really in the build now. A refused add returns null (CORE15); an id
 * the build does not hold (a refused commit that still handed back the new id) counts as not added either.
 */
function isAdded(id: string | null | undefined): boolean {
  return typeof id === 'string' && useBuilder.getState().build.modules.some((m) => m.id === id);
}

/** R7-6: the store's own reason for the refusal it just made (`lastLayout.message`), else `fallback` */
export function storeReason(fallback: string): string {
  const l = useBuilder.getState().lastLayout as { message?: unknown; refused?: unknown } | null;
  return l && l.refused && typeof l.message === 'string' && l.message.trim() ? l.message.trim() : fallback;
}

/** One store transaction: everything `fn` does lands as one undo step. */
function once<T>(fn: () => T): T {
  const s = useBuilder.getState();
  return typeof s.batch === 'function' ? s.batch(fn) : fn();
}

/** Adds one part of a type on each listed deck (or once, with no decks): one undo step for all of them. */
export function addOnDecks(type: string, decks: Array<number | undefined>, params?: Params): number {
  return once(() => {
    let n = 0;
    for (const deck of decks) if (isAdded(useBuilder.getState().addModule(type, { deck, params, select: false }))) n++;
    return n;
  });
}

/** Mixer channels: grows by copying channel 1's strip, shrinks by dropping the last channels' parts. One undo step. */
export function setChannelCount(n: number): GuideResult {
  const s = useBuilder.getState();
  const build = s.build;
  const strips = build.modules.filter((m) => m.type === 'channel-strip').sort((a, b) => (a.channel ?? 1) - (b.channel ?? 1));
  const count = strips.length;
  if (n === count) return { message: '' };
  if (n < count) {
    const keep = new Set(strips.slice(0, n).map((m) => m.channel ?? 1));
    s.startFrom({ ...build, modules: build.modules.filter((m) => !isChannelPart(m.type) || keep.has(m.channel ?? 1)) });
    return { message: `Now ${n} ${n === 1 ? 'channel' : 'channels'}` };
  }
  const added = once(() => {
    const used = new Set(strips.map((m) => m.channel ?? 1));
    let next = 1, k = 0;
    for (let i = count; i < n; i++) {
      while (used.has(next)) next++;
      if (isAdded(useBuilder.getState().addModule('channel-strip', { channel: next, params: strips[0]?.params, select: false }))) k++;
      used.add(next);
    }
    return k;
  });
  if (!added) return { message: storeReason('No room for another channel. Make the body bigger in Body'), refused: true };
  return { message: `Added ${added === 1 ? 'a channel' : `${added} channels`}${strips[0] ? ' like channel 1' : ''}` };
}

/** Add-on kind tile: takes every part of that type off, or puts one on. One undo step either way. */
export function toggleKind(type: string, label: string): GuideResult {
  const have = useBuilder.getState().build.modules.filter((m) => m.type === type);
  const word = label.toLowerCase();
  if (have.length) {
    once(() => { for (const m of have) useBuilder.getState().removeModule(m.id); });
    return { message: `Removed ${word}` };
  }
  if (isAdded(useBuilder.getState().addModule(type, { select: false }))) return { message: `Added ${word}` };
  return { message: storeReason('No room left for that. Make the body bigger in Body'), refused: true };
}

/** Said on the one output that is left: it cannot be switched off (R5-11). */
export const LAST_OUT = 'Sound has to leave somewhere: turn another output on first';

const POWER_TILES: Record<SystemSpec['power'], { label: string; hint: string }> = {
  'internal-psu': { label: 'Mains lead', hint: 'Power supply built in' },
  'dc-adapter': { label: 'Power brick', hint: 'A lighter, slimmer body' },
  'usb-bus': { label: 'USB power', hint: 'Runs from the computer\'s USB lead' },
  battery: { label: 'Battery', hint: 'Plays anywhere, charges over USB' },
};
/** The power tiles: mains and brick always, USB and battery when the build runs on them, so one tile is always ticked. */
export function powerOptions(current: SystemSpec['power']): Array<{ value: SystemSpec['power']; label: string; hint: string }> {
  const keys: Array<SystemSpec['power']> = ['internal-psu', 'dc-adapter'];
  if (current === 'usb-bus' || current === 'battery') keys.push(current);
  return keys.map((k) => ({ value: k, ...POWER_TILES[k] }));
}
