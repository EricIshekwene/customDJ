# Launchpad Mini [MK3]: build brief

Thin black square, 180 x 180 x 14.2 mm, that stands on one orange rubber ring. The upright walls are 8.6 mm high; below them the case slants in at 20.4 degrees over 9.4 mm, so it seems to float. The top is one flat face with a single 9 x 9 grid of 18.000 mm pitch, first place at x 18, y 18: 64 opal white pads, 8 keys in the rear row, 8 keys in the right column, and in the rear right place a glossy window with the maker's mark, level with the panel. Pads and keys are the same square body (15.08 mm, 1.38 mm above the panel, soft 0.3 mm edges); keys carry a black print that leaves a thin light edge and the symbol free. Four middle pads have one corner cut, eight pads carry a tiny dot. The rear wall has USB-C, a padlock sign and a lock slot; front, left and right wall are plain.

Body 180 x 180 mm, top face 12.72 mm above the desk. Read `parts.json` for every piece, `assembly.json` for where each goes, `images.json` for reference pictures.

## Start from

The sister units launchpad-x and launchpad-pro-mk3 are built the same way (one flat top, one pad grid, same orange ring idea), but their pads are larger and their case is thicker: take the way of building, not the sizes. The sockets are in standard-parts.json (usb_c_receptacle, kensington_slot).

## New shapes

- Case edge: upright wall, then a rim that slants in to a flat underside, with one dark seam 1.5 mm in from the edge all round.
- One square rubber ring as the only foot.
- Middle pads with one corner cut at 45 degrees; the panel between them forms a small square standing on its tip.
- Keys whose black print floats on a glowing body: thin light edge all round, light side walls.
- Window: a clear plate level with the panel in the same opening as a key, its black and white print on the back, so it lies visibly deeper.
- Underside: a square gloss field sunk by 0.4 mm.
- USB-C behind a round-ended recess with slanted sides.
- Gloss-black print on matt black below: only roughness changes, not colour (bottom_panel).

## Pieces

| piece | count | size (mm) | height | colour and finish | look at |
| --- | --- | --- | --- | --- | --- |
| Upper case: top face, four walls and the upper part of the slanted rim (`case_shell`) | 1 | 180.26 photo ±0.05 x 180.27 photo ±0.05 | 9.09 photo ±0.1 | #27272a; very fine even grain (spots about 0.1 mm apart), matt black; the top edge and the slanted rim catch the light | [RIGHT](https://cdn11.bigcommerce.com/s-itgb7ssiy1/images/stencil/original/products/202/1295/Launchpad-Mini-Angle-Right-2400-2400__94859.1773160542.png?c=1), [T_FR](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/14537223.jpg), [LEFT](https://cdn11.bigcommerce.com/s-itgb7ssiy1/images/stencil/original/products/202/1294/Launchpad-Mini-Angle-Left-2400-2400__30065.1773160542.png?c=1) |
| Lower case: slanted rim and flat underside (`bottom_tray`) | 1 | 176.77 photo ±0.08 x 176.77 photo ±0.08 | 2.83 photo ±0.1 | #303035; matt, the same grain as the case, dark grey | [BOTTOM](https://cdn11.bigcommerce.com/s-itgb7ssiy1/images/stencil/original/products/202/1297/Launchpad-Mini-Bottom-2400-2400__56778.1773160542.png?c=1), [T_BOT](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/14537248.jpg), [Q_BOT](https://images.marktplaats.com/api/v1/hz-mp-pro-listing/images/50fad5dd-b3ad-40ed-afe8-267a0d38ffe9?rule=ecg_mp_eps$_87.jpg) |
| Square rubber ring, the only foot (`rubber_ring`) | 1 | 160.2 photo ±0.08 x 160.2 photo ±0.08 | 0.7 photo ±0.25 | #ee4d26; matt, even, no grain or tread to be seen | [BOTTOM](https://cdn11.bigcommerce.com/s-itgb7ssiy1/images/stencil/original/products/202/1297/Launchpad-Mini-Bottom-2400-2400__56778.1773160542.png?c=1), [T_BOT](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/14537248.jpg), [Q_PRINT](https://images.marktplaats.com/api/v1/hz-mp-pro-listing/images/a16d3471-8c29-46cf-9141-fe0f97ec1d12?rule=ecg_mp_eps$_87.jpg) |
| Polished floor of the sunk field with the maker's mark, underside (`gloss_square`) | 1 | 43.28 photo ±0.1 x 43.28 photo ±0.1 | 0.03 est ±0.02 | #0e0d10; high gloss black, mirrors the room; the island of the mark is matt like the case | [BOTTOM](https://cdn11.bigcommerce.com/s-itgb7ssiy1/images/stencil/original/products/202/1297/Launchpad-Mini-Bottom-2400-2400__56778.1773160542.png?c=1), [T_BOT](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/14537248.jpg), [Q_PRINT](https://images.marktplaats.com/api/v1/hz-mp-pro-listing/images/a16d3471-8c29-46cf-9141-fe0f97ec1d12?rule=ecg_mp_eps$_87.jpg) |
| Pad (`pad`) | 52 | 15.08 photo ±0.06 x 15.08 photo ±0.06 | 1.38 photo ±0.15 | #eaf0f4; opal, matt | [HERO](https://cdn11.bigcommerce.com/s-itgb7ssiy1/images/stencil/original/products/202/1296/Launchpad-Mini-Elevated-Front-2400-2400__34406.1773160542.png?c=1), [LEFT](https://cdn11.bigcommerce.com/s-itgb7ssiy1/images/stencil/original/products/202/1294/Launchpad-Mini-Angle-Left-2400-2400__30065.1773160542.png?c=1), [T_FL](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/14537228.jpg) |
| Pad with a small dot to feel (`pad_dot`) | 8 | 15.08 photo ±0.06 x 15.08 photo ±0.06 | 1.38 photo ±0.15 | #eaf0f4; opal, matt | [HERO](https://cdn11.bigcommerce.com/s-itgb7ssiy1/images/stencil/original/products/202/1296/Launchpad-Mini-Elevated-Front-2400-2400__34406.1773160542.png?c=1), [LEFT](https://cdn11.bigcommerce.com/s-itgb7ssiy1/images/stencil/original/products/202/1294/Launchpad-Mini-Angle-Left-2400-2400__30065.1773160542.png?c=1), [OVER](https://cdn11.bigcommerce.com/s-itgb7ssiy1/images/stencil/2560w/image-manager/launchpad-mini-mkii-overhead-2400-2400.png) |
| Middle pad with one cut corner (`pad_cut`) | 4 | 15.08 photo ±0.06 x 15.08 photo ±0.06 | 1.38 photo ±0.15 | #eaf0f4; opal, matt | [C_PADS](https://assets-sb.thomann.de/f/49568/7265x7265/cdc0711d92/tps_1281_475243_october85780_475243n.jpg), [T_PADS](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/14537238.jpg), [TOP](https://cdn11.bigcommerce.com/s-itgb7ssiy1/images/stencil/original/products/202/1298/Launchpad-Mini-Top-2400-2400__18302.1773160541.png?c=1) |
| Square key with black printed top (`key`) | 16 | 15.08 photo ±0.06 x 15.08 photo ±0.06 | 1.38 photo ±0.15 | #1d1e21; print satin black, a little darker and smoother than the case | [C_KEYS](https://assets-sb.thomann.de/f/49568/1333x1333/cdaf183d81/tps_1281_475243_october85778_475243n.jpg), [TOP](https://cdn11.bigcommerce.com/s-itgb7ssiy1/images/stencil/original/products/202/1298/Launchpad-Mini-Top-2400-2400__18302.1773160541.png?c=1), [HERO](https://cdn11.bigcommerce.com/s-itgb7ssiy1/images/stencil/original/products/202/1296/Launchpad-Mini-Elevated-Front-2400-2400__34406.1773160542.png?c=1) |
| Window with the maker's mark (a light, not a key) (`logo_window`) | 1 | 15.1 photo ±0.08 x 15.1 photo ±0.08 | 0.41 photo ±0.1 | #1b1b1e; high gloss top with fine scratches and a thin bright edge; black border and white square lie visibly deeper | [TOP](https://cdn11.bigcommerce.com/s-itgb7ssiy1/images/stencil/original/products/202/1298/Launchpad-Mini-Top-2400-2400__18302.1773160541.png?c=1), [HERO](https://cdn11.bigcommerce.com/s-itgb7ssiy1/images/stencil/original/products/202/1296/Launchpad-Mini-Elevated-Front-2400-2400__34406.1773160542.png?c=1), [C_TOP](https://assets-sb.thomann.de/f/49568/5627x5627/bbc094a0a8/tps_1281_475243_october85784_475243n.jpg) |
| USB-C socket (`usb_c`) | 1 | 8.65 photo ±0.15 x 2.85 photo ±0.15 |  | #1a1b1d; bright metal edge, warm in the light of the shop photo; gold contacts on the tongue | [REAR](https://cdn11.bigcommerce.com/s-itgb7ssiy1/images/stencil/original/products/202/1292/Launchpad-Mini-Rear-2400-2400__56504.1773160542.png?c=1), [REARHI](https://cdn11.bigcommerce.com/s-itgb7ssiy1/images/stencil/original/products/202/1293/Launchpad-Mini-Elevated-Rear-2400-2400-2__41414.1773160542.png?c=1), [C_REAR](https://assets-sb.thomann.de/f/49568/6800x665/82c24cd4c0/tps_1281_475243_october85787_475243.jpg) |
| Kensington lock slot (`lock_slot`) | 1 | 7 photo ±0.05 x 3.07 photo ±0.05 |  | #19181b; matt | [REAR](https://cdn11.bigcommerce.com/s-itgb7ssiy1/images/stencil/original/products/202/1292/Launchpad-Mini-Rear-2400-2400__56504.1773160542.png?c=1), [REARHI](https://cdn11.bigcommerce.com/s-itgb7ssiy1/images/stencil/original/products/202/1293/Launchpad-Mini-Elevated-Rear-2400-2400-2__41414.1773160542.png?c=1), [C_REAR](https://assets-sb.thomann.de/f/49568/6800x665/82c24cd4c0/tps_1281_475243_october85787_475243.jpg) |
| Cable, end at the unit: USB-C plug (loose, in the box) (`plug_usb_c`) | 1 | 11 photo ±0.5 x 28.4 photo ±1 | 6.5 est ±1 | #1b1f23; satin; a small raised maker mark on the flat side (leave blank) | [COVER](https://fael-downloads-prod.focusrite.com/customer/test/s3fs-public/downloads/Launchpad%20Mini%20User%20Guide%20DE.pdf#page=1), [B_BOX](https://cdn-image.bonedo.de/wp-media-folder-bonedo//var/www/html/web/app/uploads/2019/10/ovation_Launchpad_MiniMK3_05_Box3-1024x614.jpg), [CABLE](https://images.marktplaats.com/api/v1/hz-mp-pro-listing/images/ac7043be-69f8-4ff5-993e-3f66bed6c9bd?rule=ecg_mp_eps$_87.jpg) |
| Cable, end at the computer: USB-A plug (loose, in the box) (`plug_usb_a`) | 1 | 15 est ±1 x 43 photo ±2 | 7.5 est ±0.7 | #1b1f23; satin body, bright metal shell | [CABLE](https://images.marktplaats.com/api/v1/hz-mp-pro-listing/images/ac7043be-69f8-4ff5-993e-3f66bed6c9bd?rule=ecg_mp_eps$_87.jpg), [B_BOX](https://cdn-image.bonedo.de/wp-media-folder-bonedo//var/www/html/web/app/uploads/2019/10/ovation_Launchpad_MiniMK3_05_Box3-1024x614.jpg), [USB2](https://raw.githubusercontent.com/seuscq/books/master/usb_20.pdf#page=127) |
| Cable between the two plugs (loose, in the box) (`cable_cord`) | 1 | 3.8 photo ±0.2 dia |  | #17191c; satin, a soft light line along the top; small white type print along it, not readable | [CABLE](https://images.marktplaats.com/api/v1/hz-mp-pro-listing/images/ac7043be-69f8-4ff5-993e-3f66bed6c9bd?rule=ecg_mp_eps$_87.jpg), [B_BOX](https://cdn-image.bonedo.de/wp-media-folder-bonedo//var/www/html/web/app/uploads/2019/10/ovation_Launchpad_MiniMK3_05_Box3-1024x614.jpg), [Y_BAG](https://auctions.c.yimg.jp/images.auctions.yahoo.co.jp/image/dr000/auc0208/user/0c83ed8e4465083ca636fa203c52a88f0716009b72e3d77a805ad3bce6ea410d/i-img1200x675-178730003978785teu7248430.jpg) |

## How each piece is built

- **Upper case: top face, four walls and the upper part of the slanted rim**: Rounded square 180.26 mm wide, walls leaning in by 1 degree, top edge rounded 0.5 mm, lower rim slanted at 20.4 degrees. Hollow it with 2 mm walls. Cut the 9 x 9 openings (15.66 mm, corner 0.6 mm, pitch 18 mm); cut the inner corner of the four middle ones at 45 degrees. Round the edge of every opening 0.2 mm. Engrave the two lines, cut the USB recess with slanted sides and the lock slot.
- **Lower case: slanted rim and flat underside**: Square 176.77 mm wide at the seam, sides slanting in at 20.4 degrees down to 161.5 mm. Cut the square channel for the ring. Sink the gloss field in the middle: 44.0 mm, corners 3.4 mm, 0.4 mm deep, wall slanted by 0.36 mm. Print the marks as gloss black on the matt colour (roughness, not colour, makes them visible).
- **Square rubber ring, the only foot**: Extrude the square ring. Slant the lower outer edge by 1.4 mm over 0.5 mm.
- **Polished floor of the sunk field with the maker's mark, underside**: Rounded square on the floor of the recess, black, roughness 0.05 to 0.08; no mark. Bevel the foot of the wall a little so that it draws a bright line.
- **Pad**: Rounded square block, upright sides, 0.3 mm soft top edge. Give it subsurface scattering and one small light under the middle; the falloff table is in light_states.
- **Pad with a small dot to feel**: As the plain pad. Add a dome 0.7 mm wide and 0.15 mm high in the middle.
- **Middle pad with one cut corner**: As the plain pad, then cut one corner at 45 degrees, 9.02 mm from the middle. Turn it so that the cut faces the middle of the field.
- **Square key with black printed top**: Body as the plain pad, light grey, translucent. Black square 13.86 mm on top, 0.03 mm thick, symbol cut out of it. Emission on edge, sides and symbol in the key colour.
- **Window with the maker's mark (a light, not a key)**: Clear plate 15.1 mm square, 0.9 mm thick, top level with the panel, edges broken by 0.12 mm. With real refraction (index 1.49) put the print on its back, 0.9 mm deep; without refraction put it 0.41 mm deep. Both look alike. Print: black, with a white square 11.08 mm, corners 0.9 mm, that glows softly; no mark.
- **USB-C socket**: Shell as a flat tube with round ends, 0.3 mm thick. Tongue 6.2 x 0.55 mm, 0.9 mm behind the mouth.
- **Kensington lock slot**: Cut 7.0 x 3.07 mm with 0.5 mm corners; dark floor 4 mm behind the wall.
- **Cable, end at the unit: USB-C plug (loose, in the box)**: Block with soft edges, short step, flat metal tube with round ends.
- **Cable, end at the computer: USB-A plug (loose, in the box)**: Shell as a rectangular tube, 0.315 mm thick, with two square holes. Body as a soft block that narrows to the cable.
- **Cable between the two plugs (loose, in the box)**: Tube 3.8 mm along a soft curve.

## What each control does

- Pads (Session mode): start and stop the clips of the software; lit = clip loaded, pulsing green = playing, pulsing red = recording.
- Up, Down, Left, Right: move the view by one row or column; hold for eight.
- Session: pads start clips; press again for the mixer; hold for the settings page (LED brightness, sleep, MIDI).
- Drums, Keys, User: three custom modes; the user can change them with the maker's editor.
- Seven arrow keys of the right column: start one whole row (scene).
- Stop Solo Mute: changes the lowest row of pads in turn to stop (red), solo (blue), mute (yellow), then back to clips.
- Maker's mark: a light only. It shows a colour, it is no key.
- Rear: USB-C for power and data; lock slot.

## Leave blank

- Maker and partner logos (`brand_mark` zones).
