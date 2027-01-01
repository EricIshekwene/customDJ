# CDJ-900NXS: build brief

Black table-top media player 320 x 402 mm: large jog dial, level colour display on a raised slab at the rear, key columns left and right, four thick round feet that are one piece with the chassis.

Body 320 x 401.8 mm, top face 87.5 mm above the desk. Face of the display housing: level, 3 mm above the deck; its rear edge is the inner of two lines in the top drawing (y 3.24), the outer one (y 0) is the lower edge of the leaning rear wall (`faces.screen` in `assembly.json`) leans 0 degrees toward the player; pieces and prints with `on: screen` lie on it at `uv`. Sloped front lip with the model name: 87.5 at y 382 to 82.4 at y 396.5 (`faces.lip` in `assembly.json`) leans 19.4 degrees toward the player; pieces and prints with `on: lip` lie on it at `uv`. Read `parts.json` for every piece, `assembly.json` for where each goes, `images.json` for reference pictures.

## Start from

The CDJ-2000NXS: jog, knob, slider and body shape are close; display slab is level here, no needle strip, no SD slot.

## New shapes

- level display slab with overhanging rear wall
- lit ring keys BEAT DIVIDE and BEAT SYNC
- lit keys in a well (REV, VINYL)
- feet as part of the chassis

## Pieces

| piece | count | size (mm) | height | colour and finish | look at |
| --- | --- | --- | --- | --- | --- |
| Upper shell (control panel) (`control_panel`) | 1 | 320 pub x 384.3 drw ±0.3 | 47.8 drw ±0.3 | #1f1f21; fine leather grain, matt | [M14](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=14), [M16](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=16), [S3](https://instrumentalparts.com/content/pdf/cdj900nxs_part_1.pdf#page=3) |
| Left key column (top of the shell) (`panel_left_cover`) | 1 | 42.55 drw ±0.3 x 361.5 drw ±0.3 | 3 est ±1 | #1f1f21; fine leather grain, matt | [M14](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=14), [HERO](https://www.pioneerdj.com/product-images/1870/a0be9511-c920-4fe7-a973-b27ced0edb8b/cdj-900nxs_2.png) |
| Right key column (top of the shell) (`panel_right_cover`) | 1 | 42.55 drw ±0.3 x 361.5 drw ±0.3 | 3 est ±1 | #1f1f21; fine leather grain, matt | [M14](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=14), [HERO](https://www.pioneerdj.com/product-images/1870/a0be9511-c920-4fe7-a973-b27ced0edb8b/cdj-900nxs_2.png) |
| Centre panel (`panel_top_cover`) | 1 | 230.1 drw ±0.3 x 252.05 drw ±0.3 | 3 est ±1 | #1c1c1e; smooth, satin | [M14](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=14), [HERO](https://www.pioneerdj.com/product-images/1870/a0be9511-c920-4fe7-a973-b27ced0edb8b/cdj-900nxs_2.png) |
| Lower chassis (`chassis`) | 1 | 311 drw ±4 x 387 est ±4 | 58.6 drw ±0.3 | #161617; fine texture, matt | [S1](https://instrumentalparts.com/content/pdf/cdj900nxs_part_1.pdf#page=1), [M16](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=16), [REAR](https://www.pioneerdj.com/product-images/1872/85a3780b-cfa6-496a-b61e-456e758707db/cdj-900nxs_4.png) |
| Foot (one piece with the chassis) (`foot`) | 4 | 59.6 drw ±0.3 dia | 39.7 drw ±0.3 | #1a1a1b; satin, a fine groove at 29 mm | [M16](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=16), [REAR](https://www.pioneerdj.com/product-images/1872/85a3780b-cfa6-496a-b61e-456e758707db/cdj-900nxs_4.png), [MIR3](https://djworx.com/wp-content/uploads/2013/11/PEE_CDJ-900-Nexus_3QUARTER_BLACK-BG_HR.jpg) |
| Pad under the foot (cushion) (`foot_pad`) | 4 | 20 drw ±0.3 dia | 1.1 drw ±0.3 | #5a5b5d; matt | [M16](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=16), [S1](https://instrumentalparts.com/content/pdf/cdj900nxs_part_1.pdf#page=1), [REAR](https://www.pioneerdj.com/product-images/1872/85a3780b-cfa6-496a-b61e-456e758707db/cdj-900nxs_4.png) |
| Bottom plate (`bottom_plate`) | 1 | 189.6 est ±5 x 251 est ±5 | 1 est ±0.3 | #a9adb0; matt zinc plated (est) | [S1](https://instrumentalparts.com/content/pdf/cdj900nxs_part_1.pdf#page=1) |
| Screw of the bottom plate and shell (`screw_plate`) | 9 | 5.6 est ±0.4 dia | 1.8 est ±0.4 | #a9aaac | [S1](https://instrumentalparts.com/content/pdf/cdj900nxs_part_1.pdf#page=1) |
| Disc force eject pin (`eject_pin`) | 1 | 50 est ±6 x 9 est ±3 | 1.6 est ±0.5 | #8a8b8d | [S1](https://instrumentalparts.com/content/pdf/cdj900nxs_part_1.pdf#page=1) |
| Display housing (`display_housing`) | 1 | 230 drw ±0.3 x 128.3 drw ±0.3 | 28.9 drw ±0.3 | #121213; gloss black rear wall, satin edges, bright bevel in front | [M14](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=14), [M16](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=16), [LEFT](https://www.pioneerdj.com/product-images/1873/ae0ba11c-0a3d-40a9-8169-99ebe84fcf9d/cdj-900nxs_5.png) |
| Sheet of the display housing (`display_sheet`) | 1 | 223.9 drw ±0.3 x 120.2 drw ±0.3 | 0.5 est ±0.2 | #0d0d0e; gloss black | [M14](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=14), [S3](https://instrumentalparts.com/content/pdf/cdj900nxs_part_1.pdf#page=3), [HERO](https://www.pioneerdj.com/product-images/1870/a0be9511-c920-4fe7-a973-b27ced0edb8b/cdj-900nxs_2.png) |
| Display window with the colour LCD (`lcd`) | 1 | 148.7 drw ±0.2 x 75.8 drw ±0.2 | 0.6 est ±0.2 | #0a0b0e; black when off, blue and black pages when on | [M14](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=14), [TOP](https://www.pioneerdj.com/product-images/1869/5a940d24-a16f-443e-ab64-cbac38ee3005/cdj-900nxs_1.png), [UTOP](https://images.marktplaats.com/api/v1/hz-mp-pro-listing/images/19a03ca5-1b0f-4c3b-a7e8-0f7478edd0e9?rule=ecg_mp_eps$_87.jpg) |
| Browse mode key (`key_mode`) | 4 | 29.7 drw ±0.2 x 8.2 drw ±0.2 | 1.5 drw ±0.2 | #1a1a1c; gloss black, bevelled | [M14](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=14), [M16](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=16), [HERO](https://www.pioneerdj.com/product-images/1870/a0be9511-c920-4fe7-a973-b27ced0edb8b/cdj-900nxs_2.png) |
| Device select key (`key_device`) | 4 | 15.2 drw ±0.2 x 8.2 drw ±0.2 | 1.5 drw ±0.2 | #1a1a1c; gloss black, bevelled | [M14](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=14), [HERO](https://www.pioneerdj.com/product-images/1870/a0be9511-c920-4fe7-a973-b27ced0edb8b/cdj-900nxs_2.png) |
| BACK key (`key_back`) | 1 | 15.13 drw ±0.2 x 8.37 drw ±0.2 | 1.2 photo ±0.5 | #1a1a1c; satin | [M14](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=14), [TOP](https://www.pioneerdj.com/product-images/1869/5a940d24-a16f-443e-ab64-cbac38ee3005/cdj-900nxs_1.png) |
| TAG TRACK / REMOVE key (`key_tag`) | 1 | 8.26 drw ±0.2 dia | 1.4 photo ±0.4 | #1d1d1f; gloss black, domed | [M14](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=14), [HERO](https://www.pioneerdj.com/product-images/1870/a0be9511-c920-4fe7-a973-b27ced0edb8b/cdj-900nxs_2.png) |
| Small round key of the display housing (`key_display`) | 2 | 6.37 drw ±0.2 dia | 1.3 photo ±0.4 | #1d1d1f; gloss black, domed | [M14](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=14), [HERO](https://www.pioneerdj.com/product-images/1870/a0be9511-c920-4fe7-a973-b27ced0edb8b/cdj-900nxs_2.png) |
| Dished ring round the browse dial (`browse_ring`) | 1 | 29.26 drw ±0.2 dia | 1 drw ±0.2 | #0f0f10; gloss black | [M14](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=14), [M16](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=16), [HERO](https://www.pioneerdj.com/product-images/1870/a0be9511-c920-4fe7-a973-b27ced0edb8b/cdj-900nxs_2.png) |
| Browse dial (rotary selector) (`browse_dial`) | 1 | 18.67 drw ±0.2 dia | 13.7 drw ±0.2 | #17171a; spun aluminium cap in a black grip with scallops | [M14](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=14), [M16](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=16), [HERO](https://www.pioneerdj.com/product-images/1870/a0be9511-c920-4fe7-a973-b27ced0edb8b/cdj-900nxs_2.png) |
| Jog dial ring with finger dimples (`jog_ring`) | 1 | 204.4 drw ±0.3 dia | 15.1 drw ±0.3 | #2b2b2d; black, satin | [M14](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=14), [M16](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=16), [HERO](https://www.pioneerdj.com/product-images/1870/a0be9511-c920-4fe7-a973-b27ced0edb8b/cdj-900nxs_2.png) |
| Jog plate (`jog_plate`) | 1 | 170.6 drw ±0.3 dia | 18.1 drw ±0.3 | #8d8d8c; fine blasted, black bevelled rim | [M14](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=14), [M16](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=16), [TOP](https://www.pioneerdj.com/product-images/1869/5a940d24-a16f-443e-ab64-cbac38ee3005/cdj-900nxs_1.png) |
| Jog display window (`jog_display`) | 1 | 80.37 drw ±0.2 dia | 1 est ±0.4 | #060607; gloss black | [M14](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=14), [TOP](https://www.pioneerdj.com/product-images/1869/5a940d24-a16f-443e-ab64-cbac38ee3005/cdj-900nxs_1.png), [UTOP](https://images.marktplaats.com/api/v1/hz-mp-pro-listing/images/19a03ca5-1b0f-4c3b-a7e8-0f7478edd0e9?rule=ecg_mp_eps$_87.jpg) |
| Bezel round the jog (`jog_well`) | 1 | 215.7 drw ±0.3 dia | 4.25 est ±1 | #1f2022; satin, bright edge | [M14](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=14), [HERO](https://www.pioneerdj.com/product-images/1870/a0be9511-c920-4fe7-a973-b27ced0edb8b/cdj-900nxs_2.png) |
| PLAY / PAUSE key (`key_play`) | 1 | 28.95 drw ±0.2 dia | 1.6 photo ±0.3 | #1b1b1d; spun black, lit sign | [M14](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=14), [HERO](https://www.pioneerdj.com/product-images/1870/a0be9511-c920-4fe7-a973-b27ced0edb8b/cdj-900nxs_2.png), [URIGHT](https://images.marktplaats.com/api/v1/hz-mp-pro-listing/images/fddca41d-3328-4adc-81fc-d6e3ffbaaf41?rule=ecg_mp_eps$_87.jpg) |
| CUE key (`key_cue`) | 1 | 28.95 drw ±0.2 dia | 1.6 photo ±0.3 | #1b1b1d; spun black, lit sign | [M14](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=14), [HERO](https://www.pioneerdj.com/product-images/1870/a0be9511-c920-4fe7-a973-b27ced0edb8b/cdj-900nxs_2.png), [URIGHT](https://images.marktplaats.com/api/v1/hz-mp-pro-listing/images/fddca41d-3328-4adc-81fc-d6e3ffbaaf41?rule=ecg_mp_eps$_87.jpg) |
| Recess round a pair of search keys (`pair_well`) | 2 | 32.95 drw ±0.2 x 16.03 drw ±0.2 | 1.2 est ±0.4 | #141415; satin | [M14](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=14), [HERO](https://www.pioneerdj.com/product-images/1870/a0be9511-c920-4fe7-a973-b27ced0edb8b/cdj-900nxs_2.png) |
| Search key (`key_search`) | 4 | 12.47 drw ±0.2 dia | 1.6 photo ±0.4 | #1b1b1d; spun black | [M14](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=14), [HERO](https://www.pioneerdj.com/product-images/1870/a0be9511-c920-4fe7-a973-b27ced0edb8b/cdj-900nxs_2.png) |
| BEAT DIVIDE key (`key_divide`) | 5 | 12.36 drw ±0.2 dia | 1 photo ±0.4 | #19191b; satin black cap in a clear ring, lit orange | [M14](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=14), [CDIV](https://images.microcms-assets.io/assets/3b9e29ce734e49babfedb3f8d1e728e3/a5c24ea817374c8599ab974117e0f6f6/230D2145-345D-4F31-BFA8-CB6E96A82741.jpg), [HERO](https://www.pioneerdj.com/product-images/1870/a0be9511-c920-4fe7-a973-b27ced0edb8b/cdj-900nxs_2.png) |
| Loop IN / OUT key (`key_loop`) | 2 | 13.87 drw ±0.2 dia | 1.4 photo ±0.4 | #f0c36a; clear cap, frosted, lit amber | [M14](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=14), [CDIV](https://images.microcms-assets.io/assets/3b9e29ce734e49babfedb3f8d1e728e3/a5c24ea817374c8599ab974117e0f6f6/230D2145-345D-4F31-BFA8-CB6E96A82741.jpg), [UTOP](https://images.marktplaats.com/api/v1/hz-mp-pro-listing/images/19a03ca5-1b0f-4c3b-a7e8-0f7478edd0e9?rule=ecg_mp_eps$_87.jpg) |
| RELOOP / EXIT key (`key_reloop`) | 1 | 8.35 drw ±0.2 dia | 1 photo ±0.4 | #232325; satin | [M14](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=14), [HERO](https://www.pioneerdj.com/product-images/1870/a0be9511-c920-4fe7-a973-b27ced0edb8b/cdj-900nxs_2.png) |
| Small round key (`key_small`) | 3 | 8.24 drw ±0.2 dia | 1.6 photo ±0.4 | #1d1d1f; gloss black, domed | [M14](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=14), [HERO](https://www.pioneerdj.com/product-images/1870/a0be9511-c920-4fe7-a973-b27ced0edb8b/cdj-900nxs_2.png) |
| SLIP key with a red lens (`key_slip`) | 1 | 8.24 drw ±0.2 dia | 1.6 photo ±0.4 | #1d1d1f; gloss black, domed | [M14](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=14), [HERO](https://www.pioneerdj.com/product-images/1870/a0be9511-c920-4fe7-a973-b27ced0edb8b/cdj-900nxs_2.png) |
| MEMORY key (`key_memory`) | 1 | 7.11 drw ±0.2 dia | 1.5 photo ±0.4 | #1d1d1f; gloss black, domed | [M14](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=14), [HERO](https://www.pioneerdj.com/product-images/1870/a0be9511-c920-4fe7-a973-b27ced0edb8b/cdj-900nxs_2.png) |
| DELETE key (`key_delete`) | 1 | 7.44 drw ±0.2 dia | 0.4 photo ±0.4 | #232325; satin | [M14](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=14), [HERO](https://www.pioneerdj.com/product-images/1870/a0be9511-c920-4fe7-a973-b27ced0edb8b/cdj-900nxs_2.png) |
| TEMPO range key (`key_range`) | 1 | 8.13 drw ±0.2 dia | 1.6 photo ±0.4 | #1d1d1f; gloss black, domed | [M14](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=14), [CSYNC](https://images.microcms-assets.io/assets/3b9e29ce734e49babfedb3f8d1e728e3/7e4b804879c34e538378ac021e746e36/0DFAB7FD-B976-444A-9754-F07013096909.jpg) |
| MASTER TEMPO key with a red lens (`key_mt`) | 1 | 8.58 drw ±0.2 dia | 1.7 photo ±0.4 | #1d1d1f; gloss black, domed | [M14](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=14), [HERO](https://www.pioneerdj.com/product-images/1870/a0be9511-c920-4fe7-a973-b27ced0edb8b/cdj-900nxs_2.png) |
| BEAT SYNC key (`key_sync`) | 1 | 12.88 drw ±0.2 dia | 1.3 photo ±0.4 | #141415; satin black cap in a clear ring, lit white | [M14](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=14), [CSYNC](https://images.microcms-assets.io/assets/3b9e29ce734e49babfedb3f8d1e728e3/7e4b804879c34e538378ac021e746e36/0DFAB7FD-B976-444A-9754-F07013096909.jpg), [HERO](https://www.pioneerdj.com/product-images/1870/a0be9511-c920-4fe7-a973-b27ced0edb8b/cdj-900nxs_2.png) |
| BEAT SYNC MASTER key (`key_master`) | 1 | 12.89 drw ±0.2 dia | 1.3 photo ±0.4 | #141415; satin black cap in a clear ring, lit orange | [M14](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=14), [CSYNC](https://images.microcms-assets.io/assets/3b9e29ce734e49babfedb3f8d1e728e3/7e4b804879c34e538378ac021e746e36/0DFAB7FD-B976-444A-9754-F07013096909.jpg), [HERO](https://www.pioneerdj.com/product-images/1870/a0be9511-c920-4fe7-a973-b27ced0edb8b/cdj-900nxs_2.png) |
| Recess round SYNC and MASTER (`sync_well`) | 1 | 35.96 drw ±0.2 x 16.38 drw ±0.2 | 0.9 est ±0.4 | #19191b; satin | [M14](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=14), [CSYNC](https://images.microcms-assets.io/assets/3b9e29ce734e49babfedb3f8d1e728e3/7e4b804879c34e538378ac021e746e36/0DFAB7FD-B976-444A-9754-F07013096909.jpg) |
| USB STOP key (`key_usb_stop`) | 1 | 7.2 drw ±0.2 dia | 1 photo ±0.4 | #232325; satin | [M14](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=14), [HERO](https://www.pioneerdj.com/product-images/1870/a0be9511-c920-4fe7-a973-b27ced0edb8b/cdj-900nxs_2.png) |
| Guard ring of the eject key (`eject_guard`) | 1 | 23.12 drw ±0.2 dia | 2.1 drw ±0.2 | #19191b; satin black | [M14](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=14), [M16](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=16), [HERO](https://www.pioneerdj.com/product-images/1870/a0be9511-c920-4fe7-a973-b27ced0edb8b/cdj-900nxs_2.png) |
| DISC EJECT key (`key_eject`) | 1 | 12.33 drw ±0.2 dia | -0.6 photo ±0.4 | #232325; satin | [M14](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=14), [HERO](https://www.pioneerdj.com/product-images/1870/a0be9511-c920-4fe7-a973-b27ced0edb8b/cdj-900nxs_2.png) |
| Well of the DIRECTION key (`key_rev_well`) | 1 | 22.61 drw ±0.2 x 14.25 drw ±0.2 | 2.6 est ±1 | #0e0e0f; satin black | [M14](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=14), [HERO](https://www.pioneerdj.com/product-images/1870/a0be9511-c920-4fe7-a973-b27ced0edb8b/cdj-900nxs_2.png) |
| DIRECTION REV key (`key_rev`) | 1 | 18.6 drw ±1 x 10.9 drw ±1 | 0.4 photo ±0.5 | #ff6a4a; clear, frosted, lit | [M14](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=14), [HERO](https://www.pioneerdj.com/product-images/1870/a0be9511-c920-4fe7-a973-b27ced0edb8b/cdj-900nxs_2.png), [TOP](https://www.pioneerdj.com/product-images/1869/5a940d24-a16f-443e-ab64-cbac38ee3005/cdj-900nxs_1.png) |
| Well of the JOG MODE key (`key_vinyl_well`) | 1 | 22.42 drw ±0.2 x 14.27 drw ±0.2 | 2.6 est ±1 | #0e0e0f; satin black | [M14](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=14), [HERO](https://www.pioneerdj.com/product-images/1870/a0be9511-c920-4fe7-a973-b27ced0edb8b/cdj-900nxs_2.png) |
| JOG MODE VINYL key (`key_vinyl`) | 1 | 18.6 drw ±1 x 10.9 drw ±1 | 0.1 photo ±0.5 | #2f7dff; clear, frosted, lit | [M14](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=14), [HERO](https://www.pioneerdj.com/product-images/1870/a0be9511-c920-4fe7-a973-b27ced0edb8b/cdj-900nxs_2.png), [TOP](https://www.pioneerdj.com/product-images/1869/5a940d24-a16f-443e-ab64-cbac38ee3005/cdj-900nxs_1.png) |
| VINYL SPEED ADJUST knob (`knob_vinyl`) | 1 | 14.24 drw ±0.2 dia | 15 drw ±0.3 | #262628; matt, white pointer over the edge | [M14](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=14), [M16](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=16), [HERO](https://www.pioneerdj.com/product-images/1870/a0be9511-c920-4fe7-a973-b27ced0edb8b/cdj-900nxs_2.png) |
| Slide sheet of the tempo slider (`tempo_sheet`) | 1 | 22.13 drw ±0.2 x 125.76 drw ±0.2 | 1 est ±0.3 | #2c2c2e; matt dark grey, white scale | [M14](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=14), [HERO](https://www.pioneerdj.com/product-images/1870/a0be9511-c920-4fe7-a973-b27ced0edb8b/cdj-900nxs_2.png) |
| Tempo slider cap (`tempo_cap`) | 1 | cap 18 drw ±0.2 x 20 drw ±0.2 | 9.2 drw ±0.3 | #2b2b2d; gloss black, white line | [M14](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=14), [M16](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=16), [HERO](https://www.pioneerdj.com/product-images/1870/a0be9511-c920-4fe7-a973-b27ced0edb8b/cdj-900nxs_2.png) |
| Cover of the top USB socket (`usb_cover`) | 1 | 18.74 drw ±0.2 x 13.01 drw ±0.2 | 2.4 drw ±0.3 | #303032; matt | [M14](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=14), [M16](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=16), [HERO](https://www.pioneerdj.com/product-images/1870/a0be9511-c920-4fe7-a973-b27ced0edb8b/cdj-900nxs_2.png) |
| USB lamp (`led_usb`) | 1 | 4.18 drw ±0.2 x 1.66 drw ±0.2 | 0.8 est ±0.3 | #ff2a2a | [M14](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=14), [TOP](https://www.pioneerdj.com/product-images/1869/5a940d24-a16f-443e-ab64-cbac38ee3005/cdj-900nxs_1.png) |
| SLIP LOOP lamp (`led_slip`) | 1 | 4.18 drw ±0.2 x 1.66 drw ±0.2 | 0.8 est ±0.3 | #ff3a20 | [M14](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=14), [TOP](https://www.pioneerdj.com/product-images/1869/5a940d24-a16f-443e-ab64-cbac38ee3005/cdj-900nxs_1.png) |
| STANDBY lamp (`led_standby`) | 1 | 1.4 photo ±0.3 dia | 0.8 est ±0.3 | #ff2020 | [M14](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=14), [TOP](https://www.pioneerdj.com/product-images/1869/5a940d24-a16f-443e-ab64-cbac38ee3005/cdj-900nxs_1.png) |
| Disc slot with its lips (`disc_slot`) | 1 | 121.9 drw ±0.3 x 5.2 drw ±0.3 | 0.3 est ±0.2 | #050505; black felt lips | [M16](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=16), [FRONT](https://www.pioneerdj.com/product-images/1871/4b9c6ed4-0e19-4e52-9f23-9b471e1950fb/cdj-900nxs_3.png) |
| Hole for the disc force eject pin (`eject_hole`) | 1 | 1.6 est ±0.5 dia | 0.15 est ±0.1 | #020202 | [M16](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=16), [MIRR](https://djworx.com/wp-content/uploads/2013/11/PEE_CDJ-900-Nexus_HERO_BLACK-BG_HR.jpg) |
| Rear screw (`screw_rear`) | 3 | 7 photo ±0.3 dia | 1.6 est ±0.4 | #2c2c2e; black | [REAR](https://www.pioneerdj.com/product-images/1872/85a3780b-cfa6-496a-b61e-456e758707db/cdj-900nxs_4.png) |
| Screw between the sockets (`screw_socket`) | 3 | 6.1 photo ±0.3 dia | 1.6 est ±0.4 | #6a6b6d | [REAR](https://www.pioneerdj.com/product-images/1872/85a3780b-cfa6-496a-b61e-456e758707db/cdj-900nxs_4.png) |
| Phono socket, right (`rca_red`) | 1 | 12.6 photo ±0.4 dia | 8.5 est ±1 | #c2c4c6; nickel, coloured core | [M16](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=16), [REAR](https://www.pioneerdj.com/product-images/1872/85a3780b-cfa6-496a-b61e-456e758707db/cdj-900nxs_4.png) |
| Phono socket, left (`rca_white`) | 1 | 12.6 photo ±0.4 dia | 8.5 est ±1 | #c2c4c6; nickel, coloured core | [M16](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=16), [REAR](https://www.pioneerdj.com/product-images/1872/85a3780b-cfa6-496a-b61e-456e758707db/cdj-900nxs_4.png) |
| Digital output socket (`rca_orange`) | 1 | 12.6 photo ±0.4 dia | 8.5 est ±1 | #c2c4c6; nickel, coloured core | [M16](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=16), [REAR](https://www.pioneerdj.com/product-images/1872/85a3780b-cfa6-496a-b61e-456e758707db/cdj-900nxs_4.png) |
| CONTROL jack 3.5 mm (`jack_control`) | 1 | 8.72 drw ±0.2 dia | 1.2 est ±0.5 | #141415; black | [M16](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=16), [REAR](https://www.pioneerdj.com/product-images/1872/85a3780b-cfa6-496a-b61e-456e758707db/cdj-900nxs_4.png) |
| LINK socket RJ45 (`rj45`) | 1 | 20.99 drw ±0.2 x 17.74 drw ±0.2 | 1 est ±0.5 | #101011; black frame, metal shell | [M16](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=16), [REAR](https://www.pioneerdj.com/product-images/1872/85a3780b-cfa6-496a-b61e-456e758707db/cdj-900nxs_4.png) |
| USB type B socket (`usb_b`) | 1 | 15.99 drw ±0.2 x 15.99 drw ±0.2 | 0.6 est ±0.5 | #b9babc | [M16](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=16), [REAR](https://www.pioneerdj.com/product-images/1872/85a3780b-cfa6-496a-b61e-456e758707db/cdj-900nxs_4.png) |
| AC inlet, two pins (IEC C8) (`ac_inlet`) | 1 | 20.71 drw ±0.2 x 12.45 drw ±0.2 | 1 est ±0.6 | #121213; black, satin | [M16](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=16), [REAR](https://www.pioneerdj.com/product-images/1872/85a3780b-cfa6-496a-b61e-456e758707db/cdj-900nxs_4.png) |
| Security slot (`lock_slot`) | 1 | 7.22 drw ±0.2 x 3.03 drw ±0.2 | 0.15 est ±0.1 | #030303 | [M16](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=16), [REAR](https://www.pioneerdj.com/product-images/1872/85a3780b-cfa6-496a-b61e-456e758707db/cdj-900nxs_4.png) |
| Power key (`power_key`) | 1 | 15.86 drw ±0.2 x 11.66 drw ±0.2 | 1.6 est ±1 | #1f1f21; satin | [M16](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=16), [REAR](https://www.pioneerdj.com/product-images/1872/85a3780b-cfa6-496a-b61e-456e758707db/cdj-900nxs_4.png) |
| Rib beside the power key (`power_rib`) | 2 | 1.3 drw ±0.3 x 1.6 est ±0.8 | 15.87 drw ±0.3 | #1f1f21; as the shell | [M16](https://downloads.support.alphatheta.com/manuals/dj-players/CDJ-900NXS/CDJ-900NXS_DRI1168_manual.pdf#page=16), [REAR](https://www.pioneerdj.com/product-images/1872/85a3780b-cfa6-496a-b61e-456e758707db/cdj-900nxs_4.png) |

## How each piece is built

- **Upper shell (control panel)**: Pull the end outline 320 mm wide, trim it with the front outline. Cut the display bay, the recess, the funnel. Leather grain about 0.6 mm on the outside only.
- **Left key column (top of the shell)**: Part of the upper shell: kept as a plate of its own so that openings and print are cut here.
- **Right key column (top of the shell)**: Part of the upper shell: kept as a plate of its own so that openings and print are cut here.
- **Centre panel**: 230.1 x 252.05 mm, jog hole 215.9 mm.
- **Lower chassis**: Front outline trimmed with the end outline. Cut the wells, hollows, the plate opening and the pockets. Set the rear wall on.
- **Foot (one piece with the chassis)**: Revolve. Part of the chassis: kept apart so that its place can be set.
- **Pad under the foot (cushion)**: Ring stuck under the foot.
- **Bottom plate**: Sheet of 1 mm to the outline, wells pressed 3 mm in.
- **Screw of the bottom plate and shell**: Block or disc of the given size with the edges rounded by 0.3 mm.
- **Disc force eject pin**: Join the 4 solids of the profile.
- **Display housing**: Pull the end outline 230 mm wide, bevel both ends. Cut the window.
- **Sheet of the display housing**: Sheet with the window; all keys come through it.
- **Display window with the colour LCD**: Join the 2 solids of the profile.
- **Browse mode key**: Cap with a bevel of 1 mm, white lit dash.
- **Device select key**: Cap with a bevel of 1 mm, white lit dash.
- **BACK key**: Oval cap with a short raised bar; the white ring is print.
- **TAG TRACK / REMOVE key**: Revolve with a flat dome.
- **Small round key of the display housing**: Revolve with a flat dome.
- **Dished ring round the browse dial**: Join the 1 solids of the profile.
- **Browse dial (rotary selector)**: Join the 2 solids of the profile and take the 12 cut ones away.
- **Jog dial ring with finger dimples**: Revolve the flank. Cut 24 balls. Set 72 domes.
- **Jog plate**: Disc with a black bevelled rim.
- **Jog display window**: Block or disc of the given size with the edges rounded by 0.3 mm.
- **Bezel round the jog**: Revolve the profile.
- **PLAY / PAUSE key**: Revolve cap and groove. Turned lines from the middle.
- **CUE key**: Revolve cap and groove. Turned lines from the middle.
- **Recess round a pair of search keys**: Join the 1 solids of the profile and take the 2 cut ones away.
- **Search key**: Join the 1 solids of the profile.
- **BEAT DIVIDE key**: Black cap, clear ring round it.
- **Loop IN / OUT key**: Join the 2 solids of the profile.
- **RELOOP / EXIT key**: Join the 3 solids of the profile.
- **Small round key**: Revolve with a flat dome.
- **SLIP key with a red lens**: Revolve with a flat dome. Clear lens in the middle.
- **MEMORY key**: Revolve with a flat dome.
- **DELETE key**: Join the 2 solids of the profile.
- **TEMPO range key**: Revolve with a flat dome.
- **MASTER TEMPO key with a red lens**: Revolve with a flat dome. Clear lens in the middle.
- **BEAT SYNC key**: Black cap, clear ring round it.
- **BEAT SYNC MASTER key**: Black cap, clear ring round it.
- **Recess round SYNC and MASTER**: Join the 1 solids of the profile and take the 2 cut ones away.
- **USB STOP key**: Join the 2 solids of the profile.
- **Guard ring of the eject key**: Revolve the profile.
- **DISC EJECT key**: Join the 2 solids of the profile.
- **Well of the DIRECTION key**: Join the 2 solids of the profile and take the 1 cut ones away.
- **DIRECTION REV key**: Block with bevelled sides.
- **Well of the JOG MODE key**: Join the 2 solids of the profile and take the 1 cut ones away.
- **JOG MODE VINYL key**: Block with bevelled sides.
- **VINYL SPEED ADJUST knob**: Skirt, 18 flutes, bevelled top. White pointer over top and side.
- **Slide sheet of the tempo slider**: Join the 1 solids of the profile and take the 1 cut ones away.
- **Tempo slider cap**: Two ridges with a dish between; white line in the dish.
- **Cover of the top USB socket**: Join the 3 solids of the profile.
- **USB lamp**: Block or disc of the given size with the edges rounded by 0.3 mm.
- **SLIP LOOP lamp**: Block or disc of the given size with the edges rounded by 0.3 mm.
- **STANDBY lamp**: Block or disc of the given size with the edges rounded by 0.3 mm.
- **Disc slot with its lips**: Join the 1 solids of the profile.
- **Hole for the disc force eject pin**: Block or disc of the given size with the edges rounded by 0.3 mm.
- **Rear screw**: Block or disc of the given size with the edges rounded by 0.3 mm.
- **Screw between the sockets**: Block or disc of the given size with the edges rounded by 0.3 mm.
- **Phono socket, right**: Join the 5 solids of the profile.
- **Phono socket, left**: Join the 5 solids of the profile.
- **Digital output socket**: Join the 5 solids of the profile.
- **CONTROL jack 3.5 mm**: Join the 2 solids of the profile.
- **LINK socket RJ45**: Join the 11 solids of the profile.
- **USB type B socket**: Join the 4 solids of the profile.
- **AC inlet, two pins (IEC C8)**: Join the 4 solids of the profile.
- **Security slot**: Block or disc of the given size with the edges rounded by 0.3 mm.
- **Power key**: Join the 2 solids of the profile.
- **Rib beside the power key**: Block or disc of the given size with the edges rounded by 0.3 mm.

## What each control does

- PLAY/PAUSE: starts and stops.
- CUE: sets and returns to the cue point.
- Jog dial: scratches in VINYL mode, bends pitch otherwise.
- Rotary selector: scrolls the list, push to load.
- TEMPO slider: speed, 0 in the middle, faster toward the player.
- BEAT DIVIDE: cuts the sound in time with the beat.

## Leave blank

- Maker and partner logos (`brand_mark` zones).
