import type { ModuleDef } from '../../types';
import { withSpacing } from '../spacing';
import { withWording } from '../wording';
import { buttonGrid, encoderBank, faderBank, knobBank } from './banks';
import { platter } from './platter';
import { fxPaddles, headphones, mediaSlot, textDisplay } from './round7';
import { socket } from './round8';
import { tonearm } from './tonearm';
import { xyPad } from './xypad';

/** Round 5 parts: turntable parts, generic control banks and the XY touch pad. */
export const extraModules: ModuleDef[] = [platter, tonearm, knobBank, encoderBank, faderBank, buttonGrid, xyPad, textDisplay, fxPaddles, mediaSlot, headphones, socket].map(withSpacing).map(withWording);
export { buttonGrid, encoderBank, faderBank, fxPaddles, headphones, knobBank, mediaSlot, platter, socket, textDisplay, tonearm, xyPad };
