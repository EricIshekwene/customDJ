# Performer Studio

This local branch rebuilds one reference controller and a small maker from the same articulated geometry. It runs separately from the existing CustomDJ app. The previous local snapshot is 321ab24 on local-test. This branch does not publish anything.

## Use

Run Open Studio.command from the delivered folder on this Mac. Design opens the full unit. Drag the background to orbit, shift-drag to pan, use the wheel or pinch to zoom and select a part to inspect it. Select Explode to separate the layers. Use Fit or Esc to return.

- Choose one of four quick layouts or open More layouts for all 11 combinations. The additional housings and rear ports are original modular concepts. They do not describe a detachable production unit.
- The library exposes 50 Performer templates across 191 control locations. Select a location, choose a finish and optionally match the other instances. The eight top knob profiles can be exchanged. Other controls have finish options or inspection only. The dimensions shown are nominal, and swaps have no mechanical clearance guarantee.
- Changes stay in this browser. Export saves the visible pose and layout as GLB, the view as PNG or an editable design as JSON. The custom GLB uses demo screens. It omits audio, animation, the floor and the editor. PNG shows whatever is on the displays. The full hardware files in the second section always represent the original design.
- Play starts with two generated demo tracks. Each deck accepts local audio through Web Audio. Select a tempo to set the original BPM, click or drag the overview to seek, Shift-click Cue to store a position, tap Cue to return and use Sync to match speed. The display, elapsed time and meter levels follow the audio engine. Selecting Design pauses the decks.
- On the model, Start/Stop, Cue, range, tempo, bend, sync, pads, beat jump, loops, jogs, trim, EQ, filters, the inner two channel faders, crossfader and master have playback behavior. The two virtual audio decks stay available even with a single hardware module. Scratch uses short audio slices while paused and live seeking while playing. Loaded tracks use approximate tempo detection. Hot cues default to eighths of the track.
- The other two channels, routing, mic inputs, DVS, stems and hardware effects are visual. The project does not emulate the device firmware. The mixer screen has a custom functional readout. The LCD and pad graphics are original. No logos are reproduced.

## What was built

The four user guide vector views were measured from scratch for all control centers. The 783.3 mm face width, 376.9 mm depth, earlier part inventory, many control sizes, print descriptions, styles and labels come from the existing project. The old Three.js device meshes and downloaded models were never imported. The print generator evolves our earlier code. The comparison uses seven existing Claude renders without photos or overlays.

CadQuery makes the 15 main enclosure solids, through openings, slots and the three alternative trays. Blender builds the separate turned and moulded parts, strobe studs, grip ribs, plate graphics, display surfaces, hardware and sockets. Blender Cycles makes the stills. The master has an eight-second 30 fps timeline. The four-second preview samples that motion at twice speed. The GLB is articulated with local joints. The new browser editor handles ray picking, materials, assembly motion, deck controls, live display textures and audio. It uses Three.js for rendering.

These are visual prototypes. Measurements at specific locations are not manufacturing tolerances. Surface roughness, coating, record radius, panel thicknesses, most heights, lens and lighting remain inferred. Browser lighting differs from Cycles. No internal electronics or exact motor mechanism are claimed. Pricing, build rules, validation and the other device families remain in the original project.

See model/MEASUREMENTS.md and model/TWIN_CHECKS.md for the independent center survey, the control checks and the remaining errors. Private manuals and photos are only needed to repeat the reference measurements.

## Rebuild

Use Node 22, Python 3.13 and separate Python environments for the CAD and Blender packages. Run these commands from studio inside the source tree. The included companion directory contains the seven comparison renders. The scripts default to .build for intermediate files and dist/Studio for the local app.

```sh
npm ci
python3.13 -m venv .build/cad
python3.13 -m venv .build/bp
.build/cad/bin/python -m pip install cadquery==2.8.0
.build/bp/bin/python -m pip install bpy==5.3.1 Pillow==13.0.0
npm test
npm run model
npm run build
bash preview.sh
python3 -m http.server 5387 --bind 127.0.0.1 --directory dist
```

The preview step requires ffmpeg with libx264. Skip it for the web editor. Open http://127.0.0.1:5387/Studio/ or append #compare for the two models or #build for the progress gallery. The engine has no network dependency after build. The renders in assets/history are the actual intermediate stages and are not regenerated by the final code.
