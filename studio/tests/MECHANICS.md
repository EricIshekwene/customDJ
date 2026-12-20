# Wheel motion and record transport

Call `engine.mechanicsLayout(compiled.parts)` when a design changes. The installed donor determines the drive. Decks C and D inherit the corresponding A and B wing unless explicitly assigned their own wheels. If multiple platters share one transport, the first sets that transport's timing. Both decks in the older two-deck view retain the Performer profile. A control assignment of `deck_left.jog` and its equivalents handles grab, turn and release. Use `rotorAngle(part, state)` for physical motion and `state.angle` for the display needle.

The 62 presets have 70 passive wheels, 15 motorized digital platters and 6 record turntables. Their 37 physical speed, motor and braking controls share engine bindings with the Play panel and MIDI. The four-deck panel shows motor power, speed selection and current rpm on powered decks. These are virtual controls and can include settings absent from the physical front panel.

* **Passive wheel** holds its position during playback. A hand or encoder can move it. Release velocity is capped at 100 rpm in either direction. It decays under constant friction in at most 180 ms over at most 54°. Holding still for 80 ms before lifting suppresses coast. Audio resumes at the last dragged sample. Freewheel coast after release is visual only.
* **Motorized digital platter** follows pitch and 33⅓ or 45 rpm using a torque ramp. The control disc's speed sets scratch distance per turn. The digital song clock advances immediately at the pitch setting, independent of startup, brake or turning the motor off.
* **Record turntable** treats the source as a 33⅓ rpm recording. At 45 rpm it reaches 1.35 times the original pitch and tempo. The pitch control multiplies this factor. The modeled winding up and braking ramp is scheduled on Web Audio's playback rate. The clock integrates ramp area, splitting frames at cruise and the end of a file. The brake schedules a source stop even when browser animation frames are suspended. Stop all and Cue silence immediately. This models direct record playback. External DVS applications are outside the simulation.

### Temporary pitch bend

Holding either bend control changes tempo by ±4% relative to the current pitch fader. Releasing restores the latest fader setting. A trigger-only MIDI assignment gives a 180 ms nudge, with restoration scheduled in the Web Audio graph even if animation frames are suspended. These are simulator settings. Native hardware can have a different bend depth or accelerate progressively when held. The digital platter Stop Time knobs affect visual braking. Playback on motorized controllers still stops immediately.

## Mechanical data

Values in seconds apply at 33⅓ rpm. Startup scales with angular velocity under constant torque. The local dossiers reference manufacturer specifications. Electronic brake curves, torque ripple, slipmat friction and motor noise have no direct measurements here.

| Drive | Startup | Brake | Evidence |
| --- | ---: | ---: | --- |
| SL-1200MK7, SL-1200GR2 | 0.70 | 0.45 | Published build-up time, estimated brake |
| PLX-1000 | 0.30 | 0.35 | Published startup, estimated brake |
| PLX-CRSS12 | 0.30 | 0.5, 1, 3.5 | Published startup and brake settings |
| DDJ-REV7 | 0.70 | 0.35 | Published startup, estimated brake |
| Inpulse T7 | 0.10 | 0.22 | Published startup, estimated brake |
| RP-8000 MK2 | 0.18 | 0.2 to 6 | Estimated under the published 0.2 s upper bound, published brake range |
| Twelve MKII | 0.35 | 0.35 | Estimated under the published 0.4 s upper bound, estimated brake |
| AT-LP140XP | 0.50 | 0.40 | Estimated |
| Other powered platters including Performer | 0.15 | 0.24 | Estimated |

## Regression

From studio, run `node --test tests/audio.test.mjs tests/mechanics.test.mjs`. The tests exercise all preset controls, swaps, layer inheritance, turn distance, bounded inertia, cadence independence, braking, EOF and the scheduled playback rate. The browser page `tests/mechanics-render.html` renders seven synthetic 400 Hz cases at 48 kHz. Positive zero crossings on actual stereo output measure frequency at 350 ms and 1.4 s. Startup tolerance of 10 Hz includes compressor and processing delay. Steady-state tolerance is 0.5 Hz. These tests verify the equations and browser audio rendering. Physical deck comparison, listening tests and hardware latency remain unverified.
