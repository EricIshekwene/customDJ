# Flux: build brief

Small black sheet-metal box, 160 x 120 x 34 mm: a bent shell over a flat tray, recessed socket panels at the front and rear, and a glossy black glass strip in the top with two round THRU keys and 17 light windows.

Body 160 x 120 mm, top face 34 mm above the desk. Front panel, 8.9 mm inside the mouth of the case; u = x, v = 34 - z (`faces.front_panel` in `assembly.json`) leans 90 degrees toward the player; pieces and prints with `on: front_panel` lie on it at `uv`. Rear panel, 9.0 mm inside the mouth of the case; u = x, v = z - 3 (upward) (`faces.rear_panel` in `assembly.json`) leans -90 degrees toward the player; pieces and prints with `on: rear_panel` lie on it at `uv`. Read `parts.json` for every piece, `assembly.json` for where each goes, `images.json` for reference pictures.

## Start from

No measured unit shares this case; phono, USB and screw shapes are the shared standard parts.

## New shapes

- bent sheet shell with a window
- tray with slotted side bends
- funnel ring with a sunk key
- three-way DIP switch

## Pieces

| piece | count | size (mm) | height | colour and finish | look at |
| --- | --- | --- | --- | --- | --- |
| Top shell (top and both ends, one bent sheet) (`top_shell`) | 1 | 159.1 photo ±0.3 x 119.4 photo ±0.2 | 31 drw ±0.2 | #201f24; satin black powder coat, very fine grain; edges square-cut and painted | [FRONT_D](https://www.reloop.com/media/catalog/product/pdf/2/4/5/245389_Reloop_IM.pdf#page=3), [P_FRONT](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/18689062.jpg), [P_ENDR](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/18689052.jpg) |
| Bottom tray (`tray`) | 1 | 156 photo ±0.4 x 120 photo ±0.4 | 12.5 photo ±0.6 | #201f24; satin black powder coat | [P_BELOW](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/18689087.jpg), [B_BELOW](https://cdn-image.bonedo.de/wp-media-folder-bonedo/DJ_B/Test/Reloop_Flux/09_Reloop_Flux_Button-68643.jpg), [P_FRONT](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/18689062.jpg) |
| Front panel (INPUTS), recessed (`front_panel`) | 1 | 154.3 photo ±0.4 x 27.1 photo ±0.4 | 1.2 est ±0.4 | #232328; satin black, white print | [FRONT_D](https://www.reloop.com/media/catalog/product/pdf/2/4/5/245389_Reloop_IM.pdf#page=3), [P_FRONT](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/18689062.jpg), [P_ENDR](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/18689052.jpg) |
| Rear panel (OUTPUTS, USB), recessed (`rear_panel`) | 1 | 154.3 photo ±0.4 x 27.1 photo ±0.4 | 1.2 est ±0.4 | #232328; satin black, white print | [REAR_D](https://www.reloop.com/media/catalog/product/pdf/2/4/5/245389_Reloop_IM.pdf#page=3), [P_REAR](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/18689068.jpg), [P_REARSIDE](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/18689047.jpg) |
| Black glass with the printed signs (`top_glass`) | 1 | 150.7 drw ±0.2 x 35.7 drw ±0.2 | 2 est ±0.7 | #0c0e13; high gloss black, mirrors the room; white print, light windows for 12 green, 2 long blue and 3 small blue signs | [TOP_D](https://www.reloop.com/media/catalog/product/pdf/2/4/5/245389_Reloop_IM.pdf#page=3), [P_GLASS](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/18689091.jpg), [B_TOP](https://cdn-image.bonedo.de/wp-media-folder-bonedo/DJ_B/Test/Reloop_Flux/04_Reloop_Flux_Top-68655.jpg) |
| Funnel ring of the THRU button (`thru_ring`) | 2 | 18.3 drw ±0.15 dia | 3.1 photo ±0.5 | #262530; flat rim with a fine grain, funnel inside glossy | [TOP_D](https://www.reloop.com/media/catalog/product/pdf/2/4/5/245389_Reloop_IM.pdf#page=3), [P_GLASS](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/18689091.jpg), [B_TOP](https://cdn-image.bonedo.de/wp-media-folder-bonedo/DJ_B/Test/Reloop_Flux/04_Reloop_Flux_Top-68655.jpg) |
| THRU key (`thru_key`) | 2 | 9.6 photo ±0.2 dia | 2.5 est ±1 | #27262c; matt black, flat top | [P_GLASS](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/18689091.jpg), [TOP_D](https://www.reloop.com/media/catalog/product/pdf/2/4/5/245389_Reloop_IM.pdf#page=3), [B_TOP](https://cdn-image.bonedo.de/wp-media-folder-bonedo/DJ_B/Test/Reloop_Flux/04_Reloop_Flux_Top-68655.jpg) |
| Signal light, green (`led_green`) | 12 | 2.5 drw ±0.1 x 2.5 drw ±0.1 | 0.05 est ±0.05 | #8d9096; glossy, part of the glass | [TOP_D](https://www.reloop.com/media/catalog/product/pdf/2/4/5/245389_Reloop_IM.pdf#page=3), [P_GLASS](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/18689091.jpg), [B_TOP](https://cdn-image.bonedo.de/wp-media-folder-bonedo/DJ_B/Test/Reloop_Flux/04_Reloop_Flux_Top-68655.jpg) |
| Status light, blue (`led_blue`) | 3 | 2.5 drw ±0.1 x 2.5 drw ±0.1 | 0.05 est ±0.05 | #8d9096; glossy, part of the glass | [TOP_D](https://www.reloop.com/media/catalog/product/pdf/2/4/5/245389_Reloop_IM.pdf#page=3), [P_GLASS](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/18689091.jpg), [B_TOP](https://cdn-image.bonedo.de/wp-media-folder-bonedo/DJ_B/Test/Reloop_Flux/04_Reloop_Flux_Top-68655.jpg) |
| THRU sign, blue (`thru_sign`) | 2 | 7 drw ±0.1 x 2.5 drw ±0.1 | 0.05 est ±0.05 | #8d9096; glossy, part of the glass; dark word THRU | [TOP_D](https://www.reloop.com/media/catalog/product/pdf/2/4/5/245389_Reloop_IM.pdf#page=3), [P_GLASS](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/18689091.jpg), [B_TOP](https://cdn-image.bonedo.de/wp-media-folder-bonedo/DJ_B/Test/Reloop_Flux/04_Reloop_Flux_Top-68655.jpg) |
| Phono socket, white (left) (`rca_white`) | 6 | 8.3 photo ±0.15 dia | 6.6 photo ±0.3 | #eceae4; sleeve polished gold with a rounded end, ring glossy | [P_REARSIDE](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/18689047.jpg), [P_ENDR](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/18689052.jpg), [R_JACKS](https://www.reloop.com/media/catalog/product/2/4/5/245389_Reloop_AB5.jpg) |
| Phono socket, red (right) (`rca_red`) | 6 | 8.3 photo ±0.15 dia | 6.6 photo ±0.3 | #c4202a; sleeve polished gold with a rounded end, ring glossy | [P_REARSIDE](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/18689047.jpg), [P_ENDR](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/18689052.jpg), [R_JACKS](https://www.reloop.com/media/catalog/product/2/4/5/245389_Reloop_AB5.jpg) |
| Screw between two phono sockets (`rca_screw`) | 6 | 6.1 photo ±0.15 dia | 2.1 photo ±0.4 | #17171a; glossy black | [FRONT_D](https://www.reloop.com/media/catalog/product/pdf/2/4/5/245389_Reloop_IM.pdf#page=3), [P_ENDR](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/18689052.jpg), [B_IN](https://cdn-image.bonedo.de/wp-media-folder-bonedo/DJ_B/Test/Reloop_Flux/05_Reloop_Flux_Inputs-68640.jpg) |
| Small screw above each USB-C socket (`usb_c_screw`) | 2 | 3 photo ±0.2 dia | 0.45 photo ±0.2 | #1a1a1d; satin black | [REAR_D](https://www.reloop.com/media/catalog/product/pdf/2/4/5/245389_Reloop_IM.pdf#page=3), [P_REARSIDE](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/18689047.jpg), [B_OUT](https://cdn-image.bonedo.de/wp-media-folder-bonedo/DJ_B/Test/Reloop_Flux/06_Reloop_Flux_Outputs-68625.jpg) |
| Countersunk case screw (`case_screw`) | 8 | 5.9 photo ±0.2 dia | 6 est ±2 | #141417; satin black, a little darker than the sheet | [P_BELOW](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/18689087.jpg), [P_ENDR](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/18689052.jpg), [B_LEFT](https://cdn-image.bonedo.de/wp-media-folder-bonedo/DJ_B/Test/Reloop_Flux/10_Reloop_Flux_Seite-68637.jpg) |
| USB-C socket (`usb_c`) | 2 | 8.94 3p ±0.1 x 3.16 3p ±0.1 | -1.2 photo ±0.4 | #a9aaae; satin steel | [REAR_D](https://www.reloop.com/media/catalog/product/pdf/2/4/5/245389_Reloop_IM.pdf#page=3), [P_REARSIDE](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/18689047.jpg), [B_OUT](https://cdn-image.bonedo.de/wp-media-folder-bonedo/DJ_B/Test/Reloop_Flux/06_Reloop_Flux_Outputs-68625.jpg) |
| USB-A socket (hub) (`usb_a`) | 2 | 13.1 3p ±0.2 x 5.72 3p ±0.2 | -1.2 photo ±0.4 | #b9babd; bright nickel | [REAR_D](https://www.reloop.com/media/catalog/product/pdf/2/4/5/245389_Reloop_IM.pdf#page=3), [P_REARSIDE](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/18689047.jpg), [B_OUT](https://cdn-image.bonedo.de/wp-media-folder-bonedo/DJ_B/Test/Reloop_Flux/06_Reloop_Flux_Outputs-68625.jpg) |
| Body of the DIP switch (`dip_body`) | 1 | 9.6 photo ±0.2 x 10.4 photo ±0.3 | 4 est ±1.5 | #141416; matt | [DIP_PHOTO](https://www.reloop.com/media/wysiwyg/reloop/content/support/flux/02_switches.jpg), [P_ENDR](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/18689052.jpg), [P_FRONT](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/18689062.jpg) |
| PHONO / LINE slider (`dip_slider`) | 3 | 1.45 photo ±0.15 x 3.5 photo ±0.4 | 1.5 photo ±0.3 | #e6e4dc; matt white | [DIP_PHOTO](https://www.reloop.com/media/wysiwyg/reloop/content/support/flux/02_switches.jpg), [P_ENDR](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/18689052.jpg), [LINEPHONO](https://www.reloop.com/media/catalog/product/pdf/2/4/5/245389_Reloop_IM.pdf#page=5) |
| Ground post (GND) (`ground_post`) | 1 | 8.15 photo ±0.15 dia | 7.2 photo ±0.3 | #c9c7c1; bright nickel | [FRONT_D](https://www.reloop.com/media/catalog/product/pdf/2/4/5/245389_Reloop_IM.pdf#page=3), [P_ENDR](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/18689052.jpg), [B_IN](https://cdn-image.bonedo.de/wp-media-folder-bonedo/DJ_B/Test/Reloop_Flux/05_Reloop_Flux_Inputs-68640.jpg) |
| Square rubber foot (`foot`) | 4 | 15.9 photo ±0.3 x 15.9 photo ±0.3 | 3 drw ±0.2 | #343436; matt, picks up dust | [P_BELOW](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/18689087.jpg), [P_FRONT](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/18689062.jpg), [B_BELOW](https://cdn-image.bonedo.de/wp-media-folder-bonedo/DJ_B/Test/Reloop_Flux/09_Reloop_Flux_Button-68643.jpg) |
| White label on the underside (`label`) | 1 | 72.5 photo ±0.4 x 42.2 photo ±0.4 | 0.1 est ±0.05 | #eeeeec; satin white, black print | [P_BELOW](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/18689087.jpg), [B_BELOW](https://cdn-image.bonedo.de/wp-media-folder-bonedo/DJ_B/Test/Reloop_Flux/09_Reloop_Flux_Button-68643.jpg) |
| Stereo phono cable (`rca_cable`) | 2 | 3.4 photo ±0.6 dia |  | #161618; matt black twin lead, red and white plug rings | [P_BOX](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/18689067.jpg), [B_BOX](https://cdn-image.bonedo.de/wp-media-folder-bonedo/DJ_B/Test/Reloop_Flux/07_Reloop_Flux_Lieferumfang-68646.jpg), [SPEC](https://www.reloop.com/media/catalog/product/pdf/2/4/5/245389_Reloop_IM.pdf#page=6) |
| USB-C to USB-C cable (`usb_cc_cable`) | 1 | 4 photo ±0.6 dia |  | #161618; matt black | [P_BOX](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/18689067.jpg), [B_BOX](https://cdn-image.bonedo.de/wp-media-folder-bonedo/DJ_B/Test/Reloop_Flux/07_Reloop_Flux_Lieferumfang-68646.jpg), [SPEC](https://www.reloop.com/media/catalog/product/pdf/2/4/5/245389_Reloop_IM.pdf#page=6) |
| USB-C to USB-A cable (`usb_ac_cable`) | 1 | 4 photo ±0.6 dia |  | #161618; matt black | [P_BOX](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/18689067.jpg), [B_BOX](https://cdn-image.bonedo.de/wp-media-folder-bonedo/DJ_B/Test/Reloop_Flux/07_Reloop_Flux_Lieferumfang-68646.jpg), [SPEC](https://www.reloop.com/media/catalog/product/pdf/2/4/5/245389_Reloop_IM.pdf#page=6) |
| Manual (`manual_booklet`) | 1 | 148 photo ±4 x 210 photo ±5 | 1 est ±0.5 | #e8e8e6; matt | [B_BOX](https://cdn-image.bonedo.de/wp-media-folder-bonedo/DJ_B/Test/Reloop_Flux/07_Reloop_Flux_Lieferumfang-68646.jpg), [SPEC](https://www.reloop.com/media/catalog/product/pdf/2/4/5/245389_Reloop_IM.pdf#page=6) |
| Two stickers (`stickers`) | 1 | 100 photo ±15 x 40 photo ±10 | 0.1 est ±0.05 | #d8d8d6; glossy | [B_BOX](https://cdn-image.bonedo.de/wp-media-folder-bonedo/DJ_B/Test/Reloop_Flux/07_Reloop_Flux_Lieferumfang-68646.jpg), [P_BOX](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/18689067.jpg) |

## How each piece is built

- **Top shell (top and both ends, one bent sheet)**: Draw the U outline seen from the front (159.1 x 31, bend radius 1.9 outside) and pull it 119.4 mm along the depth. Cut the window 151.0 x 36.1 mm, corners 1.1, middle at x 80, y 60. Countersink four holes in the ends, press the shallow mark, break every cut edge by 0.15 mm. Satin powder coat with a fine grain bump.
- **Bottom tray**: Cut the plate with its two ears (156 mm wide, y 0 to 10 and 110 to 120) and ten slots. Bend the side flanges up, radius 1.5 outside, to 12.5 mm above the underside. Countersink the four screw holes, press the two marks, break the edges.
- **Front panel (INPUTS), recessed**: Cut the face 154.3 x 27.1 mm with six holes of 12.1 mm, the DIP window and three notches at the lower edge. Bend the foot inward at the lower edge. Print the white words and lines on the face.
- **Rear panel (OUTPUTS, USB), recessed**: Cut the face 154.3 x 27.1 mm with six holes of 12.1 mm, two windows 13.4 x 6.1 mm, two windows 9.4 x 4.1 mm and three notches at the lower edge. Bend the foot inward at the lower edge. Print the white words, lines and the two frames on the face.
- **Black glass with the printed signs**: Cut 150.7 x 35.7 mm, corners 1.0, with two holes of 18.5 mm at x 37 and 69. Set it 0.9 mm below the top face. Print the white signs, leave the light windows open, put lights behind them.
- **Funnel ring of the THRU button**: Revolve the outline. Fine grain on the flat rim, gloss in the funnel.
- **THRU key**: Cylinder 9.6 mm with an edge radius of 0.25 mm. Set it 1.44 mm below the glass.
- **Signal light, green**: Square of 2.5 mm in the plane of the glass; glow green when there is a signal.
- **Status light, blue**: Square of 2.5 mm in the plane of the glass; glow blue.
- **THRU sign, blue**: Field of 7.0 x 2.5 mm in the plane of the glass with the word THRU left dark; glow blue.
- **Phono socket, white (left)**: Revolve sleeve, ring, flange and contact as separate pieces. Slit the contact four times, leave the bore dark.
- **Phono socket, red (right)**: Revolve sleeve, ring, flange and contact as separate pieces. Slit the contact four times, leave the bore dark.
- **Screw between two phono sockets**: Revolve the head, cut a cross recess size PH2.
- **Small screw above each USB-C socket**: Low cylinder with a small cross recess.
- **Countersunk case screw**: Revolve head and shank, cut a cross recess size PH2 (or PH1).
- **USB-C socket**: Pull the ring outline 7 mm inward, put the tongue in the middle. Set it 1.2 mm behind the face of the panel.
- **USB-A socket (hub)**: Pull the ring outline 9 mm inward, add the black tongue in the upper half with four contacts below it. Set it 1.2 mm behind the face of the panel.
- **Body of the DIP switch**: Block with three slots 1.6 x 5.2 mm. Marks ON DIP and 1 2 3 in pale brown-grey, 1.4 mm high.
- **PHONO / LINE slider**: Small white block in the slot with a raised, saddle-shaped knob on its upper half.
- **Ground post (GND)**: Cylinder 8.15 mm with 27 straight ribs, broken edges, a slot across the end face.
- **Square rubber foot**: Square pad 15.4 mm, 3 mm high, sides hollow by 0.3 mm, edges sharp.
- **White label on the underside**: Rounded white sheet 72.5 x 42.2 mm with a thin black frame, three lines across and four short uprights. Set the words as listed in underside_label; leave the serial number, the maker logo and the approval marks blank.
- **Stereo phono cable**: Twin lead with two phono plugs at each end, white and red.
- **USB-C to USB-C cable**: Round lead with a moulded plug at each end.
- **USB-C to USB-A cable**: Round lead with a moulded plug at each end.
- **Manual**: Thin booklet, plain cover: leave the maker logo blank.
- **Two stickers**: Plain rectangles: maker logos, leave blank.

## What each control does

- THRU keys: send the phono input of deck 1 or 2 straight to its output; the blue THRU sign lights.
- Green lights: signal at the inputs (lower row) and outputs (upper row), left and right.
- Blue lights: HUB, PD and USB / DC show power and connection.
- DIP switches at the front: PHONO (up) or LINE (down) for decks 1, 2 and 3.

## Leave blank

- Maker and partner logos (`brand_mark` zones).
