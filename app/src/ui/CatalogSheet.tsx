import { useEffect, useId, useMemo, useState } from 'react';
import { motion } from 'framer-motion';
import { MAX_CHANNELS, MAX_DECKS } from '../core/defaults';
import { partPrice } from '../core/pricing/partPrice';
import { allModuleDefs, getModuleDef } from '../core/registry';
import { partName } from '../core/place';
import * as storeModule from '../core/store';
import { addCostNote, isFull, useBuilder } from '../core/store';
import type { Build, ModuleCategory, ModuleDef, Params } from '../core/types';
import { useTools } from './command/state';
import { singleDeck } from './guide/flows';
import { IconClose, IconPlus, IconSearch, PartGlyph } from './icons';
import { beginPartDrag } from './dragPart';
import { PartPicture } from './partPicture';
import { TOUCH_QUERY, useTapWord } from './pointerWords';
import { plainName, showUndoToast } from './Toast';
import { usd, useUi } from './uiState';

const CATEGORIES: Array<{ id: ModuleCategory; label: string }> = [
  { id: 'deck', label: 'Deck' },
  { id: 'mixer', label: 'Mixer' },
  { id: 'fx', label: 'FX' },
  { id: 'browse', label: 'Browse' },
  { id: 'display', label: 'Display' },
  { id: 'single', label: 'Single controls' },
];

/** "a jog wheel", "an EQ": the name of a part inside a sentence. Plural names ("pads") take no article. */
const withArticle = (thing: string): string => (/s$/.test(thing) && !/ss$/.test(thing) ? thing : `${/^[aeiou]/.test(thing) ? 'an' : 'a'} ${thing}`);

/** Said on every Add button while the build holds the most parts one unit takes. */
const FULL_WHY = 'Your build is full. Remove a part first, then add this one.';

/** A blurb without its sentences about decks, for gear that has one implicit deck. Kept whole when nothing else is left. */
function blurbFor(blurb: string, oneDeck: boolean): string {
  if (!oneDeck || !/\bdecks?\b/i.test(blurb)) return blurb;
  const kept = blurb.split(/(?<=[.!?])\s+/).filter((part) => !/\bdecks?\b/i.test(part)).join(' ').trim();
  return kept || blurb.replace(/\s*(for|on|per) (each|every|one|a) deck\b/gi, '').replace(/\s*\bper deck\b/gi, '');
}

const slotCount = (def: ModuleDef) => (def.scope === 'deck' ? MAX_DECKS : def.scope === 'channel' ? MAX_CHANNELS : 0);

/** A whole deck in one tap. Each bundle is a set of catalog parts with a few options preset. */
interface Bundle { id: string; name: string; blurb: string; parts: Array<{ type: string; params?: Params }> }
const BUNDLES: Bundle[] = [
  {
    id: 'club', name: 'Club deck', blurb: 'Full-size jog wheel, play and cue, tempo fader, hot cues, loop and a deck screen.',
    parts: [{ type: 'jog', params: { size: 'club' } }, { type: 'transport' }, { type: 'tempo' }, { type: 'hotcues' }, { type: 'loop' }, { type: 'deck-display' }],
  },
  {
    id: 'controller', name: 'Controller deck', blurb: '6 inch jog wheel, play and cue, tempo fader, performance pads and loop.',
    parts: [{ type: 'jog' }, { type: 'transport' }, { type: 'tempo' }, { type: 'pads' }, { type: 'loop' }],
  },
  {
    id: 'battle', name: 'Battle deck', blurb: '7 inch jog wheel, play and cue, performance pads and a tempo fader. Made for scratching.',
    parts: [{ type: 'jog', params: { size: '7in' } }, { type: 'transport' }, { type: 'pads' }, { type: 'tempo' }],
  },
];

/** What one add will cost, as the store works it out: the part, the bigger body it may need, and both together. */
interface AddEstimate { part: number; body: number; total: number; grows: boolean }
type EstimateAdd = (build: Build, type: string, opts?: { deck?: number; channel?: number; params?: Params }) => AddEstimate;
/** The store's `estimateAdd`, once it exists. Until then cards show the price of the part alone. */
function estimateAddFn(): EstimateAdd | null {
  const fn = (storeModule as unknown as Record<string, unknown>).estimateAdd;
  return typeof fn === 'function' ? (fn as EstimateAdd) : null;
}
/** The estimate for adding this part now. Worked out after the card has drawn, so a long list opens at once. */
function useAddEstimate(build: Build, type: string, deck: number | undefined, channel: number | undefined, skip: boolean): AddEstimate | null {
  const [found, setFound] = useState<{ key: Build; slot: string; value: AddEstimate } | null>(null);
  const slot = `${type}:${deck ?? ''}:${channel ?? ''}`;
  useEffect(() => {
    const fn = estimateAddFn();
    if (!fn || skip) return;
    const t = window.setTimeout(() => {
      try {
        const r = fn(build, type, { deck, channel });
        if (r && Number.isFinite(r.total)) setFound({ key: build, slot, value: r });
      } catch { /* keep the plain part price */ }
    }, 0);
    return () => window.clearTimeout(t);
  }, [build, type, deck, channel, slot, skip]);
  return found && found.key === build && found.slot === slot && !skip ? found.value : null;
}

const bundlePrice = (b: Bundle): number => b.parts.reduce((sum, p) => sum + partPrice(p.type, p.params), 0);

/** Adds every part of a bundle to one deck: one tidy block, one undo step (the store does both). Parts that deck already has are left alone. */
function addBundle(bundle: Bundle, deck: number): void {
  const s = useBuilder.getState();
  const before = s.build;
  const ids = s.addBundle(bundle.parts, deck);
  if (ids.length === 0) {
    const has = bundle.parts.every((part) => {
      const def = getModuleDef(part.type);
      return !def || (def.unique && before.modules.some((m) => m.type === part.type && (def.scope !== 'deck' || (m.deck ?? 1) === deck)));
    });
    useUi.getState().showToast(has
      ? `Deck ${deck} already has every part of the ${bundle.name.toLowerCase()}`
      : useBuilder.getState().lastLayout?.message || 'No room for a full deck. Remove a part first.');
    return;
  }
  const now = useBuilder.getState();
  now.setStep('layout');
  const tidied = now.lastLayout?.tidied ? now.lastLayout.message : '';
  showUndoToast(`Added ${bundle.name} to deck ${deck}${addCostNote(before, now.build, { size: true })}${tidied ? ` · ${tidied}` : ''}`);
}

function BundleCard({ bundle }: { bundle: Bundle }) {
  const modules = useBuilder((s) => s.build.modules);
  const used = useMemo(() => new Set(modules.filter((m) => m.type === 'jog').map((m) => m.deck ?? 1)), [modules]);
  const firstFree = Array.from({ length: MAX_DECKS }, (_, i) => i + 1).find((n) => !used.has(n)) ?? 1;
  const [picked, setPicked] = useState<number | null>(null);
  const deck = picked ?? firstFree;
  const price = useMemo(() => bundlePrice(bundle), [bundle]);
  const main = getModuleDef(bundle.parts[0].type);
  // short windows show one line of the description: a tap on the text shows all of it
  const [open, setOpen] = useState(false);
  return (
    <li
      className="catalog-card bundle-card" data-draggable="true" data-bundle={bundle.id}
      onPointerDown={(e) => {
        // a whole deck can be dragged onto the model too: it lands as one tidy block on the deck its card shows
        if ((e.target as HTMLElement).closest('.slot-picker, button')) return;
        beginPartDrag(e, { kind: 'bundle', name: bundle.name, deck, add: () => { addBundle(bundle, deck); setPicked(null); } }, `${bundle.name} · deck ${deck}`);
      }}
    >
      <span className="catalog-icon catalog-picture" aria-hidden="true">
        {main ? <PartPicture def={main} params={bundle.parts[0].params} /> : null}
      </span>
      <div className="catalog-text" data-open={open} title={bundle.blurb} onClick={() => setOpen((v) => !v)}>
        <h4 className="catalog-name">{bundle.name}</h4>
        <p className="catalog-blurb">{bundle.blurb}</p>
        <p className="catalog-price num" title="Estimated price of all its parts">{bundle.parts.length} parts · from +{usd(price)} est.</p>
        <p className="catalog-price-note">More if the body has to grow.</p>
      </div>
      <div className="catalog-actions">
        <div className="slot-picker" role="group" aria-label={`Deck for ${bundle.name}`}>
          <span className="slot-label">Deck</span>
          {Array.from({ length: MAX_DECKS }, (_, i) => i + 1).map((n) => (
            <button key={n} type="button" className="slot num" aria-pressed={n === deck} data-used={used.has(n)} onClick={() => setPicked(n)}>
              {n}
            </button>
          ))}
        </div>
        <button type="button" className="btn btn-small btn-tint" aria-label={`Add ${bundle.name} to deck ${deck}`} onClick={() => { addBundle(bundle, deck); setPicked(null); }}>
          <IconPlus size={14} />Add
        </button>
      </div>
    </li>
  );
}

function usedSlots(build: Build, def: ModuleDef): Set<number> {
  const used = new Set<number>();
  for (const m of build.modules) {
    if (m.type !== def.type) continue;
    const n = def.scope === 'deck' ? m.deck : m.channel;
    if (n) used.add(n);
  }
  return used;
}

function CatalogCard({ def, showOrigin, oneDeck, onAdd }: { def: ModuleDef; showOrigin?: boolean; oneDeck?: boolean; onAdd(def: ModuleDef, slot?: number): void }) {
  const build = useBuilder((s) => s.build);
  // gear with one implicit deck never asks which deck
  const count = oneDeck && def.scope === 'deck' ? 0 : slotCount(def);
  const buildFull = isFull(build);
  const used = useMemo(() => usedSlots(build, def), [build, def]);
  const firstFree = Array.from({ length: count }, (_, i) => i + 1).find((n) => !used.has(n)) ?? 1;
  const [picked, setPicked] = useState<number | null>(null);
  const slot = picked ?? firstFree;
  const already = def.unique && (count ? used.has(slot) : build.modules.some((m) => m.type === def.type));
  const taken = already || buildFull;
  const noun = def.scope === 'deck' ? 'Deck' : 'Channel';
  // why Add is greyed, in words: shown as a toast on a tap and read out as the button's description
  const thing = partName(def.name);
  const full = count > 0 && used.size >= count;
  const why = !taken ? ''
    : !already ? FULL_WHY
    : full ? `Every ${noun.toLowerCase()} already has ${withArticle(thing)}. Remove one first, or add a new ${noun.toLowerCase()}.`
    : count ? `${noun} ${slot} already has ${withArticle(thing)}. Pick another ${noun.toLowerCase()}, or remove that one first.`
    : `Your build already has ${withArticle(thing)}. Remove it first to add it again.`;
  const whyId = useId();
  const price = partPrice(def.type);
  const blurb = blurbFor(def.blurb, Boolean(oneDeck));
  const estimate = useAddEstimate(build, def.type, def.scope === 'deck' && count ? slot : undefined, def.scope === 'channel' ? slot : undefined, Boolean(taken));
  const shownPrice = estimate ? estimate.total : price;
  // phones clamp long text to two lines: a tap on the text shows all of it
  const [open, setOpen] = useState(false);
  return (
    <motion.li
      layout className="catalog-card" data-draggable={!taken}
      onPointerDown={(e) => {
        // the slot buttons keep their own press; everything else on the row can start a drag onto the model
        if (taken || (e.target as HTMLElement).closest('.slot-picker')) return;
        beginPartDrag(e, { kind: 'add', def, picked: count ? slot : null }, def.name);
      }}
    >
      <span className="catalog-icon catalog-picture" aria-hidden="true">
        <PartPicture def={def} />
        <span className="catalog-glyph"><PartGlyph type={def.type} category={def.category} /></span>
      </span>
      <div className="catalog-text" data-open={open} title={oneDeck ? blurb : `${blurb} From: ${def.origin}`} onClick={() => setOpen((v) => !v)}>
        <h4 className="catalog-name">{def.name}</h4>
        <p className="catalog-blurb">{blurb}</p>
        {showOrigin && !oneDeck && <p className="catalog-origin">From: {def.origin}</p>}
        {(estimate || shownPrice > 0) && <p className="catalog-price num" title={estimate ? 'What the estimate goes up by if you add it now' : 'Estimated price with its standard options'}>+{usd(shownPrice)} est.</p>}
        {estimate?.grows && estimate.body > 0 && <p className="catalog-price-note num">includes +{usd(estimate.body)} est. for a bigger body</p>}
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
        {/* never a dead button: greyed when the part is already there, and a tap says why */}
        <button
          type="button" className="btn btn-small btn-tint" aria-disabled={taken || undefined} data-taken={taken || undefined}
          aria-describedby={taken ? whyId : undefined} title={taken ? why : undefined}
          onClick={() => { if (taken) useUi.getState().showToast(why); else onAdd(def, count ? slot : undefined); }}
        >
          {already ? 'Added' : buildFull ? 'Full' : <><IconPlus size={14} />Add</>}
        </button>
        {taken && <span id={whyId} className="sr-only">{why}</span>}
      </div>
    </motion.li>
  );
}

export default function CatalogSheet() {
  const base = useBuilder((s) => s.build.base);
  const deckCount = useBuilder((s) => new Set(s.build.modules.filter((m) => m.deck !== undefined).map((m) => m.deck)).size);
  const full = useBuilder((s) => isFull(s.build));
  const oneDeck = singleDeck(base, deckCount);
  const close = useUi((s) => s.closeSheets);
  const spot = useTools((s) => s.spot);
  // a spot picked on the model ("Add a part here") is used once; command/ToolsLayer forgets it when the sheet closes
  const defs = useMemo(() => allModuleDefs(), []);
  // a turntable has no decks to count and no mixer of its own: its sheet opens on the parts that suit it
  const cats = useMemo<Array<{ id: ModuleCategory | 'suggested'; label: string }>>(() => (base === 'turntable'
    ? [{ id: 'suggested', label: 'For a turntable' }, ...CATEGORIES.filter((c) => c.id !== 'deck' && c.id !== 'mixer')]
    : CATEGORIES), [base]);
  const available = cats.filter((c) => (c.id === 'suggested' ? defs.some((d) => d.suggestedFor.includes(base)) : defs.some((d) => d.category === c.id)));
  const [picked, setCategory] = useState<ModuleCategory | 'suggested'>(available[0]?.id ?? 'deck');
  const category = cats.some((c) => c.id === picked) ? picked : (available[0]?.id ?? 'deck');
  const [query, setQuery] = useState('');
  const tap = useTapWord();
  // a mouse or a keyboard gets the cursor in the search field; on a touch device that would raise the keyboard over the list
  const [focusSearch] = useState(() => { try { return !window.matchMedia(TOUCH_QUERY).matches; } catch { return true; } });

  const q = query.trim().toLowerCase();
  const shown = useMemo(() => {
    const list = q
      ? defs.filter((d) => `${d.name} ${d.blurb} ${d.origin}`.toLowerCase().includes(q))
      : defs.filter((d) => (category === 'suggested' ? d.suggestedFor.includes(base) : d.category === category));
    const rank = (d: ModuleDef) => (d.suggestedFor.includes(base) ? 0 : 1);
    return [...list].sort((a, b) => rank(a) - rank(b));
  }, [defs, q, category, base]);

  // small group labels: by category while searching, otherwise suggested parts first
  const groups = useMemo(() => {
    const out: Array<{ key: string; label: string; items: ModuleDef[] }> = [];
    if (q) {
      const named = (c: { id: ModuleCategory; label: string }) => (base !== 'turntable' ? c.label : c.id === 'deck' ? 'Turntable parts' : c.id === 'mixer' ? 'Mixing' : c.label);
      for (const c of CATEGORIES) out.push({ key: c.id, label: named(c), items: shown.filter((d) => d.category === c.id) });
      out.push({ key: 'other', label: 'Other', items: shown.filter((d) => !CATEGORIES.some((c) => c.id === d.category)) });
    } else {
      const suggested = shown.filter((d) => d.suggestedFor.includes(base));
      const rest = shown.filter((d) => !d.suggestedFor.includes(base));
      out.push({ key: 'suggested', label: 'Suggested for your build', items: suggested });
      out.push({ key: 'rest', label: suggested.length ? 'Also fits' : cats.find((c) => c.id === category)?.label ?? 'All', items: rest });
    }
    return out.filter((g) => g.items.length > 0);
  }, [shown, q, base, category]);

  const add = (def: ModuleDef, slot?: number) => {
    const s = useBuilder.getState();
    const before = s.build;
    const here = useTools.getState().spot;
    const at = here ? { x: here.x, y: here.y, ...(here.face && here.face !== 'top' ? { face: here.face } : {}) } : {};
    const id = s.addModule(def.type, { ...(def.scope === 'deck' ? { deck: slot } : def.scope === 'channel' ? { channel: slot } : {}), ...at });
    if (!id) {
      // never a silent tap: the store says why (no room left on the largest body)
      useUi.getState().showToast(useBuilder.getState().lastLayout?.message || `${plainName(def.name)} could not be added here.`);
      return;
    }
    s.setStep('layout');
    // the sheet stays open so several parts can be added in a row; the toast says where each one went
    const now = useBuilder.getState();
    const where = def.scope === 'deck' && slot ? ` to deck ${slot}` : def.scope === 'channel' && slot ? ` to channel ${slot}` : '';
    if (here) { useTools.getState().setSpot(null); useUi.getState().closeSheets(); }
    const tidied = now.lastLayout?.tidied ? now.lastLayout.message : '';
    showUndoToast(`Added ${plainName(def.name)}${here ? ' where you clicked' : where}${addCostNote(before, now.build, { size: true })}${tidied ? ` · ${tidied}` : ''}`);
  };
  const bundles = q
    ? BUNDLES.filter((b) => `${b.name} ${b.blurb} full deck bundle`.toLowerCase().includes(q))
    : category === 'deck' ? BUNDLES : [];
  // "Add a full deck" is for gear with decks to fill
  const shownBundles = oneDeck ? [] : bundles;

  return (
    <div className="sheet-inner catalog-sheet" role="dialog" aria-label="Add a component">
      <header className="sheet-head">
        <div>
          <h2 className="sheet-title">Add a component</h2>
          <p className="sheet-sub">Any section from any kind of gear fits on your build.</p>
          <p className="sheet-sub drag-tip">Drag a part onto the model, or {tap} Add. This list stays open so you can add several.</p>
        </div>
        <button type="button" className="icon-btn" aria-label="Close catalog" onClick={close}><IconClose size={18} /></button>
      </header>
      <div className="catalog-tools">
        <label className="search">
          <IconSearch size={16} />
          <span className="sr-only">Search components</span>
          <input type="search" placeholder="Search components" value={query} autoFocus={focusSearch} onChange={(e) => setQuery(e.target.value)} />
          {query && (
            <button type="button" className="search-clear" aria-label="Clear search" onClick={() => setQuery('')}><IconClose size={14} /></button>
          )}
        </label>
        <div className="catalog-tabs" role="group" aria-label="Category">
          {cats.map((c) => (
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
        {spot && (
          <p className="catalog-spot" role="status">Pick a part. It goes where you clicked on the model.
            <button type="button" onClick={() => useTools.getState().setSpot(null)}>Place it for me</button>
          </p>
        )}
        {full && <p className="catalog-full" role="status">Your build is full. Remove a part to add another.</p>}
        {shownBundles.length > 0 && (
          <section className="catalog-group" aria-label="Add a full deck">
            <h3 className="group-title">Add a full deck<span className="count">Every part at once</span></h3>
            <ul className="catalog-list">
              {shownBundles.map((b) => <BundleCard key={b.id} bundle={b} />)}
            </ul>
          </section>
        )}
        {shown.length === 0 && shownBundles.length > 0 ? null : shown.length === 0 ? (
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
                {g.items.map((d) => <CatalogCard key={d.type} def={d} showOrigin={Boolean(q)} oneDeck={oneDeck} onAdd={add} />)}
              </ul>
            </section>
          ))
        )}
      </div>
    </div>
  );
}
