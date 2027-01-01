"""Keith McMillen Instruments K-Mix, first edition (2016, black, K-737). Run: /home/user/envs/measure/bin/python tools/packet.py
Needs the private raw folder /home/user/raw/kmi-k-mix/. The blue edition of 2021 has the same case and keys; what differs is in BLUE below.

How it was measured: four photos of one retail unit (Bonedo) were solved together on 71 printed labels and on the edges of the lid.
The print of the panel comes out of all four at the same place within 0.04 mm (median) and the lid edges within 0.05 mm of a
rectangle of 235.0 x 167.5 mm. Heights come from the shift between two of the photos and from the maker's straight end view."""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "kmi-k-mix"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
S = P.source
r2 = lambda v: round(float(v), 2)

# ================================================================================================================ 1. SOURCES
BON = "https://www.bonedo.de/artikel/keith-mcmillen-k-mix-test/"
S(
    "TOP",
    "googleapis_22_KeithMcMillan_Kmix.jpg",
    title="Bonedo test: black retail unit straight from above, 4272 px",
    tag="photo",
    tol=0.2,
)
S(
    "ANG",
    "bonedo_08_KeithMcMillan_Kmix.jpg",
    title="Bonedo test: black retail unit from the front and above, 5040 px",
    tag="photo",
    tol=0.2,
)
S("CL18", "bonedo_18_KeithMcMillan_Kmix.jpg", title="Bonedo test: keys and faders from close", tag="photo", tol=0.3)
S(
    "CL19",
    "bonedo_19_KeithMcMillan_Kmix.jpg",
    title="Bonedo test: rotary 4, pad of four keys and name print from close",
    tag="photo",
    tol=0.2,
)
S("CL21", "bonedo_21_KeithMcMillan_Kmix.jpg", title="Bonedo test: left rear corner from close", tag="photo", tol=0.2)
S("REAR", "bonedo_10_KeithMcMillan_Kmix.jpg", title="Bonedo test: rear wall straight on, 5040 px", tag="photo", tol=0.3)
S("REARL", "bonedo_11_KeithMcMillan_Kmix.jpg", title="Bonedo test: rear wall and plain left end", tag="photo", tol=0.5)
S("LIT", "bonedo_43_KeithMcMillan_Kmix.jpg", title="Bonedo test: lit in the dark, rotaries red, faders green to red")
S("BOX", "bonedo_06_KeithMcMillan_Kmix.jpg", title="Bonedo test: contents of the box")
S("RULER", "bonedo_31_KeithMcMillan_Kmix.jpg", title="Bonedo test: unit beside a folding ruler")
S("END", "synthtopia_k-mix-white-3.jpg", title="Maker press picture 2016: left end straight on", tag="photo", tol=0.3)
S(
    "PRESS",
    "synthtopia_whitebg_rightsideforward_02_KMix.jpg",
    title="Maker press picture 2016: from the front left, lit, 4785 px (early print)",
    tag="photo",
    tol=0.4,
)
S("PREAR", "synthtopia_k-mix-white-4.jpg", title="Maker press picture 2016: rear (early print: Expand / USB)")
S(
    "USED",
    "yimg_i-img1200x1200-1790156324827508wivkbv8.jpg",
    title="Used black unit: right end with the lock slot, keys from close",
    tag="photo",
    tol=0.8,
)
S("USEDL", "yimg_i-img1200x1200-1790156324827486i1gnlz8.jpg", title="Used black unit: left end from above")
S(
    "USEDR",
    "yimg_i-img1200x1200-1790156324827524d3rvsa8.jpg",
    title="Used black unit: rear and top from behind",
    tag="photo",
    tol=0.5,
)
S(
    "SHELL",
    "keithmcmillen_K-Mix-BLUE-Enclosure_05x.jpg",
    title="Maker spare part: empty case of the blue edition, every opening of the lid",
    tag="photo",
    tol=0.2,
)
S(
    "BTOP",
    "keithmcmillen_KMix_Blue_top_website_gallery.jpg",
    title="Maker picture of the blue edition: top, 5017 px",
    tag="photo",
    tol=0.3,
)
S(
    "BANG",
    "keithmcmillen_KMix_Blue_leftangle_website_gallery.jpg",
    title="Maker picture of the blue edition: from the front left, 5017 px",
    tag="photo",
    tol=0.3,
)
S(
    "BREAR",
    "keithmcmillen_KMix_Blue_ports_website_gallery.jpg",
    title="Maker picture of the blue edition: rear straight on, 5017 px",
    tag="photo",
    tol=0.3,
)
S(
    "UNDER",
    "marktplaats_242ebdfa-84d9-49a1-be3e-157f31bae8fe.jpg",
    title="Used blue unit: underside straight on, 1024 px",
    tag="photo",
    tol=1.0,
)
S(
    "UNDER2",
    "marktplaats_29070ffb-575e-4470-bb07-232612864302.jpg",
    title="Used blue unit: underside, second picture",
    tag="photo",
    tol=1.0,
)
S(
    "MAN",
    "manual/kmix-manual.pdf",
    page=53,
    title="Maker's manual p.53: drawing of the top with all names (illustration, up to 4 mm off in places)",
    tag="drw",
    tol=1.0,
)
S("MANR", "manual/kmix-manual.pdf", page=24, title="Maker's manual p.24: drawing of the rear (illustration)", tag="drw", tol=1.0)
S("MANL", "manual/kmix-manual.pdf", page=23, title="Maker's manual p.23: keys, LEDs, headphone jack")
S("MANB", "manual/kmix-manual.pdf", page=14, title="Maker's manual p.14: what is in the box")
S("SPEC", "manual/kmix_techspecs.pdf", page=1, title="Maker's technical specifications")
S("MTECH", url="https://musictech.com/reviews/k-mix-review/", title="MusicTech review: 235 x 167.5 x 40 mm", kind="page")
S(
    "RECO",
    url="https://recording.de/magazin/test-keith-mcmillen-k-mix.4522/",
    title="recording.de test: 235 x 167,5 x 40 mm, 709 g",
    kind="page",
)
S(
    "BLUEPG",
    url="https://www.synthtopia.com/content/2021/08/16/kmi-k-mix-blue-an-audio-swiss-army-knife/",
    title="Synthtopia: news of the blue edition",
    kind="page",
)

t_ = lambda v, how, tol=0.15: photo(v, "TOP+ANG", how, tol)
e_ = lambda v, how, tol=0.3: photo(v, "END", how, tol)
z_ = lambda v, how, tol=0.3: photo(v, "REAR", how, tol)
s_ = lambda v, how, tol=0.2: photo(v, "SHELL", how, tol)
u_ = lambda v, how, tol=1.0: photo(v, "UNDER+UNDER2", how, tol)

# ================================================================================================================ 2. BODY
W, D, H = tp(235.0, "MTECH+RECO"), tp(167.5, "MTECH+RECO"), tp(40.0, "MTECH+RECO")
FOOT = est(
    0.9,
    "published 40 mm less the case, 39.1 mm on two photos; the feet are too thin to be seen from the side. The manual draws 1.8 mm",
    0.5,
)
F0 = float(FOOT)
YB, ZF = 31.5, 14.47
P.slope(
    [
        (0, H),
        (photo(YB, "TOP+ANG+END", "bend: 31.5 from four solved photos, 31.6 on the end view", 0.4), H),
        (
            D,
            photo(
                ZF,
                "END",
                "slope of 10.65 degrees: lid edge and seam both 10.67 on the end view, 10.63 in the four solved photos",
                0.4,
            ),
        ),
    ],
    "END+TOP+ANG",
    tol=0.4,
)
LEAN = math.radians(10.63)
CL = math.cos(LEAN)
P.identity = dict(
    brand="Keith McMillen Instruments",
    model="K-Mix",
    maker="Keith McMillen Instruments",
    category="mixer",
    decks=0,
    mixer_channels=8,
    year_released=pub(2016, "MAN"),
    status="replaced by the blue edition (2021)",
    product_no="K-737",
    variants=["first edition, black, 2016 (this packet)", "blue edition, 2021"],
    colours=["black"],
)
INK, PANEL, SIL, CAP = "#d3d6d4", "#2f3032", "#cfd4d3", "#29292b"
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=t_(8.5, "lid corner from above", 0.5),
    published=dict(width_mm=W, depth_mm=D, height_mm=H, weight_kg=tp(0.709, "RECO")),
    measured=dict(
        case_height_without_feet_mm=photo(39.1, "REAR+END", "lower edge of the tub to the rear strip of the lid", 0.4),
        front_edge_height_mm=photo(ZF, "END", "lid at the front edge", 0.4),
        slope_deg=photo(10.65, "END+TOP+ANG", "", 0.15),
        seam_below_top_mm=e_(2.8, "middle of the dark seam below the top face", 0.3),
    ),
    feet=dict(count=4, dia_mm=10, centres_mm=[[19.7, 10.9], [214.9, 11.3], [16.0, 146.7], [220.6, 147.0]]),
    engine=dict(body_color="#2b2c2e", face_color=PANEL, top_color=PANEL, legend_color=INK, top_roughness=0.75, top_metalness=0.0),
)
P.materials = [
    dict(
        part="lid and tub",
        material="plastic with a rubbery black soft-touch paint",
        finish="matt, velvety; wears to grey-green spots at the edges on used units",
        color=PANEL,
        src="TOP+USED",
    ),
    dict(
        part="keys, faders, rotaries",
        material="translucent white silicone, key tops printed black with clear letters",
        finish="matt",
        color="#e4e7e6",
        src="CL19+CL18",
    ),
]
P.specs = dict(
    power="5 V, 1.5 A supply on the micro-USB or mini-USB socket, or USB bus",
    weight_kg=tp(0.709, "RECO"),
    channels="8 in, 10 out",
    faders="9 touch faders, 75 mm; 12 LEDs in each channel fader, 24 in the master",
    rotaries="4 touch rotaries, 360 degrees, 16 LEDs each",
    keys="9 channel keys, 4 keys of the pad, 17 function keys",
)
P.io = [
    dict(panel="rear", what="XLR / 6.35 mm combo inputs 1 and 2", count=2),
    dict(panel="rear", what="6.35 mm TRS inputs 3 to 8", count=6),
    dict(panel="rear", what="6.35 mm TRS outputs 1 to 8", count=8),
    dict(panel="rear", what="mini-USB: Control", count=1),
    dict(panel="rear", what="micro-USB: Audio", count=1),
    dict(panel="front", what="3.5 mm headphone jack", count=1),
    dict(panel="right", what="Kensington lock slot", count=1),
]
P.check("length of a touch fader along the slope against the published 75 mm", (159.9 - 86.5) / CL, 75, "SPEC", 1.0)
P.check("width of the lid in the solved top photo, depth given", 235.05, 235.0, "MTECH", 0.3)
P.check(
    "height of the case WITHOUT feet on two photos against the published total; the rest was taken as the feet, so this does not prove their height",
    39.1,
    40.0,
    "MTECH",
    3.0,
)
P.check("depth of the drawing in the manual scaled on the width", 166.11, 167.5, "MTECH", 1.0)

# ================================================================================================================ 3. PIECES
X = lambda i: r2(33.0 + 17.95 * i)  # columns of keys and faders
YK, YF0, YF1 = 78.8, 86.5, 159.9
YF = (YF0 + YF1) / 2
RX = [41.95, 77.8, 113.65, 149.5]
YR = 53.5
JX = dict(o1=212.8, o3=195.95, o5=179.1, o7=162.2, i7=110.55, i5=93.65, i3=76.65)
JZ = (29.75, 13.3)
CX = dict(c1=26.0, c2=53.25)
CZ = 21.85
SCREWS = [
    (7.7, 10.0),
    (227.4, 10.0),
    (127.0, 18.7),
    (95.3, 65.2),
    (6.9, 77.4),
    (227.9, 77.6),
    (20.8, 159.2),
    (131.4, 160.2),
    (228.8, 159.5),
]
back = lambda x, z, q: dict(q, at=[r2(x - 117.5), -86.0, r2(z - F0)], axis=[0, 1, 0], cut=True)
tub = [
    dict(inset=[[3.0, 0], [1.7, 0.4], [1.0, 1.3], [0.7, 2.6], [0.1, 36.0]], w=235.0, d=167.5, r=8.5),
    dict(
        side=[[YB - 83.75, 36.0], [84.75, r2(36.0 - (168.5 - YB) * math.tan(LEAN))], [84.75, 60], [YB - 83.75, 60]],
        w=240,
        cut=True,
    ),
    dict(inset=[[0, 0], [0, 40]], w=229.6, d=162.1, r=6.0, at=[0, 0, 2.5], cut=True),
]
tub += [dict(cyl=[8.5, 8.0], at=[r2(x - 117.5), r2(y - 83.75), 1.0]) for x, y in SCREWS]
tub += [dict(cyl=[5.4, 8.0], at=[r2(x - 117.5), r2(y - 83.75), -1.0], cut=True) for x, y in SCREWS]
tub += [back(x, z, dict(cyl=[11.9, 6.0])) for x in JX.values() for z in JZ] + [
    back(x, CZ, dict(cyl=[24.3, 6.0])) for x in CX.values()
]
tub += [
    dict(box=[8.4, 6.0, 4.4], r=0.6, at=[r2(142.7 - 117.5), -83.0, r2(6.85 - F0)], cut=True),
    dict(box=[8.4, 6.0, 3.3], r=0.6, at=[r2(128.35 - 117.5), -83.0, r2(5.35 - F0)], cut=True),
]
tub += [
    dict(cyl=[5.1, 6.0], at=[r2(206.0 - 117.5), 80.0, r2(9.4 - F0)], axis=[0, 1, 0], cut=True),
    dict(box=[6.0, 3.0, 7.0], r=1.0, at=[117.0, r2(19.9 - 83.75), r2(18.4 - F0)], cut=True),
]
P.part(
    "tub",
    "Lower case: tub with floor and all four walls",
    "chassis",
    dict(w=W, d=D, h=photo(36.0, "REAR+END", "floor to the seam at the rear", 0.4)),
    dims=dict(
        corner_r=t_(8.5, "as the lid", 0.5),
        wall_draft=z_(0.6, "ends lean in by so much from the seam to the floor", 0.2),
        floor_edge_r=z_(2.5, "rounded lower edge", 0.6),
        front_h=photo(10.4, "END", "wall height at the front", 0.4),
        wall=est(2.7, "usual wall of a moulded case", 0.7),
        seam_gap=z_(0.6, "open groove between lid and tub, seen at the corners", 0.15),
        screw_hole_dia=u_(5.4, "dark round recess", 0.8),
        socket_hole_dia=z_(11.9, "recess round every 6.35 mm jack", 0.15),
        combo_hole_dia=z_(24.3, "recess round the combo", 0.3),
    ),
    profile=dict(kind="solids", solids=tub, base="underside of the case, on the feet", c="photo", src="REAR+END+UNDER", tol=0.5),
    look=dict(type="chassis"),
    material="ABS or similar plastic (est), black soft-touch paint",
    colour="#2b2c2e",
    finish="matt, velvety",
    detail=[
        "Walls and floor are one moulding; there is no separate bottom plate.",
        "Thin ribs cross the floor diagonally and round bosses stand on it (seen through the openings of the empty case).",
    ],
    refs=[
        ("REAR", "rear wall, seam, draft of the ends"),
        ("END", "end outline"),
        ("UNDER", "floor, screws, feet, label"),
        ("SHELL", "inside with ribs and bosses"),
        ("USED", "right end"),
    ],
    build=[
        "Rounded tub 235 x 167.5 mm, walls lean in 0.6 mm toward the floor, lower edge rounded 2.5 mm.",
        "Cut its top edge parallel to the lid, 3.1 mm below the top face: level for 31.5 mm, then 10.65 degrees down.",
        "Leave the 0.6 mm groove to the lid open: it is a clear dark line all round.",
        "Cut the rear sockets, the front jack, the lock slot and nine screw holes.",
    ],
    unknown=["wall thickness", "place of the ribs", "whether the black edition has a texture under the paint"],
)
P.part(
    "top_cover",
    "Lid with all openings",
    "plate",
    dict(w=W, d=D, h=e_(2.5, "top face to the seam", 0.3)),
    dims=dict(
        corner_r=t_(8.5, "corner from above", 0.5),
        edge_r=photo(1.6, "END+REAR", "rounding of the upper edge", 0.3),
        opening_edge_r=s_(0.4, "bright rounded edge of every opening", 0.15),
        bend_r=est(3.0, "the bend shows as a soft shadow, no sharp line", 2.0),
    ),
    look=dict(type="plate"),
    material="ABS or similar plastic (est), black soft-touch paint",
    colour=PANEL,
    finish="matt, velvety; fine grain",
    detail=[
        "All lettering is a geometric sans of even stroke with round o and pointed M (Futura-like), widely spaced; the test build uses another font inside the measured boxes.",
        "One moulding: a level strip of 31.5 mm at the rear, then the panel, 10.65 degrees down toward the player.",
        "The hole of the pad of four keys is one square of 19.9 mm turned by 45 degrees (28.2 mm from tip to tip, corners rounded about 1.2 mm), centre x 187.85, y 53.5. The builder of the packet has no turned openings, so it is not in assembly.json: cut it by hand.",
    ],
    refs=[("TOP", "print and finish"), ("SHELL", "every opening, empty"), ("END", "outline"), ("USED", "wear and edge")],
    build=[
        "Plate with rounded corners, bend it at y 31.5.",
        "Round the upper outer edge 1.6 mm and the edge of every opening 0.4 mm.",
        "Cut all openings square to the slope, also the turned square for the pad.",
        "Print in off-white.",
    ],
    unknown=["thickness of the plate behind its skirt"],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=u_(10.0, "dark grey patch; 9.94 wide in the rear drawing of the manual", 1.0), h=FOOT),
    profile=dict(
        kind="revolve", rz=[[0, 0], [4.6, 0], [5.0, 0.3], [5.0, F0], [0, F0]], base="desk", c="est", src="UNDER", tol=0.5
    ),
    look=dict(type="foot"),
    material="rubber, stuck on (est)",
    colour="#3a3a3c",
    finish="matt",
    refs=[
        ("UNDER", "place and size"),
        ("UNDER2", "second view"),
        ("MANR", "drawn under the case"),
        ("SHELL", "the spare case comes with its feet, says the maker"),
    ],
    build=["Flat round pad."],
    unknown=["height within 0.5 mm", "round or slightly square: the photo is not sharp enough"],
)
P.part(
    "case_screw",
    "Screw of the case, deep in its hole",
    "screw",
    dict(
        dia=est(4.6, "head of an M2.5 or 2.6 mm self-tapping screw that fits the 5.4 mm hole", 0.8), h=est(1.6, "pan head", 0.5)
    ),
    dims=dict(
        hole_dia=u_(5.4, "dark recess", 0.8),
        depth_below_floor=est(2.5, "heads are not seen at all in one picture, a glint in the other", 1.5),
    ),
    profile=dict(
        kind="revolve",
        rz=[[0, 0], [2.3, 0], [2.3, 1.0], [1.7, 1.6], [0, 1.6]],
        base="under the head",
        c="est",
        src="UNDER",
        tol=0.8,
    ),
    look=dict(type="screw"),
    colour="#1a1a1c",
    finish="black",
    material="steel, blackened (estimate: only a dark glint is seen)",
    refs=[("UNDER", "nine dark holes"), ("UNDER2", "second view")],
    build=["Nine screws, heads about 2.5 mm inside the floor."],
    unknown=["kind of drive", "thread"],
)
P.part(
    "rating_label",
    "Rating label under the unit",
    "label",
    dict(w=u_(49.2, "label", 1.0), d=u_(23.1, "label", 1.0), h=est(0.1, "sticker", 0.05)),
    look=dict(type="label"),
    profile=dict(
        kind="solids",
        solids=[dict(box=[49.2, 23.1, 0.1], r=0.5), dict(box=[25.0, 8.4, 0.02], at=[11.8, 1.0, 0.1], colour="#dcdcd6")],
        base="floor of the case",
        c="photo",
        src="UNDER",
        tol=1.0,
    ),
    material="printed foil",
    colour="#3b3a35",
    finish="half gloss, light text, white field with the serial number",
    refs=[("UNDER", "place, size, layout"), ("UNDER2", "second view")],
    build=[
        "Dark sticker with a white field on the right for the serial number; leave the maker's name and the approval signs blank."
    ],
    unknown=["text: too small to read", "whether the black edition has the same label in the same place"],
)
# ---- keys
WHITE = dict(
    material="translucent white silicone; black printed top with clear lettering",
    colour="#cfd4d3",
    finish="matt; soft light grey when off",
)
CAPH = 2.05
P.part(
    "rotary_pad",
    "Touch rotary",
    "pad",
    dict(dia=t_(29.6, "white disc", 0.2), h=est(0.02, "the disc lies below the panel, nothing stands up", 0.02)),
    dims=dict(
        opening_dia=s_(30.4, "opening in the empty lid, four measured 30.1 to 30.4", 0.2),
        below_panel=photo(
            0.65, "TOP+ANG", "the edge of the disc moves between the two photos like a point 0.65 mm below the panel", 0.3
        ),
        led_count=pub(16, "SPEC"),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, -2.6], [14.8, -2.6], [14.8, -1.2], [14.65, -0.85], [14.3, -0.65], [0, -0.6]], colour="#e9ebe8")],
        base="panel",
        c="photo",
        src="TOP+ANG+CL19",
        tol=0.3,
    ),
    look=dict(type="touch_strip", style="round touch pad", light="#ff2233", photo_color="#e9ebe8"),
    material="translucent white silicone",
    colour="#e9ebe8",
    finish="matt, plain, no marks; its outer 2 mm fall off softly",
    light=dict(colour="#ff2233", where="ring of 16 LEDs behind the edge: glows from the edge inward, about 4 mm", count=16),
    motion=dict(kind="touch", travel_mm=0),
    detail=[
        "Smooth and flat, no pointer and no groove.",
        "A dark gap of 0.4 mm runs round it; seen at an angle the pale side of the silicone shows in the gap.",
    ],
    refs=[
        ("CL19", "disc and gap"),
        ("CL21", "from the left rear"),
        ("SHELL", "its opening"),
        ("LIT", "lit red"),
        ("BANG", "two red spots at the edge"),
    ],
    build=[
        "Disc 29.6 mm, 0.6 mm below the panel, edge rounded.",
        "Light it from below along the edge: red for the position, dark in the middle.",
    ],
    unknown=["how far the disc sinks under a finger"],
)
# touch fader: outline from above (bowed ends) and its long side view
end = [(0, 0), (1.0, 0.08), (2.0, 0.35), (3.0, 0.9), (3.8, 1.7), (4.4, 2.7), (4.75, 3.9), (4.82, 5.0)]
L2 = 37.4
up = [(x, -L2 + d) for x, d in end]
FO = (
    [[r2(-x), r2(y)] for x, y in up[::-1]]
    + [[r2(x), r2(y)] for x, y in up[1:]]
    + [[r2(x), r2(-y)] for x, y in up[::-1]]
    + [[r2(-x), r2(-y)] for x, y in up[1:]]
)
rise = [
    (-37.4, 1.9),
    (-36.9, 2.3),
    (-36.0, 2.3),
    (-34.5, 1.9),
    (-33.0, 1.5),
    (-31.5, 1.3),
    (-29, 1.35),
    (-24, 1.7),
    (-16, 2.35),
    (-8, 2.85),
    (0, 3.0),
    (8, 2.85),
    (16, 2.35),
    (24, 1.7),
    (29, 1.35),
    (31.5, 1.3),
    (33.0, 1.5),
    (34.5, 1.9),
    (36.0, 2.3),
    (36.9, 2.3),
    (37.4, 1.9),
]
long = lambda lift: dict(side=[[-37.5, -1.6]] + [[a, r2(b + lift)] for a, b in rise] + [[37.5, -1.6]], w=12)


def stad(x, y0, y1, n=8):
    return [[r2(x * math.cos(a)), r2(y0 + x + x * math.sin(a))] for a in [math.pi + math.pi * i / n for i in range(n + 1)]] + [
        [r2(x * math.cos(a)), r2(y1 - x + x * math.sin(a))] for a in [math.pi * i / n for i in range(n + 1)]
    ]


s0 = lambda y: r2((y - YF) / CL)
G0, G1 = s0(91.5), s0(154.6)
ridges = [
    dict(xy=stad(3.27, G0, G1), holes=[stad(2.73, r2(G0 + 0.54), r2(G1 - 0.54))], h=5.0, at=[0, 0, -1.5], within=long(0.12)),
    dict(
        xy=stad(1.77, r2(G0 + 1.5), r2(G1 - 1.5)),
        holes=[stad(1.23, r2(G0 + 2.04), r2(G1 - 2.04))],
        h=5.0,
        at=[0, 0, -1.5],
        within=long(0.12),
    ),
    dict(box=[0.54, r2(s0(151.8) - s0(94.5)), 5.0], r=0.2, at=[0, r2((s0(151.8) + s0(94.5)) / 2), -1.5], within=long(0.12)),
]
P.part(
    "touch_fader",
    "Touch fader",
    "pad",
    dict(
        w=t_(9.65, "white bar", 0.15),
        d=t_(r2((YF1 - YF0) / CL), "end to end along the slope; the maker says 75 mm", 0.3),
        h=e_(3.0, "highest point in the middle of the bar on the end view", 0.5),
    ),
    dims=dict(
        opening_w=s_(10.1, "opening in the empty lid", 0.2),
        opening_d=s_(75.2, "along the slope", 0.3),
        opening_corner_r=s_(4.4, "bowed ends", 0.6),
        corner_r=t_(4.4, "bowed ends", 0.6),
        end_h=photo(2.3, "TOP+ANG", "raised lip at both ends: nine faders 2.3 to 2.6", 0.25),
        dip_h=e_(1.3, "lowest place just inside the lips", 0.4),
        ridge_w=t_(0.55, "raised lines", 0.12),
        ridge_h=est(0.12, "they only show in raking light", 0.08),
        ridge_pitch=t_(1.5, "five lines: middle, 1.5 and 3.0 mm to both sides", 0.05),
        gap_at_y=t_(107.6, "all five lines are broken here for 1.2 mm", 0.2),
        led_count=pub(12, "SPEC"),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(xy=FO, h=5.0, at=[0, 0, -1.6], within=long(0))]
        + ridges
        + [dict(box=[7.4, 1.25, 0.12], at=[0, s0(107.6), 1.84], colour="#eceeea")],
        base="panel",
        c="photo",
        src="TOP+ANG+END",
        tol=0.4,
    ),
    look=dict(type="touch_strip", light="#7ddc2a", photo_color="#eceeea"),
    material="translucent white silicone",
    colour="#eceeea",
    finish="matt, evenly white when off",
    light=dict(
        colour="#7ddc2a", where="LEDs behind the bar: green in the lower part, amber, red at the top; soft borders", count=12
    ),
    motion=dict(kind="touch", travel_mm=0),
    detail=[
        "Seen from the side the bar is an arch: 3 mm high in the middle, 1.3 mm near the ends, then a lip that turns up to 2.3 mm.",
        "Two closed loops and one middle line stand up a little; they are broken 21 mm from the rear end, where a finger feels the unity mark.",
        "The rear lip is the Solo key and the front lip the Mute key.",
    ],
    refs=[
        ("TOP", "outline and lines"),
        ("END", "arch and lips in profile"),
        ("BANG", "lit, with the loops"),
        ("PRESS", "front lips from close"),
        ("SHELL", "its opening"),
        ("CL18", "outline"),
    ],
    build=[
        "Bar 9.65 x 74.7 mm with bowed ends; bend its top as the side view says.",
        "Add the loops with 0.12 mm height, leave the gap at y 107.6.",
        "Let the light come from inside, brightest along the middle.",
    ],
    unknown=["height of the raised lines", "whether the top is also slightly round across"],
)
bow = lambda w, d, b, r=1.1: [[r2(px), r2(py)] for px, py in bowed(w, d, b, r)]


def bowed(w, d, b, r, n=9):
    """a rounded rectangle whose four sides bulge by b"""
    out = []
    a, c = w / 2 - b, d / 2 - b
    k = r * 0.75
    side = lambda p, q, nx, ny: [
        (p[0] + (q[0] - p[0]) * t + nx * b * 4 * t * (1 - t), p[1] + (q[1] - p[1]) * t + ny * b * 4 * t * (1 - t))
        for t in [i / n for i in range(n + 1)]
    ]
    out += (
        side((-a + k, -c), (a - k, -c), 0, -1)
        + [(a - k * 0.3, -c + k * 0.3)]
        + side((a, -c + k), (a, c - k), 1, 0)
        + [(a - k * 0.3, c - k * 0.3)]
    )
    out += (
        side((a - k, c), (-a + k, c), 0, 1)
        + [(-a + k * 0.3, c - k * 0.3)]
        + side((-a, c - k), (-a, -c + k), -1, 0)
        + [(-a + k * 0.3, -c + k * 0.3)]
    )
    return out


def rect_key(id, name, w, d, cw, cd, ow, od, cap, **kw):
    P.part(
        id,
        name,
        "button",
        dict(
            w=t_(w, "white body", 0.25),
            d=t_(d, "white body, along the slope", 0.25),
            h=t_(CAPH, "seventeen keys measured between two photos: 1.8 to 2.2", 0.15),
            corner_r=t_(1.0, "", 0.3),
        ),
        dims=dict(
            opening_w=s_(ow, "opening in the empty lid", 0.2),
            opening_d=s_(od, "along the slope", 0.2),
            opening_corner_r=s_(1.0, "", 0.3),
            cap_w=t_(cw, "black printed top", 0.1),
            cap_d=t_(cd, "black printed top", 0.1),
            side_bow=t_(0.35, "all four sides bulge", 0.12),
        ),
        profile=dict(
            kind="solids",
            solids=[
                dict(xy=bow(w, d, 0.35), h=3.3, at=[0, 0, -1.6]),
                dict(xy=bow(r2(w - 0.35), r2(d - 0.35), 0.35), h=0.33, at=[0, 0, 1.7]),
                dict(xy=bow(cw, cd, 0.3), h=0.02, at=[0, 0, 2.03], colour=CAP),
            ],
            base="panel",
            c="photo",
            src="TOP+ANG+END",
            tol=0.2,
        ),
        look=dict(type="button", style="framed", light="#59e02a", cap_color=CAP),
        light=dict(colour="#59e02a", where="white rim and lettering"),
        motion=dict(kind="press", axis="z", travel_mm=est(1.0, "silicone key over a sensor", 0.6)),
        build=[
            "Straight-sided block with four slightly bulging sides, upper edge rounded 0.35 mm.",
            "Lay the black print on top; it leaves a white rim of about 0.3 mm.",
            "Letters are clear: they light up with the rim.",
        ],
        unknown=["key travel"],
        **WHITE,
        **kw,
    )


rect_key(
    "channel_key",
    "Channel key",
    9.6,
    7.9,
    8.95,
    7.0,
    10.0,
    8.1,
    CAP,
    detail=[
        "Keys 1 to 8 and Master are the same piece; on the unit in the photos the black print of Master sits 0.5 mm too far right and runs over the edge."
    ],
    refs=[("TOP", "from above"), ("ANG", "front side"), ("CL18", "from close"), ("END", "profile"), ("SHELL", "its opening")],
)
rect_key(
    "preset_key",
    "Preset key",
    22.3,
    7.9,
    21.4,
    6.85,
    22.8,
    8.1,
    CAP,
    refs=[
        ("TOP", "from above"),
        ("ANG", "front side"),
        ("CL18", "from close"),
        ("USED", "end of the key"),
        ("SHELL", "its opening"),
    ],
)
P.part(
    "round_key",
    "Round key",
    "button",
    dict(
        dia=photo(7.7, "TOP+ANG+END", "white body: 7.8 to 8.0 with its shadow from above, 7.6 on the end view", 0.25),
        h=t_(CAPH, "between two photos", 0.15),
    ),
    dims=dict(
        opening_dia=s_(8.45, "seventeen openings: 8.3 to 8.5", 0.1),
        cap_dia=t_(6.68, "black printed top, seventeen keys: 6.6 to 6.7", 0.05),
        edge_r=e_(0.35, "upper edge", 0.15),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, -1.6], [3.85, -1.6], [3.82, 1.6], [3.72, 1.92], [3.5, 2.03], [0, 2.03]]),
            dict(cyl=[6.68, 0.02], at=[0, 0, 2.03], colour=CAP),
        ],
        base="panel",
        c="photo",
        src="TOP+ANG+END",
        tol=0.2,
    ),
    look=dict(type="button", style="round_icon", light="#2a4bff", cap_color=CAP),
    light=dict(colour="#2a4bff", where="white rim and lettering; the key that is on shines light blue"),
    motion=dict(kind="press", axis="z", travel_mm=est(1.0, "silicone key over a sensor", 0.6)),
    refs=[
        ("TOP", "from above"),
        ("ANG", "front side"),
        ("CL18", "twelve of them from close"),
        ("CL21", "power key"),
        ("END", "profile: four keys in a row"),
        ("SHELL", "its opening"),
    ],
    build=["Turn the profile.", "Black printed disc 6.68 mm on top.", "Letters are clear."],
    unknown=["key travel"],
    **WHITE,
)
KS = 9.1
P.part(
    "pad_key",
    "Key of the four-key pad",
    "button",
    dict(
        w=t_(KS, "side of the square", 0.15),
        d=t_(KS, "side of the square", 0.15),
        h=t_(CAPH, "four keys: 2.08 to 2.13", 0.12),
        corner_r=t_(0.6, "", 0.3),
    ),
    dims=dict(cap_w=t_(8.6, "black printed top", 0.15), gap=t_(1.15, "between two keys", 0.1)),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, 0.3], [0, 1.75], [0.12, 1.95], [0.3, 2.03]], w=KS, d=KS, r=0.6),
            dict(inset=[[0, 0], [0, 0.3]], w=KS, d=KS, r=0.6),
            dict(inset=[[0, 0], [0, 0.02]], w=8.6, d=8.6, r=0.5, at=[0, 0, 2.03], colour=CAP),
        ],
        base="panel",
        c="photo",
        src="TOP+ANG+CL19",
        tol=0.2,
    ),
    look=dict(type="button", style="framed_icon", light="#59e02a", cap_color=CAP),
    light=dict(colour="#59e02a", where="cross between the keys, rim and sign; red, green and amber on press pictures"),
    motion=dict(kind="press", axis="z", travel_mm=est(1.0, "silicone key over a sensor", 0.6)),
    refs=[
        ("CL19", "all four from close"),
        ("TOP", "from above"),
        ("ANG", "front sides"),
        ("USED", "height and gaps"),
        ("SHELL", "the common opening"),
    ],
    build=["Four square blocks turned by 45 degrees on one common web.", "Black top with the outline of the sign left clear."],
    unknown=["key travel"],
    **WHITE,
)
P.part(
    "pad_web",
    "Web under the four pad keys",
    "light",
    dict(
        w=t_(19.35, "outside of the four keys", 0.2),
        d=t_(19.35, "outside of the four keys", 0.2),
        h=est(0.3, "the gaps look about 1.7 mm deep: walls bright, floor in shade", 0.7),
    ),
    dims=dict(
        hole_side=s_(19.9, "square opening in the lid, turned by 45 degrees; 28.2 mm from tip to tip", 0.2),
        hole_corner_r=s_(1.2, "", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[0, 0], [0, 0.3]], w=19.35, d=19.35, r=0.6)],
        base="panel",
        c="photo",
        src="CL19+TOP",
        tol=0.4,
    ),
    look=dict(type="light"),
    light=dict(colour="#59e02a", where="shows as a bright cross between the keys"),
    refs=[("CL19", "cross between the keys"), ("ANG", "from the front"), ("SHELL", "the opening")],
    build=["One sheet that joins the four keys; the lit cross."],
    unknown=["true depth of the web"],
    material="translucent white silicone",
    colour="#c9d2c4",
    finish="matt",
)
P.part(
    "led",
    "Indicator LED lens",
    "led",
    dict(
        dia=t_(1.75, "pale lens; 1.6 to 1.8 on sixteen", 0.12),
        h=est(0.02, "end of the light guide, level or a little sunk", 0.02),
    ),
    dims=dict(
        opening_dia=s_(2.0, "holes in the empty lid", 0.12),
        below_panel=t_(0.35, "moves between the photos like a point below the panel", 0.25),
    ),
    profile=dict(kind="solids", solids=[dict(cyl=[1.8, 2.3], at=[0, 0, -2.6])], base="panel", c="photo", src="TOP+ANG", tol=0.25),
    look=dict(type="led", light="#3a6bff"),
    light=dict(colour="#3a6bff", where="Mixer and Interface blue; +48V and the parameter LEDs: colour not seen on a real unit"),
    material="clear or milky light guide (est)",
    colour="#a9b3b6",
    finish="milky, pale grey when off",
    refs=[("TOP", "all sixteen"), ("CL21", "from close"), ("SHELL", "holes"), ("PRESS", "off")],
    build=["Short round rod, 0.3 mm below the panel."],
)
P.part(
    "key_mat",
    "Silicone key mat and board under the lid (only what shows in the gaps)",
    "other",
    dict(
        w=est(222.0, "fills the lid", 6),
        d=est(126.0, "from behind the rotaries to in front of the faders, along the slope", 6),
        h=est(0.8, "sheet", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(box=[222.0, 126.0, 0.8], r=2, colour="#141416")],
        base="under the lid",
        c="est",
        src="CL19",
        tol=3,
    ),
    look=dict(type="other"),
    material="silicone sheet (est)",
    colour="#141416",
    finish="dark gap",
    refs=[("CL19", "dark gap round the disc"), ("SHELL", "the lid without it")],
    build=["A dark floor 3 mm under the panel: it closes the gaps round the keys."],
    unknown=["real shape: no picture of the inside with the electronics was found"],
)
# ---- sockets
P.part(
    "trs_jack",
    "6.35 mm TRS jack",
    "socket",
    dict(
        dia=z_(9.7, "bright ring, fourteen jacks: 9.6 to 9.8", 0.1),
        protrude=est(0.3, "ring about level with the wall in its recess", 0.6),
    ),
    dims=dict(recess_dia=z_(11.9, "dark gap round the ring", 0.1), bore=z_(6.9, "dark bore: 6.8 to 7.0", 0.15)),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[11.8, 1.0], at=[0, 0, -3.0], colour="#121214"),
            dict(rz=[[3.45, -2.5], [4.85, -2.5], [4.85, 0.1], [4.6, 0.3], [4.1, 0.3], [3.45, -0.6], [3.45, -2.5]], metal=True),
            dict(cyl=[6.9, 0.3], at=[0, 0, -2.4], colour="#0a0a0b"),
        ],
        base="outer face of the wall",
        c="photo",
        src="REAR",
        tol=0.4,
    ),
    look=dict(type="socket", style="jack_6_35"),
    standard="jack-6.35-trs",
    material="nickel plated bush in black plastic",
    colour="#d8d4cc",
    finish="bright nickel, cone inside",
    refs=[
        ("REAR", "all fourteen straight on"),
        ("BREAR", "from close, blue edition"),
        ("REARL", "from the side"),
        ("USEDR", "from above"),
    ],
    build=["Dark round recess 11.9 mm, bright ring 9.7 mm with a cone down to 6.9 mm.", "No nut and no washer."],
    unknown=["depth of the ring within 0.6 mm"],
)
combo = [
    dict(
        rz=[[0, -3.0], [12.1, -3.0], [12.1, 0.1], [11.7, 0.5], [10.4, 0.5], [9.95, 0.1], [9.95, -2.6], [0, -2.6]],
        colour="#2a2a2c",
    ),
    dict(cyl=[15.3, 2.0], at=[0, 0, -2.6], colour="#3a3b3d"),
    dict(box=[11.0, 2.6, 0.6], at=[0, -9.6, -0.1], colour="#0d0d0e"),
    dict(cyl=[6.9, 0.1], at=[0, -0.4, -0.6], colour="#050506"),
] + [dict(cyl=[3.0, 0.1], at=[x, y, -0.6], colour="#050506") for x, y in ((-3.75, -0.4), (3.75, -0.4), (0, 3.8))]
P.part(
    "combo_jack",
    "XLR / 6.35 mm combo socket",
    "socket",
    dict(dia=z_(24.2, "outer ring", 0.3), protrude=z_(0.5, "rounded collar just in front of the wall", 0.5)),
    dims=dict(
        recess_dia=z_(24.3, "dark line round the collar", 0.3),
        throat_dia=z_(19.95, "inside of the collar", 0.2),
        insert_dia=z_(15.3, "round insert with the holes", 0.2),
        jack_bore=z_(6.9, "middle hole", 0.3),
        pin_hole=z_(3.0, "three pin holes, 3.75 mm from the middle", 0.3),
        latch_w=z_(11.0, "dark notch at the top", 0.5),
    ),
    profile=dict(kind="solids", solids=combo, base="outer face of the wall", c="photo", src="REAR", tol=0.5),
    look=dict(type="socket", style="combo"),
    standard="combo-xlr-jack",
    material="black plastic",
    colour="#2a2a2c",
    finish="satin",
    detail=["No screws show: the socket is held from inside."],
    refs=[
        ("REAR", "both straight on"),
        ("BREAR", "from close, blue edition"),
        ("REARL", "from the side"),
        ("USEDR", "from above, gold contact inside"),
    ],
    build=["Collar, dark ring, insert with one 6.9 mm bore and three pin holes at left, right and below, latch notch above."],
    unknown=["depth of the insert"],
)
P.part(
    "usb_mini",
    "Mini-USB socket",
    "socket",
    dict(w=z_(7.85, "metal shell", 0.15), hgt=z_(4.05, "metal shell", 0.15)),
    dims=dict(recess_w=z_(8.4, "dark gap", 0.3)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=[[-3.9, -2.0], [3.9, -2.0], [3.9, -0.4], [3.2, 0.5], [3.2, 2.0], [-3.2, 2.0], [-3.2, 0.5], [-3.9, -0.4]],
                holes=[
                    [
                        [-3.5, -1.65],
                        [3.5, -1.65],
                        [3.5, -0.5],
                        [2.85, 0.4],
                        [2.85, 1.65],
                        [-2.85, 1.65],
                        [-2.85, 0.4],
                        [-3.5, -0.5],
                    ]
                ],
                h=2.6,
                at=[0, 0, -2.6],
                metal=True,
            ),
            dict(box=[7.2, 3.6, 0.5], at=[0, 0, -2.6], colour="#101012"),
            dict(box=[4.6, 1.0, 1.8], at=[0, 0.2, -2.1], colour="#3a3f47"),
        ],
        base="outer face of the wall",
        c="photo",
        src="REAR",
        tol=0.3,
    ),
    look=dict(type="socket", style="usb_mini"),
    standard="usb-mini-b",
    material="steel shell",
    colour="#cfd2d3",
    finish="bright",
    refs=[("REAR", "straight on"), ("BREAR", "from close, blue edition"), ("USEDR", "from above")],
    build=["Shell with the wide side up; tongue inside."],
)
P.part(
    "usb_micro",
    "Micro-USB socket",
    "socket",
    dict(w=z_(7.7, "metal shell", 0.15), hgt=z_(2.85, "metal shell", 0.15)),
    dims=dict(recess_w=z_(8.4, "dark gap", 0.3)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=[[-3.4, -1.4], [3.4, -1.4], [3.8, -0.9], [3.8, -0.3], [2.3, 1.4], [-2.3, 1.4], [-3.8, -0.3], [-3.8, -0.9]],
                holes=[
                    [[-3.2, -1.1], [3.2, -1.1], [3.45, -0.8], [3.45, -0.4], [2.1, 1.1], [-2.1, 1.1], [-3.45, -0.4], [-3.45, -0.8]]
                ],
                h=2.6,
                at=[0, 0, -2.6],
                metal=True,
            ),
            dict(box=[6.9, 2.4, 0.5], at=[0, 0, -2.6], colour="#101012"),
            dict(box=[4.4, 0.6, 1.8], at=[0, -0.4, -2.1], colour="#3a3f47"),
        ],
        base="outer face of the wall",
        c="photo",
        src="REAR",
        tol=0.3,
    ),
    look=dict(type="socket", style="usb_micro"),
    standard="usb-micro-b",
    material="steel shell",
    colour="#cfd2d3",
    finish="bright",
    refs=[("REAR", "straight on"), ("BREAR", "from close, blue edition"), ("USEDR", "from above")],
    build=["Shell with the wide side up; tongue inside."],
)
P.part(
    "jack_35",
    "3.5 mm headphone jack",
    "socket",
    dict(dia=photo(4.9, "ANG", "pale ring in the front wall", 0.4), protrude=est(0.1, "level with the wall", 0.4)),
    dims=dict(bore=photo(3.5, "ANG", "dark hole", 0.3)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[[1.75, -3.0], [2.45, -3.0], [2.45, 0], [2.3, 0.1], [1.9, 0.1], [1.75, -0.1], [1.75, -3.0]], colour="#3d3d40"
            ),
            dict(cyl=[3.6, 0.3], at=[0, 0, -3.0], colour="#060607"),
        ],
        base="outer face of the wall",
        c="photo",
        src="ANG",
        tol=0.4,
    ),
    look=dict(type="socket", style="jack_3_5"),
    standard="jack-3.5-trs",
    material="black plastic",
    colour="#3d3d40",
    finish="satin black",
    refs=[("ANG", "front wall"), ("PRESS", "front wall from the left"), ("MANL", "named headphone jack")],
    build=["Plain black ring with a 3.5 mm hole, no print beside it."],
)
P.part(
    "lock_slot",
    "Kensington lock slot",
    "socket",
    dict(w=photo(3.0, "USED", "slot", 0.4), hgt=photo(7.0, "USED", "slot", 0.4)),
    profile=dict(
        kind="solids",
        solids=[dict(box=[3.0, 7.0, 0.5], r=0.9, at=[0, 0, -2.9], colour="#050506")],
        base="outer face of the wall",
        c="photo",
        src="USED",
        tol=0.5,
    ),
    look=dict(type="socket", style="kensington"),
    standard="kensington-3x7",
    material="hole in the wall",
    colour="#050506",
    finish="dark",
    refs=[("USED", "right end"), ("MANL", "part of the manual that names the outside parts")],
    build=["Upright slot 3 x 7 mm with round corners, cut through the wall."],
)

# ================================================================================================================ 4. PLACES
P.place("tub", "tub", 117.5, 83.75, FOOT)
P.place("top_cover", "cover", 117.5, 83.75, H - 2.5)
P.place("key_mat", "key_mat", 117.5, 98.5, est(-3.6, "just under the lid", 1), on_top=True, parent="cover")
for n, (x, y) in enumerate([(19.7, 10.9), (214.9, 11.3), (16.0, 146.7), (220.6, 147.0)], 1):
    P.place(
        "foot",
        f"foot_{n}",
        u_(x, "underside photo of the blue unit; the rear feet also show as bulges on the rear photo of the black one", 1.0),
        u_(y, "underside photo", 1.0),
        0,
        parent="tub",
    )
for n, (x, y) in enumerate(SCREWS, 1):
    P.place(
        "case_screw",
        f"case_screw_{n}",
        u_(x, "dark hole, two photos agree within 0.3", 1.0),
        u_(y, "dark hole", 1.0),
        est(r2(F0 + 4.1), "deep in the hole", 1.5),
        face="bottom",
        parent="tub",
    )
P.place("rating_label", "rating_label", u_(162.4, "label", 1.0), u_(85.5, "label", 1.0), FOOT, face="bottom", parent="tub")
PT = json.load(open(f"{P.raw}/work/prints.json"))
put = P.put
top = lambda v, how="middle, from two photos", tol=0.15: photo(r2(v), "TOP+ANG", how, tol)
for i, x in enumerate(RX):
    put("rotary_pad", f"rotary_{i + 1}", (top(x), top(YR)), "rotaries", f"Touch rotary {i + 1}", manual_ref="rotaries")
    for s, dx, y in (("left", -9.95, 70.85), ("middle", 0, 73.42), ("right", 9.95, 70.85)):
        lab = {
            "left": ("Low", "Mid", "Mid-Freq", "Hi"),
            "middle": ("PreDelay", "Damping", "Diffusion", "Decay"),
            "right": ("Thresh", "Ratio", "Release", "Gain"),
        }[s][i]
        put("led", f"rotary_{i + 1}.led_{s}", (top(x + dx), top(y)), "rotaries", f"LED {lab}", label=lab)
for i in range(8):
    put(
        "channel_key",
        f"channel_{i + 1}.select",
        (top(X(i)), top(YK)),
        f"channel_{i + 1}",
        f"Channel {i + 1}",
        cap_text=str(i + 1),
        manual_ref="channel select",
    )
    put(
        "touch_fader",
        f"channel_{i + 1}.fader",
        (top(X(i)), top(YF)),
        f"channel_{i + 1}",
        f"Touch fader {i + 1} with Solo and Mute ends",
        leds=None,
        manual_ref="faders",
    )
put("channel_key", "master.select", (top(216.9), top(YK)), "master", "Master", cap_text="Master")
put("touch_fader", "master.fader", (top(217.05), top(YF)), "master", "Master touch fader")
put("preset_key", "preset", (top(187.85), top(YK)), "pad", "Preset", cap_text="Preset")
RK = dict(
    power=(11.2, 42.65, "Power", None),
    shift=(11.25, 90.35, "Shift", "Shift"),
    bypass=(11.15, 112.3, "Bypass", "Byps"),
    fine=(11.28, 134.1, "Fine", "Fine"),
    vu=(11.3, 156.1, "VU meter", "VU"),
    main=(180.47, 90.28, "Main", "Main"),
    aux1=(195.4, 90.27, "Aux 1", "Aux1"),
    aux2=(180.48, 102.0, "Aux 2", "Aux2"),
    aux3=(195.4, 102.03, "Aux 3", "Aux3"),
    comp=(180.42, 117.2, "Compressor", "Comp"),
    gate=(195.4, 117.2, "Gate", "Gate"),
    pan=(180.42, 128.9, "Pan", "Pan"),
    eq=(195.4, 128.9, "EQ", "EQ"),
    verb=(180.44, 144.05, "Reverb", "Verb"),
    trim=(195.4, 144.04, "Trim", "Trim"),
    phantom=(180.42, 155.76, "Phantom power", "+48V"),
    headphones=(195.37, 155.73, "Headphone level", None),
)
for k, (x, y, name, txt) in RK.items():
    put(
        "round_key",
        f"key.{k}",
        (top(x, "middle of the black print, two photos", 0.08), top(y, "middle of the black print, two photos", 0.1)),
        "functions",
        name,
        **(dict(cap_text=txt) if txt else dict(cap_icon="power" if k == "power" else "headphones")),
    )
OFF = (KS + 1.15) / math.sqrt(2)
P.place("pad_web", "pad_web", top(187.85), top(YR), 0, rot=45, on_top=True, parent="cover")
for k, dx, dy, name in (
    ("up", 0, -1, "Pad key 1, circle"),
    ("right", 1, 0, "Pad key 2, triangle"),
    ("down", 0, 1, "Pad key 3, square"),
    ("left", -1, 0, "Pad key Mix, double triangle"),
):
    put(
        "pad_key",
        f"pad.{k}",
        (top(187.85 + dx * OFF), top(YR + dy * OFF * CL)),
        "pad",
        name,
        rot_deg=45,
        label=dict(up="1", right="2", down="3", left="Mix")[k],
    )
for k, x, y, name in (
    ("mixer", 7.95, 50.0, "Mixer"),
    ("interface", 7.95, 53.95, "Interface"),
    ("phantom_left", 211.0, 70.75, "+48V, input 1"),
    ("phantom_right", 223.0, 70.73, "+48V, input 2"),
):
    put("led", f"led.{k}", (top(x), top(y)), "status", f"LED {name}", **(dict(label=name) if k in ("mixer", "interface") else {}))
rear = lambda v, how="recess in the wall, rear photo; scale from the camera and the round corners", tol=0.4: photo(
    r2(v), "REAR", how, tol
)
for n, x in enumerate(("o1", "o3", "o5", "o7")):
    for row in (0, 1):
        k = 2 * n + 1 + row
        put("trs_jack", f"rear.out_{k}", (rear(JX[x]), rear(JZ[row])), "rear", f"Output {k}", face="rear", label=str(k))
for n, x in enumerate(("i3", "i5", "i7")):
    for row in (0, 1):
        k = 2 * n + 3 + row
        put("trs_jack", f"rear.in_{k}", (rear(JX[x]), rear(JZ[row])), "rear", f"Input {k}", face="rear", label=str(k))
for k, x in ((1, CX["c1"]), (2, CX["c2"])):
    put(
        "combo_jack",
        f"rear.in_{k}",
        (rear(x), rear(CZ)),
        "rear",
        f"Input {k}, microphone, instrument or line",
        face="rear",
        label=str(k),
    )
put(
    "usb_mini",
    "rear.usb_control",
    (rear(142.7), rear(9.05)),
    "rear",
    "Control: mini-USB for the MIDI Expander or a supply",
    face="rear",
    label="Control",
)
put(
    "usb_micro",
    "rear.usb_audio",
    (rear(128.35), rear(7.05)),
    "rear",
    "Audio: micro-USB to the computer",
    face="rear",
    label="Audio",
)
put(
    "jack_35",
    "front.headphones",
    (photo(206.0, "ANG", "hole in the front wall", 0.4), photo(9.4, "ANG", "hole in the front wall", 0.8)),
    "front",
    "Headphones 3.5 mm",
    face="front",
)
put(
    "lock_slot",
    "right.lock",
    (
        photo(19.9, "USED", "slot, camera solved on the print, checked on the bend", 1.0),
        photo(21.9, "USED", "slot, between seam and floor", 1.0),
    ),
    "right",
    "Lock slot",
    face="right",
)

# ================================================================================================================ 5. PRINTING
box = lambda n: PT[n]["box"]
for n in (
    "i1n i2n micline instline i4 i3 i6 i5 i8 i7 o8 o7 o6 o5 o4 o3 o2 o1 aux3 aux2 aux1 main upre tm inputs bal1 outputs bal2 mixer interface low thresh mid ratio midfreq release hi gain predelay damping diffusion decay p48 d1 d2 d3 mix l1 l2 l3 kmix".split()
    + [f"{a}{i}" for i in range(1, 8) for a in ("solo", "mute")]
    + list("ABCDEFGHIJKL")
):
    b = box(n)
    if n == "midfreq":
        b = [96.19, 66.4, 106.3, 68.9]
    if n == "upre":
        b = [31.46, 24.3, 37.71, 26.96]
    P.text(
        PT[n]["text"],
        b,
        "TOP+ANG",
        color=INK,
        **(dict(size_mm=dict(upre=2.0, midfreq=1.85)[n]) if n in ("upre", "midfreq") else {}),
    )
lw = 0.3
P.print(
    "printed_path",
    [21.58, 13.1, 49.38, 18.69],
    "TOP+ANG",
    points=[[21.73, 13.2], [21.73, 18.54], [49.23, 18.54], [49.23, 13.2]],
    line_mm=lw,
    color=INK,
)
P.print(
    "printed_line", [18.83, 20.9, 110.67, 21.24], "TOP+ANG", points=[[18.83, 21.07], [110.67, 21.07]], line_mm=0.34, color=INK
)
P.print(
    "printed_line", [147.21, 21.05, 215.25, 21.39], "TOP+ANG", points=[[147.21, 21.22], [215.25, 21.22]], line_mm=0.34, color=INK
)
for n in ("bri4", "bri6", "bri8", "bro8", "bro6", "bro4", "bro2"):
    x0, y0, x1, y1 = box(n)
    P.print(
        "printed_path",
        box(n),
        "TOP+ANG",
        points=[[x1, y0 + 0.15], [x0 + 0.15, y0 + 0.15], [x0 + 0.15, y1 - 0.15], [x1, y1 - 0.15]],
        line_mm=lw,
        color=INK,
    )
circle = lambda cx, cy, r, n=28, k=1.0: [
    [r2(cx + r * math.cos(2 * math.pi * i / n)), r2(cy + k * r * math.sin(2 * math.pi * i / n))] for i in range(n)
]
P.print(
    "printed_icon",
    box("xlr"),
    "TOP+ANG",
    icon="three-pin socket",
    outlines=[circle(29.02, 11.69, 1.65) + [circle(29.02, 11.69, 1.65)[0]]],
    line_mm=0.28,
    color=INK,
)
P.print(
    "printed_dots",
    [27.8, 11.0, 30.2, 12.8],
    "TOP+ANG",
    points=[[28.1, 11.6], [29.95, 11.6], [29.02, 12.45]],
    dot_mm=0.65,
    color=INK,
)
P.print(
    "printed_icon",
    box("jackicon"),
    "TOP+ANG",
    icon="jack plug",
    outline=[
        [25.18, 16.22],
        [25.6, 15.75],
        [26.3, 15.6],
        [28.7, 15.6],
        [28.7, 15.35],
        [31.3, 15.35],
        [31.3, 15.65],
        [32.1, 15.65],
        [32.1, 16.8],
        [31.3, 16.8],
        [31.3, 17.1],
        [28.7, 17.1],
        [28.7, 16.85],
        [26.3, 16.85],
        [25.6, 16.7],
    ],
    color=INK,
)
for n in ("eq1", "eq2"):
    x0, y0, x1, y1 = box(n)
    P.print(
        "printed_lines",
        box(n),
        "TOP+ANG",
        points=[[x0, y0 + 0.13, x1, y0 + 0.13], [x0, y1 - 0.13, x1, y1 - 0.13]],
        line_mm=0.26,
        color=INK,
    )
P.brand([205.3, 38.3, 229.5, 42.7], "TOP", "maker's name as a signature")
# on the keys
KI = "#c9cdbf"
for i in range(8):
    P.text(str(i + 1), box(f"n{i + 1}"), "TOP+ANG", on=f"channel_{i + 1}.select", color=KI)
P.text("Preset", box("preset"), "TOP+ANG", on="preset", color=KI)
P.text("Master", [213.1, 77.8, 220.7, 79.55], "TOP+ANG", on="master.select", color=KI)
for k, n in dict(
    shift="shift",
    bypass="byps",
    fine="fine",
    vu="vu",
    main="kmain",
    aux1="kaux1",
    aux2="kaux2",
    aux3="kaux3",
    comp="comp",
    gate="gate",
    pan="pan",
    eq="eq",
    verb="verb",
    trim="trim",
    phantom="k48",
).items():
    b = list(box(n))
    P.text(PT[n]["text"], b, "TOP+ANG", on=f"key.{k}", color=KI, **(dict(size_mm=1.85) if k in ("bypass", "comp") else {}))
arc = lambda cx, cy, r, a0, a1, n=20: [
    [
        r2(cx + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))),
        r2(cy - r * CL * math.cos(math.radians(a0 + (a1 - a0) * i / n))),
    ]
    for i in range(n + 1)
]
P.print(
    "printed_path",
    [9.0, 41.0, 13.4, 44.7],
    "TOP+ANG",
    points=arc(11.2, 42.75, 1.85, 35, 325),
    line_mm=0.4,
    on="key.power",
    color="#e6e9ea",
)
P.print(
    "printed_line",
    [10.98, 40.6, 11.42, 42.7],
    "TOP+ANG",
    points=[[11.2, 40.6], [11.2, 42.7]],
    line_mm=0.44,
    on="key.power",
    color="#e6e9ea",
)
P.print(
    "printed_path",
    [192.8, 153.2, 198.1, 156.6],
    "TOP+ANG",
    points=[[192.95, 156.3]] + arc(195.42, 155.75, 2.4, -90, 90) + [[197.9, 156.3]],
    line_mm=0.35,
    on="key.headphones",
    color=KI,
)
P.print("printed_fill", [193.55, 155.6, 194.3, 157.7], "TOP+ANG", on="key.headphones", color=KI)
P.print("printed_fill", [196.5, 155.6, 197.25, 157.7], "TOP+ANG", on="key.headphones", color=KI)
c4 = circle(187.75, 46.45, 2.5, 32, CL)
P.print(
    "printed_icon",
    [185.1, 43.8, 190.4, 49.1],
    "TOP+ANG",
    icon="circle",
    outlines=[c4 + [c4[0]]],
    line_mm=0.26,
    on="pad.up",
    color=KI,
)
P.print(
    "printed_icon",
    [193.0, 50.4, 198.4, 56.5],
    "TOP+ANG",
    icon="triangle pointing right",
    outlines=[[[193.2, 50.6], [198.25, 53.42], [193.2, 56.25], [193.2, 50.6]]],
    line_mm=0.26,
    on="pad.right",
    color=KI,
)
P.print(
    "printed_icon",
    [185.3, 57.6, 190.4, 62.8],
    "TOP+ANG",
    icon="square",
    outlines=[[[185.5, 57.8], [190.25, 57.8], [190.25, 62.6], [185.5, 62.6], [185.5, 57.8]]],
    line_mm=0.26,
    on="pad.down",
    color=KI,
)
P.print(
    "printed_icon",
    [176.5, 51.3, 183.8, 55.5],
    "TOP+ANG",
    icon="two triangles pointing left",
    outlines=[
        [[180.0, 51.5], [180.0, 55.3], [176.6, 53.42], [180.0, 51.5]],
        [[183.6, 51.5], [183.6, 55.3], [180.2, 53.42], [183.6, 51.5]],
    ],
    line_mm=0.26,
    on="pad.left",
    color=KI,
)
# rear wall: [x0, z0, x1, z1], x as on the top
R = lambda t, b, **k: P.text(t, b, "REAR", face="rear", color=INK, **k)
for t, b in (
    ("1", [221.08, 28.17, 221.88, 31.08]),
    ("2", [220.33, 11.17, 222.12, 14.08]),
    ("3", [203.71, 28.12, 205.5, 31.12]),
    ("4", [203.5, 11.12, 205.54, 14.04]),
    ("5", [186.75, 28.12, 188.67, 31.08]),
    ("6", [186.71, 11.04, 188.75, 14.0]),
    ("7", [169.71, 28.12, 171.79, 31.12]),
    ("8", [169.92, 11.04, 171.71, 14.0]),
    ("7", [101.32, 28.21, 103.44, 31.17]),
    ("8", [101.4, 11.0, 103.32, 14.04]),
    ("5", [84.5, 28.17, 86.35, 31.17]),
    ("6", [84.5, 11.04, 86.47, 14.0]),
    ("3", [67.77, 28.17, 69.64, 31.25]),
    ("4", [67.64, 11.21, 69.77, 14.04]),
    ("2", [41.56, 31.45, 43.43, 34.45]),
    ("1", [14.88, 31.54, 15.79, 34.46]),
    ("K-MIX", [123.5, 27.04, 147.25, 33.1]),
    ("Control", [138.33, 12.32, 148.17, 15.05]),
    ("Audio", [124.25, 12.32, 132.4, 15.05]),
    ("+5V", [137.75, 21.9, 141.95, 23.8]),
    ("DC", [130.2, 21.9, 133.35, 23.8]),
):
    R(t, b)
R("Outputs", [180.4, 19.21, 194.66, 23.12], size_mm=3.1)
R("Inputs", [80.33, 19.25, 90.67, 23.12], size_mm=3.1)
for x0, x1 in ((195.9, 218.96), (156.32, 178.9), (92.35, 116.85), (69.14, 78.72)):
    P.print(
        "printed_line", [x0, 21.16, x1, 21.6], "REAR", face="rear", points=[[x0, 21.38], [x1, 21.38]], line_mm=0.44, color=INK
    )
P.print(
    "printed_icon",
    [134.1, 20.3, 137.0, 25.25],
    "REAR",
    face="rear",
    icon="lightning bolt",
    outline=[[135.7, 25.25], [134.2, 25.25], [134.95, 23.85], [134.1, 23.85], [136.75, 20.3], [135.9, 22.55], [137.0, 22.55]],
    color=INK,
)
P.print(
    "printed_path",
    [136.05, 16.7, 143.45, 20.0],
    "REAR",
    face="rear",
    points=[[136.3, 20.0], [136.3, 18.75], [136.55, 18.15], [137.15, 17.85], [142.3, 17.85], [142.95, 17.55], [143.2, 16.9]],
    line_mm=0.5,
    color=INK,
)
P.print(
    "printed_path",
    [127.75, 16.7, 135.1, 20.0],
    "REAR",
    face="rear",
    points=[[134.85, 20.0], [134.85, 18.75], [134.55, 18.15], [133.95, 17.85], [128.95, 17.85], [128.25, 17.55], [127.95, 16.9]],
    line_mm=0.5,
    color=INK,
)
P.print(
    "printed_icon",
    [142.4, 15.3, 144.0, 16.8],
    "REAR",
    face="rear",
    icon="arrow head down",
    outline=[[142.4, 16.8], [144.0, 16.8], [143.2, 15.3]],
    color=INK,
)
P.print(
    "printed_icon",
    [127.15, 15.3, 128.75, 16.8],
    "REAR",
    face="rear",
    icon="arrow head down",
    outline=[[127.15, 16.8], [128.75, 16.8], [127.95, 15.3]],
    color=INK,
)

# ================================================================================================================ 6. PROOF AND WORDS
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("TOP", "work/flat.json", note="straight photo, camera 0.5 m above the unit")
for k, f in (("ANG", "cam-ang.json"), ("TOP", "cam-top.json"), ("CL21", "cam-cl21.json")):
    if os.path.exists(f"{P.raw}/work/{f}"):
        P.camera_file(k, f"work/{f}")
BLUE = [
    "blue ABS and polycarbonate without the soft-touch paint (about #2f3a96 on the maker's pictures)",
    "the three lines under the name read '8 in 10 Out / Digital Mixer / Audio Interface' instead of '8 In 10 Out / Audio Interface / Programmable Mixer'",
    "rear print 'Control' and 'USB Audio' on two lines instead of 'Control' and 'Audio'",
    "the print of the rear strip sits up to 4 mm further right",
    "same lid openings, keys, faders, rotaries and sockets within what the pictures show",
]
P.extra = dict(
    variants=[
        dict(name="blue edition, 2021", differs=BLUE, src="BTOP+BANG+BREAR+SHELL"),
        dict(
            name="press units of January 2016, black",
            differs=["other prints: 'Expand / USB' on the rear, a mains plug instead of the lightning bolt"],
            src="PRESS+PREAR",
        ),
    ]
)
P.gaps = [
    "CHECKER, answered: pad.up, pad.right, pad.down and pad.left do not overlap. They are squares turned by 45 degrees round the centre of the pad, 1.15 mm apart; only their unturned boxes cross.",
    "CHECKER, answered: width and depth of case_screw and key_mat stay estimates. The screws sit deep in dark holes and no picture shows the case open with its mat.",
    "Overlay: 69 printed words on the angled and the top photo and 25 on the close-up lie within 0.03 to 0.10 mm (middle value); single small words ('Ratio', 'Mid-Freq') are up to 0.5 mm off by hand mark. Outlines of keys, rotaries and LEDs lie on the edges, the ends of the faders within about 0.2 mm on the close-up.",
    "More photos of used units exist but were not opened, because the site turns our tool away: reverb.com/item/ 55284697, 99649982, 98212350, 40642614, 57515907, 69276478, 19874934, 59522347, 49333049, 78352929. They may show the underside of a black unit.",
    "Letters: the font has no name in any source. Boxes and heights are measured, letter shapes have to be matched by eye.",
    "SIZE: settled at 235 x 167.5 x 40 mm. Two magazines print exactly this; the lid edges of four photos of one unit fit 235.0 x 167.5 within 0.05 mm. The shop sizes 235 x 168 x 38 and 236 x 163 x 41 mm are rounded or wrong: 163 mm does not fit any picture. The maker's own papers give no size.",
    "Height of the feet: 0.9 mm +- 0.5 is the rest between the published 40 mm and the case of 39.1 mm. The manual draws 1.8 mm. A caliper on a real unit would settle it, and the total height with it.",
    "Underside: only two small photos of a used blue unit were found (1024 px). Feet, nine screws and the label are good to about 1 mm. That the black unit has the same underside is likely (same tub, same places of the rear feet) but not seen.",
    "Inside: only the empty case was found, no picture with boards, sensors or LEDs. Key mat, wall thickness, screw heads and bosses are estimates.",
    "Front: no straight picture. The front wall was read from the angled photo: it is plain, with the headphone jack alone.",
    "Right end: seen on one used unit only; the lock slot is good to 1 mm in place.",
    "The arch of the faders (3.0 mm in the middle, 1.3 mm near the ends) comes from one small press picture (900 px), +- 0.5 mm. Their lips (2.3 mm) and all keys (2.05 mm) are measured between two large photos.",
    "Depth of the web between the four pad keys, travel of the keys and height of the raised lines on the faders: not found, estimated.",
    "Colours of the parameter LEDs beside the rotaries and of the +48V LEDs: never lit on a picture that was found.",
    "The opening of the four-key pad is a square turned by 45 degrees. assembly.json can not carry a turned opening: it is described in the lid (top_cover) and in the web (pad_web) instead. In the test build the pad stands on the closed lid.",
    "The upper edge of the lid is rounded 1.6 mm; the test build shows it sharp.",
    "The drawings in the manual are illustrations: circles are true, but places are up to 4 mm off the real print. They were used for names and counts only. Pages 10, 13 and 134 of the file (named earlier) show no hardware.",
    "On the photographed unit all rows run 0.1 degree out of square with the lid (0.2 mm over the width); the packet gives the middle values.",
]
P.brief = dict(
    summary="A small black wedge with a level strip at the rear and a panel that leans 10.65 degrees: four white touch discs, nine white touch bars, white-rimmed black silicone keys, all lit from below; plastic with a velvety paint.",
    start_from="No measured device shares its pieces. The lid, tub and sockets are plain; begin with the lid and its openings.",
    new_shapes=[
        "touch bar that is an arch with turned-up ends and raised loops",
        "translucent white key with a black printed top and clear lettering",
        "square pad of four keys turned by 45 degrees",
        "round white touch disc sunk into the panel",
    ],
)
P.play = [
    "Power key: hold to switch on and off; the two LEDs below show mixer or interface use.",
    "Channel keys 1 to 8 and Master: choose the channel that the rotaries and function keys act on.",
    "Touch faders: put or slide a finger for the level; touch the rear end for Solo, the front end for Mute.",
    "Rotaries: turn a finger round the disc.",
    "Main, Aux1 to Aux3: choose which output the faders set.",
    "Comp, Gate, Pan, EQ, Verb, Trim, +48V, headphones: choose what the rotaries set.",
    "Pad of four keys: transport and presets 1, 2, 3 and Mix; Preset opens the presets.",
    "Shift, Byps, Fine, VU: second functions, bypass, fine steps, level meters on the faders.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
