import { useEffect, useLayoutEffect, useRef, useState } from 'react';
import { AnimatePresence, motion } from 'framer-motion';
import { useBuilder } from '../core/store';
import type { StepId } from '../core/store';
import { BuildCheckPill, IssuesDrawer } from './BuildCheck';
import CatalogSheet from './CatalogSheet';
import { LoadCodeSheet } from './LoadCode';
import { Segmented } from './controls/Tiles';
import { IconChevronLeft, IconChevronRight, IconCopy } from './icons';
import { savePicture, useCanSavePicture } from './savePicture';
import PriceTicker from './PriceTicker';
import BaseStep from './steps/Base';
import BuildStep from './steps/Build';
import ConnectStep from './steps/Connect';
import ReviewStep from './steps/Review';
import { COMPACT_QUERY, PHONE_QUERY, SLOW, copyBuildCode, useMedia, useUi } from './uiState';
import { ALL_PARTS, singleDeck } from './guide/flows';
import { focusStage } from './guide/focus';
import { useGuide } from './guide/state';
import { chapterLabel, isBuildStep, reconcilePlace, stepOfChapter, useChapters } from './guide/useChapters';
import type { BuildPlace } from './guide/useChapters';

/**
 * Four steps (round 8): Start, Build, Connect, Review. Build is what used to be Layout, Look and Engrave: one guided
 * sequence of chapters (guide/flows.ts). The store keeps its old step ids, so 'layout', 'look' and 'engrave' are all
 * the Build step here; which of them is set follows the open chapter (guide/useChapters.ts, stepOfChapter).
 */
const STEPS: Array<{ id: StepId; key: string; label: string; view: () => React.JSX.Element }> = [
  { id: 'base', key: 'start', label: 'Start', view: BaseStep },
  { id: 'layout', key: 'build', label: 'Build', view: BuildStep },
  { id: 'system', key: 'connect', label: 'Connect', view: ConnectStep },
  { id: 'review', key: 'review', label: 'Review', view: ReviewStep },
];
const stepIndex = (step: StepId): number => (isBuildStep(step) ? 1 : Math.max(0, STEPS.findIndex((s) => s.id === step)));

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
  const loadOpen = useUi((s) => s.loadOpen);
  const ask = useUi((s) => s.ask);
  useEffect(() => {
    if (!ask) return;
    const esc = (e: KeyboardEvent): void => { if (e.key === 'Escape') useUi.getState().setAsk(null); };
    window.addEventListener('keydown', esc);
    return () => window.removeEventListener('keydown', esc);
  }, [ask]);
  const phone = useMedia(PHONE_QUERY);
  const compact = useMedia(COMPACT_QUERY);
  const canSave = useCanSavePicture();
  // the Layout step is a sequence of chapters: Back and Next walk through them before they leave the step
  const chapters = useChapters();
  const base = useBuilder((s) => s.build.base);
  const deckCount = useBuilder((s) => new Set(s.build.modules.filter((m) => m.deck !== undefined).map((m) => m.deck)).size);
  const inBuild = isBuildStep(step);
  const chapterKey = inBuild ? chapters.current : '';

  // dark mode: one attribute on the document root switches the whole chrome (css/33-dark.css), and the old club
  // lighting switch of the stage stays in step with it, whichever of the two was pressed
  const dark = useUi((s) => s.dark);
  useLayoutEffect(() => { document.documentElement.setAttribute('data-theme', dark ? 'dark' : 'light'); }, [dark]);
  useEffect(() => {
    const sync = (): void => {
      const club = useBuilder.getState().stage === 'club';
      if (club !== useUi.getState().dark) useUi.getState().setDark(club);
    };
    // first run: the remembered (or system) choice lights the stage
    useUi.getState().setDark(useUi.getState().dark);
    return useBuilder.subscribe((s, prev) => { if (s.stage !== prev.stage) sync(); });
  }, []);

  // One Build step, three store ids. Whoever sets the step from outside (a build-check row, an old link, the parts
  // sheet) lands on the right chapter: 'look' opens Finish, 'engrave' opens Engraving, 'layout' leaves Engraving.
  // Round 13: ONE effect keeps the two in step, and reconcilePlace says which side leads (two effects that each
  // corrected the other flipped between chapters for ever when a real unit was loaded with Engraving open).
  const chapterNow = chapters.current;
  const chapterKeyOfBuild = chapters.key;
  const drawnPlace = useRef<BuildPlace | null>(null);
  useEffect(() => {
    const now: BuildPlace = { step, key: chapterKeyOfBuild, chapter: chapterNow };
    const fix = reconcilePlace(now, drawnPlace.current);
    drawnPlace.current = now;
    const g = useGuide.getState();
    const b = useBuilder.getState();
    if (fix.chapter === 'home') {
      // a part was picked or added while Engraving was open: its chapter if it has one, otherwise the parts list
      const sel = b.selectedModuleId;
      const home = sel ? chapters.list.find((c) => c.modules.some((m) => m.placed.id === sel) && Object.keys(c.def.choices).length > 0) : null;
      g.setChapter(chapterKeyOfBuild, home ? home.def.id : ALL_PARTS, -1);
    } else if (fix.chapter) g.setChapter(chapterKeyOfBuild, fix.chapter, 1);
    if (fix.step && b.step !== fix.step) b.setStep(fix.step);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [step, chapterKeyOfBuild, chapterNow]);

  const index = stepIndex(step);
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
    if (inBuild) return;
    if (step === 'system') focusStage({ face: 'rear' });
    else focusStage(null, { again: false });
  }, [step, inBuild]);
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

  // phone: the detail level sits behind "…" in the tab row; a tap outside or Escape closes it
  const [moreOpen, setMoreOpen] = useState(false);
  const moreRef = useRef<HTMLDivElement>(null);
  useEffect(() => {
    if (!moreOpen) return;
    const away = (e: PointerEvent): void => { if (!moreRef.current?.contains(e.target as Node)) setMoreOpen(false); };
    const esc = (e: KeyboardEvent): void => { if (e.key === 'Escape') setMoreOpen(false); };
    document.addEventListener('pointerdown', away);
    window.addEventListener('keydown', esc);
    return () => { document.removeEventListener('pointerdown', away); window.removeEventListener('keydown', esc); };
  }, [moreOpen]);

  // wide desktop: in the header. Slim or short panel: first thing in the step body. Phone: beside the build check.
  const modeSwitch = (
    <Segmented
        id="mode" label="Detail level" value={mode} onChange={setMode}
        options={[{ value: 'simple', label: 'Simple' }, { value: 'advanced', label: 'Advanced' }]}
      />
  );

  // the footer bar stays in view beside an open sheet, so Back and Next close the sheet first
  /** Opens a step by its place in the bar. Build opens on the chapter the person was last in. */
  const goStep = (i: number): void => {
    if (i === index) return;
    setStep(i === 1 ? stepOfChapter(chapters.current) : STEPS[i].id);
  };
  const goIndex = (i: number): void => { useUi.getState().closeSheets(); goStep(i); };

  const StepView = STEPS[index].view;
  const isLast = index === STEPS.length - 1;
  const prevChapter = inBuild ? chapters.prevId : null;
  const nextChapter = inBuild ? chapters.nextId : null;
  const goChapter = (id: string) => { useUi.getState().closeSheets(); useBuilder.getState().select(null); chapters.go(id); };
  // Next (not Back, not a jump from the rail or the tabs) is what finishes a chapter or a step (R7-4)
  const nextChapterFrom = (id: string): void => { useGuide.getState().markDone(chapters.key, chapters.current); goChapter(id); };
  const nextStep = (): void => {
    const g = useGuide.getState();
    if (inBuild) { g.markDone(chapters.key, chapters.current); g.markStepDone(chapters.key, 'build'); }
    else if (STEPS[index].key !== 'start') g.markStepDone(chapters.key, STEPS[index].key);
    goIndex(index + 1);
  };
  const stepsDone = useGuide((s) => s.stepsDone);
  const allChaptersDone = chapters.list.length > 0 && chapters.list.every((c) => c.done);
  /** a step is ticked in the bar only when it was finished, never because a later one was opened (R7-4) */
  const stepDone = (i: number): boolean => {
    if (i >= index) return false;
    const k = STEPS[i].key;
    if (k === 'start') return true;
    if (k === 'build') return Boolean(stepsDone[`${chapters.key}:build`]) || allChaptersDone;
    return Boolean(stepsDone[`${chapters.key}:${k}`]);
  };

  return (
    <aside className="panel" aria-label="Options" data-compact={compact && !phone} data-phone={phone} data-base={base} data-one-deck={singleDeck(base, deckCount)} data-step={STEPS[index].key}>
      {/* three floating pieces on the shared studio background: status card, main card, footer bar.
          On a phone the first two join into one rounded sheet (.panel-sheet). */}
      <div className="panel-sheet">
      {/* UI16 (D-2): on a phone the status row folds into the tab row (the build check as its ring, the detail level
          behind "…"), so the first choice starts higher in the sheet */}
      {!phone && (
      <header className="panel-head">
        <div className="panel-top">
          {(!compact || phone) && modeSwitch}
          <div className="panel-status">
            <BuildCheckPill />
            {!phone && <PriceTicker />}
          </div>
        </div>
      </header>
      )}

      <div className="panel-main">
        <div className="panel-tabs">
          <div className="tabs-line">
          <nav className="tabs" aria-label="Steps" ref={tabsRef}>
            {STEPS.map((s, i) => (
              <button
                key={s.key} type="button" className="tab" data-step={s.key} data-state={stepDone(i) ? 'done' : i === index ? 'current' : 'todo'}
                aria-current={i === index ? 'step' : undefined} onClick={() => goStep(i)}
              >
                {stepDone(i) && <TabCheck />}
                <span className="tab-label" data-label={s.label}>{s.label}</span>
                {i === index && <motion.span layoutId="tab-underline" className="tab-underline" />}
              </button>
            ))}
          </nav>
          {phone && (
            <div className="tabs-tools" ref={moreRef}>
              <BuildCheckPill />
              <button
                type="button" className="icon-btn tabs-more" aria-expanded={moreOpen} aria-haspopup="dialog"
                aria-label={`More: detail level, ${mode === 'advanced' ? 'Advanced' : 'Simple'}`} title="Detail level"
                onClick={() => setMoreOpen((v) => !v)}
              >
                <svg width="18" height="18" viewBox="0 0 20 20" aria-hidden="true"><circle cx="4.5" cy="10" r="1.6" fill="currentColor" /><circle cx="10" cy="10" r="1.6" fill="currentColor" /><circle cx="15.5" cy="10" r="1.6" fill="currentColor" /></svg>
                {mode === 'advanced' && <span className="tabs-more-dot" aria-hidden="true" />}
              </button>
              {moreOpen && (
                <div className="tabs-pop" role="dialog" aria-label="Detail level">
                  <p className="tabs-pop-title">Detail level</p>
                  {modeSwitch}
                  <p className="tabs-pop-hint">{mode === 'advanced' ? 'Every setting, and parts you set your own way.' : 'The choices most people make.'}</p>
                </div>
              )}
            </div>
          )}
          </div>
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
          <div className="step-clip">
          <AnimatePresence mode="wait" initial={false} custom={dir}>
            <motion.div
              key={STEPS[index].key} className="step" custom={dir}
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

        {/* UI16 (UC7): a question before an edited build is replaced from search */}
        <AnimatePresence>
          {ask && (
            <motion.div key="ask" className="ask-layer" initial={{ opacity: 0 }} animate={{ opacity: 1 }} exit={{ opacity: 0 }} transition={SLOW}>
              <div className="ask-card" role="alertdialog" aria-label={ask.title}>
                <div className="ask-inner">
                  <div>
                    <p className="confirm-title">{ask.title}</p>
                    <p className="confirm-text">{ask.text}</p>
                  </div>
                  <div className="button-row">
                    <button type="button" className="btn btn-small btn-fill" autoFocus onClick={() => useUi.getState().setAsk(null)}>Keep my build</button>
                    <button type="button" className="btn btn-small btn-primary" onClick={() => { useUi.getState().setAsk(null); ask.run(); }}>{ask.yes}</button>
                  </div>
                </div>
              </div>
            </motion.div>
          )}
        </AnimatePresence>
        {/* the add-a-part sheet and the build check drawer open inside the main card */}
        <AnimatePresence>
          {catalogOpen && (
            <motion.div key="catalog" className="sheet" initial={{ opacity: 0, y: 24 }} animate={{ opacity: 1, y: 0 }} exit={{ opacity: 0, y: 24 }} transition={SLOW}>
              <CatalogSheet />
            </motion.div>
          )}
          {loadOpen && (
            <motion.div key="load" className="sheet" initial={{ opacity: 0, y: 24 }} animate={{ opacity: 1, y: 0 }} exit={{ opacity: 0, y: 24 }} transition={SLOW}>
              <LoadCodeSheet />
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
          onClick={() => (prevChapter ? goChapter(prevChapter) : goIndex(index - 1))}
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
          <button type="button" className="btn btn-primary" data-next="chapter" aria-label={`Next: ${chapterLabel(chapters, nextChapter)}`} onClick={() => nextChapterFrom(nextChapter)}>
            {/* a phone shares the bar with the estimate: the chapter name alone, cut with an ellipsis when long */}
            {/* a slim desktop footer (800 x 600) cut long names to "Next: Platters an…": there the name goes alone too */}
            <span className="next-label" data-long={chapterLabel(chapters, nextChapter).length >= 12 || undefined}>{phone ? '' : <span className="next-prefix">Next: </span>}{chapterLabel(chapters, nextChapter)}</span><IconChevronRight size={16} />
          </button>
        ) : (
          <button type="button" className="btn btn-primary" onClick={nextStep}>
            Next: {STEPS[index + 1].label}<IconChevronRight size={16} />
          </button>
        )}
      </footer>
    </aside>
  );
}
