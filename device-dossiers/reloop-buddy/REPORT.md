# Reloop Buddy dossier: what we got and what we could not (2026-12-18)

Verdict: a variant of the finished Reloop Ready, built from its own sources. All 61 controls (51 top, 4 left end, 6 right end) are placed on the maker's own to-scale vector drawing (manual REV 2.0, page 3). The chassis is confirmed identical to the Ready's on this unit's drawing. The 3D model, built only from dossier.json plus a small `model/extra.js`, lines up part for part with the maker's top render, the maker's 3/4 render and a real photo.

## Got
- Manuals: the maker instruction manual REV 2.0 (technical data plus the vector top, left-panel and right-panel drawings on page 3), a Thomann-hosted REV 1.1 (same geometry; only the logo artwork, the model wordmark and the browse-ring path differ), and the setup guide.
- Pages: the maker product page and the Buddy-vs-Ready table; the Thomann listing; the bonedo test (2021-02-03, 4/5); the DJ Mag review (a PDF hosted by the maker, 8.4/10); VirtualDJ and Algoriddim pages. Serato has no page for this unit (404; it is a djay-only controller).
- Photos: 13 maker CGIs (top TP at 1800 px, both ends, 3/4 views, close-ups), 1 maker 3/4 CGI without a tablet (via Thomann), and 17 bonedo photos of the real unit and setups (near top, 3/4, both ends, rear, pads, FX paddles, mixer, jog) plus software screenshots.
- Published specs: 325 x 220 x 48 mm; 24 bit / 48 kHz; 20 Hz to 20 kHz; S/N 95 dB; THD < 0.1 %; 5 V > 2 A over USB-B; RCA master; 3.5 mm headphones; box contents; prices. Weights are recorded side by side: 1.042 kg (manual and product page), 1.1 kg (Thomann spec list), 1.2 kg (Thomann data block) and "just over 1 kg" (DJ Mag).
- Top panel: 51 controls. Each one has a position from the drawing (tag drw, about 0.3 mm) and a type, size, legend and lit colour. The parts are 2 jogs, 2 loop encoders, 2 shift keys, 2 pitch faders (45 mm), 16 pads (18 mm), 8 transport keys, a 2-band EQ plus filter per channel, 2 FX paddles, the FX knob, 2 FX select keys, LOAD A/B, CUE A/B, the browse encoder, 2 channel faders and the crossfader. There are also 161 printed graphics: 147 from the drawing and 14 from photos (TEMPO, the 0 % arrows, the A and B above the cue keys). 6 brand_mark zones are left blank.
- Faces: left end has 4 parts (lock slot, USB-B, PC/iOS switch, USB-A). Right end has 6 (RCA R and L, master volume, cue mix, cue volume, 3.5 mm headphones). The side wells come from the side views. Front and rear are plain; the front has an embossed maker logo, marked as a brand_mark.
- Body: 315.0 x 220.0 mm top face; 324.95 mm with the side knobs; 29.0 mm to the top face; 3.5 mm top-plate lip; drafted walls; feet 18 mm long at y 14-32 and 169-187. The docking slot is 13.7-301.2 x 3.7-25.3 mm, with 4 stops on the lip.
- Templates: 26 in components.json (7 keys, 4 knobs, 2 encoders, jog, pad, pitch, channel and cross faders, paddle, 6 sockets, 1 switch).

## Not obtainable
- No underside photo or drawing. Feet width (8 mm) and x positions are kept from the parent (tag est, "parent reloop-ready, not confirmed").
- The docking slot depth profile is not drawn. The plan lines come from the drawing; the floor and lip heights are estimated from photos.
- No teardown, service manual, schematic, MIDI chart or FCC photos (USB only, no radio). Internals are at function level only.
- No 3D model of this unit (Sketchfab: 0 results).
- Not drawn in the side view, so estimated: heights of the pads and keys (1.7 mm from the parent), the round LOAD/CUE/FX-select keys (3 mm) and the browse knob.
- Published figures that disagree (all in dossier.json):
  - height: 48 mm published vs 46.1 mm drawn (29.0 + 17.1 mm fader caps);
  - release year: 2021 (bonedo), "2022" (DJ Mag), on sale at Thomann "since May 2023";
  - software: djay Pro (maker) vs djay LE (Thomann);
  - tablet slot: 12.9 inch (maker) vs 12 inch (DJ Mag).
- Step 0: 0 files removed. No saved file was fetched past a block. Musician's Friend (403), zZounds (403) and Woodbrass (429) refused and saved nothing.

## Checks
- Scale: drawn circles are round (x and y share one scale, 0.697021 mm/pt). The body outline is 315.0 x 220.0 mm. Width with knobs is 324.95 vs 325 mm published (0.02 %). Pads are 18.0 mm vs 18 mm published. Fader scales are 45.1, 45.08 and 44.96 mm.
- Maker top render: 4.778 vs 4.773 px/mm in x and y. The 16 pad centroids, found automatically, fit at 0.9 px rms (0.19 mm), worst 1.31 px.
- Layout overlays (verification/): drawn over the manual page, over the maker top render and over a real near-top photo. They sit on the controls in all three.
- Cameras (OpenCV solvePnP, work/cams/):

| Camera | Image | Points | Error |
| --- | --- | --- | --- |
| Maker top | reloop_TP | ortho scale+offset fit | 0.9 px rms |
| Maker 3/4 | thomann_567228_21740057_800 | 24 | 2.57 px mean on 820 px |
| Real, near top | bonedo_08 | 16 | 4.4 px mean on 2032 px; camera above and slightly behind, all points in front |

## 3D model (model/)
`model/index.html` is built by the shared engine from dossier.json with `model/extra.js`. The parent had no extra.js (its model is the older standalone build), so this one is new. extra.js does three things:
- cuts the docking trough through the top plate and the printed face (profile swept across, end walls, 4 lip stops);
- cuts the two FX paddle wells (open box, glossy bezel) and replaces the engine's box paddle with a curved rocker and a light-blue stripe;
- adds the FX knob's blue pointer, the lit rings on the small cue keys and the jog centre dash rings.

Renders are in model/renders/: top, front, rear, left, right, hero (dpr 2), and close-ups of the jog, pads and mixer. There are no console errors. Comparisons with 50/50 overlays are in model/comparisons/ (maker-top, maker-34, real-top).

## Still different
- Pads and keys use the maker-render lit look. The real unpowered pads are translucent white, and the real cue rings are light grey, not red.
- Our top and jogs render lighter than the maker CGI and darker than the bonedo photo. The FX plate matches the photo and is lighter than the CGI.
- Brand marks are left blank on purpose: maker and partner logos, jog-centre logo, model wordmark, NEURALMIX logo, front emboss.
- The browse knob reads smaller than the real knurled knob. The pitch cap is a flat stepped cap, not the real flared hat. Pad tag icons are plain outlines. Face icons (lock, headphones) are not drawn.
- Engine wishes: real recessed wells with depth and a swept trough profile; a paddle-rocker part; a coloured knob pointer without a lit cap; lit rings on small round keys; a flared pitch cap; icons on faces; jog centre dash rings.
