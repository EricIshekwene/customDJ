# 02 — Club media players, standalone decks and all-in-ones

Internal research (brand names allowed here only). Researched 2026-12-17.
**(unverified)** = memory / estimate, not confirmed by a source this session.

## 1. What a club media player is

One deck in its own box: screen + jog + transport + tempo, with media slots and a network port. Two to four of
them sit either side of a separate mixer. No mixer controls on the unit (no channel fader, no EQ). The whole
industry copies the same portrait layout, which is why DJs can walk up to any booth.

## 2. Layout zones (portrait unit, as the DJ sees it)

| Zone | Position | Controls (names from the CDJ-3000 control list) |
|---|---|---|
| Media | top-left | USB slot + USB STOP, SD slot + SD STOP (CDJ-3000); 3000X: USB-A + USB-C, no SD |
| Source / browse keys | above or left of screen | SOURCE, BROWSE, TAG LIST, PLAYLIST, SEARCH, MENU |
| Main screen | top centre, tilted toward DJ | 9″ or 10.1″ touch: waveform, library |
| Browse encoder | right of screen | BROWSE ROTARY (push), BACK, TAG TRACK, TRACK FILTER, SHORTCUT |
| Hot cues | **one row of 8 (A–H) directly under the screen** | HOT CUE A–H, CUE/LOOP CALL ◀ ▶, DELETE, MEMORY |
| Loop | left, above transport | LOOP IN, LOOP OUT, RELOOP/EXIT, 4-BEAT LOOP, 8-BEAT LOOP, BEAT JUMP ◀ ▶ |
| Search | left column | TRACK SEARCH ◀◀ ▶▶, SEARCH ◀ ▶, DIRECTION (reverse lever) |
| Transport | **bottom-left** | CUE (upper), PLAY/PAUSE (lower) — large round lit buttons |
| Jog | centre-bottom | 206 mm jog with centre LCD, JOG MODE (vinyl/CDJ), JOG ADJUST (tension), VINYL SPEED ADJ (touch/release brake) |
| Sync | right, above tempo | BEAT SYNC, MASTER, KEY SYNC |
| Tempo | **right edge** | TEMPO slider, TEMPO RANGE, MASTER TEMPO (key lock), TEMPO RESET |
| Misc | around jog | SLIP, QUANTIZE, TIME MODE, SHIFT |
| Rear | not on faceplate | RCA analog out, coaxial digital out, LAN, USB-B, power |

Maps to capabilities: `deck.play`, `deck.cue`, `deck.jog`, `deck.scratch`, `deck.pitchBend`, `deck.tempo`,
`deck.keylock`, `deck.sync`, `deck.loop`, `deck.beatjump`, `deck.hotcues`, `deck.search`, `deck.censor`
(DIRECTION/reverse), `deck.slip`, `deck.shift`, `deck.display`, `display.main`, `display.touch`,
`browse.encoder`, `browse.load`, `browse.view`. A pure player has **no** `mix.*` capability.

## 3. Reference single players

W×D×H mm. Price = US street/MSRP seen this session unless marked.

| Model | W×D×H mm | kg | Main screen | Jog | Hot cues | Media | Link / network | Audio out | USD |
|---|---|---|---|---|---|---|---|---|---|
| Pioneer DJ CDJ-3000 | 329×453×118 | 5.5 | 9″ HD LCD touch | 206 mm mechanical, centre LCD (playhead + artwork), tension knob | 8 buttons A–H under screen | USB-A, SD (≤ 32 GB per SD spec) | Gigabit LAN (1000BASE-T), Pro DJ Link up to 6 players | RCA 2.0 Vrms + coaxial S/PDIF 96 kHz/24-bit | 2,549 (retailer listing title) |
| AlphaTheta CDJ-3000X | 344.6×490.4×130.1 | 6.0 | 10.1″ capacitive touch (16 tracks in browse) | 206 mm class (unverified), wider tension range, rebuilt play/cue buttons | 8 buttons A–H | USB-A + USB-C (flash), **no SD**; Wi-Fi, NFC touch-point, cloud/streaming | LAN + Wi-Fi | RCA + coaxial | 2,999 |
| Pioneer DJ XDJ-1000MK2 | 305×382.5×110 | 3.7 | 7″ LCD touch | "8-inch", same size as CDJ-2000NXS2 jog (206 mm) | 8 (on touchscreen, unverified) | USB only | LAN 100BASE-TX | RCA + coaxial | 1,259 |
| Pioneer DJ XDJ-700 | ~238×308×106 (unverified; spec page fetch blocked) | ~2.0 (unverified) | 7″ touch | compact jog (unverified size) | on touchscreen (unverified) | USB | LAN | RCA | discontinued (unverified) |
| "CDJ-1500X" | — | — | — | — | — | — | — | — | not researched: could not confirm this model or its specs this session |
| Denon DJ SC6000 Prime | 320×419×135 | 3.99 | 10.1″ HD multi-touch | 8.5″ marketed (spec: platter 8.0″/204 mm) static capacitive metal, 3.5″ centre display | 8 performance **pads** under the jog (count unverified) | 3× USB-A, SD, internal 2.5″ SATA bay | Ethernet + Wi-Fi, up to 4 linked | 2× RCA + 2× coaxial (dual-layer: two decks from one unit) | ~1,699 (unverified) |
| Denon DJ SC6000M Prime | 319.5×463.3×151.2 | 7.01 | 10.1″ (257 mm) | 8.5″ (216 mm) **motorized** metal platter, vinyl + quick-release lock, torque adjust, motor on/off | 8 pads (unverified) | same as SC6000 | same | same | ~1,899 (unverified) |

Tempo fader: 100 mm travel on the full-size players **(unverified)**; ranges ±6 / ±10 / ±16 / WIDE on the CDJ
family **(unverified numbers; TEMPO RANGE button verified)**; Denon ±4/8/10/20/50/100 % (unverified).

Footprint rule: a full-size player is ~320–345 wide × 420–490 deep × 118–150 tall, 4–7 kg. Width is set by
jog Ø 206 + tempo lane (~45) + left button column (~55) + margins.

## 4. All-in-ones (two/four players + mixer in one box) — contrast

| Model | W×D×H mm | kg | Screens | Jog | Decks / ch | Cue triggers | Media | USD |
|---|---|---|---|---|---|---|---|---|
| AlphaTheta XDJ-AZ | 895×504.1×133.4 | 13.5 | 10.1″ capacitive touch | 206 mm | 4 / 4 | 8 back-lit rubber performance pads per deck (hot cue, beat loop, slip loop, beat jump) | 2× USB-A, USB-C, LAN, Wi-Fi 2.4/5 GHz | 3,449 |
| Pioneer DJ XDJ-RX3 | 728.1×469.5×118.4 | 9.3 | 10.1″ touch + jog-centre LCDs | "6-inch" (retailer spec) | 2 / 2 (+aux) | 8 pads per deck, 6 pad modes | 2× USB-A, USB-B | 2,269 |
| Pioneer DJ Opus Quad | 925.7×499.7×142 | 13.2 | 10.1″ touch + a deck screen above each jog | 206 mm (8.1″), club-style mechanical feel | 4 / 4 | **club-style hot cue buttons above the jogs** | USB 3.2 rear + 2× USB 2.0 top, USB-C to computer, Wi-Fi, Bluetooth in; no SD | ~3,299 (unverified) |
| Denon DJ Prime 4+ | 728.5×496.8×103.6 | 9.7 | 10.1″ touch (adjustable angle) + small in-jog artwork screens | ~6″ capacitive "controller-style" (size unverified) | 4 / 4 | 8 pads per deck under the jogs (count unverified) | 4× USB, SD, 2.5″ SATA bay, Wi-Fi, Ethernet | ~2,000–2,470 (Prime 4 G2 listed 2,469; Prime 4+ delisted) |
| Denon DJ SC Live 4 | 719×404×99 (28.3×15.9×3.9 in) | 5.8 (12.8 lb) | 7″ touch | 6″ with central LCD | 4 / 4 | 8 pads per deck | SD + 2× USB, Wi-Fi, **built-in speakers** | 1,277–1,299 |
| Numark Mixstream Pro+ | — | — | 7″ touch | 6″ capacitive | 2 / 2 | 4 pads per deck | SD + 2× USB-A, Wi-Fi, built-in speakers | 699 |

Digital DJ Tips on Opus Quad vs Prime 4: Opus is "bigger, angled, curved, more spacious", club-style jogs that
"feel more mechanical", hot-cue buttons above the jogs, no SD/drive bay; Prime 4 is flatter, more crowded, has
performance pads under the jogs, SD slot and SATA bay, adjustable screen.

All-in-one footprint: 2-ch ≈ 720–730 × 400–470; 4-ch flagship ≈ 895–925 × 500 × 133–142, 13 kg.

## 5. What every player has vs what varies

**Always:** screen; jog with pitch-bend on the rim; PLAY/PAUSE + CUE bottom-left; tempo fader on the right with
key lock; loop in/out; cue memory (≥ 4, 8 on current gear); browse encoder + back; at least one USB media slot;
analog RCA out; a link port.

**Varies:**
- Screen 7″ → 9″ → 10.1″; resistive/LCD touch → capacitive multi-touch.
- Jog: mechanical 206 mm (CDJ family) vs capacitive static (SC6000) vs motorized (SC6000M).
- Cue triggers: **hard buttons in a row under the screen** (CDJ family, Opus Quad) vs **rubber pads under the
  jog** (Denon, XDJ-RX3, XDJ-AZ).
- Media: SD being dropped (3000 has it; 3000X, Opus Quad, XDJ-AZ do not); USB-C arriving; Wi-Fi/NFC/cloud on
  the newest; SATA bay only on Denon.
- Dual-layer (two decks from one unit) only on Denon.
- Built-in speakers only on entry standalone units.

## 6. Commonalities → rules for the validity engine

- A player base needs `deck.play`, `deck.cue`, `deck.jog` (or it is not a deck) → error if missing.
- A standalone player needs `deck.display` / `display.main` **and** `browse.encoder` (or `display.touch`):
  without a screen and a way to browse it cannot pick a track → error. (A controller may omit both; the laptop
  is the screen.)
- `deck.tempo` expected; if present on a player-style base, travel < 60 mm → warn ("club players use a long
  tempo fader for manual beat-matching").
- Transport convention: PLAY bottom-left, CUE directly above it; tempo on the right edge; hot cues in a row under
  the screen. Deviations are allowed → info only.
- `deck.hotcues`: 8 is the current norm (4 on older gear) → info if fewer than 4.
- A single player has no `mix.*`; if the user adds a channel strip + crossfader and a second deck it becomes an
  all-in-one → reclassify / info, and then the controller rules in 01 §8 apply (cue button per channel,
  headphone level, master level).
- Motorized platter ⇒ mains power, body height ≥ ~150 mm class (SC6000M is 151 mm vs 135 mm static) and
  + ~3 kg → price/weight bump; warn if chassis height < ~80 mm with a motorized platter.
- 206 mm jog + right-hand tempo lane ⇒ faceplate width ≥ ~305 mm (XDJ-1000MK2 is the narrowest full-jog unit).
- 10.1″ screen (~218×136 mm active + bezel) ⇒ faceplate width ≥ ~320 mm in portrait players.
- Screen ≥ 7″ ⇒ not bus-powered.
- Media slots sit top-left and must stay reachable (not under the DJ's forearm) → info if placed at the front edge.

## Sources

- https://www.pioneerdj.com/en/product/player/cdj-3000/black/specs/
- https://manualslib.com/manual/1909473/Pioneer-Dj-Cdj-3000.html?page=83 (CDJ-3000 manual specifications page)
- https://virtualdj.com/manuals/hardware/pioneer/cdj3k/controls.html (CDJ-3000 control list)
- https://virtualdj.com/manuals/hardware/alphatheta/cdj3000x/controls.html (CDJ-3000X control list)
- https://www.zzounds.com/item--APTCDJ3000X
- https://zzounds.com/item--PIOXDJ1000MK2
- https://www.pioneerdj.com/en-gb/product/player/xdj-1000mk2/black/specifications/
- https://im.static-thomann.de/pics/atg/atgdata/document/misc/482556_dj_sc6000_summary_en.pdf
- https://www.zzounds.com/item--DENSC6000MPRIME
- https://alphatheta.com/en/product/all-in-one-dj-systems/xdj-az/ · https://www.zzounds.com/item--APTXDJAZ
- https://www.pioneerdj.com/en-us/product/all-in-one-system/xdj-rx3/black/specs/ · https://www.sweetwater.com/store/detail/XDJRX3
- https://www.pioneerdj.com/en/product/all-in-one-system/opus-quad/black/specifications/
- https://www.digitaldjtips.com/pioneer-dj-opus-quad-vs-denon-dj-prime-4/
- https://www.zzounds.com/item--DENPRIME4PLUS · https://www.zzounds.com/item--DENSCLIVE4
- https://www.digitaldjtips.com/2019/07/the-3-different-types-of-jogwheel-in-digital-dj-gear/

Gaps: XDJ-700 spec page could not be fetched (session web-fetch budget ran out) — its row is from memory.
"CDJ-1500X" was not researched. Tempo fader travel and tempo-range percentages were not confirmed by a fetched
page. Prime 4+ width is printed as "5728.47 mm" on the retailer page (typo; 28.68 in = 728.5 mm used).
