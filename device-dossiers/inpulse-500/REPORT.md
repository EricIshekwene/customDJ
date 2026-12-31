# Inpulse 500 dossier: what we got and what we could not (2026-12-18)

Device id `inpulse-500` (2-deck DJ controller, batch 01). Model page title: "In the style of a 2-deck DJ controller".

Verdict: every visible control is placed: 94 on the top, 3 on the front and 11 on the rear. The maker's own vector drawing (manual p.2) failed two scale checks by more than 1 %, so the layout was measured instead on the software partner's 1800 x 1200 straight-down render (about 1 mm, `photo`). The 3D model was built only from the dossier. It lines up with that render, a maker 3/4 render and a real review photo, using three solved cameras (0.70, 2.55 and 1.64 px).

## Got
- Manuals:
  - English user manual (34 pp; p.2 has a vector top, front and rear drawing; p.4 has the specs);
  - the 22-language manual;
  - the quick start guide;
  - the MIDI commands PDF;
  - the warranty leaflet.
- Pages (28 saved texts):
  - Serato, VirtualDJ (7), DJUCED and Mixxx pages, and Crossfader's getting-started page;
  - 6 reviews (bonedo, Crossfader, Digital DJ Tips, Gear4music blog, Magnetic Mag x2) and 2 news items (Digital DJ Tips, Rekkerd);
  - 8 retailer pages (Amazon, Andertons, Guitar Center, LDLC, Long & McQuade, Musician's Friend x2, Thomann);
  - 1 forum thread (VirtualDJ).
- Files: 157 saved (52 retailer photos, 38 other photos, 34 diagrams, 5 manual files, 28 pages) and 57 more links. All are in `reference_files` / `reference_links`.
- Published specs:
  - 542 x 296 mm and 3.2 kg;
  - USB bus power;
  - 24 bit / 44.1 kHz, 2 in / 4 out;
  - 14 cm jogs;
  - 16 RGB pads;
  - software list, box contents, release date (July 2020) and prices (USD 299.99; Silver Edition 489.99).
  - Fader travel is not published by the maker; 40 mm comes from bonedo.
- Top panel: 94 controls, each with type, position, size, cap height, legend and lit colour:
  - 37 keys, 16 pads, 18 knobs, 3 encoders, 2 jogs, 2 pitch faders, 2 channel faders, 1 crossfader, 1 curve switch;
  - 12 LED groups (VU 2 x 9 plus master 2 x 5, tempo and phase guides).
  - 113 printed graphics: legends, scales, lines, screw heads, and `brand_mark` zones for every logo.
- Front panel: 6.35 mm and 3.5 mm headphone jacks, an unexplained small hole, the oval recess and seams.
- Rear panel: 11 items. Master out on 2 x 1/4" jacks and 2 x RCA, mic 1/4", aux on 2 x RCA and 3.5 mm, USB-B, the reserved add-on DIN socket, and the lock slot. Every rear item has both its unit-frame x and its x seen from behind.
- Ends: no controls. The grip groove is estimated.
- Body:
  - top face 542.0 x 289.0 mm, 46.2 mm above the desk (body 44.2 mm plus folded feet);
  - tallest part 21 mm above the top face, giving 67.2 mm overall;
  - fold-out feet lift the body 32.5 mm;
  - modules, seams, end caps, 4 feet and the underside.
- Materials: listed for the housing, the metal faceplate, knobs, pads, keys and fader caps.
- Internals: function level only (USB-MIDI and audio interface, no radio, label marks).
- Variants in `identity.variants`: the Silver Edition (same chassis; silver finishes, DJUCED Pro) and the Gold Edition and other colourways (colour only; now an estimate, because its press release was removed).
- Templates: components.json holds 30 pickable parts: 7 keys, jog, 2 encoders, pad, pitch, 4 LED meters, 3 knobs, channel fader, crossfader, switch and 8 sockets.

## Not obtainable
- No teardown, service manual, schematic, spare parts or iFixit guide. No FCC ID is expected: the unit is USB only, with no radio.
- No 3D model of this unit:
  - Sketchfab and GrabCAD: 0 results;
  - CGTrader and TurboSquid: blocked;
  - Thingiverse: empty.
- No straight-on view of either end. The grip groove (y 95–200, z 9–15) and the end-cap shape are estimated from close-ups.
- No dimension drawing, spec sheet or CE declaration from the maker. The manual p.2 drawing is not to scale (see Checks).
- The underside label cannot be read at 800 px. The small hole between the headphone jacks is unexplained.
- **Removed on 2026-12-18** because they were fetched past a block (listed in raw/NOT-FOUND.md): 87 files and 3 links from Hercules (50 files and 3 links: the hercules.com product, shop, support and press pages, their 40 images and the 4 press releases), Reverb (24), zZounds (7), Woodbrass (3), the Hercules DJMixRoom forum (2) and DJ Mag (1). No camera, comparison or overlay used them. Redone: the published size, height with feet extended, jog size, software, box contents, backing plate and Silver Edition entries now cite Guitar Center, Musician's Friend, Amazon, Thomann, Serato, Rekkerd and the Silver Edition retailer pages (tagged `3p`); the Gold Edition is now an estimate; the jog-friction note now cites the VirtualDJ forum.
- Blocked or not found:
  - Sweetwater (404) and Juno (403);
  - Newegg and Galaxus;
  - Best Buy, B&H, Bax and Music Store were not tried.
- Estimates only:
  - the right deck's QUANT x;
  - LED heights;
  - the end grip groove;
  - the front small-hole size.
- Published numbers disagree. All of them are recorded side by side in dossier.json:
  - **Height:** 56 mm with the feet folded and 91 mm extended (manual p.4); 70 mm "Body" (Thomann, Guitar Center, Musician's Friend, Gear4music); 80 mm with the feet extended (maker text on the Amazon listing); 57 mm (Andertons, Silver Edition). Measured: 46.2 mm to the top face and 67.2 mm to the top of the browse encoder. So 70 mm probably includes the knobs; the manual's 56 mm matches neither measurement.
  - **Depth:** 296 mm published (bonedo 300), against 289 mm for the top face on the render, the drawing and a real top photo. Where the other 7 mm sits is not visible.
  - **Width:** 542 mm against 540 mm (manual and bonedo).
  - **Weight:** 3.2 kg against 11.6 lb, which is probably the shipping weight.
  - **Jog:** 140 mm / 5.5" at the base (retailer spec lists) against 115–120 mm for the top surface (reviews). Both are confirmed by measurement: 140.9 / 141.9 mm and 117.0 / 117.4 mm.

## Checks
- **Manual p.2 vector drawing (357 paths): rejected as the measuring source.** Scaled by width, it fails:
  - depth 289.2 mm against 296 published (−2.3 %);
  - jog 142.9 mm against 14 cm (+2.1 %);
  - circles stretched 0.56 % in x.
  It also draws SHIFT and the mode keys as wide as the pads.
- **Measuring source: the partner's top-down render, 1800 x 1200** (`raw/diagrams/serato_top-down-flat-xl.jpg`).
  - Scale: 2.9511 px/mm, from the 542 mm width.
  - Perspective: corrected for a camera about 1.1 m up; the solved camera later gave 1102.6 mm.
  - Jog base 140.9 / 141.9 mm against 140 mm published (+0.6 % / +1.4 %); jog top 117 mm against 115–120 mm in reviews.
  - Beat-align panel 169.5 x 46 mm against bonedo's 170 x 45 mm.
  - Mixer knobs fall within 0.5–1.0 mm of the manual drawing's positions.
  - The right deck matches the left deck moved 357.1 mm, within 0.6 mm.
- **Heights:** taken from square-on Thomann front and rear photos and the partner's front render, about ±1.5 mm.
- **Overlays:** the layout is drawn back over the measuring render (`verification/overlay_top_render.jpg`) and over a real Thomann top photo (`verification/overlay_top_thomann.jpg`, 4-corner fit). Centres agree within about 1 mm. Tall parts look shifted on the render only because of its perspective.

## 3D model (model/)
- Built from dossier.json with the shared engine plus `model/extra.js`. No downloaded model was used, and no logos are drawn.
- Renders in `model/renders/`: top, front, rear, left, right, hero, and close-ups of the jog, pads and mixer. No console errors.
- Cameras solved from known control positions; side-by-side views and 50/50 overlays are in `model/comparisons/`:

| Camera | Image | Points | Error |
|---|---|---|---|
| cam_top | partner top-down render | 18 | 0.70 px |
| cam_angle | partner 3/4 render | 16 | 2.55 px |
| cam_bonedo | real review photo | 23 | 1.64 px |

- `extra.js` draws what the engine cannot yet:
  - the raised silver jog bevel and the jog-top ring;
  - the browse encoder's silver collar and red light ring;
  - the autoloop chrome collars;
  - the triangular tempo and phase LEDs;
  - black fader caps with chrome top plates;
  - chrome rims on the knobs;
  - 4 screws on each end face and the end-cap top strip.
- **Engine bug:** the build shim sets `window.__EXTEND__` only after the imported modules have run, so `--extend` was never applied. `extra.js` registers itself as a workaround. The engine should fix the timing and gain the parts listed above as options.

## Still different
- The jog skirt's scallops are shallower than in the renders.
- The 3/4 render shows the feet extended; the model has them folded.
- The model has no front-top chamfer and no possible front lip, so the depth is 289 mm, not 296.
- The end faces are plain dark; the grip groove is estimated.
- Fader cap rest positions follow the render.
- Knob scale prints are simplified.
- The VU is shown lit.
- The mixer centre plate is a flat darker grey; the render shows a gradient.
