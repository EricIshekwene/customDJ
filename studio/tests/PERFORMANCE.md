# Deck performance and part interaction checks

## Performance controls

The local DDJ-FLX10 instructions (DRI1822D, pp. 14–22, 78–79, 82, 88–90, 94–98) and the measured donor control names inform these defaults. The layout follows rekordbox conventions where software mappings differ. The player uses its own browser audio engine. It has no connection to rekordbox or Serato.

* Loop In sets the first point and Loop Out starts a loop from there. While looping these buttons halve or double the span. The four-beat key starts a four-beat loop or exits a loop. Use Quantize to align points to the nearest estimated grid beat. A single fixed grid may drift on live drumming.
* Slip keeps an independent playhead moving during a loop, scratch or held hot cue. Slip Reverse reads up to eight beats of audio backwards from the current position and crossfades back to the forward source on release. A one-shot MIDI binding reverses one beat. A track needs preceding audio to play backwards.
* Cue while paused sets the return point on an FLX10 deck. The playing deck returns to the cue and pauses. Shift-click a pad to save the current time or loop and Option-Shift-click to clear. Hot Cue gives two pages A–H and I–P. Beat Jump uses the same pads for signed beat offsets. Previous or next page changes the size of the steps.
* Cue/Loop Call moves between up to ten separate memories. Shift + previous stores a cue or loop. Shift + next clears the selected memory. The editor also exposes Save, Clear and recall controls. When no memories exist, recall cycles through populated hot cues. Cue data is local to the browser and keyed by decoded audio samples. Denied storage leaves changes in memory.
* Tempo Reset returns playback to the original tempo until toggled again or the physical fader moves. It does not reposition the fader. Drag a jog wheel to scratch. Jog Feel adjusts the passive wheel response.
* Click a crossfader assign switch to cycle left, through or right. Through bypasses crossfader attenuation. Click either side of the Beat FX joystick or drag horizontally or vertically for a timing change. Its shaft and handle spring back to neutral.
* FLX10 Beat FX selection follows the 14 printed positions. Target channels follow the physical 3, 1, 2, 4 ordering. Mic and Sampler have no input. Master applies the effect to all four deck buses before their channel faders. The Color FX controls and Beat FX are original approximations. No manufacturer DSP, isolated stems, sampler or external input is claimed.

## Reproduce the checks

Run from studio after assembling BuilderV3. Supply the actual output path when building outside dist.

```sh
npm test
site="${OUT:-dist}/BuilderV3"
node tests/interactions.mjs --catalog "$site/catalog.json" --models "$site/models" --out interactions.json
node tests/interactions.mjs --catalog "$site/catalog.json" --models "$site/models" --device ddj-flx10 --out flx10.json
node tests/interactions.mjs --catalog "$site/catalog.json" --models "$site/models" --recipe "$site/examples/four-decks.json" --out custom.json
```

Use the shipped model directory and its matching catalog. The Performer preset ships with a dedicated metrology-based build. The generic factory model has different origins. The model check loads the same GLB assets, assembly transforms and role resolution as the editor. For each placement it checks visible triangles along the face normal and eight inclined approach rays. If a rim or two-column meter has no center surface it also tries offset points and separate mesh faces. A miss identifies a candidate for review. A hit identifies an exposed selection point. Neither proves full visibility from arbitrary angles.

The harness uses a stepped audio clock and dispatches each mapped action sequentially. It measures slider travel, knob and jog rotations, switch movement and routing lamps. A successful press indicates the engine accepted an action. Contextual prerequisites such as a loaded track or populated memory can affect audible output. The probe does not synthesize browser pointer events. It records lateral origin differences over 0.05 mm and overlapping projected footprints, including intentional nested parts and independent heights. These pairs are review items. The editor separately validates placement constraints. The process exits nonzero for a broken assembly, rejected operation, unavailable mapped control or invalid layout.

For signal tests, serve studio on localhost and open tests/mechanics-render.html, tests/effects-render.html and tests/monitor-render.html. Each renders generated input with OfflineAudioContext in silence. The reverse test starts at 4.25 s of a stepped-frequency signal at 120 BPM. A reverse segment followed by the scheduled forward return produces 500, 300 and 1,000 Hz at the three sample windows. The effects checks verify finite output and a measurable change from bypass. They do not grade tonal similarity to the corresponding hardware.
