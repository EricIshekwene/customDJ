# Reloop Ready dossier test: what we got and what we could not (2026-12-18)

Full write-up for Eric: https://claude.ai/artifact/7QtysBVFMJQ3xB92SajJ5n
3D viewer (private): https://claude.ai/artifact/Y4gTniN3bR1P8LzmTkMohU

Verdict: the second device reached the Rane Four bar with no assets from Eric. All 73 controls are placed to about 0.3 mm on the maker's own to-scale drawing (manual page 3, a vector page), and the 3D model built only from the dossier lines up part for part with the maker's renders and a real photo.

## Got
- Manuals: instruction manual (technical data plus the to-scale top, left and right drawings), setup guide, Serato DJ Lite and DJ Pro quickstarts, a distributor user guide.
- Pages: maker product page, FAQ and Buddy-vs-Ready table; Serato and VirtualDJ pages; 4 reviews (bonedo, Crossfader, Digital DJ Tips, The DJ Hookup); 4 retailers (Amazon, Guitar Center, Musician's Friend, Thomann).
- 108 saved files: 13 maker renders (up to 1800 px; top, 3/4, both ends), 47 retailer photos (including an underside photo), 22 other photos, 6 diagrams, 5 manual files, 15 web pages. 21 more links recorded.
- Full published spec table: 325 x 220 x 48 mm, 1.143 kg, USB bus power or 5 V / 2 A, 24 bit / 48 kHz, 45 mm dual-rail faders, 60 mm pitch, software list, box contents, price.
- Top panel: 63 controls with type, position and size measured on the drawing (about 0.3 mm), cap height from the side drawing, legend and lit colour. Left end 4 (lock slot, USB-B, PC/iOS switch, USB-A), right end 6 (RCA R and L, master volume, cue mix, cue volume, 3.5 mm headphones). 21 printed graphics (lines, boxes, legends, recess rings).
- Body: top face 315.0 x 220.0 mm, 324.9 mm with side knobs, 29.0 mm to the top face, 3.5 mm top-plate lip, drafted walls, 4 rubber feet. Materials for housing, knobs, pads, keys and fader caps.
- Internals: function level only (audio interface, iOS host port, capacitive jog, no radio, about 16 underside screws).
- Templates: 26 pickable parts in components.json (9 keys, 3 knobs, 2 encoders, jog, pad, pitch, channel and cross faders, 6 sockets, 1 switch), each with its editable settings.
- Checks: drawing scale matches 4 published sizes (faders 45.1 vs 45 mm, pitch 60.0 vs 60 mm, pads 23.0 vs 23 mm, width 324.9 vs 325 mm). Layout drawn back over the drawing, the maker top render and a real photo (verification/). Pad centres found in a real photo: 16 of 16, mean error 0.70 mm, worst 1.47 mm (verification/pad-check-real-photo.json).

## Not obtainable
- No teardown, service manual, schematic, spare parts or iFixit guide. No FCC ID (wired USB, supplier's declaration only), so no FCC internal photos.
- No 3D model of this unit (Sketchfab, GrabCAD, Thingiverse, CGTrader, TurboSquid; Printables showed a bot check).
- No MIDI implementation chart and no firmware notes.
- No straight-on front or rear view; both faces are plain and the manual's side drawings cover their shape.
- Blocked by bot checks and not bypassed: Sweetwater, B&H, Juno, Bax, Adorama, Music Store, Best Buy.
- Removed on 2026-12-18 because they were fetched past a block (listed in raw/NOT-FOUND.md): 33 files from Woodbrass (11), Reverb (9), zZounds (8) and DJ Kit (5). None of them was the source of a value, a camera or a comparison, so nothing had to be redone.
- Estimates only: pitch fader cap height (11 mm), knob grip rib count, feet width and positions (about 1.5 mm), lit colours (set by software).
- Published numbers disagree; all recorded in dossier.json:
  - width 325 mm is the 315.0 mm body plus 9.9 mm side knobs (settled by the drawing);
  - pads 23 / 24 / 25 mm (drawing: 23.0, settled);
  - jog 90 mm (maker table) vs 95.0 mm at the panel and 88.3 mm flat top (drawing); the first run's "about 100 mm" from bonedo is not in the saved page;
  - height 48 mm published vs 45.7 mm on the drawing (29.0 mm top face plus 16.7 mm caps);
  - weight 1.143 / 1.14 / 1.2 / 1.1 kg. The first run's 1.4 kg (bonedo) is not in the saved page and was dropped.

## 3D model (model/)
Generated from dossier.json in three.js, no downloaded model, no logos. Standalone viewer, not yet in the builder engine. Renders in model/renders/; comparisons with the maker renders and real photos in model/comparisons/ (top, 3/4, right end, left end, mixer, pads), with 50/50 overlays from cameras solved by OpenCV solvePnP (7.7, 4.2 and 1.0 px).
Still different: pad glow flat (the real pads glow brighter in the middle); crossfader cap darker than the real, almost metallic one; jog centre logo and brand marks left out on purpose; pitch cap height and knob ribs estimated; overall height 45.7 vs 48 mm. The maker's CGI shows a newer logo and swaps the VINYL and KEY LOCK icons; the real unit and the manual agree, so the model follows them.

## For the other devices
- Look for the manual's dimension drawing first. A vector page gives every control to about 0.3 mm by reading its paths (tools/measure/). Fall back to a straight-on top render (the Rane Four method, about 1 mm).
- Prove likeness with overlays: solve the photo's camera from known control positions, render from it, blend 50/50 (tools/make_compare.py).
- The template builder (../build_components.py) is shared. The Ready added options to existing part types; the Rane Four's 48 template ids did not change.
- Textures traced from the manual (model/assets, work/) stay private like the manual itself. tools/make_textures.py rebuilds them from raw/.
- Downloads ran on Eric's Mac (first run); the cloud container cannot reach maker or retailer sites.
- No other device has been started. Eric reviews this one first.
