import { useMemo, useState } from 'react';
import { motion } from 'framer-motion';
import { allModuleDefs } from '../core/registry';
import { useBuilder } from '../core/store';
import type { Build, ModuleCategory, ModuleDef } from '../core/types';
import type { ReactNode } from 'react';
import { IconClose, IconFaders, IconJog, IconKnob, IconList, IconPad, IconPlus, IconScreen, IconSearch } from './icons';
import { beginPartDrag } from './dragPart';
import { useUi } from './uiState';

const CATEGORIES: Array<{ id: ModuleCategory; label: string }> = [
  { id: 'deck', label: 'Deck' },
  { id: 'mixer', label: 'Mixer' },
  { id: 'fx', label: 'FX' },
  { id: 'browse', label: 'Browse' },
  { id: 'display', label: 'Display' },
  { id: 'single', label: 'Single controls' },
];

const CATEGORY_ICON: Record<string, ReactNode> = {
  deck: <IconJog size={20} />,
  mixer: <IconFaders size={20} />,
  fx: <IconKnob size={20} />,
  browse: <IconList size={20} />,
  display: <IconScreen size={20} />,
  single: <IconPad size={20} />,
};

const slotCount = (def: ModuleDef) => (def.scope === 'deck' ? 4 : def.scope === 'channel' ? 6 : 0);

function usedSlots(build: Build, def: ModuleDef): Set<number> {
  const used = new Set<number>();
  for (const m of build.modules) {
    if (m.type !== def.type) continue;
    const n = def.scope === 'deck' ? m.deck : m.channel;
    if (n) used.add(n);
  }
  return used;
}

function CatalogCard({ def, showOrigin, onAdd }: { def: ModuleDef; showOrigin?: boolean; onAdd(def: ModuleDef, slot?: number): void }) {
  const build = useBuilder((s) => s.build);
  const count = slotCount(def);
  const used = useMemo(() => usedSlots(build, def), [build, def]);
  const firstFree = Array.from({ length: count }, (_, i) => i + 1).find((n) => !used.has(n)) ?? 1;
  const [picked, setPicked] = useState<number | null>(null);
  const slot = picked ?? firstFree;
  const taken = def.unique && (count ? used.has(slot) : build.modules.some((m) => m.type === def.type));
  const noun = def.scope === 'deck' ? 'Deck' : 'Channel';
  return (
    <motion.li
      layout className="catalog-card" data-draggable={!taken}
      onPointerDown={(e) => {
        // the slot buttons keep their own press; everything else on the row can start a drag onto the model
        if (taken || (e.target as HTMLElement).closest('.slot-picker')) return;
        beginPartDrag(e, { kind: 'add', def, picked: count ? picked : null }, def.name);
      }}
    >
      <span className="catalog-icon" aria-hidden="true">{CATEGORY_ICON[def.category] ?? <IconPad size={20} />}</span>
      <div className="catalog-text" title={`${def.blurb} From: ${def.origin}`}>
        <h4 className="catalog-name">{def.name}</h4>
        <p className="catalog-blurb">{def.blurb}</p>
        {showOrigin && <p className="catalog-origin">From: {def.origin}</p>}
      </div>
      <div className="catalog-actions">
        {count > 0 && (
          <div className="slot-picker" role="group" aria-label={`${noun} for ${def.name}`}>
            <span className="slot-label">{noun}</span>
            {Array.from({ length: count }, (_, i) => i + 1).map((n) => (
              <button key={n} type="button" className="slot num" aria-pressed={n === slot} data-used={used.has(n)} onClick={() => setPicked(n)}>
                {n}
              </button>
            ))}
          </div>
        )}
        <button type="button" className="btn btn-small btn-tint" disabled={taken} onClick={() => onAdd(def, count ? slot : undefined)}>
          {taken ? 'Added' : <><IconPlus size={14} />Add</>}
        </button>
      </div>
    </motion.li>
  );
}

export default function CatalogSheet() {
  const base = useBuilder((s) => s.build.base);
  const close = useUi((s) => s.closeSheets);
  const defs = useMemo(() => allModuleDefs(), []);
  const available = CATEGORIES.filter((c) => defs.some((d) => d.category === c.id));
  const [category, setCategory] = useState<ModuleCategory>(available[0]?.id ?? 'deck');
  const [query, setQuery] = useState('');

  const q = query.trim().toLowerCase();
  const shown = useMemo(() => {
    const list = q
      ? defs.filter((d) => `${d.name} ${d.blurb} ${d.origin}`.toLowerCase().includes(q))
      : defs.filter((d) => d.category === category);
    const rank = (d: ModuleDef) => (d.suggestedFor.includes(base) ? 0 : 1);
    return [...list].sort((a, b) => rank(a) - rank(b));
  }, [defs, q, category, base]);

  // small group labels: by category while searching, otherwise suggested parts first
  const groups = useMemo(() => {
    const out: Array<{ key: string; label: string; items: ModuleDef[] }> = [];
    if (q) {
      for (const c of CATEGORIES) out.push({ key: c.id, label: c.label, items: shown.filter((d) => d.category === c.id) });
      out.push({ key: 'other', label: 'Other', items: shown.filter((d) => !CATEGORIES.some((c) => c.id === d.category)) });
    } else {
      const suggested = shown.filter((d) => d.suggestedFor.includes(base));
      const rest = shown.filter((d) => !d.suggestedFor.includes(base));
      out.push({ key: 'suggested', label: 'Suggested for your build', items: suggested });
      out.push({ key: 'rest', label: suggested.length ? 'Also fits' : CATEGORIES.find((c) => c.id === category)?.label ?? 'All', items: rest });
    }
    return out.filter((g) => g.items.length > 0);
  }, [shown, q, base, category]);

  const add = (def: ModuleDef, slot?: number) => {
    const s = useBuilder.getState();
    const id = s.addModule(def.type, def.scope === 'deck' ? { deck: slot } : def.scope === 'channel' ? { channel: slot } : {});
    if (!id) return;
    s.setStep('layout');
    s.focusModule(id);
    close();
  };

  return (
    <div className="sheet-inner" role="dialog" aria-label="Add a component">
      <header className="sheet-head">
        <div>
          <h2 className="sheet-title">Add a component</h2>
          <p className="sheet-sub">Any section from any kind of gear fits on your build.</p>
          <p className="sheet-sub drag-tip">Drag a part onto the model, or tap to add it.</p>
        </div>
        <button type="button" className="icon-btn" aria-label="Close catalog" onClick={close}><IconClose size={18} /></button>
      </header>
      <div className="catalog-tools">
        <label className="search">
          <IconSearch size={16} />
          <span className="sr-only">Search components</span>
          <input type="search" placeholder="Search components" value={query} autoFocus onChange={(e) => setQuery(e.target.value)} />
          {query && (
            <button type="button" className="search-clear" aria-label="Clear search" onClick={() => setQuery('')}><IconClose size={14} /></button>
          )}
        </label>
        <div className="catalog-tabs" role="group" aria-label="Category">
          {CATEGORIES.map((c) => (
            <button
              key={c.id} type="button" className="chip" aria-pressed={!q && c.id === category}
              disabled={!available.includes(c)} onClick={() => { setCategory(c.id); setQuery(''); }}
            >
              {c.label}
            </button>
          ))}
        </div>
      </div>
      <div className="sheet-body">
        {shown.length === 0 ? (
          <div className="catalog-empty">
            <span className="catalog-empty-icon" aria-hidden="true"><IconSearch size={22} /></span>
            <p className="catalog-empty-title">{q ? `Nothing matches “${query.trim()}”.` : 'Nothing in this category yet.'}</p>
            <p className="catalog-empty-sub">{q ? 'Try a shorter word, or browse a category instead.' : 'Pick another category to keep building.'}</p>
            {q && <button type="button" className="btn btn-small btn-fill" onClick={() => setQuery('')}>Clear search</button>}
          </div>
        ) : (
          groups.map((g) => (
            <section key={g.key} className="catalog-group" aria-label={g.label}>
              <h3 className="group-title">{g.label}<span className="count num">{g.items.length}</span></h3>
              <ul className="catalog-list">
                {g.items.map((d) => <CatalogCard key={d.type} def={d} showOrigin={Boolean(q)} onAdd={add} />)}
              </ul>
            </section>
          ))
        )}
      </div>
    </div>
  );
}
