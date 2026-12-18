# Round 11 brief: choices that break the build, own artwork, narrow windows, likeness

Read first: `session/ROUND8-BRIEF.md` (top part: standing rules, Mobbin rule, browser-check recipe; skip its RESUME),
`session/ROUND10-BRIEF.md`, `app/src/core/BODY.md`, `session/DESIGN-REFS.md`. Repo `/home/user/gear-builder`, app in
`app/`, round 10 is live from main (commit 53bfcb4). Dev server at http://localhost:5190 (do not start or stop it; never
kill a process you did not start). The parent owns git: do not stage, commit, branch or push. The repo is PUBLIC: never
put photos of real products, maker logos, manuals or third-party app screenshots in tracked files (they are git-ignored
under `session/refs/`, `session/design-page/img/*.webp`, `session/ref-photos/**/{photo-*,real-*,compare-*}.png`).

Be economical: your own focused tests while you work, then `npx tsc -p tsconfig.app.json --noEmit` and `npx vitest run`
(from `app/`) ONCE at the end. Other engineers work in parallel; a failure in a file you do not own is theirs, say so.
Every fix gets a test or a picture you LOOKED at. Deadline 60 minutes. Final report at most 200 words: per task DONE (how
verified) / PARTLY / NOT DONE, exports others need, changes needed in files you do not own, picture paths, and any Mobbin
`ai_usage_notice` text copied word for word.

The parent already added (do not redo): `SkinPattern` 'artwork' with `chassis.skin.art?: string`, and
`Engraving.art?: string` in `core/types.ts`; `ART_ID` and keeping/dropping those fields in `core/sanitize.ts`.

## What the user test found on round 10 (tester, 18 Dec)

"Every choice clicked in every part chapter: seven choices still break the build with no warning (round play buttons,
cue and play side by side, tempo fader side to side, 8 pad modes, 4-band EQ, effects touch pad)". "Engraving on walls,
sides and jog tops works (it lets text sit on top of the sockets)". Close-ups, size prices and "Add a part here" are now
fine. Phone, narrow windows, other bases and "add a part to a real unit" are still being tested; the parent forwards
those results when they land.

From the design-page pass (pictures in `session/design-page/img/s-n-*.jpg` = 800 x 600, `s-p-*.jpg` = phone): the welcome
card at 800 x 600 covers the Design / Play switch until closed (`s-n-welcome.jpg`); "Add a component" at 800 wide squeezes
the search field to a sliver beside the sheet title (`s-n-add.jpg`); on a phone the Play hint covers the top of the model
(`s-p-play.jpg`) and the last row of the price breakdown shows the panel text through its fade (`s-p-price.jpg`).

Likeness (the parent looked at `session/ref-photos/rane-performer/compare-angle.png` and `compare-top.png`): the real
Performer's jog centres are LIT colour screens (BPM, a coloured gauge, artwork); ours are flat grey discs. The real front
wall is dark anthracite with horizontal ribs on the deck sections; ours is near-black and plain, with a dotted mesh look on
part of it. The real unit stands on end-cap brackets at the corners that step below the body; ours does not read that
way. Rane Four: `session/ref-photos/rane-four/compare-angle.png` is broken (15368 px wide; real front-on vs ours at an
angle, not the same camera). The real Four has big round puck feet under the decks, framed control plates on the front
(mic, headphones) and a coloured LED strip along the front edge of the top; ours has none of these.

## CORE11 (engine): `app/src/core/**` except `core/library/**` and `core/artwork.ts`; `app/src/ui/guide/Choices.tsx`, `ui/guide/sizing.ts`; `knowledge/**`. In `core/types.ts` do not edit the `Chassis` interface (LIKE11 may add optional body fields there).

1. Choices that break the build. Reproduce the tester's seven first (write a test that applies every option of every
   choice in every chapter of every base's flow, `ui/guide/flows.ts`, through the same path a tile tap uses, on each
   base's starter build and on the Performer, FLX4-style and CDJ-3000-style library units, and lists the ones that add a
   new error or warning). Then fix the cause: today only `SIZE_KEYS` go through `setParamMakingRoom`; any option that
   changes a part's footprint (resolved bounds before vs after) must make room the same way, and the tile must show the
   same preview (cost, "body grows", "No room" and disabled when refused). A choice that adds a non-layout problem must
   say so on the tile before the tap (`newIssues`), or better not add it. The test must end with zero silent breaks.
2. Engravings on walls must not sit on sockets or front controls (rear sockets from `core/system`, front sockets and
   knobs on the front wall, part faces): extend `fit.engraving-hidden` (or a sibling rule) to every surface with a "Move
   it to a clear spot" fix, and make the store's add/move engraving actions land on the nearest clear spot of the chosen
   surface. Export `clearSpotOn(build, surface, w, h, near?)` for the UI.
3. Prices: an artwork skin is a full-colour UV print on the top panel; a picture engraving is laser-cut or UV printed by
   style. Add both to the cost table with a source line in `knowledge/07-pricing-and-costs.md`. Also fix the jog price
   table in knowledge/07 (around line 203) to match the cost table.

## ART11 (your own artwork, user test D9): new `app/src/core/artwork.ts` (+ test), `ui/guide/Engraving.tsx`, `ui/guide/Finish.tsx`, `ui/buildCode.ts`, new `ui/controls/ArtworkPicker.tsx`, new `ui/css/35-artwork.css` (add one @import line at the end of `ui/ui.css`), `three/textures.ts`, `three/Surfaces.tsx`, `three/Stage.tsx`; the end of `session/DESIGN-REFS.md`.

Open since round 1: to a DJ, a custom skin means their own logo. Mobbin references FIRST (upload or pick an image, crop or
place it, an image on a product; Apple first, then Nike, Resend), one locked and two considered per slot, appended to
DESIGN-REFS.md. Then:
1. `core/artwork.ts`: pick a PNG, JPEG, WebP or SVG (SVG rasterised, never inserted as markup), decode locally, downscale
   to at most 1024 px, store on this device (IndexedDB, or localStorage under a size cap) as `art-<hash>`; `useArtwork(id)`
   returns a loaded image or null; nothing goes over the network. Refuse files over 10 MB with plain words.
2. Finish chapter: "Your own picture" as a skin tile: covers the top panel (fit: cover / contain, position, scale), the
   colour tiles stay. Engraving chapter: "Your logo" next to text: the picture becomes a one-colour mark for engraved and
   inlay styles (alpha or luminance mask in the engraving colour), full colour for printed. It sits on any surface the
   text can, moves and sizes the same way, and avoids sockets via CORE11's `clearSpotOn` when it exists (read it
   defensively).
3. 3D: draw the picture on the top-panel canvas (skin and engravings) and as wall / part decals; redraw once the image
   has loaded (no frame loop left running).
4. Build code: the code stays small; artwork is not inside it. Copying a code with artwork says "Your pictures stay on
   this device", and loading a code whose picture is missing shows the plain skin or the text and a "Pick the picture
   again" note.
5. Price reads from CORE11's new cost lines (read defensively); the price sheet line names it.
Check it in the browser with a real file chooser (Playwright `setInputFiles`) and LOOK at the model with a logo on the
front wall and a picture skin, light and dark.

## UI11 (narrow windows and phone): every other file under `app/src/ui/**` (Welcome, CatalogSheet, PriceTicker, Panel, StageArea, steps/, library/, command/, menu/, theme/, controls/ except ArtworkPicker, css/ except 35-artwork.css), `tools/verify.cjs`.

1. Welcome card at 800 x 600 must not cover the Design / Play switch (or any header control) at any width from 720 up.
2. "Add a component" at 800 wide: the search field gets its own full-width row under the title when space is short.
3. Phone: the Play hint must not cover the top of the model (move it into the bottom bar or make it a dismissable chip);
   the price breakdown's last row must be fully opaque and readable (no panel text through the fade).
4. The empty states of the gear search ("Start from gear you know" with no match) and the tilt group lower in Body were
   never shot: shoot them at 1440, 800 and phone, LOOK, fix what is wrong.
5. Then sweep every chapter at 800 x 600 and on a phone (390 x 844) for anything cut off, overlapping or unreadable, and
   fix it. Each changed component keeps its locked Mobbin slot (DESIGN-REFS.md); a new component needs Mobbin first.
Pictures before and after under `/tmp/ui11-agent/`.

## LIKE11 (likeness and unit sizes): `app/src/three/**` except textures.ts, Surfaces.tsx, Stage.tsx; `app/src/core/library/**`, `tools/library/**`, `tools/compare/**`, `session/ref-photos/**`, `session/LIBRARY-COVERAGE.md`. You may add OPTIONAL body fields to the `Chassis` interface in `core/types.ts`, with their defaults in `core/defaults.ts` `bodyShape()`, sanitize lines in `core/sanitize.ts` and a line in `core/BODY.md` (small exact edits, marked "round 11 likeness").

1. Jog centre screens: when a jog's centre display is a screen, draw it as a lit colour display (dark glass, artwork
   tile, a coloured gauge or ring arc, BPM in large figures from `deckBpm`), in the jog's display colour; it glows in
   dark mode without blooming into a blob. The Performer, Rane Four (if it has one) and every library unit with a screen
   centre show it.
2. Performer body: dark anthracite front wall with horizontal ribs on the deck sections (no dotted mesh), end-cap
   brackets at the corners that step below the body as feet.
3. Rane Four: round puck feet under the decks, framed control plates on the front wall where the real unit has them,
   a coloured LED strip along the front edge of the top (lit in dark mode).
4. Fix the Rane Four comparison so it is the same camera and size as the photo (as `tools/compare/performer.sh` does
   for the Performer), re-shoot both units top and angle, LOOK, and score each region CLOSE / OFF.
5. Size outliers still open (TX-6, GO-DJ, DJControl Mix, DJControl Starlight, DJ2GO2 Touch, Record Mate, any unit over
   1.3x its carried size): pocket spacing or smaller parts for pocket units, or an honest corrected size. Regenerate with
   `node tools/library/convert.mjs`, run the library and round-trip tests.

## REVIEWER (after the four hand back): read only, writes `session/REVIEW-6.md`.
