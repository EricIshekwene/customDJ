/**
 * MARKET ANCHORS — real retail prices used to keep the estimate honest.
 * `label` is what the UI shows (generic wording, no brand names — see the demo brief's trademark guardrail).
 * The real product and the retailer page behind each number are NOT in this file: they are listed by `id` in
 * knowledge/07-pricing-and-costs.md under "Anchor references", so no product name ships in the app bundle.
 * `price` is the US new street price in whole USD on the `checked` date (regular price where a sale was running).
 * All-in-one standalone systems use base 'controller' (ids prefixed `aio-`).
 * Entries dated 2026-12-10 come from Eric's Dec 2026 research and could not be re-read on a retailer page on
 * 2026-12-17. Details and extra reference points: knowledge/07-pricing-and-costs.md §4.
 */
export type AnchorClass =
  | 'ctl-2' | 'ctl-4' | 'ctl-motor' | 'aio-2' | 'aio-4' | 'player' | 'mixer-2' | 'mixer-4' | 'mixer-rotary' | 'turntable' | 'addon';

/** How the UI names each class ("Street prices of typical ..."). Plain words, no brand names. */
export const ANCHOR_CLASS_LABEL: Record<AnchorClass, string> = {
  'ctl-2': 'two-deck controllers',
  'ctl-4': 'four-channel controllers',
  'ctl-motor': 'controllers with motorized platters',
  'aio-2': 'two-deck standalone systems',
  'aio-4': 'four-deck standalone systems',
  player: 'standalone media players',
  'mixer-2': 'two-channel mixers',
  // round 15 (UC6): a mixer with channel faders is compared with fader club mixers, one without with rotary mixers
  'mixer-4': 'four-channel club mixers',
  'mixer-rotary': 'four-channel rotary mixers',
  // no street prices have been checked for these two classes yet, so builds of this kind show no comparison list
  turntable: 'DJ turntables',
  addon: 'add-on controllers',
};

export interface MarketAnchor {
  id: string;
  base: 'controller' | 'player' | 'mixer' | 'turntable' | 'addon';
  /** the class of retail gear this is, so a build is only compared with its own kind */
  cls: AnchorClass;
  label: string;
  /** internal reference only; not shipped in the app data (see knowledge/07-pricing-and-costs.md, "Anchor references") */
  ref?: string;
  price: number;
  /** internal reference only; not shipped in the app data */
  source?: string;
  checked: string;
}

export const ANCHORS: MarketAnchor[] = [
  // controllers
  { id: 'ctl-entry-2', base: 'controller', cls: 'ctl-2', label: 'Entry 2-deck controller', price: 329, checked: '2026-12-17' },
  { id: 'ctl-entry-battle', base: 'controller', cls: 'ctl-2', label: 'Entry battle-style controller', price: 299, checked: '2026-12-17' },
  { id: 'ctl-mid-4', base: 'controller', cls: 'ctl-4', label: 'Mid-range 4-deck controller', price: 649, checked: '2026-12-17' },
  { id: 'ctl-upper-4', base: 'controller', cls: 'ctl-4', label: 'Upper mid-range 4-channel controller', price: 899, checked: '2026-12-17' },
  { id: 'ctl-flag-stems-4', base: 'controller', cls: 'ctl-4', label: 'Flagship 4-channel performance controller', price: 1499, checked: '2026-12-10' },
  { id: 'ctl-flag-4', base: 'controller', cls: 'ctl-4', label: 'Flagship 4-deck controller', price: 1729, checked: '2026-12-17' },
  { id: 'ctl-flag-motor', base: 'controller', cls: 'ctl-motor', label: 'Flagship motorized controller', price: 1699, checked: '2026-12-17' },
  { id: 'ctl-flag-battle-motor', base: 'controller', cls: 'ctl-motor', label: 'Flagship motorized battle controller', price: 2159, checked: '2026-12-17' },
  { id: 'ctl-platter-motor', base: 'controller', cls: 'ctl-motor', label: 'Single motorized platter controller', price: 798, checked: '2026-12-17' },

  // all-in-one standalone systems
  { id: 'aio-compact', base: 'controller', cls: 'aio-2', label: 'Compact battery-powered standalone system', price: 958, checked: '2026-12-17' },
  { id: 'aio-entry-2', base: 'controller', cls: 'aio-2', label: 'Entry 2-deck standalone system', price: 1129, checked: '2026-12-17' },
  { id: 'aio-mid-4', base: 'controller', cls: 'aio-4', label: 'Mid-range 4-deck standalone system', price: 1299, checked: '2026-12-17' },
  { id: 'aio-pro-2', base: 'controller', cls: 'aio-2', label: 'Pro 2-deck standalone system', price: 2269, checked: '2026-12-17' },
  { id: 'aio-flag-4', base: 'controller', cls: 'aio-4', label: 'Flagship 4-deck standalone system', price: 3449, checked: '2026-12-17' },

  // players
  { id: 'ply-used', base: 'player', cls: 'player', label: 'Used pro standalone media player (typical)', price: 1010, checked: '2026-12-10' },
  { id: 'ply-standalone', base: 'player', cls: 'player', label: 'Pro standalone media player', price: 1599, checked: '2026-12-17' },
  { id: 'ply-entry', base: 'player', cls: 'player', label: 'Entry club-format player', price: 1699, checked: '2026-12-17' },
  { id: 'ply-flag', base: 'player', cls: 'player', label: 'Flagship club player', price: 2999, checked: '2026-12-17' },

  // mixers
  { id: 'mix-entry-2', base: 'mixer', cls: 'mixer-2', label: 'Entry 2-channel mixer', price: 419, checked: '2026-12-17' },
  { id: 'mix-battle-2', base: 'mixer', cls: 'mixer-2', label: 'Battle 2-channel mixer', price: 839, checked: '2026-12-17' },
  { id: 'mix-battle-flag', base: 'mixer', cls: 'mixer-2', label: 'Flagship battle mixer', price: 2269, checked: '2026-12-17' },
  { id: 'mix-rotary-entry', base: 'mixer', cls: 'mixer-rotary', label: 'Entry 4-channel rotary mixer', price: 600, checked: '2026-12-17' },
  { id: 'mix-rotary', base: 'mixer', cls: 'mixer-rotary', label: 'Boutique 4-channel rotary mixer', price: 1600, checked: '2026-12-17' },
  { id: 'mix-club-4', base: 'mixer', cls: 'mixer-4', label: 'Flagship 4-channel club mixer', price: 2899, checked: '2026-12-17' },
  // round 15 (UC6): fader club mixers, from knowledge/07 §4.2 (extra reference points, musiciansfriend.com)
  { id: 'mix-club-4-compact', base: 'mixer', cls: 'mixer-4', label: 'Compact 4-channel club mixer', price: 999, checked: '2026-12-17' },
  { id: 'mix-club-4-mid', base: 'mixer', cls: 'mixer-4', label: 'Mid-range 4-channel club mixer', price: 1599, checked: '2026-12-17' },
  { id: 'mix-club-4-analog', base: 'mixer', cls: 'mixer-4', label: 'Analog 4-channel club mixer with filters', price: 1799, checked: '2026-12-17' },
];
