# Spacing and body fields (round 6, FIT; updated round 8)

For layout authors (FLAGSHIP-A, FLAGSHIP-B, LIBRARY2) and for THREE2. Everything is in millimetres.
The footprint table at the end is generated: `npm run gen:spacing` (from app/; the generator is app/tools/gen/spacing.gen.ts).

## Body fields

`Chassis` (app/src/core/types.ts). All new fields are optional in the type and "off" by default, so old builds load
unchanged. `defaultChassis()` carries every one of them at its default, which is what makes sanitize keep them through
save and reload (no change to sanitize.ts was needed; tested). Read them in one call, defaults filled, values clamped:

    import { bodyShape, shellHeightFrom } from '../core/defaults';
    const s = bodyShape(build.chassis);   // { rearRise, rearRiseDepth, rearRiseShape, trayColor, trayInset, trayHeight, feetHeight, raised, twoTone }

| Field | Type, range | Default | Meaning |
| --- | --- | --- | --- |
| `height` | mm, 10 to 220 | per base | The body SHELL only, at the front edge: tray plus faceplate. Feet, knobs, jogs, platters, a raised rear section and tilted screens are NOT part of it. |
| `rearRise` | mm, 0 to 80 | 0 | Raised rear section (the hump a player or all-in-one carries its screen on): how much taller the back band is than the main plate. 0 = flat body. |
| `rearRiseDepth` | fraction of body depth, 0 to 0.6, measured from the BACK edge | 0 | How much of the depth is raised. `raised` is true only when both this and `rearRise` are above 0. A part whose centre has `y < depth * rearRiseDepth` sits on the raised surface. |
| `rearRiseShape` | `'wedge'` or `'step'` | `'wedge'` | wedge = the raised band is a ramp that reaches `rearRise` at the back edge (tilted screen hump); step = a flat raised shelf with a vertical wall. |
| `trayColor` | css hex or `''` | `''` | Colour of the bottom tray (lower shell). `''` = same as `color`, a one-colour body. Different from `color` = two-tone shell. |
| `trayInset` | mm, 0 to 30 | 0 | The bottom tray is set in this far from the top shell all round (the top shell overhangs). 0 = flush. |
| `trayHeight` | share of `height`, 0.1 to 0.9 | 0.4 | Share of the shell height taken by the tray when `twoTone` is true. |
| `feetHeight` | mm, 0 to 30 | 4 | Feet under the body. Not part of `height`. |
| `tilt` (existing) | degrees, 0 to 30 | 0 | The whole top slopes up toward the back. Use `rearRise` instead when only the back band is raised. |

Published heights of real gear include feet and the tallest control. Convert with
`shellHeightFrom(published, { tallest, feet, rearRise })` (defaults: tallest 18, feet 5). Typical `tallest`: club jog 22,
knob 18, record platter with arm 45, pads and buttons 6. A rough guide to real shells (general knowledge of this gear, not measured from the references): slim controller 25 to 35, club player
front edge 60 to 75 with `rearRise` 25 to 35 over `rearRiseDepth` 0.3 to 0.4, club mixer 85 to 95, turntable 95 to 110
(a shell that deep is right for a record deck: plinth plus sprung feet), pad add-on 15 to 25.

All seven new fields survive save, reload and build codes that go through sanitize. Sanitize does not clamp them
(a stored `rearRise: 999` stays 999 in the JSON); `bodyShape()` clamps on read, so always read through it.
`rearRiseShape` is kept as any string: `bodyShape()` treats everything but `'step'` as `'wedge'`.

## Spacing

Every catalog part has `params.spacing`: `'roomy' | 'standard' | 'compact' | 'tight'` (a select, shown under
"Layout" in advanced mode). Missing or unknown = `'standard'`.

| Value | What it does |
| --- | --- |
| `roomy` | 30 % more air in every gap and at the edges. |
| `standard` | The part exactly as before this round: same footprint, same primitives. All nine templates use it. |
| `compact` | The pitch most real gear ships at. Every empty band between controls is halved, never below the finger minimum for the controls beside it; legends above and below keep 4 mm; edge padding is cut to the edge minimum. |
| `tight` | Pocket-gear pitch. Bands keep 30 %, down to the tight minimum; section titles are dropped; legends go onto the caps of buttons and pads (`legendPos: 'on'`) and are hidden on every other control (`legendPos: 'none'`, the `legend` text is kept). |

Control sizes never change: a 28 mm pad is 28 mm at every spacing. Only gaps, padding and label room move.
The rules accept `compact` silently and mention `tight` once as a suggestion (`ergo.tight-spacing`), never as an issue.

Minimum clear gap between the edges of two neighbouring controls, and from a control to the footprint edge:

| Control | gap compact | gap tight | edge compact | edge tight |
| --- | --- | --- | --- | --- |
| knob, encoder | 7 | 5 | 3.5 | 2.5 |
| button | 3 | 2 | 2.5 | 1.5 |
| pad | 4 | 3 | 2.5 | 1.5 |
| fader | 5 | 3.5 | 3 | 2 |
| jog, platter | 4.5 | 3 | 4.5 | 3 |
| switch | 4 | 3 | 3 | 2 |
| screen, meter, touch strip, XY pad | 3 | 2 | 2.5 | 1.5 |

What that gives against real gear: a jog is its diameter + 9 (compact) or + 6 (tight); a channel strip is 31 wide
compact and 29 tight (club strips at standard are 44; real compact controllers 28 to 35); 15 mm EQ knobs sit at a
22 mm pitch compact and 20 tight; 28 mm pads keep a 4 mm gap compact and 3 tight; a 60 mm line fader bank goes from a
26 mm pitch to 21 and 19.5.

In code:

    import { applySpacing, withSpacing, SPACINGS, denser, type Spacing } from '../core/catalog/spacing';
    { type: 'pads', deck: 1, params: { grid: '2x4', spacing: 'compact' }, x, y }      // in a flagship file or a build

Two older settings were renamed so `spacing` means one thing everywhere:
- `channel-strip`: the old `spacing: 'normal' | 'compact'` (knob gap 8 or 4 mm) is now `knobGap: 'normal' | 'compact'`.
- `fader-bank`: the old numeric `spacing` (centre to centre, 18 to 60) is now `pitch`. A number left in `spacing` by an
  old build still sets the pitch until sanitize corrects it.

A tonearm keeps the room its tube and counterweight need: its footprint is the same at standard, compact and tight.

## Arranging dense and to a real size (app/src/core/arrange.ts)

    autoArrange(build, opts?) -> Build              // never fails: returns the build unchanged when nothing fits
    tryArrange(build, opts?)  -> Build | null       // null only when nothing fits inside SIZE_LIMITS
    interface ArrangeOpts {
      spacing?: Spacing;                            // set this spacing on every part before arranging
      gap?: number;                                 // gap between parts, default 6 (MODULE_GAP). Real gear: 2
      edge?: number;                                // margin to the body edge, default 10 (EDGE_MARGIN). Real gear: 4 to 6
      target?: { width: number; depth: number };    // same as arrangeToTarget(...).build
    }
    withSpacingAll(build, spacing) -> Build         // the same build with one spacing on every part

    arrangeToTarget(build, { width, depth }, opts?) -> { build, hit, spacing, gap, edge, width, depth }

`arrangeToTarget` tries, least dense first: the parts as they are with gap/edge 6/10, 4/8, 2/6, then every part
compact (4/8, 2/6, 2/4), then tight (2/6, 2/4, 2/2); for each, every deck wrap, the battle-mixer layout (deck pads
in a row inside the mixer) and plain shelves. The first that fits wins: `hit` is true, the body is exactly the target
and the layout is centred in it. `opts.spacing: 'compact'` starts at compact. When nothing fits `hit` is false and the
body is the target grown just enough. Body sizes end on even millimetres; a 453 x 353 target is kept as given.

A target is met when the fitted body, which ends on even millimetres, is no larger than the target rounded up to
even (a 361.4 target is met by a 362 fit: the edge margin absorbs the 0.6). When nothing fits, the arrangement that
grows the body least in proportion is returned.

Changes to plain "Tidy up" (no opts; the templates arrange exactly as before):
- a real-gear layout (a build with `inspiredBy`, or with any compact or tight part) is tidied at real-gear gaps when
  the usual 6 / 10 mm would make its body grow: 4 / 8, 2 / 6, then 2 / 4 are tried and the first that keeps the body
  wins. Spacing is never changed by a plain tidy;
- every part type arranges on every base (a platter or tonearm on a player, controller or mixer; plain shelves as
  the last resort), so `tryArrange` is null only when the parts do not fit in the largest body at all;
- generic banks (`knob-bank`, `encoder-bank`, `fader-bank`, `button-grid`, `xy-pad`) on a controller, player or
  mixer go in rows across the whole unit behind the decks, wrapped at the unit width, not in a column inside the mixer;
- on an add-on, a short strip as wide as a taller block of the same kind sits on top of it (the top row of a clip
  launcher on its grid, the side column beside it), and the row width that gives the smallest body is used.

    layoutFromHints(build, hints, opts?) -> { build, moved, spacingChanged, fit, how }
    // hints: { [moduleId or index]: { x: 0..1, y: 0..1 } } or an array in module order.
    //   x 0 = left edge, 1 = right edge; y 0 = BACK edge, 1 = front edge; the point is the CENTRE of the part.
    // opts: { gap?: number (default 2), edge?: number (default 4), spacing?: Spacing, keepSpacing?: boolean }

The body size is fixed. Parts without a hint keep their place. Each part goes to its hint; two parts that collide
are pushed apart along the axis that needs the smaller move and keep the left-to-right or back-to-front order of
their hints (so a deck stays together as hinted); everything ends on the 2 mm grid, inside the edge margin. When it
does not fit, the parts with the largest overflow step down to `compact`, then `tight`. `moved` is the largest
distance any part ended from its hint in mm, `spacingChanged` the number of parts stepped down. `how` says what
happened: `'hints'` (placed from the hints), `'arranged'` (hints impossible in this body: the parts were
auto-arranged inside it instead), `'kept'` (the layout the build came with), `'failed'` (`fit` false: the parts do
not fit this body at any spacing). A part already at a free hint does not move. Same input, same output.

Typical use for a library unit with a real size and `position_norm` rows:

    const sized = { ...build, chassis: { ...build.chassis, width: real.w, depth: real.d } };
    const r = layoutFromHints(sized, hintsById, { spacing: 'compact' });
    if (r.how !== 'hints') { /* fall back: arrangeToTarget(build, { width: real.w, depth: real.d }, { spacing: 'compact' }) */ }

## Round 7 additions

- **No part outgrows the largest body (R4-11).** `PART_MAX_W` 1600 and `PART_MAX_D` 700 (catalog/spacing.ts, equal to
  `SIZE_LIMITS`). Two guards work together: (1) the banks trim themselves in `layout` with `fitCells` (catalog/extra/banks.ts):
  the gap between cells gives way first, down to 2 mm (7 mm between rows with printed labels), then the row or column
  count; (2) `withSpacing` falls back to the next denser spacing when a layout would be over the limit at the chosen one
  (`roomy` -> `standard` -> `compact` -> `tight`). So `rows`, `cols`, `gap` and `spacing` are clamped together and a
  part's footprint is always at most 1600 x 700 mm. The help text of `rows`, `cols`, `count` and `spacing` says so.
  Largest footprints now: knob bank 8 x 16 with 55 mm caps and a 40 mm gap 1492 x 676 (was 1492 x 772), encoder
  bank 8 x 16 with 60 mm caps 1572 x 674 (was 1572 x 812), 16 faders stacked front to back at 60 mm pitch 90 x 673
  (was 936 deep).
- **Separate row and column gaps.** `pads.rowGap` and `knob-bank.rowGap` (0 = same as `gap`). `pads.gap` is the gap
  between columns.
- **Non-square pads.** `pads.padShape: 'wide'` makes pads 1.5 times as wide as tall. The pad primitive then carries
  `w` and `h` (and `size` = the longer side). The catalog measures them with `extentOf` (catalog/helpers.ts);
  `primExtent` in core/primitives.ts still answers `size` x `size` until it reads `w` / `h` (reported to CORE-BODY).
- **Pocket sizes** (every one is a setting, the defaults did not move): `transport.scale` goes down to 45 % (10 mm
  keys with `style: 'compact'`), `single-button.size: 'mini'` 10 x 10, `pads.padSize: 'mini'` 15 mm (custom down to
  10), `channel-strip.knobSize: 'pocket'` (12 mm EQ knobs, 10 mm trim, 14 x 9 cue key, 3 mm gaps, meter across the
  strip) with `width: '28'` (custom down to 18), fader travel 20 mm everywhere, `jog.size: 'mini'` 60 mm (custom down
  to 30), `mic.knobSize` and `headphones.knobSize` `'pocket'` (10 mm), `single-switch.scale` down to 60 %,
  `tonearm.length: '150'`. A pocket strip at `spacing: 'tight'` is 20 x 144 mm; the default club strip is 44 x 268.
- **Front and rear walls.** Parts with `faces` (see READY.md) are laid out exactly as on the top plate; on a wall,
  `d` is the height the part needs on that wall. At `spacing: 'tight'` (width x height): `mic` with
  `layout: 'row'` 80 x 18, `headphones` 40 x 20, `single-knob` 20 x 20, `single-button` 25 x 16, `single-switch`
  12 x 18, `media-slot` 27 x 11, `text-display` 56 x 14. All fit a 40 mm front lip.

## Round 8 additions

Nothing below changes a footprint at its default: every default layout of round 7 is the same size (the table at the
end is regenerated, the only new rows are the new choices and the `socket` part).

- `jog`: no round 8 setting changes its footprint. `sink` (the well, 3 mm wider than the wheel) lives inside the
  part's own 6 mm padding; `sideDots`, `underglow`, the centre display and the label are drawn on or under the wheel.
  The settings are in six groups for the editor: Size, Top, Centre display, Rim, Lights, Feel.
- A second legend line (`legend2` on single keys and knobs, `legendText2` on the four banks) needs 3.5 mm more: above
  the control when the first legend is printed above it (rows of a bank move 3.5 mm apart), below the key when the
  first legend is on the cap (a `single-button` grows 7 mm in depth and stays centred). `LEG2` in deck/shared.ts.
- `knob-bank` and `encoder-bank` `cells`: single cells may be another size or empty. The grid does NOT move (every
  control keeps its cell centre) and a bigger cap is clamped to its cell less 2 mm, so mixed sizes never collide.
  When the last column or row is empty the footprint shrinks to the controls that are left.
- `fx-paddles` `look: 'flat'`: the well is square, as wide as the paddle is long (20, 26 or 34 mm), so the part is
  wider than with upright paddles.
- `tempo` `scale: 'none'` saves the 8 mm the tick marks take beside the slot. `scale: 'numbers'` and every
  `slotLight` are drawn inside the room the tick marks already have.
- `socket` (new, `faces: ['top', 'front']`): flanges 13 mm (large headphone jack), 8 mm (small jack), 24 mm
  (three-pin) and 26 mm (combo); at `tight` the default pair is 28 x 17 mm, low enough for a front lip.
- Printed tick numbers round a knob (`tickNumbers`) reach about 3 mm past the tick ring; like the tick ring itself
  they are not part of the footprint, so leave `gap` 8 mm or more on a bank that uses them.

## Footprints (width x depth, mm) at each spacing

"default" is the part with its default settings; the other rows change one setting.

| Part | Choice | roomy | standard | compact | tight |
| --- | --- | --- | --- | --- | --- |
| `jog` | default | 168 x 168 | 164 x 164 | 161 x 161 | 158 x 158 |
| `jog` | size = mini | 76 x 76 | 72 x 72 | 69 x 69 | 66 x 66 |
| `jog` | size = compact | 116 x 116 | 112 x 112 | 109 x 109 | 106 x 106 |
| `jog` | size = 5in | 143 x 143 | 139 x 139 | 136 x 136 | 133 x 133 |
| `jog` | size = 7in | 194 x 194 | 190 x 190 | 187 x 187 | 184 x 184 |
| `jog` | size = club | 222 x 222 | 218 x 218 | 215 x 215 | 212 x 212 |
| `jog` | size = 8.5in | 232 x 232 | 228 x 228 | 225 x 225 | 222 x 222 |
| `jog` | size = 10in | 270 x 270 | 266 x 266 | 263 x 263 | 260 x 260 |
| `jog` | size = 12in | 321 x 321 | 317 x 317 | 314 x 314 | 311 x 311 |
| `jog` | diameter = 30 | 168 x 168 | 164 x 164 | 161 x 161 | 158 x 158 |
| `jog` | diameter = 340 | 168 x 168 | 164 x 164 | 161 x 161 | 158 x 158 |
| `transport` | default | 54 x 122 | 50 x 113 | 43 x 99 | 41 x 95 |
| `transport` | arrangement = horizontal | 135 x 54 | 126 x 50 | 112 x 43 | 108 x 41 |
| `tempo` | default | 40 x 131 | 36 x 123 | 27 x 112 | 25 x 107 |
| `tempo` | travel = short | 40 x 116 | 36 x 108 | 27 x 97 | 25 x 92 |
| `tempo` | travel = long | 40 x 171 | 36 x 163 | 27 x 152 | 25 x 147 |
| `tempo` | orientation = horizontal | 94 x 64 | 90 x 55 | 84 x 38 | 82 x 34 |
| `pads` | default | 135 x 89 | 128 x 82 | 121 x 74 | 116 x 70 |
| `pads` | grid = 1x8 | 255 x 58 | 248 x 52 | 241 x 44 | 236 x 41 |
| `pads` | grid = 4x4 | 135 x 151 | 128 x 142 | 121 x 134 | 116 x 128 |
| `pads` | grid = 2x2 | 73 x 103 | 68 x 95 | 61 x 86 | 58 x 81 |
| `pads` | grid = 1x4 | 135 x 58 | 128 x 52 | 121 x 44 | 116 x 41 |
| `pads` | grid = 2x8 | 255 x 89 | 248 x 82 | 241 x 74 | 236 x 70 |
| `pads` | grid = 4x8 | 255 x 151 | 248 x 142 | 241 x 134 | 236 x 128 |
| `pads` | grid = 8x8 | 255 x 275 | 248 x 262 | 241 x 254 | 236 x 244 |
| `pads` | grid = 1x5 | 163 x 58 | 158 x 52 | 151 x 44 | 149 x 41 |
| `pads` | grid = 1x6 | 193 x 58 | 188 x 52 | 181 x 44 | 178 x 41 |
| `pads` | grid = 2x3 | 102 x 103 | 98 x 95 | 91 x 86 | 89 x 81 |
| `pads` | grid = 2x5 | 163 x 89 | 158 x 82 | 151 x 74 | 149 x 70 |
| `pads` | grid = 3x3 | 102 x 134 | 98 x 125 | 91 x 116 | 89 x 110 |
| `pads` | grid = 1x2 | 73 x 72 | 68 x 65 | 61 x 56 | 58 x 52 |
| `pads` | padShape = wide | 187 x 89 | 180 x 82 | 173 x 74 | 168 x 70 |
| `pads` | padShape = wide-4-3 | 171 x 89 | 164 x 82 | 157 x 74 | 152 x 70 |
| `pads` | padSize = mini | 91 x 67 | 84 x 60 | 77 x 52 | 72 x 48 |
| `pads` | padSize = small | 119 x 81 | 112 x 74 | 105 x 66 | 100 x 62 |
| `pads` | padSize = large | 151 x 97 | 144 x 90 | 137 x 82 | 132 x 78 |
| `pads` | rows = 1 | 135 x 89 | 128 x 82 | 121 x 74 | 116 x 70 |
| `pads` | rows = 8 | 135 x 89 | 128 x 82 | 121 x 74 | 116 x 70 |
| `pads` | cols = 1 | 135 x 89 | 128 x 82 | 121 x 74 | 116 x 70 |
| `pads` | cols = 16 | 135 x 89 | 128 x 82 | 121 x 74 | 116 x 70 |
| `hotcues` | default | 260 x 27 | 246 x 23 | 228 x 16 | 218 x 14 |
| `hotcues` | count = 4 | 152 x 27 | 142 x 23 | 128 x 16 | 122 x 14 |
| `hotcues` | rows = two-rows | 152 x 43 | 142 x 38 | 128 x 30 | 122 x 27 |
| `hotcues` | size = mini | 170 x 24 | 156 x 20 | 138 x 13 | 128 x 11 |
| `hotcues` | size = small | 224 x 25 | 210 x 21 | 192 x 14 | 182 x 12 |
| `hotcues` | size = large | 296 x 28 | 282 x 24 | 264 x 17 | 254 x 15 |
| `loop` | default | 90 x 43 | 86 x 38 | 79 x 30 | 77 x 27 |
| `loop` | variant = encoder | 82 x 39 | 74 x 35 | 66 x 29 | 61 x 27 |
| `loop` | variant = both | 119 x 42 | 112 x 38 | 105 x 31 | 101 x 29 |
| `stems` | default | 119 x 27 | 112 x 23 | 102 x 16 | 97 x 14 |
| `stems` | variant = pads | 127 x 47 | 120 x 41 | 113 x 33 | 108 x 27 |
| `stems` | variant = knobs | 118 x 35 | 102 x 29 | 76 x 23 | 68 x 17 |
| `stems` | variant = buttons-fx | 152 x 27 | 142 x 23 | 128 x 16 | 122 x 14 |
| `stems` | arrangement = column | 38 x 75 | 34 x 68 | 27 x 58 | 25 x 53 |
| `stems` | arrangement = 2x2 | 65 x 43 | 60 x 38 | 52 x 30 | 49 x 27 |
| `deck-display` | default | 183 x 115 | 179 x 112 | 172 x 104 | 170 x 102 |
| `deck-display` | size = 2in | 65 x 46 | 62 x 42 | 54 x 35 | 52 x 33 |
| `deck-display` | size = 4.3in | 119 x 78 | 116 x 74 | 108 x 67 | 106 x 65 |
| `deck-display` | size = 5in | 135 x 86 | 131 x 83 | 124 x 75 | 122 x 73 |
| `deck-display` | size = 9in | 227 x 141 | 224 x 137 | 216 x 129 | 214 x 127 |
| `deck-display` | size = 10.1in | 252 x 154 | 248 x 150 | 241 x 143 | 239 x 141 |
| `deck-display` | aspect = 16:10 | 179 x 122 | 175 x 119 | 168 x 111 | 166 x 109 |
| `search` | default | 136 x 51 | 132 x 44 | 125 x 34 | 123 x 24 |
| `search` | strip = none | 61 x 31 | 56 x 27 | 48 x 18 | 45 x 13 |
| `search` | strip = short | 96 x 51 | 92 x 44 | 85 x 34 | 83 x 24 |
| `search` | strip = long | 176 x 51 | 172 x 44 | 165 x 34 | 163 x 24 |
| `deck-select` | default | 69 x 27 | 64 x 23 | 56 x 16 | 53 x 14 |
| `deck-select` | style = single | 40 x 27 | 36 x 23 | 29 x 16 | 27 x 14 |
| `deck-select` | arrangement = column | 40 x 43 | 36 x 38 | 29 x 30 | 27 x 27 |
| `channel-strip` | default | 50 x 297 | 44 x 268 | 31 x 226 | 29 x 204 |
| `channel-strip` | width = 28 | 40 x 297 | 36 x 268 | 30 x 226 | 28 x 204 |
| `channel-strip` | width = 38 | 42 x 297 | 38 x 268 | 30 x 226 | 28 x 204 |
| `channel-strip` | width = 50 | 58 x 297 | 50 x 268 | 31 x 226 | 29 x 204 |
| `channel-strip` | knobGap = compact | 50 x 259 | 44 x 240 | 31 x 222 | 29 x 203 |
| `channel-strip` | knobSize = pocket | 50 x 228 | 44 x 209 | 31 x 196 | 29 x 178 |
| `channel-strip` | knobSize = large | 49 x 312 | 44 x 283 | 33 x 241 | 31 x 219 |
| `crossfader` | default | 125 x 60 | 111 x 52 | 69 x 45 | 67 x 37 |
| `crossfader` | travel = 30 | 110 x 60 | 96 x 52 | 54 x 45 | 52 x 37 |
| `crossfader` | travel = 60 | 140 x 60 | 126 x 52 | 84 x 45 | 82 x 37 |
| `master` | default | 60 x 146 | 54 x 140 | 43 x 134 | 39 x 128 |
| `master` | layout = row | 160 x 61 | 156 x 53 | 149 x 41 | 147 x 37 |
| `master` | knobSize = pocket | 52 x 105 | 46 x 99 | 35 x 93 | 31 x 87 |
| `mic` | default | 38 x 118 | 34 x 102 | 27 x 78 | 25 x 70 |
| `mic` | mics = 2 | 38 x 148 | 34 x 128 | 27 x 98 | 25 x 88 |
| `mic` | layout = row | 135 x 36 | 118 x 30 | 89 x 24 | 80 x 18 |
| `mic` | knobSize = pocket | 32 x 94 | 28 x 81 | 19 x 66 | 17 x 58 |
| `master-meter` | default | 35 x 83 | 30 x 78 | 17 x 69 | 15 x 63 |
| `master-meter` | segments = 10 | 35 x 73 | 30 x 68 | 17 x 59 | 15 x 53 |
| `master-meter` | segments = 15 | 35 x 98 | 30 x 93 | 17 x 84 | 15 x 78 |
| `master-meter` | segments = 24 | 35 x 143 | 30 x 138 | 17 x 129 | 15 x 123 |
| `master-meter` | orientation = horizontal | 76 x 35 | 72 x 30 | 65 x 21 | 63 x 15 |
| `master-meter` | pitch = 3 | 35 x 59 | 30 x 54 | 17 x 45 | 15 x 39 |
| `master-meter` | pitch = 7 | 35 x 107 | 30 x 102 | 17 x 93 | 15 x 87 |
| `fx-unit` | default | 54 x 241 | 50 x 214 | 43 x 172 | 41 x 154 |
| `fx-unit` | variant = knobs | 142 x 57 | 126 x 49 | 98 x 42 | 90 x 35 |
| `fx-unit` | variant = paddles | 100 x 73 | 90 x 64 | 76 x 50 | 70 x 43 |
| `fx-unit` | variant = touch | 97 x 87 | 93 x 81 | 86 x 71 | 84 x 68 |
| `fx-unit` | paddles = 2 | 54 x 241 | 50 x 214 | 43 x 172 | 41 x 154 |
| `fx-unit` | padSize = large | 54 x 241 | 50 x 214 | 43 x 172 | 41 x 154 |
| `browse` | default | 90 x 66 | 86 x 58 | 79 x 51 | 77 x 44 |
| `browse` | size = 20 | 86 x 62 | 82 x 54 | 75 x 47 | 73 x 40 |
| `browse` | size = 30 | 96 x 72 | 92 x 64 | 85 x 57 | 83 x 50 |
| `browse` | loads = 0 | 62 x 66 | 58 x 58 | 51 x 51 | 49 x 44 |
| `browse` | loads = 4 | 143 x 66 | 136 x 58 | 125 x 51 | 121 x 44 |
| `browse` | loads = 6 | 196 x 66 | 186 x 58 | 171 x 51 | 165 x 44 |
| `main-display` | default | 179 x 122 | 175 x 118 | 168 x 111 | 166 x 109 |
| `main-display` | size = 5 | 136 x 96 | 132 x 92 | 125 x 85 | 123 x 83 |
| `main-display` | size = 10.1 | 246 x 164 | 242 x 160 | 235 x 153 | 233 x 151 |
| `main-display` | size = 12 | 287 x 190 | 283 x 186 | 276 x 179 | 274 x 177 |
| `single-button` | default | 38 x 29 | 34 x 25 | 27 x 18 | 25 x 16 |
| `single-button` | size = mini | 26 x 26 | 22 x 22 | 15 x 15 | 13 x 13 |
| `single-button` | size = small | 28 x 24 | 24 x 20 | 17 x 13 | 15 x 11 |
| `single-button` | size = large | 46 x 46 | 42 x 42 | 35 x 35 | 33 x 33 |
| `single-button` | size = big-square | 52 x 52 | 48 x 48 | 41 x 41 | 39 x 39 |
| `single-pad` | default | 42 x 42 | 38 x 38 | 31 x 31 | 29 x 29 |
| `single-pad` | size = 22 | 38 x 38 | 34 x 34 | 27 x 27 | 25 x 25 |
| `single-pad` | size = 30 | 46 x 46 | 42 x 42 | 35 x 35 | 33 x 33 |
| `single-knob` | default | 31 x 31 | 27 x 27 | 22 x 22 | 20 x 20 |
| `single-knob` | size = 11 | 27 x 27 | 23 x 23 | 18 x 18 | 16 x 16 |
| `single-knob` | size = 22 | 38 x 38 | 34 x 34 | 29 x 29 | 27 x 27 |
| `single-knob` | size = 30 | 46 x 46 | 42 x 42 | 37 x 37 | 35 x 35 |
| `single-knob` | diameter = 6 | 31 x 31 | 27 x 27 | 22 x 22 | 20 x 20 |
| `single-knob` | diameter = 55 | 31 x 31 | 27 x 27 | 22 x 22 | 20 x 20 |
| `single-encoder` | default | 36 x 36 | 32 x 32 | 27 x 27 | 25 x 25 |
| `single-encoder` | size = 14 | 30 x 30 | 26 x 26 | 21 x 21 | 19 x 19 |
| `single-encoder` | size = 28 | 44 x 44 | 40 x 40 | 35 x 35 | 33 x 33 |
| `single-encoder` | diameter = 10 | 36 x 36 | 32 x 32 | 27 x 27 | 25 x 25 |
| `single-encoder` | diameter = 60 | 36 x 36 | 32 x 32 | 27 x 27 | 25 x 25 |
| `single-fader` | default | 32 x 94 | 28 x 90 | 22 x 84 | 20 x 82 |
| `single-fader` | travel = 30 | 32 x 64 | 28 x 60 | 22 x 54 | 20 x 52 |
| `single-fader` | travel = 45 | 32 x 79 | 28 x 75 | 22 x 69 | 20 x 67 |
| `single-fader` | travel = 100 | 32 x 134 | 28 x 130 | 22 x 124 | 20 x 122 |
| `single-fader` | orientation = horizontal | 94 x 32 | 90 x 28 | 84 x 22 | 82 x 20 |
| `single-switch` | default | 24 x 30 | 20 x 26 | 14 x 20 | 12 x 18 |
| `single-strip` | default | 116 x 25 | 112 x 21 | 105 x 14 | 103 x 12 |
| `single-strip` | length = 60 | 76 x 25 | 72 x 21 | 65 x 14 | 63 x 12 |
| `single-strip` | length = 140 | 156 x 25 | 152 x 21 | 145 x 14 | 143 x 12 |
| `single-strip` | orientation = vertical | 25 x 116 | 21 x 112 | 14 x 105 | 12 x 103 |
| `single-screen` | default | 117 x 82 | 113 x 78 | 106 x 71 | 104 x 69 |
| `single-screen` | size = 2 | 67 x 51 | 63 x 47 | 56 x 40 | 54 x 38 |
| `single-screen` | size = 5 | 132 x 92 | 128 x 88 | 121 x 81 | 119 x 79 |
| `single-screen` | size = 7 | 175 x 118 | 171 x 114 | 164 x 107 | 162 x 105 |
| `single-meter` | default | 21 x 73 | 17 x 67 | 10 x 59 | 8 x 53 |
| `single-meter` | segments = 5 | 21 x 48 | 17 x 42 | 10 x 34 | 8 x 28 |
| `single-meter` | segments = 12 | 21 x 83 | 17 x 77 | 10 x 69 | 8 x 63 |
| `single-meter` | segments = 15 | 21 x 98 | 17 x 92 | 10 x 84 | 8 x 78 |
| `single-meter` | segments = 24 | 21 x 143 | 17 x 137 | 10 x 129 | 8 x 123 |
| `single-meter` | orientation = horizontal | 66 x 28 | 62 x 22 | 55 x 14 | 53 x 8 |
| `single-meter` | pitch = 3 | 21 x 53 | 17 x 47 | 10 x 39 | 8 x 33 |
| `single-meter` | pitch = 7 | 21 x 93 | 17 x 87 | 10 x 79 | 8 x 73 |
| `platter` | default | 348 x 348 | 344 x 344 | 341 x 341 | 338 x 338 |
| `platter` | size = 10in | 296 x 299 | 292 x 295 | 289 x 290 | 286 x 288 |
| `platter` | size = 7in | 216 x 252 | 212 x 248 | 209 x 241 | 206 x 239 |
| `platter` | buttons = start-33-45-78 | 348 x 352 | 344 x 348 | 341 x 343 | 338 x 340 |
| `platter` | buttons = start | 348 x 348 | 344 x 344 | 341 x 341 | 338 x 338 |
| `platter` | buttons = none | 348 x 348 | 344 x 344 | 341 x 341 | 338 x 338 |
| `platter` | startShape = round | 348 x 348 | 344 x 344 | 341 x 341 | 338 x 338 |
| `platter` | diameter = 170 | 348 x 348 | 344 x 344 | 341 x 341 | 338 x 338 |
| `platter` | diameter = 340 | 348 x 348 | 344 x 344 | 341 x 341 | 338 x 338 |
| `tonearm` | default | 67 x 325 | 66 x 324 | 66 x 324 | 66 x 324 |
| `tonearm` | length = 150 | 55 x 223 | 54 x 222 | 54 x 222 | 54 x 222 |
| `tonearm` | length = 200 | 67 x 295 | 66 x 294 | 66 x 294 | 66 x 294 |
| `tonearm` | length = 250 | 67 x 345 | 66 x 344 | 66 x 344 | 66 x 344 |
| `knob-bank` | default | 115 x 59 | 102 x 52 | 88 x 44 | 80 x 40 |
| `knob-bank` | role = eq | 115 x 59 | 102 x 52 | 88 x 44 | 80 x 40 |
| `knob-bank` | role = filter | 115 x 59 | 102 x 52 | 88 x 44 | 80 x 40 |
| `knob-bank` | role = fx | 115 x 59 | 102 x 52 | 88 x 44 | 80 x 40 |
| `knob-bank` | role = channel-faders | 115 x 59 | 102 x 52 | 88 x 44 | 80 x 40 |
| `knob-bank` | size = mini | 91 x 47 | 78 x 40 | 64 x 32 | 56 x 28 |
| `knob-bank` | size = small | 99 x 51 | 86 x 44 | 72 x 36 | 64 x 32 |
| `knob-bank` | size = medium | 127 x 65 | 114 x 58 | 100 x 50 | 92 x 46 |
| `knob-bank` | size = large | 135 x 69 | 122 x 62 | 108 x 54 | 100 x 50 |
| `knob-bank` | size = xl | 167 x 85 | 154 x 78 | 140 x 70 | 132 x 66 |
| `knob-bank` | rows = 1 | 115 x 31 | 102 x 27 | 88 x 22 | 80 x 20 |
| `knob-bank` | rows = 8 | 115 x 227 | 102 x 202 | 88 x 176 | 80 x 160 |
| `knob-bank` | cols = 1 | 31 x 59 | 27 x 52 | 22 x 44 | 20 x 40 |
| `knob-bank` | cols = 16 | 451 x 59 | 402 x 52 | 352 x 44 | 320 x 40 |
| `encoder-bank` | default | 127 x 32 | 112 x 28 | 92 x 23 | 84 x 21 |
| `encoder-bank` | role = eq | 127 x 32 | 112 x 28 | 92 x 23 | 84 x 21 |
| `encoder-bank` | role = filter | 127 x 32 | 112 x 28 | 92 x 23 | 84 x 21 |
| `encoder-bank` | role = fx | 127 x 32 | 112 x 28 | 92 x 23 | 84 x 21 |
| `encoder-bank` | size = small | 111 x 28 | 96 x 24 | 76 x 19 | 68 x 17 |
| `encoder-bank` | size = large | 151 x 38 | 136 x 34 | 116 x 29 | 108 x 27 |
| `encoder-bank` | size = xl | 199 x 50 | 184 x 46 | 164 x 41 | 156 x 39 |
| `encoder-bank` | rows = 8 | 127 x 253 | 112 x 224 | 92 x 184 | 84 x 168 |
| `encoder-bank` | cols = 1 | 32 x 32 | 28 x 28 | 23 x 23 | 21 x 21 |
| `encoder-bank` | cols = 16 | 505 x 32 | 448 x 28 | 368 x 23 | 336 x 21 |
| `fader-bank` | default | 235 x 94 | 210 x 90 | 169 x 84 | 157 x 82 |
| `fader-bank` | role = channel-faders | 235 x 94 | 210 x 90 | 169 x 84 | 157 x 82 |
| `fader-bank` | role = fx | 235 x 94 | 210 x 90 | 169 x 84 | 157 x 82 |
| `fader-bank` | travel = 30 | 235 x 64 | 210 x 60 | 169 x 54 | 157 x 52 |
| `fader-bank` | travel = 45 | 235 x 79 | 210 x 75 | 169 x 69 | 157 x 67 |
| `fader-bank` | travel = 100 | 235 x 134 | 210 x 130 | 169 x 124 | 157 x 122 |
| `fader-bank` | orientation = horizontal | 94 x 235 | 90 x 210 | 84 x 169 | 82 x 157 |
| `fader-bank` | count = 1 | 32 x 94 | 28 x 90 | 22 x 84 | 20 x 82 |
| `fader-bank` | count = 16 | 467 x 94 | 418 x 90 | 337 x 84 | 313 x 82 |
| `fader-bank` | pitch = 18 | 162 x 94 | 154 x 90 | 148 x 84 | 146 x 82 |
| `fader-bank` | pitch = 60 | 543 x 94 | 448 x 90 | 288 x 84 | 223 x 82 |
| `button-grid` | default | 140 x 140 | 133 x 133 | 126 x 126 | 124 x 124 |
| `button-grid` | size = mini | 60 x 60 | 53 x 53 | 46 x 46 | 44 x 44 |
| `button-grid` | size = small | 72 x 72 | 65 x 65 | 58 x 58 | 56 x 56 |
| `button-grid` | size = medium | 88 x 88 | 81 x 81 | 74 x 74 | 72 x 72 |
| `button-grid` | size = large | 116 x 116 | 109 x 109 | 102 x 102 | 100 x 100 |
| `button-grid` | size = big-pad | 164 x 164 | 157 x 157 | 150 x 150 | 148 x 148 |
| `button-grid` | rows = 1 | 140 x 44 | 133 x 40 | 126 x 33 | 124 x 31 |
| `button-grid` | rows = 8 | 140 x 268 | 133 x 257 | 126 x 250 | 124 x 248 |
| `button-grid` | cols = 1 | 44 x 140 | 40 x 133 | 33 x 126 | 31 x 124 |
| `button-grid` | cols = 16 | 524 x 140 | 505 x 133 | 498 x 126 | 496 x 124 |
| `xy-pad` | default | 106 x 86 | 102 x 82 | 95 x 75 | 93 x 73 |
| `xy-pad` | size = small | 76 x 76 | 72 x 72 | 65 x 65 | 63 x 63 |
| `xy-pad` | size = large | 126 x 106 | 122 x 102 | 115 x 95 | 113 x 93 |
| `xy-pad` | size = wide | 146 x 86 | 142 x 82 | 135 x 75 | 133 x 73 |
| `text-display` | default | 69 x 27 | 65 x 23 | 58 x 16 | 56 x 14 |
| `text-display` | lines = 2 | 69 x 34 | 65 x 30 | 58 x 23 | 56 x 21 |
| `text-display` | width = 30 | 49 x 27 | 45 x 23 | 38 x 16 | 36 x 14 |
| `text-display` | width = 80 | 99 x 27 | 95 x 23 | 88 x 16 | 86 x 14 |
| `text-display` | shows = fx | 69 x 27 | 65 x 23 | 58 x 16 | 56 x 14 |
| `text-display` | shows = deck | 69 x 27 | 65 x 23 | 58 x 16 | 56 x 14 |
| `fx-paddles` | default | 86 x 49 | 72 x 43 | 45 x 36 | 37 x 30 |
| `fx-paddles` | count = 1 | 35 x 49 | 30 x 43 | 18 x 36 | 16 x 30 |
| `fx-paddles` | size = small | 88 x 43 | 72 x 37 | 41 x 30 | 32 x 24 |
| `fx-paddles` | size = large | 83 x 57 | 72 x 51 | 54 x 44 | 47 x 38 |
| `media-slot` | default | 41 x 29 | 36 x 24 | 30 x 17 | 27 x 11 |
| `media-slot` | media = sd | 53 x 27 | 48 x 22 | 42 x 11 | 39 x 9 |
| `media-slot` | count = 2 | 79 x 29 | 70 x 24 | 59 x 17 | 53 x 11 |
| `headphones` | default | 77 x 38 | 66 x 32 | 45 x 26 | 40 x 20 |
| `headphones` | layout = column | 42 x 70 | 36 x 60 | 22 x 48 | 20 x 40 |
| `headphones` | knobSize = pocket | 56 x 33 | 48 x 27 | 34 x 21 | 30 x 15 |
| `socket` | default | 45 x 36 | 39 x 30 | 31 x 23 | 28 x 17 |
| `socket` | kind = mic | 42 x 49 | 38 x 43 | 32 x 36 | 30 x 30 |
| `socket` | phonesPlug = 6.35 | 29 x 36 | 25 x 30 | 19 x 23 | 17 x 17 |
| `socket` | phonesPlug = 3.5 | 24 x 31 | 20 x 25 | 14 x 18 | 12 x 12 |
| `socket` | micPlug = xlr | 45 x 36 | 39 x 30 | 31 x 23 | 28 x 17 |
| `socket` | micPlug = jack | 45 x 36 | 39 x 30 | 31 x 23 | 28 x 17 |
