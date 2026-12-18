# REVIEW-6: round 11 (CORE11, ART11, UI11, LIKE11)

Reviewer: independent, read only. Scope: the uncommitted working tree against `7c7b72a` (`git diff 7c7b72a` plus the
untracked files), checked against `session/ROUND11-BRIEF.md`. Every browser check ran in my own headless Chromium
(swiftshader, `routeWebSocket` blocked) against the dev server on :5190. Scripts and pictures are in `/tmp/review6/`
(`shots/*.png`). I changed no file other than this one.

**Checks run once each, from `app/` (03:33 to 03:34):**
- `npx tsc -p tsconfig.app.json --noEmit`: exit 0, no errors.
- `npx vitest run`: exit 0, **42 files, 805 tests passed** (25.8 s).

**Caveat:** LIKE11's size-outlier work was still landing while I reviewed. `app/src/core/library/data.json` changed at
03:41, after the test run (GO-DJ, DJControl Mix, DJControl Starlight, DJ2GO2 Touch and Record Mate now differ from
`7c7b72a`, as well as the Performer and the Four). New untracked flagship and topview files appeared at 03:34 and
03:52, and `session/LIBRARY-COVERAGE.md` and `tools/library/finalize-summary.txt` changed. The results above do not
cover those files (see R6-9).

Counts: **2 BLOCKER, 7 SHOULD FIX, 8 NICE.**

---

## Blockers

### R6-1 BLOCKER: an SVG with a `<foreignObject>` taints the shared faceplate canvas. The top panel then stops updating for the rest of the visit, and the picture is never saved.
`app/src/core/artwork.ts:242-257` (`rasterise`), `:316-319` (`pickArtwork` stores a record with no pixels),
`app/src/three/textures.ts:186` (skin `drawImage`), `:394-397` (logo masks), `app/src/three/Stage.tsx` (one face canvas
for the whole visit).

What happens: Chromium taints any canvas that has an SVG with a `<foreignObject>` drawn on it. diagrams.net exports
and any SVG with HTML text have one. `rasterise` notices this only by accident: `getImageData` throws, and the catch
treats the picture as "opaque". After that, `toBlob` and `toDataURL` both fail quietly. The picture is accepted
anyway, `skin.art` is set, and `drawSkin` draws the tainted canvas into the one shared faceplate canvas. That canvas
stays tainted for good, and every later `texSubImage2D` fails. Reproduced (`/tmp/review6/taint-debug.cjs`): picking
`evil.svg` and then a plain JPEG gave three `THREE.WebGLState: SecurityError ... Tainted canvases may not be loaded`
errors. The faceplate stayed plain dark on screen (`shots/art-svg-skin.png`, `shots/art-skin-light.png`,
`shots/art-skin-dark.png`), and so did every later top-panel change (colour, skin, top engravings) until a reload. The
IndexedDB record for the SVG had `blob: 0, url: 0`, so after a reload the picture reads as "not on this device". The
same SVG picked as a logo taints the logo's decal canvas, or the faceplate canvas when the logo is on the top panel.

The good news: nothing ran and nothing was fetched. The SVG's `<script>` and `onload` set no flag, and its remote
`<image>` and `<foreignObject><img>` made no off-site request.

Fix:
1. In `rasterise`, probe the result right after `drawImage`: `try { ctx.getImageData(0, 0, 1, 1) } catch { throw new Error('tainted') }`.
2. In `pickArtwork`, refuse such a file in plain words: "That SVG has parts the builder cannot draw. Save it as a PNG
   and pick that."
3. Optionally, refuse an SVG earlier by reading its text with `file.text()` (never inserting it) and checking for
   `<foreignObject`.
4. Never store a record without `blob` or `url`.
5. Defence in depth: mark a `LoadedArt` as `tainted` and have `drawSkin` and `drawArtEngraving` skip it, so the shared
   canvas can never be poisoned.
6. Add a test: an SVG with a `foreignObject` is refused.

### R6-2 BLOCKER: core treats a logo engraving as a square, so a wide logo sits on sockets and parts with no warning
`app/src/core/spots.ts:176-182` (`engravingBox`: an `art` engraving is `size x size`), `app/src/core/store.ts:1162`
(`clearSpotFor`), `app/src/core/store.ts:1090-1113` (top-panel search uses `engravingFootprint`, the box of the file
name as text), `app/src/core/rules/fit.ts:360, 385, 436, 460`. Compare `app/src/three/Surfaces.tsx:31-32`, where the
model draws the logo `size x aspect` wide.

What happens: the model draws a logo `size x (picture width / height)` wide. Core's rules, `clearSpotOn`,
`clearSpotFor` and the off-plate check all use a `size x size` square. A logo placed on the top panel uses the box of
its file name drawn as text. Most DJ logos are wide word marks, so the user-test complaint ("it lets text sit on top of
the sockets") comes back for logos. Verified in the browser (`/tmp/review6/sweep.cjs`): a 4:1 logo at 20 mm, moved to
the back wall with the store's own `moveEngravingToSurface`, landed at x = 243 mm. Its real box (203 to 283 mm)
covers **27 mm of the socket strip** (256 to 356 mm), and `fit.engraving-hidden` reports nothing. Another 4:1 logo at
12 mm next to the strip also drew no warning (`shots/logo-wall.png`). "Add your logo" on the top panel of the
Performer and the FLX4-style unit puts it under the crossfader, and under four parts on the FLX4 (it is flagged there
only because the square happens to touch them).

Fix:
1. Keep the picture's proportions in the build. Add an optional `Engraving.artAspect` (sanitize to 0.1 to 10 with one
   decimal; set it in `applyLogo` and `addLogo` from `art.w / art.h`).
2. Have `engravingBox` return `size*aspect x size`, rotated by `rot` the way `engravingRect` does.
3. Use `engravingBox` in `newEngraving`'s top-panel search and in `engravingFootprint` for `art` engravings.
4. Pass the logo's real width to `clearSpot` (already done in the UI).
5. Add a test: a 4:1 logo moved to the rear wall of the controller starter clears the socket strip, and one put over
   it is flagged.

---

## Should fix

### R6-3 SHOULD FIX: text on the Performer's front wall disappears under the new rib panels, with no warning
`app/src/three/Likeness.tsx:119-125` (backing 1.9 mm, ribs to z + 2.8 mm), `:128-135` (plates 12 mm wider than the
parts), `:97-98` (brackets 6.4 mm proud over the outer 20 mm of each end), `:172` (LED strip band);
`app/src/core/spots.ts:123-135` (wall obstacles = sockets and parts only); `app/src/core/BODY.md:522` ("None of them
affects rules").

What happens: wall decals sit on the wall plane. The round 11 rib backing stands 1.9 to 2.8 mm in front of it, so text
on a ribbed deck front is hidden completely. Verified (`/tmp/review6/ribs.cjs`, `shots/ribs-crop.png`): "KAI" added on
the Performer front wall at x = 214.75 mm (the middle of a rib panel) is invisible, and the build check lists no
engraving problem. The same goes for text within 12 mm of a front part on the Four or the Performer (under a framed
plate; `CLEAR_GAP` is only 3 mm), at either end of the front and back walls under `capFeet` brackets, and in the top
2.2 mm band under the LED strip.

Fix: one of the following.
- (a) Lift the wall decal onto the rib or plate face wherever a likeness panel covers its x range: add the panel
  depth to the decal's offset in `Surfaces.tsx`, from `likenessPlan`.
- (b) Add the plates, brackets and LED band to `surfaceObstacles` as `kind: 'part'` (label "the front plate", "the end
  cap"), and treat rib panels with (a).

Add a test that `engravingCovers` and the decal depth agree for the Performer's front wall.

### R6-4 SHOULD FIX: puck feet and end-cap feet double up with wedge or tall feet
`app/src/three/Likeness.tsx:95-105` (brackets and pucks drawn whatever the foot style), `app/src/three/tilt.ts:37-38`
(the stage's feet move inside them only when `feet === 'round'`).

What happens: Body > Feet still offers Wedge and Tall on the Four and the Performer. After that pick, `likenessPlan`
still draws four 70 mm pucks (or four brackets down to the desk), and `footSpots` puts wedge or tall feet at their
usual corners. Checked in the page (`/tmp/review6/sweep.cjs`):
- Four with wedge feet: 4 pucks at x = ±340 mm plus wedge feet at x = ±381 mm.
- Performer with tall feet: 4 brackets to the desk plus tall legs at x = ±362 mm.

The Feet tile also reads "Round" on the Four, which really stands on pucks.

Fix: either draw pucks and cap feet only when `bodyShape(ch).feet === 'round'` (as `footSpots` already assumes), or
clear `puckFeet` and `capFeet` in the Feet tile's `onPick` when another style is chosen (say so in BODY.md §18). Add a
three/round11 test for each foot style.

### R6-5 SHOULD FIX: the app says "stays on this device" even when the picture was not saved
`app/src/core/artwork.ts:176-207` (`putStored` returns `'device' | 'visit'`), `:319` (the result is ignored),
`app/src/ui/controls/ArtworkPicker.tsx:83`, `app/src/ui/buildCode.ts:54-63`.

What happens: when IndexedDB is missing or fails and the picture is over the localStorage cap (or localStorage is
blocked, as in some private windows), the picture is kept in memory only. The picker and the copy toast still say
"Your picture stays on this device". After a reload it reads "Picture not on this device". R6-1 is one way to reach
this (a record with no pixels is stored as `'device'`).

Fix:
1. Return the storage result in `PickResult` (`stored: 'device' | 'visit'`).
2. Treat a record without `blob` or `url` as `'visit'`.
3. When the result is `'visit'`, show "This picture is kept only until you close the page. Your browser did not let
   the builder save it."

### R6-6 SHOULD FIX: turning a text engraving into a logo pushes it away from where it was
`app/src/ui/guide/Engraving.tsx:76-85` (`clearSpot` passes no `except`), `:258`, `:36-38` (namespace imports of
`core/store`, `core/defaults` and `core/arrange`).

What happens: `applyLogo` calls `clearSpotOn(build, surface, w, h, near)` without `{ except: engraving.id }`. The
engraving's own text box is then an obstacle, so the logo lands next to where the text was instead of in its place.
The lookup "read defensively" through three whole-module namespace objects is no longer needed, because
`clearSpotOn` exists.

Fix: `import { clearSpotOn } from '../../core/spots'` and call it with `{ except: engraving.id }`. Drop the three
`import * as core...` lines.

### R6-7 SHOULD FIX (privacy): the picture's file name goes into the build code and is shown on other people's models
`app/src/ui/guide/Engraving.tsx:94` (`logoName`), `:259`, `:465`.

What happens: a logo engraving's `text` is set to the file name ("IMG 2041", "kai passport scan", and so on). The
build code carries that text, and the code is what people share. A device without the picture draws that name on the
model in place of the logo. That is the opposite of the "your pictures stay on this device" promise.

Fix: either default the stand-in text to "Logo" (or an empty name) and let the person type a name, or keep the file
name only in the IndexedDB record (it is already in `Stored.name`).

### R6-8 SHOULD FIX: decoding has no pixel limit: a 76 KB PNG of 20000 x 20000 px takes 7.5 s
`app/src/core/artwork.ts:275` (`createImageBitmap(file)` at full size), `:242-249`.

What happens: the 10 MB check is on bytes only. My 76 KB, 20000 x 20000 PNG was accepted after a 7.5 s decode in
desktop Chromium (`/tmp/review6/bomb.cjs`). A phone browser with a smaller canvas or memory budget can fail or reload
the tab on a file like this.

Fix: read the size from the PNG, JPEG or WebP header (or use `createImageBitmap(file, { resizeWidth, resizeHeight,
resizeQuality: 'high' })` after a header read). Refuse files above about 40 megapixels with plain words ("That picture
is 20000 x 20000 px. Pick one under 8000 px on its long side.").

### R6-9 SHOULD FIX (process): rerun the checks after LIKE11's outlier files land
`app/src/core/library/data.json` (changed at 03:41, after the 03:34 test run), the new untracked
`tools/library/flagships/controllers/{hercules-djcontrol-mix,hercules-djcontrol-starlight,monster-go-dj,numark-dj2go2-touch}.json`,
`tools/library/flagships/other/stokyo-record-mate.json`, `tools/library/topviews/*` and `session/LIBRARY-COVERAGE.md`.

What happens: the tsc and vitest results above predate these files. LIKE11 task 5 (size outliers) looked unfinished
while I reviewed.

Fix: rerun `npx tsc -p tsconfig.app.json --noEmit` and `npx vitest run` (library and round-trip tests) once LIKE11
hands back, before committing. The new topview PNGs and SVGs are our own layout diagrams, not photos (I looked at
`monster-go-dj.png`), so they may be committed.

---

## Nice

- **R6-10 NICE**: `app/src/core/artwork.ts:61-69`. An 11,000,000-byte file is refused with "That file is 10 MB. Pick
  one under 10 MB.", which contradicts itself because `mb()` rounds to whole MB at 10 and above. Use one decimal
  ("10.5 MB").
- **R6-11 NICE (privacy and storage)**: `app/src/core/artwork.ts:316-319`.
  - Every record stores the picture twice: a PNG blob (428 KB for my test photo) plus a JPEG or PNG data URL. Store
    the blob in IndexedDB and the data URL only on the localStorage path.
  - Nothing ever deletes a picture. "Remove" only clears the build, so an image the person removed stays in IndexedDB
    for good. Offer "Forget pictures no build uses", or delete on Remove when no saved build references the id.
  - The `loaded` map (`:314`) keeps a canvas of up to 4 MB for every picture picked in the visit.
- **R6-12 NICE (hardening)**: `app/src/core/artwork.ts:330`. `load()` passes `rec.url` from localStorage straight to
  `<img src>`. Check `rec.url.startsWith('data:image/')` so a stale or edited record can never make the page fetch
  from the network.
- **R6-13 NICE**: `app/src/ui/buildCode.ts:87-97`. `artPriceLine` finds the price line by regex on labels and ids.
  CORE11 gave stable ids (`finish:artwork-skin`, `finish:engraving-art`), so look those up.
- **R6-14 NICE**: `app/src/ui/guide/Finish.tsx:104-113`. If the person cancels the file chooser after tapping "Your
  own picture", `wantArt` stays true. The tile shows as chosen and the pattern colour controls stay hidden, but the
  skin has not changed. Reset `wantArt` when the picker closes without a file, or on the next tile tap.
- **R6-15 NICE**: `app/src/ui/controls/ArtworkPicker.tsx:63`. Headless Chromium logged "File chooser dialog can only
  be shown with a user activation" for the auto-open in one run. The visible "Choose a file" button covers it, but
  calling `input.click()` straight from the tile's click handler is more reliable than calling it from an effect.
- **R6-16 NICE**: `app/src/core/BODY.md:478` and `:512`. CORE11 and LIKE11 both added a "## 18" (CORE11 18 to 20,
  LIKE11 18). Renumber LIKE11's as 21 and update the `types.ts` and `defaults.ts` comments that say "section 18".
- **R6-17 NICE**: `app/src/core/artwork.ts:107` (`ArtSkin`) now repeats fields that `Chassis['skin']` has in
  `types.ts` (`fit`, `posX`, `posY`). Drop the intersection type and the casts in `Finish.tsx` and `textures.ts`.

---

## Verified fine

- **CORE11: choices that change a footprint.**
  - Every tile and switch tap goes through `applyChoice` → `setParamMakingRoom` (`ui/guide/Choices.tsx`, `sizing.ts`).
    Footprint changes are found by `choiceResizes` (resolved bounds before and after) and take the make-room path.
  - Tiles show the cost and "body grows" lines, "No room on this body" with `aria-disabled`, and "Adds a problem: ..."
    before the tap.
  - Engraving problems are named but never refuse a choice.
- **CORE11: the 633-option test is meaningful.** `core/round11.test.ts` taps through the real `applyChoice`, using the
  real store (only the toast is mocked). It compares against `previewChoice`, the same function the tiles use, and
  fails on any new error or warning the tile did not name, and on any refused tap that still changed the build.
  - Its limits: it re-derives the tiles instead of rendering `PartChoices`, and it taps one option at a time from each
    starting build.
  - I extended it in the browser with the app's own module graph: 31 more library units across every base (FLX10,
    DJM-A9, XDJ-RX3, Prime 4, NS7, RP-7, Xone:24, Midi Fighter Twister, and others). Result: 2034 taps that all changed
    the build, 0 silent breaks, 0 refused, 30 named before the tap (`/tmp/review6/sweep4.json`).
- **CORE11: engravings on walls, sides and part faces.**
  - `fit.engraving-hidden` covers walls, sides and part faces, with a fix to move the engraving (and shrink it if
    needed).
  - `addEngraving` and `moveEngravingToSurface` land on the nearest clear spot.
  - `clearSpotOn` is exported from `core/spots` and `core/store`.
  - The socket strip matches `three/textures` (tested).
  - These were all correct for text. Logos are the exception (R6-2).
- **CORE11: prices.** `artworkSkin` costs 7 + 0.006/cm². On the 592 x 396 mm starter that is $21.07, matching
  knowledge/07's worked example, and it adds about $40 to the estimate. The picture engraving costs 4 / 5.5 / 6 by
  style, with the set-up and per-surface rules tested. The knowledge/07 jog table now matches `COST.jog` and is held
  there by a test.
- **ART11: security and privacy.**
  - SVG is only an `<img>` source from a blob URL, never markup. There is no `innerHTML`,
    `dangerouslySetInnerHTML`, `DOMParser`, `fetch`, `XMLHttpRequest` or `sendBeacon` anywhere in `app/src`.
  - A hostile SVG ran no script or `onload` handler, and no request left localhost in any of my runs (art, taint,
    sweep, skin, dark).
  - Files over 10 MB and files that are not pictures are refused in plain words. Pictures are scaled to 1024 px or less.
  - The build code is 2.7 kB with no `data:` and no base64. It carries only `art-` ids.
  - Sanitize keeps only ids matching `ART_ID`, drops `javascript:` and `<svg>` ids, and turns an artwork skin without
    an id into a plain one (tested).
  - IndexedDB open, read and write failures resolve to null or false and fall back to localStorage, then memory (but
    see R6-5).
  - Object URLs are revoked in `finally`.
- **ART11: drawing.**
  - A JPEG skin shows on the model in the same visit and after a reload, from IndexedDB (`shots/skin-debug-same-visit.png`,
    `shots/art-after-reload.png`).
  - The frame loop settles after a picture loads (frame counter unchanged from 3 s to 6 s after the load).
  - Decal textures are evicted and released by `cachedIn`. Likeness geometry and the LED material are disposed.
  - Loading a code on a device without the picture shows the plain skin or the name, plus a "Pick the picture again"
    note.
- **UI11** (browser, `/tmp/review6/layout.cjs`):
  - The welcome card overlaps no header control or Design / Play at 720x600, 800x600, 880x600, 900x600, 1024x640,
    1440x900 or 800x500.
  - The split layout puts the model left and editing right at every width from 720 px (720x600, 720x900, 800x500 and
    up).
  - "Add a component" at 800x600 gives the search field its own full-width row under the title
    (`shots/add-sheet-800x600.png`).
  - On a phone, the Play note takes the title's place, has a working close button and does not cover the model
    (`shots/phone-play.png`).
  - The price sheet ends in an opaque, pinned "Estimate" row with no panel text showing through
    (`shots/phone-price.png`).
- **LIKE11.**
  - The five new optional `Chassis` fields have defaults in `bodyShape`, sanitize lines that keep good values and drop
    or clamp bad ones, and a BODY.md table. They round-trip through sanitize and `buildFromLibrary` (tested).
  - The Performer and Four library data carry them.
  - The lit jog screens read as detailed screens in dark mode, not blobs (`shots/performer-dark.png`).
  - The Four's pucks, plates and blue strip show (`session/ref-photos/rane-four/ours-angle.png`).
  - The maker badge is hidden on likeness bodies.
  - The jog screen art is abstract: "BPM" and "DECK n" only.
- **Repo hygiene.**
  - `session/ref-photos/**/{real,photo,compare}-*.png` and `grid/` are ignored (`git check-ignore` confirms each rule).
  - The tracked changed PNGs are our own renders (`ours-angle.png`, `ours-top.png`; I looked).
  - The new topview PNGs and SVGs are our own layout diagrams.
  - `tools/compare/rane-four.sh` only names the private photos and does not add them.
  - No maker logo, manual or third-party screenshot was added.
  - Brand names in the diff appear only in comments, design-reference notes and library records (the "in the style of"
    list). The model and UI strings I checked show none.
  - No email address or secret appears in the diff or the new files.
