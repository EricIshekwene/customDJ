# Custom DJ Gear Builder

A one-screen web app where a DJ designs their own piece of DJ hardware: a controller, a club-style media
player or a mixer. The left half of the screen is a live 3D model you can orbit and drag parts around on.
The right half holds the options, from a handful of presets down to fader length, jog wheel side grip,
materials, skins and engravings. Any section from one kind of device can be placed on another: a mixer
channel strip on a player, club transport buttons on a controller.

While you build, two things update live. A build check tells you in plain language whether the design
works as an instrument (a deck with no play button is an error; a play button at the back is your call)
and offers one-click fixes. A price ticker shows an itemised **estimate** with a low and high range. It is
not a quote and nothing can be ordered.

![The builder: a 3D model on the left, every option on the right, the live estimate top right](docs/media/01-start.jpg)

![A 36-second tour: pick a starting point, the guided Build chapters zoom to the part being edited, start from a real unit's layout, dark mode, Review](docs/media/builder-tour.gif)

The tour above as a video file: [`docs/media/builder-tour.mp4`](docs/media/builder-tour.mp4). Screens and the tour were
captured from the app running locally from `main` (headless Chromium with software WebGL), so motion is smoother in a
real browser.

## Screens

| | |
|---|---|
| ![Build step, Body chapter: size, slimness, tilt, feet and panels](docs/media/02-build-body.jpg) | ![Platters and jogs chapter: the camera zooms in on the jogs while you pick a wheel size](docs/media/03-guided-jogs.jpg) |
| **Build, Body.** The shell comes first; later parts fit around it. | **Guided chapters.** The camera moves to the part being edited. |
| ![Starting from a real unit's layout, shown in the style of the unit](docs/media/05-real-unit.jpg) | ![Dark mode: the app's theme changes, the device is drawn the same](docs/media/06-dark-mode.jpg) |
| **Start from gear you know.** 357 real units as starting layouts, in the style of, never affiliated. | **Dark mode.** The app's theme only; the device looks the same. |
| ![Direct-drive turntable base](docs/media/07-turntable.jpg) | ![Four-channel club mixer base](docs/media/08-mixer.jpg) |
| **Turntable.** Platter, tonearm, speed and pitch, start and stop. | **Mixer.** Channels, EQ and filters, faders, effects, booth and mic. |
| ![Review: size, weight, power draw, part counts and the build check](docs/media/04-review.jpg) | <img src="docs/media/09-phone.jpg" alt="Phone layout: model on top, editing below" width="300"> |
| **Review.** Size, weight, power, parts and the build check, with the estimate range. | **Phone.** Model on top, editing below, the estimate in the bottom bar. |

## Status

This is the **foundation** of a larger product. It was built in one session on 2026-12-17.

Works today:

- Data model: a build is plain JSON (`schema: 1`), saved to the browser's local storage.
- Catalog: 27 components. 10 deck sections, 8 mixer and global sections, 9 single controls.
- 9 starting templates (4 controllers, 2 players, 3 mixers), laid out by an auto-arranger.
- Rules engine: 52 rules across completeness, system, fit and ergonomics, a guided checklist and a 0–100
  score. Fixes are applied through the normal store actions and can be undone.
- Pricing: an itemised parts and assembly estimate from a researched cost table, with market reference
  points, estimated weight and power draw.
- 3D stage: procedural chassis and controls, materials and finishes, skins, engravings, rear and front
  sockets, studio and club lighting, four camera views, drag to move sections.
- UI: six steps (Base, Layout, Look, Engrave, Connect, Review), Simple and Advanced detail levels,
  undo / redo, keyboard shortcuts, copy a build as text and paste one back in.
- Play mode, first version: switch from Design to Play and press, slide and spin the controls on the model.
  Sound is synthesized in the browser. Added at the end of the session, so it has had less review.
- Tests: 176 unit tests in 7 files at the time of writing (`npx vitest run`), plus two Playwright scripts
  for browser checks.

Not built yet: see [What is deliberately not built](#what-is-deliberately-not-built) and
[`docs/ROADMAP.md`](docs/ROADMAP.md).

## Quick start

Requires Node and npm.

```
cd app
npm install
npm run dev          # dev server with hot reload
npm run build        # type-check, then static files in app/dist/
npx vitest run       # unit tests
npx tsc -p tsconfig.app.json --noEmit    # type-check only
```

Browser checks (Playwright). Both scripts expect the dev server on port 5190 and Playwright to be
resolvable by Node; it is not a dependency in `app/package.json`.

```
cd app && npm run dev -- --port 5190          # in one terminal
node tools/flow.cjs /tmp/shots                # end-to-end flow: fix an issue, drag, undo, look, review, phone size
node tools/shoot.cjs /tmp/shots ctl-battle:top:club mix-rotary     # screenshots: <templateId>[:view[:stage]]
```

The scripts drive the app through `window.__builder` (the store) and `window.__stage`, which exist only in
dev mode.

A second entry page, `app/three-dev.html`, mounts only the 3D stage with a fixture build that shows every
kind of control.

## Repo map

| Path | What it is |
|---|---|
| `app/` | The web app: Vite, React, TypeScript, three.js through react-three-fiber, zustand, framer-motion. |
| `app/src/core/types.ts` | The data contract. Read this first. |
| `app/src/core/store.ts` | The store: the build, undo / redo, UI state, every action. |
| `app/src/core/resolve.ts` | Turns a build into placed primitives and capability sets. |
| `app/src/core/arrange.ts` | Auto-layout, chassis fitting, free-spot search. |
| `app/src/core/primitives.ts`, `system.ts`, `defaults.ts`, `registry.ts` | Primitive sizes, derived sockets, defaults, the module registry. |
| `app/src/core/templates.ts` | The starting builds. |
| `app/src/core/catalog/` | Every component. `deck/` and `mixer/`, shared helpers, and the layout test kit. |
| `app/src/core/rules/` | The rules engine, checklist and its tests. |
| `app/src/core/pricing/` | `engine.ts` (formulas), `costTable.ts` (every number), `anchors.ts` (market reference prices). |
| `app/src/core/dev/fixture.ts` | Fake modules for the 3D dev harness. |
| `app/src/three/` | The 3D stage: `Stage.tsx`, `Prims.tsx`, `textures.ts`, `shared.ts`. |
| `app/src/ui/` | The options panel, steps, inspector, catalog sheet, build check, price ticker. |
| `app/src/play/` | Play mode: control mapping (`store.ts`), deck logic (`transport.ts`), synthesized sound (`engine.ts`). |
| `app/README.md` | The scaffold's default readme. Not about this project. |
| `docs/ARCHITECTURE.md` | How the system works. |
| `docs/EXTENDING.md` | Recipes for adding components, options, rules, templates, prices. |
| `docs/ROADMAP.md` | What comes next and known limitations. |
| `knowledge/` | Research on real gear behind the catalog, the rules and the prices. Start at `knowledge/00-INDEX.md`. |
| `knowledge/GLOSSARY.md` | DJ hardware terms used in the code and docs. |
| `tools/flow.cjs`, `tools/shoot.cjs` | Playwright scripts: interaction check and screenshots. |
| `session/` | Notes and screenshots from the build session (`BRIEF.md`, `SESSION.md`, `evidence/`). |

## The five ideas that hold it together

1. **Build JSON → modules → primitives → rules + price + 3D.** The user's design is one plain JSON object.
   Each placed module (a jog section, a channel strip ...) is expanded by a pure `layout()` function into
   primitives: buttons, pads, knobs, faders, jogs, screens. The rules engine, the pricing engine and the 3D
   scene all read that same resolved list and nothing else. A new component needs no change in any of the
   three.
2. **Millimetres everywhere.** Faceplate origin is the top-left corner as the DJ sees it, `+x` right, `+y`
   toward the DJ. One 3D unit is one millimetre.
3. **No brand names in the product.** Nothing in `app/src/`, this file or `docs/` names a manufacturer or a
   product. Real gear appears only in `knowledge/` and in the internal `ref` / `source` fields of the pricing
   data.
4. **No network at runtime.** No remote fonts, images, models or requests. Geometry is built in code,
   textures are drawn on canvas, fonts are system fonts. The built app is a folder of static files.
5. **Estimates only.** Prices are estimates and are labelled as such. No orders, no quotes, no ship dates.

## What is deliberately not built

Deferred by the product owner for this session:

- Saving a build behind an email address, and the feedback form.
- The AI assistant that designs from constraints.
- A deeper play mode: real tracks, waveforms on the screens, working effects beyond one echo.
- Public hosting and shareable links.
- Uploading an image as a custom skin.
- Real quotes, ordering, accounts, analytics.

Each of these, with how it plugs into the foundation, is in [`docs/ROADMAP.md`](docs/ROADMAP.md).

## Where to go next

- Understand the system: [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md)
- Change or add something: [`docs/EXTENDING.md`](docs/EXTENDING.md)
- Plan the next step: [`docs/ROADMAP.md`](docs/ROADMAP.md)
- DJ terms: [`knowledge/GLOSSARY.md`](knowledge/GLOSSARY.md)
- Research: [`knowledge/00-INDEX.md`](knowledge/00-INDEX.md) ·
  [controllers](knowledge/01-controllers.md) · [players](knowledge/02-players.md) ·
  [mixers](knowledge/03-mixers.md) · [component types](knowledge/04-component-types.md) ·
  [validity rules](knowledge/05-validity-rules.md) ·
  [materials and finishes](knowledge/06-3d-materials-and-finishes.md) ·
  [pricing and costs](knowledge/07-pricing-and-costs.md)
