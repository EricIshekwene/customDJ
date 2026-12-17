/**
 * MARKET ANCHORS — real retail prices used to keep the estimate honest.
 * `label` is what the UI shows (generic wording, no brand names — see the demo brief's trademark guardrail).
 * `ref` is the real product the number comes from (internal reference only, never shown as affiliation).
 * `price` is the US new street price in whole USD on the `checked` date (regular price where a sale was running).
 * All-in-one standalone systems use base 'controller' (ids prefixed `aio-`).
 * Entries dated 2026-12-10 come from Eric's Dec 2026 research and could not be re-read on a retailer page on
 * 2026-12-17. Details and extra reference points: knowledge/07-pricing-and-costs.md §4.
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

const STORE_CONTROLLERS = 'https://pioneerdjstore.com/collections/dj-controllers';
const STORE_ALL = 'https://pioneerdjstore.com/collections/all';
const MF_MOTORIZED = 'https://www.musiciansfriend.com/dj-controllers-interfaces/rane--new';
const MF_MIXERS = 'https://www.musiciansfriend.com/multi-channel-dj-mixers/new';
const GC_CONTROLLERS = 'https://www.guitarcenter.com/DJ-Controllers-Interfaces.gc';

export const ANCHORS: MarketAnchor[] = [
  // controllers
  { id: 'ctl-entry-2', base: 'controller', label: 'Entry 2-deck controller', ref: 'DDJ-FLX4', price: 329, source: STORE_CONTROLLERS, checked: '2026-12-17' },
  { id: 'ctl-entry-battle', base: 'controller', label: 'Entry battle-style controller', ref: 'DDJ-REV1', price: 299, source: STORE_CONTROLLERS, checked: '2026-12-17' },
  { id: 'ctl-mid-4', base: 'controller', label: 'Mid-range 4-deck controller', ref: 'DDJ-FLX6-GT', price: 649, source: 'https://www.musiciansfriend.com/pro-audio/pioneer-dj-ddj-flx6-gt-4-channel-dj-controller', checked: '2026-12-17' },
  { id: 'ctl-upper-4', base: 'controller', label: 'Upper mid-range 4-channel controller', ref: 'DDJ-GRV6', price: 899, source: STORE_CONTROLLERS, checked: '2026-12-17' },
  { id: 'ctl-flag-stems-4', base: 'controller', label: 'Flagship 4-channel performance controller', ref: 'Rane Four', price: 1499, checked: '2026-12-10' },
  { id: 'ctl-flag-4', base: 'controller', label: 'Flagship 4-deck controller', ref: 'DDJ-FLX10', price: 1729, source: STORE_CONTROLLERS, checked: '2026-12-17' },
  { id: 'ctl-flag-motor', base: 'controller', label: 'Flagship motorized controller', ref: 'Rane One MKII', price: 1699, source: MF_MOTORIZED, checked: '2026-12-17' },
  { id: 'ctl-flag-battle-motor', base: 'controller', label: 'Flagship motorized battle controller', ref: 'DDJ-REV7', price: 2159, source: STORE_CONTROLLERS, checked: '2026-12-17' },
  { id: 'ctl-platter-motor', base: 'controller', label: 'Single motorized platter controller', ref: 'Rane Twelve MKII', price: 798, source: MF_MOTORIZED, checked: '2026-12-17' },

  // all-in-one standalone systems
  { id: 'aio-compact', base: 'controller', label: 'Compact battery-powered standalone system', ref: 'Denon DJ Prime Go+', price: 958, source: 'https://www.zzounds.com/cat--Denon-DJ--3017', checked: '2026-12-17' },
  { id: 'aio-entry-2', base: 'controller', label: 'Entry 2-deck standalone system', ref: 'XDJ-RR', price: 1129, source: STORE_ALL, checked: '2026-12-17' },
  { id: 'aio-mid-4', base: 'controller', label: 'Mid-range 4-deck standalone system', ref: 'Denon DJ SC Live 4', price: 1299, source: GC_CONTROLLERS, checked: '2026-12-17' },
  { id: 'aio-pro-2', base: 'controller', label: 'Pro 2-deck standalone system', ref: 'XDJ-RX3', price: 2269, source: STORE_ALL, checked: '2026-12-17' },
  { id: 'aio-flag-4', base: 'controller', label: 'Flagship 4-deck standalone system', ref: 'XDJ-AZ', price: 3449, source: 'https://www.guitarcenter.com/AlphaTheta/XDJ-AZ-4-Channel-Professional-All-in-One-DJ-System-Black-1500000443786.gc', checked: '2026-12-17' },

  // players
  { id: 'ply-used', base: 'player', label: 'Used pro standalone media player (typical)', ref: 'Denon DJ SC6000 (used, $810–1,210)', price: 1010, checked: '2026-12-10' },
  { id: 'ply-standalone', base: 'player', label: 'Pro standalone media player', ref: 'Denon DJ SC6000 Prime', price: 1599, source: 'https://www.guitarcenter.com/Denon-DJ/SC6000-PRIME-Professional-DJ-Media-Player.gc', checked: '2026-12-17' },
  { id: 'ply-entry', base: 'player', label: 'Entry club-format player', ref: 'CDJ-1500X', price: 1699, source: 'https://pioneerdjstore.com/products/cdj-1500x', checked: '2026-12-17' },
  { id: 'ply-flag', base: 'player', label: 'Flagship club player', ref: 'CDJ-3000X', price: 2999, source: STORE_ALL, checked: '2026-12-17' },

  // mixers
  { id: 'mix-entry-2', base: 'mixer', label: 'Entry 2-channel mixer', ref: 'DJM-250MK2', price: 419, source: STORE_ALL, checked: '2026-12-17' },
  { id: 'mix-battle-2', base: 'mixer', label: 'Battle 2-channel mixer', ref: 'DJM-S5', price: 839, source: STORE_ALL, checked: '2026-12-17' },
  { id: 'mix-battle-flag', base: 'mixer', label: 'Flagship battle mixer', ref: 'DJM-S11', price: 2269, source: STORE_ALL, checked: '2026-12-17' },
  { id: 'mix-rotary-entry', base: 'mixer', label: 'Entry 4-channel rotary mixer', ref: 'Headliner R4', price: 600, source: MF_MIXERS, checked: '2026-12-17' },
  { id: 'mix-rotary', base: 'mixer', label: 'Boutique 4-channel rotary mixer', ref: 'Ecler WARM4', price: 1600, source: MF_MIXERS, checked: '2026-12-17' },
  { id: 'mix-club-4', base: 'mixer', label: 'Flagship 4-channel club mixer', ref: 'DJM-A9', price: 2899, source: MF_MIXERS, checked: '2026-12-17' },
];
