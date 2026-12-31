# SC6000 Prime dossier: what we got and what we could not (2026-12-18)

Verdict: all 64 visible controls (48 top, 2 front, 14 rear) are placed from the maker's own to-scale vector drawings (user guide v5.4.0 p.11 top, p.14 front and rear). The drawings agree with the published depth to 0.03 % and the published height to 0.01 %. The 3D model is built only from the dossier and lines up with:
- the maker top image within 2.2 px;
- the maker 3/4 render within 3.4 px;
- a real review photo within 3.9 px.

The likeness comes from the tilted screen panel: 18.35°, measured, not published.

## Got
- **Manuals:** 22 user-guide revisions (v1.2 to v5.4.0). Every one has the vector top drawing and the front and rear elevations. The guides for the sibling SC6000M were also saved.
- **Pages:** 43 saved pages:
  - maker product pages (SC6000 and SC6000M);
  - Serato, VirtualDJ and djay hardware lists;
  - press and reviews (bonedo, amazona, Digital DJ Tips, DJTechTools, Equipboard);
  - retailers;
  - a spare-parts list with 81 part numbers;
  - Engine DJ community repair threads.
- **Files:** 318 reference files:
  - 43 maker images, 24 retailer photos and 87 other photos;
  - 27 diagrams;
  - 72 internals and repair photos, including the only underside views;
  - 22 manuals and 43 pages.

  124 more links are recorded.
- **Published specs:** these are kept side by side where sources disagree:
  - 319.5 x 463.3 x 151.17 mm (maker) against 32.0 x 46.2 x 15.2 cm (guides);
  - 5.8 kg (maker) against 5.75 kg (guides);
  - 8.5 in / 216 mm platter;
  - 10.1 in touch screen;
  - 2.2 in platter display (3.5 in and 2.0 in in older guides);
  - Wi-Fi +17 dBm, Bluetooth 5.0;
  - US$1,499 at launch.
- **Top panel:** 48 controls in two sections.
  - **Screen panel, 12:** the display, 3 media LEDs, Eject, View, Source, Shortcuts, Layer, Back, Fwd and Browse.
  - **Deck, 36:** the auto loop, loop in and out, Censor, 4 skip and jump keys, Cue, Play, the platter, Wheel Adjust, Stop Time, Vinyl, Sync, Master, Key Lock, pitch, Slip, 7 mode keys, 8 pads and Pitch Bend −/+.
  - **62 prints:** legends, frames and screws.
- **Faces:** front chin with SD and USB 1. Rear I/O with:
  - 2 x 2 RCA (Layer A and B);
  - digital out;
  - remote;
  - 2 x USB-A;
  - USB-B;
  - LAN;
  - power key;
  - lock slot;
  - IEC inlet.
- **Body:**
  - the side profile (glass, nose, step, deck slab and the lid's rear band);
  - the base box with its front chin;
  - the rear I/O block under the overhang;
  - two-tier rubber feet;
  - a left-side fan grille.
- **Variants:** SC6000M (motorised platter, Torque Adjust in place of Wheel Adjust, Motor in place of Vinyl, 7.08 / 7.01 kg) and the guide revisions.
- **Templates:** 36 in components.json:
  - 17 keys and 11 sockets;
  - 2 knobs and 1 encoder;
  - 1 each of display, LED, jog, pitch fader and pad.

## Not obtainable
- **No side view.** No straight left or right view exists anywhere. The side profile comes from the p.14 elevations, the 3/4 renders and the solved photo cameras.
- **No underside from the maker.** The only underside views are hand-held repair photos. From those:
  - the feet front-to-back positions are about ±10 mm;
  - the base inset (12 mm a side) is an estimate.
- **Set-backs are estimates.** The rear I/O set-back (75 mm) and the chin set-back (22 mm) are not in any drawing.
- **No service manual, FCC exhibits or 3D model** (see raw/NOT-FOUND.md).
- **Plan or developed view?** It is not settled whether the screen-panel band of p.11 is a true plan or a view laid flat along the slope. The round keys are drawn as circles. The model keeps the true plan, which matches the published 463.3 mm depth.

## Checks
- **Scale:**
  - the top drawing is scaled by the published width and gives a depth of 463.15 mm against 463.3 mm;
  - the rear elevation at 1.3968 mm/pt gives a height of 151.19 mm against 151.17 mm;
  - glass edges and the LCD window in the elevations land on the top-drawing values within 0.15 mm;
  - the LCD window is 217.75 mm against the 216.96 mm active width of a 10.1 in 16:10 panel;
  - the pitch scale is 100.0 mm.
- **The p.14 scale was corrected.** The first read (1.4257 mm/pt) used the inner lines of the side bands. Measured from the outer silhouette, the scale is 1.3968, which removes the earlier height conflict.
- **Layout overlays:** the layout is drawn over the p.11 drawing (measuring source), the zZounds top photo and the Guitar Center top photo, in verification/.

## 3D model (model/)
**How it is built:**
- Built from dossier.json with the shared engine and model/extra.js. No downloaded model is used and no logos are drawn.
- Renders are in model/renders/: top, front, rear, left, right, hero, the jog, pads and mixer close-ups, the screen panel and a rear 3/4.

**Cameras:** solved with OpenCV solvePnP, using xyz points that include the tilted-panel points:

| Shot | Points | Mean error | Worst point |
|---|---|---|---|
| Maker top image | 18 | 2.23 px | 3.99 px |
| Maker 3/4 render | 23 | 3.35 px | 8.64 px |
| Real photo (bonedo 10) | 17 | 3.87 px | 9.08 px |

- The comparisons and 50/50 overlays are in model/comparisons/.
- The shared solve_camera.py found a mirror solution behind the desk for the near-top-down shot. tools/cam_residuals.py runs the same solve, keeps only solutions with all points in front of the camera, and prints each point's error.

## Still different
- **Colour and shading:**
  - the body renders darker than the anodised grey of the real photo;
  - the glass bezel is grey, where the real one is black and glossy.
- **Content and icons:**
  - the screen and platter-display content is generic;
  - the skip and jump icons are simplified to triangles;
  - pad colours are the render defaults.
- **Platter:** the fin shape and angle are estimated. The drawn collar is 212.3 mm against the published 216 mm.
- **Left out on purpose:** brand marks on the lid band, the slab sides and the front.
- **Not seen:** the right side of the base box was not seen in any photo, so no fan is drawn there.
