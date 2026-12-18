import { useEffect, useMemo, useRef, useState } from 'react';
import type { ReactElement } from 'react';
import { useBuilder } from '../../core/store';
import type { ParamDef, ParamValue, ResolvedModule } from '../../core/types';
import { SIZE_KEYS, applyChoice, fitsThisBodyIndex, mmOf, pinnedGrowth, previewChoice, refusedOf, resizesOn } from './sizing';
import type { SizePreview } from './sizing';
import { Slider } from '../controls/Slider';
import { IconCheck } from '../icons';
import { partPicture } from '../partPicture';

/** A picture's content as text, so two options that draw the same thing can be told apart from two that do not. */
const signature = (el: ReactElement | null): string => {
  try { return JSON.stringify(el, (k, v) => (k.startsWith('_') || k === 'ref' ? undefined : v)) ?? ''; } catch { return Math.random().toString(); }
};

interface Preview { key: string; value: ParamValue; raws: Array<[string, ParamValue | undefined]> }

/**
 * Size options drawn to scale (R7-4: ten platter sizes used to show ten identical drawings). The size comes from the
 * option's own label ("6 inch (152 mm)"), the shape from the kind of part: a wheel is a circle, a fader a slot, a
 * pad a square. The largest option fills the tile; "Any size" is a dashed outline.
 */
function ScaleArt({ type, mm, max }: { type: string; mm: number | null; max: number }) {
  const S = 64;
  const f = mm === null ? 0.62 : Math.max(0.12, mm / max);
  const d = (S - 4) * f;
  const c = S / 2;
  const dashed = mm === null ? '3 3' : undefined;
  const stroke = 'var(--text-2)';
  let shape: ReactElement;
  if (type === 'jog' || type === 'platter') {
    shape = (
      <>
        <circle cx={c} cy={c} r={d / 2} fill="var(--bg)" stroke={stroke} strokeWidth="1.3" strokeDasharray={dashed} />
        {mm !== null && <circle cx={c} cy={c} r={Math.max(1.5, d * 0.16)} fill="var(--border-strong)" />}
      </>
    );
  } else if (type === 'tempo' || type === 'crossfader' || type === 'fader-bank' || type === 'channel-strip') {
    shape = (
      <>
        <rect x={c - 2} y={c - d / 2} width="4" height={d} rx="2" fill="var(--border-strong)" strokeDasharray={dashed} />
        <rect x={c - 7} y={c - 3} width="14" height="6" rx="1.5" fill="var(--text)" />
      </>
    );
  } else {
    shape = <rect x={c - d / 2} y={c - d / 2} width={d} height={d} rx={Math.max(1.5, d * 0.14)} fill="var(--bg)" stroke={stroke} strokeWidth="1.3" strokeDasharray={dashed} />;
  }
  return <svg className="scale-art" width={S} height={S} viewBox={`0 0 ${S} ${S}`} aria-hidden="true">{shape}</svg>;
}

/** the key of one option in the preview map */
const optKey = (key: string, value: ParamValue): string => `${key}\u0000${String(value)}`;

/**
 * What each option would do (cost, body growth, "No room", problems it adds), worked out a few options at a time
 * after the tiles are on screen, so they stay quick (round 11: every option, not only sizes).
 */
function useChoicePreviews(frozen: boolean, ids: string[], options: Array<[string, ParamValue]>): Record<string, SizePreview> {
  const build = useBuilder((s) => s.build);
  const dragging = useBuilder((s) => s.dragging);
  const [out, setOut] = useState<{ build: unknown; map: Record<string, SizePreview> }>({ build: null, map: {} });
  const idsKey = ids.join(','); const optionsKey = options.map(([k, v]) => optKey(k, v)).join('|');
  useEffect(() => {
    // a hover preview on the model is not a new starting point: keep the lines worked out for the real build
    if (options.length === 0 || dragging || frozen) return;
    let i = 0; let live = true; const map: Record<string, SizePreview> = {};
    let timer = 0;
    // a few options per slice (each is a few milliseconds), so the page never stalls on a long row of tiles
    const step = (): void => {
      if (!live) return;
      const t0 = performance.now();
      while (i < options.length && performance.now() - t0 < 40) {
        const [k, v] = options[i++];
        try { map[optKey(k, v)] = previewChoice(build, ids, k, v); } catch { /* no line on that tile */ }
      }
      setOut({ build, map: { ...map } });
      if (i < options.length) timer = window.setTimeout(step, 0);
    };
    timer = window.setTimeout(step, 120);
    return () => { live = false; window.clearTimeout(timer); };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [build, idsKey, optionsKey, dragging, frozen]);
  return out.map;
}

/**
 * One short line under a tile whose option changes the room its parts take: what it costs and what happens to the
 * body ("+$110 est. · body 52 mm wider"), or "No room on this body" (the tile is then disabled). R7-19: a tile whose
 * tap the settle pass would refuse reads its reason instead and is disabled the same way.
 */
export function costLine(p: SizePreview | undefined, chosen: boolean, size: boolean, grow = '', fitsHere = false): string {
  if (!p || chosen) return '';
  // R7-19: the tap would be refused by the settle pass (a pinned height and a motor jog): say why, as "No room" does
  const refused = refusedOf(p);
  if (refused) return refused;
  // UI14: on a body the person set themselves, a choice that needs more room asks first, and the one that fits says so
  if (grow) {
    const price = Math.round(p.priceDelta);
    return [`Body grows ${grow}`, price > 0 ? `+$${price.toLocaleString('en-US')} est.` : ''].filter(Boolean).join(' · ');
  }
  if (fitsHere) return 'Fits this body';
  if (!p.fits) return 'No room on this body';
  if (!size && !p.resizes) return '';
  const price = Math.round(p.priceDelta);
  const bits = [price ? `${price > 0 ? '+' : '\u2212'}$${Math.abs(price).toLocaleString('en-US')} est.` : '', p.grows ? `body ${p.grows}` : p.how === 'nudged' || p.how === 'tidied' ? 'moves parts' : ''].filter(Boolean);
  return bits.join(' · ');
}

/** UI16 (D-7): "5 inch (127 mm)" as a name and a grey size under it. Labels without a bracket stay whole. */
export function splitLabel(label: string): { main: string; sub: string } {
  const m = /^(.+?)\s*\(([^()]+)\)$/.exec(label.trim());
  return m ? { main: m[1], sub: m[2] } : { main: label, sub: '' };
}
/**
 * UI16 (D-7): the tile's cost line in one short line ("+$110 est. · body grows"). The millimetres stay in the full
 * line (the tile's description and title), the hover preview under the tiles and the toast after the tap.
 */
export function shortCost(cost: string): string {
  return cost
    .replace(/\bBody grows \d+ mm [a-z]+(?: and \d+ mm [a-z]+)?/, 'Body grows')
    .replace(/\bbody \d+ mm [a-z]+(?: and \d+ mm [a-z]+)?/, 'body grows')
    .trim();
}

/** The problems an option would add, said on its tile before the tap ("Adds a problem: Deck 1 has no cue button"). */
export function warnLine(p: SizePreview | undefined, chosen: boolean): string {
  // a tile whose tap is refused (no room, or R7-19's settle refusal) adds nothing: its reason is the one line it shows
  if (!p || chosen || !p.fits || refusedOf(p) || p.newIssues.length === 0) return '';
  const more = p.newIssues.length - 1;
  return `Adds a problem: ${p.newIssues[0]}${more > 0 ? ` (and ${more} more)` : ''}`;
}

/**
 * The few options of one kind of part that matter in this chapter, as large picture tiles.
 * A choice applies to every part of that kind the chapter covers (both decks, every channel) as one undo step.
 * Hovering a tile with a mouse previews it on the model; moving away puts the build back exactly as it was.
 */
export function PartChoices({ modules, keys, mute }: { modules: ResolvedModule[]; keys: string[]; /** catalog notes that match are left out (words that do not belong on this kind of gear) */ mute?: RegExp }) {
  const a = useBuilder.getState();
  const say = (text?: string): string | undefined => (text && mute && mute.test(text) ? undefined : text);
  const first = modules[0];
  const def = first.def;
  const ids = modules.map((m) => m.placed.id);
  const preview = useRef<Preview | null>(null);
  const hoverTimer = useRef(0);
  // a tile that changes the room its parts take (a size, play and cue side by side, ...) under the pointer or keyboard
  // focus: its cost is said under the row, and nothing changes until the tap
  const [sizeHover, setSizeHover] = useState<{ key: string; value: ParamValue } | null>(null);

  const endPreview = (): void => {
    window.clearTimeout(hoverTimer.current);
    const p = preview.current;
    if (!p) return;
    preview.current = null;
    const s = useBuilder.getState();
    for (const [id, raw] of p.raws) s.setModuleParam(id, p.key, raw as ParamValue, true);
  };
  const startPreview = (key: string, value: ParamValue): void => {
    window.clearTimeout(hoverTimer.current);
    hoverTimer.current = window.setTimeout(() => {
      endPreview();
      const s = useBuilder.getState();
      if (s.dragging) return;
      const raws = ids.map((id) => [id, s.build.modules.find((m) => m.id === id)?.params[key]] as [string, ParamValue | undefined]);
      preview.current = { key, value, raws };
      for (const id of ids) s.setModuleParam(id, key, value, true);
    }, 220);
  };
  // a preview never outlives its tiles (a chapter change by keyboard while the mouse rests on a tile)
  useEffect(() => endPreview, []); // eslint-disable-line react-hooks/exhaustive-deps

  /** one choice for every part of this kind here: one undo step. Every choice makes room for itself (R7-1, round 11). */
  const apply = (key: string, value: ParamValue, grow = false): void => {
    endPreview();
    applyChoice(ids, key, value, grow ? { grow: true } : undefined);
  };
  const build = useBuilder((s) => s.build);

  // the value the person has chosen (not the one being previewed)
  const chosen = (p: ParamDef): ParamValue => {
    const pv = preview.current;
    if (pv && pv.key === p.key) return pv.raws[0]?.[1] ?? p.default;
    return first.params[p.key] ?? p.default;
  };
  const params = { ...first.params };
  // while a tile is being previewed the other options keep showing what is really chosen
  const pv = preview.current;
  if (pv) params[pv.key] = (pv.raws[0]?.[1] ?? def.params.find((p) => p.key === pv.key)?.default ?? first.params[pv.key]) as ParamValue;

  const shown = keys
    .map((k) => def.params.find((p) => p.key === k))
    .filter((p): p is ParamDef => Boolean(p) && (!p!.visibleIf || p!.visibleIf.in.includes(params[p!.visibleIf.key])));
  const paramsKey = JSON.stringify(params);
  // pictures per option, and whether they tell the options apart at all
  const pictures = useMemo(() => {
    const out = new Map<string, Array<ReactElement | null> | null>();
    for (const p of shown) {
      if (p.type !== 'select' || !p.options) continue;
      const els = p.options.map((o) => partPicture(def, { ...params, [p.key]: o.value }, 64));
      const sigs = new Set(els.map(signature));
      out.set(p.key, sigs.size > 1 && els.every(Boolean) ? els : null);
    }
    return out;
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [def, paramsKey, shown.map((p) => p.key).join(',')]);

  const selects = shown.filter((p) => p.type === 'select');
  const toggles = shown.filter((p) => p.type === 'toggle');
  // every option of every tile is worked out (round 11): sizes first, then the other selects, then the switches
  const sorted = [...selects.filter((p) => SIZE_KEYS.has(p.key)), ...selects.filter((p) => !SIZE_KEYS.has(p.key))];
  const asked: Array<[string, ParamValue]> = [
    ...sorted.flatMap((p) => (p.options ?? []).filter((o) => o.value !== chosen(p)).map((o) => [p.key, o.value] as [string, ParamValue])),
    ...toggles.map((p) => [p.key, !(first.params[p.key] ?? p.default)] as [string, ParamValue]),
  ];
  const costs = useChoicePreviews(Boolean(preview.current), ids, asked);
  const previewOf = (key: string, value: ParamValue): SizePreview | undefined => costs[optKey(key, value)];
  /** a tile whose option changes the room its parts take says what it costs and is never tried on the model before the tap */
  const textOnly = (key: string, value: ParamValue): boolean => SIZE_KEYS.has(key) || (previewOf(key, value)?.resizes ?? resizesOn(useBuilder.getState().build, ids, key, value));
  const ranges = shown.filter((p) => p.type === 'range');
  if (shown.length === 0) return null;

  return (
    <div className="choices">
      {ranges.map((p) => (
        <Slider
          key={p.key} label={p.label} help={p.help && p.help.length <= 90 ? say(p.help) : undefined} value={Number(first.params[p.key] ?? p.default)} min={p.min ?? 0} max={p.max ?? 100}
          step={p.step ?? 1} unit={p.unit} onChange={(v, t) => { for (const id of ids) a.setModuleParam(id, p.key, v, t); }}
        />
      ))}
      {selects.map((p) => {
        const value = String(chosen(p));
        const many = (p.options?.length ?? 0) > 6;
        // sizes are drawn to scale from their labels when at least two of them name a size in mm
        const mms = (p.options ?? []).map((o) => mmOf(o.label));
        const scaled = SIZE_KEYS.has(p.key) && mms.filter((x) => x !== null).length >= 2;
        const maxMm = Math.max(...mms.map((x) => x ?? 0), 1);
        const pics = scaled ? null : pictures.get(p.key) ?? null;
        const sizeKey = SIZE_KEYS.has(p.key);
        // a row whose tiles can change the room the parts take: the cost of the tile under the pointer is said under it
        const roomy = sizeKey || (p.options ?? []).some((o) => o.value !== value && previewOf(p.key, o.value)?.resizes);
        const hovered = sizeHover?.key === p.key ? (p.options ?? []).find((o) => o.value === sizeHover.value) : undefined;
        const hp = hovered ? previewOf(p.key, hovered.value) : undefined;
        const opts = p.options ?? [];
        const grows = opts.map((o) => (o.value === value ? '' : pinnedGrowth(build, previewOf(p.key, o.value))));
        const fitAt = sizeKey ? fitsThisBodyIndex(build, opts.map((o) => (o.value === value ? undefined : previewOf(p.key, o.value))), opts.findIndex((o) => o.value === value)) : -1;
        const hi = hovered ? opts.indexOf(hovered) : -1;
        const hoveredCost = hovered && hovered.value !== value ? [costLine(hp, false, sizeKey, grows[hi] ?? '', hi === fitAt), warnLine(hp, false)].filter(Boolean).join(' · ') : '';
        const previewText = hovered && hovered.value !== value ? `${hovered.label}: ${hoveredCost || (!hp ? 'working out the cost' : 'no change to the price or the body')}` : '';
        return (
          <div key={p.key} className="choice">
            <div className="choice-head">
              <span className="choice-label">{p.label}</span>
              {say(p.help) && <span className="choice-help">{say(p.help)}</span>}
            </div>
            <div
              className="choice-tiles" role="group" aria-label={p.label} data-art={Boolean(pics) || scaled} data-scaled={scaled || undefined} data-many={many} data-param={p.key}
              onPointerLeave={() => { endPreview(); setSizeHover((h) => (h && h.key === p.key ? null : h)); }}
            >
              {(p.options ?? []).map((o, i) => {
                const op = previewOf(p.key, o.value);
                const grow = grows[i];
                const cost = costLine(op, o.value === value, sizeKey, grow, i === fitAt);
                const warn = warnLine(op, o.value === value);
                const noRoom = (op?.fits === false || !!refusedOf(op)) && o.value !== value && !grow;
                return (
                  <button
                    key={o.value} type="button" className="choice-tile" aria-pressed={o.value === value} data-no-room={noRoom || undefined}
                    aria-disabled={noRoom || undefined} data-warn={warn ? true : undefined}
                    aria-description={[cost, warn].filter(Boolean).join('. ') || undefined} data-previewing={(hovered?.value === o.value && o.value !== value) || undefined}
                    data-grows={grow ? true : undefined} data-fits-here={i === fitAt || undefined}
                    onClick={() => { setSizeHover(null); if (noRoom) return; apply(p.key, o.value, !!grow); }}
                    onPointerEnter={(e) => {
                      if (e.pointerType !== 'mouse') return;
                      // a choice that changes the room its parts take is never applied before the tap: it only says what
                      // it would cost (round 9 for sizes, round 11 for every such option)
                      const sizes = o.value !== value && textOnly(p.key, o.value);
                      if (sizes) { setSizeHover({ key: p.key, value: o.value }); endPreview(); return; }
                      setSizeHover(o.value !== value && warn ? { key: p.key, value: o.value } : null);
                      if (o.value !== value) startPreview(p.key, o.value); else endPreview();
                    }}
                    onFocus={() => { if (o.value !== value && (roomy || warn)) setSizeHover({ key: p.key, value: o.value }); }}
                    onBlur={() => setSizeHover((h) => (h && h.key === p.key && h.value === o.value ? null : h))}
                  >
                    {scaled && <span className="choice-art" aria-hidden="true"><ScaleArt type={def.type} mm={mms[i]} max={maxMm} /></span>}
                    {pics && <span className="choice-art" aria-hidden="true">{pics[i]}</span>}
                    {/* UI16 (D-7): "5 inch" with a grey "127 mm" under it, and one short cost line pinned to the bottom */}
                    <span className="choice-name">{splitLabel(o.label).main}</span>
                    {splitLabel(o.label).sub && <span className="choice-sub num">{splitLabel(o.label).sub}</span>}
                    {say(o.hint) && !many && <span className="choice-hint">{say(o.hint)}</span>}
                    {cost && <span className="choice-cost num" title={cost}>{shortCost(cost)}</span>}
                    {warn && <span className="choice-cost choice-warn" data-warn="true">{warn}</span>}
                    <span className="choice-tick" aria-hidden="true"><IconCheck size={12} /></span>
                  </button>
                );
              })}
            </div>
            {(roomy || (p.options ?? []).some((o) => warnLine(previewOf(p.key, o.value), o.value === value))) && <p className="choice-preview num" aria-live="polite" data-empty={!previewText}>{previewText}</p>}
          </div>
        );
      })}
      {toggles.length > 0 && (
        <div className="choice-toggles" role="group" aria-label={`${def.name} extras`}>
          {toggles.map((p) => {
            const on = Boolean(first.params[p.key] ?? p.default);
            const op = previewOf(p.key, !on);
            const cost = costLine(op, false, false);
            const warn = warnLine(op, false);
            const noRoom = op?.fits === false || !!refusedOf(op);
            return (
              <button
                key={p.key} type="button" className="choice-toggle" role="switch" aria-checked={on} data-no-room={noRoom || undefined} aria-disabled={noRoom || undefined}
                data-warn={warn ? true : undefined} aria-description={[cost, warn].filter(Boolean).join('. ') || undefined}
                onClick={() => { if (!noRoom) apply(p.key, !on); }}
              >
                <span className="choice-toggle-mark" aria-hidden="true">{on && <IconCheck size={13} />}</span>
                <span className="choice-toggle-text">
                  <span className="choice-name">{p.label}</span>
                  {say(p.help) && <span className="choice-hint">{say(p.help)}</span>}
                  {cost && <span className="choice-cost num">{cost}</span>}
                  {warn && <span className="choice-cost choice-warn" data-warn="true">{warn}</span>}
                </span>
              </button>
            );
          })}
        </div>
      )}
    </div>
  );
}
