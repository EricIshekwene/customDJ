# Launchpad Pro [MK3]: build brief

Black square, 268 x 268 mm and 17.6 mm high, that stands on one orange rubber frame. The upright walls are 11.7 mm high; below them the case slants in at about 16 degrees over 14 mm down to the desk, with a small step at the seam, so it seems to float. The top is one flat face with a grid of 24.03 mm pitch, first place at x 25.88, y 24.39: 64 milky white pads in the middle, eight square keys on the left, right and rear side of them, two rows of half keys in front, a small Shift key in the rear left place, a gloss tile with the maker's sign in the rear right place and a flush Setup key at the front left. Pads and square keys are the same block (20.65 mm, 1.46 mm above the panel, 0.35 mm soft edges) in 22.0 mm openings; keys are black all over, only their words and signs light up. The four middle pads have one corner cut. The rear wall has USB-C and three 3.5 mm MIDI sockets, the left wall a lock slot; front and right wall are plain.

Body 268 x 268 mm, top face 16.13 mm above the desk. Read `parts.json` for every piece, `assembly.json` for where each goes, `images.json` for reference pictures.

## Start from

The sister units launchpad-x and launchpad-mini-mk3 are built the same way (one flat top, one pad grid, orange rubber below), but their pads and their case have other sizes and their keys have a lit edge: take the way of building, not the sizes. The sockets are in standard-parts.json (usb_c_receptacle, jack_3_5_plain_samesky_sj1_353, kensington_slot).

## New shapes

- Case edge: upright wall with a 0.5 mm rounded lower edge, then a rim that slants in; a dark groove 2.1 mm in from the edge all round with a 0.4 mm step down behind it, a slope, a flat ledge, and the last 2.7 mm are rubber.
- One square rubber frame, 17 mm wide, as the only foot.
- 107 openings with soft 0.3 mm rims in one top face; the black gap of 0.68 mm draws the whole grid.
- Middle pads with one corner cut at 45 degrees; the panel between them forms a small square standing on its tip.
- Keys that are black on all sides, with words left free in the paint.
- A key that is level with the panel (Setup).
- Gloss tile 0.3 mm below the panel with a bright bevelled edge.
- Gloss-black print and a sunk gloss square on matt black below: only roughness changes, not colour.

## Pieces

| piece | count | size (mm) | height | colour and finish | look at |
| --- | --- | --- | --- | --- | --- |
| Upper case: top face, four walls and the first 2 mm of the slanted rim (`case_shell`) | 1 | 268 pub x 268 pub | 12.16 photo ±0.2 | #38393d; very fine even grain, matt black; the rounded top edge shines as a thin light line, the slanted rim reflects the desk | [ANGR](https://cdn11.bigcommerce.com/s-itgb7ssiy1/images/stencil/2400x2400/products/206/1273/Launchpad-Pro-Angle-Right-2400-2400__08031.1773159738.png?c=1), [T85](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/14854085.jpg), [ANGL](https://cdn11.bigcommerce.com/s-itgb7ssiy1/images/stencil/2400x2400/products/206/1274/Launchpad-Pro-Angle-Left-2400-2400__12632.1773159738.png?c=1) |
| Lower case: slope, flat ledge and flat underside (`case_bottom`) | 1 | 263.34 photo ±0.15 x 263.34 photo ±0.15 | 2.92 photo ±0.15 | #303237; matt, the same grain as the case, dark grey to black | [BOTTOM](https://cdn11.bigcommerce.com/s-itgb7ssiy1/images/stencil/2400x2400/products/206/1277/Launchpad-Pro-Bottom-2400-2400__16514.1773159738.png?c=1), [T120](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/14854120.jpg), [USED_BOT](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/101107/IMG20261216133930.jpg) |
| Square orange rubber frame, the only foot (`rubber_foot`) | 1 | 245.35 photo ±0.1 x 245.35 photo ±0.1 | 1.05 photo ±0.1 | #f15828; matt, even, no grain or tread to be seen | [BOTTOM](https://cdn11.bigcommerce.com/s-itgb7ssiy1/images/stencil/2400x2400/products/206/1277/Launchpad-Pro-Bottom-2400-2400__16514.1773159738.png?c=1), [T120](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/14854120.jpg), [USED_BOT](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/101107/IMG20261216133930.jpg) |
| Gloss square with the maker's sign, underside (`gloss_field`) | 1 | 55.2 photo ±0.15 x 55.2 photo ±0.15 | 0.03 est ±0.02 | #08090c; high gloss black; the sign in it is matt | [BOTTOM](https://cdn11.bigcommerce.com/s-itgb7ssiy1/images/stencil/2400x2400/products/206/1277/Launchpad-Pro-Bottom-2400-2400__16514.1773159738.png?c=1), [T120](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/14854120.jpg), [U_BOT](https://i.ebayimg.com/images/g/FxYAAeSwcuZq3Swj/s-l1600.jpg) |
| Pad (`pad`) | 60 | 20.65 photo ±0.08 x 20.65 photo ±0.08 | 1.46 photo ±0.05 | #e2ebf3; milky, matt | [TOP](https://cdn11.bigcommerce.com/s-itgb7ssiy1/images/stencil/2400x2400/products/206/1276/Launchpad-Pro-Top-2400-2400__94636.1773159738.png?c=1), [T115](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/14854115.jpg), [T90](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/14854090.jpg) |
| Middle pad with one cut corner (`pad_centre`) | 4 | 20.65 photo ±0.08 x 20.65 photo ±0.08 | 1.46 photo ±0.05 | #e2ebf3; milky, matt | [TOP](https://cdn11.bigcommerce.com/s-itgb7ssiy1/images/stencil/2400x2400/products/206/1276/Launchpad-Pro-Top-2400-2400__94636.1773159738.png?c=1), [T115](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/14854115.jpg), [T85](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/14854085.jpg) |
| Square key (`key_square`) | 24 | 20.65 photo ±0.08 x 20.65 photo ±0.08 | 1.46 photo ±0.05 | #2d3034; satin black, very fine grain, a little darker and smoother than the case | [TOP](https://cdn11.bigcommerce.com/s-itgb7ssiy1/images/stencil/2400x2400/products/206/1276/Launchpad-Pro-Top-2400-2400__94636.1773159738.png?c=1), [T115](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/14854115.jpg), [T85](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/14854085.jpg) |
| Half key (`key_half`) | 16 | 20.65 photo ±0.08 x 10.08 photo ±0.08 | 1.46 photo ±0.05 | #2b3134; satin black, very fine grain, a little darker and smoother than the case | [TOP](https://cdn11.bigcommerce.com/s-itgb7ssiy1/images/stencil/2400x2400/products/206/1276/Launchpad-Pro-Top-2400-2400__94636.1773159738.png?c=1), [T115](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/14854115.jpg), [T130](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/14854130.jpg) |
| Shift key (`key_shift`) | 1 | 10.1 photo ±0.08 x 10.1 photo ±0.08 | 1.46 photo ±0.05 | #2d3034; satin black, very fine grain, a little darker and smoother than the case | [TOP](https://cdn11.bigcommerce.com/s-itgb7ssiy1/images/stencil/2400x2400/products/206/1276/Launchpad-Pro-Top-2400-2400__94636.1773159738.png?c=1), [T115](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/14854115.jpg), [T110](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/14854110.jpg) |
| Setup key, level with the panel (`key_setup`) | 1 | 10.05 photo ±0.08 x 10.1 photo ±0.08 | 0.02 est ±0.05 | #353a3d; satin black, like the case | [TOP](https://cdn11.bigcommerce.com/s-itgb7ssiy1/images/stencil/2400x2400/products/206/1276/Launchpad-Pro-Top-2400-2400__94636.1773159738.png?c=1), [T115](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/14854115.jpg), [T90](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/14854090.jpg) |
| Gloss tile with the maker's sign (a light, not a key) (`logo_tile`) | 1 | 21.05 photo ±0.1 x 21.05 photo ±0.1 | 1.5 est ±1 | #121214; high gloss, bright line on the bevelled edge | [TOP](https://cdn11.bigcommerce.com/s-itgb7ssiy1/images/stencil/2400x2400/products/206/1276/Launchpad-Pro-Top-2400-2400__94636.1773159738.png?c=1), [T115](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/14854115.jpg), [T85](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/14854085.jpg) |
| USB-C socket (`usb_c`) | 1 | 8.34 3p x 2.56 3p |  | #2a2a2d; dark; the edge of the shell and the contacts catch the light | [REAR](https://cdn11.bigcommerce.com/s-itgb7ssiy1/images/stencil/2400x2400/products/206/1271/Launchpad-Pro-Rear-2400-2400__86409.1773159738.png?c=1), [T125](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/14854125.jpg), [T110](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/14854110.jpg) |
| MIDI socket, 3.5 mm TRS (`midi_jack`) | 3 | 4.1 photo ±0.1 dia |  | #1b1c1e; dark, one thin bright ring | [REAR](https://cdn11.bigcommerce.com/s-itgb7ssiy1/images/stencil/2400x2400/products/206/1271/Launchpad-Pro-Rear-2400-2400__86409.1773159738.png?c=1), [T125](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/14854125.jpg), [T110](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/14854110.jpg) |
| Kensington lock slot (`lock_slot`) | 1 | 7.1 photo ±0.1 x 3.1 photo ±0.1 |  | #151517; matt | [ANGL](https://cdn11.bigcommerce.com/s-itgb7ssiy1/images/stencil/2400x2400/products/206/1274/Launchpad-Pro-Angle-Left-2400-2400__12632.1773159738.png?c=1), [T110](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/14854110.jpg), [T90](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/14854090.jpg) |

## How each piece is built

- **Upper case: top face, four walls and the first 2 mm of the slanted rim**: Rounded square 268 mm wide at z 4.8, walls leaning in by 1.6 degrees up to z 16.13, top edge rounded 0.5 mm. Cut the 107 openings through the top (grid 24.027 x 24.034 mm), round their rims 0.3 mm. Lower edge of the walls rounded 0.5 mm, then the rim slanting in to z 3.97 at 1.6 mm from the edge, flat to 1.95 mm, then the upright side of the groove. Cut the 10.3 mm recess into the inner side of the rim below the USB socket. Hollow it, 2 mm walls. Cut USB-C, three round holes (rear) and the lock slot (left).
- **Lower case: slope, flat ledge and flat underside**: Square 263.34 mm wide at the seam; its upright side shows 0.41 mm below the rim of the upper case; 0.45 mm rounding. Slope at 16.8 degrees down to a flat ledge 10.62 mm in from the edge of the unit. Cut the square channel for the rubber and the shallow square field for the sign. Print the marks as gloss black on the matt colour (roughness, not colour, makes them visible).
- **Square orange rubber frame, the only foot**: Extrude the square frame. Slant the lower outer edge by 2.67 mm over 0.8 mm, leave 0.25 mm upright below the case.
- **Gloss square with the maker's sign, underside**: Rounded square, black, roughness 0.05; no sign.
- **Pad**: Rounded square block, upright sides, 0.35 mm soft top edge. Give it subsurface scattering and one small light under the middle; the falloff table is in light_states.
- **Middle pad with one cut corner**: As the plain pad, then cut one corner at 45 degrees, 11.74 mm from the middle. Turn it so that the cut faces the middle of the field.
- **Square key**: Block as the plain pad, black. Words and signs as thin emitting shapes level with the top.
- **Half key**: As the square key, 10.08 mm deep.
- **Shift key**: As the square key, 10.1 mm wide and deep.
- **Setup key, level with the panel**: Block 10.05 x 10.1 mm, top level with the panel, 0.2 mm soft edge. Word printed in grey.
- **Gloss tile with the maker's sign (a light, not a key)**: Square plate 21.05 mm, top 0.3 mm below the panel, 0.25 mm bevel, roughness 0.05. Lit square 15.15 x 15.1 mm with 1.2 mm corners; no sign.
- **USB-C socket**: Opening 8.9 x 3.07 mm with round ends in the wall. Shell as a flat tube with round ends 1 mm behind the wall, tongue 6.1 x 0.7 mm.
- **MIDI socket, 3.5 mm TRS**: Hole 4.1 mm in the wall. Nose 2 mm behind it, bore 3.6 mm, thin bright ring.
- **Kensington lock slot**: Cut 7.1 x 3.1 mm with 0.6 mm corners through the wall; dark floor behind it.

## What each control does

- Session: pads start and stop the clips of the software; pulsing green = playing, pulsing red = recording. The right column starts whole rows.
- Note and Chord: pads play notes, scales, drums and chords with velocity and pressure; the arrows change octave and key.
- Custom: eight modes of one's own, chosen with the track keys.
- Sequencer: 4 tracks of 32 steps; the right column switches between Patterns, Steps, Pattern Settings, Velocity, Probability, Mutation and Micro Step; Print to Clip writes the pattern into the software. Projects opens saved work.
- Track control keys (front row): decide what the track keys behind them do (Record Arm, Mute, Solo, Stop Clip) or turn the pads into eight faders (Volume, Pan, Sends, Device).
- Shift: calls the small words on the keys (Save, Double, Record Quantise, Capture MIDI, Undo, Redo, Click, Tap, Tempo, Swing).
- Clear, Duplicate, Quantise, Fixed Length, Play, Record: work on clips, steps and patterns.
- Setup, held down: settings; it is level with the panel so that it is not pressed by mistake.
- Maker's sign: a light only, no key.
- Rear: USB-C for power and data; MIDI Out 2/Thru, Out 1 and In as 3.5 mm sockets (adapters to DIN are in the box). Left: lock slot.

## Leave blank

- Maker and partner logos (`brand_mark` zones).
