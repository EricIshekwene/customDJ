# How a packet is measured

Install `requirements.txt` in its own Python environment. `$K` is `python3 -I` with this folder, `$R` the private raw folder of the
device, outside git. Set `RAW` to `$R`, or `RAW_ROOT` to the folder above it, before you run a `packet.py`.

`K="python3 -I <kit>"`, `R=<private raw folder of the device>`, packet folder
`<packet>/`. Every tool prints its use when called without arguments.

### 1. Find everything (about a third of the effort)

Search the web (WebSearch) for the model with: manual pdf, service manual, exploded view, parts list, dimensions, review, unboxing,
teardown or repair, spare knob / fader cap / pads, used for sale, decksaver or skin. Then collect, in this order:

- **Manual** (all languages and the quick start): it often has drawings that are true to scale. `$K/fetch.py get $R manual <url>`.
- **Maker pictures**: product page in every colour, launch news page (often 3,500 px, far larger than the product page), support
  page, archive page. `$K/fetch.py pics $R <page url>` lists the picture links on a page, `get $R photo <urls> --page <page>` saves.
- **Straight-on pictures**: `https://serato.com/dj/hardware/<slug>` and
  `https://virtualdj.com/manuals/hardware/<maker>/<model>/layout.html` (also /layout/deck.html, mixer.html, frontrear.html).
  Pioneer DJ and AlphaTheta: `$K/fetch.py diagram $R <model>` gets the maker's own one out of the rekordbox hardware diagram (49 units, up to 5,500 px, without the numbers).
  A photo under the labels of any other PDF: `$K/vec.py pictures <pdf> <page> <out.jpg>`.
- **Thomann** (open site) has its own studio photos of most units it sells or sold, often every side **including the bottom**, and since 21:02 UTC at
  **3,000 to 5,500 px**: good enough to measure from. Search `thomann <model>`; the product page is worth one of your WebFetch calls ("list every
  product picture URL exactly as written"). Give the links to `fetch.py get`: it takes the 3,000 px original by itself. You already have 800 px copies?
  `$K/fetch.py bigger $R` fetches the big one of each, labels kept. If Thomann shows a bot check, stop there for good.
- **Search and used units with one command each (new, 22:00 UTC).** `$K/fetch.py search <model>` asks 17 shops, second-hand shops, magazines and archives with their own
  search page, in 5 seconds, and lists the pages about your device. It costs no WebSearch call: all groups share one limit there, and when WebSearch answers
  "rate limited", wait a few minutes instead of asking again and again. `$K/fetch.py used $R <model>` fetches the photos of a used unit: often 10 to 20 per listing,
  1,280 to 1,600 px, **front, rear, both ends, straight from below, close-ups, accessories, box**. Look at them (`pic.py sheet`), label them, and measure the underside
  and the ends from them. A side is missing? Take another listing: `$K/fetch.py used $R <listing address>`. Try spellings: `DDJ-SB3`, `DDJSB3`.
- **Used units** show the ends, the bottom, screws and wear. Yahoo Auctions Japan answers our tool as well: `$K/fetch.py pics $R
  "https://auctions.yahoo.co.jp/jp/auction/<number>"` lists the 5 to 20 photos of a listing, `https://auctions.yahoo.co.jp/search/search?p=<model>` finds
  listings. One search and three listings per device, a few seconds apart, and stop when it says 表示できません. The pages of eBay and Reverb turn the
  tool away, but their pictures can be fetched (i.ebayimg.com, rvb-img.reverb.com): take picture links from a web search.
- **Real photos**: reviews, shops, teardown and repair threads, used listings (these show the bottom, the ends and wear), FCC
  filings (fccid.io: inside and outside photos of anything with radio).
- **Exploded view and every piece on its own**: `$K/fetch.py spares <id>` prints the maker's exploded view with the parts list (39 devices) and the
  picture and part number of every spare on sale (73 units). Sister units help too: `spares ddj-s` shows all of them. Start from the exploded view: it
  is the list of pieces and the build order. `SPARES.md` has the other shops. Add each picture with `P.spare`.
- **The underside** gets its own look: feet, screws, vents, label, and whether the bottom is a plate of its own. One photo from below is enough:
  `$K/pic.py straight` with the four corners of the flat underside, then `$K/pic.py grid ... --mirror`; or solve a camera and use `$K/pic.py wall ...
  --face bottom`, which shows unit coordinates on the grid. A separate bottom plate: `bottom_opening_w` and `bottom_opening_d` in `dims` of the case
  open the case from below, and the plate is a piece of its own (worked example: `pioneer-dj-ddj-sb3`).
- A page or picture on a site that turns us away: save only the link, `$K/fetch.py found $R <picture or page url> --page <page where you saw it>
  --view <v> --real yes|no|unknown --shows "..."`. See "Open sites and WebFetch" above.

Look at the pictures (put several on one sheet), then label them:
`$K/fetch.py label $R <part of file name> --view top|front|rear|left|right|bottom|angle|detail|inside --real yes|no --shows "..."`.
Aim: every view covered or named as missing, one close picture of every different piece, 30 or more links for a well-known unit.

### 2. Pick the best source for each number

| rank | source | good for | typical error |
| --- | --- | --- | --- |
| 1 | maker CAD or dimension drawing (AlphaTheta "dimension", "precautions", "addendum" pdfs; Neutrik etc.) | everything on it | 0.1 mm |
| 2 | vector drawings in the manual: top view for x and y, front and rear views for heights and side outlines | x, y, z, profiles | 0.1 to 0.3 mm |
| 3 | straight-on maker picture | x, y, sizes, colours; a straight rear or front render gives heights too | 0.1 to 0.3 mm place, 0.4 mm size |
| 4 | angled picture with a solved camera | heights, and the proof that all of it is right | 0.2 to 0.4 mm |
| 5 | service manual | the list of pieces, part numbers, how it goes together | names, not sizes |
| 6 | spare part shops, `standard-parts.json` (138 sockets, screws, switches, LEDs with sizes) | single pieces | 0.1 to 0.5 mm |
| 7 | your estimate, with the reason | hidden things such as wall thickness | say it |

Manual drawings are simplified. Take places, sizes and side outlines from them; take **counts, shapes, colours, printing and small screws from
pictures**. When two sources disagree: a front or rear drawing is usually drawn larger than the top view, so trust it more for the same width.

### 3. Read x, y and z

**With vector drawings:** `$K/vec.py views $R/manual/x.pdf <page>` finds the drawings on a page;
`$K/vec.py read $R/manual/x.pdf <page> $R/work/top.json --clip x0,y0,x1,y1 --width-mm 482.6` turns one into shapes in mm (front and
rear: add `--origin-bottom`, rear also `--mirror`, `--z0 <foot height>` when the outline stops above the feet);
`$K/vec.py show $R/work/top.json $R/work/top.png --box x0,y0,x1,y1 --ids` draws them with their ids. A drawing is usable when its width
and depth agree with the published size within 1 %. Many guides squeeze a drawing in one direction by 0.5 to 1.9 %: add `--round`, which
measures it on the drawn circles and corrects it. A key often has two outlines: the outer one is the opening, the inner one is the
key, sometimes only its printed top. In front views the first row hides what is behind it.

**With pictures only:** `$K/camera.py box <picture>` finds the outline of a clean straight-on picture;
`$K/pic.py straight` lays the face flat to the published size (also from four corners of a slightly tilted photo);
`$K/pic.py grid` shows a close-up with a mm ruler; write rough guesses for all pieces to a json file;
`$K/pic.py snap` moves them onto the real edges and prints which other edges are near. Look at its overlay: rings, bevels and glossy
keys have several edges, choose the right one. Same for the front and rear face with `--up <foot height>` and `--mirror`.
Take the place of a knob from its base ring, not from its cap.

### 4. Write the packet

Copy `template_packet.py` to `<packet>/tools/packet.py` and fill it in (example with all details:
`packets/pioneer-dj-ddj-sb3/tools/packet.py`). Run it with `python3 tools/packet.py`.
- `SHAPES.md` lists every word for shapes, places and printing. A piece is only finished when its real shape is
  described there: a headshell, an arm bracket or a hinge out of `solids`, never a plain box in its place.
- Declare **every different physical piece once** with `P.part`: case halves, top plate, end cheeks, feet, visible screws, every kind of
  knob, key, pad, cap, jog parts (rim, plate, ring, display), lens, grille, socket, handle, tonearm parts. Each needs size, dims,
  material, colour (hex read off a picture), finish, light, motion, build steps, and at least two online references that show it.
- `P.spare(piece, number, picture, page, shows)` adds a spare part shop's picture and the maker's part number to a piece (`SPARES.md`). The same
  number in two units is the same piece, so Codex models it once.
- A round piece needs its side outline (`profile`), a cap or case its front outline. Give the depth of openings where it can be seen.
- An outline must span the whole piece, bottom to top; the checker fails it otherwise. **Its heights count from the level the piece stands
  on** (0 = the top face for a knob, key, cap or jog). Only the case outline counts from the desk, with x from the left edge.
- The size of a socket is the socket itself; the hole, recess or ring round it goes in `recess_dia` or `dims`. Nothing on a wall may touch.
- A screw, or any `P.place` piece that does not point up, needs `face='rear'` (front, left, right, bottom).
- A panel that slopes (higher at the back than at the front, or in steps): write `P.slope([(y, height), ...], 'SRC')` before `P.body`. Every place is
  then given flat on the panel and the kit works out the height. Read the slope from a side picture or a side drawing.
- A raised screen, display housing or bay that leans by itself: `P.plane('screen', ...)` once, then `on='screen'` with every key, glass, screw and print on it
  (`SHAPES.md`, "Faces that lean by themselves"). Its prints and keys then lie on that face in the Blender check too.
- A panel, grille or cheek that fills a whole wall is a case piece: `P.place(..., face='left')`, never `P.put`. The studio refuses controls that
  come closer than 2.5 mm to the end of a wall.
- Words on two lines are one label (`TRACK` over `MIX`): two `P.text` lines with the control's own label are joined by the kit.
- A top plate that is let into the case: give the plate its real size, and the case `pocket_w`, `pocket_d`, `pocket_depth` and the dark gap.
- A jog that stands in a hole of the cover needs `opening_dia` in its `dims`. Say for every wall panel whether it is raised or sunk.
- Say how a lit key looks when it is off (often light grey or clear) as well as its light.
- Place all of them: `P.put` for controls and sockets, `P.place` for case pieces (z = their lowest point). Every fader needs its `slot`, every key and knob
  hole its `opening_w`/`opening_d` or `opening_dia` in `dims`: the cover is cut from these. Then the printing (`P.text`, `P.print`) with its
  place and letter height, on **every side**: front and rear words too (the checker lists labels that have no place).
- `look` words that Codex's factory understands: `device-dossiers/engine/README.md`. Good twins to copy from:
  the 85 measured devices in `device-dossiers/`.
- A variant: copy the sibling's `packet.py`, change what differs, and prove on its own pictures that the rest is the same.

### 5. Prove it

- `$K/camera.py flat <packet> <straight-on> <box> $R/work/flat.json --overlay $R/overlays/flat.jpg` lays your layout on the picture.
- `$K/camera.py solve <packet> <straight-on> <box> <angled> $R/work/cam-hero.json --overlay $R/overlays/hero.jpg` finds the camera of an
  angled picture by itself (it needs a straight-on and an angled picture of the same look). If it cannot, mark 8 or more points by hand
  with `P.camera`. Want a test error under 0.5 mm, on three pictures if there are three.
- `$K/zoom.py <packet> <angled> $R/work/cam-hero.json out.jpg --at x,y --span 25 --sweep key_play=0.3,0.6,0.9,1.2` shows one piece at several
  heights side by side. Do this for **every kind of key, cap and knob**: in the example it corrected seven heights by up to 1.3 mm.
- Lay a straight front or rear picture flat (`pic.py straight`, then `grid --up <foot height> --mirror`) and **read every height again
  from it**: knobs, jog, caps, keys, feet. Then draw the packet on the flat pictures (`pic.py show`, top, front and rear, span 120, every part of
  the panel): each thing on the picture without a line round it is missing from the packet. This is how the last errors were found on the SB3. Look for pieces the drawing leaves out (screws, wells between keys, feet shape).
- `$K/pic.py wall <packet> <angled> $R/work/cam-hero.json $R/work/wall-front.png --face front|rear|left|right` lays any side flat from an angled
  picture with a solved camera (5 to 12 px per mm). Then `grid` and `show` as usual. Use it for the front, both ends and the rear of every
  device: it finds front printing, end lettering, slots, sunk or raised panels, and sockets that the manual draws in the wrong place. Read
  a thing in two pictures: if it moves sideways between them, it stands out of the wall or lies behind it.
- **Build it.** `"$BP" <kit>/assemble.py <packet> $R/work/asm --camera auto --raw $R --overlay
  $R/overlays/assembly.jpg` puts the unit together in Blender from your two files alone (10 seconds) and lays it over the maker's picture:
  our unit, the picture, both mixed. Look at it. Everything that floats, overlaps, is missing, has the wrong colour or height is an error
  in the packet. Fix it and run it again until the mixed picture is sharp.
- **Two pictures at once.** With two solved cameras `$K/camera.py meet <packet> marks.json` turns the same mark in both pictures into x, y
  and z, without any drawing: printed letters and dots to 0.05 mm (`"spot": 7`), corners read by eye to 0.1 to 0.2 mm. `$K/camera.py look
  <packet> <camera.json> <picture> <x,y,z> out.jpg` enlarges a place with the picture's pixel numbers on it, to read the marks from. One
  picture and one known number (`"z": 87.0`, `"y": 352`, `"round": [x, y, r]`) work too. This is the way to every piece that the manual draws
  too simply or leaves out: hinges, brackets, arm rests, levers, raised marks. On the PLX-500 it also showed that the printed face lies
  0.5 mm lower than the rim that the side drawing shows. Do it first with ten printed letters spread over the panel: if they do not come
  out at the height of the top face, the camera or that height is wrong.
- Compare totals with published sizes: `P.check`, at least three.

### 6. Finish

`check_packet.py` must say OK (it also wants a reason in `P.gaps` for every side without a picture). Fix each WARN or answer it in `P.gaps`. Stop when the check passes, the overlays fit and a further search brings nothing new;
do not polish beyond the tolerance of the source.

## Turntables

Copy `packets/pioneer-dj-plx-500/tools/packet.py`. What was special there:
- Strobe dots: count them per row, write them as `dots` in the platter's profile (radius, count, size, lean of the edge), then
  `$K/camera.py dots` finds hundreds of them in any angled picture and solves its camera to 0.05 mm from six rough hand marks.
- The tonearm is about 25 pieces: height ring, base, bearing seat, bracket, gimbal, body, tube, lock nut, headshell, cartridge, stylus, screws,
  lead wires, rear shaft, weight, pressure ring, anti-skating dial, height lock, rest, clamp, lifter with its lever. Place each with `axis=` or
  `rot=`; the arm lies in its rest. Then name the studio's controls with `P.control_of`.
- Published numbers that must agree: effective length, overhang, platter diameter, total height with the cover closed.

## Where makers keep things

- **Pioneer DJ / AlphaTheta**: `www.pioneerdj.com/en/product/archive/`, `alphatheta.com/en/product/`, launch news on both sites (big pictures on
  `images.microcms-assets.io`). Manuals: `https://downloads.support.alphatheta.com/manuals/<dj-controllers|dj-mixers|dj-players|turntables|all-in-one-dj-systems>/<MODEL>/<MODEL>_<CODE>_manual.pdf`;
  the code is on the last page of any copy of the manual. Wrong names also answer 200, so check that you got a pdf. Service manual texts by
  model or RRV number.
- **Denon DJ, Numark, RANE, Akai, Stanton, SoundSwitch** (inMusic): pdfs on `cdn.inmusicbrands.com`, listed on each brand's downloads page.
  Old RANE units: `www.ranecommercial.com/legacy/olddj.html`.
- **Native Instruments**: product pages and `docs.native-instruments.com`. **Hercules**: `ts.hercules.com` has manuals and pictures.
- **Allen & Heath, Reloop, Roland, Technics, Korg, Behringer**: manuals on the maker's own site.
- Exploded views: `instrumentalparts.com/content/pdf/` (open). Single pieces, device by device: `SPARES.md`.
- **Behringer**: the product page has one picture per side (Top, Left, Right, Rear) on cdn-media.empowertribe.com. **Novation**: 2,400 px top,
  front, rear and bottom pictures on the product page (cdn11.bigcommerce.com). **Omnitronic**: `steinigke.de`, pictures up to 7,640 px. **Used
  units**: reverb.com (rvb-img.reverb.com) and ebay.com (i.ebayimg.com, `s-l1600.jpg` is the large size) show real wear, ends and bottoms.
  The picture hosts of eBay, Reverb and Yahoo Auctions Japan answer; the pages of eBay and Reverb do not.
  Try `fetch.py get` once; where a site refuses, the link is kept.
- These sites turn `fetch.py` away themselves: support.alphatheta.com, support.pioneerdj.com, elektrotanya.com,
  www.native-instruments.com, www.hercules.com, www.manualslib.com, manualzz.com. Keep the links and go on. `HOSTS.md` lists the good sites by kind.
