# Knowledge base — index

Internal research behind the "build your own DJ gear" configurator and its validity engine. Brand and product
names appear **only** in this folder (and in `ref`/`source` fields of pricing data) — never in `src/` or UI text.
All dimensions in millimetres. Researched 2026-12-17. In every file, **(unverified)** marks a number or claim
that was not confirmed by a fetched source in the research session (memory, estimate or computed).

| File | Contents |
|---|---|
| `00-INDEX.md` | this page + the 20-fact cheat sheet |
| `01-controllers.md` | controller anatomy, 12 reference controllers (size, weight, jog, pads, faders, screens, I/O, power, price), always-vs-varies, battle vs club layout, mirrored vs identical decks, crossover features, rules |
| `02-players.md` | club media players and standalone decks: layout zones, reference players, all-in-ones as contrast, rules |
| `03-mixers.md` | mixer families, 14 reference mixers, channel strip top-to-bottom, EQ variants, colour/beat FX, faders, channel pitch, metering/headphones/booth/mic, I/O, rules |
| `04-component-types.md` | one section per primitive: jog, pads, transport, hot cues, tempo fader, line fader, crossfader, knobs, encoders, touch strips, paddles, switches, screens, meters, legends, connectors |
| `05-validity-rules.md` | validity rules (written by another task) |
| `06-3d-materials-and-finishes.md` | real materials and finishes, how skins/engraving/faceplates are done with prices, PBR starting values, licensed-model marketplaces, 3D framework notes |
| `07-pricing-and-costs.md` | pricing and costs (written by another task) |

Source quality: manufacturer spec pages and the manufacturer comparison grids (dimensions, weights, jog sizes,
FX counts) → strongest. US retailer spec tabs (zZounds, Sweetwater, Guitar Center, Musician's Friend, B&H) →
prices and I/O. Reviews (Digital DJ Tips, We Are Crossfader, Mixdown, Juno Daily) → feel, materials, layout.
Control cap sizes, pad sizes, channel pitch, tempo-fader travel and several prices are **not published** and are
marked unverified.

## 20 facts the product relies on

1. **Transport lives bottom-left of every deck**: PLAY/PAUSE at the bottom, CUE directly above it — on players,
   controllers and all-in-ones alike. A deck without play and cue is not a deck.
2. **Tempo fader is on the right edge of the deck** (club layout) on both decks — decks are identical, not
   mirrored. Battle layout moves it to a **horizontal** slot across the top of the deck.
3. **Jog diameters come in a ladder**: 106 → 132 → 140–154 → 178/183 (7″/7.2″ motorized) → **206 (club
   full-size)** → 216 (8.5″) → 305 (12″ turntable-style).
4. **Three jog technologies**: capacitive (touch, cheap, light), mechanical/pressure (club reference feel),
   motorized (spinning platter with vinyl/acrylic top, heavy, mains-powered).
5. **Motorized ⇒ heavy and mains-powered**: 10.7–12.8 kg and an adapter/IEC inlet, versus 2.1 kg bus-powered for an
   entry controller of two-thirds the width.
6. **8 performance pads per deck (2×4)** is the norm; 4 per deck on compact units; battle units put the pads in
   the mixer section, not under the platter.
7. **Club players use 8 hard hot-cue buttons in a row under the screen**; controllers and most all-in-ones use
   rubber pads under the jog. Both satisfy "hot cues".
8. **Club player footprint ≈ 329×453×118 mm, 5.5 kg** (9″ screen); newest ≈ 345×490×130, 6.0 kg (10.1″ screen).
9. **Controller size ladder**: 383×208 (pocket, 1.2 kg) → 482×273 (entry, 2.1 kg) → 676×346 (mid 4-ch, 3.8 kg) →
   716–782 × 377–404 (pro, 6–13 kg). All-in-one flagships reach 895–926 × 500 mm, 13 kg.
10. **Mixer height is ~105–109 mm on every desktop mixer** so it sits flush with players and turntables.
11. **Mixer widths**: entry 230, battle 245–285, club 4-ch 320–336, flagship 407–438 mm.
12. **Channel strip order, top to bottom**: input select → trim → EQ HI → MID → LOW → filter/colour → CUE button
    → channel fader → crossfader assign. Meter runs beside the EQ.
13. **EQ is 3-band almost everywhere** (−26…+6 dB, or isolator with full kill); 4-band on analogue club and
    6-channel flagship mixers; master isolator on rotary mixers.
14. **Line faders are 45 mm (club default) or 60 mm (analogue-club / long-fader)**; rotary mixers use big knobs
    instead and often have no crossfader.
15. **Crossfaders on pro gear are contactless magnetic** (Magvel, MAG FOUR, Innofader) with curve, reverse and
    tension/cut-in adjust; carbon faders are the entry tier.
16. **Every mixer path needs pre-listen**: a CUE button per channel + headphone level (+ cue/master mix). Phones
    jacks are ¼″ and 3.5 mm together; flagships have two independent headphone sections.
17. **Screens**: 128×32 OLED strips, 3.5″ on-jog LCD, 4.3″ battle-mixer touch, 7″ entry standalone, 9″ / 10.1″
    club touch. Any screen ≥ 7″ means mains power.
18. **FX idioms**: club = beat-FX column on the right of the mixer + one colour-FX knob per channel; battle =
    paddles (pull = momentary, push = latch); analogue = filter section with assign buttons + send/return.
19. **Materials track the tier**: all-plastic ABS (entry) → metal top plate (mid) → steel/aluminium chassis,
    die-cast platters, aluminium paddles (pro). Matte black + white print is the default look.
20. **Customisation in the real world** = vinyl skin kits (~US$120–130 for a 14-piece flagship kit), coloured
    caps, laser engraving on anodised aluminium / acrylic jog discs, UV print, replacement CNC faceplates.
    Buying a 3D model of branded gear never licenses the brand's trade dress — our geometry must stay generic.

## Known gaps (for whoever extends this)

- Not confirmed by a fetched page: control cap diameters, pad sizes, channel pitch, tempo fader travel (100 mm)
  and tempo ranges, DJM line-fader travel, platter side textures of the Rane Four and CDJ-3000 (REV7's
  strobe-dot tapered edge **is** confirmed), several street prices.
- XDJ-700 specs from memory (fetch budget ran out); "CDJ-1500X" not researched.
- No boutique rotary mixer page fetched; rotary data rests on the Rane MP2015.
