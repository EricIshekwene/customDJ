# 01 — DJ controllers: anatomy, reference specs, invariants

Internal research. Brand names allowed here only (never in `src/` or UI strings).
Researched 2026-12-17. Numbers without a mark were read from a manufacturer or retailer page this session
(see Sources). **(unverified)** = from memory / estimate, not confirmed this session.

## 1. What a controller is

A controller is two (or four) **decks** plus a **mixer section** in one chassis, driving software on a
laptop/phone (or, for standalone "all-in-ones", an internal computer — see 02). Audio interface is built in.
The DJ never sees the electronics; what matters is which controls exist, where they are and how they feel.

## 2. Anatomy — sections and what each does

| Section | Typical position | Contains | Capabilities (types.ts) |
|---|---|---|---|
| Jog / platter | centre of each deck, the biggest object | jog wheel, sometimes centre display, vinyl/jog-mode button, slip | `deck.jog`, `deck.scratch`, `deck.pitchBend`, `deck.slip`, `deck.display` |
| Transport | bottom-left of each deck (club layout) | PLAY/PAUSE (lower), CUE (above it), often SYNC and SHIFT nearby | `deck.play`, `deck.cue`, `deck.sync`, `deck.shift` |
| Tempo | right edge of each deck (club) or horizontal across the deck top (battle) | tempo fader, key lock / master tempo, tempo range, pitch-bend ± on some | `deck.tempo`, `deck.keylock` |
| Performance pads | 2×4 grid under the jog (club) or in the mixer section / above platter (battle) | 8 pads per deck + pad-mode buttons (hot cue, loop/roll, sampler, stems, beat jump, pad FX) | `deck.pads`, `deck.hotcues`, `deck.sampler`, `deck.stems`, `deck.beatjump` |
| Loop | above the jog or beside pads | loop in/out, auto-loop encoder or 4-beat button, ½× / 2× | `deck.loop` |
| Deck utilities | deck top | deck select (1/3, 2/4), load, beat jump, censor/reverse, search strip | `deck.deckSelect`, `deck.load`, `deck.censor`, `deck.needleSearch`, `deck.search` |
| Mixer channel strip | centre, one per channel | trim, EQ hi/mid/low, filter/colour knob, headphone cue button, channel fader, level meter | `mix.trim`, `mix.eq`, `mix.filter`, `mix.cue`, `mix.channelFader`, `mix.meter` |
| Crossfader | bottom centre of mixer | horizontal fader; curve/reverse on scratch-oriented units | `mix.crossfader`, `mix.crossfaderAssign` |
| Master / monitor | mixer top or right | master level, booth level, headphone level, cue/master mix, master meter, mic level/EQ | `mix.masterLevel`, `mix.boothLevel`, `mix.headphoneLevel`, `mix.headphoneMix`, `mix.masterMeter`, `mix.micLevel`, `mix.micEq` |
| Browse | top centre of mixer (or beside screen) | push encoder, load A/B buttons, back/view | `browse.encoder`, `browse.load`, `browse.view` |
| FX | top of each deck (older 4-knob units), right of mixer (club beat-FX column), or paddles beside the crossfader area (battle) | FX select, beat ÷/×, level/depth, on/off or paddle | `fx.unit`, `fx.beatFx`, `fx.colorFx`, `fx.paddle`, `mix.fxAssign` |
| Screens | in jog centre, above jog, or between decks | waveform / deck info / library | `deck.display`, `display.main`, `display.touch` |
| Rear / front panel | not on faceplate | master XLR/RCA, booth TRS, phones 6.35 + 3.5 mm (front), mic, line/phono in, USB, power | — |

## 3. Reference controllers

W×D×H in mm. Price = US street price seen on a retailer page (or MSRP) — estimate, moves constantly.

| Model | Tier | W×D×H mm | kg | Jog Ø | Jog type | Decks / mixer ch | Pads per deck | Faders | Screens | Motorized | Audio I/O (user-visible) | Power | Software | USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AlphaTheta DDJ-FLX2 | entry / mobile | 383.2×208×48.2 | 1.2 | 106 mm | capacitive | 2 / 2 | 8 | short tempo, std crossfader | none | no | master 3.5 mm, phones 3.5 mm; Bluetooth for phones | USB bus 5 V 500 mA | rekordbox, djay, Serato DJ Lite, Traktor Play | 159 sale / 189 list |
| Pioneer DJ DDJ-FLX4 | entry | 482×272.8×59.2 | 2.1 | 132 mm | capacitive | 2 / 2 | 8 | short tempo, std crossfader | none | no | master RCA, phones, mic ¼″ TRS, USB-C | USB bus | rekordbox, Serato DJ Lite, djay, Traktor Play | ~329 (unverified) |
| Hercules DJControl Inpulse 500 | entry+ | 542×296×70 | 3.2 | 140 mm (5.5″) | capacitive | 2 / 2 | 8 (count unverified) rubber RGB | std | none | no | master ¼″ + RCA, phones ¼″ + 3.5 mm, mic (balanced), aux in | USB bus | Serato DJ Lite, DJUCED | 264 sale / 300 list |
| Pioneer DJ DDJ-FLX6-GT | mid, 4-ch | 676×345.7×68.7 | 3.8 | 206 mm | capacitive, full-size | 4 / 4 | 8 | std | none (jog centre has cue-point marker display, unverified) | no | master RCA, booth RCA, phones ¼″ + 3.5 mm, mic ¼″ | USB bus (unverified) | rekordbox, Serato DJ Pro, VirtualDJ, Traktor (mapping) | ~699 (unverified; now in manufacturer "archive") |
| NI Traktor Kontrol S4 MK3 | mid, 4-ch | 542×339×60.5 | 4.3 | ~140 mm (unverified; not stated by NI) | motorized capacitive "Haptic Drive" with RGB LED ring | 4 / 4 | 8 RGB | carbon "Longlife Carbon Protect" line faders, curve-adjust crossfader | 2 small colour deck displays in mixer | yes (haptic; 3 modes: jog, turntable, beatgrid) | master XLR + RCA, booth ¼″, phones ¼″ + 3.5 mm, 2 phono/line + 2 line in, 2 mic | PSU required | Traktor Pro 3 | 999 (retailer stored copy) |
| Pioneer DJ DDJ-REV5 | upper-mid, battle | 736×377.2×73.4 | 6.2 | 206 mm | capacitive, full-size | 2 decks (4-deck control) / 2 | 8 (in mixer section; Piano Play uses all 16) | Magvel crossfader | none | no | master XLR (+RCA unverified), aux in, 2× USB-B | adapter (unverified) | Serato DJ Pro, rekordbox (both unlock) | ~1,099 (unverified) |
| Pioneer DJ DDJ-FLX10 | flagship club-style | 716×400.3×73.4 | 6.7 | 206 mm | mechanical-feel, CDJ-style, on-jog colour display + coloured jog ring | 4 / 4 | 8 back-lit rubber | Magvel crossfader (unverified), long tempo | 2 on-jog LCDs (deck info / waveform / artwork / logo) | no | master XLR or RCA, line, phono, 2 mic, USB-C, DMX out | DC 12 V 3 A adapter | rekordbox, Serato DJ Pro, djay Pro | 1,729 |
| Pioneer DJ DDJ-REV7 | flagship battle | 732×382.2×82.4 | 10.7 | 7″ (178 mm) | motorized, acrylic top plate with vinyl-like texture, 2 slip sheets, hi/low torque, 33⅓/45 | 2 / 2 (4-deck control) | 8 (in mixer section) | Magvel Fader Pro crossfader with tension control, per-channel upfader curve | 2× 3.5″ on-jog LCD | yes (always on) | master XLR + RCA, booth ¼″ TRS, phones ¼″ + 3.5 mm, 2 line/phono RCA, 2 mic, aux RCA, 2× USB-B | external PSU 24 V 1 A | Serato DJ Pro, rekordbox | 1,999 |
| Rane One MKII | flagship battle, 2-ch | 674×345×124.3 | 10.68 | 7.2″ (183 mm) | motorized high-torque, real slipmat + spindle | 2 / 2 | 8 velocity-sensitive RGB, 10 modes | MAG FOUR crossfader (tension adj.), Precision Feel upfaders, contour + reverse | OLED display(s) | yes (can be switched off) | main XLR, booth XLR, master RCA, phones ¼″ + ⅛″, 2 mic combo, aux RCA, 2 CD/phono RCA, 2× USB-B | IEC inlet, 50 W | Serato DJ Pro | 1,699 |
| Rane Four | flagship 4-ch, static | 782.3×403.8×106.6 | 8.27 | 8.5″ (216 mm) | capacitive static, 320×240 colour LCD in centre | 4 / 4 | 8 RGB, 9 modes, OLED strip above pads | MAG FOUR crossfader, 4 std channel faders | 2 jog LCDs + 8–9 OLEDs (128×32) | no | main XLR + RCA, booth ¼″, phones ¼″ + ⅛″, 2 mic combo, 2 line/phono RCA, 2× USB-B | IEC inlet, 20 W | Serato DJ Pro | ~1,499–1,699 (unverified; delisted at zZounds) |
| Rane Performer | flagship 4-ch, motorized | 780×402×104 (30.72×15.84×4.08 in) | 12.8 (28.2 lb) | 7″ (178 mm) | motorized die-cast aluminium, magnetically attached acrylic disc, slip rings (plastic or felt) | 4 / 4 | 8 RGB, 9 modes | MAG FOUR crossfader with external tension knob; 4 Precision Feel dual-rail upfaders, reversible, cut-in 0–100 % | 2× 3.5″ on-jog LCD + 9 OLEDs (128×32) | yes | main XLR + RCA, booth ¼″, phones ¼″ + ⅛″, 2 mic combo, 2 line/phono RCA, 2× USB-B | IEC inlet, 20 W | Serato DJ Pro | 1,899 (was 1,999) |
| Numark Mixstream Pro+ (standalone, contrast) | entry standalone | not found (ship box 28×16×7 in) | — | 6″ (152 mm) | capacitive | 2 / 2 | 4 | std | 7″ touch | no | 2 XLR, RCA, phones ¼″ + ⅛″, mic ¼″, 2 USB-A, SD, built-in speakers, Wi-Fi | adapter (unverified) | Engine DJ (standalone) | 699 |

Other jog sizes from the manufacturer comparison grid: DDJ-REV1 154 mm, DDJ-800 153 mm, DDJ-SX3 / SR2 149 mm,
DDJ-1000 206 mm, DDJ-GRV6 206 mm (711.4×375.9×75.7 mm, 4.6 kg).

Size ladder that falls out of the table (useful for chassis presets):

| Class | Width | Depth | Height | Weight |
|---|---|---|---|---|
| Pocket 2-ch | ~380 | ~210 | ~48 | 1.2 kg |
| Entry 2-ch | ~480–545 | ~270–300 | ~60–70 | 2–3 kg |
| Mid 4-ch | ~540–680 | ~340 | ~60–70 | 4 kg |
| Pro 4-ch / battle | ~715–785 | ~375–405 | ~73–125 | 6–13 kg |

## 4. What every controller has vs what varies

**Always present (even on the 1.2 kg unit):**
- Two decks, each with a jog wheel, PLAY/PAUSE, CUE, a tempo fader, and a way to load a track.
- A mixer with one channel fader per channel, a crossfader, per-channel EQ (3-band on almost everything; 2-band
  only on the very smallest), a headphone-cue button per channel, headphone level, master level.
- A browse encoder (or at least load buttons) — the DJ must be able to pick a track without the trackpad.
- Performance pads: 8 per deck is the norm; 4 per deck on compact/standalone-entry units (Mixstream Pro+).
- Headphone out and a master out; USB.

**Varies with tier:**
- Jog size (106 → 132 → 140–154 → 178–183 motorized → 206 → 216 mm) and jog technology (02/04).
- Channel count (2 or 4), trim knobs, channel level meters (entry units often have only a master meter or none).
- Filter knob per channel (near-universal above pocket size), dedicated FX section, paddles.
- Booth output and control, mic count (0–2), mic EQ, line/phono inputs (pro tiers only).
- Screens: none → on-jog LCD → deck screens → large touchscreen (standalone).
- Fader technology: carbon → contactless magnetic (04).
- Power: USB bus up to ~4 kg / no motors / no big screens; adapter or IEC inlet above that. Every motorized or
  screen-heavy unit in the table needs mains power.
- Chassis: all-plastic → metal top plate → all-metal (06).

## 5. Battle layout vs club layout

| | Club layout | Battle (scratch) layout |
|---|---|---|
| Models | DDJ-FLX4/6/10, Traktor S4, Rane Four, most controllers | DDJ-REV1/5/7; Rane One/Performer are hybrids |
| Tempo fader | vertical, right edge of each deck | **horizontal, across the top of the deck** (REV7: "horizontal pitch faders at the top"), mimicking a turntable rotated 90° |
| Pads | 2×4 under the jog | **in the mixer section**, above the channel faders, like a battle mixer (REV5/REV7). Rane One/Performer keep pads under the platter |
| Area round the platter | busy (loop, pads, transport) | deliberately clear so hands do not hit buttons while scratching |
| Mixer | narrow strips, FX column on right | full-width 2-channel battle mixer: big clear crossfader zone, FX paddles/levers, curve + reverse + tension |
| Jog | static, any size | large; motorized on flagships |
| Transport | bottom-left | still bottom-left of the deck; start/stop styled like a turntable button on motorized units |

Rane One vs REV7 (Digital DJ Tips head-to-head): One = "traditional controller layout, pitch faders right of
the jogs, pads underneath", all-metal, motor can be disabled, touch strips for scrubbing. REV7 = battle layout,
metal + plastic mix, motor always on, no touch strip (shift + jog to scrub).

## 6. Mirrored vs identical decks

- **Identical (non-mirrored)** is the modern standard: both decks are the same layout shifted sideways, exactly
  like two club players either side of a mixer. Tempo fader is on the **right** of both decks; transport on the
  **left** of both. Muscle memory transfers to club gear. All models in §3 are identical-deck.
- **Mirrored**: deck B is the mirror image of deck A (tempo faders on both outer edges, transport toward the
  outside or the centre). Found on older / compact designs (e.g. Vestax VCI-100, early Numark Mixtrack —
  unverified). Keeps the mixer area symmetrical but breaks club muscle memory.
- Product implication: default to identical; mirrored is a legitimate user choice → *info* notice, not an error.

## 7. Crossover features DJs ask for

| Feature | What it is physically | Seen on |
|---|---|---|
| Stems controls | dedicated buttons to mute/solo drums / vocal / inst (FLX10 "ACTIVE PART", "PART ISO", "FX PART SELECT", "PART INSTANT DOUBLES"); Rane: STEM SPLIT buttons, instant Acapella / Instrumental buttons, STEM LEVEL (EQ knobs become stem levels), stems pad mode | FLX10, REV5, Rane One MKII / Four / Performer |
| Auto BPM transition / sync | SYNC button per deck is near-universal; REV5 adds "Auto BPM Transition" (tempo glides to the other deck over N bars) | everything / REV5 |
| Touch / paddle FX | spring-loaded lever: pull = momentary, push away = latch ("LOCK ON") | REV5/REV7, DJM-S7/S11, Rane battle range |
| Touch FX strip / X-pad | touch strip that sets beat division or FX depth | club mixers (DJM-900NXS2 X-Pad), some controllers |
| On-jog displays | round/rect LCD in the jog centre: playhead needle, waveform, artwork, BPM, logo | FLX10, REV7 (3.5″), Performer (3.5″), Rane Four (320×240) |
| Paddles | see 04 | battle units |
| Merge FX / one-knob build-ups | one big knob that runs a filter + FX + sample build | FLX6-GT (unverified detail) |
| Piano Play / pitch play | pads play a cue at semitone offsets | REV5 |
| Scratch helpers | Smart Fader / Smart Scratch | FLX4, Mixstream Pro+ |
| Deck 3/4 switching | deck-select buttons, colour-coded | all 4-deck-control units |
| Built-in DMX | lighting output on the controller | FLX10 |

## 8. Commonalities → rules for the validity engine

Errors (a build is not a usable deck/mixer without these):
- Every deck has `deck.play` and `deck.cue`. On nearly all gear they sit **bottom-left of the deck**, CUE directly
  above PLAY. Missing = error; unusual position = user choice (info at most).
- Every deck has `deck.tempo` (a fader; an encoder-only tempo exists on a few pocket units but is a downgrade →
  warn if tempo is absent and `deck.sync` is absent too; error only if neither).
- Every deck needs a way to manipulate time: `deck.jog` (or a touch strip as a minimal substitute → warn).
- A controller has ≥ 2 decks **and** a mixer part: `mix.channelFader` per channel, `mix.crossfader` (rotary-style
  builds may omit the crossfader → warn, not error), `mix.masterLevel`, `mix.headphoneLevel` and `mix.cue` per
  channel (no cue = cannot pre-listen → error for controller/mixer bases).
- `browse.encoder` or `deck.load` must exist on a controller (otherwise it cannot load a track from the hardware
  → warn).

Consistency (warn):
- Channel count should equal or exceed deck count that is simultaneously audible; 4 decks on a 2-channel mixer is
  valid only with `deck.deckSelect`.
- Decks should match each other (same jog size, same pad count) — mismatch is allowed, flag as info.
- `deck.pads` count: 8 per deck is the norm; 4 is valid on compact; other counts → info.
- `mix.eq` on every channel; channels with a fader but no EQ → warn.
- `mix.headphoneMix` (cue/master blend) expected whenever `mix.cue` exists → warn if missing.
- Motorized jog (`motorized: true`) or any screen ≥ 7″ ⇒ power must be mains/adapter, not bus → error if the
  build claims bus power. Motorized platters seen only at 7″–8.5″ (and 12″ on turntable-style controllers) → warn
  below ~150 mm.
- Jog Ø must fit the deck: deck width ≥ jog Ø + ~60 mm (tempo fader lane) on club layout; chassis depth ≥ jog Ø
  + ~120 mm when pads sit under the jog (derived from FLX10: 206 mm jog in a 400 mm deep body; FLX4: 132 mm in
  273 mm).
- 206 mm jogs appear only in bodies ≥ ~676 mm wide (FLX6-GT) → warn if narrower with two 206 mm jogs + mixer.
- Battle layout signature: horizontal tempo at deck top + pads in mixer zone + magnetic crossfader. A "battle"
  preset with a carbon crossfader → warn ("scratch-grade crossfader recommended").
- Paddles (`fx.paddle`) need an `fx.unit`/`fx.beatFx` to act on → warn if orphaned.
- Stems controls need `deck.stems` capability on the deck they point to → info.

## Sources

- https://www.pioneerdj.com/en-us/product/controller/ddj-flx4/black/specifications/
- https://www.pioneerdj.com/en/product/controller/ddj-flx10/black/specs/
- https://www.pioneerdj.com/en-au/product/controller/archive/ddj-flx6-gt/graphite/specifications/
- https://www.pioneerdj.com/en/product/controller/ddj-rev5/black/specifications/
- https://www.pioneerdj.com/en-us/landing/comparison/dj-controller/ (jog sizes, pads, weights grid)
- https://www.zzounds.com/item--APTDDJFLX2 · https://www.zzounds.com/item--PIODDJREV7
- https://www.zzounds.com/item--RNEPERFORMER · https://www.zzounds.com/item--RNEONEMKII · https://www.zzounds.com/item--RNEFOUR
- https://www.zzounds.com/item--NATTRAKKONS4 · https://www.zzounds.com/item--HERDJCINPULSE500 · https://www.zzounds.com/a--4000174/item--NUMMIXSTRMPROPLS
- https://www.guitarcenter.com/Pioneer-DJ/DDJ-FLX10-4-Channel-Performance-DJ-Controller-for-Rekordbox-DJ-and-Serato-DJ-Pro-Black-1500000393527.gc
- https://www.juno.co.uk/junodaily/2024/08/02/rane-performer-review
- https://www.digitaldjtips.com/2022/01/head-to-head-pioneer-dj-ddj-rev7-vs-rane-one/
- https://wearecrossfader.co.uk/blog/pioneer-dj-ddj-rev7-review/ · https://www.red-dot.org/project/ddj-rev7-55615
- https://www.thomann.de/be/onlineexpert_page_dj_controllers_types_of_controls.html

Not found this session: Rane Performer spec text on rane.com (page returned no specs — retailer data used);
FLX4 / FLX6-GT / REV5 / Rane Four current prices; Mixstream Pro+ body dimensions; S4 MK3 jog diameter.
Note: the manufacturer comparison grid parsed "4" pads per deck for REV5/REV7; product pages describe 8
performance pads per deck (2 rows of 4) — 8 is used above.
