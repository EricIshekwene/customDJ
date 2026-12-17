# Review 2: front end, independent pass

Date: 2026-12-17, 18:10 to 18:30 UTC. Reviewer did not build this.

## How it was tested

Playwright (Chromium, headless) against http://localhost:5190, real clicks and typing. Screenshots are in `/tmp/review-agent/shots/` (names start with the window width: `w1600-`, `w760-`, `w390-`, `v1000-`, `v760-`, `fix760-`, `eng1000-`). Scripts are in `/tmp/review-agent/` (`tour.js`, `s2.js`, `s3.js`, `s4.js`).

## Coverage, stated honestly

The box has no GPU, so the 3D stage kept the main thread busy and the first run timed out on every click at desktop sizes. I throttled `requestAnimationFrame` in the test page to get through. That cost about six minutes of a 20 minute window.

| Story | Covered |
|---|---|
| 1 First visit | Yes at 1600, 760, 390 |
| 2 Beginner, six steps | Yes at 1600, 760, 390 (Next only, every step screenshotted top and bottom). I did not change a value on every step |
| 3 Tinkerer | Partly at 760: add sheet, search, no-match, category, add, inspector opened and scrolled. Not exercised: slider, number field, dropdown, rotate, duplicate, undo and redo |
| 4 Break it | Yes at 1000: removed play and cue of deck 2, 2 issues, one-tap fix, back to Complete |
| 5 Price | Yes at 1600 and 760: all lines open, Escape, outside click |
| 6 Look and engrave | Look screens reviewed, no material or skin changed by click. Engrave: empty state, added one, typed 40 characters at 1000. Font and size not changed |
| 7 Player and mixer | Both start and report Complete (player $1,110, mixer $900 with one strip earlier removed from the controller, then replaced). Reviewed: player Base and one inspector, mixer Base and Connect. Other steps not reviewed |
| 8 Play mode | Yes at 760 |
| 9 Keyboard | Tab order through head, tabs and tiles at 1000: every stop shows an outline, no trap. Escape closes the add sheet, the build check and the price popover |
| 2400 wide | Not reviewed (the run was killed for time). 1000 wide only partly |

Console errors and page errors collected in every run: 0.

## Findings

| # | Severity | Where | What is wrong | Status |
|---|---|---|---|---|
| 1 | BLOCKER | 760x820 (any window 720 to about 880 wide), all steps, `css/02-stage.css` | The floating toolbar was wider than the stage. Undo and redo slid under the options panel and could not be reached | FIXED. `02-stage.css`: below 480px of stage the Design and Play switch lifts into its own pill above the toolbar, same pattern the phone already uses. Confirmed in `w760-75-adv-review.png` |
| 2 | BLOCKER | 1000x700 and 760x820, Base step, `steps/Base.tsx` | Tapping Player or Mixer opens "Replace your current build?" under the cards. At 1000x700 it is fully below the fold, so the tap looks dead. At 760x820 the two buttons are cut by the footer (`v760-98-player-base.png`) | FIXED. `Base.tsx` scrolls the question into view when it has opened, `16-step-base.css` adds scroll margin. Confirmed in `fix760-h-confirm.png` (Replace button bottom at 623px, footer top at 751px). Note the question only shows on a build that was changed; an untouched build is replaced without asking, which is fine |
| 3 | SHOULD-FIX | All desktop sizes, price popover, `PriceTicker.tsx` | A click on the 3D model did not close the price breakdown. The canvas stops pointer events before they reach the window listener | FIXED. Listener now runs in the capture phase. Confirmed: popover count 0 after a click on the model at 1000 and 760 |
| 4 | SHOULD-FIX | 760, Review, `css/18-step-review.css` | Size card: "592 × 396 mm" ran out of the card, the unit was clipped to "mn" (`w760-15-simple-review-top.png`) | FIXED. Stat cards now size from the panel width (container query). Confirmed in `w760-75-adv-review.png` |
| 5 | SHOULD-FIX | 760, Play mode, `css/21-misc.css` | The dark "Play mode" pill sat on top of the wordmark and build name (`w760-80-play.png`) | FIXED. On a stage under 700px it sits under the title block, left aligned. Confirmed in `fix760-f-play-pill.png` |
| 6 | SHOULD-FIX | 760 and phone, inspector, `css/23-narrow.css` | Three-across option tiles with descriptions (Loop style) wrapped to one or two words a line, 12 lines tall (`w760-60-inspector.png`) | FIXED. Three-column tiles that carry a hint stack to one column when the panel is 470px or slimmer. Confirmed in `fix760-e-inspector-tiles.png` |
| 7 | SHOULD-FIX | 760, Review and build check, `css/15-issues.css` | One-tap fix labels were cut with an ellipsis ("Add a channel strip for channel 3") | FIXED. The fix button wraps to two lines instead. Confirmed in `fix760-g-issues.png` |
| 8 | SHOULD-FIX | 390x844, every step, `css/20-mobile.css`, `Panel.tsx` | The sticky stage (about 390px), the sticky panel head (status row, Simple and Advanced, tabs: about 165px) and the sticky footer (65px) leave roughly 225px of the 844px screen for the actual options. One option card fits. This is the biggest usability problem on a phone | OPEN. Suggested: on phone keep only the tab row sticky. Let the status row and the Simple and Advanced switch scroll away (the footer already repeats the estimate), and shrink `--stage-h` to about 38dvh once the user scrolls the panel |
| 9 | SHOULD-FIX | All sizes, Layout step parts list, `steps/Layout.tsx` (off limits) | Removing a part with the row's bin gives no "Part removed" toast with Undo (the toolbar Delete does). The row vanishes and the next row's red bin lands under the pointer, so a double click deletes two parts | OPEN. Call `showUndoToast('Part removed')` in the row handler too, same as `Toolbar.tsx` |
| 10 | SHOULD-FIX | 1000 and below, Layout parts list, `steps/Layout.tsx`, `css/13-inspector.css` | Every part summary is cut mid-phrase ("In / Out buttons · Half / double ...", "Standard (44 mm) · 3-band · Tr..."). 12 of 15 rows truncate at 760 | OPEN. Show at most two facts in the summary, or drop the "9 controls" meta under 470px of panel so the summary gets the width |
| 11 | SHOULD-FIX | 760 and 390, add-a-part sheet, `CatalogSheet.tsx` (off limits) | Descriptions are cut after three or four words ("The platter you nudge, ..."), so the one line that explains a part to a beginner is unreadable. The category chips run off the right edge with a hard cut ("Disp") and no fade | OPEN. Let the description wrap to two lines (`-webkit-line-clamp: 2`), put the deck picker and Add on a second row under 470px, add a fade mask on the right of the chip row |
| 12 | SHOULD-FIX | Layout step (Simple), Engrave empty state | Two blue primaries in one view: the full-width blue "Add a component" row, or the blue "Add an engraving" button, next to the blue "Next" pill | OPEN. Make the in-step action the grey-fill secondary (`btn-fill`) or a white row with a ring, keep blue for Next. Layout row is in `steps/Layout.tsx` (off limits); Engrave is `steps/Engrave.tsx` |
| 13 | SHOULD-FIX | 760, after selecting a part, 3D (off limits) | Focusing a part zooms so far in on a narrow stage that the model fills the stage edge to edge and stays that way in Review and Play (`w760-75-adv-review.png`) | OPEN. Clamp the focus distance by stage aspect, and reframe when the selection clears or the step changes |
| 14 | SHOULD-FIX | Build check drawer | Two issue cards for one cause ("no play button", "no cue button") carry the identical button "Add play and cue to deck 2" (`v1000-91-check-issue.png`) | OPEN. Merge issues that share a fix into one card, or show the button once |
| 15 | POLISH | 390, tabs, `css/03-panel.css` | "Base" and "Look" tabs are 31px wide (44px tall). Under the 40px target | OPEN. `min-width: 40px` on `.tab` under 720px, the row has the room |
| 16 | POLISH | 390, Advanced Look and Connect, `css/10-inputs.css` | Switches are 51x31, under the 40px touch target | OPEN. Add a transparent `::before` with `inset: -6px 0` on `.switch` under 720px |
| 17 | POLISH | 1600 and 760, price popover, `css/04-ticker.css` | With a group open the list scrolls inside the popover but nothing shows that the total is below (`w1600-31-price-open.png`) | OPEN. Make the totals block `position: sticky; bottom: -24px` with a white background and a hairline on top |
| 18 | POLISH | 760, Engrave | "Want your name on the platter?" hint wraps to four short lines beside the "Open jog wheel" button | OPEN. Stack text over button under 470px of panel |
| 19 | POLISH | Welcome card, desktop | The card sits on the middle of the model and hides most of it, so the first thing a new user sees of the product is covered (`w1600-01-welcome.png`). At 1000 and 760 it hides the model completely | OPEN. Dock it to the lower part of the stage above the toolbar, or dim nothing and show it as a slim strip |
| 20 | POLISH | Price popover | The open group label turns accent blue ("Controls"). Everything else in the panel marks state without blue text | OPEN. Keep the label `--text` and rotate the chevron only |
| 21 | POLISH | Narrow desktop, club lighting, `css/02-stage.css` vs `css/21-misc.css` | In club lighting the lifted Design and Play pill keeps a 10 percent white track inside a dark pill (rule order). Not screenshotted | OPEN. Add `.stage[data-club="true"] .tool-play .segmented { background: transparent }` inside the same container query in `21-misc.css` |
| 22 | SHOULD-FIX | Build check drawer, core check logic (off limits) | With one channel strip removed the header says "87% complete · playable as is" and "8 of 9 essentials" while the essential "A way to blend decks" is unticked and the issue is only "Worth a look" (`fix760-g-issues.png`). An essential cannot be missing and the build playable at once | OPEN. Either the item is recommended (tag it so and do not count it in essentials) or the build is not playable (make it "Needs fixing") |
| 23 | SHOULD-FIX | 1000, Engrave, 3D (off limits) | A 40 character engraving at 7 mm is accepted (counter 40/40, estimate $960 to $1,000) but nothing readable shows on the model at the default camera, the camera does not move to it, and there is no warning if it runs off the faceplate (`eng1000-a-long.png`) | OPEN. Focus the camera on the engraving while its card is open, and add a build check issue when the text box leaves the faceplate |
| 24 | POLISH | 760, step headline | "Connect. How / will you play it?" broke after one word of the tail | FIXED. `23-narrow.css`: `text-wrap: balance` on `.lead-title`. Not re-screenshotted |
| 25 | NOT VERIFIED | 2400 wide; slider, number field, dropdown, rotate, duplicate, undo, redo; player Layout, Look, Review; Tab order past the first 14 stops | Not reviewed inside the time limit | OPEN. Needs another pass |

## Checked and found in order

Selected tiles use a 2px accent ring on white with no tint. Segmented controls have a dark thumb. Prices carry "Estimate" in the ticker, the footer, the popover and the Review headline. Copy is sentence case, no em dashes seen, no real brand names seen. Focus outlines show on every tab stop tested. No horizontal page scroll at 760 or 390.

## Files changed by this review

`src/ui/PriceTicker.tsx`, `src/ui/steps/Base.tsx`, `src/ui/css/02-stage.css`, `15-issues.css`, `16-step-base.css`, `18-step-review.css`, `21-misc.css`, `23-narrow.css`. All additions are appended rules or one-line changes. `npx tsc -p tsconfig.app.json --noEmit` passes with no errors.
