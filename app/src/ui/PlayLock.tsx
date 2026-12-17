import type { ReactNode } from 'react';
import { useEffect } from 'react';
import { usePlay } from '../play/store';
import { useBuilder } from '../core/store';
import { useUi } from './uiState';

/**
 * Play mode is for playing: the step it wraps is shown but cannot be changed. One line at the top says why, with a
 * button back to Design. `inert` takes every press, drag and key away from the step below it.
 */
export function PlayLock({ children }: { children: ReactNode }) {
  const playing = usePlay((s) => s.enabled);
  useEffect(() => {
    if (!playing) return;
    // nothing can be added or edited while playing: close the add-a-part sheet and let go of the open part
    if (useUi.getState().catalogOpen) useUi.getState().closeSheets();
    const s = useBuilder.getState();
    if (s.selectedModuleId) s.select(null);
    if (s.selectedEngravingId) s.selectEngraving(null);
  }, [playing]);
  return (
    <>
      {playing && (
        <div className="play-lock-note" role="status">
          <p className="play-lock-text">You are in Play mode. Switch to Design to change things.</p>
          <button type="button" className="btn btn-small btn-primary" onClick={() => usePlay.getState().setEnabled(false)}>Switch to Design</button>
        </div>
      )}
      <div className="play-lock" data-locked={playing} inert={playing} aria-disabled={playing || undefined}>{children}</div>
    </>
  );
}
