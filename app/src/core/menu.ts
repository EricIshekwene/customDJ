/**
 * Round 8: the right-click (long-press, Shift+F10, "more" button) menu (owner: "if i right click on something it should
 * show me options depending on the thing to auto arrange delete or edit or things like that").
 *
 *   const items = menuFor(build, target);        // pure: what to show, in order, with enabled flags and plain reasons
 *   const result = runMenu(item.id, target);     // calls the store; hands back what only the UI can do
 *
 * Targets (the same fields as THREE's `useStagePointer.context`):
 *   { kind: 'part', id }                              a part on the board
 *   { kind: 'body', surface?, x?, y? }                the body or the empty faceplate, with the point that was hit
 *   { kind: 'engraving', id }                         an engraving
 *
 * `runMenu` returns `{ done: true, goTo?, message? }` when the store did it (`goTo` = where the panel should jump,
 * the argument of ui/guide/goTo), or `{ done: false, request }` when the UI must act: open the catalog sheet at
 * (x, y), start moving an engraving, reset the camera. A disabled item is never run (`{ done: false, refused }`).
 */
import { GRID, snap } from './arrange';
import { FULL_MESSAGE, MAX_MODULES, faceAllowed, faceOf, partSurface, surfaceFromId, surfaceId, surfaceInfo, surfaceOf, surfacesOf } from './defaults';
import { partName } from './place';
import { getModuleDef } from './registry';
import { NO_SURFACE_MESSAGE, useBuilder } from './store';
import type { Build, EngravingSurface, ModuleFace } from './types';

export type MenuTarget =
  | { kind: 'part'; id: string }
  | { kind: 'body'; surface?: EngravingSurface | string; x?: number; y?: number }
  | { kind: 'engraving'; id: string };

export interface MenuItem {
  /** stable id, pass it to runMenu */
  id: string;
  label: string;
  enabled: boolean;
  /** plain words for why it is greyed out (only when `enabled` is false) */
  reason?: string;
  /** a destructive item (Delete): draw it in the warning colour, last, after a divider */
  danger?: boolean;
  /** true = draw a divider line above this item */
  divider?: boolean;
  /** a second level ("Move to" every surface). Run a child by its own id. */
  children?: MenuItem[];
}

/** the short reason shown on Add and Duplicate when the build is full */
export const FULL_REASON = `A build can hold ${MAX_MODULES} parts`;
export const TOO_SMALL_REASON = NO_SURFACE_MESSAGE;

const item = (id: string, label: string, enabled = true, reason?: string, extra: Partial<MenuItem> = {}): MenuItem =>
  ({ id, label, enabled, ...(enabled || !reason ? {} : { reason }), ...extra });

const WALL_WORD: Record<ModuleFace, string> = { top: 'top', front: 'front wall', rear: 'back wall' };

/** the surface a body target points at ('top' when it names none) */
const targetSurface = (t: { surface?: EngravingSurface | string }): EngravingSurface =>
  (typeof t.surface === 'string' ? surfaceFromId(t.surface) : surfaceOf({ surface: t.surface }));

/**
 * The menu for one target, in display order. Items that can never apply to this target are left out (a part that may
 * not sit on a wall has no "Move to front wall"); items that apply but cannot run right now are disabled with a reason.
 * An unknown target (a part or engraving that is gone) gives an empty list.
 */
export function menuFor(build: Build, target: MenuTarget): MenuItem[] {
  const full = build.modules.length >= MAX_MODULES;
  if (target.kind === 'part') {
    const m = build.modules.find((x) => x.id === target.id);
    if (!m) return [];
    const def = getModuleDef(m.type);
    const face = faceOf(m);
    const out: MenuItem[] = [item('edit', 'Edit'), item('duplicate', 'Duplicate', !full, FULL_REASON)];
    if (face === 'top') {
      if (faceAllowed(def, 'front')) out.push(item('move-front', 'Move to front wall'));
      if (faceAllowed(def, 'rear')) out.push(item('move-rear', 'Move to back wall'));
    } else if (faceAllowed(def, 'top')) out.push(item('move-top', 'Move back to top'));
    const big = partSurface(build, m);
    out.push(item('engrave', 'Engrave this', big !== null, face !== 'top' ? 'Parts on a wall cannot be engraved' : TOO_SMALL_REASON));
    if (face === 'top') {
      out.push(item('rotate', 'Rotate a quarter turn'));
      const onGrid = snap(m.x) === m.x && snap(m.y) === m.y;
      out.push(item('nudge', 'Nudge to grid', !onGrid, `Already on the ${GRID} mm grid`));
    }
    out.push(item('delete', 'Delete', true, undefined, { danger: true, divider: true }));
    return out;
  }
  if (target.kind === 'engraving') {
    const e = build.engravings.find((x) => x.id === target.id);
    if (!e) return [];
    const here = surfaceId(surfaceOf(e));
    const places = surfacesOf(build).map((s) => item(`surface:${s.id}`, s.label, s.id !== here, 'It is already here'));
    return [
      item('edit', 'Edit'),
      item('move', 'Move'),
      item('move-to', 'Move to another surface', true, undefined, { children: places }),
      item('delete', 'Delete', true, undefined, { danger: true, divider: true }),
    ];
  }
  // the body or the empty faceplate
  const surface = targetSurface(target);
  const info = surfaceInfo(build, surface);
  const none = build.modules.length === 0;
  const onTop = surface === 'top';
  return [
    item('edit-body', 'Edit body'),
    item('add-part', 'Add a part here', !full && (onTop || surface === 'front' || surface === 'rear'), full ? FULL_REASON : 'Parts go on the top, the front or the back'),
    item('auto-arrange', 'Auto arrange', !none, 'Add a part first'),
    item('fit-body', 'Fit body to parts', !none, 'Add a part first'),
    item('engrave-here', 'Engrave here', info !== null, TOO_SMALL_REASON),
    item('reset-view', 'Reset view', true, undefined, { divider: true }),
  ];
}

/** where the panel should jump after an item ran: the argument of ui/guide/goTo */
export interface MenuGoTo { chapter?: 'body' | 'finish' | 'engraving' | 'parts'; moduleId?: string; param?: string }
export type MenuRequest =
  | { request: 'addPart'; x?: number; y?: number; face: ModuleFace }
  | { request: 'moveEngraving'; id: string }
  | { request: 'resetView' };
export type MenuResult =
  | { done: true; goTo?: MenuGoTo; message?: string; moduleId?: string; engravingId?: string }
  | ({ done: false } & MenuRequest)
  | { done: false; refused: string };

const flat = (items: MenuItem[]): MenuItem[] => items.flatMap((i) => [i, ...(i.children ? flat(i.children) : [])]);

/** Run a menu item on its target through the store (one undo step each). See the file header for what comes back. */
export function runMenu(id: string, target: MenuTarget): MenuResult {
  const s = useBuilder.getState();
  const found = flat(menuFor(s.build, target)).find((i) => i.id === id);
  if (!found) return { done: false, refused: 'That is no longer there' };
  if (!found.enabled) return { done: false, refused: found.reason ?? 'Not available' };
  const said = (): string | undefined => useBuilder.getState().lastLayout?.message || undefined;

  if (target.kind === 'part') {
    const pid = target.id;
    switch (id) {
      case 'edit': s.focusModule(pid); return { done: true, goTo: { moduleId: pid }, moduleId: pid };
      case 'duplicate': {
        const copy = s.duplicateModule(pid);
        return copy ? { done: true, goTo: { moduleId: copy }, moduleId: copy, message: said() } : { done: false, refused: said() ?? FULL_MESSAGE };
      }
      case 'move-front': case 'move-rear': case 'move-top': {
        const face: ModuleFace = id === 'move-front' ? 'front' : id === 'move-rear' ? 'rear' : 'top';
        if (!s.setModuleFace(pid, face)) return { done: false, refused: said() ?? `No room on the ${WALL_WORD[face]}` };
        const m = useBuilder.getState().build.modules.find((x) => x.id === pid);
        return { done: true, moduleId: pid, message: `Moved ${partName(getModuleDef(m?.type ?? '')?.name ?? 'part')} to the ${WALL_WORD[face]}` };
      }
      case 'engrave': {
        const eid = s.addEngraving({ surface: { part: pid } });
        return { done: true, engravingId: eid, goTo: { chapter: 'engraving', moduleId: eid } };
      }
      case 'rotate': s.rotateModule(pid); return { done: true, moduleId: pid };
      case 'nudge': {
        const m = s.build.modules.find((x) => x.id === pid);
        if (m) s.moveModule(pid, snap(m.x), snap(m.y));
        return { done: true, moduleId: pid };
      }
      case 'delete': s.removeModule(pid); return { done: true, message: said() };
      default: return { done: false, refused: 'Not available' };
    }
  }
  if (target.kind === 'engraving') {
    const eid = target.id;
    if (id === 'edit') { s.selectEngraving(eid); return { done: true, engravingId: eid, goTo: { chapter: 'engraving', moduleId: eid } }; }
    if (id === 'move' || id === 'move-to') return { done: false, request: 'moveEngraving', id: eid };
    if (id === 'delete') { s.removeEngraving(eid); return { done: true }; }
    if (id.startsWith('surface:')) {
      return s.moveEngravingToSurface(eid, surfaceFromId(id.slice(8)))
        ? { done: true, engravingId: eid, goTo: { chapter: 'engraving', moduleId: eid } }
        : { done: false, refused: said() ?? TOO_SMALL_REASON };
    }
    return { done: false, refused: 'Not available' };
  }
  const surface = targetSurface(target);
  switch (id) {
    case 'edit-body': s.select(null); return { done: true, goTo: { chapter: 'body' } };
    case 'add-part': return { done: false, request: 'addPart', x: target.x, y: target.y, face: surface === 'front' || surface === 'rear' ? surface : 'top' };
    case 'auto-arrange': { const r = s.autoArrange(); return r.refused ? { done: false, refused: r.message } : { done: true, message: r.message || 'Already tidy' }; }
    case 'fit-body': { const r = s.fitChassis(); return r.refused ? { done: false, refused: r.message } : { done: true, message: r.message || 'The body already fits' }; }
    case 'engrave-here': {
      const at = typeof target.x === 'number' && typeof target.y === 'number' ? { x: target.x, y: target.y } : {};
      const eid = s.addEngraving({ ...(surface === 'top' ? {} : { surface }), ...at });
      return { done: true, engravingId: eid, goTo: { chapter: 'engraving', moduleId: eid } };
    }
    case 'reset-view': s.frame(); return { done: false, request: 'resetView' };
    default: return { done: false, refused: 'Not available' };
  }
}
