/**
 * PINS14 (round 14): pins, flow rank and overrides (session/LINKED-PARTS.md 4.2 and 4.5).
 *
 * - A **pin** is a value the person set themselves: 'body.size', 'body.band', 'body.feet', 'body.height',
 *   'body.tilt', 'body.corner', 'part:<id>.<param>', 'part:<id>.place'. The store writes them from the `Edit` every
 *   action passes into `commit` (`editTargets`). Template values are not pins; Start over clears them (a new build
 *   has none); auto-arrange clears the layout pins (`withoutLayoutPins`). Old builds have none and behave as before.
 * - **Rank** (`rankOf`): who gives way. Lower wins. Pins rank in flow order (Body, the part chapters in
 *   ui/guide/flows.ts order, Finish, Engraving); inside a chapter the more recent pin wins. Then the current edit
 *   (`RANK_EDIT`), then anything the person did not choose (`RANK_FREE`).
 * - An **override** (`build.overrides`, `{ link, ids }`) is a link the person forced in Advanced mode. Settle leaves
 *   its breach alone until "Put it back in line" or until a later (not forced) edit changes those parts.
 *
 * `settleCtx(before, made, edit)` builds the `SettleCtx` the links' repairs read (core/links/types.ts).
 */
import { flowFor, BODY, ENGRAVING, FINISH, FINISH_PARAMS } from '../../ui/guide/flows';
import { getModuleDef } from '../registry';
import type { Build, Edit, Override, PinTarget } from '../types';
import type { SettleCtx } from './types';

/* ------------------------------------------------------------------ */
/* Targets                                                              */
/* ------------------------------------------------------------------ */

export const PIN_SIZE = 'body.size';
export const PIN_BAND = 'body.band';
export const PIN_FEET = 'body.feet';
export const PIN_HEIGHT = 'body.height';
export const PIN_TILT = 'body.tilt';
export const PIN_CORNER = 'body.corner';
/** one param of one part */
export const partPin = (id: string, param: string): PinTarget => `part:${id}.${param}`;
/** where one part sits (x, y, rot, face) */
export const placePin = (id: string): PinTarget => `part:${id}.place`;

/** the current edit, when it is not itself pinned: beats followers and defaults, gives way to pins */
export const RANK_EDIT = 1_000_000;
/** anything the person did not choose (followers, defaults, template values) */
export const RANK_FREE = 1_000_000_000;

/** the links that keep the unit buildable (LINKED-PARTS 4.1 'required'); Simple mode never leaves one broken */
export const REQUIRED_LINKS: ReadonlySet<string> = new Set([
  'on-body', 'controls-clear', 'band-whole-parts', 'walls', 'height-needs', 'tilt-limit', 'engravings',
]);
export const isRequiredLink = (link: string): boolean => REQUIRED_LINKS.has(link);

/** chassis field -> the pin it writes */
const CHASSIS_PIN: Record<string, PinTarget> = {
  width: PIN_SIZE, depth: PIN_SIZE,
  rearRise: PIN_BAND, rearRiseDepth: PIN_BAND, rearRiseShape: PIN_BAND,
  feet: PIN_FEET, feetHeight: PIN_FEET,
  height: PIN_HEIGHT, slimness: PIN_HEIGHT,
  tilt: PIN_TILT, rearLift: PIN_TILT,
  corner: PIN_CORNER,
};
/** edit kinds that are a body choice, and the pin each writes when the edit names no field */
const KIND_PIN: Partial<Record<Edit['kind'], PinTarget>> = { size: PIN_SIZE, band: PIN_BAND, height: PIN_HEIGHT, tilt: PIN_TILT };

/** what the edit changed, as targets (the fields it names; a 'chassis' / 'size' edit names chassis fields) */
export function editTargets(edit: Edit): PinTarget[] {
  const out = new Set<PinTarget>();
  const fields = (edit.field ?? '').split(',').map((f) => f.trim()).filter(Boolean);
  switch (edit.kind) {
    case 'size': case 'band': case 'height': case 'tilt': case 'chassis': {
      for (const f of fields) { const t = CHASSIS_PIN[f]; if (t) out.add(t); }
      const k = KIND_PIN[edit.kind];
      if (k && out.size === 0) out.add(k);
      break;
    }
    case 'param':
      for (const id of edit.ids ?? []) for (const f of fields) out.add(partPin(id, f));
      break;
    case 'move': case 'rotate':
      for (const id of edit.ids ?? []) out.add(placePin(id));
      break;
    default: break;
  }
  return [...out];
}

/* ------------------------------------------------------------------ */
/* Pins on a build                                                      */
/* ------------------------------------------------------------------ */

export const pinsOf = (b: Build): readonly PinTarget[] => b.pins ?? [];

/** 'part:x.size' -> 'part:x'; 'body.size' -> 'body' */
const ownerOf = (t: PinTarget): string => { const i = t.indexOf('.'); return i < 0 ? t : t.slice(0, i); };
/**
 * A pin protects only what it names (R7-1): a pin of a whole owner ('part:x', 'body') covers every field of it, but a
 * pin of one field ('part:x.labelColor') never covers the owner or another field (a colour never freezes a size or a
 * place).
 */
const covers = (pin: PinTarget, target: PinTarget): boolean =>
  pin === target || (!pin.includes('.') && ownerOf(target) === pin);

/** true when `target` is pinned on `b` (a field pin covers that field only; see `covers`) */
export function isPinned(b: Build, target: PinTarget): boolean {
  return pinsOf(b).some((p) => covers(p, target));
}
/** the body size is the person's: pinned, or a real unit's (R7-4: `inspiredBy` pins its body like a pin) */
export const bodyPinned = (b: Build): boolean => isPinned(b, PIN_SIZE) || !!b.inspiredBy;

/**
 * `b` with `targets` pinned, the most recent last (a target pinned again moves to the end). Same object when
 * nothing changes.
 */
export function withPins(b: Build, targets: readonly PinTarget[]): Build {
  if (targets.length === 0) return b;
  const now = pinsOf(b);
  const tail = now.slice(now.length - targets.length);
  if (tail.length === targets.length && tail.every((t, i) => t === targets[i])) return b;
  const drop = new Set(targets);
  return { ...b, pins: [...now.filter((p) => !drop.has(p)), ...targets] };
}

/** `b` without the pins `drop` matches (the `pins` key goes when none are left). Same object when none match. */
export function withoutPins(b: Build, drop: (t: PinTarget) => boolean): Build {
  const now = b.pins;
  if (!now || !now.some(drop)) return b;
  const pins = now.filter((t) => !drop(t));
  const next: Build = { ...b, pins };
  if (pins.length === 0) delete next.pins;
  return next;
}

/** auto-arrange lays the parts out again: where they sat is no longer the person's choice */
export const withoutLayoutPins = (b: Build): Build => withoutPins(b, (t) => t.startsWith('part:') && t.endsWith('.place'));

/** pins of parts that are gone are dropped (a removed part protects nothing) */
export function withLivePins(b: Build): Build {
  if (!b.pins?.length) return b;
  const ids = new Set(b.modules.map((m) => m.id));
  return withoutPins(b, (t) => t.startsWith('part:') && !ids.has(ownerOf(t).slice(5)));
}

/* ------------------------------------------------------------------ */
/* Flow rank                                                            */
/* ------------------------------------------------------------------ */

/** the chapter index of a target in the build's flow: Body 0, part chapters in order, then Finish, then Engraving */
export function chapterOf(b: Build, target: PinTarget): number {
  const chapters = flowFor(b.base).chapters;
  const at = (id: string): number => { const i = chapters.findIndex((c) => c.id === id); return i < 0 ? chapters.length : i; };
  if (target.startsWith('body')) return at(BODY);
  if (target.startsWith('engraving')) return at(ENGRAVING);
  if (target.startsWith('look')) return at(FINISH);
  if (target.startsWith('part:')) {
    const dot = target.indexOf('.');
    const id = target.slice(5, dot < 0 ? undefined : dot);
    const field = dot < 0 ? '' : target.slice(dot + 1);
    if (field && FINISH_PARAMS.has(field)) return at(FINISH);
    const type = b.modules.find((m) => m.id === id)?.type;
    const i = type ? chapters.findIndex((c) => c.id !== BODY && c.types.includes(type)) : -1;
    // a part no chapter covers sits just before Finish
    return i >= 0 ? i : Math.max(0, at(FINISH) - 0.5);
  }
  return at(FINISH);
}

/**
 * rank of `target` on `b`: lower wins (see the file comment). A whole part ('part:x') ranks by the best of its pins
 * (the person's earliest-chapter choice on it), so a repair moves the part they cared least about.
 */
export function rankOn(b: Build, target: PinTarget, edit?: Edit): number {
  const pins = pinsOf(b);
  const whole = !target.includes('.');
  let best = Infinity;
  for (let i = pins.length - 1; i >= 0; i--) {
    if (!(covers(pins[i], target) || (whole && ownerOf(pins[i]) === target))) continue;
    best = Math.min(best, pinRank(b, pins, i));
    if (!whole) break;
  }
  if (best < Infinity) return best;
  if (edit && editTargets(edit).some((t) => covers(t, target) || (whole && ownerOf(t) === target))) return RANK_EDIT;
  return RANK_FREE;
}

/** the rank of the pin at `i`: its chapter, then (inside a chapter) how many later pins of that chapter there are */
function pinRank(b: Build, pins: readonly PinTarget[], i: number): number {
  const ch = chapterOf(b, pins[i]);
  let later = 0;
  for (let j = i + 1; j < pins.length; j++) if (chapterOf(b, pins[j]) === ch) later++;
  return ch * 1000 + Math.min(later, 999) + 1;
}

/* ------------------------------------------------------------------ */
/* Overrides                                                            */
/* ------------------------------------------------------------------ */

export const overridesOf = (b: Build): readonly Override[] => b.overrides ?? [];
const sameIds = (a: readonly string[], c: readonly string[]): boolean => a.length === c.length && a.every((x) => c.includes(x));
const meets = (a: readonly string[], c: readonly string[]): boolean => a.some((x) => c.includes(x));

/**
 * R7-10: the links an override with no parts may cover as a whole: the body-level ones (their breaches name no part,
 * or the band's own). A part link is only ever overridden on the parts named.
 */
export const wholeLinkOk = (link: string): boolean => link === 'height-needs' || link === 'tilt-limit' || link.startsWith('band-');
/** the link ids settle knows (sanitize drops overrides of any other) */
export const KNOWN_LINKS: ReadonlySet<string> = new Set([
  'on-body', 'controls-clear', 'walls', 'band-whole-parts', 'height-needs', 'tilt-limit', 'engravings',
  'mirror-partner', 'deck-group', 'strip-set', 'deck-has-strip', 'band-hugs', 'panels-follow',
]);

/**
 * true when an override of `link` in `b` covers every id in `ids` (an override with no ids covers the whole link, for
 * the body-level links only: `wholeLinkOk`). `simple`: Simple mode, where an override never switches a required link
 * off as a whole (R7-10): only overrides that name the parts count.
 */
export function overridden(b: Build, link: string, ids: readonly string[], simple = false): boolean {
  return overridesOf(b).some((o) => o.link === link
    && (o.ids.length === 0 ? !simple && wholeLinkOk(link) : ids.length > 0 && ids.every((id) => o.ids.includes(id))));
}

/** `b` with `add` kept as overrides (duplicates skipped). Same object when nothing is new. */
export function withOverrides(b: Build, add: readonly Override[]): Build {
  const now = overridesOf(b);
  const fresh: Override[] = [];
  for (const o of add) {
    if (!o || typeof o.link !== 'string') continue;
    const ids = [...new Set(o.ids)].sort();
    if ([...now, ...fresh].some((x) => x.link === o.link && sameIds(x.ids, ids))) continue;
    fresh.push({ link: o.link, ids });
  }
  return fresh.length ? { ...b, overrides: [...now, ...fresh] } : b;
}

/** `b` without the overrides `drop` matches (the key goes when none are left). Same object when none match. */
export function withoutOverrides(b: Build, drop: (o: Override, i: number) => boolean): Build {
  const now = b.overrides;
  if (!now || !now.some(drop)) return b;
  const overrides = now.filter((o, i) => !drop(o, i));
  const next: Build = { ...b, overrides };
  if (overrides.length === 0) delete next.overrides;
  return next;
}

/**
 * Overrides that end with this edit: those whose parts are all gone, and (for an edit that is not forced) those
 * whose parts the edit changed, or, for a band edit, the band's own. Same object when none end.
 */
export function pruneOverrides(b: Build, edit: Edit): Build {
  if (!b.overrides?.length) return b;
  const live = new Set(b.modules.map((m) => m.id));
  // "Put it back in line" drops its own override and nothing else
  const touched = edit.forced || edit.field?.startsWith('override:') ? [] : (edit.ids ?? []);
  const targets = edit.forced ? [] : editTargets(edit);
  const bandEdit = !edit.forced && (edit.kind === 'band' || targets.includes(PIN_BAND));
  // R7-10: a body-level override with no parts ends on a later (not forced) edit of what it is about
  const bodyEnds = (o: Override): boolean => o.ids.length === 0
    && ((o.link === 'height-needs' && (edit.kind === 'height' || targets.includes(PIN_HEIGHT)))
      || (o.link === 'tilt-limit' && (edit.kind === 'tilt' || targets.includes(PIN_TILT))));
  return withoutOverrides(b, (o) =>
    (o.ids.length > 0 && !o.ids.some((id) => live.has(id)))
    || meets(o.ids, touched)
    || (bandEdit && o.link.startsWith('band'))
    || (!edit.forced && !edit.field?.startsWith('override:') && bodyEnds(o)));
}

/* ------------------------------------------------------------------ */
/* The settle context                                                   */
/* ------------------------------------------------------------------ */

/**
 * The `SettleCtx` for one edit: `before` the build the edit started from, `made` what the action made of it (its
 * pins and overrides are the ones that count), `edit` the edit. LINKS14's `settle` builds one per edit and passes it
 * to every repair.
 */
export function settleCtx(before: Build, made: Build, edit: Edit, opts: { simple?: boolean } = {}): SettleCtx {
  const own = editTargets(edit);
  // R7-2: "Put it back in line" names the override's parts, but they are what the repair has to move
  const putBack = !!edit.field?.startsWith('override:');
  // R7-1: the chapter of the current edit (its earliest target); a place pinned in a LATER chapter gives way to it
  const editChapter = own.length ? Math.min(...own.map((t) => chapterOf(made, t))) : -Infinity;
  /** the pin that covers `target` in `b`, if any (the most recent) */
  const pinOf = (b: Build, target: PinTarget): PinTarget | undefined => {
    const pins = pinsOf(b);
    for (let i = pins.length - 1; i >= 0; i--) if (covers(pins[i], target)) return pins[i];
    return undefined;
  };
  const pinHolds = (b: Build, target: PinTarget): boolean => {
    const pin = pinOf(b, target);
    if (pin === undefined) return false;
    // a later-chapter pin never blocks an earlier-chapter edit: where a part sits gives way (its other pins hold)
    if (target.endsWith('.place') && chapterOf(b, pin) > editChapter) return false;
    return true;
  };
  return {
    before,
    edit,
    protects(build: Build, target: PinTarget): boolean {
      if (target.startsWith('part:')) {
        const dot = target.indexOf('.');
        const id = target.slice(5, dot < 0 ? undefined : dot);
        if (!build.modules.some((m) => m.id === id)) return false;
        if (putBack && edit.ids?.includes(id)) return false;
        // the parts the current edit touched are not moved or changed by a repair (the edit gets what it asks)
        if (edit.ids?.includes(id)) return true;
        // R7-4: a real unit's layout is the person's like a pin of each part's place (its chapter's rank: a body edit
        // still moves the whole layout inside, an edit in a part's own or a later chapter does not move it)
        if (target.endsWith('.place') && (made.inspiredBy || build.inspiredBy) && !(chapterOf(made, target) > editChapter)) return true;
      }
      if (own.some((t) => covers(t, target))) return true;
      // R7-4: a real unit's body size is pinned
      if (target === PIN_SIZE && (made.inspiredBy || build.inspiredBy)) return true;
      return pinHolds(made, target) || pinHolds(build, target);
    },
    rankOf(target: PinTarget): number {
      return rankOn(made, target, edit);
    },
    forced(linkId: string, ids: string[]): boolean {
      if (overridden(made, linkId, ids, !!opts.simple)) return true;
      if (!edit.forced) return false;
      // a forced edit forces every link on the parts it touched; a body edit (no parts) every link it breaks
      return !edit.ids?.length || meets(edit.ids, ids);
    },
  };
}

/* ------------------------------------------------------------------ */
/* Words for the Review list and the inspector                          */
/* ------------------------------------------------------------------ */

/** what each link keeps, as the start of a line about an override ("Band edge runs through: Deck screen") */
const LINK_WORDS: Record<string, string> = {
  'on-body': 'Past the edge of the body',
  'controls-clear': 'Closer together than usual',
  'band-whole-parts': 'Band edge runs through',
  'band-hugs': 'Band edge kept where you set it',
  walls: 'Past the side of the body',
  'height-needs': 'Body lower than the parts need',
  'tilt-limit': 'Tilted past the usual limit',
  engravings: 'Engraving kept where you set it',
  'panels-follow': 'Panel kept where you set it',
  'mirror-partner': 'Not matched on the other deck',
  'strip-set': 'Channel strip set on its own',
  'deck-group': 'Moved apart from its deck',
  'deck-has-strip': 'Deck without its own channel strip',
};

/**
 * One line for an override, for the Review list and the inspector: "Band edge runs through: Deck screen (deck 1)".
 * Part names come from the catalog; a part that is gone is left out.
 */
export function overrideText(b: Build, o: Override): string {
  const names = o.ids.map((id) => {
    const m = b.modules.find((x) => x.id === id);
    if (!m) return '';
    const name = getModuleDef(m.type)?.name ?? m.type;
    return m.deck !== undefined && b.modules.some((x) => x.type === m.type && x.id !== m.id) ? `${name} (deck ${m.deck})` : name;
  }).filter(Boolean);
  const head = LINK_WORDS[o.link] ?? 'Set your way';
  return names.length ? `${head}: ${names.join(', ')}` : head;
}
