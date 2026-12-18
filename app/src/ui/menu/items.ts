/**
 * The rows of the right-click menu. The list belongs to core (`core/menu.ts`: `menuFor(build, target)`,
 * `runMenu(id, target)`); this file adapts to it, adds what only the UI knows (icons, shortcut hints, opening an
 * editor or a sheet) and carries a small local list for the time core's is not there.
 */
import { GRID } from '../../core/arrange';
import { partName } from '../../core/place';
import { getModuleDef } from '../../core/registry';
import { isFull, useBuilder } from '../../core/store';
import type { Build } from '../../core/types';
import { jump } from '../command/run';
import { openPartPicker } from '../PartPicker';
import { useTools } from '../command/state';
import type { MenuTarget } from '../command/state';
import { autoArrangeWithToast, duplicateWithToast, estimateMove, fitBodyWithToast, removeEngravingWithToast, removeWithToast, showUndoToast } from '../Toast';
import { useUi } from '../uiState';

export interface MenuItem { id: string; label: string; enabled: boolean; reason?: string; danger?: boolean; keys?: string; divider?: boolean; /** a title line for the rows under it (a second level, shown in place) */ heading?: boolean }

interface CoreItem { id: string; label: string; enabled?: boolean; reason?: string; danger?: boolean; divider?: boolean; children?: CoreItem[] }
interface CoreResult {
  done?: boolean; refused?: string; message?: string; moduleId?: string; engravingId?: string;
  goTo?: { chapter?: string; moduleId?: string; param?: string };
  request?: 'addPart' | 'moveEngraving' | 'resetView'; x?: number; y?: number; face?: 'top' | 'front' | 'rear'; id?: string;
}
interface CoreMenu {
  menuFor?: (build: Build, target: never) => CoreItem[];
  runMenu?: (id: string, target: never) => CoreResult | undefined;
}
const found = import.meta.glob('../../core/menu.ts', { eager: true }) as Record<string, CoreMenu>;
const core: CoreMenu | undefined = Object.values(found)[0];

const FULL = 'The build is full. Remove a part first.';

/** What an id means to the UI, whatever exact spelling core uses ("add-here", "addPartHere", "part.add"). */
export type Role = 'edit' | 'duplicate' | 'delete' | 'arrange' | 'fit' | 'add' | 'engrave' | 'view' | 'rotate' | 'nudge' | 'face' | 'move' | 'other';
export function roleOf(id: string): Role {
  const k = id.toLowerCase();
  if (/delete|remove/.test(k)) return 'delete';
  if (/duplicate|copy/.test(k)) return 'duplicate';
  if (/arrange|tidy/.test(k)) return 'arrange';
  if (/engrave/.test(k)) return 'engrave';
  if (/\bfit|fitbody|fit-body|shrink/.test(k)) return 'fit';
  if (/add/.test(k)) return 'add';
  if (/view|camera/.test(k)) return 'view';
  if (/rotate/.test(k)) return 'rotate';
  if (/nudge|grid|snap/.test(k)) return 'nudge';
  if (/face|wall|front|rear|top/.test(k)) return 'face';
  if (/edit|open/.test(k)) return 'edit';
  if (/move/.test(k)) return 'move';
  return 'other';
}
const KEYS: Partial<Record<Role, string>> = { delete: '⌫', rotate: 'R', edit: '↵' };

function localMenu(build: Build, t: MenuTarget): MenuItem[] {
  if (t.kind === 'part') {
    const m = build.modules.find((x) => x.id === t.id);
    const def = m ? getModuleDef(m.type) : undefined;
    if (!m || !def) return [];
    const faces = (def as { faces?: string[] }).faces ?? ['top'];
    const face = (m as { face?: string }).face ?? 'top';
    const items: MenuItem[] = [
      { id: 'edit', label: 'Edit', enabled: true },
      { id: 'duplicate', label: 'Duplicate', enabled: !isFull(build), reason: isFull(build) ? FULL : undefined },
      { id: 'rotate', label: 'Rotate', enabled: face === 'top', reason: face === 'top' ? undefined : 'Parts on a wall stay upright.' },
    ];
    if (face === 'top') items.push({ id: 'face-front', label: 'Move to the front wall', enabled: faces.includes('front'), reason: faces.includes('front') ? undefined : 'This part only fits on the top.' });
    else items.push({ id: 'face-top', label: 'Move back to the top', enabled: faces.includes('top'), reason: faces.includes('top') ? undefined : 'This part only fits on a wall.' });
    items.push({ id: 'nudge', label: 'Nudge to grid', enabled: face === 'top' });
    items.push({ id: 'delete', label: 'Delete', enabled: true, danger: true });
    return items;
  }
  if (t.kind === 'engraving') {
    return [
      { id: 'edit', label: 'Edit', enabled: true },
      { id: 'move', label: 'Move', enabled: true },
      { id: 'delete', label: 'Delete', enabled: true, danger: true },
    ];
  }
  return [
    { id: 'edit-body', label: 'Edit body', enabled: true },
    { id: 'add-here', label: 'Add a part here', enabled: !isFull(build), reason: isFull(build) ? FULL : undefined },
    { id: 'arrange', label: 'Auto arrange', enabled: build.modules.length > 1, reason: build.modules.length > 1 ? undefined : 'Add two parts or more first.' },
    { id: 'fit', label: 'Fit body to parts', enabled: build.modules.length > 0, reason: build.modules.length > 0 ? undefined : 'Add a part first.' },
    { id: 'engrave-here', label: 'Engrave here', enabled: true },
    { id: 'view-reset', label: 'Reset view', enabled: true },
  ];
}

/* ------------------------------------------------------------------ */
/* PARTS16 (UC9): rows that fit the thing clicked                        */
/* ------------------------------------------------------------------ */

/** the part's own rows: [label, the first of these option keys the part has] (the row opens the editor on it) */
const PART_ROWS: Record<string, Array<[string, string[]]>> = {
  jog: [['Wheel size', ['size']], ['Ring light', ['ring', 'ringMode']], ['Centre display', ['display']], ['Top surface', ['top']]],
  platter: [['Platter size', ['size']], ['Motor', ['drive']], ['Strobe', ['strobe']]],
  'channel-strip': [['EQ knobs', ['eq']], ['Fader length', ['travel']], ['Filter', ['filter']]],
  tempo: [['Fader length', ['travel']], ['Speed range key', ['rangeButton']]],
  crossfader: [['Fader length', ['travel']], ['Curve knob', ['curve']], ['Fader type', ['tech']]],
  'single-fader': [['Fader length', ['travel']], ['Cap', ['cap']]],
  'fader-bank': [['Fader length', ['travel']], ['How many faders', ['count']]],
  'single-knob': [['Knob size', ['size']], ['Light ring', ['ledRing']], ['Knob colour', ['knobColor']]],
  'knob-bank': [['Knob size', ['size']], ['Rows and columns', ['rows']]],
  'single-encoder': [['Knob size', ['size']], ['Light ring', ['ledRing']]],
  'encoder-bank': [['Knob size', ['size']], ['Rows and columns', ['rows']]],
  'main-display': [['Screen size', ['size']], ['Tilt toward you', ['tilt']], ['Touch screen', ['touch']]],
  'deck-display': [['Screen size', ['size']], ['Tilt toward you', ['tilt']]],
  'single-screen': [['Screen size', ['size']], ['Tilt toward you', ['tilt']]],
  pads: [['Pad grid', ['grid']], ['Pad size', ['padSize']], ['Pad colour', ['padColor']]],
  transport: [['Button style', ['style']], ['Arrangement', ['arrangement']]],
  'fx-unit': [['Style', ['variant']], ['Paddles', ['paddles']]],
};
/** round parts: a quarter turn means nothing to a DJ */
const ROUND = new Set(['jog', 'platter', 'single-knob', 'single-encoder']);
const MY = 'x:';
/** a row id of ours: `x:goto:<param>`, `x:swap`, `x:match-strips`, `x:body:<param>` */
export const SWAP_ROW = `${MY}swap`;

function tailoredPart(build: Build, id: string, list: MenuItem[]): MenuItem[] {
  const m = build.modules.find((x) => x.id === id);
  const def = m ? getModuleDef(m.type) : undefined;
  if (!m || !def) return list;
  let out = ROUND.has(m.type) ? list.filter((i) => roleOf(i.id) !== 'rotate') : [...list];
  const keys = new Set(def.params.map((p) => p.key));
  const own: MenuItem[] = [];
  for (const [label, cands] of PART_ROWS[m.type] ?? []) {
    const key = cands.find((k) => keys.has(k));
    if (key) own.push({ id: `${MY}goto:${key}`, label, enabled: true });
  }
  if (m.type === 'channel-strip') {
    const others = build.modules.filter((x) => x.type === 'channel-strip' && x.id !== id).length;
    own.push({ id: `${MY}match-strips`, label: 'Match all strips to this one', enabled: others > 0, reason: others > 0 ? undefined : 'This is the only channel strip.' });
  }
  own.push({ id: SWAP_ROW, label: `Use ${/^[aeiou]/i.test(def.name) ? 'an' : 'a'} ${partName(def.name)} from another unit…`, enabled: true });
  // Edit first, then the part's own rows, then the rest
  const at = Math.max(0, out.findIndex((i) => roleOf(i.id) === 'edit') + 1);
  out = [...out.slice(0, at), ...own, ...out.slice(at)];
  if (own.length && out[at + own.length]) out[at + own.length] = { ...out[at + own.length], divider: true };
  return out;
}

function tailoredBody(build: Build, target: MenuTarget, list: MenuItem[]): MenuItem[] {
  const s = target.surface;
  if (s !== undefined && s !== 'top' && !(typeof s === 'object')) return list;
  const rows: MenuItem[] = [
    { id: `${MY}body:tilt`, label: 'Tilt the body', enabled: true },
    { id: `${MY}body:feet`, label: 'Feet', enabled: true },
  ];
  const at = Math.max(0, list.findIndex((i) => roleOf(i.id) === 'edit') + 1);
  return [...list.slice(0, at), ...rows, ...list.slice(at)];
}

/** "Match all strips to this one": every other strip takes this strip's options, one Undo */
function matchStrips(id: string): void {
  const s = useBuilder.getState();
  const before = s.build;
  const m = before.modules.find((x) => x.id === id);
  const def = m ? getModuleDef(m.type) : undefined;
  if (!m || !def) return;
  const others = before.modules.filter((x) => x.type === m.type && x.id !== id).map((x) => x.id);
  s.batch(() => {
    for (const p of def.params) {
      const v = m.params[p.key] ?? p.default;
      if (others.some((o) => (useBuilder.getState().build.modules.find((x) => x.id === o)?.params[p.key] ?? p.default) !== v)) {
        useBuilder.getState().setParamMakingRoom(others, p.key, v, false);
      }
    }
  });
  const after = useBuilder.getState().build;
  if (after === before) { useUi.getState().showToast(useBuilder.getState().lastLayout?.message || 'Every strip already matches this one.'); return; }
  showUndoToast(`${others.length === 1 ? 'The other strip matches' : `All ${others.length + 1} strips match`} channel ${m.channel ?? 1}${estimateMove(before)}`);
}

/** runs one of our rows; false when the id is not ours */
function runMine(item: MenuItem, target: MenuTarget): boolean {
  if (!item.id.startsWith(MY)) return false;
  const rest = item.id.slice(MY.length);
  const id = target.id ?? '';
  if (rest === 'swap') { openPartPicker(id); return true; }
  if (rest === 'match-strips') { matchStrips(id); return true; }
  if (rest.startsWith('goto:')) { jump({ moduleId: id, param: rest.slice(5) }); return true; }
  if (rest.startsWith('body:')) { useBuilder.getState().select(null); jump({ chapter: 'body', param: rest.slice(5) }); return true; }
  return true;
}

/** The menu for a target: core's list when it has one, else the local one. Delete is always last. */
export function itemsFor(build: Build, target: MenuTarget): MenuItem[] {
  return tailor(build, target, baseItems(build, target));
}
function tailor(build: Build, target: MenuTarget, list: MenuItem[]): MenuItem[] {
  try {
    const out = target.kind === 'part' && target.id ? tailoredPart(build, target.id, list) : target.kind === 'body' ? tailoredBody(build, target, list) : list;
    const keep = out.map((i) => ({ ...i, keys: i.keys ?? (target.kind === 'part' ? KEYS[roleOf(i.id)] : undefined) }));
    return [...keep.filter((i) => !i.danger), ...keep.filter((i) => i.danger)];
  } catch { return list; }
}
function baseItems(build: Build, target: MenuTarget): MenuItem[] {
  let list: MenuItem[] | null = null;
  if (typeof core?.menuFor === 'function') {
    try {
      const raw = core.menuFor(build, target as never);
      const one = (r: CoreItem): MenuItem => ({ id: String(r.id), label: String(r.label), enabled: r.enabled !== false, reason: r.reason, danger: r.danger, divider: r.divider });
      // a second level ("Move to" every surface) is shown in place: its label as a small title, its rows under it
      if (Array.isArray(raw) && raw.length) list = raw.flatMap((r) => (r.children?.length ? [{ ...one(r), heading: true, divider: true }, ...r.children.map(one)] : [one(r)]));
    } catch { list = null; }
  }
  if (!list) list = localMenu(build, target);
  const withKeys = list.map((i) => ({ ...i, danger: i.danger || roleOf(i.id) === 'delete', keys: target.kind === 'part' ? KEYS[roleOf(i.id)] : roleOf(i.id) === 'delete' ? undefined : undefined }));
  return [...withKeys.filter((i) => !i.danger), ...withKeys.filter((i) => i.danger)];
}

/** A short name for the menu's title line. */
export function titleFor(build: Build, t: MenuTarget): string {
  if (t.kind === 'part') {
    const m = build.modules.find((x) => x.id === t.id);
    const def = m ? getModuleDef(m.type) : undefined;
    if (!m || !def) return 'Part';
    const at = def.scope === 'deck' && m.deck ? ` · deck ${m.deck}` : def.scope === 'channel' && m.channel ? ` · channel ${m.channel}` : '';
    return `${partName(def.name, true)}${at}`;
  }
  if (t.kind === 'engraving') {
    const e = build.engravings.find((x) => x.id === t.id);
    return e?.text ? `Engraving “${e.text.length > 18 ? `${e.text.slice(0, 17)}…` : e.text}”` : 'Engraving';
  }
  const s = t.surface;
  const side = s === 'front' ? 'Front wall' : s === 'rear' ? 'Back wall' : s === 'left' ? 'Left side' : s === 'right' ? 'Right side' : 'Body';
  return side;
}

const faceOfSurface = (s: unknown): 'top' | 'front' | 'rear' | undefined => (s === 'front' || s === 'rear' || s === 'top' ? s : undefined);

function startEngraving(target: MenuTarget): void {
  const s = useBuilder.getState();
  const before = s.build;
  const patch: Record<string, unknown> = {};
  if (target.kind === 'part' && target.id) patch.surface = { part: target.id };
  else {
    if (target.surface !== undefined) patch.surface = target.surface;
    if (typeof target.x === 'number' && typeof target.y === 'number') { patch.x = target.x; patch.y = target.y; }
  }
  const id = s.addEngraving(patch as never);
  if (useBuilder.getState().build === before) { useUi.getState().showToast('An engraving does not fit there.'); return; }
  useBuilder.getState().selectEngraving(id);
  jump({ chapter: 'engraving' });
  showUndoToast('Engraving added. Type your text in the panel.');
}

/** Runs a row. Every run answers with a toast, an open editor or an open sheet. */
export function runItem(item: MenuItem, target: MenuTarget): void {
  if (runMine(item, target)) return;
  const s = useBuilder.getState();
  const role = roleOf(item.id);
  const before = s.build;
  const toastBefore = useUi.getState().toast;
  // rows the UI owns, whoever made the list
  if (role === 'edit') {
    if (target.kind === 'part' && target.id) jump({ moduleId: target.id });
    else if (target.kind === 'engraving' && target.id) { s.selectEngraving(target.id); jump({ chapter: 'engraving' }); }
    else jump({ chapter: 'body' });
    return;
  }
  // round 13: one toast for every Duplicate, in the store's words when the copy joined another deck or channel
  if (role === 'duplicate' && target.kind === 'part' && target.id) {
    const copy = duplicateWithToast(target.id);
    if (copy) jump({ moduleId: copy });
    return;
  }
  if (role === 'delete') {
    if (target.kind === 'engraving' && target.id) removeEngravingWithToast(target.id);
    else if (target.id) removeWithToast(target.id);
    return;
  }
  if (role === 'add') {
    const face = faceOfSurface(target.surface);
    useTools.getState().setSpot(typeof target.x === 'number' && typeof target.y === 'number' ? { x: target.x, y: target.y, face } : null);
    useUi.getState().openCatalog();
    return;
  }
  if (role === 'view') { s.frame(); useUi.getState().showToast('View reset'); return; }
  if (role === 'arrange') { autoArrangeWithToast(); return; }
  if (role === 'fit') { fitBodyWithToast(); return; }
  if (role === 'move' && target.kind === 'engraving' && target.id) {
    s.selectEngraving(target.id);
    jump({ chapter: 'engraving' });
    useUi.getState().showToast('Drag the text on the model, or pick a place in the panel.');
    return;
  }
  if (typeof core?.runMenu === 'function') {
    let res: CoreResult | undefined;
    try { res = core.runMenu(item.id, target as never) ?? undefined; } catch { useUi.getState().showToast('That did not work. Nothing was changed.'); return; }
    const now = useBuilder.getState();
    const say = (text: string) => useUi.getState().showToast(text);
    if (res && res.done === false) {
      if (res.request === 'addPart') {
        useTools.getState().setSpot(typeof res.x === 'number' && typeof res.y === 'number' ? { x: res.x, y: res.y, face: res.face } : null);
        useUi.getState().openCatalog();
      } else if (res.request === 'moveEngraving' && res.id) {
        now.selectEngraving(res.id);
        jump({ chapter: 'engraving', moduleId: res.id });
        say('Drag the text on the model, or pick a place in the panel.');
      } else if (res.request === 'resetView') { now.frame(); say('View reset'); }
      else say(res.refused || 'That is not possible here.');
      return;
    }
    const freshId = res?.engravingId ?? now.build.engravings.find((e) => !before.engravings.some((b) => b.id === e.id))?.id;
    if (freshId && now.build.engravings.length > before.engravings.length) now.selectEngraving(freshId);
    if (res?.goTo) jump(res.goTo);
    else if (freshId && now.build.engravings.length > before.engravings.length) jump({ chapter: 'engraving', moduleId: freshId });
    if (useUi.getState().toast === toastBefore) {
      const done = role === 'engrave' ? 'Engraving added. Type your text in the panel.'
        : role === 'rotate' ? 'Rotated' : role === 'nudge' ? 'Nudged to the grid'
        : res?.message || `Done: ${item.label.charAt(0).toLowerCase()}${item.label.slice(1)}`;
      if (now.build !== before) showUndoToast(`${res?.message && role !== 'engrave' ? res.message : done}${estimateMove(before)}`);
      else if (!res?.goTo) say(role === 'nudge' ? 'Already on the grid.' : res?.message || 'Nothing to change.');
    }
    return;
  }
  // local list, no core menu yet
  const id = target.id ?? '';
  if (role === 'engrave') { startEngraving(target); return; }
  if (role === 'rotate') { s.rotateModule(id); showUndoToast('Rotated'); return; }
  if (role === 'nudge') {
    const m = s.build.modules.find((x) => x.id === id);
    if (!m) return;
    const step = GRID * 5;
    s.moveModule(id, Math.round(m.x / step) * step, Math.round(m.y / step) * step);
    if (useBuilder.getState().build !== before) showUndoToast('Nudged to the grid'); else useUi.getState().showToast('Already on the grid.');
    return;
  }
  if (role === 'face') {
    const to = /top/.test(item.id) ? 'top' : /rear|back/.test(item.id) ? 'rear' : 'front';
    const ok = s.setModuleFace(id, to);
    if (ok) showUndoToast(to === 'top' ? 'Moved back to the top' : `Moved to the ${to === 'rear' ? 'back' : 'front'} wall`);
    else useUi.getState().showToast(useBuilder.getState().lastLayout?.message || 'There is no room for it there.');
  }
}
