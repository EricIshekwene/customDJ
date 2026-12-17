# Catalog reference for the library converter (round 5, updated round 7)

## New in round 7 (primitive fields for the 3D scene; all optional, omitted = today's look)

| primitive | field | values | what to draw |
|---|---|---|---|
| every primitive | `face` | `'top'` \| `'front'` \| `'rear'` | which wall the control sits on (copied from the placed module by `resolveBuild`); omitted = top |
| `jog` | `rim` | `'plain'` \| `'dimpled'` \| `'ribbed'` \| `'strobe'` | the silver band around the edge of the top: smooth, finger dimples, fine radial ribs, rows of strobe dots. Omitted = as before (from `side`) |
| `jog` | `platterColor` | css hex | colour of the platter top / record surface (omitted: vinyl = near black) |
| `jog` | `slipmat` | css hex or `'none'` | a felt slipmat ring showing between the record and the rim |
| `jog` | `center: 'screen-round'` | | a round colour screen in the middle, 40 % of the diameter (works with `motorized`) |
| `pad` | `color` (per pad) | css hex | `led: 'rainbow'` on `pads` gives every pad its own colour |
| `pad` | `w`, `h` | mm | non-square pad (`padShape: 'wide'`); `size` is then the longer side |
| `encoder` | `ring`, `ringColor` | `'none'` \| `'white'` \| `'blue'` \| `'rgb'` | lit ring around the base of the cap (`rgb` uses `ringColor`, else the build accent) |
| `knob` | `tickRing` | boolean | printed ring of 11 tick marks around the knob |
| `knob` | `pointer` | css hex | colour of the pointer line on the cap (omitted = white) |
| `button` | `style: 'backlit'`, `glow` | css hex | translucent hard key lit evenly from behind in `glow` |
| `button` | `size: 'large'` | | a big square key (START/STOP), drawn with a lit frame in `glow` / `color` |
| `label` | `size`, `align`, `color`, `maxWidth`, `variant: 'title'` | | printed legends: text height in mm, alignment, ink colour, widest run in mm, title with a thin underline |
| `screen` | `shape: 'round'` | | round screen, `w` = `h` = diameter |
| `screen` | `content: 'text'`, `lines`, `text`, `color` | | small monochrome text display with one or two lines |
| `screen` | `bezel` 1 to 2 | mm | thin-bezel screen |
| `meter` | `style: 'needle'` | | moving-needle VU window, `w` x `h` is the window |
| `switch` | `style: 'joystick'` \| `'lever'` \| `'slot'`, `media` | | thumb stick (`w` = `h` = cap), long lever in a slot, media slot (`media: 'sd'` \| `'usb'`) |

`ModuleDef.faces?: Array<'top' | 'front' | 'rear'>` says which walls a part may sit on (omitted = top only).
`ModuleLayout.providesFor?: Array<{ channel?, deck?, caps }>` is how a role bank gives capabilities to several channels.

Written by CORE-GEAR. The tables below are generated from the live registry (`allModuleDefs()`), so the keys, values
and defaults are exact. Old parts first, the seven new ones at the end (`platter`, `tonearm`, `knob-bank`,
`encoder-bank`, `fader-bank`, `button-grid`, `xy-pad`). Call `loadCatalog()` before anything else.

## Round 7: what the parts can say now (settings)

Every setting below is optional and its default leaves the part exactly as it was (the default layouts of all 34
older parts are byte-identical to round 6, and the eleven templates keep their prices to the cent). Every one works
at every `spacing`. The full tables are in "Every part in the catalog" at the end.

| part | setting | values (default first) | what it gives |
|---|---|---|---|
| `jog` | `rim` | `auto`, `plain`, `dimpled`, `ribbed`, `strobe` | the band round the top edge; `auto` = as before |
| `jog` | `platterColor` | css hex or `''` | colour of the top (the record on a motorized platter) |
| `jog` | `slipmat` (+ `slipmatColor`) | `none`, `black`, `grey`, `white`, `red`, `blue`, `custom` | felt ring under the record |
| `jog` | `center` | adds `screen-round` | round colour screen, needs 100 mm or more, gives `deck.display` |
| `jog` | `motorized: true` | | still forces `top: 'vinyl'`; `rim`, `platterColor`, `slipmat`, `center`, `color` all still apply |
| `pads` | `led` | adds `rainbow` | each pad its own colour (8 colours, repeating; `RAINBOW` in deck/pads.ts) |
| `pads` | `modeRow` | `auto`, `2` to `8` | one row of small keys as wide as the grid, above it (replaces `modes`) |
| `pads` | `modeStyle`, `modeColor` | `rubber`, `backlit` | backlit = white (or `modeColor`) glowing keys |
| `pads` | `padShape` | `square`, `wide` | wide = 1.5 times as wide as tall |
| `pads` | `gap`, `rowGap` | 2 to 10, 0 to 24 (0 = same as `gap`) | column gap and row gap apart (`gap` keeps its old 10 mm limit, which a build-code test relies on) |
| `pads` | `grid: 'custom'` + `rows`, `cols` | 1 to 8, 1 to 16 | clip grids (any `RxC` string still works too) |
| `pads` | `padSize` | adds `mini` (15 mm) | custom 10 to 40 |
| `transport` | `style` | adds `square-stack`, `single-start` | SYNC, CUE and a 34 mm square START/STOP in one column (46 x 84 mm); one big START/STOP alone (46 x 46, gives `deck.play` only) |
| `transport` | `scale` | now 45 to 130 % | 10 mm keys with `style: 'compact'` |
| `knob-bank`, `encoder-bank`, `fader-bank` | `role` | `generic`, `eq`, `filter`, `fx`, `channel-faders` (knob: all; encoder: no channel-faders; fader: generic, channel-faders, fx) | the bank's job, see "Role banks" |
| same | `firstChannel` | 1 to 8 | channel of the left column |
| `knob-bank`, `encoder-bank` | `eqRows` | text, `trim,high,mid,low` | job of each row, top first: trim, gain, high, hi, himid, mid, lowmid, low, filter, send, fx, level, pan |
| all four banks | `legends`, `legendText` | `none`, `numbers`, `jobs` (role banks), `custom` | per-cell printed labels; `custom` reads `legendText`: comma separated, row by row |
| `knob-bank` | `rowGap`, `tickRing`, `pointer` | | row gap apart from `gap`; printed tick ring; pointer line colour |
| `encoder-bank`, `single-encoder` | `ring`, `ringColor` | `none`, `white`, `blue`, `rgb` | lit ring round the foot of the cap |
| `single-knob`, `channel-strip` | `tickRing`, `pointer` | | as above |
| `single-button` | `style: 'backlit'`, `glow`; `size` adds `mini` (10 x 10) and `big-square` (36 x 36, primitive `size: 'large'`) | | white, blue or any colour backlit keys; the big square START/STOP on its own |
| `single-switch` | `style` adds `joystick`, `lever`; `scale` from 60 % | | thumb stick, long-throw lever |
| `single-screen` | `frame: 'thin'` (1.5 mm bezel), `bezel` from 1 mm, `shape: 'round'` | | thin-bezel and round screens |
| `single-meter` | `style: 'needle'` | | a VU needle window, 34 x 22 mm (72 x 22 when `stereo`) |
| `channel-strip` | `level` adds `none` | | knobs only; put the faders in a `fader-bank` with `role: 'channel-faders'` on another panel |
| `channel-strip` | `knobSize` | `standard`, `pocket`, `large` | pocket = 12 mm EQ knobs; large = 18 mm EQ, 26 mm isolator and filter |
| `channel-strip` | `sends` | `0`, `1`, `2` | small send knobs under the EQ (gives `mix.fxAssign`) |
| `channel-strip` | `secondKnob` | `none`, `colour`, `fx` | a second large knob under the filter |
| `channel-strip` | `cueStyle` | `single`, `ab` | CUE A and CUE B side by side |
| `channel-strip` | `width` adds `28`; `widthMm` from 18 | | pocket strips |
| `mic` | `knobSize: 'pocket'` | | 10 mm knobs; `layout: 'row'` for the front lip |
| `tonearm` | `length` adds `150` | | short arm of a portable deck |

**New parts**

| part | what | key settings | gives |
|---|---|---|---|
| `text-display` | a thin one-line or two-line text screen (8 or 15 mm tall) | `lines` 1 / 2, `width` 30 / 50 / 80 / custom 16 to 160, `shows` info / fx / deck, `text`, `glow` | `deck.display` when `shows: 'deck'` |
| `fx-paddles` | effect paddles on their own (no longer only inside `fx-unit`) | `count` 1 / 2, `size` small / standard / large, `gap` 6 to 120, `display` (a two-line text display between them), `depth` knob, `legend` | `fx.unit`, `fx.paddle` |
| `media-slot` | SD or USB slot on the panel, with an activity light | `media` usb / sd, `count` 1 / 2, `light` | nothing (count it in `system.mediaSlots`) |
| `headphones` | headphone level and cue/master mix on their own | `mix`, `split`, `layout` row / column, `knobSize` | `mix.headphoneLevel`, `mix.headphoneMix` |

**Front and rear walls (`ModuleDef.faces`)**: `single-knob`, `single-button`, `single-switch`, `mic`, `headphones`,
`text-display` may go on `'top'` or `'front'`; `media-slot` on `'top'`, `'front'` or `'rear'`. Every other part is top
only. Set `PlacedModule.face` (core/BODY.md). Use `layout: 'row'` and `spacing: 'tight'` on a low front lip.

**Role banks.** A bank with a job does the work of several channel strips:

    { type: 'knob-bank', params: { role: 'eq', rows: 4, cols: 4, legends: 'jobs', tickRing: true } }   // trim, high, mid, low for channels 1 to 4
    { type: 'encoder-bank', params: { role: 'filter', cols: 4, ring: 'blue', size: 'large' } }          // one filter per channel
    { type: 'fader-bank', params: { role: 'channel-faders', count: 4, buttons: 'below' } }              // volume and cue per channel
    { type: 'crossfader' }, { type: 'master' }                                                         // validate: zero errors (tested)

Column `c` belongs to channel `firstChannel + c`. The layout lists the capabilities per channel in
`layout.providesFor` (`mix.trim`, `mix.eq`, `mix.filter`, `mix.fxAssign`, `mix.channelFader`, and `mix.cue` for the
buttons of a channel-fader bank) and gives `fx.colorFx` (filter) or `fx.unit` (fx) to the build. The control roles are
the channel-strip ones (`trim`, `eq-hi`, `eq-mid`, `eq-low`, `filter`, `channel-fader`, `cue-select`), and Play mode
moves the right channel (`bankChannel(layout, prim)` in extra/banks.ts). **Open point:** `resolveBuild` must add
`providesFor` to `channelCaps` (four lines in core/resolve.ts, reported to CORE-BODY). Until then only the column on
the bank's own channel (channel 1 when it has none) reaches the rules: `validate` reports zero errors for the bank
mixer above (tested), but the build counts as a one-channel mixer. Workaround that needs nothing: one bank per channel with `cols: 1` and
`channel` set on the placed part.

**A motorized four-channel performance controller from these parts** (footprints at standard spacing):

| block | part and settings | size mm |
|---|---|---|
| platter | `jog` `{ size: '7in', motorized: true, rim: 'strobe', slipmat: 'grey', center: 'screen-round', ring: 'none' }` | 190 x 190 |
| SYNC / CUE / START-STOP column | `transport` `{ style: 'square-stack' }` | 46 x 84 |
| pads with mode row | `pads` `{ led: 'rainbow', modeRow: '4', modeStyle: 'backlit', material: 'translucent' }` | 121 x 73 at compact |
| pitch fader | `tempo` `{ travel: 'long' }` | 36 x 163 |
| 4 x 4 knob grid with white pointers | `knob-bank` `{ role: 'eq', rows: 4, cols: 4, gap: 8, rowGap: 6, tickRing: true, pointer: '#ffffff', legends: 'jobs' }` | 96 x 90 |
| four blue encoders | `encoder-bank` `{ cols: 4, ring: 'blue', size: 'large', role: 'filter' }` | 136 x 34 |
| paddles with a small display | `fx-paddles` `{ display: true }` | 93 x 43 |
| four channel faders (recessed panel) | `fader-bank` `{ role: 'channel-faders', count: 4, pitch: 34, tech: 'conductive-plastic' }` | 130 x 90 |
| crossfader, master | `crossfader`, `master` | |
| front lip | `mic` `{ layout: 'row' }` and `headphones` with `face: 'front'` | 80 x 18 and 40 x 20 at tight |
| single lit keys | `single-button` `{ style: 'backlit', glow: '#3b9dff' }`; the green key: `glow: '#2bff6a'` | 34 x 25 |

**Answers to the flagship author's list of 22:43** (all in, all optional, defaults unchanged):

| asked | setting | note |
|---|---|---|
| 1. separate row pitch, per-row cap colour | `knob-bank.rowGap`, `encoder-bank.rowGap`, `knob-bank.rowColors` (`'#8a8a90,#f2f2f2,#f2f2f2,#f2f2f2'`) | pitch = cap + gap: 10 mm caps, `gap: 26.2`, `rowGap: 16` gives 36.2 x 26 |
| 2. mode keys inside `pads` | `modeRowGap` 3 to 40 (clear space under the keys), `modeRowHeight` 6 to 14, `displayStrip: true` | the strip is a one-line text screen `mode-display`, grid width, 14 mm tall with its frame; it needs `modeRowGap` 22 or more (raised to that when smaller) |
| 3. 4:3 pads | `padShape: 'wide-4-3'` | `padSize: 'custom'`, `padMm: 21` gives 28 x 21 |
| 4. square-stack pitches | `transport.keyGap`, `transport.bigKeyGap` 3 to 30 | clear gaps: 10.5 and 14.5 give centre pitches 23.5 and 38 |
| 5. cue keys above the faders | `fader-bank.buttonGap` 2 to 30 | clear space between the fader end and the key |
| 6. exact key sizes | `button-grid.keyW`, `keyH` (0 = from `size` and `shape`), `rowGap` | not for `shape: 'round'` or `style: 'pad'` |
| 9. glowing key rows | `button-grid.style: 'backlit'`, `color`, and `keyColors` (one hex per key, comma separated, row by row) | every backlit key has `lit: true` and `glow` |
| 11. dark backlit single keys | fixed: `single-button` with `style: 'backlit'` is always `lit` | |

Text settings (`legendText`, `rowColors`, `keyColors`, `eqRows`) are cut at 80 characters by `sanitizeBuild`: sixteen
labels fit when they are four letters or shorter; for more, use `legends: 'jobs'` or two banks.

**Still not expressible** (round 7): a bank cannot mix knob sizes or leave single cells empty (use two banks); the
knob grid's legends are one word per cell (no second line, no tick numbers); sockets drawn on the front lip come
from `system` (CORE-BODY), not from `mic` or `headphones`; no fader with a lit slot or a recessed fader cut-out;
paddles have one fixed look (no wide rocker); the screen inside a platter is always centred and 40 % of the
diameter; a deck's small OLED strip between mode row and pads needs a separate `text-display`; no logo plates; no
concentric knobs; no motorized faders; no tonearm on the left.

**Pricing (core/pricing).** New cost keys: `button.style.backlit`, `button.large`, `encoder.ring`, `knob.tickRing`
(0, print only), `jog.center['screen-round']`, `jog.rim`, `jog.slipmat`, `screen.textBase` / `textPerSqIn` /
`roundAdder`, `meter.needle`, `switch.joystick` / `lever` / `slot`, `electronics.power.battery` +
`electronics.batteryCell` (times `batteryPack(powerW).cells`), `io['midi-din']`, `weight.powerSupply.battery`.
`partPrice(type)` is at least $5 for every part. `exactTotal(breakdown)` and `addedPrice(before, after)`
(core/pricing/partPrice.ts) give the move of the estimate WITHOUT the $10 rounding: the "+$0 est." on a single knob
comes from `addCost` in core/place.ts subtracting rounded totals; it should use `addedPrice`.

**Play mode (app/src/play/store.ts).** `playHints(build)` returns `{ controls, text, playable, message }`: only the
controls the build has ("Start/stop, 33 and 45, Platter" on a turntable; "Pads" on a pad unit; a plain sentence when
nothing sounds). On a turntable the 33 / 45 / 78 keys change the record speed (platter and pitch follow, the lit key
moves) and the tonearm does nothing. Pads and buttons of a `button-grid` and loose `custom` pads and buttons fire
one of eight one-shot sounds and light while held.

## How to land a real unit with zero errors

A build is `{ schema: 1, id, name, base, chassis, look, system, modules, engravings, inspiredBy? }`. Start from
`emptyBuild(base)` (core/defaults.ts), set the chassis size, push `PlacedModule`s
(`{ id: uid('m'), type, x, y, rot: 0 | 90 | 180 | 270, deck?, channel?, mirrored?, params }`, only the params you
change), then check with `validate(resolveBuild(build))`.

**Bases** (`BaseKind`): `controller`, `player`, `mixer`, `turntable`, `addon`.
Suggested mapping from library categories: controller and all-in-one -> `controller` (all-in-one: `system.mode`
`standalone` or `hybrid`, which then needs a screen, a browse knob or touch screen, a media slot and a sound card);
media-player -> `player`; mixer -> `mixer`; turntable -> `turntable`; pad-controller, fx-unit, modular, other ->
`addon` (use `controller` only when the unit has play buttons per deck).

**What each base must have (these are the only errors left; everything else is a suggestion or a warning with a fix):**

| base | errors if missing | notes |
|---|---|---|
| any | parts inside the faceplate (`fit.out-of-bounds`), no two part footprints overlapping (`fit.overlap`), no unknown type | footprints are the module's `w` x `d` box from `resolveModule`, not the controls. Use `autoArrange(build)` (it also fits the body) or place by hand and call `fitChassis(build, false)` to grow the body. `findFreeSpot` finds a hole near a point |
| controller | every deck that has parts needs a play button (`transport`, or a `single-button` with `role: 'play'` and `deck`) | no deck at all, no cue, no blend (crossfader or 2 channel faders) are warnings with a fix; no tempo fader, no jog, no pads, fewer strips than decks, no master knob are suggestions |
| player | play AND cue, plus the standalone needs below | no tempo and no jog are warnings |
| mixer | at least 1 channel strip | 1 channel, no crossfader, rotary volume, no trim, no cue buttons, no EQ are suggestions; no master knob and no headphone knob are warnings with a fix. Deck parts on a mixer (pads on a battle mixer) need no play button |
| turntable | a `platter`, a `tonearm`, start and stop (the platter's `buttons`, or `transport`), `system.audio` not `none` with a `masterOut` | no speed buttons and no pitch fader (`tempo`) is a warning. Deck, mixer and standalone rules do not run. Use `deck: 1` |
| addon | at least one control, and `system.usbPorts >= 1` or `system.midiPorts >= 1` or `system.audio` not `none` | never asked for decks, channels, master or headphones |
| standalone or hybrid (controller, player, mixer) | a screen (`deck-display` or `main-display`), a `browse` knob or a touch screen, `mediaSlots >= 1`, `audio` not `none` | |
| any | `audio` not `none` needs `masterOut` with at least one entry; motorized jog or direct-drive platter cannot use `power: 'usb-bus'` (belt-drive platter can); more than 15 W on `usb-bus` | |

**Limits:** decks 1 to 6 (`MAX_DECKS`), channels 1 to 8 (`MAX_CHANNELS`, raised from 6), at most 80 parts
(`MAX_MODULES`; one bank counts as one part), body width 60 to 1600 mm, depth 60 to 700, height 10 to 220
(`SIZE_LIMITS`, widened so pocket units and tall mixers fit; four library entries are smaller still: two replacement
crossfader modules, a cartridge and a 14 mm deep tape unit. They are spare parts, not units with a faceplate). A body over 900 x 500 mm or over 12 kg is only
a suggestion now.

**System (`SystemSpec`)**: `mode` controller / standalone / hybrid; `audio` none / 2-out / 4-out / 4-in-4-out;
`power` usb-bus / dc-adapter / internal-psu; `masterOut` array of xlr, rca, trs; `boothOut`; `headphones` array of
'6.35', '3.5'; `micInputs`; `lineInputs`; `phonoInputs` (line or phono inputs need `audio: '4-in-4-out'`);
`mediaSlots`; `link`; `usbPorts`; `midiPorts?` (new, optional, 5-pin MIDI); `software`.
A turntable's `masterOut` is drawn as PHONO / LINE with a ground post (`deriveConnectors(system, base)`).

**Mapping library component types to parts**

| library type | part | how |
|---|---|---|
| jog_wheel, motorized_platter | `jog` | `size` preset, or `size: 'custom'` + `diameter` 30 to 340; `motorized: true`; `center: 'lcd'` for jog_display |
| turntable_platter | `platter` | `size` 12in / 10in / 7in or custom 170 to 340, `drive` |
| tonearm | `tonearm` | `shape`, `length` |
| performance_pad | `pads` (per deck, has mode buttons) or `button-grid` (`style: 'pad'`, no deck) | `pads.grid` takes any `RxC` string up to 8x16, also ones not in the menu (for example `5x8`) |
| channel_fader + EQ knobs | `channel-strip` per channel | `eq` none / 2 / 3 / 4 / isolator, `level` fader / rotary, `filter`, `trim`, `cue`, `travel` |
| crossfader | `crossfader` | `travel` 30 / 45 / 60 or custom 20 to 75 |
| pitch_fader | `tempo` | `travel` short (45) / standard (60) / long (100) or custom 20 to 130 |
| transport_button | `transport` | or the platter's own buttons on a turntable |
| knob (loose groups) | `knob-bank` rows x cols, or `single-knob` | |
| rotary_encoder | `encoder-bank` or `single-encoder`; browse_encoder -> `browse` | |
| button (groups) | `button-grid` (`style` rubber / hard / tact / arcade) or `single-button` | |
| fader groups (MIDI mixers) | `fader-bank` | `count` 1 to 16, `travel` 30 / 45 / 60 / 100 |
| touch_strip | `single-strip`; XY pads -> `xy-pad` | |
| paddle_lever | `fx-paddles` (round 7: `count`, `size`, `display`), or `fx-unit` with `variant: 'paddles'`, or `single-switch` with `style: 'paddle'` | |
| screen | `main-display` (any number) or `deck-display` (per deck, any number) or `single-screen` | |
| vu_meter | `master-meter`, `single-meter`, or the strip's `meter` | |
| mic_section, headphone_section | `mic`; `headphones` (round 7) or `master` | both may sit on the front wall |
| switch, led_indicator, other | `single-switch`, `single-button` (`led`), or leave out | |

Not expressible today (leave out or approximate): dust covers and hinges, tonearm on the left, carry handles and
battery doors, built-in speakers, motorized faders, a touch strip that curves, jog wheels under 30 mm, knobs
with concentric (dual) caps, more than 6 decks or 8 channels, rack ears, controls on the side walls (front and
rear walls work since round 7 for the parts that declare `faces`).

**Real-size turntables:** part footprints are rectangles and may touch but not overlap. A 12 inch platter (344 mm
box), a tonearm (66 mm box) and a long pitch fader side by side need about 450 mm, so a 453 x 353 mm deck fits when
the three boxes touch (tested). `autoArrange` leaves 6 mm gaps and a 10 mm edge, which gives about 482 x 364 mm.

**Severity changes this round** (so real gear is not flagged): body over 900 x 500 mm, small pads, small scratch
jogs, small motorized platters, carbon crossfader with scratch jogs, no tempo fader or jog on a controller, fewer
strips than decks, no trim, no per-channel cue, one-channel mixer are all suggestions. Any warning that has no
one-tap fix is shown as a suggestion (finding B10), so `verdict.warnings` only counts things with a fix.
Several parts hanging off the faceplate are ONE `fit.out-of-bounds` error naming how many (finding N14).

**Round 6 (FIT), read app/src/core/catalog/SPACING.md:** every part now has `spacing: 'roomy' | 'standard' | 'compact' |
'tight'` (default `standard` = unchanged). Two settings were renamed to make room for it: `channel-strip` `spacing`
(`normal` / `compact`, the knob gap) is now `knobGap`; `fader-bank` `spacing` (the number, centre to centre) is now
`pitch`. The tables below use the new names. New chassis fields (`rearRise`, `rearRiseDepth`, `rearRiseShape`,
`trayColor`, `trayInset`, `trayHeight`, `feetHeight`), `arrangeToTarget`, `layoutFromHints` and the dense arrange
options are described in SPACING.md.

**Added at 21:02 UTC (after the first version of this file):** `channel-strip` has `spacing: 'compact'` (knobs 4 mm
apart instead of 8, the strip gets about 30 mm shorter: use it for small controllers so bodies grow less);
`autoArrange` now puts `platter` and `tonearm` in the jog row of a deck on controller, player and mixer bases, and
lays out `turntable` (platter, tonearm, pitch fader in one row on the front line) and `addon` (rows by kind) itself,
so "Tidy up" keeps those layouts; single knob 6 to 55 mm, single encoder 10 to 60, single pad 10 to 44, browse knob
from 12 mm. Still not possible: pads inside the mixer column of a battle mixer, parts closer than their 6 mm
padding, an arrange mode tighter than the 6 mm gap.

## Every part in the catalog

Generated from the live registry (`READY_MD=1 npx vitest run src/core/catalog/extra/ready.gen.test.ts`), so keys, values and
defaults are exact. Every part also has `spacing` (last row of each table).

### `jog` (Jog wheel)

scope: **deck** (set `deck`) · one per deck · default footprint 164 x 164 mm · gives: deck.jog, deck.pitchBend, deck.scratch

The platter you nudge, scratch and spin back: from a compact touch wheel to a full 12-inch motorized deck.

| param | type | default | allowed values and what they stand for |
|---|---|---|---|
| `size` | select | `6in` | `mini` Mini 60 mm (Pocket controllers: a thumb wheel for nudging and seeking.); `compact` Compact 100 mm (Travel controllers. Fine for nudging, tight for scratching.); `5in` 5 inch (127 mm) (Entry controllers.); `6in` 6 inch (152 mm) (The all-round controller size.); `7in` 7 inch (178 mm) (Battle size, like a 7-inch record.); `club` Club full size (206 mm) (The size you find in a club booth.); `8.5in` 8.5 inch (216 mm) (The largest jog on a flagship controller.); `10in` 10 inch (254 mm) (A large motorized platter.); `12in` 12 inch (305 mm) (Turntable-style platter.); `custom` Custom (Set the exact diameter.). Bigger platters give finer control and feel closer to vinyl, but take a lot of room. |
| `diameter` | range | `152` | 30 to 340 mm, step 1. Outer diameter of the platter. Only used when `size` is `custom`. |
| `height` | range | `18` | 2 to 32 mm, step 1. How far the platter stands above the faceplate. Taller is easier to grab from the side. |
| `top` | select | `touch-metal` | `touch-metal` Touch metal (Capacitive metal plate: touch the top to scratch, the edge to nudge.); `vinyl` Vinyl (Grooved record-style top with real slip feel.); `textured` Textured plastic (Grippy moulded top, nudge and search only.); `acrylic` Acrylic (Clear smooth disc that lets the lights shine through.). What your hand rests on. Only used when `motorized` is `false`. |
| `rim` | select | `auto` | `auto` Match the side grip (The edge of the top looks like the side wall.); `plain` Plain (A smooth silver band.); `dimpled` Dimpled (Finger dots around the top edge.); `ribbed` Ribbed (Fine ribs all the way round, like a record deck.); `strobe` Strobe dots (Rows of dots like the rim of a turntable platter.). The band around the edge of the platter top. It is the part of the platter people recognise first. |
| `side` | select | `dimpled` | `dimpled` Dimpled (Rows of finger dots around the edge.); `ribbed` Ribbed (Vertical ribs all the way round.); `smooth` Smooth (Plain polished edge.); `knurled` Knurled (Fine diamond-cut metal grip.); `finger-grooves` Finger grooves (Wide scoops for your fingertips.). The pattern on the side wall of the wheel, where you push and pull to bend the pitch. |
| `motorized` | toggle | `false` | true / false. A motor spins the platter like a turntable, so you can scratch it like a record. It always has a vinyl top, and it needs a platter of 7 inches or more to feel right. |
| `tensionAdjust` | toggle | `false` | true / false. A small knob beside the wheel that makes it spin lighter or heavier. |
| `ring` | select | `led-ring` | `none` None; `led-ring` LED ring (A lit ring around the platter that shows playback position.); `halo` Halo (A soft glow under the edge of the platter.) |
| `ringColor` | color | `''` | css hex, or empty to follow the build colours. Leave empty to follow the build colours. Only used when `ring` is `led-ring` or `halo`. |
| `center` | select | `none` | `none` Plain; `lcd` Display (A round screen in the middle: artwork, waveform, needle position. Needs 5 inches or more.); `led-marker` LED marker (A rotating light that shows where the needle is.); `logo` Logo plate (A badge in the middle.); `screen-round` Round colour screen (A bigger round screen that shows the spinning marker, time and tempo. Needs 100 mm or more. Works on a motorized platter too.) |
| `color` | color | `''` | css hex, or empty to follow the build colours. Leave empty to follow the build colours. |
| `platterColor` | color | `''` | css hex, or empty to follow the build colours. The colour of the top you touch (the record on a motorized platter). Leave empty for the usual look. |
| `slipmat` | select | `none` | `none` None; `black` Black; `grey` Grey; `white` White; `red` Red; `blue` Blue; `custom` Your colour. A felt mat that shows as a ring between the record and the rim. Seen on motorized platters. |
| `slipmatColor` | color | `''` | css hex, or empty to follow the build colours. Leave empty to follow the build colours. Only used when `slipmat` is `custom`. |
| `engraving` | text | `''` | free text. Text engraved around the platter. |
| `vinylButton` | toggle | `false` | true / false. Switches the top between scratch and nudge-only. |
| `slipButton` | toggle | `false` | true / false. The track keeps running underneath while you scratch or loop. |
| `spacing` | select | `standard` | `roomy` Roomy (Extra air between the controls. Easy on big hands.); `standard` Standard (Comfortable spacing with room for every label.); `compact` Compact (The spacing most real gear uses. Labels keep their place.); `tight` Tight (As dense as pocket-size gear. Labels move onto the caps or are left off.). How much air the controls keep between them. The controls themselves stay the same size. A very large part is drawn at a denser spacing when it would otherwise be bigger than the largest body (1600 by 700 mm). |

### `transport` (Play & Cue)

scope: **deck** (set `deck`) · one per deck · default footprint 50 x 113 mm · gives: deck.play, deck.cue, deck.sync

The two buttons every deck needs: play/pause and cue, with optional sync and shift.

| param | type | default | allowed values and what they stand for |
|---|---|---|---|
| `style` | select | `club-round` | `club-round` Club round (Two big hard-click round buttons, the booth standard.); `controller-rect` Controller rubber (Wide soft rubber rectangles with a lit edge.); `arcade` Arcade (Big concave arcade buttons: fast and very durable.); `compact` Compact (Small rubber squares for travel builds.); `square-stack` Square stack (SYNC and CUE keys above one big square START/STOP, the way motorized decks do it.); `single-start` One big START/STOP (A single big square key, like the start button of a turntable. No cue button.) |
| `arrangement` | select | `vertical` | `vertical` Stacked (Cue above play, the club player way.); `horizontal` Side by side (Cue and play in a row along the front edge.) Only used when `style` is `club-round` or `controller-rect` or `arcade` or `compact`. |
| `scale` | range | `100` | 45 to 130 %, step 5. Scales the play and cue buttons. 100% is the real-gear size for the chosen style. Pocket units go down to about 10 mm keys. |
| `keyGap` | range | `6` | 3 to 30 mm, step 0.5. Only used when `style` is `square-stack`. |
| `bigKeyGap` | range | `6` | 3 to 30 mm, step 0.5. Only used when `style` is `square-stack`. |
| `sync` | toggle | `true` | true / false. Matches tempo and beat to the other deck with one press. Only used when `style` is `club-round` or `controller-rect` or `arcade` or `compact` or `square-stack`. |
| `shift` | toggle | `false` | true / false. Hold it to reach the second function of other controls. Only used when `style` is `club-round` or `controller-rect` or `arcade` or `compact` or `square-stack`. |
| `playColor` | color | `#2bff6a` | css hex, or empty to follow the build colours. Leave empty to follow the build colours. |
| `cueColor` | color | `#ff9a1f` | css hex, or empty to follow the build colours. Leave empty to follow the build colours. |
| `spacing` | select | `standard` | `roomy` Roomy (Extra air between the controls. Easy on big hands.); `standard` Standard (Comfortable spacing with room for every label.); `compact` Compact (The spacing most real gear uses. Labels keep their place.); `tight` Tight (As dense as pocket-size gear. Labels move onto the caps or are left off.). How much air the controls keep between them. The controls themselves stay the same size. A very large part is drawn at a denser spacing when it would otherwise be bigger than the largest body (1600 by 700 mm). |

### `tempo` (Tempo fader)

scope: **deck** (set `deck`) · one per deck · default footprint 36 x 123 mm · gives: deck.tempo, deck.keylock

The pitch slider you ride to beatmatch by ear: longer travel means finer tempo steps.

| param | type | default | allowed values and what they stand for |
|---|---|---|---|
| `travel` | select | `standard` | `short` Short 45 mm (Saves space. Fine with sync, fiddly for manual beatmatching.); `standard` Standard 60 mm (The usual controller length.); `long` Long 100 mm (Club player length: 0.02% steps are easy to hit.); `custom` Custom (Set the exact travel.). How far the cap slides. Long faders make small tempo changes much easier. |
| `travelMm` | range | `60` | 20 to 130 mm, step 1. Only used when `travel` is `custom`. |
| `tech` | select | `conductive-plastic` | `carbon` Carbon (Budget track. Wears faster.); `conductive-plastic` Conductive plastic (Smooth pro fader with a long life.); `magnetic` Magnetic (Contactless: nothing to wear out, the most precise.) |
| `detent` | toggle | `false` | true / false. A click at 0%. Easy to find zero, but many DJs prefer none so small nudges around zero stay smooth. |
| `orientation` | select | `vertical` | `vertical` Vertical (Pull toward you to speed up, like every club deck.); `horizontal` Horizontal (Lies along the top edge. Saves depth on small builds.) |
| `rangeButton` | toggle | `true` | true / false. Switches the fader between ±6, ±10, ±16% and wide. |
| `keylock` | toggle | `true` | true / false. Master tempo: change speed without changing the musical key. |
| `pitchBend` | toggle | `false` | true / false. Hold to briefly slow down or speed up, like touching the side of a record. |
| `reset` | toggle | `false` | true / false. Snaps playback to the original tempo wherever the fader is. |
| `capColor` | color | `''` | css hex, or empty to follow the build colours. Leave empty to follow the build colours. |
| `spacing` | select | `standard` | `roomy` Roomy (Extra air between the controls. Easy on big hands.); `standard` Standard (Comfortable spacing with room for every label.); `compact` Compact (The spacing most real gear uses. Labels keep their place.); `tight` Tight (As dense as pocket-size gear. Labels move onto the caps or are left off.). How much air the controls keep between them. The controls themselves stay the same size. A very large part is drawn at a denser spacing when it would otherwise be bigger than the largest body (1600 by 700 mm). |

### `pads` (Performance pads)

scope: **deck** (set `deck`) · any number · default footprint 128 x 82 mm · gives: deck.pads, deck.hotcues, deck.sampler

A grid of pads for hot cues, loop rolls, samples and stems, with mode buttons to switch what they do.

| param | type | default | allowed values and what they stand for |
|---|---|---|---|
| `grid` | select | `2x4` | `2x4` 2 × 4 (Eight pads in two rows: the controller standard.); `1x8` 1 × 8 (One long row of eight under the jog.); `4x4` 4 × 4 (Sixteen pads for finger drumming.); `2x2` 2 × 2 (Four pads, battle mixer style.); `1x4` 1 × 4 (A single row of four.); `2x8` 2 × 8 (Sixteen pads in two long rows.); `4x8` 4 × 8 (Thirty-two pads: a small clip grid.); `8x8` 8 × 8 (Sixty-four pads: a full clip launcher grid.); `1x5` 1 × 5 (Five pads in a row.); `1x6` 1 × 6 (Six pads in a row.); `2x3` 2 × 3 (Six pads in two rows.); `2x5` 2 × 5 (Ten pads in two rows.); `3x3` 3 × 3 (Nine pads.); `1x2` 1 × 2 (Two pads.); `custom` Custom (Set the rows and columns yourself, up to 8 by 16 for a clip grid.) |
| `rows` | range | `2` | 1 to 8, step 1. Rows of pads, front to back. Up to 8. Only used when `grid` is `custom`. |
| `cols` | range | `4` | 1 to 16, step 1. Pads side by side. Up to 16. Only used when `grid` is `custom`. |
| `padShape` | select | `square` | `square` Square (The usual performance pad.); `wide` Wide (One and a half times as wide as tall, like the keys of a clip launcher.); `wide-4-3` Slightly wide (A third wider than tall, as on some flagship controllers.) |
| `padSize` | select | `medium` | `mini` Mini 15 mm (Pocket units: fingertip size.); `small` Small 22 mm (Compact builds.); `medium` Medium 26 mm (The usual controller pad.); `large` Large 30 mm (Finger-drumming size.); `custom` Custom (Set the exact pad size.) |
| `padMm` | range | `26` | 10 to 40 mm, step 1. Only used when `padSize` is `custom`. |
| `gap` | range | `4` | 2 to 10 mm, step 0.5. Tighter pads are faster to roll across, wider gaps mean fewer mis-hits. |
| `rowGap` | range | `0` | 0 to 24 mm, step 0.5. Leave at 0 to use the same gap as between pads. Set it when the rows sit further apart than the columns. |
| `material` | select | `rubber` | `rubber` Rubber (Opaque rubber with a lit edge. Soft and quiet.); `translucent` Translucent (The whole pad glows.); `hard` Hard click (Clicky hard caps: the fastest for cue juggling.) |
| `velocity` | toggle | `false` | true / false. Pads play louder the harder you hit. Useful for samples and finger drumming. |
| `led` | select | `rgb` | `rgb` Full colour (Each pad shows the colour of its cue or mode.); `rainbow` Rainbow (Every pad lit in its own colour, the way a flagship controller looks when it is switched on.); `single` Single colour; `none` No lights |
| `padColor` | color | `''` | css hex, or empty to follow the build colours. Leave empty to follow the build colours. |
| `modes` | select | `4` | `none` None (Pads keep one job, or you switch modes in software.); `4` 4 modes (Hot cue, roll, sampler and stems above the grid.); `8` 8 modes (Adds loop, slicer, beat jump and pad FX.). Small buttons above the grid that change what the pads do. |
| `modeRow` | select | `auto` | `auto` As above (Use the mode buttons chosen above.); `2` 2 keys; `3` 3 keys; `4` 4 keys; `5` 5 keys; `6` 6 keys; `7` 7 keys; `8` 8 keys. One row of small keys above the pads, as wide as the grid. It replaces the mode buttons above. |
| `modeRowHeight` | range | `8` | 6 to 14 mm, step 0.5. Only used when `modeRow` is `2` or `3` or `4` or `5` or `6` or `7` or `8`. |
| `modeRowGap` | range | `5` | 3 to 40 mm, step 0.5. The clear space between the mode keys and the first row of pads. Only used when `modeRow` is `2` or `3` or `4` or `5` or `6` or `7` or `8`. |
| `displayStrip` | toggle | `false` | true / false. A thin black display between the mode keys and the pads that names what each pad column does. Only used when `modeRow` is `2` or `3` or `4` or `5` or `6` or `7` or `8`. |
| `modeStyle` | select | `rubber` | `rubber` Rubber (Soft keys with a small light.); `backlit` Backlit (Hard keys that glow evenly, white unless you pick a colour.) |
| `modeColor` | color | `''` | css hex, or empty to follow the build colours. Leave empty to follow the build colours. |
| `spacing` | select | `standard` | `roomy` Roomy (Extra air between the controls. Easy on big hands.); `standard` Standard (Comfortable spacing with room for every label.); `compact` Compact (The spacing most real gear uses. Labels keep their place.); `tight` Tight (As dense as pocket-size gear. Labels move onto the caps or are left off.). How much air the controls keep between them. The controls themselves stay the same size. A very large part is drawn at a denser spacing when it would otherwise be bigger than the largest body (1600 by 700 mm). |

### `hotcues` (Hot cue buttons)

scope: **deck** (set `deck`) · any number · default footprint 246 x 23 mm · gives: deck.hotcues

A row of lettered buttons that jump straight to your saved cue points, the way club players do it.

| param | type | default | allowed values and what they stand for |
|---|---|---|---|
| `count` | select | `8` | `4` 4 (A–D) (Enough for intro, drop, break and outro.); `8` 8 (A–H) (The current club standard.) |
| `rows` | select | `row` | `row` One row (A single line above the jog.); `two-rows` Two rows (Half the width: A–D over E–H.) |
| `size` | select | `standard` | `mini` Mini 12 × 8 mm (Pocket gear.); `small` Small 18 × 9 mm; `standard` Standard 22 × 11 mm; `large` Large 26 × 12 mm |
| `feel` | select | `rubber` | `rubber` Rubber (Soft and quiet.); `hard` Hard click (A firm click you can feel in a loud booth.) |
| `colours` | select | `multi` | `multi` Multi-colour (Every cue gets its own colour, matching your library.); `single` One colour |
| `color` | color | `''` | css hex, or empty to follow the build colours. Leave empty to follow the build colours. Only used when `colours` is `single`. |
| `deleteButton` | toggle | `true` | true / false. Hold it and tap a cue to clear it. |
| `callButton` | toggle | `false` | true / false. Steps through cue points saved in the track. |
| `spacing` | select | `standard` | `roomy` Roomy (Extra air between the controls. Easy on big hands.); `standard` Standard (Comfortable spacing with room for every label.); `compact` Compact (The spacing most real gear uses. Labels keep their place.); `tight` Tight (As dense as pocket-size gear. Labels move onto the caps or are left off.). How much air the controls keep between them. The controls themselves stay the same size. A very large part is drawn at a denser spacing when it would otherwise be bigger than the largest body (1600 by 700 mm). |

### `loop` (Loop controls)

scope: **deck** (set `deck`) · one per deck · default footprint 86 x 38 mm · gives: deck.loop

Set loops by hand with in/out buttons, dial them in with an auto-loop encoder, or have both.

| param | type | default | allowed values and what they stand for |
|---|---|---|---|
| `variant` | select | `buttons` | `buttons` In / Out buttons (Mark the start and end yourself, then exit or re-enter. Club player style.); `encoder` Auto-loop encoder (Push for an instant beat loop, turn to halve or double it.); `both` Both (Manual buttons plus the encoder.) |
| `halfDouble` | toggle | `true` | true / false. Cut the loop in half or double it for build-ups. |
| `beatJump` | toggle | `false` | true / false. Skip back or forward by a set number of beats without losing the grid. |
| `color` | color | `#ff9a1f` | css hex, or empty to follow the build colours. Leave empty to follow the build colours. |
| `spacing` | select | `standard` | `roomy` Roomy (Extra air between the controls. Easy on big hands.); `standard` Standard (Comfortable spacing with room for every label.); `compact` Compact (The spacing most real gear uses. Labels keep their place.); `tight` Tight (As dense as pocket-size gear. Labels move onto the caps or are left off.). How much air the controls keep between them. The controls themselves stay the same size. A very large part is drawn at a denser spacing when it would otherwise be bigger than the largest body (1600 by 700 mm). |

### `stems` (Stem controls)

scope: **deck** (set `deck`) · any number · default footprint 112 x 23 mm · gives: deck.stems

Mute or blend the drums, bass, melody and vocal of a playing track for live mashups.

| param | type | default | allowed values and what they stand for |
|---|---|---|---|
| `variant` | select | `buttons` | `buttons` 4 mute buttons (One tap drops a part in or out.); `pads` 4 pads (Bigger targets for fast hits.); `knobs` 4 volume knobs (Blend each part instead of just muting it.); `buttons-fx` Buttons + stem FX (Mute buttons plus a button that adds an echo-out to the part you drop.) |
| `arrangement` | select | `row` | `row` Row; `column` Column; `2x2` 2 × 2 |
| `colours` | select | `multi` | `multi` One colour per stem (Drums blue, bass pink, melody orange, vocal green.); `accent` Build colour |
| `spacing` | select | `standard` | `roomy` Roomy (Extra air between the controls. Easy on big hands.); `standard` Standard (Comfortable spacing with room for every label.); `compact` Compact (The spacing most real gear uses. Labels keep their place.); `tight` Tight (As dense as pocket-size gear. Labels move onto the caps or are left off.). How much air the controls keep between them. The controls themselves stay the same size. A very large part is drawn at a denser spacing when it would otherwise be bigger than the largest body (1600 by 700 mm). |

### `deck-display` (Deck screen)

scope: **deck** (set `deck`) · any number · default footprint 179 x 112 mm · gives: deck.display

A screen for this deck: waveform, BPM, key and time, so you can keep your eyes off the laptop.

| param | type | default | allowed values and what they stand for |
|---|---|---|---|
| `size` | select | `7in` | `2in` 2 inch status (BPM, time and key at a glance.); `4.3in` 4.3 inch (A full waveform on a compact deck.); `5in` 5 inch; `7in` 7 inch (The standalone controller standard.); `9in` 9 inch (Club player size: browse and play on one screen.); `10.1in` 10.1 inch (Tablet-sized centrepiece.). Measured corner to corner, like a phone. |
| `aspect` | select | `16:9` | `16:9` Wide 16:9; `16:10` Taller 16:10 (A little more height for track lists.) |
| `touch` | toggle | `false` | true / false. Tap and swipe on the screen to browse, search and jump around the waveform. |
| `tilt` | range | `0` | 0 to 25 °, step 1. Angles the screen up so it is easier to read when the gear sits low. |
| `content` | select | `waveform` | `waveform` Waveform (Scrolling coloured waveform with beat grid.); `deck-info` Deck info (Big BPM, time, key and artwork.); `library` Library (Track list for browsing.) |
| `spacing` | select | `standard` | `roomy` Roomy (Extra air between the controls. Easy on big hands.); `standard` Standard (Comfortable spacing with room for every label.); `compact` Compact (The spacing most real gear uses. Labels keep their place.); `tight` Tight (As dense as pocket-size gear. Labels move onto the caps or are left off.). How much air the controls keep between them. The controls themselves stay the same size. A very large part is drawn at a denser spacing when it would otherwise be bigger than the largest body (1600 by 700 mm). |

### `search` (Track navigation)

scope: **deck** (set `deck`) · one per deck · default footprint 132 x 44 mm · gives: deck.needleSearch, deck.search

Get around inside a track: slide a finger along the needle-search strip or use the search and skip buttons.

| param | type | default | allowed values and what they stand for |
|---|---|---|---|
| `strip` | select | `medium` | `none` None; `short` Short 80 mm; `medium` Medium 120 mm (About as wide as a small jog.); `long` Long 160 mm (Finer jumps, like the strip under a club player screen.); `custom` Custom (Set the exact length.). A touch strip that maps the whole track: touch a spot and playback jumps there. |
| `stripMm` | range | `120` | 60 to 220 mm, step 5. Only used when `strip` is `custom`. |
| `trackButtons` | toggle | `true` | true / false. Previous / next track, and back to the start of the current one. |
| `searchButtons` | toggle | `false` | true / false. Hold to fast-rewind or fast-forward through the track. |
| `load` | toggle | `false` | true / false. Loads the highlighted track onto this deck. |
| `spacing` | select | `standard` | `roomy` Roomy (Extra air between the controls. Easy on big hands.); `standard` Standard (Comfortable spacing with room for every label.); `compact` Compact (The spacing most real gear uses. Labels keep their place.); `tight` Tight (As dense as pocket-size gear. Labels move onto the caps or are left off.). How much air the controls keep between them. The controls themselves stay the same size. A very large part is drawn at a denser spacing when it would otherwise be bigger than the largest body (1600 by 700 mm). |

### `deck-select` (Deck switch)

scope: **deck** (set `deck`) · one per deck · default footprint 64 x 23 mm · gives: deck.deckSelect

Flip this side between two software decks (1/3 or 2/4) so two platters can run a four-deck set.

| param | type | default | allowed values and what they stand for |
|---|---|---|---|
| `style` | select | `pair` | `pair` Two buttons (One button per deck: you always see which one is live.); `single` One toggle (A single button that flips between the two decks.) |
| `arrangement` | select | `row` | `row` Side by side; `column` Stacked |
| `layer` | toggle | `false` | true / false. Shows the other deck on the pads and screen without switching the platter. |
| `color` | color | `''` | css hex, or empty to follow the build colours. Leave empty to follow the build colours. |
| `spacing` | select | `standard` | `roomy` Roomy (Extra air between the controls. Easy on big hands.); `standard` Standard (Comfortable spacing with room for every label.); `compact` Compact (The spacing most real gear uses. Labels keep their place.); `tight` Tight (As dense as pocket-size gear. Labels move onto the caps or are left off.). How much air the controls keep between them. The controls themselves stay the same size. A very large part is drawn at a denser spacing when it would otherwise be bigger than the largest body (1600 by 700 mm). |

### `channel-strip` (Channel strip)

scope: **channel** (set `channel`) · one per channel · default footprint 44 x 268 mm · gives: mix.channelFader, mix.trim, mix.eq, mix.filter, mix.cue, mix.meter

One mixer channel from top to bottom: trim, EQ, filter, headphone cue and the volume fader.

| param | type | default | allowed values and what they stand for |
|---|---|---|---|
| `width` | select | `44` | `28` Pocket (28 mm) (Pocket mixers and small controllers. Pair it with pocket knobs); `38` Narrow (38 mm) (Fits four channels in a compact controller); `44` Standard (44 mm) (Club mixer spacing); `50` Wide (50 mm) (Extra finger room between channels); `custom` Custom. How far apart neighbouring channels sit. |
| `knobGap` | select | `normal` | `normal` Normal (Club mixer spacing: room for fingers between the knobs); `compact` Compact (Knobs closer together, for small controllers. The strip gets about 30 mm shorter). How much room is left between the controls of the strip, front to back. |
| `widthMm` | range | `44` | 18 to 70 mm, step 1. Only used when `width` is `custom`. |
| `knobSize` | select | `standard` | `standard` Standard (15 mm EQ knobs, the club mixer size); `pocket` Pocket (12 mm knobs and a small cue key, for small controllers and pocket mixers); `large` Large (Bigger knobs all round, for rotary mixers). How big the knobs of the strip are. |
| `eq` | select | `3` | `none` No EQ (Level only: tone is shaped somewhere else, as on some rotary and scratch mixers); `2` 2-band (High and low only); `3` 3-band (High, mid, low: the standard); `4` 4-band (Two mids for surgical mixing); `isolator` 3-band isolator (Bigger knobs that cut each band to silence). How many tone knobs each channel gets. |
| `trim` | toggle | `true` | true / false. Matches the loudness of quiet and loud tracks before the fader. |
| `filter` | toggle | `true` | true / false. One big knob: left cuts the highs, right cuts the lows. |
| `secondKnob` | select | `none` | `none` None; `colour` Colour effect (A second big knob under the filter for a one-knob effect such as echo or noise); `fx` Effect amount (A big knob that sets how much of the effect this channel gets). Some mixers give every channel two big knobs: one filter and one effect. |
| `sends` | select | `0` | `0` None; `1` One (How much of this channel goes to the effects); `2` Two (Two effect sends, as on rotary and studio-style mixers). Small knobs that send part of the channel to an effect. |
| `filterRing` | toggle | `false` | true / false. A ring of light around the filter knob that shows when it is off centre. Only used when `filter` is `true`. |
| `cue` | toggle | `true` | true / false. Sends this channel to your headphones. |
| `cueStyle` | select | `single` | `single` One (One cue button per channel); `ab` A and B (Two cue buttons, for mixers with two headphone mixes (two DJs)) Only used when `cue` is `true`. |
| `level` | select | `fader` | `fader` Line fader (Slide up and down, the standard); `rotary` Rotary knob (A big volume knob for long, smooth blends); `none` None (knobs only) (No volume control here: the faders sit on another panel, in a fader bank with the channel volumes job) |
| `travel` | select | `60` | `30` 30 mm (Very short, pocket units); `45` 45 mm (Short, quick cuts); `60` 60 mm (Club standard); `100` 100 mm (Long throw, studio style); `custom` Custom. How far the volume fader travels. Only used when `level` is `fader`. |
| `travelMm` | range | `60` | 20 to 100 mm, step 1. Only used when `travel` is `custom`. |
| `meter` | select | `10` | `none` None; `5` 5 LEDs; `10` 10 LEDs; `15` 15 LEDs (Fine resolution for precise gain staging). A column of LEDs that shows how loud this channel is. |
| `inputSelect` | toggle | `false` | true / false. Switches the channel between sources, for example deck or turntable. |
| `xfAssign` | toggle | `false` | true / false. Puts the channel on side A or B of the crossfader, or bypasses it. |
| `fxAssign` | toggle | `false` | true / false. Sends this channel to the effects section. |
| `faderCap` | select | `line` | `line` Standard; `fat` Fat (Wide cap, easy to grab); `slim` Slim (Narrow cap for fingertip moves) |
| `faderTech` | select | `conductive-plastic` | `carbon` Carbon track (Budget fader, wears with heavy use); `conductive-plastic` Conductive plastic (Smooth pro-grade fader with a long life); `magnetic` Magnetic (contactless) (Scratch-grade: nothing touches, so nothing wears out). What is inside the fader. It changes the feel, the lifespan and the price. |
| `knobCap` | select | `soft-touch` | `soft-touch` Soft touch (Rubberised grip, the club standard); `chroma` Chrome ring (Soft cap with a shiny metal collar); `aluminum` Solid aluminium (Cool, heavy, hi-fi feel); `fat` Fat (Chunky cap that is easy to grab); `slim` Slim (Narrow cap, more finger room); `pointer` Pointer (Classic chicken-head style, position readable at a glance). The shape and material of the knob caps. |
| `knobColor` | color | `''` | css hex, or empty to follow the build colours. Leave empty to follow the build colours. |
| `tickRing` | toggle | `false` | true / false. A ring of small printed marks around each knob. |
| `pointer` | color | `''` | css hex, or empty to follow the build colours. The line on each cap that shows where the knob points. Leave empty for white. |
| `faderCapColor` | color | `''` | css hex, or empty to follow the build colours. Leave empty to follow the build colours. |
| `spacing` | select | `standard` | `roomy` Roomy (Extra air between the controls. Easy on big hands.); `standard` Standard (Comfortable spacing with room for every label.); `compact` Compact (The spacing most real gear uses. Labels keep their place.); `tight` Tight (As dense as pocket-size gear. Labels move onto the caps or are left off.). How much air the controls keep between them. The controls themselves stay the same size. A very large part is drawn at a denser spacing when it would otherwise be bigger than the largest body (1600 by 700 mm). |

### `crossfader` (Crossfader)

scope: **global** · one per build · default footprint 111 x 52 mm · gives: mix.crossfader

The horizontal fader that cuts and blends between the left and right decks.

| param | type | default | allowed values and what they stand for |
|---|---|---|---|
| `travel` | select | `45` | `30` 30 mm (Short: compact and pocket units); `45` 45 mm (The standard for cutting and blending); `60` 60 mm (Long, for slow blends); `custom` Custom. How far the crossfader travels from side to side. |
| `travelMm` | range | `45` | 20 to 75 mm, step 1. Only used when `travel` is `custom`. |
| `tech` | select | `conductive-plastic` | `carbon` Carbon track (Budget fader, wears with heavy use); `conductive-plastic` Conductive plastic (Smooth pro-grade fader with a long life); `magnetic` Magnetic (contactless) (Scratch-grade: nothing touches, so nothing wears out). What is inside the fader. It changes the feel, the lifespan and the price. |
| `cap` | select | `cross` | `cross` Crossfader cap (Low and wide, made for fast cuts); `fat` Fat (Tall and chunky); `slim` Slim (Narrow, for fingertip crab scratches) |
| `curve` | toggle | `true` | true / false. Sets how sharply the sound cuts in: smooth for blends, sharp for scratching. |
| `reverse` | toggle | `false` | true / false. Flips left and right (hamster style). |
| `tension` | toggle | `false` | true / false. Makes the fader looser or stiffer under your fingers. |
| `cutIn` | toggle | `false` | true / false. Sets how far from the edge the sound opens. |
| `capColor` | color | `''` | css hex, or empty to follow the build colours. Leave empty to follow the build colours. |
| `spacing` | select | `standard` | `roomy` Roomy (Extra air between the controls. Easy on big hands.); `standard` Standard (Comfortable spacing with room for every label.); `compact` Compact (The spacing most real gear uses. Labels keep their place.); `tight` Tight (As dense as pocket-size gear. Labels move onto the caps or are left off.). How much air the controls keep between them. The controls themselves stay the same size. A very large part is drawn at a denser spacing when it would otherwise be bigger than the largest body (1600 by 700 mm). |

### `master` (Master & headphones)

scope: **global** · one per build · default footprint 54 x 140 mm · gives: mix.masterLevel, mix.headphoneLevel, mix.boothLevel, mix.headphoneMix, mix.masterMeter

The output section: how loud the room, the booth monitors and your headphones are.

| param | type | default | allowed values and what they stand for |
|---|---|---|---|
| `layout` | select | `column` | `column` Column (Knobs stacked down the side, club mixer style); `row` Row (Knobs side by side along the top, controller style) |
| `booth` | toggle | `true` | true / false. A separate volume for the monitor speakers next to you. |
| `phonesMix` | toggle | `true` | true / false. Blends the cued track with the master in your headphones. |
| `masterCue` | toggle | `true` | true / false. Lets you hear the main output in your headphones. |
| `meter` | toggle | `true` | true / false. Stereo LED meter for the main output, so you can stay out of the red. |
| `meterSegments` | select | `12` | `10` 10 per side; `12` 12 per side; `15` 15 per side Only used when `meter` is `true`. |
| `knobSize` | select | `standard` | `standard` Standard (15 mm, 18 mm master); `pocket` Pocket (10 mm, 12 mm master) (Small knobs for pocket mixers and small controllers) |
| `knobCap` | select | `soft-touch` | `soft-touch` Soft touch (Rubberised grip, the club standard); `chroma` Chrome ring (Soft cap with a shiny metal collar); `aluminum` Solid aluminium (Cool, heavy, hi-fi feel); `fat` Fat (Chunky cap that is easy to grab); `slim` Slim (Narrow cap, more finger room); `pointer` Pointer (Classic chicken-head style, position readable at a glance). The shape and material of the knob caps. |
| `knobColor` | color | `''` | css hex, or empty to follow the build colours. Leave empty to follow the build colours. |
| `spacing` | select | `standard` | `roomy` Roomy (Extra air between the controls. Easy on big hands.); `standard` Standard (Comfortable spacing with room for every label.); `compact` Compact (The spacing most real gear uses. Labels keep their place.); `tight` Tight (As dense as pocket-size gear. Labels move onto the caps or are left off.). How much air the controls keep between them. The controls themselves stay the same size. A very large part is drawn at a denser spacing when it would otherwise be bigger than the largest body (1600 by 700 mm). |

### `mic` (Microphone)

scope: **global** · any number · default footprint 34 x 102 mm · gives: mix.micLevel, mix.micEq · faces: top, front

Mic controls for MCs and announcements: level, tone and an on/off button.

| param | type | default | allowed values and what they stand for |
|---|---|---|---|
| `mics` | select | `1` | `1` One mic; `2` Two mics (A level knob for each, shared tone knobs) |
| `eq` | toggle | `true` | true / false. High and low tone knobs to keep a voice clear and free of rumble. |
| `onButton` | toggle | `true` | true / false. Turns the mic on; talkover dips the music while you speak. |
| `layout` | select | `column` | `column` Column (Stacked down the side, club mixer style); `row` Row (Side by side, controller style. Use this on the front lip) |
| `knobSize` | select | `standard` | `standard` Standard (13 mm); `pocket` Pocket (10 mm) (Small knobs for pocket gear and a low front lip) |
| `knobCap` | select | `soft-touch` | `soft-touch` Soft touch (Rubberised grip, the club standard); `chroma` Chrome ring (Soft cap with a shiny metal collar); `aluminum` Solid aluminium (Cool, heavy, hi-fi feel); `fat` Fat (Chunky cap that is easy to grab); `slim` Slim (Narrow cap, more finger room); `pointer` Pointer (Classic chicken-head style, position readable at a glance). The shape and material of the knob caps. |
| `knobColor` | color | `''` | css hex, or empty to follow the build colours. Leave empty to follow the build colours. |
| `spacing` | select | `standard` | `roomy` Roomy (Extra air between the controls. Easy on big hands.); `standard` Standard (Comfortable spacing with room for every label.); `compact` Compact (The spacing most real gear uses. Labels keep their place.); `tight` Tight (As dense as pocket-size gear. Labels move onto the caps or are left off.). How much air the controls keep between them. The controls themselves stay the same size. A very large part is drawn at a denser spacing when it would otherwise be bigger than the largest body (1600 by 700 mm). |

### `master-meter` (Master level meter)

scope: **global** · any number · default footprint 30 x 78 mm · gives: mix.masterMeter

A stereo LED meter that shows how hot the main output is.

| param | type | default | allowed values and what they stand for |
|---|---|---|---|
| `segments` | select | `12` | `10` 10; `12` 12; `15` 15; `24` 24 (Studio-grade resolution). More LEDs show the level in finer steps. |
| `orientation` | select | `vertical` | `vertical` Vertical; `horizontal` Horizontal |
| `title` | toggle | `true` | true / false. Prints MASTER next to the meter. |
| `pitch` | range | `5` | 3 to 7 mm, step 0.5. Distance from one LED to the next. It sets the length of the meter. |
| `spacing` | select | `standard` | `roomy` Roomy (Extra air between the controls. Easy on big hands.); `standard` Standard (Comfortable spacing with room for every label.); `compact` Compact (The spacing most real gear uses. Labels keep their place.); `tight` Tight (As dense as pocket-size gear. Labels move onto the caps or are left off.). How much air the controls keep between them. The controls themselves stay the same size. A very large part is drawn at a denser spacing when it would otherwise be bigger than the largest body (1600 by 700 mm). |

### `fx-unit` (Effects unit)

scope: **global** · any number · default footprint 50 x 214 mm · gives: fx.unit, fx.beatFx

Echo, reverb, flanger and friends: pick an effect, lock it to the beat and throw it on a track.

| param | type | default | allowed values and what they stand for |
|---|---|---|---|
| `variant` | select | `beat-fx` | `beat-fx` Beat FX column (Club mixer style: effect selector, beat buttons and one big on/off button); `knobs` Three knobs (Controller style: three effect knobs with on buttons and a beats knob); `paddles` Paddles (Battle style: flick a spring-loaded lever for instant effects); `touch` Touch pad (An XY touch screen: slide a finger to bend the effect). How you like to play effects. |
| `screen` | toggle | `true` | true / false. A small display that shows the effect name and beat length. Only used when `variant` is `beat-fx`. |
| `paddles` | select | `1` | `1` One (Add a second unit for the other side of the mixer); `2` Two (A pair in one section with a shared depth knob) Only used when `variant` is `paddles`. |
| `padSize` | select | `small` | `small` Small (3.5 inch); `large` Large (5 inch) Only used when `variant` is `touch`. |
| `knobCap` | select | `soft-touch` | `soft-touch` Soft touch (Rubberised grip, the club standard); `chroma` Chrome ring (Soft cap with a shiny metal collar); `aluminum` Solid aluminium (Cool, heavy, hi-fi feel); `fat` Fat (Chunky cap that is easy to grab); `slim` Slim (Narrow cap, more finger room); `pointer` Pointer (Classic chicken-head style, position readable at a glance). The shape and material of the knob caps. |
| `knobColor` | color | `''` | css hex, or empty to follow the build colours. Leave empty to follow the build colours. |
| `ledColor` | color | `''` | css hex, or empty to follow the build colours. Leave empty to follow the build colours. |
| `spacing` | select | `standard` | `roomy` Roomy (Extra air between the controls. Easy on big hands.); `standard` Standard (Comfortable spacing with room for every label.); `compact` Compact (The spacing most real gear uses. Labels keep their place.); `tight` Tight (As dense as pocket-size gear. Labels move onto the caps or are left off.). How much air the controls keep between them. The controls themselves stay the same size. A very large part is drawn at a denser spacing when it would otherwise be bigger than the largest body (1600 by 700 mm). |

### `browse` (Browse & load)

scope: **global** · one per build · default footprint 86 x 58 mm · gives: browse.encoder, browse.load, browse.view

Scroll your library with one big clicky knob and load the track to a deck without touching the laptop.

| param | type | default | allowed values and what they stand for |
|---|---|---|---|
| `size` | select | `24` | `20` Compact (20 mm); `24` Standard (24 mm); `30` Large (30 mm) (Easy to find in the dark); `custom` Custom |
| `sizeMm` | range | `24` | 12 to 36 mm, step 1. Only used when `size` is `custom`. |
| `loads` | select | `2` | `0` None (Push the knob to load instead); `2` 2 decks; `4` 4 decks; `6` 6 decks. One button per deck that drops the highlighted track onto it. |
| `back` | toggle | `true` | true / false. Steps back out of a folder or playlist. |
| `view` | toggle | `true` | true / false. Switches the screen between the library and the decks. |
| `cap` | select | `knurled` | `knurled` Knurled metal (Grippy diamond pattern); `aluminum` Smooth aluminium; `soft-touch` Soft touch |
| `ledRing` | toggle | `false` | true / false. A ring of light around the browse knob. |
| `spacing` | select | `standard` | `roomy` Roomy (Extra air between the controls. Easy on big hands.); `standard` Standard (Comfortable spacing with room for every label.); `compact` Compact (The spacing most real gear uses. Labels keep their place.); `tight` Tight (As dense as pocket-size gear. Labels move onto the caps or are left off.). How much air the controls keep between them. The controls themselves stay the same size. A very large part is drawn at a denser spacing when it would otherwise be bigger than the largest body (1600 by 700 mm). |

### `main-display` (Main screen)

scope: **global** · any number · default footprint 175 x 118 mm · gives: display.main, display.touch

A central screen for your library, waveforms and mixer view, so the laptop can stay closed.

| param | type | default | allowed values and what they stand for |
|---|---|---|---|
| `size` | select | `7` | `5` 5 inch (Track info and a short waveform); `7` 7 inch (The all-in-one standard); `10.1` 10.1 inch (Tablet size: library and waveforms together); `12` 12 inch (Flagship size); `custom` Custom. Measured corner to corner, like a phone or TV. |
| `diagonal` | range | `7` | 1.5 to 13 in, step 0.1. Corner to corner. Pocket units go down to 1.5 inches. Only used when `size` is `custom`. |
| `touch` | toggle | `true` | true / false. Tap and swipe on the screen to search, load and scrub. |
| `tilt` | range | `0` | 0 to 30 °, step 1. Angles the screen up so it is easier to read standing behind the decks. |
| `content` | select | `library` | `library` Library (Track list and search); `waveform` Waveforms (Scrolling waveforms for every deck); `mixer` Mixer view (Levels, EQ and FX at a glance) |
| `bezel` | range | `6` | 1.5 to 12 mm, step 0.5. The border around the picture. 1.5 to 2 mm is a thin, modern edge. |
| `spacing` | select | `standard` | `roomy` Roomy (Extra air between the controls. Easy on big hands.); `standard` Standard (Comfortable spacing with room for every label.); `compact` Compact (The spacing most real gear uses. Labels keep their place.); `tight` Tight (As dense as pocket-size gear. Labels move onto the caps or are left off.). How much air the controls keep between them. The controls themselves stay the same size. A very large part is drawn at a denser spacing when it would otherwise be bigger than the largest body (1600 by 700 mm). |

### `single-button` (Single button)

scope: **global** · any number · default footprint 34 x 25 mm · gives: nothing by default · faces: top, front

One button you can put anywhere and give any job, from play to a sampler shot.

| param | type | default | allowed values and what they stand for |
|---|---|---|---|
| `function` | select | `custom` | `custom` Custom; `play` Play / Pause; `cue` Cue; `sync` Sync; `shift` Shift; `loop` Loop; `censor` Censor (Plays backwards while held to hide a word); `slip` Slip (The track keeps running underneath while you scratch or loop); `sampler` Sampler trigger (Fires a one-shot: horn, drop, jingle); `load` Load; `back` Back; `view` View; `tap` Tap tempo (Tap along to set the beat for effects); `fx-on` FX on / off; `mic-on` Mic on / off; `headphone-cue` Headphone cue. What this control does. Deck and channel jobs count for the deck or channel you assign it to. Pick Custom to map it yourself in your DJ software. |
| `legend` | text | `''` | free text. Leave empty to print the standard label for the chosen job. |
| `size` | select | `standard` | `mini` Mini (10 × 10 mm) (Pocket gear: a fingertip key); `small` Small (12 × 8 mm) (Low-profile helper button); `standard` Standard (22 × 13 mm); `large` Large (30 × 30 mm) (Transport size, hard to miss); `big-square` Big square (36 × 36 mm) (The START/STOP key of a motorized deck, with a lit frame); `custom` Custom |
| `w` | range | `22` | 6 to 60 mm, step 0.5. Only used when `size` is `custom`. |
| `h` | range | `13` | 6 to 60 mm, step 0.5. Only used when `size` is `custom`. |
| `shape` | select | `rect` | `rect` Rectangle; `round` Round; `pill` Pill |
| `style` | select | `rubber` | `rubber` Soft rubber (Quiet and cushioned); `hard` Hard click (Firm click you can feel, club player style); `tact` Low-profile (Small and flat); `arcade` Arcade (Big concave button built for hammering); `backlit` Backlit key (A hard key that glows evenly from behind, white or blue like club gear) |
| `led` | select | `single` | `none` None; `single` One colour; `rgb` Full colour (RGB) |
| `ledColor` | color | `''` | css hex, or empty to follow the build colours. Leave empty to follow the build colours. |
| `glow` | color | `''` | css hex, or empty to follow the build colours. The glow of a backlit key. Leave empty for white. Only used when `style` is `backlit`. |
| `spacing` | select | `standard` | `roomy` Roomy (Extra air between the controls. Easy on big hands.); `standard` Standard (Comfortable spacing with room for every label.); `compact` Compact (The spacing most real gear uses. Labels keep their place.); `tight` Tight (As dense as pocket-size gear. Labels move onto the caps or are left off.). How much air the controls keep between them. The controls themselves stay the same size. A very large part is drawn at a denser spacing when it would otherwise be bigger than the largest body (1600 by 700 mm). |

### `single-pad` (Single pad)

scope: **global** · any number · default footprint 38 x 38 mm · gives: nothing by default

One performance pad for a favourite hot cue, sample or stem.

| param | type | default | allowed values and what they stand for |
|---|---|---|---|
| `function` | select | `custom` | `custom` Custom; `hotcue` Hot cue (Jumps to a saved spot in the track); `sampler` Sampler; `stem` Stem mute (Drops the vocals, drums or bass in and out); `roll` Loop roll. What this control does. Deck and channel jobs count for the deck or channel you assign it to. Pick Custom to map it yourself in your DJ software. |
| `legend` | text | `''` | free text. Leave empty to print the standard label for the chosen job. |
| `size` | select | `26` | `22` Compact (22 mm); `26` Standard (26 mm); `30` Large (30 mm) (Drum-machine size); `custom` Custom |
| `sizeMm` | range | `26` | 10 to 44 mm, step 0.5. Only used when `size` is `custom`. |
| `material` | select | `rubber` | `rubber` Rubber (Dark pad with a lit edge); `translucent` Translucent (The whole pad glows); `hard` Hard click (Clicky cap for precise cue juggling) |
| `velocity` | toggle | `false` | true / false. Hit harder, play louder: for finger drumming. |
| `led` | select | `rgb` | `none` None; `single` One colour; `rgb` Full colour (RGB) |
| `ledColor` | color | `''` | css hex, or empty to follow the build colours. Leave empty to follow the build colours. |
| `spacing` | select | `standard` | `roomy` Roomy (Extra air between the controls. Easy on big hands.); `standard` Standard (Comfortable spacing with room for every label.); `compact` Compact (The spacing most real gear uses. Labels keep their place.); `tight` Tight (As dense as pocket-size gear. Labels move onto the caps or are left off.). How much air the controls keep between them. The controls themselves stay the same size. A very large part is drawn at a denser spacing when it would otherwise be bigger than the largest body (1600 by 700 mm). |

### `single-knob` (Single knob)

scope: **global** · any number · default footprint 27 x 27 mm · gives: nothing by default · faces: top, front

One knob for whatever you reach for most: a filter, a level or an effect.

| param | type | default | allowed values and what they stand for |
|---|---|---|---|
| `function` | select | `custom` | `custom` Custom; `filter` Filter; `trim` Trim; `eq-hi` EQ high; `eq-mid` EQ mid; `eq-low` EQ low; `master` Master level; `booth` Booth level; `phones` Headphone level; `phones-mix` Headphone cue / master mix; `mic` Mic level; `fx-depth` FX depth; `fx-param` FX parameter; `xfader-curve` Crossfader curve. What this control does. Deck and channel jobs count for the deck or channel you assign it to. Pick Custom to map it yourself in your DJ software. |
| `legend` | text | `''` | free text. Leave empty to print the standard label for the chosen job. |
| `size` | select | `15` | `11` Small (11 mm) (Pocket gear and trim knobs); `15` Standard (15 mm) (EQ knob size); `22` Large (22 mm) (Filter knob size); `30` Extra large (30 mm) (Rotary mixer volume size); `custom` Custom |
| `diameter` | range | `15` | 6 to 55 mm, step 0.5. Only used when `size` is `custom`. |
| `knobCap` | select | `soft-touch` | `soft-touch` Soft touch (Rubberised grip, the club standard); `chroma` Chrome ring (Soft cap with a shiny metal collar); `aluminum` Solid aluminium (Cool, heavy, hi-fi feel); `fat` Fat (Chunky cap that is easy to grab); `slim` Slim (Narrow cap, more finger room); `pointer` Pointer (Classic chicken-head style, position readable at a glance). The shape and material of the knob caps. |
| `detent` | toggle | `false` | true / false. A notch you can feel at 12 o'clock. EQ, filter and mix knobs always have one. |
| `ledRing` | toggle | `false` | true / false. |
| `tickRing` | toggle | `false` | true / false. A ring of small printed marks around the knob, so you can read its position. |
| `pointer` | color | `''` | css hex, or empty to follow the build colours. The line on the cap that shows where the knob points. Leave empty for white. |
| `knobColor` | color | `''` | css hex, or empty to follow the build colours. Leave empty to follow the build colours. |
| `spacing` | select | `standard` | `roomy` Roomy (Extra air between the controls. Easy on big hands.); `standard` Standard (Comfortable spacing with room for every label.); `compact` Compact (The spacing most real gear uses. Labels keep their place.); `tight` Tight (As dense as pocket-size gear. Labels move onto the caps or are left off.). How much air the controls keep between them. The controls themselves stay the same size. A very large part is drawn at a denser spacing when it would otherwise be bigger than the largest body (1600 by 700 mm). |

### `single-encoder` (Single encoder)

scope: **global** · any number · default footprint 32 x 32 mm · gives: nothing by default

An endless knob that turns forever and can be pushed: ideal for browsing, loops and menus.

| param | type | default | allowed values and what they stand for |
|---|---|---|---|
| `function` | select | `custom` | `custom` Custom; `browse` Browse; `loop` Loop size (Turn to resize, push to loop); `beatjump` Beat jump; `fx-beats` FX beats; `fx-select` FX select. What this control does. Deck and channel jobs count for the deck or channel you assign it to. Pick Custom to map it yourself in your DJ software. |
| `legend` | text | `''` | free text. Leave empty to print the standard label for the chosen job. |
| `size` | select | `20` | `14` Small (14 mm); `20` Standard (20 mm); `28` Large (28 mm); `custom` Custom |
| `diameter` | range | `20` | 10 to 60 mm, step 0.5. Only used when `size` is `custom`. |
| `push` | toggle | `true` | true / false. Press the knob down like a button. |
| `stepped` | toggle | `true` | true / false. You feel each step. Turn it off for a smooth, free spin. |
| `cap` | select | `soft-touch` | `soft-touch` Soft touch; `aluminum` Aluminium; `knurled` Knurled metal (Grippy diamond pattern) |
| `ledRing` | toggle | `false` | true / false. |
| `ring` | select | `none` | `none` None; `white` White; `blue` Blue (The blue glow of club effect knobs); `rgb` Any colour (Pick the colour below, or leave it to follow the build accent). A ring of light around the foot of the knob. |
| `ringColor` | color | `''` | css hex, or empty to follow the build colours. Leave empty to follow the build colours. Only used when `ring` is `rgb`. |
| `spacing` | select | `standard` | `roomy` Roomy (Extra air between the controls. Easy on big hands.); `standard` Standard (Comfortable spacing with room for every label.); `compact` Compact (The spacing most real gear uses. Labels keep their place.); `tight` Tight (As dense as pocket-size gear. Labels move onto the caps or are left off.). How much air the controls keep between them. The controls themselves stay the same size. A very large part is drawn at a denser spacing when it would otherwise be bigger than the largest body (1600 by 700 mm). |

### `single-fader` (Single fader)

scope: **global** · any number · default footprint 28 x 90 mm · gives: nothing by default

One fader of any length, upright or sideways, for volume, tempo or effects.

| param | type | default | allowed values and what they stand for |
|---|---|---|---|
| `function` | select | `custom` | `custom` Custom; `channel` Channel volume; `xfader` Crossfader; `tempo` Tempo (pitch); `master` Master level; `fx-depth` FX depth. What this control does. Deck and channel jobs count for the deck or channel you assign it to. Pick Custom to map it yourself in your DJ software. |
| `legend` | text | `''` | free text. Leave empty to print the standard label for the chosen job. |
| `travel` | select | `60` | `30` 30 mm (Mini); `45` 45 mm (Crossfader length); `60` 60 mm (Line fader length); `100` 100 mm (Long tempo fader for fine beatmatching); `custom` Custom. How far the cap travels. |
| `travelMm` | range | `60` | 20 to 125 mm, step 1. Only used when `travel` is `custom`. |
| `orientation` | select | `vertical` | `vertical` Up and down; `horizontal` Side to side |
| `cap` | select | `line` | `line` Line fader; `tempo` Tempo (Low cap with a centre line); `cross` Crossfader (Low and wide for fast cuts); `fat` Fat; `slim` Slim |
| `tech` | select | `conductive-plastic` | `carbon` Carbon track (Budget fader, wears with heavy use); `conductive-plastic` Conductive plastic (Smooth pro-grade fader with a long life); `magnetic` Magnetic (contactless) (Scratch-grade: nothing touches, so nothing wears out). What is inside the fader. It changes the feel, the lifespan and the price. |
| `scale` | toggle | `true` | true / false. Tick marks beside the slot. |
| `centerDetent` | toggle | `false` | true / false. A notch you can feel in the middle, handy for tempo at 0%. |
| `capColor` | color | `''` | css hex, or empty to follow the build colours. Leave empty to follow the build colours. |
| `spacing` | select | `standard` | `roomy` Roomy (Extra air between the controls. Easy on big hands.); `standard` Standard (Comfortable spacing with room for every label.); `compact` Compact (The spacing most real gear uses. Labels keep their place.); `tight` Tight (As dense as pocket-size gear. Labels move onto the caps or are left off.). How much air the controls keep between them. The controls themselves stay the same size. A very large part is drawn at a denser spacing when it would otherwise be bigger than the largest body (1600 by 700 mm). |

### `single-switch` (Single switch)

scope: **global** · any number · default footprint 20 x 26 mm · gives: nothing by default · faces: top, front

One switch that stays where you put it: a metal lever, a slider, a chunky selector or an FX paddle.

| param | type | default | allowed values and what they stand for |
|---|---|---|---|
| `function` | select | `custom` | `custom` Custom; `input` Input select; `xfader-assign` Crossfader assign; `xfader-reverse` Crossfader reverse; `fx-paddle` FX paddle; `fx-select` FX select; `tempo-range` Tempo range; `vinyl` Vinyl mode. What this control does. Deck and channel jobs count for the deck or channel you assign it to. Pick Custom to map it yourself in your DJ software. |
| `legend` | text | `''` | free text. Leave empty to print the standard label for the chosen job. |
| `style` | select | `toggle` | `toggle` Metal lever (Classic bat toggle); `slide` Slide switch (Small and flat); `rotary` Rotary selector (Chunky knob that clicks between positions); `paddle` FX paddle (Spring-loaded lever: hold it or lock it); `joystick` Thumb stick (A small joystick: push it any way to bend an effect or move through a list); `lever` Long lever (A lever in a slot with a long throw, like a pitch or brake lever) |
| `positions` | select | `3` | `2` 2; `3` 3; `4` 4; `6` 6; `12` 12. How many places the switch can rest in. |
| `scale` | range | `100` | 60 to 150 %, step 5. Scales the switch up or down from its standard size. |
| `spacing` | select | `standard` | `roomy` Roomy (Extra air between the controls. Easy on big hands.); `standard` Standard (Comfortable spacing with room for every label.); `compact` Compact (The spacing most real gear uses. Labels keep their place.); `tight` Tight (As dense as pocket-size gear. Labels move onto the caps or are left off.). How much air the controls keep between them. The controls themselves stay the same size. A very large part is drawn at a denser spacing when it would otherwise be bigger than the largest body (1600 by 700 mm). |

### `single-strip` (Touch strip)

scope: **global** · any number · default footprint 112 x 21 mm · gives: nothing by default

A touch-sensitive strip: slide a finger to skip through a track or sweep an effect.

| param | type | default | allowed values and what they stand for |
|---|---|---|---|
| `function` | select | `custom` | `custom` Custom; `needle` Needle search (Touch anywhere to jump to that point in the track); `fx` FX control; `pitch-bend` Pitch bend. What this control does. Deck and channel jobs count for the deck or channel you assign it to. Pick Custom to map it yourself in your DJ software. |
| `legend` | text | `''` | free text. Leave empty to print the standard label for the chosen job. |
| `length` | select | `100` | `60` 60 mm; `100` 100 mm; `140` 140 mm; `custom` Custom |
| `lengthMm` | range | `100` | 40 to 220 mm, step 1. Only used when `length` is `custom`. |
| `width` | range | `9` | 6 to 16 mm, step 0.5. |
| `orientation` | select | `horizontal` | `horizontal` Side to side; `vertical` Up and down |
| `leds` | toggle | `true` | true / false. A row of LEDs under the strip that follows your finger. |
| `spacing` | select | `standard` | `roomy` Roomy (Extra air between the controls. Easy on big hands.); `standard` Standard (Comfortable spacing with room for every label.); `compact` Compact (The spacing most real gear uses. Labels keep their place.); `tight` Tight (As dense as pocket-size gear. Labels move onto the caps or are left off.). How much air the controls keep between them. The controls themselves stay the same size. A very large part is drawn at a denser spacing when it would otherwise be bigger than the largest body (1600 by 700 mm). |

### `single-screen` (Single screen)

scope: **global** · any number · default footprint 113 x 78 mm · gives: nothing by default

An extra screen of any size, for waveforms, track info or effect settings.

| param | type | default | allowed values and what they stand for |
|---|---|---|---|
| `function` | select | `custom` | `custom` Info display; `main` Main screen; `waveform` Waveform; `mixer` Mixer view; `fx` FX display; `stems` Stems display. What this control does. Deck and channel jobs count for the deck or channel you assign it to. Pick Custom to map it yourself in your DJ software. |
| `legend` | text | `''` | free text. Leave empty to print the standard label for the chosen job. |
| `size` | select | `4.3` | `2` 2 inch (BPM and time); `4.3` 4.3 inch; `5` 5 inch; `7` 7 inch; `custom` Custom. Measured corner to corner. |
| `diagonal` | range | `4.3` | 1.5 to 13 in, step 0.1. Only used when `size` is `custom`. |
| `touch` | toggle | `false` | true / false. |
| `tilt` | range | `0` | 0 to 30 °, step 1. |
| `bezel` | range | `4` | 1 to 12 mm, step 0.5. How wide the frame around the glass is. 1 to 2 mm is a thin, modern edge. |
| `frame` | select | `standard` | `standard` Standard (The frame width set above); `thin` Thin bezel (A 1.5 mm edge: the picture runs almost to the rim) |
| `shape` | select | `rect` | `rect` Rectangle; `round` Round (A round screen, as in the middle of a platter) |
| `spacing` | select | `standard` | `roomy` Roomy (Extra air between the controls. Easy on big hands.); `standard` Standard (Comfortable spacing with room for every label.); `compact` Compact (The spacing most real gear uses. Labels keep their place.); `tight` Tight (As dense as pocket-size gear. Labels move onto the caps or are left off.). How much air the controls keep between them. The controls themselves stay the same size. A very large part is drawn at a denser spacing when it would otherwise be bigger than the largest body (1600 by 700 mm). |

### `single-meter` (Single meter)

scope: **global** · any number · default footprint 17 x 67 mm · gives: mix.masterMeter

A row of LEDs that shows a level, wherever you want to see it.

| param | type | default | allowed values and what they stand for |
|---|---|---|---|
| `function` | select | `master` | `master` Master level; `channel` Channel level; `custom` Custom. What this control does. Deck and channel jobs count for the deck or channel you assign it to. Pick Custom to map it yourself in your DJ software. |
| `legend` | text | `''` | free text. Leave empty to print the standard label for the chosen job. |
| `segments` | select | `10` | `5` 5; `10` 10; `12` 12; `15` 15; `24` 24 |
| `orientation` | select | `vertical` | `vertical` Vertical; `horizontal` Horizontal |
| `stereo` | toggle | `false` | true / false. Separate left and right rows. |
| `pitch` | range | `5` | 3 to 7 mm, step 0.5. Distance from one LED to the next. |
| `style` | select | `led` | `led` LED row (A row of lights); `needle` Needle (VU) (A moving needle behind a small window, the classic hi-fi and rotary mixer look) |
| `spacing` | select | `standard` | `roomy` Roomy (Extra air between the controls. Easy on big hands.); `standard` Standard (Comfortable spacing with room for every label.); `compact` Compact (The spacing most real gear uses. Labels keep their place.); `tight` Tight (As dense as pocket-size gear. Labels move onto the caps or are left off.). How much air the controls keep between them. The controls themselves stay the same size. A very large part is drawn at a denser spacing when it would otherwise be bigger than the largest body (1600 by 700 mm). |

### `platter` (Record platter)

scope: **deck** (set `deck`) · one per deck · default footprint 344 x 344 mm · gives: tt.platter, deck.jog, deck.scratch, deck.pitchBend, tt.startStop, deck.play, tt.speed

The spinning plate a record sits on, with start and stop, speed buttons and a strobe to check the speed.

| param | type | default | allowed values and what they stand for |
|---|---|---|---|
| `size` | select | `12in` | `12in` 12 inch (332 mm) (Full size: plays albums and 12 inch singles. The DJ standard.); `10in` 10 inch (280 mm) (A little smaller, for compact decks.); `7in` 7 inch (200 mm) (Portable scratch decks. Larger records hang over the edge.); `custom` Custom (Set the exact diameter.). How wide the platter is. A record can be bigger than the platter, but a full size platter is steadier. |
| `diameter` | range | `332` | 170 to 340 mm, step 1. Only used when `size` is `custom`. |
| `height` | range | `18` | 8 to 24 mm, step 1. How far the platter stands above the top plate. |
| `drive` | select | `direct` | `direct` Direct drive (The motor turns the platter itself. Fast start and strong pull: what DJs use.); `belt` Belt drive (A rubber belt turns the platter. Quieter and cheaper, slower to start. For listening.). What turns the platter. |
| `buttons` | select | `start-33-45` | `start-33-45` Start and stop, 33, 45 (The usual set.); `start-33-45-78` Start and stop, 33, 45, 78 (Adds a button for old 78 records.); `start` Start and stop only (Speed is set somewhere else.); `none` None (Add your own buttons as separate parts.). The buttons at the front left of the platter. |
| `startShape` | select | `rect` | `rect` Large rectangle (The classic wide start and stop key.); `round` Round (A round key, as on club players.) Only used when `buttons` is `start-33-45` or `start-33-45-78` or `start`. |
| `strobe` | toggle | `true` | true / false. Rows of dots on the rim and a small lamp. When the dots look still, the speed is exact. |
| `targetLight` | toggle | `true` | true / false. A small pop-up light that shines on the needle so you can cue in the dark. |
| `adaptor` | toggle | `true` | true / false. The puck that fits 7 inch singles with a big hole. It rests in a dimple at the back left. |
| `mat` | select | `slipmat` | `slipmat` Felt slipmat (Lets the record slip while the platter keeps turning: needed for scratching and cueing.); `rubber` Rubber mat (Grips the record. For listening.); `cork` Cork mat (A softer grip with less static.); `none` Bare platter (No mat.) |
| `matColor` | color | `''` | css hex, or empty to follow the build colours. Leave empty to follow the build colours. Only used when `mat` is `slipmat` or `rubber` or `cork`. |
| `record` | toggle | `false` | true / false. Puts a record on the platter in the picture. |
| `labelColor` | color | `''` | css hex, or empty to follow the build colours. Leave empty to follow the build colours. Only used when `record` is `true`. |
| `color` | color | `''` | css hex, or empty to follow the build colours. Leave empty to follow the build colours. |
| `spacing` | select | `standard` | `roomy` Roomy (Extra air between the controls. Easy on big hands.); `standard` Standard (Comfortable spacing with room for every label.); `compact` Compact (The spacing most real gear uses. Labels keep their place.); `tight` Tight (As dense as pocket-size gear. Labels move onto the caps or are left off.). How much air the controls keep between them. The controls themselves stay the same size. A very large part is drawn at a denser spacing when it would otherwise be bigger than the largest body (1600 by 700 mm). |

### `tonearm` (Tonearm)

scope: **deck** (set `deck`) · one per deck · default footprint 66 x 324 mm · gives: tt.tonearm

The arm that carries the needle across the record, with its counterweight and fine adjustments.

| param | type | default | allowed values and what they stand for |
|---|---|---|---|
| `shape` | select | `s` | `s` S-shaped (The classic DJ arm. Tracks well and is gentle on records.); `straight` Straight (Short and stiff. Skips less when scratching, wears records a little faster.); `j` J-shaped (One bend near the needle. Common on hi-fi and older decks.). The shape of the arm tube. |
| `length` | select | `230` | `150` Mini (150 mm) (Portable decks with a 7-inch platter.); `200` Short (200 mm) (Straight scratch arms and compact decks.); `230` Standard 9 inch (230 mm) (The size on nearly every DJ turntable.); `250` Long (250 mm) (Tracks a touch better. Needs a deeper deck.). From the pivot to the needle. |
| `counterweight` | toggle | `true` | true / false. The round weight at the back. Turn it to set how hard the needle presses on the record. |
| `antiSkate` | toggle | `true` | true / false. A small dial that stops the arm pulling toward the middle of the record. |
| `heightRing` | toggle | `true` | true / false. A large ring around the base that raises or lowers the arm to suit the cartridge. |
| `cueLever` | toggle | `true` | true / false. A lever that lowers the needle slowly instead of dropping it by hand. |
| `cartridge` | select | `headshell` | `headshell` Headshell with cartridge (A removable headshell: fit any standard cartridge.); `integrated` One-piece cartridge (Cartridge and headshell in one plug-in body. Quick to swap.); `none` Empty headshell (Bring your own cartridge.). The part that holds the needle. |
| `color` | color | `''` | css hex, or empty to follow the build colours. Leave empty to follow the build colours. |
| `spacing` | select | `standard` | `roomy` Roomy (Extra air between the controls. Easy on big hands.); `standard` Standard (Comfortable spacing with room for every label.); `compact` Compact (The spacing most real gear uses. Labels keep their place.); `tight` Tight (As dense as pocket-size gear. Labels move onto the caps or are left off.). How much air the controls keep between them. The controls themselves stay the same size. A very large part is drawn at a denser spacing when it would otherwise be bigger than the largest body (1600 by 700 mm). |

### `knob-bank` (Knob bank)

scope: **global** · any number · default footprint 102 x 52 mm · gives: ctl.knobs

A block of knobs in rows and columns, for effects, EQ or anything you map them to.

| param | type | default | allowed values and what they stand for |
|---|---|---|---|
| `rows` | range | `2` | 1 to 8, step 1. How many rows, front to back. A very large bank is trimmed (first the gaps, then the count) so that one part is never bigger than the largest body, 1600 by 700 mm. |
| `cols` | range | `4` | 1 to 16, step 1. How many side by side. A very large bank is trimmed (first the gaps, then the count) so that one part is never bigger than the largest body, 1600 by 700 mm. |
| `role` | select | `generic` | `generic` Anything (map it yourself) (No fixed job. You map each control in your DJ software.); `eq` Channel EQ (One column per mixer channel: trim, high, mid and low from top to bottom. Counts as the EQ of those channels.); `filter` Channel filters (One filter per mixer channel, left to right.); `fx` Effects (The controls of an effects section.); `channel-faders` Channel volumes (One per mixer channel, left to right. Counts as the volume control of those channels.). What this bank does. With a mixer job, each column belongs to one channel, so the bank does the work of several channel strips. |
| `firstChannel` | range | `1` | 1 to 8, step 1. The mixer channel the left-hand column belongs to. The next column is the next channel, and so on. Only used when `role` is `eq` or `filter` or `channel-faders`. |
| `eqRows` | text | `trim,high,mid,low` | free text. What each row does, top row first, separated by commas. Use: trim, high, himid, mid, lowmid, low, filter, send, level, pan. Only used when `role` is `eq`. |
| `size` | select | `standard` | `mini` Mini (9 mm) (Trim pots on very small units.); `small` Small (11 mm) (Tight banks with many knobs.); `standard` Standard (15 mm) (The usual EQ knob.); `large` Large (20 mm) (Filter size: easy to grab.); `xl` Extra large (28 mm) (A big knob for one main job.); `custom` Custom (Set the exact cap size.) |
| `knobMm` | range | `15` | 6 to 55 mm, step 1. Only used when `size` is `custom`. |
| `gap` | range | `10` | 3 to 40 mm, step 0.5. The clear space between neighbours. Wider is easier to hit, tighter saves room. |
| `rowGap` | range | `0` | 0 to 40 mm, step 0.5. Leave at 0 to use the same space as between columns. |
| `cap` | select | `soft-touch` | `soft-touch` Soft touch (Rubberised grip.); `chroma` Chrome ring (Soft cap with a metal collar.); `aluminum` Solid aluminium (Cool and heavy.); `fat` Fat (Chunky and easy to grab.); `slim` Slim (Narrow, more finger room.); `pointer` Pointer (Shows its position at a glance.) |
| `detent` | toggle | `false` | true / false. A click in the middle, as on EQ and pan knobs. |
| `ledRing` | toggle | `false` | true / false. A ring of light around each knob that shows its value. |
| `tickRing` | toggle | `false` | true / false. A ring of small printed marks around each knob, so you can read its position. |
| `pointer` | color | `''` | css hex, or empty to follow the build colours. The line on each cap that shows where the knob points. Leave empty for white. |
| `legends` | select | `none` | `none` None; `numbers` Numbered (1, 2, 3 and so on, printed by each control.); `jobs` Job names (HIGH, MID, LOW and so on, from the job you gave the bank.); `custom` Your own (Type a label for each control below.) |
| `legendText` | text | `''` | free text. One short label per control, separated by commas, row by row from the top left. For example: HI, MID, LOW. Only used when `legends` is `custom`. |
| `title` | text | `''` | free text. A short name printed above the bank. |
| `color` | color | `''` | css hex, or empty to follow the build colours. Leave empty to follow the build colours. |
| `rowColors` | text | `''` | free text. A colour for each row, top row first, separated by commas (for example #8a8a90,#f2f2f2). Rows without one use the knob colour. |
| `spacing` | select | `standard` | `roomy` Roomy (Extra air between the controls. Easy on big hands.); `standard` Standard (Comfortable spacing with room for every label.); `compact` Compact (The spacing most real gear uses. Labels keep their place.); `tight` Tight (As dense as pocket-size gear. Labels move onto the caps or are left off.). How much air the controls keep between them. The controls themselves stay the same size. A very large part is drawn at a denser spacing when it would otherwise be bigger than the largest body (1600 by 700 mm). |

### `encoder-bank` (Encoder bank)

scope: **global** · any number · default footprint 112 x 28 mm · gives: ctl.encoders

A block of endless knobs that turn forever and can be pushed, for browsing, loops and software controls.

| param | type | default | allowed values and what they stand for |
|---|---|---|---|
| `rows` | range | `1` | 1 to 8, step 1. How many rows, front to back. A very large bank is trimmed (first the gaps, then the count) so that one part is never bigger than the largest body, 1600 by 700 mm. |
| `cols` | range | `4` | 1 to 16, step 1. How many side by side. A very large bank is trimmed (first the gaps, then the count) so that one part is never bigger than the largest body, 1600 by 700 mm. |
| `role` | select | `generic` | `generic` Anything (map it yourself) (No fixed job. You map each control in your DJ software.); `eq` Channel EQ (One column per mixer channel: trim, high, mid and low from top to bottom. Counts as the EQ of those channels.); `filter` Channel filters (One filter per mixer channel, left to right.); `fx` Effects (The controls of an effects section.). What this bank does. With a mixer job, each column belongs to one channel, so the bank does the work of several channel strips. |
| `firstChannel` | range | `1` | 1 to 8, step 1. The mixer channel the left-hand column belongs to. The next column is the next channel, and so on. Only used when `role` is `eq` or `filter`. |
| `eqRows` | text | `trim,high,mid,low` | free text. What each row does, top row first, separated by commas. Use: trim, high, himid, mid, lowmid, low, filter, send, level, pan. Only used when `role` is `eq`. |
| `size` | select | `standard` | `small` Small (12 mm); `standard` Standard (16 mm); `large` Large (22 mm) (Browse knob size.); `xl` Extra large (34 mm) (One big dial.); `custom` Custom (Set the exact cap size.) |
| `knobMm` | range | `16` | 10 to 60 mm, step 1. Only used when `size` is `custom`. |
| `gap` | range | `12` | 3 to 40 mm, step 0.5. The clear space between neighbours. Wider is easier to hit, tighter saves room. |
| `rowGap` | range | `0` | 0 to 40 mm, step 0.5. Leave at 0 to use the same space as between columns. |
| `push` | toggle | `true` | true / false. Each knob is also a button. |
| `stepped` | toggle | `true` | true / false. Clicks as it turns, good for lists. Off is smooth, good for effects. |
| `cap` | select | `soft-touch` | `soft-touch` Soft touch; `aluminum` Solid aluminium; `knurled` Knurled metal (Fine diamond grip.) |
| `ledRing` | toggle | `false` | true / false. A ring of light around each knob that shows its value. |
| `ring` | select | `none` | `none` None; `white` White (A steady white ring under each cap.); `blue` Blue (The blue glow of club effect knobs.); `rgb` Any colour (Pick the colour below, or leave it to follow the build accent.). A ring of light around the foot of each knob. It makes a row of encoders easy to find in the dark. |
| `ringColor` | color | `''` | css hex, or empty to follow the build colours. Leave empty to follow the build colours. Only used when `ring` is `rgb`. |
| `legends` | select | `none` | `none` None; `numbers` Numbered (1, 2, 3 and so on, printed by each control.); `jobs` Job names (HIGH, MID, LOW and so on, from the job you gave the bank.); `custom` Your own (Type a label for each control below.) |
| `legendText` | text | `''` | free text. One short label per control, separated by commas, row by row from the top left. For example: HI, MID, LOW. Only used when `legends` is `custom`. |
| `title` | text | `''` | free text. A short name printed above the bank. |
| `spacing` | select | `standard` | `roomy` Roomy (Extra air between the controls. Easy on big hands.); `standard` Standard (Comfortable spacing with room for every label.); `compact` Compact (The spacing most real gear uses. Labels keep their place.); `tight` Tight (As dense as pocket-size gear. Labels move onto the caps or are left off.). How much air the controls keep between them. The controls themselves stay the same size. A very large part is drawn at a denser spacing when it would otherwise be bigger than the largest body (1600 by 700 mm). |

### `fader-bank` (Fader bank)

scope: **global** · any number · default footprint 210 x 90 mm · gives: ctl.faders

A row of sliding faders, for track volumes, stems or anything you map them to.

| param | type | default | allowed values and what they stand for |
|---|---|---|---|
| `count` | range | `8` | 1 to 16, step 1. How many faders side by side. A very large bank is trimmed (first the gaps, then the count) so that one part is never bigger than the largest body, 1600 by 700 mm. |
| `role` | select | `generic` | `generic` Anything (map it yourself) (No fixed job. You map each control in your DJ software.); `channel-faders` Channel volumes (One per mixer channel, left to right. Counts as the volume control of those channels.); `fx` Effects (The controls of an effects section.). What this bank does. With a mixer job, each column belongs to one channel, so the bank does the work of several channel strips. |
| `firstChannel` | range | `1` | 1 to 8, step 1. The mixer channel the left-hand column belongs to. The next column is the next channel, and so on. Only used when `role` is `channel-faders`. |
| `travel` | select | `60` | `30` 30 mm (Very short: pocket units.); `45` 45 mm (Short and quick.); `60` 60 mm (The usual length.); `100` 100 mm (Long throw for fine moves.); `custom` Custom. How far each fader slides. |
| `travelMm` | range | `60` | 20 to 125 mm, step 1. Only used when `travel` is `custom`. |
| `pitch` | range | `26` | 18 to 60 mm, step 1. Centre to centre. 26 mm leaves a finger of room each side. |
| `orientation` | select | `vertical` | `vertical` Up and down; `horizontal` Side to side (Faders stacked front to back.) |
| `cap` | select | `line` | `line` Standard; `fat` Fat (Wide and easy to grab.); `slim` Slim (Narrow, for fingertip moves.) |
| `tech` | select | `carbon` | `carbon` Carbon track (Budget fader.); `conductive-plastic` Conductive plastic (Smooth and long lasting.); `magnetic` Magnetic (contactless) (Nothing touches, so nothing wears out.) |
| `scale` | toggle | `false` | true / false. Tick marks beside each fader. |
| `buttons` | select | `none` | `none` None; `below` One below (A lit button under each fader, for mute, solo or select. With the channel volumes job it is the headphone cue button.); `above` One above |
| `buttonGap` | range | `4` | 2 to 30 mm, step 0.5. Only used when `buttons` is `below` or `above`. |
| `legends` | select | `none` | `none` None; `numbers` Numbered (1, 2, 3 and so on, printed by each control.); `jobs` Job names (HIGH, MID, LOW and so on, from the job you gave the bank.); `custom` Your own (Type a label for each control below.) |
| `legendText` | text | `''` | free text. One short label per control, separated by commas, row by row from the top left. For example: HI, MID, LOW. Only used when `legends` is `custom`. |
| `title` | text | `''` | free text. A short name printed above the bank. |
| `capColor` | color | `''` | css hex, or empty to follow the build colours. Leave empty to follow the build colours. |
| `spacing` | select | `standard` | `roomy` Roomy (Extra air between the controls. Easy on big hands.); `standard` Standard (Comfortable spacing with room for every label.); `compact` Compact (The spacing most real gear uses. Labels keep their place.); `tight` Tight (As dense as pocket-size gear. Labels move onto the caps or are left off.). How much air the controls keep between them. The controls themselves stay the same size. A very large part is drawn at a denser spacing when it would otherwise be bigger than the largest body (1600 by 700 mm). |

### `button-grid` (Button grid)

scope: **global** · any number · default footprint 133 x 133 mm · gives: ctl.buttons

A grid of buttons or pads in rows and columns: a clip launcher, a step sequencer or a row of function keys.

| param | type | default | allowed values and what they stand for |
|---|---|---|---|
| `rows` | range | `4` | 1 to 8, step 1. How many rows, front to back. A very large bank is trimmed (first the gaps, then the count) so that one part is never bigger than the largest body, 1600 by 700 mm. |
| `cols` | range | `4` | 1 to 16, step 1. How many side by side. A very large bank is trimmed (first the gaps, then the count) so that one part is never bigger than the largest body, 1600 by 700 mm. |
| `style` | select | `pad` | `pad` Soft pad (A rubber pad you tap or drum on.); `rubber` Rubber button (Soft and quiet.); `hard` Hard click button (A firm click, as on club gear.); `tact` Mini button (Small low keys for many functions in little room.); `arcade` Arcade button (Big round buttons built to be hit hard.); `backlit` Backlit key (Hard keys that glow evenly from behind, in the colour you pick (white when empty).) |
| `size` | select | `pad` | `mini` Mini (8 mm); `small` Small (11 mm); `medium` Medium (15 mm) (Function key size.); `large` Large (22 mm) (Small pads and clip buttons.); `pad` Pad (28 mm) (The usual drum pad.); `big-pad` Big pad (34 mm) (Finger drumming size.); `custom` Custom (Set the exact size.) |
| `sizeMm` | range | `28` | 6 to 40 mm, step 1. Only used when `size` is `custom`. |
| `shape` | select | `square` | `square` Square; `wide` Wide (One and a half times as wide as tall, like clip buttons.); `round` Round; `pill` Pill (Wide with round ends.) Only used when `style` is `rubber` or `hard` or `tact` or `arcade` or `backlit`. |
| `keyW` | range | `0` | 0 to 60 mm, step 0.5. Leave at 0 to take the width from the size and shape. Set it with the key height for keys of an exact size, for example 28 by 10 mm. |
| `keyH` | range | `0` | 0 to 40 mm, step 0.5. Leave at 0 to take the height from the size. |
| `gap` | range | `3` | 1.5 to 20 mm, step 0.5. The clear space between neighbours. Wider is easier to hit, tighter saves room. |
| `rowGap` | range | `0` | 0 to 30 mm, step 0.5. Leave at 0 to use the same space as between columns. |
| `led` | select | `rgb` | `rgb` Full colour; `single` Single colour; `none` No lights |
| `velocity` | toggle | `false` | true / false. Plays louder the harder you hit. Pads only. Only used when `style` is `pad`. |
| `legends` | select | `none` | `none` None; `numbers` Numbered (1, 2, 3 and so on, printed by each control.); `custom` Your own (Type a label for each control below.) |
| `legendText` | text | `''` | free text. One short label per control, separated by commas, row by row from the top left. For example: HI, MID, LOW. Only used when `legends` is `custom`. |
| `title` | text | `''` | free text. A short name printed above the bank. |
| `color` | color | `''` | css hex, or empty to follow the build colours. Leave empty to follow the build colours. |
| `keyColors` | text | `''` | free text. A light colour for each key, row by row from the top left, separated by commas (for example #3b9dff,#2bff6a). Keys without one use the colour above. Up to 80 characters. |
| `spacing` | select | `standard` | `roomy` Roomy (Extra air between the controls. Easy on big hands.); `standard` Standard (Comfortable spacing with room for every label.); `compact` Compact (The spacing most real gear uses. Labels keep their place.); `tight` Tight (As dense as pocket-size gear. Labels move onto the caps or are left off.). How much air the controls keep between them. The controls themselves stay the same size. A very large part is drawn at a denser spacing when it would otherwise be bigger than the largest body (1600 by 700 mm). |

### `xy-pad` (XY touch pad)

scope: **global** · any number · default footprint 102 x 82 mm · gives: ctl.xy, fx.unit

A touch pad for effects: slide a finger left and right for one thing, up and down for another.

| param | type | default | allowed values and what they stand for |
|---|---|---|---|
| `size` | select | `medium` | `small` Small (60 × 60 mm) (A thumb pad.); `medium` Medium (90 × 70 mm) (Room for two fingers.); `large` Large (110 × 90 mm) (The size on dedicated effects units.); `wide` Wide (130 × 70 mm); `custom` Custom (Set the exact size.) |
| `widthMm` | range | `90` | 40 to 200 mm, step 1. Only used when `size` is `custom`. |
| `depthMm` | range | `70` | 40 to 200 mm, step 1. Only used when `size` is `custom`. |
| `surface` | select | `grid` | `none` Plain (A matte touch surface with no lights.); `grid` LED grid (Dots of light under the surface follow your finger.); `screen` Touch screen (The pad is a colour screen that shows the effect.) |
| `crosshair` | toggle | `false` | true / false. Thin lines that mark the middle. |
| `hold` | toggle | `false` | true / false. Keeps the effect where your finger was when you let go. |
| `color` | color | `''` | css hex, or empty to follow the build colours. Leave empty to follow the build colours. |
| `spacing` | select | `standard` | `roomy` Roomy (Extra air between the controls. Easy on big hands.); `standard` Standard (Comfortable spacing with room for every label.); `compact` Compact (The spacing most real gear uses. Labels keep their place.); `tight` Tight (As dense as pocket-size gear. Labels move onto the caps or are left off.). How much air the controls keep between them. The controls themselves stay the same size. A very large part is drawn at a denser spacing when it would otherwise be bigger than the largest body (1600 by 700 mm). |

### `text-display` (Text display)

scope: **global** · any number · default footprint 65 x 23 mm · gives: nothing by default · faces: top, front

A thin one-line or two-line screen for an effect name, the tempo or a track title.

| param | type | default | allowed values and what they stand for |
|---|---|---|---|
| `lines` | select | `1` | `1` One line (A strip about 8 mm tall.); `2` Two lines (About 15 mm tall: a name above, numbers below.) |
| `width` | select | `50` | `30` 30 mm (A few characters: a tempo or a beat count.); `50` 50 mm; `80` 80 mm (Room for a track title.); `custom` Custom |
| `widthMm` | range | `50` | 16 to 160 mm, step 1. Only used when `width` is `custom`. |
| `shows` | select | `info` | `info` Anything (You decide in your DJ software.); `fx` Effect name (The chosen effect and its beat length.); `deck` Track and tempo (Counts as the display of the deck you assign it to.). What the display is for. |
| `text` | text | `''` | free text. What the display shows in the picture, for example ECHO 1/2. Leave empty for a standard example. |
| `glow` | select | `white` | `white` White; `blue` Blue; `amber` Amber; `green` Green |
| `spacing` | select | `standard` | `roomy` Roomy (Extra air between the controls. Easy on big hands.); `standard` Standard (Comfortable spacing with room for every label.); `compact` Compact (The spacing most real gear uses. Labels keep their place.); `tight` Tight (As dense as pocket-size gear. Labels move onto the caps or are left off.). How much air the controls keep between them. The controls themselves stay the same size. A very large part is drawn at a denser spacing when it would otherwise be bigger than the largest body (1600 by 700 mm). |

### `fx-paddles` (Effect paddles)

scope: **global** · any number · default footprint 72 x 43 mm · gives: fx.unit, fx.paddle

Spring-loaded levers for instant effects: flick one toward you to hold the effect, push it away to lock it on.

| param | type | default | allowed values and what they stand for |
|---|---|---|---|
| `count` | select | `2` | `1` One; `2` Two (One for each side of the mixer.) |
| `size` | select | `standard` | `small` Small (9 × 20 mm) (Pocket mixers.); `standard` Standard (12 × 26 mm); `large` Large (18 × 34 mm) (A wide paddle that is easy to find without looking.) |
| `gap` | range | `24` | 6 to 120 mm, step 1. How far apart the two paddles sit. Only used when `count` is `2`. |
| `display` | toggle | `false` | true / false. A thin text display between the paddles that shows the effect name and beat length. |
| `depth` | toggle | `false` | true / false. A knob that sets how strong the effect is. |
| `legend` | text | `FX` | free text. The word printed by each paddle. |
| `knobCap` | select | `soft-touch` | `soft-touch` Soft touch (Rubberised grip, the club standard); `chroma` Chrome ring (Soft cap with a shiny metal collar); `aluminum` Solid aluminium (Cool, heavy, hi-fi feel); `fat` Fat (Chunky cap that is easy to grab); `slim` Slim (Narrow cap, more finger room); `pointer` Pointer (Classic chicken-head style, position readable at a glance). The shape and material of the knob caps. |
| `knobColor` | color | `''` | css hex, or empty to follow the build colours. Leave empty to follow the build colours. |
| `spacing` | select | `standard` | `roomy` Roomy (Extra air between the controls. Easy on big hands.); `standard` Standard (Comfortable spacing with room for every label.); `compact` Compact (The spacing most real gear uses. Labels keep their place.); `tight` Tight (As dense as pocket-size gear. Labels move onto the caps or are left off.). How much air the controls keep between them. The controls themselves stay the same size. A very large part is drawn at a denser spacing when it would otherwise be bigger than the largest body (1600 by 700 mm). |

### `media-slot` (Media slot)

scope: **global** · any number · default footprint 36 x 24 mm · gives: nothing by default · faces: top, front, rear

A slot for an SD card or a USB stick right on the panel, where you can reach your music.

| param | type | default | allowed values and what they stand for |
|---|---|---|---|
| `media` | select | `usb` | `usb` USB stick; `sd` SD card. What you plug in. Remember to count it under Media slots in the System step. |
| `count` | select | `1` | `1` One; `2` Two (Side by side, so two DJs can change over.) |
| `light` | toggle | `true` | true / false. A small light that tells you when it is safe to pull the stick out. |
| `ledColor` | color | `''` | css hex, or empty to follow the build colours. Leave empty to follow the build colours. |
| `spacing` | select | `standard` | `roomy` Roomy (Extra air between the controls. Easy on big hands.); `standard` Standard (Comfortable spacing with room for every label.); `compact` Compact (The spacing most real gear uses. Labels keep their place.); `tight` Tight (As dense as pocket-size gear. Labels move onto the caps or are left off.). How much air the controls keep between them. The controls themselves stay the same size. A very large part is drawn at a denser spacing when it would otherwise be bigger than the largest body (1600 by 700 mm). |

### `headphones` (Headphone section)

scope: **global** · any number · default footprint 66 x 32 mm · gives: mix.headphoneLevel, mix.headphoneMix · faces: top, front

Your headphone controls on their own: how loud, and how much of the next track against the room.

| param | type | default | allowed values and what they stand for |
|---|---|---|---|
| `mix` | toggle | `true` | true / false. Blends the track you are preparing with what the room hears. |
| `split` | toggle | `false` | true / false. Puts the next track in one ear and the room in the other. |
| `layout` | select | `row` | `row` Row (Side by side. Use this on the front lip); `column` Column (Stacked, club mixer style) |
| `knobSize` | select | `standard` | `standard` Standard (15 mm); `pocket` Pocket (10 mm) (Small knobs for pocket gear and a low front lip) |
| `knobCap` | select | `soft-touch` | `soft-touch` Soft touch (Rubberised grip, the club standard); `chroma` Chrome ring (Soft cap with a shiny metal collar); `aluminum` Solid aluminium (Cool, heavy, hi-fi feel); `fat` Fat (Chunky cap that is easy to grab); `slim` Slim (Narrow cap, more finger room); `pointer` Pointer (Classic chicken-head style, position readable at a glance). The shape and material of the knob caps. |
| `knobColor` | color | `''` | css hex, or empty to follow the build colours. Leave empty to follow the build colours. |
| `spacing` | select | `standard` | `roomy` Roomy (Extra air between the controls. Easy on big hands.); `standard` Standard (Comfortable spacing with room for every label.); `compact` Compact (The spacing most real gear uses. Labels keep their place.); `tight` Tight (As dense as pocket-size gear. Labels move onto the caps or are left off.). How much air the controls keep between them. The controls themselves stay the same size. A very large part is drawn at a denser spacing when it would otherwise be bigger than the largest body (1600 by 700 mm). |
