import { useEffect, useMemo, useRef, useState } from 'react';
import type { ReactNode } from 'react';
import { getModuleDef } from '../../core/registry';
import { deckSetupOf, useBuilder, useResolved } from '../../core/store';
import { deriveConnectors } from '../../core/system';
import type { Build, ResolvedBuild, ResolvedModule, SystemSpec } from '../../core/types';
import { IconCheck, IconChevronDown, IconList, IconPlus, IconSparkle, IconTarget } from '../icons';
import Inspector from '../Inspector';
import { PartPicture } from '../partPicture';
import { MoreButton } from '../menu/MoreButton';
import { autoArrangeWithToast, estimateMove, plainName, showUndoToast } from '../Toast';
import { useUi } from '../uiState';
import { applyDeckSymmetry, deckSymmetryOf } from './symmetry';
import { LAST_OUT, addOnDecks, powerOptions, setChannelCount, storeReason, toggleKind } from './actions';
import { PartChoices } from './Choices';
import { BodyChapter } from './Body';
import { EngravingChapter } from './Engraving';
import { FinishChapter } from './Finish';
import { ALL_PARTS, BODY, ENGRAVING, FINISH, GROUP_LABEL, partName, singleDeck } from './flows';
import type { ChapterAdd, ChapterDef } from './flows';
import { focusStage, glowParts } from './focus';
import { groupOf } from './useChapters';
import type { Chapters, LiveChapter } from './useChapters';

/* ------------------------------------------------------------------ */
/* chapter navigation                                                   */
/* ------------------------------------------------------------------ */

const IconFinish = () => (
  <svg width="14" height="14" viewBox="0 0 20 20" fill="none" stroke="currentColor" strokeWidth="1.5" aria-hidden="true">
    <circle cx="10" cy="10" r="6.75" /><path d="M10 3.25a6.75 6.75 0 0 1 0 13.5Z" fill="currentColor" stroke="none" />
  </svg>
);
const IconBody = () => (
  <svg width="14" height="14" viewBox="0 0 20 20" fill="none" stroke="currentColor" strokeWidth="1.5" strokeLinejoin="round" aria-hidden="true">
    <path d="M2.5 8 10 5l7.5 3v4L10 15l-7.500-3V8Z" /><path d="M2.5 8 10 11l7.5-3M10 11v4" />
  </svg>
);

/**
 * The section rail of the Build step. Two rows:
 *  1. the three groups, always in view: Shape (Body) · Parts · Style (Finish, Engraving), and the full parts list.
 *     Body, Finish and Engraving are one click from anywhere; "Parts" goes back to the part chapter you were in.
 *  2. the numbered part chapters of this kind of gear, a sideways-scrolling row that keeps the current one centred.
 * Arrow keys walk through every chapter in order, Home and End jump to the ends.
 */
export function BuildRail({ chapters }: { chapters: Chapters }) {
  const { list, current, index, go } = chapters;
  const rowRef = useRef<HTMLDivElement>(null);
  const navRef = useRef<HTMLElement>(null);
  const ids = [...list.map((c) => c.def.id), ALL_PARTS];
  const group = groupOf(chapters, current);
  const parts = list.filter((c) => (c.def.group ?? 'parts') === 'parts');
  const partIndex = parts.findIndex((c) => c.def.id === current);
  // "Parts" comes back to the part chapter the person was last in
  const lastPart = useRef<string | null>(null);
  if (partIndex >= 0) lastPart.current = current;
  const partsHome = lastPart.current && parts.some((c) => c.def.id === lastPart.current) ? lastPart.current : parts[0]?.def.id ?? ALL_PARTS;
  const partsDone = parts.filter((c) => c.done).length;
  useEffect(() => {
    // keep the current chapter in view in its row without moving the page
    for (const row of [rowRef.current, navRef.current?.querySelector<HTMLElement>('.rail-main')]) {
      const tab = row?.querySelector<HTMLElement>('[aria-selected="true"], [aria-current="true"]');
      if (!row || !tab) continue;
      const left = tab.offsetLeft - (row.clientWidth - tab.offsetWidth) / 2;
      row.scrollTo({ left: Math.max(0, left), behavior: 'smooth' });
    }
  }, [current]);
  const onKey = (e: React.KeyboardEvent): void => {
    const step = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0;
    const to = e.key === 'Home' ? 0 : e.key === 'End' ? ids.length - 1 : step ? Math.min(ids.length - 1, Math.max(0, index + step)) : -1;
    if (to < 0 || to === index) return;
    e.preventDefault();
    go(ids[to]);
    window.requestAnimationFrame(() => navRef.current?.querySelector<HTMLElement>(`#chapter-tab-${ids[to]}`)?.focus({ preventScroll: true }));
  };
  // fades at the ends of the chapter row, only where there is more to scroll to
  const [fade, setFade] = useState({ start: false, end: false });
  const measureFade = (): void => {
    const row = rowRef.current;
    if (!row) return;
    const start = row.scrollLeft > 2;
    const end = row.scrollLeft + row.clientWidth < row.scrollWidth - 2;
    setFade((f) => (f.start === start && f.end === end ? f : { start, end }));
  };
  const onRowScroll = (): void => measureFade();
  useEffect(() => {
    measureFade();
    const row = rowRef.current;
    if (!row || typeof ResizeObserver === 'undefined') return;
    const ro = new ResizeObserver(measureFade);
    ro.observe(row);
    return () => ro.disconnect();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [group, parts.length]);
  const main = (id: string, label: string, icon: ReactNode, extra?: ReactNode) => {
    const on = current === id;
    const done = list.find((c) => c.def.id === id)?.done;
    return (
      <button
        type="button" id={`chapter-tab-${id}`} className="rail-tab" data-chapter={id} data-state={on ? 'current' : done ? 'done' : 'todo'}
        aria-current={on ? 'true' : undefined} onClick={() => go(id)}
      >
        <span className="rail-icon" aria-hidden="true">{icon}</span>
        <span className="rail-name">{label}</span>
        {extra}
      </button>
    );
  };
  return (
    <nav className="chapters build-rail" aria-label="Sections of Build" data-group={group} ref={navRef} onKeyDown={onKey}>
      <div className="rail-main">
        <div className="rail-group" data-group="shape" data-on={group === 'shape'}>
          <span className="rail-eyebrow">{GROUP_LABEL.shape}</span>
          <div className="rail-tabs">{main(BODY, 'Body', <IconBody />)}</div>
        </div>
        <div className="rail-group" data-group="parts" data-on={group === 'parts'}>
          <span className="rail-eyebrow">{GROUP_LABEL.parts}</span>
          <div className="rail-tabs">
            <button
              type="button" className="rail-tab" data-chapter="parts" data-state={group === 'parts' ? 'current' : 'todo'} aria-current={group === 'parts' ? 'true' : undefined}
              aria-label={`Parts: ${parts.length} chapters, ${partsDone} done`} onClick={() => { if (group !== 'parts') go(partsHome); }}
            >
              <span className="rail-icon" aria-hidden="true"><IconSparkle size={14} /></span>
              <span className="rail-name">Parts</span>
              {/* UI16 (D-3): chapters done by their own done rule, not the place in the row ("8/8" on arrival at the last one) */}
              <span className="rail-count num" data-all={partsDone === parts.length || undefined} aria-hidden="true" title={`${partsDone} of ${parts.length} part chapters done`}>{partsDone === parts.length ? <IconCheck size={11} /> : `${partsDone}/${parts.length}`}</span>
            </button>
          </div>
        </div>
        <div className="rail-group" data-group="style" data-on={group === 'style'}>
          <span className="rail-eyebrow">{GROUP_LABEL.style}</span>
          <div className="rail-tabs">
            {main(FINISH, 'Finish', <IconFinish />)}
            {main(ENGRAVING, 'Engraving', <span className="rail-aa">Aa</span>)}
          </div>
        </div>
        <div className="rail-group" data-group="all" data-on={group === 'all'}>
          <span className="rail-eyebrow" aria-hidden="true">List</span>
          <div className="rail-tabs">{main(ALL_PARTS, 'All parts', <IconList size={14} />)}</div>
        </div>
      </div>
      {/* UI16 (D-3): the numbered row only while a part chapter is open (on Body, Finish, Engraving and All parts no
          part chapter is current), with soft fades at an edge that has more to scroll to */}
      {group === 'parts' && (
      <div className="chapters-row" role="tablist" aria-label="Part chapters" ref={rowRef} onScroll={onRowScroll} data-fade-start={fade.start || undefined} data-fade-end={fade.end || undefined}>
        {parts.map((c, i) => {
          const on = c.def.id === current;
          return (
            <button
              key={c.def.id} type="button" role="tab" id={`chapter-tab-${c.def.id}`} className="chapter-tab" aria-selected={on} tabIndex={on || (partIndex < 0 && i === 0) ? 0 : -1}
              data-state={on ? 'current' : c.done ? 'done' : 'todo'} onClick={() => go(c.def.id)}
            >
              <span className="chapter-dot num" aria-hidden="true">{c.done && !on ? <IconCheck size={11} /> : i + 1}</span>
              <span className="chapter-name">{c.def.title}</span>
              {c.done && !on && <span className="sr-only">, done</span>}
            </button>
          );
        })}
      </div>
      )}
      {/* a hairline under the rail; the current pill itself is the marker (the old fill line ran under "1 Decks" on Body) */}
      <div className="chapters-progress" aria-hidden="true" />
    </nav>
  );
}

/* ------------------------------------------------------------------ */
/* tailored blocks                                                      */
/* ------------------------------------------------------------------ */

const isDeckPart = (type: string): boolean => getModuleDef(type)?.scope === 'deck';

/** Little top view of a board with n decks: circles for jogs, a strip in the middle from two decks up. */
/**
 * A deck count drawn small: jogs with their tempo fader beside them. Round 13: `switched` (four decks on two jogs)
 * puts a two-way deck switch under each jog, so the "4 decks" tile no longer looks like "2 decks"; the tempo fader
 * keeps clear of its jog at every count (four small jogs read as letters before).
 */
function DeckArt({ n, mirrored, switched }: { n: number; mirrored?: boolean; switched?: boolean }) {
  const cols = Math.min(n, 4);
  const w = 84, h = 44;
  const slot = (w - 8) / (cols + (cols > 1 ? 0.5 : 0));
  const xs: number[] = [];
  for (let i = 0; i < cols; i++) xs.push(4 + slot * (i + 0.5) + (cols > 1 && i >= cols / 2 ? slot * 0.5 : 0));
  // four jogs side by side have no room for a fader beside each: bigger jogs alone read better at this size
  const crowded = cols > 2;
  const r = Math.min(slot * (crowded ? 0.38 : 0.3), 10);
  return (
    <svg className="deck-art" width={w} height={h} viewBox={`0 0 ${w} ${h}`} aria-hidden="true">
      <rect x="0.5" y="0.5" width={w - 1} height={h - 1} rx="6" fill="var(--fill)" stroke="var(--border)" />
      {cols > 1 && <rect x={w / 2 - slot * 0.18} y="7" width={slot * 0.36} height={h - 14} rx="2" fill="var(--border)" />}
      {xs.map((x, i) => {
        const right = cols > 1 && i >= cols / 2;
        const flip = mirrored && right ? -1 : 1;
        const bar = 3;
        return (
          <g key={i}>
            <circle cx={x} cy={h / 2 - 3} r={r} fill="var(--bg)" stroke="var(--text-2)" strokeWidth="1.2" />
            {!crowded && <rect x={x + flip * (r + 2.5 + bar / 2) - bar / 2} y={h / 2 - 3 - r * 0.8} width={bar} height={r * 1.6} rx={bar / 2} fill={mirrored === undefined ? 'var(--border-strong)' : 'var(--accent)'} />}
            {switched ? (
              <g>
                <rect x={x - 7} y={h - 10} width="6" height="4" rx="1" fill="var(--accent)" />
                <rect x={x + 1} y={h - 10} width="6" height="4" rx="1" fill="var(--border-strong)" />
              </g>
            ) : <rect x={x - Math.min(6, r * 0.9)} y={h - 10} width={Math.min(12, r * 1.8)} height="4" rx="1" fill="var(--border-strong)" />}
          </g>
        );
      })}
    </svg>
  );
}

function BigTiles<T extends string | number>({ label, value, options, onPick, param, note }: {
  label: string; value: T; options: Array<{ value: T; label: string; hint?: string; art?: ReactNode }>; onPick(v: T): void; param?: string; note?: string;
}) {
  return (
    <div className="choice" data-param={param}>
      <div className="choice-head"><span className="choice-label">{label}</span>{note && <span className="choice-help">{note}</span>}</div>
      <div className="choice-tiles" role="group" aria-label={label} data-art="true">
        {options.map((o) => (
          <button key={String(o.value)} type="button" className="choice-tile" aria-pressed={o.value === value} onClick={() => { if (o.value !== value) onPick(o.value); }}>
            {o.art && <span className="choice-art" aria-hidden="true">{o.art}</span>}
            <span className="choice-name">{o.label}</span>
            {o.hint && <span className="choice-hint">{o.hint}</span>}
            <span className="choice-tick" aria-hidden="true"><IconCheck size={12} /></span>
          </button>
        ))}
      </div>
    </div>
  );
}

/** Controller: how many decks, and whether the right-hand side mirrors the left. */
function DecksWidget({ resolved }: { resolved: ResolvedBuild }) {
  const build = resolved.build;
  // round 12: four decks are usually two jogs with a deck switch each (CORE's deckSetupOf counts the switched decks)
  const setup = useMemo(() => deckSetupOf(build), [build]);
  const count = setup.decks;
  const tile: number | 'sep4' = count === 4 && setup.jogs === 4 && !setup.switched ? 'sep4' : count;
  // what the board really is, from where the parts sit (R7-3): the tick shows it, the other tile changes it
  const symmetry = useMemo(() => deckSymmetryOf(build), [build]);
  // CORE's setDeckCount (R7-2): new decks copy deck 1 and bring their channel strips, fewer decks give the room
  // back, and 2 -> 4 -> 1 -> 2 comes back to the same board and price. One undo step, one sentence for the toast.
  const setCount = (v: number | 'sep4'): void => {
    if (v === tile) return;
    const r = useBuilder.getState().setDeckCount(v === 'sep4' ? 4 : v, v === 'sep4' ? 'separate' : 'switch');
    // round 13: a refusal changed nothing, so it offers no Undo (it used to undo the change before it)
    if (r.refused) { if (r.message) useUi.getState().showToast(r.message); }
    else if (r.message) showUndoToast(r.message);
  };
  const setSymmetry = (mode: 'mirrored' | 'same'): void => {
    const before = useBuilder.getState().build;
    const res = applyDeckSymmetry(mode);
    if (!res.ok) { if (res.message) useUi.getState().showToast(res.message); return; }
    showUndoToast(`${res.message || (mode === 'mirrored' ? 'The right-hand decks now mirror the left' : 'Every deck now has the same layout')}${estimateMove(before)}`);
  };
  const counts: Array<number | 'sep4'> = [...[...new Set([1, 2, 4, count].filter((n) => n > 0))].sort((a, b) => a - b), 'sep4'];
  const HINT: Record<number, string> = { 1: 'One track at a time', 2: 'The classic pair', 4: 'Four channels, two jogs with a deck switch' };
  return (
    <div className="chapter-block">
      <BigTiles
        label="How many decks" value={tile} param="deckCount"
        options={counts.map((n) => n === 'sep4'
          ? { value: n, label: '4 separate jogs', hint: 'A jog for every deck: a much wider board', art: <DeckArt n={4} /> }
          : { value: n, label: `${n} ${n === 1 ? 'deck' : 'decks'}`, hint: HINT[n], art: <DeckArt n={n === 4 ? 2 : n} switched={n === 4} /> })}
        onPick={setCount}
      />
      {count >= 2 && (
        <BigTiles
          label="Left and right" value={symmetry} param="symmetry"
          note={symmetry === 'custom' ? 'Right now neither: the decks were moved by hand. Pick one to line them up.' : undefined}
          options={[
            { value: 'mirrored', label: 'Mirrored', hint: 'Deck 2 is deck 1 flipped: both hands get the same reach', art: <DeckArt n={2} mirrored /> },
            { value: 'same', label: 'Same both sides', hint: 'Deck 2 is a copy of deck 1: every deck reads the same way', art: <DeckArt n={2} mirrored={false} /> },
          ]}
          onPick={(v) => { if (v !== 'custom') setSymmetry(v); }}
        />
      )}
      <div className="pill-row">
        <button type="button" className="btn btn-small btn-fill" onClick={autoArrangeWithToast}><IconSparkle size={15} />Tidy the layout</button>
      </div>
    </div>
  );
}

function ChannelArt({ n }: { n: number }) {
  const w = 84, h = 44, slot = (w - 12) / n;
  return (
    <svg className="deck-art" width={w} height={h} viewBox={`0 0 ${w} ${h}`} aria-hidden="true">
      <rect x="0.5" y="0.5" width={w - 1} height={h - 1} rx="6" fill="var(--fill)" stroke="var(--border)" />
      {Array.from({ length: n }, (_, i) => {
        const x = 6 + slot * (i + 0.5);
        return (
          <g key={i}>
            <circle cx={x} cy="10" r="2.6" fill="var(--bg)" stroke="var(--text-2)" />
            <path d={`M${x} 18V38`} stroke="var(--border-strong)" strokeWidth="1.4" strokeLinecap="round" />
            <rect x={x - 3.5} y={24 + (i % 2) * 5} width="7" height="4" rx="1.2" fill="var(--text)" />
          </g>
        );
      })}
    </svg>
  );
}

/** Mixer (and the mixer part of a controller): how many channels. */
function ChannelsWidget({ resolved }: { resolved: ResolvedBuild }) {
  const build = resolved.build;
  const strips = build.modules.filter((m) => m.type === 'channel-strip').sort((a, b) => (a.channel ?? 1) - (b.channel ?? 1));
  const count = strips.length;
  // a layout made of knob and fader banks has no strips to count: leave it to its own options
  if (count === 0 && build.inspiredBy) return null;
  // one tap, one undo step (R5-5): the strips come and go together
  const setCount = (n: number): void => {
    const r = setChannelCount(n);
    // R7-6: a refusal says why, without Undo (nothing changed, and Undo would take back the edit before)
    if (r.message) { if (r.refused) useUi.getState().showToast(r.message); else showUndoToast(r.message); }
  };
  const counts = [...new Set([2, 3, 4, 6, count].filter((n) => n > 0))].sort((a, b) => a - b);
  const HINT: Record<number, string> = { 2: 'Two players or turntables', 3: 'A third for a sampler', 4: 'The club standard', 6: 'Room for everything' };
  return (
    <div className="chapter-block">
      <BigTiles
        label="How many channels" value={count}
        options={counts.map((n) => ({ value: n, label: `${n} ${n === 1 ? 'channel' : 'channels'}`, hint: HINT[n], art: <ChannelArt n={n} /> }))}
        onPick={setCount}
      />
    </div>
  );
}

const OUT_NAME: Record<SystemSpec['masterOut'][number], string> = { rca: 'RCA', xlr: 'XLR', trs: 'Jack' };
const OUT_HINT: Record<SystemSpec['masterOut'][number], string> = { rca: 'The usual red and white leads', xlr: 'Balanced, for long cable runs', trs: 'Balanced quarter-inch jacks' };

/** What is on the back, in the words of this kind of gear. The Connect step has every detail. */
function SocketsWidget({ build }: { build: Build }) {
  const sys = build.system;
  const s = useBuilder.getState();
  const turntable = build.base === 'turntable';
  const toggleOut = (o: SystemSpec['masterOut'][number]): void => {
    const has = sys.masterOut.includes(o);
    if (has && sys.masterOut.length === 1) return; // the sound has to leave somewhere
    s.setSystem({ masterOut: has ? sys.masterOut.filter((x) => x !== o) : [...sys.masterOut, o] });
  };
  const sockets = deriveConnectors(sys, build.base);
  return (
    <div className="chapter-block">
      <div className="choice">
        <div className="choice-head"><span className="choice-label">Sound out</span><span className="choice-help">{turntable ? 'How the turntable plugs into your sound system.' : 'How the sound reaches the speakers.'}</span></div>
        <div className="choice-toggles" role="group" aria-label="Sound out">
          {(['rca', 'xlr', 'trs'] as const).map((o) => {
            const on = sys.masterOut.includes(o);
            // the last way out stays on, and says why (R5-11)
            const last = on && sys.masterOut.length === 1;
            return (
              <button
                key={o} type="button" className="choice-toggle" role="switch" aria-checked={on} disabled={last}
                aria-describedby={last ? `last-out-${o}` : undefined} title={last ? LAST_OUT : undefined} onClick={() => toggleOut(o)}
              >
                <span className="choice-toggle-mark" aria-hidden="true">{on && <IconCheck size={13} />}</span>
                <span className="choice-toggle-text">
                  <span className="choice-name">{OUT_NAME[o]}</span>
                  <span className="choice-hint" id={last ? `last-out-${o}` : undefined}>{last ? LAST_OUT : OUT_HINT[o]}</span>
                </span>
              </button>
            );
          })}
        </div>
      </div>
      <BigTiles
        label="Power" value={sys.power}
        options={powerOptions(sys.power)}
        onPick={(v) => s.setSystem({ power: v })}
      />
      <div className="choice">
        <div className="choice-toggles" role="group" aria-label="Extras on the back">
          <button type="button" className="choice-toggle" role="switch" aria-checked={sys.usbPorts > 0} onClick={() => s.setSystem({ usbPorts: sys.usbPorts > 0 ? 0 : 1 })}>
            <span className="choice-toggle-mark" aria-hidden="true">{sys.usbPorts > 0 && <IconCheck size={13} />}</span>
            <span className="choice-toggle-text"><span className="choice-name">USB socket</span><span className="choice-hint">{turntable ? 'Record your vinyl to a computer' : 'Plug into a computer'}</span></span>
          </button>
        </div>
      </div>
      <div className="socket-list" aria-label="Sockets on the body">
        <span className="eyebrow">On the body now</span>
        <div className="socket-chips">
          {sockets.length === 0 && <span className="quiet-note">No sockets yet.</span>}
          {sockets.map((c, i) => <span key={`${c.label}-${i}`} className="socket-chip">{c.label.charAt(0) + c.label.slice(1).toLowerCase()}</span>)}
        </div>
      </div>
      <div className="pill-row">
        <button type="button" className="btn btn-small btn-fill" onClick={() => useBuilder.getState().setStep('system')}>Every socket, in Connect</button>
      </div>
    </div>
  );
}

const ADDON_KINDS: Array<{ type: string; label: string; hint: string }> = [
  { type: 'button-grid', label: 'Pads', hint: 'Fire samples, cues and drums' },
  { type: 'fader-bank', label: 'Faders', hint: 'Ride levels by hand' },
  { type: 'knob-bank', label: 'Knobs', hint: 'Sweep filters and sends' },
  { type: 'xy-pad', label: 'Effects', hint: 'A touch pad to bend the sound' },
];

/** Add-on: what the box carries. Each tile puts that kind of control on the board or takes it off. */
function AddonKindWidget({ resolved }: { resolved: ResolvedBuild }) {
  // taking a kind off removes every part of it as ONE undo step with one toast (R5-5)
  const toggle = (type: string, label: string): void => {
    const before = useBuilder.getState().build;
    const r = toggleKind(type, label);
    if (r.message) { if (r.refused) useUi.getState().showToast(r.message); else showUndoToast(`${r.message}${estimateMove(before)}`); }
  };
  return (
    <div className="chapter-block">
      <div className="choice">
        <div className="choice-head"><span className="choice-label">It carries</span><span className="choice-help">Pick one or several.</span></div>
        <div className="choice-tiles" role="group" aria-label="What it carries" data-art="true">
          {ADDON_KINDS.map((k) => {
            const def = getModuleDef(k.type);
            const on = resolved.build.modules.some((m) => m.type === k.type);
            return (
              <button key={k.type} type="button" className="choice-tile" role="switch" aria-checked={on} onClick={() => toggle(k.type, k.label)}>
                {def && <span className="choice-art" aria-hidden="true"><PartPicture def={def} size={64} /></span>}
                <span className="choice-name">{k.label}</span>
                <span className="choice-hint">{k.hint}</span>
                <span className="choice-tick" aria-hidden="true"><IconCheck size={12} /></span>
              </button>
            );
          })}
        </div>
      </div>
    </div>
  );
}

/* ------------------------------------------------------------------ */
/* one chapter                                                          */
/* ------------------------------------------------------------------ */

/** Catalog notes written for other gear ("the usual controller length") are left out on a turntable. */
const OFF_TOPIC = /\bdecks?\b|controllers?\b|mixers?\b/i;

/** "on both decks", "on all 4 channels": where one choice lands. Never said on gear with one implicit deck. */
function spread(mods: ResolvedModule[], single: boolean): string {
  if (mods.length < 2) return '';
  const scope = mods[0].def.scope;
  // UI16 (SF-2): count decks (and channels), not parts: two pad banks on each of two decks is "both decks, 2 banks each"
  if (scope === 'deck') {
    if (single) return '';
    const decks = new Set(mods.map((m) => m.placed.deck ?? 1)).size;
    const per = Math.ceil(mods.length / decks);
    const word = /pad/i.test(mods[0].def.type) ? 'bank' : 'set';
    const each = mods.length > decks ? `, ${per} ${word}s on each` : '';
    if (decks < 2) return mods.length > 1 ? `Choices apply to all ${mods.length} on this deck` : '';
    return `${decks === 2 ? 'Choices apply to both decks' : `Choices apply to all ${decks} decks`}${each}`;
  }
  if (scope === 'channel') {
    const chans = new Set(mods.map((m) => m.placed.channel ?? 1)).size;
    return chans === 2 ? 'Choices apply to both channels' : `Choices apply to all ${chans} channels`;
  }
  return `Choices apply to all ${mods.length}`;
}

function AddOffer({ offer, decks }: { offer: ChapterAdd; decks: number[] }) {
  const def = getModuleDef(offer.type);
  if (!def) return null;
  const add = (): void => {
    const before = useBuilder.getState().build;
    const targets = offer.perDeck && decks.length ? decks : [undefined];
    // one part per deck, one undo step for all of them (R5-5)
    const n = addOnDecks(offer.type, targets, offer.params);
    if (n) { showUndoToast(`Added ${plainName(def.name)}${n > 1 ? ` on ${n} decks` : ''}${estimateMove(before)}`); return; }
    useUi.getState().showToast(storeReason('No room left for that. Make the body bigger in Body'));
  };
  return (
    <button type="button" className="add-offer" onClick={add}>
      <span className="add-offer-art" aria-hidden="true"><PartPicture def={def} params={offer.params} size={48} /></span>
      <span className="add-offer-text"><span className="choice-name">{offer.label}</span><span className="choice-hint">{offer.hint}</span></span>
      <span className="add-offer-plus" aria-hidden="true"><IconPlus size={16} /></span>
    </button>
  );
}

/** How long after a guided choice the camera turns back to the part: after the stage's own re-frame of a resized body. */
export const CHOICE_LOOK_MS = 140;
/** The parts a guided choice looks at: one deck's set (the other decks change with it), every channel or shared part. */
export function choiceView(modules: ResolvedModule[]): string[] {
  const decks = modules.filter((m) => m.def.scope === 'deck').map((m) => m.placed.deck ?? 1);
  const first = decks.length ? Math.min(...decks) : 1;
  return modules.filter((m) => m.def.scope !== 'deck' || (m.placed.deck ?? 1) === first).map((m) => m.placed.id);
}

/** Parts of one kind in a chapter: a small header (picture, name, where the choices land), then the choices. */
function PartBlock({ modules, keys, single, selectedId, mute }: { modules: ResolvedModule[]; keys: string[]; single: boolean; selectedId: string | null; mute?: RegExp }) {
  const a = useBuilder.getState();
  const first = modules[0];
  const base = useBuilder((s) => s.build.base);
  const name = partName(base, first.def.type, first.def.name);
  const open = modules.find((m) => m.placed.id === selectedId) ?? null;
  // UI16 (SF-2): a second set on the same deck is "Deck 1, set 2", never a second "Deck 1"
  const nth = (m: ResolvedModule): number => modules.filter((x) => (x.placed.deck ?? 1) === (m.placed.deck ?? 1) && x.def.scope === m.def.scope).indexOf(m) + 1;
  const sets = (m: ResolvedModule): number => modules.filter((x) => (x.placed.deck ?? 1) === (m.placed.deck ?? 1) && x.def.scope === m.def.scope).length;
 const setWord = /pad/i.test(first.def.type) ? 'bank' : 'set';
  const where = (m: ResolvedModule): string => (m.def.scope === 'deck' && !single ? `Deck ${m.placed.deck ?? 1}${sets(m) > 1 ? `, ${setWord} ${nth(m)}` : ''}` : m.def.scope === 'channel' ? `Channel ${m.placed.channel ?? 1}` : '');
  const note = spread(modules, single);
  // the full options open under the choices: bring them into view (a part picked on the model opens them too)
  const inspectorRef = useRef<HTMLDivElement>(null);
  const openId = open?.placed.id;
  useEffect(() => {
    if (!openId) return;
    const t = window.setTimeout(() => inspectorRef.current?.scrollIntoView({ block: 'nearest', behavior: 'smooth' }), 260);
    return () => window.clearTimeout(t);
  }, [openId]);
  // round 12 (R10-7): a guided choice brings the camera back to this part, on a phone too (it opens the model strip).
  // A choice that resizes the body makes the stage re-frame the whole unit about 260 ms later; this lands after it.
  const lookAfterChoice = (e: React.MouseEvent): void => {
    if (!(e.target as Element | null)?.closest?.('.choice-tile, .choice-toggle')) return;
    const before = useBuilder.getState().build;
    window.setTimeout(() => {
      if (useBuilder.getState().build === before) return; // refused, or the choice that was already on
      focusStage({ moduleIds: choiceView(modules), pad: 40 }, { delay: CHOICE_LOOK_MS });
    }, 0);
  };
  return (
    <section className="part-block" data-open={Boolean(open)} aria-label={name} onClickCapture={lookAfterChoice}>
      <header className="part-block-head">
        <span className="part-block-art" aria-hidden="true"><PartPicture def={first.def} params={first.params} size={44} /></span>
        <div className="part-block-text">
          <h4 className="part-block-name">{name}</h4>
          {note && <p className="part-block-note">{note}</p>}
        </div>
        <button type="button" className="icon-btn" aria-label={`Show ${name} on the model`} title="Show on the model" onClick={() => { focusStage({ moduleIds: modules.map((m) => m.placed.id), pad: 30 }); glowParts(modules.map((m) => m.placed.id)); }}>
          <IconTarget size={16} />
        </button>
        {/* one part: the same menu as a right-click on it */}
        {modules.length === 1 && <MoreButton target={{ kind: 'part', id: first.placed.id }} name={name} />}
      </header>
      <PartChoices modules={modules} keys={keys} mute={mute} />
      <div className="part-block-more">
        <span className="part-block-more-label">Every option{modules.length > 1 ? ' for' : ''}</span>
        {modules.map((m) => {
          const on = open?.placed.id === m.placed.id;
          return (
            <button key={m.placed.id} type="button" className="chip chip-small" aria-pressed={on} aria-expanded={on} onClick={() => (on ? a.select(null) : a.focusModule(m.placed.id))}>
              {modules.length > 1 ? where(m) || m.def.name : on ? 'Hide' : 'Open'}
            </button>
          );
        })}
      </div>
      {open && (
        <div className="part-block-inspector" ref={inspectorRef} id={`part-options-${first.def.type}`}>
          <div className="part-block-inspector-head">
            <span className="part-block-inspector-title">Every option{where(open) ? ` · ${where(open)}` : ''}</span>
            <button type="button" className="icon-btn card-toggle" aria-expanded="true" aria-controls={`part-options-${first.def.type}`} aria-label={`Close every option of ${name}`} title="Close" onClick={() => a.select(null)}>
              <IconChevronDown size={16} className="chev" data-open="true" />
            </button>
          </div>
          <Inspector module={open} />
        </div>
      )}
    </section>
  );
}

export function ChapterView({ chapter, number, total }: { chapter: LiveChapter; number: number; total: number }) {
  const resolved = useResolved();
  const selectedId = useBuilder((s) => s.selectedModuleId);
  const def: ChapterDef = chapter.def;
  const build = resolved.build;
  const single = singleDeck(build.base, resolved.decks.length);
  // parts grouped by kind, in the order the flow lists its choices
  const types = [...new Set([...Object.keys(def.choices), ...def.types])];
  const blocks = types
    .map((type) => ({ type, modules: resolved.modules.filter((m) => m.def.type === type).sort((x, y) => (x.placed.deck ?? 0) * 100 + (x.placed.channel ?? 0) - ((y.placed.deck ?? 0) * 100 + (y.placed.channel ?? 0))), keys: def.choices[type] ?? (getModuleDef(type)?.params.filter((p) => p.level === 'basic' && p.type !== 'text' && p.type !== 'color').slice(0, 4).map((p) => p.key) ?? []) }))
    .filter((b) => b.modules.length > 0 && b.keys.length > 0);
  const offers = (def.add ?? []).filter((o) => !resolved.modules.some((m) => m.def.type === o.type));
  const decks = resolved.decks.length ? resolved.decks : [1];
  return (
    <div className="chapter" role="tabpanel" aria-labelledby={`chapter-tab-${def.id}`}>
      <header className="chapter-head">
        {/* UI16 (D-2): no "Part 2 of 8" eyebrow: the numbered pill in the chapter row says where you are */}
        <span className="sr-only">{def.group && def.group !== 'parts' ? GROUP_LABEL[def.group] : `Part ${number} of ${total}`}</span>
        <h3 className="chapter-title">{def.title}</h3>
        <p className="chapter-coach">{def.coach}</p>
      </header>
      {def.widget === 'body' && <BodyChapter />}
      {def.widget === 'finish' && <FinishChapter />}
      {def.widget === 'engraving' && <EngravingChapter />}
      {def.widget === 'decks' && <DecksWidget resolved={resolved} />}
      {def.widget === 'channels' && <ChannelsWidget resolved={resolved} />}
      {def.widget === 'sockets' && <SocketsWidget build={build} />}
      {def.widget === 'addon-kind' && <AddonKindWidget resolved={resolved} />}
      {blocks.map((b) => <PartBlock key={b.type} modules={b.modules} keys={b.keys} single={single} selectedId={selectedId} mute={build.base === 'turntable' ? OFF_TOPIC : undefined} />)}
      {def.id !== BODY && def.id !== FINISH && def.id !== ENGRAVING && blocks.length === 0 && !def.widget && offers.length === 0 && (
        <p className="quiet-note">Nothing on the board for this part yet. Add it from All parts.</p>
      )}
      {offers.length > 0 && (
        <div className="add-offers">
          {blocks.length === 0 && !def.widget && <p className="chapter-empty">Not on the board yet.</p>}
          {offers.map((o) => <AddOffer key={o.type} offer={o} decks={single ? [1] : decks} />)}
        </div>
      )}
      <p className="chapter-done"><span className="chapter-done-mark" data-done={chapter.done} aria-hidden="true"><IconCheck size={11} /></span>{def.doneText}</p>
    </div>
  );
}
