# Rane Four dossier test: what we got and what we could not (2026-12-17)

Full write-up for Eric: https://claude.ai/artifact/MLtYPiRmeQnKiyA2cbqyuY
3D viewer (private): https://claude.ai/artifact/Y4hDMQjg7SDn3b65kvC3yD

Verdict: one device can be taken to full depth. Every control is measured to about 1 mm and a 3D model built only from the dossier lines up with the real photos. The limits are internals and straight side views, which nobody publishes.

## Got
- Manuals: user guide v1.0, v1.2, v1.3; firmware notes 1.5 to 1.8.
- 57 photos (24 maker, 22 retailer, 11 other), including straight-on top, front and rear renders up to 7,600 px wide and one underside photo. 16 labelled diagrams.
- Full published spec table.
- Top panel: 153 controls with type, position (about 0.5 mm), size (about 0.7 mm), height (estimate), colour and label. Front 14, rear 20.
- Body: module widths, seams, end caps, bumpers, feet, heights. 14 material entries.
- Internals: 7 boards and 13 mechanical parts with part numbers; photos of both deck boards, the channel fader board, the crossfader module and the bay under the fader plate.
- Checks: jog measures 216.4 mm vs published 215.9 mm; layout drawn back over top, front and rear photos (verification/).

## Not obtainable
- Service manual, schematic, exploded view (not public). No full teardown anywhere, so main board position, wiring, power supply board, bracing and jog bearing are unknown.
- Straight-on side photos. Any 3D model of this unit.
- Published sizes for knobs, keys, pads; exact alloy, paint, plastics.
- Printed Quickstart PDF, user guide v1.1.
- Blocked by bot checks and not bypassed: Sweetwater, B&H, Adorama, Juno, eBay, ManualsLib, Reddit.
- Estimates only: small key heights, knob profiles, foot positions front-to-back (about 5 mm), fader travel.
- Published numbers disagree on depth (402.3 published vs 376.3 top face), height (103.6 vs 107) and power (20 W manual vs 65 W rear print); all recorded in dossier.json.

## 3D model (model/)
Generated from dossier.json in three.js, no downloaded model, no logos. Standalone viewer, not yet in the builder engine. Comparisons with the real photos: model/comparisons/ (top, front, rear, angle, mixer, pads).
Still different: jog sheen and studs simplified; key glow flatter; end caps and bumpers plain; generic knob profiles; our own screen contents; pad display window about 1.5 mm too tall; nothing inside the case.

## For the other 368 devices
- The method needs one straight-on top render per device (scaled by the published width). Without it the layout is a photo estimate.
- Reusable: SCHEMA.md, the measuring and overlay tools, the model generator.
- Downloads must run on Eric's Mac; the cloud container cannot reach maker or retailer sites.
- No other device has been started. Eric reviews this one first.
