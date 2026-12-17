import type { ReactNode } from 'react';
import { AnimatePresence, motion } from 'framer-motion';
import { useBuilder } from '../core/store';
import type { ViewMode } from '../core/store';
import { usePlay } from '../play/store';
import { Segmented } from './controls/Tiles';
import { showUndoToast } from './Toast';
import { removeComponent } from './uiState';
import {
  IconBack, IconDuplicate, IconFit, IconFront, IconMoon, IconOrbit, IconRedo, IconRotate, IconSun, IconTop,
  IconTrash, IconUndo,
} from './icons';

const VIEWS: Array<{ id: ViewMode; label: string; icon: ReactNode }> = [
  { id: 'orbit', label: 'Orbit', icon: <IconOrbit size={18} /> },
  { id: 'top', label: 'Top', icon: <IconTop size={18} /> },
  { id: 'front', label: 'Front', icon: <IconFront size={18} /> },
  { id: 'back', label: 'Back', icon: <IconBack size={18} /> },
];

function Tool({ label, onClick, disabled, danger, children }: {
  label: string; onClick(): void; disabled?: boolean; danger?: boolean; children: ReactNode;
}) {
  return (
    <button type="button" className="tool" data-danger={danger} aria-label={label} title={label} disabled={disabled} onClick={onClick}>
      {children}
    </button>
  );
}

export default function Toolbar() {
  const view = useBuilder((s) => s.view);
  const stage = useBuilder((s) => s.stage);
  const canUndo = useBuilder((s) => s.past.length > 0);
  const canRedo = useBuilder((s) => s.future.length > 0);
  const selected = useBuilder((s) => s.selectedModuleId);
  const playing = usePlay((s) => s.enabled);
  const a = useBuilder.getState();
  return (
    <motion.div className="toolbar" role="toolbar" aria-label="3D view" layout>
      <div className="tool-play">
        <Segmented
          id="play" label="Design or play" value={playing ? 'play' : 'design'}
          onChange={(v) => usePlay.getState().setEnabled(v === 'play')}
          options={[{ value: 'design', label: 'Design' }, { value: 'play', label: 'Play' }]}
        />
      </div>
      <span className="tool-sep tool-play-sep" aria-hidden="true" />
      <div className="tool-group" role="group" aria-label="Camera">
        {VIEWS.map((v) => (
          <button key={v.id} type="button" className="tool tool-view" aria-pressed={view === v.id} aria-label={`${v.label} view`} title={`${v.label} view`} onClick={() => a.setView(v.id)}>
            {v.icon}<span className="tool-text">{v.label}</span>
          </button>
        ))}
      </div>
      <span className="tool-sep" aria-hidden="true" />
      <Tool label="Fit to view" onClick={a.frame}><IconFit size={18} /></Tool>
      <Tool label={stage === 'studio' ? 'Switch to club lighting' : 'Switch to studio lighting'} onClick={() => a.setStage(stage === 'studio' ? 'club' : 'studio')}>
        {stage === 'studio' ? <IconSun size={18} /> : <IconMoon size={18} />}
        <span className="tool-text">{stage === 'studio' ? 'Studio' : 'Club'}</span>
      </Tool>
      <span className="tool-sep" aria-hidden="true" />
      <Tool label="Undo" disabled={!canUndo} onClick={a.undo}><IconUndo size={18} /></Tool>
      <Tool label="Redo" disabled={!canRedo} onClick={a.redo}><IconRedo size={18} /></Tool>
      <AnimatePresence initial={false}>
        {selected && !playing && (
          <motion.div
            key="selection" className="tool-group tool-selection" role="group" aria-label="Selected component"
            initial={{ opacity: 0, width: 0 }} animate={{ opacity: 1, width: 'auto' }} exit={{ opacity: 0, width: 0 }}
          >
            <span className="tool-sep" aria-hidden="true" />
            <Tool label="Rotate" onClick={() => a.rotateModule(selected)}><IconRotate size={18} /></Tool>
            <Tool label="Duplicate" onClick={() => a.duplicateModule(selected)}><IconDuplicate size={18} /></Tool>
            <Tool label="Delete" danger onClick={() => { removeComponent(selected); showUndoToast('Part removed'); }}><IconTrash size={18} /></Tool>
          </motion.div>
        )}
      </AnimatePresence>
    </motion.div>
  );
}
