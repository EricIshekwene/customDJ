import { useDeferredValue, useEffect, useId, useMemo, useRef, useState } from 'react';
import type { ReactNode } from 'react';
import { partName } from '../../core/place';
import { getModuleDef } from '../../core/registry';
import { useBuilder } from '../../core/store';
import { LIBRARY_DISCLAIMER } from '../../core/library';
import type { LibraryEntry } from '../../core/library';
import {
  IconCopy, IconFit, IconFront, IconBack, IconClose, IconFaders, IconList, IconMoon, IconPlus, IconRedo, IconSearch, IconSparkle,
  IconSun, IconTop, IconUndo,
} from '../icons';
import { PartPicture } from '../partPicture';
import { TOUCH_QUERY } from '../pointerWords';
import { useDark } from '../theme/theme';
import { PHONE_QUERY, useMedia } from '../uiState';
import { runResult, searchActions, uiActions } from './run';
import { GROUPS, makeIndex, normalize, searchIndex, typeOf } from './search';
import type { SearchResult } from './search';
import { useTools } from './state';

const RECENT_KEY = 'gear-builder.search.v1';
const EXAMPLES = ['pads', 'jog colour', 'tilt', 'dark mode'];
const PER_GROUP = 6;

function readRecent(): string[] {
  try {
    const raw = JSON.parse(window.localStorage.getItem(RECENT_KEY) ?? '[]');
    return Array.isArray(raw) ? raw.filter((x): x is string => typeof x === 'string').slice(0, 5) : [];
  } catch { return []; }
}
function remember(text: string): void {
  const q = text.trim();
  if (q.length < 2) return;
  try {
    const next = [q, ...readRecent().filter((x) => x.toLowerCase() !== q.toLowerCase())].slice(0, 5);
    window.localStorage.setItem(RECENT_KEY, JSON.stringify(next));
  } catch { /* not remembered, still works */ }
}

/** The typed letters in bold inside a title. */
function Marked({ text, query }: { text: string; query: string }) {
  const tokens = query.trim().toLowerCase().split(/\s+/).filter((t) => t.length > 0);
  if (!tokens.length) return <>{text}</>;
  const lower = text.toLowerCase();
  const spans: Array<[number, number]> = [];
  for (const t of tokens) {
    const at = lower.indexOf(t);
    if (at >= 0) spans.push([at, at + t.length]);
  }
  if (!spans.length) return <>{text}</>;
  spans.sort((a, b) => a[0] - b[0]);
  const out: ReactNode[] = [];
  let pos = 0;
  spans.forEach(([a, b], i) => {
    if (a < pos) return;
    if (a > pos) out.push(text.slice(pos, a));
    out.push(<mark key={i}>{text.slice(a, b)}</mark>);
    pos = b;
  });
  if (pos < text.length) out.push(text.slice(pos));
  return <>{out}</>;
}

function ActionIcon({ id, dark }: { id: string; dark: boolean }) {
  const key = id.replace(/^ui:/, '');
  if (/dark|theme/.test(key)) return dark ? <IconSun size={18} /> : <IconMoon size={18} />;
  if (/undo/.test(key)) return <IconUndo size={18} />;
  if (/redo/.test(key)) return <IconRedo size={18} />;
  if (/add/.test(key)) return <IconPlus size={18} />;
  if (/top/.test(key)) return <IconTop size={18} />;
  if (/front/.test(key)) return <IconFront size={18} />;
  if (/back|rear/.test(key)) return <IconBack size={18} />;
  if (/fit|reset|view/.test(key)) return <IconFit size={18} />;
  if (/copy/.test(key)) return <IconCopy size={18} />;
  return <IconSparkle size={18} />;
}

interface Row { result: SearchResult; type?: string; recent?: boolean }

function Picture({ row, dark }: { row: Row; dark: boolean }) {
  const def = row.type ? getModuleDef(row.type) : undefined;
  const r = row.result;
  if (row.recent) return <span className="palette-icon"><IconSearch size={16} /></span>;
  if (def && r.kind !== 'action') return <span className="palette-icon palette-picture"><PartPicture def={def} size={32} /></span>;
  if (r.kind === 'action') return <span className="palette-icon"><ActionIcon id={r.id} dark={dark} /></span>;
  if (r.kind === 'gear') return <span className="palette-icon"><IconList size={18} /></span>;
  return <span className="palette-icon"><IconFaders size={18} /></span>;
}

function PaletteInner() {
  const seed = useTools((s) => s.seed);
  const close = useTools((s) => s.closePalette);
  const build = useBuilder((s) => s.build);
  const dark = useDark();
  const phone = useMedia(PHONE_QUERY);
  const touch = useMedia(TOUCH_QUERY);
  const [query, setQuery] = useState(seed);
  const [active, setActive] = useState(0);
  const [recent] = useState(readRecent);
  const [gear, setGear] = useState<LibraryEntry[] | null>(null);
  const calm = useDeferredValue(query);
  const listId = useId();
  const input = useRef<HTMLInputElement>(null);
  const list = useRef<HTMLDivElement>(null);
  const back = useRef<HTMLElement | null>(null);

  // focus goes to the field, and back to where it was when the palette closes
  useEffect(() => {
    back.current = document.activeElement instanceof HTMLElement ? document.activeElement : null;
    input.current?.focus();
    return () => { const el = back.current; if (el && el.isConnected) window.setTimeout(() => { if (!document.activeElement || document.activeElement === document.body) el.focus({ preventScroll: true }); }, 0); };
  }, []);
  // real gear: the list is a lazy chunk, loaded the first time the palette opens
  useEffect(() => {
    let live = true;
    import('../../core/library').then((lib) => lib.loadLibrary()).then((l) => { if (live) setGear(l); }).catch(() => { /* the palette works without it */ });
    return () => { live = false; };
  }, []);
  const [gearHits, setGearHits] = useState<SearchResult[]>([]);
  useEffect(() => {
    let live = true;
    const q = calm.trim();
    if (!gear || q.length < 2) { setGearHits([]); return; }
    import('../../core/library').then((lib) => {
      if (!live) return;
      const hits = lib.searchLibrary(gear, q).slice(0, 4);
      setGearHits(hits.map((e) => ({ kind: 'gear' as const, id: `gear:${e.id}`, title: `In the style of ${e.brand} ${e.model}`, subtitle: `Start again from this layout · ${e.decks} ${e.decks === 1 ? 'deck' : 'decks'}, ${e.channels} ${e.channels === 1 ? 'channel' : 'channels'}` })));
    }).catch(() => { /* no gear rows */ });
    return () => { live = false; };
  }, [gear, calm]);

  const index = useMemo(() => makeIndex(build), [build]);
  const q = calm.trim();
  const groups = useMemo(() => {
    const out: Array<{ label: string; rows: Row[] }> = [];
    if (!q) {
      if (recent.length) out.push({ label: 'Recent searches', rows: recent.map((text) => ({ recent: true, result: { kind: 'action' as const, id: `recent:${text}`, title: text } })) });
      const parts: Row[] = [];
      const seen = new Set<string>();
      for (const m of build.modules) {
        if (seen.has(m.type) || parts.length >= 5) continue;
        seen.add(m.type);
        const hit = searchIndex(index, getModuleDef(m.type)?.name ?? m.type).find((r) => r.kind === 'part' && r.moduleId === m.id);
        if (hit) parts.push({ result: hit, type: m.type });
      }
      if (parts.length) out.push({ label: 'On your build', rows: parts });
      out.push({ label: 'Actions', rows: uiActions().slice(0, 4).map((a) => ({ result: { kind: 'action' as const, id: `ui:${a.id}`, title: a.title, subtitle: a.subtitle, run: a.run } })) });
      return out;
    }
    const found = searchIndex(index, q);
    const have = new Set(found.filter((r) => r.kind === 'action').map((r) => normalize(r.title)));
    const all = [...found, ...searchActions(q).filter((a) => !have.has(normalize(a.title))), ...(found.some((r) => r.kind === 'gear') ? [] : gearHits)];
    // a result whose title IS what was typed ("Add a part", "Tilt", "Dark mode"), or starts with it, comes first,
    // whatever its group
    const nq = normalize(q);
    const fit = (r: SearchResult): number => { const t = normalize(r.title); return t === nq ? 2 : t.startsWith(nq) ? 1 : 0; };
    // ("add fader": the parts named "Add fader ..." before the general "Add a part")
    const best = (kind: string): number => Math.max(0, ...all.filter((r) => r.kind === kind).map(fit));
    const order = [...GROUPS].sort((a, b) => best(b.kind) - best(a.kind));
    for (const g of order) {
      // a real unit is only ever named as "In the style of ..."
      const named = (r: SearchResult): SearchResult => {
        if (r.kind === 'gear' && !/^in the style of/i.test(r.title)) return { ...r, title: `In the style of ${r.title}` };
        // "Add play and cue": the part's name as it reads in a sentence, the same words the toast uses
        const def = r.kind === 'catalog' ? getModuleDef(typeOf(r, build) ?? '') : undefined;
        return def ? { ...r, title: `Add ${partName(def.name)}` } : r;
      };
      const rows = all.filter((r) => r.kind === g.kind).map((r, i) => ({ r, i })).sort((a, b) => fit(b.r) - fit(a.r) || a.i - b.i).map((x) => x.r)
        .slice(0, g.kind === 'gear' ? 4 : PER_GROUP).map((result) => ({ result: named(result), type: typeOf(result, build) }));
      if (rows.length) out.push({ label: g.label, rows });
    }
    return out;
  }, [q, index, build, recent, gearHits]);
  const rows = useMemo(() => groups.flatMap((g) => g.rows), [groups]);
  const at = Math.min(active, Math.max(0, rows.length - 1));
  useEffect(() => { setActive(0); }, [q]);
  useEffect(() => { list.current?.querySelector('[aria-selected="true"]')?.scrollIntoView({ block: 'nearest' }); }, [at, rows]);

  const choose = (row: Row | undefined) => {
    if (!row) return;
    if (row.recent) { setQuery(row.result.title); input.current?.focus(); return; }
    remember(query);
    back.current = null; // the result decides where focus goes next
    close();
    runResult(row.result, row.type);
  };
  const onKeyDown = (e: React.KeyboardEvent) => {
    if (e.key === 'ArrowDown') { e.preventDefault(); setActive(rows.length ? (at + 1) % rows.length : 0); }
    else if (e.key === 'ArrowUp') { e.preventDefault(); setActive(rows.length ? (at + rows.length - 1) % rows.length : 0); }
    else if (e.key === 'Home' && rows.length) { e.preventDefault(); setActive(0); }
    else if (e.key === 'End' && rows.length) { e.preventDefault(); setActive(rows.length - 1); }
    else if (e.key === 'Enter') { e.preventDefault(); choose(rows[at]); }
    else if (e.key === 'Escape') { e.preventDefault(); e.stopPropagation(); close(); }
    else if (e.key === 'Tab') { e.preventDefault(); } // one field, one list: focus stays in the field
  };

  let n = -1;
  return (
    <div className="palette-scrim" data-phone={phone} onPointerDown={(e) => { if (e.target === e.currentTarget) close(); }}>
      <div className="palette" role="dialog" aria-modal="true" aria-label="Search your build" onKeyDown={onKeyDown}>
        <div className="palette-field">
          <IconSearch size={20} />
          <input
            ref={input} type="text" role="combobox" aria-expanded="true" aria-controls={listId} aria-autocomplete="list"
            aria-activedescendant={rows.length ? `${listId}-${at}` : undefined} aria-label="Search parts, settings and actions"
            placeholder="Search parts, settings and actions" value={query} autoComplete="off" autoCorrect="off" spellCheck={false}
            enterKeyHint="go" onChange={(e) => setQuery(e.target.value)}
          />
          {query && <button type="button" className="search-clear" aria-label="Clear search" onClick={() => { setQuery(''); input.current?.focus(); }}><IconClose size={14} /></button>}
          {phone || touch
            ? <button type="button" className="palette-cancel" onClick={close}>Cancel</button>
            : <kbd className="kbd" aria-hidden="true">esc</kbd>}
        </div>
        <div className="palette-list" id={listId} role="listbox" aria-label="Results" ref={list}>
          {!q && (
            <div className="palette-try">
              <span className="palette-try-label">Try</span>
              {EXAMPLES.map((x) => <button key={x} type="button" className="chip chip-small palette-example" tabIndex={-1} onClick={() => { setQuery(x); input.current?.focus(); }}>{x}</button>)}
            </div>
          )}
          {q && rows.length === 0 && (
            <div className="palette-empty" role="status">
              <span className="catalog-empty-icon" aria-hidden="true"><IconSearch size={22} /></span>
              <p className="palette-empty-title">Nothing matches “{q}”</p>
              <p className="palette-empty-sub">Try a part or a setting, like:</p>
              <div className="palette-try">
                {EXAMPLES.map((x) => <button key={x} type="button" className="chip chip-small palette-example" tabIndex={-1} onClick={() => { setQuery(x); input.current?.focus(); }}>{x}</button>)}
              </div>
            </div>
          )}
          {groups.map((g) => (
            <div key={g.label} role="group" aria-label={g.label} className="palette-group">
              <div className="palette-group-label" aria-hidden="true">{g.label}</div>
              {g.rows.map((row) => {
                n += 1;
                const i = n;
                return (
                  <div
                    key={row.result.id} id={`${listId}-${i}`} role="option" aria-selected={i === at} className="palette-row" data-kind={row.result.kind}
                    onPointerMove={() => { if (i !== at) setActive(i); }} onClick={() => choose(row)}
                  >
                    <Picture row={row} dark={dark} />
                    <span className="palette-text">
                      <span className="palette-title"><Marked text={row.result.title} query={q} /></span>
                      {row.result.subtitle && <span className="palette-sub">{row.result.subtitle}</span>}
                    </span>
                    <span className="palette-go" aria-hidden="true">{row.recent ? 'Search' : row.result.kind === 'action' ? 'Run' : row.result.kind === 'catalog' ? 'Add' : row.result.kind === 'gear' ? 'Load' : 'Edit'}<kbd className="kbd">↵</kbd></span>
                  </div>
                );
              })}
              {g.label === 'Real gear' && <p className="palette-note">{LIBRARY_DISCLAIMER}</p>}
            </div>
          ))}
        </div>
        {!touch && (
          <div className="palette-foot" aria-hidden="true">
            <span><kbd className="kbd">↑</kbd><kbd className="kbd">↓</kbd>Move</span>
            <span><kbd className="kbd">↵</kbd>Choose</span>
            <span><kbd className="kbd">esc</kbd>Close</span>
          </div>
        )}
      </div>
    </div>
  );
}

/** Search to edit: parts on the build, settings, actions, parts to add and real gear, in one field. */
export default function Palette() {
  const open = useTools((s) => s.paletteOpen);
  return open ? <PaletteInner /> : null;
}
