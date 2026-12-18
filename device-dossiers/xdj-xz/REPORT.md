# XDJ-XZ dossier (batch 3): what we got and what we could not (2026-12-18)

Verdict: every visible control on the top, rear and front is placed from the maker's own vector drawings (manual DRI1625B p.29 top, p.23 rear and front inset). The 3D model is built only from the dossier. It lines up part for part with the maker's top render, the maker's 3/4 render and a real photo of a used unit. All three cameras are solved, to within 2.0 to 2.2 px.

## Got
- Manuals (18): the instruction manual (to-scale top drawing p.29, rear p.23 with a front-view inset, control descriptions p.29-34 and p.93-96), 6 quickstart guides (specification table p.20), an addendum, 3 MIDI message lists, firmware and driver change histories and a firmware update guide.
- Pages (72 saved texts): maker product, spec and news pages (launch 2019, the gold XDJ-XZ-N in 2020, the white XDJ-XZ-W in 2022, firmware notes), 14 maker support pages, Serato and VirtualDJ layout pages, 16 reviews, 10 retailer pages and 5 Reverb listings.
- 345 saved files: 61 maker images (top 4546 x 2417 px, 3/4, front-angle, rear), 53 retailer photos (including real photos of used units), 101 other photos, 37 diagrams (Serato and rekordbox hardware diagrams), plus 29 links.
- Published spec table: 878.0 x 466.1 x 118.4 mm and 13.0 kg. Also: 7-inch touch screen, 206 mm jogs with On Jog Display, 16 pads, 4 channels, 3 LAN ports, 2 USB-A, 1 USB-B, the full I/O list, S/N and THD per input, 55 W, and a price of $2,124.
- Top panel: 193 controls with type, position, size, height, legend and lit colour:
  - by section: mic 15, master 8, USB 8, screen housing 18, each deck 40, mixer 64;
  - by type: 96 keys, 43 knobs, 16 pads, 12 LED meters, 10 switches, 2 jogs, 2 tempo faders, 4 channel faders, crossfader, X-PAD strip, encoder, 2 rotary switches, 2 sockets, display.
- Other panels: rear 28 controls (power, 2 MIC combo, 2 PHONO, 2 LINE, AUX, MASTER 1 XLR and 2 RCA, BOOTH, SEND, 3 LAN, USB-B, ground, IEC, lock slot); front 2 (PHONES 1/4 in and 3.5 mm). The ends carry no controls.
- Prints: 447 on the top (legends, lines, frames, header bands), 10 on the screen housing, 32 on the rear and 3 on the front. Brand marks are left blank in 7 zones.
- Body:
  - one 50 mm slab with a 4 mm textured front lip;
  - a recessed rear connector bay;
  - a lower box under the slab, with a lower facet under the mixer;
  - a screen housing tilted 13.3 degrees that stands out 23 mm behind the rear edge;
  - 4 compound feet: a rubber base, a 60.8 mm metal cylinder and a neck.
- Variants: identity.variants records XDJ-XZ-N (2020, gold) and XDJ-XZ-W (2022, white).
- Templates: 80 parts in components.json.

## Not obtainable
- No underside photo or drawing and no maker side view. The rear feet y (37 mm), the lower box front (395 mm), the mixer facet depth (400 mm) and the rear bay depth (16 mm) are estimates.
- No teardown. The service manual is sold, and the third-party copy was dropped on purpose.
- No 3D model of this unit is used. None was downloaded or traced.
- Screen resolution: not found in any saved source.
- Heights are estimates for keys, pads and fader caps. Knob, jog and housing heights come from the rear-view silhouette.
- Lit colours are as the maker rendered them with everything lit. Pad colours are set by software.
- Published numbers that disagree are all recorded in dossier.json and not forced:
  - height 118.4 mm published vs 117.6 mm on the rear drawing vs 118.3 mm on the front inset;
  - depth 466.1 mm vs 491 mm (Home DJ Studio);
  - weight 13.0 kg vs an 18.6 kg shipping weight;
  - jog 206 mm vs "8 inch".

## Checks
- Scale: the p.29 drawing is scaled by the published width (2.688649 mm per pt). Its depth then comes out at 466.09 vs 466.1 mm (0.00 %), and the jog at 205.8 vs 206 mm (-0.1 %).
- The rear drawing at 2.38251 mm per pt gives a height of 117.6 vs 118.4 mm (-0.7 %).
- The maker top render measures 5.1777 px per mm on both axes.
- Layout drawn back over the drawing and over the maker top render: verification/overlay_p29_drawing.jpg and overlay_maker_top.jpg.
- Cameras, solved with OpenCV from known points (work/*.cam.json):
  - maker 3/4: 14 printed-line points, 2.03 px mean (1.6 median), with the principal point fitted;
  - real photo (gear4music, used unit): 28 points, 2.24 px mean (1.86 median), with the principal point fitted;
  - maker top: orthographic, 5.1777 px per mm.
- Measured with the solved cameras:
  - front feet at y 405 to 407.5 mm;
  - the logos on both end faces at y 121 to 251 mm and z 57 to 77 mm;
  - the housing profile, consistent within about 3 mm.
  - The mixer front is the slab itself: the logo face runs z 37 to 87. Nothing shows under it, so the lower parts are set back.
  - Legend cap heights are about 2.5 mm (DIRECTION, TRACK SEARCH, TRIM).

## 3D model (model/)
model/index.html, built with build.mjs and --extend model/extra.js, from dossier.json only. It has no logos and no downloaded model. Renders are in model/renders/: top, front, rear, left, right, hero (dpr 2), rear-angle, and close-ups of the jog, pads, mixer and screen. No console errors.

Comparisons are in model/comparisons/, each as side-by-side and 50/50 overlay:
- cmp-top: the maker top render;
- cmp-angle: the maker 3/4 render;
- cmp-photo: the real photo;
- cmp-top-jog and cmp-top-mixer: close-ups.

tools/compare_pp.py renders a larger frame centred on the solved principal point and then crops it, so the shots stay within 1600 x 1000.

Fixed after comparing:
- the mixer facet moved back (it showed in the 3/4 view);
- front feet moved to the measured y;
- end-face logo zones corrected;
- crossfader cap made dark;
- jog adjust knob made black;
- the lit CUE keys no longer carry a dark legend plate;
- the screen housing and glass no longer turn grey under the key light;
- jog platter, chrome ring and dimples reworked;
- legends 1.6x larger;
- one-sided side labels (SLIP, TALK OVER) now drawn.

## Still different
- Legends are drawn in a condensed face. They match the cap height but run about 20 % narrower than the maker text.
- The screen and the On Jog Displays show our own generic drawing.
- Under the key light the gloss-black MIC and MASTER strips read dark grey, not black.
- The jog dimples are simplified.
- The USB ports show plain sockets, not the maker's covered square recesses.
- The real photo shows the unit switched off; our pads are lit.
