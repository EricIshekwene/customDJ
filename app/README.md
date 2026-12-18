# app

The Custom DJ Gear Builder web app: Vite, React, TypeScript, three.js through react-three-fiber, zustand and
framer-motion. The project overview, repo map and design notes are in the [root README](../README.md).

![The builder running locally: 3D model on the left, guided editing on the right](../docs/media/03-guided-jogs.jpg)

## Run it

```
npm install
npm run dev          # dev server with hot reload
npm run build        # type-check, then static files in dist/
npx vitest run       # unit tests
npx tsc -p tsconfig.app.json --noEmit    # type-check only
```

`three-dev.html` is a second entry page that mounts only the 3D stage with a fixture build showing every kind of
control. In dev mode the store and stage are on `window.__builder` and `window.__stage`, which the Playwright scripts in
`../tools/` use.

## Where things are

| Path | What it is |
|---|---|
| `src/core/types.ts` | The data contract. Read this first. |
| `src/core/store.ts` | The build, undo and redo, UI state and every action. |
| `src/core/resolve.ts`, `arrange.ts` | Build to placed primitives; auto-layout and chassis fitting. |
| `src/core/catalog/` | Every component, deck and mixer sections. |
| `src/core/rules/` | The build check and its one-tap fixes. |
| `src/core/pricing/` | The estimate: formulas, cost table, market reference prices. |
| `src/three/` | The 3D stage. All geometry is procedural; no downloaded models. |
| `src/ui/` | The panels, steps and chapters. |

## Screens

| | |
|---|---|
| ![Start step](../docs/media/01-start.jpg) | ![Review step](../docs/media/04-review.jpg) |
| ![Starting from a real unit's layout](../docs/media/05-real-unit.jpg) | ![Dark mode](../docs/media/06-dark-mode.jpg) |

A 36-second tour: [`../docs/media/builder-tour.gif`](../docs/media/builder-tour.gif)
([MP4](../docs/media/builder-tour.mp4)).
