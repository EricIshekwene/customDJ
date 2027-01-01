# CDJ-2000: build brief

Black table-top media player 320 x 406 mm: large jog dial, colour display that leans 15 degrees on a raised slab at the rear, key columns left and right, four thick round rubber feet.

Body 320 x 405.72 mm, top face 86.72 mm above the desk. Face of the display housing (15 degrees: the plan drawing has the same ellipses as the CDJ-2000NXS, where two solved pictures gave 15) (`faces.screen` in `assembly.json`) leans 15 degrees toward the player; pieces and prints with `on: screen` lie on it at `uv`. Tops of the keys on the display housing: carries their lettering (`faces.screen_keys` in `assembly.json`) leans 15 degrees toward the player; pieces and prints with `on: screen_keys` lie on it at `uv`. Sloped front lip with the model name (`faces.lip` in `assembly.json`) leans 19.8 degrees toward the player; pieces and prints with `on: lip` lie on it at `uv`. Needle search strip; it leans to the rear (`faces.needle` in `assembly.json`) leans -14 degrees toward the player; pieces and prints with `on: needle` lie on it at `uv`. Read `parts.json` for every piece, `assembly.json` for where each goes, `images.json` for reference pictures.

## Start from

The CDJ-2000NXS packet: same body, jog, slider, most keys. Other: black jog plate and keys, no SYNC, MASTER, SLIP, QUANTIZE; eject lock switch; two-pin inlet; USB beside LINK.

## New shapes

- display slab with overhanging rear wall
- jog ring with 24 dimples
- needle search strip in its valley
- chassis hull with round foot wells

## Pieces

| piece | count | size (mm) | height | colour and finish | look at |
| --- | --- | --- | --- | --- | --- |
| Upper shell (control panel) (`control_panel`) | 1 | 320 pub x 384 drw ±0.3 | 48 drw ±0.3 | #1f1f21; fine leather grain, matt | [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8), [M6](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=6), [S1](https://instrumentalparts.com/content/pdf/CDJ2000.pdf#page=3) |
| Left key column (top of the shell) (`panel_left_cover`) | 1 | 42.6 drw ±0.3 x 363 drw ±0.3 | 3 est ±1 | #1f1f21; fine leather grain, matt | [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8), [UDECK](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201434/2026_03_09_14_22_57.jpg) |
| Right key column (top of the shell) (`panel_right_cover`) | 1 | 42.6 drw ±0.3 x 363 drw ±0.3 | 3 est ±1 | #1f1f21; fine leather grain, matt | [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8), [UDECK](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201434/2026_03_09_14_22_57.jpg) |
| Centre panel (`panel_top_cover`) | 1 | 230.01 drw ±0.2 x 252.92 drw ±0.3 | 3 est ±1 | #1a1a1c; brushed, satin gloss | [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8), [S1](https://instrumentalparts.com/content/pdf/CDJ2000.pdf#page=3), [UDISP](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201434/2026_03_09_14_22_53.jpg) |
| Lower chassis (`chassis`) | 1 | 316 drw ±0.6 x 389 est ±3 | 59.2 drw ±0.3 | #161617; fine texture, matt | [S1](https://instrumentalparts.com/content/pdf/CDJ2000.pdf#page=3), [M6](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=6), [UREAR](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201434/2026_03_09_14_23_12.jpg) |
| Bottom plate (`bottom_plate`) | 1 | 168.2 photo ±5 x 257.5 photo ±5 | 1 est ±0.3 | #b4b8bb; matt zinc plated | [S1](https://instrumentalparts.com/content/pdf/CDJ2000.pdf#page=3), [UUND](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201434/2026_03_09_14_23_24.jpg) |
| Screw of the bottom plate (`screw_plate`) | 5 | 5.6 est ±0.4 dia | 1.8 est ±0.4 | #a9aaac | [S1](https://instrumentalparts.com/content/pdf/CDJ2000.pdf#page=3), [UUND](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201434/2026_03_09_14_23_24.jpg) |
| Screw that holds the upper shell (`screw_shell`) | 5 | 5.6 est ±0.4 dia | 1.8 est ±0.4 | #8a8b8d | [S1](https://instrumentalparts.com/content/pdf/CDJ2000.pdf#page=3), [UUND](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201434/2026_03_09_14_23_24.jpg) |
| Rubber foot (insulator) (`foot`) | 4 | 67.02 drw ±0.3 dia | 31.2 drw ±0.3 | #0d0d0e; satin | [M6](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=6), [S1](https://instrumentalparts.com/content/pdf/CDJ2000.pdf#page=3), [UREAR](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201434/2026_03_09_14_23_12.jpg) |
| Foot screw (`foot_screw`) | 4 | 5.4 est ±0.4 dia | 2 est ±0.4 | #2a2a2c | [S1](https://instrumentalparts.com/content/pdf/CDJ2000.pdf#page=3) |
| Display housing (`display_housing`) | 1 | 230 drw ±0.3 x 112 drw ±0.3 | 44.2 drw ±0.3 | #121213; gloss black rear wall, satin edges | [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8), [M6](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=6), [S1](https://instrumentalparts.com/content/pdf/CDJ2000.pdf#page=3) |
| Display panel (glass) (`display_panel`) | 1 | 228.6 drw ±0.3 x 100.4 drw ±0.4 | 1.5 est ±0.4 | #08080a; high gloss black | [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8), [S1](https://instrumentalparts.com/content/pdf/CDJ2000.pdf#page=3), [UDISP](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201434/2026_03_09_14_22_53.jpg) |
| Colour LCD 6.1 inch (`lcd`) | 1 | 140.01 drw ±0.2 x 74.5 drw ±0.3 | 0.6 est ±0.2 | #0b1016; dark grey when off, blue and black pages when on | [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8), [ULIT](https://images.marktplaats.com/api/v1/hz-mp-pro-listing/images/16273b55-5dfb-4212-8db6-59d64426eb16?rule=ecg_mp_eps$_87.jpg), [UDISP](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201434/2026_03_09_14_22_53.jpg) |
| Device select key (blue frame) (`key_device_blue`) | 1 | 22.21 drw ±0.2 x 10.26 drw ±0.3 | 1.4 photo ±0.5 | #121213; satin cap in a clear lit frame | [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8), [TOP](https://www.pioneerdj.com/product-images/1725/8905956b-140f-4d09-b794-a0ac3bac06e1/cdj-2000_1.png), [UDISP](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201434/2026_03_09_14_22_53.jpg) |
| Device select key (`key_device`) | 3 | 22.21 drw ±0.2 x 10.26 drw ±0.3 | 1.4 photo ±0.5 | #121213; satin cap in a clear lit frame | [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8), [TOP](https://www.pioneerdj.com/product-images/1725/8905956b-140f-4d09-b794-a0ac3bac06e1/cdj-2000_1.png), [UDISP](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201434/2026_03_09_14_22_53.jpg) |
| Browse mode key (`key_mode`) | 4 | 32.31 drw ±0.2 x 9.35 drw ±0.3 | 1.4 photo ±0.5 | #121213; satin cap in a clear lit frame | [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8), [TOP](https://www.pioneerdj.com/product-images/1725/8905956b-140f-4d09-b794-a0ac3bac06e1/cdj-2000_1.png), [UDISP](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201434/2026_03_09_14_22_53.jpg) |
| BACK key (`key_back`) | 1 | 14 drw ±0.2 x 7.04 drw ±0.3 | 1.4 photo ±0.4 | #1a1a1c; satin | [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8), [UDISP](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201434/2026_03_09_14_22_53.jpg) |
| TAG TRACK / REMOVE key (`key_tag`) | 1 | 7.84 drw ±0.2 dia | 1.4 photo ±0.4 | #1a1a1c; satin | [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8) |
| TIME MODE / AUTO CUE key (`key_time`) | 1 | 8.51 drw ±0.2 dia | 1.4 photo ±0.4 | #1a1a1c; satin | [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8), [UDISP](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201434/2026_03_09_14_22_53.jpg) |
| Lens ring round the browse dial (`browse_ring`) | 1 | 37.25 drw ±0.2 dia | 1.6 photo ±0.4 | #0f0f10; gloss black outside, clear band 27 to 31 mm | [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8), [TOP](https://www.pioneerdj.com/product-images/1725/8905956b-140f-4d09-b794-a0ac3bac06e1/cdj-2000_1.png), [UDISP](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201434/2026_03_09_14_22_53.jpg) |
| Browse dial (rotary selector) (`browse_dial`) | 1 | 19 drw ±0.2 dia | 12.1 drw ±0.4 | #17171a; spun aluminium cap in a black grip with scallops | [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8), [M6](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=6), [TOP](https://www.pioneerdj.com/product-images/1725/8905956b-140f-4d09-b794-a0ac3bac06e1/cdj-2000_1.png) |
| Needle search touch strip (`needle_strip`) | 1 | 137.04 drw ±0.2 x 11.2 drw ±0.3 | 1.2 est ±0.4 | #2f2f30; fine matt, printed scale | [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8), [TOP](https://www.pioneerdj.com/product-images/1725/8905956b-140f-4d09-b794-a0ac3bac06e1/cdj-2000_1.png), [UDISP](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201434/2026_03_09_14_22_53.jpg) |
| Jog dial ring with finger dimples (`jog_ring`) | 1 | 204.4 drw ±0.3 dia | 14.94 drw ±0.3 | #2a2a2c; black, satin | [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8), [M6](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=6), [TOP](https://www.pioneerdj.com/product-images/1725/8905956b-140f-4d09-b794-a0ac3bac06e1/cdj-2000_1.png) |
| Jog plate (`jog_plate`) | 1 | 170.6 drw ±0.3 dia | 18.01 drw ±0.3 | #17171a; black with fine rings like a record; clear lens rim, 86.3 mm radius, that glows white | [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8), [M6](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=6), [UDECK](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201434/2026_03_09_14_22_57.jpg) |
| Jog display window (`jog_display`) | 1 | 80.51 drw ±0.2 dia | 1 est ±0.4 | #060607; gloss black | [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8), [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8), [TOP](https://www.pioneerdj.com/product-images/1725/8905956b-140f-4d09-b794-a0ac3bac06e1/cdj-2000_1.png) |
| Bezel round the jog (`jog_well`) | 1 | 216 drw ±0.3 dia | 4.25 est ±1 | #2d2e30; satin, bright edge | [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8), [TOP](https://www.pioneerdj.com/product-images/1725/8905956b-140f-4d09-b794-a0ac3bac06e1/cdj-2000_1.png) |
| PLAY / PAUSE key (`key_play`) | 1 | 28.99 drw ±0.2 dia | 3.4 photo ±0.5 | #232325; spun black with a turned rim | [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8), [TOP](https://www.pioneerdj.com/product-images/1725/8905956b-140f-4d09-b794-a0ac3bac06e1/cdj-2000_1.png), [ULIT](https://images.marktplaats.com/api/v1/hz-mp-pro-listing/images/16273b55-5dfb-4212-8db6-59d64426eb16?rule=ecg_mp_eps$_87.jpg) |
| CUE key (`key_cue`) | 1 | 28.99 drw ±0.2 dia | 3.4 photo ±0.5 | #232325; spun black with a turned rim | [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8), [TOP](https://www.pioneerdj.com/product-images/1725/8905956b-140f-4d09-b794-a0ac3bac06e1/cdj-2000_1.png), [ULIT](https://images.marktplaats.com/api/v1/hz-mp-pro-listing/images/16273b55-5dfb-4212-8db6-59d64426eb16?rule=ecg_mp_eps$_87.jpg) |
| Recess round a pair of search keys (`pair_well`) | 2 | 37.41 drw ±0.2 x 17.4 drw ±0.2 | 1.2 est ±0.4 | #141415; satin | [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8), [TOP](https://www.pioneerdj.com/product-images/1725/8905956b-140f-4d09-b794-a0ac3bac06e1/cdj-2000_1.png) |
| Search key (`key_search`) | 4 | 12.29 drw ±0.2 dia | 2.1 photo ±0.5 | #29292b; spun black | [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8), [UDECK](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201434/2026_03_09_14_22_57.jpg), [TOP](https://www.pioneerdj.com/product-images/1725/8905956b-140f-4d09-b794-a0ac3bac06e1/cdj-2000_1.png) |
| HOT CUE key (`key_hotcue`) | 3 | 21.83 drw ±0.2 x 10.8 drw ±0.2 | 1.9 photo ±0.5 | #1a1a1c; spun gloss black | [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8), [TOP](https://www.pioneerdj.com/product-images/1725/8905956b-140f-4d09-b794-a0ac3bac06e1/cdj-2000_1.png), [UDECK](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201434/2026_03_09_14_22_57.jpg) |
| REC / CALL mode key (`key_rec`) | 1 | 9.2 drw ±0.2 x 7.7 drw ±0.2 | 0.3 photo ±0.5 | #3a3a3c; satin | [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8), [TOP](https://www.pioneerdj.com/product-images/1725/8905956b-140f-4d09-b794-a0ac3bac06e1/cdj-2000_1.png) |
| Recess round REC / CALL (`rec_well`) | 1 | 23 drw ±0.2 x 12 drw ±0.2 | 1 est ±0.4 | #1b1b1d; matt | [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8), [TOP](https://www.pioneerdj.com/product-images/1725/8905956b-140f-4d09-b794-a0ac3bac06e1/cdj-2000_1.png) |
| Loop IN / OUT key (`key_loop`) | 2 | 13.06 drw ±0.2 dia | 1.2 photo ±0.5 | #e9a544; clear cap, frosted, lit amber | [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8), [UDISP](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201434/2026_03_09_14_22_53.jpg), [ULIT](https://images.marktplaats.com/api/v1/hz-mp-pro-listing/images/16273b55-5dfb-4212-8db6-59d64426eb16?rule=ecg_mp_eps$_87.jpg) |
| RELOOP / EXIT key (`key_reloop`) | 1 | 8 drw ±0.2 dia | -0.2 photo ±0.5 | #232325; satin | [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8), [TOP](https://www.pioneerdj.com/product-images/1725/8905956b-140f-4d09-b794-a0ac3bac06e1/cdj-2000_1.png) |
| Small round key (`key_small`) | 4 | 8.16 drw ±0.2 dia | 1.4 photo ±0.5 | #232325; satin | [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8), [TOP](https://www.pioneerdj.com/product-images/1725/8905956b-140f-4d09-b794-a0ac3bac06e1/cdj-2000_1.png), [TOP](https://www.pioneerdj.com/product-images/1725/8905956b-140f-4d09-b794-a0ac3bac06e1/cdj-2000_1.png) |
| DELETE key (`key_delete`) | 1 | 7.9 drw ±0.2 dia | -1.3 photo ±0.5 | #232325; satin | [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8), [TOP](https://www.pioneerdj.com/product-images/1725/8905956b-140f-4d09-b794-a0ac3bac06e1/cdj-2000_1.png) |
| TEMPO RESET key (`key_tempo_reset`) | 1 | 6.7 drw ±0.2 dia | -1.4 photo ±0.5 | #232325; satin | [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8), [UDECK](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201434/2026_03_09_14_22_57.jpg) |
| TEMPO range and MASTER TEMPO key (`key_range`) | 2 | 8 drw ±0.2 dia | 1.4 photo ±0.5 | #2c2c2e; spun black | [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8), [TOP](https://www.pioneerdj.com/product-images/1725/8905956b-140f-4d09-b794-a0ac3bac06e1/cdj-2000_1.png) |
| USB STOP key (`key_usb_stop`) | 1 | 7 drw ±0.2 dia | 1 photo ±0.5 | #232325; satin | [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8), [TOP](https://www.pioneerdj.com/product-images/1725/8905956b-140f-4d09-b794-a0ac3bac06e1/cdj-2000_1.png) |
| Guard ring of the eject key (`eject_guard`) | 1 | 23.4 drw ±0.2 dia | 2 photo ±0.5 | #3b3c3e; satin metal | [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8), [TOP](https://www.pioneerdj.com/product-images/1725/8905956b-140f-4d09-b794-a0ac3bac06e1/cdj-2000_1.png), [TOP](https://www.pioneerdj.com/product-images/1725/8905956b-140f-4d09-b794-a0ac3bac06e1/cdj-2000_1.png) |
| DISC EJECT key (`key_eject`) | 1 | 13.36 drw ±0.2 dia | 0.9 photo ±0.5 | #232325; satin | [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8), [TOP](https://www.pioneerdj.com/product-images/1725/8905956b-140f-4d09-b794-a0ac3bac06e1/cdj-2000_1.png) |
| DISC EJECT LOCK / UNLOCK slide switch (`switch_eject_lock`) | 1 | 9 drw ±0.2 x 8 drw ±0.2 | 1 photo ±1 | #29292b; satin | [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8), [TOP](https://www.pioneerdj.com/product-images/1725/8905956b-140f-4d09-b794-a0ac3bac06e1/cdj-2000_1.png), [UALL](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201434/2026_03_09_14_22_48.jpg) |
| Bay of the JOG MODE key (`mode_bay`) | 1 | 39 drw ±0.2 x 18 drw ±0.2 | 1.5 est ±0.4 | #161618; satin, bright edge | [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8), [TOP](https://www.pioneerdj.com/product-images/1725/8905956b-140f-4d09-b794-a0ac3bac06e1/cdj-2000_1.png) |
| VINYL lens (`lens_vinyl`) | 1 | 14.51 drw ±0.2 x 6.01 drw ±0.2 | 1 est ±0.4 | #3d6bff; clear, lit blue | [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8), [TOP](https://www.pioneerdj.com/product-images/1725/8905956b-140f-4d09-b794-a0ac3bac06e1/cdj-2000_1.png), [UDECK](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201434/2026_03_09_14_22_57.jpg) |
| CDJ lens (`lens_cdj`) | 1 | 14.51 drw ±0.2 x 6.01 drw ±0.2 | 1 est ±0.4 | #6b6d70; clear, grey when off | [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8), [TOP](https://www.pioneerdj.com/product-images/1725/8905956b-140f-4d09-b794-a0ac3bac06e1/cdj-2000_1.png) |
| JOG MODE key (`key_jog_mode`) | 1 | 15.2 drw ±0.2 x 12.2 drw ±0.2 | 0.6 photo ±0.6 | #1a1a1c; gloss black with a bevel | [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8), [TOP](https://www.pioneerdj.com/product-images/1725/8905956b-140f-4d09-b794-a0ac3bac06e1/cdj-2000_1.png) |
| VINYL SPEED ADJUST knob (`knob_vinyl`) | 2 | 14 drw ±0.2 dia | 15 drw ±0.3 | #262628; matt, white pointer over the edge | [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8), [M6](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=6), [FRONT](https://www.pioneerdj.com/product-images/1727/f3005b04-390a-4079-ab95-8770d7ddd049/cdj-2000_3.png) |
| JOG ADJUST knob (`knob_jog_adjust`) | 1 | 14.26 drw ±0.3 dia | 6.5 photo ±0.5 | #1c1c1e; turned rings on the cap, knurled side | [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8), [TOP](https://www.pioneerdj.com/product-images/1725/8905956b-140f-4d09-b794-a0ac3bac06e1/cdj-2000_1.png), [TOP](https://www.pioneerdj.com/product-images/1725/8905956b-140f-4d09-b794-a0ac3bac06e1/cdj-2000_1.png) |
| DIRECTION FWD / REV lever (`lever_direction`) | 1 | 16.8 drw ±0.2 x 14.6 drw ±0.2 | 13.6 photo ±0.4 | #4a4a49; satin grey, bright front edge | [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8), [M6](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=6), [TOP](https://www.pioneerdj.com/product-images/1725/8905956b-140f-4d09-b794-a0ac3bac06e1/cdj-2000_1.png) |
| REV lamp (`lens_rev`) | 1 | 11.5 drw ±0.2 x 5.5 drw ±0.2 | 1 est ±0.4 | #ff3b4b; clear, lit red | [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8), [TOP](https://www.pioneerdj.com/product-images/1725/8905956b-140f-4d09-b794-a0ac3bac06e1/cdj-2000_1.png), [UDECK](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201434/2026_03_09_14_22_57.jpg) |
| Slide sheet of the tempo slider (`tempo_sheet`) | 1 | 21.7 drw ±0.2 x 125.71 drw ±0.2 | 1 est ±0.3 | #3a3a3b; matt dark grey, white scale | [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8), [TOP](https://www.pioneerdj.com/product-images/1725/8905956b-140f-4d09-b794-a0ac3bac06e1/cdj-2000_1.png) |
| Tempo slider cap (`tempo_cap`) | 1 | cap 18 drw ±0.2 x 20 drw ±0.2 | 9 photo ±0.5 | #2b2b2d; gloss black, white line | [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8), [M6](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=6), [UDECK](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201434/2026_03_09_14_22_57.jpg) |
| Lamp at tempo 0 (`led_zero`) | 1 | 4.6 drw ±0.2 x 2.1 drw ±0.2 | 0.8 est ±0.3 | #c8d840 | [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8), [TOP](https://www.pioneerdj.com/product-images/1725/8905956b-140f-4d09-b794-a0ac3bac06e1/cdj-2000_1.png) |
| Cover of the top USB socket (`usb_cover`) | 1 | 18.51 drw ±0.2 x 12.86 drw ±0.2 | 2.2 est ±0.6 | #303032; matt | [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8), [ULIT](https://images.marktplaats.com/api/v1/hz-mp-pro-listing/images/16273b55-5dfb-4212-8db6-59d64426eb16?rule=ecg_mp_eps$_87.jpg), [TOP](https://www.pioneerdj.com/product-images/1725/8905956b-140f-4d09-b794-a0ac3bac06e1/cdj-2000_1.png) |
| SD card door (`sd_door`) | 1 | 33.5 drw ±0.2 x 15.98 drw ±0.2 | 2 est ±0.6 | #303032; matt | [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8), [TOP](https://www.pioneerdj.com/product-images/1725/8905956b-140f-4d09-b794-a0ac3bac06e1/cdj-2000_1.png) |
| Media lamp (`led_media`) | 1 | 4.4 drw ±0.2 x 1.8 drw ±0.2 | 0.8 est ±0.3 | #ff2a2a | [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8), [TOP](https://www.pioneerdj.com/product-images/1725/8905956b-140f-4d09-b794-a0ac3bac06e1/cdj-2000_1.png) |
| Media lamp SD (`led_media_sd`) | 1 | 4.4 drw ±0.2 x 1.8 drw ±0.2 | 0.8 est ±0.3 | #ffae20 | [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8), [TOP](https://www.pioneerdj.com/product-images/1725/8905956b-140f-4d09-b794-a0ac3bac06e1/cdj-2000_1.png) |
| STANDBY lamp (`led_standby`) | 1 | 1.6 photo ±0.3 dia | 0.8 est ±0.3 | #ff2020 | [TOP](https://www.pioneerdj.com/product-images/1725/8905956b-140f-4d09-b794-a0ac3bac06e1/cdj-2000_1.png), [TOP](https://www.pioneerdj.com/product-images/1725/8905956b-140f-4d09-b794-a0ac3bac06e1/cdj-2000_1.png) |
| Lamp over the disc slot (`lens_front`) | 1 | 80.5 photo ±0.6 x 3.77 photo ±0.6 | 0.8 est ±0.4 | #7fb4ff; clear, lit blue white | [M6](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=6), [FRONT](https://www.pioneerdj.com/product-images/1727/f3005b04-390a-4079-ab95-8770d7ddd049/cdj-2000_3.png), [TOP](https://www.pioneerdj.com/product-images/1725/8905956b-140f-4d09-b794-a0ac3bac06e1/cdj-2000_1.png) |
| Disc slot with its lips (`disc_slot`) | 1 | 122.03 photo ±0.6 x 5.1 photo ±0.6 | 0.3 est ±0.2 | #050505; black felt lips | [M6](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=6), [UFRONT](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201434/2026_03_09_14_23_02.jpg) |
| Shelf under the disc slot (`front_floor`) | 1 | 178.8 drw ±0.3 x 18 drw ±1 | 1.6 drw ±0.3 | #1b1b1d; satin, pale front edge | [M6](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=6), [M8](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=8), [FRONT](https://www.pioneerdj.com/product-images/1727/f3005b04-390a-4079-ab95-8770d7ddd049/cdj-2000_3.png) |
| Hole for the disc force eject pin (`eject_hole`) | 1 | 2.8 drw ±0.3 dia | 0.15 est ±0.1 | #020202 | [M6](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=6) |
| Disc force eject pin (`eject_pin`) | 1 | 21 photo ±3 x 83 photo ±5 | 4 est ±1 | #161617; satin | [UUND](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201434/2026_03_09_14_23_24.jpg), [S1](https://instrumentalparts.com/content/pdf/CDJ2000.pdf#page=3) |
| Rear screw (`screw_rear`) | 3 | 6.3 photo ±0.4 dia | 1.9 est ±0.4 | #242426; black | [REAR](https://www.pioneerdj.com/product-images/1726/da63e15b-7cc3-4449-9988-b165f4b48575/cdj-2000_2.png), [UREAR](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201434/2026_03_09_14_23_12.jpg) |
| Black screw beside the sockets (`screw_socket`) | 3 | 6.3 photo ±0.4 dia | 1.9 est ±0.4 | #242426; black | [REAR](https://www.pioneerdj.com/product-images/1726/da63e15b-7cc3-4449-9988-b165f4b48575/cdj-2000_2.png), [UREAR](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201434/2026_03_09_14_23_12.jpg) |
| Phono socket, right (`rca_red`) | 1 | 12 drw ±0.2 dia | 8.5 est ±1 | #b9babc; nickel, coloured core | [M6](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=6), [REAR](https://www.pioneerdj.com/product-images/1726/da63e15b-7cc3-4449-9988-b165f4b48575/cdj-2000_2.png), [UREAR](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201434/2026_03_09_14_23_12.jpg) |
| Phono socket, left (`rca_white`) | 1 | 12 drw ±0.2 dia | 8.5 est ±1 | #b9babc; nickel, coloured core | [M6](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=6), [REAR](https://www.pioneerdj.com/product-images/1726/da63e15b-7cc3-4449-9988-b165f4b48575/cdj-2000_2.png), [UREAR](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201434/2026_03_09_14_23_12.jpg) |
| Digital output socket (`rca_orange`) | 1 | 12 drw ±0.2 dia | 8.5 est ±1 | #b9babc; nickel, coloured core | [M6](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=6), [REAR](https://www.pioneerdj.com/product-images/1726/da63e15b-7cc3-4449-9988-b165f4b48575/cdj-2000_2.png), [UREAR](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201434/2026_03_09_14_23_12.jpg) |
| CONTROL jack 3.5 mm (`jack_control`) | 1 | 10 drw ±0.2 dia | 1.2 est ±0.5 | #141415; black | [M6](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=6), [REAR](https://www.pioneerdj.com/product-images/1726/da63e15b-7cc3-4449-9988-b165f4b48575/cdj-2000_2.png) |
| LINK socket RJ45 (`rj45`) | 1 | 21.48 drw ±0.2 x 16.75 drw ±0.2 | 1 est ±0.5 | #101011; black frame, metal shell | [M6](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=6), [REAR](https://www.pioneerdj.com/product-images/1726/da63e15b-7cc3-4449-9988-b165f4b48575/cdj-2000_2.png) |
| USB type B socket (`usb_b`) | 1 | 8.51 drw ±0.2 x 7.84 drw ±0.2 | 1 est ±0.5 | #b9babc | [M6](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=6), [REAR](https://www.pioneerdj.com/product-images/1726/da63e15b-7cc3-4449-9988-b165f4b48575/cdj-2000_2.png), [UREAR](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201434/2026_03_09_14_23_12.jpg) |
| AC inlet, two pins (IEC C8) (`ac_inlet`) | 1 | 19.2 drw ±0.2 x 12 drw ±0.2 | 1 est ±0.5 | #121213; black, satin | [M6](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=6), [UREAR](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201434/2026_03_09_14_23_12.jpg) |
| Security slot (`lock_slot`) | 1 | 7.1 drw ±0.2 x 3.1 drw ±0.2 | 0.15 est ±0.1 | #030303 | [M6](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=6), [REAR](https://www.pioneerdj.com/product-images/1726/da63e15b-7cc3-4449-9988-b165f4b48575/cdj-2000_2.png), [UREAR](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201434/2026_03_09_14_23_12.jpg) |
| Power key (`power_key`) | 1 | 15.5 drw ±0.2 x 11.9 drw ±0.2 | 2 est ±1 | #1b1b1d; satin | [M6](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-2000/CDJ-2000_DRB1475_manual.pdf#page=6), [REAR](https://www.pioneerdj.com/product-images/1726/da63e15b-7cc3-4449-9988-b165f4b48575/cdj-2000_2.png), [UREAR](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201434/2026_03_09_14_23_12.jpg) |

## How each piece is built

- **Upper shell (control panel)**: Pull the end outline 320 mm wide, trim it with the front outline. Cut the valley, the recess and the slot. Leather grain about 0.6 mm on the outside only.
- **Left key column (top of the shell)**: Part of the upper shell: kept as a plate of its own so that openings and print are cut here.
- **Right key column (top of the shell)**: Part of the upper shell, see the left column.
- **Centre panel**: 230.0 x 252.9 mm, jog hole 216.1 mm. Brushing runs front to rear.
- **Lower chassis**: Front outline trimmed with the end outline. Cut the wells, hollows, the plate opening and the pockets. Set the rear wall on.
- **Bottom plate**: Sheet of 1 mm to the outline, slots cut through, wells pressed 3 mm in.
- **Screw of the bottom plate**: Block or disc of the given size with the edges rounded by 0.3 mm.
- **Screw that holds the upper shell**: Block or disc of the given size with the edges rounded by 0.3 mm.
- **Rubber foot (insulator)**: Revolve.
- **Foot screw**: Block or disc of the given size with the edges rounded by 0.3 mm.
- **Display housing**: Pull the end outline 230 mm wide. Let the glass panel in.
- **Display panel (glass)**: Sheet with the clear window; all keys come through it.
- **Colour LCD 6.1 inch**: Block or disc of the given size with the edges rounded by 0.3 mm.
- **Device select key (blue frame)**: Clear frame, black cap 1.4 mm narrower on each side.
- **Device select key**: Clear frame, black cap 1.4 mm narrower on each side.
- **Browse mode key**: Clear frame, black cap 1.4 mm narrower on each side.
- **BACK key**: Oval cap with a short raised bar.
- **TAG TRACK / REMOVE key**: Join the 2 solids of the profile.
- **TIME MODE / AUTO CUE key**: Join the 2 solids of the profile.
- **Lens ring round the browse dial**: Join the 2 solids of the profile.
- **Browse dial (rotary selector)**: Join the 2 solids of the profile and take the 15 cut ones away.
- **Needle search touch strip**: Block or disc of the given size with the edges rounded by 0.3 mm.
- **Jog dial ring with finger dimples**: Revolve the flank. Cut 24 balls. Set 72 domes.
- **Jog plate**: Disc with a clear bevelled rim; rings about 0.5 mm apart in the black sheet.
- **Jog display window**: Block or disc of the given size with the edges rounded by 0.3 mm.
- **Bezel round the jog**: Revolve the profile.
- **PLAY / PAUSE key**: Revolve cap and ring. Turned lines from the middle.
- **CUE key**: Revolve cap and ring. Turned lines from the middle.
- **Recess round a pair of search keys**: Join the 1 solids of the profile and take the 2 cut ones away.
- **Search key**: Join the 1 solids of the profile.
- **HOT CUE key**: Join the 2 solids of the profile.
- **REC / CALL mode key**: Join the 1 solids of the profile.
- **Recess round REC / CALL**: Block or disc of the given size with the edges rounded by 0.3 mm.
- **Loop IN / OUT key**: Join the 2 solids of the profile.
- **RELOOP / EXIT key**: Join the 3 solids of the profile.
- **Small round key**: Join the 2 solids of the profile.
- **DELETE key**: Join the 2 solids of the profile.
- **TEMPO RESET key**: Join the 2 solids of the profile.
- **TEMPO range and MASTER TEMPO key**: Join the 1 solids of the profile.
- **USB STOP key**: Join the 2 solids of the profile.
- **Guard ring of the eject key**: Revolve the profile.
- **DISC EJECT key**: Join the 1 solids of the profile.
- **DISC EJECT LOCK / UNLOCK slide switch**: Join the 4 solids of the profile.
- **Bay of the JOG MODE key**: Join the 2 solids of the profile and take the 1 cut ones away.
- **VINYL lens**: Block or disc of the given size with the edges rounded by 0.3 mm.
- **CDJ lens**: Block or disc of the given size with the edges rounded by 0.3 mm.
- **JOG MODE key**: Join the 1 solids of the profile.
- **VINYL SPEED ADJUST knob**: Skirt, 18 flutes, bevelled top. White pointer over top and side.
- **JOG ADJUST knob**: Knurled barrel, cap with turned rings, pointer.
- **DIRECTION FWD / REV lever**: Tapered blade 5 mm thick with a sloped flat top.
- **REV lamp**: Block or disc of the given size with the edges rounded by 0.3 mm.
- **Slide sheet of the tempo slider**: Join the 1 solids of the profile and take the 1 cut ones away.
- **Tempo slider cap**: Two ridges with a dish between; white line in the dish.
- **Lamp at tempo 0**: Block or disc of the given size with the edges rounded by 0.3 mm.
- **Cover of the top USB socket**: Join the 3 solids of the profile.
- **SD card door**: Join the 3 solids of the profile.
- **Media lamp**: Block or disc of the given size with the edges rounded by 0.3 mm.
- **Media lamp SD**: Block or disc of the given size with the edges rounded by 0.3 mm.
- **STANDBY lamp**: Block or disc of the given size with the edges rounded by 0.3 mm.
- **Lamp over the disc slot**: Join the 1 solids of the profile.
- **Disc slot with its lips**: Block or disc of the given size with the edges rounded by 0.3 mm.
- **Shelf under the disc slot**: Join the 1 solids of the profile.
- **Hole for the disc force eject pin**: Block or disc of the given size with the edges rounded by 0.3 mm.
- **Disc force eject pin**: Join the 3 solids of the profile.
- **Rear screw**: Block or disc of the given size with the edges rounded by 0.3 mm.
- **Black screw beside the sockets**: Block or disc of the given size with the edges rounded by 0.3 mm.
- **Phono socket, right**: Join the 4 solids of the profile.
- **Phono socket, left**: Join the 4 solids of the profile.
- **Digital output socket**: Join the 4 solids of the profile.
- **CONTROL jack 3.5 mm**: Join the 2 solids of the profile.
- **LINK socket RJ45**: Join the 3 solids of the profile.
- **USB type B socket**: Join the 4 solids of the profile.
- **AC inlet, two pins (IEC C8)**: Join the 6 solids of the profile.
- **Security slot**: Block or disc of the given size with the edges rounded by 0.3 mm.
- **Power key**: Join the 2 solids of the profile.

## What each control does

- PLAY/PAUSE: starts and stops.
- CUE: sets and returns to the cue point.
- Jog dial: scratches in VINYL mode, bends pitch in CDJ mode.
- Rotary selector: scrolls the list, push to load.
- TEMPO slider: speed, 0 in the middle, faster toward the player.

## Leave blank

- Maker and partner logos (`brand_mark` zones).
