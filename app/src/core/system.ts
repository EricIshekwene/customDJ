import { wallSize } from './defaults';
import type { BaseKind, Build, Connector, SystemSpec } from './types';

export interface PanelConnector {
  connector: Connector;
  face: 'rear' | 'front';
  label: string;
}

/** The sockets a SystemSpec implies. Used by pricing (IO cost) and by the 3D scene (rear / front panel). */
/**
 * `base` is optional (old callers pass the spec alone). A turntable labels its output PHONO / LINE and always has a
 * ground post beside it.
 */
export function deriveConnectors(s: SystemSpec, base?: BaseKind): PanelConnector[] {
  const turntable = base === 'turntable';
  const out: PanelConnector[] = [];
  if (s.power === 'internal-psu') out.push({ connector: 'iec', face: 'rear', label: 'AC IN' });
  if (s.power === 'dc-adapter') out.push({ connector: 'dc-in', face: 'rear', label: 'DC IN' });
  // a battery is charged over USB: a unit with no USB socket at all gets one for the charger (no mains or DC inlet)
  if (s.power === 'battery' && !(s.usbPorts > 0)) out.push({ connector: 'usb-c', face: 'rear', label: 'CHARGE' });
  for (let i = 0; i < s.usbPorts; i++) out.push({ connector: 'usb-c', face: 'rear', label: s.usbPorts > 1 ? `USB ${String.fromCharCode(65 + i)}` : 'USB' });
  if (s.link) out.push({ connector: 'ethernet', face: 'rear', label: 'LINK' });
  // 5-pin MIDI sockets: in, out, thru, then numbered
  const midi = Math.min(8, Math.max(0, Math.round(typeof s.midiPorts === 'number' && Number.isFinite(s.midiPorts) ? s.midiPorts : 0)));
  for (let i = 0; i < midi; i++) out.push({ connector: 'midi-din', face: 'rear', label: MIDI_LABELS[i] ?? `MIDI ${i + 1}` });
  if (s.audio !== 'none') {
    for (const m of s.masterOut) {
      out.push({ connector: m === 'xlr' ? 'xlr-pair' : m === 'rca' ? 'rca-pair' : 'trs-pair', face: 'rear', label: turntable ? 'PHONO / LINE' : 'MASTER' });
    }
    if (turntable && s.masterOut.length > 0 && s.phonoInputs <= 0) out.push({ connector: 'ground-post', face: 'rear', label: 'GND' });
    if (s.boothOut) out.push({ connector: 'trs-pair', face: 'rear', label: 'BOOTH' });
    for (let i = 0; i < s.lineInputs; i++) out.push({ connector: 'rca-in-pair', face: 'rear', label: `LINE ${i + 1}` });
    for (let i = 0; i < s.phonoInputs; i++) out.push({ connector: 'rca-in-pair', face: 'rear', label: `PHONO ${i + 1}` });
    if (s.phonoInputs > 0) out.push({ connector: 'ground-post', face: 'rear', label: 'GND' });
    for (let i = 0; i < s.micInputs; i++) out.push({ connector: 'mic-combo', face: 'rear', label: s.micInputs > 1 ? `MIC ${i + 1}` : 'MIC' });
    for (const h of s.headphones) out.push({ connector: h === '6.35' ? 'phones-6.35' : 'phones-3.5', face: 'front', label: 'PHONES' });
  }
  for (let i = 0; i < s.mediaSlots; i++) out.push({ connector: i === 0 ? 'usb-a' : i === 1 ? 'sd' : 'usb-a', face: 'front', label: i === 1 ? 'SD' : 'USB MEDIA' });
  return out;
}

const MIDI_LABELS = ['MIDI IN', 'MIDI OUT', 'MIDI THRU'];

/** plain name of each power choice, for lists and the Review step */
export const POWER_LABEL: Record<SystemSpec['power'], string> = {
  'usb-bus': 'USB bus power', 'dc-adapter': 'DC adapter', 'internal-psu': 'Internal supply', battery: 'Rechargeable battery',
};

/**
 * The panel cut-out each socket needs, mm (w along the wall, h up the wall, with its flange or bezel). Used by
 * socketsFit; the 3D scene may use it for spacing.
 */
export const SOCKET_SIZE: Record<Connector, { w: number; h: number }> = {
  'usb-c': { w: 12, h: 6 }, 'usb-b': { w: 14, h: 13 }, 'usb-a': { w: 16, h: 8 }, sd: { w: 28, h: 5 },
  'xlr-pair': { w: 56, h: 31 }, 'rca-pair': { w: 28, h: 12 }, 'trs-pair': { w: 36, h: 14 }, 'rca-in-pair': { w: 28, h: 12 },
  'phones-6.35': { w: 16, h: 14 }, 'phones-3.5': { w: 10, h: 8 }, 'mic-combo': { w: 28, h: 31 },
  ethernet: { w: 18, h: 15 }, 'dc-in': { w: 12, h: 12 }, iec: { w: 32, h: 24 }, 'ground-post': { w: 10, h: 10 },
  'midi-din': { w: 20, h: 18 },
};

/** room between two sockets on a wall, and between rows, mm */
export const SOCKET_GAP = 6;

export interface WallFit {
  /** height the tallest socket on this wall needs, mm (0 = no sockets here) */
  needed: number;
  /** usable height of the wall, mm (wallSize in core/defaults) */
  available: number;
  /** the socket that needs the most height */
  tallest: Connector | null;
  /** R5-7: rows of sockets the wall height allows (1 or 2; 0 = no sockets here) */
  rows: number;
  /** R5-7: width the sockets need in that many rows (their cut-outs plus SOCKET_GAP between them), mm */
  neededWidth: number;
  /** R5-7: usable width of the wall, mm */
  availableWidth: number;
  /** height and width both fit */
  fits: boolean;
  /** the sockets are tall enough for the wall (false = the body must be taller) */
  heightFits: boolean;
  /** the sockets fit along the wall (false = the body must be wider, or fewer sockets) */
  widthFits: boolean;
}
export interface SocketsFit {
  /** every socket fits the wall it is on */
  fits: boolean;
  front: WallFit;
  rear: WallFit;
  /** the smallest `chassis.height` (mm, whole) at which everything fits; equals the current height or less when it already does */
  minHeight: number;
  /** R5-7: the smallest `chassis.width` (mm, whole) at which the sockets fit along their walls at the current height */
  minWidth: number;
}

/** the widest row when `widths` are shared out over `rows` rows (largest first, each into the shorter row) */
function rowWidth(widths: number[], rows: number): number {
  const sums = new Array(Math.max(1, rows)).fill(0) as number[];
  const counts = new Array(Math.max(1, rows)).fill(0) as number[];
  for (const w of [...widths].sort((a, b) => b - a)) {
    let k = 0;
    for (let i = 1; i < sums.length; i++) if (sums[i] + counts[i] * SOCKET_GAP < sums[k] + counts[k] * SOCKET_GAP) k = i;
    sums[k] += w; counts[k] += 1;
  }
  return Math.max(...sums.map((v, i) => v + Math.max(0, counts[i] - 1) * SOCKET_GAP));
}

/**
 * R4-15 and R5-7: do the sockets the system puts on each wall fit it? Height: the tallest socket against the wall's
 * usable height (a 10 mm body with a mains inlet and XLR outputs does not fit). Width: the cut-outs side by side with
 * SOCKET_GAP between them, in one row, or two rows when the wall is tall enough for two, against the wall's usable
 * width. The rule fit.sockets reports it; `minHeight` and `minWidth` are what its fixes set.
 */
export function socketsFit(build: Pick<Build, 'chassis' | 'system' | 'base'>): SocketsFit {
  const sockets = deriveConnectors(build.system, build.base);
  const side = (face: 'front' | 'rear'): WallFit & { lost: number; margin: number } => {
    const wall = wallSize(build.chassis, face);
    let needed = 0; let tallest: Connector | null = null;
    const widths: number[] = [];
    for (const c of sockets) {
      if (c.face !== face) continue;
      const size = SOCKET_SIZE[c.connector];
      if (!size) continue;
      widths.push(size.w);
      if (size.h > needed) { needed = size.h; tallest = c.connector; }
    }
    const rows = widths.length === 0 ? 0 : widths.length > 1 && wall.height + 0.01 >= 2 * needed + SOCKET_GAP ? 2 : 1;
    const neededWidth = rows ? rowWidth(widths, rows) : 0;
    const heightFits = needed <= wall.height + 0.01;
    const widthFits = neededWidth <= wall.width + 0.01;
    // what margins, an inset tray and a raised rear section take from (or add to) the shell height stays as it is when the shell grows
    return {
      needed, available: wall.height, tallest, rows, neededWidth, availableWidth: wall.width, heightFits, widthFits, fits: heightFits && widthFits,
      lost: build.chassis.height - wall.height, margin: wall.fullWidth - wall.width,
    };
  };
  const front = side('front'); const rear = side('rear');
  const minHeight = Math.max(0, Math.ceil(Math.max(front.needed ? front.needed + front.lost : 0, rear.needed ? rear.needed + rear.lost : 0) - 0.001));
  const minWidth = Math.max(0, Math.ceil(Math.max(front.neededWidth ? front.neededWidth + front.margin : 0, rear.neededWidth ? rear.neededWidth + rear.margin : 0) - 0.001));
  const strip = ({ needed, available, tallest, rows, neededWidth, availableWidth, heightFits, widthFits, fits }: WallFit): WallFit => ({ needed, available, tallest, rows, neededWidth, availableWidth, heightFits, widthFits, fits });
  return { fits: front.fits && rear.fits, front: strip(front), rear: strip(rear), minHeight, minWidth };
}

/** hours of play a battery is sized for */
export const BATTERY_HOURS = 4;
/** one lithium cell (18650 class): watt-hours and kilograms */
export const BATTERY_CELL = { wh: 12, kg: 0.048 } as const;

export interface BatteryPack {
  /** number of cells (at least 2) */
  cells: number;
  /** capacity, watt-hours */
  wh: number;
  /** weight of the cells, kg */
  weightKg: number;
  /** hours of play at this draw */
  hours: number;
}

/**
 * The battery a build needs for BATTERY_HOURS of play at `powerW` watts (PriceBreakdown.powerW): cells, capacity and
 * weight. Pricing multiplies `cells` by its per-cell cost and adds `weightKg` (keys in core/BODY.md, section 5).
 */
export function batteryPack(powerW: number): BatteryPack {
  const draw = Number.isFinite(powerW) && powerW > 0 ? powerW : 0;
  // 85 % of the cell energy is usable (converter losses, cut-off)
  const cells = Math.max(2, Math.ceil((draw * BATTERY_HOURS) / (BATTERY_CELL.wh * 0.85)));
  const wh = cells * BATTERY_CELL.wh;
  return { cells, wh, weightKg: Math.round(cells * BATTERY_CELL.kg * 1000) / 1000, hours: draw > 0 ? Math.round(((wh * 0.85) / draw) * 10) / 10 : 0 };
}
