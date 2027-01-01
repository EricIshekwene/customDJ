# RP-4000 MK2: build brief

Direct drive turntable in matt black with silver keys: square START/STOP key, speed keys with red windows, silver pitch slider, S-shaped tonearm with a black headshell, a red strobe lamp beside the power knob and a hinged clear cover.

Body 450 x 352 mm, top face 81.93 mm above the desk. Read `parts.json` for every piece, `assembly.json` for where each goes, `images.json` for reference pictures.

## Start from

The PLX-500 packet: same platter with four rows of strobe dots, same tonearm, weight, rest and lifter (here 2.7 mm lower), same power knob and slider cap. Case, feet, rear wall, keys, stylus light and headshell are different. The studio factory builds this packet with its general tonearm; its shapes are chosen by device id in turntable_io.py, arms.py and io_housing.py, so add this id there.

## New shapes

- Case from three layers: 5 mm top plate, upright band, grained tub that leans in and ends in a wide rounded edge.
- Feet: fixed black drum, narrow neck, flat black disc.
- Rear: two hinge holders with black slots and four screws each, dark cable opening with rounded lower corners, power inlet in a box of its own below.
- Keys: silver blocks in low black frames.
- Headshell with three round holes, two slots, folded front and a blade-shaped finger lift; slim black cartridge.
- Plain silver stylus light with a silver switch in one pill-shaped plate.

## Pieces

| piece | count | size (mm) | height | colour and finish | look at |
| --- | --- | --- | --- | --- | --- |
| Ring under the top plate (`case`) | 1 | 450 pub x 352 pub | 10.04 drw ±0.3 | #17181a; fine grain, matt black | [MREAR](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7), [BA](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_BA.jpg), [AB1](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_AB1.jpg) |
| Top plate (`top_cover`) | 1 | 449.28 drw ±0.3 x 351.28 est ±0.4 | 5.01 drw ±0.3 | #1c1d20; matt black powder paint with a fine even grain; the rounded edge catches a thin light line; printing white | [MTOP](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7), [MREAR](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7), [TP](https://www.reloop.com/media/catalog/product/2/3/9/239857_Reloop_TP.jpg) |
| Tub (`lower_chassis`) | 1 | 448.18 drw ±0.3 x 350.18 est ±0.6 | 41.92 drw ±0.3 | #17181a; grained, matt black | [MREAR](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7), [BA](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_BA.jpg), [PP](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_PP.jpg) |
| Tray below the tub (`tray`) | 1 | 269.38 drw ±0.3 x 210 est ±60 | 11.48 drw ±0.3 | #141416; grained, matt black | [MREAR](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7), [BA](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_BA.jpg), [USED_BELOW](https://images.marktplaats.com/api/v1/hz-mp-pro-listing/images/55953157-abf6-4fb6-a68b-1768b4900fe3?rule=ecg_mp_eps$_87.jpg) |
| Round stud below the tray (`tray_pad`) | 3 | 18 photo ±0.6 dia | 5 photo ±1 | #17181a; matt black | [BA](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_BA.jpg), [MREAR](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7) |
| Foot, fixed drum (`foot_drum`) | 4 | 64.88 drw ±0.3 dia | 18 est ±4 | #17181a; matt black | [MREAR](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7), [BA](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_BA.jpg), [PP](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_PP.jpg) |
| Foot, neck (`foot_neck`) | 4 | 45.91 drw ±0.3 dia | 1.99 drw ±1 | #121214; matt black | [MREAR](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7), [BA](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_BA.jpg) |
| Foot disc (`foot`) | 4 | 67.87 drw ±0.3 dia | 12.4 drw ±0.3 | #19191b; satin black, a fine light line at the upper bevel | [MREAR](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7), [BA](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_BA.jpg), [PP](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_PP.jpg) |
| Hinge holder (`hinge_holder`) | 2 | 52.5 drw ±0.3 x 28.45 drw ±0.3 | 0.2 drw ±0.5 | #17181a; matt black | [MREAR](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7), [BA](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_BA.jpg), [AB6](https://www.reloop.com/media/catalog/product/2/3/9/239857_Reloop_AB6.jpg) |
| Screw of the hinge holder (`hinge_screw`) | 8 | 2.5 drw ±0.3 dia | 0.8 est ±0.4 | #26272a; black | [MREAR](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7), [BA](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_BA.jpg) |
| Inside of the cable opening (`cable_bay`) | 1 | 47 drw ±0.3 x 18 est ±10 | 22.5 drw ±0.3 | #050506; black | [BA](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_BA.jpg), [MREAR](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7) |
| Box of the power inlet (`inlet_box`) | 1 | 47 drw ±0.3 x 44 est ±20 | 16.2 drw ±0.3 | #17181a; matt black | [BA](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_BA.jpg), [MREAR](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7) |
| Power inlet, 2 pins (`ac_inlet`) | 1 | 22.46 drw ±0.3 x 13.17 drw ±0.3 |  | #1b1b1c; satin | [MREAR](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7), [BA](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_BA.jpg) |
| RCA cable and ground wire (`audio_cable`) | 1 | 4.5 est ±1 dia |  | #141415; satin | [MPARTS](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7), [USED_MOTOR](https://cdn.long-mcquade.com/files/clearance/lg_47_34f46850d79efcfc35d4fdae89fec473_PXL_20250319_150706100.MP.webp) |
| Platter (`platter`) | 1 | 332 drw ±0.2 dia | 11.9 photo ±0.4 | #b9b9bb; bright turned lip and shoulder; the 30 degree cone between them is satin black with raised bright dots | [MTOP](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7), [FR](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_FR.jpg), [AB7](https://www.reloop.com/media/catalog/product/2/3/9/239857_Reloop_AB7.jpg) |
| Slip mat (`slip_mat`) | 1 | 295 drw ±0.2 dia | 2.4 photo ±0.6 | #18181a; black felt with a white printed ring | [TP](https://www.reloop.com/media/catalog/product/2/3/9/239857_Reloop_TP.jpg), [MTOP](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7), [BA](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_BA.jpg) |
| Centre spindle (`spindle`) | 1 | 7.39 drw ±0.3 dia | 11.3 photo ±0.8 | #c8c8ca; polished | [BA](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_BA.jpg), [MTOP](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7), [FR](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_FR.jpg) |
| Voltage selector under the platter (`voltage_selector`) | 1 | 9.94 drw ±0.2 x 6.4 drw ±0.2 | 1.5 est ±1 | #0a0a0a; dark window | [MTOP](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7), [USED_MOTOR](https://cdn.long-mcquade.com/files/clearance/lg_47_34f46850d79efcfc35d4fdae89fec473_PXL_20250319_150706100.MP.webp), [MPARTS](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7) |
| POWER knob, metal sleeve (`power_sleeve`) | 1 | 30.4 photo ±0.5 dia | 21.75 photo ±0.2 | #b4b5b7; satin silver, bright edge | [MTOP](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7), [FR](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_FR.jpg), [AB1](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_AB1.jpg) |
| POWER knob, cap (`power_cap`) | 1 | 24.8 drw ±0.2 dia | 21.75 photo ±0.2 | #1a1a1b; satin black, fine ribs round the edge, light printing | [TP](https://www.reloop.com/media/catalog/product/2/3/9/239857_Reloop_TP.jpg), [AB1](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_AB1.jpg), [MTOP](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7) |
| Strobe light window (`strobe_window`) | 1 | 8.2 photo ±0.5 x 21.4 photo ±0.4 | 15.25 photo ±0.4 | #e8281f; gloss | [AB1](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_AB1.jpg), [FR](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_FR.jpg), [PP](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_PP.jpg) |
| Frame of START/STOP (`start_frame`) | 1 | 43.1 drw ±0.2 x 33.1 drw ±0.2 | 4.2 est ±1 | #0d0d0f; satin black, a thin light line on its edge | [MTOP](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7), [TP](https://www.reloop.com/media/catalog/product/2/3/9/239857_Reloop_TP.jpg), [AB1](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_AB1.jpg) |
| START/STOP button (`start_cap`) | 1 | 39.53 drw ±0.2 x 29.49 drw ±0.2 | 2.8 photo ±0.2 | #c9cacc; finely brushed silver, black lettering | [TP](https://www.reloop.com/media/catalog/product/2/3/9/239857_Reloop_TP.jpg), [AB1](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_AB1.jpg), [MTOP](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7) |
| Frame of the speed keys (`key_frame`) | 1 | 49.1 drw ±0.2 x 9.6 drw ±0.2 | 4 est ±1 | #0d0d0f; satin black, a thin light line on its edge | [MTOP](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7), [TP](https://www.reloop.com/media/catalog/product/2/3/9/239857_Reloop_TP.jpg), [AB1](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_AB1.jpg) |
| Speed key (`speed_key`) | 2 | 22.18 drw ±0.2 x 6.68 drw ±0.2 | 1.65 photo ±0.2 | #c9cacc; finely brushed silver, black numbers | [MTOP](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7), [TP](https://www.reloop.com/media/catalog/product/2/3/9/239857_Reloop_TP.jpg), [AB1](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_AB1.jpg) |
| Frame of a small key (`small_frame`) | 3 | 20.5 drw ±0.2 x 9.53 drw ±0.2 | 3.9 est ±1 | #0d0d0f; satin black, a thin light line on its edge | [MTOP](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7), [AB7](https://www.reloop.com/media/catalog/product/2/3/9/239857_Reloop_AB7.jpg), [TP](https://www.reloop.com/media/catalog/product/2/3/9/239857_Reloop_TP.jpg) |
| Small key (`small_key`) | 3 | 17 photo ±0.3 x 6.1 photo ±0.3 | 1.9 photo ±0.2 | #c9cacc; finely brushed silver, black letters | [AB7](https://www.reloop.com/media/catalog/product/2/3/9/239857_Reloop_AB7.jpg), [MTOP](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7), [TP](https://www.reloop.com/media/catalog/product/2/3/9/239857_Reloop_TP.jpg) |
| Red light above a key (`led_red`) | 2 | 5.5 drw ±0.2 x 2.5 drw ±0.2 | 0.1 est ±0.1 | #ff2020; clear bar, flush with the plate, glowing | [TP](https://www.reloop.com/media/catalog/product/2/3/9/239857_Reloop_TP.jpg), [MTOP](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7), [AB7](https://www.reloop.com/media/catalog/product/2/3/9/239857_Reloop_AB7.jpg) |
| Green light at zero (`led_green`) | 1 | 5.5 drw ±0.2 x 2.5 drw ±0.2 | 0.1 est ±0.1 | #8dff1e; clear bar, flush with the plate, glowing | [TP](https://www.reloop.com/media/catalog/product/2/3/9/239857_Reloop_TP.jpg), [MTOP](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7), [AB7](https://www.reloop.com/media/catalog/product/2/3/9/239857_Reloop_AB7.jpg) |
| Plate of the stylus light (`light_pod`) | 1 | 28.3 drw ±0.2 x 14.3 drw ±0.2 | 2.2 est ±0.6 | #19191b; satin black | [MTOP](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7), [TP](https://www.reloop.com/media/catalog/product/2/3/9/239857_Reloop_TP.jpg), [PP](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_PP.jpg) |
| Stylus light (`stylus_light`) | 1 | 9.9 photo ±0.3 dia | 28.6 photo ±0.4 | #c6c7c9; plain, finely brushed silver | [PP](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_PP.jpg), [TP](https://www.reloop.com/media/catalog/product/2/3/9/239857_Reloop_TP.jpg), [MTOP](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7) |
| Switch of the stylus light (`light_switch`) | 1 | 5.4 photo ±0.2 dia | 5 photo ±0.4 | #c6c7c9; silver | [MTOP](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7), [PP](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_PP.jpg), [TP](https://www.reloop.com/media/catalog/product/2/3/9/239857_Reloop_TP.jpg) |
| Pitch slider cap (`pitch_cap`) | 1 | cap 16.5 drw ±0.2 x 20 drw ±0.2 | 8.7 photo ±0.4 | #c9cacc; satin silver, black groove line across the ridge | [MTOP](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7), [AB7](https://www.reloop.com/media/catalog/product/2/3/9/239857_Reloop_AB7.jpg), [PP](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_PP.jpg) |
| Arm base disc (`arm_base`) | 1 | 79 photo ±0.4 dia | 1.54 photo ±0.4 | #111112; satin black | [MTOP](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7), [MREAR](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7), [TP](https://www.reloop.com/media/catalog/product/2/3/9/239857_Reloop_TP.jpg) |
| Arm bearing seat (`turret`) | 1 | 37.2 photo ±0.4 dia | 9.1 photo ±0.4 | #131314; satin black | [MTOP](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7), [PP](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_PP.jpg) |
| Anti-skating housing (`antiskate_housing`) | 1 | 44 photo ±0.4 x 20 photo ±0.4 | 8.2 photo ±0.4 | #131314; satin black | [MTOP](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7), [MREAR](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7), [PP](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_PP.jpg) |
| ANTI-SKATING dial (`antiskate_dial`) | 1 | 19 photo ±0.4 dia | 4.92 photo ±0.4 | #1b1b1c; grained black, light printing | [MTOP](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7), [MREAR](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7), [TP](https://www.reloop.com/media/catalog/product/2/3/9/239857_Reloop_TP.jpg) |
| Arm bracket (`arm_bracket`) | 1 | 40.6 photo ±0.4 x 8.5 photo ±0.5 | 41.54 photo ±0.4 | #1d1d1f; satin black | [FR](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_FR.jpg), [PP](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_PP.jpg), [MTOP](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7) |
| Gimbal frame (`gimbal`) | 1 | 39.8 photo ±0.4 x 9.85 photo ±0.4 | 24.73 photo ±0.4 | #1b1b1d; satin black, bright grey tube across | [FR](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_FR.jpg), [PP](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_PP.jpg), [MREAR](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7) |
| Pivot screw (`pivot_screw`) | 2 | 6.1 photo ±0.4 dia | 0.5 photo ±0.4 | #cfcfd1; bright | [TP](https://www.reloop.com/media/catalog/product/2/3/9/239857_Reloop_TP.jpg), [MTOP](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7), [PP](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_PP.jpg) |
| Arm body (`arm_body`) | 1 | 14 photo ±0.4 dia | 51 photo ±0.4 | #8b8b8f; satin grey metallic | [MTOP](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7), [TP](https://www.reloop.com/media/catalog/product/2/3/9/239857_Reloop_TP.jpg), [PP](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_PP.jpg) |
| Arm tube (`arm_tube`) | 1 | 9.5 photo ±0.4 dia | 9.5 photo ±0.4 | #d4d4d6; polished chrome | [MTOP](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7), [AB2](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_AB2.jpg), [TP](https://www.reloop.com/media/catalog/product/2/3/9/239857_Reloop_TP.jpg) |
| Headshell lock nut (`locking_nut`) | 1 | 14 photo ±0.4 dia | 14.4 photo ±0.4 | #cfcfd1; polished, one band of diamond knurling | [MTOP](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7), [AB8](https://www.reloop.com/media/catalog/product/2/3/9/239857_Reloop_AB8.jpg), [PP](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_PP.jpg) |
| Weight shaft (`rear_shaft`) | 1 | 8.8 photo ±0.4 dia | 43 photo ±0.4 | #cfcfd1; polished, black line along the top | [MTOP](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7), [TP](https://www.reloop.com/media/catalog/product/2/3/9/239857_Reloop_TP.jpg), [AB2](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_AB2.jpg) |
| Stylus pressure ring (`pressure_ring`) | 1 | 30.9 photo ±0.4 dia | 9 photo ±0.4 | #101011; satin black, light printing on the cone, knurled edge | [MTOP](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7), [PP](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_PP.jpg), [FR](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_FR.jpg) |
| Balance weight (`counterweight`) | 1 | 29.7 photo ±0.4 dia | 19.55 photo ±0.4 | #c6c6c8; polished; two black knurled bands near the rear | [MTOP](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7), [PP](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_PP.jpg), [AB2](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_AB2.jpg) |
| Knurled band of the weight (`weight_band`) | 1 | 30.2 photo ±0.4 dia | 7 photo ±0.4 | #141415; black | [TP](https://www.reloop.com/media/catalog/product/2/3/9/239857_Reloop_TP.jpg), [PP](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_PP.jpg) |
| Arm rest housing (`rest_housing`) | 1 | 20.3 photo ±0.4 x 40.2 photo ±0.6 | 7.6 photo ±0.4 | #121213; satin black | [MTOP](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7), [PP](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_PP.jpg), [FR](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_FR.jpg) |
| Post of the arm rest (`rest_post`) | 1 | 5 photo ±0.4 dia | 4 photo ±1 | #c9c9cb; polished | [AB2](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_AB2.jpg), [PP](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_PP.jpg), [FR](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_FR.jpg) |
| Arm rest (`arm_rest`) | 1 | 18.2 photo ±0.4 x 7 photo ±0.4 | 20.2 photo ±1.2 | #1c1c1d; satin black | [PP](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_PP.jpg), [FR](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_FR.jpg), [TP](https://www.reloop.com/media/catalog/product/2/3/9/239857_Reloop_TP.jpg) |
| Arm clamp (`arm_clamp`) | 1 | 17.7 photo ±0.8 x 2.4 photo ±0.6 | 16.1 photo ±1 | #17181a; satin black, a light line on both edges of the hoop | [AB2](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_AB2.jpg), [PP](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_PP.jpg), [FR](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_FR.jpg) |
| Arm lifter (`lifter_bar`) | 1 | 45 photo ±0.5 x 26.5 photo ±0.6 | 7 photo ±0.4 | #121213; satin black | [PP](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_PP.jpg), [TP](https://www.reloop.com/media/catalog/product/2/3/9/239857_Reloop_TP.jpg), [FR](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_FR.jpg) |
| Block with the lifter screw (`lifter_block`) | 1 | 12.4 est ±3 x 8.85 photo ±0.4 | 2.95 photo ±0.4 | #121213; satin black | [PP](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_PP.jpg), [AB2](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_AB2.jpg) |
| Lifter height screw (`lifter_screw`) | 1 | 3.75 photo ±0.4 dia | 1.4 est ±0.5 | #8d8d8f; bright | [PP](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_PP.jpg), [MPARTS](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7) |
| Cover plate beside the lever (`base_cover`) | 1 | 29 photo ±0.4 x 22.3 photo ±0.4 | 1.55 photo ±0.4 | #121213; satin black | [PP](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_PP.jpg), [MREAR](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7), [TP](https://www.reloop.com/media/catalog/product/2/3/9/239857_Reloop_TP.jpg) |
| Round plate under the arm (`scale_plate`) | 1 | 115 drw ±0.2 dia | 1.2 photo ±0.6 | #1a1b1d; satin black, plain: no scale is printed on it | [TP](https://www.reloop.com/media/catalog/product/2/3/9/239857_Reloop_TP.jpg), [MTOP](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7), [FR](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_FR.jpg) |
| Arm height ring (`height_ring`) | 1 | 87 drw ±0.8 dia | 9.6 photo ±0.4 | #131315; satin black | [BA](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_BA.jpg), [AB8](https://www.reloop.com/media/catalog/product/2/3/9/239857_Reloop_AB8.jpg), [MTOP](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7) |
| Curved block below the arm lifter (`lift_carrier`) | 1 | 29.5 photo ±2 x 28 photo ±2 | 3.4 photo ±1.2 | #151517; satin black, a light line on the upper edge | [AB8](https://www.reloop.com/media/catalog/product/2/3/9/239857_Reloop_AB8.jpg), [TP](https://www.reloop.com/media/catalog/product/2/3/9/239857_Reloop_TP.jpg) |
| Arm lifter lever (`lifter_lever`) | 1 | 5.5 photo ±0.5 dia | 25.6 photo ±0.8 | #141415; satin black handle, bright rod | [AB8](https://www.reloop.com/media/catalog/product/2/3/9/239857_Reloop_AB8.jpg), [FR](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_FR.jpg), [TP](https://www.reloop.com/media/catalog/product/2/3/9/239857_Reloop_TP.jpg) |
| Headshell (`headshell`) | 1 | 19.8 photo ±0.2 x 52 photo ±0.5 | 17.4 photo ±0.4 | #1a1b1d; satin black; the cut edges of holes and slots catch a thin light line | [AB7](https://www.reloop.com/media/catalog/product/2/3/9/239857_Reloop_AB7.jpg), [AB8](https://www.reloop.com/media/catalog/product/2/3/9/239857_Reloop_AB8.jpg), [AB2](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_AB2.jpg) |
| Cartridge screw with nut (`shell_screw`) | 2 | 4.2 photo ±0.2 dia | 10.2 photo ±0.8 | #d2d2d4; bright | [AB7](https://www.reloop.com/media/catalog/product/2/3/9/239857_Reloop_AB7.jpg), [AB8](https://www.reloop.com/media/catalog/product/2/3/9/239857_Reloop_AB8.jpg) |
| Cartridge body (`cartridge`) | 1 | 17 photo ±1 x 17 photo ±0.4 | 15.6 photo ±0.8 | #161618; satin black, light maker sign on its side: leave it blank | [AB8](https://www.reloop.com/media/catalog/product/2/3/9/239857_Reloop_AB8.jpg), [AB7](https://www.reloop.com/media/catalog/product/2/3/9/239857_Reloop_AB7.jpg), [AB2](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_AB2.jpg) |
| Stylus (`stylus`) | 1 | 7 est ±1.2 x 12.1 photo ±0.4 | 7.4 photo ±0.4 | #161618; satin black, fine metal needle holder with a blue tip; a white maker sign on its sloping top: leave it blank | [AB8](https://www.reloop.com/media/catalog/product/2/3/9/239857_Reloop_AB8.jpg), [AB7](https://www.reloop.com/media/catalog/product/2/3/9/239857_Reloop_AB7.jpg) |
| Four lead wires with clips (`lead_wires`) | 1 | 1.1 photo ±0.3 dia | 10.5 photo ±1.5 | #c0252b; red, white, green and blue | [AB8](https://www.reloop.com/media/catalog/product/2/3/9/239857_Reloop_AB8.jpg), [BA](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_BA.jpg), [MSPEC](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=8) |
| Dust cover (`dust_cover`) | 1 | 437.9 photo ±2 x 343.5 photo ±2 | 65.6 photo ±2 | #a9b4c4; clear, a touch of blue at the edges | [AB6](https://www.reloop.com/media/catalog/product/2/3/9/239857_Reloop_AB6.jpg), [MPARTS](https://www.reloop.com/media/catalog/product/pdf/2/3/9/239857_Reloop_IM.pdf#page=7), [PAGE](https://www.reloop.com/reloop-rp-4000-mk2) |
| Hinge of the dust cover (`cover_hinge`) | 2 | 46 est ±3 x 24 est ±6 | 44 est ±8 | #0f0f10; satin black | [AB6](https://www.reloop.com/media/catalog/product/2/3/9/239857_Reloop_AB6.jpg), [BA](https://djworx.com/wp-content/uploads/2018/04/239857_Reloop_BA.jpg) |
| Pad of the dust cover (`cover_pad`) | 2 | 6 photo ±2 x 8 photo ±2 | 7 est ±2 | #0c0c0c; matt | [AB6](https://www.reloop.com/media/catalog/product/2/3/9/239857_Reloop_AB6.jpg), [PAGE](https://www.reloop.com/reloop-rp-4000-mk2) |

## How each piece is built

- **Ring under the top plate**: Rounded box, hollow inside.
- **Top plate**: Flat plate with a rounded upper edge. Cut one opening for every control from assembly.json.
- **Tub**: Rounded box with the leaning sides of the profile, hollow. Cut the two holder places, the four grooves and the cable opening.
- **Tray below the tub**: Flat box under the tub.
- **Round stud below the tray**: Short round stud.
- **Foot, fixed drum**: Revolve the profile.
- **Foot, neck**: Revolve the profile.
- **Foot disc**: Revolve the profile.
- **Hinge holder**: Plate with the raised frame, slots cut beside and between the screws.
- **Screw of the hinge holder**: Small head in its round seat.
- **Inside of the cable opening**: Dark box behind the opening.
- **Box of the power inlet**: Pull the outline to the front, cut the opening for the inlet.
- **Power inlet, 2 pins**: Use the shared IEC C8 inlet (figure 8 with two pins).
- **RCA cable and ground wire**: Two round cores and a thin ground wire out of the opening. Leave it out when the stand hides it, as the maker does in its rear picture.
- **Platter**: Revolve the profile. Paint the cone black. Add the 689 studs from dots.
- **Slip mat**: Flat disc. One white printed ring 2.2 mm wide; the maker logo stays blank.
- **Centre spindle**: Revolve the profile.
- **Voltage selector under the platter**: Hidden by the platter: only needed when the platter is lifted off.
- **POWER knob, metal sleeve**: Revolve the profile, cut the notch on the left. Set strobe_window into the side.
- **POWER knob, cap**: Revolve the profile, rib the edge. Printing lies on the cap.
- **Strobe light window**: Cut the opening out of the sleeve. Clear cover flush in it, red face behind it. Red light on the dots next to it.
- **Frame of START/STOP**: Low black frame let into the top plate, a little proud of it.
- **START/STOP button**: Flat silver block with a small bevel.
- **Frame of the speed keys**: Low black frame let into the top plate, a little proud of it.
- **Speed key**: Bevelled bar with a window 4.0 x 1.5 mm.
- **Frame of a small key**: Low black frame let into the top plate, a little proud of it.
- **Small key**: Bevelled silver bar.
- **Red light above a key**: Flush bar in the plate.
- **Green light at zero**: Flush bar in the plate.
- **Plate of the stylus light**: Pill-shaped plate with a groove round it. Seat for the switch.
- **Stylus light**: Plain silver post with a black ring at its foot, an opening 3.6 wide from 18.3 to 26.7 above the top face on the side toward the spindle, a warm lamp in it. Shown raised, as in every maker picture.
- **Switch of the stylus light**: Revolve the profile.
- **Pitch slider cap**: Side outline pulled 16.5 mm wide. Black line 1.0 mm wide over the ridge.
- **Arm base disc**: Flat disc with a slot for the lever. Two small raised marks beside the slot: arm up, arm down.
- **Arm bearing seat**: Revolve the profile.
- **Anti-skating housing**: Bar with a round end that runs from the bearing seat to the dial.
- **ANTI-SKATING dial**: Revolve the profile. Printing lies on it: see the prints with level 27.62.
- **Arm bracket**: Pull the outline 8.5 mm deep; the leg runs straight down to the disc. Round the edges, round the end over the pivot.
- **Gimbal frame**: Rounded frame with 5 mm bars. Cross tube through it.
- **Pivot screw**: Bright ring with a slotted screw in it.
- **Arm body**: Revolve the profile and lay it along the arm.
- **Arm tube**: Sweep a 9.5 mm circle along the path.
- **Headshell lock nut**: Revolve the profile, diamond knurl on the 4 mm band.
- **Weight shaft**: Revolve the profile and lay it along the arm.
- **Stylus pressure ring**: Revolve the profile, fine knurl on the edge. Print the scale on the cone: 0 on top, 0.5 every 45 degrees clockwise seen from the front.
- **Balance weight**: Revolve the profile, knurl both bands (about 44 teeth) and paint them black.
- **Knurled band of the weight**: Two toothed bands painted black.
- **Arm rest housing**: Rounded nose that carries rest, clamp and lifter.
- **Post of the arm rest**: Plain pin; a bright sliver shows between the round boss and the rest.
- **Arm rest**: Pull the front outline 7 mm deep, round the edges .3 mm. The prong stands right against the tube.
- **Arm clamp**: Pull the front outline 2.4 mm deep, right in front of the prong of the rest.
- **Arm lifter**: Curved band with a narrow ridge on top, one post below.
- **Block with the lifter screw**: Small flat block on the housing with a seat for the screw.
- **Lifter height screw**: Pan head with a cross recess, sunk a little into the block.
- **Cover plate beside the lever**: Segment of a disc with the lever slot, the two raised marks beside it. Its round side is flush with the arm base disc and goes down over it to 92.23; only that edge is rounded, .5 mm.
- **Round plate under the arm**: Revolve the profile, cut it round the spindle.
- **Arm height ring**: Ribbed outline pulled up, small chamfer on top.
- **Curved block below the arm lifter**: Curved bar with a round end, concentric with the pivot.
- **Arm lifter lever**: Bent bright rod out of the slot, on it a black handle that is thickest near the rod and runs out to a small round tip.
- **Headshell**: Rear part: side outline pulled 14.4 mm wide, hollow below. Front plate: folded side outline inside the plan. Cut holes and slots, chamfer them. Blade of the lift from its front outline and its plan.
- **Cartridge screw with nut**: Cylinder head with a slot, thread and nut below.
- **Cartridge body**: Body from its side outline, 7 mm wide. Narrow web and a plate with two ears under the shell. Four pins at the rear.
- **Stylus**: Wedge from its side outline, notch in front, fine needle holder in it.
- **Four lead wires with clips**: Four clips on the pins. Four thin wires from the clips into the shell.
- **Dust cover**: Hollow box, 3 mm walls that lean in. Leave it off for the normal view; placed closed here.
- **Hinge of the dust cover**: Round barrel with an arm down into the holder and a plate into the cover.
- **Pad of the dust cover**: Small pad below the rim.

## What each control does

- The platter turns clockwise seen from above; with REVERSE it turns backwards and the light flashes.
- Both speed keys together give 78.
- The pitch range light is steady at 8 % and flashes at 16 %; RESET holds the exact speed and lights the green bar.
- The stylus light is pressed down to switch it off and pops up with the switch beside it.
- Turning the height ring lifts base, arm and weight together.

## Leave blank

- Maker and partner logos (`brand_mark` zones).
