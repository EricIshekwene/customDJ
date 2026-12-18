# 4-channel DJ controller (reloop-mixon-8-pro) dossier: what we got and what we could not (2026-12-18)

Verdict: every visible control is in the dossier. The 144 top controls are placed to about 0.3 mm on the maker's vector drawing
(firmware-update PDF, page 1). The 3D model is built only from the dossier. With cameras solved from the maker's renders and from
two real photos, it lines up with them part for part (0.5 to 3.2 px).

## Got
- Manuals: two instruction-manual revisions (2022, 23 pp; 2024, 44 pp) with numbered top, front and rear drawings (raster), technical
  data and the controls list. Also the firmware-update instructions (page 1 is a vector top-panel drawing), the iPad compatibility
  list, the maker's Highlights Overview, a magazine review PDF, the Serato quickstart and the VirtualDJ layout.
- Pages: maker product page, news article, FAQ, video area, download finder; Serato and VirtualDJ pages. Reviews: bonedo, Digital
  DJ Tips (review and first look), DJ Tech Reviews, Home DJ Studio, MusicalAdvice, Audiofanzine, three Substack posts.
  Retailers: Thomann, Guitar Center, Gear4music.
- 132 saved files: 18 maker renders (Reloop 13, Serato gallery 5, up to 1800 px: top, 3/4, front, back), 32 retailer images (maker
  CGI), 51 other photos (17 bonedo real-unit photos: top, front, side, rear and close-ups; 8 Audiofanzine; 10 Home DJ Studio;
  10 Digital DJ Tips), 4 diagrams, 6 manual files, 21 page texts. 23 more links recorded.
- Published specs: 657 x 391 x 68 mm, 5.7 kg; 12 V / 3 A external supply; dual USB audio interface (24 bit), master, booth and
  input levels; 100 mm pitch fader, 45 mm line faders (bonedo); 16 pads 30 x 30 mm; 2 FX units and 4 FX paddles; jog "149 mm"
  with a 55 mm display (bonedo); Serato DJ Pro and djay Pro; box contents; prices (bonedo, Digital DJ Tips).
- Top panel: 144 controls (left deck 40, mixer 64, right deck 40), each with type, position, size, legend, shift function and
  lit colour. There are 297 printed graphics (label bars, legends, scales, arcs, dotted fields, dividers, 13 rear-edge labels),
  7 wells, the dock slot, 25 screws and 4 brand-mark zones (no logos drawn).
- Front 4 (mic 2 jack, crossfader-curve knob, 3.5 and 6.35 mm phones) and rear 25 (lock slot, master 1 XLR pair, master 2 RCA
  pair, booth jacks, 4 RCA input pairs, 2 phono/line switches, ground terminal, 2 USB-B, USB A/B-C switch, USB-C, power switch,
  DC socket, mic 1 jack), from the manual's raster elevations and photos. The cable hook is drawn as a rear extra. The left and
  right ends are plain.
- Body: top face 657.0 x 374.3 mm and 47.55 mm high. The front and rear outlines (chamfered lower corners, raised middle) come from
  the raster front elevation. Also: a base tray, deck plates and mixer plate with seams, and 4 rubber-strip feet. Materials for
  plates, shell, keys, pads, knobs, faders, jog and display.
- Internals: function level only (12 V supply, dual USB audio interface, touch jogs with displays; jogs not tension adjustable).
- Templates: 44 pickable parts in components.json (9 keys, 3 knobs, 2 encoders, 6 switches, 5 meters, jog, pad, pitch, line and
  cross faders, paddle, 12 sockets, 1 terminal).

## Not obtainable
- No underside view anywhere: the feet's depth positions (y 30 / 344 mm) and depth (12 mm) are estimates. Foot width (30 mm) and
  x positions come from the elevations.
- No straight end views; the ends are modelled plain. There is only one real side photo (bonedo, a low 3/4 view).
- No teardown, service manual, schematic, spare-part photos or FCC ID (no radio). No MIDI chart from the maker.
- No 3D model of this unit (Sketchfab 0 results, GrabCAD none, CGTrader empty). Nothing downloaded.
- Refused and not bypassed: Reverb, Adorama, American Musical, Guitar Center's used listing, Equipboard, Sweetwater, B&H, Music
  Store, Woodbrass, Mixmag, djmag.com, Music-Worx, zZounds.
- Step 0: 0 files removed. No file in raw/ was fetched past a block or through a marketplace API (raw/NOT-FOUND.md).
- Estimates: key, pad and small-knob heights (except the heights from the elevation, see Checks); dimple depth; switch lever
  sizes; lit colours (set by the software).
- Published numbers that disagree (all side by side in dossier.json, none forced):
  - Depth 391 mm is the overall size. The top face is 374.3 mm on the drawing; the crossfader-curve knob reaches y 386.2 and the
    rear sockets add the rest.
  - Jog: "149 mm" (maker, bonedo, Home DJ Studio) matches no drawn circle exactly. The drawing has the rim at 152.7 mm at the panel,
    132.6 mm at its top and the metal platter at 126.3 mm; the raster front gives 148.4 mm at the rim base.
  - Pads 30 mm: the drawn outlines are 29.0 and 30.6 mm. Dock slot 320 mm: the drawn opening is 321.0 mm.
  - Price: EUR 1299 (bonedo table, "knapp 1300 Euro" in its text); $999 / £1099 / €998 (Digital DJ Tips review);
    €1,300 / $1,200 / £1,150 (Digital DJ Tips first look).
- Release year 2022 comes from the batch entry only (tag mem); no saved page states it.

## Checks
- Measuring source: the vector top drawing in `raw/manuals/reloop_mixon8pro_firmware_update_instructions.pdf` page 1, read from
  its paths with PyMuPDF at 1.87623 mm per pt (outer width 350.17 pt = 657 mm). The download run's hint was wrong: the manual's
  page 3 / page 5 drawing is raster (1949 x 1223 px, about 2.97 px/mm). It was used for heights and the faces, not for positions.
  The vector page lacks many straight segments in the lower right deck. That area was mirrored from the left deck, with the
  left-to-right function order kept. It was then checked on the circles, arcs and boxes that remain, and on bonedo and Serato
  photos.
- Scale against published sizes: pitch scale 100.05 vs 100 mm; channel fader travel 45.0 vs 45 mm; pads 29.0 / 30.6 vs 30 mm
  (bracketed); dock opening 321.0 vs 320 mm; height 68.1 vs 68 mm on the raster front. The drawn circles are round (the x and y
  scales agree). The Serato top render and the raster top have the same 1.75 width-to-depth ratio as the vector page.
- Heights from the raster front elevation: top face 47.55 mm; mixer knobs 20.55 mm; FX knobs 17.55 mm; jog rim 13.85 mm (hub 14.45);
  pitch cap 11.15 mm.
- Right-deck order checked on the raster and the bonedo top photo: SLIP left and TIME right, 1/2X left, PARAM 1◀ left, MODE under
  TAP rightmost on both FX units, MIC 2 ON at x 532.05.
- Layout drawn back over the vector drawing (whole panel at 4 px/mm, left deck and mixer at 5 px/mm), the Serato top render and the
  bonedo real top photo (verification/). It sits on the controls in all five.
- Solved cameras (work/cams/, solve_camera.py):
  - Serato top render: 22 points, 0.51 px (about 0.25 mm).
  - Serato 3/4 render: 30 points, 3.23 px (about 1.7 mm).
  - bonedo real top photo: 22 points, 1.38 px (about 0.6 mm). Its focal length reached the search's lower bound (fov 60.9°), so
    the distance is uncertain; the corners are off by 4–6 px.
  - bonedo real front 3/4: 20 points, 2.65 px (about 1.1 mm). Its front corners are off by about 9 px, probably lens distortion.
  No camera has points behind it.

## 3D model (model/)
Generated from dossier.json by the engine plus `model/extra.js` (our own geometry only; no downloaded model; no logos). Page title
"In the style of a 4-channel DJ controller".
- Renders in `model/renders/`: top, front, rear, left, right, hero (2400 x 1500), and close-ups of the jog, pads and mixer.
  No console errors.
- Comparisons in `model/comparisons/`: side by side and 50/50 overlays for each solved camera (cam-maker-top, cam-maker-34,
  cam-real-top, cam-real-34).
- Look chosen: unpowered, as in the real photos. Pads unlit pale grey, meters and LEDs grey, jog screens blank dark glass,
  paddle LEDs dark.
- extra.js adds:
  - a shell extruded from the measured front outline, with the base tray and the top-plate groove; face prints trimmed to that
    outline;
  - flared black jog rims with 18 oval dimples and 18 slots, a gun-metal platter with concentric brushing, a black hub and the
    round screen;
  - smoked keys with light grey frames and corner legends, brushed CUE / PLAY in grey frames, and the angled DECK 3 / 4 keys with
    their polygon openings;
  - horizontal slide switches, the metal ring with ENTER / BROWSE round the browse encoder, black hex screws and the rear cable
    hook.
- Fixed after the comparisons:
  - Jog dimples were bulging bubbles; they are now sunk.
  - The platter was too light silver; it is now darker gun metal.
  - The jog screen showed generic lit content; it is now a blank, less glossy glass (it read white in the top view).
  - Meters and LEDs used dim coloured lenses; they are now grey diffusers.
  - Paddles showed a lit blue strip; it is now dark, and the small LED in the well was added.
  - Slide-switch levers were dark; they are now light grey, as in the photos.
  - Pads were stark white; they are now the pale grey of the unlit pads.

## Still different
- The real front and end faces read mid grey under studio light; ours read near black. The colour is the same, but the lighting
  and finish differ.
- Brand marks on the top and front are only marked as zones, on purpose. The fader caps' maker icon is left out.
- The real jog dimples catch more light and look deeper; the depth is unknown.
- The browse encoder's top on the real unit has a radial metallic pattern; ours is a plain dark knob.
- The real line-fader caps look taller, with a chamfered top edge; ours are flat-topped boxes at the measured 11.5 mm.
- The real left deck plate reads near black with a slight sheen; ours is a flat dark grey.
- The feet's depth positions are estimated (no underside view).
- The right deck's lower area relies on mirroring where the vector page has no straight lines. The photo overlays agree to about
  1 mm.

## Paths
- Dossier and parts: `dossier.json`, `components.json`, `layout-top.csv`; measuring scripts in `tools/`
  (`build_dossier.py` regenerates the dossier).
- Best top comparison: `model/comparisons/overlay-cam-maker-top.jpg` (real photo: `overlay-cam-real-top.jpg`).
- Best 3/4 comparison: `model/comparisons/overlay-cam-maker-34.jpg` (real photo: `compare-cam-real-34.jpg`).
- Hero render: `model/renders/hero.jpg`.
