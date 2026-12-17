# SESSION — Custom DJ Gear Builder foundation

- Session: gear-builder-2026-12-17 · profile daddy-v1 · started 2026-12-17 15:56 UTC
- State: ACTIVE
- Controller: cloud thread "Build custom DJ hardware configurator" (session parent)
- Hard stop: 2026-12-17 19:00 UTC (2 PM ET, Eric's usage reset)
- Goal: strongest complete foundation for a one-screen "build your own controller / player / mixer"
  configurator with live 3D, rules engine, live price estimate.
- Sources: Eric's voice brief (thread root), Notion "Custom DJ Gear Builder — Demo Brief (for Claude)".
- Exclusions (deferred by Eric): forms, email capture, AI assistant. Playable audio also deferred.
- Repo: local git at /home/user/gear-builder (no remote yet — dj-queue is public and unrelated, so not pushed there).

## Requirements
- R1 Component model: any component from any device type usable on any base.
- R2 Knowledge base: controllers, players, mixers, every user-facing component type, 3D/material notes.
- R3 Rules engine: completeness + fit + system checks, errors/warnings with fixes.
- R4 Live price estimate grounded in real costs and market anchors.
- R5 3D model: draggable/zoomable, smooth animation, drag modules on the faceplate.
- R6 UI: model left, options right, guided steps, simple and advanced depth, Apple-clean.
- R7 Deep customisation: materials, jog side texture, fader length, engravings, skins.
- R8 Verified in a real browser with screenshots.

## Task tree (single working branch `main`, leaves with disjoint file ownership)
| ID | Task | Owns | State |
|----|------|------|-------|
| P0 | Contract: types, store, resolve, arrange, fixture | app/src/core/*.ts (top level) | DONE |
| L1 | Research: gear knowledge base | knowledge/01–04, 06 | ACTIVE |
| L2 | Research: pricing + cost table | knowledge/07, core/pricing/costTable.ts, anchors.ts | ACTIVE |
| L3 | Catalog: deck modules | core/catalog/deck/** | ACTIVE |
| L4 | Catalog: mixer/global/single modules | core/catalog/mixer/** | ACTIVE |
| L5 | Rules + pricing engines + tests | core/rules/**, core/pricing/engine.ts, knowledge/05 | ACTIVE |
| L6 | 3D stage | src/three/** , three-dev.html | ACTIVE |
| L7 | UI panel + app shell | src/ui/**, App.tsx, main.tsx, index.css, index.html | ACTIVE |
| P1 | Integration: templates, wiring, live verification | session parent | PLANNED |
| P2 | Independent milestone review | fresh reviewer | PLANNED |
| P3 | Publish preview + hand-off | session parent | PLANNED |

## Decisions
- D1 Stack: Vite + React + TS + three.js via react-three-fiber. Procedural geometry only (no downloaded models): a configurator needs parametric parts, and it keeps licensing clean.
- D2 Modules emit primitives; 3D renders primitives only; pricing and rules reason on primitives/capabilities.
- D3 No brand names in the product; real gear only in the knowledge base and price references.
- D4 Not pushed to dj-queue (public, unrelated). Needs its own private repo: ask Eric.
