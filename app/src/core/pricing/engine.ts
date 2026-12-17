import type { PriceBreakdown, ResolvedBuild } from '../types';
// STUB — replaced by the pricing-engine task.
export function priceBuild(_r: ResolvedBuild): PriceBreakdown {
  return { lines: [], parts: 0, assembly: 0, margin: 0, total: 0, low: 0, high: 0, weightKg: 0, powerW: 0, anchors: [] };
}
