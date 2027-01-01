# CDJ-1500X: build brief

A slim single-deck player in dark grey: a slab bent by 10 degrees with one black glass screen over the whole rear half, a knurled jog wheel with a small round display, two silver knobs and an amber lit USB bay under the front edge.

Body 252.1 x 374.7 mm, top face 116.5 mm above the desk at the rear. The top slopes toward the player: from y 0 to 6.3 it goes from 116.5 to 116.5 mm above the desk (0.0 degrees); from y 6.3 to 170.8 it goes from 116.5 to 87.5 mm above the desk (10.0 degrees); from y 170.8 to 374.7 it goes from 87.5 to 87.5 mm above the desk (0.0 degrees). Every piece on it leans with it (`tilt_deg` in `assembly.json`), and its height counts square to the slope. Floor of the USB bay (`faces.bay_floor` in `assembly.json`) leans 3.3 degrees toward the player; pieces and prints with `on: bay_floor` lie on it at `uv`. Read `parts.json` for every piece, `assembly.json` for where each goes, `images.json` for reference pictures.

## Start from

cdj-3000x for the round jog display and the key gaps; the tempo cap has its own hollow shape. Every outline here was read from this unit's own drawings.

## New shapes

- Upper shell as one bent slab that hangs 72 mm over the rear panel.
- USB bay with slanted front faces and a wedge-shaped floor lip.
- Jog flank with a true diamond knurl, 180 round.
- Knob with a funnel top and 60 flutes that run out.
- Prints with face_y or face_x lie on panels that stand inside the outer wall (rear panel at y 72, front insert, plate in the USB bay), yaw_deg turns them with the slanted face; do not put them on the outer wall.

## Pieces

| piece | count | size (mm) | height | colour and finish | look at |
| --- | --- | --- | --- | --- | --- |
| Upper shell: deck, screen frame and skirt in one moulding (`upper_shell`) | 1 | 252.1 pub x 374.7 pub | 64 drw ±0.15 | #202022; fine matt grain, dark neutral grey, no gloss | [M14](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_User_Manual.pdf#page=14), [M16](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_User_Manual.pdf#page=16), [Q2](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_Quick_Start_Guide.pdf#page=2) |
| Deck with its openings (`deck_sheet`) | 1 | 250.4 drw ±0.2 x 202.5 drw ±0.2 | 2 est ±0.8 | #202022; fine matt grain | [M14](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_User_Manual.pdf#page=14), [FLAT](https://chucklevins.com/cdn/shop/files/618acb98-4bd5-42dc-9489-2b540c7a9381.png?v=1796213488), [R_TOP](https://djworx.com/wp-content/uploads/2026/10/CDJ-1500X-Review_01-scaled-e1791220216362.jpg) |
| Round cap in the end wall (`side_cap`) | 6 | 8.7 photo ±0.2 dia | 1.1 est ±0.5 | #202022; as the shell | [ANGLE](https://chucklevins.com/cdn/shop/files/d817b2b9-06a2-43f3-ace9-8bb4ead5fc39.png?v=1796213488), [LOW](https://chucklevins.com/cdn/shop/files/8740de3e-11ea-4f43-b593-4514c61d3cc4.png?v=1796213488), [WOOD](https://thedjhookup.com/cdn/shop/files/CDJ-1500X_prm_angle_side-panel_260622.jpg?v=1792545175) |
| Cover glass over the whole screen part (`screen_glass`) | 1 | 243.4 drw ±0.2 x 162.6 drw ±0.3 | 1.1 est ±0.4 | #050506; mirror gloss, black behind | [M14](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_User_Manual.pdf#page=14), [FLAT](https://chucklevins.com/cdn/shop/files/618acb98-4bd5-42dc-9489-2b540c7a9381.png?v=1796213488), [R_TOP](https://djworx.com/wp-content/uploads/2026/10/CDJ-1500X-Review_01-scaled-e1791220216362.jpg) |
| Dark gap round the glass (`gasket`) | 1 | 246 drw ±0.2 x 165 drw ±0.3 | 1 est ±0.6 | #070708; matt black | [M14](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_User_Manual.pdf#page=14), [ANGLE](https://chucklevins.com/cdn/shop/files/d817b2b9-06a2-43f3-ace9-8bb4ead5fc39.png?v=1796213488), [LOW](https://chucklevins.com/cdn/shop/files/8740de3e-11ea-4f43-b593-4514c61d3cc4.png?v=1796213488) |
| Touchscreen, 10.1 inch (`display`) | 1 | 217.36 drw ±0.2 x 136.16 drw ±0.3 | 0 est ±0.1 | #0a0b0d; mirror gloss; black when off | [M14](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_User_Manual.pdf#page=14), [PAGE_WAVE](https://assets.alphatheta.com/page-assets/cdj-1500x/assets/cdj1500x_features_hotspot_3.webp), [PAGE_BROWSE](https://assets.alphatheta.com/page-assets/cdj-1500x/assets/cdj1500x_features_hotspot_2.webp) |
| Lower case: tray with a thin rim (`lower_case`) | 1 | 245.9 drw ±0.15 x 314.35 photo ±1 | 69.7 drw ±0.15 | #29292b; sandy grain with fine light specks, slightly lighter than the shell | [M16](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_User_Manual.pdf#page=16), [Q2](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_Quick_Start_Guide.pdf#page=2), [ANGLE](https://chucklevins.com/cdn/shop/files/d817b2b9-06a2-43f3-ace9-8bb4ead5fc39.png?v=1796213488) |
| Front insert with the USB bay (`front_insert`) | 1 | 238 drw ±0.15 x 68 photo ±3 | 46.8 drw ±0.15 | #29292b; sandy grain with fine light specks | [M16](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_User_Manual.pdf#page=16), [LOW](https://chucklevins.com/cdn/shop/files/8740de3e-11ea-4f43-b593-4514c61d3cc4.png?v=1796213488), [ANGLE](https://chucklevins.com/cdn/shop/files/d817b2b9-06a2-43f3-ace9-8bb4ead5fc39.png?v=1796213488) |
| Ceiling of the USB bay (`bay_ceiling`) | 1 | 136.1 est ±4 x 68.9 est ±3 | 13.7 est ±2 | #202022; smooth matt, no specks | [M16](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_User_Manual.pdf#page=16), [LOW](https://chucklevins.com/cdn/shop/files/8740de3e-11ea-4f43-b593-4514c61d3cc4.png?v=1796213488), [R_USB](https://cdn.digitaldjtips.com/app/uploads/2026/07/02130739/usb-1500x.jpg) |
| Rear panel with the sockets (`rear_panel`) | 1 | 237.5 drw ±0.15 x 2.5 est ±0.8 | 63.3 drw ±0.15 | #29292b; sandy grain with fine light specks | [Q2](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_Quick_Start_Guide.pdf#page=2), [REAR](https://chucklevins.com/cdn/shop/files/466598ad-f6c0-4665-997e-b858620b84ef.png?v=1796213488), [PAGE4](https://www.energyson.fr/230623/cdj-1500x.jpg) |
| Underside of the screen part (`underside_cover`) | 1 | 244.9 drw ±0.15 x 96.6 est ±8 | 19 est ±2 | #29292b; sandy grain with fine light specks | [REAR](https://chucklevins.com/cdn/shop/files/466598ad-f6c0-4665-997e-b858620b84ef.png?v=1796213488), [Q2](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_Quick_Start_Guide.pdf#page=2), [PAGE4](https://www.energyson.fr/230623/cdj-1500x.jpg) |
| Rubber foot (`foot`) | 4 | 20 drw ±0.15 x 12 est ±6 | 2 drw ±0.15 | #0f0f10; matt | [M16](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_User_Manual.pdf#page=16), [Q2](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_Quick_Start_Guide.pdf#page=2), [LOW](https://chucklevins.com/cdn/shop/files/8740de3e-11ea-4f43-b593-4514c61d3cc4.png?v=1796213488) |
| DELETE key (`key_delete`) | 1 | 8.94 drw ±0.2 dia | 1 drw ±0.1 | #202022; matt, as the deck | [M14](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_User_Manual.pdf#page=14), [ANGLE](https://chucklevins.com/cdn/shop/files/d817b2b9-06a2-43f3-ace9-8bb4ead5fc39.png?v=1796213488), [FLAT](https://chucklevins.com/cdn/shop/files/618acb98-4bd5-42dc-9489-2b540c7a9381.png?v=1796213488) |
| Small round window beside DELETE (`wake_led`) | 1 | 1.36 drw ±0.2 dia | 0.1 est ±0.1 | #8d8d90; milky | [M14](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_User_Manual.pdf#page=14), [ANGLE](https://chucklevins.com/cdn/shop/files/d817b2b9-06a2-43f3-ace9-8bb4ead5fc39.png?v=1796213488), [FLAT](https://chucklevins.com/cdn/shop/files/618acb98-4bd5-42dc-9489-2b540c7a9381.png?v=1796213488) |
| HOT CUE key (`key_hotcue`) | 8 | 16.26 drw ±0.2 x 10.56 drw ±0.2 | 1 drw ±0.1 | #202022; matt, as the deck | [M14](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_User_Manual.pdf#page=14), [M16](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_User_Manual.pdf#page=16), [FLAT](https://chucklevins.com/cdn/shop/files/618acb98-4bd5-42dc-9489-2b540c7a9381.png?v=1796213488) |
| BACK key (`key_back`) | 1 | 11.26 drw ±0.2 x 7.8 drw ±0.2 | 1 drw ±0.1 | #202022; matt, as the deck | [M14](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_User_Manual.pdf#page=14), [FLAT](https://chucklevins.com/cdn/shop/files/618acb98-4bd5-42dc-9489-2b540c7a9381.png?v=1796213488), [ANGLE](https://chucklevins.com/cdn/shop/files/d817b2b9-06a2-43f3-ace9-8bb4ead5fc39.png?v=1796213488) |
| TAG TRACK key (`key_tag`) | 1 | 11.26 drw ±0.2 x 7.8 drw ±0.2 | 1 drw ±0.1 | #202022; matt, as the deck | [M14](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_User_Manual.pdf#page=14), [FLAT](https://chucklevins.com/cdn/shop/files/618acb98-4bd5-42dc-9489-2b540c7a9381.png?v=1796213488), [R_SCREEN](https://musictech.com/wp-content/uploads/2026/07/AlphaTheta-CDJ-1500X-3-credit-press@1400x1050.jpg) |
| Opening of BACK and TAG TRACK with its rib (`well_pair`) | 1 | 27.69 drw ±0.2 x 9.69 drw ±0.2 | 2 est ±0.8 | #202022; as the deck | [M14](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_User_Manual.pdf#page=14), [FLAT](https://chucklevins.com/cdn/shop/files/618acb98-4bd5-42dc-9489-2b540c7a9381.png?v=1796213488), [ANGLE](https://chucklevins.com/cdn/shop/files/d817b2b9-06a2-43f3-ace9-8bb4ead5fc39.png?v=1796213488) |
| SHIFT key (`key_shift`) | 1 | 20.17 drw ±0.2 x 8.38 drw ±0.2 | 1 drw ±0.1 | #202022; matt, as the deck | [M14](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_User_Manual.pdf#page=14), [R_KEYS](https://djworx.com/wp-content/uploads/2026/10/CDJ-1500X-Review_04.png), [ANGLE](https://chucklevins.com/cdn/shop/files/d817b2b9-06a2-43f3-ace9-8bb4ead5fc39.png?v=1796213488) |
| CUE key (`key_cue`) | 1 | 25.45 drw ±0.2 dia | 1 drw ±0.1 | #202022; matt, as the deck | [M14](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_User_Manual.pdf#page=14), [R_KEYS](https://djworx.com/wp-content/uploads/2026/10/CDJ-1500X-Review_04.png), [FRONTA](https://chucklevins.com/cdn/shop/files/f3f24e26-3955-4b86-ab86-ebfa48971986.png?v=1796213489) |
| PLAY/PAUSE key (`key_play`) | 1 | 25.45 drw ±0.2 dia | 1 drw ±0.1 | #202022; matt, as the deck | [M14](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_User_Manual.pdf#page=14), [R_KEYS](https://djworx.com/wp-content/uploads/2026/10/CDJ-1500X-Review_04.png), [FRONTA](https://chucklevins.com/cdn/shop/files/f3f24e26-3955-4b86-ab86-ebfa48971986.png?v=1796213489) |
| Knob, turn and press (BEAT LOOP, BROWSE) (`knob`) | 2 | 18.9 drw ±0.15 dia | 17.8 drw ±0.15 | #9a9da2; satin silver, 60 fine flutes that run out to a smooth foot; polished ring on top round a sunk dark grey disc | [M16](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_User_Manual.pdf#page=16), [M14](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_User_Manual.pdf#page=14), [LOW](https://chucklevins.com/cdn/shop/files/8740de3e-11ea-4f43-b593-4514c61d3cc4.png?v=1796213488) |
| Dark gap round the jog wheel (`jog_well`) | 1 | 156.08 drw ±0.2 dia | 4 est ±3 | #060607; matt black | [M14](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_User_Manual.pdf#page=14), [FLAT](https://chucklevins.com/cdn/shop/files/618acb98-4bd5-42dc-9489-2b540c7a9381.png?v=1796213488), [ANGLE](https://chucklevins.com/cdn/shop/files/d817b2b9-06a2-43f3-ace9-8bb4ead5fc39.png?v=1796213488) |
| Jog wheel rim with diamond knurl (`jog_rim`) | 1 | 153.1 drw ±0.2 dia | 12 drw ±0.15 | #1d1d1f; satin dark grey; the knurl looks darker than the top | [M16](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_User_Manual.pdf#page=16), [M14](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_User_Manual.pdf#page=14), [FRONTA](https://chucklevins.com/cdn/shop/files/f3f24e26-3955-4b86-ab86-ebfa48971986.png?v=1796213489) |
| Top plate of the jog wheel (`jog_plate`) | 1 | 128.2 photo ±0.2 dia | 0.8 est ±0.4 | #28282a; plain satin dark grey, no print, no lines | [FLAT](https://chucklevins.com/cdn/shop/files/618acb98-4bd5-42dc-9489-2b540c7a9381.png?v=1796213488), [ANGLE](https://chucklevins.com/cdn/shop/files/d817b2b9-06a2-43f3-ace9-8bb4ead5fc39.png?v=1796213488), [R_TOP](https://djworx.com/wp-content/uploads/2026/10/CDJ-1500X-Review_01-scaled-e1791220216362.jpg) |
| Round display in the jog wheel (`jog_display`) | 1 | 62.26 drw ±0.2 dia | 7.3 photo ±0.3 | #050506; mirror gloss cover, black behind | [FLAT](https://chucklevins.com/cdn/shop/files/618acb98-4bd5-42dc-9489-2b540c7a9381.png?v=1796213488), [ANGLE](https://chucklevins.com/cdn/shop/files/d817b2b9-06a2-43f3-ace9-8bb4ead5fc39.png?v=1796213488), [FRONTA](https://chucklevins.com/cdn/shop/files/f3f24e26-3955-4b86-ab86-ebfa48971986.png?v=1796213489) |
| Sunk field of the tempo slider (`tempo_well`) | 1 | 21.71 drw ±0.2 x 125.71 drw ±0.2 | 5.7 est ±0.8 | #1e1e20; fine matt grain, as the deck | [M14](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_User_Manual.pdf#page=14), [FRONTA](https://chucklevins.com/cdn/shop/files/f3f24e26-3955-4b86-ab86-ebfa48971986.png?v=1796213489), [ANGLE](https://chucklevins.com/cdn/shop/files/d817b2b9-06a2-43f3-ace9-8bb4ead5fc39.png?v=1796213488) |
| Tempo slider cap (`tempo_cap`) | 1 | cap 18 drw ±0.2 x 20 drw ±0.2 | 8.6 drw ±0.15 | #1a1a1c; satin dark grey, white line | [M14](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_User_Manual.pdf#page=14), [M16](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_User_Manual.pdf#page=16), [ANGLE](https://chucklevins.com/cdn/shop/files/d817b2b9-06a2-43f3-ace9-8bb4ead5fc39.png?v=1796213488) |
| EJECT key (`key_eject`) | 1 | 15.22 drw ±0.15 x 7.22 drw ±0.15 | 0.7 photo ±0.4 | #1f1f21; smooth satin, darker than the case | [M16](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_User_Manual.pdf#page=16), [LOW](https://chucklevins.com/cdn/shop/files/8740de3e-11ea-4f43-b593-4514c61d3cc4.png?v=1796213488), [R_USB](https://cdn.digitaldjtips.com/app/uploads/2026/07/02130739/usb-1500x.jpg) |
| NFC touch point (`nfc_plate`) | 1 | 18.8 drw ±0.15 x 18.8 drw ±0.15 | 1 est ±0.4 | #030304; mirror gloss black, white print | [M16](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_User_Manual.pdf#page=16), [LOW](https://chucklevins.com/cdn/shop/files/8740de3e-11ea-4f43-b593-4514c61d3cc4.png?v=1796213488), [R_NFC](https://cdn.digitaldjtips.com/app/uploads/2026/07/02130836/nfc-1500x.jpg) |
| Light bar of the NFC touch point (`nfc_led`) | 1 | 2.8 drw ±0.15 x 1 drw ±0.15 | 0.1 est ±0.1 | #ffffff; shines through the plate | [M16](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_User_Manual.pdf#page=16), [LOW](https://chucklevins.com/cdn/shop/files/8740de3e-11ea-4f43-b593-4514c61d3cc4.png?v=1796213488), [R_USB](https://cdn.digitaldjtips.com/app/uploads/2026/07/02130739/usb-1500x.jpg) |
| USB 1 socket, type C, in the left wall of the bay (`usb_c_bay`) | 1 | 9 drw ±0.15 x 3.83 drw ±0.15 | 0.1 est ±0.1 | #a9abad; nickel | [M16](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_User_Manual.pdf#page=16), [LOW](https://chucklevins.com/cdn/shop/files/8740de3e-11ea-4f43-b593-4514c61d3cc4.png?v=1796213488), [R_USB](https://cdn.digitaldjtips.com/app/uploads/2026/07/02130739/usb-1500x.jpg) |
| USB 2 socket, type A, in the left wall of the bay (`usb_a_bay`) | 1 | 14.05 drw ±0.15 x 8.1 drw ±0.15 | 0.1 est ±0.1 | #c4c6c8; nickel | [M16](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_User_Manual.pdf#page=16), [LOW](https://chucklevins.com/cdn/shop/files/8740de3e-11ea-4f43-b593-4514c61d3cc4.png?v=1796213488), [R_USB](https://cdn.digitaldjtips.com/app/uploads/2026/07/02130739/usb-1500x.jpg) |
| Rating plate in the bay (`bay_label`) | 1 | 15.4 photo ±0.7 x 25 drw ±0.15 | 0.3 est ±0.2 | #151516; glossy, smooth, darker than the wall; a fine bright line on its front edge | [M16](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_User_Manual.pdf#page=16), [LOW](https://chucklevins.com/cdn/shop/files/8740de3e-11ea-4f43-b593-4514c61d3cc4.png?v=1796213488), [LOWUSB](https://chucklevins.com/cdn/shop/files/855de014-4c03-404a-9e24-bc6e84771ebb.png?v=1796213487) |
| Front LED above the bay (`bay_light`) | 1 | 60 est ±40 x 3 est ±2 | 0.5 est ±0.4 | #ffb14a; glows | [LOW](https://chucklevins.com/cdn/shop/files/8740de3e-11ea-4f43-b593-4514c61d3cc4.png?v=1796213488), [R_FRONT](https://musictech.com/wp-content/uploads/2026/07/AlphaTheta-CDJ-1500X-2-credit-press@1400x1050.jpg), [M110](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_User_Manual.pdf#page=110) |
| Frame of the power key (`power_frame`) | 1 | 21.4 drw ±0.15 x 17.2 drw ±0.15 | 0.6 photo ±0.4 | #1b1b1d; smooth satin | [Q2](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_Quick_Start_Guide.pdf#page=2), [REAR](https://chucklevins.com/cdn/shop/files/466598ad-f6c0-4665-997e-b858620b84ef.png?v=1796213488) |
| Power key (`key_power`) | 1 | 15.6 photo ±0.15 x 11.1 photo ±0.15 | 0.5 est ±0.6 | #232325; smooth satin | [REAR](https://chucklevins.com/cdn/shop/files/466598ad-f6c0-4665-997e-b858620b84ef.png?v=1796213488), [Q2](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_Quick_Start_Guide.pdf#page=2), [M17](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_User_Manual.pdf#page=17) |
| Cord hook (`cord_hook`) | 1 | 17.63 drw ±0.15 x 21.5 drw ±0.15 | 7 est ±3 | #29292b; smooth matt | [Q2](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_Quick_Start_Guide.pdf#page=2), [REAR](https://chucklevins.com/cdn/shop/files/466598ad-f6c0-4665-997e-b858620b84ef.png?v=1796213488), [M31](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_User_Manual.pdf#page=31) |
| Screw of the rear panel (`screw_rear`) | 7 | 6.2 photo ±0.15 dia | 1.15 est ±0.4 | #1a1a1b; satin black | [REAR](https://chucklevins.com/cdn/shop/files/466598ad-f6c0-4665-997e-b858620b84ef.png?v=1796213488), [PAGE4](https://www.energyson.fr/230623/cdj-1500x.jpg) |
| Screw of the cord hook (`screw_hook`) | 1 | 5.4 photo ±0.15 dia | 1.15 est ±0.4 | #1a1a1b; satin black | [REAR](https://chucklevins.com/cdn/shop/files/466598ad-f6c0-4665-997e-b858620b84ef.png?v=1796213488), [Q2](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_Quick_Start_Guide.pdf#page=2) |
| USB type C socket at the rear (`usb_c_rear`) | 2 | 8.7 drw ±0.15 x 2.7 drw ±0.15 | 0.1 est ±0.2 | #b9bbbd; nickel | [Q2](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_Quick_Start_Guide.pdf#page=2), [REAR](https://chucklevins.com/cdn/shop/files/466598ad-f6c0-4665-997e-b858620b84ef.png?v=1796213488), [M17](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_User_Manual.pdf#page=17) |
| Metal plate behind both RCA sockets (`rca_plate`) | 1 | 26.6 photo ±0.15 x 12.7 photo ±0.15 | 0.5 est ±0.2 | #9aa2a2; satin metal | [REAR](https://chucklevins.com/cdn/shop/files/466598ad-f6c0-4665-997e-b858620b84ef.png?v=1796213488), [Q2](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_Quick_Start_Guide.pdf#page=2) |
| RCA socket (`rca`) | 2 | 8.3 drw ±0.15 dia | 7.5 est ±1.5 | #e9e6e0; polished sleeve | [Q2](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_Quick_Start_Guide.pdf#page=2), [REAR](https://chucklevins.com/cdn/shop/files/466598ad-f6c0-4665-997e-b858620b84ef.png?v=1796213488), [M17](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_User_Manual.pdf#page=17) |
| LINK socket, RJ45 (`rj45`) | 1 | 16 photo ±0.15 x 13.6 photo ±0.15 | 0.1 est ±0.3 | #d6d6d8; bright, light grey | [REAR](https://chucklevins.com/cdn/shop/files/466598ad-f6c0-4665-997e-b858620b84ef.png?v=1796213488), [Q2](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_Quick_Start_Guide.pdf#page=2), [M17](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_User_Manual.pdf#page=17) |
| Security slot (`kensington`) | 1 | 3.1 drw ±0.15 x 7.1 drw ±0.15 | 0.05 est ±0.05 | #020202; dark | [Q2](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_Quick_Start_Guide.pdf#page=2), [REAR](https://chucklevins.com/cdn/shop/files/466598ad-f6c0-4665-997e-b858620b84ef.png?v=1796213488), [M17](https://leisuretec.co.uk/cdn/shop/files/CDJ-1500X_User_Manual.pdf#page=17) |

## How each piece is built

- **Upper shell: deck, screen frame and skirt in one moulding**: Pull the end outline (SIDE in this script) across the full width. Round the four upright corners by 3.04 mm. Hollow it from below, wall 2.5 mm. Cut the arch into the front wall, the screen opening square to the leaning face, the pocket for the NFC plate and the six cap holes. Sink the deck 2 mm for the deck sheet, which carries openings and print.
- **Deck with its openings**: Flat sheet, one opening for every key, the jog well and the fader well. Lay it flush into the shell.
- **Round cap in the end wall**: Flat disc in a hole of 9.1 mm.
- **Cover glass over the whole screen part**: Flat sheet with a tiny bevel, let into the leaning opening 0.3 mm below the frame.
- **Dark gap round the glass**: Flat frame round the glass.
- **Touchscreen, 10.1 inch**: Picture plane level with the glass.
- **Lower case: tray with a thin rim**: Pull the front outline (OUTL) along the depth. Keep only what lies inside the end outline (CSIDE). Cut out the inside, leaving the rim.
- **Front insert with the USB bay**: Pull the plan outline with the bay up from z 5.5 to 52.3. Add the floor as an end outline. Trim everything to the inner line of the rim. Cut the EJECT opening square to the slanted face and the two ports into the left wall of the bay.
- **Ceiling of the USB bay**: Block with a rounded hollow that gets lower toward the back.
- **Rear panel with the sockets**: Outline (RIN) pulled 2.5 mm deep. Cut seven round screw recesses and every socket opening.
- **Underside of the screen part**: Flat plate, leaning 10 degrees like the screen. Cut seven shallow round recesses.
- **Rubber foot**: Rounded box.
- **DELETE key**: Rounded shape with a bevelled top edge. Leave a dark gap to the deck.
- **Small round window beside DELETE**: Short pin, level with the deck.
- **HOT CUE key**: Rounded shape with a bevelled top edge. Leave a dark gap to the deck.
- **BACK key**: Half of a stadium, straight inner end. Bevel the top edge by 0.45 mm.
- **TAG TRACK key**: Half of a stadium, straight inner end. Bevel the top edge by 0.45 mm.
- **Opening of BACK and TAG TRACK with its rib**: Leave a 0.7 mm rib in the middle of the stadium opening.
- **SHIFT key**: Rounded shape with a bevelled top edge. Leave a dark gap to the deck.
- **CUE key**: Rounded shape with a bevelled top edge. Leave a dark gap to the deck.
- **PLAY/PAUSE key**: Rounded shape with a bevelled top edge. Leave a dark gap to the deck.
- **Knob, turn and press (BEAT LOOP, BROWSE)**: Turn the outline. Cut 60 narrow round flutes from the shoulder down to 5.6 mm, running out. Set the dark disc 1 mm deep into the funnel. Darken the foot chamfer.
- **Dark gap round the jog wheel**: Dark disc below the deck.
- **Jog wheel rim with diamond knurl**: Turn the sloping flank. Cut two sets of crossing grooves, 180 each, 45 degrees left and right, or set 180 x 9 small pyramids. Add the plain ring on top.
- **Top plate of the jog wheel**: Flat ring with a sharp hole for the display glass.
- **Round display in the jog wheel**: Black pot, black disc 4.7 mm below the cover. Set the 72 marks by angle: 10 k plus and minus 2.12 degrees. Clear cover on top.
- **Sunk field of the tempo slider**: Sink the tray with a 0.45 mm edge bevel. Cut the slot through its floor.
- **Tempo slider cap**: End outline: lip, hollow curve, flat ridge; pull it 18 mm wide. Round every edge by 0.4 mm. White line on the ridge.
- **EJECT key**: Rounded box with a bevel of 0.6 mm.
- **NFC touch point**: Square plate with small round corners, flush in the skirt.
- **Light bar of the NFC touch point**: Flat glowing bar.
- **USB 1 socket, type C, in the left wall of the bay**: Stadium shell with a tongue, let in behind the wall.
- **USB 2 socket, type A, in the left wall of the bay**: Metal shell with a tongue, let in behind the wall.
- **Rating plate in the bay**: Thin plate with round corners on the left wall of the bay, 28 mm behind the start of the wall.
- **Front LED above the bay**: Unseen area light under the ceiling, amber, pointing down.
- **Frame of the power key**: Frame with a deep dark opening. Two upright bars.
- **Power key**: Rounded box in the frame.
- **Cord hook**: Outline pulled 7 mm deep. Round seat for the screw, open below. Slant the front face over the lowest 3.4 mm. Free space for the cable behind the upper half.
- **Screw of the rear panel**: Domed head, cross slot.
- **Screw of the cord hook**: Domed head, cross slot, washer.
- **USB type C socket at the rear**: Stadium shell with a tongue.
- **Metal plate behind both RCA sockets**: Two discs joined by a web.
- **RCA socket**: Sleeve, coloured insert, dark bore.
- **LINK socket, RJ45**: Box with a stepped opening, latch side up. Eight contacts.
- **Security slot**: Cut the recess, then the slot.

## What each control does

- PLAY/PAUSE: starts and stops.
- CUE: sets and calls the cue point; with SHIFT back to the start of the track.
- HOT CUE A to H: call stored points; DELETE with a letter removes one.
- BEAT LOOP: turn for the length, press for a loop; with SHIFT reloop.
- BROWSE: turn and press to choose a track; BACK steps back; TAG TRACK marks a track.
- Jog wheel: touch the top to scratch, turn the rim to bend the speed.
- TEMPO: minus at the rear, plus toward the player.
- EJECT: hold before a USB device is pulled out.
- NFC point: hold a phone on it to log in.

## Leave blank

- Maker and partner logos (`brand_mark` zones).
