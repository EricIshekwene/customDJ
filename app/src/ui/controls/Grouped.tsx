import { useRef } from 'react';
import type { ParamDef } from '../../core/types';

export interface ParamGroup { group: string; params: ParamDef[] }

/** Params in the order the catalog lists them, split by `group`. */
export function groupParams(params: ParamDef[]): ParamGroup[] {
  const groups: ParamGroup[] = [];
  for (const p of params) {
    const g = groups.find((x) => x.group === p.group);
    if (g) g.params.push(p); else groups.push({ group: p.group, params: [p] });
  }
  return groups;
}

const LOOK_KEY = /color|colour|finish|style|shape|cap|led|light|ring|top|rim|look|label|legend|skin|display|screen/i;
/** For a part with a long list and no useful groups: Size, Look and Behaviour, from the kind of each option. */
export function autoGroups(params: ParamDef[]): ParamGroup[] {
  const pick = (p: ParamDef): string => {
    if (p.type === 'range') return /mm|in|%/.test(p.unit ?? 'mm') && !/bright|speed|time/i.test(p.key) ? 'Size' : 'Behaviour';
    if (p.type === 'color' || p.type === 'text') return 'Look';
    if (/size|count|rows|cols|columns|length|width|height|travel/i.test(p.key)) return 'Size';
    if (p.type === 'toggle') return LOOK_KEY.test(p.key) ? 'Look' : 'Behaviour';
    return LOOK_KEY.test(p.key) ? 'Look' : 'Behaviour';
  };
  const out: ParamGroup[] = [{ group: 'Size', params: [] }, { group: 'Look', params: [] }, { group: 'Behaviour', params: [] }];
  for (const p of params) out.find((g) => g.group === pick(p))!.params.push(p);
  return out.filter((g) => g.params.length > 0);
}

/**
 * How a part's options are laid out. One or two short groups stay a plain list with titles. Anything longer becomes
 * tabs, one group at a time: the catalog's own groups when it has several, else Size, Look and Behaviour.
 */
export function editorGroups(params: ParamDef[]): { tabs: boolean; groups: ParamGroup[] } {
  const own = groupParams(params);
  if (own.length >= 3 && params.length > 4) return { tabs: true, groups: own };
  if (params.length > 6) {
    const made = own.length >= 2 ? own : autoGroups(params);
    return { tabs: made.length > 1, groups: made };
  }
  return { tabs: false, groups: own };
}

/** Group tabs: a scrolling row of pills. Arrow keys move between tabs, as the tab pattern asks. */
export function GroupTabs({ id, groups, value, onChange }: { id: string; groups: ParamGroup[]; value: string; onChange(group: string): void }) {
  const row = useRef<HTMLDivElement>(null);
  const go = (to: number) => {
    const g = groups[(to + groups.length) % groups.length];
    onChange(g.group);
    window.requestAnimationFrame(() => {
      const el = row.current?.querySelector<HTMLElement>('[aria-selected="true"]');
      el?.focus();
      el?.scrollIntoView({ block: 'nearest', inline: 'nearest' });
    });
  };
  const at = Math.max(0, groups.findIndex((g) => g.group === value));
  return (
    <div className="group-tabs" role="tablist" aria-label="Sections" ref={row}
      onKeyDown={(e) => {
        if (e.key === 'ArrowRight') { e.preventDefault(); go(at + 1); }
        else if (e.key === 'ArrowLeft') { e.preventDefault(); go(at - 1); }
        else if (e.key === 'Home') { e.preventDefault(); go(0); }
        else if (e.key === 'End') { e.preventDefault(); go(groups.length - 1); }
      }}
    >
      {groups.map((g) => (
        <button
          key={g.group} type="button" role="tab" className="group-tab" id={`${id}-tab-${g.group}`} aria-selected={g.group === value}
          aria-controls={`${id}-panel`} tabIndex={g.group === value ? 0 : -1} data-group={g.group}
          onClick={(e) => { onChange(g.group); e.currentTarget.scrollIntoView({ block: 'nearest', inline: 'nearest' }); }}
        >
          {g.group}
        </button>
      ))}
    </div>
  );
}
