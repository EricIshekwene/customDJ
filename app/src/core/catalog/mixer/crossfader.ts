import type { ModuleDef } from '../../types';
import { bool, color, colorOr, opt, range, select, toggle } from '../helpers';
import { FADER_TECHS, faderSizeParam, faderTechParam, finish, hgroup, item, miniOf, pick, presetOr, vgroup } from './kit';
import type { Item } from './kit';

/** clear faceplate left and right of the slot so the hand has room to cut */
const HAND_ROOM = 24;

export const crossfader: ModuleDef = {
  type: 'crossfader',
  name: 'Crossfader',
  category: 'mixer',
  scope: 'global',
  unique: true,
  blurb: 'The horizontal fader that cuts and blends between the left and right decks.',
  origin: 'Battle mixers',
  suggestedFor: ['mixer', 'controller'],
  params: [
    select('travel', 'Length', 'Size', '45', [
      opt('30', '30 mm', 'Short: compact and pocket units'),
      opt('45', '45 mm', 'The standard for cutting and blending'),
      opt('60', '60 mm', 'Long, for slow blends'),
      opt('custom', 'Custom'),
    ], { help: 'How far the crossfader travels from side to side.' }),
    range('travelMm', 'Exact travel', 'Size', 45, 20, 75, 1, 'mm', { visibleIf: { key: 'travel', in: ['custom'] } }),
    faderSizeParam(),
    faderTechParam('tech', 'Fader type', 'conductive-plastic'),
    select('cap', 'Cap', 'Feel', 'cross', [
      opt('cross', 'Crossfader cap', 'Low and wide, made for fast cuts'),
      opt('fat', 'Fat', 'Tall and chunky'),
      opt('slim', 'Slim', 'Narrow, for fingertip crab scratches'),
    ]),
    toggle('curve', 'Curve knob', 'Extras', true, { help: 'Sets how sharply the sound cuts in: smooth for blends, sharp for scratching.' }),
    toggle('reverse', 'Reverse switch', 'Extras', false, { help: 'Flips left and right (hamster style).' }),
    toggle('tension', 'Feel adjust', 'Extras', false, { help: 'Makes the fader looser or stiffer under your fingers.' }),
    toggle('cutIn', 'Cut-in adjust', 'Extras', false, { help: 'Sets how far from the edge the sound opens.' }),
    color('capColor', 'Cap colour'),
  ],
  layout(p, ctx) {
    const travel = presetOr(p, 'travel', 'travelMm', 45, 20, 75);
    const extras: Item[] = [];
    if (bool(p, 'curve', true)) {
      extras.push(item({ id: 'curve', kind: 'knob', diameter: 11, height: 11, cap: 'slim', detent: false, value: 0.85, role: 'xfader-curve', legend: 'CURVE' }));
    }
    if (bool(p, 'reverse')) {
      extras.push(item({ id: 'reverse', kind: 'switch', style: 'slide', positions: 2, w: 10, h: 5, role: 'xfader-reverse', legend: 'REVERSE' }));
    }
    if (bool(p, 'tension')) {
      extras.push(item({ id: 'tension', kind: 'knob', diameter: 11, height: 11, cap: 'slim', detent: false, value: 0.4, role: 'custom', legend: 'FEEL' }));
    }
    if (bool(p, 'cutIn')) {
      extras.push(item({ id: 'cut-in', kind: 'knob', diameter: 9, height: 9, cap: 'slim', detent: false, value: 0.2, role: 'custom', legend: 'CUT IN' }));
    }
    const fader = item({
      id: 'xfader', kind: 'fader', travel, orientation: 'horizontal', cap: pick(p, 'cap', ['cross', 'fat', 'slim'] as const, 'cross'),
      tech: pick(p, 'tech', FADER_TECHS, 'conductive-plastic'), value: 0.5, scale: true, capColor: colorOr(p, 'capColor'),
      role: 'xfader', legendPos: 'none', ...miniOf(p),
    });
    // a pocket mixer's mini crossfader leaves less room either side (its whole body is pocket sized)
    const handRoom = miniOf(p).mini ? 12 : HAND_ROOM;
    const root = vgroup([extras.length > 0 && hgroup(extras, 6, 20), fader], 8);
    return finish(root, ['mix.crossfader'], ctx, { minW: fader.w + handRoom * 2 });
  },
};
