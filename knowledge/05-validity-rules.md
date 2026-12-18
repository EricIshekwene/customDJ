# 05. Validity rules (the rulebook)

This is the documented truth of what the builder accepts, flags and merely notes. It mirrors the code in
`app/src/core/rules/` exactly: every rule id, when it runs, its severity and its fix. If you change a rule, change
this page (the test "has unique rule ids" pins the count).
Rewritten 2026-12-17 for round 7. 67 rules. Round 13 added `fit.band-cuts` (LINK13). Round 8 added `body.tilt-support` and the shared status words (section 5).

## The bar

> "You can't really have a controller without a play button, but someone might want their play button top-left;
> that's allowed." The engine must tell whether a build makes sense, guide a beginner to a complete device, warn
> with fixes, and let real gear from the library pass. Both hold at once through **strictness** (below).

| Severity | UI group | Meaning | Counts as |
|---|---|---|---|
| **error** | Needs fixing | The build cannot work as an instrument, or cannot physically be made. | an issue, `buildable = false` |
| **warning** | Worth a look | It works, but it is not a complete instrument for the person building it. | an issue |
| **info** | Suggestions | Valid as it is. The DJ's call. | a suggestion, never an issue |

### Strictness (`rules/policy.ts`, `strictness(build)`)

| Strictness | When | Standard |
|---|---|---|
| `beginner` | `build.inspiredBy` is not set: started from one of our bases or templates | Every deck can be started, cued, beat-matched by hand (jog and tempo fader) and pre-listened; two decks can be blended; a build with a sound card has a master level. A missing one is a **warning with a fix**. |
| `reference` | `build.inspiredBy` is set: started from a real unit | Judged against what that unit is. What shipping gear does without (jog, tempo fader, crossfader, cue section, master knob, decks at all) is a **suggestion**. |

In the tables below a severity written `warning / info` means beginner / reference. One word means both.
What cannot work on any unit (no play button on a real deck, no output, no power for a motor, colliding controls) is
an error at both levels.

Principles
- **Severity depends only on the problem and the strictness.** `validate()` never promotes or demotes an item. It does
  not depend on whether a one-tap fix exists or was refused, or on how much else is missing (review R4-2, test N19b).
- Fixes are vetted: a fix the store would refuse is not offered. When every fix of an error or warning is refused,
  the item keeps its severity and its text gains the manual step ("... do it by hand in the Layout step: add a master
  level knob.").
- Rules reason on **capabilities** that parts declare, never on part names, and **follow the parts, not the base**
  (review R4-5): which decks are checked is decided in one place, `deckDuties(r)` in `policy.ts`.
- Where a control sits is never an error. Only missing function, physical collisions and electrical impossibilities are.
- Every issue has a stable id (`ruleId` or `ruleId:subject`), a headline of at most 60 characters, one or two
  sentences in the second person, no brand names.
- An "add this part" fix is only offered when that part is not already on the same deck or channel.
- An **empty build** shows exactly one friendly error (`build.empty`) and nothing else.
- MIDI-only is a valid choice: sound card "None" in controller mode never raises anything above a suggestion.
- Issues are sorted errors, warnings, suggestions; rule order inside each class. A rule that throws is skipped.

Engine API (`rules/index.ts`): `validate(r): RichVerdict`, `RULES`, `runRules(r)`, `strictness(build)`,
`deckDuties(r)`, `checklistRules(r)`, `controlsCollide(a, b)`, `HEADLINES`.

### Which decks are checked (`deckDuties`)

| Base | `start` (must have a play control) | `soft` | `steer` (checked for jog and tempo) |
|---|---|---|---|
| controller, player | every deck (a player is deck 1 even before a deck part is placed) | none | every deck |
| mixer | decks with a jog, a tempo fader or a cue button (an all-in-one) | none: pads or loop controls alone steer other gear (battle mixer) | decks that can play |
| turntable, add-on | decks that are not record decks and have a jog, a cue or a play button | turntable only: other decks with only pads, hot cues, loops, sampler, beat jump or stems (round 13: never on an add-on, whose pads steer decks that software starts, as on the DDJ-XP2 style) | of those, decks that can play |

A record deck is a deck with a platter or a tonearm (read from the parts of that deck). It belongs to the `tt.*`
rules. A tempo fader alone asks for nothing. The add-on base has no deck requirement until deck parts are added.

## 1. Completeness (`completeness.ts`)

| Rule id | Runs on | Fires when | Severity | Fix |
|---|---|---|---|---|
| `build.empty` | all | no parts | error | none (the panel offers templates) |
| `build.sparse` | controller, player, mixer, add-on; beginner only | fewer controls than 6 / 4 / 4 / 2 | warning | add the next missing part (transport, jog, channel strip, crossfader ...) |
| `controller.needs-deck` | controller | parts but no deck | warning / info | add play and cue buttons to deck 1 |
| `deck.play` | all (decks in `start`) | no play control | error | add play and cue buttons to that deck |
| `deck.play` | turntable (decks in `soft`; round 13: no longer on an add-on) | pads or loop controls with nothing to start their deck | warning / info | add play and cue buttons to that deck |
| `deck.cue` | all | deck can play, has no cue button (not a turntable's platter deck) | player: error. Others: warning | add play and cue buttons (when the part is not there yet) |
| `deck.nudge` | all (decks in `steer`) | a deck has no jog and no pitch bend (player: no jog). One item names every deck that misses a jog, a tempo fader or both, so a fix never splits one row into two. Holds the jog row, and the tempo row when a tempo fader is missing too | player: warning. A deck with no jog, tempo, pitch bend and no sync: warning. Otherwise warning / info | one per missing part per deck: add a jog wheel, add a tempo fader |
| `deck.tempo` | all (decks in `steer`) | a deck has no tempo fader and no deck lacks a jog (else `deck.nudge` names it) | player: warning. Others: warning / info | add a tempo fader to that deck |
| `deck.hotcues` | controller | a deck has no pads and no hot cues | info | add performance pads |
| `mix.blend` | controller | 2+ decks, no crossfader, fewer than 2 channel faders | warning / info | add a crossfader, else a channel strip |
| `mix.channels-per-deck` | controller | 2+ decks, fewer channel strips than decks | info | add a channel strip for the deck without one |
| `mix.master-level` | controller with a sound card and 1+ decks; mixer | no master level knob | controller: warning / info. Mixer: warning | add a master section (without a booth knob when there is no booth output) |
| `mix.headphone-cue` | controller with a sound card and 2+ decks | no channel cue button, or no headphone level knob | warning / info | one per missing half: master section with headphone knob; channel strip with a cue button |
| `browse.laptop` | controller, not standalone | no browse knob | info | add a browse section |
| `player.multi-deck` | player | 2+ decks | info | none |
| `mixer.channels` | mixer | no channel: error. One channel: info | error / info as stated | add a channel strip |
| `mixer.trim` | mixer | a channel has no trim | info | none |
| `mixer.cue` | mixer | a channel has no cue button | info | none |
| `mix.headphone-level` | mixer | no headphone level knob | warning | add a master section |
| `mixer.no-crossfader` | mixer | no crossfader | info | add a crossfader |
| `mixer.midi-only` | mixer, not standalone | no sound card | info | add a sound card |
| `mixer.has-decks` | mixer | a deck has no channel strip of the same number | info | add that channel strip |
| `tt.platter` | turntable | no record deck at all, or a deck has a tonearm but no platter | error | add a record platter to that deck |
| `tt.tonearm` | turntable | no record deck at all, or a deck has a platter but no tonearm (each platter needs its own arm) | error | add a tonearm to that deck |
| `tt.start` | turntable | a platter deck has no start control (platter buttons or a play button on that deck) | error | turn on the platter's buttons, else add a start button |
| `tt.speed` | turntable | a platter deck has no 33/45 buttons and no pitch fader | warning | add 33 and 45 buttons; add a pitch fader |
| `tt.output` | turntable | no sound card | error | add a phono and line output |
| `addon.control` | add-on | nothing to press, turn or slide | error | add a button grid |
| `addon.connection` | add-on | no USB, no MIDI, no sound card | error | add a USB port |

A real unit in turntable shape that plays files (strictness `reference`, a jog and no record parts) is not asked for
a platter, tonearm, start button or speed control.

## 2. System (`system.ts`)

| Rule id | Runs on | Fires when | Severity | Fix |
|---|---|---|---|---|
| `standalone.display` | controller, player, mixer; standalone or hybrid | no screen | error | add a deck or main display |
| `standalone.browse` | same | no browse knob and no touch screen | error | add a browse knob; make a screen a touch screen |
| `standalone.media` | same | no media slot | error | add a USB media slot |
| `standalone.audio` | same | no sound card | error | add a stereo audio output |
| `system.master-out` | all | sound card but no master output socket | error | add an RCA master output |
| `system.motor-power` | all | motorized platter on USB power (not a belt-drive record platter) | error | switch to a power adapter |
| `system.power-budget` | all, USB power | over the USB-C limit: error. Over the USB 2 limit: info | error / info as stated | switch to a power adapter |
| `system.headphone-socket` | all, with a sound card | headphone controls, no headphone socket | warning | add headphone sockets |
| `system.mic-input` | all, with a sound card | mic level control, no mic input | warning | add a microphone input |
| `system.booth-out` | all, with a sound card | booth knob, no booth output | warning | add a booth output |
| `system.inputs-no-audio-in` | all | line or phono inputs, sound card has no inputs: warning. No sound card: info | warning / info as stated | switch to the 4-in / 4-out sound card; remove the inputs |
| `system.inputs-no-channels` | controller, player, mixer | inputs, sound card, no channel strip | warning | add a channel strip |
| `system.headphones-no-audio` | all | headphone sockets, no sound card | info | remove the sockets |
| `system.mic-control` | all | mic input, no mic level control | info | add a mic section |
| `system.booth-control` | all | booth output, no booth knob | info | none |
| `system.link-controller` | controller, player, mixer | link port in controller mode | info | remove the link port |

## 3. Fit (`fit.ts`), all bases

Parts sit on a face: `top` (the faceplate, the default), `front` or `rear` (a wall: x from the body's left edge as
the DJ sees it, y down from the wall's top edge). A wall part is only ever checked against its own wall.

| Rule id | Fires when | Severity | Fix |
|---|---|---|---|
| `fit.out-of-bounds` | a top part hangs off the faceplate (several parts: one merged row) | error | resize the chassis to fit |
| `fit.overlap` | top: two part rectangles overlap AND their controls collide (real footprints, round controls as circles, 1 mm clearance, labels ignored; a part with no control collides by its rectangle). Wall: two parts on the same wall overlap by their rectangles | error | top: tidy the layout. Wall: none (slide one away) |
| `fit.shared-space` | top: part rectangles overlap but no control collides (keys tucked beside a round platter). One row for the whole build | info | none ("These parts share space. Fine if it is what you want.") |
| `fit.wall-bounds` | a front or rear part is outside the usable band of its wall (`wallSize`) | error | move it back onto the wall; when it is taller than the wall: make the body N mm tall; wider than the wall: none |
| `fit.sockets` | the tallest socket on the front or rear wall is taller than that wall's usable height: `socketsFit(build)` from `core/system`. Or the sockets do not fit along the wall: round 13, in one row or in two rows each as tall as its OWN tallest socket (`packSocketRows`, core/defaults: tall sockets in one row, short ones stacked in the other, as on the Xone:92 style's back panel) | error / info | make the body N mm tall (`minHeight`); make the body wider / fewer sockets |
| `fit.band-cuts` | round 13 (LINK13): the front edge of the raised band at the back runs through a part, so part of it sits up on the band and part below | warning | move the band edge to the nearest gap between rows of parts (`setChassis` `rearRiseDepth`) |
| `body.tilt-support` | round 8: `chassis.tilt` above 0 and `rearLegs: 'none'` (rear legs fit themselves by default, so this needs the person to switch them off) | warning | add rear legs / use a wedge / make it flat |
| `fit.too-big` | wider than 900 mm or deeper than 500 mm | info | shrink the chassis to fit (when that changes it) |
| `fit.unused-space` | chassis area more than 15% over the fitted size | info | shrink the chassis to fit |
| `fit.heavy` | estimated weight over 12 kg | info | none |
| `fit.engraving-off-plate` | an engraving's text runs off the faceplate (round 8: `'top'` engravings only; other surfaces are clamped by the store) | warning | shrink it to fit, or move it back |
| `fit.engraving-hidden` | a control of a top part sits on an engraving | warning | move it (and shrink it) to free space, when there is room |
| `look.engraving-contrast` | inked text close to the surface colour: warning. Plain engraving on a dark surface: info | warning / info as stated | use a light or dark colour; fill it with a light colour |

## 4. Ergonomics and workflow (`ergonomics.ts`), all bases unless noted

| Rule id | Fires when | Severity | Fix |
|---|---|---|---|
| `ergo.tight-spacing` | a part with more than one control is set to tight spacing. One row for the whole build | info | none |
| `ergo.small-pads` | pads under 22 mm | info | none |
| `ergo.small-scratch-jog` | vinyl-top jog under 110 mm (not motorized) | info | none |
| `ergo.small-motor-platter` | motorized platter under 178 mm (not a record platter) | info | make it a 7 inch platter |
| `ergo.carbon-crossfader` | carbon crossfader on a build with a scratch jog | info | switch to a magnetic crossfader |
| `ergo.short-tempo` | tempo fader travel under 60 mm. One row | info | use a 100 mm fader |
| `ergo.play-top` | controller: a play button in the back third | info | none |
| `workflow.duplicate` | a unique part placed more than once on the same deck, channel or build | warning | move one to a deck or channel without it; remove the extra |
| `workflow.stems` | a deck has stem controls | info (a note about what the unit needs, nothing to fix) | none |
| `build.unknown-module` | a part type this version does not know | warning | remove it |

## 5. Verdict, checklist and wording (`index.ts`, `checklist.ts`)

Counts have ONE source: the severities of the listed items. `errors`, `warnings`, `issueCount = errors + warnings`,
`suggestions`. Nothing else decides the pill's words or colour (finding B10).

`status` (the pill, verbatim; round 8, findings B10 and R7-5: the pill and the sheet never disagree). One function
makes it, `statusLine(v)` in `index.ts`, from the same counts and tone as the headline and the summary, in the same
words as the sheet's three groups ("to fix", "worth a look", "suggestions"):

| state | `status` | headline beside it |
|---|---|---|
| empty build | `Nothing here yet` (+ `, 1 to fix`) | Nothing here yet |
| errors | `N to fix` (+ `, M worth a look`) | Not playable yet |
| warnings only | `N worth a look` | Not ready to mix yet · Playable, with limits · Playable, with things to check |
| nothing loud, tone `limits` | `With limits` (+ `, N suggestion(s)`; round 13: the items that are limits are not counted as suggestions) | Playable, with limits |
| nothing loud, tone `ok` | `Complete` (+ `, N suggestion(s)`) | Playable as is |

Never the word "issue". "to fix" exactly when `errors > 0`, "worth a look" exactly when `warnings > 0`, "Complete"
exactly when `tone` is `ok`, "With limits" exactly when `tone` is `limits` (a property test over every template,
60 library units and 300 random changes holds all of this). The part before the first ", " is the main word, the
rest is set quieter (`statusLine` returns `main` and `extra`). (`N essential(s) to add` exists as a guard for a
missing row with no error or warning behind it; a property test shows it cannot happen.)

Where things count (round 8, R7-5): a role bank's `providesFor` (an EQ bank, a fader bank with cue buttons) gives
each named channel its strip capabilities, so channels 2 to 4 served by banks are channel strips for
`mix.channels-per-deck` and `mixer.has-decks`; parts on the front or rear wall count like parts on top, so a
headphone section on the front lip gives the headphone level for `mix.headphone-cue` and the "Headphone cue" row.

`tone`: `bad` (empty or an error) · `warn` (no error, a warning) · `limits` (no issue, but a deck cannot be
beat-matched by hand or cued, or an essential is optional and not fitted) · `ok` (nothing open at all).

`headline` (the build check, verbatim): `Nothing here yet` · `Not playable yet` (an error) · `Not ready to mix yet`
(a warning from `mix.blend`, `mix.headphone-cue`, `mix.master-level`, `mix.headphone-level`,
`controller.needs-deck` or `build.sparse`, on a controller or a mixer only) · `Playable, with limits` (other warnings or suggestions that limit a
deck) · `Playable, with things to check` (other warnings) · `Playable as is` (only with tone `ok`).
`summary` adds the counts: `Not ready to mix yet · 2 worth a look · 1 suggestion`. Round 13: an info item that is one of
the limits (`issue.limit`) is counted as a limit, not a suggestion (`verdict.limitCount`; `limitCount + suggestions` =
the info items): `Playable, with limits · 2 limits · 1 suggestion`. `limits` lists the reasons in
plain words. "This build works" may only be shown with tone `ok`.

### Checklist rows: three honest states (N19)

| `state` | Meaning | `done` | Shown |
|---|---|---|---|
| `done` | what the label says is true of this build | true, counted | green tick |
| `missing` | an error or a warning of the row's rules is listed (or the row's precondition fails) | false | open; the build never reads "Complete" |
| `optional` | only a suggestion of the row's rules is listed: not fitted, allowed on this build | false, not counted ("7 of 9") | grey, with `note` = "Optional, not fitted" |

A row and the issue list always agree (R4-3): an error or warning from a row's rules always opens it, whatever the
row's level. Rows that do not apply to the parts on the build are left out instead of ticked. `score` = done / total.

| Base | Rows (id: rules) |
|---|---|
| controller | `decks`: controller.needs-deck · deck rows · `blend`: mix.blend (2+ decks) · `headphones`: mix.headphone-cue, system.headphone-socket (2+ decks and a sound card) · `master`: system.master-out, mix.master-level (1+ decks and a sound card) · `fit` · `system`. With no deck on a beginner build, every row is shown open as the guide |
| player | deck rows · standalone only: `display`, `browse`, `media`, `audio` (standalone.*, system.master-out) · `fit` · `system` |
| mixer | `channels`: mixer.channels · `trim`: mixer.trim · deck rows · `master`: mix.master-level · `headphones`: mixer.cue, mix.headphone-level, system.headphone-socket · `io`: system.master-out, system.inputs-no-audio-in, system.inputs-no-channels · `fit` · `system` |
| turntable | `platter` · `tonearm` · `start` · `speed` (tt.*) · deck rows · `audio`: tt.output, system.master-out · `fit` · `system` |
| add-on | `controls`: addon.control · deck rows · `connection`: addon.connection · `fit` · `system` |

Deck rows (only when `deckDuties` names a deck): `play-cue`: deck.play, deck.cue · `jog`: deck.nudge · `tempo`:
deck.tempo, and deck.nudge when it names a missing tempo fader.
`fit` and `system` are catch-alls: any error or warning of that category not owned by another row opens them.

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
| `CONTROL_CLEARANCE` | 1 mm between the controls of two parts | `rules/fit.ts` |
| `SOCKET_HEIGHT` | mains inlet 20, XLR pair 24, mic combo 26, TRS pair 12, RCA pair 10, link 14, DC inlet 10, USB-C 4, USB-A 6, ground post 8 mm; plus 4 mm | `rules/fit.ts` |
| `SPARSE_BELOW` | controller 6, player 4, mixer 4, add-on 2 controls | `rules/completeness.ts` |
| USB bus / USB-C power limits | `COST.power.usb2BusLimit` / `COST.power.usbCLimit` | `pricing/costTable.ts` |

## 7. How power and weight are estimated (used by the rules)

`estimatePowerW` (worst case, everything lit): `COST.power.base` + per LED (button / pad single or RGB;
11 LEDs per knob or encoder light ring; meter segments × channels; one LED per 8 mm of lit touch strip)
+ screen area × `perScreenSqIn` (a jog centre display counts as 2.4 in²) + jog ring + sound card
+ standalone computer (standalone / hybrid) + `motorizedJog` per motorized platter.

`estimateWeightKg`: faceplate area × (70 % body material + 30 % faceplate material density per cm²)
+ electronics base + per control + jog diameter × `perJogByDiameterMm` (+ motor) + screens + standalone computer.

Pricing formulas are documented in `pricing/engine.ts` and `07-pricing-and-costs.md`.
