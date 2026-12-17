# Round 6 shared brief: one-to-one real gear (read fully before you start)

Read session/ROUND5-BRIEF.md first for the app, the pipeline, the naming rule, the copy rules and the checks. This
round builds on it. What exists now: 369 real units from /mnt/project-files/gear-builder/controller-library/controllers.json
load as starting points (app/src/core/library, tools/library, session/LIBRARY-COVERAGE.md), with bases controller,
player, mixer, turntable, addon and part types listed in app/src/core/catalog/extra/READY.md.

## The owner's words (today, 3:56 PM ET)
"So the 3D models aren't for us to like import inside. The 3D models are for us to like be able to like have a basis
for like what these things should look like in our model. So like based off of them, and then based off like what the
specs we have for all the other controllers ... we should be able to make a controller like based off someone else's
controller that they already like. So if I want to use a basis for a controller, I should be able to like import Rane
Performer. So all of this like has to like be rebuilt. ... the one-to-one models should show you how like controllers
should look like as a model. Then the ones from Sketchfab, maybe if you like see techniques that are like really good
there, then we use them as well. But all of this needs to like fit within our engine really, really well."

So: NOTHING from the downloaded models is imported, copied, traced as geometry or shipped. They are pictures to look
at: proportions, where things sit, how real parts are shaped and lit. Everything is rebuilt from our own procedural
parts inside our engine (Build JSON -> modules -> primitives -> rules, pricing, 3D), so a loaded unit is fully editable
and checked like any other build.

## Where we fall short today (measured)
- Only 19 of 369 units keep the real body size. 264 bodies had to grow (median 11% wider, 19% deeper) because our part
  footprints and auto-arrange gaps are roomier than real gear. Many bodies are also too thick: the published height
  includes knobs and feet, but we use it as the body height.
- Layouts come from our generic auto-arrange, so a loaded unit has the right parts but not the real unit's
  arrangement (screen position, pad position, mixer section shape, where the pitch fader sits).
- The look is generic: body colour and finish, jog style, cap styles, accent colours, screens and sockets do not
  follow the real unit, and the 3D still reads as a clean toy next to a product photo.

## Targets for this round
1. Real size: at least 85% of units that have a published or third-party body size build at that size (within 3%),
   with real body thickness.
2. Real arrangement: flagship units are hand-laid from references so a person who owns the unit recognises it at a
   glance; every other unit follows its `position_norm` hints and layout summary rather than a generic arrangement.
3. Real look: per-unit colours, finishes and part styles from the research data; 3D parts modelled with the
   techniques seen in the reference models.
4. Still our engine: every unit passes `validate` with zero errors, stays inside SIZE_LIMITS, has no overlaps, is
   editable, priced, and survives save and reload.

## Reference pictures
The REFSHEETS engineer renders the downloaded reference models to PNG (top view, three-quarter view, close-ups) in
session/refs3d/ and writes session/refs3d/INDEX.md (which file is which product, real size in mm, what to learn from
it) and session/refs3d/TECHNIQUES.md. First top views are due about 12 minutes after the start; poll for INDEX.md.
Products covered: DDJ-400, DDJ-SB3, DDJ-SZ, XDJ-RX3, CDJ-3000, DJM-A9 (in a set), PLX-1000, RP-8000 MK2, SL-1210MK2,
Launchpad Mini and S, MPC One+, TR-808, TR-909, EP-133, a few mixers, plus loose knobs, connectors and a VU meter.
There is no reference model for the Rane units, DDJ-REV7, OPUS-QUAD, XDJ-AZ or Denon players: use the library data
(layout_summary, position_norm, component rows, signature_features) and what you know of the unit.
Outbound web access is limited to package hosts, so product photos cannot be downloaded; do not try.

## Who owns which files (edit ONLY yours; eight engineers share this tree)
- REFSHEETS: session/refs3d/**, tools/refs3d/** (extraction scratch outside the repo in /home/user/refs3d-work/)
- FIT: app/src/core/types.ts, defaults.ts, primitives.ts, resolve.ts, describe.ts, system.ts, arrange.ts (+test),
  templates.ts (+test), catalog/**, rules/**, pricing/**, app/src/play/**
- LIBRARY2: app/src/core/library/**, tools/library/** except tools/library/flagships/controllers/** and
  tools/library/flagships/other/**, session/LIBRARY-COVERAGE.md
- FLAGSHIP-A: tools/library/flagships/controllers/** (controllers and all-in-ones)
- FLAGSHIP-B: tools/library/flagships/other/** (mixers, players, turntables, pad and add-on units)
- THREE2: app/src/three/** except drop.ts
- LOOSE-ENDS: app/src/ui/** and tools/verify.cjs
- REVIEWER: session/REVIEW-4.md only (reads everything, edits nothing else)
PLACE's files from last round (store.ts, place.ts, sanitize.ts, dragPart.tsx, drop.ts) have no owner this round:
do not edit them; report what you need.
Nobody runs git commands that change anything. No new dependencies. No subagents.

## Contracts (fixed; do not rename)
- Flagship override file, one per unit: tools/library/flagships/{controllers|other}/{library id}.json. LIBRARY2 writes
  tools/library/flagships/FORMAT.md in its first 8 minutes (the schema, units, an example) and a checker
  `node tools/library/check-flagship.mjs <id>` that validates the file, builds it, prints overlaps, parts outside the
  body, engine issues and price, and writes a flat top-view picture (SVG and PNG if it can) to
  tools/library/flagships/out/<id>.svg so layouts can be compared with reference top views without a browser.
  The file holds: body (width, depth, height, corner, colours, materials, finishes), system patch, and a list of
  parts `{ type, deck?, channel?, params, x, y, rot? }` with x, y in mm from the top-left of the faceplate to the
  part's top-left corner, hand-placed. A flagship file REPLACES the converter's output for that unit.
- Spacing (FIT, first 15 minutes, then writes app/src/core/catalog/SPACING.md): every catalog part accepts
  `spacing: 'roomy' | 'standard' | 'compact' | 'tight'` (default 'standard' = today's footprint, so nothing existing
  changes); compact and tight shrink only padding, gaps and label room to real-world control pitch; control sizes
  stay real. FIT also exports `layoutFromHints(build, hints, opts)` from arrange.ts: places parts at normalised
  centre positions inside a fixed body and resolves overlaps with the smallest moves; returns a report.
- Body thickness: `chassis.height` is the body shell only. Converters subtract control and feet height from a
  published overall height.

## Checks and deadline
As in ROUND5-BRIEF.md (tsc, vitest for your files, whole suite before your report, dev server on :5190, short browser
sessions, 4 shared cores). Final report by 22:25 UTC; at 22:15 stop starting new things and make everything pass.
Report: at most 220 words, per task DONE (how verified) / PARTLY / NOT DONE, exports others must use, changes needed
in files you do not own, where your pictures are.
