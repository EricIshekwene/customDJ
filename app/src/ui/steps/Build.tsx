import { useEffect, useRef, useState } from 'react';
import type { BaseKind } from '../../core/types';
import { AnimatePresence, motion } from 'framer-motion';
import { useBuilder, useResolved } from '../../core/store';
import type { ResolvedModule } from '../../core/types';
import { fixesOf, useCheck } from '../check';
import type { LabelledFix, RichChecklistItem, RichIssue } from '../check';
import { Section, StepTitle } from '../controls/Section';
import { IconCheck, IconChevronDown, IconChevronRight, IconDuplicate, IconFit, IconPlus, IconSparkle, IconTarget, IconTrash, PartGlyph } from '../icons';
import Inspector from '../Inspector';
import { beginPartDrag } from '../dragPart';
import { applyFixWithToast, autoArrangeWithToast, estimateMove, fitBodyWithToast, plainName, removeWithToast, showUndoToast } from '../Toast';
import { PHONE_QUERY, useUi } from '../uiState';
import { PlayLock } from '../PlayLock';
import { useTapWord } from '../pointerWords';
import { BuildRail, ChapterView } from '../guide/Chapters';
import { ALL_PARTS, singleDeck } from '../guide/flows';
import { cancelFocus, focusStage, glowParts } from '../guide/focus';
import { useGuide } from '../guide/state';
import { useChapters } from '../guide/useChapters';
import { MoreButton } from '../menu/MoreButton';

/** The essentials for this base. `done` and `total` come from the build check, the same numbers the pill shows. */
function Checklist({ items, issues, done, total }: { items: RichChecklistItem[]; issues: RichIssue[]; done: number; total: number }) {
  const firstUndone = items.find((i) => !i.done)?.id;
  // a row carries the first fix of the issue that keeps it open; that issue may offer one per deck, so show them all
  const fixesFor = (item: RichChecklistItem): LabelledFix[] => {
    const own = fixesOf(item);
    if (own.length !== 1) return own;
    const source = issues.find((i) => fixesOf(i).some((f) => f.kind === own[0].kind && f.label === own[0].label));
    return source ? fixesOf(source) : own;
  };
  const [open, setOpen] = useState(false);
  if (items.length === 0) return null;
  // everything in place: one line, so "Add a component" and the parts list start at the top of the step
  if (done === total && !open) {
    return (
      <button type="button" className="check-done" aria-expanded={false} onClick={() => setOpen(true)}>
        <span className="check-mark" data-done="true"><span><IconCheck size={14} /></span></span>
        <span className="check-done-text">Everything a complete build needs is here</span>
        <span className="count num">{done} of {total}</span>
        <IconChevronDown size={16} className="chev" />
      </button>
    );
  }
  return (
    <Section
      title="What a complete build needs"
      action={done === total
        ? <button type="button" className="link" onClick={() => setOpen(false)}>Hide</button>
        : <span className="count num">{done} of {total}</span>}
    >
      <ul className="checklist">
        {items.map((item) => (
          <motion.li key={item.id} layout="position" className="check-item" data-done={item.done} data-open={item.id === firstUndone}>
            <span className="check-mark" data-level={item.level}>
              <AnimatePresence initial={false}>
                {item.done && (
                  <motion.span key="tick" initial={{ scale: 0.4, opacity: 0 }} animate={{ scale: 1, opacity: 1 }} exit={{ scale: 0.4, opacity: 0 }}>
                    <IconCheck size={14} />
                  </motion.span>
                )}
              </AnimatePresence>
            </span>
            <div className="check-text">
              <span className="check-label">
                {item.label}
                {!item.done && item.level === 'recommended' && <span className="tag">Recommended</span>}
              </span>
              <AnimatePresence initial={false}>
                {item.id === firstUndone && (
                  <motion.div className="check-more" initial={{ height: 0, opacity: 0 }} animate={{ height: 'auto', opacity: 1 }} exit={{ height: 0, opacity: 0 }}>
                    <p className="check-hint">{item.hint}</p>
                    {fixesFor(item).map((fix, i) => (
                      <button key={`${i}:${fix.label}`} type="button" className="btn btn-small btn-tint" onClick={() => applyFixWithToast(fix)}>{fix.label || 'Fix'}</button>
                    ))}
                  </motion.div>
                )}
              </AnimatePresence>
            </div>
          </motion.li>
        ))}
      </ul>
    </Section>
  );
}

/** One line of the most telling options, e.g. "6 inch (152 mm) · Touch metal · Dimpled". Options that are hidden right now are left out. */
export function summarise(m: ResolvedModule): string {
  const parts: string[] = [];
  const value = (key: string) => m.params[key] ?? m.def.params.find((p) => p.key === key)?.default;
  // switches that are on come first: they say the most ("Motorized")
  for (const p of m.def.params) {
    if (p.type !== 'toggle' || p.level !== 'basic' || !value(p.key)) continue;
    if (p.visibleIf && !p.visibleIf.in.includes(value(p.visibleIf.key) as never)) continue;
    parts.push(p.label.replace(/ platter$/, ''));
  }
  // a motorized platter always has a vinyl top, whatever was picked before
  if (m.def.type === 'jog' && value('motorized')) parts.push('Vinyl top');
  for (const p of m.def.params) {
    if (p.level !== 'basic' || parts.length >= 3 || p.type === 'toggle') continue;
    if (p.visibleIf && !p.visibleIf.in.includes(value(p.visibleIf.key) as never)) continue;
    const v = value(p.key);
    if (p.type === 'select') parts.push(p.options?.find((o) => o.value === v)?.label ?? String(v));
    else if (p.type === 'range') parts.push(`${p.label} ${v}${p.unit ? ` ${p.unit}` : ''}`);
  }
  return parts.join(' · ') || m.def.blurb;
}

function PartIcon({ type, category }: { type: string; category: string }) {
  return <span className="module-icon" aria-hidden="true"><PartGlyph type={type} category={category} size={16} /></span>;
}

/** Copies a part and says which deck or channel the copy joined. The copy opens, with its deck picker at the top. */
function duplicatePart(m: ResolvedModule): void {
  const s = useBuilder.getState();
  const before = s.build;
  const id = s.duplicateModule(m.placed.id);
  if (!id) return;
  const copy = useBuilder.getState().build.modules.find((x) => x.id === id);
  const where = m.def.scope === 'deck' ? ` on deck ${copy?.deck ?? 1}` : m.def.scope === 'channel' ? ` on channel ${copy?.channel ?? 1}` : '';
  const hint = m.def.scope === 'deck' ? '. Pick another deck in its options' : m.def.scope === 'channel' ? '. Pick another channel in its options' : '';
  s.focusModule(id);
  showUndoToast(`Copied ${plainName(m.def.name)}${where}${hint}${estimateMove(before)}`);
}

interface Group { key: string; label: string; modules: ResolvedModule[] }

/** What the deck parts are called on gear with one implicit deck: nothing there is ever numbered as a deck. */
const ONE_DECK_LABEL: Partial<Record<BaseKind, string>> = { turntable: 'Turntable parts', player: 'Player parts', addon: 'Parts' };

function groupModules(modules: ResolvedModule[], base: BaseKind): Group[] {
  const groups: Group[] = [];
  const decks = [...new Set(modules.filter((m) => m.def.scope === 'deck').map((m) => m.placed.deck ?? 1))].sort((a, b) => a - b);
  const single = singleDeck(base, decks.length);
  for (const d of decks) {
    groups.push({ key: `deck-${d}`, label: single ? ONE_DECK_LABEL[base] ?? 'Parts' : `Deck ${d}`, modules: modules.filter((m) => m.def.scope === 'deck' && (m.placed.deck ?? 1) === d) });
  }
  const channels = modules.filter((m) => m.def.scope === 'channel').sort((a, b) => (a.placed.channel ?? 1) - (b.placed.channel ?? 1));
  if (channels.length) groups.push({ key: 'channels', label: 'Mixer channels', modules: channels });
  const shared = modules.filter((m) => m.def.scope === 'global');
  if (shared.length) groups.push({ key: 'shared', label: 'Shared', modules: shared });
  return groups;
}

function ModuleRow({ module, selected }: { module: ResolvedModule; selected: boolean }) {
  const ref = useRef<HTMLLIElement>(null);
  const a = useBuilder.getState();
  const { placed, def } = module;
  const controls = module.primitives.length;
  useEffect(() => {
    if (!selected) return;
    const t = window.setTimeout(() => ref.current?.scrollIntoView({ block: 'start', behavior: 'smooth' }), 260);
    return () => window.clearTimeout(t);
  }, [selected]);
  return (
    <motion.li
      ref={ref} layout="position" className="module" data-selected={selected}
      initial={{ opacity: 0, y: 8 }} animate={{ opacity: 1, y: 0 }} exit={{ opacity: 0, height: 0 }}
      onPointerEnter={(e) => { a.hover(placed.id); if (e.pointerType === 'mouse' && !selected) focusStage({ moduleIds: [placed.id], pad: 40 }, { delay: 400, again: false }); }}
      onPointerLeave={() => { a.hover(null); cancelFocus(); }}
    >
      <div className="module-row">
        <button
          type="button" className="module-main" aria-expanded={selected}
          onPointerDown={(e) => beginPartDrag(e, { kind: 'move', id: placed.id }, def.name)}
          onClick={() => (selected ? a.select(null) : a.focusModule(placed.id))}
        >
          <PartIcon type={def.type} category={def.category} />
          <span className="module-text">
            <span className="module-name">
              {def.name}
              {def.scope === 'channel' && <span className="tag num">Ch {placed.channel ?? 1}</span>}
            </span>
            <span className="module-summary">{summarise(module)}</span>
          </span>
          <span className="module-meta num">{controls} {controls === 1 ? 'control' : 'controls'}</span>
        </button>
        <div className="module-actions">
          <button type="button" className="icon-btn" aria-label={`Focus ${def.name}`} title="Focus" onClick={() => a.focusModule(placed.id)}><IconTarget size={16} /></button>
          <button type="button" className="icon-btn" aria-label={`Duplicate ${def.name}`} title="Duplicate" onClick={() => duplicatePart(module)}><IconDuplicate size={16} /></button>
          <button type="button" className="icon-btn" data-danger aria-label={`Remove ${def.name}`} title="Remove" onClick={() => removeWithToast(placed.id)}><IconTrash size={16} /></button>
        </div>
        {/* the same menu as a right-click on the part (Shift+F10 on the row too) */}
        <MoreButton target={{ kind: 'part', id: placed.id }} name={def.name} />
        {/* a real button: it opens and closes this card every time (it used to be a picture beside the row's button) */}
        <button
          type="button" className="icon-btn card-toggle" aria-expanded={selected} aria-controls={`part-card-${placed.id}`}
          aria-label={selected ? `Close ${def.name}` : `Open ${def.name}`} title={selected ? 'Close' : 'Open'}
          onPointerDown={(e) => e.stopPropagation()}
          onClick={(e) => { e.stopPropagation(); if (selected) a.select(null); else a.focusModule(placed.id); }}
        >
          <IconChevronDown size={16} className="chev" data-open={selected} />
        </button>
      </div>
      <AnimatePresence initial={false}>
        {selected && (
          <motion.div className="module-inspector" id={`part-card-${placed.id}`} initial={{ height: 0, opacity: 0 }} animate={{ height: 'auto', opacity: 1 }} exit={{ height: 0, opacity: 0 }}>
            <Inspector module={module} />
          </motion.div>
        )}
      </AnimatePresence>
    </motion.li>
  );
}

/** What the add row promises, in the words of each kind of gear. */
const ADD_SUB: Record<string, string> = {
  controller: 'Decks, mixer strips, pads, screens and more',
  player: 'Screens, cue buttons, loop controls and more',
  mixer: 'Channel strips, effects, meters and more',
  turntable: 'Pitch fader, buttons, lights and more',
  addon: 'Pads, knobs, faders, touch strips and more',
};

/** The free-form list: every part on the board, the add-a-part sheet, drag and drop. Nothing the guide hides is lost. */
function AllParts() {
  const resolved = useResolved();
  const verdict = useCheck();
  const selectedId = useBuilder((s) => s.selectedModuleId);
  const openCatalog = useUi((s) => s.openCatalog);
  const base = resolved.build.base;
  const groups = groupModules(resolved.modules, base);
  const partCount = resolved.modules.length;
  const a = useBuilder.getState();
  const tap = useTapWord();
  const setStep = useBuilder((s) => s.setStep);
  return (
    <div className="all-parts" role="tabpanel" aria-labelledby="chapter-tab-all">
      <header className="chapter-head">
        <p className="chapter-count eyebrow">Free-form</p>
        <h3 className="chapter-title">All parts</h3>
        <p className="chapter-coach">Everything on the board in one list. Add parts from any kind of gear, then drag them on the model.</p>
      </header>

      <Checklist items={verdict.checklist} issues={verdict.issues} done={verdict.done} total={verdict.total} />

      <Section
        title="Your components"
        badge={<span className="count num">{partCount} {partCount === 1 ? 'part' : 'parts'}</span>}
      >
        <button type="button" className="add-row" onClick={openCatalog}>
          <span className="add-row-icon" aria-hidden="true"><IconPlus size={18} /></span>
          <span className="add-row-text">
            <span className="add-row-title">Add a component</span>
            <span className="add-row-sub">{ADD_SUB[base] ?? ADD_SUB.controller}</span>
          </span>
          <IconChevronRight size={16} className="add-row-chev" />
        </button>
        <p className="tip drag-tip">Drag a part onto the model, or {tap} to add it.</p>
        <div className="pill-row">
          <button type="button" className="btn btn-small btn-fill" onClick={autoArrangeWithToast}><IconSparkle size={15} />Auto-arrange</button>
          <button type="button" className="btn btn-small btn-fill" onClick={fitBodyWithToast}><IconFit size={15} />Fit body to layout</button>
        </div>
        {groups.length > 0 && !selectedId && <p className="tip">Tip: {tap} a part on the model to edit it, or drag it to move it.</p>}
        {groups.length === 0 && (
          <div className="empty-start">
            <p className="quiet-note">Nothing on the surface yet. Add your first part, or start from a ready-made layout.</p>
            <div className="pill-row">
              <button type="button" className="btn btn-small btn-primary" onClick={openCatalog}><IconPlus size={15} />Add your first part</button>
              <button type="button" className="btn btn-small btn-fill" onClick={() => setStep('base')}>Start from a template</button>
            </div>
          </div>
        )}
        {groups.map((g) => (
          <div key={g.key} className="module-group">
            <h4 className="group-title eyebrow">{g.label}</h4>
            <ul className="module-list">
              <AnimatePresence initial={false}>
                {g.modules.map((m) => <ModuleRow key={m.placed.id} module={m} selected={m.placed.id === selectedId} />)}
              </AnimatePresence>
            </ul>
          </div>
        ))}
      </Section>
    </div>
  );
}

/** One line under "Build." per kind of gear. */
const TAIL: Record<string, string> = {
  controller: 'Shape, parts and style of your controller.',
  player: 'Shape, parts and style of your player.',
  mixer: 'Shape, parts and style of your mixer.',
  turntable: 'Shape, parts and style of your turntable.',
  addon: 'Shape, parts and style of your add-on.',
};

/**
 * The Build step (round 8): what used to be Layout, Look and Engrave, as one guided sequence of chapters.
 * Body, then the part chapters of this kind of gear, then Finish, Engraving and the full parts list.
 */
export default function BuildStep() {
  const chapters = useChapters();
  const { base, key, list, current, index, dir, go } = chapters;
  const selectedId = useBuilder((s) => s.selectedModuleId);
  const live = list.find((c) => c.def.id === current) ?? null;
  const ids = live ? live.modules.map((m) => m.placed.id) : [];
  const idsKey = ids.join(',');
  // the camera goes close to one deck's set (the other decks change with it), and to every channel or shared part
  const firstDeck = live ? Math.min(...live.modules.filter((m) => m.def.scope === 'deck').map((m) => m.placed.deck ?? 1)) : 1;
  const inView = live?.def.view && live.modules.some((m) => live.def.view!.includes(m.def.type)) ? live.def.view : null;
  const viewIds = live ? live.modules.filter((m) => (!inView || inView.includes(m.def.type)) && (m.def.scope !== 'deck' || (m.placed.deck ?? 1) === firstDeck)).map((m) => m.placed.id) : [];
  const reduce = typeof window !== 'undefined' && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // the chapter that is open is remembered (also the first one, which nobody clicked)
  useEffect(() => { useGuide.getState().setChapter(key, current, useGuide.getState().dir); }, [key, current]);
  // A chapter is ticked once the person has worked in it: a change made while it is open (one undo step, a slider
  // let go, a tile picked) counts; opening it, or a hover preview, does not (R7-4). Next in the footer counts too (Panel).
  useEffect(() => useBuilder.subscribe((s, prev) => {
    const committed = s.past.length > prev.past.length && !s.gestureOpen && s.build !== prev.build;
    const released = prev.gestureOpen && !s.gestureOpen && s.past.length >= prev.past.length && s.build !== s.past[s.past.length - 1];
    if (committed || released) useGuide.getState().markDone(key, current);
  }), [key, current]);

  // camera and highlight follow the chapter: its parts, a wall, or the whole unit
  useEffect(() => {
    if (!live) { focusStage(null, { again: false }); glowParts([]); return; }
    const f = live.def.focus;
    // round 12: on a phone the whole-unit chapters get a taller model strip (css/36-screens.css); frame the unit again
    // once the strip has grown, so it fills the strip instead of keeping the size it had in the short one
    const whole = f.whole || (!f.face && ids.length === 0);
    if (whole && typeof window !== 'undefined' && window.matchMedia(PHONE_QUERY).matches) focusStage(null, { delay: 420 });
    else if (whole) focusStage(null);
    else focusStage({ moduleIds: viewIds.length ? viewIds : undefined, face: f.face, orbit: f.orbit, pad: f.pad });
    glowParts(f.whole ? [] : ids);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [current, key, idsKey]);
  useEffect(() => () => { cancelFocus(); glowParts([]); }, []);

  // a part picked on the model or in the list: open the chapter that covers it (or the full list), and look at it
  const lastSelected = useRef<string | null>(null);
  useEffect(() => {
    const was = lastSelected.current;
    lastSelected.current = selectedId;
    if (!selectedId) {
      // let go of a part: back to the chapter's own view
      if (was && live) focusStage(live.def.focus.whole || (!live.def.focus.face && viewIds.length === 0) ? null : { moduleIds: viewIds.length ? viewIds : undefined, face: live.def.focus.face, pad: live.def.focus.pad }, { again: false });
      return;
    }
    if (current !== ALL_PARTS && !ids.includes(selectedId)) {
      const home = list.find((c) => c.modules.some((m) => m.placed.id === selectedId) && Object.keys(c.def.choices).length > 0);
      go(home ? home.def.id : ALL_PARTS);
      return;
    }
    // picked in the panel: a still close-up. Picked on the model: it is already in view, and may be about to be dragged.
    if (!document.querySelector('.stage-canvas:hover')) focusStage({ moduleIds: [selectedId], pad: 40 });
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [selectedId]);

  // Escape lets go of the close-up: back to the whole unit
  useEffect(() => {
    const onKey = (e: KeyboardEvent): void => {
      if (e.key !== 'Escape' || (e.target as HTMLElement | null)?.closest?.('input, textarea, select')) return;
      focusStage(null);
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, []);

  const partChapters = list.filter((c) => (c.def.group ?? 'parts') === 'parts');
  const partNumber = Math.max(1, partChapters.findIndex((c) => c.def.id === current) + 1);
  const partTotal = partChapters.length;
  // the Body, Finish and Engraving chapters move the camera themselves, control by control
  const ownCamera = Boolean(live && (live.def.widget === 'body' || live.def.widget === 'finish' || live.def.widget === 'engraving'));
  return (
    <PlayLock>
      <div className="guide" data-chapter={current} data-own-camera={ownCamera}>
      <div className="guide-top">
        <StepTitle lead="Build." tail={TAIL[base] ?? TAIL.controller} />
      </div>
      <BuildRail chapters={chapters} />
      <div className="chapter-clip">
        <AnimatePresence mode="wait" initial={false} custom={dir}>
          <motion.div
            key={`${key}:${current}`} custom={dir}
            variants={{
              enter: (d: number) => (reduce ? { opacity: 0 } : { opacity: 0, x: 12 * d }),
              center: { opacity: 1, x: 0 },
              exit: (d: number) => (reduce ? { opacity: 0 } : { opacity: 0, x: -12 * d }),
            }}
            initial="enter" animate="center" exit="exit" transition={{ duration: reduce ? 0.01 : 0.2, ease: [0.25, 0.1, 0.25, 1] }}
          >
            {live ? <ChapterView chapter={live} number={partNumber} total={partTotal} /> : <AllParts />}
          </motion.div>
        </AnimatePresence>
      </div>
      </div>
    </PlayLock>
  );
}
