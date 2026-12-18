# Round 15 handoff (stopped at the owner's 80% weekly usage mark, 2026-12-18 ~07:45 UTC)

State: `main` = `f1651e3` (round 14 linked parts + fix 16), live on https://customdj.vercel.app, verify.cjs PASS.
Round 15 (this branch, `round-15-wip`) is built by six agents from `session/ROUND15-BRIEF.md`: tsc clean, vitest
1,083/1,083. NOT reviewed, NOT browser-verified as a whole, NOT on main.

To resume: check out `round-15-wip`, do the wiring below, run a fresh independent review (REVIEW-8), fix, run
tsc + vitest + `node tools/verify.cjs <out>` (10-12 min), fast-forward main, check the Vercel deploy, message the
user-testing thread (cmsg_01T1tDxoLe3xNeDSVApPmq9hUAE2wQGw2cg325oKxaByzZ).

## Wiring left between the agents (from their reports)

Must do before shipping (otherwise a regression):
- ui/Toast.tsx `growOfferOf` must accept `OfferGrow.again`, and the button calls `growAsOffered()`. Without it the
  "Body grows" button never shows now that commit refuses growth of a set or real body (CORE16-A).
- Deck and channel count tiles: use `previewTap(() => ...)` and show "Body grows {grows}" when `asks` (CORE16-A).
- ui Inputs: call `endGesture` on blur and Enter (C1-2 UI half).
- Show `saveFailed` (`SAVE_FAILED_MESSAGE`) as a toast; cap the size in `parseBuildCode` (C1-5 UI half).
- Pad tiles: name `ParamPreview.smaller.label` (S3).

Should do:
- PriceTicker CompareList: show `compareWords(price)?.text` instead of the fixed "costs more" line (UC6).
- dragPart: the card's default deck chip must not count as `picked` (SF-1 UI half).
- Placement.tsx: call `engravingQuickSpots()` (SF-4 UI half).
- ui/links.ts `controls-clear`: use `spacingWords()` (S5 UI half).
- store.ts:2110 and links/edge.ts:19 read `BODY_LIMITS` (CORE16-B).
- core/system.ts: no front sockets for media slots placed on top; rules/system.ts counts them as media; then LIKE16 sets
  the CDJ-3000 style `mediaSlots` to 0. CDJ estimate 6.95 kg / 13.8 W vs real ~5.5 kg / 40 W; Xone:92 2.5 W.
- three: metal feet, wide polished jog rim, dark touch-metal jog top that stays dark from above (LIKE16 gaps).
- ui/steps/Build.tsx: `partners: false` on single-part hover and pick targets (THREE16, optional).
- UC2: a smaller jog from another unit still makes the PERFORMER body need to grow (PARTS16).
- UC8 search scroll not re-checked in the browser; D-7 12-inch scale outline not done; C1-10 height clamp 34-42 ms.
- BODY.md not updated for round 15 exports (CORE16-A: `previewTap`, `growAsOffered`, `OfferGrow.again`, `dryRun`,
  `saveFailed`, `BUILD_TOO_BIG_MESSAGE`, `UI_PREFS_KEY`/`readUiPrefs`/`writeUiPrefs`, `ParamPreview.smaller`;
  CORE16-B: `BODY_LIMITS`, `bodyLimit`, `bodyFeatures`, `priceTotalsRows`, `compareWords`, `engravingQuickSpots`,
  `spacingWords`; THREE16: `FocusTarget.partners`, `focusParts`, `grewBody`, `GROWN_HOLD_MS`, `printKey`,
  `printStats`, `partsLookKey`; PARTS16: `core/library/parts.ts`, `ui/PartPicker.tsx`, search id `ui:use-part`).
- pins.test.ts P3 takes 3.3 s alone, close to its 5 s limit under load.

Agent pictures (container only, lost when it ends): /tmp/ui16/, /tmp/three16/, /tmp/like16/, /tmp/core16a/,
/tmp/core16b/.
