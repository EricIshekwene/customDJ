# AlphaTheta XDJ-AZ dossier: what we got and what we could not (2026-12-18)

Verdict: this device reaches the Reloop Ready bar. All 203 top controls are measured on the maker's 1:1 vector dimension drawing, which has top, front, rear, left and right views. The drawing's own 895 / 443 / 504.1 / 133.4 / 815 / 40 mm dimension lines check its scale to within 0.02 %. The 3D model is built only from dossier.json. It lines up part for part with the maker's orthographic top render and 3/4 render, and with a real review photo. What makes it read as this unit is the fixed screen housing: it leans back 14.0° and stands 60.07 mm out behind the body. It is drawn from the drawing's side view.

## Got
- **Measuring source:** `raw/manuals/XDJ-AZ_dimensions_drawing_addendum.pdf` p.1 has 18,778 vector paths and is drawn at 1:1, so 1 pt = 25.4/72 mm. Our shape extraction is `tools/features.py` → `work/features.json` (8,578 shapes, private). Also used:
  - the manual's vector top and front pages (p.32 and p.33);
  - the service manual's vector control-panel page (p.17);
  - the maker's orthographic top render (3300 x 1990, 3.352 px/mm), for colours and the COLOR-knob rings.
- **Sources:** 496 entries in raw/sources.json:
  - 310 photos: 64 maker images, 161 retailer images, 85 other, including 48 bonedo real-unit photos at 2560 px;
  - 65 page texts;
  - 53 diagrams;
  - 22 manuals;
  - 8 internals files: the official right-to-repair service manual DRT2024 and images taken from it;
  - 38 links.
- **Published specs (maker spec page):**
  - 895 x 504.1 x 133.4 mm, 13.5 kg;
  - 10.1-inch capacitive touchscreen; 206 mm jogs; 4 decks and 4 channels;
  - 14 Beat FX and 6 Sound Color FX;
  - 44.1 kHz, 32-bit master DAC, and S/N, THD, input and output levels per connector;
  - full I/O;
  - Wi-Fi, Bluetooth 5.3 and SonicLink;
  - AC 110–240 V, 60 W (0.3 W off);
  - operating temperature and humidity.
  - Also recorded: price (3p), release October 2024, and the FCC ID.
- **Top panel:** 203 controls, each with position, size, height, legend, lit colour, function and manual reference.

  | Panel | Controls |
  |---|---|
  | left deck | 46 |
  | right deck (left deck + 590.0 mm, checked on the drawing) | 46 |
  | mixer and Beat FX | 65 |
  | MIC strip | 15 |
  | browse keys and encoder on the sloped housing | 15 |
  | master, booth and USB strip | 14 |
  | screen | 1 |
  | QUANTIZE | 1 |

  - By type: 118 buttons, 40 knobs, 16 pads, 14 meters/indicators, 4 channel faders, 2 tempo faders, 2 jogs, 2 USB-A ports, and one each of crossfader, touch strip (X-PAD), selector, encoder and display.
  - Controls on the housing carry `base_z` and `tilt_deg` (14.0°).
  - Tags: every position is `drw`. Sizes are `drw` except 4 COLOR knobs (`photo`). Heights: 44 are `drw` (knob and jog tops on the side views); 159 are `est` (buttons hide behind knobs on the side views).
- **Prints:** 486 of our own legends, lines, frames, wells, boxed second-function tags, scale-end labels and Beat FX names. 4 `brand_mark` zones are left blank: the maker logo, the two partner logos, the model name and the housing symbol.
- **Other faces:**
  - Rear: 18 items. 17 sockets sit on a connector plate set 4.7 mm in: IEC inlet, 2 combo MIC inputs, 4 RCA LINE/PHONO, signal ground, 2 BOOTH TRS, 2 RCA MASTER 2, 2 XLR MASTER 1, LINK, USB-C and a Kensington slot. The power key stands 4.0 mm out of the slab.
  - Front: SonicLink LED, PAIRING key, and 1/4 in and 3.5 mm PHONES jacks.
  - Ends: plain.
- **Body (drw):**
  - one 43 mm slab (z 44.4–87.4) with a rounded top edge;
  - a lower box under it (x 79.9–815.1, z 2.7–44.4);
  - the housing profile: 12 points, top at 133.38, 292 mm wide;
  - 4 compound feet at 40 / 855 × 38.5 / 404.5. Each is a metal cylinder 67 mm across on a rubber base, under a dark neck;
  - module plates and seams.
- **Variants:** `identity.variants` records the gold XDJ-AZ-N (US limited edition of 1,500, same body).
- **Templates:** components.json has 83 parts: 49 buttons, 13 sockets, 6 knobs, 5 meters, and one each of the rest.

## Not obtainable
- **FCC exhibits** (external and internal photos, ID 2AM73-0001): blocked by 403 on every mirror. There is no PCB, board or chassis view anywhere. The service manual has only knob and packing exploded views.
- **Maker side and underside renders:** none exist. The side shape comes from the drawing's end views (to scale). The underside comes from one real photo (bonedo 08).
- **Button, pad and fader-cap heights:** not shown on any view.
- **Fader travel and pad size:** not published. Taken from the drawing.
- **Screen resolution:** not published. The GUI screenshots are 1280 x 800.
- **3D model:** none of this unit exists publicly. Sketchfab RX3 / CDJ models are recorded as references only and were not imported.
- **Published numbers that disagree** (all recorded side by side in dossier.json):
  - Depth: 504.1 is the housing rear to the frontmost point, 503.1 the housing rear to the top-face front, and 443 the top face alone. These are three levels, not a conflict.
  - Height: gearnews gives 13.3 cm and bonedo's prose 13.5 cm, against 133.4 mm.
  - Weight: Digital DJ Tips and Crossfader give 29.7 lb, against the maker's 13.5 kg / 29.8 lb. Melodica gives about 13 kg and Internet Tattoo about 15 kg. bonedo and Musikhaus Korn give 18 kg, which is the packed weight.
  - Jog: the drawing gives 205.8 mm against 206 mm published (-0.1 %).
  - Price: $3,449 (zZounds, Guitar Center) against $3,199 (DJ TechTools).

## Checks
- **Drawing scale:**
  - 895 → 895.00; 815 → 814.75; 40 → 40.00; 443 → 443.00; 504.1 → 504.07; 133.4 → 133.38; 87.4 → 87.40.
  - Jog: 205.8 against 206 published.
  - Screen active area: 217.38 x 136.16 mm along the slope, against 217.5 x 135.9 mm for a 10.1-inch 16:10 panel (-0.06 % / +0.2 %).
  - Maker top render: 3000 px = 895 mm. The top face is 442.7 mm deep and the housing overhang 60.0 mm.
- **Layout drawn back over the controls** (verification/, private):
  - over the drawing: `overlay-drawing-top.jpg`;
  - over the maker top render: `overlay-render-top.jpg`;
  - over a real near-top photo, using corners: `overlay-real-photo-bonedo05.jpg`.
  - All three line up. In the real photo, raised parts shift by perspective as expected.
- **Cameras** (work/cameras/*.json and *.solved.txt):

  | Camera | Points | Reprojection error |
  |---|---|---|
  | Maker top render (orthographic, 1600 px) | 7 control centres | ortho map 0.50 px mean, 0.98 max (0.31 mm); solved: 9 points, 0.39 px |
  | Maker 3/4 render (1600 px) | 13 caps + 3 corners | 2.40 px |
  | Real photo, bonedo 01 (1600 px, wide lens) | 11 caps + 2 corners | 4.72 px |

## 3D model (model/)
- **How it is built:**
  - The shared engine builds `index.html` from dossier.json. The page title is "In the style of a 4-channel all-in-one DJ system". The page contains no brand names.
  - `model/extra.js` (dossier-driven) adds what the engine cannot draw:
    - the rounded-edge slab and the lower box;
    - the recessed rear plate with its legends and section boxes;
    - the compound feet;
    - the leaning screen housing with glossy cover glass and LOAD / INST.DOUBLES legends on the slope;
    - per-control tilt for the 15 controls on the housing, and the encoder's dished ring;
    - LED dots;
    - lit rings round dark centres (IN/CUE, OUT, MIC ON, TAP, Beat FX ON/OFF);
    - metal CUE/PLAY caps;
    - the jog's sloped ring with 24 scallops and dot rows, a chrome edge ring, and a legend ring round the jog display;
    - edge-lit pads;
    - the gear symbol;
    - front PHONES legends.
  - No console errors. No downloaded model was used, and no logos are drawn.
- **Renders** (model/renders/): top, front, rear, left, right, hero (dpr 2), and close-ups of the jog, pads, mixer, screen and rear I/O.
- **Comparisons** (model/comparisons/, private): side-by-side and 50/50 overlays against the top render, the 3/4 render and the real photo. Panel colours were tuned against the top render (plates 28 vs 29–33 on an 8-bit scale).
- **Still different:**
  - The screen and jog displays show our own generic picture.
  - The jog top and the metal CUE/PLAY caps read lighter than in the maker's 3/4 render.
  - The housing top is one material; the maker's has a grey frame round the black glass.
  - Small scale numbers and the jog-ring legends are simplified.
  - Button and pad heights are estimates.
  - The lower box's slight front lean is not modelled.
  - Fader caps are at mid travel; the photos show other positions.

## For the engine (extra.js was needed)
The engine should gain:
- a rounded-edge slab with a notched rear bay, and compound feet;
- a housing profile (`profile_yz` per x-range) that can overhang the body;
- per-control `tilt_deg` / `base_z` on a sloped surface, with prints on that surface;
- `ring_light` on round keys of any size, and `led_dot`;
- metal transport caps;
- a jog `profile` with a sloped scallop ring, and a jog top legend ring;
- edge-lit pads;
- `printed_text` drawn on faces even with `skip_face_prints`;
- `sublabel_tag` treated as a boolean. Today it prints "true".
- Horizontal `led_meter`: `leds.y0` and `columns` are read in the wrong axes. We worked round this with two one-row meters.
