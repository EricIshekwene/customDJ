# Packets

18 devices are measured and wait for their model. `tools/index.py` writes this file; do not edit it by hand.
Camera check: the largest error of the packet drawn over the maker's own angled pictures.
First factory build: what `bash factory/build.sh <id>` does with the untouched packet (step 5 in `README.md`).

| Packet | Unit | Pieces / placed | Controls | Numbers measured / estimated | Pictures (real photos) | Camera check | Gaps | First factory build |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [ableton-push-3](ableton-push-3/MODEL-BRIEF.md) | Ableton Push 3 | 39 / 164 | 135 | 238 / 56 | 137 (81) | 10 pictures, 0.17 mm | 11 | GLB, all checks pass |
| [akai-force](akai-force/MODEL-BRIEF.md) | Akai Professional Force | 52 / 221 | 174 | 548 / 28 | 265 (158) | 8 pictures, 0.29 mm | 13 | stops in mill.py: touching keys cut an island out of the drill plate |
| [denon-dj-ds1](denon-dj-ds1/MODEL-BRIEF.md) | Denon DJ DS1 | 28 / 50 | 12 | 191 / 27 | 46 (19) | 9 pictures, 0.41 mm | 9 | GLB, all checks pass |
| [denon-dj-prime-go](denon-dj-prime-go/MODEL-BRIEF.md) | Denon DJ PRIME GO | 78 / 256 | 189 | 590 / 60 | 230 (98) | 6 pictures, 0.23 mm | 15 | GLB, then the label check stops at Machined record |
| [djtechtools-midi-fighter-3d](djtechtools-midi-fighter-3d/MODEL-BRIEF.md) | DJ TechTools Midi Fighter 3D | 24 / 130 | 27 | 139 / 18 | 100 (0) | none | 9 | GLB, all checks pass |
| [ecler-warm2](ecler-warm2/MODEL-BRIEF.md) | Ecler WARM2 | 39 / 188 | 62 | 247 / 52 | 110 (94) | 5 pictures, 0.28 mm | 13 | GLB, all checks pass |
| [pioneer-dj-ddj-1000](pioneer-dj-ddj-1000/MODEL-BRIEF.md) | Pioneer DJ DDJ-1000 | 79 / 230 | 167 | 499 / 45 | 270 (221) | 2 pictures, 0.03 mm | 3 | GLB, all checks pass |
| [pioneer-dj-ddj-1000srt](pioneer-dj-ddj-1000srt/MODEL-BRIEF.md) | Pioneer DJ DDJ-1000SRT | 78 / 241 | 167 | 507 / 55 | 437 (299) | 3 pictures, 0.54 mm | 5 | GLB, all checks pass |
| [pioneer-dj-ddj-800](pioneer-dj-ddj-800/MODEL-BRIEF.md) | Pioneer DJ DDJ-800 | 81 / 219 | 148 | 602 / 37 | 226 (112) | 2 pictures, 0.04 mm | 3 | GLB, then the label check stops at Machined record |
| [pioneer-dj-ddj-sb2](pioneer-dj-ddj-sb2/MODEL-BRIEF.md) | Pioneer DJ DDJ-SB2 | 33 / 102 | 75 | 394 / 16 | 226 (173) | 5 pictures, 0.38 mm | 6 | GLB, then the label check stops at Machined record |
| [pioneer-dj-ddj-sb3](pioneer-dj-ddj-sb3/MODEL-BRIEF.md) | Pioneer DJ DDJ-SB3 | 34 / 114 | 87 | 269 / 19 | 137 (72) | 5 pictures, 0.42 mm | 3 | GLB, then the label check stops at Machined record |
| [pioneer-dj-ddj-sz2](pioneer-dj-ddj-sz2/MODEL-BRIEF.md) | Pioneer DJ DDJ-SZ2 | 70 / 331 | 220 | 515 / 70 | 324 (201) | none | 2 | GLB, then the label check stops at Round actuator |
| [pioneer-dj-plx-500](pioneer-dj-plx-500/MODEL-BRIEF.md) | Pioneer DJ PLX-500 | 68 / 91 | 28 | 413 / 29 | 76 (30) | 3 pictures, 0.05 mm | 6 | GLB, then a check of the generic unit stops: "Spare shell sleeve" in parts |
| [reloop-rmx-10-bt](reloop-rmx-10-bt/MODEL-BRIEF.md) | Reloop RMX-10 BT | 27 / 99 | 38 | 193 / 17 | 13 (1) | 5 pictures, 0.03 mm | 10 | GLB, all checks pass |
| [reloop-rmx-44-bt](reloop-rmx-44-bt/MODEL-BRIEF.md) | Reloop RMX-44 BT | 41 / 157 | 86 | 305 / 26 | 95 (23) | 12 pictures, 0.16 mm | 4 | GLB, all checks pass |
| [rodec-mx-modular](rodec-mx-modular/MODEL-BRIEF.md) | Rodec MX Modular (Hybrid Performance) | 73 / 720 | 309 | 399 / 65 | 150 (97) | 3 pictures, 0.28 mm | 18 | GLB, all checks pass |
| [vestax-typhoon](vestax-typhoon/MODEL-BRIEF.md) | Vestax Typhoon | 34 / 101 | 83 | 269 / 26 | 45 (45) | 1 pictures, 0.34 mm | 7 | GLB, then the label check stops at Machined record |
| [vestax-vci-380](vestax-vci-380/MODEL-BRIEF.md) | Vestax VCI-380 | 51 / 177 | 108 | 282 / 62 | 20 (10) | none | 8 | GLB, then the label check stops at Machined record |

## Pieces that several units share

The maker's part number is the same, so model the piece once.

| Part number | Piece | Units |
| --- | --- | --- |
| AKB7181 | RCA socket, left channel | pioneer-dj-ddj-sb2 (`rca_white`), pioneer-dj-ddj-sb2 (`rca_red`), pioneer-dj-ddj-sb3 (`rca_pair`), pioneer-dj-ddj-sz2 (`rca`) |
| BPZ30P080FTB | Screw at the rear | pioneer-dj-ddj-1000 (`rear_screw`), pioneer-dj-ddj-1000srt (`rear_screw`), pioneer-dj-ddj-800 (`screw_socket`) |
| BPZ30P120FTB | Screw of the bottom case | pioneer-dj-ddj-1000 (`bottom_screw`), pioneer-dj-ddj-800 (`bottom_screw`) |
| DAA1205 | BEAT FX select switch | pioneer-dj-ddj-1000 (`knob_fx_select`), pioneer-dj-ddj-1000srt (`knob_fx_select`), pioneer-dj-ddj-800 (`knob_fx_select`) |
| DAA1213 | BEAT FX channel select switch | pioneer-dj-ddj-1000 (`knob_ch_select`), pioneer-dj-ddj-1000srt (`knob_ch_select`), pioneer-dj-ddj-800 (`knob_ch_select`) |
| DAA1246 | Browse dial, press to load | pioneer-dj-ddj-1000 (`browse_knob`), pioneer-dj-ddj-800 (`browse_dial`) |
| DAA1273 | BROWSE knob | pioneer-dj-ddj-sb2 (`browse_knob`), pioneer-dj-ddj-sb3 (`browse_knob`) |
| DAA1324 | Rotary knob | pioneer-dj-ddj-sb2 (`knob`), pioneer-dj-ddj-sb3 (`knob`) |
| DAA1326 | JOG ADJUST knob | pioneer-dj-ddj-800 (`knob_jog_adjust`), pioneer-dj-ddj-sz2 (`knob_small`) |
| DAA1360 | Knob, 16 mm high (TRIM, MIC, MASTER, BOOTH, SAMPLER, HEADPHONES) | pioneer-dj-ddj-1000 (`knob_small`), pioneer-dj-ddj-800 (`knob_std`) |
| DAA1361 | Knob, 20 mm high (HI, MID, LOW) | pioneer-dj-ddj-1000 (`knob_eq`), pioneer-dj-ddj-800 (`knob_eq`) |
| DAA1368 | BEAT FX LEVEL/DEPTH knob | pioneer-dj-ddj-1000 (`knob_level_depth`), pioneer-dj-ddj-800 (`knob_depth`), pioneer-dj-ddj-sz2 (`knob_fx`) |
| DAA1386 | COLOR knob | pioneer-dj-ddj-1000 (`knob_color`), pioneer-dj-ddj-1000srt (`knob_color`) |
| DAA1433 | Knob, 20 mm high (HI, MID, LOW) | pioneer-dj-ddj-1000srt (`knob_eq`), pioneer-dj-ddj-800 (`knob_eq`) |
| DAC2306 | Power key | pioneer-dj-ddj-1000 (`power_key`), pioneer-dj-ddj-1000srt (`power_key`), pioneer-dj-ddj-800 (`power_key`), pioneer-dj-ddj-sz2 (`power_switch`) |
| DAC2401 | Crossfader assign switch cap | pioneer-dj-ddj-1000 (`assign_switch`), pioneer-dj-ddj-1000srt (`assign_switch`), pioneer-dj-ddj-sz2 (`switch_assign`) |
| DAC2684 | Channel fader cap | pioneer-dj-ddj-1000 (`channel_cap`), pioneer-dj-ddj-800 (`channel_cap`), pioneer-dj-ddj-sb2 (`fader_cap`), pioneer-dj-ddj-sb3 (`fader_cap`) |
| DAC2685 | Channel fader cap | pioneer-dj-ddj-1000 (`channel_cap`), pioneer-dj-ddj-1000 (`crossfader_cap`), pioneer-dj-ddj-1000srt (`channel_cap`), pioneer-dj-ddj-1000srt (`crossfader_cap`), pioneer-dj-ddj-800 (`channel_cap`), pioneer-dj-ddj-800 (`crossfader_cap`), pioneer-dj-ddj-sb2 (`fader_cap`), pioneer-dj-ddj-sb3 (`fader_cap`), pioneer-dj-ddj-sz2 (`fader_cap`) |
| DAC2753 | Slide switch cap (MIC, channel input) | pioneer-dj-ddj-1000 (`input_switch`), pioneer-dj-ddj-1000srt (`input_switch`), pioneer-dj-ddj-800 (`switch_cap`) |
| DAC3074 | LOOP IN and LOOP OUT key | pioneer-dj-ddj-1000 (`key_loop`), pioneer-dj-ddj-1000srt (`key_loop`), pioneer-dj-ddj-800 (`key_loop`) |
| DAC3098 | DECK 3 / DECK 4 key | pioneer-dj-ddj-sb2 (`key_deck`), pioneer-dj-ddj-sb3 (`key_deck`) |
| DAC3141 | BEAT FX ON/OFF key | pioneer-dj-ddj-1000 (`key_fx_on`), pioneer-dj-ddj-1000srt (`key_fx_on`), pioneer-dj-ddj-800 (`key_fx_on`) |
| DAC3151 | LOAD key | pioneer-dj-ddj-sb2 (`key_load`), pioneer-dj-ddj-sb3 (`key_load`) |
| DAC3219 | Headphones CUE key | pioneer-dj-ddj-1000 (`key_cue`), pioneer-dj-ddj-1000srt (`key_cue`), pioneer-dj-ddj-800 (`key_hp_cue`) |
| DAC3238 | Crossfader cap | pioneer-dj-ddj-1000 (`crossfader_cap`), pioneer-dj-ddj-800 (`crossfader_cap`) |
| DAC3357 | QUANTIZE and SLIP key | pioneer-dj-ddj-1000 (`key_square`), pioneer-dj-ddj-1000srt (`key_square`) |
| DAC3359 | SLIP REVERSE key | pioneer-dj-ddj-1000 (`key_slip_reverse`), pioneer-dj-ddj-800 (`key_slip_reverse`) |
| DAC3360 | DECK SELECT key | pioneer-dj-ddj-1000 (`key_deck`), pioneer-dj-ddj-1000srt (`key_deck`) |
| DAC3361 | SHIFT key | pioneer-dj-ddj-1000 (`key_shift`), pioneer-dj-ddj-1000srt (`key_grid`) |
| DAC3363 | SEARCH key | pioneer-dj-ddj-1000 (`key_search`), pioneer-dj-ddj-800 (`key_search`) |
| DAC3366 | PAGE key | pioneer-dj-ddj-1000 (`key_page`), pioneer-dj-ddj-1000srt (`key_param`) |
| DAC3369 | BEAT SYNC key | pioneer-dj-ddj-1000 (`key_beat_sync`), pioneer-dj-ddj-800 (`key_beat_sync`) |
| DAC3372 | BEAT arrow key | pioneer-dj-ddj-1000 (`key_beat`), pioneer-dj-ddj-1000srt (`key_beat`), pioneer-dj-ddj-800 (`key_beat`) |
| DAH2404 | Tempo slider panel, a deep trough | pioneer-dj-ddj-1000 (`tempo_panel`), pioneer-dj-ddj-800 (`slide_sheet`) |
| DAH2679 | Jog wheel, top plate | pioneer-dj-ddj-1000 (`jog_plate`), pioneer-dj-ddj-1000srt (`jog_plate`) |
| DAH3189 | Jog display window | pioneer-dj-ddj-1000 (`jog_window`), pioneer-dj-ddj-1000srt (`jog_window`) |
| DCS1111 | ATT knob (MIC1, MIC2) | pioneer-dj-ddj-800 (`att_knob`), pioneer-dj-ddj-sb2 (`mic_level_knob`) |
| DCV1034 | TEMPO slider cap | pioneer-dj-ddj-sb2 (`tempo_cap`), pioneer-dj-ddj-sb3 (`tempo_cap`) |
| DEA1084 | BEAT FX display | pioneer-dj-ddj-1000 (`fx_display`), pioneer-dj-ddj-1000srt (`fx_display`), pioneer-dj-ddj-800 (`fx_display`) |
| DEB2059 | Performance pad | pioneer-dj-ddj-1000 (`pad`), pioneer-dj-ddj-1000srt (`pad`) |
| DEC3534 | Foot pad | pioneer-dj-ddj-1000 (`foot`), pioneer-dj-ddj-1000srt (`foot`) |
| DKB1093 | XLR output (MASTER 1) | pioneer-dj-ddj-1000 (`xlr_male`), pioneer-dj-ddj-1000srt (`xlr_male`), pioneer-dj-ddj-800 (`xlr_male`), pioneer-dj-ddj-sz2 (`xlr_out`) |
| DKE1015 | SIGNAL GND screw | pioneer-dj-ddj-1000 (`ground_terminal`), pioneer-dj-ddj-1000srt (`ground_terminal`), pioneer-dj-ddj-800 (`ground_terminal`) |
| DKN1237 | USB type B socket | pioneer-dj-ddj-1000 (`usb_b`), pioneer-dj-ddj-1000srt (`usb_b`), pioneer-dj-ddj-800 (`usb_b`), pioneer-dj-ddj-sb2 (`usb_b`), pioneer-dj-ddj-sb3 (`usb_b`), pioneer-dj-ddj-sz2 (`usb_b`) |
| DKN1622 | 6.35 mm headphone jack | pioneer-dj-ddj-1000 (`phones_63`), pioneer-dj-ddj-1000srt (`phones_63`), pioneer-dj-ddj-sz2 (`jack_phones`) |
| DKN1649 | DC IN socket | pioneer-dj-ddj-1000 (`dc_in`), pioneer-dj-ddj-800 (`dc_in`) |
| DNK4068 | Jog wheel, rim with finger dents | pioneer-dj-ddj-1000 (`jog_rim`), pioneer-dj-ddj-1000srt (`jog_rim`) |
| DNK5315 | Lit ring round CUE and PLAY/PAUSE | pioneer-dj-ddj-1000 (`ring_lens`), pioneer-dj-ddj-1000srt (`ring_lens`) |
| DNK5981 | Tempo slider cap | pioneer-dj-ddj-1000 (`tempo_cap`), pioneer-dj-ddj-800 (`tempo_cap`) |
| DNK6009 | Channel fader cap | pioneer-dj-ddj-1000 (`channel_cap`), pioneer-dj-ddj-1000srt (`channel_cap`), pioneer-dj-ddj-800 (`channel_cap`), pioneer-dj-ddj-sb2 (`fader_cap`), pioneer-dj-ddj-sb3 (`fader_cap`) |
| DNK6440 | Crossfader cap | pioneer-dj-ddj-1000 (`crossfader_cap`), pioneer-dj-ddj-1000srt (`crossfader_cap`), pioneer-dj-ddj-800 (`crossfader_cap`) |
| DNK6682 | Tempo slider cap | pioneer-dj-ddj-1000srt (`tempo_cap`), pioneer-dj-ddj-sz2 (`tempo_cap`) |
| DNK6747 | Bottom case | pioneer-dj-ddj-1000 (`bottom_case`), pioneer-dj-ddj-1000srt (`bottom_case`) |
| DNK6755 | Cable hook | pioneer-dj-ddj-1000 (`cord_hook`), pioneer-dj-ddj-1000srt (`cord_hook`), pioneer-dj-ddj-800 (`cable_hook`) |
| DSH1025 | LINE / PHONO switch | pioneer-dj-ddj-1000 (`phono_switch`), pioneer-dj-ddj-1000srt (`phono_switch`) |
| DWX4141 | Jog display | pioneer-dj-ddj-1000 (`jog_display`), pioneer-dj-ddj-1000srt (`jog_display`) |
| DXA2159 | Jog wheel, clear edge ring | pioneer-dj-ddj-1000 (`jog_body`), pioneer-dj-ddj-1000srt (`jog_body`) |
| XKN3017 | 3.5 mm headphone jack | pioneer-dj-ddj-1000 (`phones_35`), pioneer-dj-ddj-1000srt (`phones_35`), pioneer-dj-ddj-800 (`phones_35`), pioneer-dj-ddj-sz2 (`jack_35`) |
