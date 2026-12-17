import { useState } from 'react';
import type { ReactNode } from 'react';
import { AnimatePresence, motion } from 'framer-motion';
import { useBuilder } from '../../core/store';
import { TEMPLATES } from '../../core/templates';
import type { BaseKind } from '../../core/types';
import { Section } from '../controls/Section';
import { ArtController, ArtMixer, ArtPlayer } from '../icons';

const BASES: Array<{ id: BaseKind; name: string; blurb: string; art: ReactNode }> = [
  { id: 'controller', name: 'Controller', blurb: 'All-in-one surface for laptop or tablet DJing', art: <ArtController className="base-art" /> },
  { id: 'player', name: 'Player', blurb: 'Club-style media player, one deck', art: <ArtPlayer className="base-art" /> },
  { id: 'mixer', name: 'Mixer', blurb: 'The centre of a modular setup', art: <ArtMixer className="base-art" /> },
];

interface Pending { base: BaseKind; templateId?: string; label: string }

export default function BaseStep() {
  const base = useBuilder((s) => s.build.base);
  const templateId = useBuilder((s) => s.build.templateId);
  const modified = useBuilder((s) => s.past.length > 0);
  const newBuild = useBuilder((s) => s.newBuild);
  const [pending, setPending] = useState<Pending | null>(null);

  const start = (next: Pending) => {
    if (modified) setPending(next);
    else newBuild(next.base, next.templateId);
  };
  const templates = TEMPLATES.filter((t) => t.base === base);

  return (
    <>
      <div className="step-intro">
        <h2 className="step-title">Choose your base</h2>
        <p className="step-sub">Start from a kind of gear. Every component can go on any base.</p>
      </div>

      <div className="base-cards" role="group" aria-label="Base">
        {BASES.map((b) => (
          <button
            key={b.id} type="button" className="base-card" aria-pressed={b.id === base}
            onClick={() => { if (b.id !== base) start({ base: b.id, label: `a new ${b.name.toLowerCase()}` }); }}
          >
            {b.art}
            <span className="base-name">{b.name}</span>
            <span className="base-blurb">{b.blurb}</span>
          </button>
        ))}
      </div>

      <AnimatePresence initial={false}>
        {pending && (
          <motion.div className="confirm" role="alertdialog" aria-label="Replace current build" initial={{ height: 0, opacity: 0 }} animate={{ height: 'auto', opacity: 1 }} exit={{ height: 0, opacity: 0 }}>
            <div className="confirm-inner">
              <div>
                <p className="confirm-title">Replace your current build?</p>
                <p className="confirm-text">Starting {pending.label} clears the layout you have now. You can undo it afterwards.</p>
              </div>
              <div className="button-row">
                <button type="button" className="btn btn-small btn-fill" onClick={() => setPending(null)}>Keep my build</button>
                <button type="button" className="btn btn-small btn-primary" onClick={() => { newBuild(pending.base, pending.templateId); setPending(null); }}>Replace</button>
              </div>
            </div>
          </motion.div>
        )}
      </AnimatePresence>

      {templates.length > 0 && (
        <Section title="Starting points" hint="Pick a layout to begin with, then change anything.">
          <div className="tiles" id="starting-points" style={{ ['--cols' as string]: 2 }}>
            {templates.map((t) => (
              <button
                key={t.id} type="button" className="tile" aria-pressed={t.id === templateId}
                onClick={() => start({ base, templateId: t.id, label: `from “${t.name}”` })}
              >
                <span className="tile-label">{t.name}</span>
                <span className="tile-hint">{t.blurb}</span>
              </button>
            ))}
          </div>
        </Section>
      )}
    </>
  );
}
