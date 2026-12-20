# Playback verification

The four-deck transport exposes 11 main effects and four channel effects. They are original signal treatments for this design sandbox. They do not reproduce proprietary firmware. A held paddle engages assigned odd or even channels until released. The latched state persists independently. An active assignment lamp means the channel is routed. Audio flows once its deck plays. Pause all resets both paddle groups.

- Echo, Recycler, Filter Roll and Echo Out use tempo-linked delays. Recycler captures a short decaying phrase. Echo Out fades the delay input for a tail.
- Scale Down overlaps two windowed, pitch-shifted delay paths. Back Spin reverses a freshly captured segment. Vinyl Brake decelerates a wet copy. The underlying digital transport keeps moving.
- Reverb uses a synthetic stereo impulse. Matrix modulates the wet gain on the selected beat. Riser sweeps a resonant band.
- The two Flanger selections use a modulated delay. Phaser combines four moving all-pass stages with the original signal. Noise modulates the signal with filtered noise. The channel filter sweeps low-pass or high-pass with a neutral midpoint.

Use the Play panel to select the effect, timing, parameter, depth, assignments and channel treatment. Some parameters are sampled at the start of one-shot effects. Channel controls and effect choices are shared with the model and mapped hardware.

Track markers, jog displays and pad strips read the same eight cue points. Demo loops begin with eight evenly spaced positions. Imported audio starts with empty pads. Trigger an empty pad to store the current position. In the panel, choose Store or Clear before picking a pad. Shift-click stores directly and Option-Shift-click clears. A local profile identifies a track by sample rate, length, channel count and a checksum of a sample subset. It stores markers and the cue point. Filename and audio are excluded. Unavailable storage leaves cues in memory. Tracks with identical sampled material can share a profile.

## Tests

Run `node --test tests/*.test.mjs live/*.test.mjs` from the studio directory. The unit tests check cue persistence, channel switching, paddle holds, latch states, resets and MIDI routing.

Serve the studio directory on a local development server and open `tests/effects-render.html` for the signal check. The page uses a real OfflineAudioContext and synthesizes a 1.2 second 44.1 kHz stereo signal. No hardware or audible playback is needed. Each treatment runs through the transport, EQ, effects, channel fader, crossfader and limiter. The graph compares each left-channel output with bypass. A passing signal contains only finite samples and exceeds the test thresholds of 0.0002 RMS and 0.0004 RMS difference from bypass. These checks prove an audio change. They do not grade perceived quality, latency or fidelity against a physical unit.
