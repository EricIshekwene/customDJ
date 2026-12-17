import { useEffect, useRef, useState } from 'react';
import { AnimatePresence, motion } from 'framer-motion';
import { useBuilder } from '../core/store';
import type { StepId } from '../core/store';
import { BuildCheckPill, IssuesDrawer } from './BuildCheck';
import CatalogSheet from './CatalogSheet';
import { Segmented } from './controls/Tiles';
import { IconChevronLeft, IconChevronRight, IconCopy } from './icons';
import PriceTicker from './PriceTicker';
import BaseStep from './steps/Base';
import ConnectStep from './steps/Connect';
import EngraveStep from './steps/Engrave';
import LayoutStep from './steps/Layout';
import LookStep from './steps/Look';
import ReviewStep from './steps/Review';
import { SLOW, useUi } from './uiState';

const STEPS: Array<{ id: StepId; label: string; view: () => React.JSX.Element }> = [
  { id: 'base', label: 'Base', view: BaseStep },
  { id: 'layout', label: 'Layout', view: LayoutStep },
  { id: 'look', label: 'Look', view: LookStep },
  { id: 'engrave', label: 'Engrave', view: EngraveStep },
  { id: 'system', label: 'Connect', view: ConnectStep },
  { id: 'review', label: 'Review', view: ReviewStep },
];

async function copyText(text: string): Promise<boolean> {
  try {
    await navigator.clipboard.writeText(text);
    return true;
  } catch {
    return false;
  }
}

export default function Panel() {
  const step = useBuilder((s) => s.step);
  const mode = useBuilder((s) => s.mode);
  const setStep = useBuilder((s) => s.setStep);
  const setMode = useBuilder((s) => s.setMode);
  const catalogOpen = useUi((s) => s.catalogOpen);
  const issuesOpen = useUi((s) => s.issuesOpen);
  const showToast = useUi((s) => s.showToast);

  const index = Math.max(0, STEPS.findIndex((s) => s.id === step));
  const [nav, setNav] = useState({ index, dir: 1 });
  if (nav.index !== index) setNav({ index, dir: index > nav.index ? 1 : -1 });
  const dir = nav.dir;
  const bodyRef = useRef<HTMLDivElement>(null);
  useEffect(() => {
    bodyRef.current?.scrollTo({ top: 0 });
    // below the desktop breakpoint the page itself scrolls, not the panel body
    if (window.scrollY > 0) window.scrollTo({ top: 0 });
  }, [index]);

  const StepView = STEPS[index].view;
  const isLast = index === STEPS.length - 1;

  const copyBuild = async () => {
    const ok = await copyText(JSON.stringify(useBuilder.getState().build));
    showToast(ok ? 'Build code copied to the clipboard' : 'Could not reach the clipboard. Copy was blocked by the browser.');
  };

  return (
    <aside className="panel" aria-label="Options">
      <header className="panel-head">
        <div className="panel-top">
          <Segmented
            id="mode" label="Detail level" value={mode} onChange={setMode}
            options={[{ value: 'simple', label: 'Simple' }, { value: 'advanced', label: 'Advanced' }]}
          />
          <div className="panel-status">
            <BuildCheckPill />
            <PriceTicker />
          </div>
        </div>
        <nav className="tabs" aria-label="Steps">
          {STEPS.map((s, i) => (
            <button key={s.id} type="button" className="tab" aria-current={s.id === step ? 'step' : undefined} onClick={() => setStep(s.id)}>
              <span className="tab-index num">{i + 1}</span>{s.label}
              {s.id === step && <motion.span layoutId="tab-underline" className="tab-underline" />}
            </button>
          ))}
        </nav>
      </header>

      <div className="panel-body" ref={bodyRef}>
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

      <footer className="panel-foot">
        <button type="button" className="btn btn-quiet" disabled={index === 0} onClick={() => setStep(STEPS[index - 1].id)}>
          <IconChevronLeft size={16} />Back
        </button>
        {isLast ? (
          <button type="button" className="btn btn-primary" onClick={copyBuild}><IconCopy size={16} />Copy build code</button>
        ) : (
          <button type="button" className="btn btn-primary" onClick={() => setStep(STEPS[index + 1].id)}>
            Next: {STEPS[index + 1].label}<IconChevronRight size={16} />
          </button>
        )}
      </footer>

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
    </aside>
  );
}
