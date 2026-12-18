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
  code 0) means: format ok, no controls colliding, nothing outside the faceplate or its wall, zero engine errors. Warnings and suggestions do not fail it.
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
    "sections": [                     // optional, at most 12: faceplate panels with a seam along their borders (core/BODY.md).
      { "id": "deck-l", "x": 0, "y": 0, "w": 80, "h": 320 },                    // mm from the faceplate's top-left
      { "id": "faders", "x": 80, "y": 200, "w": 150, "h": 120, "drop": 2, "color": "#1f1f22", "finish": "matte" }   // drop: + recessed, - raised, -20 to 20
    ],
    "endCaps": "none",                // optional: none | rails | handles (black rails or handles on the two ends)
    "feet": "round", "feetHeight": 6, // optional: round | wedge | tall, and 0 to 30 mm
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
    { "type": "crossfader", "params": {}, "x": 60, "y": 286, "rot": 0, "note": "free text, ignored" },
    { "type": "single-knob", "face": "front", "params": { "function": "phones", "size": "11", "spacing": "tight" }, "x": 180, "y": 20 }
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

### Parts on the front and rear walls (`face`)

`"face": "front"` or `"rear"` puts a part on that wall (default `"top"`). There `x` is mm from the body's LEFT edge
as the DJ sees it (also on the rear wall: x never flips) and `y` is mm DOWN from the top edge of the wall, to the
top-left of the part's footprint; `rot` stays 0. Only parts whose catalog entry allows the wall: today `single-knob`,
`single-button`, `single-switch`, `mic`, `headphones`, `text-display` on the front, `media-slot` on front or rear
(READY.md, "Front and rear walls"). Sockets are not parts: they come from `system`. A wall part must stay inside the
wall's usable band (2 mm in from the top and the ends); the checker says by how much it sticks out. Use
`layout: 'row'`, `knobSize: 'pocket'` and `spacing: 'tight'` on a low front lip.

### What counts as an overlap (round 8)

Two parts overlap when their CONTROLS collide: the checker uses the engine's own footprint test
(`controlsCollide` in app/src/core/rules/fit.ts: a circle for round controls, a rectangle for the rest, 1 mm kept
between them), not the parts' rectangles. So a key may sit in the corner of a platter's square, a meter may stand
between the columns of a knob bank and a lit pill may lie inside a fader bank's rectangle, exactly as on real gear.
The checker lists such pairs as "Tucked" (allowed). Parts on a wall are flat: any shared area there is an overlap.
A build holds 80 parts: merge equal keys into a `button-grid`, equal knobs into a `knob-bank`.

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

## From a measured dossier (the path for every new unit)

A device dossier (`/mnt/project-files/gear-builder/device-dossiers/<id>/`, schema in `SCHEMA.md` there) holds every
control of a unit measured in mm. One command turns it into a flagship file:

```
node tools/library/flagships/gen-from-dossier.cjs /mnt/project-files/gear-builder/device-dossiers/<id> [--id <library id>] [--dry]
node tools/library/check-flagship.mjs <library id>
node tools/compare/compare.cjs <library id> <the dossier's straight top photo> --file tools/library/flagships/controllers/<id>.json --top-body x0,y0,x1,y1
```

(dev server on :5190; `--dry` prints the report and writes nothing; `--ban a,b` adds words that must never be printed).
The dossier is data: only numbers, types, colours and printed words are read. Its `raw/` photos, manuals and logos
stay where they are; the comparison picture goes to `session/ref-photos/<id>/compare-top.png`, which git ignores.

What the generator does:

| step | from the dossier | to the flagship file |
|---|---|---|
| frame | top controls: centre x, y in mm from the rear-left corner of the top face | the same corner is our origin; each part is placed by anchor (the engine says where the control lies inside the part), so x, y of the part = measured centre minus that offset, to half a mm |
| body | `body.measured` top face width and depth, chassis height, feet, end caps, `materials` colours | `body` width, depth, shell height, `feetHeight` (30 mm at most), `endCaps: 'rails'`, colours |
| panels | `body.modules` rectangles, `removable_plate`, `raised_inset` | `body.sections` (plates recessed 1 mm unless the dossier says, insets raised 0.6 mm, 12 at most, largest first) |
| jog, pitch fader, crossfader | `jog_wheel`, `pitch_fader`, `crossfader` | `jog` (diameter, height, centre display share, colours), `tempo`, `crossfader` (travel, cap colour) |
| pad block | `performance_pad` on a grid, the row of keys above it, the display window between | one `pads` part: grid, pad size and shape, gaps, `modeRow`, `displayStrip`, `stripText` |
| transport | keys named play, cue, sync in one column | `transport` `square-stack` (else `single-start`) |
| faders | `channel_fader` in a row, a key above each | `fader-bank` `role: 'channel-faders'` with `buttons: 'above'` |
| knobs | equal knobs on a regular grid; level / high / mid / low rows | `knob-bank` (an EQ grid gets `role: 'eq'`), lit-ring knobs an `encoder-bank`; the rest `single-knob` |
| keys | equal keys in a row, column or grid | `button-grid` with `keyColors`, `legendText`, `legendText2`; the rest `single-button` with `legend`, `legend2` |
| other | `encoder`, `rotary_switch`, `switch`, `joystick`, `paddle_lever`, `display`, `led_meter` | `single-encoder`, `single-switch`, `fx-paddles`, `text-display` or `single-screen`, `single-meter` / `master-meter` |
| front wall | `front_panel.controls`: x from the left, z up from the desk | knobs, switches and keys with `face: 'front'`, y = wall top minus z; sockets go to `system.headphones` |
| rear wall | `io` | `system` (master, booth, mic, line, phono, USB, power); rear switches cannot be said yet |

After placing, the gaps of every bank, grid, pad block, transport stack and paddle pair are tuned against the engine
until the second control of the block lies on its measured spot (the run prints the largest leftover error).
Settings the catalog does not have (yet) are taken out and listed, so the same run picks them up when they land.
A build holds 80 parts and 12 panels: what does not fit is left out smallest first and listed under LEFT OUT.
Brand marks are skipped; a printed word that holds the maker's or a software partner's name is dropped.
The file's `notes` say it is generated: edit the dossier or the generator, never the JSON.

`tools/library/flagships/apply-blocks.cjs [id ...]` is the small brother for units laid out by hand before round 7:
it adds panels with seams in the clear strips between decks and mixer, feet, jog centre and platter settings and a
few front-wall parts from a table in the script, and never moves an existing part.

## What the pipeline does with the file

`node tools/library/convert.mjs` reads every file in `controllers/` and `other/`, validates it with the same code as
the checker and stores the parts with their positions in `app/src/core/library/data.json` (`x.hl`). `buildFromLibrary(id)`
then returns exactly your layout in your body (panels, end caps, feet and wall parts included), named "<model> style", with `inspiredBy` set. The library test builds
every flagship and fails on an overlap, a part outside the body or an engine error. Brand names never go into part
params, engravings or names.
