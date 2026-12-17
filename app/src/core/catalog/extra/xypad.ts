/** XY touch pad for effects: one finger steers two things at once (for example filter and echo). */
import type { ModuleDef, Primitive, XYPadPrim } from '../../types';
import { bool, color, colorOr, num, opt, range, select, str, toggle } from '../helpers';
import { btn, clamp, finish, oneOf } from '../deck/shared';

const SIZES: Record<string, [number, number]> = { small: [60, 60], medium: [90, 70], large: [110, 90], wide: [130, 70] };

export const xyPad: ModuleDef = {
  type: 'xy-pad',
  name: 'XY touch pad',
  category: 'fx',
  scope: 'global',
  unique: false,
  blurb: 'A touch pad for effects: slide a finger left and right for one thing, up and down for another.',
  origin: 'Effects units and touch controllers',
  suggestedFor: ['addon', 'mixer', 'controller'],
  params: [
    select('size', 'Pad size', 'Size', 'medium', [
      opt('small', 'Small (60 × 60 mm)', 'A thumb pad.'), opt('medium', 'Medium (90 × 70 mm)', 'Room for two fingers.'),
      opt('large', 'Large (110 × 90 mm)', 'The size on dedicated effects units.'), opt('wide', 'Wide (130 × 70 mm)'),
      opt('custom', 'Custom', 'Set the exact size.'),
    ]),
    range('widthMm', 'Exact width', 'Size', 90, 40, 200, 1, 'mm', { visibleIf: { key: 'size', in: ['custom'] } }),
    range('depthMm', 'Exact depth', 'Size', 70, 40, 200, 1, 'mm', { visibleIf: { key: 'size', in: ['custom'] } }),
    select('surface', 'Surface', 'Look', 'grid', [
      opt('none', 'Plain', 'A matte touch surface with no lights.'),
      opt('grid', 'LED grid', 'Dots of light under the surface follow your finger.'),
      opt('screen', 'Touch screen', 'The pad is a colour screen that shows the effect.'),
    ]),
    toggle('crosshair', 'Printed centre lines', 'Look', false, { help: 'Thin lines that mark the middle.' }),
    toggle('hold', 'Hold button', 'Extras', false, { help: 'Keeps the effect where your finger was when you let go.' }),
    color('color', 'Light colour', 'Look'),
  ],
  layout(p, ctx) {
    const preset = str(p, 'size', 'medium');
    const [w, h] = preset === 'custom' ? [clamp(num(p, 'widthMm', 90), 40, 200), clamp(num(p, 'depthMm', 70), 40, 200)] : SIZES[preset] ?? SIZES.medium;
    const surface = oneOf(str(p, 'surface', 'grid'), ['none', 'grid', 'screen'] as const, 'grid');
    const pad: XYPadPrim = {
      id: 'xy', kind: 'xypad', x: w / 2, y: h / 2, w, h, surface, role: 'xy', legendPos: 'none',
      ledCols: surface === 'grid' ? Math.round(clamp(w / 11, 4, 16)) : undefined, ledRows: surface === 'grid' ? Math.round(clamp(h / 11, 4, 16)) : undefined,
      color: colorOr(p, 'color'), crosshair: bool(p, 'crosshair') || undefined,
    };
    const prims: Primitive[] = [pad];
    if (bool(p, 'hold')) prims.push(btn('hold', 9, h + 4 + 5, 18, 10, { role: 'fx-on', legend: 'HOLD' }));
    return finish(prims, ['ctl.xy', 'fx.unit'], { ...ctx, mirrored: false });
  },
};
