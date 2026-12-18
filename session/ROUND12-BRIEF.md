# Round 12 brief: dark mode is a theme, review 6, the round 10 user test

Read first: `session/ROUND8-BRIEF.md` (top part: standing rules, Mobbin rule, browser-check recipe; skip its RESUME),
`session/ROUND11-BRIEF.md`, `session/REVIEW-6.md`, `app/src/core/BODY.md`, and the round 10 user test at the end of
`/mnt/project-files/gear-builder/user-testing/FINDINGS.md` ("Rounds 9 and 10"; pictures in `user-testing/round10/`;
read only, never write there). Repo `/home/user/gear-builder`, app in `app/`. Round 11 is committed locally (not yet
pushed); main's history was rewritten today, nothing for you to do about it. Dev server at http://localhost:5190 (do
not start or stop it; never kill a process you did not start). The parent owns git: do not stage, commit, branch or
push. The repo is PUBLIC: never put photos of real products, maker logos, manuals or third-party app screenshots in
tracked files.

Be economical: your own focused tests while you work, then `npx tsc -p tsconfig.app.json --noEmit` and `npx vitest run`
(from `app/`) ONCE at the end. Others work in parallel; a failure in a file you do not own is theirs, say so. Every fix
gets a test or a picture you LOOKED at. Deadline 60 minutes. Final report at most 200 words: per task DONE (how
verified) / PARTLY / NOT DONE, exports others need, changes needed in files you do not own, picture paths, and any
Mobbin `ai_usage_notice` text copied word for word.

The parent already added `Engraving.artAspect?: number` (0.1..10, kept by sanitize only next to a valid `art`).

## The owner's words (Eric, 17 Dec, 10:41 PM ET)

"the glow is too much i said i wanted dark mode jsut see how the app would look in dark mode but now it has an led glow
for somethings that are too much also ii beleive the onyl thing really meant to gflow was that glow in the dark piece
but i forgot its name". Decision (parent): dark mode is the app's theme only. The device is drawn and lit the same way
in light and dark (a darker backdrop is fine); no bloom, no extra emissive boost, no halo on keys, pads, rings, meters,
screens or strips. Lit parts show their colour as they do in light mode. The one exception is the jog's "Glow under the
wheel" (`underglow`), which is the glow-in-the-dark piece: it shows a soft pool of light, stronger in dark mode, with
no bloom pass. Help texts that promise a glow in dark mode are rewritten.

## THREE12 (dark mode, feet, likeness check): `app/src/three/**` except `textures.ts` and `Surfaces.tsx`; `ui/theme/**`; `tools/compare/**`, `session/ref-photos/**`; in `core/catalog/**` only `help:` and label strings that mention dark mode or glow.

1. Dark mode as above, everywhere it is wired (Stage post-processing, `shared.ts` leds, Prims emissives, `jogScreen.ts`,
   `Likeness.tsx` LED strip, meters, play mode). The frame loop must still settle. Pictures of the Performer, the
   Two-deck essentials starter and a mixer in light and dark, LOOKED at side by side: same device, darker page.
2. R6-4: puck feet and end-cap feet only when the foot style is round (`bodyShape(ch).feet === 'round'`); no doubled
   feet with wedge or tall. Test per foot style.
3. The parent mounted `<BodyLikeness r={r} />` in `Stage.tsx` ChassisBody and hides the front badge when a likeness
   field is set. Check it draws right on the Performer and the Rane Four, re-shoot both comparisons (top and angle) with
   `tools/compare/performer.sh` and `tools/compare/rane-four.sh`, LOOK, and score each region CLOSE / OFF.

## ART12 (pictures and engravings): `core/artwork.ts` (+ test), `core/spots.ts`, the engraving functions in `core/store.ts` (newEngraving, engravingFootprint, clearSpotFor, addEngraving, moveEngravingToSurface and their helpers only), the engraving section of `core/rules/fit.ts`, `ui/guide/Engraving.tsx`, `ui/guide/Finish.tsx`, `ui/controls/ArtworkPicker.tsx`, `ui/buildCode.ts`, `ui/css/35-artwork.css`, `three/textures.ts`, `three/Surfaces.tsx`.

1. REVIEW-6 R6-1 (tainted SVG) and R6-2 (logo footprint: use `artAspect` everywhere a logo's box is computed), with the
   tests the review asks for.
2. R6-3 (text hidden under ribs, plates, cap brackets and the LED band: lift decals onto those faces from
   `likenessPlan`, or treat them as obstacles), R6-5, R6-6, R6-7 (no file name in the build code), R6-8 (pixel limit),
   and the NICE items R6-10 to R6-15 and R6-17.
3. User test R10-4: an engraving on a jog top must not cover the centre display (part faces get their own obstacles:
   centre display, marker, buttons on the face).
4. User test: the engraving surface diagram's walls are 26 px tall on a phone; make every surface comfortably tappable
   (44 px) at 390 x 844.

## CORE12 (engine): `app/src/core/**` except `core/library/**`, `core/artwork.ts`, `core/spots.ts`, ART12's engraving functions in `store.ts` and the engraving section of `rules/fit.ts`; `app/src/play/**`; `ui/guide/flows.ts`, `Choices.tsx`, `sizing.ts`, `actions.ts`, `symmetry.ts`; `knowledge/**`.

From the round 10 user test (ids in FINDINGS.md):
1. R10-2: the Performer and Rane Four styles start at the 80-part cap, so nothing can be added. Raise `MAX_MODULES`
   (check the frame time and the rule time on the biggest unit stay reasonable) so every library unit has room for at
   least 40 more parts; the message at the cap stays.
2. R10-3: adding one small part to a real unit must not blow the body up (FLX4 style + hot cue buttons went from 482 to
   732 mm with the row in a blank 250 mm wing; Two-deck essentials + "Add a part here" hot cues grew 132 mm for a part
   9 mm too long for its gap). Place it in the best free spot near its deck or group; if it truly needs room, grow the
   least and keep it next to its group; offer the smaller version of the part when that fits. Test on FLX4, Performer,
   DDJ-1000, CDJ-3000 styles.
3. R10-5: "4 decks" must not make a 66 cm deep square board. The default four-deck choice is "4 channels, 2 jogs with a
   deck switch" (how real four-deck controllers work); four separate jogs stay available as a second choice and lay
   out side by side within the size limits or say they cannot.
4. R10-7 engine items: the headline says "with limits" while the list holds only suggestions (9 real units, e.g.
   Xone:96 "Channels 1 to 4 have no trim" with four full strips drawn: find whether the rule or the data is wrong);
   Duplicate on a jog quietly becomes deck 3 (say it, or duplicate into the same deck's spot); auto-arrange on a real
   unit does nothing and says nothing (say why); deck-change toasts quote $658 / −$973 while the header moves
   $660 / $970 (one rounding everywhere); body choices are nearly free (chunky body, rails, rear legs, panels, raised
   rear add about $12: price them from real parts in knowledge/07); turntable Connect offers "4-out" under USB out;
   Sync cannot pass the other deck's tempo range and gives no hint (play/**).
5. Small faders: add a mini fader (about 10 mm body, as pocket mixers use) so pocket units can be built at their real
   size; publish the param in BODY.md or READY.md in your first 20 minutes so LIB12 can use it for the TX-6.
6. REVIEW-6 R6-16: renumber BODY.md sections (CORE11 18 to 20, LIKE11's 18 becomes 21) and the comments that cite them.

## UI12 (screens): every other file under `app/src/ui/**` (not `guide/{Choices,sizing,flows,actions,symmetry,Engraving,Finish}`, `controls/ArtworkPicker.tsx`, `buildCode.ts`, `css/35-artwork.css`, `theme/**`); `tools/verify.cjs`.

From the round 10 user test: R10-6 the status pill is cut off at 1440 wide with two counts ("Playable, with lim... |
1 worth a look · ..."): it must always read in full (wrap, shorten the words, or move the counts) at every width; the
chapter rail scrolls away, so Body, Finish and Engraving are not one click from the bottom of a long chapter: keep it
in reach; Review does not list engravings or body choices: add them; a toast stays after its own Undo: close it; on a
phone the model is a third of the stage width in Body and Engraving, and guided choices do not move the camera: fix
both; the Feet tile reads "Round" on a unit that stands on pucks (name what is drawn); UI11's open item: the inspector's
group-tab row cuts its edge tab. Pictures before and after under `/tmp/ui12-agent/`. Changed components keep their
Mobbin slot; a new component gets Mobbin references first.

## LIB12 (real units): `app/src/core/library/**`, `tools/library/**`, `session/LIBRARY-COVERAGE.md`.

1. Kontrol S8 style is drawn light grey (it is black); check every unit's colours against its record.
2. NS7, Sixty-One and Kontrol Z2 styles are the right size but mostly empty: lay them out like the real units.
3. The 9 units that read "Playable, with limits · N suggestions" (Xone:96, Xone:92, Mixtour, Mixtour Pro, DDJ-XP2, P32 DJ,
   Kontrol S8, Twitch, DN-HC4500): fix what is data (missing trims and so on); report rule problems to the parent.
4. Price sanity: Performer style $3,260 vs Rane Four style $2,220 (the real ones are about $2,200 vs $1,800): find
   which parts drive the gap; report pricing changes for CORE12 rather than editing pricing.
5. TX-6 at its real size once CORE12 publishes the mini fader (read BODY.md / READY.md); otherwise leave its note.
Regenerate with `node tools/library/convert.mjs`, run the library, round-trip and outlier tests, render top views to
`/tmp/lib12-agent/` and LOOK.

## LINK12 (design only, no code edits): writes `session/LINKED-PARTS.md`.

The owner (17 Dec, 10:44 PM ET): "In the earlier building phase, before a user gets too advanced, if I'm editing one
component, I need to make sure that another component is also being edited so the controller continues to make sense.
We should always strive to keep the controller in a state that makes sense, but if the user does something really
unusual, then we show their unusual thing. Right now, I was playing in the app with the screen band and changing how
far it is, and at some point, it goes in between the middle of the screen that shows the waveforms, which shouldn't
happen. Across all components, for every single component, we have to understand and see if one part changes, then
another part has to change too. So whenever the user makes any changes, everything changes together for that current
selection. That current selection is the most important. We also have to guide the steps in the user flow because the
earlier decisions they make are more important. For example, if I select a body in the beginning and later do
something bigger than the body, then maybe that component is too large or should automatically change. ... we have to
go through it, understand it, and pick what's best, especially for what we're trying to build here."

1. Reproduce his example in the browser (find "screen band" and the setting that moves it; show where it cuts through
   the waveform screen) and explain the cause in the code.
2. Inventory every relationship between parts and body in this engine: what should move, resize, swap or refuse when
   each kind of part, body field or section changes (deck parts and their jog, channel strips and faders, screens and
   raised sections or bands, panels and sections, sockets and walls, engravings and surfaces, decks and the mixer,
   symmetry). Use the catalog (`core/catalog/**`), `core/room.ts`, `core/arrange.ts`, `core/place.ts`, body fields in
   `core/types.ts` / BODY.md.
3. Research how good configurators and parametric CAD keep a design coherent (constraint graphs, dependency
   propagation, pinned choices, priority by recency vs by flow order, "show the unusual thing"), briefly, with sources.
4. Propose the design: a relationship model, a solver pass that runs after every edit, the priority order (the current
   selection first, then earlier flow decisions such as the body, then defaults), what "really unusual" means in code
   and how it is shown, how the person is told what moved (one toast, one Undo), and how it replaces or absorbs today's
   make-room code. Include the file plan, the test plan (property tests: no edit leaves an incoherent build unless the
   person forced it) and a build order that two or three engineers can run in parallel. Recommend one option where
   there are choices. At most about 2,500 words.
Final report at most 150 words: the cause of his example, the recommended design in three lines, the build order.
