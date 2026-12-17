import type { ReactNode } from 'react';

/* Base illustrations for the two newer base kinds. Same canvas and line weight as ArtController, ArtPlayer, ArtMixer in ../icons. */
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

/** Record deck: platter, tonearm, pitch fader, start button. */
export const ArtTurntable = (p: ArtProps) => (
  <Art {...p}>
    <rect x="26" y="3" width="68" height="58" rx="5" />
    <circle cx="53" cy="31" r="21" /><circle cx="53" cy="31" r="7" /><circle cx="53" cy="31" r="1.25" />
    <circle cx="84" cy="12" r="3.5" />
    <path d="M84 15.500v13l-7 11" />
    <rect x="73.500" y="38" width="5" height="6" rx="1" transform="rotate(32 76 41)" />
    <path d="M87 39v15" /><rect x="85.500" y="45" width="3" height="5" rx="1" />
    <rect x="30" y="53" width="7" height="4.500" rx="1" />
  </Art>
);

/** Small pad or effects unit: a row of knobs over two rows of pads. */
export const ArtAddon = (p: ArtProps) => (
  <Art {...p}>
    <rect x="30" y="8" width="60" height="48" rx="5" />
    <circle cx="41.500" cy="18" r="2.500" /><circle cx="53.500" cy="18" r="2.500" /><circle cx="66.500" cy="18" r="2.500" /><circle cx="78.500" cy="18" r="2.500" />
    <rect x="37" y="27" width="9" height="9" rx="1.500" /><rect x="49" y="27" width="9" height="9" rx="1.500" />
    <rect x="62" y="27" width="9" height="9" rx="1.500" /><rect x="74" y="27" width="9" height="9" rx="1.500" />
    <rect x="37" y="40" width="9" height="9" rx="1.500" /><rect x="49" y="40" width="9" height="9" rx="1.500" />
    <rect x="62" y="40" width="9" height="9" rx="1.500" /><rect x="74" y="40" width="9" height="9" rx="1.500" />
  </Art>
);
