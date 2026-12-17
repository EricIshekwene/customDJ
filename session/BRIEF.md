# Custom DJ Gear Builder — shared brief for every task

## What we are building (Eric's words, condensed)
"Nike By You for DJ gear." A one-screen web app where a DJ builds their own **controller, CDJ-style player
or mixer**. They can take any single component from one kind of device and put it on another. A live,
draggable **3D model** fills the left half of the screen; the right half holds the options. A **price
ticker** sits top-right and updates live. An **intelligence layer (rules engine)** makes sure the build
makes sense (a controller with no play button is an error; a play button top-left is the DJ's choice) and
shows clear warnings with one-click fixes. Users can stay simple (pick presets) or go as deep as they want
(materials, jog wheel side texture, fader length, engravings, skins, exact placement).
Apple-clean look, smooth animation everywhere. This session builds the **strong foundation**: data model,
knowledge base, catalog, rules, pricing, 3D, UI. Forms, email capture, the AI assistant and playable audio
are **deferred** — do not build them.

## Guardrails (from Eric's demo brief)
- No brand names or trademarks in ANY user-facing string or in `src/` (no Pioneer, AlphaTheta, CDJ, Rane,
  Serato, rekordbox, Denon, Technics, Traktor, Numark, Allen & Heath ...). Use generic wording:
  "club media player", "battle mixer", "motorized platter". Brand/product names ARE allowed in
  `knowledge/*.md` (internal research) and in `ref`/`source` fields of pricing data.
- Prices are **estimates** and must be labelled as estimates. No orders, no ship dates.
- The app must run with **no network at runtime**: no CDN fonts, no remote HDRs, no remote images, no
  fetch. (It is published under a strict CSP.) System font stack only. All textures procedural / canvas.

## Repo
- Root: `/home/user/gear-builder` (git, session parent owns ALL git operations — you never stage, commit,
  branch or stash).
- App: `/home/user/gear-builder/app` — Vite 8 + React 19 + TypeScript 7 + three r187 +
  @react-three/fiber 9 + @react-three/drei 10 + zustand 5 + framer-motion + maath. Vitest for tests.
- Knowledge base: `/home/user/gear-builder/knowledge/*.md`.
- **Read first:** `app/src/core/types.ts` (THE contract — do not edit it; if you believe it needs a
  change, say so in your final report and work around it), then `app/src/core/store.ts`,
  `resolve.ts`, `primitives.ts`, `system.ts`, `arrange.ts`, `registry.ts`, `dev/fixture.ts`.
- Units are millimetres. Faceplate origin top-left, +x right, +y toward the DJ.
- TS config: `verbatimModuleSyntax` (use `import type` for types), `erasableSyntaxOnly` (no enums, no
  constructor parameter properties). Type-check with `npx tsc -p tsconfig.app.json --noEmit`.

## Working rules
- **Several tasks run at the same time in this same folder with disjoint file ownership.** Only create or
  edit files you own (listed in your assignment). Other tasks' files may be half-written at any moment:
  ignore type errors that are not in your files (filter tsc output by your paths), and never "fix" files
  you do not own — report it instead.
- Do not install or remove npm packages without it being listed in your assignment; do not edit
  `package.json`, tsconfig or vite config (report if needed).
- No placeholders, no TODO stubs in what you deliver: finished, working code. Prefer fewer things done
  completely over many half done.
- Verify your own work with the exact checks in your assignment before you return.
- Return **at most 200 words**: outcome (DONE / INCOMPLETE), files changed, checks you ran and their
  result, anything the session parent must know (contract gaps, cross-file needs). Details go in files.
