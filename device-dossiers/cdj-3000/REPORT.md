# Club media player (cdj-3000) dossier: what we got and what we could not (2026-12-18)

Verdict: reaches the Reloop Ready bar. All 61 top controls are on the maker's vector drawing (instruction manual DRI1586-A, p.1). The drawing is scaled to the published 329 mm width, and its depth lands within 0.3 mm of the published 453 mm. The 3D model is built only from dossier.json. Under three solved cameras it lines up part for part with the maker's top render, the maker's front 3/4 render and a phone photo of a used unit. The screen hood matches in height, tilt and plan; this is what decides the likeness.

## Got
- **Manuals:**
  - instruction manual DRI1586-A, with technical data, the vector top drawings p.1 and p.14 and the vector rear drawing p.17;
  - the Full Compass copy of the same revision;
  - the quickstart, also with a vector top drawing;
  - precautions sheet, two addenda, the streaming user guide, the MIDI message list and the update guide;
  - 19 firmware change histories and 3 software connection guides (Wayback);
  - the CDJ-3000X manual (sibling, kept apart).
- **Pages (59 texts):**
  - maker product pages (black and white);
  - launch news and firmware news;
  - 25 AlphaTheta help articles;
  - 11 reviews (Attack, bonedo ×2, Crossfader, Digital DJ Tips ×2, DJTechTools, Mixdown, MusicTech, Recordcase, Smartworld);
  - 3 retailers (DJ City AU, Long & McQuade, Perfect Circuit);
  - Serato and VirtualDJ pages;
  - two Pioneer community answers (foot spacing);
  - two CDJ-3000X sibling pages.
- **211 saved files** besides the texts:
  - 58 maker and press images, including the 2478x3300 orthographic top render and 3300 px front, rear, angle and front-angle renders;
  - 53 retailer photos, among them 35 Guitar Center used-unit photos at 2000 px, covering top, rear and underside;
  - 44 other photos, 14 diagrams, 10 teardown video thumbnails and 32 manual files.
- **Removed on 2026-12-18** because they were fetched past a block (listed in raw/NOT-FOUND.md): 41 files and 1 link from Newegg (7), zZounds (7, the white CDJ-3000-W renders and page), MusicRadar (6, review and photos, and its link), Amazon (6), AVL Gear (5, the parts list and 4 part photos), DJ Mag (4), Vintage King (2) and one each from Serato Support, The DJ Hookup shop, Musician's Friend and the Pioneer DJ Store. None of them carried a camera, comparison, overlay or measurement. The board names and part numbers (including the foot part number) had no other source and were dropped (`internals.known` is empty; `body.feet.part_no` is `est`, unknown).
- **Specs:** 329 x 453 x 118 mm, 5.5 kg, 9-inch touch screen, release 2020-09-10, price, media and file formats, audio, network, USB and power. The software list is standalone USB/SD, rekordbox, Serato DJ Pro and TRAKTOR PRO. Conflicting published figures are recorded side by side.
- **Top panel:** 61 controls. Each has its type, position, size, legend, lit colour and manual callout number (1 to 50):
  - 56 measured on the drawing (`drw`, about 0.3 mm);
  - 5 from the render (`photo`): the 4 wing keys and the SD indicator.

  There are also 78 prints (frames, lines, legends, jog arcs and texts, 4 `brand_mark` zones) and the tempo well.
- **Rear:** 8 controls from the rear render and the p.17 drawing: power, AUDIO OUT R/L, DIGITAL OUT, AC IN (locking IEC), LINK, USB-B and the lock slot. 15 prints cover the plate, frames, label boxes, vent and USB sub-plate. The front and both ends carry no controls, only logo zones.
- **Body:** a slab (z 40..87.5) with end blocks and a set-in rear plate, and a front chamfer deeper in the middle. A lower box sits between compound metal feet (centres 256.2 x 352.4 mm).
- **Screen hood:**
  - plan x 49.4..279.5, y -29.2..124.7;
  - glass tilted 11.7°, from z 117.5 at the rear to 88.9 at the front;
  - rear face leaning 14.4°;
  - a raised browse wing with a ring bulge.
- **Internals:** none. No service manual or parts list; only teardown and repair video thumbnails (videos not downloaded).
- **Templates:** 40 in components.json:
  - display 1, buttons 19, LED/indicators 5, encoder 1, sockets 9;
  - direction lever 1, knobs 2, tempo fader 1, jog 1.

## Not obtainable
- No side elevation anywhere (renders, press kit, manual). The hood lean and the front chamfer come from the front and rear renders and from photos.
- No service manual, schematic or exploded view. The press portal refused the connection. ManualsLib was not tried.
- No parts list or board names: the only one (AVL Gear) was fetched past a block and removed.
- No published jog-display or bezel dimensions. The jog is 206 mm in bonedo only.
- No maker underside view; used-unit photos only.
- 3D models (Sketchfab, GrabCAD) recorded as links, never downloaded.
- Estimates (`est`):
  - lower box depth;
  - rear plate recess (3 mm);
  - foot y positions;
  - key heights (2 to 3 mm);
  - knob rib counts.

## Checks
- **Scale:** k = 1.44046 mm/pt from the 329 mm width.
  - Depth: top face 424.1 plus hood overhang 29.2 = 453.3 mm vs 453 published (+0.07 %).
  - Jog: 208.1 mm vs 206 mm (bonedo, +1.0 %).
  - Tempo scale: 51 ticks over exactly 100.0 mm (the 100 mm slider).
  - Active screen: 199.5 x 111.1 mm vs 199.2 x 112.1 mm for a 9-inch 16:9 panel.
  - Feet: 256.2 mm apart vs 257.2 mm (community answer).
  - Hood top: 117.4 mm (rear render) vs 118 published.
- **Verification:**
  - `verification/overlay_manual-p1.jpg` and `overlay_maker-top-render.jpg` (private): the layout sits on the controls;
  - `layout-plain.jpg` (public, no maker image).
- **Solved cameras** (`work/cams/`, OpenCV solvePnP via ../tools/solve_camera.py):

  | Camera | Points | Error |
  |---|---|---|
  | Maker top render | 11: 8 panel points, 2 hood keys, hood corner | 0.80 px at 750 px wide (about 0.4 mm), near-orthographic |
  | Maker front 3/4 render | 13: lit rings, caps, jog band, LEDs, 2 rear corners, 2 hood keys, hood corner | 2.11 px at 1000 px |
  | Used unit, phone photo (gc-used_120648768-00) | 15: caps, jog centre, well corner, rear corner, 2 hood keys, 2 hood corners, front corner | 1.79 px at 1000 px |

- **Hood height test** (tools/cam_resid.py): moving the hood points up or down makes both perspective solves worse. Front 3/4: 3.4 px at -5 mm, 3.4 px at +5 mm. Photo: 2.3 px at -5 mm, 2.0 px at +5 mm. The hood height and tilt are confirmed.

## 3D model (model/)
- **Build:**
  - `node /home/user/engine-dev/engine/build.mjs dossier.json model/index.html --title "In the style of a club media player" --extend model/extra.js`
  - The engine draws the panel, prints, keys, display and sockets.
  - `model/extra.js` (driven by dossier.json) adds what the engine lacks (see the list below).
  - No downloaded model and no logos.
- **Renders:** `model/renders/`:
  - top, front, rear, left, right and hero (dpr 2);
  - close-ups of the jog, the hot cues, the tempo column and the transport;
  - a rear 3/4 view;
  - our own renders from the solved cameras (cmp-*).
- **No console errors.**
- **Comparisons:** `model/comparisons/` (private) holds side-by-side and 50/50 overlays for:
  - the solved cameras: top, angle and real;
  - ortho front and rear matches.
- **Fixed after the comparisons:**
  - materials: three.js ignores per-material envMapIntensity under a scene environment, so extra.js now attaches the environment per material;
  - the platter, top plate and hood lip are now dark like the render;
  - colours and shapes:
    - small keys are black chrome;
    - CUE/PLAY caps have conic brushing;
    - the tempo scale lines sit inside the well;
    - DIGITAL OUT is orange, and AC IN is a blue locking inlet with pins;
    - the VINYL/CDJ words are larger;
  - seam and shading lines on the walls.

## Still different
- **Platter and jog ring:**
  - The platter is flat black. The maker renders show strong gloss reflections and real units show fine grooves.
  - The scallops are dimple decals on a cone, not concave hollows, and read slightly grey at grazing angles.
- **Surfaces:**
  - The top plate's hairline brushing is only a faint bump. The top is a little lighter than the maker render: grey level about 35 vs 21 to 28.
  - The front chamfer reads light at grazing angles.
  - Faint horizontal shading lines remain on the end walls in some views.
- **Shape details:**
  - The slab underside is flat at 40 mm. The front render shows it rising about 3.4 mm between the feet.
  - The AC IN flange is rectangular (real: lens-shaped with two screws).
  - LINK is a plain jack.
- **Content and estimates:**
  - Screen and jog-display content is our own generic drawing.
  - Logos are left out on purpose: top, model plate, hood software logo, hood rear and end faces.
  - Lit colours follow the maker render; hot cue colours are user-set on the unit.
  - The USB trident and a few step pictograms are simplified or left out.
  - Key heights and knob ribs are estimated.
- **Comparison images only:** the viewer's floor shadow shows behind the unit in the solved-top comparison.

## For the engine
`extra.js` was needed. The engine should gain:
- **Body:**
  - a slab with end blocks and a set-in rear connector plate;
  - a front chamfer that varies along x;
  - compound lathe feet (rubber base, metal drum, neck);
  - clipping of the top print at the chamfer.
- **Screen hood:**
  - a raised tilted hood with a leaning rear face and per-control tilt for keys on the glass;
  - a tilted wing with a ring bulge round the encoder.
- **Keys and indicators:**
  - chrome or black-chrome dome keys in collars;
  - lit domes;
  - metal transport caps in wide lit rings;
  - hot cue letter and bar decals;
  - a lit frame round a port, and lit indicator words;
  - a lever in a slot.
- **Jog:** silver bevel ring, scalloped cone with bumps, metal band, and a centre display window (round part plus band).
- **Rear and sockets:**
  - a rear-plate print;
  - orange RCA and blue locking IEC sockets;
  - tempo scale lines inside a well.
- **Materials:** an `envMapIntensity` that works under a scene environment.
