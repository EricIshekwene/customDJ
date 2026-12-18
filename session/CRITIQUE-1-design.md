# CRITIQUE-1 (design): senior product designer pass

**Verdict.** Yes, a person would finish: every step, chapter and overlay works, and the calm Apple-style chrome holds up in light and dark at all three widths.
**Delights:** the hero model on its studio sweep, the estimate ticker with its range, size tiles that say what they cost and what they do *before* the tap, the toast "Body grew 188 mm wider, +$70 est. · Undo", the right-click menu with a reason on its greyed row, grouped search, the engraving surface map, and dark chrome that leaves the unit alone.
**What drags it down:** (1) chapter close-ups push the unit under the panel and off the left edge, so the twin deck ("Choices apply to both decks") and a body that just grew stay off screen. (2) Four stacked navigation layers before the first choice (about 210 px on desktop; on a phone the options start at y≈520 of 844).
(3) Two generic-form spots break the owner's "no generic forms" rule: the inspector (a dropdown for the pad grid) and the whole Connect step. (4) In dark mode, light tile wells and invisible black swatches.
Counts: **0 blockers, 11 should-fix, 9 nice.** Ranked below by how much each would lift the experience.

Snapshot: commit `21b73ed`, built to `/tmp/crit-design/dist`, served on :5204. Headless Chromium (SwiftShader). Real clicks, keys and right-clicks; the store was not called. I gave no verdict on speed. Pictures are in `/tmp/crit-design/shots/` and I looked at every one. I checked against `session/DESIGN-REFS.md` but made no Mobbin calls this pass, so there is no ai_usage_notice to quote. I did not test drag-and-drop (the STORY agents cover it).

## Should-fix

**D1. Chapter close-ups crop the unit under the panel and off the stage (should-fix, rank 1)**
- Steps: Start, then Next through Platters and jogs, Transport, Pads, Loops and cues, Browse and screens (1440 and 1024, light and dark).
- Expected: the camera goes to "the part being edited" and shows *every* copy of it, because each card says "Choices apply to both decks".
- Happened: the camera centres on deck 1. The unit runs past the left edge of the window and slides under the floating panel, where it fades into the backdrop. Deck 2's jog and pads are half hidden behind the panel (`12-build-ch04-1440.png`, `ch06`, `ch07`, `ch10`, `70-1024-dark-transport.png`, `71-1024-light-transport.png`), which breaks "model left, editing right". After a size tile grows the body ("Body grew 188 mm wider"), the camera stays on the close-up, so the change the toast just announced is not visible (`52-dark-toast-1440.png`, `53-…`). On a phone, part chapters do not close in at all (`84-390-light-jogs.png`).
- Fix: frame inside the *visible* stage rectangle (window minus panel, gaps and toolbar), not the canvas. Include every instance of the chapter's part types (both jogs, both pad grids) with a 24 px margin. After any edit that changes the body size, pull back to the whole unit for about 800 ms and flash the new edge, then return. On a phone, a part chapter should zoom so the part fills about 60% of the strip.

**D2. Four layers of navigation before the first choice (should-fix, rank 2)**
- Steps: Build at 1440, then at 390.
- Happened: step tabs, then the headline "Build. Shape, parts and style of your controller." (it repeats the tab), then the Shape / Parts / Style rail, then the numbered chapter row, then the eyebrow "PART 2 OF 8", then the chapter title. The first tile sits at y≈510 of 900 (`12-build-ch03-1440.png`). On a phone the stack also takes in the toolbar pill and the Playable + Simple/Advanced row, so the first option starts at y≈640 of 844 with about 250 px for options (`83-390-light-decks.png`, `84-390-light-jogs.png`).
- Fix (Givingli and Apple Store do one rail): drop the "Build." headline once the rail shows (the tab already names the step). Put the eyebrow into the chapter pill ("2/8"). On a phone, fold the Playable + Simple/Advanced row into the sheet header (Playable as a dot on the Review tab, Simple/Advanced in the "…" overflow). Target: the first choice in the top 45% of the panel on desktop and the top 55% of the sheet on a phone.

**D3. The chapter row clips, lingers and misreports (should-fix, rank 3)**
- Happened: labels are cut hard at both edges with no fade ("Loops and cue", and half a blue check circle at the left, in `12-build-ch02/05/06-1440.png`, `73-1024-light-engraving.png` "Loop"). On Body, the blue underline sits under "1 Decks" as if Decks were current (`12-build-ch02-1440.png`). The row stays on Body, Finish, Engraving and All parts, where no chapter is current (`12-build-ch11/12-1440.png`, `14-allparts-1440.png`). The Parts count reads "8/8" on arrival at Browse even though Effects was never added (`12-build-ch10-1440.png`).
- Fix: 24 px fade masks at both ends of the scroller. Show the row only while a Parts chapter is open, on desktop as well (the phone already does this). Draw the progress line under the current pill only. Count a chapter as done by its own done rule, not by a visit.

**D4. The inspector is a generic form inside a guided flow (should-fix, rank 4)**
- Steps: Build, then All parts, then tap the pads on the model (or open Pads while a part is selected).
- Happened: "Pad grid" is a plain dropdown "2 × 4 ▾", followed by a blue "Show advanced options (6)" link and a deck picker with circles 1 to 6 on a two-deck board (`48-inspector-build-1440.png`, `49-…`, `51-dark-pads-1440.png`). The same choice is a picture-tile grid one chapter over. The subtitle "From: Performance controllers and battle mixers" reads like catalog metadata.
- Fix: reuse the chapter's `Choices` tiles (pictures, cost line) for every choice option in the inspector, as DESIGN-REFS GB.T.editor already says. List only the decks on the board, plus "Move to a new deck". Rename the advanced link "More options (6)" and style it as a quiet grey pill. Drop the "From:" line.

**D5. Connect is the one step that is still a form (should-fix, rank 5)**
- Steps: Next: Connect at 1440, 1024 and 390.
- Happened: text-only option cards for How it plays, Sound card and Power, a chip row for outputs and a switch. It has none of the pictures, costs or consequences that Build has (`20-connect-1440.png`, `21-…`, `74-1024-light-connect.png`, `86-390-light-connect.png`). The camera does turn to the rear wall, but from far and low: the unit fills about 40% of the stage and the sockets being chosen are about 10 px tall. The subtitle ends with a stray "2 decks on the board."
- Fix: picture tiles (laptop, USB stick, both; USB cable, brick, mains plug, battery), each with its cost line as in Build. Outputs as socket tiles drawn at real proportion (XLR, RCA, TRS). A close rear-wall view where the socket just chosen flashes the guided-focus outline. Follow DESIGN-REFS #25 (Apple delivery rows, icon plus two lines) for the derived ports list.

**D6. Dark mode: light picture wells and invisible black swatches (should-fix, rank 6)**
- Happened: jog size tiles keep a light grey well with black dots on a near-black card, so five bright boxes glare in the panel (`63-dark-jogs-1440.png`, `91-390-dark-build.png`; transport tiles at 1024 in `70-…`). In Finish, the ABS and Matte spheres and the black colour swatch disappear into the card (`64-dark-finish-1440.png`).
- Fix: a dark well token (about #2c2c2e) for every tile picture, with the drawings in light grey and the accent kept. A 1 px ring of 14% white around every sphere and swatch, in both themes.

**D7. Option tiles carry too much copy and have ragged heights (should-fix, rank 7)**
- Happened: labels wrap ("5 inch (127 mm)", "Compact 100 mm"). The consequence line runs to four lines ("+$590 est. · body 188 mm wider and 102 mm deeper"). Tiles in one row range from 2 to 5 lines of text, and five across in a 560 px panel is cramped (`12-build-ch04-1440.png`, `54-dark-undo-1440.png`, `85-390-light-jogs-scroll.png`). The "drawn to scale" pictures for 60 to 178 mm are all small dots in a 90 px well, so scale does not read.
- Fix: label "5 inch" with a grey "127 mm" under it. One cost line pinned to the bottom of the tile ("+$110 · body grows"), with the millimetres in the hover preview and the toast. At most 4 across on desktop and 3 on a phone, with equal heights. Draw the size tiles against a fixed reference (a 12 inch outline in hairline) so small sizes read as small.

**D8. Finish material tiles do not show the material (should-fix, rank 8)**
- Happened: ABS, Polycarbonate, Aluminum and Steel are four near-identical black balls, and Steel is left alone in a second row of a three-column grid (`12-build-ch11-1440.png`, `64-dark-finish-1440.png`).
- Fix: render a real sample chip (2:1 rectangle from the same material shader: matte plastic, clear-coated plastic, brushed aluminium, steel). Use 2 or 4 columns so nothing is left alone. Spell "Aluminium" to match "colour" (or "color" throughout).

**D9. Review repeats itself and buries Start over (should-fix, rank 9)**
- Happened: there are three disclaimers ("This is an estimate, not a quote…", "This is a design preview. Nothing is ordered…", "Estimate only. Nothing here is for sale yet…"). Two cards both handle the build code ("Keep your design", "Need a moment?"). A nine-row all-green list sits right after "This build works. Nice." "Start over" is a plain grey line (`30-review-1440.png`, `31-…`, `32-…`). The build name is 15 px under a caps eyebrow while the headline is 30 px. The model gets no moment of its own; it is the same view as every step.
- Fix (Apple bag): one estimate line under the headline. One "Save and share" card with Save picture, Copy build code and Load a code. Collapse the essentials when all pass ("9 of 9 essentials ✓ · Show"). Give Start over a confirm step and red text. On arrival, let the model make one slow quarter turn to a three-quarter hero view.

**D10. The Start step stacks three decisions and two blue primaries (should-fix, rank 10)**
- Happened: on first view the welcome card's "Start building" and the footer's "Next: Build" compete. "Start building" only closes the card and stays on Start (`01-start-1440-light.png`, `10-build-body-1440.png`). Below come the kind tiles (three tall cards, then two wide ones with a different layout), an 11-chip guide preview, four starting points and a 357-unit library, all in one scroll (`02-…`, `03-…`, `04-start-1440-scroll3.png`). At 1024 the same tiles become uniform rows, which reads better (`72-1024-light-start.png`).
- Fix: either make the welcome button go to Build (and say "Start with this one") or drop it, since the panel already says the same. Give all five kinds the same row style at every width. Put "Starting points" and "Gear you know" behind a two-way segmented control so the step fits in one screen.

**D11. The price breakdown shows a "Made-to-order margin" of $440 (should-fix, rank 11)**
- Happened: the popover lists Parts $444, Assembly and test $76, Made-to-order margin $440 (`40-price-1440.png`, `68-dark-price-1440.png`). Showing a 46% margin as a line item reads as internal and invites doubt about the estimate, which the owner wants trusted and clearly labelled.
- Fix: fold it into "Build, test and support", or show categories only and end on the estimate and its range (Apple and Airbnb do not show margin).

## Nice

- **N1.** At 1024 the view buttons become four unlabelled glyphs (cube, card, cap, bar) and the rail's All parts becomes a bare "≡" (`70/71-1024-*`). Add tooltips plus labels when the room allows, or a single "View ▾" as on the phone.
- **N2.** In the gear list, the first rows all carry the same dark "Hand-laid" badge, which reads as noise. Brand casing is mixed ("RANE ONE MKII" next to "AlphaTheta OMNIS-DUO"). Phone search shows "0 decks, 0 channels" for pad units (`89-390-light-search.png`). Hide zero counts and use the brand's own casing.
- **N3.** Search results interleave decks (Top colour d1, Rim d1, Top d2, Rim d2, Ring d1, Ring d2, in `43-search-jog-1440.png`). Group by setting with a "Both decks" first row.
- **N4.** Copy: "Add a component" and "Remove component" sit next to "15 parts" and "All parts", so pick "part". "Aluminum" sits beside "colour".
- **N5.** The empty Effects chapter: the done line uses an empty circle that looks like a radio button, and two thirds of the card is blank (`12-build-ch09-1440.png`). Offer "Leave effects to the software" as a tile beside "Add an effects unit".
- **N6.** "Add a component" is a full-width blue bar that outshouts the footer's primary (`14-allparts-1440.png`). Make it a grey-fill row with a blue plus.
- **N7.** The phone stage changes height between steps (about 240 px on Start, about 330 on Build), which shifts the sheet (`80-…`, `82-390-light-body.png`).
- **N8.** In Browse and screens the part card has a "…" more button that the other chapter cards lack (`12-build-ch10-1440.png`). Make it consistent across all of them.
- **N9.** Clicking a part on the Review step only shows a label pill over the model and nothing in the panel (`46-inspector-1440.png`). Offer "Edit in Build" in that pill.

## Owner's rules, as seen

Model left, editing right from 720 px: yes, except that the close-ups slide under the panel (D1). Guided camera: yes on desktop, weak on a phone. No generic forms: broken in the inspector and Connect (D4, D5). Price is a labelled estimate: yes everywhere, and Review over-says it (D9). Dark mode is the app's theme only: yes, the unit looks the same. Search reaches settings: yes. Right-click menus fit the thing clicked: yes (jog: Edit, Duplicate, Engrave this, Rotate, Nudge with its reason, Delete; body: Edit body, Add a part here, Auto arrange, Fit body, Engrave here, Reset view, in `44/45-menu-*`, `67-dark-menu-1440.png`). The toast after a size change states the change, the cost and Undo (`52-dark-toast-1440.png`).
