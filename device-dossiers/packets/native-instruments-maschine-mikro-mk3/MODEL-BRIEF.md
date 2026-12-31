# Maschine Mikro MK3: build brief

A flat black wedge, 320 mm wide and 177 mm deep, 34 mm high at the rear and 23 mm at the front, made of one plain satin moulding with crisp edges and no visible screw. The right half is a field of sixteen large milky pads that glow from within; round them and at the left lie low, soft, slightly darker rubber keys whose words are the only light. At the upper left one tall fluted encoder stands beside a narrow mirror-black screen; under it runs a shallow touch groove with twenty-five tiny white lights.

Body 320.2 x 177.43 mm, top face 34.23 mm above the desk at the rear. The top slopes toward the player: from y 0 to 177.43 it goes from 34.235 to 22.844 mm above the desk (3.7 degrees). Every piece on it leans with it (`tilt_deg` in `assembly.json`), and its height counts square to the slope. Read `parts.json` for every piece, `assembly.json` for where each goes, `images.json` for reference pictures.

## Start from

Maschine MK3 packet when it exists: same family (pads, keys, strip), but its own top plate, two large screens and eight knobs. Do not reuse sizes without checking.

## New shapes

- Wedge case with front and rear walls square to the leaning top, so the top front edge overhangs by 0.6 mm and the rear foot line stands out by 2 mm.
- Encoder cap: 34 round flutes, 45 degree chamfer, shallow dish, smooth skirt and a wide conical flange in a dark ring gap.
- Touch groove with 3.9 mm long slopes at the ends and short steep sides, same moulding as the top.
- Pads as upright soft-edged cushions lit from the middle.
- Low rubber keys with cut-out lettering.

## Pieces

| piece | count | size (mm) | height | colour and finish | look at |
| --- | --- | --- | --- | --- | --- |
| Case: the four walls (`top_case`) | 1 | 321.12 photo ±0.3 x 177.43 photo ±0.3 | 31.26 photo ±0.15 | #2e2d30; fine even grain, satin | [T11](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/13569211.jpg), [T36](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/13569236.jpg), [ULEFT](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/101096/20261202_194258.jpg) |
| Case: top face (`top_cover`) | 1 | 316.5 photo ±0.4 x 171.7 photo ±0.4 | 2 est ±0.4 | #2e2d30; fine even grain, satin; the grain runs on through the floor of the touch strip | [DRAW](https://docs.native-instruments.com/online-guides/maschine-mikro-mk3-manual/en/image/uuid-4268313f-c9c3-412f-4fee-8d0bf84adff7.png), [MTOP](https://www.native-instruments.com/cdn/shop/files/f03d3ad346c0-maschine-mikro-image-01.png?v=1786053698), [T96](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/13569196.jpg) |
| Bottom plate with 14 screw wells (`bottom_plate`) | 1 | 317 photo ±0.2 x 172.9 photo ±0.2 | 2 est ±0.5 | #212127; fine grain, matt | [T31](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/13569231.jpg), [UBOT](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/101096/20261202_194131.jpg), [VBOT](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201041/8f36d5170a0b51256428eeb7fc470695.jpg) |
| Case screw (`case_screw`) | 14 | 5.25 photo ±0.15 dia | 2 est ±0.4 | #141415; satin black | [T31](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/13569231.jpg), [NEWL](https://images.marktplaats.com/api/v1/hz-mp-pro-listing/images/8f85ecaa-8374-484d-ac0f-03a9d15f8a6f?rule=ecg_mp_eps$_87.jpg), [IN98](https://media.invisioncic.com/q317750/monthly_2024_03/DSC03098.JPG.b586ac876d91e261b3e84f97f15129c7.JPG) |
| Foot (`foot`) | 4 | 30 photo ±0.2 x 23 photo ±0.2 | 2.85 photo ±0.2 | #363637; matt, fine pores, holds dust | [T31](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/13569231.jpg), [NEWL](https://images.marktplaats.com/api/v1/hz-mp-pro-listing/images/8f85ecaa-8374-484d-ac0f-03a9d15f8a6f?rule=ecg_mp_eps$_87.jpg), [T36](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/13569236.jpg) |
| Rating label (`rating_label`) | 1 | 98 photo ±0.2 x 46.65 photo ±0.2 | 0.1 est ±0.05 | #0f0e14; half gloss | [T31](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/13569231.jpg), [WLAB](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/203258/IMG_1752985145457.jpg), [NEWL](https://images.marktplaats.com/api/v1/hz-mp-pro-listing/images/8f85ecaa-8374-484d-ac0f-03a9d15f8a6f?rule=ecg_mp_eps$_87.jpg) |
| Round seal DO NOT OPEN (`seal`) | 1 | 17.9 photo ±0.2 dia | 0.08 est ±0.04 | #1a1719; half gloss | [T31](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/13569231.jpg), [WSEAL](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/203258/IMG_1752985171079.jpg), [UBOT](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/101096/20261202_194131.jpg) |
| Pad mode key, wide and low (`key_wide`) | 4 | 32.41 photo ±0.1 x 8.3 photo ±0.1 | 1.84 photo ±0.06 | #212124; smooth and silky, clearly darker than the case; edges softly rounded | [T01](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/13569201.jpg), [T96](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/13569196.jpg), [PMOD](https://www.native-instruments.com/cdn/shop/files/MASCHINE-MIKRO-MK3_overview_POI-02_modes.png?v=1772642301) |
| Function key, low (`key_low`) | 14 | 24.36 photo ±0.1 x 8.34 photo ±0.1 | 1.84 photo ±0.06 | #212124; smooth and silky, clearly darker than the case; edges softly rounded | [T16](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/13569216.jpg), [T01](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/13569201.jpg), [PTOO](https://www.native-instruments.com/cdn/shop/files/MASCHINE-MIKRO-MK3_overview_POI-07_tools.png?v=1772642300) |
| Small key (`key_square`) | 5 | 10.36 photo ±0.1 x 8.46 photo ±0.1 | 1.84 photo ±0.06 | #212124; smooth and silky, clearly darker than the case; edges softly rounded | [T01](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/13569201.jpg), [PBRO](https://www.native-instruments.com/cdn/shop/files/MASCHINE-MIKRO-MK3_overview_POI-05_browser.png?v=1772642302), [B03](https://cdn-image.bonedo.de/wp-media-folder-bonedo//var/www/html/web/app/uploads/2018/10/Native_Instruments_Maschine_Mikro_MK3_Bild_03_Display-1024x614.jpg) |
| Function key, tall (`key_tall`) | 16 | 24.25 photo ±0.1 x 14.58 photo ±0.1 | 1.84 photo ±0.06 | #212124; smooth and silky, clearly darker than the case; edges softly rounded | [T16](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/13569216.jpg), [T91](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/13569191.jpg), [PCTL](https://www.native-instruments.com/cdn/shop/files/MASCHINE-MIKRO-MK3_overview_POI-03_control.png?v=1772642298) |
| Pad (`pad`) | 16 | 32.08 photo ±0.12 x 32.11 photo ±0.15 | 2.5 photo ±0.2 | #dfe5e6; matt with a very soft sheen | [T21](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/13569221.jpg), [T96](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/13569196.jpg), [T01](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/13569201.jpg) |
| Encoder cap (`encoder`) | 1 | 19.8 photo ±0.15 dia | 11.92 photo ±0.12 | #19191a; satin; ridges and chamfer catch thin bright lines, the dish is smooth | [T16](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/13569216.jpg), [G06](https://www.native-instruments.com/cdn/shop/files/MASCHINE-MIKRO-MK3_overview_04_gallery-06.png?v=1772642320), [WREAR](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/203258/IMG_1752985115812.jpg) |
| Pocket, bushing and shaft under the encoder cap (`encoder_base`) | 1 | 24.4 est ±1 dia | 12 photo ±1.5 | #151516; matt | [NOCAP](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/101032/IMG_20260718_161906.jpg), [G06](https://www.native-instruments.com/cdn/shop/files/MASCHINE-MIKRO-MK3_overview_04_gallery-06.png?v=1772642320), [IN99](https://media.invisioncic.com/q317750/monthly_2024_03/DSC03099.JPG.6c38069ac127849fb02d1fd730b197c8.JPG) |
| Screen pane (`screen_pane`) | 1 | 27.84 drw ±0.1 x 8.48 drw ±0.1 | 0.8 est ±0.3 | #070709; high gloss | [T96](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/13569196.jpg), [B03](https://cdn-image.bonedo.de/wp-media-folder-bonedo//var/www/html/web/app/uploads/2018/10/Native_Instruments_Maschine_Mikro_MK3_Bild_03_Display-1024x614.jpg), [G06](https://www.native-instruments.com/cdn/shop/files/MASCHINE-MIKRO-MK3_overview_04_gallery-06.png?v=1772642320) |
| Screen (`lcd`) | 1 | 23.02 photo ±0.15 x 6.2 photo ±0.15 | 0.3 est ±0.1 | #0c1020; dark blue-black field with white pixels | [B03](https://cdn-image.bonedo.de/wp-media-folder-bonedo//var/www/html/web/app/uploads/2018/10/Native_Instruments_Maschine_Mikro_MK3_Bild_03_Display-1024x614.jpg), [T01](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/13569201.jpg), [PSCR](https://www.native-instruments.com/cdn/shop/files/MASCHINE-MIKRO-MK3_overview_POI-06_screen.png?v=1772642299) |
| Groove of the touch strip (`strip_groove`) | 1 | 108.15 drw ±0.1 x 13.4 photo ±0.2 | 2 est ±0.4 | #2e2d30; the same grain as the case | [B05](https://cdn-image.bonedo.de/wp-media-folder-bonedo//var/www/html/web/app/uploads/2018/10/Native_Instruments_Maschine_Mikro_MK3_Bild_05_Smart-Strip-1024x614.jpg), [PSTR](https://www.native-instruments.com/cdn/shop/files/MASCHINE-MIKRO-MK3_overview_POI-04_smart-strip.png?v=1772642299), [T16](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/13569216.jpg) |
| Touch strip: the floor of the groove (`touch_strip`) | 1 | 100.35 drw ±0.15 x 12.05 photo ±0.25 | 0.02 est ±0.02 | #2e2d30; the same grain as the case | [B05](https://cdn-image.bonedo.de/wp-media-folder-bonedo//var/www/html/web/app/uploads/2018/10/Native_Instruments_Maschine_Mikro_MK3_Bild_05_Smart-Strip-1024x614.jpg), [T16](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/13569216.jpg), [M20](https://docs.native-instruments.com/pdf-guides/maschine/Maschine_Mikro_MK3_Manual_English.pdf#page=20) |
| Light of the touch strip (`strip_light`) | 25 | 0.95 photo ±0.12 dia | 0.5 est ±0.3 | #8b8b90; smooth | [T16](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/13569216.jpg), [T96](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/13569196.jpg), [PSTR](https://www.native-instruments.com/cdn/shop/files/MASCHINE-MIKRO-MK3_overview_POI-04_smart-strip.png?v=1772642299) |
| USB type B socket (`usb_b`) | 1 | 10.85 photo ±0.2 x 9.8 photo ±0.2 | 0 est ±0.3 | #b9bbbd; bright metal | [T36](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/13569236.jpg), [VREAR](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201041/9b8dbe0420378f136ebc188b4257f073.jpg), [B06](https://cdn-image.bonedo.de/wp-media-folder-bonedo//var/www/html/web/app/uploads/2018/10/Native_Instruments_Maschine_Mikro_MK3_Bild_06_Back-1024x611.jpg) |
| Lock slot (`lock_slot`) | 1 | 7.55 photo ±0.15 x 3.5 photo ±0.15 | 0 est ±0.1 | #0b0b0c; dark hole | [T36](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/13569236.jpg), [VREAR](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201041/9b8dbe0420378f136ebc188b4257f073.jpg), [REARD](https://docs.native-instruments.com/online-guides/maschine-mikro-mk3-manual/en/image/uuid-515ff8a8-2be1-af01-ae0b-cfae0950dc0d.png) |

## How each piece is built

- **Case: the four walls**: Pull the side outline over the width, lean the end walls out by 0.65 (left) and 0.3 mm (right) toward the bottom, round every outer edge by about 0.35 mm. Hollow it with walls of 1.85 mm; join it with top_cover to one mesh so that no line shows round the top. Cut the USB opening 12.75 x 11.3 (corner radius 0.6) and the lock slot 7.55 x 3.5 (corner radius 0.8) into the rear wall.
- **Case: top face**: Plate that follows the slope, flush with the upper edge of top_case; join both. Cut the openings from assembly.json, round their edges by 0.15 mm. Material: #2e2d30, roughness 0.55, fine noise bump (grain about 0.15 mm).
- **Bottom plate with 14 screw wells**: Plate 317.0 x 172.9 with a 0.25 mm gap to the walls and a lower step 0.5 mm wide round its edge. Fourteen round wells; the rear and middle ones deep, the front ones shallow.
- **Case screw**: Pan head with a cross recess at the floor of each well.
- **Foot**: Two flat blocks on each other, sharp edges, roughness 0.95, fine pore bump.
- **Rating label**: Sheet 98.0 x 46.65; print from bottom_panel.prints; no serial numbers: plain bars.
- **Round seal DO NOT OPEN**: Disc 17.9 over the screw well; white hairline and two words.
- **Pad mode key, wide and low**: Box 32.41 x 8.3, corner radius 0.6, upper edge radius 0.4, 1.84 high, about 0.1 mm dark gap to its opening. Lettering flush in the top: emissive window, colour by light state (extra.light_states).
- **Function key, low**: Box 24.36 x 8.34, corner radius 0.6, upper edge radius 0.4, 1.84 high, about 0.1 mm dark gap to its opening. Lettering flush in the top: emissive window, colour by light state (extra.light_states).
- **Small key**: Box 10.36 x 8.46, corner radius 0.6, upper edge radius 0.4, 1.84 high, about 0.1 mm dark gap to its opening. Lettering flush in the top: emissive window, colour by light state (extra.light_states).
- **Function key, tall**: Box 24.25 x 14.58, corner radius 0.6, upper edge radius 0.4, 1.84 high, about 0.1 mm dark gap to its opening. Lettering flush in the top: emissive window, colour by light state (extra.light_states).
- **Pad**: Box 32.08 x 32.11, corner radius 0.95, upper edge radius 0.9, 2.5 high. Material: subsurface or translucent white, roughness 0.6; lit: a light 6 mm under the middle of each pad so that the middle is nearly white and the rim keeps the colour. Black print 0.02 mm over the top.
- **Encoder cap**: Turn the outline; cut 34 round flutes into the grip between 6.0 and the chamfer; keep the ridges sharp. Set it in the 21.98 mm hole: a dark gap of 1.05 mm all round the flange.
- **Pocket, bushing and shaft under the encoder cap**: Pocket 21.98 wide and 3.5 deep in near black; bushing and shaft in brushed metal.
- **Screen pane**: Clear sheet with roughness 0.02 over a black layer; window only in the black layer.
- **Screen**: Emissive picture behind the pane: white pixel letters on near black, two lines (extra.screens).
- **Groove of the touch strip**: Sink the groove into top_cover: floor 100.35 x 12.05 at 0.85 mm, end slopes 3.9 mm, long sides 0.7 mm; soften the upper edges by 0.2 mm; no seam.
- **Touch strip: the floor of the groove**: Nothing to add: the floor of strip_groove; kept as a piece so that the studio knows the control.
- **Light of the touch strip**: Disc 0.95 in a hole of 1.05, 0.1 mm deep; emissive when lit, grey when off.
- **USB type B socket**: Shell 1.8 mm behind the outside of the wall; red inside with a tongue 5.6 x 3.0.
- **Lock slot**: Slot 7.55 x 3.5 with round corners; black behind it.

## What each control does

- Pads 1 to 16: play sounds; with SHIFT the printed second function. Lit in the colour of the sound, dim when it is not chosen.
- PAD MODE, KEYBOARD, CHORDS, STEP: what the pads play; the active one is fully lit.
- FIXED VEL: all hits equally loud; with SHIFT 16 velocities of one sound.
- SCENE to MUTE: hold or press to give the pads another job; the active key is fully lit.
- Encoder: turn to scroll or change a value, push to load or confirm; the screen shows name and value.
- VOLUME, SWING, TEMPO: the encoder changes that value; one of them is lit while active.
- PITCH, MOD, PERFORM, NOTES: job of the touch strip; the lights above it show value or note.
- NOTE REPEAT: hold for repeats; with SHIFT arpeggiator. LOCK: stores a snapshot, second press brings it back.
- Transport: PLAY lights green, REC red, STOP white; SHIFT adds the second word of every key.
- Star: favourites; list and magnifier: browser; maker sign: projects.

## Leave blank

- Maker and partner logos (`brand_mark` zones).
