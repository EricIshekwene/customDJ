/**
 * MARKET ANCHORS — real retail prices used to keep the estimate honest.
 * `label` is what the UI shows (generic wording, no brand names — see the demo brief's trademark guardrail).
 * `ref` is the real product the number comes from (internal reference only, never shown as affiliation).
 * The pricing research task verifies and extends this list.
 */
export interface MarketAnchor {
  id: string;
  base: 'controller' | 'player' | 'mixer';
  label: string;
  ref: string;
  price: number;
  source?: string;
  checked: string;
}

export const ANCHORS: MarketAnchor[] = [
  { id: 'ctl-entry-2', base: 'controller', label: 'Entry 2-deck controller', ref: 'DDJ-FLX4', price: 329, checked: '2026-12-10' },
  { id: 'ctl-mid-4', base: 'controller', label: 'Mid-range 4-deck controller', ref: 'DDJ-FLX6', price: 649, checked: '2026-12-10' },
  { id: 'ctl-flag-motor', base: 'controller', label: 'Flagship motorized controller', ref: 'Rane Four', price: 1499, checked: '2026-12-10' },
  { id: 'ctl-flag-4', base: 'controller', label: 'Flagship 4-deck controller', ref: 'DDJ-FLX10', price: 1599, checked: '2026-12-10' },
  { id: 'ply-entry', base: 'player', label: 'Entry club-format player', ref: 'CDJ-1500X', price: 1699, checked: '2026-12-10' },
  { id: 'ply-flag', base: 'player', label: 'Flagship club player', ref: 'CDJ-3000X', price: 2999, checked: '2026-12-10' },
];
