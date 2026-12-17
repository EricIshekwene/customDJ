# Extending the gear builder

Step-by-step recipes. Read `docs/ARCHITECTURE.md` first if you have not: it explains the terms used here.
The example code below is **not in the repo**. It is written against the real helper signatures, so you can
paste it and adjust.

After any change, run in `app/`:

```
npx tsc -p tsconfig.app.json --noEmit
npx vitest run
```

Contents: [1 new component](#1-add-a-new-component-module) ·
[2 new option](#2-add-an-option-to-an-existing-component) ·
[3 new primitive kind](#3-add-a-new-primitive-kind) ·
[4 new rule](#4-add-a-validity-rule-with-a-fix-and-a-test) ·
[5 new template](#5-add-a-starting-template) ·
[6 prices](#6-change-prices-and-re-calibrate) ·
[7 skins and fonts](#7-add-a-skin-pattern-or-an-engraving-font) ·
[8 common mistakes](#8-common-mistakes)

---

## 1. Add a new component (module)

A module is one `ModuleDef`: metadata, a param list and a pure `layout()` function. If it only emits
existing primitive kinds, the 3D scene, the price and the rules pick it up with no other change.

**Step 1. Decide the scope.** `deck` (one per deck, capabilities count for that deck), `channel` (one per
mixer channel) or `global`. Deck modules live in `app/src/core/catalog/deck/`, everything else in
`app/src/core/catalog/mixer/`.

**Step 2. Write the file.** Example: a sampler section for a deck, `catalog/deck/sampler.ts`.

```ts
import type { Capability, ModuleDef, Primitive } from '../../types';
import { bool, num, opt, select, toggle } from '../helpers';
import { GAP, finish } from './shared';

export const sampler: ModuleDef = {
  type: 'sampler',                    // stable id, kebab-case, never rename once builds exist
  name: 'Sampler',
  category: 'deck',
  scope: 'deck',
  unique: false,
  blurb: 'A row of trigger pads for one-shot samples, with its own volume knob.',
  origin: 'Performance controllers and battle mixers',   // generic wording, no brand names
  suggestedFor: ['controller', 'mixer'],
  params: [
    select('count', 'Pads', 'Layout', '4', [
      opt('4', '4 pads', 'One row'),
      opt('8', '8 pads', 'Two rows of four'),
    ], { help: 'How many samples you can fire without switching banks.' }),
    toggle('volume', 'Sampler volume knob', 'Extras', true, { help: 'Sets how loud the samples are.' }),
  ],
  layout(p, ctx) {
    const count = num(p, 'count', 4) === 8 ? 8 : 4;       // never trust a param: clamp or whitelist
    const size = 26;
    const pitch = size + GAP;
    const prims: Primitive[] = [];
    for (let i = 0; i < count; i++) {
      prims.push({
        id: `pad-${i + 1}`, kind: 'pad', x: (i % 4) * pitch, y: Math.floor(i / 4) * pitch,
        size, led: 'rgb', velocity: false, material: 'rubber', role: `pad-${i + 1}`, legendPos: 'none',
      });
    }
    const provides: Capability[] = ['deck.sampler'];
    if (bool(p, 'volume', true)) {
      prims.push({
        id: 'volume', kind: 'knob', x: 4 * pitch + 2, y: 0, diameter: 13, height: 13,
        cap: 'soft-touch', detent: false, value: 0.7, role: 'custom', legend: 'SAMPLER',
      });
    }
    // finish() measures the content, adds padding and returns { w, d, primitives, provides }.
    // Passing mirrored: false keeps pad order 1..4 on right-hand decks (catalog/deck/pads.ts does the same).
    return finish(prims, provides, { ...ctx, mirrored: false });
  },
};
```

Things the example relies on:

- Coordinates are free-form. Use any local origin; `finish()` translates everything.
- Primitive `x`, `y` are **centres**, in millimetres.
- `role` strings come from the vocabulary in the header of `catalog/helpers.ts`.
- Param builders: `select(key, label, group, default, options, extra?)`,
  `range(key, label, group, default, min, max, step, unit, extra?)`, `toggle(key, label, group, default, extra?)`,
  `color(key, label, group?, extra?)`, `text(key, label, group, default?, extra?)`. `select` and `toggle`
  default to `level: 'basic'`; `range`, `color` and `text` default to `'advanced'`. Override with
  `{ level: ... }` in `extra`.
- `group` must be one of `Size`, `Feel`, `Layout`, `Look`, `Extras`. The catalog tests check this.
- For mixer-side modules use the item kit instead (`catalog/mixer/kit.ts`): build `item({...})` boxes
  without `x` / `y`, compose with `hgroup([...], gap?, minCell?)` and `vgroup([...], gap?)`, then
  `finish(root, provides, ctx, { minW?, mirror? })`. See `catalog/mixer/crossfader.ts` for a short one.

**Step 3. Register it.** Add it to the list in `catalog/deck/index.ts` (or `catalog/mixer/index.ts`):

```ts
import { sampler } from './sampler';
export const deckModules: ModuleDef[] = [jog, transport, tempo, pads, hotcues, loop, stems, deckDisplay, search, deckSelect, sampler];
```

**Step 4. Update the catalog test.** `catalog/deck/deck.test.ts` asserts the exact list of deck types, and
`catalog/mixer/mixer.test.ts` has an `EXPECTED` list. Add the new type. The loop in the same file then runs
`checkModuleDef(def)` on it: every option, both ends of every range, every toggle, mirrored and not.

**Step 5. Give it a place in auto-layout.** `core/arrange.ts` sorts modules into rows by type id. An unknown
type lands in the last row of its zone. To place it deliberately, add it to a row in `packDeck` (or
`packCenter`) and to the `known` set there:

```ts
rows[3].items.push(...by('stems'), ...by('sampler'));
const known = new Set(['deck-display', 'hotcues', 'search', 'loop', 'deck-select', 'tempo', 'jog', 'stems', 'transport', 'pads', 'sampler']);
```

**Step 6. Check the capabilities.** If a rule should treat the module as satisfying something, make sure
`provides` contains that capability. If you need a new capability, add it to `Capability` in `types.ts`.

**Step 7. Document it.** Add the real-gear background to `knowledge/04-component-types.md`.

---

## 2. Add an option to an existing component

Example: an 8.5-inch platter size on the jog wheel (`catalog/deck/jog.ts`).

```ts
// 1. the size table
const SIZES: Record<string, number> = { compact: 100, '5in': 127, '6in': 152, '7in': 178, club: 206, '8in': 216, '12in': 305 };

// 2. the option, inside select('size', ...)
opt('8in', '8.5 inch (216 mm)', 'Oversized platter with a centre display.'),
```

That is all for a pure size or style option. Check these before you stop:

- **Does the price follow?** The jog is priced by diameter steps in `COST.jog.assembly`
  (`pricing/costTable.ts`). 216 mm is above the `maxDiameter: 215` step, so it would be priced like a
  12-inch platter. Adjust the step or the size.
- **Does a capability change?** If the option adds or removes a function, update `provides` in `layout()`.
- **Does the value reach the primitive?** A new enum value on a primitive field (for example a new
  `JogPrim['side']`) is a `types.ts` change: also add the cost in `costTable.ts` and the look in
  `three/Prims.tsx`. Then it is closer to recipe 3.
- **Is it the default?** A `select` default must be one of its options (tested).
- **Should it hide other params?** Use `visibleIf: { key, in: [...] }` on the dependent param.

A new toggle works the same way: add `toggle('key', 'Label', 'Extras', false, { help })` to `params`, read it
with `bool(p, 'key')` in `layout()`, and emit the extra primitive and capability when it is on. The sweep in
`catalog/testkit.ts` covers the new param automatically.

---

## 3. Add a new primitive kind

Only do this when no existing kind can represent the control. Every consumer of `Primitive` must learn the
new kind. Example: a thumb joystick.

| # | File | Change |
|---|---|---|
| 1 | `core/types.ts` | Add the interface and add it to the `Primitive` union. |
| 2 | `core/primitives.ts` | Add a `case` to `primExtent`. Decide whether `isControl` should count it. |
| 3 | `core/pricing/costTable.ts` | Add its cost keys. |
| 4 | `core/pricing/engine.ts` | Add a `case` to `pricePrimitive` and to `describe` (without a description the part gets no price line). Add it to `estimatePowerW` if it has LEDs or a motor. |
| 5 | `three/Prims.tsx` | Add a component and a `case` in `PrimView`. |
| 6 | `three/textures.ts` | `drawModulePrint` draws the contact shadow and legend. Check the shadow height it picks for the new kind. |
| 7 | `core/catalog/testkit.ts` | If the control is round, add it to `round()` so the overlap test uses a circle. |
| 8 | `core/catalog/deck/shared.ts` | Only if the control needs extra room around it: extend `reach()`. |
| 9 | `core/dev/fixture.ts` | Emit one, so the 3D dev harness (`three-dev.html`) shows it. |
| 10 | `knowledge/04-component-types.md`, `knowledge/07-pricing-and-costs.md` | What it is and where its cost comes from. |

```ts
// 1. core/types.ts
export interface JoystickPrim extends PrimitiveBase {
  kind: 'joystick';
  diameter: number;
  height: number;
  push: boolean;
}
export type Primitive =
  | ButtonPrim | PadPrim | KnobPrim | EncoderPrim | FaderPrim | JogPrim
  | ScreenPrim | MeterPrim | TouchStripPrim | SwitchPrim | LabelPrim | JoystickPrim;

// 2. core/primitives.ts, inside primExtent
case 'joystick': return { w: p.diameter, h: p.diameter };

// 3. core/pricing/costTable.ts, inside COST
joystick: { base: 3.2, push: 0.3 },

// 4. core/pricing/engine.ts
// in pricePrimitive:
case 'joystick':
  return cents(fin(COST.joystick.base) + (p.push ? fin(COST.joystick.push) : 0));
// in describe:
case 'joystick':
  return { group: 'controls', one: 'Thumb joystick', many: 'Thumb joysticks' };

// 5. three/Prims.tsx, inside PrimView
case 'joystick': node = <Joystick p={p} look={look} />; break;
```

`primExtent` and `PrimView` are exhaustive switches with no default, so the type checker points at them the
moment the union grows. `pricePrimitive`, `describe` and `estimatePowerW` have a default branch: a forgotten
case there means a free, unlisted control that draws no power, not a compile error. Check them by hand.

In `PrimView`, the `Mount` wrapper gets the primitive's height only for `jog`, `knob` and `encoder`
(`sy`). Add the new kind there if it has a `height`.

---

## 4. Add a validity rule with a fix and a test

A rule is a pure function from `ResolvedBuild` to `Issue[]`. Example: warn when a crossfader is very short.

**Step 1. Put the threshold with the others** in `core/rules/util.ts`:

```ts
export const MIN_XFADER_TRAVEL = 40;
```

**Step 2. Write the rule** in the file that matches its concern (`completeness.ts`, `system.ts`, `fit.ts`,
`ergonomics.ts`). Here `core/rules/ergonomics.ts`:

```ts
const shortCrossfader: Rule = rule('ergo.short-crossfader', ALL_BASES, (r) => r.primitives.flatMap((p) => {
  if (p.prim.kind !== 'fader' || p.prim.role !== 'xfader' || p.prim.travel >= MIN_XFADER_TRAVEL) return [];
  const m = moduleById(r, p.moduleId);
  // a setParam fix names a param key, so only offer it for the module type that has that key
  const fix: LabelledFix | undefined = m?.def.type === 'crossfader'
    ? { kind: 'setParam', moduleId: p.moduleId, key: 'travel', value: '45', label: 'Use the standard 45 mm length' }
    : undefined;
  return [issue('ergo.short-crossfader', {
    subject: p.key, severity: 'warning', category: 'ergonomics', moduleIds: [p.moduleId],
    title: `A ${Math.round(p.prim.travel)} mm crossfader is very short`,
    detail: `Under ${MIN_XFADER_TRAVEL} mm there is little room between fully left and fully right, so smooth blends get hard.`,
    fix,
  })];
}));
```

**Step 3. Add it to the exported list** at the bottom of the file (`ergonomicsRules`). `rules/index.ts`
concatenates the lists; nothing else to wire.

**Step 4. Choose the severity honestly.** `error` only when the build cannot work. `warning` when a DJ will
regret it. `info` when it is unusual but valid. The product promise is that layout choices are the DJ's:
do not turn taste into errors.

**Step 5. The fix.** A fix is data, one of the `Fix` kinds in `types.ts` plus a `label`:
`addModule`, `removeModule`, `moveModule`, `setParam`, `setSystem`, `setChassis`, `autoArrange`,
`fitChassis`. `applyFix` in `core/store.ts` runs it through normal store actions, so it is undoable. For
"add this section" use `addFix(r, type, label, { deck?, channel? })` from `rules/util.ts`: it returns
`undefined` when that section already exists there. A new fix kind needs a new member in the `Fix` union
and a `case` in `applyFix`.

**Step 6. Test it** in `core/rules/rules.test.ts`. The tests use small synthetic modules from
`rules/testkit.ts`, not the real catalog. If the synthetic module cannot produce your case, extend it. Here
the test crossfader has a fixed 45 mm travel, so give it a param:

```ts
// core/rules/testkit.ts, the 'crossfader' entry of TEST_MODULES
def('crossfader', 'Crossfader', 'global',
  [select('tech', 'conductive-plastic', ['carbon', 'conductive-plastic', 'magnetic']), range('travel', 45)],
  (p) => ({
    w: 100, d: 34,
    primitives: [{ id: 'xf', kind: 'fader', x: 50, y: 17, travel: Number(p.travel), orientation: 'horizontal', cap: 'cross', tech: p.tech as 'carbon', role: 'xfader' }],
    provides: ['mix.crossfader'],
  })),
```

```ts
// core/rules/rules.test.ts
it('a very short crossfader is a warning with a set-length fix', () => {
  const mods = completeController().map((m) => (m.type === 'crossfader' ? { ...m, params: { travel: 30 } } : m));
  const v = check(make('controller', mods));
  const i = one(v, 'ergo.short-crossfader');
  expect(i.severity).toBe('warning');
  expect(i.fix).toMatchObject({ kind: 'setParam', key: 'travel', value: '45' });
});
```

`check()` also runs the hygiene checks on the whole verdict: unique issue ids, title of 60 characters or
fewer, detail longer than 20 characters, no brand names.

**Step 7. Checklist.** If the rule should keep a checklist item open, add its id to that item's `rules`
list in `core/rules/checklist.ts`. Errors in the `fit` and `system` categories are picked up by the two
catch-all items without that.

**Step 8. Rulebook.** Add a row to `knowledge/05-validity-rules.md`.

---

## 5. Add a starting template

Templates are data in `core/templates.ts`. Positions are not stored: `buildFromTemplate` runs
`autoArrange`, so a template always fits.

```ts
// inside TEMPLATE_DEFS
{
  id: 'ctl-stems', base: 'controller', name: 'Stems station',
  blurb: 'Two decks with a volume knob for every part of the track: drums, bass, melody, vocals.',
  modules: [
    ...perDeck([1, 2], [
      { type: 'jog', params: { size: '6in' } },
      { type: 'tempo', params: { travel: 'standard' } },
      { type: 'stems', params: { variant: 'knobs' } },
      { type: 'transport', params: { style: 'controller-rect', arrangement: 'vertical' } },
      { type: 'pads', params: { grid: '2x4', padSize: 'medium' } },
    ]),
    { type: 'browse', params: { loads: '2' } },
    ...strips(2, { travel: '45', meter: '5' }),
    { type: 'master', params: { booth: false, meter: false } },
    { type: 'crossfader' },
  ],
  look: { accent: '#30d158' },
  system: { mode: 'controller', audio: '4-out', power: 'usb-bus', masterOut: ['rca'], boothOut: false, headphones: ['6.35', '3.5'], micInputs: 0 },
},
```

- `perDeck(decks, specs)` repeats specs for each deck. `strips(n, params)` makes channel strips 1..n.
- `chassis`, `look` and `system` are partial overrides of `defaultChassis(base)`, `DEFAULT_LOOK` and
  `defaultSystem(base)` from `core/defaults.ts`.
- Use the id prefix of the base: `ctl-`, `ply-`, `mix-`. `tools/shoot.cjs` derives the base from it.
- `core/templates.test.ts` loops over every template and requires: no unknown modules, no errors, **no
  warnings**, score 100, total above $100. Info issues are allowed. Expect to adjust `system` until the
  system rules are quiet (for example `micInputs: 0` when there is no mic section).
- The Base step (`ui/steps/Base.tsx`) lists `TEMPLATES` filtered by base. Nothing to wire.
- To make it the default for its base, change `DEFAULT_TEMPLATE`.

---

## 6. Change prices and re-calibrate

All numbers live in two files. The engine has none.

| What | Where |
|---|---|
| Cost of a part, a material, a finish, a socket, labour | `COST` in `core/pricing/costTable.ts` |
| The multiplier from cost to estimate, and the low / high band | `COST.margin.multiplier`, `lowBand`, `highBand` |
| USB power limits, watts per LED, kg per cm² | `COST.power`, `COST.weight` |
| Market reference prices | `ANCHORS` in `core/pricing/anchors.ts` |
| Why each number is what it is | `knowledge/07-pricing-and-costs.md` |

Steps:

1. Edit values in `COST`. **Do not rename or remove keys**: the engine reads them by name. New keys are
   fine (recipe 3).
2. Bump `COST.version` and `COST.asOf`. Put the source in the comment above the block, as the existing
   blocks do, and update section 3 of `knowledge/07-pricing-and-costs.md`.
3. To add a market anchor:
   ```ts
   { id: 'mix-club-2', base: 'mixer', label: 'Mid-range 2-channel club mixer', ref: '<real product>', price: 999, source: '<url>', checked: '2027-01-15' },
   ```
   `label` is shown to users and must be generic. `ref` and `source` are internal and may name the product.
4. Re-calibrate. Run the template test and read the line it prints for each template:
   ```
   npx vitest run src/core/templates.test.ts
   # ctl-essentials: <width>x<depth>mm $<total> <kg> <W> info=[...]
   ```
   Compare each total with the anchors of the same class. The target from the brief: above mass-market gear
   of the same kind, below flagship club gear. If every template is off in the same direction, move
   `COST.margin.multiplier`. If one class is off, fix the part costs that dominate it (jog assembly, screens
   and the standalone computer are the big lines).
5. Redo the calibration arithmetic in section 5 of `knowledge/07-pricing-and-costs.md`.
6. Run `npx vitest run`. `pricing/engine.test.ts` checks relationships (aluminum costs more than ABS, a
   motor adds power), not exact totals, so most table edits pass without test changes.

The UI must keep calling the result an estimate. Do not add order, quote or delivery wording.

---

## 7. Add a skin pattern or an engraving font

**Skin pattern.** Three places.

```ts
// 1. core/types.ts
export type SkinPattern = 'none' | 'two-tone' | 'stripe' | 'carbon' | 'camo' | 'gradient' | 'speckle' | 'grid' | 'wood' | 'checker';

// 2. three/textures.ts, inside drawSkin(ctx, ch, W, H, px). colorA is the faceplate base, colorB the second colour,
//    sc is the user's scale in canvas pixels, r is a seeded random generator (use it instead of Math.random).
case 'checker': {
  ctx.fillStyle = colorB;
  const s = 18 * sc;
  for (let y = 0; y * s < H; y++) for (let x = y % 2; x * s < W; x += 2) ctx.fillRect(x * s, y * s, s, s);
  break;
}

// 3. ui/steps/Look.tsx, in PATTERNS
{ value: 'checker', label: 'Checker' },
```

Pricing needs no change: any pattern other than `none` adds the flat `COST.chassis.skin` line.

**Engraving font.** Four places. Use fonts that ship with operating systems; the app loads nothing from
the network.

```ts
// 1. core/types.ts, in Engraving
font: 'sans' | 'mono' | 'serif' | 'script' | 'stencil' | 'rounded';

// 2. three/shared.ts, next to SANS / MONO / SERIF
export const ROUNDED = 'ui-rounded, "SF Pro Rounded", "Arial Rounded MT Bold", Arial, sans-serif';

// 3. three/textures.ts, inside fontOf(font, px)
case 'rounded': return `600 ${px}px ${ROUNDED}`;

// 4. ui/steps/Engrave.tsx: add the same stack to FONT_FACES and ['rounded', 'Rounded'] to FONTS
```

`FONT_FACES` is typed `Record<Engraving['font'], string>`, so the type checker reports the missing entry.
`fontOf` has a default branch: a font you forget there is drawn in the sans stack.

---

## 8. Common mistakes

| Mistake | What goes wrong | Do this instead |
|---|---|---|
| Primitive ids that change with params (index in a filtered array, random ids) | The id is the React key and the animation identity (`moduleId:primitiveId`). Controls pop and re-animate on every change, and a play-mode key stops matching. | Name ids after the function: `play`, `eq-hi`, `pad-3`. Keep them the same when unrelated params change. |
| Duplicate primitive ids in one layout | The catalog sweep fails; in the app two controls share one key. | Ids must be unique within a module layout. |
| Forgetting `provides`, or leaving a capability in when its control is switched off | Rules report a missing function that is visibly there, or miss one that is gone. | Build `provides` in the same `if` that emits the control, as `catalog/mixer/channelStrip.ts` does. |
| Brand or product names in `src/`, `README.md` or `docs/` | Breaks the trademark guardrail. The tests catch it only in issue text and price-line labels; module names, blurbs, hints and docs are not checked automatically. | Generic wording ("club media player", "battle mixer"). Real names only in `knowledge/` and in `ref` / `source` of `pricing/anchors.ts` and cost-table comments. |
| Non-deterministic `layout()` (`Math.random`, `Date`, module-level counters, reading the store) | The sweep's determinism check fails; memoisation and undo show different layouts for the same build. | `layout()` depends only on `params` and `ctx`. |
| Slow `layout()` | It runs on every param change and for every module on every drag frame. | Arithmetic only. No canvas, no allocation-heavy loops. |
| Trusting param values | A loaded or pasted build can hold anything. The tests feed junk. | Read through `num` / `str` / `bool`, then `clamp`, `oneOf` or `pick`. |
| Hand-computed footprints | Controls stick out or overlap after the next param is added. | Always return through `finish()`. |
| Editing `types.ts` without its consumers | Silent gaps: unpriced parts, invisible controls, fixes that do nothing. | Follow the table in recipe 3. For `Fix`, also `applyFix` in `store.ts`. For `Build`, also `defaults.ts`, `templates.ts`, `loadSaved` in `store.ts` and the schema note below. |
| Changing the shape of `Build` without a version step | Saved builds in `localStorage` and copied build codes stop loading, or load half-valid. | `Build.schema` is `1` and `loadSaved` accepts only that. Add a migration and bump the number when the shape changes. |
| Renaming a module `type` or a param key | Existing builds reference them by string. The module becomes "unknown" (kept, warned about, not drawn or priced); a renamed param silently falls back to its default. | Treat `type` and param keys as permanent. Add new ones instead. |
| Calling a build action per frame without `transient` | One undo entry per frame; the 80-step history fills in a second. | `beginGesture()` once, then pass `transient = true`. |
| Remote assets (fonts, images, environment maps, `fetch`) | Blocked by the content security policy the app is published under. | Canvas textures, code-built geometry, system fonts. |
| New module type not added to `arrange.ts` | "Tidy the layout" drops it in the catch-all row at the front of its zone. | Add it to a row and to the `known` set. |
