# Hardware input for the custom instrument

The controller is a local input surface. The four-deck playback engine supplies the audio. Web MIDI access is optional. The editor only requests access after a click on **Connect MIDI**. System-exclusive access is disabled. The application never reads output ports or sends messages to hardware.

## Use

Open the MIDI mapping dialog and select a control with a playback assignment. Click **Connect MIDI** and pick an input if several are available. Click **Learn** and operate the hardware. Learning consumes the teaching gesture. Playback responds in Play mode. A manual message form is available even without hardware. When an input disconnects, select the desired port to resume.

- Notes and CC buttons trigger on the leading edge. Note-off and zero-velocity note-on release the button. The alternating-switch mode handles hardware that sends opposite values on successive presses. Effect paddles follow a held input and release if the input disappears. Select Trigger on press for a latch.
- Pitch bend buttons follow note and CC presses until release. Select Trigger on press for a 180 ms nudge. The pitch fader keeps its setting.
- Absolute CC and pitch bend use normalized positions. A raw CC of 64 or pitch value of 8192 is exactly centered. The optional pickup setting waits for the physical position to meet or cross the on-screen value.
- For 14-bit CC pairs, learn the coarse CC from 0 to 31 or enter it manually and select 14-bit response. The fine CC is 32 higher on the same channel.
- Jog wheels use relative CC. Knobs may also use relative input. Select the step encoding and sensitivity matching the controller. Positive and negative one-step values are 1 and 127 for two's complement, 65 and 63 for offset binary, and 1 and 65 for sign and magnitude. Default jog sensitivity assumes 256 steps per revolution.

Each channel and message drives one virtual control. Learning a used message reassigns it. Undo restores the last change. Mappings save in browser storage against the original part identities. Moving a control or swapping its donor preserves its assignment. Adding or removing parts can switch profiles. The saved data contains control IDs and response settings. Hardware names and port identifiers stay out of the map. The profile is separate from the saved design file.

## Integration

```js
import { createMidiEditor } from '../live/editor.js'

const editor = createMidiEditor({
  engine,
  getParts: () => d?.parts || [],
  isPlaying: () => playing,
  changed: () => stage.changed(),
  notify: toast,
})
editor.refresh() // after each design rebuild
midiButton.onclick = () => editor.open(selected)
```

The caller owns audio activation from a playback gesture. Call `editor.midi.reset()` upon changing playback mode to reset pickup and pressed states. Call `editor.destroy()` when unmounting. An optional `designKey()` overrides the default profile identity.

The lower-level `createMidi` in `midi.js` accepts the same engine and state callbacks. The optional `navigator` argument supports isolated tests. Use `connect()`, `ports()`, `selectPort(id)`, `learn(partId)`, `cancel()`, `assign(partId,message)`, `configure(partId,options)`, `clear(partId)`, `clearAll()`, `save()`, `load(rows)` and `disconnect()`. The router resolves current deck layers and control roles on incoming events. Unsupported messages are ignored.

Run `node --test live/*.test.mjs` from the studio directory. Tests use simulated ports and one real DeckEngine instance. Physical USB hardware, proprietary HID and motorized feedback are outside these checks.
