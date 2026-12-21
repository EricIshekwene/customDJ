# CustomDJ

Design a DJ controller in 3D. Pick a part directly from a deck, fit it into a new case, then load a track and try the controls.

![Studio Mix with two raised displays, motorized platters and a central battle mixer](docs/media/studio-mix-hero.jpg)

**Studio Mix** pairs Rane Performer decks with DDJ-FLX4 transport buttons, a DJM-S11 mixer and two CDJ-3000 displays. [See the empty case](docs/media/studio-mix-shell.jpg) or [build a first preset](#build-one-preset-on-macos).

## Watch the hardware move

These two Blender clips follow the same camera path across the pads, jog displays and mixer. Each runs for 6.5 seconds at 24 fps. Click a preview for the 720p video.

| [Rane Performer · MP4](docs/media/performer.mp4) | [Rane Four · MP4](docs/media/four.mp4) |
| --- | --- |
| [![Performer pads, spinning platter and mixer faders](docs/media/performer.gif)](docs/media/performer.mp4) | [![Four transport, touch jog and mixer faders](docs/media/four.gif)](docs/media/four.mp4) |
| The motorized platter turns at 33⅓ rpm around the display. | The passive jog has a grooved face and a smaller display. |

## Build from parts

| Highline · 254 parts | Afterhours · 120 parts |
| --- | --- |
| ![Highline with two players and a central mixer on a green brushed panel](docs/media/highline-hero.jpg) | ![Afterhours with compact decks and orange mixer accents](docs/media/afterhours-hero.jpg) |
| Two CDJ-3000s flank a DJM-A7. The [rear view](docs/media/highline-back.jpg) shows how the connections fit. | Two DDJ-FLX4 deck sections surround a DJM-450. The connectors come from a DJM-250MK2. |

1. In **Design**, choose **Add a part** or select a control and choose **Swap part**. Open **Pick on model**.
2. Click a mounted part. Double-click to zoom in, use **Fit** to pull back, or switch to the rear view to find a connector. **Save part** keeps a favorite in this browser.
3. Use **A + B** for paired edits. To bring over a complete device with its connections, choose **Combine** and **Whole panel** for each source.
4. Open **Checks** to find conflicts. Switch to **Play** and load audio to test the assigned controls. The player supports four decks. Some controls are visual only.
5. Save the editable design as JSON or export an assembled GLB. The full local build also offers standalone players and STEP studies for checking panel layouts.

## Inspect the details

The lettering is part of each moving surface. The close-ups show what to check when changing a cap, swapping a part or exporting the assembly.

| Transport height | Curved keys | Mixer labels |
| --- | --- | --- |
| ![Low-profile DDJ-FLX10 cue and play buttons with light rings](docs/media/ddj-flx10-keys.jpg) | ![Vocal, drums and instrument lettering follows the three colored keys](docs/media/ddj-flx10-sectors.jpg) | ![A single PART ISO legend below the channel cue key](docs/media/ddj-flx10-iso.jpg) |
| [Compare the FLX4](docs/media/ddj-flx4-angle.jpg) | [Inspect the jog display](docs/media/ddj-flx10-wheel.jpg) | [Read the review checklist](studio/AGENTS.md) |

## Build one preset on macOS

The repository contains the source and measured layouts. The full 5.8 GB review site is generated locally. **Build the geometry before packing the site.** The packer can finish with zero models if the geometry is missing.

Use Node 22, Python 3.13 and the macOS supplemental fonts. From the repository root, create the two Python environments once.

```bash
cd studio
npm ci
npm test
python3.13 -m venv .build/cad
python3.13 -m venv .build/bp
.build/cad/bin/python -m pip install cadquery==2.8.0 numpy==2.5.5
.build/bp/bin/python -m pip install bpy==5.3.1 Pillow==13.0.0 numpy==2.5.5
```

From `studio/`, build the FLX4 and start the local server.

```bash
export SCR="$PWD/.build/v3" OUT="$PWD/dist"
export CAD="$PWD/.build/cad/bin/python" BP="$PWD/.build/bp/bin/python"
export FACTORY_OUT="$SCR/factory" CAD_PYTHON="$CAD"
bash factory/build.sh ddj-flx4
npm run build:v3
npm run serve:v3
```

Open [the local FLX4 preset](http://127.0.0.1:5393/#preset/ddj-flx4). This small build includes one instrument. The full review gallery, donor maps and hybrid examples require the [prepared workspace](docs/V3-HANDOFF.md#open-the-full-build).

## Coverage and limitations

The full V3 build has **85 measured presets**, **9 custom assemblies** and **9,673 selectable source parts** across 3,303 templates. Another 271 editable studies use substitute parts. Twelve entries have reference information only.

The review covers 11,491 installed parts across 94 assemblies. **246 of 257 reference views passed.** [Eleven views still need work](docs/V3-HANDOFF.md#open-reference-checks). Visual checks and CAD studies cannot establish manufacturing tolerances or electrical compatibility.

[Maintainer handoff](docs/V3-HANDOFF.md) · [V3 plan](studio/V3-PLAN.md) · [Geometry factory](studio/factory/README.md) · [Original editor](docs/ORIGINAL-BUILDER.md) · [Performer V2](studio/README.md)
