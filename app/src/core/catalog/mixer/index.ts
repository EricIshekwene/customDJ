import type { ModuleDef } from '../../types';
import { withSpacing } from '../spacing';
import { withWording } from '../wording';
import { browse, mainDisplay } from './browse';
import { channelStrip } from './channelStrip';
import { crossfader } from './crossfader';
import { fxUnit } from './fx';
import { master, masterMeter, mic } from './master';
import { singleModules } from './singles';

/** The mixer / global / single-control half of the catalog. */
export const mixerModules: ModuleDef[] = [
  channelStrip, crossfader, master, mic, masterMeter, fxUnit, browse, mainDisplay, ...singleModules,
].map(withSpacing).map(withWording);
