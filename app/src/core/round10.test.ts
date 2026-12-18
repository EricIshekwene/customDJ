/**
 * Round 10 (CORE10): size tile prices, auto-arrange that keeps the body, and the mixer nose and feet width fields.
 */
import { beforeAll, describe, expect, it, vi } from 'vitest';
import { loadCatalog } from './catalog';
import { arrangeKeepingBody, layoutFits } from './arrange';
import { sectionAt, FEET_WIDTH_LIMITS, FRONT_EXTEND_LIMITS } from './defaults';
import { buildRecord, loadLibraryRecords } from './library';
import type { LibraryRecord } from './library';
import { estimateDelta } from './place';
import { COST } from './pricing/costTable';
import { jogAssemblyCost, priceBuild } from './pricing/engine';
import { resolveBuild } from './resolve';
import { previewParamChange } from './room';
import { controlsCollide } from './rules/fit';
import { sanitizeBuildReport } from './sanitize';
import { useBuilder } from './store';
import { TEMPLATES, buildFromTemplate } from './templates';
import type { Build } from './types';

const toasts: string[] = [];
vi.mock('../ui/Toast', async (importOriginal) => {
  const real = await importOriginal<typeof import('../ui/Toast')>();
  return { ...real, showUndoToast: (text: string) => { toasts.push(text); } };
});
const { applySize } = await import('../ui/guide/sizing');

const total = (b: Build): number => priceBuild(resolveBuild(b)).total;
/** "−$110 est." / "+$20 est." in a sentence, as a signed number; null when it names no price */
const quoted = (text: string): number | null => {
  const m = /([+\u2212-])\$([\d,]+) est\./.exec(text);
  return m ? Number(m[2].replace(/,/g, '')) * (m[1] === '+' ? 1 : -1) : null;
};

/** the size choices of the guide, smallest first */
const SIZES: Array<[type: string, key: string, values: string[]]> = [
  ['jog', 'size', ['mini', 'compact', '5in', '6in', '7in', 'club', '8.5in', '10in', '12in']],
  ['tempo', 'travel', ['short', 'standard', 'long']],
  ['pads', 'padSize', ['mini', 'small', 'medium', 'large']],
];

describe('round 10: size tiles quote the real move of the estimate', () => {
  it('the jog assembly price rises with the wheel and keeps the old price at the named sizes', () => {
    let last = -1;
    for (let d = 30; d <= 305; d += 1) {
      const c = jogAssemblyCost(d);
      expect(c, `${d} mm`).toBeGreaterThan(last);
      last = c;
    }
    // the named sizes up to club size cost what they did (templates keep their prices)
    expect([100, 127, 152, 178, 206].map(jogAssemblyCost)).toEqual([14, 20, 38, 62, 95]);
    expect(jogAssemblyCost(10)).toBe(COST.jog.assembly[0].cost);
    expect(jogAssemblyCost(400)).toBe(COST.jog.assembly[COST.jog.assembly.length - 1].cost);
  });

  it('Two-deck essentials, platters and jogs: every tile differs, smaller is cheaper, and the tile = header = toast', () => {
    const b = buildFromTemplate('controller', 'ctl-essentials');
    const ids = b.modules.filter((m) => m.type === 'jog').map((m) => m.id);
    const deltas = SIZES[0][2].map((v) => previewParamChange(b, ids, 'size', v).priceDelta);
    // the screenshot's bug: Mini and Compact both "−$108", 5 inch "−$85" while the header moved $80
    for (let i = 1; i < deltas.length; i++) expect(deltas[i], SIZES[0][2][i]).toBeGreaterThan(deltas[i - 1]);
    expect(deltas[3]).toBe(0); // 6 inch is the template's own size
  });

  it('jog, tempo fader and pad sizes on every template: monotonic, and the same number before and after the tap', () => {
    const bad: string[] = [];
    let checked = 0; let toasted = 0;
    for (const t of TEMPLATES) {
      const b = buildFromTemplate(t.base, t.id);
      for (const [type, key, values] of SIZES) {
        const ids = b.modules.filter((m) => m.type === type).map((m) => m.id);
        if (ids.length === 0) continue;
        let last = -Infinity;
        for (const v of values) {
          const pre = previewParamChange(b, ids, key, v);
          if (!pre.fits) continue;
          checked += 1;
          const where = `${t.id} ${type} ${v}`;
          if (pre.priceDelta < last) bad.push(`${where}: ${pre.priceDelta} after ${last}`);
          last = pre.priceDelta;
          // the tile's words carry the same number
          if (Math.round(pre.priceDelta) && quoted(pre.note) !== pre.priceDelta) bad.push(`${where}: note "${pre.note}" vs ${pre.priceDelta}`);
          // the tap: the header moves by exactly that much, and the store's message and the guide's toast say so
          useBuilder.setState({ build: b, past: [], future: [] });
          toasts.length = 0;
          applySize(ids, key, v);
          const after = useBuilder.getState().build;
          if (total(after) - total(b) !== pre.priceDelta) bad.push(`${where}: header moved ${total(after) - total(b)}, tile ${pre.priceDelta}`);
          if (estimateDelta(b, after) !== pre.priceDelta) bad.push(`${where}: estimateDelta ${estimateDelta(b, after)}`);
          const msg = useBuilder.getState().lastLayout?.message ?? '';
          if (after !== b && Math.round(pre.priceDelta) && quoted(msg) !== null && quoted(msg) !== pre.priceDelta) bad.push(`${where}: message "${msg}"`);
          const toast = toasts.find((x) => /est\./.test(x));
          if (toast) toasted += 1;
          if (toast && quoted(toast) !== pre.priceDelta) bad.push(`${where}: toast "${toast}" vs tile ${pre.priceDelta}`);
        }
      }
    }
    expect(checked).toBeGreaterThan(40);
    expect(toasted).toBeGreaterThan(20);
    expect(bad).toEqual([]);
  }, 60000);
});

describe('round 10: auto arrange keeps a body that fits', () => {
  let recs: LibraryRecord[] = [];
  beforeAll(async () => { loadCatalog(); recs = await loadLibraryRecords(); });
  const UNITS = ['rane-performer', 'rane-four', 'pioneer-dj-ddj-flx10', 'pioneer-dj-cdj-3000'];
  const fits = (b: Build): boolean => layoutFits(b, controlsCollide);

  it('the Performer, Rane Four, FLX10 and CDJ-3000 styles keep their size, every part on its own panel', () => {
    const bad: string[] = [];
    for (const id of UNITS) {
      const rec = recs.find((r) => r.i === id);
      if (!rec) { bad.push(`${id} missing`); continue; }
      const start = buildRecord(rec).build;
      expect(fits(start), id).toBe(true);
      useBuilder.setState({ build: start, past: [], future: [] });
      const rep = useBuilder.getState().autoArrange();
      const after = useBuilder.getState().build;
      if (after.chassis.width !== start.chassis.width || after.chassis.depth !== start.chassis.depth) bad.push(`${id}: ${start.chassis.width} x ${start.chassis.depth} -> ${after.chassis.width} x ${after.chassis.depth}`);
      if (!fits(after)) bad.push(`${id}: parts overlap or hang off after auto arrange`);
      if (!rep.message) bad.push(`${id}: nothing said`);
      if (rep.grew) bad.push(`${id}: reported growth`);
      // panels stay with their parts
      const was = new Map(resolveBuild(start).modules.filter((m) => m.face === 'top').map((m) => [m.placed.id, sectionAt(start.chassis, m.bounds.x + m.bounds.w / 2, m.bounds.y + m.bounds.h / 2)?.id ?? null]));
      for (const m of resolveBuild(after).modules) {
        if (m.face !== 'top') continue;
        const now = sectionAt(after.chassis, m.bounds.x + m.bounds.w / 2, m.bounds.y + m.bounds.h / 2)?.id ?? null;
        if (was.get(m.placed.id) !== now) bad.push(`${id}: ${m.placed.type} moved from panel ${was.get(m.placed.id)} to ${now}`);
      }
    }
    expect(bad).toEqual([]);
  }, 60000);

  it('a template in a body bigger than it needs is arranged inside that body, not trimmed', () => {
    const b0 = buildFromTemplate('controller', 'ctl-essentials');
    const big: Build = { ...b0, chassis: { ...b0.chassis, width: b0.chassis.width + 120, depth: b0.chassis.depth + 40 } };
    expect(fits(big)).toBe(true);
    const laid = arrangeKeepingBody(big);
    expect(laid).not.toBeNull();
    expect([laid!.chassis.width, laid!.chassis.depth]).toEqual([big.chassis.width, big.chassis.depth]);
    useBuilder.setState({ build: big, past: [], future: [] });
    const rep = useBuilder.getState().autoArrange();
    const after = useBuilder.getState().build;
    expect([after.chassis.width, after.chassis.depth]).toEqual([big.chassis.width, big.chassis.depth]);
    expect(fits(after)).toBe(true);
    expect(rep.grew).toBe(false);
    expect(rep.shrank).toBe(false);
  });

  it('parts that truly do not fit make the body grow, and the message says so', () => {
    const b0 = buildFromTemplate('controller', 'ctl-essentials');
    const raw: Build = { ...b0, modules: b0.modules.map((m) => (m.type === 'jog' ? { ...m, params: { ...m.params, size: '12in' } } : m)) };
    expect(fits(raw)).toBe(false);
    useBuilder.setState({ build: raw, past: [], future: [] });
    const rep = useBuilder.getState().autoArrange();
    const after = useBuilder.getState().build;
    expect(rep.grew).toBe(true);
    expect(fits(after)).toBe(true);
    expect(rep.message).toMatch(/^Body (grew|widened|deepened) to .*The parts did not fit the \d+ × \d+ mm body\.$/);
  });
});

describe('round 10: the mixer nose and the feet width', () => {
  const base = (): Build => {
    const b = buildFromTemplate('controller', 'ctl-essentials');
    const W = b.chassis.width; const D = b.chassis.depth;
    return {
      ...b,
      chassis: {
        ...b.chassis, feetWidth: 68,
        sections: [
          { id: 'deck-l', x: 0, y: 0, w: W / 2 - 60, h: D },
          { id: 'mixer', x: W / 2 - 60, y: 0, w: 120, h: D, frontExtend: 7 },
          { id: 'deck-r', x: W / 2 + 60, y: 0, w: W / 2 - 60, h: D },
        ],
      },
    };
  };

  it('valid values are kept and survive a reload unchanged, with no notes', () => {
    const b = base();
    const once = sanitizeBuildReport(JSON.parse(JSON.stringify(b)));
    expect(once.changes).toEqual([]);
    expect(once.build!.chassis.feetWidth).toBe(68);
    expect(once.build!.chassis.sections!.find((s) => s.id === 'mixer')!.frontExtend).toBe(7);
    const twice = sanitizeBuildReport(JSON.parse(JSON.stringify(once.build)));
    expect(twice.changes).toEqual([]);
    expect(twice.build).toEqual(once.build);
    // and through the store (save and reload)
    useBuilder.getState().loadBuild(b);
    expect(useBuilder.getState().build.chassis.feetWidth).toBe(68);
    expect(useBuilder.getState().build.chassis.sections!.find((s) => s.id === 'mixer')!.frontExtend).toBe(7);
  });

  it('values out of range are clamped with a note, unreadable ones dropped, and the result is stable', () => {
    const b = base();
    const wild = JSON.parse(JSON.stringify(b)) as { chassis: { feetWidth: unknown; sections: Array<Record<string, unknown>> } };
    wild.chassis.feetWidth = 90;
    wild.chassis.sections[0].frontExtend = -5;
    wild.chassis.sections[1].frontExtend = 99;
    wild.chassis.sections[2].frontExtend = 'x';
    const { build, changes } = sanitizeBuildReport(wild);
    expect(changes.length).toBeGreaterThan(0);
    expect(build!.chassis.feetWidth).toBe(FEET_WIDTH_LIMITS[1]);
    const [l, m, r] = build!.chassis.sections!;
    expect(l.frontExtend).toBe(FRONT_EXTEND_LIMITS[0]);
    expect(m.frontExtend).toBe(FRONT_EXTEND_LIMITS[1]);
    expect(r.frontExtend).toBeUndefined();
    const again = sanitizeBuildReport(JSON.parse(JSON.stringify(build)));
    expect(again.changes).toEqual([]);
    expect(again.build).toEqual(build);
    const bad = sanitizeBuildReport({ ...JSON.parse(JSON.stringify(b)), chassis: { ...b.chassis, feetWidth: 'wide' } });
    expect(bad.build!.chassis.feetWidth).toBeUndefined();
    // a build without them comes back without them
    const plain = buildFromTemplate('controller', 'ctl-essentials');
    const back = sanitizeBuildReport(JSON.parse(JSON.stringify(plain))).build!;
    expect('feetWidth' in back.chassis).toBe(false);
  });
});
