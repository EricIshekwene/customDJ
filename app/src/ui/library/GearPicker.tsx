import { useEffect, useMemo, useRef, useState } from 'react';
import type { KeyboardEvent } from 'react';
import { LIBRARY_DISCLAIMER, buildFromLibrary, loadLibrary, searchLibrary } from '../../core/library';
import type { LibCategory, LibraryEntry } from '../../core/library';
import { useBuilder } from '../../core/store';
import type { Build } from '../../core/types';
import { Dropdown } from '../controls/Inputs';
import { IconAlert, IconClose, IconSearch } from '../icons';
import { showUndoToast } from '../Toast';
import { PHONE_QUERY, useUi } from '../uiState';
import { gearMeta, gearTitle, plural } from './format';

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

/* The list is fetched once per session and shared by every mount of the Base step. */
type Loaded = { state: 'loading' } | { state: 'ready'; list: LibraryEntry[] } | { state: 'error' };
let cached: LibraryEntry[] | null = null;

function useLibrary(): Loaded & { retry(): void } {
  const [loaded, setLoaded] = useState<Loaded>(() => (cached ? { state: 'ready', list: cached } : { state: 'loading' }));
  const [attempt, setAttempt] = useState(0);
  useEffect(() => {
    if (cached) return;
    let alive = true;
    let timer = 0;
    let tries = 0;
    const run = () => {
      loadLibrary().then((list) => {
        if (!alive) return;
        if (list.length > 0) { cached = list; setLoaded({ state: 'ready', list }); return; }
        // an empty list means the data is not there yet: say it is loading and look again a few times
        setLoaded({ state: 'ready', list: [] });
        tries += 1;
        if (tries < 6) timer = window.setTimeout(run, 2500);
      }).catch(() => { if (alive) setLoaded({ state: 'error' }); });
    };
    run();
    return () => { alive = false; window.clearTimeout(timer); };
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
  const matched = useMemo(
    () => (list ? searchLibrary(list, query, brand ? { brand } : undefined) : []),
    [list, query, brand],
  );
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
      const say = () => { if (useBuilder.getState().build === loaded) showUndoToast(`Started from a layout based on the ${gearTitle(e)}`); };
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
        <div className="gear-popular" role="group" aria-label="Popular starting points">
          <span className="gear-popular-label">Popular</span>
          <div className="gear-popular-row">
            {popular.map((e) => (
              <button
                key={e.id} type="button" className="chip gear-pop" aria-pressed={e.id === currentId} data-busy={busy === e.id || undefined}
                aria-label={`Start from a layout based on the ${gearTitle(e)}`} title={`${gearTitle(e)}${gearMeta(e) ? ` · ${gearMeta(e)}` : ''}`}
                onClick={() => { void load(e); }}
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
          ref={inputRef} type="search" placeholder="Search by brand or model" value={text} autoComplete="off" spellCheck={false} enterKeyHint="search"
          onChange={(ev) => setText(ev.target.value)} onKeyDown={onSearchKey}
        />
        {text && (
          <button type="button" className="search-clear" aria-label="Clear search" onClick={clear}><IconClose size={14} /></button>
        )}
      </label>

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
          label="Brand" value={brand}
          options={[{ value: '', label: 'All brands' }, ...brands.map(([b, n]) => ({ value: b, label: `${b} (${n})` }))]}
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
        {lib.state !== 'error' && !ready && (
          <div className="gear-empty" role="status">
            <span className="gear-spinner gear-spinner-l" aria-hidden="true" />
            <p className="gear-empty-title">The gear list is loading</p>
            <p className="gear-empty-sub">It shows up here in a moment.</p>
          </div>
        )}
        {ready && results.length === 0 && (
          <div className="gear-empty" role="status">
            <span className="gear-empty-icon"><IconSearch size={20} /></span>
            <p className="gear-empty-title">{query ? `No matches for “${query}”` : 'Nothing matches these filters'}</p>
            {filtered && anywhere > 0 ? (
              <>
                <p className="gear-empty-sub">{query ? plural(anywhere, 'match', 'matches') : plural(anywhere, 'unit', 'units')} in other kinds or brands of gear.</p>
                <button type="button" className="btn btn-small btn-fill" onClick={showAll}>Search all gear</button>
              </>
            ) : (
              <>
                <p className="gear-empty-sub">Check the spelling, or try a brand or a model name.</p>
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
              data-busy={isBusy || undefined} data-id={e.id} title={e.blurb || undefined}
              onClick={() => { void load(e); }}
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
                  : isHandLaid(e) ? <span className="gear-badge gear-badge-hand" title="Laid out by hand to follow the real unit">Hand-laid</span>
                  : e.fidelity === 'approximate' && <span className="gear-badge">Approximate</span>}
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
          <p className="gear-credit">Your build started from a layout based on the {gearTitle(credit)}.</p>
        )}
        <p className="gear-disclaimer">{LIBRARY_DISCLAIMER}</p>
      </div>
    </div>
  );
}
