# CustomDJ · Builder V3

Design a DJ controller in 3D. Take the platters from one deck, the transport buttons from another and a mixer you like. Fit them into one case, then load a track and try the controls.

**[Get the V3 source](https://github.com/EricIshekwene/customDJ/tree/customdj-v3/studio)** · [Build your first controller](#build-one-preset-on-macos) · [Watch the videos](#watch-the-hardware-move) · [Review results](#coverage-and-limitations)

![CustomDJ V3 in Design mode with the 227-part Studio Mix controller and the component panel open](docs/media/v3-design.png)

**Studio Mix** combines Rane Performer platters, DDJ-FLX4 transport buttons, a DJM-S11 mixer and two CDJ-3000 displays. The editor lets you change any of its 227 parts.

## Pick a part from a real layout

| Choose a device | Inspect the part |
| --- | --- |
| ![Top view of the DDJ-FLX4 in the V3 part picker](docs/media/v3-pick.png) | ![The selected FLX4 cue button with its dimensions and the Save part and Add part buttons](docs/media/v3-cue.png) |
| Open **Add a part → Pick on model**. Select a control on the deck or find it by name. | Double-click to zoom in. Check the dimensions, then add the part or save it for later. |

## See how the pieces fit

| Highline · assembled | Highline · exploded |
| --- | --- |
| ![Two CDJ-3000 players flanking a DJM-A7 on a shared green faceplate](docs/media/v3-highline.png) | ![The controls, faceplate, side panels and case separated in the V3 editor](docs/media/v3-assembly.png) |

Highline puts two CDJ-3000s and a DJM-A7 into one case. Choose **Whole panel** in **Combine** to carry over the connections. Use **Explode** to see how the controls sit above the plate and **Checks** to find clashes.

## Try the controls

![Studio Mix in Play mode with two waveforms, pitch controls, cue points and deck selectors](docs/media/v3-play.png)

Switch to **Play** and load a local track. The waveform follows the audio. Test the assigned controls across four decks, then save the editable design as JSON or export the assembled model as a GLB. Some controls are visual only.

## Watch the hardware move

These 6.5-second Blender clips follow the same route across the pads, jog displays and faders. Select a preview for the 720p video.

| [Rane Performer · MP4](docs/media/performer.mp4) | [Rane Four · MP4](docs/media/four.mp4) |
| --- | --- |
| [![Rane Performer with a motorized platter rotating around the display](docs/media/performer.gif)](docs/media/performer.mp4) | [![Rane Four with a passive jog wheel and smaller center display](docs/media/four.gif)](docs/media/four.mp4) |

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

[Maintainer handoff](docs/V3-HANDOFF.md) · [V3 plan](studio/V3-PLAN.md) · [Geometry factory](studio/factory/README.md)
