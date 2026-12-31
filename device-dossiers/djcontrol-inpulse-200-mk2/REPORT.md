# DJControl Inpulse 200 MK2 dossier: what we got and what we could not (2026-12-18)

Device id `djcontrol-inpulse-200-mk2` (compact 2-channel DJ controller, batch 04). Model page title: "In the style of a compact 2-channel DJ controller".

Verdict: every visible control is placed. That is 61 on the top, 1 on the front and 4 on the rear; the ends have no controls.
- **Measuring source:** an orthographic line drawing of the top. It is the raster image on page 3 of the software partner's quick-start guide (1900 x 1225 px), scaled to the published 320 mm width.
- **Accuracy:** about 0.5 mm, tag `photo`.
- **Left-deck correction:** the drawing places the left deck 0.7 mm too far right. The maker's top render and three real top photos all agree on this, so the left deck was moved 0.7 mm left.
- **3D model:** built only from the dossier. It lines up with the maker's top render, a maker 3/4 render and a real retailer photo, through three solved cameras (0.95, 1.82 and 0.91 px).

## Got
- **Manuals:**
  - MK2 English user manual (59 pp, rev 2023-06-22):
    - p.6: audio specs, but no size or weight;
    - p.7: a raster overview drawing;
    - pp.20-26: the control descriptions.
  - Partner quick-start guide (6 pp): p.3 holds the top line drawing used for measuring, with vector callouts.
  - Warranty leaflet.
  - MK1 manual and MK1 2018 datasheet, kept only as sibling references.
- **Pages (28 saved texts):**
  - maker product page plus its hidden spec tab, and the 2023 press release;
  - partner pages: Serato announcement, DJUCED mapping page, VirtualDJ ×4, DJ TechTools djay map, Mixxx (MK1 only);
  - reviews and articles: bonedo ×2 (launch, and the DJLearning Kit MK2 test), Controllers For DJs, The DJ Hookup, Crossfader (MK1 only), Equipboard;
  - retailers: Thomann (Wayback capture and a discontinued notice), Guitar Center ×2, zZounds, Newegg, iDJNow, Gear4music, Coolblue ×2, MediaMarkt.
- **Files:** 158 saved after Step 0 (189 entries in `raw/sources.json`; 31 more links), all listed in `reference_files` / `reference_links`:
  - 35 diagrams;
  - 16 maker images, including square-on front and rear at 8940 px and 3/4 views at about 8690 px;
  - 47 retailer photos;
  - 19 other photos;
  - 9 video thumbnails;
  - 4 manual files;
  - 28 pages.
- **Published specs:**
  - 320 x 195 x 49 mm, 0.9 kg;
  - USB bus power;
  - 24 bit / 44.1 kHz;
  - master on 2 x RCA, headphones on a 3.5 mm jack;
  - 2 x 4 pads with 4 modes (Hot Cue, Stems, FX, Sampler);
  - Beatmatch Guide lights;
  - DJUCED and Serato DJ Lite;
  - launch price USD 129.99 / EUR 119.99 (2023-03-28);
  - fixed braided USB cable;
  - 90 mm jog (third parties only).
- **Top panel: 61 controls.** Each has type, position, size, height, legend, lit colour, manual reference and shift function.
  - 25 keys, 8 pads, 10 knobs, 1 push encoder, 2 jogs, 2 tempo faders, 2 channel faders, 1 crossfader, 10 LED groups (Beatmatch Guide arrows and tempo-centre LEDs).
  - 82 printed graphics: legends, scales, the knob arcs, BEAT ALIGN rulers, the SEARCH arcs, the tempo fader boxes and deck numbers.
- **Front panel:** 3.5 mm headphone jack, headphone icon and the panel joints.
- **Rear panel:**
  - master R and L RCA jacks in a recessed well, with the black post between them;
  - the fixed braided USB cable with its boot and ferrite bead;
  - the MASTER / R / L legends and the panel joints.
- **Ends:** no parts. Each end has a `brand_mark` zone and a note about the sculpted lower recess.
- **Body:**
  - top face 317.57 x 189.68 mm; base 320.0 x 193.8 mm;
  - walls lean out toward the desk: 1.26 mm at the sides and rear, 2.87 mm at the front;
  - a chamfered top edge;
  - top face 26.7 mm above the desk; 2.1 mm feet;
  - the grey centre plate and the panel seams;
  - 4 round feet (12.1 mm) and about 10 underside screws;
  - the underside label (5 V 0.5 A; FC, CE, UKCA and NOM marks).
- **Materials:** housing, top texture, centre plate, knobs and skirts, filter chrome ring, pads, keys, fader caps and the cable braid.
- **Internals:** function level only (USB-MIDI plus audio interface, bus powered, no radio).
- **Variants** (`identity.variants`):
  - the DJLearning Kit MK2 is the same controller bundled with speakers and headphones;
  - the MK1 (2018) is a different layout and is not modelled;
  - only the black colour was found.
- **Templates:** components.json holds 30 pickable parts: jog, 14 keys, pad, tempo fader, 2 LED meters, 3 knobs, channel fader, encoder, crossfader and 5 sockets.

## Not obtainable
- **Teardown and repair:** no teardown, service manual, schematic, spare parts or repair guide. There is no FCC ID; the unit has no radio, and the label carries the FC mark under the supplier's own declaration.
- **3D model:** none of this unit. None was found in the download run, and nothing was downloaded or used.
- **Vector drawing:** none. The manual p.7 drawing and the partner quick-start p.3 drawing are both raster.
- **End views:** there is no straight-on view of the left or right end. The end recess and logo are seen only in the 3/4 renders.
- **Unpublished numbers:** fader travel (the slot lengths are measured instead), cable length, and what the black post between the RCA jacks is for.
- **Blocked or walled** (one plain load each in the download run, then stopped): Sweetwater, B&H, Adorama, Juno, Bax, Music Store, eBay, Best Buy, Walmart, Musician's Friend, Full Compass, the maker's support and shop pages, Thingiverse, CGTrader and TurboSquid.
- **Removed at Step 0** (2026-12-18): 16 files fetched past a block or with an unknown route, listed in `raw/NOT-FOUND.md`:
  - Reverb: 3 pages and 2 photos;
  - Digital DJ Tips: 1 headless page;
  - Amazon: 1 page and 9 photos.

  None of them was a source of a value, a camera or a comparison.
- **Estimates only:**
  - heights of the 25 keys, 10 LEDs and 2 knobs;
  - the corner radius;
  - the cable path;
  - lit colours, which the software sets.
- **Published numbers that disagree** (all recorded side by side in dossier.json):
  - **Height:** 49 mm everywhere. Measured on the square-on front image (21.15 px/mm):
    - top face 26.7 mm above the desk;
    - browse encoder top about 43.7 mm;
    - highest point about 44.6 mm.

    Nothing on the unit reaches 49 mm.
  - **Depth:** 195 mm (maker and most retailers) and 196 mm (Newegg). Measured:
    - base 193.8 mm on the drawing;
    - base 193.7 mm on the underside photo;
    - top face 189.7 mm.
  - **Weight:** 0.9 kg (maker) against 1.298 kg (MediaMarkt), which is probably the boxed weight.
  - **Jog:** 90 mm (third parties) against 88.7 mm at the cone base and 78.1 mm at the top edge, as measured.

## Checks
- **Measuring source:** `raw/diagrams/extracted_serato-dj-lite-qsg_p3_top-render_1900x1225.png`.
  - Despite its file name, it is an orthographic line drawing, not a perspective render.
  - Scale: the base outline is 1898.5 px = 320 mm, which gives 5.931 px/mm.
  - Control positions were found as blobs and outlines (`tools/measure_qsg.py`, `tools/qsg_components.py`, `work/qsg_px.json`).
- **Scale checks:**
  - **Depth:** 193.8 mm on the drawing against 195 mm published (−0.6 %) and 196 mm (−1.1 %). An independent check on the underside photo (Thomann 18247756) gives 193.7 mm.
  - **Aspect against the partner's top render** (1800 x 1200): 1.671 on the render against 1.674 on the drawing (0.2 %). So x and y share one scale.
  - **Jog cone base:** 88.7 mm on the drawing and 88.6 mm on the render, against 90 mm published by third parties (−1.4 %).
  - **Pads:** 21.1 mm square at 24.6 mm pitch. Deck spacing divided by pad pitch is 8.59 on the drawing and 8.63 ± 0.03 on six other top views.
  - **Left deck:** the distance from the left edge to pad 1 is 40.0–40.2 mm on the render and on three real top photos, against 40.8 mm on the drawing. The right deck agrees within 0.25 mm, so the left deck was moved 0.7 mm left.
- **Heights:** taken from the square-on maker front and rear images (8940 px, 21.15 px/mm), good to about ±0.5 mm.
  - top face 26.7 mm above the desk; feet 2.1 mm;
  - above the top face: browse encoder 17.0 mm, knobs 14.4–15.7, crossfader cap 14.5, channel caps 13.0, tempo caps 11.2, jogs 11.1.
- **Overlays** (`verification/`): the layout is drawn back over the measuring drawing, the partner's top render and the maker top image (img1). All three sit on the controls.
- **Solved cameras** (`tools/solve_camera.py`; queries in `work/cameras.jsonl`):

  | camera | image | points | reprojection |
  |---|---|---|---|
  | maker top | `photos-official/hercules_img1.jpg` (1500 x 1000) | 14 | 0.95 px (about 0.34 mm) |
  | maker 3/4 | `hercules_img3.jpg`, scaled to 1600 x 974 | 13 | 1.82 px |
  | real 3/4 | `photos-retailer/thomann_566510_18352303.jpg` (800 x 597, unpowered real unit) | 12 | 0.91 px |

  - In the maker 3/4 solve, two blobs first labelled SYNC were CUE, and the lit key frames biased the blob centres. Dropping them took the error from 10.98 px to 1.82 px.
  - In all three views the jog markers project 1.5–2.6 px low, which hints that the jog top is about 1 mm higher than the 11.1 mm measured. The model keeps the measured value.

## 3D model (model/)
Built with the shared engine from dossier.json, plus `model/extra.js`. No downloaded model was used and no logos are drawn.
- **Renders** (`model/renders/`): top, front, rear, left, right, hero, and close-ups of the jog, pads and mixer, plus a render from each solved camera.
- **Comparisons** (`model/comparisons/`): side-by-side and 50/50 overlays for all three cameras. The best top is `overlay-cam-maker-top.jpg`; the best 3/4 is `compare-cam-maker-34.jpg`.

`extra.js` adds what the engine cannot draw yet:
- **Shell:** the body walls lean out toward the desk, and the top edge is chamfered. The engine's walls can only lean in, so the shell is lofted in `extra.js` and the top sheet is given a chamfered rim.
- **Front and rear faces:** items placed on the leaning walls: the headphone jack icon, panel joints, the rear well, the MASTER / R / L legends, the RCA colour rings, the post, the USB boot, and the braided cable with its ferrite bead.
- **Jogs:** a twisted 24-facet cone band, a light ring, the groove band and the centre marker.
- **Browse encoder:** a chrome collar and a lit ring.
- **Knobs:** a chrome top bevel and grooved tops on the filter knobs.
- **Lights and keys:** triangle-shaped Beatmatch Guide LEDs, pad numbers, the corner triangles on keys, the LOOP key's lit ring, and the list icon on the assist key.

## Still different
- **Lit vs unpowered:** the model shows the lit look of the maker renders: pink-red pads, coloured key frames and a lavender browse ring. The real unpowered unit has light grey pads and unlit keys, and the browse ring changes colour in use.
- **Key colours:** the model follows the partner render, which shows the HOT CUE, STEMS, assist and Beatmatch Guide keys silver / white. The maker's DJUCED images show them blue.
- **Fader caps:** the real channel and crossfader caps flare and slant, and the tempo caps are concave. The engine draws straight boxes.
- **Sculpted recesses:** the shallow recesses along the lower front face and both ends are not modelled. The joint lines are drawn.
- **Logos:** the maker and partner logos on the top, front and ends are `brand_mark` zones and are left out on purpose.
- **Estimates:** the cable path is estimated, and the cable is drawn as a red tube with a braid texture. The heights of the keys, the LEDs and two knobs are also estimates.
- **Overall height:** 44.6 mm measured against 49 mm published. The jog may be about 1 mm taller (see Checks).

## For the other devices
- A partner quick-start guide can hold a cleaner orthographic drawing than the maker manual. Check whether a raster called a "render" is really a line drawing, and check one deck against real photos: here the two decks were not mirror copies to the drawing's accuracy.
- An underside photo can hide in a retailer gallery, even when the download notes say none exists (Thomann image 18247756 here).
- On lit maker renders, lit key frames pull blob centres off. Label camera points on outlines or unlit details.
