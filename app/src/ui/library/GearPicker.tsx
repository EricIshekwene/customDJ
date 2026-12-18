import { useEffect, useMemo, useRef, useState } from 'react';
import { createPortal } from 'react-dom';
import type { KeyboardEvent } from 'react';
import { LIBRARY_DISCLAIMER, buildFromLibrary, loadLibrary, searchLibrary, searchLibraryDetailed } from '../../core/library';
import type { LibCategory, LibraryEntry } from '../../core/library';
import { useBuilder } from '../../core/store';
import type { Build } from '../../core/types';
import { Dropdown } from '../controls/Inputs';
import { IconAlert, IconClose, IconSearch } from '../icons';
import { showUndoToast } from '../Toast';
import { PHONE_QUERY, useUi } from '../uiState';
import { isUntouched } from '../steps/Base';
import { ESTIMATE_ORIGIN_NOTE, gearMeta, gearTitle, plural } from './format';

/** How many rows show at first, and how many each "Show more" adds. */
const FIRST = 8;
const MORE = 24;
/** Typing settles for this long before the list is searched again. */
const DEBOUNCE_MS = 120;

type ChipId = 'all' | 'controller' | 'all-in-one' | 'mixer' | 'player' | 'turntable' | 'pads' | 'effects' | 'other';
const CHIPS: Array<{ id: ChipId; label: string; cats: LibCategory[] | null }> = [
  { id: 'all', label: 'All', cats: null },
  { id: 'controller', label: 'Controllers', cats: ['controller'] },
  { id: 'all-in-one', label: 'All-in-one', cats: ['all-in-one'] },
  { id: 'mixer', label: 'Mixers', cats: ['mixer'] },
  { id: 'player', label: 'Players', cats: ['player'] },
  { id: 'turntable', label: 'Turntables', cats: ['turntable'] },
  { id: 'pads', label: 'Pads', cats: ['pads'] },
  { id: 'effects', label: 'Effects', cats: ['effects'] },
  { id: 'other', label: 'Other', cats: ['other', 'modular'] },
];
const inChip = (e: LibraryEntry, chip: ChipId): boolean => {
  const cats = CHIPS.find((c) => c.id === chip)?.cats;
  return !cats || cats.includes(e.category);
};

/** Quick picks above the search, in this order. An id the list does not have is skipped. */
const POPULAR = [
  'rane-performer', 'pioneer-dj-ddj-flx4', 'pioneer-dj-ddj-flx10', 'pioneer-dj-cdj-3000',
  'pioneer-dj-djm-900nxs2', 'technics-sl-1200mk7', 'pioneer-dj-ddj-rev7', 'alphatheta-xdj-az',
];
/** Laid out by hand from reference top views. The field is optional and newer than some data files. */
const isHandLaid = (e: LibraryEntry): boolean => (e as { handLaid?: unknown }).handLaid === true;

/**
 * How closely a layout follows the real unit. Every row has one of three (user test R7-6: 121 rows had none and nobody
 * could tell what that meant). The same words are in the key above the list.
 */
const QUALITY = {
  hand: { label: 'Hand-laid', key: 'follows the real top view', title: 'Laid out by hand to follow the real unit' },
  detailed: { label: 'Detailed', key: 'every control, our own layout', title: 'Every control the real unit has, placed by our layout rules' },
  approximate: { label: 'Approximate', key: 'close, a few controls stand in', title: 'Close to the real unit: a few controls we do not have yet stand in for the real ones' },
} as const;
const qualityOf = (e: LibraryEntry): keyof typeof QUALITY => (isHandLaid(e) ? 'hand' : e.fidelity === 'detailed' ? 'detailed' : 'approximate');
function QualityBadge({ e }: { e: LibraryEntry }) {
  const q = qualityOf(e);
  return <span className={`gear-badge gear-badge-${q}`} title={QUALITY[q].title}>{QUALITY[q].label}</span>;
}
/** One line that says what the badges mean (Featurebase status key: the mark, then its meaning). */
function BadgeKey() {
  return (
    <p className="gear-key" aria-label="What the badges mean">
      {(Object.keys(QUALITY) as Array<keyof typeof QUALITY>).map((q) => (
        <span key={q} className="gear-key-item"><span className={`gear-badge gear-badge-${q}`}>{QUALITY[q].label}</span>{QUALITY[q].key}</span>
      ))}
    </p>
  );
}

/* The list is fetched once per session and shared by every mount of the Base step. */
type Loaded = { state: 'loading' } | { state: 'ready'; list: LibraryEntry[] } | { state: 'error' } | { state: 'empty' };
let cached: LibraryEntry[] | null = null;
/** An empty answer is asked for again this many times, this far apart, before the panel says so and offers "Try again". */
const EMPTY_TRIES = 3;
const EMPTY_WAIT_MS = 1500;
/** A list that has not arrived after this long is treated as failed: never an endless "loading". */
const LOAD_TIMEOUT_MS = 15000;

function useLibrary(): Loaded & { retry(): void } {
  const [loaded, setLoaded] = useState<Loaded>(() => (cached ? { state: 'ready', list: cached } : { state: 'loading' }));
  const [attempt, setAttempt] = useState(0);
  useEffect(() => {
    if (cached) return;
    let alive = true;
    let timer = 0;
    let tries = 0;
    const giveUp = window.setTimeout(() => { if (alive && !cached) { alive = false; setLoaded({ state: 'error' }); } }, LOAD_TIMEOUT_MS);
    const run = () => {
      let asked: Promise<LibraryEntry[]>;
      try { asked = loadLibrary(); } catch (e) { asked = Promise.reject(e); }
      asked.then((list) => {
        if (!alive) return;
        if (Array.isArray(list) && list.length > 0) { cached = list; window.clearTimeout(giveUp); setLoaded({ state: 'ready', list }); return; }
        // an empty list: the data may not be there yet. Ask again a few times, then say so with a way to try again.
        tries += 1;
        if (tries < EMPTY_TRIES) timer = window.setTimeout(run, EMPTY_WAIT_MS);
        else { window.clearTimeout(giveUp); setLoaded({ state: 'empty' }); }
      }).catch(() => { if (alive) { window.clearTimeout(giveUp); setLoaded({ state: 'error' }); } });
    };
    run();
    return () => { alive = false; window.clearTimeout(timer); window.clearTimeout(giveUp); };
  }, [attempt]);
  return { ...loaded, retry: () => { setLoaded({ state: 'loading' }); setAttempt((n) => n + 1); } };
}

/** What the person searched for and how far they got, kept for the session: leaving the Base step and coming back loses nothing. */
let kept: { text: string; chip: ChipId; brand: string; shown: number } = { text: '', chip: 'all', brand: '', shown: FIRST };

/** Replaces the build as one undoable step. Falls back to loadBuild on a store without startFrom. */
function startFromBuild(build: Build): void {
  const store = useBuilder.getState();
  const startFrom = (store as { startFrom?: (b: Build) => void }).startFrom;
  if (typeof startFrom === 'function') startFrom(build);
  else store.loadBuild(build);
}

/** The name of the build that a load would replace, as the stage title shows it. */
function lostName(): string {
  const b = useBuilder.getState().build;
  return (b.name || '').trim() || 'your build';
}

/** The element that scrolls the step: the panel body on a desktop, the page on a phone. */
function scrollParent(el: HTMLElement): { scrollBy(x: number, y: number): void } {
  for (let p = el.parentElement; p; p = p.parentElement) {
    const flow = getComputedStyle(p).overflowY;
    if ((flow === 'auto' || flow === 'scroll') && p.scrollHeight > p.clientHeight + 1) return p;
  }
  return window;
}

export function GearPicker({ onLoaded }: { /** called after a unit became the current build */ onLoaded?(): void }) {
  const lib = useLibrary();
  const currentId = useBuilder((s) => s.build.inspiredBy?.id);
  const credit = useBuilder((s) => s.build.inspiredBy);
  const [text, setText] = useState(kept.text);
  const [query, setQuery] = useState(kept.text.trim());
  const [chip, setChip] = useState<ChipId>(kept.chip);
  const [brand, setBrand] = useState(kept.brand);
  const [shown, setShown] = useState(kept.shown);
  useEffect(() => { kept = { text, chip, brand, shown }; }, [text, chip, brand, shown]);
  const [busy, setBusy] = useState<string | null>(null);
  const [failed, setFailed] = useState<string | null>(null);
  const inputRef = useRef<HTMLInputElement>(null);
  const listRef = useRef<HTMLDivElement>(null);
  const alive = useRef(true);
  useEffect(() => { alive.current = true; return () => { alive.current = false; }; }, []);

  useEffect(() => {
    const next = text.trim();
    if (next === query) return;
    const t = window.setTimeout(() => { setQuery(next); setShown(FIRST); }, DEBOUNCE_MS);
    return () => window.clearTimeout(t);
  }, [text, query]);

  const list = lib.state === 'ready' ? lib.list : null;
  const brands = useMemo(() => {
    const names = new Map<string, number>();
    for (const e of list ?? []) names.set(e.brand, (names.get(e.brand) ?? 0) + 1);
    return [...names.entries()].sort((a, b) => a[0].localeCompare(b[0]));
  }, [list]);
  /** everything that matches the words and the brand, before the category chip */
  const detailed = useMemo(
    () => (list ? searchLibraryDetailed(list, query, brand ? { brand } : undefined) : null),
    [list, query, brand],
  );
  const matched = detailed?.entries ?? [];
  /** the typed text has no letters or digits we can search for (symbols, or a script the list is not written in) */
  const unsearchable = detailed?.empty === 'unsearchable';
  const counts = useMemo(() => {
    const c = {} as Record<ChipId, number>;
    for (const ch of CHIPS) c[ch.id] = ch.cats ? matched.filter((e) => inChip(e, ch.id)).length : matched.length;
    return c;
  }, [matched]);
  const results = useMemo(() => {
    const inKind = chip === 'all' ? matched : matched.filter((e) => inChip(e, chip));
    // nothing typed: the units laid out by hand lead the list (the order inside each group stays as it was)
    if (query) return inKind;
    return [...inKind.filter(isHandLaid), ...inKind.filter((e) => !isHandLaid(e))];
  }, [matched, chip, query]);
  const popular = useMemo(() => {
    const byId = new Map((list ?? []).map((e) => [e.id, e] as const));
    return POPULAR.map((id) => byId.get(id)).filter((e): e is LibraryEntry => !!e);
  }, [list]);
  const visible = results.slice(0, shown);
  const filtered = chip !== 'all' || brand !== '';
  /** matches for the words alone, counted only when the filters leave nothing */
  const anywhere = useMemo(
    () => (list && filtered && results.length === 0 ? searchLibrary(list, query).length : 0),
    [list, filtered, results.length, query],
  );

  const clear = () => { setText(''); setQuery(''); setShown(FIRST); inputRef.current?.focus(); };
  const showAll = () => { setChip('all'); setBrand(''); setShown(FIRST); };

  /** A row or a quick pick was tapped: ask first when the build on screen has changes that would be lost. */
  const [pending, setPending] = useState<LibraryEntry | null>(null);
  const keepRef = useRef<HTMLButtonElement>(null);
  const askedFrom = useRef<HTMLElement | null>(null);
  const pick = (e: LibraryEntry) => {
    if (busy) return;
    if (isUntouched(useBuilder.getState().build)) { void load(e); return; }
    askedFrom.current = document.activeElement instanceof HTMLElement ? document.activeElement : null;
    setPending(e);
  };
  const keep = () => { setPending(null); askedFrom.current?.focus(); };
  useEffect(() => {
    if (!pending) return;
    keepRef.current?.focus();
    const onKey = (ev: globalThis.KeyboardEvent) => {
      if (ev.key === 'Escape') { ev.preventDefault(); ev.stopPropagation(); keep(); }
      // two buttons: Tab goes back and forth between them and never leaves the question
      else if (ev.key === 'Tab') {
        const buttons = Array.from(document.querySelectorAll<HTMLButtonElement>('.gear-confirm button'));
        if (buttons.length === 0) return;
        ev.preventDefault();
        const at = buttons.indexOf(document.activeElement as HTMLButtonElement);
        buttons[(at + (ev.shiftKey ? buttons.length - 1 : 1)) % buttons.length]?.focus();
      }
    };
    window.addEventListener('keydown', onKey, true);
    return () => window.removeEventListener('keydown', onKey, true);
  }, [pending]);

  const load = async (e: LibraryEntry) => {
    if (busy) return;
    setBusy(e.id);
    setFailed(null);
    try {
      const build = await buildFromLibrary(e.id);
      // the new build can change what sits above the list (another base, other starting points):
      // keep the tapped row where it was on screen
      const row = (): HTMLElement | null => listRef.current?.querySelector<HTMLElement>(`.gear-row[data-id="${CSS.escape(e.id)}"]`) ?? null;
      const before = row()?.getBoundingClientRect().top;
      startFromBuild(build);
      onLoaded?.();
      // phone: the list is long, so the model is a slim strip (or out of view) by the time a row is tapped.
      // Bring it back to full size and into view, so the unit that was just picked is what the person sees.
      const phone = typeof window !== 'undefined' && window.matchMedia(PHONE_QUERY).matches;
      if (phone) {
        useUi.getState().expandStage();
        document.querySelector('.stage')?.scrollIntoView({ block: 'start', behavior: 'smooth' });
      }
      // say so once the new model has drawn: on a slow device the 3D view takes a moment, and the toast's
      // few seconds with Undo should not be spent behind that
      const loaded = useBuilder.getState().build;
      const say = () => { if (useBuilder.getState().build === loaded) showUndoToast(`Started from a layout in the style of ${gearTitle(e)}`, true); };
      requestAnimationFrame(() => requestAnimationFrame(say));
      if (before !== undefined) {
        const hold = () => {
          const el = row();
          if (!el) return;
          const delta = el.getBoundingClientRect().top - before;
          if (Math.abs(delta) >= 1) scrollParent(el).scrollBy(0, delta);
        };
        await Promise.resolve();
        hold();
        requestAnimationFrame(hold);
        // the phone model grows back over about 280ms: keep the row under the finger once it has
        if (phone) window.setTimeout(hold, 320);
      }
    } catch {
      if (alive.current) setFailed(e.id);
    } finally {
      if (alive.current) setBusy(null);
    }
  };

  /** Arrow keys walk the rows; the first row is one ArrowDown away from the search field. */
  const rows = (): HTMLButtonElement[] => Array.from(listRef.current?.querySelectorAll<HTMLButtonElement>('.gear-row') ?? []);
  const onListKey = (ev: KeyboardEvent<HTMLDivElement>) => {
    if (ev.key !== 'ArrowDown' && ev.key !== 'ArrowUp') return;
    const all = rows();
    const at = all.indexOf(document.activeElement as HTMLButtonElement);
    if (at < 0) return;
    ev.preventDefault();
    if (ev.key === 'ArrowUp' && at === 0) inputRef.current?.focus();
    else all[Math.min(all.length - 1, Math.max(0, at + (ev.key === 'ArrowDown' ? 1 : -1)))]?.focus();
  };
  const onSearchKey = (ev: KeyboardEvent<HTMLInputElement>) => {
    if (ev.key === 'ArrowDown') { const first = rows()[0]; if (first) { ev.preventDefault(); first.focus(); } }
    else if (ev.key === 'Escape' && text) { ev.preventDefault(); ev.stopPropagation(); clear(); }
  };

  const ready = !!list && list.length > 0;
  const countLine = !ready ? '' : (query || filtered)
    ? plural(results.length, 'match', 'matches')
    : `${results.length} units`;

  return (
    <div className="gear" data-ready={ready}>
      {popular.length > 0 && (
        <div className="gear-popular" role="group" aria-label="Popular layouts, in the style of">
          <span className="gear-popular-label">Popular layouts, in the style of</span>
          <div className="gear-popular-row">
            {popular.map((e) => (
              <button
                key={e.id} type="button" className="chip gear-pop" aria-pressed={e.id === currentId} data-busy={busy === e.id || undefined}
                aria-label={`Start from ${gearTitle(e)}`} title={`${gearTitle(e)}${gearMeta(e) ? ` · ${gearMeta(e)}` : ''}`}
                onClick={() => pick(e)}
              >
                {e.model}
              </button>
            ))}
          </div>
        </div>
      )}
      <label className="search gear-search">
        <IconSearch size={18} />
        <span className="sr-only">Search real gear</span>
        <input
          ref={inputRef} type="search" placeholder="Search by maker or model" value={text} autoComplete="off" spellCheck={false} enterKeyHint="search"
          onChange={(ev) => setText(ev.target.value)} onKeyDown={onSearchKey}
        />
        {text && (
          <button type="button" className="search-clear" aria-label="Clear search" onClick={clear}><IconClose size={14} /></button>
        )}
      </label>
      {/* seen before the first row: what these layouts are, and that no brand is involved */}
      <p className="gear-disclaimer gear-disclaimer-top">{LIBRARY_DISCLAIMER}</p>

      <div className="gear-chips" role="group" aria-label="Kind of gear">
        {CHIPS.map((c) => (
          <button
            key={c.id} type="button" className="chip gear-chip" aria-pressed={chip === c.id} data-none={ready && counts[c.id] === 0}
            onClick={() => { setChip(c.id); setShown(FIRST); }}
          >
            {c.label}
            <span className="gear-chip-count num" aria-label={ready ? `${counts[c.id]} units` : undefined}>{ready ? counts[c.id] : ''}</span>
          </button>
        ))}
      </div>

      <div className="gear-bar">
        <p className="gear-count num" role="status" aria-live="polite">{countLine}</p>
        <Dropdown
          label="Maker" value={brand}
          options={[{ value: '', label: 'All makers' }, ...brands.map(([b, n]) => ({ value: b, label: `${b} (${n})` }))]}
          onChange={(v) => { setBrand(v); setShown(FIRST); }}
        />
      </div>

      <div className="gear-results" ref={listRef} onKeyDown={onListKey} aria-busy={lib.state === 'loading'}>
        {lib.state === 'error' && (
          <div className="gear-empty" role="alert">
            <span className="gear-empty-icon"><IconAlert size={20} /></span>
            <p className="gear-empty-title">The gear list could not be loaded</p>
            <p className="gear-empty-sub">Check your connection and try again. Our own starting points above still work.</p>
            <button type="button" className="btn btn-small btn-fill" onClick={lib.retry}>Try again</button>
          </div>
        )}
        {lib.state === 'empty' && (
          <div className="gear-empty" role="alert">
            <span className="gear-empty-icon"><IconAlert size={20} /></span>
            <p className="gear-empty-title">The gear list came back empty</p>
            <p className="gear-empty-sub">Nothing is wrong with your build. Try again, or use our own starting points above.</p>
            <button type="button" className="btn btn-small btn-fill" onClick={lib.retry}>Try again</button>
          </div>
        )}
        {lib.state === 'loading' && (
          <div className="gear-empty" role="status">
            <span className="gear-spinner gear-spinner-l" aria-hidden="true" />
            <p className="gear-empty-title">The gear list is loading</p>
            <p className="gear-empty-sub">It shows up here in a moment.</p>
          </div>
        )}
        {ready && results.length > 0 && <BadgeKey />}
        {ready && results.length > 0 && <p className="gear-list-head" id="gear-list-head">Layouts in the style of:</p>}
        {ready && results.length === 0 && (
          <div className="gear-empty" role="status">
            <span className="gear-empty-icon"><IconSearch size={20} /></span>
            <p className="gear-empty-title">{unsearchable ? 'We cannot search for that' : query ? `No matches for “${query}”` : 'Nothing matches these filters'}</p>
            {unsearchable ? (
              <>
                <p className="gear-empty-sub">The list is searched by letters and numbers. Type a maker or a model name, like “four channel” or “1200”.</p>
                <button type="button" className="btn btn-small btn-fill" onClick={clear}>Clear search</button>
              </>
            ) : filtered && anywhere > 0 ? (
              <>
                <p className="gear-empty-sub">{query ? plural(anywhere, 'match', 'matches') : plural(anywhere, 'unit', 'units')} in other kinds or makers of gear.</p>
                <button type="button" className="btn btn-small btn-fill" onClick={showAll}>Search all gear</button>
              </>
            ) : (
              <>
                <p className="gear-empty-sub">Check the spelling, or try a maker or a model name.</p>
                {text && <button type="button" className="btn btn-small btn-fill" onClick={clear}>Clear search</button>}
              </>
            )}
          </div>
        )}
        {ready && visible.map((e) => {
          const isBusy = busy === e.id;
          const meta = gearMeta(e);
          return (
            <button
              key={e.id} type="button" className="gear-row" aria-pressed={e.id === currentId} aria-busy={isBusy || undefined}
              data-busy={isBusy || undefined} data-id={e.id} title={meta ? `${gearTitle(e)} · ${meta}` : gearTitle(e)}
              aria-label={`${gearTitle(e)}${meta ? `. ${meta}` : ''}`}
              onClick={() => pick(e)}
            >
              <span className="gear-row-title">{gearTitle(e)}</span>
              <span className="gear-row-meta num">
                {failed === e.id ? 'This layout could not be built. Try another one.' : isBusy ? 'Laying it out' : !meta ? 'Details not known' : (
                  <><span className="gear-meta-full">{meta}</span><span className="gear-meta-short" aria-hidden="true">{gearMeta(e, true)}</span></>
                )}
              </span>
              <span className="gear-row-side">
                {isBusy
                  ? <span className="gear-spinner" role="img" aria-label="Loading" />
                  : <>
                    {e.match === 'compatibility' && <span className="gear-badge gear-badge-works" title={`Made to work with what you searched for${query.trim() ? `: ${query.trim()}` : ''}. The name itself does not match.`}>Works with</span>}
                    <QualityBadge e={e} />
                  </>}
              </span>
            </button>
          );
        })}
      </div>

      <div className="gear-more-slot">
        {ready && results.length > shown && (
          <button type="button" className="btn btn-small btn-fill gear-more" onClick={() => setShown((n) => n + MORE)}>
            Show more<span className="gear-more-count num">{results.length - shown} left</span>
          </button>
        )}
      </div>

      <div className="gear-foot">
        {credit && (
          <>
            <p className="gear-credit">Your build started from a layout in the style of {gearTitle(credit)}.</p>
            <p className="gear-credit gear-price-note">{ESTIMATE_ORIGIN_NOTE}</p>
          </>
        )}
      </div>
      {pending && createPortal(
        <div className="confirm-layer gear-confirm-layer" onClick={(ev) => { if (ev.target === ev.currentTarget) keep(); }}>
          <div className="confirm confirm-sheet gear-confirm" role="alertdialog" aria-modal="true" aria-labelledby="gear-confirm-title" aria-describedby="gear-confirm-text">
            <div className="confirm-inner">
              <div>
                <p className="confirm-title" id="gear-confirm-title">Replace your current build?</p>
                <p className="confirm-text" id="gear-confirm-text">
                  Starting from a layout in the style of {gearTitle(pending)} clears “{lostName()}”, the build you have now. You can undo it afterwards.
                </p>
              </div>
              <div className="button-row">
                <button ref={keepRef} type="button" className="btn btn-small btn-fill" onClick={keep}>Keep my build</button>
                <button type="button" className="btn btn-small btn-primary" onClick={() => { const e = pending; setPending(null); askedFrom.current?.focus(); void load(e); }}>Replace</button>
              </div>
            </div>
          </div>
        </div>,
        document.body,
      )}
    </div>
  );
}
