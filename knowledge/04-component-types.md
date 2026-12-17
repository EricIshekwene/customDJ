# 04 — User-facing component types

One section per primitive the product can place. Dimensions in mm. Researched 2026-12-17.
**(unverified)** = from memory / measured by eye from product photos / computed, not confirmed by a source this
session. Manufacturers almost never publish control dimensions, so most cap and pad sizes below are estimates —
treat them as sensible defaults, not specs. Mapping to `types.ts` primitive fields is given per section.

## 1. Jog wheels / platters (`JogPrim`)

### Sizes actually shipped

| Ø mm | Inches | Class | Examples (source) |
|---|---|---|---|
| 106 | 4.2 | pocket | DDJ-FLX2, DDJ-200 (maker comparison grid) |
| 132 | 5.2 | entry | DDJ-FLX4, DDJ-400 (grid) |
| 140 | 5.5 | entry+ | Hercules Inpulse 500 (retailer spec); Traktor S4 MK3 approx. (unverified) |
| 149–154 | ~6 | mid | DDJ-SX3/SR2 149, DDJ-800 153, DDJ-REV1 154 (grid); Mixstream Pro+ and XDJ-RX3 "6-inch" (retailer) |
| 178 | 7 | motorized battle | DDJ-REV7, Rane Performer |
| 183 | 7.2 | motorized battle | Rane One / One MKII |
| 206 | 8.1 | **club full-size** | CDJ-3000 family, Opus Quad, XDJ-AZ, DDJ-FLX6/FLX10/REV5/1000 (maker pages) |
| 204–216 | 8–8.5 | large static / motorized | Denon SC6000 (marketed 8.5″; spec sheet says platter 8.0″/204 mm), SC6000M 8.5″/216 mm motorized, Rane Four 8.5″ static |
| 305 | 12 | turntable-style controller | Rane Twelve (Digital DJ Tips) |

Thomann's guide: for scratching a jog "should be at least as large as your hand"; a few-centimetre "jog dial"
is enough for navigation only; large versions go "up to about 7″ with a vinyl surface and motor".

### Technologies (what the DJ feels)

| Type | How it senses | Feel | Used on |
|---|---|---|---|
| Capacitive (static) | metal/metallised top is a touch sensor; no moving switch | lightest touch stops the track; cheap, robust, silent; easy to touch by accident | most controllers (FLX2/4/6, REV5), Prime 4, SC6000, Rane Four |
| Mechanical (pressure) | top plate travels a fraction of a mm onto a switch | needs slight pressure → fewer accidental stops; slightly noisier (bearings); the club reference feel | CDJ/XDJ players; DDJ-1000, FLX10 on controllers |
| Motorized | platter spins at 33⅓/45 under a slip layer; hand holds the top disc while the platter keeps turning | closest to a turntable; torque adjustable; heavy (adds kilograms, needs mains power) | REV7, Rane One/Performer, SC6000M, Rane Twelve |
| Motorized haptic | motor gives resistance/ticks rather than constant spin | simulated nudge feel, haptic cue markers | Traktor S4 MK3 |
| Legacy non-touch | bearing only, no touch detection | pitch-bend only, no scratching | very old/cheap units |

### Top surface (`top`)

- `touch-metal`: brushed/spun aluminium or metallised plastic disc — standard capacitive look.
- `vinyl`: real or moulded vinyl-groove disc. REV7: "acrylic top plate with a vinyl-like finish", reviewers call
  it "real vinyl" surfaces, lifts off magnetically, plastic slip sheets beneath. Performer: "textured acrylic
  with an etched vinyl finish", magnetically attached, slip rings in plastic or felt change the drag. Rane One:
  full slipmat + centre spindle like a turntable. SC6000M: "vinyl design with a quick-release lock".
- `textured`: moulded micro-texture plastic (entry).
- `acrylic`: clear/smoked acrylic disc (Performer/REV7 style) — also the natural place for custom engraving.
- SC6000 static top is described by a user as "a bit too slippery and vinyl-like" versus the grippier CDJ-3000.

### Side wall / grip (`side`) — what the reference platters look like

| Product | Side of platter | Confidence |
|---|---|---|
| DDJ-REV7 | "tapered edges marked with **strobe dots**" like a turntable platter; hollow outer steel platter; white position marks at 12 and 2 o'clock on the deck | verified (Digital DJ Tips review; We Are Crossfader) |
| Rane One / Performer | die-cast aluminium platter that "looks and feels just like the real thing, on a smaller scale"; turntable-style edge (rows of strobe-style dots) | material verified (Mixdown); dot pattern **(unverified)** from photos |
| Rane Four | static 8.5″ black jog, vinyl-textured glossy top, plain satin side with fine grip texture | **(unverified)** — no text source found this session |
| CDJ-3000 / club 206 mm | black plastic outer ring with a row of scalloped **finger dimples** round the shoulder; smooth sloped wall; illuminated ring round the centre LCD | **(unverified)** from product photos; no text source |
| Entry controllers | fine vertical ribbing (coin-edge) on a plastic wall, or rubberised ring | **(unverified)** |

→ maps to `side`: `dimpled` (turntable strobe dots: REV7, Rane), `finger-grooves` (club player), `ribbed`
(entry), `knurled` (premium metal), `smooth`. Thomann lists surfaces as "roughened, rubber-coated, or grooved".

### Centre and ring

- `center: 'lcd'`: 3.5″ colour LCD on REV7 and Performer and SC6000 (89 mm diag.); Rane Four 320×240; CDJ-3000
  centre LCD shows playhead + artwork; FLX10 modes: deck info, waveform, artwork, logo.
- `center: 'led-marker'`: rotating LED "needle" (FLX6 style, unverified); `logo`: printed/etched.
- `ring`: RGB ring round the jog (S4 MK3; FLX10 ring changes colour with active stem part; SC6000 deck-colour
  ring unverified).
- Height above faceplate: ~12–18 mm capacitive, ~20–25 mm club, 25–35 mm motorized **(unverified)**.

### Tension / feel adjust (`tensionAdjust`)

- CDJ-3000: JOG ADJUST knob (light ↔ heavy) beside the jog; CDJ-3000X "wider range of tension adjustment".
- Motorized: torque high/low (REV7), adjustable torque (Rane One, SC6000M); slip-ring choice (Performer).
- Entry capacitive jogs: no adjust.

### Tiers

1. small capacitive plastic (106–132) → 2. mid capacitive with metal top (140–154) → 3. full-size capacitive
206 → 4. full-size mechanical 206 with LCD + tension knob → 5. motorized 7–8.5″ with vinyl top.

## 2. Performance pads (`PadPrim`)

- Layout: 2 rows × 4 = 8 per deck is the norm (Thomann: "usually two rows of four pads per side"); 4 per deck
  on compact/standalone-entry (Mixstream Pro+: "8 dual-layer pads total, 4 per deck"); 16 total on battle mixers
  (8 per side).
- Size **(unverified, by eye)**: pocket ~18–20 mm; entry ~22–24 mm; pro controllers and battle mixers ~26–30 mm;
  MPC-style ~30 mm. Gap 3–5 mm → pitch ≈ pad + 4 mm (≈ 30–34 mm on pro units). REV7 pads are "the same size and
  quality as the DJM-S7's".
- Materials: `rubber` (opaque rubber, lit edge/legend — "back-lit rubber Performance Pads" on FLX10/REV5/XDJ-AZ),
  `translucent` (fully lit silicone, RGB — Rane, Traktor, Hercules "rubber RGB pads"), `hard` (clicky caps —
  club-player hot-cue buttons are this class).
- LED: single colour on entry; RGB above; colour encodes pad mode / cue colour.
- Velocity: Rane One MKII and Seventy list "velocity-sensitive" pads; Thomann: velocity matters for samples,
  "not needed for simple cue jumps". Most rekordbox-oriented pads are plain switches.
- Pad modes (legends on the mode buttons): HOT CUE, PAD FX, BEAT JUMP, SAMPLER, BEAT LOOP / ROLL, SLICER, SAVED
  LOOP, KEY SHIFT / PITCH PLAY (Piano Play on REV5), STEMS, SCRATCH BANK, COMBO (S11: up to 4 modes at once).
  Rane: 9–10 modes; XDJ-RX3: 6 modes.
- Feel difference: translucent silicone = soft, quiet, slightly spongy; MPC-style thick rubber = firm with
  velocity; hard cap = positive click, best for exact cue hits, worst for finger drumming.

## 3. Transport buttons (`ButtonPrim`, roles `play`, `cue`)

- Club players: two **large round hard-plastic buttons with a lit ring**, CUE above PLAY/PAUSE, bottom-left.
  Ø ≈ 30–34 mm **(unverified)**. Hard click, long travel; CDJ-3000X advertises "rebuilt play and cue buttons".
  PLAY lit green, CUE lit amber/orange on that family (unverified colours).
- Controllers: same position; smaller. Round Ø ~20–26 mm or rounded rectangles ~22×14 → 30×18 mm
  **(unverified)**; rubber/silicone with LED on entry (`style: 'rubber'`), hard cap on pro (`'hard'`).
- Motorized units: a turntable-style START/STOP rectangle (~40×25 mm, unverified) plus CUE.
- Small function buttons (sync, shift, loop, mode): tact style ~10×10 to 16×10 mm **(unverified)**, 15–20 mm pitch.
- Thomann: illuminated rubber buttons with status display are standard; some controllers use arcade buttons
  (`style: 'arcade'`, typically 24–30 mm Sanwa-class, unverified).

## 4. Hot cue buttons (role `hotcue-n`)

- Club players: **8 buttons A–H in one row directly under the screen** (CDJ-3000 and 3000X: "HOT CUE A-H";
  maker: "arranged left to right under the waveform"). Small rectangular hard caps with RGB light,
  ~18×10 mm, ~24 mm pitch **(unverified)** — the row spans roughly the 9–10″ screen width.
- Older players (CDJ-2000NXS2): 4 buttons (A–D) + bank, on the left edge (unverified).
- Opus Quad: club-style hot cue buttons above the jogs; Prime 4: pads under the jogs (Digital DJ Tips).
- Controllers: hot cues live on the pads (pad mode HOT CUE).
- Rule of thumb: hot-cue *buttons* = club player idiom; *pads* = controller idiom. Either satisfies
  `deck.hotcues`.

## 5. Tempo faders (`FaderPrim`, `cap: 'tempo'`)

| Travel | Where | Notes |
|---|---|---|
| ~45 mm | pocket/entry controllers | coarse: at ±8 % range one mm ≈ 0.36 % → hard to beat-match by hand |
| ~60 mm | mid controllers | workable |
| **100 mm** | club players, pro controllers, SC6000 | reference for manual beat-matching **(100 mm unverified this session; widely quoted)** |

- Thomann: "for manual beat matching … an 80–100 mm high-resolution tempo fader"; high-res = 14-bit MIDI.
- Ranges on club players: ±6 %, ±10 %, ±16 %, WIDE (±100 %) selected with TEMPO RANGE **(values unverified this
  session; the TEMPO RANGE, MASTER TEMPO and TEMPO RESET controls are verified in the control list)**. Denon
  SC6000: ±4/8/10/20/50/100 % (unverified).
- Centre: older players had a mechanical centre click; current club players have **no detent** and use a
  TEMPO RESET button + LED instead (verified control exists). Controllers: usually a soft centre detent or a
  centre LED; pitch faders with "LED direction indicators" help on 2-ch controllers (Thomann).
- Orientation: vertical on the right edge (club); horizontal at deck top (battle; REV7 verified).
- Cap: low, wide, ribbed "tempo" cap ~24×12 mm (unverified), distinct from line-fader caps so hands tell them
  apart blind.
- Direction convention: toward the DJ = faster (+) on club players and nearly all controllers (unverified).

## 6. Line (channel) faders (`cap: 'line'`)

- Travel: **45 mm** on DJM-style club mixers and most controllers (unverified number); **60 mm** on Allen & Heath
  Xone ("60 mm linear VCA, replaceable", verified) and on long-fader variants (see 03).
- Tech tiers: carbon track (entry; NI markets "Longlife Carbon Protect") → conductive plastic (pro club) →
  contactless magnetic (Rane MAG FOUR on Seventy channel faders; Rane "Precision Feel" dual-rail magnetically
  tension-adjustable faders on Performer / One MKII).
- Adjusters: channel-fader curve knob (DJM-S11 "CH 1/2 CURVE"), reverse switch, cut-in 0–100 % (Performer menu),
  tension by screws under the faceplate (Performer) .
- Pitch between channel faders = channel pitch (see 03): ~40–52 mm on club mixers (estimate), wider on battle.
- Feel: club DJs want light, smooth, slightly damped; scratch DJs want very light, short cut-in.

## 7. Crossfaders (`cap: 'cross'`, `orientation: 'horizontal'`)

| Tech | Product | Facts |
|---|---|---|
| Magvel (magnetic, contactless) | Pioneer DJ DJM-A9 ("third-generation MAGVEL FADER"), 900NXS2, 750MK2, 450, 250MK2, V10 | on every current DJM incl. the entry models (maker comparison table) |
| Magvel Fader Pro | DJM-S7 / S11 / S5, DDJ-REV7 | FEELING ADJUST knob (mechanical weight), CURVE knob, reverse switch |
| Rane MAG FOUR | Seventy, Seventy-Two (MKII), One, Four, Performer | "patented magnetic position sensing" + Hall sensor, contactless, "smooth & silent", adjustable magnet tension, digital endpoint adjust, wide fader tang; spare part US$109 |
| Innofader (Audio Innovate) | aftermarket; Xone:96 ("InnoFader Mini with cut adjustment"), Xone:92 MK2 ("custom mini innoFADER Pro") | Innofader Pro2 US$169.99; body 77.5×13×45 mm; cut-in accuracy ±0.05 mm; separate left/right cut controls |
| Carbon / conductive plastic | entry controllers | wears, bleeds when dirty; fine for blending |

- Travel: ~45 mm is the standard crossfader stroke (Xone:96 spec lists "45 mm" crossfader; others unverified).
- Controls around it: curve (smooth ↔ sharp cut), reverse (hamster), cut-in / cut lag (distance before sound
  opens, ~1 mm on scratch units, unverified), tension/feel, channel assign switches (A / THRU / B) per channel.
- Feel: scratch = feather-light, sharp cut-in, zero bleed; club = light resistance, smooth curve; rotary purists
  = no crossfader at all.
- Clear zone: battle mixers keep ~50 mm (unverified) free either side and above the crossfader.

## 8. Rotary pots and caps (`KnobPrim`)

| Use | Cap Ø (grip) | Detent | Notes |
|---|---|---|---|
| Small trim / mic / FX param | ~11–12 mm | no | `cap: 'slim'` |
| EQ hi/mid/low, trim (club) | ~15–16 mm grip, ~19–20 mm skirt | **yes, centre** | rubberised soft-touch caps; DJM-A9 widens EQ knob spacing |
| Filter / colour FX | ~20–26 mm, taller | **yes, centre** (bipolar LPF ↔ HPF) | DJM-A9 "Center Lock" holds colour knob at 12 o'clock |
| Master / booth / level | ~15–20 mm | no | |
| Rotary-mixer channel level | ~32–40 mm | no | large aluminium or Bakelite-style caps; MP2015 "classic-spun aluminum knob caps" (verified) |

All Ø values **(unverified)**. Shaft: 6 mm D-shaft is the common fit for replacement caps (unverified).
Vertical pitch between EQ knobs ≈ 24–30 mm on club mixers (unverified).
Thomann: EQ/filter knobs "often have a neutral detent at 12 o'clock"; FX knobs need not click; "rubber-coated
caps grip better than smooth plastic"; metal shafts bolted to the panel last longer than plastic shafts.
Aftermarket: coloured "Chroma Caps" style knobs/fader caps (DJ TechTools) are the established mod → `cap: 'chroma'`.
EQ ranges: club 3-band EQ −26 dB to +6 dB; isolator mode −∞ to +6 dB (DJM-900NXS2, verified).

## 9. Encoders (`EncoderPrim`)

- Browse: stepped push-encoder, Ø ~18–28 mm, usually top-centre of the mixer on controllers and right of the
  screen on players ("BROWSE ROTARY" on CDJ-3000). Knurled aluminium on pro, soft-touch plastic on entry.
- Loop: stepped push-encoder (turn = halve/double, push = on/off) on Serato-style and Denon/NI decks; the
  CDJ family uses buttons instead (LOOP IN / OUT / RELOOP, 4-beat and 8-beat loop buttons — verified).
- Beat / FX time: stepped encoder or ◀ ▶ buttons.
- Thomann: encoders are endless, "usually stepped", suit browsing and loop length; some have push and touch
  sensing. S4 MK3-style touch-sensitive knobs exist.

## 10. Touch strips (`TouchStripPrim`)

- Needle search: horizontal strip ~100–150 mm × 8–10 mm above or below the jog (older CDJ, DDJ-SX line,
  unverified sizes); on current club players needle search moved onto the touchscreen waveform.
- Rane One: touch strips for scrubbing (verified); REV7 has none.
- Club mixer X-Pad (DJM-900NXS2 "14 Beat FX via the X-Pad"): vertical/diagonal strip selecting beat division.
- LEDs under the strip show position on better units.

## 11. FX paddles / levers (`SwitchPrim`, `style: 'paddle'`)

- 3 positions: centre off; **pull toward DJ = momentary (springs back); push away = latch** (DJM-S11: "ON while
  held … LOCK ON"; REV7: "pulled and held for short bursts or pushed up to lock").
- One per side of the mixer, in the top third (REV7) or just above the upfaders.
- Rane Seventy: "two dual die-cast aluminum paddles that rotate 180 degrees" (lefty/righty). Rane One (MKI):
  "flick switches above each channel's upfaders".
- Lever length ~25–35 mm, 8–10 mm wide (unverified).
- Tiers: plastic lever (REV1-class) → metal lever with long throw (S11, Rane).

## 12. Switches (`SwitchPrim`)

- `toggle`: small metal bat — crossfader reverse, line/phono, mic on/off/talkover.
- `slide`: 3-position crossfader assign (A / THRU / B), headphone mono-split.
- `rotary`: chunky input selector per channel on club mixers (USB / DIGITAL / LINE / PHONO), 4–6 positions,
  Ø ~15 mm (unverified); filter-type selector (LP / HP / L-H) on MP2015 (verified).
- `paddle`: see §11.

## 13. Screens (`ScreenPrim`)

| Diagonal | Active area ≈ (computed, unverified) | Touch | Examples |
|---|---|---|---|
| 128×32 px OLED | ~30×8 mm | no | Rane Four/Performer pad + FX displays (9 of them) |
| 3.5″ | ~71×53 mm (4:3) | no | on-jog LCD: REV7, Performer, SC6000 (89 mm diag.) |
| 4.3″ | ~95×54 mm | yes | DJM-S11, Rane Seventy-Two |
| 7″ | ~152×91 mm | yes | XDJ-1000MK2, XDJ-700, Mixstream Pro+, SC Live (unverified) |
| 9″ | ~199×112 mm | yes | CDJ-3000 ("9-inch full-colour HD LCD touch screen") |
| 10.1″ | ~218×136 mm (16:10) | yes, capacitive multi-touch | CDJ-3000X, SC6000, XDJ-AZ, XDJ-RX3, Opus Quad, Prime 4+ |

- Tilt: club players tilt the screen ~10–20° toward the DJ (unverified); Prime 4 has an adjustable screen;
  Opus Quad's whole top is angled.
- Content: waveform (stacked / 3-band), deck info, library (CDJ-3000X browse shows up to 16 tracks), mixer, FX.

## 14. VU / level meters (`MeterPrim`)

- Per-channel: vertical LED ladder beside or between the EQ knobs, 10–15 segments (15 on the DJM-900 class,
  unverified), green → amber → red. Mono per channel on club mixers; stereo on master.
- Master: stereo pair, top-right or centre-top.
- Entry controllers: 5-segment master only, or per-channel 5-segment.
- Segment pitch ~4–5 mm → ladder length 45–70 mm (unverified).

## 15. Legends / printing

- White silk-screen on black is the default; functional colour coding (deck 1/2 vs 3/4, cue = orange,
  play = green) is done with LED colour, not print.
- Secondary (SHIFT) functions printed smaller, often in a box or a second colour under the primary legend.
- Section names in caps (BEAT FX, SOUND COLOR FX, HEADPHONES, MASTER, BOOTH, MIC).
- Premium: laser-etched legends on anodised aluminium (do not wear off); entry: pad print on ABS (wears).
- Cap height 1.6–2.2 mm for control legends, 2.5–3.5 mm for section titles (unverified, typical).

## 16. Connectors (rear / front, not on the faceplate)

| Signal | Connector | Where |
|---|---|---|
| Master | XLR balanced pair (+ RCA "Master 2"); RCA only on entry; 3.5 mm on pocket | rear |
| Booth | ¼″ TRS pair (XLR on Rane One MKII, Prime 4+); RCA on FLX6-GT / DJM-S5 | rear |
| Headphones | ¼″ **and** 3.5 mm on almost every unit | **front** on controllers / battle mixers, top-left on club mixers |
| Mic | XLR/¼″ combo (pro), ¼″ TRS (entry) | rear, sometimes top |
| Line / phono | RCA pairs + ground post | rear |
| Digital | coaxial RCA S/PDIF | rear |
| Computer | USB-B (older), USB-C (2023+) ; dual ports for DJ hand-over on pro units | rear / top |
| Media | USB-A, USB-C, SD (CDJ-3000 has SD; CDJ-3000X drops it for USB-C) | top-left of players |
| Link | RJ45 Ethernet (1000BASE-T on CDJ-3000) | rear |
| Power | USB bus (entry) / DC barrel (mid) / IEC C14 inlet (pro) | rear |

## Sources

- https://www.pioneerdj.com/en-us/landing/comparison/dj-controller/ (jog diameters)
- https://www.thomann.de/be/onlineexpert_page_dj_controllers_types_of_controls.html (control types)
- https://www.digitaldjtips.com/2019/07/the-3-different-types-of-jogwheel-in-digital-dj-gear/
- https://djgear2k.com/?p=24001 (jog wheel types)
- https://www.digitaldjtips.com/reviews/pioneer-dj-ddj-rev7-serato-controller/ (strobe-dot tapered platter edge)
- https://wearecrossfader.co.uk/blog/pioneer-dj-ddj-rev7-review/ · https://www.red-dot.org/project/ddj-rev7-55615
- https://mixdownmag.com.au/features/first-look-rane-performer/ · https://mixdownmag.com.au/reviews/review-rane-one-motorised-dj-controller/
- https://www.juno.co.uk/junodaily/2024/08/02/rane-performer-review
- https://community.enginedj.com/t/rubber-grip-stickers-rings-for-sc6000-jogwheels/68917
- https://virtualdj.com/manuals/hardware/pioneer/cdj3k/controls.html · https://virtualdj.com/manuals/hardware/alphatheta/cdj3000x/controls.html
- https://www.zzounds.com/item--RNEMAGFOUR · https://www.guitarcenter.com/RANE-DJ/MAG-FOUR-Crossfader.gc
- https://www.guitarcenter.com/Audio-Innovate/Innofader-Pro2.gc
- https://www.zzounds.com/item--AAHXONE96 · https://www.zzounds.com/item--PNRDJM900NXS2
- https://www.pioneerdj.com/en-us/product/mixer/djm-s11/black/specs/
- https://www.bhphotovideo.com/c/product/1117220-REG/rane_mp2015_rotary_dj_mixer.html
- https://im.static-thomann.de/pics/atg/atgdata/document/misc/482556_dj_sc6000_summary_en.pdf

Searches that found no usable source: pad dimensions in mm; knob cap diameters; CDJ-3000 / Rane Four platter
side description; tempo fader 100 mm and tempo range values (control names verified, numbers not).
