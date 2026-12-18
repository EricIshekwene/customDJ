/** What happens when a search result or a menu row is chosen: jump to an editor, or run an action and say so. */
import { addCostNote, useBuilder } from '../../core/store';
import { partName } from '../../core/place';
import { getModuleDef } from '../../core/registry';
import { usePlay } from '../../play/store';
import { savePicture } from '../savePicture';
import { autoArrangeWithToast, fitBodyWithToast, showUndoToast } from '../Toast';
import { toggleDark } from '../theme/theme';
import * as uiStateModule from '../uiState';
import { copyBuildCode, useUi } from '../uiState';
import { isUntouched, noteGearLoaded } from '../steps/Base';
import { useTools } from './state';
import type { SearchResult } from './search';
import { normalize } from './search';

export interface JumpTarget { chapter?: string; moduleId?: string; param?: string }

type GoTo = (target: JumpTarget) => unknown;
function goToFn(): GoTo | null {
  const a = (uiStateModule as unknown as { goTo?: unknown }).goTo;
  if (typeof a === 'function') return a as GoTo;
  const b = (useUi.getState() as unknown as { goTo?: unknown }).goTo;
  return typeof b === 'function' ? (b as GoTo) : null;
}

/**
 * Marks the control a search result pointed at: scrolls it into view (only when it is not already in full view) and
 * gives it a short ring. A part's own option is looked for in its editor first, so "jog colour" never rings the same
 * option in a chapter card. Waits for the editor's section to open (the tab holding the option is chosen from `want`).
 */
function markControl(param: string, inPart: boolean, tries = 10): void {
  if (typeof document === 'undefined') return;
  const sel = `[data-param~="${CSS.escape(param)}"]`;
  const el = (inPart ? document.querySelector<HTMLElement>(`.inspector ${sel}`) : null) ?? document.querySelector<HTMLElement>(sel);
  if (!el) { if (tries > 0) window.setTimeout(() => markControl(param, inPart, tries - 1), 150); return; }
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  bringIntoView(el, reduce ? 'auto' : 'smooth');
  // the chapter may still be settling (its own scroll to the part card): look again once, and land on the control
  window.setTimeout(() => { if (el.isConnected) bringIntoView(el, 'auto'); }, 750);
  el.setAttribute('data-found', 'true');
  window.setTimeout(() => el.removeAttribute('data-found'), 2400);
}

/** Scrolls the nearest scrolling box so the whole element shows (to its middle), unless it already shows whole. */
function bringIntoView(el: HTMLElement, behavior: ScrollBehavior): void {
  let box: HTMLElement | null = el.parentElement;
  while (box && !/(auto|scroll)/.test(window.getComputedStyle(box).overflowY)) box = box.parentElement;
  const r = el.getBoundingClientRect();
  const b = box ? box.getBoundingClientRect() : { top: 0, bottom: window.innerHeight };
  if (r.top >= b.top && r.bottom <= Math.min(b.bottom, window.innerHeight)) return;
  el.scrollIntoView({ block: r.height > b.bottom - b.top - 40 ? 'start' : 'center', behavior });
}

/** Opens the panel at a part, a chapter or one control, with the camera on it. */
export function jump(target: JumpTarget): void {
  const s = useBuilder.getState();
  if (target.param) useTools.getState().setWant(target.moduleId, target.param);
  let went = false;
  const go = goToFn();
  if (go) { try { go(target); went = true; } catch { went = false; } }
  if (!went) {
    // without goTo: select the part through the store, which opens its editor
    useUi.getState().closeSheets();
    if (target.moduleId) {
      if (s.step !== 'layout') s.setStep('layout');
      s.select(target.moduleId);
      s.focusModule(target.moduleId);
    } else if (target.chapter) {
      const step = target.chapter === 'engraving' ? 'engrave' : target.chapter === 'finish' ? 'look' : 'layout';
      try { s.setStep(step as never); } catch { /* the step was renamed: goTo will take over */ }
    }
  }
  // the control itself: once the editor has opened the section that holds it (goTo may already ring it)
  // (after goTo's own scroll and the editor's switch to the section that holds it, so the last word is the control's)
  if (target.param) window.setTimeout(() => markControl(target.param!, Boolean(target.moduleId)), went ? 900 : 260);
}

export interface UiAction { id: string; title: string; subtitle: string; words: string; keys?: string; run(): void }

/** Actions only the UI can run. Each says what it did in a toast (or the thing it opens is the answer). */
export function uiActions(): UiAction[] {
  const s = () => useBuilder.getState();
  const say = (text: string) => useUi.getState().showToast(text);
  const view = (v: 'orbit' | 'top' | 'front' | 'back', name: string) => () => { if (s().view === v) s().frame(); else s().setView(v); say(`${name} view`); };
  return [
    { id: 'dark', title: 'Dark mode', subtitle: 'The app in dark colours. The unit looks the same. Switches back the same way.', words: 'dark mode light mode night theme', keys: 'D', run: () => say(toggleDark() ? 'Dark mode on' : 'Dark mode off') },
    { id: 'arrange', title: 'Auto arrange', subtitle: 'Tidy every part into a clean layout', words: 'auto arrange tidy layout sort align', run: () => { autoArrangeWithToast(); } },
    { id: 'fit', title: 'Fit body to parts', subtitle: 'Make the body as small as the layout allows', words: 'fit body shrink size parts smaller', run: () => { fitBodyWithToast(); } },
    { id: 'add', title: 'Add a part', subtitle: 'Open the list of parts', words: 'add part component new catalog fader knob', run: () => useUi.getState().openCatalog() },
    { id: 'undo', title: 'Undo', subtitle: 'Take back the last change', words: 'undo back revert', keys: '⌘Z', run: () => { const can = s().past.length > 0; s().undo(); say(can ? 'Undone' : 'Nothing to undo'); } },
    { id: 'redo', title: 'Redo', subtitle: 'Bring back what you undid', words: 'redo again', keys: '⇧⌘Z', run: () => { const can = s().future.length > 0; s().redo(); say(can ? 'Redone' : 'Nothing to redo'); } },
    { id: 'view-reset', title: 'Reset view', subtitle: 'Show the whole unit', words: 'reset view fit zoom whole camera', run: () => { s().frame(); say('View reset'); } },
    { id: 'view-top', title: 'Top view', subtitle: 'Look straight down', words: 'top view above camera', run: view('top', 'Top') },
    { id: 'view-front', title: 'Front view', subtitle: 'Look at the front wall', words: 'front view camera', run: view('front', 'Front') },
    { id: 'view-back', title: 'Back view', subtitle: 'Look at the sockets on the back', words: 'back rear view sockets camera', run: view('back', 'Back') },
    { id: 'copy', title: 'Copy build code', subtitle: 'Put this build on the clipboard as text', words: 'copy build code share save export', run: () => { void copyBuildCode(); } },
    // UI16 (SF-5): open a saved design from search, the same sheet as Start and Review
    // UI16 (UC1 search half): PARTS16's "Use a part from another unit" (ui/PartPicker `partPickerAction`, id 'use-part'),
    // loaded on use so search does not pull the picker in, and no import cycle with PartPicker (which uses `jump`)
    { id: 'use-part', title: 'Use a part from another unit', subtitle: 'Swap the selected part for the same part from a real unit, such as the tempo fader of the DDJ-FLX4 style', words: 'use part from another unit swap replace jog tempo fader pads crossfader real gear style of take borrow copy', run: () => { void import('../PartPicker').then((m) => m.partPickerAction().run()); } },
    { id: 'load', title: 'Load a build code', subtitle: 'Open a design you saved as a code', words: 'load open paste build code saved design import restore', run: () => useUi.getState().setLoadOpen(true) },
  ];
}

export function searchActions(query: string): SearchResult[] {
  const q = normalize(query);
  if (!q) return [];
  const tokens = q.split(' ');
  return uiActions()
    .filter((a) => tokens.every((t) => normalize(`${a.title} ${a.words}`).includes(t)))
    .map((a) => ({ kind: 'action' as const, id: `ui:${a.id}`, title: a.title, subtitle: a.subtitle, run: a.run }));
}

/** Adds a catalog part from a search result, with the usual toast and Undo. */
function addFromSearch(type: string): void {
  const def = getModuleDef(type);
  const s = useBuilder.getState();
  const before = s.build;
  const id = def ? s.addModule(type, {}) : null;
  if (!def || !id) {
    useUi.getState().showToast(useBuilder.getState().lastLayout?.message || `${def ? partName(def.name, true) : 'That part'} could not be added here.`);
    return;
  }
  showUndoToast(`Added ${partName(def.name)}${addCostNote(before, useBuilder.getState().build, { size: true })}`);
  jump({ moduleId: id });
}

/**
 * UI16 (UC7): search asks before a real unit replaces a build with the person's own changes, as the Start list does.
 * An untouched starting point (or an untouched real unit) is replaced at once: nothing is lost.
 */
function loadGear(id: string, title: string): void {
  const build = useBuilder.getState().build;
  if (isUntouched(build)) { void loadGearNow(id, title); return; }
  useUi.getState().setAsk({
    title: 'Replace your current build?',
    text: `Starting from the ${title} style clears “${build.name}”, the build you have now. You can undo it afterwards.`,
    yes: 'Replace',
    run: () => { void loadGearNow(id, title); },
  });
}

async function loadGearNow(id: string, title: string): Promise<void> {
  try {
    const lib = await import('../../core/library');
    const build = await lib.buildFromLibrary(id);
    useBuilder.getState().startFrom(build);
    // an untouched real unit asks nothing before the next replace (UC7: the Start list asked for one that came from search)
    noteGearLoaded();
    showUndoToast(`Started from a layout in the style of ${title}`, true);
  } catch {
    useUi.getState().showToast('That layout could not be loaded. Nothing was changed.');
  }
}

/** Core's actions arrive as data. The store ones get the usual toast with Undo; the rest are the UI's own. */
function runCoreAction(run: { action: string; type?: string; gearId?: string }, r: SearchResult): void {
  const s = useBuilder.getState();
  const say = (text: string) => useUi.getState().showToast(text);
  const mine = (id: string) => uiActions().find((a) => a.id === id)?.run();
  switch (run.action) {
    case 'autoArrange': autoArrangeWithToast(); return;
    case 'fitBody': fitBodyWithToast(); return;
    case 'undo': mine('undo'); return;
    case 'redo': mine('redo'); return;
    case 'darkMode': mine('dark'); return;
    case 'play': usePlay.getState().setEnabled(true); say('Play mode on. Press the controls on the model.'); return;
    case 'savePicture': savePicture(); say('Saving a picture of your build'); return;
    case 'startOver': try { s.setStep('base'); } catch { /* step renamed */ } say('Pick a new starting point. Your build stays until you choose one.'); return;
    case 'addEngraving': {
      const before = s.build;
      const id = s.addEngraving();
      if (useBuilder.getState().build === before) { say('An engraving does not fit on this build.'); return; }
      useBuilder.getState().selectEngraving(id);
      jump({ chapter: 'engraving', moduleId: id });
      showUndoToast('Engraving added. Type your text in the panel.');
      return;
    }
    case 'addPart': if (run.type) addFromSearch(run.type); return;
    case 'loadGear': if (run.gearId) loadGear(run.gearId, r.title.replace(/^In the style of\s+/i, '')); return;
    default: say(`${r.title} is not available here yet.`);
  }
}

/** Enter on a result. */
export function runResult(r: SearchResult, type: string | undefined): void {
  if (r.kind === 'part' || (r.kind === 'setting' && !r.run)) { jump({ chapter: r.chapter, moduleId: r.moduleId, param: r.param }); return; }
  if (r.run && typeof r.run === 'object') { runCoreAction(r.run, r); return; }
  const before = useBuilder.getState().build;
  const toastBefore = useUi.getState().toast;
  if (typeof r.run === 'function') {
    try { r.run(); } catch { useUi.getState().showToast('That did not work. Nothing was changed.'); return; }
    // an action always answers: its own toast, or ours
    if (useUi.getState().toast === toastBefore && r.kind === 'action') {
      if (useBuilder.getState().build !== before) showUndoToast(`Done: ${r.title.charAt(0).toLowerCase()}${r.title.slice(1)}`);
      else if (!useUi.getState().catalogOpen && !useUi.getState().issuesOpen) useUi.getState().showToast(r.title);
    }
    return;
  }
  if (r.kind === 'action') {
    const key = normalize(`${r.id} ${r.title}`);
    const mine = uiActions().find((a) => normalize(a.title) === normalize(r.title) || key.split(' ').includes(a.id));
    if (mine) mine.run(); else useUi.getState().showToast(`${r.title} is not available here yet.`);
    return;
  }
  if (r.kind === 'catalog') { if (type) addFromSearch(type); else useUi.getState().openCatalog(); return; }
  if (r.kind === 'gear') loadGear(r.id.replace(/^(gear|library)[:.]/, ''), r.title.replace(/^In the style of\s+/i, ''));
}
