import { emptyBuild } from '../defaults';
import { getModuleDef } from '../registry';
import { resolveBuild } from '../resolve';
import type { Params, PriceBreakdown } from '../types';
import { COST } from './costTable';
import { priceBuild } from './engine';

const cache = new Map<string, number>();

/**
 * Estimated price of adding one part with its default options (or the given ones), in whole USD.
 * It is the difference the real engine reports between a bare body and the same body with that one part on it,
 * so it carries the part's share of electronics, assembly and margin. Memoised per part type and options.
 * Returns 0 for a part type that is not in the catalog.
 */
export function partPrice(type: string, params: Params = {}): number {
  const key = `${type}|${JSON.stringify(params)}`;
  const hit = cache.get(key);
  if (hit !== undefined) return hit;
  let value = 0;
  try {
    const def = getModuleDef(type);
    if (def) {
      const bare = emptyBuild('controller');
      const withPart = {
        ...bare,
        modules: [{
          id: 'price-probe', type, x: 0, y: 0, rot: 0 as const, params: { ...params },
          deck: def.scope === 'deck' ? 1 : undefined, channel: def.scope === 'channel' ? 1 : undefined,
        }],
      };
      // totals are rounded to $10, which would hide a small part: work from the unrounded parts and assembly instead
      const a = priceBuild(resolveBuild(withPart));
      const b = priceBuild(resolveBuild(bare));
      const multiplier = Number.isFinite(COST.margin.multiplier) && COST.margin.multiplier > 0 ? COST.margin.multiplier : 1;
      const raw = (a.parts + a.assembly - b.parts - b.assembly) * multiplier;
      // to the nearest $5, and never below $5 for a part that costs anything at all
      value = Number.isFinite(raw) && raw > 0 ? Math.max(5, Math.round(raw / 5) * 5) : 0;
    }
  } catch {
    value = 0;
  }
  cache.set(key, value);
  return value;
}

/** The estimate without the $10 rounding of `total`: (parts + assembly) x margin. Use it to compare two builds. */
export function exactTotal(p: PriceBreakdown): number {
  const multiplier = Number.isFinite(COST.margin.multiplier) && COST.margin.multiplier > 0 ? COST.margin.multiplier : 1;
  const v = (p.parts + p.assembly) * multiplier;
  return Number.isFinite(v) ? v : 0;
}

/**
 * What a change adds to (or takes off) the estimate, in whole USD. Totals are rounded to $10, which hid small parts
 * ("Single knob +$0 est."): this works from the unrounded numbers and never answers 0 for a change that costs
 * something, so every part shows a real price. Negative when the change makes the build cheaper.
 */
export function addedPrice(before: PriceBreakdown, after: PriceBreakdown): number {
  const raw = exactTotal(after) - exactTotal(before);
  if (!Number.isFinite(raw) || Math.abs(raw) < 0.005) return 0;
  const whole = Math.round(raw);
  return whole === 0 ? Math.sign(raw) : whole;
}
