import { useState } from 'react';
import { useBuilder } from '../core/store';
import { missingArtNotes, parseBuildCode } from './buildCode';
import { showUndoToast } from './Toast';
import { useUi } from './uiState';

/**
 * UI16 (SF-5, P3): ONE way to load a build code, used by the Start step, Review's "Save and share" card and the
 * search palette ("Load a build code"). Every path says what the store changed to make the build fit AND which of
 * the build's pictures this device does not have (it used to say only "Build loaded").
 */
export type LoadResult = { ok: true; notes: string[] } | { ok: false; error: string };

export async function loadBuildCodeText(text: string): Promise<LoadResult> {
  const result = parseBuildCode(text);
  if (!result.ok) return { ok: false, error: result.message };
  const before = useBuilder.getState().build;
  const returned: unknown = useBuilder.getState().loadBuild(result.build);
  const state = useBuilder.getState();
  const reported: unknown = Array.isArray(returned) ? returned : state.loadNotes;
  const fit = [...new Set(Array.isArray(reported) ? reported.filter((n): n is string => typeof n === 'string' && n.trim().length > 0) : [])];
  if (state.build === before) return { ok: false, error: fit[0] ?? 'This code could not be opened. Copy the whole code and paste it again.' };
  // a picture this device does not have shows the plain skin or the text: said in the toast and in the notes
  const art = await missingArtNotes(useBuilder.getState().build);
  const notes = [...new Set([...fit, ...art])];
  const head = fit.length ? `Build loaded with ${fit.length} ${fit.length === 1 ? 'change' : 'changes'} to make it fit.` : 'Build loaded.';
  const pics = art.length ? ` ${art.length === 1 ? 'Its picture is' : 'Its pictures are'} not on this device, so the plain version shows.` : '';
  showUndoToast(`${head}${pics} Undo brings back the one you had.`, true);
  return { ok: true, notes };
}

/** The paste field with Load and Cancel, and the notes after a load. `onDone` closes the surrounding sheet. */
export function LoadCodeForm({ onDone, autoFocus = true }: { onDone?: () => void; autoFocus?: boolean }) {
  const [text, setText] = useState('');
  const [error, setError] = useState('');
  const [busy, setBusy] = useState(false);
  const notes = useUi((s) => s.loadNotes);
  const load = async (): Promise<void> => {
    setBusy(true);
    const r = await loadBuildCodeText(text);
    setBusy(false);
    if (!r.ok) { setError(r.error); return; }
    setText('');
    useUi.getState().setLoadNotes(r.notes);
    onDone?.();
  };
  return (
    <div className="load-inner">
      <label className="load-label" htmlFor="build-code">Paste a build code</label>
      <textarea
        id="build-code" className="load-text" rows={4} spellCheck={false} autoFocus={autoFocus} value={text} placeholder="Paste the code here"
        aria-invalid={error ? true : undefined} aria-describedby={error ? 'build-code-error' : undefined}
        onChange={(e) => { setText(e.target.value); if (error) setError(''); }}
      />
      {error && <p id="build-code-error" className="load-error" role="alert">{error}</p>}
      <p className="load-note">Loading replaces the build you have now. You can undo it afterwards.</p>
      <div className="button-row">
        <button type="button" className="btn btn-small btn-primary" disabled={busy || !text.trim()} onClick={() => void load()}>Load build</button>
        {onDone && <button type="button" className="btn btn-small btn-fill" onClick={onDone}>Cancel</button>}
      </div>
      {notes.length > 0 && !onDone && <LoadNotes />}
    </div>
  );
}

/** What the last load changed or could not bring along, until the person says "Got it". */
export function LoadNotes() {
  const notes = useUi((s) => s.loadNotes);
  if (!notes.length) return null;
  return (
    <div className="load-changes" role="status">
      <p className="load-changes-title">What changed when the code was loaded:</p>
      <ul>{notes.map((c) => <li key={c}>{c}</li>)}</ul>
      <button type="button" className="link" onClick={() => useUi.getState().setLoadNotes([])}>Got it</button>
    </div>
  );
}

/** The sheet over the panel that search (and Start) open: one field, one button. */
export function LoadCodeSheet() {
  const close = () => useUi.getState().setLoadOpen(false);
  return (
    <div className="load-code-sheet" role="dialog" aria-label="Load a build code">
      <header className="sheet-head">
        <div>
          <h2 className="sheet-title">Load a build code</h2>
          <p className="sheet-sub">Your whole design fits in a piece of text. Paste it to pick up where you left off.</p>
        </div>
        <button type="button" className="btn btn-small btn-fill" onClick={close}>Close</button>
      </header>
      <LoadCodeForm onDone={close} />
    </div>
  );
}
