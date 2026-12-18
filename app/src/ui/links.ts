/**
 * UI14 (round 14): what the person sees of linked parts (session/LINKED-PARTS.md 4.5 and 4.6).
 *
 * - One toast, one line, one Undo per edit: the line comes from the settle pass's `SettleReport.said` ("Deck 2's jog
 *   matched deck 1, and 1 more"); the parts it moved (`report.ids`) are outlined for about 1.2 s (three/shared
 *   `flashParts`: the calm outline of guided focus, never an LED glow).
 * - Advanced mode only: "Keep it my way" on that toast makes the repair an override (`build.overrides`), parts in an
 *   override get a thin amber outline (three/Stage), the build check says "1 set your way", and Review and the
 *   inspector list the overrides with "Put it back in line". Simple mode shows none of this.
 *
 * PINS14 owns the store. This file is the small adapter between its actions and the UI: it reads the last settle entry
 * and calls the override actions, and does nothing (the buttons are hidden) while they are missing.
 */
import { useBuilder } from '../core/store';
import { getModuleDef } from '../core/registry';
import { partName } from '../core/place';
import type { Build, Override, SettleReport } from '../core/types';
import { flashParts } from '../three/shared';

/**
 * What PINS14's store adds (core/store): `lastSettle: { report, edit, refused?, clamped? }`, `keepItMyWay()`,
 * `putBackInLine(index | override)`, `forcing(fn)`. Read loosely so a store without them still works.
 */
interface LastSettle { report: SettleReport; edit?: { kind?: string; forced?: boolean; scrub?: boolean }; refused?: boolean; clamped?: boolean }
interface SettleStore {
  lastSettle?: LastSettle | SettleReport | null;
  keepItMyWay?(): boolean;
  putBackInLine?(which: number | Override): boolean;
  forcing?<T>(fn: () => T): T;
}
const extras = (s: unknown): SettleStore => s as SettleStore;

const isReport = (r: unknown): r is SettleReport =>
  !!r && typeof r === 'object' && Array.isArray((r as SettleReport).changed) && Array.isArray((r as SettleReport).ids) && typeof (r as SettleReport).said === 'string';

/** the store's last settle entry, whichever shape it has (PINS14 wraps the report with the edit and its outcome) */
export function lastSettleOf(s: unknown): LastSettle | null {
  const x = extras(s).lastSettle as unknown;
  if (isReport(x)) return { report: x };
  if (x && typeof x === 'object' && isReport((x as LastSettle).report)) return x as LastSettle;
  return null;
}
/** the settle pass's report for the last committed edit, or null when the store keeps none */
export function settleReportOf(s: unknown): SettleReport | null {
  return lastSettleOf(s)?.report ?? null;
}

/** the steps commit always ran before links existed: they keep things in step silently and are never "your way" */
const SILENT = new Set(['panels-follow', 'engravings', 'style-left']);

/** the links that repaired something the person could want back their way (a real move, not bookkeeping) */
export function repairsOf(r: SettleReport | null): string[] {
  if (!r) return [];
  return r.changed.filter((id) => !SILENT.has(id));
}

/** true when the store can make an override from the last edit ("Keep it my way") */
export function canKeep(): boolean {
  return typeof extras(useBuilder.getState()).keepItMyWay === 'function';
}
/** true when the store can drop an override */
export function canPutBack(): boolean {
  return typeof extras(useBuilder.getState()).putBackInLine === 'function';
}
/**
 * Whether a settle entry offers "Keep it my way": Advanced mode, a committed edit that was not forced already, and a
 * repair the person could want back (the store's own rule in `keepItMyWay`: a real link changed something or parts moved).
 */
export function keepable(entry: LastSettle | null, mode: string): boolean {
  if (!entry || mode !== 'advanced' || entry.refused || entry.edit?.forced || entry.edit?.scrub) return false;
  return repairsOf(entry.report).length > 0 || entry.report.ids.length > 0;
}

/** "Keep it my way": the last edit is kept as made; what was repaired becomes overrides. true when the build changed. */
export function keepMyWay(): boolean {
  const keep = extras(useBuilder.getState()).keepItMyWay;
  return typeof keep === 'function' ? keep() === true : false;
}

/** "Put it back in line": the override goes and the settle pass repairs the link (one Undo). true when it went. */
export function putBackInLine(o: Override, index: number): boolean {
  const put = extras(useBuilder.getState()).putBackInLine;
  if (typeof put !== 'function') return false;
  const live = overridesOf(useBuilder.getState().build)[index];
  return put(live && live.link === o.link && live.ids.join(',') === o.ids.join(',') ? index : o) === true;
}

/** the overrides of a build, valid ones only */
export function overridesOf(b: Build): Override[] {
  const list = (b as { overrides?: unknown }).overrides;
  return Array.isArray(list) ? list.filter((o): o is Override => !!o && typeof (o as Override).link === 'string' && Array.isArray((o as Override).ids)) : [];
}

/**
 * The overrides as the person sees them: one per link (a forced band edge across the screen and the browse knob is
 * one thing set their way, stored as one override per part), the parts merged, the store's indexes kept.
 */
export interface OverrideGroup { link: string; ids: string[]; indexes: number[] }
export function overrideGroups(b: Build): OverrideGroup[] {
  const out: OverrideGroup[] = [];
  overridesOf(b).forEach((o, i) => {
    const g = out.find((x) => x.link === o.link);
    if (g) { g.indexes.push(i); for (const id of o.ids) if (!g.ids.includes(id)) g.ids.push(id); }
    else out.push({ link: o.link, ids: [...o.ids], indexes: [i] });
  });
  return out;
}

/** "1 set your way", "2 set your way", or '' (Advanced mode only; Simple mode never shows overrides) */
export function setYourWayWords(b: Build, mode: string): string {
  if (mode !== 'advanced') return '';
  const n = overrideGroups(b).length;
  return n ? `${n} set your way` : '';
}

/** "Put it back in line" for a whole group: every override of that link goes, as one undo step */
export function putGroupBack(g: OverrideGroup): boolean {
  const s = useBuilder.getState();
  if (!canPutBack()) return false;
  const before = s.build;
  const run = (): void => {
    // highest index first, so the lower ones keep their place in the list
    for (const i of [...g.indexes].sort((x, y) => y - x)) {
      const o = overridesOf(useBuilder.getState().build)[i];
      if (o) putBackInLine(o, i);
    }
  };
  if (typeof s.batch === 'function') s.batch(run); else run();
  return useBuilder.getState().build !== before;
}

/** what each link keeps in line, as the row title of an override ("The band's edge") */
const LINK_WORDS: Record<string, { title: string; kept: string }> = {
  'band-whole-parts': { title: 'Band edge through a part', kept: 'The band ends where you held it, across the part' },
  'band-hugs': { title: 'Band edge left where you set it', kept: 'The band no longer follows the parts on it' },
  'on-body': { title: 'Part past the edge', kept: 'Left where you put it, past the body edge' },
  'controls-clear': { title: 'Parts closer than usual', kept: 'Left closer together than the usual gap' },
  'walls': { title: 'Sockets as you set them', kept: 'The wall was not widened for them' },
  'height-needs': { title: 'Body lower than its sockets need', kept: 'The height stays as you set it' },
  'tilt-limit': { title: 'Tilt as you set it', kept: 'The rear edge may stand taller than usual' },
  'engravings': { title: 'Engraving where you put it', kept: 'It is not moved clear of the parts' },
  'panels-follow': { title: 'Panel as you set it', kept: 'The panel no longer follows its parts' },
  'mirror-partner': { title: 'Decks set apart', kept: 'Deck 2 no longer follows deck 1' },
  'strip-set': { title: 'Channel strips set apart', kept: 'This strip keeps its own options' },
  'deck-group': { title: 'Deck parts moved on their own', kept: 'They no longer move with their jog wheel' },
  'deck-has-strip': { title: 'Deck without its own strip', kept: 'No channel strip was added for it' },
};
/** words for a link that is not in the list: 'mirror-partner' -> "Mirror partner" */
const titleOf = (link: string): string => {
  const t = link.replace(/[-_.]+/g, ' ').trim();
  return t ? t.charAt(0).toUpperCase() + t.slice(1) : 'Set your way';
};

/** one override as a list row: a title, the parts it covers in plain words, and what is kept */
export function overrideWords(b: Build, o: Override): { title: string; parts: string; kept: string } {
  const w = LINK_WORDS[o.link];
  const names: string[] = [];
  for (const id of o.ids) {
    const m = b.modules.find((x) => x.id === id);
    if (!m) continue;
    // the first name starts the sentence; the others read inside it ("Deck screen (deck 1) and browse and load")
    const name = partName(getModuleDef(m.type)?.name ?? 'part', names.length === 0);
    const deck = typeof m.deck === 'number' && m.deck > 0 ? ` (deck ${m.deck})` : typeof m.channel === 'number' && m.channel > 0 ? ` (channel ${m.channel})` : '';
    names.push(`${name}${deck}`);
  }
  const parts = names.length === 0 ? '' : names.length <= 2 ? names.join(' and ') : `${names.slice(0, 2).join(', ')} and ${names.length - 2} more`;
  return { title: w?.title ?? titleOf(o.link), parts, kept: w?.kept ?? 'Kept as you set it' };
}

/** the overrides that cover this part */
export function overridesOn(b: Build, id: string): Array<{ o: Override; index: number }> {
  return overridesOf(b).map((o, index) => ({ o, index })).filter(({ o }) => o.ids.includes(id));
}

/** UI14: the toast "Keep it my way" sits on, and the report it answers */
export interface Keepable { toastId: number; report: SettleReport }

/**
 * The toast line for a report: its own sentence, or the one already on screen with the report's sentence added when
 * the action raised a toast of its own for the same edit (never the same words twice).
 */
export function mergeLine(onScreen: string | null, said: string): string {
  const line = said.trim();
  if (!onScreen) return line;
  const a = onScreen.trim();
  if (!line || a.toLowerCase().includes(line.toLowerCase())) return a;
  // round 15 (R7-4): the store's own sentence already says the body grew, with its price ("Body grew 306 mm wider,
  // +$660 est., and deck 2's jog matched deck 1"): it replaces the action's growth line instead of repeating it
  if (/^body grew\b/i.test(line) && /\bbody grew\b/i.test(a)) return line;
  // a fuller sentence for the same edit (a second settle of it) that already holds what is on screen replaces it
  if (line.toLowerCase().includes(a.replace(/[.\s]+$/, '').toLowerCase())) return line;
  // "Body grew 40 mm wider to make room · +$30 est." + "Deck 2's jog matched deck 1" keeps the price at the end
  const m = /^(.*?)( · [+\u2212-]\$[\d,]+ est\.)$/.exec(a);
  const head = (m ? m[1] : a).replace(/[.\s]+$/, '');
  return `${head}. ${line.replace(/[.\s]+$/, '')}${m ? m[2] : ''}`;
}

/** outline the parts a report moved, for about 1.2 s */
export function flashReport(r: SettleReport | null): void {
  if (r && r.ids.length) flashParts(r.ids);
}

/**
 * UI14: the band held between two stops for 0.6 s and let go there (Advanced mode): the edge stays where it was let
 * go, across a part, as an override of `band-whole-parts`. PINS14's store may offer `forceBand(depth)` or read
 * `forced` on `setRaisedRear`; until one of them keeps the value, the raw `setChassis` patch (which never snaps) does.
 */
export function forceBand(depth: number): void {
  const s = useBuilder.getState();
  const forcing = extras(s).forcing;
  // the raw chassis patch never snaps; inside `forcing` (Advanced mode) what it breaks is kept as an override
  if (typeof forcing === 'function') forcing(() => useBuilder.getState().setChassis({ rearRiseDepth: depth }));
  else s.setChassis({ rearRiseDepth: depth });
}
