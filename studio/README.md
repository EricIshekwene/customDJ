# Performer Studio V2

> This guide covers the archived Performer V2 workflow. Start with [CustomDJ V3](../README.md) or the [V3 handoff](../docs/V3-HANDOFF.md) for the current builder.

Run Open Studio V2.command on this Mac to launch the local editor. The V2 branch is `performer-v2`. V1 stays on performer-studio at b2dc5d0. The earlier CustomDJ project and Claude models are separate. Browser designs use a new local storage key. The JSON recipe is still version 1 so old designs can be imported.

## Navigation

- Use **Find part** or press **/**. Type “rear XLR”, “crossfader” or “jog display”. Use arrows and Return to jump. Back or Escape restores the view. F frames the whole layout.
- Drag the orientation cube or click a face. The seven buttons below the stage include both ends, the underside and the angled overview. Focus view hides the editor.
- Two fingers orbit by default. Pinch over a part to zoom toward it. Shift-drag pans. Open **?** to set two-finger scroll to pan or zoom and adjust the speed. Option-drag orbits even over live controls. Arrows orbit, Shift with arrows pans and + or − zooms.
- In Play, press **I** or select **Inspect** to keep the 3D controls still while looking around. Find part enables Inspect in Play. The sidebar remains usable. Turn Inspect off to play the hardware. Design pauses the decks. Switching modes preserves ordinary camera views. Entering Play closes an exploded assembly.
- In Design, select a platter to open Jog display or Platter layers. Explode with a platter selected focuses on its stack. Explode from the overview separates the whole controller.
- Direct local links after the editor URL include `#display/A`, `#layers/B`, `#part/rear.main_xlr_l`, `#view/left`, `#navigation`, `#compare`, `#claude` and `#build`. Part links respect the current layout. The views use the same named part IDs an agent can find in model/templates.json.

## Design and playback

- Choose one of four quick layouts or open More layouts for all 11 combinations. The additional housings and rear ports are original modular concepts. They do not describe a detachable production unit.
- The library exposes 50 Performer templates across 191 control locations. Select a location, choose a finish and optionally match the other instances. The eight top knob profiles can be exchanged. Other controls have finish options or inspection only. The displayed footprints come from drawing outlines, some of which include the surrounding bezel or mounting opening, and swaps have no mechanical clearance guarantee.
- Changes stay in this browser. Export saves the visible pose and layout as GLB, the view as PNG or an editable design as JSON. The custom GLB uses demo screens. It omits audio, animation, the floor and the editor. PNG shows whatever is on the displays. The full hardware files in the second section always represent the original design.
- Play starts with two generated demo tracks. Each deck accepts local audio through Web Audio. Select a tempo to set the original BPM, click or drag the overview to seek, Shift-click Cue to store a position, tap Cue to return and use Sync to match speed. The display, elapsed time and meter levels follow the audio engine. Selecting Design pauses the decks.
- On the model, Start/Stop, Cue, range, tempo, bend, sync, pads, beat jump, loops, jogs, trim, EQ, filters, the inner two channel faders, crossfader and master have playback behavior. The two virtual audio decks stay available even with a single hardware module. Grabbing a record interrupts the transport. Scratch preview uses short PCM segments, including reversed samples, and releases back to the prior play state. Loaded tracks use approximate tempo detection. Hot cues default to eighths of the track.
- The other two channels, routing, mic inputs, DVS, stems and hardware effects are visual. The project does not emulate the device firmware. The mixer screen has a custom functional readout. The LCD and pad graphics are original. No logos are reproduced.


## How it was built

V2 develops the V1 Blender, CadQuery and Three.js pipeline. It retains the independent V1 center survey, template IDs, print logic and visual references. Model/reference.json and nominal descriptions in templates.json preserve the older inventory. V2 adds outline measurements from the guide, revised profiles and separate geometry for the lens, aperture and rear connectors. Profile overrides live in model/common.py. All geometry is generated locally. The V1 and Claude comparison images are previous renders. The six working images in the progress gallery show earlier trials and include the first lens with excessive glare.

The Blender master has an eight-second assembly animation at 30 frames per second. The browser runs its own assembly motion, screen textures and transport. No brand graphics or private source photos ship in these files. The studio includes no ordering or pricing logic.

See V2-CHECKS.md for the measurement results, sources and remaining limitations.

## Rebuild

Use Node 22, Python 3.13 and separate Python environments for the CAD and Blender packages. Run these commands from studio inside the source tree. The included companion directory contains the seven comparison renders. The scripts default to .build for intermediate files and dist/StudioV2 for the local app.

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

The preview step requires ffmpeg with libx264. Skip it for the web editor. Open http://127.0.0.1:5387/StudioV2/ or append #compare for the two models or #build for the progress gallery. The engine has no network dependency after build. The renders in assets/v2 are the actual intermediate stages and are not regenerated by the final code.
