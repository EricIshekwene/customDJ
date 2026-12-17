## What the builder cannot express yet (for CORE-GEAR)

- Density. Real gear packs controls tighter than the catalog parts allow: a channel strip is 253 to 314 mm deep whatever the fader length, every part carries its own padding plus a 6 mm gap, and auto-arrange always puts the mixer in one column with browse on top and the crossfader below. This is why most bodies grow (median about 13% wider and 26% deeper than the real unit). A "compact" strip (knobs closer, 200 mm deep) and a tighter arrange mode would let most two-deck controllers keep their real size.
- The growth comes from the dedicated parts, not from the generic leftovers: of 46 grown models that carry leftover banks, none would keep its real size with the banks left off (measured). 49 grown models are within 10% of the real width and depth.
- Auto-arrange stacks generic banks in one column under the mixer. The library therefore places leftover banks itself (core/library/index.ts `place`): first in free room on the real faceplate, then in rows in front of or beside the layout. Pressing "Tidy up" (autoArrange) on a library build stays valid for all 369, but on 24 of them the body gets over 30% wider or deeper. A "banks" row in arrange.ts that wraps at the body width would fix that. When auto-arrange cannot place a build at all, the library packs the parts in rows (a turntable as platter, tonearm, pitch fader in one row).
- Battle mixers: pad blocks are mapped to `pads` on decks 1 and 2 of a mixer base, and auto-arrange puts them left and right of the mixer, so the body gets much wider than a real 10 inch mixer. Pads above the faders (inside the mixer column) are not possible.
- More than 8 channels (none in the library after the limit was raised from 6), tonearm on the left, dust covers, feet, batteries, phone slots, removable stands, indicator lights: left out (the "dropped" column above).
- Four-deck controllers with two platters are built as two decks with a `deck-select` part on each (layer switch), and the list shows the real deck count.
- Player with two layers (dual-layer media players) is built as one deck.
- Legends: maker names for controls ("X-PAD", "MAG FOUR") are never printed. Banks made from leftover rows carry no title.
- `standalone: true` in the research means "works without a computer". For mixers, turntables and add-on units that is not the builder's standalone mode (playing from USB or SD), so they are built with `system.mode` controller. Only all-in-ones, players and standalone controllers get standalone or hybrid, with a screen, a browse knob and a media slot.
- Turntable height: the published height includes the dust cover, so the plinth is capped at 100 mm.
- The list shows the size the build really opens at. `sizeKnown` is true only when that is the published size (the body did not grow).
- Colour: only the first listed finish is used. Two-tone bodies and coloured special editions are not shown.

## How the mapping decides (short)

- Category to base: controller and all-in-one to `controller` (all-in-one and standalone units get `system.mode` standalone or hybrid, a screen, a browse knob and a media slot), mixer to `mixer`, media-player to `player`, turntable to `turntable`, the rest to `addon` unless the unit has decks and at least two channels.
- Jog: nearest named size within 7 mm of the real diameter, otherwise the exact diameter as a custom size. Platter: 12, 10 or 7 inch or the exact diameter. Pitch and channel faders: named travel when within about 5 mm, otherwise exact custom travel. Pads: the real rows x columns per deck. EQ bands from the knob count per channel.
- Screens: per-deck screens to `deck-display`, one shared screen to `main-display` (nearest size, or exact diagonal), small effect displays to the screen of `fx-unit`, on-jog displays to the jog centre screen.
- Sockets: master outputs, booth, headphone sizes, mic, line and phono inputs, media slots, link, USB and MIDI ports and the power supply are read from the io list. Where the list is empty the unit gets what its kind always has.
- Few or no component rows: decks get jog, pitch fader, play and cue; mixers and controllers with channels get strips, a master section and a crossfader; standalone units get a screen and a browse knob. Those entries are approximate, and the section "Parts filled in" counts each assumption.
- Fixes of the rules engine are applied when a faithful conversion still has an error, then written into data.json, so opening an entry never needs a fix round.

## Rules that changed while this was built

- The checklist threw on bases `turntable` and `addon` early in the round (fixed by CORE-GEAR since). buildRecord catches an engine exception and reports it instead of failing the whole list.
- `standalone.display` and `standalone.browse` fired on 38 mixers and turntables while the research flag `standalone` was read as the builder's standalone mode. That was a mapping error, corrected in the converter (see above), not a rule error.
- `mix.blend` (warning now): two controllers with two decks and no mixer section (Akai AFX, Denon DJ DN-HC4500) have no crossfader and no channel faders in real life. The rule asks for one. They are kept as the real units are.
- `addon.connection`: four analogue add-ons (two replacement crossfaders, a reverse switch, a cartridge) have no USB, MIDI or audio socket in real life. The engine asks for a way to connect, so its fix (a USB port) is applied and they are approximate.
- SIZE_LIMITS moved twice during the round. The list sizes of pocket units follow the live minimum, so run `node tools/library/convert.mjs` again after any change to SIZE_LIMITS, MAX_CHANNELS or a module footprint (the library test reports "listed ... built ..." when the list drifts more than 60 mm from what is built).
