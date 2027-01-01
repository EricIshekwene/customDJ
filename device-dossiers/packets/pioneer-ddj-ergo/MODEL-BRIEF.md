# DDJ-ERGO-V: build brief

Compact two-deck controller in a glossy white shell with a black panel: 555 x 280 mm, bowed sides and round corners, two clear jog wheels with silver-and-dark plates, many small keys with a lit rim, and two legs at the rear so that it stands over a laptop.

Body 554.8 x 279.8 mm, top face 83.9 mm above the desk. Face of the jog plate (`faces.plate_left` in `assembly.json`) leans 0 degrees toward the player; pieces and prints with `on: plate_left` lie on it at `uv`. Face of the jog plate (`faces.plate_right` in `assembly.json`) leans 0 degrees toward the player; pieces and prints with `on: plate_right` lie on it at `uv`. Read `parts.json` for every piece, `assembly.json` for where each goes, `images.json` for reference pictures.

## Start from

chassis and top_cover from the bowed outlines, then the jog wheels, then the mixer strip

## New shapes

- chassis
- jog_dial
- fader_cap
- fader_lens
- leg

## Pieces

| piece | count | size (mm) | height | colour and finish | look at |
| --- | --- | --- | --- | --- | --- |
| Case: white shell with its lower step (`chassis`) | 1 | 554.8 pub x 279.8 pub | 41.5 drw ±0.2 | #f1f1ee; white, high gloss | [M14](https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-ERGO/DDJ-ERGO_DRI1103A_manual.pdf#page=14), [M13F](https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-ERGO/DDJ-ERGO_DRI1103A_manual.pdf#page=13), [M13R](https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-ERGO/DDJ-ERGO_DRI1103A_manual.pdf#page=13) |
| Control panel (`top_cover`) | 1 | 545 drw ±0.2 x 270.3 drw ±0.2 | 2.4 drw ±0.5 | #1d1e20; black, satin; between y 91 and 157 a field of fine gloss dots over the whole width | [M14](https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-ERGO/DDJ-ERGO_DRI1103A_manual.pdf#page=14), [TOP](https://m.cdn.sera.to/v3/hardware/pioneer/ddj-ergo/gallery/top-down-flat/pioneer-ddj-ergo-top-down-flat-xl.jpg), [UOWN](https://medias.audiofanzine.com/images/normal/pioneer-ddj-ergo-6456002.jpg) |
| Rear panel sheet (`rear_panel`) | 1 | 439.5 drw ±0.2 x 0.5 est ±0.3 | 30.6 drw ±0.2 | #eceeee; fine metallic grain, satin | [M13R](https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-ERGO/DDJ-ERGO_DRI1103A_manual.pdf#page=13), [REAR](https://www.pioneerdj.com/product-images/1939/deb2e7f2-0da4-451b-9be2-c6ed53d9dcf7/ddj-ergo-v_2.png), [UREAR](https://images.marktplaats.com/api/v1/hz-mp-pro-listing/images/78f62364-faee-4022-9c1b-e7ae95de03d9?rule=ecg_mp_eps$_87.jpg) |
| Floor of the phones recess (moulded in one with the case) (`phones_floor`) | 1 | 46.5 drw ±0.2 x 2 est ±1 | 23.3 drw ±0.2 | #f1f1ee; white, gloss | [M13F](https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-ERGO/DDJ-ERGO_DRI1103A_manual.pdf#page=13), [V1](https://www.pioneerdj.com/product-images/1938/ebc90410-060b-4de8-97d6-85b92cd9b750/ddj-ergo-v_1.png), [K2](https://www.pioneerdj.com/product-images/1583/cc61d975-4764-4388-83e2-11113bd2e9d8/ddj-ergo-k_2.png) |
| Leg, left (the right one is its mirror picture) (`leg`) | 1 | 35.6 drw ±0.15 x 43 photo ±4 | 40.27 drw ±0.15 | #f1f1ee; white, high gloss | [M13F](https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-ERGO/DDJ-ERGO_DRI1103A_manual.pdf#page=13), [REAR](https://www.pioneerdj.com/product-images/1939/deb2e7f2-0da4-451b-9be2-c6ed53d9dcf7/ddj-ergo-v_2.png), [UREAR](https://images.marktplaats.com/api/v1/hz-mp-pro-listing/images/78f62364-faee-4022-9c1b-e7ae95de03d9?rule=ecg_mp_eps$_87.jpg) |
| Leg, right (`leg_right`) | 1 | 35.6 drw ±0.15 x 43 photo ±4 | 40.27 drw ±0.15 | #f1f1ee; white, high gloss | [M13F](https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-ERGO/DDJ-ERGO_DRI1103A_manual.pdf#page=13), [REAR](https://www.pioneerdj.com/product-images/1939/deb2e7f2-0da4-451b-9be2-c6ed53d9dcf7/ddj-ergo-v_2.png) |
| Rubber pad under a leg (`leg_rubber`) | 2 | 12.3 drw ±0.5 x 12 est ±2 | 1.2 est ±0.2 | #17181a; matt | [REAR](https://www.pioneerdj.com/product-images/1939/deb2e7f2-0da4-451b-9be2-c6ed53d9dcf7/ddj-ergo-v_2.png), [S48](https://instrumentalparts.com/content/pdf/DDJERGO.pdf#page=3) |
| Rubber foot under the tray (`foot`) | 2 | 10.7 drw ±0.2 x 10.7 est ±1 | 3 drw ±0.15 | #17181a; matt | [M13F](https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-ERGO/DDJ-ERGO_DRI1103A_manual.pdf#page=13), [K2](https://www.pioneerdj.com/product-images/1583/cc61d975-4764-4388-83e2-11113bd2e9d8/ddj-ergo-k_2.png), [REAR](https://www.pioneerdj.com/product-images/1939/deb2e7f2-0da4-451b-9be2-c6ed53d9dcf7/ddj-ergo-v_2.png) |
| Screw of the rear panel, M3 x 8 (`screw_rear`) | 2 | 6.3 photo ±0.3 dia | 1.8 est ±0.4 | #7b7e80; zinc | [REAR](https://www.pioneerdj.com/product-images/1939/deb2e7f2-0da4-451b-9be2-c6ed53d9dcf7/ddj-ergo-v_2.png), [RREAR](https://cdn.digitaldjtips.com/app/uploads/2011/12/09151922/pioneer-ddj-ergo-v-review-rear.jpg), [S48](https://instrumentalparts.com/content/pdf/DDJERGO.pdf#page=3) |
| Screw of a leg, M3 x 8 (`leg_screw`) | 2 | 6 est ±1 dia | 2 est ±0.5 | #1b1b1c; black | [S48](https://instrumentalparts.com/content/pdf/DDJERGO.pdf#page=3), [S49](https://instrumentalparts.com/content/pdf/DDJERGO.pdf#page=4) |
| Key 12 x 7 mm, red light (FX, SAMPLER, HOT CUE) (`key_wide`) | 24 | 11.95 drw ±0.15 x 7 drw ±0.15 | 1 photo ±0.4 | #ff2436; satin | [M14](https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-ERGO/DDJ-ERGO_DRI1103A_manual.pdf#page=14), [TOP](https://m.cdn.sera.to/v3/hardware/pioneer/ddj-ergo/gallery/top-down-flat/pioneer-ddj-ergo-top-down-flat-xl.jpg), [UOWN](https://medias.audiofanzine.com/images/normal/pioneer-ddj-ergo-6456002.jpg) |
| SYNC key (`key_sync`) | 2 | 11.95 drw ±0.15 x 7 drw ±0.15 | 1 photo ±0.4 | #ff2436; satin | [M14](https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-ERGO/DDJ-ERGO_DRI1103A_manual.pdf#page=14), [TOP](https://m.cdn.sera.to/v3/hardware/pioneer/ddj-ergo/gallery/top-down-flat/pioneer-ddj-ergo-top-down-flat-xl.jpg), [UOWN](https://medias.audiofanzine.com/images/normal/pioneer-ddj-ergo-6456002.jpg) |
| Key 7 x 7 mm, red light (`key_small`) | 11 | 7 drw ±0.15 x 7 drw ±0.15 | 1 photo ±0.4 | #ff2436; satin | [M14](https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-ERGO/DDJ-ERGO_DRI1103A_manual.pdf#page=14), [TOP](https://m.cdn.sera.to/v3/hardware/pioneer/ddj-ergo/gallery/top-down-flat/pioneer-ddj-ergo-top-down-flat-xl.jpg), [UOWN](https://medias.audiofanzine.com/images/normal/pioneer-ddj-ergo-6456002.jpg) |
| Key 7 x 7 mm, yellow light (decks C and D) (`key_amber`) | 2 | 7 drw ±0.15 x 7 drw ±0.15 | 1 photo ±0.4 | #ffb21e; satin | [M14](https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-ERGO/DDJ-ERGO_DRI1103A_manual.pdf#page=14), [TOP](https://m.cdn.sera.to/v3/hardware/pioneer/ddj-ergo/gallery/top-down-flat/pioneer-ddj-ergo-top-down-flat-xl.jpg), [UOWN](https://medias.audiofanzine.com/images/normal/pioneer-ddj-ergo-6456002.jpg) |
| LOAD key (`key_load`) | 2 | 7.05 drw ±0.15 x 7.05 drw ±0.15 | 1 photo ±0.4 | #2b2c2e; satin | [M14](https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-ERGO/DDJ-ERGO_DRI1103A_manual.pdf#page=14), [TOP](https://m.cdn.sera.to/v3/hardware/pioneer/ddj-ergo/gallery/top-down-flat/pioneer-ddj-ergo-top-down-flat-xl.jpg), [UOWN](https://medias.audiofanzine.com/images/normal/pioneer-ddj-ergo-6456002.jpg) |
| PLAY/PAUSE key (`key_play`) | 2 | 25.28 drw ±0.15 dia | 0.56 drw ±0.15 | #dcdddc; satin | [M14](https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-ERGO/DDJ-ERGO_DRI1103A_manual.pdf#page=14), [TOP](https://m.cdn.sera.to/v3/hardware/pioneer/ddj-ergo/gallery/top-down-flat/pioneer-ddj-ergo-top-down-flat-xl.jpg), [UOWN](https://medias.audiofanzine.com/images/normal/pioneer-ddj-ergo-6456002.jpg) |
| CUE key (`key_cue`) | 2 | 21.78 drw ±0.15 dia | 0.56 drw ±0.15 | #dcdddc; satin | [M14](https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-ERGO/DDJ-ERGO_DRI1103A_manual.pdf#page=14), [TOP](https://m.cdn.sera.to/v3/hardware/pioneer/ddj-ergo/gallery/top-down-flat/pioneer-ddj-ergo-top-down-flat-xl.jpg), [UOWN](https://medias.audiofanzine.com/images/normal/pioneer-ddj-ergo-6456002.jpg) |
| SHIFT key (`key_shift`) | 2 | 12 drw ±0.15 dia | 0.56 drw ±0.15 | #dcdddc; satin | [M14](https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-ERGO/DDJ-ERGO_DRI1103A_manual.pdf#page=14), [TOP](https://m.cdn.sera.to/v3/hardware/pioneer/ddj-ergo/gallery/top-down-flat/pioneer-ddj-ergo-top-down-flat-xl.jpg), [UOWN](https://medias.audiofanzine.com/images/normal/pioneer-ddj-ergo-6456002.jpg) |
| IN and OUT key (`key_dome`) | 4 | 8.31 drw ±0.15 dia | 1.5 photo ±0.4 | #ff3348; satin | [M14](https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-ERGO/DDJ-ERGO_DRI1103A_manual.pdf#page=14), [TOP](https://m.cdn.sera.to/v3/hardware/pioneer/ddj-ergo/gallery/top-down-flat/pioneer-ddj-ergo-top-down-flat-xl.jpg), [UOWN](https://medias.audiofanzine.com/images/normal/pioneer-ddj-ergo-6456002.jpg) |
| VINYL and KEYLOCK key with a light ring (`key_ring`) | 4 | 8.51 drw ±0.15 dia | 1.2 photo ±0.4 | #1a1b1d; satin | [M14](https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-ERGO/DDJ-ERGO_DRI1103A_manual.pdf#page=14), [TOP](https://m.cdn.sera.to/v3/hardware/pioneer/ddj-ergo/gallery/top-down-flat/pioneer-ddj-ergo-top-down-flat-xl.jpg), [UOWN](https://medias.audiofanzine.com/images/normal/pioneer-ddj-ergo-6456002.jpg) |
| Knob with pointer, large (`knob_l`) | 17 | 12.3 drw ±0.15 dia | 18.87 drw ±0.15 | #0d0d0e; satin black, white pointer | [M13F](https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-ERGO/DDJ-ERGO_DRI1103A_manual.pdf#page=13), [M14](https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-ERGO/DDJ-ERGO_DRI1103A_manual.pdf#page=14), [REAR](https://www.pioneerdj.com/product-images/1939/deb2e7f2-0da4-451b-9be2-c6ed53d9dcf7/ddj-ergo-v_2.png) |
| Knob with pointer, small (`knob_s`) | 6 | 9.3 drw ±0.15 dia | 13.79 drw ±0.15 | #0d0d0e; satin black, white pointer | [M13F](https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-ERGO/DDJ-ERGO_DRI1103A_manual.pdf#page=13), [M14](https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-ERGO/DDJ-ERGO_DRI1103A_manual.pdf#page=14), [REAR](https://www.pioneerdj.com/product-images/1939/deb2e7f2-0da4-451b-9be2-c6ed53d9dcf7/ddj-ergo-v_2.png) |
| AUTO LOOP and SAMPLE VOL knob without pointer (`knob_enc`) | 4 | 12.2 drw ±0.4 dia | 12.2 photo ±0.7 | #0d0d0e; satin black, circular hairlines on the flat top | [V3](https://www.pioneerdj.com/product-images/1940/1ccd61de-8d56-4316-836d-50b457dfcd96/ddj-ergo-v_3.png), [M14](https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-ERGO/DDJ-ERGO_DRI1103A_manual.pdf#page=14), [UOWN](https://medias.audiofanzine.com/images/normal/pioneer-ddj-ergo-6456002.jpg) |
| Dish round the AUTO LOOP or SAMPLE VOL knob (`enc_dish`) | 4 | 17.3 drw ±0.2 dia | 2.6 est ±1 | #151617; satin | [V3](https://www.pioneerdj.com/product-images/1940/1ccd61de-8d56-4316-836d-50b457dfcd96/ddj-ergo-v_3.png), [UKD](https://images.marktplaats.com/api/v1/hz-mp-pro-listing/images/25ae01fb-71f0-45ce-b014-a91372596751?rule=ecg_mp_eps$_87.jpg), [M14](https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-ERGO/DDJ-ERGO_DRI1103A_manual.pdf#page=14) |
| BROWSE knob, turns and pushes (`browse_knob`) | 1 | 18.6 drw ±0.15 dia | 13.08 drw ±0.15 | #101011; satin black, circular hairlines on the flat top | [M13R](https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-ERGO/DDJ-ERGO_DRI1103A_manual.pdf#page=13), [M14](https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-ERGO/DDJ-ERGO_DRI1103A_manual.pdf#page=14), [TOP](https://m.cdn.sera.to/v3/hardware/pioneer/ddj-ergo/gallery/top-down-flat/pioneer-ddj-ergo-top-down-flat-xl.jpg) |
| Dish round the BROWSE knob (`knob_dish`) | 1 | 25.06 drw ±0.15 dia | 2.6 est ±1 | #151617; satin | [M14](https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-ERGO/DDJ-ERGO_DRI1103A_manual.pdf#page=14), [UOWN](https://medias.audiofanzine.com/images/normal/pioneer-ddj-ergo-6456002.jpg) |
| Sunk field of the DECK keys (`deck_field`) | 2 | 35.09 drw ±0.15 x 13.97 drw ±0.15 | 1.2 est ±0.5 | #0e0f10; gloss | [M14](https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-ERGO/DDJ-ERGO_DRI1103A_manual.pdf#page=14), [TOP](https://m.cdn.sera.to/v3/hardware/pioneer/ddj-ergo/gallery/top-down-flat/pioneer-ddj-ergo-top-down-flat-xl.jpg), [UOWN](https://medias.audiofanzine.com/images/normal/pioneer-ddj-ergo-6456002.jpg) |
| Channel fader cap (`fader_cap`) | 2 | cap 22.1 drw ±0.15 x 8.66 drw ±0.2 | 16.29 drw ±0.15 | #1b1c1e; satin black, white line | [M13F](https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-ERGO/DDJ-ERGO_DRI1103A_manual.pdf#page=13), [M14](https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-ERGO/DDJ-ERGO_DRI1103A_manual.pdf#page=14), [UOWN](https://medias.audiofanzine.com/images/normal/pioneer-ddj-ergo-6456002.jpg) |
| Crossfader cap (`crossfader_cap`) | 1 | cap 22.1 drw ±0.15 x 8.66 drw ±0.2 | 16.29 drw ±0.15 | #1b1c1e; satin black, white line | [M13F](https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-ERGO/DDJ-ERGO_DRI1103A_manual.pdf#page=13), [M14](https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-ERGO/DDJ-ERGO_DRI1103A_manual.pdf#page=14), [UOWN](https://medias.audiofanzine.com/images/normal/pioneer-ddj-ergo-6456002.jpg) |
| TEMPO slider cap (`tempo_cap`) | 2 | cap 13.99 drw ±0.15 x 15.8 drw ±0.15 | 12.68 drw ±0.15 | #26272a; satin black | [M14](https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-ERGO/DDJ-ERGO_DRI1103A_manual.pdf#page=14), [M13F](https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-ERGO/DDJ-ERGO_DRI1103A_manual.pdf#page=13), [V1](https://www.pioneerdj.com/product-images/1938/ebc90410-060b-4de8-97d6-85b92cd9b750/ddj-ergo-v_1.png) |
| Light strip round a channel fader slot (`fader_lens`) | 2 | 8.02 drw ±0.15 x 57.08 drw ±0.15 | 0.5 photo ±0.3 | #ff2030; gloss | [M14](https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-ERGO/DDJ-ERGO_DRI1103A_manual.pdf#page=14), [V3](https://www.pioneerdj.com/product-images/1940/1ccd61de-8d56-4316-836d-50b457dfcd96/ddj-ergo-v_3.png), [UOWN](https://medias.audiofanzine.com/images/normal/pioneer-ddj-ergo-6456002.jpg) |
| Dark ring round the jog wheel (`jog_well`) | 2 | 142.4 drw ±0.2 dia | 4 est ±1.5 | #0d0d0e; matt | [M14](https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-ERGO/DDJ-ERGO_DRI1103A_manual.pdf#page=14), [UOWN](https://medias.audiofanzine.com/images/normal/pioneer-ddj-ergo-6456002.jpg), [K4](https://www.pioneerdj.com/product-images/1585/2d016b1d-2192-4386-b59c-449bcb7eb1df/ddj-ergo-k_4.png) |
| Jog wheel dial, clear, with 20 finger dents (`jog_dial`) | 2 | 131.5 drw ±0.2 dia | 14.62 drw ±0.15 | #a5122a; gloss | [M13F](https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-ERGO/DDJ-ERGO_DRI1103A_manual.pdf#page=13), [M14](https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-ERGO/DDJ-ERGO_DRI1103A_manual.pdf#page=14), [UOWN](https://medias.audiofanzine.com/images/normal/pioneer-ddj-ergo-6456002.jpg) |
| Jog wheel plate (`jog_plate`) | 2 | 112.8 drw ±0.5 dia | 1 est ±0.5 | #cfd0ce; circular hairlines; rear half silver, front half dark grey-brown | [TOP](https://m.cdn.sera.to/v3/hardware/pioneer/ddj-ergo/gallery/top-down-flat/pioneer-ddj-ergo-top-down-flat-xl.jpg), [UOWN](https://medias.audiofanzine.com/images/normal/pioneer-ddj-ergo-6456002.jpg), [UTOP](https://images.marktplaats.com/api/v1/hz-mp-pro-listing/images/37ef6c41-4271-42d3-bc60-3bb0df3169b0?rule=ecg_mp_eps$_87.jpg) |
| 6.3 mm socket with a dark nut and gold collar (`jack_635`) | 3 | 12.8 drw ±0.15 dia |  | #1c1d1f; satin | [M13R](https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-ERGO/DDJ-ERGO_DRI1103A_manual.pdf#page=13), [REAR](https://www.pioneerdj.com/product-images/1939/deb2e7f2-0da4-451b-9be2-c6ed53d9dcf7/ddj-ergo-v_2.png), [UREAR](https://images.marktplaats.com/api/v1/hz-mp-pro-listing/images/78f62364-faee-4022-9c1b-e7ae95de03d9?rule=ecg_mp_eps$_87.jpg) |
| RCA socket (`rca`) | 2 | 10.57 drw ±0.15 dia |  | #e4e2d8; satin | [M13R](https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-ERGO/DDJ-ERGO_DRI1103A_manual.pdf#page=13), [REAR](https://www.pioneerdj.com/product-images/1939/deb2e7f2-0da4-451b-9be2-c6ed53d9dcf7/ddj-ergo-v_2.png), [UREAR](https://images.marktplaats.com/api/v1/hz-mp-pro-listing/images/78f62364-faee-4022-9c1b-e7ae95de03d9?rule=ecg_mp_eps$_87.jpg) |
| RCA socket, red (`rca_red`) | 2 | 10.57 drw ±0.15 dia |  | #b3121c; satin | [M13R](https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-ERGO/DDJ-ERGO_DRI1103A_manual.pdf#page=13), [REAR](https://www.pioneerdj.com/product-images/1939/deb2e7f2-0da4-451b-9be2-c6ed53d9dcf7/ddj-ergo-v_2.png), [UREAR](https://images.marktplaats.com/api/v1/hz-mp-pro-listing/images/78f62364-faee-4022-9c1b-e7ae95de03d9?rule=ecg_mp_eps$_87.jpg) |
| Small VOL knob on the rear (`knob_vol`) | 2 | 8.07 drw ±0.15 dia | 6.5 photo ±2 | #17181a; satin | [M13R](https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-ERGO/DDJ-ERGO_DRI1103A_manual.pdf#page=13), [REAR](https://www.pioneerdj.com/product-images/1939/deb2e7f2-0da4-451b-9be2-c6ed53d9dcf7/ddj-ergo-v_2.png), [UK2](https://medias.audiofanzine.com/images/normal/pioneer-ddj-ergo-5907687.jpg) |
| INPUT SELECT switch (`switch_input`) | 1 | 13 drw ±0.15 x 7.7 drw ±0.15 |  | #1b1c1e; satin | [M13R](https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-ERGO/DDJ-ERGO_DRI1103A_manual.pdf#page=13), [REAR](https://www.pioneerdj.com/product-images/1939/deb2e7f2-0da4-451b-9be2-c6ed53d9dcf7/ddj-ergo-v_2.png), [UREAR](https://images.marktplaats.com/api/v1/hz-mp-pro-listing/images/78f62364-faee-4022-9c1b-e7ae95de03d9?rule=ecg_mp_eps$_87.jpg) |
| Power switch (`switch_power`) | 1 | 13 drw ±0.15 x 7.7 drw ±0.15 |  | #1b1c1e; satin | [M13R](https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-ERGO/DDJ-ERGO_DRI1103A_manual.pdf#page=13), [REAR](https://www.pioneerdj.com/product-images/1939/deb2e7f2-0da4-451b-9be2-c6ed53d9dcf7/ddj-ergo-v_2.png), [UREAR](https://images.marktplaats.com/api/v1/hz-mp-pro-listing/images/78f62364-faee-4022-9c1b-e7ae95de03d9?rule=ecg_mp_eps$_87.jpg) |
| USB type B socket (`usb_b`) | 1 | 11 drw ±0.15 x 11 drw ±0.15 |  | #c4c6c8; nickel | [M13R](https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-ERGO/DDJ-ERGO_DRI1103A_manual.pdf#page=13), [REAR](https://www.pioneerdj.com/product-images/1939/deb2e7f2-0da4-451b-9be2-c6ed53d9dcf7/ddj-ergo-v_2.png), [UREAR](https://images.marktplaats.com/api/v1/hz-mp-pro-listing/images/78f62364-faee-4022-9c1b-e7ae95de03d9?rule=ecg_mp_eps$_87.jpg) |
| Security slot (`kensington_slot`) | 1 | 2.86 drw ±0.15 x 6.63 drw ±0.15 |  | #111112; matt | [M13R](https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-ERGO/DDJ-ERGO_DRI1103A_manual.pdf#page=13), [REAR](https://www.pioneerdj.com/product-images/1939/deb2e7f2-0da4-451b-9be2-c6ed53d9dcf7/ddj-ergo-v_2.png) |
| PHONES socket 6.3 mm (`phones_635`) | 1 | 10.9 drw ±0.2 dia |  | #c9a24a; satin | [M13F](https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-ERGO/DDJ-ERGO_DRI1103A_manual.pdf#page=13), [K2](https://www.pioneerdj.com/product-images/1583/cc61d975-4764-4388-83e2-11113bd2e9d8/ddj-ergo-k_2.png), [V1](https://www.pioneerdj.com/product-images/1938/ebc90410-060b-4de8-97d6-85b92cd9b750/ddj-ergo-v_1.png) |
| PHONES socket 3.5 mm (`phones_35`) | 1 | 7 drw ±0.3 dia |  | #1a1b1c; satin | [M13F](https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-ERGO/DDJ-ERGO_DRI1103A_manual.pdf#page=13), [K2](https://www.pioneerdj.com/product-images/1583/cc61d975-4764-4388-83e2-11113bd2e9d8/ddj-ergo-k_2.png) |

## How each piece is built

- **Case: white shell with its lower step**: Raise the outline, cut it with the front outline and with the leaning front and rear wall. Open the rear, set the rear panel into it. Cut the phones recess. High gloss white.
- **Control panel**: Plate with a sloped edge, cut the openings from assembly.json. Print. Gloss dots as a texture.
- **Rear panel sheet**: Flat sheet with openings. Grey print.
- **Floor of the phones recess (moulded in one with the case)**: Outline with two holes; join it with the case.
- **Leg, left (the right one is its mirror picture)**: Front outline and side outline, body both share. Mirror for the right side.
- **Leg, right**: Mirror picture of the left leg.
- **Rubber pad under a leg**: Flat pad.
- **Rubber foot under the tray**: Small block with leaning sides.
- **Screw of the rear panel, M3 x 8**: Pan head with a cross.
- **Screw of a leg, M3 x 8**: Pan head with a cross, deep in the leg.
- **Key 12 x 7 mm, red light (FX, SAMPLER, HOT CUE)**: Block with sloped sides. Dark field on the top.
- **SYNC key**: Block with sloped sides. Dark field on the top.
- **Key 7 x 7 mm, red light**: Block with sloped sides. Dark field on the top.
- **Key 7 x 7 mm, yellow light (decks C and D)**: Block with sloped sides. Dark field on the top.
- **LOAD key**: Block with sloped sides. Dark field on the top.
- **PLAY/PAUSE key**: Round key with a bevel, in a dark round opening.
- **CUE key**: Round key with a bevel, in a dark round opening.
- **SHIFT key**: Round key with a bevel, in a dark round opening.
- **IN and OUT key**: Round key with a bevel, in a dark round opening.
- **VINYL and KEYLOCK key with a light ring**: Black flat dome in a milky ring.
- **Knob with pointer, large**: Turn the outline. Cut the grooves with round lower ends. Add the pointer.
- **Knob with pointer, small**: As the large knob.
- **AUTO LOOP and SAMPLE VOL knob without pointer**: Turn the outline. Cut the grooves.
- **Dish round the AUTO LOOP or SAMPLE VOL knob**: Sloped ring.
- **BROWSE knob, turns and pushes**: Turn the outline. Cut 12 rounded flutes.
- **Dish round the BROWSE knob**: Sloped ring.
- **Sunk field of the DECK keys**: Shallow box, keys stand in it.
- **Channel fader cap**: Wedge from the two outlines, split it, add the white plate.
- **Crossfader cap**: Wedge from the two outlines, split it, add the white plate.
- **TEMPO slider cap**: Side outline with two hollows, pulled along the width. White line on the ridge.
- **Light strip round a channel fader slot**: Long lens, widest in the middle, with the slot in it.
- **Dark ring round the jog wheel**: Sloped ring.
- **Jog wheel dial, clear, with 20 finger dents**: Turn the outline. Cut 20 dents. Clear material with light below.
- **Jog wheel plate**: Thin disc. Two colours with a halftone band. Circular hairlines.
- **6.3 mm socket with a dark nut and gold collar**: Turned rings.
- **RCA socket**: Turned rings, insert white (left) or red (right).
- **RCA socket, red**: As the white one, red insert.
- **Small VOL knob on the rear**: Small round stub.
- **INPUT SELECT switch**: Slider in a dark window, light frame round it.
- **Power switch**: Slider in a dark window, light frame round it.
- **USB type B socket**: Shell with cut upper corners, black tongue.
- **Security slot**: Slot with round corners.
- **PHONES socket 6.3 mm**: Turned rings.
- **PHONES socket 3.5 mm**: Turned ring.

## What each control does

- Jog wheel: touch the plate to scratch, turn the rim to bend; its light follows the music.
- SAMPLER keys play samples, HOT CUE keys jump to stored places; with SHIFT they delete.
- FX1 and FX2: CONTROL and three knobs, ON and three keys; the keys FX 1 and 2 at each deck send it there.
- DECK A to D choose which deck a side controls.
- FILTER, GAIN, HI, MID, LOW and the fader shape each channel; the strip along the fader shines with the level.
- BROWSE turns through the list, LOAD puts the track on a deck.
- TEMPO slider sets the speed, SYNC matches it.

## Leave blank

- Maker and partner logos (`brand_mark` zones).
