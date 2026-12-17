# Library coverage

Written by tools/library/finalize.ts (after tools/library/convert.mjs, phase 2). 369 models, 19 detailed, 350 approximate, 0 failing. data.json is 341 kB.

A model is detailed when at least 8 of its component rows were mapped to builder parts, its body did not have to grow and no engine fix was needed. Everything else is approximate.

## Counts by category and fidelity

| Category | Base | Models | Detailed | Approximate | Size published |
|---|---|---|---|---|---|
| controller | controller | 132 | 6 | 126 | 1 |
| all-in-one | controller | 28 | 0 | 28 | 0 |
| mixer | mixer | 91 | 10 | 81 | 8 |
| player | player | 21 | 1 | 20 | 1 |
| turntable | turntable | 37 | 0 | 37 | 0 |
| pads | addon, controller | 27 | 1 | 26 | 1 |
| effects | addon | 3 | 0 | 3 | 0 |
| modular | addon | 9 | 1 | 8 | 0 |
| other | addon | 21 | 0 | 21 | 1 |
| all | | 369 | 19 | 350 | 12 |

## Library component type to builder part

| Library type | Rows | Mapped | Approximated | Dropped | Goes to |
|---|---|---|---|---|---|
| knob | 552 | 463 | 87 | 2 | channel-strip (EQ) (278), master (83), channel-strip (trim) (43), channel-strip (filter) (32), fx-unit (28), knob-bank (23), jog (feel adjust) (16), mic (16), channel-strip (rotary level) (14), crossfader (curve) (9), single-knob (8) |
| button | 422 | 407 | 15 | 0 | loop (84), button-grid (60), channel-strip (cue) (52), pads (modes) (41), fx-unit (39), platter (start/stop and speed buttons) (31), transport (30), tempo (buttons) (27), hotcues (17), stems (12), jog (buttons) (10), single-button (9), deck-select (6), channel-strip (FX assign) (2), mic (1), browse (load) (1) |
| channel_fader | 207 | 206 | 1 | 0 | channel-strip (195), fader-bank (12) |
| crossfader | 201 | 200 | 0 | 1 | crossfader (200) |
| transport_button | 175 | 173 | 2 | 0 | transport (137), platter (start/stop and speed buttons) (28), button-grid (10) |
| performance_pad | 168 | 162 | 6 | 0 | pads (134), button-grid (pads) (33), single-pad (1) |
| pitch_fader | 161 | 159 | 2 | 0 | tempo (159), single-fader (2) |
| vu_meter | 143 | 143 | 0 | 0 | channel-strip / master (meters) (142), single-meter (1) |
| browse_encoder | 131 | 131 | 0 | 0 | browse (123), single-encoder (7), encoder-bank (1) |
| jog_wheel | 127 | 127 | 0 | 0 | jog (125), single-encoder (2) |
| other | 119 | 6 | 0 | 113 | xy-pad (5), single-fader (1) |
| fx_unit | 114 | 114 | 0 | 0 | fx-unit (112), knob-bank (2) |
| screen | 91 | 90 | 1 | 0 | single-screen (27), main-display (26), deck-display (22), fx-unit (screen) (16) |
| rotary_encoder | 82 | 81 | 1 | 0 | loop (36), encoder-bank (29), browse (7), fx-unit (5), single-encoder (5) |
| switch | 70 | 70 | 0 | 0 | channel-strip (input select) (21), transport / tempo (speed and range) (20), channel-strip (crossfader assign) (15), crossfader (switches) (6), single-switch (6), tempo (range) (2) |
| mic_section | 61 | 61 | 0 | 0 | mic (61) |
| headphone_section | 58 | 58 | 0 | 0 | master (headphones) (58) |
| touch_strip | 54 | 49 | 5 | 0 | search (needle strip) (34), single-strip (20) |
| led_indicator | 41 | 0 | 0 | 41 | nothing |
| paddle_lever | 35 | 35 | 0 | 0 | fx-unit (paddles) (30), jog / tempo (direction or speed lever) (3), single-switch (2) |
| turntable_platter | 33 | 33 | 0 | 0 | platter (33) |
| tonearm | 31 | 31 | 0 | 0 | tonearm (31) |
| jog_display | 26 | 26 | 0 | 0 | jog (center screen) (26) |
| motorized_platter | 20 | 19 | 0 | 1 | jog (17), platter (2) |

Mapped = the row became a builder part or a param of one. Approximated = the part exists but with a rounded size, a nearest grid or fewer pieces than the real unit. Dropped = no builder part shows it (indicator lights, feet, covers, dust lids, batteries, and controls on add-on units that need a deck).

## Parts filled in where the research lists few or no components

- tempo assumed: 62 models
- browse knob assumed: 54 models
- play and cue assumed: 45 models
- jog assumed: 42 models
- crossfader assumed: 39 models
- screen assumed: 16 models
- controls assumed from the kind of unit: 6 models
- tonearm assumed: 6 models

## Models whose body had to grow (264)

Before a body grows, the layout-only choices the research does not record are tried (play and cue side by side, master and mic knobs in a row, narrow channel spacing) and the combination that grows the body least is kept: 77 models use one.

178 models have 8 or more mapped component rows. 159 of them are marked approximate only because the body grew (rule of the brief: a grown body is approximate). Median growth where the real size is known: width x1.11, depth x1.19. To count a small growth as detailed, change the one line `if (report.grew)` in tools/library/finalize.ts.

The arranged parts did not fit in the real body, so the body was made larger and the entry is marked approximate. Main causes: the builder modules carry their own padding and a 6 mm gap, the arranger puts play and cue beside the pads, and small units pack controls tighter than any builder part allows.

- Pioneer DJ DDJ-FLX10: real 716 x 400 mm, parts need 888 x 446 mm, built at 888 x 446 mm
- AlphaTheta DDJ-GRV6: real 711 x 376 mm, parts need 848 x 388 mm, built at 848 x 388 mm
- Pioneer DJ DDJ-FLX4: real 482 x 273 mm, parts need 614 x 368 mm, built at 614 x 368 mm
- Pioneer DJ DDJ-FLX6-GT: real 676 x 346 mm, parts need 828 x 388 mm, built at 828 x 388 mm
- Pioneer DJ DDJ-FLX6: real 676 x 346 mm, parts need 828 x 388 mm, built at 828 x 388 mm
- AlphaTheta DDJ-FLX2: real 383 x 208 mm, parts need 488 x 278 mm, built at 488 x 278 mm
- Pioneer DJ DDJ-1000: real 708 x 361 mm, parts need 888 x 418 mm, built at 888 x 418 mm
- Pioneer DJ DDJ-800: real 632 x 335 mm, parts need 704 x 366 mm, built at 704 x 366 mm
- Pioneer DJ DDJ-400: real 482 x 272 mm, parts need 614 x 368 mm, built at 614 x 368 mm
- Pioneer DJ DDJ-200: real 378 x 208 mm, parts need 692 x 278 mm, built at 692 x 278 mm
- Pioneer DJ DDJ-RZX: real 945 x 547 mm, parts need 920 x 556 mm, built at 945 x 556 mm
- Pioneer DJ DDJ-RZ: real 870 x 420 mm, parts need 856 x 448 mm, built at 870 x 448 mm
- Pioneer DJ DDJ-RX: real 664 x 353 mm, parts need 684 x 478 mm, built at 684 x 478 mm
- Pioneer DJ DDJ-RR: real 553 x 334 mm, parts need 608 x 478 mm, built at 608 x 478 mm
- Pioneer DJ DDJ-RB: real 483 x 272 mm, parts need 562 x 478 mm, built at 562 x 478 mm
- Pioneer DJ DDJ-XP2: real 333 x 156 mm, parts need 294 x 346 mm, built at 333 x 346 mm
- Pioneer DJ DDJ-XP1: real 333 x 156 mm, parts need 294 x 346 mm, built at 333 x 346 mm
- Pioneer DJ DDJ-REV7: real 732 x 382 mm, parts need 736 x 466 mm, built at 736 x 466 mm
- Pioneer DJ DDJ-REV5: real 736 x 377 mm, parts need 564 x 462 mm, built at 736 x 462 mm
- Pioneer DJ DDJ-REV1: real 526 x 255 mm, parts need 572 x 432 mm, built at 572 x 432 mm
- Pioneer DJ DDJ-1000SRT: real 708 x 361 mm, parts need 888 x 418 mm, built at 888 x 418 mm
- Pioneer DJ DDJ-SZ2: real 870 x 420 mm, parts need 856 x 446 mm, built at 870 x 446 mm
- Pioneer DJ DDJ-SX3: real 664 x 353 mm, parts need 724 x 464 mm, built at 724 x 464 mm
- Pioneer DJ DDJ-SR2: real 554 x 335 mm, parts need 606 x 476 mm, built at 606 x 476 mm
- Pioneer DJ DDJ-SB3: real 483 x 272 mm, parts need 602 x 476 mm, built at 602 x 476 mm
- Pioneer DJ DDJ-SX2: real 664 x 353 mm, parts need 724 x 464 mm, built at 724 x 464 mm
- Pioneer DDJ-SZ: real 870 x 420 mm, parts need 856 x 446 mm, built at 870 x 446 mm
- Pioneer DDJ-SP1: real 310 x 178 mm, parts need 294 x 210 mm, built at 310 x 210 mm
- Pioneer DDJ-S1: real 680 x 318 mm, parts need 672 x 444 mm, built at 680 x 444 mm
- Pioneer DDJ-T1: real 680 x 318 mm, parts need 678 x 386 mm, built at 680 x 386 mm
- Pioneer DDJ-ERGO (ERGO-V / ERGO-K): real 555 x 280 mm, parts need 558 x 442 mm, built at 558 x 442 mm
- Pioneer DDJ-SX: real 664 x 353 mm, parts need 724 x 464 mm, built at 724 x 464 mm
- Pioneer DDJ-SR: real 554 x 319 mm, parts need 606 x 476 mm, built at 606 x 476 mm
- Pioneer DJ DDJ-SB2: real 483 x 272 mm, parts need 602 x 478 mm, built at 602 x 478 mm
- Pioneer DDJ-SB: real 482 x 271 mm, parts need 582 x 478 mm, built at 582 x 478 mm
- Pioneer DJ DJM-S11: real 267 x 452 mm, parts need 504 x 548 mm, built at 504 x 548 mm
- Pioneer DJ DJM-S7: real 267 x 452 mm, parts need 432 x 460 mm, built at 432 x 460 mm
- Pioneer DJ DJM-S5: real 267 x 386 mm, parts need 432 x 400 mm, built at 432 x 400 mm
- Pioneer DJ DJM-S9: real 267 x 407 mm, parts need 432 x 460 mm, built at 432 x 460 mm
- Pioneer DJ DJM-900NXS2: real 333 x 414 mm, parts need 346 x 384 mm, built at 346 x 414 mm
- Pioneer DJ DJM-750MK2: real 329 x 410 mm, parts need 346 x 352 mm, built at 346 x 410 mm
- Pioneer DJ DJM-450: real 230 x 320 mm, parts need 270 x 352 mm, built at 270 x 352 mm
- Pioneer DJ DJM-250MK2: real 230 x 320 mm, parts need 214 x 352 mm, built at 230 x 352 mm
- AlphaTheta euphonia: real 429 x 331 mm, parts need 286 x 394 mm, built at 429 x 394 mm
- Pioneer DJ DJM-TOUR1: real 430 x 507 mm, parts need 370 x 558 mm, built at 430 x 558 mm
- Pioneer DJ RMX-1000: real 334 x 157 mm, parts need 290 x 172 mm, built at 334 x 172 mm
- Pioneer DJ TORAIZ SP-16: real 437 x 261 mm, parts need 446 x 238 mm, built at 446 x 261 mm
- AlphaTheta XDJ-AZ: real 895 x 504 mm, parts need 976 x 538 mm, built at 976 x 538 mm
- Pioneer DJ (now sold as AlphaTheta) OPUS-QUAD: real 926 x 500 mm, parts need 920 x 568 mm, built at 926 x 568 mm
- AlphaTheta OMNIS-DUO: real 500 x 307 mm, parts need 568 x 490 mm, built at 568 x 490 mm
- Pioneer DJ XDJ-RX3: real 728 x 470 mm, parts need 900 x 538 mm, built at 900 x 538 mm
- Pioneer DJ XDJ-XZ: real 879 x 467 mm, parts need 976 x 496 mm, built at 976 x 496 mm
- Pioneer DJ XDJ-RR: real 625 x 389 mm, parts need 660 x 496 mm, built at 660 x 496 mm
- Pioneer DJ CDJ-3000: real 329 x 453 mm, parts need 336 x 456 mm, built at 336 x 456 mm
- Pioneer DJ CDJ-2000NXS2: real 320 x 414 mm, parts need 336 x 402 mm, built at 336 x 414 mm
- Pioneer DJ XDJ-1000MK2: real 305 x 383 mm, parts need 336 x 402 mm, built at 336 x 402 mm
- Pioneer DJ XDJ-700: real 238 x 309 mm, parts need 256 x 386 mm, built at 256 x 386 mm
- Pioneer DJ DJS-1000: real 320 x 422 mm, parts need 446 x 416 mm, built at 446 x 422 mm
- Pioneer DJ PLX-CRSS12: real 453 x 353 mm, parts need 478 x 408 mm, built at 478 x 408 mm
- Pioneer DJ PLX-1000: real 453 x 353 mm, parts need 478 x 364 mm, built at 478 x 364 mm
- Pioneer DJ PLX-500: real 450 x 368 mm, parts need 478 x 366 mm, built at 478 x 368 mm
- Pioneer DJ XDJ-RX2: real 728 x 443 mm, parts need 684 x 520 mm, built at 728 x 520 mm
- Pioneer DJ CDJ-2000NXS: real 320 x 406 mm, parts need 336 x 388 mm, built at 336 x 406 mm
- Pioneer DJ CDJ-2000: real 320 x 406 mm, parts need 336 x 388 mm, built at 336 x 406 mm
- Pioneer DJ CDJ-900NXS: real 305 x 0 mm, parts need 336 x 358 mm, built at 336 x 358 mm
- Pioneer DJ XDJ-1000: real 305 x 383 mm, parts need 336 x 358 mm, built at 336 x 383 mm
- Akai Professional APC40 MKII: real 424 x 254 mm, parts need 374 x 412 mm, built at 424 x 412 mm
- Akai Professional AMX: real 132 x 251 mm, parts need 204 x 394 mm, built at 204 x 394 mm
- Akai Professional AFX: real 133 x 254 mm, parts need 516 x 318 mm, built at 516 x 318 mm
- Akai Professional MPC One (and red MPC One+): real 272 x 272 mm, parts need 264 x 402 mm, built at 272 x 402 mm
- Akai Professional MIDImix: real 239 x 200 mm, parts need 256 x 232 mm, built at 256 x 232 mm
- Akai Professional LPD8 MK2: real 306 x 81 mm, parts need 262 x 128 mm, built at 306 x 128 mm
- Novation Launchpad Pro [MK3]: real 268 x 268 mm, parts need 212 x 300 mm, built at 268 x 300 mm
- Novation Launchpad X: real 241 x 241 mm, parts need 186 x 246 mm, built at 241 x 246 mm
- Novation Launchpad Mini [MK3]: real 180 x 180 mm, parts need 186 x 246 mm, built at 186 x 246 mm
- Novation Launch Control XL 3: real 250 x 239 mm, parts need 244 x 332 mm, built at 250 x 332 mm
- Novation Twitch: real 350 x 350 mm, parts need 516 x 328 mm, built at 516 x 350 mm
- Novation Dicer (pair): real 95 x 95 mm, parts need 184 x 146 mm, built at 184 x 146 mm
- DJ TechTools Midi Fighter Twister: real 154 x 154 mm, parts need 132 x 186 mm, built at 154 x 186 mm
- DJ TechTools Midi Fighter 3D: real 154 x 154 mm, parts need 154 x 244 mm, built at 154 x 244 mm
- DJ TechTools Midi Fighter Spectra: real 154 x 154 mm, parts need 160 x 208 mm, built at 160 x 208 mm
- Ableton Push 3 (controller and standalone): real 380 x 318 mm, parts need 380 x 512 mm, built at 380 x 512 mm
- Behringer CMD Studio 4a: real 430 x 300 mm, parts need 716 x 382 mm, built at 716 x 382 mm
- Behringer CMD MM-1: real 157 x 305 mm, parts need 186 x 322 mm, built at 186 x 322 mm
- Behringer CMD PL-1: real 157 x 305 mm, parts need 238 x 188 mm, built at 238 x 305 mm
- Behringer CMD DC-1: real 157 x 305 mm, parts need 186 x 290 mm, built at 186 x 305 mm
- Gemini SDJ-4000: real 720 x 400 mm, parts need 708 x 490 mm, built at 720 x 490 mm
- Gemini GMX: real 540 x 320 mm, parts need 542 x 338 mm, built at 542 x 338 mm
- Gemini G4V: real 540 x 330 mm, parts need 618 x 366 mm, built at 618 x 366 mm
- Gemini MDJ-900: real 320 x 380 mm, parts need 280 x 418 mm, built at 320 x 418 mm
- Gemini Slate (and 4-channel Slate 4): real 480 x 280 mm, parts need 562 x 370 mm, built at 562 x 370 mm
- Stanton DJC.4: real 410 x 305 mm, parts need 594 x 332 mm, built at 594 x 332 mm
- Stanton SCS.4DJ: real 480 x 330 mm, parts need 542 x 454 mm, built at 542 x 454 mm
- Stanton SCS.3d DaScratch: real 120 x 200 mm, parts need 298 x 222 mm, built at 298 x 222 mm
- Stanton SCS.1d: real 360 x 430 mm, parts need 426 x 362 mm, built at 426 x 430 mm
- Teenage Engineering TP-7 field recorder: real 96 x 68 mm, parts need 108 x 158 mm, built at 108 x 158 mm
- Teenage Engineering TX-6 field mixer: real 90 x 62 mm, parts need 394 x 316 mm, built at 394 x 316 mm
- Faderfox DJ3 (micromodul): real 180 x 105 mm, parts need 504 x 356 mm, built at 504 x 356 mm
- Faderfox PC4: real 180 x 105 mm, parts need 172 x 176 mm, built at 180 x 176 mm
- Faderfox EC4: real 180 x 105 mm, parts need 134 x 224 mm, built at 180 x 224 mm
- Keith McMillen Instruments K-Mix: real 235 x 170 mm, parts need 466 x 284 mm, built at 466 x 284 mm
- Electrix Tweaker: real 300 x 300 mm, parts need 504 x 352 mm, built at 504 x 352 mm
- Livid Instruments Base (I / II): real 330 x 220 mm, parts need 294 x 232 mm, built at 330 x 232 mm
- Intech Studio Grid modular controllers (PO16, BU16, EN16, PBF4, EF44): real 106 x 106 mm, parts need 134 x 302 mm, built at 134 x 302 mm
- monome Grid (128): real 240 x 125 mm, parts need 318 x 174 mm, built at 318 x 174 mm
- Monster (JD Sound) GO-DJ: real 240 x 115 mm, parts need 504 x 346 mm, built at 504 x 346 mm
- Casio XW-DJ1 Trackformer: real 420 x 230 mm, parts need 418 x 344 mm, built at 420 x 344 mm
- Casio XW-J1 Trackformer: real 450 x 240 mm, parts need 562 x 342 mm, built at 562 x 342 mm
- IK Multimedia iRig Mix: real 210 x 110 mm, parts need 174 x 264 mm, built at 210 x 264 mm
- Zomo MC-1000: real 320 x 370 mm, parts need 378 x 280 mm, built at 378 x 370 mm
- Korg KAOSS DJ: real 307 x 158 mm, parts need 458 x 304 mm, built at 458 x 304 mm
- Korg KAOSS PAD KP3+: real 210 x 226 mm, parts need 238 x 222 mm, built at 238 x 226 mm
- Korg nanoKONTROL2: real 325 x 83 mm, parts need 230 x 250 mm, built at 325 x 250 mm
- American Audio (ADJ) VMS4.1: real 482 x 320 mm, parts need 638 x 370 mm, built at 638 x 370 mm
- Akai Professional APC mini mk2: real 237 x 200 mm, parts need 256 x 326 mm, built at 256 x 326 mm
- Behringer B-CONTROL DEEJAY BCD3000: real 410 x 300 mm, parts need 524 x 370 mm, built at 524 x 370 mm
- Stanton SCS.3m DaMix: real 120 x 200 mm, parts need 504 x 318 mm, built at 504 x 318 mm
- Denon DJ Prime 4+: real 728 x 497 mm, parts need 976 x 554 mm, built at 976 x 554 mm
- Denon DJ Prime 4: real 728 x 497 mm, parts need 976 x 554 mm, built at 976 x 554 mm
- Denon DJ Prime 4 G2: real 762 x 497 mm, parts need 816 x 518 mm, built at 816 x 518 mm
- Denon DJ SC Live 4: real 719 x 404 mm, parts need 756 x 490 mm, built at 756 x 490 mm
- Denon DJ SC Live 2: real 678 x 391 mm, parts need 656 x 546 mm, built at 678 x 546 mm
- Denon DJ Prime 2: real 645 x 410 mm, parts need 880 x 494 mm, built at 880 x 494 mm
- Denon DJ Prime Go+: real 411 x 274 mm, parts need 608 x 494 mm, built at 608 x 494 mm
- Denon DJ Prime Go: real 411 x 274 mm, parts need 608 x 494 mm, built at 608 x 494 mm
- Denon DJ SC6000 Prime: real 320 x 463 mm, parts need 430 x 506 mm, built at 430 x 506 mm
- Denon DJ SC6000M Prime: real 320 x 463 mm, parts need 430 x 506 mm, built at 430 x 506 mm
- Denon DJ SC5000 Prime: real 320 x 419 mm, parts need 324 x 564 mm, built at 324 x 564 mm
- Denon DJ SC5000M Prime: real 320 x 419 mm, parts need 324 x 536 mm, built at 324 x 536 mm
- Denon DJ X1850 Prime: real 320 x 0 mm, parts need 370 x 372 mm, built at 370 x 372 mm
- Denon DJ X1800 Prime: real 320 x 0 mm, parts need 370 x 372 mm, built at 370 x 372 mm
- Denon DJ MC7000: real 724 x 406 mm, parts need 724 x 422 mm, built at 724 x 422 mm
- Denon DJ MCX8000: real 729 x 432 mm, parts need 680 x 448 mm, built at 729 x 448 mm
- Denon DJ MC6000MK2: real 460 x 254 mm, parts need 812 x 328 mm, built at 812 x 328 mm
- Hercules DJControl T10: real 800 x 400 mm, parts need 836 x 444 mm, built at 836 x 444 mm
- Hercules DJControl Inpulse T7: real 652 x 350 mm, parts need 716 x 442 mm, built at 716 x 442 mm
- Hercules DJControl Inpulse T7 Premium Edition: real 652 x 350 mm, parts need 716 x 442 mm, built at 716 x 442 mm
- Hercules DJControl Inpulse 500: real 542 x 296 mm, parts need 624 x 424 mm, built at 624 x 424 mm
- Hercules DJControl Inpulse 500 Silver Edition: real 542 x 296 mm, parts need 624 x 424 mm, built at 624 x 424 mm
- Hercules DJControl Inpulse 300 MK2: real 480 x 290 mm, parts need 584 x 478 mm, built at 584 x 478 mm
- Hercules DJControl Inpulse 200 MK3: real 320 x 195 mm, parts need 516 x 320 mm, built at 516 x 320 mm
- Hercules DJControl Inpulse 200 MK2: real 320 x 195 mm, parts need 516 x 318 mm, built at 516 x 318 mm
- Hercules DJControl Mix Ultra: real 315 x 174 mm, parts need 488 x 278 mm, built at 488 x 278 mm
- Hercules DJControl Mix: real 340 x 100 mm, parts need 500 x 356 mm, built at 500 x 356 mm
- Hercules DJControl Starlight: real 340 x 100 mm, parts need 500 x 356 mm, built at 500 x 356 mm
- Hercules DJControl Inpulse 300: real 480 x 290 mm, parts need 584 x 478 mm, built at 584 x 478 mm
- Hercules DJControl Inpulse 200: real 320 x 196 mm, parts need 516 x 318 mm, built at 516 x 318 mm
- Reloop Mixon 8 Pro: real 657 x 391 mm, parts need 748 x 376 mm, built at 748 x 391 mm
- Reloop Ready: real 325 x 220 mm, parts need 488 x 430 mm, built at 488 x 430 mm
- Reloop Buddy: real 325 x 220 mm, parts need 496 x 390 mm, built at 496 x 390 mm
- Reloop Mixtour Pro: real 129 x 310 mm, parts need 496 x 418 mm, built at 496 x 418 mm
- Reloop Elite: real 290 x 414 mm, parts need 560 x 402 mm, built at 560 x 414 mm
- Reloop RMX-95: real 322 x 387 mm, parts need 346 x 322 mm, built at 346 x 387 mm
- Reloop KUT: real 254 x 355 mm, parts need 280 x 322 mm, built at 280 x 355 mm
- Reloop Beatpad 2: real 460 x 325 mm, parts need 608 x 344 mm, built at 608 x 344 mm
- Reloop Terminal Mix 8: real 525 x 362 mm, parts need 728 x 424 mm, built at 728 x 424 mm
- Reloop Touch: real 594 x 377 mm, parts need 632 x 552 mm, built at 632 x 552 mm
- Reloop Neon: real 223 x 123 mm, parts need 186 x 182 mm, built at 223 x 182 mm
- Reloop RP-8000 MK2: real 458 x 354 mm, parts need 478 x 460 mm, built at 478 x 460 mm
- Reloop RP-7000 MK2: real 458 x 354 mm, parts need 478 x 368 mm, built at 478 x 368 mm
- Reloop Spin: real 370 x 260 mm, parts need 358 x 346 mm, built at 370 x 346 mm
- Reloop RP-7: real 350 x 270 mm, parts need 362 x 346 mm, built at 362 x 346 mm
- Reloop Tape 2: real 103 x 14 mm, parts need 84 x 60 mm, built at 103 x 60 mm
- Reloop Mixon 4: real 657 x 376 mm, parts need 668 x 332 mm, built at 668 x 376 mm
- Reloop RMX-10 BT: real 180 x 260 mm, parts need 174 x 346 mm, built at 180 x 346 mm
- Reloop RP-5000 MK4: real 450 x 354 mm, parts need 478 x 364 mm, built at 478 x 364 mm
- Reloop RP-2000 MK4: real 450 x 352 mm, parts need 478 x 366 mm, built at 478 x 366 mm
- Native Instruments Traktor Kontrol S4 MK3: real 542 x 339 mm, parts need 638 x 520 mm, built at 638 x 520 mm
- Native Instruments Traktor Kontrol S3: real 544 x 316 mm, parts need 672 x 368 mm, built at 672 x 368 mm
- Native Instruments Traktor Kontrol S2 MK3: real 486 x 265 mm, parts need 568 x 368 mm, built at 568 x 368 mm
- Native Instruments Traktor MX2: real 511 x 323 mm, parts need 602 x 336 mm, built at 602 x 336 mm
- Native Instruments Traktor Z1 MK2: real 129 x 323 mm, parts need 162 x 306 mm, built at 162 x 323 mm
- Native Instruments Traktor X1 MK3: real 129 x 323 mm, parts need 212 x 300 mm, built at 212 x 323 mm
- Native Instruments Traktor Kontrol S8: real 585 x 388 mm, parts need 684 x 482 mm, built at 684 x 482 mm
- Native Instruments Traktor Kontrol F1: real 120 x 294 mm, parts need 154 x 400 mm, built at 154 x 400 mm
- Native Instruments Traktor Kontrol Z1: real 120 x 294 mm, parts need 162 x 306 mm, built at 162 x 306 mm
- Native Instruments Traktor Kontrol X1 MK2: real 120 x 294 mm, parts need 186 x 220 mm, built at 186 x 294 mm
- Native Instruments Traktor Kontrol S4 MK2: real 500 x 322 mm, parts need 600 x 552 mm, built at 600 x 552 mm
- Native Instruments Traktor Kontrol S2 MK2: real 438 x 308 mm, parts need 524 x 418 mm, built at 524 x 418 mm
- Native Instruments Traktor Kontrol S4 (MK1): real 500 x 322 mm, parts need 638 x 396 mm, built at 638 x 396 mm
- Native Instruments Traktor Kontrol S2 (MK1): real 438 x 308 mm, parts need 562 x 396 mm, built at 562 x 396 mm
- Native Instruments Maschine Mikro MK3: real 320 x 177 mm, parts need 250 x 184 mm, built at 320 x 184 mm
- Numark Mixstream Pro+: real 566 x 284 mm, parts need 648 x 560 mm, built at 648 x 560 mm
- Numark Mixstream Pro Go: real 566 x 284 mm, parts need 648 x 560 mm, built at 648 x 560 mm
- Numark Mixstream Pro: real 566 x 284 mm, parts need 648 x 560 mm, built at 648 x 560 mm
- Numark NS4FX: real 597 x 274 mm, parts need 764 x 398 mm, built at 764 x 398 mm
- Numark Mixtrack Platinum FX: real 536 x 246 mm, parts need 664 x 438 mm, built at 664 x 438 mm
- Numark Mixtrack Pro FX: real 536 x 246 mm, parts need 664 x 438 mm, built at 664 x 438 mm
- Numark NS6II: real 607 x 345 mm, parts need 668 x 366 mm, built at 668 x 366 mm
- Numark NS7III: real 754 x 462 mm, parts need 736 x 500 mm, built at 754 x 500 mm
- Numark NV II: real 554 x 339 mm, parts need 618 x 418 mm, built at 618 x 418 mm
- Numark Mixtrack Pro 3: real 544 x 231 mm, parts need 562 x 368 mm, built at 562 x 368 mm
- Numark Mixtrack 3: real 544 x 231 mm, parts need 562 x 368 mm, built at 562 x 368 mm
- Numark Party Mix II: real 325 x 197 mm, parts need 484 x 302 mm, built at 484 x 302 mm
- Numark Party Mix Live: real 326 x 256 mm, parts need 484 x 302 mm, built at 484 x 302 mm
- Numark DJ2GO2 Touch: real 314 x 86 mm, parts need 500 x 310 mm, built at 500 x 310 mm
- Numark Scratch: real 244 x 306 mm, parts need 356 x 400 mm, built at 356 x 400 mm
- Numark M6 USB: real 320 x 280 mm, parts need 314 x 342 mm, built at 320 x 342 mm
- Numark M4: real 254 x 300 mm, parts need 246 x 322 mm, built at 254 x 322 mm
- Numark PT01 Scratch: real 302 x 302 mm, parts need 346 x 346 mm, built at 346 x 346 mm
- Numark NTX1000: real 450 x 352 mm, parts need 478 x 366 mm, built at 478 x 366 mm
- Numark TT250USB: real 450 x 352 mm, parts need 478 x 366 mm, built at 478 x 366 mm
- Numark NDX500: real 216 x 296 mm, parts need 266 x 314 mm, built at 266 x 314 mm
- Numark Mixtrack Platinum: real 544 x 231 mm, parts need 562 x 396 mm, built at 562 x 396 mm
- Numark NV: real 554 x 339 mm, parts need 684 x 396 mm, built at 684 x 396 mm
- Numark Party Mix: real 325 x 197 mm, parts need 504 x 342 mm, built at 504 x 342 mm
- Numark DJ2GO2: real 314 x 86 mm, parts need 504 x 342 mm, built at 504 x 342 mm
- RANE PERFORMER: real 783 x 402 mm, parts need 816 x 402 mm, built at 816 x 402 mm
- RANE FOUR: real 783 x 402 mm, parts need 812 x 462 mm, built at 812 x 462 mm
- RANE ONE MKII: real 674 x 345 mm, parts need 700 x 462 mm, built at 700 x 462 mm
- RANE ONE: real 674 x 345 mm, parts need 700 x 462 mm, built at 700 x 462 mm
- RANE SYSTEM ONE: real 737 x 403 mm, parts need 718 x 586 mm, built at 737 x 586 mm
- RANE TWELVE MKII: real 413 x 368 mm, parts need 478 x 444 mm, built at 478 x 444 mm
- RANE TWELVE: real 413 x 368 mm, parts need 478 x 396 mm, built at 478 x 396 mm
- RANE SEVENTY-TWO MKII: real 285 x 445 mm, parts need 504 x 552 mm, built at 504 x 552 mm
- RANE SEVENTY-TWO: real 284 x 445 mm, parts need 504 x 552 mm, built at 504 x 552 mm
- Roland DJ-808: real 668 x 427 mm, parts need 724 x 460 mm, built at 724 x 460 mm
- Roland DJ-707M: real 474 x 331 mm, parts need 672 x 364 mm, built at 672 x 364 mm
- Roland DJ-505: real 530 x 402 mm, parts need 578 x 454 mm, built at 578 x 454 mm
- Roland DJ-202: real 478 x 297 mm, parts need 562 x 372 mm, built at 562 x 372 mm
- Roland DJ-99: real 224 x 306 mm, parts need 174 x 330 mm, built at 224 x 330 mm
- Allen & Heath Xone:96: real 336 x 410 mm, parts need 392 x 350 mm, built at 392 x 410 mm
- Allen & Heath Xone:92 MK2: real 320 x 358 mm, parts need 394 x 354 mm, built at 394 x 358 mm
- Allen & Heath Xone:92: real 320 x 358 mm, parts need 394 x 398 mm, built at 394 x 398 mm
- Allen & Heath Xone:PX5: real 320 x 376 mm, parts need 350 x 322 mm, built at 350 x 376 mm
- Allen & Heath Xone:43C: real 320 x 370 mm, parts need 350 x 322 mm, built at 350 x 370 mm
- Allen & Heath Xone:43: real 320 x 370 mm, parts need 350 x 322 mm, built at 350 x 370 mm
- Allen & Heath Xone:K3: real 135 x 358 mm, parts need 580 x 392 mm, built at 580 x 392 mm
- Allen & Heath Xone:K2: real 135 x 358 mm, parts need 580 x 358 mm, built at 580 x 358 mm
- Allen & Heath Xone:K1: real 135 x 358 mm, parts need 580 x 358 mm, built at 580 x 358 mm
- MasterSounds Linear 4V: real 350 x 282 mm, parts need 274 x 310 mm, built at 350 x 310 mm
- PLAYdifferently MODEL 1: real 320 x 0 mm, parts need 430 x 288 mm, built at 430 x 288 mm
- Technics SL-1200MK7 / SL-1210MK7: real 453 x 353 mm, parts need 478 x 368 mm, built at 478 x 368 mm
- Technics SL-1200GR2 / SL-1210GR2: real 453 x 372 mm, parts need 478 x 370 mm, built at 478 x 372 mm
- Technics SL-1200MK2 / SL-1210MK2: real 453 x 360 mm, parts need 478 x 364 mm, built at 478 x 364 mm
- Audio-Technica AT-LP140XP: real 452 x 352 mm, parts need 478 x 364 mm, built at 478 x 364 mm
- Audio-Technica AT-LP1240-USB XP: real 450 x 352 mm, parts need 478 x 368 mm, built at 478 x 368 mm
- Stanton STR8.150 M2 (STR8.150 MK2): real 450 x 353 mm, parts need 478 x 368 mm, built at 478 x 368 mm
- Stanton ST.150 M2 (ST.150 MK2): real 450 x 353 mm, parts need 478 x 368 mm, built at 478 x 368 mm
- Vestax PDX-3000 / PDX-3000MKII: real 450 x 370 mm, parts need 478 x 412 mm, built at 478 x 412 mm
- Vestax QFO (QFO LE): real 440 x 440 mm, parts need 478 x 498 mm, built at 478 x 498 mm
- Vestax Controller One: real 450 x 370 mm, parts need 478 x 366 mm, built at 478 x 370 mm
- Vestax Handy Trax: real 350 x 265 mm, parts need 348 x 346 mm, built at 350 x 346 mm
- Vestax VCI-100 (and VCI-100MKII): real 350 x 250 mm, parts need 454 x 310 mm, built at 454 x 310 mm
- Vestax VCI-300 (and VCI-300MKII): real 425 x 293 mm, parts need 672 x 334 mm, built at 672 x 334 mm
- Vestax VCI-380: real 450 x 330 mm, parts need 562 x 340 mm, built at 562 x 340 mm
- Vestax VCI-400: real 457 x 330 mm, parts need 764 x 334 mm, built at 764 x 334 mm
- Vestax Typhoon: real 380 x 265 mm, parts need 488 x 314 mm, built at 488 x 314 mm
- Vestax Spin (and Spin2): real 380 x 265 mm, parts need 488 x 314 mm, built at 488 x 314 mm
- Vestax PMC-05Pro III (PMC-05 Pro family: 05Pro, 05ProII, 05ProSL, 05ProD): real 254 x 335 mm, parts need 186 x 358 mm, built at 254 x 358 mm
- Vestax PMC-05Pro IV: real 254 x 335 mm, parts need 186 x 358 mm, built at 254 x 358 mm
- Vestax PMC-07 Pro (incl. ISP edition, 07ProD): real 254 x 335 mm, parts need 186 x 358 mm, built at 254 x 358 mm
- MWM Phase Essential / Phase Ultimate: real 122 x 71 mm, parts need 122 x 104 mm, built at 122 x 104 mm
- Audio Innovate Innofader Pro 2: real 78 x 26 mm, parts need 96 x 60 mm, built at 96 x 60 mm
- Audio Innovate Innobender and Mini Innofader family: real 78 x 13 mm, parts need 96 x 60 mm, built at 96 x 60 mm
- Stokyo Record Mate (RM-1B): real 381 x 216 mm, parts need 364 x 346 mm, built at 381 x 346 mm
- Korg KAOSS DJ: real 307 x 158 mm, parts need 484 x 420 mm, built at 484 x 420 mm
- Mixars LTA (straight arm): real 450 x 353 mm, parts need 478 x 368 mm, built at 478 x 368 mm
- Mixars STA (S-arm): real 450 x 353 mm, parts need 478 x 368 mm, built at 478 x 368 mm
- Mixars Duo MKII: real 265 x 400 mm, parts need 432 x 386 mm, built at 432 x 400 mm
- Mixars Primo: real 540 x 330 mm, parts need 592 x 364 mm, built at 592 x 364 mm
- Ortofon Concorde MkII (Mix, DJ, Club, Scratch, Digital): real 58 x 18 mm, parts need 122 x 104 mm, built at 122 x 104 mm
- Technics SL-1200MK5 / SL-1210MK5 / SL-1210M5G (and MK3D, MK6): real 453 x 360 mm, parts need 478 x 364 mm, built at 478 x 364 mm
- Vestax PDX-2000 / PDX-2000MKII (Pro): real 450 x 370 mm, parts need 478 x 366 mm, built at 478 x 370 mm

## Engine disagreements

Rules that fired as an error on a conversion that follows the research data. 4 models needed the engine's own fixes. Each line: rule, headline, how many models, fixes applied, first models.

- `addon.connection` "No way to connect it": 4 models. Fixes applied: Add a USB port. For example audio-innovate-innofader-pro-2, audio-innovate-mini-innofader-innobender, jesse-dean-jddx2rs, ortofon-concorde-mkii.

### Warnings left on converted builds (not errors, listed so the rules can be checked)

- `mix.blend`: 2 models

### Still failing after fixes (0)

None.

## Price estimate against list price (information only)

237 models have a list price in the research. Median of our estimate divided by list price: 1.49. Our estimate is a made-to-order price, so it is expected to sit above mass-produced gear.

Ten furthest from the median:

| Model | List price USD | Our estimate USD | Ratio |
|---|---|---|---|
| rane-mp2015 | 2899 | 590 | 0.20 |
| teenage-engineering-tp-7 | 1499 | 310 | 0.21 |
| pioneer-dj-djm-tour1 | 5999 | 1300 | 0.22 |
| alphatheta-euphonia | 3799 | 870 | 0.23 |
| alphatheta-djm-v5 | 2199 | 560 | 0.25 |
| numark-dj2go2 | 79 | 640 | 8.10 |
| numark-pt01-scratch | 129 | 1030 | 7.98 |
| pioneer-dj-djm-v10-lf | 3299 | 920 | 0.28 |
| numark-dj2go2-touch | 79 | 600 | 7.59 |
| pioneer-dj-djm-v10 | 3199 | 1040 | 0.33 |

## What the builder cannot express yet (for CORE-GEAR)

- Density. Real gear packs controls tighter than the catalog parts allow: a channel strip is 253 to 314 mm deep whatever the fader length, every part carries its own padding plus a 6 mm gap, and auto-arrange always puts the mixer in one column with browse on top and the crossfader below. This is why most bodies grow (median about 13% wider and 26% deeper than the real unit). A "compact" strip (knobs closer, 200 mm deep) and a tighter arrange mode would let most two-deck controllers keep their real size.
- The growth comes from the dedicated parts, not from the generic leftovers: of 46 grown models that carry leftover banks, none would keep its real size with the banks left off (measured). 49 grown models are within 10% of the real width and depth.
- Auto-arrange stacks generic banks in one column under the mixer. The library therefore places leftover banks itself (core/library/index.ts `place`): first in free room on the real faceplate, then in rows in front of or beside the layout. Pressing "Tidy up" (autoArrange) on a library build stays valid for all 369, but on 24 of them the body gets over 30% wider or deeper. A "banks" row in arrange.ts that wraps at the body width would fix that. When auto-arrange cannot place a build at all, the library packs the parts in rows (a turntable as platter, tonearm, pitch fader in one row).
- Battle mixers: pad blocks are mapped to `pads` on decks 1 and 2 of a mixer base, and auto-arrange puts them left and right of the mixer, so the body gets much wider than a real 10 inch mixer. Pads above the faders (inside the mixer column) are not possible.
- More than 8 channels (none in the library after the limit was raised from 6), tonearm on the left, dust covers, feet, batteries, phone slots, removable stands, indicator lights: left out (the "dropped" column above).
- Four-deck controllers with two platters are built as two decks with a `deck-select` part on each (layer switch), and the list shows the real deck count.
- Player with two layers (dual-layer media players) is built as one deck.
- Legends: maker names for controls ("X-PAD", "MAG FOUR") are never printed. Banks made from leftover rows carry no title.
- `standalone: true` in the research means "works without a computer". For mixers, turntables and add-on units that is not the builder's standalone mode (playing from USB or SD), so they are built with `system.mode` controller. Only all-in-ones, players and standalone controllers get standalone or hybrid, with a screen, a browse knob and a media slot.
- Turntable height: the published height includes the dust cover, so the plinth is capped at 100 mm.
- The list shows the size the build really opens at. `sizeKnown` is true only when that is the published size (the body did not grow).
- Colour: only the first listed finish is used. Two-tone bodies and coloured special editions are not shown.

## How the mapping decides (short)

- Category to base: controller and all-in-one to `controller` (all-in-one and standalone units get `system.mode` standalone or hybrid, a screen, a browse knob and a media slot), mixer to `mixer`, media-player to `player`, turntable to `turntable`, the rest to `addon` unless the unit has decks and at least two channels.
- Jog: nearest named size within 7 mm of the real diameter, otherwise the exact diameter as a custom size. Platter: 12, 10 or 7 inch or the exact diameter. Pitch and channel faders: named travel when within about 5 mm, otherwise exact custom travel. Pads: the real rows x columns per deck. EQ bands from the knob count per channel.
- Screens: per-deck screens to `deck-display`, one shared screen to `main-display` (nearest size, or exact diagonal), small effect displays to the screen of `fx-unit`, on-jog displays to the jog centre screen.
- Sockets: master outputs, booth, headphone sizes, mic, line and phono inputs, media slots, link, USB and MIDI ports and the power supply are read from the io list. Where the list is empty the unit gets what its kind always has.
- Few or no component rows: decks get jog, pitch fader, play and cue; mixers and controllers with channels get strips, a master section and a crossfader; standalone units get a screen and a browse knob. Those entries are approximate, and the section "Parts filled in" counts each assumption.
- Fixes of the rules engine are applied when a faithful conversion still has an error, then written into data.json, so opening an entry never needs a fix round.

## Rules that changed while this was built

- The checklist threw on bases `turntable` and `addon` early in the round (fixed by CORE-GEAR since). buildRecord catches an engine exception and reports it instead of failing the whole list.
- `standalone.display` and `standalone.browse` fired on 38 mixers and turntables while the research flag `standalone` was read as the builder's standalone mode. That was a mapping error, corrected in the converter (see above), not a rule error.
- `mix.blend` (warning now): two controllers with two decks and no mixer section (Akai AFX, Denon DJ DN-HC4500) have no crossfader and no channel faders in real life. The rule asks for one. They are kept as the real units are.
- `addon.connection`: four analogue add-ons (two replacement crossfaders, a reverse switch, a cartridge) have no USB, MIDI or audio socket in real life. The engine asks for a way to connect, so its fix (a USB port) is applied and they are approximate.
- SIZE_LIMITS moved twice during the round. The list sizes of pocket units follow the live minimum, so run `node tools/library/convert.mjs` again after any change to SIZE_LIMITS, MAX_CHANNELS or a module footprint (the library test reports "listed ... built ..." when the list drifts more than 60 mm from what is built).
