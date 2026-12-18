# DDJ-REV5 dossier: what we got and what we could not (2026-12-18)

Verdict: all 152 visible controls (121 top, 14 front, 17 rear) were placed from the maker's own to-scale vector drawings in manual DRI1872B (p.7 top, p.37 front and rear elevations). The drawings scale to every published size they show. The 3D model is built only from the dossier. It lines up part for part with the maker top CGI, the maker 3/4 CGI and a real photo, with cameras solved to 0.21 to 1.24 px.

## Got
- **Manuals:** Operating Instructions rev A and rev B (DRI1872B used: drawings p.7, p.18, p.36-37, technical data p.133). Also the service manual DRT2007 (disassembly p.10-11, exploded views p.15-16, knob part numbers), the Chinese manual, quick start and addendum, the rekordbox and Serato hardware diagrams, the MIDI list and the firmware notes. That is 15 manual files and 31 diagrams.
- **Pages:** 50 saved page texts:
  - maker spec page and launch news;
  - Serato, VirtualDJ, rekordbox and djay pages;
  - reviews: bonedo, Digital DJ Tips, DJ TechTools, Crossfader, Home DJ Studio and others;
  - retailers.
- **Photos:** 33 maker renders, including the 3300 x 1836 straight-on top CGI and the Wayback pc-cgi set (angle, front, rear, top). Also 33 retailer photos and 76 other photos, including 27 bonedo real-unit photos.
- **Published specs:**
  - size and weight: 736 x 377.2 x 73.4 mm, 6.2 kg (manual p.133, service manual p.3, maker page);
  - audio: 48 kHz / 24 bit, 20 Hz to 20 kHz, S/N per input;
  - power: DC 5 V 3.0 A over USB-C;
  - 3 USB-C ports, 16 RGB pads, MAGVEL crossfader, on-jog display, STEMS keys;
  - software: Serato DJ Pro and rekordbox, both unlocked.

  Everything is in `specs`, with conflicting figures side by side.
- **Top panel: 121 controls.**
  - Positions and sizes are `drw` for all 121, read off the p.7 vector paths at 1.966905 mm/pt to about 0.3 mm.
  - Cap heights: 48 `drw` (from the p.37 elevations) and 73 `est` (the keys, at about 1.5 mm).
  - There are 156 prints and panels: 70 texts, 47 boxes, recesses, fader scales, the meter, the JOG SKIP arcs and the BPM indicator. The 6 `brand_mark` zones are left blank, including the partner badge on the right deck.
- **Front: 14 controls** (8 knobs, 3 switches, 2 phones sockets, 1 MIC LED) with 51 prints, from the p.37 front elevation.
- **Rear: 17 controls** (14 sockets, 2 MIC ATT knobs, 1 power button) with 44 prints (texts, wiring lines, the power and lock icons, frames and 2 brand_mark zones), from the p.37 rear elevation.
- **Body:**
  - 736.0 x 362.0 mm, with the top face 720.0 x 352.0 mm (corner chamfer 10.5 mm) and the plan corners cut 19 x 17 mm;
  - deck plates at z 53.0, and the mixer upper plate with its tongue round SHIFT 1.5 mm higher;
  - the end-wall profile (bottom and top chamfers) from the front elevation;
  - feet: 2.0 mm tall, x from the elevations, plus a centre pad;
  - a 3 mm hand-grip recess in each end wall, y 115 to 247 (from the top drawing).
- **Jog:**
  - turning part Ø204.98, sloped rim with 24 dimples and 24 dots;
  - grooved top Ø167.9, 19.1 mm above the plate;
  - fixed silver ring Ø216/208;
  - On Jog Display Ø73.6 with a tick ring and a playhead marker.
- **Variant:** none known; only black is listed (`identity.variants`).
- **Internals:** at the function level, plus the service-manual knob part numbers (DAA/DNK/DAC) on each control, the packing list and the power adapter. No photos.
- **Templates:** 53 pickable parts in components.json:
  - 26 buttons and 6 knobs;
  - 1 encoder, 1 jog and 1 pad;
  - pitch, channel and crossfader types;
  - LED meter, BPM indicator and paddle lever;
  - 3 switches and 9 sockets.

## Not obtainable
- **Missing views:** no straight-on side (end) view and no underside view, from any source.
  - Feet y positions and widths are estimates.
  - The grip-recess height is estimated from the maker 3/4 render.
  - The front and rear wall profile below the top chamfer is estimated from the maker front render.
- **Key cap heights:** most keys are hidden behind knobs and jogs in both elevations, so about 1.5 mm is an estimate. The rear MIC ATT protrusion is also estimated.
- **Fader travel is not published:** channel 39 mm, crossfader 43.95 mm and tempo 100.5 mm are the printed scales.
- **No teardown photos, schematic or FCC grant** (the unit has no radio). The service manual has only the exterior exploded view.
- **No usable 3D model:** the Sketchfab "Ddj Rev5 Mixer" is not downloadable, and the BlenderKit listing was recorded only. Neither was used.
- **Published figures that disagree (recorded, not forced):**
  - Jog size: "Jog Wheel (Maximum Dimensions): 206 mm" (Long & McQuade) vs 204.98 mm turning jog on the drawing (with a fixed 216 mm ring). The manual gives no jog diameter.
  - The manual's MIC EQ LOW "100 kHz" is a typo for 100 Hz.
  - Lower mixer plate colour: near black in the maker CGI vs mid-grey metal in real photos (bonedo_01, _04 and _09). The model follows the real unit.
  - Tempo knob: it looks chrome in the Serato top render, but it is black with a white line in the service manual (DNK6629), the maker top CGI and the bonedo photos. Black is used.
- **Dropped:** B&H "8 inch jog wheels" is not in a saved page text.
- **Blocked sites:** B&H, Adorama, Sweetwater, eBay, Mixmag, DJ Mag, Serato support and others (see raw/NOT-FOUND.md).
- **Removed on 2026-12-18 (Step 0)** because they were fetched past a block: 9 files.
  - zzounds.com (7): the page text and 6 photos.
  - reverb.com (2): the listing text and its og photo.

  sources.json went from 278 to 269 entries. Nothing from these files is used.

## Checks
- **Drawing p.7, scaled to the published 736.0 mm width (1.966905 mm/pt):**
  - body 362.0 mm deep;
  - top face 720.0 x 352.0 mm;
  - overall depth 377.3 mm from the front knobs to the rear terminals (published 377.2);
  - control centres land on 0.01 mm CAD values (83.00, 26.75, 129.31, 229.25), so the drawing is CAD output.
- **Elevations p.37:**
  - front and rear, each scaled on its own to 736.0 mm, both give 73.40 mm height (published 73.4, the EQ knob ridge);
  - front knobs stand 10.73 mm proud and rear terminals 4.6 mm.
- **Symmetry:**
  - right deck = left deck + 477.11 mm on 5 shared controls (RANGE +477.05);
  - mixer channel 2 = 736 - x of channel 1.
- **Maker top CGI (3300 x 1836) is orthographic:**
  - body 2999 x 1535 px = 736 x 376.6 mm at 4.0761 px/mm;
  - the Serato top render checks at 2.1128 px/mm.
- **Layout overlays** (verification/, private):
  - `overlay-top-drawing-p7.jpg`: exact fit;
  - `overlay-top-render-shopify.jpg`: very good fit;
  - `overlay-top-render-serato.jpg`: good fit, with the expected parallax on tall knobs.
- **Solved cameras** (../tools/solve_camera.py):

| Camera | Points | Error |
|---|---|---|
| maker top CGI, 3300 px (scaled to 1600) | 27: 16 pads, 8 STEMS keys, both CUE CH, KEY LOCK | 0.21 px (fov 0.8°, near-orthographic) |
| maker 3/4 CGI (Wayback pc-cgi angle, scaled to 1344) | 21: 16 pads, 2 jog centres, PLAY, rotary top and bezel | 1.24 px |
| real photo, bonedo_01 (scaled to 1600) | 20: 14 pads, 2 jog centres, 2 rotary tops, 2 PLAY | 1.20 px |

The bonedo 50/50 overlay lines up on the body outline, jog rims, pads, faders and front knobs. The rear deck legends sit within about 3 px, about 1.3 mm.

## 3D model (model/)
`model/index.html` is built with the shared engine plus `model/extra.js`. Page title: "In the style of a battle-style 2-channel DJ controller". No logos and no downloaded model.

Renders are in model/renders/: top, front, rear, left, right, hero (dpr 2) and close-ups of the jog, pads and mixer. There are no console errors.

model/comparisons/ holds a side-by-side (`compare-*.jpg`) and a 50/50 overlay (`overlay-*.jpg`) for each camera: top-maker, angle-maker and photo-bonedo.

**Fixed after the comparisons:**
- the lower mixer plate is lighter (real photos);
- the tongue round SHIFT stays upper-plate black, with its prints kept;
- the jog top is darker, which was too light from above.

extra.js was needed for:
- the lofted body, with plan corner chamfers and separate end and front/rear profiles;
- the top print clipped to the chamfered top face;
- the raised mixer upper plate with its tongue outline, plate seams and brushed grain;
- the scalloped jog: sloped rim, 24 dimples, 24 dots, grooved top, On Jog Display, fixed silver ring and "JOG SKIP" ring label;
- the wide chrome PLAY bezel with a small play/pause icon;
- face prints clipped to the flat walls;
- the rear power and lock icons;
- the grip-recess shadow lips.

**Still different:**
- **Screens, pads and keys:** pads, keys and the jog display are shown lit as in the maker CGI. The real unit photographed unpowered shows white pads and dark screens.
- **Jog finish:** the jog top is a matte-gloss grey-black approximation of the vinyl-like texture.
- **Fader caps:** an even silver/white, without the true chrome and insert detail.
- **Estimated parts:** feet y positions, grip-recess height and key heights.
- **Simplified parts:**
  - the paddle levers (engine shape);
  - the BPM indicator, made of prints, not a display;
  - the front slide switches.
- **Brand marks:** maker, model, software, partner and fader logos are left out on purpose.

## Engine gains needed
1. **Body:** `RoundedBoxGeometry` keeps `parameters.width = 1`, so extras cannot find the body by its parameters (REV7's lookup silently fails). Set real `parameters` or tag the mesh (`userData.role = 'body'`).
2. **Body shapes:** lofted bodies with plan corner chamfers and separate end and front/rear profiles. Face prints should clip to the flat part of each wall.
3. **Raised sub-plate:** a top sub-plate with a polygon outline and a height (`base_z` plate) that carries the same print.
4. **Jog part:** a scalloped/dimpled jog with a sloped rim, dot ring, grooved top, static centre display and a fixed outer ring.
5. **Face prints:** support `printed_icon` (power, lock).
6. **Transport buttons:** a small-icon option for the transport icon, and a wide metal bezel.
7. **Display part:** a style without the full lens and without the "128.0" segment text, for an indicator made of prints. Unknown control types such as `indicator` are silently not drawn.
