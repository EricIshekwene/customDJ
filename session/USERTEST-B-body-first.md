# USERTEST-B: body first, then bigger things (final pass 1, STORY-B)

**Verdict.** This person finishes, but the core promise breaks twice. Tapping **Add a main screen** or **4 channels** grows the body they chose, with no "Body grows" tile first and no word about the body in the toast. 573 × 375 mm became 592 × 520 and 692 × 396.
Where the app asks first, it is excellent: the jog tiles say "Body grows 213 mm wider … +$570" and grow only on a tap. The inspector says "6 inch fits this body" next to a "Body grows 14 mm" button. A typed size is clamped with the reason given. The band tiles, hold-to-force, amber outline, Review "Set your way" and one-step Undo all work.
**"Put it back in line" failed for a part dragged off its spot.** It refused with a reason that is not true, and the build stayed "Not playable yet" until I used Undo.
Also stopped them: deck-count tiles that grow the body without saying so first, a deck 1 jog change that leaves deck 2 unmatched on a mirrored board, pad grids that say "No room" with no way forward, and a reload that drops Advanced mode and the step they were on.
**Counts: 3 blocker, 6 should-fix, 7 nice.**

Build tested: commit `21b73ed`, tracked tree clean (only `session/FINAL-PASS-1.md` untracked), built 06:46 UTC to
`/tmp/story-b/dist`, served by `vite preview` on :5202. Headless Chromium (swiftshader), 1440 × 900, real clicks, drags
and typing. I read the store only once, to confirm the forced band override was still saved after a reload
(`localStorage gear-builder.build.v1` held `overrides: [{ link: "band-whole-parts" … }]`). No verdict on speed. Pictures
are in `/tmp/story-b/`. I looked at every picture cited here.

## The person and what they did

A picky builder. Start → Two-deck essentials → Build → Body. They type the width as 480 and get 573 ("Width stopped at
573 mm: loop controls (deck 2) hangs off the body"). They type the depth as 300 and get 375. That 573 × 375 body is "their" body. Then
they ask for bigger things one at a time and undo each one: a 10 inch jog, 4 decks, 4 separate jogs, Raised rear Step, a main
screen, more pads (4 × 4), 4 mixer channels, 100 mm faders (read only). Then Advanced mode: they drag the band "How far
forward" between stops, hold it through the screen, drag the left pad grid under the jog, read the amber outline and
Review, use "Put it back in line", "Keep it my way", type a too-small width, and use the inspector on the deck 1 jog. They
reload twice.

Undo: every Undo I checked took back exactly one step and restored the price, the body size and the selection. That covers
the 10 inch jog, Any size, 4 decks, 4 separate jogs, the screen added twice, 4 × 4, 4 channels, the band snap, the band
forced, Put back, the pad drag, the 520 width, the 5 inch deck 1 jog and the band tile. Redo worked once (10 inch). This is a
real strength.

## Blockers

### B1. Adding a main screen grows the chosen body by 145 mm, and nobody says so
- Steps: Body typed to 573 × 375 (Simple). Raised rear → Step. Browse and screens → **Add a main screen**.
- Expected (owner: "earlier choices (the body) win"; LINKED-PARTS 4.2: "The body never grows silently"): the screen fits
  around the pinned body, or the button reads "Body grows N mm" and the body grows only on that tap.
- Happened: the body became **592 × 520** (19 mm wider, 145 mm deeper). The only toast was "Added Main screen. Band now
  ends 194 mm from the back, with its parts · +$160 est.", with no word about the body. The button had no warning. The
  same happens in Advanced mode, where the toast adds a "Keep it my way" that stays about 6 s. Review then tells them
  "At 520 mm deep, this is hard to transport", about a depth they never chose. Undo restores 573 × 375 in one step.
- Pictures: `05-type-width-480.png`, `08-type-depth-300b.png` (their body), `20-add-screen.png` (toast),
  `21-screen-band-top.png` (the body is now almost square), `23-undo-screen-top.png` (after Undo), `38-review-forced.png`
  (Review shows 592 × 520).

### B2. Four mixer channels grow the chosen body by 119 mm, and the toast talks only about the band
- Steps: same 573 × 375 body. Mixer → How many channels → **4 channels**.
- Expected: the tile says "Body grows 119 mm" before the tap, or the channels fit inside.
- Happened: the body became **692 × 396**. The toast said "Added 2 channels like channel 1. Band now ends 70 mm from the
  back, with its parts". The tile showed no price and no growth. Undo restores it in one step.
- Picture: `29-4ch-top.png` (look at the body's proportions).

### B3. "Put it back in line" refuses to put a dragged part back, and gives a reason that is not true
- Steps (Advanced): the band is held through the screen (set your way). Click the left pad grid, drag it on the model
  under the deck 1 jog. The status reads "Not playable yet · 1 to fix · 2 set your way". Review → Set your way → "Parts closer
  than usual" → **Put it back in line**.
- Expected: the pads go back to their spot, as the band's own Put back does.
- Happened: the toast says "Not done: the band edge cuts the loop controls (deck 1)" and nothing moves. I then put the
  band back in line first (that worked: band at 131 mm, screen whole on the band, the loop buttons far in front of the
  edge) and pressed the pads' Put back again. Same refusal, same reason. The pads stay under the jog and the build stays
  "Not playable yet". Only Undo (which worked, one step at a time) or "Tidy the layout" gets them out. Tested in this one
  setup.
- Pictures: `50-pad-drag-release.png`, `51-review-2-setyourway.png`, `52-pads-put-back-top.png`,
  `53-both-put-back-top.png` (band back in line, pads still under the jog), `55-undo2-after-putback.png` (Undo
  recovers).

## Should-fix

### S1. The deck-count tiles grow the body without saying so first
- Steps: 573 × 375 body → Decks → **4 decks**, then (after Undo) **4 separate jogs**.
- Expected: like the jog tiles, "Body grows 119 mm wider …" on the tile before the tap.
- Happened: the tiles show no growth and no price. The growth is announced only after the tap ("Body grew 119 mm wider
  and 21 mm deeper · +$150 est." and "Body grew 555 mm wider …"). "A much wider board" is the only hint. After 4 decks,
  the "Left and right" line also says "Right now neither: the decks were moved by hand. Pick one to line them up." The
  person moved nothing by hand.
- Pictures: `14-decks-chapter.png` (no labels), `15-4decks.png` (toast and the "moved by hand" line), `16-4decks-top.png`,
  `17-4separate.png`.

### S2. Changing the deck 1 jog in the inspector leaves deck 2 unmatched on a mirrored board
- Steps (Advanced, Left and right = Mirrored): click the deck 1 jog on the model → inspector Size → **5 inch**.
- Expected (LINKED-PARTS 6 names this exact example): deck 2 follows, one toast, and "Keep it my way" if they want it
  different.
- Happened: deck 1 is 5 inch, deck 2 stays 6 inch, and no toast appears. The unit is lopsided with nothing said. Undo is fine.
- Picture: `68-keep-mirror-top.png`.

### S3. Pad grids say "No room on this body" with no way forward, including fewer pads
- Steps: 573 × 375 body → Pads.
- Happened: **4 × 4** and even **2 × 2** (fewer pads than the current 2 × 4) read "No room on this body". Tapping 4 × 4 does
  nothing: no toast and no reason. Yet 1 × 8 and 3 × 3 offer "Body grows". After choosing Small 22 mm pads, 4 × 4 offers
  "Body grows 19 mm wider and 63 mm deeper" and 1 × 8 switches to "No room". To this person, the rules look random. The
  browse knob "Large (30 mm)" and the 10.1 inch and 12 inch screens also say "No room on this body" with no grow option.
- Expected: each tile either fits, offers "Body grows N mm", or names the smaller option that fits.
- Pictures: `25-pads-tiles.png`, `26-tap-4x4.png`.

### S4. Dragging the body width slider below the limit does nothing and says nothing
- Steps (Simple): Body → drag the Width thumb well to the left.
- Happened: the thumb does not move. It is not even taken to the limit, and the panel still says "Fits your parts, with
  10 mm to spare". Typing a smaller number in the same field gives a clear "Width stopped at 573 mm: loop controls
  (deck 2) hangs off the body". Repeated from 592 and from 595: the value stays where it was. Small drags inside the
  limit work.
- Pictures: `03-width-drag-mid.png`, `04-width-drag-release.png`, `70-simple-width-drag-mid.png`.

### S5. The Review words for a forced part are wrong or point nowhere
- "Parts closer than usual: Jog wheel (deck 1) and performance pads (deck 1). Left closer together than the usual gap."
  The pads are completely under the jog, not "closer than usual".
- The Essentials line says "… Fix it in the Layout step" and "Fix them in the Layout step". There is no Layout step
  (the steps are Start, Build, Connect, Review).
- The same band breach shows three times (Worth a look, Essentials, Set your way) with two different fixes: "Move the
  band edge to 131 mm" (in mm) and "Put it back in line", while the slider speaks in % (19 %).
- Pictures: `39-review-forced-list.png`, `40-review-setyourway.png`, `51-review-2-setyourway.png`.

### S6. A reload drops Advanced mode and the step they were on, so "set your way" disappears
- Steps: Advanced, Build → Body, band forced (1 set your way) → reload.
- Happened: the app opens on **Start** in **Simple** mode. The status no longer shows "1 set your way", and the amber
  outline around the screen is gone. The band is still through the screen, now listed only as "worth a look". Switching
  back to Advanced brings both back, so the override was kept. The first reload (Simple) also went back to Start from
  Body. The build itself survived both reloads exactly (size, band, pads, price).
- Pictures: `30-reload-1.png`, `59-reload-2-top.png` (Simple, no amber), `60-reload-2-advanced-top.png` (amber back).

## Nice

- **N1.** The toast with "Keep it my way" lasts about 6.4 s and carries a long sentence plus two actions. I missed it once
  while I was still reading. `32-screen-toast-keep.png`.
- **N2.** In Advanced, the band slider's stop ticks have no names. The Simple tiles name them well ("The main screen, ends
  131 mm from the back" / "Main screen and browse and load, ends 194 mm"). `33-band-slider-adv.png`,
  `72-simple-band-tiles.png`.
- **N3.** Copy: "play & Cue (deck 1) hangs off the body" (odd capitals, "hang"); "The raised band's edge cuts main
  screen" (missing "the"); after growing, the 12 inch tile reads "+$110 est. · body 102 mm wider and 40 mm deeper"
  instead of the usual "Body grows …". `08-type-depth-300b.png`, `11-tap-10inch.png`, `38-review-forced.png`.
- **N4.** The Simple jog tile "Any size" can be selected but shows no control to set a size. `13-any-size.png`.
- **N5.** The inspector's wheel-size tiles show no price and no "Body grows" (the guide tiles do). The toast that follows
  handles it well (see the delights below). `66-inspector-7inch.png`.
- **N6.** A band drag released after a short pause (about 150 ms) was kept as forced, not snapped ("Band edge kept your
  way at 31 %, across the browse and load"). An immediate release snapped to the stop correctly. This may be software
  rendering timing. `34-band-quick-release.png`.
- **N7.** When a part's chapter opens, the camera zooms close on the part, and the far half of the unit sits behind the panel.
  After a growth, the person cannot see the whole unit to judge it without pressing Top. `11-tap-10inch.png`,
  `20-add-screen.png`.

## What delighted them (keep these)

- Typed body size: clamped to the smallest buildable value, with the part named. One Undo.
- Jog tiles on a pinned body: "Body grows 213 mm wider and 73 mm deeper · +$570 est." The body grows only on the tap,
  the toast confirms it, and Undo restores it exactly. `10-jog-tiles.png`, `11-tap-10inch.png`.
- Inspector 7 inch on a pinned body: "Jog wheel needs the body to grow 14 mm wider and 14 mm deeper. 6 inch (152 mm) fits
  this body." with a separate "Body grows … +$60 est." button. Nothing changes until it is tapped. This is the
  design exactly. `66-inspector-7inch.png`.
- Band (the owner's example): Step gives "What sits on the band" tiles in Simple mode. In Advanced, holding the slider shows "Let go
  to keep the edge here, across the main screen. It stays your way." The forced state draws the band through the screen
  with a thin amber outline. The status says "1 set your way", Review lists it, and its Put back moves the band to 131 mm
  with the screen whole on the band. `35-band-hold-mid.png`, `36z-forced-screen-crop.png`, `40-review-setyourway.png`,
  `42-put-back-top.png`.
- Advanced typed width 520: the unusual thing is shown as set. Parts hang off with dashed amber, and the panel says "Too small: your
  parts hang over the edge by 62 mm". `58-adv-width-keep.png`.
- 4 decks and 4 × 4 small pads produce tidy, symmetric layouts (`16-4decks-top.png`, `28-4x4-top.png`).
