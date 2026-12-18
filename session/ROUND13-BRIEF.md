# Round 13 brief: linked parts (first half) and round 12 loose ends

Read first: `session/ROUND8-BRIEF.md` (top part: standing rules, Mobbin rule, browser-check recipe; skip its RESUME),
`session/ROUND12-BRIEF.md`, `session/LINKED-PARTS.md` (the design the owner asked for; LINK13 builds its first two
steps), `app/src/core/BODY.md`. Repo `/home/user/gear-builder`, app in `app/`. Rounds 11 and 12 are committed locally.
Dev server at http://localhost:5190 (do not start or stop it; never kill a process you did not start). The parent owns
git: do not stage, commit, branch or push. The repo is PUBLIC: never put photos of real products, maker logos, manuals
or third-party app screenshots in tracked files.

Be economical: focused tests while you work, then `npx tsc -p tsconfig.app.json --noEmit` and `npx vitest run` (from
`app/`) ONCE at the end. Others work in parallel; a failure in a file you do not own is theirs, say so. Every fix gets a
test or a picture you LOOKED at. Deadline 60 minutes. Final report at most 200 words: per task DONE (how verified) /
PARTLY / NOT DONE, exports others need, changes needed in files you do not own, picture paths, and any Mobbin
`ai_usage_notice` text copied word for word.

## The owner's words (17 Dec, 10:44 PM ET), short

"if I'm editing one component, I need to make sure that another component is also being edited so the controller
continues to make sense ... if the user does something really unusual, then we show their unusual thing ... I was
playing in the app with the screen band and changing how far it is, and at some point, it goes in between the middle
of the screen that shows the waveforms, which shouldn't happen ... the earlier decisions they make are more important."
Full quote in ROUND12-BRIEF.md (LINK12).

## LINK13 (linked parts, steps 1 and 2 of LINKED-PARTS.md section 7): new `app/src/core/links/**`; in `core/store.ts` only `commit` and `setRaisedRear` (and the `Edit` argument threaded into `commit`); `core/resolve.ts`; `core/types.ts` additions for `ResolvedModule.onBand` / `.lift` and `Edit` / `SettleReport` types; `core/rules/fit.ts` new rule `fit.band-cuts` only; `ui/guide/Body.tsx` band controls only; in `three/Stage.tsx` only the block that lifts parts onto the band and the panel drop (FIX13-THREE owns the rest of Stage.tsx: re-read before each edit).

1. Step 1, the band fix (his example): `bandStops(build)`, snapping in `setRaisedRear`, Ramp and Step start at the first
   stop, Simple mode tiles "What sits on the band" (Advanced keeps the slider with stops as ticks and snapping), resolve's
   `onBand` and `lift` read by Stage (no centre test), the panel drop kept under a band, `fit.band-cuts` as "worth a
   look" for loaded builds. Re-run the sweep from `/tmp/link12-agent/` (no cut at any value) and LOOK at the side and
   top views of the Club-style player at several stops.
2. Step 2, the settle pass as a refactor that changes no behaviour: `core/links/` with `settle(before, made, edit)`
   calling today's functions in today's order inside `commit`; every test stays green. Publish `Edit`, `SettleReport`,
   `Link`, `bandStops` and their file paths at the top of `core/links/index.ts` and in BODY.md ("Linked parts") so the
   round 14 engineers (links, pins and priority, UI and 3D) can start from them.
3. Name the three library units whose band cuts a part (CDJ-3000, CDJ-2000NXS2, SC6000 styles) in your report.

## FIX13-UI (round 12 loose ends in screens): `app/src/ui/**` except `ui/guide/Body.tsx` band controls (LINK13), `ui/guide/{Engraving,Finish}.tsx`, `ui/controls/ArtworkPicker.tsx`, `ui/buildCode.ts`; `tools/verify.cjs`.

1. ART12 found a loop: with Engraving open, loading a real unit from the gear list makes `ui/Panel.tsx` (the two
   chapter/step effects around lines 86 to 103) flip between chapters. Reproduce in the browser, fix it, test it.
2. CORE12 added `Issue.limit`: list those items under a "Limits" heading in the build check and the sheet (they are
   not "suggestions"); show `usePlay.note` (Sync widening the tempo range) in Play; the Duplicate toast uses
   `lastLayout.message` (it says when a copy became a new deck); the turntable Connect step offers only what
   `connectPlan` allows (none or 2-out under USB out).
3. The parent changed the deck tiles in `ui/guide/Chapters.tsx` to read `deckSetupOf` (4 decks = two jogs with a deck
   switch; a fifth tile "4 separate jogs"): check it in the browser on the Two-deck essentials starter (2 -> 4 -> 4
   separate -> 2 comes back to the same board and price; the tick follows), LOOK, and fix what is wrong.
4. `STYLE_NAMES`: import it from where ART12 exports it instead of the copy.

## FIX13-THREE (3D loose ends): `app/src/three/**` except the band block in `Stage.tsx` (LINK13), `three/textures.ts` and `three/Surfaces.tsx`; `tools/compare/**`, `session/ref-photos/**`.

1. Draw mini faders (`p.mini`, CORE12's `faderSize: 'mini'`, BODY.md) with small caps and slots; LOOK at the TX-6
   style from above.
2. A body resize re-frames the whole unit and drops an active guided focus (UI12 works around it with a 420 ms
   re-focus): keep the focus through a body change, then remove the need for the workaround (tell FIX13-UI where).
3. Gloss tops wash out from above (LIB12, `/tmp/lib12-agent/gloss-variants.png`): keep a gloss top readable from Top.
4. Likeness OFF items from THREE12: the Performer's START/STOP key has a lit green frame on the real unit (ours is
   grey); the Rane Four top plate reads blue-grey (real is black); grey shards on the deck 2 platter in the 3000 px
   comparison render. Re-shoot both comparisons, LOOK, score.

## FIX13-RULES (rules, prices, catalog): `app/src/core/rules/**` except LINK13's `fit.band-cuts`, `core/pricing/**`, `core/catalog/**`, `core/defaults.ts`, `knowledge/**`.

From LIB12 and ART12: limit items are counted as "suggestions" somewhere (headline and counts must agree with
`Issue.limit`); `deck.play` fires on an add-on (DDJ-XP2 style); `fit.sockets` assumes one row of rear sockets (Xone:92
style has two); `surfaceInfo` lift misses the jog wheel's 1.2 mm base (ART12); prices: a motorised platter about +$80 a
deck, a magnetic line fader $15 to $20 in parts (LIB12's Performer vs Rane Four gap: $3,430 vs $2,610 against real
$2,200 vs $1,800); catalog gaps: a channel strip that nudges (Kontrol S8, Twitch) and a tempo encoder. Each with a
test; prices with a source line in knowledge/07.
