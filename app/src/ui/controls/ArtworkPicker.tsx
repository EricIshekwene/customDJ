/**
 * Round 11 (D9): pick your own picture. Mobbin slots ART.pick (Klaviyo "Select image" drop box) and ART.picked
 * (Dribbble image inspector: the picture on a grey well, Change and Remove) in session/DESIGN-REFS.md.
 *
 * Empty: a grey drop box with one button that opens the real file chooser (the box also takes a dropped file).
 * Picked: the picture on a checkerboard well, its name and size, Change and Remove. A picture that is not on this
 * device (a build code from elsewhere, cleared browser data) says so and offers "Pick the picture again".
 * Everything stays on this device (core/artwork.ts); nothing is uploaded.
 */
import { useEffect, useId, useRef, useState } from 'react';
import type { DragEvent } from 'react';
import { ART_ACCEPT, ART_VISIT_ONLY, artIdsOf, artKeptWhere, forgetUnusedArtwork, pickArtwork, useArtwork, useArtworkStatus } from '../../core/artwork';
import { useBuilder } from '../../core/store';
import type { LoadedArt } from '../../core/artwork';

function PictureGlyph() {
  return (
    <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.6" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
      <rect x="3" y="4" width="18" height="16" rx="3" />
      <circle cx="9" cy="10" r="1.8" />
      <path d="M4 18l5-5 4 4 3-3 4 4" />
    </svg>
  );
}

/**
 * Opens the file chooser for a picture. Call it straight from a tap or click handler (R6-15: a chooser opened later,
 * from an effect, is refused by some browsers). Resolves with the file, or null when the chooser closed without one.
 */
export function openArtFile(): Promise<File | null> {
  return new Promise((resolve) => {
    if (typeof document === 'undefined') { resolve(null); return; }
    const input = document.createElement('input');
    input.type = 'file'; input.accept = ART_ACCEPT; input.className = 'art-input'; input.tabIndex = -1;
    input.setAttribute('aria-hidden', 'true');
    input.dataset.artInput = 'chooser';
    let done = false;
    const finish = (f: File | null): void => { if (done) return; done = true; input.remove(); resolve(f); };
    input.addEventListener('change', () => finish(input.files?.[0] ?? null));
    input.addEventListener('cancel', () => finish(null));
    document.body.appendChild(input);
    try { input.click(); } catch { finish(null); }
  });
}

/**
 * R6-11: takes every picture off this device that this build (and its undo steps) does not use. Resolves with plain
 * words for the person.
 */
export async function forgetOtherPictures(): Promise<string> {
  const s = useBuilder.getState();
  const keep = [s.build, ...s.past, ...s.future].flatMap((b) => artIdsOf(b));
  const n = await forgetUnusedArtwork(keep);
  return n === 0 ? 'No other pictures are kept on this device.' : `${n === 1 ? '1 picture' : `${n} pictures`} this build does not use ${n === 1 ? 'was' : 'were'} taken off this device.`;
}

/** the picture drawn into a small canvas (no data URL, no markup) */
export function ArtThumb({ art, className }: { art: LoadedArt; className?: string }) {
  const ref = useRef<HTMLCanvasElement>(null);
  useEffect(() => {
    const c = ref.current;
    if (!c) return;
    const max = 160;
    const k = Math.min(1, max / Math.max(art.w, art.h));
    c.width = Math.max(1, Math.round(art.w * k * 2)); c.height = Math.max(1, Math.round(art.h * k * 2));
    const ctx = c.getContext('2d');
    if (!ctx) return;
    ctx.clearRect(0, 0, c.width, c.height);
    ctx.imageSmoothingQuality = 'high';
    ctx.drawImage(art.image, 0, 0, c.width, c.height);
  }, [art]);
  return <canvas ref={ref} className={className ?? 'art-thumb'} role="img" aria-label={`Your picture, ${art.name}`} />;
}

export function ArtworkPicker({ value, label, onPick, onRemove, note, incoming }: {
  /** the picture id in use, if any */
  value?: string;
  /** what the picture is for, read out with the buttons: "skin picture", "logo" */
  label: string;
  onPick(art: LoadedArt): void;
  onRemove?(): void;
  /** one grey line under the picker */
  note?: string;
  /** a file the parent got from `openArtFile()` (its own tap opened the chooser): taken like a picked one */
  incoming?: File | null;
}) {
  const inputId = useId();
  const input = useRef<HTMLInputElement>(null);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState('');
  const [over, setOver] = useState(false);
  const [forgot, setForgot] = useState('');
  const status = useArtworkStatus(value);
  const art = useArtwork(value);
  const choose = (): void => { setError(''); input.current?.click(); };

  const take = async (file: File | undefined | null): Promise<void> => {
    if (!file) return;
    setBusy(true); setError('');
    const r = await pickArtwork(file);
    setBusy(false);
    if (r.ok) onPick(r.art);
    else setError(r.message);
  };
  useEffect(() => { if (incoming) void take(incoming); }, [incoming]); // eslint-disable-line react-hooks/exhaustive-deps
  // R6-5: a picture the browser would not let the builder save is said to be kept for this visit only
  const visitOnly = artKeptWhere(value) === 'visit';
  const drop = (e: DragEvent): void => { e.preventDefault(); setOver(false); void take(e.dataTransfer.files?.[0]); };
  const dragOver = (e: DragEvent): void => { e.preventDefault(); if (!over) setOver(true); };

  const fileInput = (
    <input
      ref={input} id={inputId} type="file" accept={ART_ACCEPT} className="art-input" tabIndex={-1} aria-hidden="true"
      data-art-input={label}
      onChange={(e) => { const f = e.target.files?.[0]; e.target.value = ''; void take(f); }}
    />
  );
  const foot = visitOnly
    ? <p className="art-note art-note-warn" role="status">{ART_VISIT_ONLY}</p>
    : <p className="art-note">{note ?? 'Your picture stays on this device. A build code does not carry it.'}</p>;
  const err = error ? <p className="art-error" role="alert">{error}</p> : null;

  if (!value) {
    return (
      <div className="art-picker">
        {fileInput}
        <div className="art-drop" data-over={over} data-busy={busy} onDragOver={dragOver} onDragLeave={() => setOver(false)} onDrop={drop}>
          <span className="art-drop-glyph"><PictureGlyph /></span>
          <span className="art-drop-title">{busy ? 'Opening your picture…' : 'Choose a picture'}</span>
          <span className="art-drop-hint">PNG, JPEG, WebP or SVG, up to 10 MB. Or drop it here.</span>
          <button type="button" className="btn btn-small btn-fill" disabled={busy} onClick={choose} aria-label={`Choose a picture for the ${label}`}>Choose a file</button>
        </div>
        {err}
        {foot}
      </div>
    );
  }

  const missing = status === 'missing';
  return (
    <div className="art-picker">
      {fileInput}
      <div className="art-card" data-missing={missing} data-over={over} onDragOver={dragOver} onDragLeave={() => setOver(false)} onDrop={drop}>
        <div className="art-well" data-empty={!art}>
          {art ? <ArtThumb art={art} /> : <span className="art-drop-glyph"><PictureGlyph /></span>}
        </div>
        <div className="art-card-text">
          <span className="art-card-name">{art ? art.name : missing ? 'Picture not on this device' : 'Loading your picture…'}</span>
          <span className="art-card-meta num">
            {art ? `${art.w} × ${art.h} px${art.alpha ? ' · see-through parts kept' : ''}` : missing ? 'It was picked on another device or the browser data was cleared. The plain look shows until you pick it again.' : ''}
          </span>
          <div className="art-card-actions">
            <button type="button" className={missing ? 'btn btn-small btn-primary' : 'btn btn-small btn-fill'} disabled={busy} onClick={choose} aria-label={missing ? `Pick the picture again for the ${label}` : `Change the picture for the ${label}`}>
              {busy ? 'Opening…' : missing ? 'Pick the picture again' : 'Change'}
            </button>
            {onRemove && <button type="button" className="btn btn-small btn-quiet" disabled={busy} onClick={onRemove} aria-label={`Remove the picture from the ${label}`}>Remove</button>}
          </div>
        </div>
      </div>
      {err}
      {foot}
      <p className="art-forget">
        <button type="button" className="link-btn" onClick={() => { void forgetOtherPictures().then(setForgot); }}>Forget pictures this build does not use</button>
        {forgot && <span className="art-forget-done" role="status"> {forgot}</span>}
      </p>
    </div>
  );
}
