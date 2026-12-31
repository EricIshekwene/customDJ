# grid "one" (128 keys, edition of 2023): build brief

A flat slab of brushed natural aluminium, 259 x 137 mm and only 12.3 mm above the desk, with 16 x 8 square milky silicone keys that glow warm white from inside; one USB-C slot in the left end, a black plate below, nothing printed.

Body 259.08 x 137.16 mm, top face 12.3 mm above the desk. Read `parts.json` for every piece, `assembly.json` for where each goes, `images.json` for reference pictures.

## Start from

Nothing to take over: seven simple pieces. The keys are like the lit pads of other packets, but they stand 1.9 mm proud of a metal plate with an even 0.35 mm gap.

## New shapes

- One-piece metal case with 128 openings and a 45 degree band at the foot that makes it float.
- Milky key lit from one small LED: brightest in the middle, 16 steps, thin glow in the gap.
- Brushed metal with short streaks along the width.

## Pieces

| piece | count | size (mm) | height | colour and finish | look at |
| --- | --- | --- | --- | --- | --- |
| Case: top face and four walls (`case`) | 1 | 259.08 pub ±0.3 x 137.16 pub ±0.3 | 10.9 photo ±0.25 | #c8cbca; natural silver aluminium; fine brush lines along the width on the top face, satin walls | [PRESS](https://cdm.link/app/uploads/2021/06/grid-atrium-scaled.jpg), [LAUNCH](https://nnnnnnnn.co/log/image/high/210517.jpg), [MAKER](https://monome.org/image/high/both.jpg) |
| Key (`key`) | 128 | 9.54 photo ±0.1 x 9.54 photo ±0.1 | 1.9 photo ±0.2 | #bcbebc; fine matt, soft; no letter or sign on any key | [LAUNCH](https://nnnnnnnn.co/log/image/high/210517.jpg), [END](https://cdn.shopify.com/s/files/1/0997/1246/files/IMG_6581.jpg?v=1728424261), [TOPL](https://cdn.shopify.com/s/files/1/0997/1246/files/IMG_6579.jpg?v=1728424261) |
| Bottom plate (`bottom_plate`) | 1 | 252.3 photo ±0.3 x 130.3 photo ±0.3 | 2.8 est ±1.5 | #1b1b19; black, satin; soft reflections, light dust shows | [BOTTOM](https://cdn.shopify.com/s/files/1/0997/1246/files/IMG_6582.jpg?v=1728424261), [KIT_BACK](https://monome.org/docs/grid/kits/images/gridkit-grid-kit12.jpg), [III](https://monome.org/docs/iii) |
| Rubber foot (`foot`) | 4 | 17.6 photo ±0.2 dia | 1.4 photo ±0.35 | #21211d; black, matt | [BOTTOM](https://cdn.shopify.com/s/files/1/0997/1246/files/IMG_6582.jpg?v=1728424261), [ZERO](https://monome.org/image/20/2306-zero.jpg), [KIT_BACK](https://monome.org/docs/grid/kits/images/gridkit-grid-kit12.jpg) |
| Screw of the bottom plate (`screw`) | 6 | 3.75 photo ±0.1 dia | 1 est ±0.4 | #0a0a09; satin black, thin grey edge | [BOTTOM](https://cdn.shopify.com/s/files/1/0997/1246/files/IMG_6582.jpg?v=1728424261), [III](https://monome.org/docs/iii), [KIT_BACK](https://monome.org/docs/grid/kits/images/gridkit-grid-kit12.jpg) |
| USB-C socket (`usb_c`) | 1 | 8.94 3p ±0.05 x 3.16 3p ±0.05 |  | #b9bbbd; bright metal, black inside | [END](https://cdn.shopify.com/s/files/1/0997/1246/files/IMG_6581.jpg?v=1728424261), [NOW_END](https://rvb-img.reverb.com/i/s--zm4DOmvi--/quality=medium-low,height=400,width=400,fit=cover,gravity=bottom/qtu0gthl5cqmdtyw6j7o.jpg), [std](https://raw.githubusercontent.com/roc-ops/Portrayal/HEAD/spec/schemas/standards.yaml) |
| Circuit board (`circuit_board`) | 1 | 246 est ±3 x 124.1 est ±3 | 1.6 est ±0.2 | #121315; black solder mask, gold contacts | [BOARD](https://nnnnnnnn.co/log/image/high/210127.jpg), [DISQUIET](https://disquiet.com/2021/02/14/gallery-grid-refinement/), [III](https://monome.org/docs/iii) |

## How each piece is built

- **Case: top face and four walls**: Rounded box 259.08 x 137.16 x 10.9 with 5 mm corners; draw the foot of the wall in by 1.96 over the lowest 1.8 mm. Hollow it from below with a pocket 252.86 x 130.94 (corners 2.75), leave a 1.6 mm top. Cut 128 openings 10.24 x 10.24 with 1.05 mm corners, pitch 15.24, first centre 15.24 from the left and rear edge. Break every upper edge, also of the openings, by 0.25 mm. Leave the slot edges sharp. Cut the USB slot 9.2 x 3.4 (corners 1.2) through the left end. Material: metal, base colour #c8cbca, roughness about 0.38, stretched along the width (anisotropic), with a fine streak texture as given in dims.
- **Key**: Rounded square 9.54 with 0.95 mm corners, 1.9 above the top face, round the upper edge 0.4 mm; let it go 2.2 mm down into the opening. Material: milky silicone, base #bcbebc, roughness about 0.55, some subsurface scattering (radius about 1 mm). Light: a small area light or emitting disc of 1.5 mm in the middle, 3 mm below the top; 16 strengths; colour #ffe9bd.
- **Bottom plate**: Flat plate 252.3 x 130.3 with 2.4 mm corners, six holes 4.75. Break the lower edge 0.2 mm. Material: black, roughness about 0.3, no metal.
- **Rubber foot**: Turn the outline.
- **Screw of the bottom plate**: Turn the head, cut the cross 0.7 mm deep. Point it down; the head ends level with the plate.
- **USB-C socket**: Use the standard receptacle, front edge 0.5 mm behind the outer face of the wall.
- **Circuit board**: Only for an exploded view: black board, one contact field under each key, one LED of about 1.6 x 0.8 mm turned 45 degrees in the middle of each field.

## What each control does

- Every key sends its column and row when pressed and when let go; the lights are set by the connected program or by a script in the unit, not by the key (ONE: decoupled).
- Each key light has 16 steps from off to full (EDITIONS).
- Hold key 1,1 (rear left) while plugging in: changes between serial mode and iii mode (III).
- At power-up a light pattern runs over the keys: particles like an explosion in serial mode, plasma like waves in iii mode (III).

## Leave blank

- Maker and partner logos (`brand_mark` zones).
