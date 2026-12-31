# 4-deck standalone DJ system (prime-4-plus) dossier: what we got and what we could not (2026-12-18)

Verdict: every visible control is in the dossier. All 189 top controls were placed on the maker's to-scale vector top drawing (Engine OS user guide v5.4.0, page 6) and checked one by one against this model's 5000 px press top render. That drawing is labelled for the original model, so labels, colours and lighting come from the render. The 3D model is built only from the dossier. It lines up with the maker's top and 3/4 renders and with a real review photo. The hinged touchscreen, its stand, the stepped base and the rear I/O panel are modelled.

## Got
- Manuals: Engine OS combined user guides v3.1.0 (the first to name this model), v4.3.0 and v5.4.0, the guide attached to the Amazon listing, and sibling guides for the original model.
  - v5.4.0 page 6 is a vector top drawing (23,438 paths, no images).
  - Page 11 has vector front and rear panels.
  - Pages 101 and 102 hold the technical data.
- 273 saved files: 11 manuals, 50 web pages, 40 maker images, 43 retailer photos, 20 other photos, 62 diagrams and 47 spare-part / internals images. 55 more links are recorded in `dossier.json`.
- Published specs:
  - size 728.47 x 496.82 x 103.63 mm and weight 9.7 kg (guide p.102);
  - 10.1 in touchscreen with a 216 x 139 mm active area, 2.2 in jog displays and 128 x 32 FX OLEDs;
  - IEC 100-240 VAC internal supply, 38-39 W;
  - Wi-Fi 2.4 / 5 GHz and Bluetooth;
  - audio figures, software, launch dates (announced 2023-06-14, on sale 2023-06-29), launch prices and box contents.
- Top panel: 189 controls (mixer 60, each deck 39, mic / FX 1 module 25, media / FX 2 module 25, screen 1).
  - By type: 93 keys, 41 knobs, 16 pads, 13 meters / LEDs, 7 encoders, 4 channel faders, 4 switches, 3 displays, 3 sockets, 2 pitch faders, 2 jogs and 1 crossfader.
  - Position: 183 from the drawing (`drw`), 6 from photos. Height: 51 from photos, 138 estimated.
  - 282 printed graphics. The 4 maker logos on top, 2 on the front, 2 on the rear and 1 on each end are marked as `brand_mark` zones and not drawn.
- Front: 9 controls (6.35 mm and 3.5 mm headphone jacks, 4 input-source switches, 2 fader-start switches, crossfader contour knob).
- Rear: 29 controls (24 sockets and slots, 3 switches, the power key and the ground post), with the I/O panel outline and its legends. Both ends are plain apart from the logo zones.
- Body:
  - top face 728.47 x 427.8 mm, 83.5 mm above the desk;
  - a screen well open at the rear;
  - a lower base box with end wings and slanted vents;
  - four 69 mm two-tier feet;
  - rear shell vents;
  - materials.
- Screen:
  - the housing is 245.3 x 181.3 mm folded flat, and sticks out 53 to 55 mm behind the body;
  - it pivots at the glass bottom edge on a wire stand;
  - it is raised about 32 degrees in the maker renders.
- Variants (`identity.variants`):
  - the original model (2019): same chassis. Differences are listed: lighting colours, the larger jog touch top, knob and foot colours, rubber CUE / PLAY keys, pad light bars, and the MAIN and PLAYLIST TO ZONE legends.
  - the WHITE edition (2024): same unit in a white finish.
  - the G2 (2026): a different body, recorded only so nobody uses it as a stand-in.
- Internals: function level and parts list only, from the maker's parts outlet (carrier board, PCB numbers, screen and jog parts).
- Templates: 51 in components.json (16 keys, 6 knobs, 2 encoders, 3 meters, 2 displays, 3 switches, 13 sockets, plus pad, jog, pitch fader, channel fader, crossfader and terminal).

## Not obtainable
- No teardown, service manual or schematic. The FCC ID was not identified because the FCC mirror sites were blocked, so there are no FCC photos.
- No 3D model of this unit. Two models of the original are recorded and were not downloaded.
- No straight side elevation and no real underside photo of this model. The ends, feet and base come from the original model's side renders and one underside render.
- No quickstart PDF and no MIDI chart.
- Not published: screen tilt and stand settings, hinge geometry, and fader travel. Most cap heights are estimates.
- Published numbers that disagree are kept side by side in `dossier.json`:
  - Depth: 496.82 mm is published, but the body measures 427.8 mm, or about 483 mm with the folded screen sticking out. The last 14 mm is not explained.
  - Height: 103.63 mm against 104 / 104.4 mm.
  - Weight: 9.7 kg against 21.8 lb.
  - The jog display is published as 2.2 in, but its parts are named "3.5 inch" boards.
- Blocked sites (Sweetwater, B&H, Full Compass, FCC mirrors and others) are listed in `raw/NOT-FOUND.md`.

## Checks
The drawing's circles are 1.0161 times wider than tall. x was scaled to the published width (1.566248 mm per pt) and y by the circle ratio (1.591465 mm per pt). With that, every round key and knob measures round.

| Part | Measured | Reference | Difference |
| --- | --- | --- | --- |
| Depth | 427.8 mm (drawing) | 429.6 mm (press top render) | 0.4 % |
| Channel and crossfader scale | 45.0 mm | 45 mm, the usual part (travel not published) | 0 |
| Pitch scale | 99.4 mm | 100 mm, the usual part (travel not published) | 0.6 % |
| Screen glass | 239.8 x 158.7 mm | 216 x 139 mm active area | 12 mm border |
| Top face height | 83.5 mm | 82.5 to 83.7 mm on 4 renders | under 1 mm |

- The 5000 px press top render (5.977 px per mm) puts the controls within about 0.5 mm of the drawing.
- The layout was drawn back over three images:
  - the drawing (`verification/overlay-drawing-p6.jpg`);
  - the press top render (`overlay-press-top.jpg`);
  - Serato's top image (`overlay-serato-top.jpg`, within 1 to 2 mm).
- A plain layout with no maker image is `verification/layout-top-plain.png`.

## 3D model (model/)
The page is built from dossier.json with the shared engine and `model/extra.js`. No downloaded model was used and no logos are drawn. The page title is "In the style of a 4-deck standalone DJ system". `?screen=<deg>` sets the screen angle (0 = folded).

`extra.js` draws:
- the upper shell with the screen well;
- the hinged screen housing with its hinge blocks and wire stand;
- the base box, wings, vents and two-tier feet;
- the rear I/O panel with its legends and shell vents;
- the jog turbine skirt and its metal plate edge;
- the browse knob's lit ring, thin-framed CUE / PLAY legends, pad light bars and USB dust flaps;
- centred 3-position levers, dark screws and brushed deck plates.

Renders are in `model/renders/`: top, front, rear, left, right, hero and close-ups of the jog, pads, mixer, screen and rear. Comparisons and 50/50 overlays are in `model/comparisons/`. Cameras:

| View | Method | Points | Error |
| --- | --- | --- | --- |
| Maker top (press render) | solvePnP, near-orthographic | 16 | 0.54 px |
| Maker 3/4 (press hero, screen folded) | solvePnP | 24 | 1.04 px |
| Real 3/4 (review unit, bonedo) | solvePnP | 23 | 1.99 px |

Fixed after comparing:
- the jog side, which was a plain wall and is now a twisted finned cone;
- CUE / PLAY legends;
- mic and echo keys, which were lit white and are now dark;
- grey level knobs;
- module colours;
- the browse ring;
- the round, raised headphone jack;
- the PERFORMANCE MODES label: this model has it further right and wider than the drawing;
- hidden left-wing vents;
- combo jack centres and the ground post.

The real photo shows the screen on a lower stand setting, about 12 degrees. That is recorded in the dossier, and the comparison is rendered at that angle.

## Still different
- Printed legends use the engine's narrow font. The maker's wide lettering is about 1.5 times wider.
- The screen and jog-display images are generic.
- The jog centre lacks the glossy recessed bezel.
- The browse knob is matte black, where the maker's is dark metal.
- The black mixer plate reads lighter than the maker's CGI, and the top view shows soft knob shadows.
- The underside SATA cover and label are recorded but not drawn.
- Most cap heights, the fin count and twist, the housing thickness and the base wing outline are estimates (tolerance up to about 4 mm).

## For the engine
- a body with a notch or well cut from the top face;
- a hinged display housing with a stand and a `screen` angle parameter;
- a stepped base with wings, vents and two-tier feet;
- a rear I/O panel shape with chamfers and legend groups;
- a jog side profile: collar, finned cone and plate edge;
- lit rings on encoders, set by inner and outer diameter;
- the size of a legend or icon on a framed key;
- pad light bars, dust flaps, centred 3-position switches, a dark screw option and a display-lens material;
- an orthographic option in solve_camera.
