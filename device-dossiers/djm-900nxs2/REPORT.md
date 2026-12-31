# DJM-900NXS2 dossier: what we got and what we could not (2026-12-18)

Device: Pioneer DJ DJM-900NXS2, 4-channel club mixer, 2016 (batch 02). Model page title: "In the style of a 4-channel club mixer".

Verdict: all 147 visible controls are placed: 106 on the top and 41 on the rear. The positions come from the maker's vector drawings in the operating instructions (DRI1300A p.7 top, p.6 rear), to about 0.3 mm. The 3D model is built only from dossier.json and lines up with the maker's top, 3/4 and rear renders and with a real top photo, using four solved cameras.

## Got
- Manuals: the operating instructions DRI1300A (EN, rev A, the only revision online) with vector drawings of the top (p.7) and the rear (p.6); the quick start DRH1330C (spec table on p.14, the same drawings on p.7–8); the quick start in JA and in EN/FR/DE; the PRO DJ LINK setup guide; the sibling DJM-900NXS manual (kept for comparison only).
- 169 files listed in reference_files and 40 links in reference_links: 28 maker renders (top 2208x2724, 3/4 3224x2304, rear 3224x1042, white version, Serato set), 30 real photos (bonedo test, DDT), 10 retailer photos, 38 saved pages (maker archive and support FAQ, 2016 news, 2019 spec page, Digital DJ Tips, DJ TechTools, RA, Product London, bonedo, retailers), and a service exploded-view and parts-list excerpt.
- Removed on 2026-12-18 because they were fetched past a block (listed in raw/NOT-FOUND.md): 21 files from zZounds (7: its page and six black and white renders), AVL Gear (7: six part pages and one part photo), Musician's Friend (5) and Equipboard (2). None carried a camera, comparison, overlay or measurement. The two variant notes that cited them now cite the Gear4music white page (DJM-900NXS2-W) and the AlphaTheta PRO DJ LINK Bridge page and DJ TechTools (DJM-TOUR1); the white part numbers and the TOUR1 shared-part list had no other source and were dropped, and the Musician's Friend inch figures were dropped from the size conflicts.
- Published specs (dossier.specs): 333 x 107.9 x 414.2 mm, 8.0 kg, 60 W, 96 kHz / 64-bit mixing, 4 channels with 3-band EQ / isolator, Beat FX and Sound Color FX lists, 2 USB-B, USB-A send/return, PRO DJ LINK, inputs and outputs, box contents, software.
- Top panel: 106 controls with type, position, size, legend, lit colour and manual callout. Positions: 104 from the drawing, 2 from the photo (the S/R USB-A port and its indicator are drawn as a box only). The panel also carries 940 printed graphics: 930 from the drawing (legends, scales, meter windows, header bars, dotted patches, COLOR arcs, fader-curve icons) and 10 from the maker render (18 screw heads in one print, the dot texture on 7 header bars, the display glass tint, the 5 V legend).
- Rear panel: 41 controls (inputs, outputs, MIC 1 combo and MIC 2, LINK, digital coaxial, POWER, AC IN, 2 SIGNAL GND, Kensington slot). 40 are from the drawing and 1 is estimated (the Kensington slot). The rear also has connector frames and header bars, which are estimates from the maker's rear render.
- Front, left and right faces: no controls. The phones jacks are on the top face, not the front as the download note said.
- Body: width 333 mm; flat top plate 390 mm deep; 396.85 mm including the rounded front edge; 87.5 mm from the desk to the top face; 2.5 mm feet. Side profile from the drawings.
- Internals: function level, plus part names from a service exploded view (chassis, side panels, feet, OLED module, fader assemblies). These are tagged 3p and used for names only (see Not obtainable).
- Templates: 51 pickable parts in components.json: 16 buttons, 13 sockets, 6 meters/indicators, 6 knobs, 4 switches, 1 each of rotary switch, channel fader, crossfader, display, touch strip and terminal.

## Not obtainable
- Underside: no photo is left in this folder. The only one, a used unit's bottom plate, was dropped with the Reverb files. The service exploded view p.5 shows the bottom but is not to scale, so the foot y positions are estimates (±15 mm). Foot x positions and height come from the rear drawing.
- The service drawings come from instrumentalparts.com, a parts seller's public PDF. It is an excerpt of Pioneer service manual RRV4643, not a maker release. It is used only for part names (tag 3p). No geometry was taken from it. The full service manual (schematics, PCB) is behind a form and was not obtained.
- No to-scale side or front elevation. The side profile comes from the rear and top drawings plus oblique photos, and the front edge rounding is estimated.
- Knob, cap and switch heights: only the tallest part is published (20.4 mm above the top face, the COLOR knob). The heights of the other 102 controls are estimates checked against the 3/4 render.
- Lit colours come from renders, since they are set by firmware. The display shows our own generic content.
- No 3D model may be used. Nearest models are recorded in models_3d; none were downloaded.
- Published numbers that disagree (all recorded in dossier.json):
  - depth 414.2 mm (maker spec) vs 418 mm (maker flight-case FAQ). The drawing gives 396.85 mm body + 17.6 mm PHONO pin plugs = 414.45 mm;
  - power 60 W (maker) vs 42 W (Gear4music);
  - size order swapped at Product London ("414 wide ... 333 deep");
  - launch price $2299 / £2069 / €2399 (Digital DJ Tips; no maker price saved).

## Checks
- Scale: the drawing is scaled by the published width (0.873213 mm per pt).
  - Depth with the pin plugs is 414.45 mm vs 414.2 mm published (+0.06 %).
  - The maker top render gives a body depth of 396.5 mm vs 396.85 mm on the drawing (−0.09 %).
  - The channel fader scale spans 44.2 mm vs 45 mm faders (−1.8 %: scale marks vs travel).
  - Height: 87.5 mm on the rear drawing + 20.4 mm tallest knob = 107.9 mm, as published.
- On the maker top render, knob centres found by Hough circles agree with the drawing to within ±0.9 mm (worst: CH4 COLOR, −1.2 mm).
- The layout is drawn back over the drawing, the maker top render and a real top photo in verification/: overlay-drawing-p7.jpg, overlay-maker-top.jpg and overlay-real-top-bonedo08.jpg (private, they hold maker images). verification/layout-plain.png has no maker image under it.
- Solved cameras (work/cam-*.json):
  - maker top render: 16 points, 2.77 px reprojection error (≈0.4 mm);
  - maker 3/4 render: 20 points, 5.02 px;
  - real top photo (bonedo 08): 17 points, 7.0 px (≈1.5 mm);
  - maker rear render: 25 points, 2.53 px (≈0.26 mm).
  The rear jack centres match the drawing to within ±3 px horizontally.

## 3D model (model/)
model/index.html is built by the engine from dossier.json with model/extra.js. There is no downloaded model and there are no logos: all 3 top brand zones, the front and the rear are left blank. Renders are in model/renders/: top, front, rear, left, right, hero (dpr 2), angle-front-right, and close-ups of the channels, the FX/X-PAD section, the crossfader, the rear connectors and the USB/MIC/Sound Color FX column. There is no jog wheel on this unit. The shoot runs reported no console errors. Side-by-side images and 50/50 overlays for the four solved cameras are in model/comparisons/ (compare-/overlay-cmp-top, -cmp-angle, -cmp-real, -cmp-rear).

model/extra.js draws what the engine cannot yet:
- black cross-head screws;
- horizontal slide switches with the lever at the measured position;
- coloured knob skirts and a tapered, fluted chrome COLOR knob;
- text on indicator LEDs (CLIP, BEAT FX);
- the X-PAD touch strip, with dotted cells and legends;
- an LED dot on the QUANTIZE key;
- raised USB housings with dark inserts;
- a gold ring on the 1/4 in phones jack;
- PHONO pin plugs;
- dark letters on the lit CUE keys;
- a black display glass;
- gold RCA barrels and orange coaxial insulators;
- filled polygon prints for the fader-curve icons.

## Still different
- The panel reads slightly lighter and more matte than the maker's glossy black CGI. The real photo (unpowered unit) sits between the two.
- ON/OFF keys are flat blue discs without the maker render's glow ring. The display shows generic bars instead of the effect name and BPM (on purpose).
- Fewer rear legends: the frames and headers are drawn, but not the PHONO/LINE, L/R, UNBAL, BALANCE and XLR pin texts. SIGNAL GND terminals are plain light discs, where the real ones are knurled metal. The POWER switch is a plain rubber block.
- In the rear comparison the solver took up about 4.5° of tilt to absorb a 1.5 % vertical scale difference between the drawing-derived heights and the render, so a band of our top surface shows above the rear edge.
- Knob heights are estimates (TRIM and MIC knobs look slightly lighter grey than in the 3/4 render). The foot y positions are estimates.
