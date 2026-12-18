/**
 * Round 8 (user test R7-1, R7-3): choices that change the size or the order of parts make room for themselves.
 *
 * - `paramMakingRoom` / `previewParamChange`: a size change (bigger platter, longer fader, bigger pads) applied to
 *   several parts at once nudges the neighbours, re-tidies the layout or grows the body, and never leaves a new
 *   layout problem (overlap, off the body, crowding). The store action is `setParamMakingRoom`.
 * - `deckSymmetry` / `withDeckSymmetry`: "Mirrored" and "Same both sides" really move the parts of the right-hand
 *   decks. The store action is `setDeckSymmetry`.
 */
import { GRID, MODULE_GAP, fitChassisRaw, overLimits, sameLayout, snap, tryArrange } from './arrange';
import { faceOf } from './defaults';
import { addCost, estimateDelta, growText } from './place';
import { getModuleDef } from './registry';
import { resolveBuild, resolveModule } from './resolve';
import { validate } from './rules';
import { smallerVersions } from './fitpart';
import { PIN_SIZE, bodyPinned, editTargets, settleCtx, withPins, withoutPins } from './links/pins';
import { settle } from './links/index';
import type { Build, Edit, ParamValue, PlacedModule, Rect } from './types';

/* ------------------------------------------------------------------ */
/* Problems a layout change can cause                                   */
/* ------------------------------------------------------------------ */

interface Problems {
  /** ids of errors and warnings about the layout (fit, ergonomics) */
  layout: Set<string>;
  /** errors and warnings of every kind */
  loud: Set<string>;
  errors: number;
}
const problemCache = new WeakMap<Build, Problems>();
function problemsOf(b: Build): Problems {
  let p = problemCache.get(b);
  if (p) return p;
  const v = validate(resolveBuild(b), { vet: false });
  const layout = new Set<string>(); const loud = new Set<string>();
  for (const i of v.issues) {
    if (i.severity === 'info') continue;
    loud.add(i.id);
    // engravings are text, not parts: a choice is never refused for them; the tile names them instead (`newIssues`)
    if ((i.category === 'fit' || i.category === 'ergonomics') && !i.ruleId.startsWith('fit.engraving')) layout.add(i.id);
  }
  p = { layout, loud, errors: v.errors };
  problemCache.set(b, p);
  return p;
}
/** layout problems in `after` that `before` did not have */
function newLayoutProblems(before: Build, after: Build): string[] {
  if (overLimits(after.chassis)) return ['body.too-big'];
  const a = problemsOf(before).layout;
  return [...problemsOf(after).layout].filter((id) => !a.has(id));
}

/** true when the layout is exactly what auto-arrange gives (a template, or a layout the person tidied) */
const tidyCache = new WeakMap<Build, boolean>();
export function isTidy(b: Build): boolean {
  let t = tidyCache.get(b);
  if (t === undefined) {
    let arranged: Build | null = null;
    try { arranged = tryArrange(b); } catch { arranged = null; }
    t = !!arranged && sameLayout(b, arranged);
    tidyCache.set(b, t);
  }
  return t;
}

/* ------------------------------------------------------------------ */
/* Nudging neighbours                                                   */
/* ------------------------------------------------------------------ */

const overlapBy = (a: Rect, b: Rect, gap: number): { x: number; y: number } => ({
  x: Math.min(a.x + a.w + gap - b.x, b.x + b.w + gap - a.x),
  y: Math.min(a.y + a.h + gap - b.y, b.y + b.h + gap - a.y),
});
const gapBetween = (a: Rect, b: Rect): number => Math.max(b.x - (a.x + a.w), a.x - (b.x + b.w), b.y - (a.y + a.h), a.y - (b.y + b.h));

/**
 * The changed parts keep their centre; every faceplate part they now run into is pushed away (along the axis that
 * needs the smaller move), and so on outwards. Pairs that already shared space before the change are left alone
 * (keys tucked beside a round platter). The body then grows to hold everything. Wall parts never move.
 */
export function pushApart(before: Build, raw: Build, ids: string[]): Build {
  const r0 = resolveBuild(before); const r1 = resolveBuild(raw);
  const old = new Map(r0.modules.filter((m) => m.face === 'top').map((m) => [m.placed.id, m.bounds]));
  const rects = new Map<string, Rect>(r1.modules.filter((m) => m.face === 'top').map((m) => [m.placed.id, { ...m.bounds }]));
  const changed = new Set(ids.filter((id) => rects.has(id)));
  // a part that changed size grows about its centre
  for (const id of changed) {
    const was = old.get(id); const now = rects.get(id)!;
    if (!was) continue;
    now.x = snap(was.x + was.w / 2 - now.w / 2);
    now.y = snap(was.y + was.h / 2 - now.h / 2);
  }
  // parts that already shared space before the change move as one (meters set inside a knob bank)
  const root = new Map<string, string>();
  const find = (id: string): string => { let r = id; while (root.has(r) && root.get(r) !== r) r = root.get(r)!; return r; };
  const loose = [...old.keys()].filter((id) => !changed.has(id) && rects.has(id));
  for (let i = 0; i < loose.length; i++) {
    for (let j = i + 1; j < loose.length; j++) {
      const o = overlapBy(old.get(loose[i])!, old.get(loose[j])!, 0);
      if (o.x > 0.001 && o.y > 0.001) root.set(find(loose[j]), find(loose[i]));
    }
  }
  const groupOf = new Map<string, string[]>();
  for (const id of loose) { const r = find(id); groupOf.set(r, [...(groupOf.get(r) ?? []), id]); }
  const members = (id: string): string[] => (changed.has(id) ? [id] : groupOf.get(find(id)) ?? [id]);
  const queue = [...changed];
  let guard = 0;
  while (queue.length > 0 && guard++ < 600) {
    const a = queue.shift()!; const A = rects.get(a)!;
    for (const [b, B] of rects) {
      if (b === a) continue;
      if (!changed.has(a) && !changed.has(b) && find(a) === find(b)) continue;
      const wasA = old.get(a); const wasB = old.get(b);
      // how far the two may run into each other: a pair that already shared space before the change (keys tucked
      // beside a round platter) may keep sharing as much as it did, any other pair keeps a gap
      const before0 = wasA && wasB ? overlapBy(wasA, wasB, 0) : null;
      const shared = !!before0 && before0.x > 0.001 && before0.y > 0.001;
      const gap = wasA && wasB && !shared ? Math.min(MODULE_GAP, Math.max(GRID, gapBetween(wasA, wasB))) : MODULE_GAP;
      const lim = shared ? before0! : { x: -gap, y: -gap };
      const o0 = overlapBy(A, B, 0);
      const o = { x: o0.x - lim.x, y: o0.y - lim.y };
      if (o.x <= 0.001 || o.y <= 0.001) continue;
      // both changed (deck 1 and deck 2 jogs): only the later one in the list moves
      if (changed.has(b) && changed.has(a) && ids.indexOf(b) < ids.indexOf(a)) continue;
      const right = B.x + B.w / 2 >= A.x + A.w / 2; const down = B.y + B.h / 2 >= A.y + A.h / 2;
      const step = (v: number): number => Math.ceil(v / GRID - 0.001) * GRID;
      const dx = o.x <= o.y ? (right ? step(o.x) : -step(o.x)) : 0;
      const dy = o.x <= o.y ? 0 : (down ? step(o.y) : -step(o.y));
      for (const g of members(b)) { const G = rects.get(g)!; G.x += dx; G.y += dy; queue.push(g); }
    }
  }
  const byId = new Map(r1.modules.map((m) => [m.placed.id, m.bounds]));
  const modules = raw.modules.map((m) => {
    const now = rects.get(m.id); const was = byId.get(m.id);
    if (!now || !was || (now.x === was.x && now.y === was.y)) return m;
    return { ...m, x: snap(m.x + now.x - was.x), y: snap(m.y + now.y - was.y) };
  });
  return fitChassisRaw({ ...raw, modules }, false);
}

/* ------------------------------------------------------------------ */
/* A parameter change that makes room for itself                         */
/* ------------------------------------------------------------------ */

export interface RoomResult {
  /** the build with the new value and the room made for it (the same object as the input when nothing changes) */
  build: Build;
  /** how the room was made: 'none' = the value fitted as it was; 'nudged' = neighbours moved; 'tidied' = the
   *  layout was arranged again; 'grown' = only the body grew; 'refused' = no way without new problems */
  how: 'none' | 'nudged' | 'tidied' | 'grown' | 'refused' | 'same';
  /** ready-to-show sentence ("Body grew 40 mm wider, +$30 est."); '' when there is nothing to say */
  message: string;
  /**
   * PINS14: the body size is pinned and the choice only fits if the body grows ("40 mm deeper"). Refused unless the
   * call said yes (`grow`); with the yes the body grew and the size is unpinned (`build.pins` loses 'body.size').
   */
  needsGrow?: string;
  /** PINS14: refused on a pinned body: the closest smaller version of the part that fits this body as it is */
  smaller?: { key: string; value: ParamValue; label: string };
  /** R7-4: with `needsGrow`, how far the shown estimate would move when the body grows ("+$650 est."), '' when it would not */
  price?: string;
}

/** PINS14: how the make-room ladder may treat the body */
export interface RoomOpts {
  /**
   * The yes to growing a pinned body (the tap on a "Body grows N mm" tile). Default false. A body that is not
   * pinned grows as before whatever this says.
   */
  grow?: boolean;
}

const usd = (n: number): string => `$${Math.round(Math.abs(n)).toLocaleString('en-US')}`;
const signed = (n: number): string => `${n >= 0 ? '+' : '\u2212'}${usd(n)}`;
export const NO_ROOM_FOR_CHOICE = 'No room for that here, even in the largest body. Remove or move a part first.';

/**
 * Round 11: true when the parts in `ids` take a different footprint (or wall footprint) in `after` than in `before`
 * (a horizontal tempo fader, play and cue side by side, 8 pad modes, a 4-band EQ, an effects touch pad). Such a
 * choice goes through the same make-room path and tile preview as a size.
 */
function resizesParts(before: Build, after: Build, ids: string[]): boolean {
  const want = new Set(ids);
  const was = new Map(before.modules.filter((m) => want.has(m.id)).map((m) => [m.id, m]));
  for (const m of after.modules) {
    const o = was.get(m.id);
    if (!o || o === m) continue;
    const def = getModuleDef(m.type);
    if (!def) continue;
    try {
      const a = resolveModule(o, def, before); const c = resolveModule(m, def, after);
      if (Math.abs(a.bounds.w - c.bounds.w) > 0.01 || Math.abs(a.bounds.h - c.bounds.h) > 0.01) return true;
    } catch { return true; }
  }
  return false;
}

/** Round 11: whether setting `key` = `value` on the parts in `ids` changes how much room they take (cheap: no rules run). */
export function choiceResizes(b: Build, ids: string[], key: string, value: ParamValue): boolean {
  const raw = setParams(b, ids, key, value);
  return raw !== b && resizesParts(b, raw, ids);
}

function setParams(b: Build, ids: string[], key: string, value: ParamValue): Build {
  const want = new Set(ids);
  let changed = false;
  const modules = b.modules.map((m) => {
    if (!want.has(m.id) || m.params[key] === value) return m;
    changed = true;
    const next = { ...m, params: { ...m.params, [key]: value } };
    // UC2 (CORE16-A): a top part that changes size keeps its centre (kept on the body), so a smaller one stays inside
    // the room it had (a mini jog on a real unit no longer slides into the knob in the big wheel's corner) and going
    // back to the size it had puts it back exactly where it was
    const def = getModuleDef(m.type);
    if (!def || faceOf(m) !== 'top') return next;
    const was = resolveModule(m, def, b).bounds;
    const now = resolveModule(next, def, b).bounds;
    if (Math.abs(now.w - was.w) < 0.01 && Math.abs(now.h - was.h) < 0.01) return next;
    const half = (v: number): number => Math.round(v * 2) / 2;
    let dx = half((was.x + was.w / 2) - (now.x + now.w / 2)); let dy = half((was.y + was.h / 2) - (now.y + now.h / 2));
    // kept on the faceplate: a part that grows near an edge grows away from it, as before
    if (now.x + dx < 0) dx = -now.x; else if (now.x + now.w + dx > b.chassis.width) dx = Math.min(dx, b.chassis.width - now.x - now.w);
    if (now.y + dy < 0) dy = -now.y; else if (now.y + now.h + dy > b.chassis.depth) dy = Math.min(dy, b.chassis.depth - now.y - now.h);
    dx = Math.max(dx, -now.x); dy = Math.max(dy, -now.y);
    return dx || dy ? { ...next, x: half(m.x + dx), y: half(m.y + dy) } : next;
  });
  return changed ? { ...b, modules } : b;
}

/**
 * "Body grew 40 mm wider, +$108 est." / "Moved 3 parts to make room, +$12 est." / "Tidied the layout to make room".
 * The price is how far the shown estimate moves (`estimateDelta`), the same number `previewParamChange` puts on the
 * tile before the tap and the header moves by (round 9: the toast quoted the body's share only, "+$19" against the
 * tile's "+$108"; round 10: the tile quoted the unrounded move, "-$85" while the header and the toast moved $80).
 */
function roomMessage(before: Build, after: Build, how: RoomResult['how']): string {
  const grew = growText(before.chassis, after.chassis);
  const d = estimateDelta(before, after);
  const price = Math.round(d) ? `, ${signed(d)} est.` : '';
  if (grew) return `Body grew ${grew}${price}`;
  if (how === 'tidied') return `Tidied the layout to make room${price}`;
  if (how === 'nudged') {
    const was = new Map(before.modules.map((m) => [m.id, m]));
    const moved = after.modules.filter((m) => { const w = was.get(m.id); return w && (w.x !== m.x || w.y !== m.y) && w.params === m.params; }).length;
    return moved > 0 ? `Moved ${moved === 1 ? '1 part' : `${moved} parts`} to make room${price}` : '';
  }
  return '';
}

/**
 * Set `key` = `value` on every part in `ids` and make room for the result. Tries, in order: the value as it is
 * (a tidy layout is re-tidied first, so a smaller choice gives its space back), nudging the neighbours outwards
 * and growing the body, growing the body alone, then a full auto-arrange. The first result with no new layout
 * problem (overlap, off the body, crowding, a body past the size limits) wins. When none qualifies the choice is
 * refused: `build` is the input and `how` is 'refused'.
 */
export function paramMakingRoom(b: Build, ids: string[], key: string, value: ParamValue, opts: RoomOpts = {}): RoomResult {
  const raw = setParams(b, ids, key, value);
  if (raw === b) return { build: b, how: 'same', message: '' };
  // round 11: a choice that keeps every part's size (a colour, a light) is taken as it is when it adds no layout problem
  if (!resizesParts(b, raw, ids) && newLayoutProblems(b, raw).length === 0) return { build: raw, how: 'none', message: '' };
  // PINS14: a body the person sized is never grown by a later part edit without a yes. The ladder first tries to fit
  // inside it (retidy, nudge), then the smaller version of the part, and only then offers the growth
  if (!bodyPinned(b)) return roomLadder(b, raw, ids, true);
  const inside = roomLadder(b, raw, ids, false);
  if (inside.how !== 'refused') return inside;
  const grown = roomLadder(b, raw, ids, true);
  if (grown.how === 'refused') return grown;
  const needsGrow = growText(b.chassis, grown.build.chassis) || 'a little';
  const d = estimateDelta(b, grown.build);
  const price = Math.round(d) ? `${signed(d)} est.` : '';
  if (opts.grow) return { ...grown, build: withoutPins(grown.build, (t) => t === PIN_SIZE), needsGrow, price };
  const smaller = smallerFitting(b, ids, key, value);
  const name = partLabel(b, ids);
  // R7-17: "Jog wheels need", "Jog wheel needs"
  const message = `${name} ${ids.length > 1 ? 'need' : 'needs'} the body to grow ${needsGrow}.${smaller ? ` ${cap(smaller.label)} fits this body.` : ''}`;
  return { build: b, how: 'refused', message, needsGrow, price, ...(smaller ? { smaller } : {}) };
}

const cap = (s: string): string => s.charAt(0).toUpperCase() + s.slice(1);
const partLabel = (b: Build, ids: string[]): string => {
  const m = b.modules.find((x) => x.id === ids[0]);
  const name = (m && getModuleDef(m.type)?.name) || 'This part';
  return ids.length > 1 ? `${name}s` : name;
};

/**
 * PINS14: the make-room ladder for a change already made (`raw`, from `b`, the parts in `ids` changed). `grow`
 * false keeps the body's size (every try that changes it is skipped): LINKS14's on-body repair calls this with
 * `grow: !ctx.protects(build, 'body.size')`. Returns 'refused' with `build` = `b` when nothing qualifies.
 */
export function roomLadder(b: Build, raw: Build, ids: string[], grow = true): RoomResult {
  // R7-4: a real unit keeps its layout like pins: its parts never move to make room, unless the person said yes to
  // a bigger body (then the neighbours move out with it); it is never laid out again
  const real = !!b.inspiredBy;
  const tidy = !real && isTidy(b);
  const tries: Array<[RoomResult['how'], () => Build | null]> = real
    ? [['none', () => raw], ...(grow ? [['nudged', () => pushApart(b, raw, ids)], ['grown', () => fitChassisRaw(raw, false)]] as Array<[RoomResult['how'], () => Build | null]> : [])]
    : [
      ...(tidy ? [['tidied', () => tryArrange(raw)] as [RoomResult['how'], () => Build | null]] : []),
      ['none', () => raw],
      ['nudged', () => pushApart(b, raw, ids)],
      ['grown', () => fitChassisRaw(raw, false)],
      ...(tidy ? [] : [['tidied', () => tryArrange(raw)] as [RoomResult['how'], () => Build | null]]),
      ['tidied', () => tryArrange(fitChassisRaw(raw, false))],
    ];
  const sameBody = (c: Build): boolean => Math.abs(c.chassis.width - b.chassis.width) < 0.01 && Math.abs(c.chassis.depth - b.chassis.depth) < 0.01;
  for (const [how, make] of tries) {
    let cand: Build | null;
    try { cand = make(); } catch { cand = null; }
    if (!cand) continue;
    if (!grow && !sameBody(cand)) continue;
    if (newLayoutProblems(b, cand).length > 0) continue;
    const said = how === 'tidied' && sameLayout(cand, raw) ? 'none' : how;
    return { build: cand, how: said, message: roomMessage(b, cand, said) };
  }
  return { build: b, how: 'refused', message: NO_ROOM_FOR_CHOICE };
}

/** PINS14: the closest smaller version of the part (as asked) that fits this body without growing it, or undefined */
function smallerFitting(b: Build, ids: string[], key: string, value: ParamValue): RoomResult['smaller'] {
  const m = b.modules.find((x) => x.id === ids[0]);
  const def = m && getModuleDef(m.type);
  if (!m || !def) return undefined;
  const asked = { ...m.params, [key]: value };
  for (const sv of smallerVersions(b, def, asked, { deck: m.deck, channel: m.channel, mirrored: m.mirrored, rot: m.rot })) {
    let raw = setParams(b, ids, key, value);
    raw = setParams(raw, ids, sv.key, sv.value);
    if (roomLadder(b, raw, ids, false).how === 'refused') continue;
    // the label names the option as the person sees it: "8 inch" for the wheel size, "arrangement set to Two rows" otherwise
    const pd = def.params.find((p) => p.key === sv.key);
    const opt = pd?.options?.find((o) => o.value === sv.value);
    return { key: sv.key, value: sv.value, label: sv.key === key && opt ? opt.label : sv.label };
  }
  return undefined;
}

export interface ParamPreview {
  /** what the build would be after the choice (with the room made) */
  build: Build;
  /** how the body would grow: "40 mm wider", "40 mm wider and 12 mm deeper"; '' (falsy) when it keeps its size or shrinks */
  grows: string;
  /** the same as `grows` */
  growText: string;
  /** errors + warnings after the choice. For a refused choice: what the plain change would leave (more than now) */
  issuesAfter: number;
  /** titles of the errors and warnings the choice would add (about missing features: the layout never adds any) */
  newIssues: string[];
  /** how far the shown estimate moves (`estimateDelta`: the change of the total rounded to $10, the part and the body
   *  together): the number the tile, the toast after the tap and the header all quote */
  priceDelta: number;
  /** the body's share of the move (unrounded dollars) */
  bodyDelta: number;
  /** false = the choice would be refused (no room even in the largest body): disable the tile */
  fits: boolean;
  /** short words for the tile: "+$30 est., body grows 40 mm wider", "+$12 est.", "No room" or '' */
  note: string;
  how: RoomResult['how'];
  /** round 11: the choice changes the size the parts take on the board (show the cost and body line, never preview it on the model before the tap) */
  resizes: boolean;
  /** PINS14: the person set the body size ('body.size' is pinned): a tile that grows it reads "Body grows N mm" and its tap is the yes */
  bodyPinned: boolean;
  /** PINS14: the choice fits the body as it is (no growth). On a pinned body a resizing tile with this reads "Fits this body" */
  fitsBody: boolean;
  /**
   * S3 (CORE16-A): on a body the person set, a choice that needs it to grow: the same choice with one setting changed
   * that fits as it is ({ key, value, label }: "Small (22 mm)" pads), so the tile can offer it beside "Body grows N mm"
   */
  smaller?: RoomResult['smaller'];
  /**
   * R7-19: the tap would be refused by the settle pass (a link the make-room ladder does not know: a pinned height too
   * low for a motor, a band no stop can carry). The reason, as the toast would say it after "Not done: ".
   */
  refused?: string;
}

const previewCache = new WeakMap<Build, Map<string, ParamPreview>>();

/** R7-19: the reason settle would refuse `made` (from `build`, as `edit`), or '' (call-time import: links import room) */
function settleRefuses(build: Build, made0: Build, edit: Edit): string {
  const made = withPins(made0, editTargets(edit));
  const ctx = settleCtx(build, made, edit, { simple: true });
  const out = settle(build, made, edit, ctx, { only: (l) => l.strength === 'required' || !!l.cheap });
  if (out.build !== build) return '';
  const says = out.report.left[0]?.says ?? out.report.said.replace(/^Not done: /, '');
  return says || 'That would not fit here';
}

/**
 * What a choice would do, before the tap: whether the body grows, the issues after, and the price change.
 * Remembered per build object and choice, so a row of tiles asks once each.
 */
export function previewParamChange(build: Build, ids: string[], key: string, value: ParamValue): ParamPreview {
  const memoKey = `${ids.join(',')}|${key}|${JSON.stringify(value)}`;
  let memo = previewCache.get(build);
  const hit = memo?.get(memoKey);
  if (hit) return hit;
  // PINS14: the tile shows what its tap does, and the tap is the yes to growing a pinned body
  const res = paramMakingRoom(build, ids, key, value, { grow: true });
  const after = res.build;
  const pinned = bodyPinned(build);
  const cost = res.how === 'refused' || after === build ? { total: 0, body: 0, grows: false } : addCost(build, after);
  const delta = res.how === 'refused' ? 0 : estimateDelta(build, after);
  const grew = growText(build.chassis, after.chassis);
  const v = validate(resolveBuild(res.how === 'refused' ? setParams(build, ids, key, value) : after), { vet: false });
  const had = problemsOf(build).loud;
  const newIssues = v.issues.filter((i) => i.severity !== 'info' && !had.has(i.id)).map((i) => i.title);
  const resizes = choiceResizes(build, ids, key, value);
  const fitsBody = res.how !== 'refused' && !grew;
  const note = res.how === 'refused' ? 'No room'
    : pinned && grew ? [`Body grows ${grew}`, Math.round(delta) ? `${signed(delta)} est.` : ''].filter(Boolean).join(', ')
    : pinned && resizes && fitsBody ? ['Fits this body', Math.round(delta) ? `${signed(delta)} est.` : ''].filter(Boolean).join(', ')
    : [Math.round(delta) ? `${signed(delta)} est.` : '', grew ? `body grows ${grew}` : ''].filter(Boolean).join(', ');
  const out: ParamPreview = {
    build: after, grows: cost.grows ? grew : '', growText: grew, issuesAfter: v.errors + v.warnings, newIssues,
    priceDelta: delta, bodyDelta: cost.body, fits: res.how !== 'refused', note, how: res.how, resizes, bodyPinned: pinned, fitsBody,
  };
  // S3 (CORE16-A): on a body the person set, a choice that needs a bigger body also names the smaller version of it
  // that fits (the same controls in less room: "Small (22 mm)" pads for a 4 x 4 grid), for the tile and its toast
  if (pinned && grew) {
    const sm = smallerFitting(build, ids, key, value);
    if (sm) out.smaller = sm;
  }
  // R7-19: what settle would do with the tap: the required links and the cheap follow links, as commit runs them
  if (res.how !== 'refused' && after !== build) {
    const why = settleRefuses(build, after, { kind: 'param', ids: [...ids], field: key });
    if (why) out.refused = why;
  }
  if (!memo) { memo = new Map(); previewCache.set(build, memo); }
  memo.set(memoKey, out);
  return out;
}

/* ------------------------------------------------------------------ */
/* Left and right: mirrored or the same                                 */
/* ------------------------------------------------------------------ */

export type DeckSymmetry = 'mirrored' | 'same' | 'custom';
/** parts whose own layout is never flipped (a tempo fader, pads and screens read the same on both sides) */
export const MIRROR_FIXED_TYPES: ReadonlySet<string> = new Set(['tempo', 'pads', 'deck-display', 'browse', 'main-display']);

interface DeckPair { left: number; right: number; pairs: Array<{ l: PlacedModule; r: PlacedModule; lr: Rect; rr: Rect }>; L: Rect; R: Rect }

const box = (rs: Rect[]): Rect => {
  const x0 = Math.min(...rs.map((r) => r.x)); const y0 = Math.min(...rs.map((r) => r.y));
  return { x: x0, y: y0, w: Math.max(...rs.map((r) => r.x + r.w)) - x0, h: Math.max(...rs.map((r) => r.y + r.h)) - y0 };
};

/** decks 1 and 2, 3 and 4, 5 and 6 (odd decks sit on the left, even on the right), with their faceplate parts matched by type */
function deckPairs(b: Build): DeckPair[] {
  const r = resolveBuild(b);
  const deckParts = r.modules.filter((m) => m.face === 'top' && m.def.scope === 'deck');
  const byDeck = new Map<number, typeof deckParts>();
  for (const m of deckParts) { const d = m.placed.deck ?? 1; byDeck.set(d, [...(byDeck.get(d) ?? []), m]); }
  const out: DeckPair[] = [];
  for (const [left, ls] of [...byDeck].sort((a, c) => a[0] - c[0])) {
    if (left % 2 === 0) continue;
    const rs = byDeck.get(left + 1);
    if (!rs || rs.length === 0) continue;
    const pairs: DeckPair['pairs'] = [];
    const used = new Set<string>();
    for (const l of ls) {
      const m = rs.find((x) => x.placed.type === l.placed.type && !used.has(x.placed.id));
      if (!m) continue;
      used.add(m.placed.id);
      pairs.push({ l: l.placed, r: m.placed, lr: l.bounds, rr: m.bounds });
    }
    if (pairs.length === 0) continue;
    out.push({ left, right: left + 1, pairs, L: box(ls.map((m) => m.bounds)), R: box(rs.map((m) => m.bounds)) });
  }
  return out;
}

/** where the right-hand part goes: the left-hand part's place in its deck, reflected (mirrored) or copied (same), in the right deck's box */
function targetRect(p: DeckPair, l: Rect, r: Rect, mode: 'mirrored' | 'same'): Rect {
  const cx = p.R.x + p.R.w / 2; // the right deck keeps its centre
  const left = cx - p.L.w / 2;
  const offX = mode === 'mirrored' ? p.L.x + p.L.w - (l.x + l.w) : l.x - p.L.x;
  return { x: left + offX + (l.w - r.w) / 2, y: p.R.y + (l.y - p.L.y) + (l.h - r.h) / 2, w: r.w, h: r.h };
}

const TOL = GRID + 0.01;
const near = (a: Rect, b: Rect): boolean => Math.abs(a.x - b.x) <= TOL && Math.abs(a.y - b.y) <= TOL;

/**
 * How the right-hand decks relate to the left-hand ones, by where their parts are: 'mirrored' when every matched
 * part of deck 2 (4, 6) sits where deck 1's (3, 5) sits reflected about the deck's centre line, 'same' when it sits
 * where a straight copy puts it, 'custom' otherwise (or with no pair of decks). When both read true (every part
 * centred in its deck) the parts' own `mirrored` flags decide.
 */
export function deckSymmetry(b: Build): DeckSymmetry {
  const pairs = deckPairs(b);
  if (pairs.length === 0) return 'custom';
  let mirrored = true; let same = true;
  for (const p of pairs) {
    for (const q of p.pairs) {
      if (!near(targetRect(p, q.lr, q.rr, 'mirrored'), q.rr)) mirrored = false;
      if (!near(targetRect(p, q.lr, q.rr, 'same'), q.rr)) same = false;
    }
  }
  if (mirrored && same) {
    const flagged = pairs.some((p) => p.pairs.some((q) => q.r.mirrored === true && !MIRROR_FIXED_TYPES.has(q.r.type)));
    return flagged ? 'mirrored' : 'same';
  }
  return mirrored ? 'mirrored' : same ? 'same' : 'custom';
}

/**
 * Move the right-hand decks' parts so they mirror the left-hand decks ('mirrored') or copy them ('same'), and set
 * the parts' own `mirrored` flag to match (a jog's or a transport's inner layout flips with it; tempo faders, pads
 * and screens never flip). Parts of the right deck with no partner on the left stay where they are. The body grows
 * when the result needs it; when the result would overlap something it is tidied instead, and when nothing works
 * the build comes back unchanged (`ok` false).
 */
export function withDeckSymmetry(b: Build, mode: 'mirrored' | 'same'): { build: Build; ok: boolean; message: string } {
  const pairs = deckPairs(b);
  if (pairs.length === 0) return { build: b, ok: false, message: '' };
  const moves = new Map<string, { x: number; y: number; flag: boolean }>();
  for (const p of pairs) {
    for (const q of p.pairs) {
      const t = targetRect(p, q.lr, q.rr, mode);
      moves.set(q.r.id, { x: snap(q.r.x + t.x - q.rr.x), y: snap(q.r.y + t.y - q.rr.y), flag: mode === 'mirrored' && !MIRROR_FIXED_TYPES.has(q.r.type) });
    }
  }
  const moved: Build = {
    ...b,
    modules: b.modules.map((m) => {
      const mv = moves.get(m.id);
      if (!mv) return m;
      const { mirrored: _drop, ...rest } = m;
      void _drop;
      return mv.flag ? { ...rest, x: mv.x, y: mv.y, mirrored: true } : { ...rest, x: mv.x, y: mv.y };
    }),
  };
  const say = mode === 'mirrored' ? 'The right-hand decks now mirror the left' : 'Every deck now has the same layout';
  for (const cand of [moved, fitChassisRaw(moved, false)]) {
    if (newLayoutProblems(b, cand).length === 0) return { build: cand, ok: true, message: say };
  }
  // the moved parts run into something: nudge the neighbours out of their way
  const pushed = pushApart(b, moved, [...moves.keys()]);
  if (newLayoutProblems(b, pushed).length === 0) return { build: pushed, ok: true, message: say };
  return { build: b, ok: false, message: 'That would not fit as it is. Tidy the layout first, then try again.' };
}

/** the scope of a part type ('deck', 'channel', 'global'), undefined for an unknown type */
export const scopeOf = (type: string): string | undefined => getModuleDef(type)?.scope;
/** the faceplate parts of one deck */
export const deckPartsOf = (b: Build, deck: number): PlacedModule[] => b.modules.filter((m) => scopeOf(m.type) === 'deck' && (m.deck ?? 1) === deck && faceOf(m) === 'top');
