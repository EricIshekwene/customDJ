# DDJ-FLX6 dossier: what we got and what we could not (2026-12-18)

Device id `ddj-flx6`: 4-channel, 2-deck DJ controller with an on-jog display (maker news 17 November 2020; the batch list says 2021). Its successor, the DDJ-FLX6-GT, uses the same layout, and there is also a white DDJ-FLX6-W. Both are recorded in `identity.variants`.
Verdict: every visible control on the top (108) is placed from the maker's vector drawing (quick start DRH1607A p.3), scaled by the published width. The rear (8) and front (5) come from the maker's straight-on rear and front renders and agree with the drawing's protrusions to 0.1 mm. The 3D model is built only from dossier.json. From its cameras it lines up part for part with the maker's top render, the maker's 3/4 render and a real photo.

## Got
- Manuals and drawings:
  - Operating instructions DRI1673B (EN, 122 pp.), the Chinese DRI1681B and the quick start DRH1607A (multi-language, GT edition).
  - Hardware diagrams for rekordbox, Serato, Traktor and VirtualDJ, the MIDI message list, and firmware notes.
  - The quick start p.3 top drawing is fully vector (6913 paths). It is the measuring source.
  - Manual p.8 (the hinted top drawing) mixes in raster patches, so it was not used for measuring.
  - Manual p.9 is the Browser section, not front/rear. The rear is on p.25 and the front on p.26.
- Pages and photos:
  - 184 saved files and 25 links are used (`raw/sources.json`, 209 entries after Step 0).
  - Maker product pages (black, W and GT), the launch news, reviews (bonedo, Digital DJ Tips, DJ TechTools, Crossfader, DJ LIFE, DJGear2K, Recordcase, Mixmag, Product London, Engadget) and Serato/VirtualDJ partner pages.
  - The maker's 3300 px press renders: top, 3/4, front-angle, front and rear.
  - Real-unit photos from bonedo (17 at 2032 px).
- Removed on 2026-12-18 because they were fetched past a block (listed in raw/NOT-FOUND.md): 80 files. By site: Reverb (18), AlphaTheta help centre (15), Guitar Center (8), zZounds (7), Vintage King (6), Rubadub (6), Selfridges (5), Coolblue (3), AVL Gear (3), Equipboard (2), Long & McQuade (2), and one each from MusicRadar, the DJTT store, Music Arts, RenderHub and Thomann. None of them is used.
- Published specs: 676.0 x 345.7 x 68.7 mm and 3.8 kg (manual p.116, product page), USB bus power 5 V 500 mA, audio figures, the I/O list, software support and prices.
  - The maker gives no jog size, only "same size as the CDJ-3000". Two reviews (bonedo and DJGear2K) give 206 mm, tagged `3p`.
- Top panel: 108 controls (deck_left 29, deck_right 29, mixer 41, fx_column 9).
  - By type: 52 buttons, 25 knobs, 16 pads, 4 LED meters, 4 channel faders, 2 jogs, 2 tempo faders, 1 encoder, 1 slide switch and 1 crossfader.
  - Position and size are tagged `drw` for all 108.
  - Height is `photo` for 97, read from the silhouettes on the front and rear renders at 4.44 px/mm. It is `est` for 11: the faders, whose caps are hidden behind the knobs; the meters; and the DECK 4/SAMPLER switch.
  - 300 prints: 180 legends, 32 frames, 28 boxes, 28 lines, 14 line sets (fader and tempo scales), 6 arcs, 5 recess rings, 3 gloss fills (the FX column and the two merge FX pods) and 4 `brand_mark` zones that are not drawn.
- Rear: 8 controls, tagged `photo`:
  - MASTER and BOOTH RCA pairs;
  - the MIC ATT knob;
  - the gold 1/4" MIC jack;
  - USB-B;
  - the Kensington slot.
  - Also 26 prints: legends, recess plates, screws, icons and 2 brand marks.
- Front: 5 controls, tagged `photo`: the gold 1/4" and 3.5 mm headphone jacks and the LEVEL, MIX and MIC LEVEL knobs. Also 22 prints: headings with rules, scales and dots, an icon and 2 brand marks.
- Ends: plain (photos).
- Body:
  - Top face 676 x 333.18 mm, 49.7 mm above the desk, corner radius 4.3 mm (photo).
  - Three top plates: decks #2d2d32, mixer #1b1b1e and a near-black FX column. The seam is at x 243.77.
  - The base slopes inward. End faces are vertical to 20.4 mm, then chamfer to a 34.5 mm inset. Front and rear faces are vertical to 10.2 mm, then a dark band slopes to the base.
  - Feet: 40 x 20 x 2.4 mm. Their x positions come from the renders; their depth and y positions are `est`.
- Templates: 36 in components.json: button 18, socket 6, knob 4, and one each of jog_wheel, performance_pad, pitch_fader, encoder, switch, led_meter, channel_fader and crossfader.
- Internals: function level only. The AVL Gear service-part pages were removed in Step 0. They only had placeholder images anyway.

## Not obtainable
- No side (end) elevation and no underside photo or render anywhere: maker, partners, reviews or the kept listings. The end chamfer comes from the front and rear render silhouettes and the bonedo 3/4 photos. The feet depth and y positions, screws and label are unknown.
- No teardown, service manual, schematic or FCC internal photos. The unit has no radio.
- No usable 3D model. One Sketchfab model (not downloadable) and one paid RenderHub model (its page was removed in Step 0) are recorded as links only. Nothing was downloaded or traced.
- Not published:
  - Fader lengths. The drawing gives the slots: channel 45.74 mm, crossfader 46.48 mm and tempo 66.66 mm. The bonedo "40 mm line fader" figure from the download notes is not in the saved page text, so it was dropped.
  - Control heights. These were read from the renders.
  - The jog diameter. The maker gives no figure; reviews give 206 mm and the drawing gives 206.65 mm.
- Published figures that disagree (all recorded side by side in dossier.json):
  - Size: 676.0 x 345.7 x 68.7 mm (maker), 68 x 35 x 6.9 cm (bonedo), 676 x 346 x 69 mm (Recordcase).
  - Year: maker news 17 Nov 2020; the batch list says 2021.
  - Front knob width: 12.81 mm in the drawing (protrusion) against 16.0 mm with the skirt on the front render.
- Estimates: 11 control heights, the feet depth and y positions, the front/rear base band inset (7.8 mm, as on the DDJ-FLX10), and the lit colours. Lit colours follow the maker render; the real photos show the unit unpowered.

## Checks
- Scale: the drawing body is 455.353 pt, set to the published 676 mm (1.484562 mm/pt). Against the other figures:
  - Depth: 345.53 mm, from the rear jacks to the front knobs, against 345.7 mm published (-0.05 %).
  - Jog: 206.65 x 206.51 mm (round to 0.07 %) against 206 mm in two reviews (+0.3 %).
  - Maker top render (3300 px, body 3000 px = 676 mm, 4.4379 px/mm): the top face is 333.94 mm deep against 333.18 mm (+0.23 %), and the controls sit within 0.5 mm.
  - Front and rear renders: knob tops at 68.2 to 68.5 mm against the published 68.7 mm (-0.4 %).
  - Rear socket x from the drawing agrees with the rear render to 0.1 mm.
  - The right deck repeats the left deck at +426.70 to +426.80 mm, so one offset (+426.77 mm) is used.
  - Pad height is 2.0 mm (front render, z 49.7 to 51.6).
- The quick start is the GT edition. Its drawing was checked against the DDJ-FLX6's own top render: every control is within 0.5 mm, as the maker's "same layout" note says.
- Artwork against photos: the real photo bonedo_07 shows the maker logo printed on the top face along the left edge, not on the end face. The maker 3/4 render shows the same along the right edge. Both are recorded as `brand_mark` zones.
- The layout is drawn back over:
  - the measuring source (`verification/overlay-quickstart-p3-drawing.jpg`);
  - the maker top render (`verification/overlay-maker-top-render.jpg`);
  - the Serato top-down render (`verification/overlay-serato-top-render.jpg`).

  The outlines sit on every control. These files are private because they contain maker images.
- Cameras (`work/cam-*.json`; the 3/4 and photo cameras were solved with ../tools/solve_camera.py, and every point is in front of the camera):

  | camera | points | reprojection |
  |---|---|---|
  | maker top render (3300 px) | orthographic, scale and offset only; body edges within 1 px; 43 round controls matched by circle fit | 1.43 px = 0.32 mm mean, 1.08 mm max |
  | maker 3/4 render (3300 x 2035, solved at 1600 px) | 21 controls | 2.53 px mean (max 5.67), about 1.35 mm |
  | real photo, bonedo 07 (2032 x 1219, solved at 1600 px) | 21 controls | 2.47 px mean (max 6.30) |
  | maker front render | orthographic, framed on the silhouette | 2.15 px/mm |

## 3D model (model/)
- `model/index.html` is built with the shared engine plus `model/extra.js` (extend hook). The page title is "In the style of a 4-channel DJ controller". It has no logos or brand names, and no console errors.
- Renders in `model/renders/`: top, front, rear, left, right, hero (dpr 2), and close-ups `closeup-jog`, `closeup-pads` and `closeup-mixer`.
- Comparisons (private): `model/comparisons/` has compare-* and 50/50 overlay-* files for the top, 3/4, real photo and front.
- What `extra.js` draws:
  1. The chamfered base, replacing the engine box, with separate end and front/rear insets and a dark lower band.
  2. Jog:
     - A cone rim from the drawing's profile.
     - 24 finger pockets at a 15° pitch (outlines from the drawing) as cone-following patches with a dark cavity and a lit wall.
     - A gloss platter, a bright bevel ring, and our own idle graphic on the centre display.
  3. Pads: dark tops, so only the edge glows.
  4. CUE and PLAY: a spun dark face with text or icon and a metal ring.
  5. Fader caps: a silver band.
  6. Gloss FX column and merge FX pods.
  7. Gold rings on the 1/4" jacks.
  8. Front and rear face prints: text, rules, dots, icons, arcs, recess plates and screws.
  9. A rear fill light.
- Fixed after looking at the comparisons:
  - The jog platter and rim lathes faced downward and were culled. The deck plate showed through as a grey platter. The profiles are now reversed, and the platter and rim render black, as on the maker render (top-view median 6 against 6).
  - Colours set against the maker top render medians, maker against ours:
    - deck 62 against 62;
    - mixer 40 against 41 to 43;
    - FX column 10 against 14;
    - pads 13 against 6.
  - Near-black parts use a weaker specular, because the room environment adds a grey floor.
  - Centre display darkened, with ticks fading from the top left as on the render.
  - Merge FX knob made pointerless.
  - 1/4" jacks gold.
  - CUE ring darkened.
  - Pocket light wall moved to the inner side and thinned.
  - Logo zones moved from the end face to the top edges.
  - Pad height set from the front render (2.0 mm).

## Still different
- Legends use the engine's condensed bold face; the maker prints a plain sans.
- Finger pockets are textured patches on the cone, not cut recesses. They lack the bright, sharp inner-wall highlights of the maker render and the real photo.
- Pad sides glow blue in the front view; on the maker front render they are grey.
- The platter is gloss black, as on the maker render. On the real unit (bonedo) it reads as lighter satin grey.
- The CUE and PLAY rings are a little lighter than the maker's. Knob knurling is simplified.
- Feet and underside are estimated.
- The unit is shown lit, as on the maker renders. The real photos show it unpowered, with grey pads and white keys.
- Brand marks are not drawn, on purpose: top-edge maker logos, the model name, the mixer logo, the front software logos and the rear logos.

## For the engine (what extra.js had to add)
- A base-chamfer option with separate end and front/rear insets (`body.measured.base_chamfer_mm.profile_z_inset_xy`). With `skip_face_prints`, face prints also need dots, icons, arcs, recess circles and plates.
- Jog:
  - a cone rim (`profile_rh`);
  - finger pockets (`pockets`, with `r_range`, pitch and `cavity_scale`);
  - an edge ring with a bright band;
  - a centre idle graphic (`centre_print`: tick ring with fade, marker, dashed rings, hub).
- Pads: a dark `top` with only the edge lit.
- Round keys: `bezel_ring` and `cap_face` (text or icon on a spun face).
- Fader cap bands.
- A per-print finish (gloss) for `printed_fill`.
- A `gold` socket style.
- A low-specular option for near-black materials; envMapIntensity is ignored.
- A note for extend authors: three's LatheGeometry faces (dy, -dr), so a top profile given from the axis outward is back-facing. The engine could offer a lathe helper that orients itself.
- Known bugs avoided: `sublabel_tag: true` prints "true"; horizontal meters (one-column vertical meters used); `body.front_fascia` is dropped (`body.engine` used); knob `dots: 0` still draws ticks.

## Files
- Public: `dossier.json`, `components.json`, `layout-top.csv`, `REPORT.md`, `model/index.html`, `model/extra.js`, `model/renders/`.
- Private: `raw/`, `work/`, `verification/` (overlays on maker images), `model/comparisons/`.
- Generator: `tools/build_dossier.py`. Rerun it with `python3 -I tools/build_dossier.py raw/sources.json .`; helpers are `tools/qs3.py` and `tools/words.py`.
