import { useEffect, useLayoutEffect, useRef, useState } from 'react';
import { AnimatePresence, motion } from 'framer-motion';
import { useBuilder } from '../core/store';
import type { StepId } from '../core/store';
import { BuildCheckPill, IssuesDrawer } from './BuildCheck';
import CatalogSheet from './CatalogSheet';
import { Segmented } from './controls/Tiles';
import { IconChevronLeft, IconChevronRight, IconCopy } from './icons';
import { savePicture, useCanSavePicture } from './savePicture';
import PriceTicker from './PriceTicker';
import BaseStep from './steps/Base';
import ConnectStep from './steps/Connect';
import EngraveStep from './steps/Engrave';
import LayoutStep from './steps/Layout';
import LookStep from './steps/Look';
import ReviewStep from './steps/Review';
import { COMPACT_QUERY, PHONE_QUERY, SLOW, copyBuildCode, useMedia, useUi } from './uiState';
import { singleDeck } from './guide/flows';
import { focusStage } from './guide/focus';
import { chapterLabel, useChapters } from './guide/useChapters';

const STEPS: Array<{ id: StepId; label: string; view: () => React.JSX.Element }> = [
  { id: 'base', label: 'Base', view: BaseStep },
  { id: 'layout', label: 'Layout', view: LayoutStep },
  { id: 'look', label: 'Look', view: LookStep },
  { id: 'engrave', label: 'Engrave', view: EngraveStep },
  { id: 'system', label: 'Connect', view: ConnectStep },
  { id: 'review', label: 'Review', view: ReviewStep },
];

/** Small filled check for a step the user has already passed. */
const TabCheck = () => (
  <svg className="tab-check" width="14" height="14" viewBox="0 0 14 14" aria-hidden="true">
    <circle cx="7" cy="7" r="7" fill="currentColor" />
    <path d="m4 7.3 2.1 2.1L10.1 5" fill="none" stroke="#fff" strokeWidth="1.6" strokeLinecap="round" strokeLinejoin="round" />
  </svg>
);

const IconPicture = () => (
  <svg width="16" height="16" viewBox="0 0 20 20" fill="none" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
    <rect x="3" y="4.500" width="14" height="11" rx="2" /><circle cx="7.500" cy="8.500" r="1.250" /><path d="m4 14 3.500-3 2.500 2 3-3.500 3.500 4" />
  </svg>
);

/** How far the options must be scrolled before the phone model strip goes slim, and how much room that frees. */
const COLLAPSE_AT = 32;

export default function Panel() {
  const step = useBuilder((s) => s.step);
  const mode = useBuilder((s) => s.mode);
  const setStep = useBuilder((s) => s.setStep);
  const setMode = useBuilder((s) => s.setMode);
  const catalogOpen = useUi((s) => s.catalogOpen);
  const issuesOpen = useUi((s) => s.issuesOpen);
  const phone = useMedia(PHONE_QUERY);
  const compact = useMedia(COMPACT_QUERY);
  const canSave = useCanSavePicture();
  // the Layout step is a sequence of chapters: Back and Next walk through them before they leave the step
  const chapters = useChapters();
  const base = useBuilder((s) => s.build.base);
  const deckCount = useBuilder((s) => new Set(s.build.modules.filter((m) => m.deck !== undefined).map((m) => m.deck)).size);
  const chapterKey = step === 'layout' ? chapters.current : '';

  const index = Math.max(0, STEPS.findIndex((s) => s.id === step));
  const [nav, setNav] = useState({ index, dir: 1 });
  if (nav.index !== index) setNav({ index, dir: index > nav.index ? 1 : -1 });
  const dir = nav.dir;
  const bodyRef = useRef<HTMLDivElement>(null);
  const lastTop = useRef(0);
  useEffect(() => {
    // a new step starts at the top with the model at full size. The hold keeps a scroll that is still gliding
    // (a flick just before the tap) or the layout shift of the incoming step from shrinking the model again.
    const top = () => {
      const el = bodyRef.current;
      if (el && el.scrollTop > 0) el.scrollTo({ top: 0, behavior: 'instant' as ScrollBehavior });
      lastTop.current = 0;
      useUi.getState().expandStage();
    };
    top();
    // once more when the old step has left and the new one is in: the list is at the top, so the model is full size
    const timers = [200, 450].map((ms) => window.setTimeout(top, ms));
    return () => timers.forEach((t) => window.clearTimeout(t));
  }, [index, chapterKey]);

  // Camera per step. Layout: its chapters drive it. Connect: the sockets are on the back. Everything else: the whole unit.
  useEffect(() => {
    if (step === 'layout') return;
    if (step === 'system') focusStage({ face: 'rear' });
    else focusStage(null, { again: false });
  }, [step]);
  // Look: the camera goes to the thing being styled, and drifts slowly round it while options are tried
  const lookFocus = step !== 'look' ? undefined : (e: React.SyntheticEvent): void => {
    const title = (e.target as HTMLElement).closest?.('.section')?.querySelector('.section-title')?.textContent ?? '';
    const { width: W, depth: D } = useBuilder.getState().build.chassis;
    const whole = { x: 0, y: 0, w: W, h: D };
    if (title === 'Body') focusStage({ rect: whole, face: 'front', orbit: true, pad: 30 }, { again: false });
    else if (title === 'Faceplate' || title === 'Skin') focusStage({ rect: whole, face: 'top', orbit: true, pad: 10 }, { again: false });
    else if (title === 'Side cheeks') focusStage({ rect: { x: 0, y: 0, w: Math.min(60, W / 4), h: D }, face: 'top', orbit: true, pad: 50 }, { again: false });
    else if (title === 'Controls') focusStage({ rect: { x: W * 0.2, y: D * 0.2, w: W * 0.6, h: D * 0.6 }, face: 'top', orbit: true, pad: 20 }, { again: false });
    else if (title === 'Lighting') focusStage({ rect: whole, face: 'top', orbit: true, pad: 40 }, { again: false });
    else if (title) focusStage(null, { again: false });
  };
  useEffect(() => { if (!phone) useUi.getState().setStageCollapsed(false); }, [phone]);

  // phone: the model shrinks to a slim strip while the options are scrolled and grows back at the top
  const onBodyScroll = phone ? (e: React.UIEvent<HTMLDivElement>) => {
    const el = e.currentTarget;
    const ui = useUi.getState();
    const down = el.scrollTop > lastTop.current;
    lastTop.current = el.scrollTop;
    if (!ui.stageCollapsed) {
      // a tap on the model just opened it: the layout shift that follows is not the user scrolling
      if (!down || performance.now() < ui.stageHold) return;
      // only when the step is long enough to still scroll afterwards, or the two states would chase each other
      const gain = (document.querySelector('.stage')?.clientHeight ?? 0) - 120;
      if (el.scrollTop > COLLAPSE_AT && el.scrollHeight - el.clientHeight - gain > COLLAPSE_AT * 2) ui.setStageCollapsed(true);
    } else if (el.scrollTop <= 2) ui.setStageCollapsed(false);
  } : undefined;

  // progress line: fills from the panel edge to the right edge of the current tab
  const tabsRef = useRef<HTMLElement>(null);
  const trackRef = useRef<HTMLDivElement>(null);
  const [fill, setFill] = useState(0);
  useLayoutEffect(() => {
    const nav = tabsRef.current;
    const track = trackRef.current;
    if (!nav || !track) return;
    const measure = () => {
      const tab = nav.children[index] as HTMLElement | undefined;
      if (!tab) return;
      const width = tab.getBoundingClientRect().right - track.getBoundingClientRect().left;
      setFill(Math.max(0, Math.round(width)));
    };
    measure();
    if (typeof ResizeObserver === 'undefined') return;
    const ro = new ResizeObserver(measure);
    ro.observe(nav);
    return () => ro.disconnect();
  }, [index]);

  // wide desktop: in the header. Slim or short panel: first thing in the step body. Phone: beside the build check.
  const modeSwitch = (
    <Segmented
        id="mode" label="Detail level" value={mode} onChange={setMode}
        options={[{ value: 'simple', label: 'Simple' }, { value: 'advanced', label: 'Advanced' }]}
      />
  );

  // the footer bar stays in view beside an open sheet, so Back and Next close the sheet first
  const go = (id: StepId) => { useUi.getState().closeSheets(); setStep(id); };

  const StepView = STEPS[index].view;
  const isLast = index === STEPS.length - 1;
  const inLayout = step === 'layout';
  const prevChapter = inLayout ? chapters.prevId : null;
  const nextChapter = inLayout ? chapters.nextId : null;
  const goChapter = (id: string) => { useUi.getState().closeSheets(); useBuilder.getState().select(null); chapters.go(id); };

  return (
    <aside className="panel" aria-label="Options" data-compact={compact && !phone} data-phone={phone} data-base={base} data-one-deck={singleDeck(base, deckCount)}>
      {/* three floating pieces on the shared studio background: status card, main card, footer bar.
          On a phone the first two join into one rounded sheet (.panel-sheet). */}
      <div className="panel-sheet">
      <header className="panel-head">
        <div className="panel-top">
          {(!compact || phone) && modeSwitch}
          <div className="panel-status">
            <BuildCheckPill />
            {!phone && <PriceTicker />}
          </div>
        </div>
      </header>

      <div className="panel-main">
        <div className="panel-tabs">
          <nav className="tabs" aria-label="Steps" ref={tabsRef}>
            {STEPS.map((s, i) => (
              <button
                key={s.id} type="button" className="tab" data-state={i < index ? 'done' : i === index ? 'current' : 'todo'}
                aria-current={s.id === step ? 'step' : undefined} onClick={() => setStep(s.id)}
              >
                {i < index && <TabCheck />}
                <span className="tab-label" data-label={s.label}>{s.label}</span>
                {s.id === step && <motion.span layoutId="tab-underline" className="tab-underline" />}
              </button>
            ))}
          </nav>
          <div className="tabs-progress" aria-hidden="true" ref={trackRef}>
            <motion.span className="tabs-progress-fill" initial={false} animate={{ width: fill }} transition={SLOW} />
          </div>
        </div>

        <div className="panel-body" ref={bodyRef} onScroll={onBodyScroll}>
          {compact && !phone && (
            <div className="mode-row"><span className="mode-row-label">Detail level</span>{modeSwitch}</div>
          )}
          {/* the incoming step slides in from 12px to the side: clipped here, so the list is never wider than its
              scroller, not even while it moves (it used to measure 4 to 12px too wide during the slide) */}
          <div className="step-clip" onPointerDownCapture={lookFocus} onFocusCapture={lookFocus}>
          <AnimatePresence mode="wait" initial={false} custom={dir}>
            <motion.div
              key={step} className="step" custom={dir}
              variants={{
                enter: (d: number) => ({ opacity: 0, x: 12 * d }),
                center: { opacity: 1, x: 0 },
                exit: (d: number) => ({ opacity: 0, x: -12 * d }),
              }}
              initial="enter" animate="center" exit="exit"
            >
              <StepView />
            </motion.div>
          </AnimatePresence>
          </div>
        </div>

        {/* the add-a-part sheet and the build check drawer open inside the main card */}
        <AnimatePresence>
          {catalogOpen && (
            <motion.div key="catalog" className="sheet" initial={{ opacity: 0, y: 24 }} animate={{ opacity: 1, y: 0 }} exit={{ opacity: 0, y: 24 }} transition={SLOW}>
              <CatalogSheet />
            </motion.div>
          )}
          {issuesOpen && (
            <motion.div key="issues" className="sheet" initial={{ opacity: 0, x: 32 }} animate={{ opacity: 1, x: 0 }} exit={{ opacity: 0, x: 32 }} transition={SLOW}>
              <IssuesDrawer />
            </motion.div>
          )}
        </AnimatePresence>
      </div>
      </div>

      <footer className="panel-foot">
        <button
          type="button" className="btn btn-quiet" disabled={index === 0 && !prevChapter}
          aria-label={prevChapter ? `Back: ${chapterLabel(chapters, prevChapter)}` : index > 0 ? `Back: ${STEPS[index - 1].label}` : 'Back'}
          onClick={() => (prevChapter ? goChapter(prevChapter) : go(STEPS[index - 1].id))}
        >
          <IconChevronLeft size={16} />Back
        </button>
        {phone && <div className="foot-price"><PriceTicker /></div>}
        {isLast ? (
          // "Copy build code" already sits in the Review page, so the main button here saves the picture
          canSave
            ? <button type="button" className="btn btn-primary" onClick={savePicture}><IconPicture />Save picture</button>
            : <button type="button" className="btn btn-primary" onClick={copyBuildCode}><IconCopy size={16} />Copy build code</button>
        ) : nextChapter ? (
          <button type="button" className="btn btn-primary" data-next="chapter" aria-label={`Next: ${chapterLabel(chapters, nextChapter)}`} onClick={() => goChapter(nextChapter)}>
            {/* a phone shares the bar with the estimate: the chapter name alone, cut with an ellipsis when long */}
            <span className="next-label">{phone ? '' : 'Next: '}{chapterLabel(chapters, nextChapter)}</span><IconChevronRight size={16} />
          </button>
        ) : (
          <button type="button" className="btn btn-primary" onClick={() => go(STEPS[index + 1].id)}>
            Next: {STEPS[index + 1].label}<IconChevronRight size={16} />
          </button>
        )}
      </footer>
    </aside>
  );
}
