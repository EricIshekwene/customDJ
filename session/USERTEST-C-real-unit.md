# USERTEST-C: a working DJ starts from a real unit (final pass 1)

**Verdict.** Yes, this DJ would finish. They'd load three real units, make each one theirs and reach Review with a believable labelled estimate.
**Delighted by:** the PERFORMER style load, which is very close to the real one from the top and at an angle. The camera flies to the part being edited, Undo restores the exact unit, a drag shows "Drop: the body grows 48 mm deeper" before letting go, and search lands right on "Pad colour" and the crossfader "Curve knob".
**Stopped or surprised by:** there is no way to take another unit's jog. Picking a smaller jog made the body grow. A dropped fader jumped to the opposite corner. The CDJ-3000 and Xone:92 styles miss things a DJ notices at once (silver jog top and no tall feet on the player, slate-blue faceplate and no mic faders on the mixer). The price "Compare" copy says a custom build costs more right next to numbers that show it costing less.
**Counts:** 0 blocker, 10 should-fix, 8 nice.
**Build:** my own copy of `21b73ed` (tree clean at build time apart from the untracked brief), `vite preview` on :5203, headless Chromium with swiftshader at 1440x900. Pictures are in `/tmp/story-c/`. Side-by-sides with the reference photos are in `/tmp/story-c/cmp-*.png` (kept outside the repo).

## How I played it

1. Start, then "Start from gear you know", then the PERFORMER chip. I checked the Top and Orbit views against my memory of the unit and the reference photos, then opened the build check and the price.
2. Right-clicked the deck 1 jog and chose Edit. Tried to "swap the jog for the CDJ-3000's" through the menu, then search. Fell back to the size tiles (Club 206 mm), turned the motor off and tried the top surfaces.
3. Finish: white faceplate. Search: "top colour", "slipmat", "pad colour", "crossfader curve".
4. All parts, then Add a component, then searched "paddle" and **dragged** Effect paddles onto the mixer. Then Review.
5. Ctrl K "CDJ-3000", Enter. Compared Top and Orbit with the reference photos, then Review numbers and the jog's Top tab.
6. Start search "Xone:92", picked the hand-laid one, compared the Top view, right-clicked a fader strip, a knob and the body. Made the faceplate brushed grey aluminium, then **dragged** a Single fader to the bottom-left free area.

## Should-fix

### C1: There is no way to give my unit another device's jog (or any part from another unit)
- **Steps:** Loaded the PERFORMER. Right-clicked the jog: Edit, Duplicate, Engrave this, Rotate a quarter turn, Nudge to grid, Delete. The card's "…" menu shows the same list. Ctrl K "CDJ jog" gave "Nothing matches". "swap jog" gave "Nothing matches". "CDJ-3000" only offers "In the style of Pioneer DJ CDJ-3000 · Start again from this layout".
- **Expected as this DJ:** "Use the jog from… CDJ-3000 style" (size, top, centre screen and ring as that unit has them), reachable from the jog's right-click and from search.
- **What happened:** the only way to get the CDJ-3000's jog is to load the whole CDJ-3000 and lose the build. I approximated it by hand: "Club full size (206 mm)", motor off, then the Top tab. That works, but nothing tells me I got it right.
- **Pictures:** `08-rightclick-jog.png`, `10-jog-more-menu.png`, `11-search-cdj-jog.png`, `12-search-jog.png`.

### C2: Picking a *smaller* jog grows the body, and then the unit's own jog no longer fits
- **Steps:** On the PERFORMER (body 783 x 376 mm) I opened Platters and jogs. The "Mini 60 mm" tile already read "Body grows 5 mm wider and 8 mm deeper". I tapped it anyway.
- **Expected:** a smaller wheel leaves the body as chosen (earlier choices win). Going back to 8.5 inch should be free again.
- **What happened:** the body went to 788 x 384 mm. Every bigger tile then asked for more body: "Club full size (206 mm) Body grows 20 mm wider · +$410", "8.5 inch (216 mm) Body grows 26 mm wider and 10 mm deeper · +$630". That is the size the unit had a minute earlier on its own body. Two Undos restored 783 x 376 and $2,870 exactly (good), but without Undo there is no way back. The mini jog on the Performer deck is a tiny knob in an empty plate. That is fine as an unusual move shown as is.
- **Pictures:** `14-jog-size-tiles.png` (tile before), `17-jog-mini60.png`, `18-body-after-mini.png`, `19-after-two-undos.png`.

### C3: A dragged part lands in the opposite corner, not where I dropped it
- **Steps:** Xone:92 style, Top view. Add a component, searched "fader", then dragged "Single fader" to the empty bottom-left area, left of channel 1 and under the knob bank, where the real unit's mic and return faders sit.
- **Expected:** it lands where I let go, or I'm told why it can't.
- **What happened:** the drop hint read "Drop to place in the nearest free spot", and the target box was at the *top right* beside the master meter. The fader landed there ("Added Single fader · +$17 est."). The spot I chose looked clear. Nothing said what was wrong with it, and the "nearest" spot was the farthest corner.
- **Pictures:** `51-xone-drag-fader-hover.png`, `52-xone-drop-fader.png`.

### C4: The CDJ-3000 style doesn't read as a CDJ-3000 in three places a DJ looks first
- **Steps:** Ctrl K "CDJ-3000", Enter, then the Top and Orbit views. Compared with the private reference photos, side by side in `/tmp/story-c/cmp-cdj-top.png` and `/tmp/story-c/cmp-cdj-angle.png`.
- **Expected / what happened:**
  - The jog top is a light silver plate (Top tab: "Touch metal", Top colour Default). The real top is near-black, with a chrome rim and a dimpled side. This is the biggest likeness miss on the unit.
  - The real player stands on four tall metal feet that lift it well off the table. Ours sits almost flat on 6 mm round feet ("Feet: Round · 6 mm high" in Review).
  - CUE and PLAY are filled tan and green caps. The real ones are dark caps with an orange or green ring.
  - USB and SD are on the front wall. On the real unit they are on the top, left of the screen.
  - Review shows 7.4 kg and 14 W. The real unit is about 5.5 kg and 40 W, while size (329 x 453) matches exactly. A DJ who knows the weight will notice.
  - What's right: the raised screen band, the A–H hot cue row, big CUE/PLAY bottom left, the tempo fader on the right and the light ring.
- **Pictures:** `37-load-cdj-after-enter.png`, `38-cdj-top.png`, `39-cdj-orbit.png`, `42-cdj-jog-top-tab.png`.

### C5: The Xone:92 style is the wrong colour and is missing its mic and return faders and filter columns
- **Steps:** Start search "Xone:92", then the hand-laid "Allen & Heath Xone:92", Replace, Top view. Compared with the reference photos in `/tmp/story-c/cmp-xone92-top.png`.
- **Expected / what happened:**
  - The faceplate is slate blue. The real one is silver (the newer one is near-black). Nobody would call this one blue.
  - The two mic/return channels on the left have no faders. The real unit has two short faders bottom left.
  - The two filter sections (LFO, resonance, the big FREQ, HPF/BPF/LPF, FILTER ON) sit as a row along the bottom. On the real unit they are columns either side of the four channels, so the overall silhouette reads as a generic 4-channel mixer.
  - The list says "2003 · 4 channels", but the MK2 entry right under it says "6 channels" for the same layout family.
  - What's right: four strips of seven knobs, cue keys, faders with meters, the master meter top right and the X/Y crossfader.
- **Pictures:** `44b-xone92-loaded.png`, `45-xone92-top.png`, `49-xone-silver.png` (after I made it brushed grey aluminium myself, which is closer).

### C6: The price "Compare" copy contradicts its own numbers on players and mixers
- **Steps:** Opened the price popover and Review for each unit.
- **What happened:**
  - PERFORMER: $2,870 against compare rows of $798, $1,699 and $2,159, plus "Why a custom build costs more…". That is consistent.
  - CDJ-3000 style: **$1,240**, compare rows "Used pro standalone media player $1,010 / Pro standalone media player $1,599 / Entry club-format player $1,699", followed by "Why a custom build costs more: …". The custom estimate is below two of the three retail rows, and about half of what a DJ knows a real CDJ-3000 costs.
  - Xone:92 style: **$820** against "Entry 4-channel **rotary** mixer $600 / Boutique 4-channel **rotary** mixer $1,600 / Flagship 4-channel club mixer $2,899", with the same "costs more" line. The Xone:92 is a fader mixer, not a rotary.
- **Expected:** the "why it costs more" line appears only when it does cost more, and the compare rows are the same class (club player and fader club mixer).
- **Pictures:** `06-performer-price.png`, `46-xone-price.png`. CDJ numbers are in the Review text (`37-load-cdj-after-enter.png`).

### C7: Search swaps in a real unit over an edited build without asking, while the Start list asks even for an unedited one
- **Steps:** With my edited PERFORMER (white faceplate, paddles, 206 mm jogs, motor off) I pressed Ctrl K, typed "CDJ-3000" and hit Enter. Later, on the unedited CDJ-3000, I picked Xone:92 from the Start list.
- **What happened:** the search path replaced the edited build at once, with only a "Started from a layout… Undo" toast. The Start-list path showed "Replace your current build? … Keep my build / Replace" for a build I had not touched.
- **Expected:** the confirmation when there are edits to lose, on both paths.
- **Pictures:** `37-load-cdj-after-enter.png`, `44-xone92-loaded.png`.

### C8: Search for "top colour" lands below the setting
- **Steps:** Ctrl K, "top colour", Enter (first row: "Top colour · Jog wheel, deck 1").
- **What happened:** the camera flew to the jog and the panel opened the advanced options. It then scrolled to the bottom of the card ("Words round the top", "Remove component"). The "Top colour" row ended up off screen above, at y = −611. "Pad colour" and "crossfader curve" landed exactly, with the row ringed.
- **Pictures:** `27-search-topcolour-jump.png` (wrong), `28-search-pad-colour.png` and `28-search-crossfader-curve.png` (right).

### C9: Right-click menus are the same list for a round jog, a channel strip and a knob
- **Steps:** Right-clicked the Performer jog, the CDJ jog, a Xone channel strip, a Xone FREQ knob and the body.
- **What happened:** the jog, strip and knob menus are all Edit, Duplicate, Engrave this, **Rotate a quarter turn**, Nudge to grid, Delete. The knob also gets "Move to front wall". "Rotate a quarter turn" on a round jog means nothing to a DJ. There's nothing jog-like (wheel size, apply to both decks, use another unit's jog) and nothing channel-like (copy this channel to all, add a channel). The body menu does fit (Edit body, Add a part here, Auto arrange, Fit body to parts, Engrave here, Reset view).
- **Pictures:** `08-rightclick-jog.png`, `40-cdj-rightclick-jog.png`, `47-xone-rightclick-fader.png`, `48-xone-rightclick-body.png`.

### C10: The build check on a freshly loaded real unit says "30 parts share space" and doesn't say which
- **Steps:** Loaded the PERFORMER and opened the build check right away.
- **What happened:** "Playable as is · 4 suggestions", including "30 parts share space … printed labels of one part may sit under the other" and "2 parts are packed tight". This is the unit's own layout, which I haven't touched. There is no list or highlight of which 30 parts, so I can't check or act on it. The weight note (12.4 kg, real 12.8 kg) and the booth note are fair.
- **Expected:** a real unit's own layout loads clean, or the note names the parts and offers to show them on the model.
- **Pictures:** `05-performer-buildcheck.png`.

## Nice

### N1: The loaded Performer jog ticks "Any size", not "8.5 inch (216 mm)"
The price breakdown says "216 mm motorized platters", and the 8.5 inch tile shows no price change, yet the tick sits on "Any size". **Pictures:** `13-jog-chapter-top.png`, `14-jog-size-tiles.png`.

### N2: Odd price steps between jog sizes
From 216 mm: "Club full size (206 mm) −$200", "10 inch (254 mm) +$80". From 206 mm: "8.5 inch (216 mm) +$200", which is the same as "Any size +$200". 10 mm more wheel costs more than 38 mm more. **Pictures:** `14-jog-size-tiles.png`, `15-jog-club206.png`.

### N3: A white faceplate hides the white keys, and the fader plate stays black without a word
The hot cue, roll, sampler and stems keys and the small top keys are white-on-white. The sunken fader plate keeps its black (it's one of the body's "4 panels of its own"), but the Faceplate colour control doesn't say so. **Pictures:** `25-faceplate-white.png`, `26b-white-top-crop.png`.

### N4: All parts and Review list a real unit as 80 rows of "Button grid" and "Single button · Custom · Custom · Rectangle"
Only the jogs, tempo faders, Play & Cue and pads sit under DECK 1 and DECK 2. Everything else (loop, beat jump, shift, browse, for both decks) is under SHARED with generic names, twice. The Review "Components" list is the same, unordered. **Pictures:** `29-all-parts.png`, `30-catalog.png`.

### N5: The "Top" view button stays lit after the camera moves to a part
After the search jump, and in Finish, the toolbar still shows Top as active while the camera is at an angle. **Pictures:** `27-search-topcolour-jump.png`, `49-xone-silver.png`.

### N6: The catalog's price before a drop differs from the price after it
The Effect paddles card said "+$40 est., includes +$14 est. for a bigger body". The drop cost "+$26 est. · body grew 48 mm deeper, +$44 est." (+$70 in all). The toast explains it, but the card promised less. **Pictures:** `32-drag-paddles-hover.png`, `33-drop-paddles.png`.

### N7: Searching "fader" in the catalog on a *mixer* lists Club, Controller and Battle decks first
The single fader and fader bank are further down. **Picture:** `50-xone-catalog-fader.png`.

### N8: Small Performer misses
Each deck's big transport key shows "▶II" where the real one is printed START/STOP. The pads are more saturated than the real pastel set (hot magenta). Otherwise the top and angle views match the real layout key for key, including the four blue FX encoders, the two paddle windows, the sunken fader plate and the front grilles. **Pictures:** `cmp-performer-top.png`, `cmp-performer-angle.png`.

## What worked (keep)
- PERFORMER style likeness, top and angle (`03-performer-top.png`, `04-performer-orbit-crop.png`). The real weight is 12.8 kg and the app says 12.4 kg.
- The camera flies to the jog, pads and crossfader when editing or searching (`09-jog-edit.png`, `28-*.png`).
- The price is always labelled an estimate, with "Custom-build estimate for this layout, not the retail price of the real unit." The toast after an edit says "Estimate down $320, now $2,350" with Undo (`20-jog-206-motor-off.png`).
- The drag shows the consequence before drop ("Drop: the body grows 48 mm deeper") and lands the paddles where dropped (`32`, `33`).
- One Undo per edit restores body size and price exactly (`19-after-two-undos.png`).
- Player and mixer chapters are tailored (Screen, Jog, Transport, Cues and loops, Tempo; Channels, EQ and filters, Faders and crossfader…).
- "In the style of" wording and the non-affiliation line appear wherever a real unit is named.
