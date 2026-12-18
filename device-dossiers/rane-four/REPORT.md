# Rane Four dossier test: what we got and what we could not (2026-12-17)

Full write-up for Eric: https://claude.ai/artifact/MLtYPiRmeQnKiyA2cbqyuY
3D viewer (private): https://claude.ai/artifact/Y4hDMQjg7SDn3b65kvC3yD

Verdict: one device can be taken to full depth. Every control is measured to about 1 mm and a 3D model built only from the dossier lines up with the real photos. The limits are internals and straight side views, which nobody publishes.

## Got
- Manuals: user guide v1.0, v1.2, v1.3; firmware notes 1.5 to 1.8.
- 56 photos (24 maker, 21 retailer, 11 other), including straight-on top, front and rear renders (the top is the maker's own 1,680 px render; front up to 7,600 px wide) and one underside photo. 16 labelled diagrams.
- Full published spec table.
- Top panel: 153 controls with type, position (about 0.6 mm), size (about 1 mm), height (estimate), colour and label. Front 14, rear 20.
- Body: module widths, seams, end caps, bumpers, feet, heights. 14 material entries (12 colours are now estimates, see below).
- Internals: 7 boards and 13 mechanical parts with part numbers; photos of both deck boards, the channel fader board, the crossfader module and the bay under the fader plate.
- Checks: on the maker top render the jogs measure 215.9 and 216.4 mm vs published 215.9 mm, and lit keys and pads sit 0.17 mm (median) and 0.53 mm (p90) from the dossier positions; layout drawn back over the maker top render and the front and rear photos (verification/).

## Not obtainable
- Service manual, schematic, exploded view (not public). No full teardown anywhere, so main board position, wiring, power supply board, bracing and jog bearing are unknown.
- Straight-on side photos. Any 3D model of this unit.
- Published sizes for knobs, keys, pads; exact alloy, paint, plastics.
- Printed Quickstart PDF, user guide v1.1.
- Blocked by bot checks and not bypassed: Sweetwater, B&H, Adorama, Juno, eBay, ManualsLib, Reddit.
- Removed on 2026-12-18 because they were fetched past a block (listed in raw/NOT-FOUND.md): the DJ Kit top render and spec page (429, then one headless load) and two AVL Gear crossfader photos (429). The layout had been measured on the DJ Kit copy of the maker top render; it was re-checked on the maker's own copy (raw/photos-official/rane-top-18ce60.webp, about 0.5 mm per pixel), which agrees, so positions stand with slightly wider tolerances. The 12 colours sampled on the DJ Kit copy are now marked estimates: the maker copy shows the same shades 10 to 30 levels lighter.
- Estimates only: small key heights, knob profiles, foot positions front-to-back (about 5 mm), fader travel.
- Published numbers disagree on depth (402.3 published vs 376.3 top face), height (103.6 vs 107) and power (20 W manual vs 65 W rear print); all recorded in dossier.json.

## 3D model (model/)
Generated from dossier.json in three.js, no downloaded model, no logos. Standalone viewer, not yet in the builder engine. Comparisons with the real photos: model/comparisons/ (top, front, rear, angle, mixer, pads). Top, mixer and pads were remade on 2026-12-18 against the maker top render.
Still different: jog sheen and studs simplified; key glow flatter; end caps and bumpers plain; generic knob profiles; our own screen contents; pad display window about 1.5 mm too tall; nothing inside the case.

## For the other 368 devices
- The method needs one straight-on top render per device (scaled by the published width). Without it the layout is a photo estimate.
- Reusable: SCHEMA.md, the measuring and overlay tools, the model generator.
- Downloads must run on Eric's Mac; the cloud container cannot reach maker or retailer sites.
- No other device has been started. Eric reviews this one first.
