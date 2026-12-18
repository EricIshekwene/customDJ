import type { ModuleDef } from '../../types';
import { withSpacing } from '../spacing';
import { withWording } from '../wording';
import { deckDisplay } from './deck-display';
import { deckSelect } from './deck-select';
import { hotcues } from './hotcues';
import { jog } from './jog';
import { loop } from './loop';
import { pads } from './pads';
import { search } from './search';
import { stems } from './stems';
import { tempo } from './tempo';
import { transport } from './transport';

/** The deck half of the catalog, in the order a DJ builds a deck. */
export const deckModules: ModuleDef[] = [jog, transport, tempo, pads, hotcues, loop, stems, deckDisplay, search, deckSelect].map(withSpacing).map(withWording);
