# Launchpad X: build brief

Black square, 241 x 241 mm and 17.9 mm high (the maker says 17.5), that stands on one orange rubber frame. The upright walls are 11.5 mm high; below them the case slants in at 17.3 degrees over 11 mm down to the flat underside, so it seems to float. The top is one flat face with a single 9 x 9 grid of 24.0594 mm pitch, centred on the case, first place at x 24.262, y 24.262: 64 milky white pads, 8 keys in the rear row, 8 keys in the right column, and in the rear right place a gloss tile with the maker's sign. Pads and keys are the same square block (20.65 mm, 1.74 mm above the panel) in 21.77 mm openings; pads have soft edges, keys a black print that leaves a thin light edge, the sides and the signs free. Four middle pads have one corner cut, eight pads carry a tiny dot. The rear wall has USB-C, a padlock sign and a lock slot; front, left and right wall are plain.

Body 241 x 241 mm, top face 16.15 mm above the desk. Read `parts.json` for every piece, `assembly.json` for where each goes, `images.json` for reference pictures.

## Start from

The sister units launchpad-mini-mk3 (same kind of keys, dots, rear wall) and launchpad-pro-mk3 (same pads, same tile, same slanted case) are built the same way: take the way of building, not the sizes. The sockets are in standard-parts.json (usb_c_receptacle, kensington_slot).

## New shapes

- Case edge: upright wall, then a rim that slants in at 17.3 degrees to a flat underside, with one dark seam 1.65 mm in from the edge all round.
- One square rubber frame, 16.9 mm wide, as the only foot, its edge slanted like the case.
- Middle pads with one corner cut at 45 degrees; the panel between them forms a small square standing on its tip.
- Keys whose black print floats on a glowing body: light edge 0.65 mm all round, thick light sides.
- Gloss tile 0.38 mm below the panel with a light square 15.17 mm.
- Gloss-black print on matt black below: only roughness changes, not colour.

## Pieces

| piece | count | size (mm) | height | colour and finish | look at |
| --- | --- | --- | --- | --- | --- |
| Upper case: top face, four walls and the first 1.65 mm of the slanted rim (`case_shell`) | 1 | 241 pub x 241 pub | 12.26 photo ±0.1 | #2a2a2e; very fine even grain, matt black; the top edge shines as a thin light line, the slanted rim reflects the desk | [RIGHT](https://cdn11.bigcommerce.com/s-itgb7ssiy1/images/stencil/original/products/204/1251/Launchpad-X-Angle-Right-2400-2400__83536.1773159031.png?c=1), [T_FR](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/14539568.jpg), [LEFT](https://cdn11.bigcommerce.com/s-itgb7ssiy1/images/stencil/original/products/204/1270/Launchpad-X-Angle-Left-2400-2400__98878.1773159031.png?c=1) |
| Lower case: slanted rim and flat underside (`case_bottom`) | 1 | 236.8 photo ±0.1 x 236.8 photo ±0.1 | 2.8 photo ±0.1 | #242328; matt, the same grain as the case, dark grey | [BOTTOM](https://cdn11.bigcommerce.com/s-itgb7ssiy1/images/stencil/original/products/204/1255/Launchpad-X-Bottom-2400-2400__98412.1773159031.png?c=1), [T_BOT](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/14539463.jpg), [U3_BOT](https://auctions.c.yimg.jp/images.auctions.yahoo.co.jp/image/dr000/auc0210/user/e00db25f876fdd939fb0fc6f42e66998c84d5253b975550f7432e57e4bd277a7/i-img1200x802-17915183401531mpj47o54721.jpg) |
| Square orange rubber frame, the only foot (`rubber_foot`) | 1 | 218.04 photo ±0.3 x 218.04 photo ±0.3 | 0.95 est ±0.4 | #eb441a; matt, even, no grain or tread to be seen | [BOTTOM](https://cdn11.bigcommerce.com/s-itgb7ssiy1/images/stencil/original/products/204/1255/Launchpad-X-Bottom-2400-2400__98412.1773159031.png?c=1), [T_BOT](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/14539463.jpg), [U2_RIM](https://auctions.c.yimg.jp/images.auctions.yahoo.co.jp/image/dr000/auc0210/user/34d8e2b2484dc352c38cc5926de6bfed14a7d94c91c44aaafe61901742bf3188/i-img1200x1200-17930822136674pejvqh1658.jpg) |
| Gloss square with the maker's sign, underside (`gloss_field`) | 1 | 55.6 photo ±0.2 x 55.6 photo ±0.2 | 0.03 est ±0.02 | #050507; high gloss black; the sign in it is matt | [BOTTOM](https://cdn11.bigcommerce.com/s-itgb7ssiy1/images/stencil/original/products/204/1255/Launchpad-X-Bottom-2400-2400__98412.1773159031.png?c=1), [T_BOT](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/14539463.jpg), [U3_GLOSS](https://auctions.c.yimg.jp/images.auctions.yahoo.co.jp/image/dr000/auc0210/user/e00db25f876fdd939fb0fc6f42e66998c84d5253b975550f7432e57e4bd277a7/i-img1200x802-17915183430790e7xeib13171.jpg) |
| Pad (`pad`) | 52 | 20.65 photo ±0.05 x 20.65 photo ±0.05 | 1.74 photo ±0.06 | #e4e6e0; milky, matt, slightly warm white | [TOP](https://cdn11.bigcommerce.com/s-itgb7ssiy1/images/stencil/original/products/204/1253/Launchpad-X-Top-2400-2400__28614.1773158733.png?c=1), [T_TOP](https://assets-sb.thomann.de/f/49568/6912x6901/91c1982d41/tps_1281_475238_october85794_475238.jpg), [T_FL](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/14539473.jpg) |
| Pad with a small dot to feel (`pad_dot`) | 8 | 20.65 photo ±0.05 x 20.65 photo ±0.05 | 1.74 photo ±0.06 | #e4e6e0; milky, matt, slightly warm white | [T_TOP](https://assets-sb.thomann.de/f/49568/6912x6901/91c1982d41/tps_1281_475238_october85794_475238.jpg), [T_TOP3](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/14539513.jpg), [U5_ROW](https://auctions.c.yimg.jp/images.auctions.yahoo.co.jp/image/dr000/auc0207/user/148b4aa9aa4ce764c7a994534e734ca60077297821fc662b8117b39e17482ca0/i-img1200x1200-178299015877738cgsgw35.jpg) |
| Middle pad with one cut corner (`pad_centre`) | 4 | 20.65 photo ±0.05 x 20.65 photo ±0.05 | 1.74 photo ±0.06 | #e4e6e0; milky, matt, slightly warm white | [TOP](https://cdn11.bigcommerce.com/s-itgb7ssiy1/images/stencil/original/products/204/1253/Launchpad-X-Top-2400-2400__28614.1773158733.png?c=1), [T_TOP](https://assets-sb.thomann.de/f/49568/6912x6901/91c1982d41/tps_1281_475238_october85794_475238.jpg), [HERO](https://cdn11.bigcommerce.com/s-itgb7ssiy1/images/stencil/original/products/204/1254/Launchpad-X-Elevated-Front-2400-2400__60381.1773159031.png?c=1) |
| Square key with black printed top (`key`) | 16 | 20.65 photo ±0.05 x 20.65 photo ±0.05 | 1.74 photo ±0.06 | #1f1e21; print satin black, a little darker and smoother than the case; fine scratches show on used units | [TOP](https://cdn11.bigcommerce.com/s-itgb7ssiy1/images/stencil/original/products/204/1253/Launchpad-X-Top-2400-2400__28614.1773158733.png?c=1), [T_TOP](https://assets-sb.thomann.de/f/49568/6912x6901/91c1982d41/tps_1281_475238_october85794_475238.jpg), [HERO](https://cdn11.bigcommerce.com/s-itgb7ssiy1/images/stencil/original/products/204/1254/Launchpad-X-Elevated-Front-2400-2400__60381.1773159031.png?c=1) |
| Gloss tile with the maker's sign (a light, not a key) (`logo_tile`) | 1 | 21.1 photo ±0.1 x 21.1 photo ±0.1 | 1.5 est ±1 | #0b0b0e; high gloss black that mirrors the room, thin bright line on the edge | [TOP](https://cdn11.bigcommerce.com/s-itgb7ssiy1/images/stencil/original/products/204/1253/Launchpad-X-Top-2400-2400__28614.1773158733.png?c=1), [T_TOP](https://assets-sb.thomann.de/f/49568/6912x6901/91c1982d41/tps_1281_475238_october85794_475238.jpg), [HERO](https://cdn11.bigcommerce.com/s-itgb7ssiy1/images/stencil/original/products/204/1254/Launchpad-X-Elevated-Front-2400-2400__60381.1773159031.png?c=1) |
| USB-C socket (`usb_c`) | 1 | 8.34 3p x 2.56 3p |  | #2a2a2d; dark; the edge of the shell and the contacts catch the light | [REAR](https://cdn11.bigcommerce.com/s-itgb7ssiy1/images/stencil/original/products/204/1249/Launchpad-X-Rear-2400-2400__10941.1773159031.png?c=1), [T_REAR](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/14539453.jpg), [REARHI](https://cdn11.bigcommerce.com/s-itgb7ssiy1/images/stencil/original/products/204/1252/Launchpad-X-Elevated-Rear-2400-2400__25638.1773159031.png?c=1) |
| Kensington lock slot (`lock_slot`) | 1 | 7.07 photo ±0.05 x 3.15 photo ±0.05 |  | #151417; matt | [REAR](https://cdn11.bigcommerce.com/s-itgb7ssiy1/images/stencil/original/products/204/1249/Launchpad-X-Rear-2400-2400__10941.1773159031.png?c=1), [T_REAR](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/14539453.jpg), [REARHI](https://cdn11.bigcommerce.com/s-itgb7ssiy1/images/stencil/original/products/204/1252/Launchpad-X-Elevated-Rear-2400-2400__25638.1773159031.png?c=1) |
| USB-C to USB-A cable (loose, in the box) (`usb_cable`) | 1 | 10.7 photo ±0.8 x 23.6 photo ±1.2 | 6.5 est ±1 | #17181a; satin; a small raised maker mark on the plug (leave blank) | [U2_BOX](https://auctions.c.yimg.jp/images.auctions.yahoo.co.jp/image/dr000/auc0210/user/34d8e2b2484dc352c38cc5926de6bfed14a7d94c91c44aaafe61901742bf3188/i-img1200x1200-17930822134372uu4pi41658.jpg), [U5_CABLE](https://auctions.c.yimg.jp/images.auctions.yahoo.co.jp/image/dr000/auc0207/user/148b4aa9aa4ce764c7a994534e734ca60077297821fc662b8117b39e17482ca0/i-img1200x1200-1782990159068764dgps35.jpg), [DESK](https://cdm.link/app/uploads/2019/10/lpx-makeityours-desk-1086-780-1024x735.png) |

## How each piece is built

- **Upper case: top face, four walls and the first 1.65 mm of the slanted rim**: Rounded square 241 mm wide at z 4.62, walls leaning in by 1.2 degrees up to z 16.15, top edge rounded 0.3 mm. Cut the 9 x 9 openings (21.77 mm, corner 0.72 mm, pitch 24.0594 mm); cut the inner corner of the four middle ones at 45 degrees; round their rims 0.25 mm. Cut the lower side: edge rounded 0.3 mm, slanted rim at 17.3 degrees, upright cut 1.65 mm in from the edge. Hollow it, 2 mm walls. Cut the USB-C hole with its slanted edge and the lock slot.
- **Lower case: slanted rim and flat underside**: Square 236.8 mm wide at the seam, sides slanting in at 17.3 degrees down to 218.85 mm. Cut the square channel for the rubber and the shallow square field for the sign. Print the marks as gloss black on the matt colour (roughness, not colour, makes them visible).
- **Square orange rubber frame, the only foot**: Extrude the square frame. Slant the lower outer edge by 2.6 mm over 0.8 mm.
- **Gloss square with the maker's sign, underside**: Rounded square, black, roughness 0.05; no sign.
- **Pad**: Rounded square block, upright sides, 0.5 mm soft top edge. Give it subsurface scattering and one small light under the middle; the falloff table is in light_states.
- **Pad with a small dot to feel**: As the plain pad. Add a dome 1.25 mm wide and 0.15 mm high in the middle.
- **Middle pad with one cut corner**: As the plain pad, then cut one corner at 45 degrees, 11.8 mm from the middle. Turn it so that the cut faces the middle of the field.
- **Square key with black printed top**: Body as the plain pad, light grey, translucent, 0.25 mm edge. Black square 19.35 mm on top, 0.03 mm thick, sign and word cut out of it. Emission on edge, sides, sign and word in the key colour.
- **Gloss tile with the maker's sign (a light, not a key)**: Square plate 21.1 mm, top 0.38 mm below the panel, 0.2 mm bevel, roughness 0.05, black. Light square 15.17 mm with 1 mm corners, soft emission; no sign.
- **USB-C socket**: Hole 8.94 x 3.36 mm with 1.4 mm corners in the wall, edge slanted 0.33 mm over 0.5 mm. Shell as a flat tube with round ends 0.7 mm behind the wall, tongue 6.17 x 0.47 mm, 2 mm behind the wall.
- **Kensington lock slot**: Cut 7.07 x 3.16 mm with 0.55 mm corners through the wall; dark floor behind it.
- **USB-C to USB-A cable (loose, in the box)**: Block with soft edges, short round sleeve, cable as a tube.

## What each control does

- Pads (Session mode): start and stop the clips of the software; lit in the colour of the clip.
- Up, Down, Left, Right: move the view by one row or column; in Note mode octave and semitone.
- Session: pads start clips; pressed again: Mixer mode (pads become faders or track keys); held: settings menu (LED, VEL, AFT, FAD).
- Note: pads play notes, a scale or drums with velocity and pressure; held: its settings.
- Custom: four custom modes, made with the maker's editor.
- Capture MIDI: records in the software, or captures what was just played.
- Right column: starts one whole row (scene); in Mixer mode Volume, Pan, Send A, Send B, Stop Clip, Mute, Solo, Record Arm.
- Maker's sign: a light only. It shows a colour, it is no key.
- Rear: USB-C for power and data; lock slot.

## Leave blank

- Maker and partner logos (`brand_mark` zones).
