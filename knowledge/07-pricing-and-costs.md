# 07 — Pricing and costs

Researched 2026-12-17. This file explains every number in `app/src/core/pricing/costTable.ts` (v0.2.0) and
`app/src/core/pricing/anchors.ts`. Brand and product names appear here because this is internal research; they
must not appear in user-facing strings (see the session brief).

## 1. How the estimate is built

```
estimate = (parts + assembly) × margin.multiplier        rounded to the nearest $10
low      = estimate × 0.88        high = estimate × 1.18
```

- **Parts** = bill of materials at a first batch of about 100 units: controls, jog wheels, screens, chassis,
  finish, electronics, connectors.
- **Assembly** = bench labour, test and packaging.
- **Multiplier = 1.85** covers made-to-order overhead and margin (reasoning in §5.4).
- The result is an **estimate**, never a quote. What it leaves out is listed in §6.

Evidence labels used below:

| Label | Meaning |
|---|---|
| **V** | Price read on a seller's page on 2026-12-17 (the page may be a stored copy up to a few weeks old; noted in §7) |
| **D** | Derived by arithmetic from V prices (shown) |
| **E** | Reasoned estimate. No price was found. Treat as unverified |
| **Eric** | From Eric's Dec 2026 research, not re-read on 2026-12-17 |

Currency note: the Mouser pages that could be read were the Canadian site (prices in CAD at quantity 100). They
are converted at **0.72 USD per CAD, an assumed rate that was not looked up** (E). A 5 % error in the rate moves
a $2.50 fader by 12 cents.

## 2. Evidence collected

### 2.1 Faders, encoders, connectors (distributor, quantity 100)

| Part | Seller price | USD (D) | Label |
|---|---|---|---|
| TT Electronics PS30 30 mm slide pot | CAD 2.64 | 1.90 | V |
| TT Electronics PS45 45 mm slide pot | CAD 2.82 | 2.03 | V |
| TT Electronics PS60 60 mm slide pot | CAD 3.08 | 2.22 | V |
| Bourns PTL60 60 mm slide pot | CAD 3.43 | 2.47 | V |
| Alps RS6011SP / RS6011DP 60 mm | CAD 3.36 – 3.74 | 2.42 – 2.69 | V |
| Alps RS6011YA 60 mm | CAD 6.90 | 4.97 | V |
| Alps RS45112A 45 mm | CAD 6.80 | 4.90 | V |
| Alps RSA0N1119A02 100 mm (long-life mixing fader) | CAD 13.81 | 9.94 | V |
| Alps RSA0N11M9A04 100 mm motorized | CAD 41.01 | 29.53 | V |
| Alps EC12 detented encoder (two variants) | CAD 2.42 / 2.71 | 1.74 / 1.95 | V |
| Neutrik NCJ9FI-H-0 XLR combo, chassis | CAD 5.56 | 4.00 | V |
| Neutrik NCJ6FA-H XLR / 6.35 mm combo jack (Full Compass, single) | USD 2.40 | 2.40 | V |
| Rean NYS367 chassis RCA jack (Redco, 100+) | USD 1.99 each | 1.99 | V |

Not found: Alps EC11 and RK09K pricing, Neutrik NC3MAAH/NC3FAAH (Redco shows no price, minimum 100),
tact switches, LED bar graphs, audio codec and USB audio parts. Values that depend on these are E.

### 2.2 DJ-specific parts (retail)

| Part | Price | Seller | Label |
|---|---|---|---|
| Innofader Pro2 contactless crossfader | $169.99 | Musician's Friend | V |
| Mini Innofader PNP P | $99.99 | Musician's Friend | V |
| Mini Innofader Plus S (solder-pin) | $89.99 | Musician's Friend | V |
| Magnetic crossfader, flagship battle mixer (DEA1107, DJM-S11) | $235.60 | AVLGear | V |
| Crossfader assembly, flagship controller (DEA1160, DDJ-FLX10) | $197.36 | AVLGear | V |
| Channel fader, battle mixer (418-058-811, DJM-S5/S7) | $74.70 | AVLGear | V |
| Channel/cross slider (DNK7071, XDJ-AZ / OPUS-QUAD) | $52.62 | AVLGear | V |
| Carbon crossfader, starter controller (DCV1023, DDJ-200) | $82.40 | AVLGear | V |
| 8-pad board, flagship controller (DWX4830 / DWX4831, DDJ-FLX10) | $109.38 / $145.60 | AVLGear | V |
| Complete jog assembly, mid controller (DWX3903, DDJ-SR2/RR) | $207.70 | AVLGear | V |
| Complete jog assembly, large controller (703-S1-1383-HA, DDJ-SX family) | $534.60 | AVLGear | V |
| Jog sub-board, flagship player (DWX4270 JOGB, CDJ-3000) | $43.32 | AVLGear | V |
| Jog window, motorized battle controller (DAH3368, DDJ-REV7) | $169.70 | AVLGear | V |
| Replacement knob caps (many models) | $16.95 – $37.90 | AVLGear | V |
| Silicone 4×4 keypad (Adafruit 1611), 100+ | $3.96 = $0.25 per key | Adafruit | V |
| Silicone 4×4 LED button pad (SparkFun), 100+ | $4.73 = $0.30 per key | SparkFun | V |

AVLGear's collection pages print prices without the decimal point ("$2500" = $25.00); the three product pages
opened confirmed this from the page metadata. Spare-part retail carries a large markup over factory cost
(commonly 3–6×, E), so these prices are **upper bounds**, used only as cross-checks.

### 2.3 Displays (buydisplay.com, quantity 100)

| Part | Price | Area | Per in² (D) | Label |
|---|---|---|---|---|
| 4.3" IPS 800×480 panel, no touch | $11.95 | 8.16 in² | 1.46 | V |
| 7" 1024×600 panel (AT070TNA2), no touch | $14.77 | 21.37 in² | 0.69 | V |
| 10.1" capacitive touch panel only (GT9271) | $16.16 | 45.85 in² | 0.35 | V |

Area = d² × ar / (1 + ar²) with ar = width/height. 2", 5" and complete 10.1" IPS panel prices were not read
(two pages failed to load). Waveshare retail for finished 11.6"–15.6" capacitive touch monitors is $160–185 (V),
which is a ceiling far above panel cost.

### 2.4 Compute

| Item | Price | Label |
|---|---|---|
| Raspberry Pi Compute Module 5, cheapest variant ("from") | $67.50 | V (raspberrypi.com) |
| CM5 16 GB, Lite / 16 / 32 / 64 GB eMMC, no wireless | $375 / $400 / $410 / $410 | V (CNX Software, 3 Nov 2026) |
| CM5 16 GB with wireless | $380 – $415 | V (same) |
| CM5 4 GB / 32 GB class (what a player needs) | about $100 | **E** — per-variant prices not shown on the page |

Memory-driven price rises through 2026 make this the least stable number in the table. Re-check before quoting.

### 2.5 Metalwork and finishing (SendCutSend published examples)

| Example | Qty 1 | Qty 100 | Label |
|---|---|---|---|
| Anodized 5052 aluminium, 0.125", 4 × 3.25 in (84 cm²) | $45.87 | $11.36 | V |
| Anodized 5052 aluminium, 0.090", 6.5 × 7.5 in (314 cm²) | $78.76 | $18.97 | V |
| Anodized 6061 billet (CNC), 2.5 × 2.5 in | $376.79 | $83.60 | V |
| Complex 5052 part, raw vs powder coated | $27 → $43 | — | V |
| Same part in aluminium or mild steel vs 304 stainless | $8.50 vs $12 | — | V |

Straight line through the two sheet examples (D): cost ≈ $8.6 + $0.033 per cm², anodizing included. A 716 × 400 mm
faceplate (2,864 cm²) extrapolates to about $103; a 329 × 453 mm one (1,490 cm²) to about $58. This is an
extrapolation well beyond the sample sizes, and SendCutSend's anodizing limit is 23 × 23 in (584 mm), so a wide
controller plate needs a different anodizer. Treat as E above about 600 cm².

No numbers were found for urethane casting, SLS/MJF or thermoforming (the Xometry and Predictable Designs pages
give ranges of use, not prices): urethane casting suits 100–1,000 parts, SLS up to about 500, injection moulding
from the low thousands (V, qualitative). Plastic body costs are therefore E.

### 2.6 PCB assembly (JLCPCB price list)

Standard PCBA: setup $25.56 per side, stencil $8.21 per side, SMT $0.0016 per joint, hand-soldered joints
$0.0164, feeder loading $1.53 per component type (V). On a 100-board order with 60 part types and 1,500 joints
per board: (25.56 + 8.21 + 60 × 1.53) / 100 + 1,500 × 0.0016 = 1.26 + 2.40 = **$3.66 per board** (D). Assembly
labour for the main board is small; the board's cost is mostly its components.

### 2.7 Pricing rules of thumb

- Retail of 2–4× COGS, ideally at least 3×, when selling through retail channels; at least 2× (50 % margin) as a
  floor (Predictable Designs, V).
- "Around 3× the cost of the materials" (Framework, V).
- Eric: first sellable batch of ~100 units costs about $300–450 per premium modular deck unit (BOM, landed);
  plausible retail $599–799. That is 599/300 = 2.0× down to 799/450 = 1.78×.

## 3. Every cost-table number

### 3.1 Buttons and pads

| Key | Value | Basis | Label |
|---|---|---|---|
| `button.style.rubber` | 0.55 | Silicone key $0.25–0.30 (§2.2) + contact pattern and keymat share | D/E |
| `button.style.hard` | 1.00 | Hard cap + tact switch + light pipe | E |
| `button.style.tact` | 0.30 | Bare tact switch with small cap | E |
| `button.style.arcade` | 2.60 | 24–30 mm arcade push button | E |
| `button.led.single` / `rgb` | 0.12 / 0.40 | One LED + resistor / RGB LED + driver channel share | E |
| `pad.base` | 1.20 | Keymat data scaled to a 28–30 mm thick pad + contact area | D/E |
| `pad.led.single` / `rgb` | 0.12 / 0.50 | RGB uses two emitters under a diffuser | E |
| `pad.velocity` | 1.40 | Printed force sensor per pad | E |
| `pad.material.*` | 0 / 0.2 / 0.5 | Translucent silicone and hard-cap premiums | E |

Cross-check: an 8-pad spare board retails $109–146, i.e. $14–18 per pad. At a 4–6× spare markup that is $2.3–4.5
per pad including its PCB; the table gives 1.70 (RGB) to 3.10 (RGB + velocity) plus $0.15 per-control electronics.

### 3.2 Knobs and encoders

| Key | Value | Basis | Label |
|---|---|---|---|
| `knob.pot` | 1.20 | 9 mm rotary pot class, $1.0–1.4 expected at 100 | E |
| `knob.detent` | 0.20 | Centre-detent variant premium | E |
| `knob.ledRing`, `encoder.ledRing` | 2.20 | 12–16 LEDs + driver share + light guide | E |
| `knob.cap.*` | 0.4 – 2.4 | Moulded caps $0.4–0.9; turned aluminium $2.4. OEM spare caps retail $17–38 (§2.2) | E |
| `encoder.base` | 1.75 | Alps EC12 $1.74–1.95 at 100 | V/D |
| `encoder.push` | 0.30 | Push-switch variant premium | E |
| `encoder.cap.*` | 0.5 / 2.4 / 2.8 | As knob caps; knurled aluminium slightly more machining | E |

### 3.3 Faders — `cost = base + perMm × travel`

| Tech | base | perMm | 45 mm | 60 mm | 100 mm | Basis | Label |
|---|---|---|---|---|---|---|---|
| `carbon` | 1.2 | 0.022 | 2.19 | 2.52 | 3.40 | 45 mm $2.03, 60 mm $2.22–2.69 (§2.1) | V/D |
| `conductive-plastic` | 5 | 0.05 | 7.25 | 8.00 | 10.00 | Alps RSA0N 100 mm $9.94; 60 mm Alps RS6011YA $4.97 sits below the line | V/D |
| `magnetic` (line and tempo faders, round 13) | 12 | 0.12 | 17.40 | 19.20 | 24.00 | Bottom-up, see below: $15–20 at 45–60 mm | D/E |
| `magneticCross` (crossfaders) | 50 | 0.18 | 58.10 | 60.80 | 68.00 | 55–60 % of the cheapest contactless retail unit ($89.99–99.99) as a trade price | D/E |

The 100 mm carbon figure is extrapolated (no 100 mm carbon part was read). Magnetic OEM spares retail $197–236
and the full-size aftermarket unit $169.99; a builder buying 100 would not pay retail, but the discount is an
assumption. `fader.cap.*` (0.5–1.0) are E.

Round 13 (LIB12's price check): until now a magnetic LINE fader was priced as a contactless crossfader ($58 at
45 mm), so four magnetic channel faders added $235 of parts and the Performer style read $3,430 against the Rane
Four style's $2,610 (real units about $2,200 and $1,800). A line or tempo fader does not need a crossfader's
cutting mechanism: it is the long-life slide of the conductive-plastic class ($7.25 at 45 mm in this table, from
the Alps RSA0N / RS6011YA prices in §2.1, V/D) with the resistive track replaced by a magnet and a linear hall
sensor on a small board. Linear hall sensor Allegro A1324LLHLT-T: from $0.72 at LCSC
(https://lcsc.com/product-detail/Sensors_ALLEGRO_A1324LLHLT-T_A1324LLHLT-T_C163316.html, stored copy of
2026-10-29, V). Magnet $0.20–0.40, sensor board and connector $1–2, calibration and a tension spring $2–4 (E).
Sum: about $11–17 at 45 mm, a little more for a longer slide → `base` 12, `perMm` 0.12: $17.40 at 45 mm, $19.20 at
60 mm (D/E). The crossfader keeps the old line as `magneticCross` (the engine picks it for a fader with the
`xfader` role or the `cross` cap).

### 3.4 Screens — `cost = base + perSqIn × area (+ touchPerSqIn × area)`

`base` 10, `perSqIn` 1.0, `touchPerSqIn` 0.4.

| Size | Area in² | No touch | Touch | Bare-panel evidence |
|---|---|---|---|---|
| 2" (4:3) | 1.92 | 11.92 | 12.69 | not read |
| 4.3" (800×480) | 8.16 | 18.16 | 21.42 | panel $11.95 |
| 5" (800×480) | 11.03 | 21.03 | 25.44 | not read |
| 7" (1024×600) | 21.37 | 31.37 | 39.92 | panel $14.77 |
| 9" (16:9) | 34.61 | 44.61 | 58.46 | not read |
| 10.1" (16:10) | 45.85 | 55.85 | 74.19 | touch panel alone $16.16 |

`touchPerSqIn` 0.4 is the $0.35/in² touch-panel price plus bonding (V/D). `base` and `perSqIn` are deliberately
1.5–2.1× the bare-panel prices to cover what a bare panel does not include: display bridge/driver, backlight
driver, cable, cover lens and optical bonding, and a brighter IPS grade for club use (E). v0.1.0 used 1.9 per in²,
which the panel prices do not support.

### 3.5 Jog wheels

| Key | Value | Basis | Label |
|---|---|---|---|
| `jog.assembly` at 30 / 60 / 100 / 127 / 152 / 178 / 206 / 216 / 254 / 305 mm | 6 / 9 / 14 / 20 / 38 / 62 / 95 / 150 / 158 / 165 | Straight lines between these points (round 10, `jogAssemblyCost`), flat past the ends, so a bigger wheel always costs more; the named sizes 100 to 206 mm keep the old step prices. Bottom-up: platter, bearing and shaft, rotation sensor, touch electrode, sub-PCB, hardware. Bounded above by spare retail: $207.70 (≈130 mm class) and $534.60 (≈150 mm class with display) ÷ 3–6 = $35–69 and $89–178 | E |
| `jog.top.*` touch-metal / vinyl / textured / acrylic / brushed / glass | 5 / 10 / 0 / 5 / 6 / 9 | Metal touch plate, vinyl + slip sheet, moulded texture (included), acrylic disc, brushed and anodised plate, printed tempered cover glass | E |
| `jog.side.*` dimpled / ribbed / smooth / knurled / finger-grooves | 1.5 / 1 / 0 / 4 / 2 | Pattern machining/moulding premium | E |
| `jog.ring.*` none / led-ring / halo | 0 / 6 / 9 | LED ring PCB + diffuser | E |
| `jog.center.*` none / lcd / led-marker / logo / screen-round | 0 / 16 / 2 / 1 / 27 | lcd: small round/square IPS + lens + driver share; screen-round: 2.1" round IPS module (retail $18–25 single, est. $13 at 100) + bridge, slip ring and lens | E |
| `jog.display.*` screen-square / split (adders on the centre price) | 3 / −13 | Square glass in a round surround; "ring and number" is a segment display, far cheaper than the round screen it is counted as. Plus `displayPerPoint` 0.3 per point of diameter above 40 %, `displayRgb` 1.2 | E |
| `jog.rim.*` plain / dimpled / ribbed / strobe / knurled / finger-grooves | 0.5 / 1.5 / 2.5 / 3.5 / 4 / 2 | Turned, machined or cast band round the top edge | E |
| `jog.slipmat` / `sink` / `labelDisc` / `marker` | 2 / 3 / 0.4–0.8 / 0.1–0.3 | Felt ring, panel well, printed label disc, printed stripe or dot | E |
| `jog.motorized` / `torqueLow` | 80 / −20 | See below (round 13: was 150 / −35); a low-torque motor saves about a quarter | D/E |
| `jog.tensionAdjust` | 8 | Mechanical brake + knob | E |
| Other round 8 options | `rimColor` 1.5, `rimFinish` 0.5–4, `sideDots` 3.5 + 0.02/mm per row, `sideHeight` 1.5, `ringMode` 1.5–3, `underglow` 4, `playhead` 1.2, `touchOn` 4 / `touchOff` −3, `weight` −2 / 6 | Small mechanical and lighting options on top of the assembly; 0 for a jog that sets none of them | E |

The table above is `COST.jog` in `app/src/core/pricing/costTable.ts` (round 11: checked line by line against it).

Motorized adder (round 13): the same pro media player is sold with a static jog wheel and with a motorized
platter: Denon DJ SC6000 Prime $1,599 and SC6000M Prime $1,799 (Digital DJ Tips reviews' price lines,
https://www.digitaldjtips.com/reviews/denon-dj-sc6000-prime-media-player/ and
https://www.digitaldjtips.com/reviews/denon-dj-sc6000m-prime-media-player/, read 2026-12-18, V; both reviews'
conclusions quote $1,499 and $1,699, the same $200 gap). The motor version adds the motor, its driver and the
slip-mat and control-vinyl assembly; the platter itself replaces the jog, which `jog.assembly` already prices.
$200 of retail at a 2–4× retail multiple (§2.7) is $50–100 of factory cost; at 2.5× → **80 a deck** (D/E).
The old value (150) came from the whole $798.40 single-platter controller (V) less its chassis and electronics,
which also counted the platter that `jog.assembly` charges: on two decks it added about $260 too much to the
estimate (LIB12: Performer style $3,430 vs Rane Four style $2,610 against real $2,200 vs $1,800; now about
$2,870 vs $2,610 with the line-fader change in §3.3). A low-torque motor still saves about a quarter: −20.

Jog assemblies are the largest unverified block in the table. A real quote for a 127 mm and a 206 mm platter is
the single most valuable follow-up.

### 3.6 Meters, touch strips, switches

`meter.perSegment` 0.12, `stereoMultiplier` 2; `touchstrip` 2.5 + 0.03/mm, LEDs 2; `switch` toggle 2.2, slide
0.5, rotary 3, paddle 6.5. All E (commodity parts; no page read). A touch strip is PCB copper plus one sensing
chip, so `perMm` was lowered from 0.05.

### 3.7 Chassis — `cost = base + perCm2 × (width × depth)`

| Key | base | perCm2 | 1,311 cm² (compact) | 2,864 cm² (flagship) | Basis | Label |
|---|---|---|---|---|---|---|
| `body.abs` | 16 | 0.022 | 44.84 | 79.01 | Fabricated / thermoformed ABS sheet, no mould | E |
| `body.polycarbonate` | 20 | 0.028 | 56.71 | 100.19 | ABS + about 25 % | E |
| `body.aluminum` | 35 | 0.04 | 87.44 | 149.56 | Cut-and-bent sheet tub, more bends and hardware than a flat plate | D/E |
| `body.steel` | 24 | 0.026 | 58.09 | 98.46 | Mild steel cuts at the aluminium price (§2.5); powder coat sits in `finish` | D/E |
| `faceplate.abs` | 5 | 0.006 | 12.87 | 22.18 | Routed sheet | E |
| `faceplate.polycarbonate` | 7 | 0.009 | 18.80 | 32.78 | | E |
| `faceplate.aluminum` | 10 | 0.028 | 46.71 | 90.19 | SendCutSend fit $8.6 + $0.033/cm² incl. anodize; here split as raw plate + flat `finish.anodized` | D |
| `faceplate.steel` | 9 | 0.018 | 32.60 | 60.55 | | D/E |

Check: flagship aluminium faceplate 90.19 + anodized 18 = $108.19 against the $103 extrapolation in §2.5, with a
few dollars for the many control cut-outs.

| Key | Value | Basis | Label |
|---|---|---|---|
| `finish.matte` | 0 | As-moulded / as-cut | — |
| `finish.satin` / `gloss` | 3 / 5 | Paint or light powder coat (powder coat added $16 to a small complex part at qty 1) | E |
| `finish.brushed` | 8 | Linear graining | E |
| `finish.anodized` | 18 | Flat adder; SendCutSend anodized examples (§2.5). Under-counts very large plates | D/E |
| `cheeks.wood` / `aluminum` / `color` | 28 / 36 / 9 | Per pair (the engine shows quantity 2 but charges this once) | E |
| `skin` | 16 | Full-colour UV print of a stock pattern on the faceplate | E |
| `artworkSkin` setup / perCm2 | 7 / 0.006 | Round 11: the person's own picture as a full-colour UV print (white underbase + CMYK) over the whole top panel: colour-managed file set-up and proof, then ink and flatbed time by area (a 592 × 396 mm top: 7 + 0.006 × 2,344 = $21.06). Short-run UV flatbed printing retails about $10–15 per sq ft ($0.011–0.016 per cm²); cost taken at a third to half of that. Price line "Your picture, UV printed on the top panel" (`finish:artwork-skin`); no picture, no line | E |
| `engraving.setup` / `perChar` / `extraSurface` | 6 / 0.35 / 4 | Laser engraving; every surface after the first is another set-up | E |
| `engraving.picture` engraved / inlay / printed | 4 / 5.5 / 6 per picture | Round 11: a picture engraving (the person's logo). Engraved = one laser raster pass, about 3–5 min of laser time at about $1/min; inlay = the same cut, paint-filled and wiped; printed = a full-colour UV print of the picture on that surface. Plus the engraver set-up once (when there is no text) and `extraSurface` for each surface the text does not already use. Price line "Your picture, laser-cut" / "Your picture, UV printed" (`finish:engraving-art`); the picture's name is never charged by its letters | E |
| `feetAndHardware` | 4 | Feet, screws, standoffs | E |
| taller body (no key) | wall cm² × `body.*.perCm2` | Round 12 (R10-7): a body taller than its base's usual height (controller 48 mm, player 90, turntable 110, mixer 95, add-on 40) pays for the extra side wall, perimeter × extra height, at its own material's sheet rate. A 592 × 396 mm ABS controller at 120 mm: 2 × (59.2 + 39.6) × 7.2 × 0.022 = $31.30. Price line "Taller body (120 mm)" | D/E |
| `section` each / dropped | 8.6 / 5 | Round 12: each separate top panel is its own cut plate (its area is already in the faceplate line): one SendCutSend part base (§2.5); a recessed or raised panel adds a bent tray or standoffs. Three panels: $25.80. Line "Separate top panels" | D/E |
| `endCaps` base / perCm2 / handlesEach | 8.6 / 0.033 / 11 | Round 12: end rails are two bent aluminium end pieces, each depth × (height + 30 mm) of sheet at the §2.5 fit ($8.6 + $0.033 per cm²): 396 mm deep at 120 mm tall = 2 × (8.6 + 0.033 × 39.6 × 15) = $56.40. Grab handles: two small bent parts, $11 each | D/E |
| `rearRise` base / perCm2 | 8.6 / 0.033 | Round 12: a raised rear is a separate bent riser: its front wall (width × rise) and two side walls (depth share × rise) at the §2.5 fit. 592 mm wide, 30 mm rise over 30 % of 396 mm: 8.6 + 0.033 × (59.2 × 3 + 2 × 11.88 × 3) = $16.81 | D/E |

No quote was obtained from Protolabs, Xometry, Front Panel Express, JLCPCB CNC or PCBWay; those sites quote
per-upload. Chassis numbers other than the aluminium faceplate are the weakest sourced after jog wheels.

### 3.8 Electronics and I/O

| Key | Value | Basis | Label |
|---|---|---|---|
| `electronics.mainBoard` | 24 | Bare board + microcontroller + USB/power/protection + passives ≈ $20, plus $3.66 assembly (§2.6) | D/E |
| `electronics.perControl` | 0.15 | Multiplexer / ADC / LED-driver share per control | E |
| `electronics.audio` 2-out / 4-out / 4-in-4-out | 12 / 20 / 38 | Converter, USB audio bridge, headphone amp, op-amps, clocking | E |
| `electronics.standaloneCompute` | 120 | Compute module ≈ $100 (§2.4) + carrier parts and storage interface ≈ $20 | V floor / E |
| `electronics.power` usb-bus / dc-adapter / internal-psu | 0 / 8 / 20 | External 12 V adapter + input stage; enclosed AC-DC module + inlet filter | E |
| `electronics.link` | 6 | Ethernet PHY + magnetics | E |
| `io.xlr-pair` | 5.0 | Two chassis XLRs; combo chassis part is $4.00 single (§2.1) | D/E |
| `io.rca-pair`, `io.rca-in-pair` | 1.6 | Panel-mount gold RCA is $1.99 each; PCB dual RCA block is cheaper | D/E |
| `io.trs-pair` | 2.2 | Two 6.35 mm PCB jacks | E |
| `io.mic-combo` | 2.4 | Neutrik NCJ6FA-H $2.40 | V |
| `io.phones-6.35` / `phones-3.5` | 1.2 / 0.5 | | E |
| `io.usb-c` / `usb-b` / `usb-a` / `sd` | 0.8 / 0.7 / 0.7 / 1.0 | | E |
| `io.ethernet` / `dc-in` / `iec` / `ground-post` | 1.6 / 0.5 / 1.4 / 0.6 | | E |
| `io.phonoPreamp` / `micPreamp` | 4.0 / 3.5 | Low-noise op-amp stage per input | E |

### 3.9 Assembly and margin

| Key | Value | Basis | Label |
|---|---|---|---|
| `assembly.base` | 20 | 45 min chassis, board and cable assembly at $27/h loaded | E |
| `assembly.perControl` | 0.30 | About 40 s per control (fit, cap, check) | E |
| `assembly.perJog` | 5 | About 11 min fit and calibration | E |
| `assembly.testAndQa` | 14 | 30 min functional test and burn-in handling | E |
| `assembly.packaging` | 10 | Double-wall carton + foam for a 3–8 kg unit | E |
| `margin.multiplier` | 1.85 | §5.4 | D |
| `margin.lowBand` / `highBand` | 0.88 / 1.18 | Unchanged. Skewed upward because unverified parts are more likely under- than over-estimated | E |

The $27/h labour rate is an assumption, not a quote. v0.1.0 assembly (35 + 0.45 per control + 6 per jog + 20 + 12)
priced a compact controller at $112 of labour, more than a third of its parts cost.

### 3.10 Not researched

`COST.power` (watts) and `COST.weight` (kg) are unchanged from v0.1.0. They feed the power-budget rule and the
weight estimate, not the price.

## 4. Market anchors

New US street prices, read 2026-12-17 unless marked. Where a sale was running the regular price is used.

### 4.1 In `anchors.ts` (24)

| id | Generic label | Real product | Price | Source | Label |
|---|---|---|---|---|---|
| ctl-entry-2 | Entry 2-deck controller | DDJ-FLX4 | $329 | https://pioneerdjstore.com/collections/dj-controllers | V |
| ctl-entry-battle | Entry battle-style controller | DDJ-REV1 | $299 (sale $259) | same | V |
| ctl-mid-4 | Mid-range 4-deck controller | DDJ-FLX6-GT | $649 | https://www.musiciansfriend.com/pro-audio/pioneer-dj-ddj-flx6-gt-4-channel-dj-controller | V (listed unavailable) |
| ctl-upper-4 | Upper mid-range 4-channel controller | DDJ-GRV6 | $899 | https://pioneerdjstore.com/collections/dj-controllers | V |
| ctl-flag-stems-4 | Flagship 4-channel performance controller | Rane Four | $1,499 | — | Eric (2026-12-10); no price page found |
| ctl-flag-4 | Flagship 4-deck controller | DDJ-FLX10 | $1,729 | https://pioneerdjstore.com/collections/dj-controllers | V |
| ctl-flag-motor | Flagship motorized controller | Rane One MKII | $1,699 | https://www.musiciansfriend.com/dj-controllers-interfaces/rane--new | V |
| ctl-flag-battle-motor | Flagship motorized battle controller | DDJ-REV7 | $2,159 | https://pioneerdjstore.com/collections/dj-controllers | V |
| ctl-platter-motor | Single motorized platter controller | Rane Twelve MKII | $798 | https://www.musiciansfriend.com/dj-controllers-interfaces/rane--new | V ($798.40) |
| aio-compact | Compact battery-powered standalone system | Denon DJ Prime Go+ | $958 | https://www.zzounds.com/cat--Denon-DJ--3017 | V ($958.36) |
| aio-entry-2 | Entry 2-deck standalone system | XDJ-RR | $1,129 | https://pioneerdjstore.com/collections/all | V |
| aio-mid-4 | Mid-range 4-deck standalone system | Denon DJ SC Live 4 | $1,299 | https://www.guitarcenter.com/DJ-Controllers-Interfaces.gc | V (zZounds $1,276.97) |
| aio-pro-2 | Pro 2-deck standalone system | XDJ-RX3 | $2,269 | https://pioneerdjstore.com/collections/all | V |
| aio-flag-4 | Flagship 4-deck standalone system | XDJ-AZ | $3,449 | https://www.guitarcenter.com/AlphaTheta/XDJ-AZ-4-Channel-Professional-All-in-One-DJ-System-Black-1500000443786.gc | V |
| ply-used | Used pro standalone media player (typical) | Denon DJ SC6000, used | $1,010 | — | Eric (midpoint of $810–1,210) |
| ply-standalone | Pro standalone media player | Denon DJ SC6000 Prime | $1,599 | https://www.guitarcenter.com/Denon-DJ/SC6000-PRIME-Professional-DJ-Media-Player.gc | V (listed sold out) |
| ply-entry | Entry club-format player | CDJ-1500X | $1,699 | https://pioneerdjstore.com/products/cdj-1500x | V |
| ply-flag | Flagship club player | CDJ-3000X | $2,999 | https://pioneerdjstore.com/collections/all | V |
| mix-entry-2 | Entry 2-channel mixer | DJM-250MK2 | $419 | https://pioneerdjstore.com/collections/all | V |
| mix-battle-2 | Battle 2-channel mixer | DJM-S5 | $839 | same | V |
| mix-battle-flag | Flagship battle mixer | DJM-S11 | $2,269 | same | V |
| mix-rotary-entry | Entry 4-channel rotary mixer | Headliner R4 | $600 | https://www.musiciansfriend.com/multi-channel-dj-mixers/new | V ($599.99) |
| mix-rotary | Boutique 4-channel rotary mixer | Ecler WARM4 | $1,600 | same | V ($1,599.99) |
| mix-club-4 | Flagship 4-channel club mixer | DJM-A9 | $2,899 | same | V |

Changes from the first-pass list:

- **`ctl-flag-motor` pointed at the Rane Four, which has no motorized platters.** It now points at the Rane One
  MKII ($1,699). The Rane Four stays as `ctl-flag-stems-4` at Eric's $1,499.
- `ctl-flag-4` moved from $1,599 to $1,729 (current store and Guitar Center price).
- All-in-one systems use `base: 'controller'` because the interface has no fourth base. The engine picks the
  three nearest anchors of the same base, so a pricey controller build may be compared with a standalone system.
  If that reads wrong in the UI, the fix is a new field on `MarketAnchor`, which this task was told not to change.

### 4.2 Extra reference points (not in the file)

| Product | Price | Source |
|---|---|---|
| DDJ-FLX2 (starter controller) | $189 (sale $159) | pioneerdjstore.com/collections/dj-controllers |
| DDJ-REV5 (pro battle-style controller) | $1,189 | same |
| Rane Performer (4-channel motorized) | $1,899 (Sweetwater $1,999) | musiciansfriend.com / sweetwater.com |
| Rane System One (motorized standalone) | $2,451.25 | musiciansfriend.com |
| Denon DJ Prime 4 G2 | $2,469.05 (GC $2,599) | zzounds.com / guitarcenter.com |
| OPUS-QUAD | $3,449, on sale $2,599 | pioneerdjstore.com |
| OMNIS-DUO | $1,599 | pioneerdjstore.com/pages/holiday-dj-guide-26 |
| XDJ-AN | $1,199 | Eric; not re-read |
| Numark Scratch (entry battle mixer) | $499 | zzounds.com/item--NUMSCRATCH |
| DJM-450 | $829 | pioneerdjstore.com/collections/all |
| DJM-S7 | $1,449 (sold out) | same |
| Rane Seventy | $1,499 (sold out; page copy from Oct 2026) | guitarcenter.com |
| DJM-A7 | $1,599 | musiciansfriend.com |
| Xone:92 MK2 / Xone:96 | $1,799 / $2,499 | musiciansfriend.com |
| Xone:43 | $999 | musiciansfriend.com |
| Euphonia (flagship rotary) | $4,099 | musiciansfriend.com |
| DJM-V10 | $3,799 | pioneerdjstore.com |

## 5. Calibration

Three archetypes, computed from the v0.2.0 table with the engine's formulas (both body and faceplate finish are
charged; `perControl` counts every control, jog, screen and meter). Target for each came from the brief:
above mass-market gear of the same kind, below flagship club gear.

### 5.1 Compact 2-deck controller (482 × 272 mm = 1,311.04 cm²)

| Line | Arithmetic | Cost |
|---|---|---|
| 2 jogs, 127 mm, capacitive metal top, dimpled side | 2 × (20 + 5 + 1.5) | 53.00 |
| 16 RGB pads | 16 × (1.2 + 0.5) | 27.20 |
| 40 rubber buttons, single LED | 40 × (0.55 + 0.12) | 26.80 |
| 10 knobs, soft-touch caps, 6 with centre detent | 10 × (1.2 + 0.5) + 6 × 0.2 | 18.20 |
| 2 line faders, carbon 45 mm | 2 × (1.2 + 0.022 × 45 + 0.6) | 5.58 |
| Crossfader, carbon 45 mm | 1.2 + 0.99 + 0.9 | 3.09 |
| 2 tempo faders, carbon 60 mm | 2 × (1.2 + 1.32 + 0.7) | 6.44 |
| ABS body | 16 + 0.022 × 1,311.04 | 44.84 |
| ABS faceplate | 5 + 0.006 × 1,311.04 | 12.87 |
| Matte finish, feet and hardware | 0 + 4 | 4.00 |
| Main board | | 24.00 |
| Control electronics, 73 controls | 73 × 0.15 | 10.95 |
| 4-out audio | | 20.00 |
| USB bus power | | 0.00 |
| I/O: RCA pair, 3.5 mm phones, USB-C | 1.6 + 0.5 + 0.8 | 2.90 |
| **Parts** | | **259.87** |
| Assembly | 20 + 73 × 0.3 + 2 × 5 + 14 + 10 | 75.90 |
| **Cost** | | **335.77** |
| **Estimate** | 335.77 × 1.85 = 621.17 | **$620** (band $550–730) |

Target $450–650: met, near the top. The entry mass-market controller is $329, so the custom build is 1.9× it.

### 5.2 Flagship 4-channel controller (716 × 400 mm = 2,864 cm²)

| Line | Arithmetic | Cost |
|---|---|---|
| 2 jogs, 206 mm, metal top, dimpled, LED ring, centre LCD, tension adjust | 2 × (95 + 5 + 1.5 + 6 + 16 + 8) | 263.00 |
| 16 RGB pads | 16 × 1.7 | 27.20 |
| 60 rubber buttons, single LED | 60 × 0.67 | 40.20 |
| 30 hard buttons, RGB | 30 × (1.0 + 0.4) | 42.00 |
| 24 knobs, 12 with detent | 24 × 1.7 + 12 × 0.2 | 43.20 |
| 6 push encoders | 6 × (1.75 + 0.3 + 0.5) | 15.30 |
| 4 line faders, conductive plastic 45 mm | 4 × (5 + 2.25 + 0.6) | 31.40 |
| Magnetic crossfader 45 mm | 50 + 8.1 + 0.9 | 59.00 |
| 2 tempo faders, conductive plastic 100 mm | 2 × (5 + 5 + 0.7) | 21.40 |
| Meters: 4 × 10-segment mono, 1 × 12-segment stereo | 40 × 0.12 + 12 × 0.12 × 2 | 7.68 |
| ABS body | 16 + 0.022 × 2,864 | 79.01 |
| Aluminium faceplate | 10 + 0.028 × 2,864 | 90.19 |
| Anodized faceplate, matte body, hardware | 18 + 0 + 4 | 22.00 |
| Main board | | 24.00 |
| Control electronics, 150 controls | 150 × 0.15 | 22.50 |
| 4-in-4-out audio | | 38.00 |
| DC adapter | | 8.00 |
| I/O: XLR, RCA and TRS pairs, both phones, 2 mic combos + preamps, 2 RCA inputs + phono stages, 2 USB-C, DC in, ground post | 5 + 1.6 + 2.2 + 1.2 + 0.5 + 4.8 + 7 + 3.2 + 8 + 1.6 + 0.5 + 0.6 | 36.20 |
| **Parts** | | **870.28** |
| Assembly | 20 + 150 × 0.3 + 2 × 5 + 14 + 10 | 99.00 |
| **Cost** | | **969.28** |
| **Estimate** | 969.28 × 1.85 = 1,793.17 | **$1,790** (band $1,580–2,110) |

150 controls = 2 jogs + 16 pads + 90 buttons + 30 rotaries + 7 faders + 5 meters. Target $1,400–2,000: met.
Mass-market flagship controllers are $1,499–1,729; flagship club mixer plus two flagship players is about $8,900.

### 5.3 Single club-style standalone player (329 × 453 mm = 1,490.37 cm²)

| Line | Arithmetic | Cost |
|---|---|---|
| Jog, 206 mm, metal top, dimpled, LED ring, centre LCD, tension adjust | 95 + 5 + 1.5 + 6 + 16 + 8 | 131.50 |
| 9" 16:9 touch screen (34.61 in²) | 10 + 34.61 × (1.0 + 0.4) | 58.46 |
| 8 hot cue buttons, rubber RGB | 8 × (0.55 + 0.4) | 7.60 |
| 25 rubber buttons, single LED | 25 × 0.67 | 16.75 |
| 10 hard buttons, RGB | 10 × 1.4 | 14.00 |
| Tempo fader, conductive plastic 100 mm | 5 + 5 + 0.7 | 10.70 |
| Browse encoder, push, aluminium cap | 1.75 + 0.3 + 2.4 | 4.45 |
| Steel body | 24 + 0.026 × 1,490.37 | 62.75 |
| Aluminium faceplate | 10 + 0.028 × 1,490.37 | 51.73 |
| Satin body, anodized faceplate, hardware | 3 + 18 + 4 | 25.00 |
| Main board | | 24.00 |
| Control electronics, 47 controls | 47 × 0.15 | 7.05 |
| 2-out audio | | 12.00 |
| Standalone compute | | 120.00 |
| Internal power supply | | 20.00 |
| Network link | | 6.00 |
| I/O: RCA pair, 2 USB-A, SD, Ethernet, USB-B, IEC | 1.6 + 1.4 + 1.0 + 1.6 + 0.7 + 1.4 | 7.70 |
| **Parts** | | **579.69** |
| Assembly | 20 + 47 × 0.3 + 1 × 5 + 14 + 10 | 63.10 |
| **Cost** | | **642.79** |
| **Estimate** | 642.79 × 1.85 = 1,189.15 | **$1,190** (band $1,050–1,400) |

47 controls = jog + screen + 43 buttons + fader + encoder (the browse encoder is added to the brief's list because
a player cannot browse without one). Target $1,100–1,600: met at the low end; the whole band stays under the
$1,699 entry club player and above a typical used pro standalone player ($810–1,210).

Consistency with Eric's figure: remove screen, compute, internal supply and link from this player
(642.79 − 58.46 − 120 − 20 − 6 = $438.33) and the remaining "premium deck unit" lands inside his $300–450.

### 5.4 The multiplier: 1.85

- The cost base here is nearly full unit cost (parts **and** labour, test, packaging), not bare materials. The
  usual "3× materials" and "2–4× COGS" rules assume a retailer takes a cut; this product is sold direct.
- Eric's research implies 1.78–2.0× ($450 → $799, $300 → $599). 1.85 is inside that range and gives a gross
  margin of 1 − 1/1.85 = 45.9 %, just under the 50 % floor the pricing guide recommends.
- At 2.4 (v0.1.0) the compact controller came out at $806 on the new table and about $930 on the v0.1.0 table (385.69 × 2.4), which
  no one would pay next to a $329 unit. At 1.6 the player fell to $1,030, under used club gear, with a 37.5 %
  margin that leaves nothing for the costs in §6.
- With 1.85 all three archetypes sit inside their target bands, each above its mass-market equivalent and below
  club flagship gear.

Sensitivity: each 0.05 on the multiplier moves the three estimates by about $17, $48 and $32.

## 6. Caveats

- **Estimates only.** Only a minority of table values (faders, encoder, touch panel, aluminium faceplate, two connectors) rest on a price read from a seller page; the rest are reasoned estimates
  (E), most importantly jog assemblies, plastic bodies, audio electronics and labour.
- **Volume.** Everything assumes a first batch of about 100 units. One-off builds cost several times more
  (SendCutSend's own examples are 4× higher at quantity 1); above about 1,000 units moulded parts change the picture.
- **Excluded from the estimate:**
  - Certification: FCC SDoC $1,500–5,000 one-time (Eric), CE/UKCA and safety testing for mains-powered builds.
  - Tooling: injection moulds $8,000–60,000 per set, only sensible above about 1,000 units (Eric); silicone
    keymat tools; test fixtures.
  - Shipping, import duty and sales tax/VAT. Distributor prices above also exclude duty.
  - Software licences (DJ software, codec licences, any player OS licensing).
  - Engineering time, warranty reserve, returns and payment fees — these come out of the multiplier.
- **Memory prices.** Compute module prices rose several times in 2026 (16 GB modules now $375–415). The $120
  compute line can go stale within weeks.
- **Exchange rate.** CAD-priced parts use an assumed 0.72 USD/CAD.
- **Stored pages.** Several seller pages were served from a stored copy (dates in §7). Sale prices change weekly.
- **Spare-part prices are not factory costs.** They are used only as ceilings.

## 7. Sources

Retail anchors

- Pioneer DJ / AlphaTheta US store, controllers: https://pioneerdjstore.com/collections/dj-controllers
- Same store, all products: https://pioneerdjstore.com/collections/all
- Same store, CDJ-1500X: https://pioneerdjstore.com/products/cdj-1500x (copy of 2026-12-17)
- Same store, holiday guide: https://pioneerdjstore.com/pages/holiday-dj-guide-26 (copy of 2026-12-16)
- Musician's Friend, Rane: https://www.musiciansfriend.com/dj-controllers-interfaces/rane--new
- Musician's Friend, multi-channel mixers: https://www.musiciansfriend.com/multi-channel-dj-mixers/new
- Musician's Friend, DDJ-FLX6-GT: https://www.musiciansfriend.com/pro-audio/pioneer-dj-ddj-flx6-gt-4-channel-dj-controller
- American Musical Supply, Rane: https://www.americanmusical.com/b/rane
- Guitar Center, controllers: https://www.guitarcenter.com/DJ-Controllers-Interfaces.gc
- Guitar Center, XDJ-AZ: https://www.guitarcenter.com/AlphaTheta/XDJ-AZ-4-Channel-Professional-All-in-One-DJ-System-Black-1500000443786.gc
- Guitar Center, SC6000 Prime: https://www.guitarcenter.com/Denon-DJ/SC6000-PRIME-Professional-DJ-Media-Player.gc
- Guitar Center, Rane Seventy: https://www.guitarcenter.com/RANE/SEVENTY-2-Channel-Battle-Mixer-for-Serato-DJ-1500000316866.gc (copy of 2026-10-03)
- zZounds, Denon DJ: https://www.zzounds.com/cat--Denon-DJ--3017
- zZounds, Numark Scratch: https://www.zzounds.com/item--NUMSCRATCH
- Sweetwater, 4-deck controllers: https://www.sweetwater.com/c1158--4-deck_DJ_Controllers

Components

- Mouser Canada, slide potentiometers: https://www.mouser.ca/c/passive-components/resistors/variable-resistors/slide-potentiometers?pg=5
- Mouser Canada, encoders: https://www.mouser.ca/c/electromechanical/encoders/?q=2030
- Mouser Canada, Neutrik: https://www.mouser.ca/c/?m=Neutrik
- Full Compass, Neutrik NCJ6FA-H: https://www.fullcompass.com/prod/200464-neutrik-ncj6fa-h-xlrf-1-4-trs-combo-jack-with-horizontal-pcb-mount
- Redco, Rean NYS367: https://www.redco.com/Neutrik-NYS367-Chassis-Mount-RCA-Jack.html
- Musician's Friend, Audio Innovate faders: https://www.musiciansfriend.com/dj-gear/audio-innovate--new
- AVLGear, Pioneer DJ parts: https://avlgear.com/collections/pioneer-dj-parts and https://avlgear.com/collections/pioneer-dj-parts?page=2
- AVLGear, CDJ-3000 JOGB: https://avlgear.com/products/pioneer-dj-dwx4270-replacement-jogb-assembly-for-cdj3000-cdj3000w (copy of 2026-11-29)
- AVLGear, DDJ-SX jog: https://avlgear.com/products/pioneer-dj-703-s1-1383-ha-replacement-jog-wheel-assembly-for-ddjsx-ddjsx2-ddjsx2r-ddjsx3-ddjsxw
- AVLGear, DDJ-SR2 jog: https://avlgear.com/products/pioneer-dj-dwx3903-replacement-jog-assembly-for-ddjrr-ddjsr2
- Adafruit silicone 4×4 keypad: https://www.adafruit.com/products/1611
- SparkFun 4×4 button pad: https://www.sparkfun.com/button-pad-4x4-led-compatible.html
- BuyDisplay 7" panel: https://www.buydisplay.com/color-7-inch-1024x600-tft-lcd-panel-optional-touchscreen-at070tna2
- BuyDisplay 4.3" IPS: https://www.buydisplay.com/4-3-800x480-ips-tft-lcd-module-all-viewing-optl-touchscreen-display
- BuyDisplay 10.1" touch panel: https://www.buydisplay.com/10-1-inch-capacitive-touch-panel-with-controller-gt9271-10-point-multi-touch
- Waveshare displays: https://www.waveshare.com/product/displays/lcd-oled.htm?p=6 (copy of 2026-10-25)
- Raspberry Pi Compute Module 5: https://www.raspberrypi.com/products/compute-module-5/
- CNX Software, Nov 2026 price rise: https://www.cnx-software.com/2026/11/03/when-will-this-stop-the-raspberry-pi-5-16gb-sbc-now-sells-for-385/

Manufacturing and pricing

- SendCutSend anodizing examples: https://sendcutsend.com/services/anodizing (copy of 2026-12-16)
- SendCutSend, true cost of sheet metal parts: https://sendcutsend.com/blog/the-true-cost-of-custom-sheet-metal-parts/
- JLCPCB assembly price list: https://jlcpcb.com/help/article/pcb-assembly-price
- Predictable Designs, pricing: https://predictabledesigns.com/how-much-should-you-charge-for-your-new-product
- Predictable Designs, low-volume plastics: https://predictabledesigns.com/low-volume-manufacturing-methods-for-custom-plastic-parts/
- Xometry, urethane casting cost factors (no figures): https://www.xometry.com/resources/casting/urethane-casting-cost-calculator/
- Framework, full cost of a hardware product: https://frame.work/blog/calculating-the-full-cost-of-a-hardware-product
- Eric's Dec 2026 research (unit cost, retail range, certification, mould costs, several anchor prices)

Looked for and not found: Digi-Key and LCSC prices (pages blocked), Sweetwater mixer listing (failed to load),
Protolabs / Xometry / Front Panel Express / PCBWay quotes (quote-on-upload only), AliExpress commodity prices,
a current Rane Four price page, per-variant Compute Module 5 prices below 16 GB.

## Anchor references

The real product and the retailer page behind each entry of `ANCHORS` in `app/src/core/pricing/anchors.ts`, keyed by anchor `id`. These are kept here, not in the code, so that no product name or retailer address ships in the app bundle.

| Anchor id | Real product | Source |
|---|---|---|
| `ctl-entry-2` | DDJ-FLX4 | https://pioneerdjstore.com/collections/dj-controllers |
| `ctl-entry-battle` | DDJ-REV1 | https://pioneerdjstore.com/collections/dj-controllers |
| `ctl-mid-4` | DDJ-FLX6-GT | https://www.musiciansfriend.com/pro-audio/pioneer-dj-ddj-flx6-gt-4-channel-dj-controller |
| `ctl-upper-4` | DDJ-GRV6 | https://pioneerdjstore.com/collections/dj-controllers |
| `ctl-flag-stems-4` | Rane Four | Dec 2026 research, no retailer page re-read |
| `ctl-flag-4` | DDJ-FLX10 | https://pioneerdjstore.com/collections/dj-controllers |
| `ctl-flag-motor` | Rane One MKII | https://www.musiciansfriend.com/dj-controllers-interfaces/rane--new |
| `ctl-flag-battle-motor` | DDJ-REV7 | https://pioneerdjstore.com/collections/dj-controllers |
| `ctl-platter-motor` | Rane Twelve MKII | https://www.musiciansfriend.com/dj-controllers-interfaces/rane--new |
| `aio-compact` | Denon DJ Prime Go+ | https://www.zzounds.com/cat--Denon-DJ--3017 |
| `aio-entry-2` | XDJ-RR | https://pioneerdjstore.com/collections/all |
| `aio-mid-4` | Denon DJ SC Live 4 | https://www.guitarcenter.com/DJ-Controllers-Interfaces.gc |
| `aio-pro-2` | XDJ-RX3 | https://pioneerdjstore.com/collections/all |
| `aio-flag-4` | XDJ-AZ | https://www.guitarcenter.com/AlphaTheta/XDJ-AZ-4-Channel-Professional-All-in-One-DJ-System-Black-1500000443786.gc |
| `ply-used` | Denon DJ SC6000 (used, $810–1,210) | Dec 2026 research, no retailer page re-read |
| `ply-standalone` | Denon DJ SC6000 Prime | https://www.guitarcenter.com/Denon-DJ/SC6000-PRIME-Professional-DJ-Media-Player.gc |
| `ply-entry` | CDJ-1500X | https://pioneerdjstore.com/products/cdj-1500x |
| `ply-flag` | CDJ-3000X | https://pioneerdjstore.com/collections/all |
| `mix-entry-2` | DJM-250MK2 | https://pioneerdjstore.com/collections/all |
| `mix-battle-2` | DJM-S5 | https://pioneerdjstore.com/collections/all |
| `mix-battle-flag` | DJM-S11 | https://pioneerdjstore.com/collections/all |
| `mix-rotary-entry` | Headliner R4 | https://www.musiciansfriend.com/multi-channel-dj-mixers/new |
| `mix-rotary` | Ecler WARM4 | https://www.musiciansfriend.com/multi-channel-dj-mixers/new |
| `mix-club-4` | DJM-A9 | https://www.musiciansfriend.com/multi-channel-dj-mixers/new |

## Weight estimate: walls and power supply

Added after review 1 (`COST.weight` in `app/src/core/pricing/costTable.ts`, formula in `estimateWeightKg`):

- Side walls: perimeter × body height × `wallPerCm2[body material]`, so a tall mixer body weighs more than a slim controller.
- Power supply: `powerSupply['internal-psu']` is 0.45 kg; a USB-powered unit or one with an external adapter adds nothing.
- The per-footprint, per-control, screen and standalone-computer figures were retuned so the starting templates land near comparable real gear. The ranges are asserted in `app/src/core/templates.test.ts`.

| Template | Size (mm) | Estimated weight | Target range |
|---|---|---|---|
| Two-deck essentials | 592 × 396 | 4.4 kg | 3 to 4.5 kg |
| Four-channel performance | 802 × 436 | 6.4 kg | 6 to 9 kg |
| Battle and scratch | 740 × 466 | 12.4 kg | 9 to 13 kg |
| Pocket | 452 × 288 | 2.2 kg | under 2.5 kg |
| Club-style player | 336 × 460 | 4.9 kg | 4.5 to 6.5 kg |
| Four-channel club mixer | 370 × 392 | 6.7 kg | 6 to 9 kg |
| Two-channel battle mixer | 186 × 428 | 5.0 kg | 4 to 6 kg |
| Rotary mixer | 298 × 242 | 4.2 kg | 4 to 7 kg |
