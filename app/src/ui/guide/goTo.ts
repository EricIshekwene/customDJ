/**
 * Jump straight to a place in the Build step: the search palette and the right-click menu call this.
 *
 *   goTo({ chapter: 'body', param: 'tilt' })          Build, Body chapter, the Tilt control scrolled into view and flashed
 *   goTo({ moduleId })                                 the chapter that covers that part, the part selected, camera on it
 *   goTo({ chapter: 'engraving', moduleId: engravingId })   that engraving's card, open
 *   goTo({ chapter: 'finish', param: 'accent' })       Finish, lighting colour
 *
 * Chapter ids: 'body', 'finish', 'engraving', 'all' (the parts list) and the part chapters of the build's flow
 * (guide/flows.ts: 'decks', 'jogs', 'pads', 'mixer' ...). Old step names are understood: 'look' = finish,
 * 'engrave' = engraving, 'layout' or 'parts' = the part chapters. Controls carry `data-param="<key>"`; a `param`
 * may be written with its owner ("chassis.tilt", "look.accent"): only the last word is used.
 */
import { getModuleDef } from '../../core/registry';
import { resolveBuild } from '../../core/resolve';
import { useBuilder } from '../../core/store';
import { ALL_PARTS, BODY, BODY_PARAMS, ENGRAVING, FINISH, FINISH_PARAMS, flowFor } from './flows';
import { useUi } from '../uiState';
import { useGuide } from './state';
import { chaptersOf, stepOfChapter } from './useChapters';

export interface GoTo { chapter?: string; moduleId?: string; param?: string }

const ALIAS: Record<string, string> = {
  look: FINISH, style: FINISH, colour: FINISH, color: FINISH, finish: FINISH,
  engrave: ENGRAVING, engravings: ENGRAVING, engraving: ENGRAVING,
  body: BODY, chassis: BODY, shape: BODY,
  all: ALL_PARTS, 'all-parts': ALL_PARTS, list: ALL_PARTS,
};

/** where a setting lives when it has no control of its own on screen right now */
const FALLBACK: Record<string, string[]> = { bevel: ['corner'], trayColor: ['color'], scale: ['pattern'], colorA: ['pattern'], colorB: ['pattern'], cheekColor: ['sideCheeks'], legendColor: ['legends'], rearRiseDepth: ['rearRise'] };
/** steps outside Build that a search result may name */
const OTHER_STEPS: Record<string, 'base' | 'system' | 'review'> = { start: 'base', base: 'base', connect: 'system', system: 'system', review: 'review' };

let flashTimer = 0;
let seekTimer = 0;

/** Finds the control for a setting inside the options panel. */
function findControl(param: string, moduleId?: string): HTMLElement | null {
  const root = document.querySelector<HTMLElement>('.panel-body');
  if (!root) return null;
  const esc = (s: string): string => s.replace(/["\\]/g, '\\$&');
  // a control may answer to several names (data-param="feet rearLegs"); the first one on screen wins
  const all = [...root.querySelectorAll<HTMLElement>(`[data-param~="${esc(param)}"]`), ...(FALLBACK[param] ?? []).flatMap((k) => [...root.querySelectorAll<HTMLElement>(`[data-param~="${esc(k)}"]`)])];
  const direct = all[0];
  // a hidden anchor marks the control that follows it
  if (direct) return direct.classList.contains('param-anchor') ? (direct.nextElementSibling as HTMLElement | null) ?? direct : direct;
  // a part's own option: the catalog label of that option, looked up in the open part card
  const type = moduleId ? useBuilder.getState().build.modules.find((m) => m.id === moduleId)?.type : undefined;
  const label = (type ? getModuleDef(type)?.params.find((p) => p.key === param)?.label : undefined) ?? param;
  const want = label.trim().toLowerCase();
  const scope = root.querySelector<HTMLElement>('.module[data-selected="true"], .part-block[data-open="true"]') ?? root;
  for (const el of scope.querySelectorAll<HTMLElement>('.field-label, .choice-label, .slider-label, label')) {
    if ((el.textContent ?? '').trim().toLowerCase() === want) return el.closest<HTMLElement>('.field, .choice, .slider') ?? el;
  }
  return null;
}

function flash(el: HTMLElement): void {
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  el.scrollIntoView({ block: 'center', behavior: reduce ? 'auto' : 'smooth' });
  document.querySelectorAll('[data-flash]').forEach((x) => x.removeAttribute('data-flash'));
  el.setAttribute('data-flash', 'true');
  window.clearTimeout(flashTimer);
  flashTimer = window.setTimeout(() => el.removeAttribute('data-flash'), 1800);
  // the first thing you can use inside it gets the keyboard, without a second scroll
  el.querySelector<HTMLElement>('button, input, select, [tabindex="0"]')?.focus({ preventScroll: true });
  // UI16 (UC8): a part card that is still opening (or a row that scrolls its card to the top) moves the control after
  // the first scroll ("Top colour" ended 611 px above the panel). Look again while it settles and bring it back.
  for (const ms of [420, 900, 1500]) {
    window.setTimeout(() => {
      const root = document.querySelector<HTMLElement>('.panel-body');
      if (!root || !el.isConnected) return;
      const r = el.getBoundingClientRect();
      const box = root.getBoundingClientRect();
      if (r.top < box.top + 40 || r.bottom > box.bottom - 8) el.scrollIntoView({ block: 'center', behavior: 'auto' });
    }, ms);
  }
}

export function goTo(target: GoTo): void {
  if (typeof window === 'undefined') return;
  const s = useBuilder.getState();
  const g = useGuide.getState();
  const build = s.build;
  const param = target.param ? target.param.split('.').pop()! : undefined;
  const list = chaptersOf(flowFor(build.base), resolveBuild(build), g.done);
  const ids = [...list.map((c) => c.def.id), ALL_PARTS];
  const engraving = target.moduleId ? build.engravings.find((e) => e.id === target.moduleId) : undefined;
  const part = target.moduleId && !engraving ? build.modules.find((m) => m.id === target.moduleId) : undefined;

  const other = target.chapter ? OTHER_STEPS[target.chapter.toLowerCase()] : undefined;
  if (other && !target.moduleId) { useUi.getState().closeSheets(); s.setStep(other); return; }
  useUi.getState().closeSheets();
  let chapter = target.chapter && !other ? ALIAS[target.chapter.toLowerCase()] ?? target.chapter : undefined;
  if (chapter === 'layout' || chapter === 'parts') chapter = undefined;
  if (engraving) chapter = ENGRAVING;
  if (chapter && !ids.includes(chapter)) chapter = undefined;
  if (!chapter && part) {
    // a part with one option asked for: the full list shows every option; otherwise its guided chapter
    const home = list.find((c) => c.modules.some((m) => m.placed.id === part.id) && Object.keys(c.def.choices).length > 0);
    chapter = home ? home.def.id : ALL_PARTS;
  }
  if (!chapter && param) chapter = BODY_PARAMS.has(param) ? BODY : FINISH_PARAMS.has(param) ? FINISH : undefined;
  if (!chapter) chapter = g.chapter[build.id] && ids.includes(g.chapter[build.id]) ? g.chapter[build.id] : ids[0];

  const from = ids.indexOf(g.chapter[build.id] ?? ids[0]);
  g.setChapter(build.id, chapter, ids.indexOf(chapter) >= from ? 1 : -1);
  const step = stepOfChapter(chapter);
  if (s.step !== step) s.setStep(step);
  if (part) s.focusModule(part.id);
  else if (engraving) s.selectEngraving(engraving.id);
  else if (s.selectedModuleId) s.select(null);

  if (!param) return;
  // the chapter slides in and a part card opens: look for the control until it is there (about 2 s at most)
  let tries = 0;
  const seek = (): void => {
    const el = findControl(param, part?.id);
    if (el && el.offsetParent !== null) { flash(el); return; }
    if (++tries < 14) seekTimer = window.setTimeout(seek, 150);
  };
  window.clearTimeout(seekTimer);
  seekTimer = window.setTimeout(seek, 320);
}
