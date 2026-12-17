# 06 — Materials, finishes, customisation and 3D rendering notes

Internal research. Researched 2026-12-17. **(unverified)** = industry knowledge / estimate not confirmed by a
source this session. PBR numbers are our own suggested starting values, not measured data.

## 1. What real gear is made of

| Part | Entry tier | Mid tier | Pro tier | Evidence |
|---|---|---|---|---|
| Chassis body | injection-moulded ABS, matte texture | ABS / ABS+PC with internal steel frame (unverified) | steel base + die-cast or sheet aluminium; plastic end cheeks on some | Rane One: steel chassis, "all metal"; Seventy: "solid steel"; Seventy-Two: "solid steel and aluminum casing"; REV7: "metal-plated top surfaces with plastic sides and bottom" |
| Top plate | textured ABS, in-mould finish | ABS with brushed-aluminium panel over the mixer area (Inpulse 500: "sturdy metal backing plate on the mixer") | brushed + black-anodised aluminium or powder-coated steel, silk-screened | as above |
| Jog top | textured or metallised plastic | spun / brushed aluminium disc | acrylic disc with vinyl texture (REV7, Performer), real slipmat (Rane One), metal platter (SC6000: "metal construction") | 01 / 04 sources |
| Jog body / platter | ABS | ABS with rubber ring | die-cast aluminium (Rane One/Performer), steel outer platter (REV7 per We Are Crossfader) | reviews |
| Knob caps | hard ABS | ABS core + rubberised (TPE / soft-touch) sleeve | same; rotary mixers: spun aluminium (MP2015) or Bakelite-style phenolic (unverified) | Thomann: "rubber-coated caps grip better than smooth plastic" |
| Pot shafts | plastic | plastic or metal | metal, nut-fastened to the panel | Thomann |
| Pads | opaque rubber with light pipe | translucent silicone, RGB | thick velocity-sensing silicone (MPC-style) | product pages |
| Buttons | silicone rubber dome | silicone with hard legend cap | hard ABS/PC cap on tact or dome switch, translucent PC light ring (club play/cue) | 04 |
| Fader caps | ABS | ABS, ribbed | ABS; aftermarket coloured caps | — |
| Paddles | ABS | ABS | die-cast aluminium (Rane Seventy) | retailer spec |
| Screens | — | LCD under PMMA lens | capacitive glass, anti-glare, black-mask border | — |
| Feet | rubber pads | rubber | large rubber feet; Inpulse 500: retractable, back-lit | retailer spec |

Finishes seen: matte black is the default; white, silver/"graphite", gold-accent limited editions exist (FLX4
gold page, FLX6-GT graphite, REV7 gold, FLX10 white, CDJ-3000 white). Brushed anodised black aluminium with
white print = "pro"; gloss piano-black plastic = cheap and fingerprint-prone. Powder coat on steel (battle
mixers) gives a slightly orange-peel satin.

Weight tells the material story: FLX4 2.1 kg (all plastic) vs REV7 10.7 kg and Rane Performer 12.8 kg (metal +
motors) at similar width.

## 2. How customisation is actually done

| Method | What it is | Reversible | Typical price | Evidence |
|---|---|---|---|---|
| Vinyl skin kit | die-cut adhesive vinyl + anti-reflective micro-textured laminate, holes cut for every control; multi-piece (top, jog discs, button covers, front/rear/side panels) | yes ("can be removed once without sticky residue") | 12inchSkinz kit for Rane Four, 14 pieces: **US$129.99 list / $118.40** (IDJNow). Smaller units and StyleFlip-style printed skins ~US$40–90 (unverified) | IDJNow listing |
| Custom-printed skin | customer artwork printed on the same vinyl | yes | ~+US$20–40 over stock designs (unverified) | StyleFlip / 12inchSkinz offer it (unverified) |
| Replacement caps | coloured knob / fader caps on standard 6 mm D-shafts and 4 mm fader stems | yes | ~US$1.5–4 per cap retail; generic DJM knob sets US$13–15 per 4 (eBay listing) | eBay listing; Chroma Caps prices unverified |
| Faceplate swap | CNC-cut aluminium or steel replacement top plate, anodised/powder-coated, printed or engraved | yes (screws) | one-off CNC + anodise panel ~US$80–300 depending on size and holes (unverified) | Front Panel Express / Schaeffer AG offer one-off milled, engraved + paint-filled panels (services verified, prices not) |
| UV printing | flat-bed UV-cured ink direct onto plastic or metal, full colour incl. white; slightly raised, satin | no | ~US$30–100 per panel one-off at a print shop (unverified) | — |
| Dye/"metal printing" under anodise | ink printed into aluminium then sealed by anodising; "very high-resolution, tougher than screen-print" | no | vendor quote | sdiy.info panel outsourcing page |
| Laser engraving on anodised aluminium | fibre/CO₂ laser bleaches or ablates the anodic layer → white/silver mark on black, permanent, sub-0.1 mm detail | no | ~US$20–80 per job for names/logos at an engraving shop (unverified) | — |
| Engraving + paint fill | milled 0.2–0.4 mm deep, filled with enamel | no | per-character / per-panel pricing | Front Panel Express, Orb Enterprises (sdiy.info) |
| Screen printing | classic legend print, one colour per pass | no | set-up cost makes it poor for one-offs | sdiy.info |
| Powder coat / Cerakote / paint | colour change of metal chassis parts; hydro-dip on plastic | no | ~US$100–300 per chassis (unverified) | Nor-Cal, Alco, Orb listed as powder-coaters (sdiy.info) |
| Acrylic jog disc engraving | laser-etched artwork/name on the removable acrylic platter disc | disc is replaceable | ~US$20–60 (unverified) | REV7/Performer discs detach magnetically (verified) |

Product mapping: skins → `Build.look` colour/pattern on chassis and jog top; engraving → `Build.engravings` and
`JogPrim.engraving`; cap colour → `KnobPrim.color`, `FaderPrim.capColor`; faceplate material → chassis material.
Price all of these as **estimates**.

## 3. Rendering: suggested PBR values (three.js `MeshStandardMaterial` / `MeshPhysicalMaterial`)

Starting points; tune by eye under the studio light rig. All textures must be procedural (no remote assets).

| Material | base colour | metalness | roughness | extras |
|---|---|---|---|---|
| Matte ABS chassis (textured) | #151517 | 0.0 | 0.75–0.85 | fine noise normal map, scale ~0.3 mm |
| Gloss piano-black plastic | #0a0a0b | 0.0 | 0.08–0.15 | clearcoat 1.0, clearcoatRoughness 0.05 |
| Soft-touch rubberised cap / TPE | #1c1c1e | 0.0 | 0.9–0.95 | sheen 0.3 (optional), no specular sparkle |
| Brushed black-anodised aluminium | #1b1c1f | 1.0 | 0.35–0.45 | anisotropy 0.6–0.8 along brush direction, streak normal map |
| Brushed natural aluminium | #c9ccd1 | 1.0 | 0.30–0.40 | anisotropy 0.7 |
| Spun aluminium knob/jog top | #d0d3d8 | 1.0 | 0.25–0.35 | radial anisotropy (rotation map) or concentric-ring normal map |
| Powder-coated steel | #18181a | 0.0–0.2 | 0.55–0.65 | orange-peel normal, low amplitude |
| Polished chrome (trim, toggle bat) | #f2f2f2 | 1.0 | 0.03–0.08 | needs a good env map |
| Knurled metal | #b8bbc0 | 1.0 | 0.4 | diamond-pattern normal map, pitch ~0.8–1 mm |
| Translucent silicone pad (unlit) | #d8d8d8 | 0.0 | 0.6 | transmission 0.3–0.5, thickness 2, ior 1.41 — or fake with emissive |
| Translucent silicone pad (lit) | LED colour | 0.0 | 0.6 | emissive = LED colour, emissiveIntensity 1.5–3, bloom optional |
| Opaque rubber pad | #222224 | 0.0 | 0.85 | emissive rim for the lit edge |
| Vinyl record top | #0c0c0d | 0.0 | 0.35–0.45 | concentric groove normal map (very fine) → anisotropic radial highlights; clearcoat 0.3 |
| Acrylic disc (smoked) | #111111 | 0.0 | 0.05–0.1 | transmission 0.6–0.9, ior 1.49, thickness 3 |
| Screen glass (off) | #050506 | 0.0 | 0.05–0.1 | clearcoat 1; on: emissive canvas texture, toneMapped false |
| LED / light ring | LED colour | 0.0 | 0.4 | emissive only, intensity 2–4 |
| Fader slot / recess | #050505 | 0.0 | 0.9 | ambient-occlusion darkening |
| White legend print | #e8e8e8 | 0.0 | 0.6 | drawn into the faceplate canvas texture, not geometry |
| Laser engraving on anodised Al | #b9bcc2 | 0.6 | 0.55 | drawn into canvas texture + slight negative bump |

Tips: metals need an environment map — generate a procedural studio env (RoomEnvironment / gradient
PMREM) since remote HDRs are forbidden. Bevel every edge (0.3–1 mm) or the model reads as CG. Use instancing
for knobs, pads and buttons. Emissive + mild bloom sells LEDs; keep bloom threshold high so white print does not
glow.

## 4. Licensed 3D models of real gear (future option, not used now)

| Marketplace | What exists | Licence notes |
|---|---|---|
| CGTrader | many models of branded controllers/players (e.g. "Pioneer AlphaTheta DDJ-FLX2", **US$40**, Royalty Free licence, OBJ/FBX/DAE, 134k polys; also CDJ-3000, CDJ-2000, DDJ-400, generic "DJ mixer controller") | Royalty Free covers the mesh only; the listing mentions no trademark clearance |
| TurboSquid | CDJ-2000NXS2, CDJ-350, DDJ-REV1, PLX-1000, "DJ Media Player" (generic) | branded-product models are commonly flagged "Editorial uses only" (unverified per listing) |
| Sketchfab Store / Fab | assorted DJ gear, free CC and paid | **Standard**: non-exclusive, single-seat, may display and derive, but no redistribution as a standalone/extractable file and no use that infringes third-party IP; the licensor grants **no rights to trademarks, trade dress, logos or designs depicted** — buyer must clear them. **Editorial**: news/commentary only — no commercial, promotional or merchandising use → rules out a product configurator. CC models: check BY / NC / ND per model |

Conclusion: buying a mesh never buys the brand's trade dress. A commercial configurator must use **original,
generic geometry** (which is what the primitive system produces) or negotiate with the manufacturer. Web
delivery also conflicts with "no extractable standalone file" clauses unless the asset is obfuscated/merged.
Bought models remain useful as private dimensional reference.

## 5. Web-configurator 3D framework notes

We use **three.js + @react-three/fiber + drei** (declarative scene in React, large ecosystem, full control).
Alternatives in five lines:
- **Babylon.js** — batteries-included engine (PBR, node materials, inspector, GUI); heavier, not React-native.
- **`<model-viewer>`** (Google) — drop-in glTF viewer with AR; great for fixed models + variants, weak for
  procedural geometry.
- **PlayCanvas** — engine + cloud editor, strong performance and glTF pipeline; editor workflow is hosted.
- **Threlte** (Svelte) / **TresJS** (Vue) — the R3F idea for other UI frameworks.
- **Commercial configurator platforms** (Threekit, Zakeke, Verge3D, Spline) — fast to ship, per-seat/per-view
  fees, remote assets (conflicts with our no-network-at-runtime rule).

## Sources

- https://idjnow.com/12-inch-skinz-rn-four-red-overlay.html (skin kit contents, material, price)
- https://sdiy.info/wiki/Panel_(outsourcing) (panel methods and vendors)
- https://www.schaeffer-ag.de/en/service · https://www.frontpanelexpress.com/ (one-off front-panel services; seen in search results, prices not fetched)
- https://sketchfab.com/licenses (Standard vs Editorial terms)
- https://www.cgtrader.com/3d-models/electronics/audio/pioneer-alphatheta-ddj-flx2-dj-controller
- https://www.turbosquid.com/3d-models/pioneer-cdj-2000nxs2-1050855 (listing exists; licence not fetched)
- https://www.ebay.com/itm/314703907192 (replacement knob set price)
- https://www.thomann.de/be/onlineexpert_page_dj_controllers_types_of_controls.html
- https://www.digitaldjtips.com/reviews/pioneer-dj-ddj-rev7-serato-controller/ (metal top, plastic sides)
- https://mixdownmag.com.au/reviews/review-rane-one-motorised-dj-controller/ (steel chassis, die-cast aluminium platters)
- https://www.zzounds.com/item--RNESEVENTY · https://www.zzounds.com/item--RNESEVENTYTWOMK2 · https://www.zzounds.com/item--HERDJCINPULSE500

Gaps: no fetched source for UV-print, laser-engraving, powder-coat or custom-faceplate prices — all marked
unverified; StyleFlip pricing not fetched.
