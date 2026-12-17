# Flagship override files (hand-laid units)

One JSON file per unit: `tools/library/flagships/controllers/<library id>.json` (FLAGSHIP-A: controllers and
all-in-ones) or `tools/library/flagships/other/<library id>.json` (FLAGSHIP-B: mixers, players, turntables, pad and
add-on units). When the file exists and passes the checker, it REPLACES the converter's result for that unit; the
library entry is marked `fidelity: 'detailed'` and `handLaid: true`. A file that fails the checker is ignored (the
converter's own result stays) and is named in session/LIBRARY-COVERAGE.md.

`<library id>` is the `id` in `/mnt/project-files/gear-builder/controller-library/controllers.json`, for example
`pioneer-dj-ddj-flx10`. A wrong id makes the checker list the closest ids.

## The three commands

```
node tools/library/topview.mjs <id> --starter     # the unit as the converter builds it today: picture + a starter file
node tools/library/check-flagship.mjs <id>        # validate + build YOUR file, print problems, draw the top view
node tools/library/check-flagship.mjs <id> --no-png   # the same without the PNG (faster, no browser)
```

- `topview.mjs` writes `tools/library/topviews/<id>.svg`, `.png`, `.txt` and, with `--starter`,
  `tools/library/topviews/<id>.starter.json`: a complete flagship file with the converter's parts, params, body,
  look and system. Copy it into your folder and move the parts. This is the quickest way to start a unit.
- `check-flagship.mjs` reads your file, builds it with exactly your positions (no auto-arrange, no fixes) and prints:
  format problems (unknown part type, unknown param, value out of range), a table of every part with its footprint
  (`w` x `d` in mm, so you can do the arithmetic), overlapping pairs with the shared mm, parts outside the body with
  how many mm, every engine issue with its severity, the part count and the price estimate. `RESULT: PASS` (exit
  code 0) means: format ok, no overlap, nothing outside, zero engine errors. Warnings and suggestions do not fail it.
- Pictures: `tools/library/flagships/out/<id>.svg` and `<id>.png`. 1 SVG unit = 1 mm (the PNG is 2 px per mm).
  Back edge at the top, front edge (the DJ) at the bottom, rulers every 50 mm. Controls are drawn at their real
  sizes from the resolved primitives; each part's footprint is a dashed outline with `index type dN chN`; the index
  is the position in your `parts` list and the row in the table. Red = overlapping or outside the body.
- Each run takes about 2 seconds (4 with the PNG). Runs for different ids can go at the same time.

## Schema

```jsonc
{
  "id": "pioneer-dj-djm-250mk2",      // required, equals the file name
  "base": "mixer",                    // optional: controller | player | mixer | turntable | addon (default: the library's)
  "body": {                           // required. All sizes in mm
    "width": 230, "depth": 320,       // the faceplate: left to right, back to front. Use the real published size
    "height": 88,                     // BODY SHELL ONLY: published height minus knobs/jogs (12 to 25 mm) and feet (3 to 6 mm)
    "corner": 4,                      // corner radius seen from above, 0 to 60
    "material": "steel",              // abs | polycarbonate | aluminum | steel   (the body tub)
    "finish": "matte",                // matte | satin | gloss | brushed | anodized
    "color": "#1b1b1e",               // body colour. Black plastic is dark grey (#18181b to #26262a), never #000000
    "faceColor": "#202023",           // the top panel
    "faceMaterial": "aluminum", "faceFinish": "matte",
    "sideCheeks": "none",             // optional: none | wood | aluminum | color, with "cheekColor"
    "tilt": 0,                        // optional: degrees the top slopes up toward the back, 0 to 20
    "rearRise": 0, "rearRiseDepth": 0 // optional: any other body field of app/src/core/catalog/SPACING.md ("Body fields":
                                      // rearRise, rearRiseDepth, rearRiseShape, trayColor, trayInset, feetHeight) is passed through as given
  },
  "look": {                           // optional patch of the build's look
    "accent": "#ff8a1f",              // the unit's LED / accent colour
    "capColor": "#1b1b1d", "buttonColor": "#26262a", "padColor": "#2a2a2e", "legendColor": "#d0d0d4",
    "legends": true, "glow": 0.8
  },
  "system": { "audio": "4-in-4-out", "power": "internal-psu", "masterOut": ["xlr", "rca"] },   // optional SystemSpec patch (see READY.md)
  "parts": [                          // required, 1 to 80 parts
    { "type": "channel-strip", "channel": 1, "params": { "travel": "45", "spacing": "compact" }, "x": 62, "y": 8 },
    { "type": "crossfader", "params": {}, "x": 60, "y": 286, "rot": 0, "note": "free text, ignored" }
  ],
  "notes": "where the layout came from; ignored by the pipeline"
}
```

A complete small file that passes the checker: `tools/library/flagships/example/pioneer-dj-djm-250mk2.json`
(the `example/` folder is checked by the checker but never merged into the library).

### Coordinates

- Origin: the **top-left corner of the faceplate seen from above = the back-left corner of the unit**.
  `x` grows to the right, `y` grows toward the DJ (front edge = `body.depth`).
- `x`, `y` are the **top-left corner of the part's footprint** in mm (not its centre). The footprint is the part's
  own `w` x `d` box including its padding and legends; the checker table prints it for the params you chose.
- Footprints may touch (share an edge) but not overlap, and must stay inside `0..width` and `0..depth`. There is no
  minimum gap and no edge margin in a hand-laid file.
- `rot`: 0, 90, 180 or 270 degrees. 90 and 270 swap `w` and `d` of the footprint; `x`, `y` stay the top-left corner
  of the rotated box. Most parts read correctly only at 0; rotate faders (`tempo`, `single-fader`, banks) and
  screens when the real unit has them sideways. `tempo` also has `orientation: 'horizontal'`.
- Keep positions to whole or half mm.

### Decks and channels

- Parts with scope **deck** (`jog`, `transport`, `tempo`, `pads`, `hotcues`, `loop`, `stems`, `deck-display`, `search`,
  `deck-select`, `platter`, `tonearm`) need `"deck"`: 1 = the left deck, 2 = the right deck, 3 and 4 only when the unit has
  four physical decks (otherwise use `deck-select` on decks 1 and 2). At most 6. A turntable or a single player uses
  `deck: 1`. Each deck that has parts needs a play button (`transport`) on a controller.
- Parts with scope **channel** (`channel-strip`) need `"channel"`: 1 is the leftmost strip, counting to the right, at
  most 8. (Real mixers label them 3-1-2-4; we number by position.)
- Every other part (crossfader, master, mic, fx-unit, browse, screens, banks, singles) takes neither.

### Mirroring a deck

`"mirrored": true` flips the part's own layout left to right (the jog's side controls, the tempo fader's buttons, the
transport order). Pads, banks, `deck-display`, `browse` and `xy-pad` never flip (pad 1 stays top-left).

- **Mirrored right deck** (most club-style controllers have the pitch fader on the outside of both decks): for each
  left-deck part at `x` with footprint width `w`, add the deck 2 part at `x2 = body.width - x - w`, same `y`, with
  `"mirrored": true`.
- **Same-way decks** (battle and turntable-style layouts, players side by side: pitch fader on the right of both
  decks): copy the part to `x2 = x + offset` (offset = distance between the deck origins), no `mirrored`.

## Which parts and params exist

- All part types, every param, allowed values and defaults: `app/src/core/catalog/extra/READY.md` (section "Every part in
  the catalog"). Types: jog, transport, tempo, pads, hotcues, loop, stems, deck-display, search, deck-select,
  channel-strip, crossfader, master, mic, master-meter, fx-unit, browse, main-display, single-button, single-pad,
  single-knob, single-encoder, single-fader, single-switch, single-strip, single-screen, single-meter, platter,
  tonearm, knob-bank, encoder-bank, fader-bank, button-grid, xy-pad.
- Tighter footprints: `app/src/core/catalog/SPACING.md` (written by FIT this round, when it appears). Every part takes
  `"spacing": "roomy" | "standard" | "compact" | "tight"`; compact and tight shrink only padding, gaps and label room,
  control sizes stay real. Use `compact` or `tight` to fit the real body size; re-run the checker to read the new
  footprint.
- Only params that exist are accepted (the checker names the valid keys). `pads.grid` accepts any `RxC` up to 8x16.
- What the catalog cannot express (list it in your file's `notes`, LIBRARY2 collects these for the catalog): see the
  "Not expressible today" paragraph of READY.md.

## What the pipeline does with the file

`node tools/library/convert.mjs` reads every file in `controllers/` and `other/`, validates it with the same code as
the checker and stores the parts with their positions in `app/src/core/library/data.json` (`x.hl`). `buildFromLibrary(id)`
then returns exactly your layout in your body, named "<model> style", with `inspiredBy` set. The library test builds
every flagship and fails on an overlap, a part outside the body or an engine error. Brand names never go into part
params, engravings or names.
