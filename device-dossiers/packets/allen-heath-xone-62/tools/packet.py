"""Allen & Heath Xone:62 packet: the revised model XONE2:62 (rotary master) in its dark slate finish. Run from the packet folder:
     /home/user/envs/measure/bin/python tools/packet.py
Needs the private raw folder /home/user/raw/allen-heath-xone-62/ (links and checksums are in sources.json).

Axes: x from the left side, y from the rear edge toward the player, z up from the desk.
Top: hole centres and sizes come from the vector lines of the maker's own dimension drawing (guide p.10, scaled on 320 and 358 mm), checked on
three photos from above that were laid flat (0.09 to 0.13 mm rms on 24 printed rings). Printing: the flat maker photo.
Rear: straight maker photo laid flat on the wall; eye 646 mm behind the wall, solved on 60 knob outlines. A second straight photo of a used unit
gives how far the sockets stand out. Front, end and heights: three angled photos, cameras solved on 163, 148 and 230 printed marks (median 0.08, 0.09 and 0.05 mm).
Knobs and caps are the pieces of the Xone:92; their outlines were laid over the Xone:62 photos before they were taken over."""

import os, sys, json, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "allen-heath-xone-62"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
RAW = str(P.raw)
WHITE, BLACK, INK, SLATE = "#eef0ee", "#17171a", "#101012", "#414d50"

# ---- 1. sources ---------------------------------------------------------------------------------------------------------------
AF = "audiofanzine_allen-heath-xone-62-"
P.source(
    "GUIDE", "1617.pdf", page=10, title="Xone:62 user guide AP4145 issue 5 (2004), p.10: size and weight", tag="pub", tol=0.5
)
P.source(
    "DRAW", "1617.pdf", page=10, title="User guide p.10: dimension drawing with all holes, vector lines", tag="drw", tol=0.15
)
P.source(
    "GTOP", "1617.pdf", page=6, title="User guide p.6: drawing of the top panel of the revised silver model", tag="drw", tol=0.5
)
P.source("GREAR", "1617.pdf", page=8, title="User guide: rear panel and connectors", tag="drw", tol=1.5)
P.source(
    "BROCH",
    "49-AllenHeathXone62Brochure.pdf",
    title="Brochure of the first model of 1999 (320 x 357 x 118 mm, 4 kg)",
    tag="pub",
    tol=0.5,
)
P.source("TOP", AF + "150213.jpg", title="Maker photo from straight above, 1500 px, lamps lit; laid flat", tag="photo", tol=0.15)
P.source(
    "REAR",
    "bigcommerce_xone62-connectors_2800_1__92104.1770798940.jpg",
    title="Maker photo of the rear, straight, 2373 px; laid flat",
    tag="photo",
    tol=0.25,
)
P.source(
    "HERO",
    "bigcommerce_xone62_3quarter_grey_2800_1__34743.1770798939.jpg",
    title="Maker photo from the front right, 2117 px; camera solved",
    tag="photo",
    tol=0.3,
)
P.source("U87", AF + "3150087.jpg", title="Used dark unit from the front right, 3264 px; camera solved", tag="photo", tol=0.4)
P.source("U88", AF + "3150088.jpg", title="Used dark unit from straight above, 3264 px; laid flat", tag="photo", tol=0.2)
P.source("U89", AF + "3150089.jpg", title="Used dark unit, rear, 3264 px, phono shorting caps fitted", tag="photo", tol=0.5)
P.source("U95", AF + "957711.jpg", title="Used dark unit from above, 2311 px; laid flat", tag="photo", tol=0.2)
P.source("U61", AF + "617701.jpg", title="Used dark unit with the crossfader plate taken off, lamps lit")
P.source(
    "FRONT",
    AF + "1860905.jpg",
    title="Maker photo from the front and above, 1500 px; camera solved, front wall laid flat",
    tag="photo",
    tol=0.3,
)
P.source("CLOUD", "cloudfront_allen-and-heath-xone62.jpg", title="Maker photo from the front right, 2800 px")
P.source("LEFT", AF + "old-design-781231.jpg", title="Dark unit on its box: left end with the maker's name and front wall")
P.source("BOX", AF + "5793906.jpg", title="Box label of a dark unit: XONE2:62, X262/X")
P.source(
    "BOT1",
    AF + "old-design-6831460.png",
    title="Underside of a revised silver unit: four feet, eight slots, press marks",
    tag="photo",
    tol=1.0,
)
P.source(
    "BOT2",
    AF + "old-design-6177775.jpg",
    title="Underside of the first stainless model: the same feet and slots",
    tag="photo",
    tol=1.0,
)
P.source("BOT3", AF + "3099651.jpg", title="Used dark unit: black underside with feet and slots at a flat angle, rear wall")
P.source("PGS", AF + "3099653.jpg", title="Used dark unit: front right corner with the crossfader maker's script")
P.source(
    "SREAR",
    "yimg_i-img1200x1200-17985063679232bl81u632041.jpg",
    title="Silver revised unit from above the rear: how far the sockets stand out",
    tag="photo",
    tol=1.0,
)
P.source("SREAR2", AF + "old-design-6831457.png", title="Silver revised unit, rear with phono shorting caps")
P.source(
    "SFRONT",
    "yimg_i-img1200x1200-17985063677760jjuz0v32041.jpg",
    title="Silver revised unit: front right corner, headphone socket close up",
)
P.source("END1", AF + "old-design-4730196.jpg", title="First model: left end, vents and a rack ear screw hole close up")
P.source("END2", AF + "old-design-6177784.jpg", title="First model: right end, vents and three screws")
P.source("OLD", AF + "6922630.jpg", title="First stainless model of 1999 from above, 5712 px")
P.source(
    "RF1",
    "refurbed_allen-and-heath-xone-62-368628-1796653204976150225.jpg",
    title="Used dark unit: master and fader caps from the side",
)
P.source(
    "RF2", "refurbed_allen-and-heath-xone-62-368628-1796653202039240690.jpg", title="Used dark unit: EQ knobs and keys close up"
)
P.source("CAPP", "bopdj_aj3503.jpg", title="Spare fader cap AJ3503 for Xone:62 and Xone:92")
P.source("PCB", "bopdj_002-686.jpg", title="Channel circuit board 002-686 of the Xone:62: pots, switches, fader sockets")
P.source(
    "X92",
    url="https://www.allen-heath.com/hardware/xone-series/xone92/",
    title="Xone:92 of the same maker: knobs, caps, sockets measured on close-ups (packet allen-heath-xone-92); shapes checked on Xone:62 photos",
    kind="page",
)
P.source(
    "SVC",
    url="https://www.manualslib.com/products/Allen-And-Heath-Xone-62-2927478.html",
    title="Service manual of the Xone:62 (link only, the site did not let us read it)",
    kind="page",
)
P.source(
    "ISO81",
    url="https://cdn.standards.iteh.ai/samples/56219/1ae60f07e2a24bb691e8e71ff0a064f4/ISO-14581-2013.pdf",
    title="ISO 14581: countersunk screw with six-lobed socket",
    kind="page",
)

RW = json.load(open(f"{RAW}/work/rearwords.json"))
TW = json.load(open(f"{RAW}/work/words.json"))

# ---- 2. body ----------------------------------------------------------------------------------------------------------------------
W = pub(320, "GUIDE", "width without rack ears", 0.5)
D = pub(358, "GUIDE", "depth", 0.5)
H = pub(105, "GUIDE", "height printed beside the end view: desk to plate top; 104.6 to 104.9 on the drawn lines", 0.4)
FOOT = drw(4.1, "DRAW", "foot under the pan, end view", 0.3)
PLATE = photo(1.5, "REAR", "edge of the top plate, 1.42 to 1.5; the same on the end view", 0.2)
P.identity = dict(
    brand="Allen & Heath",
    model="Xone:62",
    maker="Allen & Heath Limited",
    category="mixer",
    decks=4,
    mixer_channels=6,
    year_released=pub(2004, "GUIDE", "date of the guide that brings the revised model; the first Xone:62 is of 1999", 1),
    status="discontinued",
    naming='Show as "in the style of a 6-channel club mixer"; never as the maker\'s product.',
    colours=["dark slate (this packet)", "silver (first revised units)", "brushed stainless steel (1999)"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=photo(0.8, "REAR+HERO", "corner of the top plate", 0.4),
    published=dict(width_mm=W, depth_mm=D, height_mm=H, weight_kg=pub(5, "GUIDE", "unpacked", 0.5)),
    measured=dict(
        overall_height_mm=photo(123.5, "REAR+HERO", "tall knob 18.5 above the plate", 0.5),
        overall_depth_mm=photo(375.6, "REAR+U89", "with the earth posts, 17.6 behind the rear wall", 1.5),
        width_with_rack_ears_mm=pub(370, "GUIDE", "extra part", 0.5),
    ),
    feet=dict(count=4, dia_mm=20.1, centres_mm=[[49.8, 50.0], [270.8, 50.0], [49.8, 308.1], [270.8, 308.1]]),
    engine=dict(
        body_color="#1c1d1f", face_color="#1e1f21", top_color=SLATE, legend_color=WHITE, top_roughness=0.5, top_metalness=0.25
    ),
)
P.materials = [
    dict(
        part="top plate",
        material="steel sheet 1.5 mm",
        finish="dark slate powder coat with a fine metallic sparkle, satin; black fields and black dots first, white print over them",
        color=SLATE,
        src="HERO",
    ),
    dict(part="black fields", material="screen print", finish="gloss black", color=BLACK, src="HERO"),
    dict(
        part="pan",
        material="folded steel sheet",
        finish="black powder coat with a fine leather-like texture, satin",
        color="#1c1d1f",
        src="HERO",
    ),
]
P.specs = dict(
    power="100-240 V~, 47-63 Hz, 30 W",
    fuse="T500mA L 250V 20 mm",
    weight_kg=5,
    channels="2 mic/line + 4 stereo phono/line",
    crossfader="45 mm, Penny+Giles on production units",
    channel_faders="60 mm",
    unpacked="320 x 358 x 105 mm, 370 wide with rack ears",
)
P.io = [
    dict(panel="rear", what="input 3 to 6 PHONO and LINE, RCA pairs", count=8),
    dict(panel="rear", what="RECORD out, RCA pair", count=1),
    dict(panel="rear", what="MIX OUT, XLR male", count=2),
    dict(panel="rear", what="MONO, BOOTH, AUX out, 6.35 mm", count=5),
    dict(panel="rear", what="input 1 and 2 MIC, XLR female", count=2),
    dict(panel="rear", what="input 1 and 2 LINE, 6.35 mm", count=4),
    dict(panel="rear", what="earth post", count=2),
    dict(panel="rear", what="mains socket, fuse, power button", count=3),
    dict(panel="rear", what="USER opening for an extra 9-pin socket, closed", count=1),
    dict(panel="top", what="headphones 6.35 mm", count=1),
]
P.check("plate from drawing scale in x against its scale in y (mm per pt)", 0.39750, 0.39670, "DRAW", 0.5)
P.check("rear photo: pan bottom to plate top, scaled on the width", 100.75, 100.9, "DRAW", 0.6)
P.check("rack ear holes on the ends apart, front to rear (three holes, two steps)", 237.5, 237, "GUIDE", 0.6)
P.check(
    "channel fader screws apart, middle value of 18 readings on three flat photos (single readings 70.0 to 71.9)",
    71.06,
    71.16,
    "DRAW",
    0.6,
)
P.check(
    "outer screws of the crossfader plate apart, flat maker photo (88.15 and 88.75 on two used units)", 88.0, 88.0, "DRAW", 0.5
)
P.check("inner screws of the crossfader plate apart, flat maker photo against a used unit", 61.15, 61.15, "U88", 0.5)

# ---- 3. helpers ------------------------------------------------------------------------------------------------------------------------
c60 = lambda r, a0=0: [
    [round(r * math.cos(math.radians(60 * k + a0)), 3), round(r * math.sin(math.radians(60 * k + a0)), 3)] for k in range(6)
]
cc = lambda af: af / math.cos(math.radians(30)) / 2
ring = lambda r0, r1, z0, z1: [[r0, z0], [r1, z0], [r1, z1], [r0, z1], [r0, z0]]
circ = lambda dia, cx=0.0, cy=0.0, n=28: [
    [round(cx + dia / 2 * math.cos(2 * math.pi * i / n), 3), round(cy + dia / 2 * math.sin(2 * math.pi * i / n), 3)]
    for i in range(n)
]


def star(point, valley, n=60):
    f = lambda i: (point + valley) / 4 + (point - valley) / 4 * math.cos(6 * 2 * math.pi * i / n)
    return [[round(f(i) * math.cos(2 * math.pi * i / n), 3), round(f(i) * math.sin(2 * math.pi * i / n), 3)] for i in range(n)]


def turn(q, deg):
    a = math.radians(deg)
    return [round(q[0] * math.cos(a) - q[1] * math.sin(a), 3), round(q[0] * math.sin(a) + q[1] * math.cos(a), 3)]


def rrect(w, d, r, cx=0.0, cy=0.0, n=6):
    o = []
    for sx, sy, a in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)):
        for i in range(n + 1):
            t = math.radians(a + 90 * i / n)
            o.append([round(cx + sx * (w / 2 - r) + r * math.cos(t), 3), round(cy + sy * (d / 2 - r) + r * math.sin(t), 3)])
    return o


F2 = "outline laid over the two solved angled photos"
PROOF = "shape of the Xone:92 piece, laid over the Xone:62 photos: fits within 0.3"
cad = lambda v, t=0.15, n="centre of the drawn hole, checked on three flat photos": drw(round(v, 2), "DRAW", n, t)
C = lambda x, y: (cad(x), cad(y))
X6 = lambda x: [round(x + 35.0 * i, 2) for i in range(6)]

# ---- 4. case ------------------------------------------------------------------------------------------------------------------------
PANH = drw(99.1, "DRAW", "105 less the 4.1 foot, the 1.5 plate and a 0.3 joint", 0.3)
REAR = dict(  # u from the left as seen from behind (x = 320 - u), height above the desk
    mono=(110.55, 91.35),
    booth_l=(101.5, 75.8),
    booth_r=(101.5, 58.6),
    aux_l=(119.5, 75.6),
    aux_r=(119.5, 58.6),
    in2_l=(251.4, 32.4),
    in2_r=(251.4, 15.4),
    in1_l=(303.1, 32.3),
    in1_r=(303.1, 15.3),
    rec_l=(142.9, 88.4),
    rec_r=(142.9, 74.6),
    mix_r=(142.1, 23.1),
    mix_l=(176.5, 23.1),
    mic2=(227.4, 23.4),
    mic1=(279.6, 23.4),
    iec=(50.6, 21.2),
    fuse=(83.4, 29.7),
    power=(17.1, 19.9),
    earth_a=(203.5, 53.2),
    earth_b=(279.7, 53.1),
)
for n, u in ((6, 176.0), (5, 214.3), (4, 252.5), (3, 290.4)):
    for k, d in (("ph", 0), ("ln", 14.2)):
        REAR[f"{k}{n}_l"], REAR[f"{k}{n}_r"] = (round(u + d, 2), 88.4), (round(u + d, 2), 74.6)
U = lambda k: round(320 - REAR[k][0], 2)
V = lambda k: REAR[k][1]
hole = lambda dia, k: dict(cyl=[dia, 10], at=[round(U(k) - 160, 2), -174, round(V(k) - 4.1, 2)], axis=[0, -1, 0], cut=True)
CASE = [
    dict(inset=[[1.4, 0], [0.4, 0.4], [0, 1.4], [0, 99.1]], w=320, d=357.6, r=0.6),
    dict(box=[317.0, 354.6, 99], at=[0, 0, 1.5], cut=True),
]
CASE += [dict(box=[1.9, 400, 2.2], at=[x - 160, 0, 97.0], cut=True) for x in (13.9, 306.3)] + [
    dict(box=[400, 1.9, 2.2], at=[0, y - 179, 97.0], cut=True) for y in (19.0, 338.5)
]
VZ = (78.05, 68.05, 58.05, 48.05)
for z in VZ:
    CASE += [dict(box=[330, 40.1, 3.0], at=[0, 50.15 - 179, z - 1.5 - 4.1], cut=True)] + [
        dict(cyl=[3.0, 330], at=[-165, y - 179, z - 4.1], axis=[1, 0, 0], cut=True) for y in (30.1, 70.2)
    ]
CASE += [dict(cyl=[4.2, 330], at=[-165, y - 179, 87.1 - 4.1], axis=[1, 0, 0], cut=True) for y in (60.5, 179.0, 298.0)]
CASE += [
    dict(box=[3.6, 43.5, 6], at=[x - 160, 239 - 179, -2], r=1.75, cut=True)
    for x in (200.9, 210.9, 220.9, 230.9, 240.9, 250.9, 260.9, 270.9)
]
CASE += (
    [hole(11.0, k) for k in REAR if k[:2] in ("ph", "ln") or k.startswith("rec")]
    + [hole(9.2, k) for k in ("mono", "booth_l", "booth_r", "aux_l", "aux_r", "in1_l", "in1_r", "in2_l", "in2_r")]
    + [hole(22.0, k) for k in ("mix_l", "mix_r", "mic1", "mic2")]
    + [hole(12.6, "fuse"), hole(11.0, "power")]
)
CASE += [dict(box=[27.0, 12, 18.6], at=[U("iec") - 160, -176, round(V("iec") - 9.3 - 4.1, 2)], cut=True)]
DS = [[-10.0, 5.85], [10.0, 5.85], [8.35, -5.85], [-8.35, -5.85]]
CASE += [dict(pts=[[round(-x + 160 - 21.75, 2), round(z + 54.15 - 4.1, 2)] for x, z in DS], d=8, at=[0, -178, 0], cut=True)]
P.part(
    "case_pan",
    "Folded steel pan: bottom, front, rear and both ends",
    "chassis",
    dict(w=W, d=photo(357.6, "DRAW+HERO", "walls 0.2 inside the edge of the plate", 0.8), h=PANH),
    look=dict(type="chassis"),
    dims=dict(
        wall_t=est(1.5, "usual sheet of a mixer pan this size; not seen in section", 0.4),
        vent_len=drw(43.1, "DRAW", "end slots y 28.6 to 71.7", 0.3),
        vent_h=drw(3.0, "DRAW", "slot height", 0.2),
        vent_pitch=drw(10.0, "DRAW", "four slots, centres 78, 68, 58, 48 above the desk; the same on the solved photo", 0.2),
        end_hole_dia=drw(4.2, "DRAW", "threaded holes for the rack ears", 0.2),
        end_hole_z=drw(87.1, "DRAW", "86.1 to 87.0 on the solved photo", 0.5),
        bottom_slot_w=photo(3.6, "BOT1+BOT2", "eight slots", 0.5),
        bottom_slot_len=photo(43.5, "BOT2", "y 217 to 261", 1.0),
        bottom_slot_pitch=photo(10.0, "BOT2", "x 200.9 to 270.9", 0.3),
        relief_w=photo(1.9, "REAR", "notch in the top edge", 0.3),
        relief_h=photo(2.0, "REAR", "notch in the top edge", 0.3),
        gap_under_plate=photo(0.3, "REAR", "at the corners; a darker 0.6 line between the notches", 0.2),
        corner_seam_w=photo(1.0, "HERO", "dark gap behind the edge of the front wall at each upright corner", 0.4),
        user_opening_w=photo(20.0, "REAR", "upper side of the opening for a 9-pin socket", 0.3),
        user_opening_h=photo(11.7, "REAR", "its height", 0.3),
    ),
    profile=dict(
        kind="folded sheet",
        solids=CASE,
        base="bottom of the pan, 4.1 mm above the desk; x and y from the middle",
        c="photo",
        src="REAR+HERO+DRAW+BOT2",
        tol=0.4,
    ),
    material="folded steel sheet",
    colour="#1c1d1f",
    finish="black powder coat with a fine leather-like texture, satin",
    detail=[
        "Both ends carry four round-ended vent slots near the rear and three threaded holes in a row for rack ears.",
        "The front and rear wall run over the full width; behind their edge an upright seam about 1 mm wide separates them from the ends. The lower corners of these walls are nibbled 2 x 0.6 mm for the bend.",
        "The top edge is folded inward between two small notches on every wall.",
        "One field of eight round-ended slots in the bottom, on the right half of the unit.",
        "On the photographed silver unit press marks show through the paint of the bottom: two hexagons at about x 130, y 53 and x 128, y 180, two rings at x 96, y 83 and 100; the first model has other ones.",
    ],
    refs=[
        ("DRAW", "end view: feet, slots, holes"),
        ("REAR", "rear wall straight on"),
        ("HERO", "front wall and right end, laid flat with the solved camera"),
        ("FRONT", "front wall laid flat: notches and print agree within 0.4 mm"),
        ("LEFT", "left end of a dark unit"),
        ("BOT1", "underside of a revised unit"),
        ("BOT2", "underside of the first model, the same feet and slots"),
        ("BOT3", "underside of a dark unit at a flat angle"),
        ("END2", "right end with vents and holes"),
        ("END1", "slot ends close up"),
    ],
    build=[
        "Fold a pan 320 x 357.6 x 99.1 with a 1.4 mm outer bend at the bottom.",
        "Cut the four slots and three holes of each end.",
        "Cut the eight bottom slots.",
        "Cut the notches of the top edge and the upright seams of the corners.",
        "Cut the holes of the rear sockets (assembly.json has the centres).",
    ],
    unknown=[
        "sheet thickness",
        "inner flanges and standoffs",
        "press marks on the underside of a dark unit: it was seen only at a flat angle",
    ],
)
P.part(
    "top_cover",
    "Top plate (faceplate)",
    "plate",
    dict(w=W, d=D, h=PLATE),
    look=dict(type="plate"),
    dims=dict(corner_r=photo(0.8, "REAR+HERO", "corner and upper edge softly rounded", 0.4)),
    material="steel sheet, 1.5 mm",
    colour=SLATE,
    finish="dark slate powder coat with fine metallic sparkle, satin; white print, gloss black fields, black dot fields",
    detail=[
        "One flat plate, flush with the pan on all sides.",
        "Held by eight countersunk screws.",
        "The black fields and the black dots are printed, they are no holes: the hole drawing shows none there.",
    ],
    refs=[
        ("DRAW", "outline and every opening"),
        ("TOP", "print"),
        ("HERO", "sparkle of the paint, edge"),
        ("U88", "a used unit from above"),
        ("U95", "a second used unit"),
    ],
    build=[
        "Flat plate 320 x 358 x 1.5.",
        "Cut every opening from assembly.json.",
        "Countersink the screw holes.",
        "Print the black fields first, then the dots, then the white.",
    ],
    unknown=["exact paint code"],
)
XPX = [98.49, 111.9, 173.1, 186.49]
P.part(
    "xfader_plate",
    "Crossfader plate, let into the top plate",
    "panel",
    dict(
        w=photo(95.5, "TOP", "plate in its 96.0 opening", 0.2),
        d=photo(20.5, "TOP", "plate in its 21.0 opening", 0.2),
        h=est(1.5, "same sheet as the top plate", 0.4),
    ),
    look=dict(type="plate"),
    dims=dict(
        opening_w=drw(96.0, "DRAW", "opening x 94.57 to 190.57", 0.15),
        opening_d=drw(21.0, "DRAW", "opening y 324.7 to 345.75", 0.15),
        slot_len=photo(52.6, "TOP+U88", "x 116.4 to 169", 0.4),
        slot_w=photo(3.0, "TOP", "y 333.7 to 336.7", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=rrect(95.5, 20.5, 0.5),
                holes=[rrect(52.6, 3.0, 0.4, 142.7 - 142.57, 0.0)] + [circ(5.7, x - 142.57, 0.0) for x in XPX],
                h=1.5,
            )
        ],
        base="its underside; its face lies level with the top plate",
        c="photo",
        src="TOP",
        tol=0.2,
    ),
    material="steel sheet",
    colour=SLATE,
    finish="same slate paint as the top plate",
    detail=["Its own small plate with four screws: the outer two hold the plate, the inner two the crossfader."],
    refs=[
        ("DRAW", "opening and outer screws"),
        ("TOP", "slot and inner screws"),
        ("HERO", "hairline round it"),
        ("U61", "the opening with the plate taken off"),
        ("U87", "bright screws on a used unit"),
    ],
    build=["Plate 95.5 x 20.5 x 1.5 in an opening 0.25 wider all round.", "Slot 52.6 x 3.0 and four countersunk holes."],
    unknown=["how it is held from below"],
)
P.part(
    "foot",
    "Round rubber foot with a glossy rivet",
    "foot",
    dict(dia=drw(20.1, "DRAW", "end view; 20 to 21 from below", 0.4), h=FOOT),
    look=dict(type="foot"),
    dims=dict(rivet_dia=photo(6.6, "BOT2", "glossy black disc in the middle", 0.8)),
    profile=dict(
        kind="revolve",
        rz=[[0, 1.2], [3.2, 1.2], [3.4, 0.3], [5.2, 0], [8.0, 0], [9.0, 0.5], [9.7, 1.6], [10.05, 3.0], [10.05, 4.1]],
        base="desk",
        c="photo",
        src="BOT1+DRAW",
        tol=0.5,
    ),
    material="rubber",
    colour="#101011",
    finish="matt, two fine rings, glossy rivet",
    refs=[
        ("BOT1", "four feet of a revised unit"),
        ("BOT2", "the same feet on the first model"),
        ("DRAW", "height, width and place front to rear"),
    ],
    detail=["Two fine rings run round the glossy rivet."],
    build=["Turn the outline.", "Set a glossy disc in the middle."],
    unknown=["exact step heights"],
)
P.part(
    "user_blank",
    "Blank plate behind the USER opening",
    "plate",
    dict(
        w=photo(24.0, "REAR", "seen part 20; edge hidden", 3),
        hgt=est(15.0, "edge hidden behind the wall", 3),
        protrude=est(0.4, "thin sheet, about 1.5 behind the face of the wall", 0.3),
    ),
    look=dict(type="label"),
    material="light plastic or painted sheet",
    colour="#dfe4e6",
    finish="matt, translucent white",
    profile=dict(
        kind="solids", solids=[dict(box=[24.0, 15.0, 0.4], at=[0, 0, -2.0])], base="rear wall", c="photo", src="REAR", tol=0.6
    ),
    refs=[("REAR", "straight on"), ("U89", "the same on a used unit"), ("GREAR", "the 9-pin socket that can sit here")],
    detail=["Closes the opening of the optional 9-pin socket."],
    build=["Thin light sheet behind the opening."],
    unknown=["true size behind the wall"],
)


# ---- 5. screws and nuts ----------------------------------------------------------------------------------------------------------------
def csk(id, name, sink, head, h, sock, refs, **kw):
    s = float(sock)
    P.part(
        id,
        name,
        "screw",
        dict(dia=head, h=h),
        look=dict(type="screw"),
        dims=dict(
            opening_dia=sink,
            torx_point_to_point=sock,
            sunk_below_plate=est(0.2, "bright rim of the countersink round the head", 0.2),
        ),
        profile=dict(
            kind="revolve",
            rz=[[float(head) / 4, 0], [float(head) / 2, round(float(h) - 0.35, 2)], [float(head) / 2, float(h)], [0, float(h)]],
            solids=[
                dict(rz=[[float(head) / 4, 0], [float(head) / 2, float(h) - 0.35], [float(head) / 2, float(h)], [0, float(h)]]),
                dict(xy=star(s, s * 0.72), h=2, at=[0, 0, float(h) - 0.8], cut=True),
            ],
            base="lowest point of the head",
            c="photo",
            src="TOP",
            tol=0.2,
        ),
        material="steel",
        refs=refs,
        build=["Turn the head.", "Cut the socket 0.8 deep."],
        detail=["Head in a countersink whose rim shines."],
        **kw,
    )


SCR = dict(colour="#2a2a2c", finish="black on the maker's photo; used units show bright zinc or bare steel on some of them")
csk(
    "plate_screw",
    "Countersunk screw of the top plate and the meter windows",
    drw(6.4, "DRAW", "countersink", 0.15),
    photo(5.7, "TOP+U88", "head in its countersink", 0.3),
    est(1.6, "M3 countersunk head", 0.2),
    photo(2.8, "TOP+HERO", "six-lobed socket seen close up", 0.4),
    [
        ("TOP", "sixteen heads"),
        ("HERO", "six-lobed socket close up"),
        ("U88", "bright heads on a used unit"),
        ("DRAW", "circles 6.4 and 3.5"),
        ("ISO81", "head sizes"),
    ],
    standard="screw_countersunk_torx",
    **SCR,
)
csk(
    "fader_screw",
    "Small countersunk screw of the channel faders",
    drw(4.5, "DRAW", "countersink", 0.15),
    photo(3.9, "TOP+U88", "head in its countersink", 0.3),
    est(1.2, "M2.5 or smaller countersunk head", 0.3),
    est(1.9, "socket of a head this size", 0.4),
    [
        ("TOP", "twelve heads"),
        ("U88", "bright head at the rear end of the slots"),
        ("U87", "close up"),
        ("DRAW", "circles 4.5 and 2.4"),
    ],
    unknown=["thread size"],
    **SCR,
)
csk(
    "xfader_screw",
    "Countersunk screw of the crossfader plate",
    photo(6.0, "TOP+HERO", "countersink", 0.3),
    photo(5.4, "HERO+U87", "head", 0.3),
    est(1.4, "M3 countersunk head", 0.3),
    photo(2.8, "HERO", "socket", 0.4),
    [("TOP", "four heads"), ("HERO", "close up"), ("U87", "bright cross-slot heads on a used unit"), ("DRAW", "outer holes 3.0")],
    standard="screw_countersunk_torx",
    unknown=["a used unit has cross-slot heads here"],
    **SCR,
)
PNH = [[2.6, 0], [2.6, 1.2], [2.05, 1.8], [1.1, 2.15], [0, 2.2]]


def pan(id, name, colour, finish, refs):
    P.part(
        id,
        name,
        "screw",
        dict(dia=photo(5.2, "REAR", "heads 5.0 to 5.4", 0.3), h=est(2.2, "M3 pan head", 0.3)),
        look=dict(type="screw"),
        dims=dict(torx_point_to_point=est(2.8, "T10", 0.2)),
        profile=dict(
            kind="revolve",
            rz=PNH,
            solids=[dict(rz=PNH), dict(xy=star(2.8, 2.0), h=3, at=[0, 0, 1.2], cut=True)],
            base="rear wall",
            c="photo",
            src="REAR",
            tol=0.2,
        ),
        standard="screw_pan_torx",
        material="steel",
        colour=colour,
        finish=finish,
        refs=refs,
        detail=["Six-lobed socket."],
        build=["Turn the head, cut the socket."],
    )


pan(
    "socket_screw",
    "Pan head Torx screw of the rear sockets",
    "#1a1a1c",
    "black",
    [("REAR", "nineteen heads"), ("U89", "the same on a used unit"), ("SREAR", "from above")],
)
pan(
    "user_screw",
    "Bright screw post beside the USER opening",
    "#b9b6ae",
    "bright zinc",
    [("REAR", "two heads"), ("U89", "the same on a used unit"), ("GREAR", "hexagon posts when the socket is fitted")],
)
P.part(
    "pot_nut",
    "Hexagon nut of the potentiometers",
    "ring",
    dict(
        dia=est(12.7, "11 across flats as on the Xone:92; only its edge is seen here", 0.5),
        h=photo(2.2, "HERO+U87", "bright edge under the tall knobs", 0.5),
    ),
    look=dict(type="ring"),
    dims=dict(af=est(11.0, "nut of the Xone:92", 0.5)),
    profile=dict(
        kind="solids",
        solids=[dict(xy=c60(cc(11.0)), h=2.2, holes=[circ(7.0)])],
        base="top plate",
        c="photo",
        src="HERO+X92",
        tol=0.5,
    ),
    standard="pot_nut_m7_af11",
    material="steel",
    colour="#3a3a3c",
    finish="dark, polished edges that shine",
    refs=[("HERO", "bright edges under MASTER, BOOTH and AUX"), ("U87", "under AUX"), ("X92", "nut measured close up")],
    detail=["Shows as a dark hexagon with bright edges under every tall knob; the wide knobs hide it."],
    build=["Hexagon 11 across flats, 2.2 high, small chamfer."],
    unknown=["washer under it"],
)

# ---- 6. knobs --------------------------------------------------------------------------------------------------------------------------
KT = [
    [5.9, 2.4],
    [6.3, 2.6],
    [6.28, 3.1],
    [6.05, 3.7],
    [5.65, 4.3],
    [5.42, 4.7],
    [5.36, 6.0],
    [5.2, 11.0],
    [5.06, 16.4],
    [4.95, 17.3],
    [4.6, 17.95],
    [3.4, 18.35],
    [0, 18.5],
]
KW = [
    [7.6, 1.4],
    [7.95, 1.6],
    [7.9, 2.6],
    [7.7, 3.9],
    [7.1, 4.8],
    [6.15, 5.6],
    [6.05, 6.0],
    [5.85, 10.0],
    [5.62, 14.0],
    [5.45, 14.6],
    [5.0, 15.05],
    [3.4, 15.3],
    [0, 15.4],
]


def knob(id, name, rz, r_mid, z0, z1, top, skirt, refs, **kw):
    S = [dict(rz=rz)]
    for a in (60, 120, 180, 240, 300):
        x, y = turn([0, -r_mid - 0.32], a)
        S.append(dict(cyl=[1.45, z1 - z0], at=[x, y, z0], cut=True))
    r = rz[-3][0]
    S += [
        dict(box=[1.15, r + 0.4, 0.3], at=[0, -(r + 0.4) / 2 - 0.5, top - 0.35], r=0.5, colour=WHITE),
        dict(box=[1.15, 0.6, top - skirt - 0.7], at=[0, -r_mid + 0.1, skirt], colour=WHITE),
    ]
    P.part(
        id,
        name,
        "knob",
        dict(
            dia=photo(2 * max(q[0] for q in rz), "HERO+U87", PROOF, 0.3),
            h=photo(top, "REAR+HERO", "rear photo: rings and outlines of the rows behind each other; angled photo the same", 0.4),
            top_dia=photo(2 * r, "REAR+HERO", "rim of the top", 0.3),
        ),
        look=dict(
            type="knob", style="knob_pointer fluted soft-touch", body_color="#1a1a1b", cap_color="#1f1f20", pointer_color=WHITE
        ),
        dims=dict(
            underside_above_plate=photo(rz[0][1], "HERO", PROOF, 0.4),
            body_dia=photo(2 * r_mid, "REAR+HERO", PROOF, 0.3),
            pointer_w=photo(1.15, "REAR", "white line 1.1 to 1.3", 0.2),
            flute_w=photo(1.45, "REAR+U87", "round-ended flutes", 0.3),
        ),
        profile=dict(
            kind="revolve",
            rz=rz,
            solids=S,
            base="top plate; the skirt hangs above it",
            c="photo",
            src="REAR+HERO+U87+X92",
            tol=0.3,
        ),
        material="plastic with a soft-touch skin",
        colour="#1a1a1b",
        finish="matt soft-touch black, top slightly domed, white pointer let in",
        motion=dict(kind="rotate", axis="z", range_deg=photo(300, "TOP", "end marks 150 degrees to each side", 3)),
        mount="push fit on the pot shaft",
        refs=refs,
        build=[
            "Revolve the outline.",
            "Cut five round-ended flutes 60 degrees apart.",
            "Sixth place: the white pointer, from near the centre over the rim and down the side to the skirt.",
        ],
        unknown=["shaft bore"],
        **kw,
    )


knob(
    "knob_tall",
    "Tall knob: AUX, LEVEL, MONITOR, BOOTH, XFADE AUX, PAN, MASTER",
    KT,
    5.2,
    6.4,
    17.3,
    18.5,
    4.2,
    [
        ("REAR", "outlines of six AUX knobs and the LEVEL row behind them"),
        ("HERO", "rings laid over AUX, MASTER and BOOTH"),
        ("U87", "flutes and pointer close up"),
        ("RF1", "used unit from the side"),
        ("X92", "the same knob measured close up"),
    ],
    detail=["Flared skirt 12.6, grip 10.8 narrowing to 10.", "The pointer runs over the top and down to the skirt."],
)
knob(
    "knob_wide",
    "Wide knob: channel EQ, RES, VCF frequency",
    KW,
    5.85,
    8.2,
    14.4,
    15.4,
    6.0,
    [
        ("REAR", "outlines of the four EQ rows"),
        ("HERO", "rings laid over LO 1, LO 6 and VCF"),
        ("U87", "flutes and pointer close up"),
        ("RF2", "EQ rows of a used unit"),
        ("X92", "the same knob measured close up"),
    ],
    detail=["Wide collar 15.9 with a sloping shoulder, grip 12.1 narrowing to 11.2."],
)


# ---- 7. keys, lamps, windows ------------------------------------------------------------------------------------------------------------
def key(id, name, w, d, h, ow, od, colour, refs, detail, lens=False, light=None, h_in=None, dish=None, **kw):
    a, b, z = float(w), float(d), float(h)
    S = [dict(inset=[[-0.15, -2.5], [0.0, z - 0.7], [0.2, z - 0.2], [0.5, z]], w=a, d=b, r=0.5)]
    if dish:
        q = float(dish)
        rr = (a * a / 4 + q * q) / (2 * q)
        S += [dict(cyl=[round(2 * rr, 2), b + 4], at=[0, -b / 2 - 2, round(z - q + rr, 3)], axis=[0, 1, 0], cut=True)]
    if lens:
        S += [dict(box=[2.35, 8.3, 0.06], at=[-4.9, 0, z - 0.02], r=0.3, colour="#7c6f5c", glow=0.0)]
    P.part(
        id,
        name,
        "button",
        dict(w=w, d=d, h=h),
        look=dict(
            type="button",
            style="plain key" + (" with a small lamp window" if lens else ""),
            cap_color=colour,
            **({"light": light} if light else {}),
        ),
        dims=dict(
            opening_w=ow,
            opening_d=od,
            **({"pressed_h": h_in} if h_in else {}),
            **({"dish_depth": dish} if dish else {}),
            **(
                {"window_w": photo(2.35, "TOP+U88", "lamp window", 0.2), "window_d": photo(8.3, "TOP+U88", "lamp window", 0.2)}
                if lens
                else {}
            ),
        ),
        profile=dict(kind="solids", solids=S, base="top plate, key out", c="photo", src="HERO+U87", tol=0.3),
        material="hard plastic",
        colour=colour,
        finish="satin, edges softly rounded",
        refs=refs,
        detail=detail,
        build=["Block with rounded edges, sides a touch narrower toward the top."]
        + (["Set the lamp window flush, near the left side."] if lens else [])
        + (["Hollow the top with a wide cylinder along the short side."] if dish else []),
        **({"light": dict(colour=light, where="only the small window at the left glows")} if light else {}),
        unknown=["stem below the plate"],
        **kw,
    )


LAT = lambda t, n: dict(kind="latch", axis="z", travel_mm=photo(t, "HERO+U87", n, 0.6))
OW, OD = drw(14.04, "DRAW", "opening", 0.1), drw(11.04, "DRAW", "opening", 0.1)
S6 = drw(6.0, "DRAW", "opening", 0.1)
KW1 = dict(w=photo(13.5, "HERO+TOP", F2, 0.3), d=photo(10.5, "HERO+TOP", F2, 0.3))
key(
    "key_cue",
    "Wide key with a red lamp window: channel CUE",
    KW1["w"],
    KW1["d"],
    photo(4.2, "HERO+U87", F2, 0.4),
    OW,
    OD,
    "#eceae4",
    [
        ("HERO", "channel 1 out, channels 5 and 6 with a red window"),
        ("TOP", "six from above"),
        ("U87", "close up, window unlit"),
        ("U88", "from above"),
        ("RF2", "used unit"),
    ],
    ["Off white key; a narrow window near its left side lights red when CUE is on.", "Unlit the window looks grey-brown."],
    lens=True,
    light="#ff3a24",
    motion=LAT(1.8, "channel 6 pressed on the maker's photo: about 2.3 high"),
)
key(
    "key_filter",
    "Wide key with an amber lamp window: HPF, BPF, LPF",
    KW1["w"],
    KW1["d"],
    photo(4.9, "HERO+U87", F2, 0.4),
    OW,
    OD,
    "#eceae4",
    [("HERO", "three close up"), ("TOP", "LPF lit"), ("U87", "close up, unlit"), ("SFRONT", "silver unit")],
    ["Same moulding as the CUE keys, 0.7 higher; the window lights orange."],
    lens=True,
    light="#ff9a1e",
    same_as="key_cue",
    motion=dict(kind="press", axis="z", travel_mm=est(1.5, "interlocked push switches; no pressed state measured", 1.0)),
)
key(
    "key_oblong",
    "Oblong key: SPLIT CUE and AUX to the monitor",
    photo(9.3, "HERO+U87", F2, 0.3),
    photo(5.5, "HERO+U87", F2, 0.3),
    photo(5.0, "HERO+U87", F2, 0.4),
    drw(9.96, "DRAW", "opening", 0.1),
    drw(6.05, "DRAW", "opening", 0.1),
    "#e6e6e2",
    [("HERO", "both close up"), ("TOP", "from above"), ("U87", "used unit"), ("U88", "from above")],
    ["Off white, no lamp.", "The top is hollow along its length: the middle lies about 0.6 lower than the two short ends."],
    dish=photo(0.6, "HERO", "sag of the long top edge on both keys, 0.4 to 0.8", 0.25),
    motion=LAT(1.8, "like the other latching keys"),
)
key(
    "key_small",
    "Small square key: aux PRE and MONO",
    photo(5.4, "HERO+U87", F2, 0.3),
    photo(5.4, "HERO+U87", F2, 0.3),
    photo(5.0, "HERO+U87", F2, 0.4),
    S6,
    S6,
    "#ecebe6",
    [("HERO", "PRE keys of channels 1 to 6"), ("TOP", "from above"), ("U87", "PRE 1 and 6"), ("U88", "from above")],
    ["White, no lamp."],
    motion=LAT(1.8, "like the other latching keys"),
)
key(
    "key_red",
    "Small square red key: MIC/LINE, PHONO/LINE",
    photo(5.4, "HERO+U87", F2, 0.3),
    photo(5.4, "HERO+U87", F2, 0.3),
    photo(4.4, "HERO", F2 + ": 4.0 to 4.8 on two keys", 0.5),
    S6,
    S6,
    "#c8161a",
    [
        ("HERO", "six red keys behind the LEVEL knobs"),
        ("TOP", "from above"),
        ("U95", "used unit"),
        ("U88", "used unit from above"),
    ],
    ["Bright red."],
    same_as="key_small",
    motion=LAT(1.8, "like the other latching keys"),
)
key(
    "key_short",
    "Small square key, low: XFADE ON and X/Y",
    photo(5.4, "HERO+U87", F2, 0.3),
    photo(5.4, "HERO+U87", F2, 0.3),
    photo(3.7, "U87", F2, 0.4),
    S6,
    S6,
    "#dededb",
    [("U87", "ON and X/Y out, close up"), ("HERO", "both pressed: 1.7 high"), ("TOP", "from above"), ("U95", "from above")],
    ["Light grey-white, no lamp."],
    h_in=photo(1.7, "HERO", "pressed in", 0.4),
    same_as="key_small",
    motion=LAT(2.0, "3.7 out, 1.7 in"),
)
key(
    "key_curve",
    "Small square key, high: crossfader CURVE",
    photo(5.4, "HERO+U87", F2, 0.3),
    photo(5.4, "HERO+U87", F2, 0.3),
    photo(6.2, "HERO+U87", F2 + ", the same on both", 0.4),
    S6,
    S6,
    "#dededb",
    [("HERO", "close up"), ("U87", "close up"), ("TOP", "from above")],
    ["Stands highest of the small keys."],
    same_as="key_small",
    motion=LAT(2.0, "like the XFADE ON key"),
)


def cap(id, name, h, opening, refs, note):
    r, z = 3.5, float(h)
    P.part(
        id,
        name,
        "button",
        dict(dia=photo(7.0, "HERO+U87", F2, 0.2), h=h),
        look=dict(type="button", style="plain round push cap", cap_color="#1c1c1d"),
        dims=dict(opening_dia=opening, pressed_h=photo(2.3, "HERO+U87", "EQ ON and FILTER ON as pictured", 0.3)),
        profile=dict(
            kind="revolve",
            rz=[[r, -3.0], [r - 0.08, z - 0.35], [r - 0.35, z], [0, z]],
            base="top plate",
            c="photo",
            src="HERO+U87",
            tol=0.3,
        ),
        material="plastic",
        colour="#1c1c1d",
        finish="satin, fine grain",
        motion=LAT(1.9, "4.2 out (MUTE), 2.3 in (EQ ON)"),
        refs=refs,
        detail=[note],
        build=["Turn the cap with a 0.35 mm rounded edge."],
        unknown=["stem below the plate"],
    )


cap(
    "cap_in",
    "Round push cap, pictured pressed in: EQ ON, FILTER ON",
    photo(2.3, "HERO+U87", F2, 0.3),
    drw(7.6, "DRAW", "round part of the keyhole opening; 8.0 at FILTER ON", 0.2),
    [("HERO", "EQ ON 6 and FILTER ON close up"), ("U87", "the same two"), ("TOP", "from above"), ("X92", "the same cap")],
    "The cap is drawn as the photos show it, pressed in. Out it stands 4.2 high.",
)
cap(
    "cap_out",
    "Round push cap, pictured out: booth MUTE",
    photo(4.2, "HERO+U87", F2, 0.4),
    drw(7.6, "DRAW", "round part of the keyhole opening", 0.2),
    [("HERO", "close up"), ("U87", "close up"), ("TOP", "from above"), ("X92", "the same cap, 4.0 there")],
    "The cap is drawn as the photos show it, out.",
)
dome = lambda r, h: [[r, -1.5], [r, h - r * 0.8], [r * 0.93, h - r * 0.45], [r * 0.7, h - r * 0.16], [r * 0.35, h - 0.05], [0, h]]


def led(id, name, off, light, refs, dia=3.0, h=2.2, **kw):
    P.part(
        id,
        name,
        "led",
        dict(dia=photo(dia, "HERO+U87+TOP", "lens", 0.2), h=photo(h, "HERO+U87", F2, 0.4)),
        look=dict(type="led", light=light, off_color=off),
        dims=dict(opening_dia=drw(3.5 if dia < 4 else 5.3, "DRAW", "hole", 0.1)),
        profile=dict(kind="revolve", rz=dome(dia / 2, h), base="top plate", c="photo", src="HERO+U87", tol=0.3),
        light=dict(colour=light, where="the whole lens"),
        material="epoxy lens",
        colour=off,
        finish="tinted or milky, glossy",
        refs=refs,
        detail=["Round lens through its own hole, no bezel."],
        build=["Cylinder with a domed end."],
        **kw,
    )


led(
    "led_green",
    "3 mm lamp, green: EQ ON, crossfader X",
    "#3f9a5e",
    "#cfe63c",
    [("HERO", "X lamps off, EQ ON lamps lit"), ("U87", "off, close up"), ("TOP", "lit, yellow-green on this photo")],
)
led(
    "led_yellow",
    "3 mm lamp, yellow: crossfader Y, input lamp of channels 3 to 6",
    "#c9a227",
    "#ffc21e",
    [("HERO", "Y lamps lit orange-yellow"), ("U87", "Y lamp off, close up"), ("TOP", "source lamps lit yellow")],
)
led(
    "led_red",
    "3 mm lamp, red: booth MUTE, input lamp of channels 1 and 2",
    "#a3140f",
    "#ff2418",
    [
        ("HERO", "MUTE lamp close up"),
        ("U87", "MUTE lamp close up"),
        ("TOP", "input lamps 1 and 2 lit red, MUTE lamp off"),
        ("FRONT", "input lamps 1 and 2 lit red"),
    ],
)
led(
    "led_cue",
    "5 mm lamp, red: CUE active",
    "#b3170f",
    "#ff2a18",
    [("HERO", "close up"), ("U87", "close up"), ("TOP", "lit")],
    dia=5.0,
    h=3.0,
)
led(
    "led_blue",
    "5 mm lamp, clear lens, lit blue: FILTER ON",
    "#c9cdd6",
    "#4a49ff",
    [("HERO", "violet-blue tint, off"), ("U87", "clear lens, off"), ("TOP", "both lit blue"), ("U61", "lit")],
    dia=5.0,
    h=2.8,
)


def window(id, name, w, d, n, y0, refs, detail, colours):
    a, b = float(w) - 0.25, float(d) - 0.25
    S = [dict(xy=rrect(a, b, 0.3), h=1.8, at=[0, 0, -1.5], colour="#3a3634")]
    P.part(
        id,
        name,
        "display",
        dict(
            w=photo(a, "TOP+DRAW", "window in its opening", 0.2),
            d=photo(b, "TOP+DRAW", "window in its opening", 0.2),
            h=photo(0.3, "HERO+U87", "level with the plate or up to 0.5 above it", 0.3),
        ),
        look=dict(type="led_meter", style="flush strip", segments=n),
        dims=dict(
            opening_w=w,
            opening_d=d,
            lamp_w=photo(4.0, "TOP", "square lamp", 0.2),
            lamp_pitch=photo(5.0, "TOP", "lamp to lamp", 0.05),
            leds_below_window_top=est(0.02, "drawn on the surface so that they show through the smoked strip", 0.5),
        ),
        profile=dict(kind="solids", solids=S, base="top plate", c="photo", src="TOP+HERO", tol=0.3),
        material="smoked clear plastic strip over square lamps",
        colour="#3a3634",
        finish="glossy; a light line runs along its edge",
        light=dict(colour="red, orange, yellow-green", where="square lamps, one by one"),
        refs=refs,
        detail=detail,
        build=["Smoked strip flush with the plate.", "Square lamps 4 x 4 under it, 5.0 apart."],
        unknown=["how deep the lamps lie"],
    )


window(
    "meter_window",
    "Main meter strip with twelve lamps",
    drw(6.94, "DRAW", "opening", 0.1),
    drw(61.56, "DRAW", "opening", 0.1),
    12,
    -27.95,
    [("TOP", "both, lit"), ("HERO", "close up, lit"), ("U87", "close up, off"), ("U88", "off"), ("DRAW", "openings")],
    ["From the rear: one red lamp, three orange, eight yellow-green."],
    ["#7a1210"] + ["#c98a1e"] * 3 + ["#5f9a4e"] * 8,
)
window(
    "channel_window",
    "Channel meter strip with four lamps",
    drw(7.0, "DRAW", "opening", 0.1),
    drw(21.5, "DRAW", "opening", 0.1),
    4,
    -7.55,
    [("TOP", "six, lit"), ("HERO", "close up, off"), ("U87", "close up, off"), ("U88", "off"), ("DRAW", "openings")],
    ["From the rear: red (peak), orange, green, green."],
    ["#8a1512", "#c98a1e", "#5f9a4e", "#5f9a4e"],
)

# ---- 8. faders ---------------------------------------------------------------------------------------------------------------------------
SAD = [
    [-12.2, 1.8],
    [12.2, 1.8],
    [13.0, 4.4],
    [12.4, 7.0],
    [11.2, 10.6],
    [10.2, 11.7],
    [9.0, 11.8],
    [7.6, 11.1],
    [5.8, 9.6],
    [4.4, 8.9],
    [0, 8.6],
    [-4.4, 8.9],
    [-5.8, 9.6],
    [-7.6, 11.1],
    [-9.0, 11.8],
    [-10.2, 11.7],
    [-11.2, 10.6],
    [-12.4, 7.0],
    [-13.0, 4.4],
]
SCAP = dict(
    w=photo(11.6, "HERO+U88", PROOF, 0.3),
    d=photo(26.0, "HERO+U88", PROOF, 0.4),
    h=photo(11.8, "HERO", PROOF, 0.4),
    color="#1a1a1b",
    finish="satin",
    line=True,
    line_color=WHITE,
)
P.part(
    "saddle_cap",
    "Saddle cap of the six channel faders",
    "fader_cap",
    dict(cap=SCAP),
    look=dict(type="channel_fader", style="saddle"),
    dims=dict(
        base_above_panel=photo(1.8, "HERO", PROOF, 0.6),
        dip_h=photo(8.6, "HERO", "middle of the saddle", 0.4),
        line_w=photo(0.9, "HERO+TOP", "white line across the middle and down both sides", 0.15),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(side=SAD, w=11.4, round=0.4)]
        + [dict(box=[11.5, 0.9, 6.7], at=[0, 0, 2.0], colour=WHITE)]
        + [
            dict(box=[11.3, 0.3, 0.25], at=[0, s * q, 8.85 + 0.35 * (q > 3)], colour="#0c0c0d")
            for s in (-1, 1)
            for q in (2.3, 4.2)
        ],
        base="top plate; y toward the player",
        c="photo",
        src="HERO+U88+X92",
        tol=0.4,
    ),
    material="plastic",
    colour="#1a1a1b",
    finish="satin black; white line; two fine grooves on each side of it",
    maker_part="AJ3503",
    motion=dict(kind="slide", travel_mm=pub(60, "GUIDE", "60 mm channel faders", 1)),
    refs=[
        ("HERO", "outline laid over the cap of channel 3"),
        ("U88", "from above: grooves"),
        ("CAPP", "the spare cap"),
        ("RF1", "from the side"),
        ("X92", "the same cap measured close up"),
    ],
    detail=["Long axis along the travel; two high rounded ends with a finger dip between them."],
    build=[
        "Extrude the side outline 11.4 wide.",
        "White line across the dip and down both sides.",
        "Two fine grooves on each side.",
    ],
    unknown=["stem under the cap"],
)
CN = [
    [-4.75, 0.8],
    [4.75, 0.8],
    [4.7, 1.6],
    [4.25, 6.0],
    [3.75, 11.0],
    [3.5, 13.6],
    [3.0, 14.8],
    [2.3, 15.3],
    [-2.3, 15.3],
    [-3.0, 14.8],
    [-3.5, 13.6],
    [-3.75, 11.0],
    [-4.25, 6.0],
    [-4.7, 1.6],
]
CWD = [
    [-10.0, 0.8],
    [10.0, 0.8],
    [9.95, 2.0],
    [9.75, 12.5],
    [9.55, 14.2],
    [8.9, 15.1],
    [7.8, 15.4],
    [4.0, 15.2],
    [0, 15.1],
    [-4.0, 15.2],
    [-7.8, 15.4],
    [-8.9, 15.1],
    [-9.55, 14.2],
    [-9.75, 12.5],
    [-9.95, 2.0],
]
XCAP = dict(
    w=photo(20.0, "HERO+U87", PROOF, 0.3),
    d=photo(9.5, "HERO+U87", PROOF, 0.4),
    h=photo(15.4, "HERO+U87", PROOF, 0.4),
    color="#1a1a1b",
    finish="satin",
    line=True,
    line_color=WHITE,
)
P.part(
    "xfader_cap",
    "Crossfader cap",
    "fader_cap",
    dict(cap=XCAP),
    look=dict(type="channel_fader"),
    dims=dict(
        base_above_panel=photo(0.8, "HERO", PROOF, 0.5),
        top_d=photo(5.8, "HERO+U87", "near the top", 0.5),
        top_w=photo(18.4, "HERO+U87", "near the top", 0.4),
        line_w=photo(1.0, "HERO", "white line", 0.15),
    ),
    profile=dict(kind="two outlines", wide=CWD, narrow=CN, base="top plate", c="photo", src="HERO+U87+X92", tol=0.4),
    material="plastic with a soft-touch skin",
    colour="#1a1a1b",
    finish="satin black, white line over the top and down both short ends",
    motion=dict(kind="slide", axis="x", travel_mm=pub(45, "GUIDE", "45 mm crossfader", 1)),
    detail=[
        "The broad faces lean toward each other; corners rounded by about 1.",
        "The maker's sign is pressed into the broad face that looks to the right on the used unit. Leave it blank.",
    ],
    refs=[
        ("HERO", "outline laid over the cap"),
        ("U87", "outline laid over the cap of a used unit"),
        ("TOP", "from above"),
        ("X92", "the same cap measured close up"),
    ],
    build=[
        "Loft from the 20 x 9.5 foot to the 18.4 x 5.8 top.",
        "Round the corners.",
        "White line 1.0 wide over the top and down both ends.",
    ],
    unknown=["stem under the cap"],
)
P.part(
    "fader_body",
    "Slide pot under a channel fader slot",
    "other",
    dict(
        w=est(9.0, "slim slide pot of this class", 2),
        d=est(66, "between its screws", 4),
        h=est(10, "body of a slim slide pot", 3),
    ),
    look=dict(type="fader"),
    dims=dict(screw_spacing=drw(71.16, "DRAW", "229.29 to 300.45", 0.1), travel=pub(60, "GUIDE", "60 mm fader", 1)),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[9, 66, 7], at=[0, 0, -11], colour="#1c1b1b"),
            dict(box=[0.5, 66, 0.4], at=[0, 0, -3.9], colour="#060606"),
        ],
        base="top plate",
        c="est",
        src="U88",
        tol=3,
    ),
    material="steel cover with a dark slot",
    colour="#1c1b1b",
    finish="dark",
    refs=[("U88", "slots look black"), ("DRAW", "slots and screws"), ("PCB", "fader sockets on the channel board")],
    detail=["From above only a black slot is seen."],
    build=["Dark strip 4 mm below the plate."],
    unknown=["maker, type and size"],
)
P.part(
    "xfader_body",
    "Crossfader below its plate",
    "other",
    dict(
        w=est(75, "screws 61 apart plus the ends", 4),
        d=est(12, "slim crossfader of this class", 3),
        h=est(30, "body of a 45 mm crossfader", 10),
    ),
    look=dict(type="fader"),
    dims=dict(screw_spacing=photo(61.2, "TOP", "111.9 to 173.1", 0.3), travel=pub(45, "GUIDE", "45 mm crossfader", 1)),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[75, 12, 26], at=[0, 0, -31], colour="#8f9194", metal=True),
            dict(box=[52, 3.0, 0.4], at=[0, 0, -4.8], colour="#0a0a0b"),
        ],
        base="crossfader plate",
        c="est",
        src="U61",
        tol=5,
    ),
    material="steel cover",
    colour="#8f9194",
    finish="bright steel; its slot is dark",
    motion=dict(kind="slide", axis="x", travel_mm=pub(45, "GUIDE", "45 mm crossfader", 1)),
    refs=[("U61", "the opening without its plate"), ("TOP", "slot and screws"), ("GUIDE", "45 mm")],
    detail=["Production units carry a Penny+Giles crossfader (script beside the headphone socket)."],
    build=["Dark channel under the slot, steel body below."],
    unknown=["body size"],
)

# ---- 9. sockets --------------------------------------------------------------------------------------------------------------------------
P.part(
    "jack_top",
    "6.35 mm headphone socket with washer and hexagon nut",
    "socket",
    dict(dia=photo(16.0, "TOP+HERO", "black washer", 0.3), h=photo(3.4, "HERO", F2, 0.4)),
    look=dict(type="socket", style="jack_6_35"),
    dims=dict(
        opening_dia=drw(11.5, "DRAW", "hole", 0.15),
        nut_af=photo(11.0, "TOP+HERO", "across flats", 0.4),
        bore_dia=photo(6.7, "TOP+HERO", "bore", 0.2),
        washer_h=photo(1.5, "HERO", F2, 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[8.0, 0], [7.9, 0.4], [7.0, 1.5], [0, 1.5]], colour="#1a1a1b"),
            dict(xy=c60(cc(11.0), 8), h=1.9, at=[0, 0, 1.5], colour="#d6d4cc", metal=True),
            dict(cyl=[6.7, 16], at=[0, 0, -9], cut=True),
            dict(cyl=[6.7, 0.4], at=[0, 0, -9], colour="#050505"),
        ],
        base="top plate",
        c="photo",
        src="HERO+TOP",
        tol=0.4,
    ),
    standard="jack_6_35_nut",
    material="nickel-plated nut on a black plastic washer",
    colour="#d6d4cc nut, #1a1a1b washer",
    finish="bright nickel",
    refs=[
        ("HERO", "close up"),
        ("TOP", "from above"),
        ("U87", "used unit close up"),
        ("SFRONT", "silver unit close up"),
        ("DRAW", "hole"),
    ],
    detail=["Black washer with a sloping edge under the nut."],
    build=["Turn the washer.", "Hexagon nut 1.9 high with a chamfered bore."],
)
RP = photo(6.9, "REAR+U89", "end of the barrel: shift against the printed bar between the sockets on two photos, 6.4 to 7.3", 0.6)


def rca(id, name, ins, note):
    P.part(
        id,
        name,
        "socket",
        dict(dia=photo(11.4, "REAR", "black collar on the wall", 0.3), protrude=RP),
        look=dict(type="socket", style="rca_gold"),
        dims=dict(
            barrel_dia=photo(8.7, "REAR", "outer edge of the gold ring, corrected for its distance", 0.3),
            insert_dia=photo(6.0, "REAR", "coloured ring", 0.4),
            pin_dia=photo(3.0, "REAR", "dark hole", 0.3),
            row_pitch=photo(13.8, "REAR", "left above right", 0.2),
        ),
        profile=dict(
            kind="solids",
            solids=[
                dict(rz=ring(4.3, 5.7, -1, 0.9), colour="#1b1b1d"),
                dict(
                    rz=[[3.0, 6.4], [3.4, 6.9], [4.1, 6.9], [4.35, 6.6], [4.35, 0], [3.0, 0], [3.0, 6.4]],
                    colour="#d8b66a",
                    metal=True,
                ),
                dict(rz=ring(1.5, 3.0, 0, 6.5), colour=ins),
                dict(cyl=[3.0, 0.4], at=[0, 0, 0], colour="#0a0a0a"),
            ],
            base="rear wall",
            c="photo",
            src="REAR+U89",
            tol=0.5,
        ),
        standard="rca_jack_pcb",
        material="gold-plated barrel, coloured insert, black collar",
        colour=f"#d8b66a barrel, {ins} insert",
        finish="polished gold",
        refs=[
            ("REAR", "straight on"),
            ("U89", "used unit: barrels seen from the side"),
            ("SREAR", "from above"),
            ("GREAR", "places"),
        ],
        detail=[note],
        build=["Collar 11.4 wide, 0.9 high.", "Barrel 8.7 x 6.9 with the insert just inside."],
        unknown=["inside of the barrel"],
    )


rca("rca_white", "RCA socket, white insert: left", "#ece6d6", "White insert: left channel.")
rca("rca_red", "RCA socket, red insert: right", "#c81f28", "Red insert: right channel.")
P.part(
    "jack_rear",
    "6.35 mm socket with hexagon nut",
    "socket",
    dict(
        dia=photo(12.7, "REAR", "nut across corners", 0.4),
        protrude=photo(5.9, "REAR+U89", "end of the bush: 5 to 7 on two photos; 5.9 on the Xone:92", 0.8),
    ),
    look=dict(type="socket", style="jack_6_35"),
    dims=dict(
        nut_af=photo(11.0, "REAR", "across flats", 0.3),
        nut_h=est(2.2, "nut of the Xone:92", 0.4),
        bush_dia=photo(9.0, "REAR", "bush", 0.3),
        bore_dia=photo(6.7, "REAR", "bore", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=c60(cc(11.0)), h=2.2, colour="#d3cfc4", metal=True),
            dict(cyl=[8.9, 5.9], at=[0, 0, 0], bevel=0.4, colour="#d3cfc4", metal=True),
            dict(cyl=[6.8, 16], at=[0, 0, -9], cut=True),
            dict(cyl=[6.7, 0.4], at=[0, 0, -9], colour="#0a0c0b"),
        ],
        base="rear wall",
        c="photo",
        src="REAR+U89",
        tol=0.4,
    ),
    standard="jack_6_35_nut",
    material="nickel-plated bush and nut",
    colour="#d3cfc4",
    finish="bright nickel",
    refs=[("REAR", "nine straight on"), ("U89", "used unit"), ("SREAR", "from above"), ("X92", "the same socket")],
    detail=["Thin hexagon nut on a smooth round bush; every nut is turned to another angle."],
    build=["Nut 11 across flats, 2.2 high.", "Bush 8.9 x 5.9, bore 6.7."],
)
XLRP = [
    dict(cyl=[2.4, 11], at=[x, y, -12], bevel=0.7, colour="#d9b45a", metal=True) for x, y in ((-4.05, 0), (4.05, 0), (0, -4.0))
]
P.part(
    "xlr_male",
    "XLR male output",
    "socket",
    dict(
        dia=photo(22.0, "REAR", "collar", 0.3),
        protrude=est(1.5, "collar of a socket behind the wall; stands out a little on the photo from above", 0.6),
    ),
    look=dict(type="socket", style="xlr_male"),
    dims=dict(bore_dia=photo(16.6, "REAR", "inside of the collar", 0.4)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[8.3, 1.5], [10.6, 1.5], [11.0, 1.1], [11.0, -13], [8.3, -13], [8.3, 1.5]], colour="#1d1d1f"),
            dict(cyl=[17.0, 1.0], at=[0, 0, -13], colour="#17171a"),
        ]
        + XLRP,
        base="rear wall",
        c="photo",
        src="REAR",
        tol=0.4,
    ),
    standard="xlr_male_pcb",
    material="black plastic, gold pins",
    colour="#1d1d1f",
    finish="satin",
    refs=[("REAR", "both straight on"), ("U89", "used unit"), ("SREAR", "from above")],
    detail=[
        "The single pin stands at the top, the pair below it.",
        "Two pan head screws on the diagonal: upper left and lower right.",
    ],
    build=["Collar ring, floor, three pins."],
    unknown=["how far the collar stands out"],
)
P.part(
    "xlr_female",
    "XLR female microphone input",
    "socket",
    dict(dia=photo(22.4, "REAR", "collar", 0.3), protrude=est(1.5, "collar of a socket behind the wall", 0.6)),
    look=dict(type="socket", style="xlr_female"),
    dims=dict(insert_dia=photo(15.4, "REAR", "insert", 0.4), bore_dia=photo(20.0, "REAR", "inside of the collar", 0.5)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[9.9, 1.5], [10.8, 1.5], [11.2, 1.1], [11.2, -13], [9.9, -13], [9.9, 1.5]], colour="#1b1b1d"),
            dict(cyl=[19.8, 0.6], at=[0, 0, -12], colour="#0b0b0c"),
            dict(cyl=[15.4, 12.0], at=[0, 0, -11.5], bevel=0.3, colour="#1e1e20"),
        ]
        + [dict(cyl=[2.7, 9], at=[x, y, -7], cut=True) for x, y in ((-4.05, 0), (4.05, 0), (0, 4.05))]
        + [dict(box=[7.0, 2.4, 9], at=[0, -9.0, -7.6], r=0.4, colour="#101011")],
        base="rear wall",
        c="photo",
        src="REAR",
        tol=0.4,
    ),
    standard="xlr_female_pcb",
    material="black plastic",
    colour="#1b1b1d",
    finish="satin",
    refs=[("REAR", "both straight on"), ("U89", "used unit"), ("SREAR", "from above")],
    detail=["Release tab at the top, three contact holes, the connector maker's name is left out."],
    build=["Collar ring, insert, three holes, release tab."],
    unknown=["how far the collar stands out"],
)
CUP = [[-12.6, 8.4], [-12.6, -3.2], [-7.4, -8.4], [7.4, -8.4], [12.6, -3.2], [12.6, 8.4]]
P.part(
    "iec_inlet",
    "Mains inlet IEC C14",
    "socket",
    dict(
        w=photo(30.6, "REAR+U89", "rounded flange", 0.4),
        hgt=photo(22.4, "REAR+U89", "rounded flange", 0.4),
        protrude=est(1.8, "rounded flange in front of the wall", 0.6),
    ),
    look=dict(type="socket", style="iec_c14"),
    dims=dict(
        cup_w=photo(25.2, "REAR", "inner cup", 0.4),
        cup_h=photo(16.8, "REAR", "inner cup", 0.4),
        corner_r=photo(4.5, "REAR", "flange corner", 0.6),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0.6, 0], [0, 0.4], [0, 1.0], [0.9, 1.8]], w=30.6, d=22.4, r=4.5),
            dict(xy=CUP, h=20, at=[0, 0, -14], cut=True),
            dict(xy=CUP, h=0.5, at=[0, 0, -14.4], colour="#1b1b1d"),
        ]
        + [
            dict(box=[2.0, 4.0, 11], at=[x, y, -14], colour="#d8d6cf", metal=True)
            for x, y in ((-6.9, 2.2), (6.9, 2.0), (0, -1.6))
        ],
        base="rear wall",
        c="photo",
        src="REAR",
        tol=0.4,
    ),
    standard="iec_60320_c14",
    material="black plastic, metal blades",
    colour="#28282a",
    finish="satin",
    refs=[("REAR", "straight on"), ("U89", "used unit"), ("SREAR", "from above")],
    detail=[
        "Screwed left and right with two black pan head screws.",
        "The two cut corners of the cup are at the top, the earth blade in the middle sits higher than the other two.",
    ],
    build=["Rounded flange, cup with two cut corners, three blades."],
    unknown=["how far the flange stands out"],
)
P.part(
    "fuse_holder",
    "Fuse holder with screw cap",
    "socket",
    dict(dia=photo(13.3, "REAR+U89", "flange", 0.3), protrude=est(2.5, "flat round cap", 0.8)),
    look=dict(type="socket", style="fuse_holder"),
    dims=dict(
        cap_dia=photo(9.0, "REAR", "screw cap", 0.4),
        slot_w=photo(6.8, "REAR", "wide shallow slot", 0.5),
        slot_h=photo(2.3, "REAR", "wide shallow slot", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[13.3, 1.5], bevel=0.4),
            dict(cyl=[9.0, 2.5], bevel=0.3),
            dict(rz=ring(3.9, 4.2, 2.2, 3), cut=True),
            dict(box=[6.8, 2.3, 2], at=[0, 0, 1.6], cut=True),
        ],
        base="rear wall",
        c="photo",
        src="REAR",
        tol=0.5,
    ),
    standard="fuse_holder_5x20",
    material="black plastic",
    colour="#202022",
    finish="satin",
    refs=[("REAR", "straight on"), ("U89", "used unit"), ("SREAR", "from above")],
    detail=["Two dark bayonet gaps, at the upper left and the lower right of the cap."],
    build=["Flange, cap, slot."],
    unknown=["how far it stands out"],
)
P.part(
    "power_button",
    "Round power push button",
    "button",
    dict(
        dia=photo(8.6, "REAR+U89", "cap, 8.0 to 8.9", 0.5),
        protrude=photo(4.0, "REAR+U89", "shift against its hole on two photos", 1.5),
    ),
    look=dict(type="button", style="round push"),
    dims=dict(hole_dia=photo(11.0, "REAR", "dark hole round it", 0.5)),
    profile=dict(
        kind="revolve", rz=[[4.3, -4], [4.25, 3.5], [3.8, 4.0], [0, 4.0]], base="rear wall", c="photo", src="REAR", tol=0.8
    ),
    material="black plastic",
    colour="#1c1c1e",
    finish="satin",
    motion=dict(kind="latch", axis="-y", travel_mm=est(2, "latching push switch", 1)),
    refs=[("REAR", "straight on"), ("U89", "used unit"), ("SREAR", "from above")],
    detail=["Out is off, in is on; both signs are printed beside it."],
    build=["Turn the cap with a rounded edge."],
    unknown=["how far it stands out, exactly"],
)
EP = [
    [5.5, 0],
    [5.5, 1.6],
    [4.7, 1.9],
    [4.7, 4.8],
    [4.95, 5.0],
    [4.95, 6.6],
    [4.7, 6.8],
    [4.7, 9.6],
    [6.0, 9.8],
    [6.15, 10.2],
    [6.15, 13.0],
    [5.8, 13.4],
    [2.3, 13.5],
    [2.2, 17.2],
    [1.8, 17.6],
    [0, 17.6],
]
P.part(
    "earth_post",
    "Earth post with knurled nut",
    "terminal",
    dict(
        dia=photo(12.3, "REAR", "knurled nut, corrected for its distance", 0.3),
        protrude=photo(17.6, "REAR+U89", "the Xone:92 post; the shift on two photos agrees (nut at 12.2)", 1.0),
    ),
    look=dict(type="terminal", style="ground_post"),
    dims=dict(stud_dia=photo(4.4, "REAR", "threaded stud", 0.4), body_dia=est(9.4, "post of the Xone:92", 0.5)),
    profile=dict(kind="revolve", rz=EP, base="rear wall", c="photo", src="REAR+U89+X92", tol=0.6),
    standard="ground_terminal_knurled",
    material="brass, nickel plated",
    colour="#d5d2ca",
    finish="bright, straight knurl on the nut",
    refs=[
        ("REAR", "both straight on"),
        ("U89", "used unit: body and nut from the side"),
        ("SREAR", "from above"),
        ("X92", "the same post measured close up"),
    ],
    detail=["Two posts: between inputs 6/5 and 4/3."],
    build=["Turn the outline.", "Knurl the nut.", "Thread on the last 4 mm."],
)
P.part(
    "serial_label",
    "Serial number label",
    "label",
    dict(
        w=photo(29.7, "REAR", "white label", 0.3),
        hgt=photo(8.6, "REAR", "white label", 0.3),
        protrude=est(0.1, "paper or foil label", 0.05),
    ),
    look=dict(type="label"),
    material="white label",
    colour="#eef0f0",
    finish="matt",
    refs=[
        ("REAR", "blank on the maker's photo"),
        ("U89", "with a number on the used unit"),
        ("SREAR", "silver unit: other place"),
    ],
    detail=["Blank on the maker's photo. Leave the number out."],
    build=["Thin white rectangle."],
)
P.part(
    "eco_sticker",
    "Round clear sticker with a green recycling sign",
    "label",
    dict(dia=photo(9.6, "REAR", "clear edge", 0.4), protrude=est(0.1, "foil", 0.05)),
    look=dict(type="label"),
    dims=dict(print_dia=photo(8.2, "REAR", "green sign", 0.3)),
    profile=dict(
        kind="solids",
        solids=[dict(rz=ring(2.6, 4.0, 0, 0.08), colour="#1c9a58"), dict(rz=ring(4.0, 4.8, 0, 0.06), colour="#2a2f30")],
        base="rear wall",
        c="photo",
        src="REAR",
        tol=0.4,
    ),
    material="clear foil, green print",
    colour="#1c9a58",
    finish="glossy",
    refs=[("REAR", "round, clear edge"), ("U89", "square white sticker with the same sign on a used unit")],
    detail=["A green ring of two arrows; the letter inside is left out."],
    build=["Flat ring."],
    unknown=["small print"],
)

# ---- 10. places: case --------------------------------------------------------------------------------------------------------------------
HP = float(H)
P.place("case_pan", "body", 160.0, 179.0, FOOT)
P.place("top_cover", "cover", 160.0, 179.0, HP - 1.5)
P.place("xfader_plate", "xfader_plate", cad(142.57), cad(335.24), HP - 1.5, parent="cover")
for i, x in enumerate((49.8, 270.8)):
    for j, y in enumerate((50.0, 308.1)):
        P.place(
            "foot",
            f"foot_{'lr'[i]}{'rf'[j]}",
            photo(x, "BOT2+BOT1", "foot centre from below, laid flat", 1.0),
            drw(y, "DRAW+BOT2", "50.3 and 307.8 drawn, 49.5 and 308.5 from below", 0.8),
            0,
            parent="body",
        )
for i, (x, y) in enumerate(((63, 6), (257, 6), (6, 60.5), (314, 60.5), (6, 298), (314, 298), (63, 352), (257, 352))):
    P.place("plate_screw", f"plate_screw_{i + 1}", cad(x), cad(y), HP - 1.8, face="top", parent="cover")
for i, x in enumerate((248.98, 273.96)):
    P.place("plate_screw", f"meter_screw_{'lr'[i]}", cad(x), cad(86.29), HP - 1.8, face="top", parent="cover")
for n, x in enumerate(X6(33.96)):
    P.place("plate_screw", f"channel_meter_screw_{n + 1}", cad(x), cad(253.1), HP - 1.8, face="top", parent="cover")
FX = [round(45.96 + 35.02 * i, 2) for i in range(6)]
for n, x in enumerate(FX):
    for s, y in (("rear", 229.29), ("front", 300.45)):
        P.place("fader_screw", f"fader_{n + 1}_screw_{s}", cad(x), cad(y), HP - 1.4, face="top", parent="cover")
for i, x in enumerate(XPX):
    P.place(
        "xfader_screw",
        f"xfader_screw_{i + 1}",
        cad(x) if i in (0, 3) else photo(x, "TOP", "screw head", 0.2),
        cad(335.24),
        HP - 1.6,
        face="top",
        parent="cover",
    )
RS = dict(
    rec=(150.0, 23.9),
    in6a=(183.2, 23.9),
    in6b=(197.4, 23.9),
    in5a=(221.5, 24.0),
    in5b=(235.6, 23.8),
    in4a=(259.7, 24.0),
    in4b=(273.5, 23.9),
    in3a=(297.5, 24.1),
    in3b=(311.1, 24.1),
    mixr_a=(132.4, 71.5),
    mixr_b=(152.3, 91.6),
    mixl_a=(166.6, 71.5),
    mixl_b=(186.5, 91.7),
    mic2_a=(217.6, 72.0),
    mic2_b=(237.7, 91.6),
    mic1_a=(269.8, 72.0),
    mic1_b=(289.4, 91.6),
    iec_l=(30.6, 83.9),
    iec_r=(70.7, 83.9),
)
for k, (u, v) in RS.items():
    P.place(
        "socket_screw",
        "rear_screw_" + k,
        photo(round(320 - u, 2), "REAR", "head centre", 0.3),
        0,
        photo(round(105 - v, 2), "REAR", "head centre", 0.3),
        face="rear",
        parent="body",
    )
for k, u in (("l", 8.6), ("r", 33.6)):
    P.place(
        "user_screw",
        "user_screw_" + k,
        photo(round(320 - u, 2), "REAR", "head centre", 0.3),
        0,
        photo(54.05, "REAR", "head centre", 0.3),
        face="rear",
        parent="body",
    )
P.place(
    "user_blank",
    "user_blank",
    photo(298.25, "REAR", "middle of the opening", 0.3),
    0,
    photo(54.15, "REAR", "middle of the opening", 0.3),
    face="rear",
    parent="body",
)
P.place(
    "serial_label",
    "serial_label",
    photo(303.75, "REAR", "middle", 0.3),
    0,
    photo(10.55, "REAR", "middle", 0.3),
    face="rear",
    parent="body",
)
P.place(
    "eco_sticker",
    "eco_sticker",
    photo(303.6, "REAR", "middle", 0.4),
    0,
    photo(38.9, "REAR", "middle", 0.4),
    face="rear",
    parent="body",
)

# ---- 11. places: top controls ------------------------------------------------------------------------------------------------------------
SC = lambda kind: dict(kind=kind, from_deg=-150, to_deg=150)


def kn(part, id, x, y, g, name, lab=None, kind="ticks", nut=None):
    P.put(part, id, C(x, y), g, name, **({"label": lab} if lab else {}), scale=SC(kind), hole_dia=9.5)
    P.place("pot_nut", id.replace(".", "_") + "_nut", *C(x, y), HP, face="top", parent="cover")


EQY = (("hi", 99.6, "HI"), ("mid1", 125.6, "MID 1"), ("mid2", 150.7, "MID 2"), ("lo", 175.7, "LO"))
for n in range(1, 7):
    f, g, inp = (lambda v, n=n: round(v + 35.0 * (n - 1), 2)), f"channel_{n}", "MIC" if n < 3 else "PHONO"
    kn("knob_tall", f"ch{n}.aux", f(39.0), 41.44, g, f"Channel {n} aux level", "AUX")
    P.put("key_small", f"ch{n}.pre", C(f(35.5), 53.54), g, f"Channel {n} aux before the fader", label="PRE")
    P.put(
        "led_red" if n < 3 else "led_yellow",
        f"ch{n}.source_led",
        C(f(29.45), 65.57),
        g,
        f"Channel {n} input lamp, " + ("lit red" if n < 3 else "lit yellow"),
    )
    P.put("key_red", f"ch{n}.source", C(f(35.5), 65.49), g, f"Channel {n} {inp.lower()} or line", label=inp)
    kn("knob_tall", f"ch{n}.level", f(39.0), 78.57, g, f"Channel {n} input level", "LEVEL")
    for w, y, lab in EQY:
        kn("knob_wide", f"ch{n}.{w}", f(39.0), y, g, f"Channel {n} EQ {lab}", lab, "white ring with seven gaps")
    P.put("led_green", f"ch{n}.eq_led", C(f(29.5), 195.8), g, f"Channel {n} EQ on lamp")
    P.put("cap_in", f"ch{n}.eq_on", C(f(35.4), 195.71), g, f"Channel {n} EQ on", label="EQ ON")
    P.put("key_cue", f"ch{n}.cue", C(f(34.19), 215.75), g, f"Channel {n} cue", label="CUE")
    P.put(
        "channel_window",
        f"ch{n}.meter",
        C(f(33.96), 238.06),
        g,
        f"Channel {n} meter: peak, +3, 0, -3",
        leds=dict(
            count=4,
            pitch=4.97,
            y0=230.5,
            columns=[f(34.3)],
            w=4.0,
            d=4.0,
            colors=["#ff2a18", "#ff9a1e", "#c8e83a", "#c8e83a"],
            values=["PK!", "+3", "+0", "-3"],
        ),
    )
    P.put(
        "saddle_cap",
        f"ch{n}.fader",
        (
            cad(FX[n - 1]),
            photo(
                {1: 294.5, 2: 294.5, 3: 235.7, 4: 236.0, 5: 243.0, 6: 242.7}[n],
                "TOP",
                "white line of the cap as pictured from above",
                1,
            ),
        ),
        g,
        f"Channel fader {n}",
        slot=dict(x=FX[n - 1], y0=231.9, y1=297.95, w=3.02),
        scale=dict(x0=f(48.9), x1=f(53.4), y0=235.3, y1=290.7, bars=[235.3, 244.3, 253.2, 290.7]),
    )
    P.place("fader_body", f"ch{n}_fader_body", cad(FX[n - 1]), cad(264.91), HP, parent="cover")
    if n > 2:
        P.put("key_short", f"ch{n}.xfade_on", C(f(35.5), 267.4), g, f"Channel {n} to the crossfader", label="ON")
        P.put("led_green", f"ch{n}.x_led", C(f(29.47), 278.9), g, f"Channel {n} on side X", label="X")
        P.put("led_yellow", f"ch{n}.y_led", C(f(29.47), 283.89), g, f"Channel {n} on side Y", label="Y")
        P.put("key_short", f"ch{n}.xy", C(f(35.51), 290.92), g, f"Channel {n} side X or Y")
P.put(
    "meter_window",
    "monitor.meter_l",
    C(248.98, 51.2),
    "monitor",
    "Main meter, left",
    leds=dict(
        count=12,
        pitch=5.02,
        y0=23.3,
        columns=[249.0],
        w=4.0,
        d=4.0,
        colors=["#ff2a18"] + ["#ff9a1e"] * 3 + ["#d9f03a"] * 8,
        values=["+8!", "+5", "+3", "+1", "0", "-1", "-3", "-5", "-7", "-10", "-15", "-20"],
    ),
)
P.put(
    "meter_window",
    "monitor.meter_r",
    C(274.04, 51.2),
    "monitor",
    "Main meter, right",
    leds=dict(
        count=12,
        pitch=5.02,
        y0=23.3,
        columns=[274.0],
        w=4.0,
        d=4.0,
        colors=["#ff2a18"] + ["#ff9a1e"] * 3 + ["#d9f03a"] * 8,
        values=["+8!", "+5", "+3", "+1", "0", "-1", "-3", "-5", "-7", "-10", "-15", "-20"],
    ),
)
P.put("led_cue", "monitor.cue_led", C(244.53, 95.51), "monitor", "Cue active lamp", label="CUE")
kn("knob_tall", "monitor.level", 278.94, 107.61, "monitor", "Headphone level", "MONITOR")
P.put("key_oblong", "monitor.split_cue", C(275.55, 122.66), "monitor", "Split cue", label="SPLIT CUE")
P.put("key_oblong", "monitor.aux", C(275.55, 134.61), "monitor", "Aux to the headphones", label="AUX")
P.put("key_small", "booth.mono", C(274.04, 146.71), "booth", "Booth mono", label="MONO")
kn("knob_tall", "booth.level", 278.94, 158.73, "booth", "Booth level", "BOOTH")
P.put("led_red", "booth.mute_led", C(269.48, 171.72), "booth", "Booth mute lamp")
P.put("cap_out", "booth.mute", C(275.38, 171.66), "booth", "Booth mute", label="MUTE")
kn("knob_tall", "xfade.aux", 254.04, 190.8, "crossfader_extras", "Crossfader to aux", "AUX")
kn("knob_tall", "xfade.pan", 254.04, 215.75, "crossfader_extras", "Pan of the crossfader's aux", "PAN")
kn("knob_wide", "vcf.res", 254.04, 245.85, "vcf_response", "Filter resonance", "RES", "MILD to WILD, a dot in the middle")
for w, y in (("hpf", 265.9), ("bpf", 280.94), ("lpf", 295.91)):
    P.put("key_filter", f"vcf.{w}", C(249.21, y), "vcf_response", f"Filter {w.upper()}", label=w.upper())
kn("knob_tall", "master.level", 296.98, 231.78, "master", "Master level", "MASTER", "white ring with seven gaps")
for k, lx, bx, kx, side in (("l", 64.0, 54.04, 32.45, "left"), ("r", 220.98, 230.94, 252.53, "right")):
    P.put("led_blue", f"filter_{k}.led", C(lx, 314.67), f"filter_{side}", f"Filter lamp, {side}")
    P.put("cap_in", f"filter_{k}.on", C(bx, 320.72), f"filter_{side}", f"Filter on, {side}", label="ON")
    kn("knob_wide", f"filter_{k}.freq", kx, 324.2, f"filter_{side}", f"Filter frequency, {side}", None, "seven growing dots")
P.put("key_curve", "xfader.curve", C(72.98, 319.13), "crossfader", "Crossfader curve", label="CURVE")
P.put("led_green", "xfader.x_led", C(99.47, 314.67), "crossfader", "Side X active", label="X")
P.put("led_yellow", "xfader.y_led", C(185.51, 314.67), "crossfader", "Side Y active", label="Y")
P.put(
    "xfader_cap",
    "xfader.fader",
    (photo(142.7, "TOP", "middle of the slot", 0.4), photo(335.6, "HERO", "cap laid over the photo", 0.4)),
    "crossfader",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    cap=dict(w=XCAP["d"], d=XCAP["w"], h=XCAP["h"], color="#1a1a1b", finish="satin", line=True, line_color=WHITE),
    slot=dict(y=335.24, x0=116.4, x1=169.0, w=3.0),
)
P.place("xfader_body", "xfader_body", photo(142.7, "TOP", "middle of the slot", 0.4), cad(335.24), HP, parent="cover")
P.put("jack_top", "monitor.jack", C(295.02, 315.95), "monitor", "Headphones 6.35 mm")

# ---- 12. places: rear ------------------------------------------------------------------------------------------------------------------------
at = lambda k: (
    photo(U(k), "REAR", "centre on the wall, corrected for how far the piece stands out", 0.4),
    photo(V(k), "REAR", "centre on the wall, corrected for how far the piece stands out", 0.4),
)
for n in (3, 4, 5, 6):
    for k, nm, lab in (("ph", "phono", "PH"), ("ln", "line", "LINE")):
        P.put("rca_white", f"rear.in{n}_{nm}_l", at(f"{k}{n}_l"), "rear", f"Input {n} {nm}, left", face="rear", label=lab)
        P.put("rca_red", f"rear.in{n}_{nm}_r", at(f"{k}{n}_r"), "rear", f"Input {n} {nm}, right", face="rear", label=lab)
P.put("rca_white", "rear.record_l", at("rec_l"), "rear", "Record out, left", face="rear", label="RECORD OUT")
P.put("rca_red", "rear.record_r", at("rec_r"), "rear", "Record out, right", face="rear", label="RECORD OUT")
for k, nm, lab in (
    ("mono", "Mono out", "MONO OUT"),
    ("booth_l", "Booth out, left", "BOOTH"),
    ("booth_r", "Booth out, right", "BOOTH"),
    ("aux_l", "Aux out, left", "AUX OUT"),
    ("aux_r", "Aux out, right", "AUX OUT"),
    ("in2_l", "Input 2 line in, left or mono", "LINE"),
    ("in2_r", "Input 2 line in, right", "LINE"),
    ("in1_l", "Input 1 line in, left or mono", "LINE"),
    ("in1_r", "Input 1 line in, right", "LINE"),
):
    P.put("jack_rear", "rear." + k, at(k), "rear", nm, face="rear", label=lab)
P.put("xlr_male", "rear.mix_r", at("mix_r"), "rear", "Mix out, right", face="rear", label="RIGHT")
P.put("xlr_male", "rear.mix_l", at("mix_l"), "rear", "Mix out, left", face="rear", label="LEFT")
P.put("xlr_female", "rear.mic2", at("mic2"), "rear", "Microphone 2", face="rear", label="MIC")
P.put("xlr_female", "rear.mic1", at("mic1"), "rear", "Microphone 1", face="rear", label="MIC")
P.put("earth_post", "rear.earth_a", at("earth_a"), "rear", "Earth post", face="rear")
P.put("earth_post", "rear.earth_b", at("earth_b"), "rear", "Earth post", face="rear")
P.put("iec_inlet", "rear.mains", at("iec"), "rear", "Mains inlet", face="rear", label="AC MAINS IN ~")
P.put("fuse_holder", "rear.fuse", at("fuse"), "rear", "Mains fuse", face="rear", label="FUSE")
P.put("power_button", "rear.power", at("power"), "rear", "Power on / off", face="rear", label="ON")

exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "prints.py")).read())

# ---- 14. proof and words -----------------------------------------------------------------------------------------------------------------------
if os.path.exists(f"{RAW}/work/flat.json"):
    P.flat_file(
        "TOP",
        "work/flat.json",
        note="maker photo from straight above, laid flat (lens and tilt taken out); what is left are the tops of knobs and keys, which the camera sees displaced outward because they stand higher than the plate; printed marks agree to 0.1 mm",
    )
for k, src in (("hero", "HERO"), ("used", "U87"), ("front", "FRONT")):
    if os.path.exists(f"{RAW}/work/kcam_{k}.json"):
        P.camera_file(
            src,
            f"work/kcam_{k}.json",
            note={
                "hero": "camera without a lens term: right to 0.3 mm over the plate, but 1.0 mm off at the right rear corner and 1.8 mm at the left front corner (lens bend, radial term -0.068)",
                "used": "phone photo, camera without a lens term: right to 0.3 mm in the middle, 1 to 1.5 mm off at the other corners and 6.5 mm at the left front corner (lens bend, radial term +0.056). Do not measure in that corner",
                "front": "camera without a lens term: right to 0.2 mm over the plate, 0.6 to 0.8 mm off at the corners (radial term -0.064)",
            }[k],
        )
P.gaps = [
    "EDITION: three generations share the name. This packet is the revised XONE2:62 in dark slate, the one on all current maker photos. (1) 1999: brushed stainless plate, slide fader for the master at the right, other knobs with coloured pointers, white caps, 320 x 357 x 118 mm, 4 kg. (2) 2004: silver painted plate, rotary master, blue pointers and grey-skirted knobs, red print, longer rear text without the approval signs. (3) the dark plate. The metalwork of (2) and (3) is the same: the holes of the 2004 drawing fit the dark photos within 0.3 mm.",
    "METER SCALE: the maker's dark photo prints PK!, +3, +0, -3 beside the channel meters; used dark units print PK!, +6, 0, -15. The maker's print was taken.",
    "PENNY+GILES: used dark units carry the crossfader maker's script and the word Crossfader at the front right (about x 268 to 306, y 335 to 345); the maker's photo does not. Left out.",
    "CAMERAS: the three cameras carry no lens term. Away from the picture's corners they fit to 0.3 mm; at the left front corner of the case they are off by 1.8 mm (maker photo), 6.5 mm (used unit, phone) and 0.8 mm (maker photo from the front). All sizes were read with the lens term taken into account.",
    "SERVICE MANUAL: only links were found (manualslib and others did not let us read it), so there is no exploded view: inside parts, pan thickness and what lies below the plate are estimates. The service manual that could be loaded is that of the Xone:32.",
    "UNDERSIDE: seen straight on only on a silver revised unit and a stainless unit; feet and slots agree within 1 mm. A dark unit is seen from below at a flat angle: black, the same four feet and slot field, no label. Press marks could not be read there.",
    "RIGHT END: three lines of very small white print sit at its lower rear corner (y 2 to 119, z 6 to 13); no picture shows them sharp enough to read. The left end of a dark unit was seen only on a 600 px photo: it carries the maker's name and the same slots; the small print there was not seen.",
    "HEIGHTS: how far the XLR, mains and fuse pieces stand out is estimated; phono sockets, jacks and power button come from the shift between two straight photos (0.6 to 1.5 mm).",
    "REAR PRINT: the straight photo shows the print 0.1 degree turned against the edge of the plate (0.4 mm over the width). It was written as seen.",
    "REAR PRINT: the line DO NOT EXPOSE APPARATUS YO RAIN OR MOISTURE is printed with this slip on the maker's photo; it was written as printed.",
    "INPUT LAMPS: channels 1 and 2 light red, 3 to 6 yellow on two maker photos; one used unit (photo 898622) shows all six red.",
    "The drawing of the rear in the guide places the sockets up to 2 mm away from the photo and squeezes the height: the photo was used.",
    "Rack ears are an extra part (370 mm wide, holes 348 mm apart, M6) and were not measured.",
]
P.brief = dict(
    summary="Dark slate steel club mixer, 320 x 358 x 105 mm, six channel strips with white-ringed EQ knobs on a field of black dots, saddle fader caps, a second dot field for the filter response, two black filter boxes in the front corners.",
    start_from="allen-heath-xone-92 (same knobs, caps, feet, sockets and pan layout; this one is 17 mm higher and has other holes)",
    order=[
        "Pan with slots, notches and socket holes",
        "Top plate with its openings",
        "Print: black fields, black dots, white",
        "Knobs over hexagon nuts",
        "Keys, lamps, meter strips",
        "Fader caps",
        "Rear sockets and rear print",
    ],
    new_shapes=[
        "Wide off-white key with a narrow lamp window near its left side.",
        "Small square keys of three heights.",
        "Smoked meter strips with square lamps, flush in the plate.",
        "USER opening shaped like a 9-pin socket, closed by a light plate.",
    ],
)
P.play = [
    "PHONO/LINE or MIC/LINE: picks the input of the channel.",
    "HI, MID 1, MID 2, LO with EQ ON: four-band EQ that can be switched out.",
    "XFADE ON and X/Y: puts channels 3 to 6 on a side of the crossfader.",
    "CUE: sends the channel to the headphones; the CUE lamp lights.",
    "FILTER ON left and right with the two VCF knobs: filter on side X and on side Y.",
    "HPF, BPF, LPF: filter type; RES: from MILD to WILD.",
    "XFADE AUX and PAN: sends the crossfader's sound to the aux output.",
    "CURVE: crossfader curve, cut or blend.",
    "SPLIT CUE: cue in the left ear, programme in the right.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
