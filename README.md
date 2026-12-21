# CustomDJ · Builder V3

Design a DJ controller in 3D. Take the platters from one deck, the transport buttons from another and a mixer you like. Fit them into one case, then load a track and try the controls.

**[Get the V3 source](https://github.com/EricIshekwene/customDJ/tree/customdj-v3/studio)** · [Build your first controller](https://github.com/EricIshekwene/customDJ/blob/customdj-v3/README.md#build-one-preset-on-macos) · [Watch the videos](#watch-the-hardware-move) · [Review results](https://github.com/EricIshekwene/customDJ/blob/customdj-v3/docs/V3-HANDOFF.md#review-baseline)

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

## Run V3 locally

The current builder lives in **[customdj-v3](https://github.com/EricIshekwene/customDJ/tree/customdj-v3)**. The default branch still contains the original editor in `app/`. Clone the V3 branch to get the editor shown above.

```bash
git clone --branch customdj-v3 https://github.com/EricIshekwene/customDJ.git customdj-v3
cd customdj-v3
```

Follow the [macOS setup guide](https://github.com/EricIshekwene/customDJ/blob/customdj-v3/README.md#build-one-preset-on-macos) to build the FLX4 from its measured layout. The full review site and its models are generated locally.

## What has been checked

The full build includes **85 measured presets**, **9 custom assemblies** and **9,673 selectable source parts**. The review covers 11,491 installed parts across those 94 assemblies. Of 257 reference views, 246 passed. [See the 11 remaining mismatches](https://github.com/EricIshekwene/customDJ/blob/customdj-v3/docs/V3-HANDOFF.md#open-reference-checks).

[Build and review guide](https://github.com/EricIshekwene/customDJ/blob/customdj-v3/docs/V3-HANDOFF.md) · [Geometry factory](https://github.com/EricIshekwene/customDJ/blob/customdj-v3/studio/factory/README.md) · [Assembly checklist](https://github.com/EricIshekwene/customDJ/blob/customdj-v3/studio/AGENTS.md)
