# Techniques to copy from the reference models (technique, not geometry)

Everything here comes from the pictures in this folder and from numbers read out of the models (part boxes and
material values). "Measured" = computed from the model's part boxes and the published body size. "By eye" = judged
from a picture, good to roughly 10 to 20%. Nothing from the models is imported: rebuild these with our own primitives.

## 1. What makes them read as real (in order of effect)
1. Printed legends everywhere. Every knob has a ring of tick dots and a label; every fader has a tick ladder on both
   sides; buttons have a second, boxed legend under them (shift function). A bare panel with correct parts still
   reads as a toy. See ddj-400-top.png, ddj-sb3-detail-2.png, djm-a9-top.png.
2. Two or three surface finishes on one unit. DDJ-SB3: brushed-metal deck plates against a gloss-black mixer panel.
   DDJ-400: three matte panels with visible seams. PLX-1000: satin top casting on a gloss rounded base.
3. Lit parts are small and saturated on a dark body: a 1 mm coloured line round each pad, a thin ring round CUE and
   PLAY, button outlines. Whole glowing slabs look fake (compare mpc-one-plus-detail-1.png with ddj-sz-detail-3.png).
4. Parts are separate and sit in holes: each control has a dark gap of 0.5 to 1 mm round it and casts a contact
   shadow. Pads and buttons stand only 1 to 2.5 mm proud; knobs are tall (19 mm).
5. "Black" is never pure black and never fully rough (section 9). The DDJ-400 model uses #000000 at roughness 0.99
   for its knobs and they lose all shape (ddj-400-detail-2.png): only the white pointer line survives.
6. Edges catch light: a 1 to 2 mm chamfer on the top plate gives a bright line all round (sl-1210mk2-detail-2.png).

## 2. Knob caps
Measured sizes (cap diameter at the base, height above the panel):
| Unit | Cap | Diameter | Height | Height / diameter |
|---|---|---|---|---|
| DDJ-SB3 EQ / trim / filter | tapered, fluted, silver top insert | 15.0 mm | 19 mm | 1.27 |
| DDJ-400 EQ / trim | tapered, matte black | 14.5 mm | 19 mm | 1.3 |
| DDJ-400 filter | same shape, larger | 17.5 mm | 19 mm | 1.1 |
| DJM-900NXS2 / DJM-A9 EQ | tapered, black, white pointer | 17 to 18 mm | not measured | - |
| DJM-900NXS2 / A9 / XDJ-XZ COLOR | large silver | 24 to 28 mm | not measured | - |
| MPC One+ Q-Link | squat with a flared skirt, gloss black | 20.7 mm | 10 mm | 0.48 |
| MPC One+ data dial | wide, scalloped edge | 37 mm | 17 mm | 0.46 |
| CDJ-3000 rotary selector | knurled ring, gloss centre | 32 mm | not measured | - |
| Loose knurled metal knob | diamond knurl, flat top | - | - | 0.49 |

Profile to build (by eye from ddj-sb3-detail-2.png, ddj-400-detail-2.png, yamaha-mg06-detail-1.png):
- A short straight skirt at the base, about 10% of the height, 3 to 5% wider than the body above it.
- A straight taper from the skirt to the top: top diameter 60 to 70% of the base diameter.
- 16 to 20 shallow vertical flutes on the tapered wall (soft, not sharp teeth).
- A flat top with a 0.5 mm edge chamfer. SB3: a brushed silver disc inset in the top. DDJ-400: plain.
- Pointer: a white line 10 to 12% of the top diameter wide, from the centre of the top to the edge, continuing down
  the full side wall to the skirt. This is the single most important detail: it is what you see from the top view.
- Yamaha MG06 style (budget mixers): same taper, coloured top cap (white, green, red, blue) with a moulded pointer wedge.
- Guitar-amp style (knobs-set-detail-1.png): gloss black, numbers 1 to 10 printed on a wide skirt, chrome centre.
- Knurled metal (knob-knurled-detail-1.png): about 11 rows of pyramids on the wall, flat top with a raised rim about
  8% of the diameter wide, and a small black dot near the edge as the pointer.
- Tick ring on the panel: 11 dots over about 300 degrees, ring diameter about 1.5 x the cap base diameter (by eye),
  with a label above the knob and min / max values at the two ends. Filter knobs get a thick white arc instead.

## 3. Fader caps and slots
Measured (DDJ-SB3): channel fader cap 20.8 x 9.3 mm; tempo fader cap 15.4 x 17.4 mm; crossfader cap 9.2 x 20.4 mm
(narrow way across the travel). Cap top is 17 mm above the panel including a 2 to 3 mm visible stem.
Travel: DDJ-400 channel 40 mm, DDJ-SB3 channel about 45 mm, tempo 50 to 60 mm on small controllers, about 100 mm on
CDJ-3000 / XDJ-XZ / SL-1210 (104 mm measured on the SL-1210 model).
Profile (ddj-400-detail-5.png): a trapezoid block, top about 60% of the base in the travel direction, flat
top, with one white line across the middle that wraps over the top and down both long faces. Technics pitch cap
(sl-1210mk2-detail-3.png): silver, about 20 x 16 mm, with a centre groove.
Slot: a dark slit about 2 mm wide, recessed. Ladder of 11 printed ticks each side (0 to 10), tick length about 8 mm,
numbers between the two ladders on channel faders. The crossfader has the same ladder turned 90 degrees.

## 4. Jog wheels
| Unit | Outer diameter | Top plate | Top plate / outer | Height above panel | Jog / deck width |
|---|---|---|---|---|---|
| DDJ-SB3 | 144.8 mm | 117 mm | 0.81 | 14 mm | 0.78 |
| DDJ-400 | 136 mm | 113 mm | 0.83 | 14 mm | 0.82 |
| DDJ-SZ | about 205 mm | 161 mm | 0.79 | not measured | 0.68 |
| XDJ-XZ | about 225 mm | - | - | not measured | 0.77 |
| CDJ-3000 | 220 mm (silver ring) | 161 mm | 0.73 | not measured | 0.67 |
Build-up, outside in (cdj-3000-detail-1.png, ddj-sb3-detail-1.png, ddj-400-detail-1.png):
1. A thin bright ring on the panel round the base (CDJ-3000: about 4 mm wide silver chamfer ring). Cheap units skip it.
2. A sloped side wall (a truncated cone, leaning in 15 to 20 degrees by eye) carrying round finger dimples: about 32 to 36
   round dimples on a CDJ-3000 (by eye), fewer and wider scallops on DDJ-400 / SB3.
3. A top plate set a hair above the rim with a thin bright edge line. SB3: metal (roughness 0.08, metalness 1.0).
   CDJ-3000: gloss black with fine concentric grooves.
4. A centre display or print: CDJ-3000 display 50 mm (23% of the ring) with a white ring about 10% of its diameter
   and coloured arcs; SB3 a printed black disc 55 mm with white radial bars.
Panel marks round the jog: REV and FWD arrows at about 7 and 5 o'clock, a SEARCH arrow at 10 o'clock.

## 5. Pads and buttons
Measured pad sizes:
| Unit | Pad | Pitch (across x front-back) | Pad / pitch | Proud of panel |
|---|---|---|---|---|
| DDJ-400 | about 19 x 19 mm | 22.4 x 21.1 mm | 0.85 | 1.75 mm |
| DDJ-SB3 | 20.3 x 17.4 mm rubber in a 21.2 x 18.5 frame | 27.0 x 24.2 mm | 0.75 | 1 mm |
| XDJ-XZ | about 26 mm | 32 x 33 mm | 0.80 | - |
| DDJ-SZ | about 33 mm | 37.8 x 40.6 mm | 0.85 | - |
| MPC One+ | 25.8 mm | 30.0 x 30.3 mm | 0.86 | 2.5 mm |
| Launchpad S (taking the body as 240 mm) | 20.4 mm | 26 mm | 0.79 | - |
Pad surface (mpc-one-plus-detail-1.png, ddj-400-detail-3.png): matte black rubber, corner radius about 12% of the pad
side, a soft 1 mm fillet on the top edge, flat top. The light is a 1 mm coloured gap round the base, or a thin
coloured outline on the frame (DDJ-400, XDJ-XZ); the pad face itself stays dark unless it is a Launchpad-style
translucent silicone pad (pale grey #d1d1d1, roughness 0.78, half translucent).
Buttons, measured on DDJ-SB3: small rectangular keys 14.5 x 6.3 mm, pad-mode keys 21 x 6.3 mm, both 1 mm proud;
round SYNC 10.6 mm; CUE and PLAY 21.2 mm round, 1.7 mm proud, with a lit ring about 8% of the diameter wide.
CDJ-3000 / XDJ-XZ CUE and PLAY are 35 mm with a 3 mm coloured ring (amber for CUE, green for PLAY).
Legends: the main word sits on or just above the key in white; the shift function sits below in a thin outlined box.
EP-133 keys (ep-133-detail-1.png): a narrow gap of about 1 mm (by eye), flat black keycaps with rounded corners with white numerals, pale grey body.

## 6. Screens
Measured: MPC One+ bezel 175 x 110 mm round a 150 x 93 mm active area (12.5 mm black border at the sides, 8.5 mm top
and bottom). CDJ-3000: housing 232 x 168 mm in plan round 200 x 126 mm of glass, tilted up at the back and
overhanging the rear of the chassis. XDJ-XZ glass 163 x 89 mm. DJM-A9 FX display 67 x 59 mm.
Technique: one black gloss slab (roughness 0.0 to 0.15) with the lit image inset from its edge; the image is emissive
and not shaded by the scene; a faint diagonal reflection across the glass sells it (cdj-3000-detail-2.png).

## 7. Sockets and rear panels (yamaha-mg06-detail-2.png, djm-a9-detail-4.png, audio-connector-set-detail-*.png)
- 6.35 mm jack: a silver hex nut round a threaded silver bush with a dark hole; the bush stands 2 to 3 mm proud.
- XLR / combo: a round black insert in a round recess with two cross-head screws on a diagonal; male XLR shows three
  gold pins in a black cup.
- RCA: a white or red plastic ring round a gold centre, in vertical L / R pairs; digital coax uses orange rings.
- Groups: each group of sockets sits in a thin white outline box with a light grey header bar carrying the group
  name in dark text (CH1 to CH4, MASTER 1, BOOTH, DIGITAL, LINK). Without the header bars a rear panel looks empty.
- XLR chassis socket (audio-connector-set-detail-4.png): a square flange plate, silver or black, with two screws on a
  diagonal and a round barrel behind; female has three holes and a latch tab at the top, male has three pins.
- Also in the connector pictures: IEC mains inlet (rounded rectangle, three flat pins, two mounting ears), figure-8
  inlet, 5-pin DIN for MIDI (round, five holes on a 180 degree arc), USB-B (square with two bevelled corners), and a
  PCB jack with a plastic hex nut.
- Chrome on plugs and nuts: colour #9c9c9c to #b6b6b6, roughness 0.18 to 0.20, metalness 1.0. Black connector
  plastic: #0f0f0f to #202020, roughness 0.5 to 0.8.

## 8. Bodies, edges, feet, seams
- Body thickness, measured: DDJ-SB3 top panel is at 0.67 of the overall height (39 mm of 58.5); DDJ-400 at 0.68
  (40 mm); MPC One+ at 0.72. The published height includes the knobs: use about two thirds of it for the shell
  on small controllers.
- Edge bevels, by eye: controllers and mixers have nearly sharp edges, a 0.5 to 1 mm bevel (about 0.2% of the
  width). The SL-1210 top plate has a 2 mm 45 degree chamfer (0.45% of the width) and overhangs a darker, slightly
  inset base (sl-1210mk2-detail-2.png). The PLX-1000 base is a bullnose: one large radius over the whole side with a
  seam line where the top casting meets it (plx-1000-detail-4.png). The Yamaha MG06 has rounded side cheeks about
  10 mm radius.
- Seams: the DDJ-400 top is three panels with 1 mm dark seams at x 0.342 and 0.658. Mixers show white printed
  divider lines between sections rather than seams.
- Screws: small black cross-heads at the panel corners and along section lines (djm-a9-top.png, tr-808-top.png);
  silver screws on vintage units.
- Feet: turntables have four large round feet with a knurled rubber rim, set in from the corners (plx-1000-detail-4.png);
  mixers and players have low feet a few mm tall at the corners (djm-a9-detail-4.png, cdj-3000-detail-4.png).
- Margin from the outermost control to the body edge, measured: DDJ-SB3 11.5 mm, DDJ-400 12 mm, CDJ-3000 10 mm,
  MPC One+ 6 to 10 mm, XDJ-XZ and DDJ-SZ 19 mm.

## 9. Material values that work (read from the models)
| Surface | Base colour | Roughness | Metalness | Seen on |
|---|---|---|---|---|
| Matte black plastic body | #0d0d0d to #1c1c1c | 0.91 to 0.99 | 0 | DDJ-400 |
| Satin black plastic | #0e0e0e to #181818 | 0.48 to 0.60 | 0 | generic controller |
| Gloss black (knob, glass, piano panel) | #000000 to #111111 | 0.07 to 0.26 | 0 | RP-8000, MPC knobs, loose knobs |
| Satin black under clearcoat | #191919 | 1.0 with clearcoat 1.0 | 0.05 | PLX-1000 base |
| Black rubber (pads, CUE) | #000000 to #0b0b0b | 0.50 to 0.85 | 0 | DDJ-SB3, MPC |
| Dark anodised metal faceplate | #454545 to #636363 | 0.24 to 0.30 | 1.0 | table mixer model |
| Bright metal (jog top, knurled knob, chrome) | #cccccc to #ffffff | 0.08 to 0.20 | 1.0 | DDJ-SB3 jog, knob, connectors |
| Brushed aluminium, duller | #cccccc | 1.0 (texture carries the brushing) | 1.0 | PLX-1000 |
| Gold metal | #cca33c | 0.85, clearcoat 0.25 | 1.0 | PLX-1000 limited edition |
| Grey key caps | #9b9b9b | 0.85 | 0 | MPC One+ |
| Lit white key | #e7e7e7 plus emissive | 0.82 | 0 | MPC One+ |
| Smoked translucent key over a light | #666666, transmission | 0.25 | 0 | DDJ-SB3 |
| Coloured body (MPC red) | #890019 | 0.20 | 0 | MPC One+ |
| Translucent silicone pad | #d1d1d1, transmission 0.5 | 0.78 | 0 | Launchpad S |
Rules of thumb: keep black between #0d0d0d and #1c1c1c; roughness under 0.3 only for small gloss parts or glass
(large flat gloss panels mirror the studio ceiling and wash out: we had to raise roughness to 0.3 to 0.6 to render
the DDJ-SZ, RP-8000 and TR-909 top views at all); metalness is 0 or 1, in-between values look grey.

## 10. Layout density (measured, mm)
| Unit | Channel pitch | EQ row pitch | Knob diameter / channel pitch | Jog rim to pad row | CUE to PLAY pitch |
|---|---|---|---|---|---|
| DDJ-SB3 | 65 | 25.6 | 0.23 | 5 | 28.3 |
| DDJ-400 | 40 | 24.9 | 0.36 | 15 | 28.6 |
| DDJ-SZ | 43 | 32.5 | 0.37 | 9 | 52 |
| XDJ-XZ | 43.4 | 29 | 0.40 | 12 | 46.7 |
| DJM-900NXS2 | 43 | 29.5 | 0.40 | - | - |
| DJM-A9 | 43 | 31.5 | 0.42 | - | - |
| CDJ-3000 | - | - | - | - | 47.5 |
- 43 mm is the club channel pitch on all four big Pioneer units. Knob diameter is 55 to 60% of the EQ row pitch.
- Small-button pitch: 16 to 25 mm (FX buttons 25 mm on DDJ-SB3; MPC One+ keys 22.5 mm; hot cue keys 30 mm on CDJ-3000).
- Sound Color FX button blocks: 12 to 14 mm keys at 17 to 20 mm pitch across, 21 mm front-back.
- Turntable (SL-1210MK2): platter 329 mm on a 453 mm plinth (0.73 of the width), 11 mm from the back and front
  edges; tonearm base 121 mm at (0.84, 0.29); pitch fader slot 104 mm long at x 0.93.
- Mixer column widths as a fraction of the body: DJM-A9 mic 0.125, utility 0.12, channels 0.43, master 0.09, FX 0.20.

## 11. Things in the models NOT to copy
- Baked or photo textures for legends (CDJ-3000, DJM sets): they look good only at one distance. Ours are drawn.
- The euphonia model is AI-generated: its knob positions and legends are invented. Look at its copper knob caps and
  dark satin body only (euphonia-detail-1.png).
- Pure #000000 parts, and glowing whole pads (DDJ-SZ model).
- The DJM models are 5 to 8% short in depth; the PLX-1000 plinth shading is faceted from mesh reduction.
