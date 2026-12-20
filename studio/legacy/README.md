# Original builder import

Bundle `legacy/index.js` with the V3 browser entry. Pass an indexed catalog from `lab/project.js`. No design is opened or saved by these functions. Only pass a file or code the user chose. Render note fields with textContent.

```js
import {legacyTemplates,previewLegacy,previewTemplate} from '../legacy/index.js'

const example = previewTemplate(db, legacyTemplates[0].id)
const {recipe,stats,notes} = previewLegacy(db, codeOrObject)
```

Review before opening the recipe as a new design. Errors throw. Each note has `kind`, `path` and `message`. A `part` note names a substituted donor and shows its dimensions, assignment and position. `change` covers configuration and shared roles. `omitted` counts unsupported entries, including labels, artwork and settings. `fit` reports clearance, estimates and unresolved openings. `stats.connected` counts controls linked to a V3 role. Passive electronics remain visual, including sockets. Some meters respond through their donor's lamp names.

The source is the original app's build code. We use its actual templates, catalog, upgrade rules, sanitizer, resolved coordinates and connector packing. No app store or artwork module is imported. Body height includes V3's 10 mm feet. Width and depth changes preserve offsets from center. Shell treatments and paint use palette matches. The first nonempty text engraving becomes the front inscription, up to 36 characters where space permits. The original file retains every detail.

Controls retain their resolved centers when possible. Donor shape and size, mechanism, fader travel and orientation, reference unit, and already used models influence selection. A nearby fit can displace a large part by up to 20 mm. Screen sizes can differ substantially, particularly on compact players. No donor is rescaled. The arm and platter need their measured spacing for playback. Generic pads, knobs and faders on the original add-on receive audition assignments. Unavailable functions stay visual. This is a layout conversion without electrical, software or manufacturing guarantees.

Run `node --test legacy/legacy.test.mjs` from studio. Prefix with `LEGACY_EXAMPLES=1` to generate V3 examples and their separate preview notes in `legacy/.build/examples/`. The 11 defaults resolve 104 modules to 710 V3 parts including 127 sockets, 389 assigned roles and four adjusted positions after centering. Only 23 standalone printed labels were omitted. The tests check JSON round trips, nonmutation, panel openings, physical layout, unknown modules, unsupported fields, single-control jobs and engraving.
