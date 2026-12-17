# Glossary

DJ hardware terms used in the code, the docs and the rest of this knowledge base. Plain language, one or two
lines each. Code names in `backticks` are the module type, primitive role or capability that the term maps to
in `app/src/core/`.

## Kinds of gear

| Term | Meaning |
|---|---|
| Controller | A control surface that steers DJ software on a laptop or phone. Usually two decks and a mixer in one unit. Base `controller`. |
| Media player (club player) | One deck in its own box that plays music from a USB stick or SD card, no laptop needed. Base `player`. |
| Mixer | The unit in the middle that blends the sound of several players or turntables. Base `mixer`. |
| All-in-one | Two or four players and a mixer in one standalone box. Here it is a `controller` base in standalone mode. |
| Battle mixer / battle layout | Gear built for scratching: two channels, a wide clear crossfader area, pitch faders across the top, pads and effect paddles in the mixer. |
| Club layout | The layout found in club booths: tempo fader on the right of each deck, four-channel mixer, effects column on the right. |
| Rotary mixer | A mixer with large volume knobs instead of line faders, often with isolators and no crossfader. Made for long blends. |
| Standalone | Plays music by itself from USB or SD. `system.mode` is `standalone`, or `hybrid` when it can also control a laptop. |

## Deck (the part that controls one track)

| Term | Meaning |
|---|---|
| Deck | Everything that controls one playing track: platter, play, cue, tempo, pads. Decks are numbered 1 to 4. Scope `deck`. |
| Jog (jog wheel) | The round wheel you push to nudge a track forward or back, or scratch on. Module `jog`, primitive `jog`. |
| Platter | The top disc of a jog wheel, or of a turntable. A motorized platter spins by itself like a record. |
| Scratch | Moving the track back and forth by hand for a rhythmic sound. Needs a touch-sensitive or vinyl-style platter. Capability `deck.scratch`. |
| Nudge / pitch bend | A small, temporary speed change to line two tracks up, by pushing the jog edge or holding a +/− button. Capability `deck.pitchBend`. |
| Tension adjust | A knob that makes the jog wheel spin lighter or heavier. |
| Vinyl mode | Switches the platter top between scratching and nudging only. Role `vinyl`. |
| Slip | The track keeps running silently underneath while you scratch or loop, and comes back where it would have been. Role `slip`. |
| Transport | The play / pause and cue buttons. Module `transport`. |
| Cue | Sets a start point in the track and jumps back to it. The main way to line up the next track. Role `cue`. (Not the same as headphone cue, below.) |
| Hot cue | A saved point in a track that you can jump to instantly with one button or pad. Module `hotcues`, role `hotcue-<n>`. |
| Sync | A button that matches this deck's speed, and usually its beat, to the other deck automatically. Role `sync`. |
| Tempo fader (pitch fader) | The long fader that sets a track's playing speed. Long travel gives finer control. Module `tempo`. |
| Tempo range | How far the tempo fader can change the speed, for example ±8 % or ±16 %. Role `tempo-range`. |
| Key lock (master tempo) | Keeps the musical key the same when the speed changes, so a faster track does not sound higher. Role `keylock`. |
| Beatmatching | Getting two tracks to the same speed and in step, by ear with the tempo fader and jog, or with sync. |
| Loop | Repeats a section of the track. Loop in / out set it by hand, auto loop sets a fixed number of beats, half / double change its length. Module `loop`. |
| Reloop | Jumps back into the last loop. |
| Beat jump | Skips forward or back by a set number of beats without losing the rhythm. |
| Quantize | Snaps cues, loops and jumps to the nearest beat so they stay in time. Role `quantize`. |
| Performance pads | A grid of soft pads per deck, usually 2 × 4. They trigger hot cues, loops, samples or stems depending on the pad mode. Module `pads`. |
| Pad mode | A button above the pads that changes what the pads do: hot cue, roll, sampler, slicer and so on. |
| Velocity | A pad that senses how hard it is hit. |
| Sampler | Plays short sounds (a horn, a drum hit, a jingle) on top of the music, usually from the pads. |
| Stems | A track split live into parts, typically drums, bass, melody and vocals, each of which can be muted or turned down. Module `stems`. |
| Needle search | A touch strip that jumps to any point in the track, like dropping a needle on a record. Module `search`. |
| Censor | Plays the track backwards while held, to hide a word. |
| Shift | A modifier button: hold it to reach a second function on other controls. |
| Deck select / layer | Buttons that switch one physical deck between two software decks (1 and 3, or 2 and 4). Module `deck-select`. |
| Mirrored decks | The right-hand deck is a left-to-right mirror image of the left one. The other convention is identical decks. `PlacedModule.mirrored`. |

## Mixer (the part that blends tracks)

| Term | Meaning |
|---|---|
| Channel | One sound source on the mixer. Channels are numbered from 1. Scope `channel`. |
| Channel strip | All the controls of one channel from top to bottom: trim, EQ, filter, cue button, fader. Module `channel-strip`. |
| Trim (gain) | A knob at the top of the strip that matches a quiet track to a loud one before the fader. Role `trim`. |
| EQ | Tone knobs per channel: high, mid, low (3-band), sometimes two mids (4-band). Used to swap the bass of two tracks. Roles `eq-hi`, `eq-mid`, `eq-low`. |
| Isolator | An EQ whose knobs can cut a band to complete silence. |
| Filter | One knob per channel: turned left it removes the highs, turned right it removes the lows, centre is off. Role `filter`. |
| Line fader (channel fader) | The vertical fader that sets a channel's volume. Role `channel-fader`. |
| Crossfader | The horizontal fader at the front that blends or cuts between the left and right side. Module `crossfader`, role `xfader`. |
| Crossfader curve | How suddenly the sound comes in as the crossfader moves: gentle for blending, sharp for scratching. Role `xfader-curve`. |
| Crossfader reverse (hamster) | A switch that swaps the left and right side of the crossfader. Role `xfader-reverse`. |
| Cut-in | How far the crossfader must move from its end stop before the sound opens. Scratch DJs want this very short. |
| Crossfader assign | A switch per channel that puts it on side A, side B, or lets it bypass the crossfader (THRU). Role `xfader-assign`. |
| Fader technology | What is inside a fader: carbon track (budget, wears), conductive plastic (smooth, long life), magnetic or contactless (nothing touches, made for scratching). `FaderPrim.tech`. |
| Headphone cue (pre-listen) | A button per channel that sends it to the headphones, so the DJ hears the next track before the crowd. Role `cue-select`, capability `mix.cue`. |
| Cue mix | A knob that blends, in the headphones, between the cued channel and what the crowd hears. Role `phones-mix`. |
| Master | The main output to the room, and the knob that sets its level. Module `master`, role `master-level`. |
| Booth | A second output for the monitor speakers next to the DJ, with its own level knob. Role `booth-level`. |
| Level meter | A column of LEDs that shows how loud a channel or the master is. Primitive `meter`. |
| Input select | A switch that chooses what feeds a channel, for example a line source or a turntable. Role `input-select`. |
| Talkover | Automatically turns the music down while someone speaks into the microphone. |

## Effects and browsing

| Term | Meaning |
|---|---|
| FX unit | The section that adds effects such as echo, reverb or flanger. Module `fx-unit`. |
| Beat FX | Effects timed to the beat of the music, with buttons that pick the length in beats. Capability `fx.beatFx`. |
| Colour FX | A one-knob effect per channel, in the place of the filter knob. Capability `fx.colorFx`. |
| Paddles | Spring-loaded effect levers: pull for a momentary effect, push away to latch it on. `SwitchPrim` style `paddle`. |
| FX assign | A button that sends a channel to the effects section. Role `fx-assign`. |
| Browse | A push encoder that scrolls the track library; pressing it selects. Module `browse`, role `browse`. |
| Load | A button that puts the selected track on a deck. Role `load-<deck>`. |
| Encoder | A knob that turns endlessly, in clicks or smoothly, instead of stopping at each end. Primitive `encoder`. |
| Detent | A click you can feel at the centre of a knob or fader, marking the neutral position. |
| Touch strip | A flat strip that senses where a finger is. Used for needle search and effects. Primitive `touchstrip`. |

## Connections and power

| Term | Meaning |
|---|---|
| Sound card (audio interface) | The electronics that turn digital audio into the signal on the output sockets. Without one, the unit only sends control messages. `system.audio`. |
| MIDI (control only) | The message format a controller uses to tell software what was pressed. A "MIDI-only" unit passes no audio. |
| XLR / TRS / RCA | Three socket types for audio outputs. XLR and TRS are balanced and used for PA speakers; RCA is the simple two-pin consumer kind. |
| Phono input | An input with the extra amplification a turntable needs. It comes with a ground post for the turntable's earth wire. |
| Line input | An input for players and other sources that are already at normal signal level. |
| Link | A network cable between players and mixer that shares tempo, beat position and the track library. `system.link`. |
| Bus power | The unit takes all its power from the USB cable. Not enough for motors or large screens. `system.power` = `usb-bus`. |
| Media slot | A USB or SD socket that music is played from on standalone gear. `system.mediaSlots`. |

## Body and finish

| Term | Meaning |
|---|---|
| Chassis | The body of the unit. `Build.chassis`. |
| Faceplate | The top panel that the controls sit in. Faceplate coordinates are in millimetres from its top-left corner. |
| Legend | The small text printed on or next to a control (CUE, HI, SYNC). `Primitive.legend`. |
| Skin | A printed pattern or colour layer over the faceplate. `Chassis.skin`. |
| Side cheeks | Decorative panels on the left and right sides of the body, often wood. `Chassis.sideCheeks`. |
| Engraving | Custom text cut into, printed on or inlaid in the faceplate or a jog platter. `Build.engravings`. |
| Knob cap | The part of a knob you touch. Its shape and material change the feel and the look. `KnobPrim.cap`. |
