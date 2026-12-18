/**
 * Round 12 (UI12): the body and the engravings said in the words of the Build chapters, for the Body chapter's Feet
 * tile and the Review step (user test R10-7: "Review does not list the engravings or the body choices by name"; "the
 * Feet tile reads Round on a unit that stands on pucks").
 *
 * Words name what the 3D model draws: a round foot style under a likeness body is drawn as big round pucks under the
 * decks (`chassis.puckFeet`) or as the end caps reaching the desk (`chassis.capFeet`), and on a big body on tall feet
 * as wide blocks (three/shared `footWidthOf`). Pure: no DOM, no store.
 */
import { SECTION_PRESETS, sectionPresetOf, slimnessOf } from '../core/body';
import { bodyShape, rearSupport, surfaceInfo, surfaceOf } from '../core/defaults';
import type { Build, Chassis, Engraving } from '../core/types';
import { footWidthOf } from '../three/shared';
import { bodyCopy } from './guide/flows';
import type { BodyGroup } from './guide/flows';

/** What the feet are drawn as. 'round' is the small rubber foot. */
export type FeetDrawn = 'none' | 'round' | 'puck' | 'caps' | 'blocks' | 'wedge' | 'tall';

/** The name and the short line of the foot style the model is standing on now, and what is drawn. */
export function feetWords(ch: Chassis): { drawn: FeetDrawn; label: string; hint: string } {
  const shape = bodyShape(ch);
  // three/Likeness.tsx (round 12): pucks and end-cap feet only under the round style, pucks only on feet over 0.5 mm
  if (shape.feetHeight <= 0.5) return { drawn: 'none', label: 'None', hint: 'Sits on the table' };
  if (shape.feet === 'wedge') return { drawn: 'wedge', label: 'Wedge', hint: 'Wide and grippy' };
  if (shape.feet === 'tall') return { drawn: 'tall', label: 'Tall', hint: 'Slim legs' };
  if (shape.puckFeet > 0) return { drawn: 'puck', label: 'Pucks', hint: `Big rubber pucks, ${Math.round(shape.puckFeet)} mm` };
  if (shape.capFeet) return { drawn: 'caps', label: 'End caps', hint: 'The end caps stand on the table' };
  if (footWidthOf(ch, shape.feetHeight) > 0) return { drawn: 'blocks', label: 'Blocks', hint: 'Wide rubber blocks' };
  return { drawn: 'round', label: 'Round', hint: 'Rubber pads' };
}

/** The words of a round foot style on this body, for its tile, whether or not it is the chosen one. */
export function roundFeetWords(ch: Chassis): { drawn: FeetDrawn; label: string; hint: string } {
  const w = feetWords({ ...ch, feet: 'round', feetHeight: bodyShape(ch).feetHeight || 4 });
  return w.drawn === 'none' ? { drawn: 'round', label: 'Round', hint: 'Rubber pads' } : w;
}

/** The slim-to-chunky tiles of the Body chapter: name, value (1 = slim), as in guide/Body.tsx. */
export function slimTiles(base: Build['base']): Array<[string, number]> {
  return base === 'turntable' ? [['Thin', 1], ['Classic', 0.6], ['Heavy', 0.15]] : [['Slim', 1], ['Standard', 0.65], ['Chunky', 0.2]];
}

/** The engraving styles in the Engraving chapter's words (guide/Engraving.tsx `STYLE_NAMES`). */
export const ENGRAVE_STYLE_WORDS: Record<Engraving['style'], string> = { engraved: 'Etched', printed: 'Painted', inlay: 'Deep cut' };

/** One line of the body summary: the Body chapter group it comes from, its title there, the choice, the control. */
export interface BodyRow { group: BodyGroup; title: string; value: string; param: string }

const PARAM: Record<BodyGroup, string> = { size: 'width', slim: 'slimness', tilt: 'tilt', feet: 'feet', rear: 'rearRise', ends: 'endCaps', corners: 'corners', panels: 'sections' };

/** Every body choice by name, in the order the Body chapter asks for them on this kind of gear. */
export function bodyRows(build: Build): BodyRow[] {
  const ch = build.chassis;
  const shape = bodyShape(ch);
  const copy = bodyCopy(build.base);
  const value: Record<BodyGroup, () => string> = {
    size: () => `${Math.round(ch.width)} × ${Math.round(ch.depth)} mm`,
    slim: () => {
      const s = slimnessOf(build);
      const tile = slimTiles(build.base).find(([, v]) => Math.abs(s - v) < 0.08);
      return `${tile ? tile[0] : 'Your own'} · ${Math.round(ch.height)} mm`;
    },
    tilt: () => {
      if (!(shape.tilt > 0)) return 'Flat';
      const held = rearSupport(ch).kind;
      return `${shape.tilt}° · ${held === 'legs' ? 'on rear legs' : held === 'wedge' ? 'on a wedge' : 'nothing holds it'}`;
    },
    feet: () => {
      const f = feetWords(ch);
      return f.drawn === 'none' ? 'None' : `${f.label} · ${Math.round(shape.feetHeight)} mm high`;
    },
    rear: () => (shape.raised ? `${shape.rearRiseShape === 'step' ? 'Step' : 'Ramp'} · ${Math.round(shape.rearRise)} mm higher` : 'None'),
    ends: () => {
      const cheeks = ch.sideCheeks && ch.sideCheeks !== 'none';
      const caps = shape.endCaps === 'rails' ? 'Rails' : shape.endCaps === 'handles' ? 'Handles' : '';
      return [caps, cheeks ? 'Wood cheeks' : ''].filter(Boolean).join(' and ') || 'Plain';
    },
    corners: () => `${ch.corner <= 4 ? 'Sharp' : ch.corner <= 15 ? 'Soft' : 'Round'} · ${Math.round(ch.corner)} mm`,
    panels: () => {
      const p = sectionPresetOf(build);
      return p === 'custom' ? `${shape.sections.length} panels of its own` : SECTION_PRESETS.find((k) => k.id === p)?.label ?? 'One plate';
    },
  };
  return copy.order.map((g) => ({ group: g, title: copy.words[g].title, value: value[g](), param: PARAM[g] }));
}

/** One line per engraving: what it says (or that it is a logo) and where it sits, in the chapter's words. */
export function engravingRows(build: Build): Array<{ id: string; title: string; meta: string; logo: boolean }> {
  return build.engravings.map((e) => {
    const logo = Boolean(e.art);
    const text = e.text.trim();
    const where = surfaceInfo(build, surfaceOf(e))?.label ?? 'Top';
    return {
      id: e.id, logo,
      title: logo ? (text && text !== 'Logo' ? `Logo: ${text}` : 'Your logo') : text ? `“${text}”` : 'Empty engraving',
      meta: `${where} · ${ENGRAVE_STYLE_WORDS[e.style] ?? 'Etched'} · ${Math.round(e.size)} mm`,
    };
  });
}
