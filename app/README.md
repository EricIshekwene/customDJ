# Original CustomDJ editor

The current 3D builder is in [the V3 studio](https://github.com/EricIshekwene/customDJ/tree/customdj-v3/studio). See the [V3 screenshots and videos](../README.md) and [setup instructions](https://github.com/EricIshekwene/customDJ/blob/customdj-v3/README.md#build-one-preset-on-macos).

The commands below apply to this earlier React editor. Its [original guide and screenshots](https://github.com/EricIshekwene/customDJ/blob/da1caa49b42154589f4a233c6161c7d2c4c51046/README.md) are preserved in Git history.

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
