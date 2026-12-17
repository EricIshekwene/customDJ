# Reference pictures (session/refs3d)

Renders of the downloaded reference 3D models. Pictures and notes only: no model file is in the repo, none is
imported, traced or shipped. Use them to see where things sit, how big they are and how real parts are shaped.

STATUS: complete. 29 of the 44 manifest models rendered (the other 15 are not in the seven archives, see the end).
Also here: TECHNIQUES.md (how to build parts that read as real, with measured numbers), CREDITS.md, and nine
`<product>-layout.md` tables (every control block with normalised position and size).

## How to read the pictures
- `<product>-top.png`: orthographic, straight down, unit's front edge at the bottom, picture edge = model bounding box.
- `<product>-top-grid.png`: same picture with a 10% grid (red) and 5% grid (yellow). x: 0 = left edge, 1 = right edge.
  y: 0 = back edge, 1 = front edge. Same origin as the flagship files (top-left of the faceplate), so
  `x_mm = x_norm * width_mm`, `y_mm = y_norm * depth_mm`. Check the "Fit" column first.
- `<product>-persp.png`: three-quarter view from the front right, real material values, studio light.
- `<product>-detail-N.png`: close-ups; what each one shows is listed below.
- Top views use flattened lighting (roughness raised, metal lowered) so legends stay readable. Judge materials from
  the `-persp` and `-detail` pictures, not from top views.
- "Fit" compares the picture's width/depth ratio with the published one. Where it is off, trust x fractions and
  treat y fractions as fractions of the top panel (the published depth then also covers rear sockets or a front lip).

## Named products
| Product | Library id | Published W x D x H (mm) | Fit (picture W/D vs published) | Model quality | Licence |
|---|---|---|---|---|---|
| Pioneer DDJ-400 (`ddj-400`) | pioneer-dj-ddj-400 | 482 x 272.4 x 58.5 | 1.762 vs 1.769, good. Rear 1.8% strip is socket overhang | clean, sharp legends; parts merged by material | CC BY 4.0 |
| Pioneer DDJ-SB3 (`ddj-sb3`) | pioneer-dj-ddj-sb3 | 482.6 x 272.4 x 58.5 | 1.769 vs 1.772, good. Rear 2% strip is socket overhang | clean, 169 separate meshes (best for part study) | CC BY 4.0 |
| Pioneer DDJ-SZ (`ddj-sz`) | pioneer-dj-ddj-sz (and pioneer-dj-ddj-sz2) | 870 x 419.5 x 98.4 | 2.078 vs 2.074, but the body ends at y 0.96 (a plug sticks out of the front), so the model body is about 4% shallow | clean geometry, flat colours, blurry legend texture, pads drawn as solid colours | CC BY 4.0 |
| Pioneer XDJ-RX3 | pioneer-dj-xdj-rx3 | 728.1 x 469.5 x 118.4 | - | SKIPPED: listed in the manifest (as a rough scan) but the file is not in any archive | CC BY 4.0 |
| Pioneer all-in-one console = XDJ-XZ (`xdj-xz-console`) | pioneer-dj-xdj-xz | 878.5 x 466.7 x 118.2 | 1.888 vs 1.882, good | fused into 2 meshes, baked texture, legends readable | CC BY 4.0 |
| Pioneer CDJ-3000 (`cdj-3000`, one player cut from the A9 set) | pioneer-dj-cdj-3000 | 329 x 453 x 118 | 0.725 vs 0.726, good | fused, photo texture, very readable; model is too tall (137 mm), ignore heights | CC BY 4.0 |
| Pioneer DJM-A9 (`djm-a9`, cut from the set) | pioneer-dj-djm-a9 | 407.4 x 458.3 x 107.9 | 0.968 vs 0.889: model depth about 8% short. x reliable; y = fraction of the top panel | fused, photo texture, very readable | CC BY 4.0 |
| CDJ-3000 + DJM-A9 set (`cdj-3000-djm-a9-set`) | - | - | - | two players, mixer, cables; top and persp only | CC BY 4.0 |
| Pioneer DJM-900NXS2 (`djm-900nxs2`, cut from the second set) | pioneer-dj-djm-900nxs2 | 333 x 414 x 108 | 0.846 vs 0.804: model depth about 5% short. x reliable; y = fraction of the top panel | fused, photo texture, very readable | CC BY 4.0 |
| CDJ-3000 + DJM-900NXS2 set (`cdj-3000-djm-900nxs2-set`) | - | - | - | two players, mixer, cables; top and persp only | CC BY 4.0 |
| Pioneer PLX-1000, limited yellow edition (`plx-1000`) | pioneer-dj-plx-1000 | 453 x 353 x 159 | 1.289 vs 1.283, good | detailed tonearm, strobe dots, feet; plinth shading faceted by mesh reduction; standard unit is black | CC BY 4.0 |
| Reloop RP-8000 MK2 (`rp-8000mk2`) | reloop-rp-8000-mk2 | 458 x 354 x 144.6 | 1.295 vs 1.294, good | clean, separate parts; dust cover and mains cable hidden (cover shown in rp-8000mk2-cover-persp.png) | CC BY 4.0 |
| Technics SL-1210MK2 (`sl-1210mk2`) | technics-sl-1200mk2 | 453 x 360 x 162 | 1.287 vs 1.258: about 2% shallow | clean, 4 meshes, good textures | CC BY 4.0 |
| Technics 1210 MK2 low-poly (the second one) | technics-sl-1200mk2 | 453 x 360 x 162 | - | SKIPPED: not in the archives | CC BY 4.0 |
| Novation Launchpad Mini | novation-launchpad-mini-mk3 | 180 x 180 x 14 | - | SKIPPED: not in the archives | CC BY 4.0 |
| Novation Launchpad S (`launchpad-s`) | none (nearest: novation-launchpad-x, 241 x 241 x 17) | about 240 x 240 x 20 (from memory, not in the library) | square, good | clean, pads unlit grey | CC BY 4.0 |
| Akai MPC One+ (`mpc-one-plus`) | akai-mpc-one | 272 x 272 x 53 | 1.000 vs 1.000, good | clean, 78 separate meshes, red body | Sketchfab Free Standard |
| Roland TR-808 (`tr-808`) | none | about 508 x 305 x 105 (from memory) | 1.618 vs 1.666: about 3% off | clean, separate parts, good texture | CC BY 4.0 |
| Roland TR-808, weathered with stickers (`tr-808-b`) | none | same | crop fitted by eye (mains cable is fused to the body): for look, not for measuring | 3 fused meshes, strong wear texture | Sketchfab Free Standard |
| Roland TR-909 (`tr-909`) | none | about 486 x 300 x 105 (from memory) | 1.684 vs 1.62: about 4% off | clean; sloped panel, so rear sockets show along the back edge of the top view; pale texture | CC BY 4.0 |
| Teenage Engineering EP-133 K.O. II (`ep-133`) | none | about 176 x 240 x 16, portrait (from memory) | 0.722 vs 0.733, good | clean, separate parts, sharp legends | CC BY 4.0 |

Files per named product: `-top.png`, `-top-grid.png`, `-persp.png` and these close-ups:
| Product | detail-1 | detail-2 | detail-3 | detail-4 | detail-5 | Layout table |
|---|---|---|---|---|---|---|
| ddj-400 | jog and rim | knob caps | pads, tempo fader | rear sockets | fader caps and slots | ddj-400-layout.md |
| ddj-sb3 | jog (metal top) | knob caps (fluted, silver insert) | pads, CUE, PLAY | rear sockets | fader caps, level meter | ddj-sb3-layout.md (exact, from part boxes) |
| ddj-sz | jog | mixer knobs | pads | jog side, tempo fader | - | ddj-sz-layout.md |
| xdj-xz-console | jog | screen and selector | mixer knobs | pads | rear panel | xdj-xz-console-layout.md |
| cdj-3000 | jog, dimpled rim, centre display | tilted screen | left transport keys | rear panel and feet | tempo fader | cdj-3000-layout.md |
| djm-a9 | EQ knobs and meters | faders, crossfader | FX display | rear panel sockets | - | djm-a9-layout.md |
| djm-900nxs2 | knobs | faders | - | - | - | djm-900nxs2-layout.md |
| plx-1000 | tonearm base | start/stop, strobe dots | pitch fader | body edge and feet, low | headshell | see sl-1210mk2-layout.md |
| rp-8000mk2 | tonearm, display | pad strip | pitch fader, display | front-left corner | - | see sl-1210mk2-layout.md |
| sl-1210mk2 | tonearm base | power dial, start/stop, strobe dots, edge chamfer | pitch fader | body edge, low | headshell | sl-1210mk2-layout.md |
| launchpad-s | pads corner | front edge | - | - | - | - |
| mpc-one-plus | pads with lit gaps | Q-Link knobs | screen | data dial, keys | front corner: SD slot, phones jack | mpc-one-plus-layout.md (exact, from part boxes) |
| tr-808 | knobs | step keys | tempo dial | rear jacks | side cheek | - |
| tr-808-b | worn knobs | step keys | - | - | - | - |
| tr-909 | knobs | step keys | rear panel | tempo knob, display | - | - |
| ep-133 | keys | knobs and buttons | display, speaker grille | rear sockets | fader | - |

## Other models (for technique, not for a library unit)
| Prefix | What it is | Pictures | Look at it for | Quality | Licence |
|---|---|---|---|---|---|
| euphonia | AlphaTheta euphonia rotary mixer (library id alphatheta-euphonia, 429.2 x 331 x 119.9) | top, persp, detail-1 copper rotary caps, detail-2 top knobs, detail-3 front | copper knob caps, dark satin body | AI-generated (Meshy): one fused mesh, invented positions and unreadable legends. Do NOT take layout from it | CC BY 4.0 |
| behringer-xenyx-qx1002usb | small analogue mixer | top, persp, detail-1 knobs, detail-2 jack sockets with plugs, detail-3 fader and FX display | hex-nut jack sockets, coloured knob caps | detailed; patch cables are part of the model (the stray parts the manifest mentions are already removed) | CC BY 4.0 |
| dynacord-cms600 | powered mixer | top, persp, detail-1 channel knobs, detail-2 faders, detail-3 input sockets, detail-4 front, low | dense channel strips, fader caps, colour-coded caps | clean | CC BY 4.0 |
| yamaha-mg06 | 6-channel mixer | top, persp, detail-1 knobs, detail-2 XLR and jack sockets, detail-3 side cheek, detail-4 level knobs | sockets with screws and nuts, rounded side cheeks | clean, high detail | CC BY 4.0 |
| table-mix | unbranded player + 2-channel mixer | top, persp, detail-1 jog, detail-2 mixer knobs, detail-3 feet and edge, detail-4 faders | metal faceplate, silver knob caps, feet | clean, no legends texture | CC BY 4.0 |
| generic-controller | generic 2-deck controller | top, persp, detail-1 jog, detail-2 faders | lit meters and pad outlines | low-poly | CC BY 4.0 |
| generic-cdj-player | generic media player | top, persp, detail-1 jog | - | low-poly | CC BY 4.0 |
| aku-holo-deck-mp6 | invented-brand pad unit | top, persp, detail-1 pads, detail-2 encoder and screen, detail-3 knob row | pads with thin lit outlines, big encoder | clean | CC BY 4.0 |
| tr-66 | Roland TR-66 Rhythm Arranger | persp, detail-1 front panel, detail-2 dial | wood case, vintage metal panel | clean | CC BY 4.0 |
| knob-knurled | one knurled metal knob | persp, detail-1 side, detail-2 top, detail-3 knurl | knurl pattern, top rim, dot pointer | clean | CC BY 4.0 |
| knobs-set | six knob caps | persp, detail-1 front, detail-2 to 4 closer | skirted numbered caps, chrome inserts | clean | CC BY 4.0 |
| vu-meter | analogue VU meter | persp, detail-1 face, detail-2 scale | scale print, needle, bezel | clean | CC BY 4.0 |
| audio-connector-set | about 60 loose connectors and parts | persp, detail-1 knobs / DIN / RCA / XLR, detail-2 XLR chassis / jacks / IEC / USB-B, detail-3 plugs and mains, detail-4 XLR chassis close, detail-5 jack nuts and knob, detail-6 fader cap, knob, DIN | every socket type for rear panels | clean, very detailed | CC BY 4.0 |
| neutrik-xlr | one XLR cable plug | persp, detail-1 pin end, detail-2 cable end, detail-3 body | - | clean | CC BY 4.0 |

## Start here (most useful pictures)
1. ddj-sb3-top-grid.png with ddj-sb3-layout.md: the only controller with exact per-part numbers.
2. cdj-3000-top-grid.png: full player map; cdj-3000-detail-1.png for the jog build-up.
3. djm-a9-top-grid.png: club mixer map (43 mm channel pitch).
4. ddj-sb3-detail-2.png and ddj-400-detail-5.png: knob cap and fader cap profiles.
5. sl-1210mk2-top-grid.png and sl-1210mk2-detail-2.png: turntable map, strobe dots, edge chamfer.

## Not rendered
15 manifest models are not in the seven archives (sketchfab-core-1 to 7), so there is nothing to render:
Pioneer XDJ-RX3 (rough scan), Launchpad Mini, MK2 1210 low-poly, TR-909 (second, kuszoid), Dj Controller (EddieDesigns),
DJ Table, Soundcraft SA-100, AKAI beatmaker station, Alesis Samplepad Pro, Drum Machine / Synthesizer, Launchpad (generic),
Minimal Sampler, Turn Table (CDJ + mixer set), Turntable (generic), Simple Vinyl Turntable.
No model failed to load. Tools used: tools/refs3d (server.cjs, viewer.html, render.cjs, build-config.cjs, meshboxes.cjs).
