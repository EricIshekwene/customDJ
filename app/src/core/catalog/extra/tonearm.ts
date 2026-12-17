/**
 * Turntable tonearm. One `tonearm` primitive (see core/PRIMS-READY.md): the 3D stage draws the tube, the
 * counterweight, the rest, the dial and the lever from its fields. The footprint reserves the room the parked arm
 * needs so nothing else lands under it. Sizes from the library research: arms are 180 to 250 mm long, 9 inch
 * (about 230 mm) on nearly every DJ deck.
 */
import type { ModuleDef, ModuleLayout, TonearmPrim } from '../../types';
import { bool, color, colorOr, mirrorLayout, num, opt, select, str, toggle } from '../helpers';
import { PAD, clamp, oneOf } from '../deck/shared';

const SHAPES = ['s', 'straight', 'j'] as const;
const CARTS = ['headshell', 'integrated', 'none'] as const;
/** padding left and right: thinner than the usual 6 mm, so a real 453 mm wide deck holds platter, arm and pitch fader side by side */
const SIDE = 3;

export const tonearm: ModuleDef = {
  type: 'tonearm',
  name: 'Tonearm',
  category: 'deck',
  scope: 'deck',
  unique: true,
  blurb: 'The arm that carries the needle across the record, with its counterweight and fine adjustments.',
  origin: 'DJ turntables and hi-fi record decks',
  suggestedFor: ['turntable'],
  params: [
    select('shape', 'Arm shape', 'Feel', 's', [
      opt('s', 'S-shaped', 'The classic DJ arm. Tracks well and is gentle on records.'),
      opt('straight', 'Straight', 'Short and stiff. Skips less when scratching, wears records a little faster.'),
      opt('j', 'J-shaped', 'One bend near the needle. Common on hi-fi and older decks.'),
    ], { help: 'The shape of the arm tube.' }),
    select('length', 'Arm length', 'Size', '230', [
      opt('150', 'Mini (150 mm)', 'Portable decks with a 7-inch platter.'),
      opt('200', 'Short (200 mm)', 'Straight scratch arms and compact decks.'),
      opt('230', 'Standard 9 inch (230 mm)', 'The size on nearly every DJ turntable.'),
      opt('250', 'Long (250 mm)', 'Tracks a touch better. Needs a deeper deck.'),
    ], { help: 'From the pivot to the needle.' }),
    toggle('counterweight', 'Counterweight', 'Feel', true, { help: 'The round weight at the back. Turn it to set how hard the needle presses on the record.' }),
    toggle('antiSkate', 'Anti-skate dial', 'Feel', true, { help: 'A small dial that stops the arm pulling toward the middle of the record.' }),
    toggle('heightRing', 'Height ring', 'Feel', true, { help: 'A large ring around the base that raises or lowers the arm to suit the cartridge.' }),
    toggle('cueLever', 'Lift lever', 'Extras', true, { help: 'A lever that lowers the needle slowly instead of dropping it by hand.' }),
    select('cartridge', 'Cartridge', 'Feel', 'headshell', [
      opt('headshell', 'Headshell with cartridge', 'A removable headshell: fit any standard cartridge.'),
      opt('integrated', 'One-piece cartridge', 'Cartridge and headshell in one plug-in body. Quick to swap.'),
      opt('none', 'Empty headshell', 'Bring your own cartridge.'),
    ], { help: 'The part that holds the needle.' }),
    color('color', 'Arm colour', 'Look'),
  ],
  layout(p, ctx) {
    const length = clamp(num(p, 'length', 230), 120, 260);
    const mini = length < 180;
    const heightRing = bool(p, 'heightRing', true);
    const counterweight = bool(p, 'counterweight', true);
    const antiSkate = bool(p, 'antiSkate', true);
    const cueLever = bool(p, 'cueLever', true);
    const shape = oneOf(str(p, 'shape', 's'), SHAPES, 's');
    const base = mini ? (heightRing ? 44 : 32) : heightRing ? 60 : 44;
    // room around the pivot, mm: toward the platter (left), away from it (right), behind and in front
    // (the dial and the lever sit on the base plate, inside its circle, so a pitch fader can stand right beside it)
    const left = Math.max(base / 2, shape === 'straight' ? 14 : 26);
    const right = base / 2;
    const back = Math.max(base / 2, counterweight ? (mini ? 46 : 68) : 0);
    const front = length + 14;
    const arm: TonearmPrim = {
      id: 'tonearm', kind: 'tonearm', x: SIDE + left, y: PAD + back, rot: 180, role: 'tt-tonearm', legendPos: 'none',
      shape, length, baseDiameter: base, counterweight, antiSkate, heightRing, cueLever,
      cartridge: oneOf(str(p, 'cartridge', 'headshell'), CARTS, 'headshell'), swing: 0, color: colorOr(p, 'color'),
    };
    const layout: ModuleLayout = { w: SIDE * 2 + left + right, d: PAD * 2 + back + front, primitives: [arm], provides: ['tt.tonearm'] };
    return ctx?.mirrored ? mirrorLayout(layout) : layout;
  },
};
