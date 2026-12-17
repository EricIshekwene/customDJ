import type { ReactNode, SVGProps } from 'react';

type IconProps = SVGProps<SVGSVGElement> & { size?: number };

function Svg({ size = 20, children, ...rest }: IconProps & { children: ReactNode }) {
  return (
    <svg
      width={size} height={size} viewBox="0 0 20 20" fill="none" stroke="currentColor"
      strokeWidth={1.5} strokeLinecap="round" strokeLinejoin="round" aria-hidden="true" {...rest}
    >
      {children}
    </svg>
  );
}

export const IconChevronLeft = (p: IconProps) => <Svg {...p}><path d="M12 4.5 6.5 10l5.5 5.5" /></Svg>;
export const IconChevronRight = (p: IconProps) => <Svg {...p}><path d="M8 4.5 13.5 10 8 15.5" /></Svg>;
export const IconChevronDown = (p: IconProps) => <Svg {...p}><path d="M4.5 7.5 10 13l5.5-5.5" /></Svg>;
export const IconClose = (p: IconProps) => <Svg {...p}><path d="m5 5 10 10M15 5 5 15" /></Svg>;
export const IconPlus = (p: IconProps) => <Svg {...p}><path d="M10 4v12M4 10h12" /></Svg>;
export const IconMinus = (p: IconProps) => <Svg {...p}><path d="M4 10h12" /></Svg>;
export const IconCheck = (p: IconProps) => <Svg {...p}><path d="m4.5 10.5 3.5 3.5 7.5-8" /></Svg>;
export const IconSearch = (p: IconProps) => <Svg {...p}><circle cx="9" cy="9" r="5.25" /><path d="m13 13 3.5 3.5" /></Svg>;
export const IconUndo = (p: IconProps) => <Svg {...p}><path d="M7 4 3.5 7.5 7 11" /><path d="M3.5 7.5h8a4.5 4.5 0 0 1 0 9H8" /></Svg>;
export const IconRedo = (p: IconProps) => <Svg {...p}><path d="m13 4 3.5 3.5L13 11" /><path d="M16.500 7.5h-8a4.5 4.5 0 0 0 0 9H12" /></Svg>;
export const IconRotate = (p: IconProps) => <Svg {...p}><path d="M16 10a6 6 0 1 1-2-4.47" /><path d="M16.500 3v3.500H13" /></Svg>;
export const IconDuplicate = (p: IconProps) => <Svg {...p}><rect x="7" y="7" width="9.500" height="9.500" rx="2" /><path d="M13 4.500A1.500 1.500 0 0 0 11.500 3.500h-6a2 2 0 0 0-2 2v6A1.500 1.500 0 0 0 4.500 13" /></Svg>;
export const IconTrash = (p: IconProps) => <Svg {...p}><path d="M3.500 5.500h13M8 5.500V4a1 1 0 0 1 1-1h2a1 1 0 0 1 1 1v1.500M5 5.500l.700 9.600a1.500 1.500 0 0 0 1.500 1.400h5.600a1.500 1.500 0 0 0 1.500-1.400l.700-9.600M8.500 9v4.500M11.500 9v4.500" /></Svg>;
export const IconFit = (p: IconProps) => <Svg {...p}><path d="M3.500 7V4.500a1 1 0 0 1 1-1H7M13 3.500h2.500a1 1 0 0 1 1 1V7M16.500 13v2.500a1 1 0 0 1-1 1H13M7 16.500H4.500a1 1 0 0 1-1-1V13" /><rect x="7" y="7.500" width="6" height="5" rx="1" /></Svg>;
export const IconTarget = (p: IconProps) => <Svg {...p}><circle cx="10" cy="10" r="5.500" /><circle cx="10" cy="10" r="1.250" /><path d="M10 2.500v2M10 15.500v2M2.500 10h2M15.500 10h2" /></Svg>;
export const IconOrbit = (p: IconProps) => <Svg {...p}><path d="M10 3 16 6.500v7L10 17l-6-3.500v-7L10 3Z" /><path d="M4 6.500 10 10l6-3.500M10 10v7" /></Svg>;
export const IconTop = (p: IconProps) => <Svg {...p}><rect x="3.500" y="5" width="13" height="10" rx="1.500" /><circle cx="7.500" cy="10" r="1.750" /><path d="M11.500 8h2.500M11.500 12h2.500" /></Svg>;
export const IconFront = (p: IconProps) => <Svg {...p}><path d="M3 12.500h14v2.500a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1v-2.500ZM5 12.500l1.500-4h7l1.500 4" /></Svg>;
export const IconBack = (p: IconProps) => <Svg {...p}><rect x="3" y="7" width="14" height="6.500" rx="1" /><circle cx="6.500" cy="10.250" r="1" /><circle cx="10" cy="10.250" r="1" /><path d="M13 10.250h1.500" /></Svg>;
export const IconSun = (p: IconProps) => <Svg {...p}><circle cx="10" cy="10" r="3.250" /><path d="M10 2.500v1.500M10 16v1.500M2.500 10H4M16 10h1.500M4.700 4.700l1.060 1.060M14.240 14.240l1.060 1.060M4.700 15.300l1.060-1.060M14.240 5.760l1.060-1.060" /></Svg>;
export const IconMoon = (p: IconProps) => <Svg {...p}><path d="M16 11.500A6.500 6.500 0 0 1 8.500 4a6.500 6.500 0 1 0 7.500 7.500Z" /></Svg>;
export const IconAlert = (p: IconProps) => <Svg {...p}><path d="M10 3.500 17 15.500H3L10 3.500Z" /><path d="M10 8.500v3M10 13.750v.010" /></Svg>;
export const IconError = (p: IconProps) => <Svg {...p}><circle cx="10" cy="10" r="6.750" /><path d="M10 6.500v4M10 13.250v.010" /></Svg>;
export const IconInfo = (p: IconProps) => <Svg {...p}><circle cx="10" cy="10" r="6.750" /><path d="M10 9.500v4M10 6.750v.010" /></Svg>;
export const IconCopy = (p: IconProps) => <Svg {...p}><rect x="6.500" y="6.500" width="10" height="10" rx="2" /><path d="M13.500 6.500v-1a2 2 0 0 0-2-2h-6a2 2 0 0 0-2 2v6a2 2 0 0 0 2 2h1" /></Svg>;
export const IconPencil = (p: IconProps) => <Svg {...p}><path d="m12.500 4.500 3 3L7 16H4v-3l8.500-8.500Z" /></Svg>;
/* Part categories (add-a-part rows) */
export const IconJog = (p: IconProps) => <Svg {...p}><circle cx="10" cy="10" r="6.75" /><circle cx="10" cy="10" r="2" /><path d="M10 3.25v2" /></Svg>;
export const IconFaders = (p: IconProps) => <Svg {...p}><path d="M5 3.5v13M10 3.5v13M15 3.5v13" /><rect x="3.5" y="11" width="3" height="3" rx="1" fill="currentColor" stroke="none" /><rect x="8.5" y="5.5" width="3" height="3" rx="1" fill="currentColor" stroke="none" /><rect x="13.5" y="9" width="3" height="3" rx="1" fill="currentColor" stroke="none" /></Svg>;
export const IconKnob = (p: IconProps) => <Svg {...p}><circle cx="10" cy="10.5" r="5.5" /><path d="M10 10.5 12.5 7.5M3.5 4.5l1 1M16.5 4.5l-1 1M10 2.5v1" /></Svg>;
export const IconList = (p: IconProps) => <Svg {...p}><path d="M7.5 5.5h9M7.5 10h9M7.5 14.5h9M3.75 5.5v.01M3.75 10v.01M3.75 14.5v.01" /></Svg>;
export const IconScreen = (p: IconProps) => <Svg {...p}><rect x="3" y="4.5" width="14" height="11" rx="2" /><path d="M5.5 11.5 7 9l1.5 3 1.5-5 1.5 4 1-1.5h2" /></Svg>;
export const IconPad = (p: IconProps) => <Svg {...p}><rect x="3.5" y="3.5" width="13" height="13" rx="3" /><circle cx="10" cy="10" r="2.5" /></Svg>;
export const IconSparkle = (p: IconProps) => <Svg {...p}><path d="M10 3.500c.400 3.600 2.400 5.600 6 6-3.600.400-5.600 2.400-6 6-.400-3.600-2.400-5.600-6-6 3.600-.400 5.600-2.400 6-6Z" /></Svg>;

/* Base illustrations: simple line drawings on a 120 × 64 canvas */
type ArtProps = { className?: string };

function Art({ className, children }: ArtProps & { children: ReactNode }) {
  return (
    <svg
      className={className} viewBox="0 0 120 64" fill="none" stroke="currentColor" strokeWidth={1.5}
      strokeLinecap="round" strokeLinejoin="round" aria-hidden="true"
    >
      {children}
    </svg>
  );
}

export const ArtController = (p: ArtProps) => (
  <Art {...p}>
    <rect x="4" y="8" width="112" height="48" rx="5" />
    <circle cx="26" cy="28" r="12" /><circle cx="26" cy="28" r="3" />
    <circle cx="94" cy="28" r="12" /><circle cx="94" cy="28" r="3" />
    <path d="M52 16v22M60 16v22M68 16v22M50 47h20" />
    <rect x="50.500" y="24" width="3" height="5" rx="1" /><rect x="58.500" y="30" width="3" height="5" rx="1" />
    <rect x="66.500" y="20" width="3" height="5" rx="1" /><rect x="57" y="45" width="6" height="4" rx="1" />
    <path d="M14 47h5M22 47h5M30 47h5M85 47h5M93 47h5M101 47h5" />
  </Art>
);

export const ArtPlayer = (p: ArtProps) => (
  <Art {...p}>
    <rect x="34" y="3" width="52" height="58" rx="5" />
    <rect x="42" y="9" width="36" height="13" rx="2" />
    <circle cx="57" cy="40" r="13" /><circle cx="57" cy="40" r="4" />
    <path d="M79 30v20" /><rect x="77.500" y="37" width="3" height="6" rx="1" />
    <circle cx="41" cy="55" r="2" /><circle cx="41" cy="48" r="2" />
  </Art>
);

export const ArtMixer = (p: ArtProps) => (
  <Art {...p}>
    <rect x="36" y="3" width="48" height="58" rx="5" />
    <circle cx="46" cy="12" r="2.500" /><circle cx="56" cy="12" r="2.500" /><circle cx="66" cy="12" r="2.500" /><circle cx="76" cy="12" r="2.500" />
    <circle cx="46" cy="21" r="2.500" /><circle cx="56" cy="21" r="2.500" /><circle cx="66" cy="21" r="2.500" /><circle cx="76" cy="21" r="2.500" />
    <path d="M46 29v17M56 29v17M66 29v17M76 29v17M50 54h20" />
    <rect x="44.500" y="38" width="3" height="5" rx="1" /><rect x="54.500" y="32" width="3" height="5" rx="1" />
    <rect x="64.500" y="35" width="3" height="5" rx="1" /><rect x="74.500" y="40" width="3" height="5" rx="1" />
    <rect x="57" y="52" width="6" height="4" rx="1" />
  </Art>
);

/* ---------- one glyph per part type (catalog cards and the parts list). No two types share a glyph. ---------- */
const filled = { fill: 'currentColor', stroke: 'none' } as const;
const PART_TYPE_GLYPHS: Record<string, ReactNode> = {
  jog: <><circle cx="10" cy="10" r="6.75" /><circle cx="10" cy="10" r="2" /><path d="M10 3.25v2" /></>,
  transport: <path d="M7 4.5v11l8.5-5.500L7 4.500Z" />,
  tempo: <><path d="M10 3.500v13" /><rect x="6.500" y="7" width="7" height="3.500" rx="1" {...filled} /></>,
  pads: <><rect x="4" y="4" width="5" height="5" rx="1.250" /><rect x="11" y="4" width="5" height="5" rx="1.250" /><rect x="4" y="11" width="5" height="5" rx="1.250" /><rect x="11" y="11" width="5" height="5" rx="1.250" /></>,
  hotcues: <><rect x="3.500" y="7" width="3.500" height="6" rx="1" /><rect x="8.250" y="7" width="3.500" height="6" rx="1" /><rect x="13" y="7" width="3.500" height="6" rx="1" /></>,
  loop: <><path d="M5 9a4 4 0 0 1 4-4h5.500M12.500 3l2 2-2 2" /><path d="M15 11a4 4 0 0 1-4 4H5.500M7.500 17l-2-2 2-2" /></>,
  stems: <path d="M4 12.500v-5M7 15V5M10 13V7M13 16V4M16 12V8" />,
  search: <><path d="M9.500 5 4.500 10l5 5V5ZM15.500 5l-5 5 5 5V5Z" /></>,
  'deck-select': <><rect x="3.500" y="6" width="5.500" height="8" rx="1.500" /><rect x="11" y="6" width="5.500" height="8" rx="1.500" {...filled} /></>,
  'deck-display': <><rect x="3" y="4.500" width="14" height="11" rx="2" /><path d="M5.500 11.500 7 9l1.500 3 1.500-5 1.500 4 1-1.500h2" /></>,
  browse: <><path d="M7.500 5.500h9M7.500 10h9M7.500 14.500h9M3.750 5.500v.010M3.750 10v.010M3.750 14.500v.010" /></>,
  'main-display': <><rect x="2.500" y="4" width="15" height="9.500" rx="1.500" /><path d="M7 16.500h6M10 13.500v3" /></>,
  master: <><path d="M4 12.500V10a6 6 0 0 1 12 0v2.500" /><rect x="3.500" y="11.500" width="3" height="5" rx="1.250" /><rect x="13.500" y="11.500" width="3" height="5" rx="1.250" /></>,
  mic: <><rect x="7.750" y="3" width="4.500" height="8.500" rx="2.250" /><path d="M5 10a5 5 0 0 0 10 0M10 15v2" /></>,
  'master-meter': <path d="M6 16V9M10 16V4M14 16v-9" />,
  crossfader: <><path d="M3.500 10h13" /><rect x="8" y="6.500" width="4" height="7" rx="1" {...filled} /></>,
  'fx-unit': <><circle cx="10" cy="10.500" r="5.500" /><path d="M10 10.500 12.500 7.500M3.500 4.500l1 1M16.500 4.500l-1 1M10 2.500v1" /></>,
  'channel-strip': <><circle cx="10" cy="4.500" r="1.500" /><circle cx="10" cy="8.500" r="1.500" /><path d="M10 11.500v6" /><rect x="7.500" y="13" width="5" height="2.500" rx="0.750" {...filled} /></>,
  'single-button': <rect x="4" y="6.500" width="12" height="7" rx="3.500" />,
  'single-pad': <rect x="4.500" y="4.500" width="11" height="11" rx="2.500" />,
  'single-knob': <><circle cx="10" cy="10" r="5.500" /><path d="M10 10V5.500" /></>,
  'single-encoder': <><circle cx="10" cy="10" r="3" /><path d="M4 10a6 6 0 0 1 6-6M16 10a6 6 0 0 1-6 6" /></>,
  'single-fader': <><rect x="8" y="3.500" width="4" height="13" rx="2" /><rect x="6" y="11" width="8" height="2.500" rx="0.750" {...filled} /></>,
  'single-switch': <><rect x="3.500" y="6.500" width="13" height="7" rx="3.500" /><circle cx="13" cy="10" r="2" {...filled} /></>,
  'single-strip': <><rect x="3.500" y="8" width="13" height="4" rx="2" /><path d="M7 10h.010M10 10h.010M13 10h.010" /></>,
  'single-screen': <><rect x="4" y="5.500" width="12" height="9" rx="1.500" /><path d="M6.500 8.500h3" /></>,
  'single-meter': <path d="M5 16v-3M8 16v-6M11 16v-8M14 16V4" />,
};
const PART_CATEGORY_GLYPHS: Record<string, ReactNode> = {
  deck: <><circle cx="10" cy="10" r="6.500" /><path d="M10 10h.010" /></>,
  mixer: <><path d="M5.500 3.500v13M14.500 3.500v13" /><rect x="4" y="6" width="3" height="2.500" rx="0.750" {...filled} /><rect x="13" y="11" width="3" height="2.500" rx="0.750" {...filled} /></>,
  fx: <><path d="M4 10c2-6 4-6 6 0s4 6 6 0" /></>,
  browse: <><path d="M4 5.500h12M4 10h12M4 14.500h7" /></>,
  display: <><rect x="3.500" y="4.500" width="13" height="9" rx="1.500" /><path d="M7.500 16.500h5" /></>,
  single: <><rect x="3.500" y="3.500" width="13" height="13" rx="3" /><circle cx="10" cy="10" r="2.500" /></>,
};

/** The glyph of one part type, with the category as a fallback for a type added later. */
export function PartGlyph({ type, category, size = 20 }: { type: string; category?: string; size?: number }) {
  return (
    <svg width={size} height={size} viewBox="0 0 20 20" fill="none" stroke="currentColor" strokeWidth={1.5} strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
      {PART_TYPE_GLYPHS[type] ?? PART_CATEGORY_GLYPHS[category ?? 'single'] ?? PART_CATEGORY_GLYPHS.single}
    </svg>
  );
}
/** Whether a part type has a glyph of its own (used by a dev check). */
export const hasOwnGlyph = (type: string): boolean => type in PART_TYPE_GLYPHS;
