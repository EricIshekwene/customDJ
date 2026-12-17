# 05 — Validity rules (the rulebook)

This is the documented "truth" of what the builder accepts, warns about and merely notes.
It mirrors the code in `app/src/core/rules/` (one section per file). If you change a rule, change this page.
Written 2026-12-17, revised after review 1. 51 rules.

## The bar

> "You can't really have a controller without a play button — but someone might want their play button
> top-left; that's allowed."

| Severity | Meaning | Effect |
|---|---|---|
| **error** | The build cannot work as an instrument (or cannot physically be made). | `buildable = false` |
| **warning** | It works, but a working DJ will regret it. | Counted, never blocks |
| **info** | Unconventional but valid. The DJ's call. | Shown as a note |

Principles
- Rules reason on **capabilities** (`deck.play`, `mix.eq`, ...) that modules declare, not on module names.
  Any module from any device can satisfy a rule, which is the point of the product.
- **Where** a control sits is never an error. Only missing function, physical collisions and electrical
  impossibilities are.
- Every issue has a stable id (`ruleId` or `ruleId:subject`), a headline of at most 60 characters, one or two
  sentences in second person, no brand names, and where possible a one-click **fix** (data, applied by the store).
- An "add this section" fix is only offered when that section is not already on the same deck / channel
  (if it is there but configured without the control, adding a second copy would not help).
- An **empty build** shows exactly one friendly error (`build.empty`) and nothing else.
- **MIDI-only is a valid choice.** Sound card "None" on a controller-mode build never raises anything above
  info: sockets that have no sound card behind them are inactive (not wired, not priced) and only get a note.
  The one exception is standalone/hybrid mode, where a unit with no sound card cannot play (`standalone.audio`).
- A fix button is only offered when pressing it changes something (see the `fitChassis` fixes in section 3).
- Issues are sorted errors → warnings → info, rule order inside each class.
- A rule that throws is skipped (the UI must never break because of a rule).

Engine API (`rules/index.ts`): `validate(r): Verdict`, `RULES: Rule[]`, `runRules(r)`.
Thresholds live in `rules/util.ts`; power limits and weights come from `pricing/costTable.ts`.

Notation: C = controller, P = player, M = mixer. "Decks" = deck numbers that have at least one deck section.
On a player with sections but no deck section yet, the deck rules check "deck 1".

---

## 1. Completeness (`completeness.ts`)

| Rule id | Bases | Severity | Fires when | Why (real-gear convention) | Fix offered |
|---|---|---|---|---|---|
| `build.empty` | C P M | error | No modules placed | Nothing to build yet; a friendly starting nudge | — |
| `controller.needs-deck` | C | error | Modules exist but none is a deck section | A controller exists to steer at least one track | add `transport` to deck 1 |
| `deck.play:<deck>` | C P | error | Deck lacks `deck.play` | Every controller and player ever sold has play/pause; without it the deck cannot start a track | add `transport` to that deck |
| `deck.cue:<deck>` | C P | C warning / P error | Deck lacks `deck.cue` | Cue sets and returns to the start point; club players are built around it, on a controller you can limp along with the laptop | add `transport` to that deck |
| `deck.tempo:<deck>` | C P | warning | Deck lacks `deck.tempo` | No tempo fader = no manual beatmatching, sync only | add `tempo` to that deck |
| `deck.nudge:<deck>` | C P | warning | C: neither `deck.jog` nor `deck.pitchBend`. P: no `deck.jog` | No way to nudge a drifting track back in time, or to scratch | add `jog` to that deck |
| `deck.hotcues:<deck>` | C | info | Neither `deck.hotcues` nor `deck.pads` | Minimal layouts are valid; pads are a performance extra | add `pads` to that deck |
| `mix.blend` | C | error | ≥ 2 decks, no `mix.crossfader`, and fewer than 2 channels with `mix.channelFader` | Two decks you cannot blend between are not a DJ instrument | add `crossfader` (or a `channel-strip` if a crossfader module exists without the capability) |
| `mix.channels-per-deck` | C | warning | ≥ 2 decks and fewer channel strips than decks. Special wording for 4 decks on ≤ 2 strips | One strip per deck is the norm; 4 decks on 2 channels means layer switching mid-mix | add `channel-strip` on the lowest free channel |
| `mix.master-level` | C M | C warning / M error | No `mix.masterLevel`. C: only with ≥ 2 decks and built-in audio. M: always | A unit with its own sound card needs a master volume; on a mixer it is essential | add `master` |
| `mix.headphone-cue` | C | warning | ≥ 2 decks, built-in audio, and (no channel has `mix.cue` or no `mix.headphoneLevel`) | "You can't pre-listen": cueing the next track in headphones is the core of DJing | add `master` (no level knob) or `channel-strip` (no cue buttons) |
| `browse.laptop` | C | info | Controller mode, no `browse.encoder` | You will pick tracks on the laptop; fine. (In standalone/hybrid this is `standalone.browse`, an error unless there is a touch screen) | add `browse` |
| `player.multi-deck` | P | info | More than one deck on a player | "This is becoming an all-in-one" | — |
| `mixer.channels` | M | error | Fewer than 2 channels | Mixing needs at least two sources | add `channel-strip` on the lowest free channel |
| `mixer.trim` | M | warning | Any channel lacks `mix.trim` (aggregated) | Gain matching between tracks | — |
| `mixer.cue` | M | warning | Any channel lacks `mix.cue` (aggregated) | No pre-listen for that channel | — |
| `mix.headphone-level` | M | warning | No `mix.headphoneLevel` | Headphone volume is needed to cue over a loud room | add `master` |
| `mixer.no-crossfader` | M | info | No `mix.crossfader` | Rotary and many club mixers have none; valid style | add `crossfader` |
| `mixer.midi-only` | M | info | `system.audio` is `none` | A mixer with no sound card is a control surface for software; valid, sound comes from the computer | set audio `4-in-4-out` (+ XLR master if none) |
| `mixer.has-decks` | M | info | Deck sections on a mixer | Allowed (cross-device building is the product); they steer software or linked players | — |

Deck rules (`deck.*`) do not apply to a mixer base: deck sections there are a bonus, not a requirement.

There is no "fader on every channel" or "EQ on every channel" rule: every channel strip in the catalog always
has a volume fader and an EQ, so those rules could never fire (removed after review 1). `mix.blend` still counts
channels with `mix.channelFader`.

## 2. System (`system.ts`) — all bases

| Rule id | Severity | Fires when | Why | Fix offered |
|---|---|---|---|---|
| `standalone.display` | error | Mode standalone/hybrid and no `deck.display` or `display.main` | No laptop screen, so the unit must show the track itself | P: add `deck-display` (else `main-display`); C/M: add `main-display` |
| `standalone.browse` | error | Mode standalone/hybrid and neither `browse.encoder` nor `display.touch` (any scope: main display, deck display, touch FX unit) | You choose music on the unit: with a browse knob, or by tapping and swiping a touch screen | add `browse` |
| `standalone.media` | error | Mode standalone/hybrid and `mediaSlots < 1` | Music comes from a USB stick / SD card | `setSystem { mediaSlots: 1 }` |
| `standalone.audio` | error | Mode standalone/hybrid and audio `none` | No computer to make the sound | `setSystem { audio: '2-out' }` (+ RCA master if none) |
| `system.master-out` | error | Audio ≠ `none` and `masterOut` empty | Sound card with nowhere to connect speakers | `setSystem { masterOut: ['rca'] }` |
| `system.motor-power` | error | Any motorized jog and power `usb-bus` | Platter motors need far more than USB can supply (real motorized units all use a power adapter) | `setSystem { power: 'dc-adapter' }` |
| `system.power-budget` | info / error | Power `usb-bus` and no motorized jog: `estimatePowerW` > `COST.power.usb2BusLimit` → info; > `COST.power.usbCLimit` → error. Info wording: controller mode "Plug it into a USB-C port"; standalone/hybrid "Needs a USB-C power source" (there is no laptop) | USB 2.0 gives 2.5 W, USB-C up to 15 W | `setSystem { power: 'dc-adapter' }` |
| `system.headphone-socket` | warning | Audio ≠ `none`, headphone controls (`mix.headphoneLevel` or any `mix.cue`) but no headphone socket | Controls with nowhere to plug in | `setSystem { headphones: ['6.35','3.5'] }` |
| `system.mic-input` | warning | Audio ≠ `none`, `mix.micLevel` but `micInputs` 0 | Mic knob with no mic socket | `setSystem { micInputs: 1 }` |
| `system.booth-out` | warning | Audio ≠ `none`, `mix.boothLevel` but `boothOut` false | Booth knob with no booth output | `setSystem { boothOut: true }` |
| `system.inputs-no-audio-in` | warning / info | Line + phono inputs > 0 and audio is `2-out` or `4-out` → warning. Audio `none` → info | Input sockets and phono preamps on a sound card that has no inputs; with no sound card they are simply inactive | warning: `setSystem { audio: '4-in-4-out' }`; info: `setSystem { lineInputs: 0, phonoInputs: 0 }` |
| `system.inputs-no-channels` | warning | Audio ≠ `none`, line/phono inputs > 0, no channel strips | External sources with no channel to control them | add `channel-strip` on channel 1 |
| `system.headphones-no-audio` | info | Headphone sockets listed but audio `none` ("Headphone sockets do nothing without a sound card") | MIDI only: sound comes from the computer, so the sockets are inactive and not priced | `setSystem { headphones: [] }` ("Remove the headphone sockets") |
| `system.mic-control` | info | Audio ≠ `none`, `micInputs` > 0, no `mix.micLevel` | Works at fixed level | add `mic` |
| `system.booth-control` | info | Audio ≠ `none`, `boothOut`, no `mix.boothLevel` | Works at fixed level | — |
| `system.link-controller` | info | `link` on and mode `controller` | Link syncs standalone players; software does it in controller mode | `setSystem { link: false }` |

When a motorized jog is on bus power only `system.motor-power` is shown (same fix as the budget rule).

## 3. Fit (`fit.ts`) — all bases

| Rule id | Severity | Fires when | Why | Fix offered |
|---|---|---|---|---|
| `fit.out-of-bounds:<moduleId>` | error | Module footprint crosses the chassis edge | Cannot be manufactured | `fitChassis` |
| `fit.overlap:<idA>+<idB>` | error | Two module footprints overlap (each pair once, ids sorted) | Controls would collide | `autoArrange` |
| `fit.too-big` | warning | Chassis wider than 900 mm or deeper than 500 mm | Beyond flight cases and booth shelves | `fitChassis`, only when it would make the chassis smaller; a tight layout gets no fix |
| `fit.engraving-off-plate:<engravingId>` | warning | An engraving's centre lies outside the faceplate | The text would not be made | — (move or delete it in the Engrave step; `fitChassis` would not help) |
| `fit.unused-space` | info | Chassis area more than 15 % above the fitted area (the size `fitChassis(build, true)` would give) | Smaller is lighter and cheaper; open space is still a valid look. Sparse but tight layouts are not flagged | `fitChassis`, only when it would make the chassis smaller |
| `fit.heavy` | info | `estimateWeightKg` > 12 kg | Two-hand carry, sturdier case | — |

Touching edges (0 mm gap) are not an overlap and raise nothing: every module footprint already includes
padding around its controls, so there is no "too close" rule (`fit.tight` was removed after review 1).
The fitted size is computed once per build and shared by `fit.too-big` and `fit.unused-space`.

## 4. Ergonomics and workflow (`ergonomics.ts`)

| Rule id | Bases | Severity | Fires when | Why | Fix offered |
|---|---|---|---|---|---|
| `ergo.small-pads:<moduleId>` | all | warning | A module has pads smaller than 22 mm | Under a fingertip; finger drumming misses (shipping pads are 22–30 mm) | — |
| `ergo.small-scratch-jog:<primKey>` | all | warning | Jog under 110 mm with a vinyl top, not motorized | A scratch surface must be about hand sized | — |
| `ergo.small-motor-platter:<primKey>` | all | warning | Motorized jog (`JogPrim.motorized`) with `diameter` under 178 mm, any size below that | Motorized platters ship at 7 in (178 mm) and up; smaller has little torque and no room to scratch. The catalog never resizes the platter, so this rule is how the DJ finds out | `setParam { key: 'size', value: '7in' }` ("Make it a 7 inch platter"); on a numeric `size` param: 178 |
| `ergo.carbon-crossfader:<moduleId>` | all | warning | Crossfader (`role: 'xfader'`) with `tech: 'carbon'` on a build with a scratch-capable jog (`deck.scratch`, vinyl top or motorized) | Carbon tracks crackle after heavy cutting; battle mixers use contactless faders | `setParam` the module's fader-technology select to `magnetic` (param found by its options) |
| `workflow.duplicate:<moduleId>` | all | warning | More than one module of a `unique` type on the same deck / channel / build | Second copy adds cost, not function | `removeModule` (the later one) |
| `build.unknown-module:<moduleId>` | all | warning | Module type not in the registry | Not drawn or priced; never silently dropped | `removeModule` |
| `workflow.stems` | all | info / warning | Any deck has `deck.stems`. Controller mode: info. Standalone/hybrid: warning | Needs stems-capable DJ software; standalone separation needs heavy compute (priced as the standalone computer) | — |
| `ergo.short-tempo:<primKey>` | all | info | Tempo fader (`role: 'tempo'`) travel under 60 mm | Coarse pitch resolution; long-throw (100 mm) is finer | — |
| `ergo.play-top:<deck>` | C | info | A `role: 'play'` control sits in the top third of the faceplate depth | Unconventional, entirely your call | — |

Out of scope on purpose: EQ knob pitch, legend collisions inside a module (the catalog's own tests cover module-internal spacing).

## 5. Checklist and score (`checklist.ts`)

The checklist is the guided path ("like a shoe customizer"). An item is **done** when its precondition holds
and none of its rules reports an error or warning; its fix is the first fix among the blocking issues.
`score = round(100 × done weight / total weight)`, required items weigh 2, recommended 1. Nothing else
affects the score. `buildable = no errors`. An empty build scores 0.
Info notes never count: a non-empty build with zero errors and zero warnings has every item done and scores 100.

**Controller** (9)

| # | id | Label | Level | Rules | Precondition |
|---|---|---|---|---|---|
| 1 | `decks` | At least one deck | required | `controller.needs-deck` | a deck exists |
| 2 | `play-cue` | Play and cue on every deck | required | `deck.play`, `deck.cue` | a deck exists |
| 3 | `jog` | Jog or pitch control on every deck | recommended | `deck.nudge` | a deck exists |
| 4 | `tempo` | Tempo control on every deck | recommended | `deck.tempo` | a deck exists |
| 5 | `blend` | A way to blend decks | required | `mix.blend`, `mix.channels-per-deck` | a deck exists |
| 6 | `headphones` | Headphone cue | recommended | `mix.headphone-cue`, `system.headphone-socket` | a deck exists |
| 7 | `master` | Master output | required | `system.master-out`, `mix.master-level` | not empty |
| 8 | `fit` | Everything fits on the faceplate | required | every **error** in category `fit` | a module exists |
| 9 | `system` | Power and connections add up | required | every **error** in category `system` not owned by another item | not empty |

**Player** (9): `play-cue` Play and cue buttons (req: `deck.play`, `deck.cue`) · `jog` A jog wheel (rec: `deck.nudge`) ·
`tempo` Tempo control (rec: `deck.tempo`) · `display` A screen to see your track (req: `standalone.display`) ·
`browse` A way to choose tracks (req: `standalone.browse`) · `media` Somewhere to plug in your music (req: `standalone.media`) ·
`audio` Audio output (req: `standalone.audio`, `system.master-out`) · `fit` · `system`. All need a non-empty build.

**Mixer** (7): `channels` At least two channels (req: `mixer.channels`, needs ≥ 2 channels) ·
`trim` Gain trim on every channel (rec: `mixer.trim`, needs ≥ 1 channel) ·
`master` Master level (req: `mix.master-level`) · `headphones` Headphone cue (rec: `mixer.cue`, `mix.headphone-level`, `system.headphone-socket`) ·
`io` Inputs and outputs (req: `system.master-out`, `system.inputs-no-audio-in`, `system.inputs-no-channels`) · `fit` · `system`.

Note: with one deck on a controller, "A way to blend decks" is done (nothing to blend yet); adding a second
deck re-opens it until there is a crossfader or two channel faders.

## 6. Thresholds (single place to tune)

| Constant | Value | File |
|---|---|---|
| `MAX_WIDTH` / `MAX_DEPTH` | 900 / 500 mm | `rules/util.ts` |
| `MAX_CHASSIS_SLACK` | 0.15 (chassis area over fitted area before `fit.unused-space`) | `rules/util.ts` |
| `HEAVY_KG` | 12 kg | `rules/util.ts` |
| `MIN_PAD` | 22 mm | `rules/util.ts` |
| `MIN_SCRATCH_JOG` | 110 mm | `rules/util.ts` |
| `MIN_MOTOR_PLATTER` | 178 mm | `rules/util.ts` |
| `MIN_TEMPO_TRAVEL` | 60 mm | `rules/util.ts` |
| `MAX_TITLE` | 60 characters (longer headlines are cut with …) | `rules/util.ts` |
| USB bus / USB-C power limits | `COST.power.usb2BusLimit` / `COST.power.usbCLimit` | `pricing/costTable.ts` |

## 7. How power and weight are estimated (used by the rules)

`estimatePowerW` (worst case, everything lit): `COST.power.base` + per LED (button / pad single or RGB;
11 LEDs per knob or encoder light ring; meter segments × channels; one LED per 8 mm of lit touch strip)
+ screen area × `perScreenSqIn` (a jog centre display counts as 2.4 in²) + jog ring + sound card
+ standalone computer (standalone / hybrid) + `motorizedJog` per motorized platter.

`estimateWeightKg`: faceplate area × (70 % body material + 30 % faceplate material density per cm²)
+ electronics base + per control + jog diameter × `perJogByDiameterMm` (+ motor) + screens + standalone computer.

Pricing formulas are documented in `pricing/engine.ts` and `07-pricing-and-costs.md`.
