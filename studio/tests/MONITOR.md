# Cue and levels

Open Play → Cue and levels. The default output is Master stereo. The editor uses the current Web Audio destination. No new device access, recording or MIDI connection is requested. Output routing, trim, cue selection and blend are session settings.

* **Headphones** sends the audition mix to the stereo destination. Select one or more Cue buttons or blend between the active deck layers. Signal taps follow the trim, EQ and effects and precede both faders. Master cue adds the program mix before master gain. The cue / master slider blends the selection into the same program mix. A hardware cue crossfader automatically selects blend on layouts without cue buttons.
* **Split cue** sends mono cue to the left and mono master to the right. It temporarily bypasses the cue / master slider. Toggling the split switch again restores the previous mode.
* **Four channels** sends stereo master to outputs 1 and 2 and stereo headphones to 3 and 4. This requires an active audio context and at least four browser-accessible channels on the same output interface. Check the physical channel mapping before performing.
* Trim is muted at zero, rises from −24 dB to unity at the center, then up to +12 dB. Double-click to reset. Channel meters read the pre-fader mono sum. Output meters read each side after compression. Bars show RMS, markers and numbers show peak dBFS.

Run `node --test tests/monitor.test.mjs` from studio. Serve the studio directory locally and open `tests/monitor-render.html` to check the signal path in the browser. It synthesizes 220 Hz cue and 880 Hz program tones in an OfflineAudioContext at 48 kHz. It measures the last 250 ms of half-second renders across two or four channels. Expected tones must exceed −60 dBFS and excluded tones must be below −120 dBFS. Trim changes must agree within 0.05 dB. This measures digital routing only. Hardware channel order, gain, latency and leakage still need physical verification.
