import { useEffect, useMemo, useRef } from 'react';
import type { ReactElement } from 'react';
import { useBuilder } from '../../core/store';
import type { ParamDef, ParamValue, ResolvedModule } from '../../core/types';
import { Slider } from '../controls/Slider';
import { IconCheck } from '../icons';
import { partPicture } from '../partPicture';

/** A picture's content as text, so two options that draw the same thing can be told apart from two that do not. */
const signature = (el: ReactElement | null): string => {
  try { return JSON.stringify(el, (k, v) => (k.startsWith('_') || k === 'ref' ? undefined : v)) ?? ''; } catch { return Math.random().toString(); }
};

interface Preview { key: string; value: ParamValue; raws: Array<[string, ParamValue | undefined]> }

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

  /** one choice for every part of this kind here: one undo step */
  const apply = (key: string, value: ParamValue): void => {
    endPreview();
    a.beginGesture();
    for (const id of ids) a.setModuleParam(id, key, value, true);
    a.endGesture();
  };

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
        const pics = pictures.get(p.key) ?? null;
        const value = String(chosen(p));
        const many = (p.options?.length ?? 0) > 6;
        return (
          <div key={p.key} className="choice">
            <div className="choice-head">
              <span className="choice-label">{p.label}</span>
              {say(p.help) && <span className="choice-help">{say(p.help)}</span>}
            </div>
            <div className="choice-tiles" role="group" aria-label={p.label} data-art={Boolean(pics)} data-many={many} onPointerLeave={endPreview}>
              {(p.options ?? []).map((o, i) => (
                <button
                  key={o.value} type="button" className="choice-tile" aria-pressed={o.value === value}
                  onClick={() => apply(p.key, o.value)}
                  onPointerEnter={(e) => { if (e.pointerType === 'mouse' && o.value !== value) startPreview(p.key, o.value); else if (e.pointerType === 'mouse') endPreview(); }}
                >
                  {pics && <span className="choice-art" aria-hidden="true">{pics[i]}</span>}
                  <span className="choice-name">{o.label}</span>
                  {say(o.hint) && !many && <span className="choice-hint">{say(o.hint)}</span>}
                  <span className="choice-tick" aria-hidden="true"><IconCheck size={12} /></span>
                </button>
              ))}
            </div>
          </div>
        );
      })}
      {toggles.length > 0 && (
        <div className="choice-toggles" role="group" aria-label={`${def.name} extras`}>
          {toggles.map((p) => {
            const on = Boolean(first.params[p.key] ?? p.default);
            return (
              <button key={p.key} type="button" className="choice-toggle" role="switch" aria-checked={on} onClick={() => apply(p.key, !on)}>
                <span className="choice-toggle-mark" aria-hidden="true">{on && <IconCheck size={13} />}</span>
                <span className="choice-toggle-text">
                  <span className="choice-name">{p.label}</span>
                  {say(p.help) && <span className="choice-hint">{say(p.help)}</span>}
                </span>
              </button>
            );
          })}
        </div>
      )}
    </div>
  );
}
