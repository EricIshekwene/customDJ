"""Denon DJ MC7000 packet.  Run from the packet folder:  /home/user/envs/measure/bin/python tools/packet.py
It needs the private raw folder (manual, maker pictures, converted drawings); see sources.json."""

import os, sys, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "denon-dj-mc7000"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ==== 1. SOURCES ==========================================================================================================
M = "manual/MC7000-UserGuide-v1.1.pdf"
P.source("M7", M, page=7, title="User guide v1.1 p.7: top panel drawing", tag="drw", tol=0.3)
P.source("M12", M, page=12, title="User guide v1.1 p.12: front panel drawing", tag="drw", tol=0.2)
P.source("M13", M, page=13, title="User guide v1.1 p.13: rear panel drawing", tag="drw", tol=0.2)
P.source("SPEC", M, page=31, title="User guide v1.1 p.31: technical specifications")
P.source(
    "FLAT",
    "photo/djworx_Denon-DJ-mc7000-top.jpg",
    title="Maker picture, straight from above, lights on, 2048 px",
    tag="photo",
    tol=0.4,
)
P.source(
    "REAR", "photo/djworx_Denon-DJ-mc7000-back.jpg", title="Maker picture, straight from the rear, 2048 px", tag="photo", tol=0.3
)
P.source("HERO", "photo/djworx_Denon-DJ-mc7000-hero.jpg", title="Maker picture, three-quarter view from the front right, 2048 px")
P.source(
    "ANGLE",
    "photo/sera_denon-dj-mc7000-top-down-angle-xl.jpg",
    title="Maker picture, three-quarter view from the front right, 1800 px, sharper copy",
)
P.source("MIXCU", "photo/denondj_denondj-img-comc7000sec.jpg", title="Maker close-up of the mixer")
P.source(
    "DDT_JOG", "photo/digitaldjtips_Jogwheels.jpg", title="Real unit, review photo: left jog wheel close up, lit", tag="photo"
)
P.source(
    "DDT_PAD", "photo/digitaldjtips_Pads.jpg", title="Real unit, review photo: pads and mode keys close up, lit", tag="photo"
)
P.source(
    "NIGHT",
    "photo/digitaldjtips_DenonDJ-Conclusion.jpg",
    title="Real unit, review photo: at work in a dark room, lights on",
    tag="photo",
)
P.source("DDT_KEY", "photo/digitaldjtips_Keylock.jpg", title="Enlarged maker picture in a review: KEY and CENSOR corner")
P.source(
    "USED_TOP",
    "photo/long-mcquade_lg_311_6b5e2dc84de72af1261799ebb5f9e259_IMG_2483.webp",
    title="Real used unit, shop photo from above, lights off",
    tag="photo",
)
P.source(
    "USED_FRONT",
    "photo/long-mcquade_lg_311_6b5e2dc84de72af1261799ebb5f9e259_IMG_2482.webp",
    title="Real used unit, shop photo from the front and above, lights off",
    tag="photo",
)
P.source("SV_FRONT", "photo/sonovente_52523-1_eac999.jpg", title="Real unit, shop photo from the front", tag="photo")
P.source("SV_LEFT", "photo/sonovente_52523-7_a30392.jpg", title="Real unit, shop photo of the left end from above", tag="photo")
P.source("SV_LF", "photo/sonovente_52523-6_d9cb69.jpg", title="Real unit, shop photo: left end and front", tag="photo")
P.source("SV_LR", "photo/sonovente_52523-8_4e889e.jpg", title="Real unit, shop photo: left end and rear", tag="photo")
P.source("SV_REAR", "photo/sonovente_52523-5.jpg", title="Real unit, shop photo from the rear", tag="photo")
T, F, R = P.drawing("work/top.json", "M7"), P.drawing("work/front.json", "M12"), P.drawing("work/rear.json", "M13")
f2 = lambda v: round(float(v), 2)
t = lambda v, how=None, tol=0.3: drw(v, "M7", how, tol)
fr = lambda v, how=None, tol=0.15: drw(v, "M12", how, tol)
re = lambda v, how=None, tol=0.15: drw(v, "M13", how, tol)

# ==== 2. BODY =============================================================================================================
W, D = drw(664.0, "M7", "case edge to case edge; the drawing is scaled on the published width", 0.1), drw(
    359.78,
    "M7",
    "case without the rear sockets and the front jack; 1.846 times narrower than the case, as in the maker picture",
    0.4,
)
H, FOOT = fr(46.45, "line of the top face, the same in the front and the rear drawing"), re(
    1.57, "lowest line of the case, at its rear edge, above the desk"
)
TOTAL = drw(68.1, "M13", "top of the pointer of the FILTER knobs", 0.15)
Z = lambda z: f2(z - 46.45)
P.identity = dict(
    brand="Denon DJ",
    model="MC7000",
    maker="inMusic Brands, Inc.",
    category="controller",
    decks=4,
    mixer_channels=4,
    year_released=tp(2016, "FLAT", "the shop and review pages of the pictures date from 2016; the manual gives no year"),
    status="discontinued (no longer on the maker's list; not stated on a page that was read)",
    naming='Show as "in the style of a 4-channel DJ controller"; never as the maker\'s product.',
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=t(1.0, "the corners of the case in plan", 0.4),
    published=dict(
        width_mm=pub(664, "SPEC"),
        depth_mm=pub(378, "SPEC", "includes the rear sockets and the front jack and knob"),
        height_mm=pub(68, "SPEC", "desk to the knob tops"),
        weight_kg=pub(7.0, "SPEC"),
    ),
    measured=dict(
        overall_height_mm=TOTAL,
        front_wall_lower_edge_z=fr(11.51, "lower edge of the front wall"),
        rear_wall_lower_edge_z=FOOT,
        end_wall_lower_edge_z=fr(21.4, "lower edge of both ends, the same at the front and rear"),
    ),
    feet=dict(
        count=5,
        shape="three trapezoid pedestals with a rubber pad under the front edge, two wide flat pads under the rear edge; the middle front pad hangs 0.4 mm above the desk",
    ),
    engine=dict(
        body_color="#1b1d1f",
        face_color="#3a3c3e",
        top_color="#212527",
        legend_color="#f2f2f2",
        legend_dim_color="#b9bcbe",
        top_roughness=0.55,
        top_metalness=0.2,
    ),
)
P.materials = [
    dict(
        part="top panel",
        material="painted sheet metal (est)",
        finish="fine matt black, slightly grey in studio light",
        color="#212527",
        src="USED_TOP",
    ),
    dict(part="case", material="painted metal or plastic (est)", finish="matt black", color="#1b1d1f", src="SV_LEFT"),
    dict(
        part="front and rear panel",
        material="painted sheet (est)",
        finish="satin dark grey, white print",
        color="#3a3c3e",
        src="SV_FRONT",
    ),
    dict(
        part="jog plate",
        material="aluminium",
        finish="spun, black with silver fan highlights, printed bars",
        color="#26282a",
        src="DDT_JOG",
    ),
]
P.specs = dict(
    power="adapter 5 V DC, 4 A",
    weight_kg=7.0,
    jog="touch, 129.5 mm plate",
    pads="16 velocity sensitive RGB pads",
    software="Serato DJ",
    audio="two USB audio interfaces",
)
P.io = [
    dict(panel="rear", what=w, count=n)
    for w, n in (
        ("DC inlet 5 V 4 A", 1),
        ("power switch", 1),
        ("USB type B", 2),
        ("MIC 1, combo XLR / 6.35 mm", 1),
        ("MIC 2, 6.35 mm", 1),
        ("CH1 to CH4 inputs, RCA pairs", 4),
        ("PHONO/LINE switch", 2),
        ("ground screw", 1),
        ("BOOTH out, XLR", 2),
        ("MASTER out, XLR", 2),
        ("MASTER out, RCA pair", 1),
        ("STEREO/MONO switch", 1),
        ("Kensington slot", 1),
    )
] + [dict(panel="front", what="HEADPHONES 6.35 mm", count=1), dict(panel="front", what="HEADPHONES 3.5 mm", count=1)]
P.check("overall height, desk to knob pointer", TOTAL, 68, "SPEC", 0.5)
P.check("depth from the ground screw to the front jack", 359.78 + 10.33 + 7.54, 378, "SPEC", 0.5)
P.check("case width in the rear drawing", 664.02, 664, "SPEC", 0.2)

# ==== 3. CASE PIECES ======================================================================================================
OUT = [
    [0, 25.06],
    [0.06, 24.21],
    [0.34, 23.42],
    [0.78, 22.71],
    [1.35, 22.12],
    [2.05, 21.66],
    [2.85, 21.36],
    [80.2, 1.86],
    [81.4, 1.63],
    [82.6, 1.57],
]
TOPR = [[0, 43.46], [0.12, 44.25], [0.43, 44.97], [0.89, 45.57], [1.45, 46.0], [2.1, 46.3], [2.98, 46.45]]
CASE = OUT + [[664 - x, z] for x, z in OUT[::-1]] + [[664 - x, z] for x, z in TOPR] + TOPR[::-1]
P.part(
    "case",
    "Case with sloping ends",
    "chassis",
    dict(w=W, d=D, h=H - FOOT),
    dims=dict(
        pocket_w=t(657.8, "the top panel lies between x 3.1 and 660.9"),
        pocket_d=t(354.8, "y 2.5 to 357.3"),
        pocket_depth=est(1.2, "as deep as the panel sheet is thick", 0.5),
        top_edge_r=fr(3.0, "round edge along both ends"),
        front_edge_r=t(1.4, "round edge along the front and rear, drawn as lines at y 1.0 and 358.7", 0.4),
        end_slope_deg=fr(14.13, "lower ends in the front and rear drawing", 0.1),
        end_slope_x0=fr(2.85, "where the slope starts"),
        underside_x0_rear=re(81.8, "flat underside at the rear edge"),
        underside_x0_front=fr(42.0, "flat underside at the front edge"),
        front_panel_inset=fr(2.8, "black frame round the front and rear panel"),
    ),
    profile=dict(
        kind="two outlines",
        what="rear elevation from the desk, and the end elevation: the underside rises from z 1.57 at the rear to z 11.51 at the front",
        pts=CASE,
        side=[[0, 1.57], [0, 45.45], [1.0, 46.45], [358.7, 46.45], [359.78, 45.45], [359.78, 11.51]],
        c="drw",
        src="M13",
        tol=0.3,
    ),
    look=dict(type="chassis"),
    material="painted metal or plastic (est)",
    colour="#1b1d1f",
    finish="matt black",
    detail=[
        "A wedge: the front wall is 34.9 mm high, the rear wall 44.9 mm; the lower ends are cut away on one common plane of 14 degrees.",
        "The front and rear walls carry a dark grey panel that follows the outline 2.8 mm inside the edge.",
        "Both ends carry the maker name in large white letters (blank zone).",
    ],
    refs=[
        ("M12", "front outline"),
        ("M13", "rear outline"),
        ("REAR", "black frame and cut-away ends"),
        ("HERO", "front wall and right end"),
        ("SV_LF", "left end and front"),
        ("SV_LR", "left end and rear"),
    ],
    build=[
        "Extrude the rear outline along the depth.",
        "Cut the underside with the plane from z 1.57 at the rear to z 11.51 at the front.",
        "Round the long top edges.",
        "Cut the pocket for the top panel.",
    ],
    unknown=["screws, vents and label of the underside: no picture from below was found", "wall thickness"],
)
P.part(
    "top_panel",
    "Top panel",
    "plate",
    dict(w=t(657.0, "x 3.5 to 660.5"), d=t(354.2, "y 2.8 to 357.0"), h=est(1.2, "usual painted sheet", 0.5)),
    dims=dict(gap_w=t(0.4, "dark joint between panel and case", 0.2)),
    look=dict(type="plate"),
    material="painted sheet metal (est)",
    colour="#212527",
    finish="fine matt black, white print",
    refs=[
        ("M7", "outline and every opening"),
        ("FLAT", "printing"),
        ("USED_TOP", "real surface"),
        ("DDT_PAD", "openings close up"),
    ],
    build=["Flat sheet, level with the case.", "Cut the openings from assembly.json.", "Print the marks from dossier.json."],
    detail=["Held by 43 black countersunk screws that can be seen."],
    unknown=["true thickness"],
)


def wallpanel(id, name, prof, src, refs, d):
    P.part(
        id,
        name,
        "panel",
        dict(
            w=drw(658.3, src, "x 2.8 to 661.1"),
            hgt=drw(prof[1] - prof[0], src, f"z {prof[0]} to {prof[1]}"),
            d=est(0.4, "printed or painted sheet", 0.3),
        ),
        look=dict(type="panel"),
        profile=dict(
            kind="xy",
            what="outline as you look at the wall, x and y (down) from its middle",
            xy=[[f2(x), f2((prof[0] + prof[1]) / 2 - z)] for x, z in d],
            h=0.4,
            c="drw",
            src=src,
            tol=0.3,
        ),
        material="painted sheet (est)",
        colour="#3a3c3e",
        finish="satin dark grey, white print",
        refs=refs,
        build=["Flat sheet level with the black frame."],
        detail=["Dark grey, clearly lighter than the black case round it."],
    )


wallpanel(
    "front_panel",
    "Front panel",
    (14.36, 43.61),
    "M12",
    [("M12", "outline"), ("HERO", "print and screws"), ("SV_FRONT", "real")],
    [[-329.15, 43.61], [329.15, 43.61], [329.15, 25.0], [286.5, 14.36], [-286.5, 14.36], [-329.15, 25.0]],
)
wallpanel(
    "rear_panel",
    "Rear panel",
    (4.43, 43.68),
    "M13",
    [("M13", "outline"), ("REAR", "print and sockets"), ("SV_REAR", "real")],
    [[-329.15, 43.68], [329.15, 43.68], [329.15, 24.2], [249.6, 4.43], [-249.6, 4.43], [-329.15, 24.2]],
)
P.part(
    "fx_panel",
    "Gloss field of the effect section",
    "plate",
    dict(w=t(167.3, "x 36.8 to 204.1"), d=t(57.5, "y 18.0 to 75.5"), h=est(0.15, "printed film level with the panel", 0.1)),
    look=dict(type="plate"),
    material="gloss film (est)",
    colour="#15181a",
    finish="gloss black, mirrors a lamp as a bright slanted edge",
    refs=[("M7", "outline with 2.4 mm round corners"), ("FLAT", "gloss field"), ("USED_TOP", "real")],
    dims=dict(corner_r=t(2.4, "read by eye", 0.5)),
    build=["Thin gloss sheet on the top panel with the same openings."],
    detail=["One field with the needle strip frame below it."],
)
P.part(
    "xfader_panel",
    "Crossfader cover panel",
    "plate",
    dict(
        w=t(104.8, "x 279.6 to 384.4"), d=t(29.9, "y 327.4 to 357.3"), h=est(0.3, "separate sheet let in level with the top", 0.2)
    ),
    dims=dict(corner_r=t(2.0, "both rear corners", 0.3)),
    look=dict(type="plate"),
    material="painted sheet metal",
    colour="#26292b",
    finish="fine matt black",
    refs=[("M7", "outline"), ("FLAT", "panel and its two screws"), ("USED_TOP", "joint line")],
    build=["Flat sheet, two screw holes, slot for the crossfader."],
    detail=["Held by two screws; comes off to change the crossfader."],
)
PED = [
    [-26.33, 9.36],
    [-25.3, 9.15],
    [-24.3, 8.72],
    [-23.4, 8.1],
    [-22.7, 7.29],
    [-17.95, 0.63],
    [-17.4, 0.17],
    [-16.73, 0],
    [16.73, 0],
    [17.4, 0.17],
    [17.95, 0.63],
    [22.7, 7.29],
    [23.4, 8.1],
    [24.3, 8.72],
    [25.3, 9.15],
    [26.33, 9.36],
]
P.part(
    "foot_front",
    "Front pedestal",
    "foot",
    dict(w=F["F118"].w, d=est(30, "as deep as the pad is wide; hidden in every picture", 12), h=F["F118"].h),
    look=dict(type="foot"),
    profile=dict(kind="outline_xz", what="from the front, height from its underside", pts=PED, d=30, c="drw", src="M12", tol=0.2),
    material="moulded plastic (est)",
    colour="#131415",
    finish="matt black",
    refs=[("M12", "three across the front"), ("M13", "seen behind the rear edge"), ("REAR", "flank at x 604 to 610")],
    build=["Extrude the outline 30 mm."],
    unknown=["depth"],
)
P.part(
    "foot_pad",
    "Rubber pad of the front pedestal",
    "foot",
    dict(w=F["F119"].w, d=est(20, "hidden in every picture", 10), h=F["F119"].h),
    look=dict(type="foot"),
    material="rubber",
    colour="#0c0c0c",
    finish="matt",
    refs=[("M12", "width and height"), ("M13", "middle one from behind")],
    build=["Flat pad."],
    unknown=["depth"],
)
P.part(
    "foot_rear",
    "Rear foot pad",
    "foot",
    dict(w=re(56.0, "x 61.0 to 117.0"), d=est(15, "hidden in every picture", 8), h=re(1.9, "from the desk to the underside")),
    look=dict(type="foot"),
    material="rubber",
    colour="#0c0c0c",
    finish="matt",
    refs=[("M13", "two wide flat pads"), ("REAR", "black line under the case")],
    build=["Flat pad."],
    unknown=["depth"],
)
P.part(
    "screw",
    "Black countersunk screw, hexagon socket",
    "screw",
    dict(
        dia=photo(5.5, "FLAT", "dish of the head, 45 screws alike within 0.06", 0.2),
        h=est(0.25, "the head sits level with the panel", 0.15),
    ),
    dims=dict(
        ring_dia=photo(7.0, "FLAT", "dark edge of the countersink", 0.3),
        socket_w=photo(2.0, "FLAT", "dark hexagon in the middle", 0.4),
    ),
    look=dict(type="screw"),
    material="steel, black",
    colour="#2a2c2e",
    finish="satin black, bright rim in lamp light",
    refs=[("FLAT", "every screw"), ("USED_TOP", "real heads"), ("DDT_JOG", "close up"), ("DDT_PAD", "close up")],
    build=["Countersunk head level with the panel.", "Hexagon socket."],
    detail=["Lies in a countersink with a dark edge."],
)
P.part(
    "screw_wall",
    "Black screw of the walls",
    "screw",
    dict(dia=t(6.1, "head in plan, x 95.9 to 102.0", 0.1), h=t(2.22, "head behind the case edge", 0.1)),
    look=dict(type="screw"),
    dims=dict(recess_w=photo(2.2, "REAR", "cross recess", 0.5)),
    material="steel, black",
    colour="#141516",
    finish="satin black",
    profile=dict(
        kind="revolve",
        rz=[[3.14, 0], [3.14, 0.5], [3.05, 1.49], [2.32, 2.22], [0, 2.22]],
        base="rear panel",
        c="drw",
        src="M7",
        tol=0.1,
    ),
    refs=[("M7", "four behind the rear edge"), ("REAR", "heads")],
    build=["Pan head on a thin washer, cross recess."],
)
P.part(
    "screw_flat",
    "Black countersunk screw of the walls",
    "screw",
    dict(
        dia=photo(5.6, "HERO", "dark head across the front", 0.5),
        h=est(0.25, "level with the wall: nothing stands out in the plan drawing", 0.2),
    ),
    look=dict(type="screw"),
    dims=dict(ring_dia=photo(6.8, "HERO", "dark edge of the countersink", 0.6)),
    material="steel, black",
    colour="#141516",
    finish="satin black",
    refs=[("HERO", "eight across the front"), ("SV_FRONT", "real"), ("SV_LEFT", "four on the left end, real")],
    build=["Countersunk head level with the wall, dark hollow in its middle."],
)
P.part(
    "screw_xlr",
    "Black screw of the XLR sockets",
    "screw",
    dict(dia=t(5.48, "head in plan behind the case edge", 0.1), h=t(1.84, "stands out of the rear wall", 0.1)),
    look=dict(type="screw"),
    material="steel, black",
    colour="#141516",
    finish="satin black",
    refs=[("M7", "eight behind the rear edge"), ("REAR", "two at each socket")],
    build=["Pan head with a cross recess."],
    profile=dict(
        kind="revolve", rz=[[2.74, 0], [2.64, 1.1], [1.9, 1.84], [0, 1.84]], base="rear panel", c="drw", src="M7", tol=0.1
    ),
)

# ==== 4. JOG WHEEL ========================================================================================================
JX, JY = t(124.45, "middle of the circles"), t(185.89, "middle of the circles")
LEDS = [
    dict(
        box=[7.0, 2.8, 0.12],
        at=[round(79.85 * math.sin(math.radians(a)), 3), round(-79.85 * math.cos(math.radians(a)), 3), 0.3],
        turn=a,
        colour="#3096f8",
        glow=1.0,
    )
    for a in (i * 7.5 for i in range(48))
]
P.part(
    "jog_ring",
    "Light ring round the jog wheel",
    "ring",
    dict(dia=t(167.52, "outer circle"), h=est(0.35, "thin black ring, level with the panel but for its edge", 0.25)),
    dims=dict(
        opening_dia=t(165.85, "opening in the panel"),
        inner_dia=t(152.13, "inner circle"),
        led_count=t(48, "counted on the drawing and on the picture", 0),
        led_pitch_deg=t(7.5, "360 / 48", 0.02),
        led_len=t(7.0, "along the ring", 0.15),
        led_w=t(2.8, "radius 78.45 to 81.25", 0.1),
        first_led_deg=t(0, "one light points to the rear", 0.2),
    ),
    look=dict(type="ring", light="#3096f8"),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[76.07, -4.0], [83.76, -4.0], [83.76, 0.1], [83.4, 0.3], [76.3, 0.3], [76.07, 0], [76.07, -4.0]])]
        + LEDS,
        base="top face",
        c="drw",
        src="M7",
        tol=0.3,
    ),
    material="black plastic with clear windows",
    colour="#0b0c0d",
    finish="satin black",
    light=dict(colour="#3096f8", where="48 bars, each can light by itself to show the platter position"),
    refs=[("M7", "circles and 48 bars"), ("FLAT", "lit"), ("DDT_JOG", "real, lit"), ("HERO", "at an angle")],
    build=["Flat ring.", "48 flush windows, 7.0 x 2.8 mm, every 7.5 degrees."],
    detail=[
        "Lit blue, nearly white in the middle of a bar; dark when off. Colour read on the real unit (DDT_PAD); the maker picture shows a lighter sky blue."
    ],
)
JOGRZ = [[74.9, -2.0], [73.99, 0], [68.18, 12.39], [67.9, 12.75], [67.27, 12.97], [64.75, 12.97], [64.75, 12.4]]
ARCH = [
    [-7.91, 73.83],
    [-7.25, 72.74],
    [-6.59, 71.84],
    [-5.93, 71.15],
    [-5.27, 70.6],
    [-4.61, 70.13],
    [-3.96, 69.74],
    [-3.3, 69.43],
    [-2.64, 69.18],
    [-1.98, 68.99],
    [-1.32, 68.85],
    [-0.66, 68.77],
    [0, 68.74],
]
ARCH += [
    [-x, q] for x, q in ARCH[-2::-1]
]  # upright wall of one hollow in plan: x along the rim, distance from the middle of the wheel
CONE, SC = dict(rz=JOGRZ + [[0, 12.4], [0, -2.0]]), []
for i in range(18):
    a = 20.0 * i
    SC.append(dict(xy=[[x, -q] for x, q in ARCH] + [[8.1, -76.5], [-8.1, -76.5]], h=16, at=[0, 0, -2.2], turn=a, cut=True))
for i in range(18):
    a = 20.0 * i
    b = math.radians(a + 10)
    sb, cb = math.sin(b), math.cos(b)
    SC.append(
        dict(pts=[[66.0, -2.0], [74.49, -2.0], [68.75, 6.448], [66.0, 6.448]], d=15.8, turn=a - 90, colour="#8f9294")
    )  # sloping floor
    SC.append(
        dict(
            xy=[[x, -q + 0.05] for x, q in ARCH] + [[x * 0.985, -q - 0.12] for x, q in ARCH[::-1]],
            h=14,
            at=[0, 0, -1.9],
            turn=a,
            colour="#1f49ff",
            glow=0.6,
            within=CONE,
        )
    )  # lit wall
    for side in (-0.825, 0.825):
        SC.append(
            dict(
                box=[0.16, 13.3, 0.1],
                at=[round(71.13 * sb + side * cb, 3), round(-71.13 * cb + side * sb, 3), 6.1],
                axis=[round(0.9056 * sb, 4), round(-0.9056 * cb, 4), 0.4242],
                colour="#2a2c2e",
            )
        )
P.part(
    "jog_rim",
    "Jog wheel rim with 18 finger hollows",
    "jog",
    dict(
        dia=t(149.6, "foot of the rim in the well", 0.3),
        top_dia=t(134.53, "edge of the upper face"),
        h=fr(12.97, "z 46.45 to 59.42"),
    ),
    look=dict(
        type="jog_wheel",
        style="scalloped display_centre",
        top_finish="metal",
        top_color="#2b2d2f",
        rim_color="#8f9294",
        hub_color="#1a1b1c",
        scallops=18,
        scallop_len_mm=15.6,
        recess_dia=167.5,
        light="#1f49ff",
    ),
    dims=dict(
        opening_dia=t(152.13, "well in the ring"),
        dia_at_panel=fr(148.0, "at the level of the panel, x 50.48 to 198.4", 0.2),
        upper_edge_dia=fr(136.4, "z 58.84"),
        plate_dia=t(129.49, "inner edge of the upper face"),
        rim_face_w=t(2.52, "bright ring round the plate"),
        scallop_count=t(18, "every 20 degrees, one points to the player", 0),
        scallop_w_foot=t(15.8, "chord at the foot, x -7.91 to 7.91", 0.2),
        scallop_half_angle_deg=t(6.1, "at the foot", 0.1),
        scallop_top_h=fr(11.15, "crown of the hollow, z 57.6"),
        scallop_lip_h=fr(6.45, "upper edge of the sloping floor, z 52.9"),
        scallop_wall_h=fr(4.7, "upright lit wall at the crown, 6.45 to 11.15", 0.2),
        scallop_wall_r=t(68.74, "wall at the crown, from the middle of the wheel"),
        scallop_depth=t(2.2, "level distance from the side (radius 70.95) to the wall at the height of the lip", 0.4),
        scallop_floor_lean_deg=fr(34.2, "floor against the vertical: 1.47 down for 1 out", 1),
        scallop_first_deg=t(0, "one hollow points exactly to the rear, one to the player", 0.3),
        lean_deg=fr(25.1, "side against the vertical", 0.3),
        seam_count=t(18, "narrow strips between the hollows, level with the side", 0),
        seam_w=t(1.65, "width of a strip", 0.1),
    ),
    profile=dict(kind="solids", solids=[CONE] + SC, base="top face; it goes on below in the well", c="drw", src="M12", tol=0.3),
    material="translucent plastic, metallic grey paint on its face (est)",
    colour="#8f9294",
    finish="satin silver-grey rim, side dark grey when off",
    light=dict(colour="#1f49ff", where="the side glows blue from inside, strongest in the arch of every hollow"),
    detail=[
        "The side leans in at 25 degrees from 148 mm at the panel to 136 mm at the top.",
        "18 scoops, one every 20 degrees, one points exactly to the player: 15.8 mm wide at the foot, arched, crown 11.15 mm above the panel.",
        "Each scoop has an upright wall that follows the arch in plan and a flat floor that slopes out from 6.45 mm high at the wall to the foot. The wall is 4.7 mm high at the crown and thins out down both legs: this crescent is what glows blue. The floor is grey like the side.",
        "Between two scoops runs a flat strip, 1.65 mm wide, level with the side, drawn by two fine dark lines.",
        "The upper edge is a bright ring 2.5 mm wide round the plate.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None),
    refs=[
        ("M12", "side view with the hollows"),
        ("M7", "plan with 18 hollows"),
        ("DDT_JOG", "real, close up"),
        ("HERO", "at an angle"),
        ("SV_LF", "real, not lit"),
    ],
    build=[
        "Revolve the profile.",
        "Cut 18 upright arches straight down (outline in the profile).",
        "Put the sloping grey floor in each.",
        "Make the upright wall blue and lit.",
        "Draw two fine dark lines between every two scoops.",
    ],
)
BAR = lambda r0, r1, w0, w1, n, z: [
    dict(
        xy=[[-w0 / 2, -r0], [w0 / 2, -r0], [w1 / 2, -r1], [-w1 / 2, -r1]],
        h=0.03,
        at=[0, 0, z],
        turn=360 / n * i,
        colour="#eef0f1",
    )
    for i in range(n)
]
P.part(
    "jog_plate",
    "Jog wheel top plate",
    "jog",
    dict(dia=t(129.49, "plate"), h=est(0.55, "sheet on the rim, level with its edge", 0.3)),
    dims=dict(
        bars=photo(48, "FLAT", "outer ring, counted", 0),
        bar_pitch_deg=photo(7.5, "FLAT", "360 / 48", 0.02),
        outer_bar_r0=photo(22.0, "FLAT", "inner end", 0.4),
        outer_bar_r1=photo(30.2, "FLAT", "outer end", 0.4),
        outer_bar_w=photo(1.6, "FLAT", "at the outer end", 0.3),
        inner_fan_r0=photo(5.2, "FLAT", "inner end", 0.5),
        inner_fan_r1=photo(19.3, "FLAT", "outer end", 0.4),
    ),
    look=dict(type="jog_plate"),
    profile=dict(
        kind="solids",
        solids=[dict(cyl=[129.4, 0.55], bevel=0.1)] + BAR(22.0, 30.2, 0.55, 1.6, 48, 0.55) + BAR(5.2, 19.3, 0.3, 1.35, 48, 0.55),
        base="underside",
        c="photo",
        src="FLAT",
        tol=0.5,
    ),
    material="aluminium, black",
    colour="#26282a",
    finish="spun: fine circular lines with bright fan highlights, white print",
    refs=[("M7", "circle"), ("FLAT", "print and fan highlights"), ("DDT_JOG", "real, close up"), ("USED_TOP", "real")],
    build=["Flat disc with radial anisotropy.", "Print two rings of 48 bars."],
    detail=["Outer ring of 48 white wedges, inner fan of 48 white wedges with a split outer end."],
)

# ==== 5. KNOBS ============================================================================================================
KN = [
    [3.7, 0.05],
    [3.7, 1.06],
    [6.8, 1.06],
    [6.75, 2.56],
    [5.5, 2.56],
    [5.26, 19.17],
    [5.05, 19.95],
    [4.6, 20.45],
    [4.05, 20.61],
    [2.1, 20.93],
    [0, 21.02],
]
FL = dict(
    flutes=t(11, "one every 30 degrees, none at the pointer", 0),
    flute_pitch_deg=t(30, "plan", 0.3),
    flute_w=re(0.9, "side view", 0.15),
    flute_depth=t(0.35, "radius 5.40 to 5.05", 0.1),
    flute_top_h=re(20.2, "round upper end of the flutes", 0.15),
)


def knob(id, name, colour, finish, refs, part=None, skirt=None, extra=()):
    P.part(
        id,
        name,
        "knob",
        dict(dia=re(13.6, "skirt", 0.1), h=re(21.0, "crown of the cap, z 67.47", 0.15), top_dia=re(8.14, "flat part of the cap")),
        dims=dict(
            skirt_h0=re(1.06, "lower edge of the skirt, z 47.51"),
            skirt_h1=re(2.56, "upper edge of the skirt, z 49.01"),
            collar_dia=re(7.4, "collar under the skirt", 0.2),
            body_dia_bottom=re(11.0, "at the skirt", 0.1),
            body_dia_top=re(10.5, "z 65.62", 0.1),
            pointer_w=re(1.0, "white bar", 0.1),
            pointer_top_h=re(21.4, "top of the bar, z 67.9", 0.1),
            pointer_len=t(4.9, "from near the middle to the edge, then down the side", 0.4),
            opening_dia=est(7.6, "hole for the collar, hidden under the skirt", 0.8),
            **FL,
        ),
        look=dict(
            type="knob",
            style="knob_pointer fluted",
            cap_color=colour,
            body_color=colour,
            ribs=12,
            skirt_dia=13.6,
            ring_color=skirt or colour,
        ),
        profile=dict(kind="revolve", rz=KN, base="top face", c="drw", src="M13", tol=0.15),
        material="plastic",
        colour=colour,
        finish=finish,
        maker_part=part,
        detail=[
            "Nearly upright body on a flat skirt 1.5 mm thick; slightly domed cap.",
            "11 shallow flutes up to the round upper edge.",
            "White bar on the cap, over the edge and down the side to the skirt.",
        ]
        + list(extra),
        motion=dict(kind="rotate", axis="z", range_deg=t(300, "end dots at 210 and 150 degrees", 2)),
        mount="push fit on a 6 mm shaft (est)",
        refs=refs,
        build=["Revolve the profile.", "Cut the flutes.", "Add the white bar, 1.0 mm wide."],
        unknown=["shaft bore"],
    )


knob(
    "knob",
    "Black knob (EQ, FX, levels)",
    "#17191a",
    "satin black, white bar",
    [("M13", "side view"), ("M7", "plan"), ("HERO", "at an angle"), ("MIXCU", "close up"), ("USED_TOP", "real")],
    part="100-JC06-2634A",
)
knob(
    "knob_level",
    "Grey knob (channel LEVEL, MIC LEVEL)",
    "#7d8184",
    "satin grey, white bar",
    [("M13", "side view"), ("M7", "plan"), ("HERO", "at an angle"), ("SV_LEFT", "real: grey MIC knob"), ("MIXCU", "close up")],
    part="100-7K-2634A",
    extra=["Same shape as the black knob, in grey."],
)
KF = [
    [3.8, 0.05],
    [3.8, 1.06],
    [8.3, 1.06],
    [8.24, 2.56],
    [6.98, 2.56],
    [6.51, 13.04],
    [6.45, 14.0],
    [6.27, 16.0],
    [6.05, 17.6],
    [5.67, 19.46],
    [5.4, 20.1],
    [5.09, 20.38],
    [4.54, 20.61],
    [2.4, 20.93],
    [0, 21.02],
]
P.part(
    "knob_filter",
    "FILTER knob",
    "knob",
    dict(dia=re(16.6, "skirt", 0.1), h=re(21.0, "crown of the cap, z 67.47", 0.15), top_dia=t(9.05, "flat part of the cap")),
    dims=dict(
        skirt_h0=re(1.06, "z 47.51"),
        skirt_h1=re(2.56, "z 49.01"),
        body_dia_bottom=re(13.96, "at the skirt", 0.1),
        body_dia_middle=re(13.0, "z 59.49", 0.1),
        body_dia_top=re(11.34, "z 65.91", 0.1),
        pointer_w=re(1.2, "white bar", 0.15),
        pointer_top_h=re(21.65, "highest point of the unit, z 68.1", 0.1),
        flutes=t(11, "one every 30 degrees, none at the pointer", 0),
        flute_pitch_deg=t(30, "plan", 0.3),
        flute_w=t(2.0, "plan", 0.3),
        flute_depth=t(0.6, "plan", 0.2),
        opening_dia=est(7.8, "hidden under the skirt", 0.8),
    ),
    look=dict(
        type="knob",
        style="knob_pointer fluted",
        cap_color="#8b8f92",
        body_color="#7d8184",
        ribs=12,
        skirt_dia=16.6,
        ring_color="#7d8184",
    ),
    profile=dict(kind="revolve", rz=KF, base="top face", c="drw", src="M13", tol=0.15),
    material="plastic",
    colour="#7d8184",
    finish="satin grey, white bar",
    maker_part="100-7K-2633",
    motion=dict(kind="rotate", axis="z", range_deg=t(300, "as the other knobs", 5)),
    refs=[("M13", "side view"), ("M7", "plan"), ("HERO", "four in a row"), ("MIXCU", "close up"), ("USED_TOP", "real")],
    build=["Revolve the profile: the side curves in towards the top.", "Cut the flutes.", "Add the white bar."],
    detail=["Wider than the other knobs and curved in at the top.", "11 round flutes.", "A white crescent is printed round it."],
    unknown=["shaft bore"],
)
EN = [[7.0, 0.05], [6.95, 1.95], [6.3, 13.5], [6.1, 14.1], [5.7, 14.4], [5.05, 14.45], [0, 14.45]]


def encoder(id, name, ring, refs, part=None, extra=()):
    P.part(
        id,
        name,
        "encoder",
        dict(
            dia=re(13.95, "at the foot", 0.1),
            h=re(14.45, "z 60.9", 0.15),
            **(dict(ring_dia=re(16.9, "lit ring round the foot", 0.15)) if ring else {}),
        ),
        dims=dict(
            top_dia=t(10.11, "flat cap"),
            body_dia_top=re(12.6, "z 60.0", 0.1),
            flutes=t(18, "narrow grooves, one every 20 degrees", 0),
            flute_pitch_deg=t(20, "plan", 0.2),
            flute_w=re(1.05, "side view", 0.15),
            flute_depth=t(0.55, "radius 6.35 to 6.9", 0.15),
            flute_bottom_h=re(2.95, "round lower end, z 49.4", 0.15),
            opening_dia=(t(17.4, "opening of the ring") if ring else est(8, "hidden under the knob", 1)),
        ),
        look=dict(
            type="encoder",
            style="encoder fluted",
            cap_color="#1b1d1e",
            body_color="#141516",
            ribs=18,
            **(dict(light="#ffffff") if ring else {}),
        ),
        profile=dict(kind="revolve", rz=EN, base="top face", c="drw", src="M13", tol=0.15),
        material="plastic",
        colour="#141516",
        finish="satin black, no pointer",
        maker_part=part,
        motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.6, "usual push travel", 0.4)),
        refs=refs,
        build=["Revolve the profile.", "18 grooves that end 3 mm above the panel."],
        detail=["Straight, slightly tapered drum without a skirt."] + list(extra),
    )


encoder(
    "encoder",
    "BEATS and KEY dial, turn and push",
    False,
    [("M13", "side view"), ("M7", "plan"), ("DDT_KEY", "from above"), ("HERO", "at an angle")],
)
encoder(
    "encoder_select",
    "SELECT/LOAD dial, turn and push",
    True,
    [("M13", "side view with its ring"), ("M7", "plan"), ("HERO", "lit ring"), ("SV_LF", "real")],
    extra=["Stands in a white lit ring."],
)
P.part(
    "select_ring",
    "Lit ring of the SELECT/LOAD dial",
    "ring",
    dict(dia=re(16.9, "side view, x 217.2 to 234.1", 0.15), h=re(1.95, "z 48.4", 0.1)),
    dims=dict(opening_dia=t(18.49, "opening in the panel"), inner_dia=est(14.3, "just wider than the dial", 0.4)),
    look=dict(type="ring", light="#ffffff"),
    profile=dict(
        kind="revolve",
        rz=[[7.15, 0], [8.5, 0], [8.45, 1.5], [8.0, 1.95], [7.15, 1.95], [7.15, 0]],
        base="top face",
        c="drw",
        src="M13",
        tol=0.15,
    ),
    material="milky plastic",
    colour="#eef0f0",
    finish="satin white",
    light=dict(colour="#ffffff", where="whole ring"),
    refs=[("M13", "side view"), ("M7", "circles"), ("HERO", "lit white")],
    build=["Ring with a round upper edge."],
)

# ==== 6. KEYS =============================================================================================================
TR = dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch under the key", 0.3))
KH = fr(1.9, "z 48.35", 0.1)
# lit colours read on the real unit in the review photos (NIGHT, DDT_PAD); the maker picture shows blue as '#29b6ff' and red as amber '#ffa51f'
BLUE, LOOP, RED, AMBER, WHITE_L, GREEN = "#3a64fa", "#4859f7", "#f25b47", "#ffa51f", "#f6f8f8", "#22e34a"
OFF = "When off, the edge is milky grey-white and the lettering light grey."


def key(
    id,
    name,
    ow,
    od,
    w,
    d,
    pw,
    pd,
    light,
    refs,
    r=0.9,
    style="framed",
    colour="black top, clear edge",
    finish="satin black print on a clear moulding",
    detail=(),
    part=None,
    where="edge all round and lettering",
    material="clear plastic, printed top",
    **kw,
):
    P.part(
        id,
        name,
        "button",
        dict(w=t(w, "key", 0.15), d=t(d, "key", 0.15), h=KH, corner_r=est(r, "read by eye", 0.3)),
        dims=dict(
            opening_w=t(ow, "opening", 0.15),
            opening_d=t(od, "opening", 0.15),
            print_w=t(pw, "black field on the key", 0.15),
            print_d=t(pd, "black field on the key", 0.15),
            wall_h=fr(1.41, "upright side below the round edge, z 47.86", 0.1),
            top_edge_r=fr(0.5, "round upper edge", 0.15),
            **kw.pop("dims", {}),
        ),
        look=dict(type="button", style=style, hole=dict(w=ow, d=od), **({"light": light} if light else {})),
        material=material,
        colour=colour,
        finish=finish,
        light=dict(colour=light, where=where) if light else None,
        motion=TR,
        refs=refs,
        detail=list(detail) + [OFF],
        maker_part=part,
        build=[
            "Rounded box with a 0.5 mm round upper edge.",
            "Opening 0.6 mm larger all round.",
            "Black field printed on the top, the clear edge glows.",
        ],
        **kw,
    )


RK = [("M7", "plan"), ("M12", "side view"), ("HERO", "lit")]
key(
    "key_wide",
    "Key 17 x 7.6 (FX ON, BACK, L.PREP, FILES, PANEL, CUE, SPLIT)",
    18.26,
    8.70,
    17.06,
    7.56,
    15.4,
    5.9,
    BLUE,
    RK + [("MIXCU", "close up"), ("USED_TOP", "real, off")],
    detail=[
        "Blue: FX ON 1 to 3, CUE of channels 1 and 2. Red: CUE of channels 3 and 4 (amber in the maker picture). White: BACK, L.PREP, FILES, PANEL and SPLIT."
    ],
)
key(
    "key_assign",
    "Key 11.5 x 7 (FX assign, x1/2, x2, PARAM)",
    12.70,
    8.19,
    11.51,
    7.00,
    9.86,
    5.36,
    BLUE,
    RK + [("DDT_PAD", "real, partly in the picture"), ("USED_TOP", "real, off")],
    detail=["Blue: FX ASSIGN 1 to 4, X1/2, X2. Red: both PARAM keys (amber in the maker picture)."],
)
key(
    "key_mode",
    "Pad mode key",
    25.19,
    9.19,
    22.99,
    7.00,
    21.68,
    5.41,
    "#2283ff",
    RK + [("DDT_PAD", "real, close up")],
    detail=[
        "Colour of each key in its first mode: CUE blue and ROLL aqua (real photos and guide), SLICER red and SAMPLER purple (guide). The maker picture shows SLICER pink.",
        "Second modes (guide): CUE LOOP green, FLIP red, SAVED LOOP yellow, SLICER LOOP blue, VELOCITY SAMP. light blue, PITCH PLAY green.",
    ],
)
key("key_sync", "SYNC key", 29.77, 8.70, 28.57, 7.47, 26.20, 5.41, BLUE, RK + [("USED_TOP", "real, off")])
key("key_autoloop", "AUTO LOOP key", 31.69, 8.19, 30.52, 7.01, 28.85, 5.38, BLUE, RK + [("DDT_PAD", "real, lit")])
P.part(
    "key_shift",
    "SHIFT key",
    "button",
    dict(w=t(17.49, "key", 0.15), d=t(8.0, "key", 0.15), h=KH, corner_r=est(0.9, "read by eye", 0.3)),
    dims=dict(
        opening_w=t(27.7, "upper edge of the well", 0.3),
        opening_d=t(16.2, "upper edge of the well", 0.3),
        opening_corner_r=t(4.85, "upper edge of the well", 0.2),
        well_floor_w=t(22.99, "floor of the well", 0.2),
        well_floor_d=t(13.49, "floor of the well", 0.2),
        key_hole_w=t(18.99, "opening for the key", 0.15),
        key_hole_d=t(9.49, "opening for the key", 0.15),
        well_depth=est(1.5, "slope of the well edge in the picture", 0.8),
    ),
    look=dict(type="button", style="lit_full", light=WHITE_L, hole=dict(w=27.7, d=16.2)),
    material="milky plastic, dark print",
    colour="#f2f4f4 lit",
    finish="satin white, dark lettering",
    light=dict(colour=WHITE_L, where="the whole key"),
    motion=TR,
    refs=[("M7", "plan"), ("FLAT", "lit"), ("HERO", "in its well"), ("USED_TOP", "real, off")],
    detail=[
        "It stands in a sunk black well with round corners and sloping sides.",
        "When off it is milky grey-white with dark letters.",
    ],
    build=["Rounded box.", "Sloping well round it."],
)
P.part(
    "key_transport",
    "CUE and PLAY/PAUSE key",
    "button",
    dict(w=t(27.42, "key", 0.2), d=t(22.42, "key", 0.2), h=KH, corner_r=est(1.0, "read by eye", 0.3)),
    dims=dict(
        opening_w=t(29.85, "opening", 0.2),
        opening_d=t(24.68, "opening", 0.2),
        plate_w=t(26.45, "metal plate on the key", 0.2),
        plate_d=t(21.46, "metal plate on the key", 0.2),
        wall_h=fr(1.41, "upright side, z 47.86", 0.1),
    ),
    look=dict(type="button", style="transport metal_bezel", light=WHITE_L, hole=dict(w=29.85, d=24.68)),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, 0], [0, 1.41], [0.15, 1.72], [0.48, 1.8]], w=27.42, d=22.42, r=1.0, colour="#eef0f0", glow=0.6),
            dict(box=[26.45, 21.46, 0.1], r=0.7, at=[0, 0, 1.8], colour="#6d7173", metal=True),
        ],
        base="top face",
        c="drw",
        src="M12",
        tol=0.15,
    ),
    material="metal plate on a clear moulding",
    colour="#6d7173 plate, clear edge",
    finish="spun: bright fan highlights from the middle",
    light=dict(colour="CUE white, PLAY green", where="edge all round and lettering"),
    motion=TR,
    refs=[("M7", "plan"), ("M12", "side view"), ("HERO", "lit"), ("USED_TOP", "real, spun plate"), ("SV_FRONT", "real")],
    detail=["The plate is a thin glued overlay with cut-out lettering.", OFF],
    build=["Rounded clear box.", "Thin metal plate on it with radial highlights.", "Emissive lettering."],
)


def round_key(
    id,
    name,
    dia,
    hole,
    prt,
    colour,
    light,
    refs,
    detail=(),
    style="round_icon",
    finish="satin black print on a clear dome",
    where="ring round the black field",
    dome=0.55,
    **kw,
):
    P.part(
        id,
        name,
        "button",
        dict(dia=t(dia, "key", 0.15), h=re(1.95, "crown, z 48.4", 0.1)),
        dims=dict(
            opening_dia=t(hole, "opening", 0.15),
            top_print_dia=t(prt, "black field on the key", 0.15),
            wall_h=re(1.4, "upright side below the dome", 0.15),
            dome_rise=re(dome, "dome", 0.15),
            **kw.pop("dims", {}),
        ),
        look=dict(type="button", style=style, light=light, hole_dia=hole),
        profile=dict(
            kind="solids",
            solids=[
                dict(
                    rz=[
                        [dia / 2, 0],
                        [dia / 2, 1.35],
                        [dia / 2 * 0.9, 1.52],
                        [dia / 2 * 0.62, 1.76],
                        [dia / 2 * 0.3, 1.92],
                        [0, 1.95],
                    ],
                    **(dict(colour=light, glow=0.8) if style != "rubber" else {}),
                )
            ]
            + (
                [
                    dict(
                        rz=[[prt / 2, 1.3], [prt / 2, 1.55], [prt / 2 * 0.7, 1.78], [prt / 2 * 0.34, 1.94], [0, 1.97]],
                        colour="#141618",
                    )
                ]
                if style == "round_icon"
                else []
            ),
            base="top face; the second solid is the black printed field",
            c="drw",
            src="M13",
            tol=0.15,
        ),
        material=kw.pop("material", "clear plastic, printed top"),
        colour=colour,
        finish=finish,
        light=dict(colour=light, where=where),
        motion=TR,
        refs=refs,
        detail=["Slightly domed."] + list(detail) + [OFF],
        build=["Low cylinder with a dome.", "Black field printed on the top."],
        **kw,
    )


round_key(
    "key_round_s",
    "Small round key",
    7.06,
    8.70,
    6.28,
    "black top, clear edge",
    RED,
    [("M7", "plan"), ("M13", "side view"), ("DDT_KEY", "lit, maker picture"), ("NIGHT", "real, lit"), ("USED_TOP", "real, off")],
    detail=[
        "All of them light red: MIC ON, TALK OVER, ECHO, KEY LOCK, SORT, BEAT GRID, PITCH BEND (amber in the maker picture)."
    ],
)
round_key(
    "key_round_l",
    "Large round key (TAP, CENSOR, VINYL, SLIP)",
    9.53,
    11.20,
    8.65,
    "black top, clear edge",
    RED,
    [("M7", "plan"), ("M13", "side view"), ("DDT_KEY", "lit, maker picture"), ("NIGHT", "real, lit"), ("USED_TOP", "real, off")],
    detail=["Blue: TAP. Red: CENSOR, VINYL and SLIP (amber in the maker picture)."],
)
round_key(
    "key_deck",
    "DECK key",
    9.53,
    11.4,
    9.0,
    "milky, dark figure",
    BLUE,
    [("M7", "plan"), ("HERO", "lit"), ("USED_TOP", "real, off")],
    style="lit_full",
    finish="satin, the whole key is lit; dark figure",
    where="the whole key",
    material="milky plastic, dark print",
    detail=[
        "Decks 1 and 2 light blue, nearly white in the middle. Decks 3 and 4 amber: seen only in the maker picture; most other keys that are amber there are red on the real unit.",
        "Two of them stand in one long sunk well.",
    ],
)
round_key(
    "key_usb",
    "USB selector key",
    7.5,
    9.0,
    7.0,
    "#16181a",
    "#ffffff",
    [("M7", "plan"), ("M13", "side view"), ("FLAT", "from above"), ("HERO", "at an angle")],
    style="rubber",
    finish="satin black dome",
    where="not lit",
    material="plastic",
)
P.part(
    "key_well_deck",
    "Sunk well of the DECK keys",
    "bezel",
    dict(w=t(19.69, "outer edge", 0.2), d=t(39.6, "outer edge", 0.3), h=est(1.5, "depth of the well", 0.8)),
    dims=dict(floor_w=t(17.39, "inner edge", 0.2), corner_r=t(9.85, "round ends", 0.2)),
    look=dict(type="bezel"),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, -1.5], [0, 0.02]], w=19.69, d=39.6, r=9.8),
            dict(inset=[[1.15, 0], [0, 1.6]], w=19.4, d=39.3, r=9.6, at=[0, 0, -1.4], cut=True),
        ],
        base="top face",
        c="est",
        src="M7",
        tol=0.6,
    ),
    material="plastic",
    colour="#0d0e0f",
    finish="satin black, sloping sides",
    refs=[("M7", "three outlines"), ("FLAT", "dark well with blue and amber light"), ("HERO", "sunk")],
    build=["Long well with round ends and sloping sides."],
)
P.part(
    "key_well_bend",
    "Sunk well of the PITCH BEND keys",
    "bezel",
    dict(w=t(31.2, "outer edge", 0.3), d=t(15.2, "outer edge", 0.3), h=est(1.5, "depth of the well", 0.8)),
    dims=dict(floor_w=t(24.9, "inner outline", 0.3), floor_d=t(8.9, "inner outline", 0.3), corner_r=t(7.6, "round ends", 0.2)),
    look=dict(type="bezel"),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, -1.5], [0, 0.02]], w=31.2, d=15.2, r=7.55),
            dict(inset=[[1.15, 0], [0, 1.6]], w=30.9, d=14.9, r=7.4, at=[0, 0, -1.4], cut=True),
        ],
        base="top face",
        c="est",
        src="M7",
        tol=0.6,
    ),
    material="plastic",
    colour="#0d0e0f",
    finish="satin black, sloping sides",
    refs=[("M7", "outlines"), ("FLAT", "dark well"), ("HERO", "sunk")],
    build=["Long well with round ends and sloping sides."],
)
P.part(
    "pad",
    "Performance pad",
    "pad",
    dict(
        w=fr(23.99, "side view", 0.1), d=t(23.99, "plan", 0.15), h=fr(1.9, "z 48.34", 0.1), corner_r=est(1.2, "read by eye", 0.4)
    ),
    dims=dict(
        opening_w=t(25.09, "opening", 0.15),
        opening_d=t(25.09, "opening", 0.15),
        top_w=fr(22.0, "flat top", 0.1),
        top_edge_r=fr(1.0, "round upper edge, z 47.35 to 48.34", 0.1),
    ),
    look=dict(type="performance_pad", style="pad_rgb", light="#4cc8ff", photo_color="#7fdcff", hole=dict(w=25.09, d=25.09)),
    material="milky silicone",
    colour="#d9dddd",
    finish="satin; milky grey-white when off",
    light=dict(colour="any (RGB)", where="the whole pad, brightest in the middle"),
    motion=dict(kind="press", axis="z", travel_mm=est(0.3, "pressure sensor under the rubber", 0.3)),
    refs=[
        ("M7", "plan"),
        ("M12", "side view"),
        ("DDT_PAD", "real, lit, close up"),
        ("USED_TOP", "real, off"),
        ("HERO", "lit in several colours"),
    ],
    build=["Rounded box, upper edge 1 mm round.", "Emission stronger in the middle."],
)

# ==== 7. FADERS, STRIPS, SWITCHES, LIGHTS =================================================================================
P.part(
    "needle_strip",
    "NEEDLE DROP strip",
    "strip",
    dict(w=T["F619"].w, d=T["F619"].h, h=est(0.1, "lies below the panel", 0.3)),
    dims=dict(
        opening_w=t(163.3, "inner edge of the sloping frame", 0.5),
        opening_d=t(17.2, "inner edge of the sloping frame", 0.5),
        frame_w=t(167.3, "x 36.8 to 204.1", 0.3),
        frame_d=t(19.9, "y 75.5 to 95.4", 0.3),
        sunk=est(1.5, "sloping black frame in the picture", 0.7),
        ticks=t(53, "white marks", 0),
        tick_pitch=t(2.887, "white marks", 0.01),
        tick_w=t(0.4, "white marks", 0.05),
        tick_len=t(5.94, "white marks", 0.1),
    ),
    look=dict(type="touch_strip", light="#ffffff", leds=dict(count=53)),
    material="plastic",
    colour="#2c3134",
    finish="satin dark grey field in a black sloping frame",
    refs=[("M7", "plan"), ("FLAT", "field and frame"), ("DDT_KEY", "close up"), ("USED_TOP", "real")],
    build=["Field sunk with sloping black sides.", "White marks printed."],
    detail=["51 short marks and one longer mark at each end; the marks are printed, not lit."],
)
P.part(
    "tempo_slot",
    "Tempo slider slot",
    "fader_slot",
    dict(w=t(6.49, "x 20.76 to 27.25", 0.1), d=t(113.4, "y 126.2 to 239.6", 0.2), h=est(2.0, "sunk black frame", 1)),
    dims=dict(
        opening_w=t(6.49, "frame", 0.1),
        opening_d=t(113.4, "frame", 0.2),
        slot_w=t(3.2, "x 22.4 to 25.6", 0.1),
        slot_d=t(110.2, "y 127.8 to 238.0", 0.2),
    ),
    look=dict(type="fader_slot"),
    material="plastic",
    colour="#0c0d0e",
    finish="satin black",
    refs=[("M7", "plan"), ("FLAT", "dark slot"), ("DDT_JOG", "real, partly")],
    build=["Sunk frame with an open slot 3.2 mm wide."],
)
P.part(
    "channel_slot",
    "Channel fader slot",
    "fader_slot",
    dict(w=t(8.2, "x 257.8 to 266.0", 0.1), d=t(56.2, "y 253.2 to 309.4", 0.2), h=est(2.0, "sunk black frame", 1)),
    dims=dict(
        opening_w=t(8.2, "frame", 0.1),
        opening_d=t(56.2, "frame", 0.2),
        slot_w=t(4.8, "x 259.5 to 264.3", 0.1),
        slot_d=t(53.0, "y 254.8 to 307.8", 0.2),
    ),
    look=dict(type="fader_slot"),
    material="plastic",
    colour="#0c0d0e",
    finish="satin black",
    refs=[("M7", "plan"), ("FLAT", "dark slot"), ("USED_TOP", "real")],
    build=["Sunk frame with an open slot 4.8 mm wide."],
)
arc = [[9.95 - 6.3 * math.sin(math.radians(a)), 2.85 + 6.0 * (1 - math.cos(math.radians(a)))] for a in range(0, 91, 15)]
SADDLE = [[-9.95, 2.0], [9.95, 2.0]] + arc + [[3.65, 12.45], [3.3, 13.3], [2.6, 13.65]]
SADDLE = [[f2(a), f2(b)] for a, b in SADDLE]
SADDLE += [[-a, b] for a, b in SADDLE[:1:-1]]
P.part(
    "tempo_cap",
    "Tempo slider cap",
    "fader_cap",
    dict(
        cap=dict(
            w=t(17.99, "x 15.0 to 33.0", 0.1),
            d=t(19.93, "y 172.9 to 192.9", 0.1),
            h=fr(13.66, "z 60.11", 0.1),
            color="#151617",
            finish="gloss",
            line=True,
            line_color="#f0f0f0",
        )
    ),
    look=dict(type="pitch_fader"),
    dims=dict(
        ridge_d=t(7.3, "y 179.24 to 186.54", 0.1),
        line_d=t(1.1, "white line", 0.1),
        line_w=t(17.15, "over the top and down both ends", 0.2),
        ridge_top_h=fr(13.66, "z 60.11"),
        curve_top_h=fr(8.85, "where the hollow meets the ridge, z 55.30"),
        lip_h=fr(2.8, "z 49.25"),
        base_above_panel=fr(2.5, "z 48.95"),
        ridge_edge_r=fr(1.15, "round upper edge, z 58.94 to 60.11"),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(side=SADDLE, w=17.6), dict(box=[17.75, 1.1, 11.6], at=[0, 0, 2.05], colour="#f0f0f0")],
        base="top face",
        c="drw",
        src="M12",
        tol=0.3,
        what="saddle seen from its end; the curve is a quarter circle between two measured lines",
    ),
    material="plastic",
    colour="#151617",
    finish="gloss black, white line",
    motion=dict(kind="slide", axis="y", travel_mm=t(99.94, "marks y 132.92 to 232.86", 0.1)),
    refs=[("M7", "plan"), ("M12", "from the front"), ("DDT_JOG", "real, end of the cap"), ("HERO", "saddle shape")],
    build=[
        "Saddle: a ridge 7.3 mm wide in the middle, a hollow quarter circle down to a lip at the front and at the rear.",
        "White line across the ridge and down both ends.",
    ],
    detail=["The cap floats 2.5 mm above the panel."],
)
FW = [[-10.0, 1.35], [10.0, 1.35], [9.5, 15.66], [9.25, 16.15], [8.83, 16.34], [-8.83, 16.34], [-9.25, 16.15], [-9.5, 15.66]]
FN = [[-4.48, 1.3], [4.48, 1.3], [2.83, 15.65], [2.6, 16.1], [2.1, 16.34], [-2.1, 16.34], [-2.6, 16.1], [-2.83, 15.65]]
P.part(
    "fader_cap",
    "Channel fader and crossfader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=fr(20.0, "foot, seen from the front", 0.1),
            d=fr(8.96, "foot of the crossfader cap, seen from its side", 0.1),
            h=fr(16.34, "z 62.79", 0.1),
            color="#121314",
            finish="satin",
            line=True,
            line_color="#f5f5f5",
        )
    ),
    look=dict(type="channel_fader"),
    dims=dict(
        base_above_panel=fr(1.35, "z 47.8"),
        top_w=fr(19.0, "below the round edge", 0.1),
        top_d=fr(5.66, "below the round edge", 0.1),
        top_corner_r=fr(0.67, "round upper edge", 0.1),
        line_w=fr(1.0, "white insert", 0.1),
    ),
    profile=dict(kind="two outlines", wide=FW, narrow=FN, c="drw", src="M12", tol=0.15),
    material="plastic, white insert",
    colour="#121314",
    finish="satin black, white line over the top and down both ends",
    maker_part="100-22-2824",
    motion=dict(kind="slide", travel_mm=t(44.6, "channel marks 44.97, crossfader marks 44.2", 0.3)),
    refs=[
        ("M12", "from the front and from the side"),
        ("M7", "plan"),
        ("HERO", "four in a row"),
        ("USED_TOP", "real"),
        ("SV_FRONT", "real"),
    ],
    build=["Body both outlines share.", "White insert through the middle, 1.0 mm wide."],
    detail=["Two black halves with a white insert between them."],
)
P.part(
    "switch",
    "Slide switch in a sunk frame (input, crossfader assign)",
    "switch",
    dict(
        w=t(19.49, "upper edge of the frame", 0.15),
        d=t(11.39, "upper edge of the frame", 0.15),
        h=est(0.3, "the cap stays below or level with the panel", 0.4),
    ),
    dims=dict(
        opening_w=t(19.49, "frame", 0.15),
        opening_d=t(11.39, "frame", 0.15),
        opening_corner_r=t(3.25, "frame", 0.2),
        floor_w=t(15.89, "floor", 0.15),
        floor_d=t(7.8, "floor", 0.15),
        cap_w=photo(5.0, "FLAT", "dark slider with a white line", 0.4),
        cap_d=photo(6.2, "FLAT", "dark slider with a white line", 0.4),
        line_w=t(1.0, "white line on the slider", 0.2),
        line_len=t(4.6, "white line on the slider", 0.3),
        floor_depth=est(2.0, "sloping sides in the picture", 1),
    ),
    look=dict(type="switch", style="slide"),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, -2.6], [0, 0.02]], w=19.4, d=11.3, r=3.2),
            dict(inset=[[1.8, 0], [0, 2.05]], w=19.0, d=10.9, r=3.0, at=[0, 0, -2.0], cut=True),
            dict(box=[5.0, 6.2, 1.9], r=0.3, at=[-2.05, 0, -2.0], colour="#17191a"),
            dict(box=[1.0, 4.6, 0.06], at=[-2.05, 0, -0.1], colour="#f5f5f5"),
        ],
        base="top face; the frame goes down 2 mm",
        c="est",
        src="M7",
        tol=1.0,
    ),
    material="plastic",
    colour="#101112",
    finish="satin black, white line on the slider",
    motion=dict(kind="slide", axis="x", travel_mm=t(4.0, "the two marks of the input switch lie 4.1 mm apart", 0.3)),
    refs=[("M7", "plan"), ("MIXCU", "close up"), ("FLAT", "from above"), ("USED_TOP", "real")],
    build=["Sunk rounded frame with sloping sides.", "Slider with a white line."],
    detail=["The input switch has two places, the assign switch three."],
)
LEDW = dict(material="smoked acrylic", colour="#0a0b0b", finish="satin black, clear windows")
P.part(
    "meter_ch",
    "Channel level meter window",
    "lens",
    dict(w=t(5.64, "window", 0.1), d=t(74.17, "window", 0.15), h=est(0.15, "level with the panel", 0.15)),
    look=dict(type="led_meter", style="window"),
    dims=dict(
        opening_w=t(5.64, "window", 0.1),
        opening_d=t(74.17, "window", 0.15),
        led_w=t(2.0, "bar", 0.1),
        led_d=t(5.0, "bar", 0.1),
        led_pitch=t(7.195, "bars", 0.02),
    ),
    light=dict(colour="1 red, 4 yellow, 5 green", count=10),
    refs=[("M7", "window and bars"), ("MIXCU", "lit"), ("FLAT", "lit"), ("USED_TOP", "real, off")],
    build=["Narrow window.", "10 bars behind it."],
    **LEDW,
)
P.part(
    "meter_master",
    "Master level meter window",
    "lens",
    dict(w=t(5.64, "window", 0.1), d=t(52.65, "window", 0.15), h=est(0.15, "level with the panel", 0.15)),
    look=dict(type="led_meter", style="window"),
    dims=dict(
        opening_w=t(5.64, "window", 0.1),
        opening_d=t(52.65, "window", 0.15),
        led_w=t(2.0, "bar", 0.1),
        led_d=t(5.0, "bar", 0.1),
        led_pitch=t(7.195, "bars", 0.02),
    ),
    light=dict(colour="1 red, 2 yellow, 4 green", count=7),
    refs=[("M7", "window and bars"), ("MIXCU", "lit"), ("FLAT", "lit"), ("USED_TOP", "real, off")],
    build=["Narrow window.", "7 bars behind it."],
    **LEDW,
)
P.part(
    "usb_led",
    "USB 1 and USB 2 light",
    "led",
    dict(dia=t(3.0, "plan", 0.1), h=re(0.96, "lens, z 47.41", 0.15)),
    dims=dict(opening_dia=est(3.2, "just wider than the lens", 0.2)),
    look=dict(type="led", style="dome", light="#08c8ff"),
    material="clear plastic",
    colour="#08c8ff lit",
    finish="small dome",
    light=dict(colour="USB 1 blue, USB 2 orange", where="whole lens"),
    refs=[("M7", "plan"), ("M13", "side view"), ("FLAT", "lit")],
    build=["Low dome."],
    detail=["Dark when off."],
)
P.part(
    "usb_frame",
    "Raised frame of the USB selector",
    "bezel",
    dict(w=t(26.1, "x 248.8 to 274.9", 0.3), d=t(9.3, "y 15.3 to 24.6 at the key", 0.4), h=re(0.22, "z 46.67", 0.1)),
    dims=dict(arm_d=t(6.09, "both ends", 0.15)),
    look=dict(type="bezel"),
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[0, 0], [0, 0.16], [0.1, 0.22]], w=26.1, d=6.09, r=3.0), dict(cyl=[10.2, 0.22])],
        base="top face",
        c="drw",
        src="M7",
        tol=0.3,
    ),
    material="plastic",
    colour="#111213",
    finish="satin black",
    refs=[("M7", "outline"), ("M13", "height"), ("FLAT", "from above")],
    build=["Flat bar with round ends and a round middle."],
)
P.part(
    "tempo_led",
    "Centre light of the tempo slider",
    "led",
    dict(dia=t(2.3, "circle", 0.1), h=est(0.1, "level with the panel", 0.1)),
    look=dict(type="led", style="round", light="#2ae04a"),
    material="clear plastic",
    colour="#2ae04a lit",
    finish="flush window",
    light=dict(colour="#2ae04a", where="whole dot when the tempo is at 0"),
    refs=[("M7", "circle"), ("FLAT", "lit"), ("HERO", "lit")],
    build=["Flush dot."],
    detail=["Dark when off."],
)
P.part(
    "takeover_led",
    "Takeover arrow light of the tempo slider",
    "led",
    dict(w=t(3.24, "triangle", 0.1), d=t(3.74, "triangle", 0.1), h=est(0.1, "level with the panel", 0.1)),
    look=dict(type="led", style="triangle", light="#ffa032"),
    profile=dict(kind="xy", xy=[[-1.6, 1.87], [1.6, 1.87], [0.2, -1.87], [-0.2, -1.87]], h=0.1, c="drw", src="M7", tol=0.1),
    material="clear plastic",
    colour="#e89a3c lit",
    finish="flush window",
    light=dict(colour="#ffa032", where="arrow"),
    refs=[("M7", "outline"), ("DDT_KEY", "lit, close up"), ("FLAT", "lit")],
    build=["Flush triangle."],
    detail=["Dark orange when off."],
)

# ==== 8. SOCKETS ==========================================================================================================
P.part(
    "power_switch",
    "Power switch, rocker in its frame",
    "switch",
    dict(
        w=re(23.0, "frame", 0.1),
        d=re(15.97, "frame", 0.1),
        hgt=re(15.97, "frame", 0.1),
        protrude=est(2.5, "rocker seen in the picture; hidden in the plan", 1.5),
    ),
    look=dict(type="switch", style="rocker"),
    dims=dict(key_w=re(15.03, "rocker", 0.1), key_h=re(11.01, "rocker", 0.1), frame_inner_w=re(17.0, "inner edge", 0.15)),
    material="plastic",
    colour="#121314",
    finish="satin black",
    motion=dict(kind="rock", axis="x", travel_mm=est(3, "usual rocker", 1.5)),
    refs=[("M13", "frame and rocker"), ("REAR", "frame and rocker"), ("SV_REAR", "real")],
    build=["Shared rocker switch."],
)
P.part(
    "dc_inlet",
    "DC inlet 5 V",
    "socket",
    dict(
        w=photo(11.8, "REAR", "square black body", 0.4),
        hgt=photo(13.2, "REAR", "square black body", 0.4),
        recess=est(9, "usual depth of a DC barrel jack", 2),
    ),
    look=dict(type="socket", style="dc_barrel"),
    dims=dict(hole_dia=re(6.29, "round hole", 0.1), pin_dia=re(2.0, "pin", 0.3)),
    material="black plastic, metal pin",
    colour="#121314",
    finish="satin black",
    standard="dc-barrel-jack",
    refs=[("M13", "hole and pin"), ("REAR", "square body"), ("SV_REAR", "real")],
    build=["Shared DC barrel jack in a square body."],
)
P.part(
    "cable_clip",
    "Cable clip of the power lead",
    "other",
    dict(w=re(17.6, "x 507.7 to 525.3", 0.4), hgt=re(8.29, "strap", 0.1), d=est(6, "loop for a cable of 4 to 5 mm", 2)),
    look=dict(type="bracket"),
    dims=dict(loop_w=re(9.2, "loop part", 0.1), screw_dia=photo(6.0, "REAR", "screw head", 0.4)),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, 0], [0, 1.2]], w=12.0, d=8.29, r=4.1, at=[2.8, 0, 0]),
            dict(box=[9.2, 8.29, 5.5], r=0.8, at=[-4.2, 0, 0], round=0.5),
            dict(cyl=[6.0, 1.0], at=[4.4, 0, 1.2], colour="#0c0d0d"),
        ],
        base="rear panel",
        c="est",
        src="REAR",
        tol=2,
    ),
    material="black plastic",
    colour="#0f1011",
    finish="satin black",
    refs=[("M13", "strap and loop"), ("REAR", "strap with its screw"), ("SV_REAR", "real")],
    build=["Strap with a loop, one screw."],
    unknown=["height of the loop"],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=re(14.24, "frame", 0.1), hgt=re(12.79, "frame", 0.1), recess=est(0.5, "level with the panel", 0.5)),
    look=dict(type="socket", style="usb_b"),
    dims=dict(inner_w=re(12.71, "inside of the frame", 0.1), inner_h=re(11.26, "inside of the frame", 0.1)),
    material="steel frame, orange tongue",
    colour="#a8a8a8, tongue #d8430f",
    finish="plated",
    standard="usb-b-receptacle",
    refs=[("M13", "frame"), ("REAR", "orange tongue"), ("SV_REAR", "real")],
    build=["Shared USB-B socket, orange tongue."],
)
P.part(
    "combo",
    "Combo socket XLR / 6.35 mm",
    "socket",
    dict(dia=re(24.0, "rim", 0.1), protrude=t(1.9, "rim behind the case edge, x 452.1 to 463 in plan", 0.15)),
    look=dict(type="socket", style="combo"),
    dims=dict(ring_dia=re(19.62, "inner ring", 0.1), core_dia=re(15.62, "core", 0.1), jack_dia=re(6.35, "jack hole", 0.1)),
    material="black plastic",
    colour="#141516",
    finish="satin black",
    standard="combo-xlr-jack",
    refs=[("M13", "circles"), ("REAR", "face"), ("SV_REAR", "real")],
    build=["Shared combo socket."],
)
P.part(
    "jack_635",
    "6.35 mm socket (MIC 2)",
    "socket",
    dict(dia=re(11.11, "thread of the bush", 0.1), protrude=t(1.75, "x 421.6 to 432.0 in plan", 0.15)),
    look=dict(type="socket", style="jack_6_35"),
    dims=dict(
        nut_w=photo(13.0, "REAR", "bright hexagon nut", 0.6),
        bush_dia=re(10.11, "bush", 0.1),
        ring_dia=re(9.0, "inner ring", 0.1),
        hole_dia=re(6.5, "hole", 0.1),
    ),
    material="nickel nut, black bush",
    colour="#c9c9c4 nut, #101112 bush",
    finish="bright nut",
    standard="jack-6.35-panel",
    refs=[("M13", "circles"), ("REAR", "bright nut"), ("SV_REAR", "real")],
    build=["Hexagon nut, black bush, dark hole."],
)
P.part(
    "rca",
    "RCA socket",
    "socket",
    dict(dia=re(8.09, "metal barrel", 0.1), protrude=t(2.5, "barrel behind the case edge", 0.15)),
    look=dict(type="socket", style="rca_red"),
    dims=dict(
        base_dia=re(14.99, "black base", 0.15),
        collar_dia=re(11.0, "collar", 0.1),
        insert_dia=re(8.09, "barrel", 0.1),
        pin_hole_dia=re(4.36, "pin hole", 0.1),
        base_protrude=t(1.5, "base behind the case edge", 0.15),
        pitch=re(13.95, "L above R", 0.05),
    ),
    material="nickel barrel, plastic insert, black base",
    colour="red R, white L",
    finish="nickel",
    standard="rca-panel-jack",
    refs=[("M13", "circles"), ("M7", "how far it stands out"), ("REAR", "red and white inserts"), ("SV_REAR", "real")],
    build=["Shared RCA jack with a white or red insert on a round black base."],
)
P.part(
    "mini_switch",
    "Small slide switch (PHONO/LINE, STEREO/MONO)",
    "switch",
    dict(
        w=photo(6.6, "REAR", "opening", 0.3),
        d=photo(5.3, "REAR", "opening", 0.3),
        hgt=photo(5.3, "REAR", "opening", 0.3),
        protrude=t(2.4, "slider behind the case edge", 0.15),
    ),
    look=dict(type="switch", style="slide"),
    dims=dict(slider_w=t(2.5, "slider", 0.1), slider_h=re(3.1, "slider", 0.1), slot_w=re(4.6, "slider and its way", 0.1)),
    material="plastic",
    colour="#0d0e0f",
    finish="satin black",
    motion=dict(kind="slide", axis="x", travel_mm=re(2.1, "slot less slider", 0.3)),
    refs=[("M13", "slider"), ("M7", "how far it stands out"), ("REAR", "opening")],
    build=["Opening with a ribbed slider."],
    detail=["Three fine ribs on the slider."],
)
P.part(
    "gnd_post",
    "Ground screw",
    "terminal",
    dict(dia=t(7.0, "knurled head, x 343.4 to 350.4", 0.15), protrude=t(10.33, "round knurled head behind the case edge", 0.15)),
    look=dict(type="terminal", style="ground"),
    dims=dict(
        slot_w=photo(1.0, "REAR", "slot", 0.3),
        flange_dia=t(7.99, "washer", 0.1),
        flange_t=t(0.9, "washer", 0.1),
        head_from=t(1.2, "the head starts here", 0.1),
    ),
    profile=dict(
        kind="revolve",
        rz=[[4.0, 0], [4.0, 0.9], [3.2, 0.9], [3.2, 1.2], [3.5, 1.2], [3.5, 9.6], [3.2, 9.9], [1.6, 10.33], [0, 10.33]],
        base="rear panel",
        c="drw",
        src="M7",
        tol=0.15,
    ),
    material="steel, nickel plated",
    colour="#c9cacb",
    finish="bright nickel, one slot",
    standard="ground-screw",
    refs=[("REAR", "round head with one slot"), ("SV_REAR", "real"), ("M7", "how far it stands out")],
    build=["Knurled round head on a flat washer, one slot across its end."],
    detail=["Fine knurling along the head."],
)
P.part(
    "xlr_out",
    "XLR output socket",
    "socket",
    dict(dia=re(24.0, "rim", 0.1), protrude=est(0.8, "rim level with the panel but for its edge", 0.6)),
    look=dict(type="socket", style="xlr_male"),
    dims=dict(
        ring_dia=re(21.4, "ring", 0.1),
        inner_dia=re(16.95, "opening", 0.1),
        pins=re(3, "pins", 0),
        pin_pitch=photo(6.8, "REAR", "upper pins", 0.3),
    ),
    material="black plastic, bright pins",
    colour="#161718",
    finish="satin black",
    standard="xlr-male-panel",
    refs=[("M13", "circles"), ("REAR", "pins"), ("SV_REAR", "real")],
    build=["Shared XLR male socket."],
)
P.part(
    "kensington",
    "Security slot",
    "socket",
    dict(w=photo(4.4, "REAR", "slot", 0.3), hgt=photo(8.4, "REAR", "slot", 0.3), recess=est(4, "usual depth of the slot", 1.5)),
    look=dict(type="socket", style="kensington"),
    dims=dict(inner_w=re(3.6, "slot", 0.15), inner_h=re(6.59, "slot", 0.2)),
    material="opening",
    colour="#050505",
    finish="dark",
    standard="kensington-slot",
    refs=[("M13", "slot with round corners"), ("REAR", "slot")],
    build=["Slot with round corners."],
)
P.part(
    "jack_phones",
    "6.35 mm headphone socket (front)",
    "socket",
    dict(dia=fr(11.11, "thread of the bush", 0.1), protrude=t(7.54, "bush in front of the case edge", 0.2)),
    look=dict(type="socket", style="jack_6_35 metal"),
    dims=dict(
        washer_dia=fr(18.0, "washer", 0.1),
        washer_t=t(0.4, "y 359.78 to 360.18", 0.1),
        nut_w_flats=fr(13.6, "hexagon nut", 0.1),
        nut_w_corners=fr(15.74, "hexagon nut", 0.1),
        nut_t=t(2.0, "y 360.18 to 362.18", 0.1),
        bush_len=t(5.14, "y 362.18 to 367.32", 0.1),
        hole_dia=fr(6.5, "hole", 0.1),
        ring_dia=fr(9.0, "inner ring", 0.1),
    ),
    material="nickel nut, washer and bush",
    colour="#c3c5c6, hole black",
    finish="bright nickel",
    standard="jack-6.35-panel",
    refs=[("M12", "circles and hexagon"), ("M7", "how far it stands out"), ("HERO", "bright nut"), ("SV_FRONT", "real")],
    build=["Washer, hexagon nut and threaded bush."],
    detail=["The bush stands 7.5 mm in front of the wall."],
)
P.part(
    "jack_35",
    "3.5 mm headphone socket (front)",
    "socket",
    dict(dia=fr(7.3, "ring", 0.1), protrude=est(0.6, "ring level with the front panel sheet; nothing shows in the plan", 0.3)),
    look=dict(type="socket", style="jack_3_5"),
    dims=dict(bush_dia=fr(5.5, "bush", 0.1), hole_dia=fr(3.6, "hole", 0.1)),
    material="black plastic",
    colour="#101112",
    finish="satin black",
    standard="jack-3.5-panel",
    refs=[("M12", "circles"), ("HERO", "black hole beside the jack")],
    build=["Black ring, dark hole."],
)
P.part(
    "knob_contour",
    "X FADER CONTOUR knob (front)",
    "knob",
    dict(
        dia=fr(13.6, "foot", 0.1),
        h=t(6.6, "y 359.78 to 366.38: what stands in front of the wall", 0.15),
        top_dia=fr(8.14, "flat part of the cap", 0.2),
    ),
    dims=dict(
        recess_dia=fr(17.1, "round hollow in the wall", 0.1),
        body_dia=fr(11.0, "fluted body", 0.2),
        flutes=fr(11, "one every 30 degrees", 0),
        flute_pitch_deg=fr(30, "front view", 0.5),
        pointer_w=est(1.0, "as on the other knobs", 0.2),
    ),
    look=dict(type="knob", style="knob_pointer fluted", cap_color="#17191a", body_color="#17191a", ribs=12),
    profile=dict(
        kind="revolve",
        rz=[[5.13, 0], [5.07, 4.8], [4.61, 5.8], [3.82, 6.23], [0, 6.6]],
        base="front wall; the knob goes on in the hollow behind it",
        c="drw",
        src="M7",
        tol=0.15,
    ),
    material="plastic",
    colour="#17191a",
    finish="satin black, white bar",
    motion=dict(kind="rotate", axis="y", range_deg=fr(300, "dots round it in the picture", 10)),
    refs=[
        ("M12", "circles and flutes"),
        ("M7", "side outline in front of the case edge"),
        ("HERO", "at an angle"),
        ("USED_TOP", "stands out in front of the unit"),
    ],
    build=["The shape of the black knob; only its outer 6.6 mm stand in front of the wall."],
    detail=["Stands in a round hollow 17.1 mm wide; its foot, 13.6 mm wide, lies in the hollow."],
    unknown=["depth of the hollow"],
)

# ==== 9. PLACES ===========================================================================================================
P.place("case", "body", W / 2, D / 2, 0, note="its outline counts from the desk")
P.place("top_panel", "top_panel", W / 2, drw(179.9, "M7", "middle of the panel", 0.3), H - 1.2, parent="body")
P.place("front_panel", "front_panel", W / 2, D, fr(28.99, "middle"), face="front", parent="body")
P.place("rear_panel", "rear_panel", W / 2, 0, re(24.05, "middle"), face="rear", parent="body")
for s, dx in (("left", 0.0), ("right", 423.1)):
    P.place("fx_panel", f"fx_panel_{s}", t(120.45 + dx, "middle"), t(46.75, "middle"), H, parent="top_panel")
P.place("xfader_panel", "xfader_panel", t(332.0, "middle"), t(342.35, "middle"), H - 0.27, parent="top_panel")
FY = est(
    318,
    "the real front photo shows no pedestal under the wall, so its front face lies behind y 338; how far behind is not known",
    15,
)
for i, (x, z) in enumerate(((75.99, 2.15), (331.99, 2.64), (587.98, 2.15))):
    P.place("foot_front", f"foot_front_{i + 1}", fr(x, "front view"), FY, fr(z, "front view"), parent="body")
    P.place(
        "foot_pad",
        f"foot_pad_{i + 1}",
        fr(x, "front view"),
        FY,
        fr(0.0 if i != 1 else 0.45, "front view"),
        parent=f"foot_front_{i + 1}",
    )
for s, x in (("left", 89.0), ("right", 575.0)):
    P.place(
        "foot_rear",
        f"foot_rear_{s}",
        re(x, "rear view"),
        est(18, "near the rear edge: its underside is seen from behind", 10),
        0,
        parent="body",
    )
SCREWS = [
    (12.12, 9.87),
    (77.57, 9.87),
    (163.55, 9.85),
    (278.51, 9.85),
    (85.07, 106.81),
    (164.03, 106.8),
    (12.08, 122.79),
    (45.58, 146.28),
    (203.53, 146.27),
    (45.57, 225.23),
    (203.52, 225.21),
    (85.05, 264.71),
    (164.02, 264.74),
    (120.58, 288.2),
    (52.1, 321.38),
    (189.03, 321.37),
    (120.57, 352.43),
    (273.81, 92.78),
    (281.0, 179.74),
    (281.0, 281.2),
    (272.5, 342.14),
    (288.49, 342.14),
    (651.82, 9.88),
    (586.38, 9.87),
    (500.42, 9.84),
    (385.46, 9.85),
    (578.89, 106.79),
    (499.94, 106.78),
    (651.85, 122.83),
    (618.37, 146.26),
    (460.43, 146.25),
    (618.4, 225.2),
    (460.43, 225.22),
    (578.89, 264.69),
    (499.93, 264.7),
    (543.41, 288.17),
    (611.88, 321.35),
    (474.93, 321.34),
    (543.37, 352.38),
    (390.16, 92.8),
    (382.96, 179.73),
    (382.94, 281.18),
    (391.45, 342.19),
    (375.47, 342.14),
    (331.98, 229.72),
]
for i, (x, y) in enumerate(SCREWS):
    P.place(
        "screw",
        f"screw_{i + 1}",
        photo(x, "FLAT", "head on the straight picture", 0.25),
        photo(y, "FLAT", "head on the straight picture", 0.3),
        H + 0.01,
        parent="xfader_panel" if abs(x - 332) < 50 and y > 330 else "top_panel",
        face="top",
    )

A0 = "top panel "
LEFT = dict(mx=0.0, bx=0.0, kx=0.0, px=0.0)
mir = lambda x: round(664.0 - x, 2)


def at(x, y, tol=0.3):
    return (t(x, "middle", tol), t(y, "middle", tol))


PCOL = dict(
    l=("#79ff4a", "#b14dff", "#2fd6ff", "#3f7bff", "#a04dff", "#ff4fa5", "#8aff3a", "#2fd6ff"),
    r=("#2fd6ff", "#79ff4a", "#ff4fa5", "#c04dff", "#3f7bff", "#2fd6ff", "#c04dff", "#79ff4a"),
)


def keyplace(part, id, x, y, sec, name, **kw):
    P.put(part, id, at(x, y), sec, name, **kw)


for s, n, m, fx in (("deck_left", 1, 3, "FX 1"), ("deck_right", 2, 4, "FX 2")):
    L = s == "deck_left"
    X = (lambda x: x) if L else mir
    dx = 0.0 if L else 423.1
    pr = 0.0 if L else 614.0
    q = lambda k: dict(manual_ref=f"top {k}")
    K = lambda *a, **k: keyplace(*a, **k)
    mic = "MIC 1" if L else "MIC 2"
    P.put(
        "knob_level",
        f"{s}.mic_level",
        at(X(24.0), 23.79),
        s,
        f"{mic} level",
        label="LEVEL",
        group_label=mic,
        scale=dict(dots=11, r_mm=8.35),
        **q(17),
    )
    if L:
        P.put(
            "knob",
            f"{s}.mic_hi",
            at(24.0, 50.74),
            s,
            "Mic 1 high",
            label="HI",
            group_label=mic,
            scale=dict(dots=11, r_mm=8.35, centre_mark=True),
            **q(18),
        )
        P.put(
            "knob",
            f"{s}.mic_low",
            at(24.0, 77.75),
            s,
            "Mic 1 low",
            label="LOW",
            group_label=mic,
            scale=dict(dots=11, r_mm=8.35, centre_mark=True),
            **q(18),
        )
    else:
        P.put(
            "knob",
            f"{s}.mic_tone",
            at(640.0, 50.74),
            s,
            "Mic 2 tone",
            label="TONE",
            group_label=mic,
            scale=dict(dots=11, r_mm=8.35, centre_mark=True),
            manual_ref="top 18 (right side)",
        )
        P.put(
            "knob",
            f"{s}.mic_echo",
            at(640.0, 77.75),
            s,
            "Echo amount, both mics",
            label="ECHO",
            sublabel="(MIC 1 & 2)",
            scale=dict(dots=11, r_mm=8.35, centre_mark=True),
            manual_ref="top 18 (right side)",
        )
    K("key_round_s", f"{s}.mic_on", X(11.71), 39.78, s, f"{mic} on / off", label=mic, sublabel="ON/OFF", light=RED, **q(16))
    K(
        "key_round_s",
        f"{s}.talk_over" if L else f"{s}.echo_on",
        X(11.71),
        66.76,
        s,
        "Talk over, both mics" if L else "Echo on, both mics",
        label="TALK OVER" if L else "ECHO",
        sublabel="MIC 1&2",
        light=RED,
        **q(19),
    )
    P.put(
        "encoder",
        f"{s}.key_dial",
        at(X(15.96), 107.49),
        s,
        "Key select, press to reset",
        label="SELECT/RESET",
        group_label="KEY",
        **q(34),
    )
    K(
        "key_round_s",
        f"{s}.key_lock",
        X(32.02),
        107.47,
        s,
        "Key lock",
        cap_icon="note",
        label="LOCK",
        sublabel="SYNC",
        group_label="KEY",
        light=RED,
        **q(33),
    )
    K(
        "key_round_l",
        f"{s}.censor",
        X(53.40),
        108.33,
        s,
        "Censor, reverse with shift",
        label="CENSOR",
        sublabel="REVERSE",
        light=RED,
        **q(45),
    )
    for i, x in enumerate((51.99, 83.73, 115.57)):
        P.put(
            "knob",
            f"{s}.fx{i + 1}",
            at(x + dx, 40.27),
            s,
            f"{fx} effect {i + 1} amount",
            sublabel=str(i + 1),
            group_label=fx,
            scale=dict(dots=11, r_mm=8.45),
            **q(56),
        )
        K(
            "key_wide",
            f"{s}.fx{i + 1}_on",
            (52.02, 83.72, 115.46)[i] + dx,
            61.26,
            s,
            f"{fx} effect {i + 1} on",
            cap_text="ON",
            sublabel="FX SELECT",
            group_label=fx,
            light=BLUE,
            **q(55),
        )
    P.put("encoder", f"{s}.beats", at(147.25 + dx, 40.31), s, f"{fx} beats", label="BEATS", group_label=fx, **q(57))
    K(
        "key_round_l",
        f"{s}.fx_tap",
        147.20 + dx,
        61.26,
        s,
        f"{fx} tap",
        cap_text="TAP",
        sublabel="FX MODE",
        group_label=fx,
        light=BLUE,
        **q(58),
    )
    for i, (x, y) in enumerate(((172.58, 41.24), (191.57, 41.24), (172.58, 60.26), (191.57, 60.26))):
        K(
            "key_assign",
            f"{s}.fx_assign_{i + 1}",
            x + dx,
            y,
            s,
            f"{fx} to channel {i + 1}",
            cap_text=str(i + 1),
            group_label="ASSIGN",
            light=BLUE,
            **q(11),
        )
    P.put("needle_strip", f"{s}.needle", at(120.46 + dx, 84.86), s, "Needle drop", label="NEEDLE DROP", **q(54))
    P.put(
        "knob",
        f"{s}.stop_time",
        at(X(190.42), 106.34),
        s,
        "Stop time",
        label="STOP TIME",
        scale=dict(dots=11, r_mm=9.35),
        **q(29),
    )
    for i, y, c, u in (
        ("back", 40.18, "BACK", "FWD"),
        ("l_prep", 86.06, "L.PREP", "OPEN PREP"),
        ("files", 105.01, "FILES", "HISTORY"),
        ("panel", 124.03, "PANEL", "VIEW"),
    ):
        K(
            "key_wide",
            f"{s}.{i}",
            X(225.75),
            y,
            s,
            dict(back="Back, forward with shift", l_prep="Load prepare", files="Files", panel="Panel")[i],
            cap_text=c,
            sublabel=u,
            light=WHITE_L,
            **q(dict(back=50, l_prep=51, files=52, panel=53)[i]),
        )
    P.place("select_ring", f"{s}.select_ring", t(X(225.68), "middle"), t(61.18, "middle"), H, parent="top_panel")
    P.put("encoder_select", f"{s}.select", at(X(225.68), 61.18), s, "Browse, press to load", label="SELECT/LOAD", **q(48))
    K("key_round_s", f"{s}.sort", X(225.72), 142.02, s, "Sort", cap_icon="arrow_down", label="SORT", light=RED, **q(49))
    P.place("key_well_deck", f"{s}.deck_well", t(X(225.72), "middle"), t(176.99, "middle"), H, parent="top_panel")
    K("key_deck", f"{s}.deck_{n}", X(225.71), 167.0, s, f"Deck {n}", cap_text=str(n), group_label="DECK", light=BLUE, **q(23))
    K("key_deck", f"{s}.deck_{m}", X(225.70), 186.98, s, f"Deck {m}", cap_text=str(m), group_label="DECK", light=AMBER, **q(23))
    K("key_round_l", f"{s}.vinyl", X(225.73), 216.95, s, "Vinyl mode", cap_text="VINYL", light=RED, **q(30))
    K("key_round_l", f"{s}.slip", X(225.73), 236.95, s, "Slip", cap_text="SLIP", light=RED, **q(44))
    bx = 0.0 if L else 228.58
    K(
        "key_round_s",
        f"{s}.grid_adjust",
        209.69 + bx,
        261.37,
        s,
        "Beat grid adjust",
        label="ADJUST",
        sublabel="SET",
        group_label="BEAT GRID",
        light=RED,
        **q(46),
    )
    K(
        "key_round_s",
        f"{s}.grid_slide",
        225.72 + bx,
        261.37,
        s,
        "Beat grid slide",
        label="SLIDE",
        sublabel="CLR",
        group_label="BEAT GRID",
        light=RED,
        **q(47),
    )
    K("key_sync", f"{s}.sync", 217.72 + bx, 278.83, s, "Sync", cap_text="SYNC", sublabel="OFF", light=LOOP, **q(25))
    K("key_transport", f"{s}.cue", 217.71 + bx, 306.0, s, "Cue", cap_text="CUE", light=WHITE_L, **q(26))
    K(
        "key_transport",
        f"{s}.play",
        217.71 + bx,
        337.0,
        s,
        "Play / pause",
        cap_icon="play_pause",
        sublabel="STUTTER",
        light=GREEN,
        **q(27),
    )
    jx = float(JX) if L else mir(124.45)
    P.place("jog_ring", f"{s}.jog_ring", t(jx, "middle"), JY, H, parent="top_panel")
    P.put("jog_rim", f"{s}.jog", at(jx, 185.89), s, "Jog wheel", **q(28))
    P.place(
        "jog_plate", f"{s}.jog_plate", t(jx, "middle"), JY, fr(58.87, "its top is level with the rim at 59.42"), parent=f"{s}.jog"
    )
    tx = X(24.0)
    P.place("tempo_slot", f"{s}.tempo_slot", t(tx, "middle"), t(182.9, "middle"), H - 2.0, parent="top_panel")
    P.put(
        "tempo_cap",
        f"{s}.tempo",
        at(tx, 182.89),
        s,
        "Tempo slider",
        label=None,
        slot=dict(x=f2(tx), y0=127.8, y1=238.0, w=3.2),
        scale=dict(x0=f2(tx - 10.6), x1=f2(tx + 10.5), y0=132.92, y1=232.86, ticks=41, major_every=5),
        **q(31),
    )
    P.put("tempo_led", f"{s}.tempo_centre", at(X(36.5), 182.89), s, "Tempo at zero", **q(31))
    P.put("takeover_led", f"{s}.takeover_minus", at(X(36.5), 129.8), s, "Takeover light, minus side", **q(31))
    P.put("takeover_led", f"{s}.takeover_plus", at(X(36.5), 235.97), s, "Takeover light, plus side", rot=180, **q(31))
    P.place("key_well_bend", f"{s}.bend_well", t(25.0 + pr, "middle"), t(258.34, "middle"), H, parent="top_panel")
    K(
        "key_round_s",
        f"{s}.bend_minus",
        17.01 + pr,
        258.34,
        s,
        "Pitch bend minus",
        cap_text="-",
        sublabel="RANGE",
        group_label="PITCH BEND",
        light=RED,
        **q(32),
    )
    K(
        "key_round_s",
        f"{s}.bend_plus",
        33.0 + pr,
        258.34,
        s,
        "Pitch bend plus",
        cap_text="+",
        sublabel="RANGE",
        group_label="PITCH BEND",
        light=RED,
        **q(32),
    )
    K("key_shift", f"{s}.shift", 25.0 + pr, 278.83, s, "Shift", cap_text="SHIFT", light=WHITE_L, **q(24))
    K(
        "key_autoloop",
        f"{s}.auto_loop",
        25.0 + pr,
        302.33,
        s,
        "Auto loop",
        cap_text="AUTO LOOP",
        sublabel="RELOOP",
        group_label="LOOP",
        light=LOOP,
        **q(40),
    )
    lx = 0.0 if L else 614.1
    K(
        "key_assign",
        f"{s}.loop_half",
        15.51 + lx,
        323.0,
        s,
        "Loop half, loop in with shift",
        cap_text="x1/2",
        sublabel="IN",
        group_label="LOOP",
        light=LOOP,
        **q(41),
    )
    K(
        "key_assign",
        f"{s}.loop_double",
        34.53 + lx,
        323.0,
        s,
        "Loop double, loop out with shift",
        cap_text="x2",
        sublabel="OUT",
        group_label="LOOP",
        light=LOOP,
        **q(42),
    )
    K(
        "key_assign",
        f"{s}.param_left",
        15.51 + lx,
        343.68,
        s,
        "Parameter left",
        cap_icon="arrow_left",
        label="PARAM 1",
        sublabel="2",
        light=RED,
        **q(43),
    )
    K(
        "key_assign",
        f"{s}.param_right",
        34.53 + lx,
        343.68,
        s,
        "Parameter right",
        cap_icon="arrow_right",
        label="PARAM 1",
        sublabel="2",
        light=RED,
        **q(43),
    )
    PX = (73.99, 104.96, 135.95, 166.93)
    for x, i, c, u, col, k in zip(
        PX,
        ("cue", "roll", "slicer", "sampler"),
        ("CUE", "ROLL", "SLICER", "SAMPLER"),
        ("CUE LOOP", "SAVED LOOP", "SLICER LOOP", "VELOCITY SAMP."),
        ("#2283ff", "#35c3f2", RED, "#8d5bff"),
        (36, 37, 38, 39),
    ):
        K("key_mode", f"{s}.mode_{i}", x + dx, 278.83, s, f"{c.title()} mode", cap_text=c, label=u, light=col, **q(k))
    for i in range(8):
        K(
            "pad",
            f"{s}.pad{i + 1}",
            PX[i % 4] + dx,
            (306.02, 337.0)[i // 4],
            s,
            f"Pad {i + 1}",
            light=PCOL["l" if L else "r"][i],
            photo_color=PCOL["l" if L else "r"][i],
            **q(35),
        )
# mixer
CX = {3: 261.89, 1: 298.44, 2: 365.56, 4: 402.11}
MXM = {3: 246.90, 1: 283.31, 2: 380.69, 4: 417.10}
CC = ["#ff2a30", "#ffc21f", "#ffc21f", "#ffc21f", "#ffc21f", "#46d92a", "#46d92a", "#46d92a", "#46d92a", "#46d92a"]
for c, x in CX.items():
    q = lambda k: dict(manual_ref=f"top {k}")
    P.put(
        "switch",
        f"mixer.input_{c}",
        at(x, 40.31),
        "mixer",
        f"Input switch, channel {c}",
        label="LINE/PHONO USB" if c in (3, 4) else "LINE USB",
        cap_at=[f2(x + 2.0), 40.31],
        **q(1),
    )
    P.put(
        "knob_level",
        f"mixer.level_{c}",
        at(x, 65.37),
        "mixer",
        f"Level, channel {c}",
        label="LEVEL",
        scale=dict(dots=11, r_mm=8.45),
        **q(3),
    )
    for i, y, w in (("hi", 98.38, "HI"), ("mid", 131.29, "MID"), ("low", 164.30, "LOW")):
        P.put(
            "knob",
            f"mixer.{i}_{c}",
            at(x, y),
            "mixer",
            f"{w}, channel {c}",
            label=w,
            scale=dict(dots=11, r_mm=8.35, centre_mark=True),
            **q(5),
        )
    P.put(
        "knob_filter",
        f"mixer.filter_{c}",
        at(x, 197.28),
        "mixer",
        f"Filter, channel {c}",
        label="FILTER",
        sublabel="LPF HPF",
        **q(6),
    )
    P.put(
        "key_wide",
        f"mixer.cue_{c}",
        at(x, 216.97),
        "mixer",
        f"Headphones cue, channel {c}",
        cap_text="CUE",
        light=BLUE if c in (1, 2) else RED,
        **q(7),
    )
    P.put(
        "switch",
        f"mixer.assign_{c}",
        at(x, 236.36),
        "mixer",
        f"Crossfader assign, channel {c}",
        label="A THRU B",
        cap_at=[f2(x - 2.0), 236.36],
        **q(9),
    )
    P.place("channel_slot", f"mixer.slot_{c}", t(x, "middle"), t(281.3, "middle"), H - 2.0, parent="top_panel")
    P.put(
        "fader_cap",
        f"mixer.fader_{c}",
        at(x, 281.31),
        "mixer",
        f"Channel fader {c}",
        label=str(c),
        sublabel="FADER START",
        slot=dict(x=f2(x), y0=254.8, y1=307.8, w=4.8),
        scale=dict(x0=f2(x - 13.05), x1=f2(x + 13.05), y0=258.82, y1=303.79, ticks=11, major_every=10),
        **q(8),
    )
    P.put(
        "meter_ch",
        f"mixer.meter_{c}",
        at(MXM[c], 95.72),
        "mixer",
        f"Level meter, channel {c}",
        leds=dict(count=10, y0=63.41, pitch=7.195, w=2.0, d=5.0, shape="rect", colors=CC, columns=[MXM[c]]),
        **q(4),
    )
for i, x in ((1, 261.89), (2, 402.11)):
    P.place("usb_frame", f"mixer.usb_frame_{i}", t(x, "middle"), t(19.99, "middle"), H, parent="top_panel")
    P.put(
        "key_usb",
        f"mixer.usb_{i}",
        at(x, 19.99),
        "mixer",
        "USB port selector, " + ("left" if i == 1 else "right"),
        h_seat=0,
        **q(2),
    )
    for j, d, col in ((1, -10.0, "#08c8ff"), (2, 10.0, "#ff7a1a")):
        P.put(
            "usb_led",
            f"mixer.usb_{i}_led{j}",
            at(x + d, 19.99),
            "mixer",
            f"USB {j} light, " + ("left" if i == 1 else "right"),
            label=f"USB{j}",
            light=col,
            **q(2),
        )
for i, y, w, g, r_, k in (
    ("master", 40.05, "LEVEL", "MASTER", dict(zero_mark_deg=30), 14),
    ("booth", 131.32, "LEVEL", "BOOTH", dict(zero_mark_deg=30), 15),
    ("phones_mix", 164.30, "MIX", "PHONES", {}, 21),
    ("phones_level", 197.16, "LEVEL", "PHONES", {}, 20),
    ("sampler", 245.18, "LEVEL", "SAMPLER", {}, 12),
):
    P.put(
        "knob",
        f"mixer.{i}",
        at(331.88, y),
        "mixer",
        dict(
            master="Master level",
            booth="Booth level",
            phones_mix="Headphones mix, cue to master",
            phones_level="Headphones level",
            sampler="Sampler level",
        )[i],
        label=w,
        group_label=g,
        scale=dict(dots=11, r_mm=8.35),
        **q(k),
    )
for i, x in (("l", 325.27), ("r", 338.46)):
    P.put(
        "meter_master",
        f"mixer.meter_master_{i}",
        at(x, 84.84),
        "mixer",
        f"Master level, {i.upper()}",
        label=i.upper(),
        leds=dict(
            count=7,
            y0=63.42,
            pitch=7.195,
            w=2.0,
            d=5.0,
            shape="rect",
            colors=["#ff2a30", "#ffc21f", "#ffc21f"] + ["#46d92a"] * 4,
            columns=[x],
        ),
        **q(13),
    )
P.put("key_wide", "mixer.split", at(331.82, 216.97), "mixer", "Split cue", cap_text="SPLIT", light=WHITE_L, **q(22))
P.put(
    "fader_cap",
    "mixer.crossfader",
    at(331.9, 342.2),
    "mixer",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=342.3, x0=305.4, x1=358.6, w=3.0),
    scale=dict(x0=309.66, x1=353.86, y0=331.16, y1=353.43, ticks=3, major_every=1),
    **q(10),
)
# rear: x as on the top, z above the desk
r = lambda n: dict(face="rear", manual_ref=f"rear {n}")
rz = lambda x, z, tol=0.15: (re(x, "rear view", tol), re(z, "rear view", tol))
P.put("power_switch", "rear.power", rz(551.01, 18.56), "rear", "Power", label="POWER", **r(2))
P.put("dc_inlet", "rear.dc_in", rz(528.0, 18.52), "rear", "Power adapter", label="5V DC 4A", **r(1))
P.place("cable_clip", "rear.cable_clip", re(516.5, "rear view", 0.4), 0, re(36.53, "rear view"), face="rear", parent="rear_panel")
P.put("usb_b", "rear.usb_1", rz(508.01, 17.52), "rear", "USB 1", label="1", group_label="USB", **r(4))
P.put("usb_b", "rear.usb_2", rz(489.01, 17.52), "rear", "USB 2", label="2", group_label="USB", **r(4))
P.put("combo", "rear.mic1", rz(464.0, 26.94), "rear", "Mic 1", label="MIC 1", **r(12))
P.put("jack_635", "rear.mic2", rz(427.01, 18.61), "rear", "Mic 2", label="MIC 2", **r(13))
for c, x in ((4, 370.01), (2, 334.57), (1, 320.58), (3, 300.01)):
    for i, z, st in (("l", 32.54, "rca_white"), ("r", 18.60, "rca_red")):
        P.put(
            "rca",
            f"rear.ch{c}_{i}",
            rz(x, z),
            "rear",
            f"Channel {c} in, {i.upper()}",
            label=i.upper(),
            group_label=f"CH {c}",
            style=st,
            **r(10 if c in (3, 4) else 9),
        )
P.put("mini_switch", "rear.phono_line_4", rz(352.81, 17.07), "rear", "Phono / line, channel 4", label="PHONO LINE", **r(11))
P.put("mini_switch", "rear.phono_line_3", rz(282.84, 17.07), "rear", "Phono / line, channel 3", label="PHONO LINE", **r(11))
P.put(
    "gnd_post",
    "rear.ground",
    (photo(347.0, "REAR", "head", 0.3), photo(38.7, "REAR", "head", 0.3)),
    "rear",
    "Ground screw",
    face="rear",
    manual_ref="rear (not numbered)",
)
for i, x, k, g in (
    ("booth_r", 235.01, 8, "BOOTH OUT"),
    ("booth_l", 207.0, 8, "BOOTH OUT"),
    ("master_r", 174.51, 5, "MASTER OUT"),
    ("master_l", 146.41, 5, "MASTER OUT"),
):
    P.put(
        "xlr_out", f"rear.{i}", rz(x, 24.76), "rear", f"{g.title()}, {i[-1].upper()}", label=i[-1].upper(), group_label=g, **r(k)
    )
for i, z, st in (("l", 32.54, "rca_white"), ("r", 18.60, "rca_red")):
    P.put(
        "rca",
        f"rear.master_rca_{i}",
        rz(124.01, z),
        "rear",
        f"Master out, unbalanced, {i.upper()}",
        label=i.upper(),
        sublabel="UNBALANCED",
        group_label="MASTER OUT",
        style=st,
        **r(6),
    )
P.put("mini_switch", "rear.stereo_mono", rz(106.81, 17.07), "rear", "Stereo / mono", label="STEREO MONO", **r(7))
P.put("kensington", "rear.lock", rz(87.01, 27.3), "rear", "Security slot", **r(14))
for i, (x, z) in enumerate(
    ((648.5, 31.6), (569.2, 21.6), (445.6, 21.6), (358.2, 34.5), (327.5, 25.4), (271.4, 19.4), (98.8, 26.6), (14.9, 31.5))
):
    P.place(
        "screw_wall" if i in (2, 3, 5, 6) else "screw_flat",
        f"rear.screw_{i + 1}",
        photo(x, "REAR", "head", 0.3),
        -0.4,
        photo(z, "REAR", "head", 0.3),
        face="rear",
        parent="rear_panel",
    )
for i, (x, z) in enumerate(
    ((244.9, 34.7), (224.94, 14.8), (216.96, 34.7), (196.9, 14.8), (184.52, 34.7), (164.5, 14.8), (156.44, 34.7), (136.45, 14.8))
):
    P.place(
        "screw_xlr",
        f"rear.xlr_screw_{i + 1}",
        t(x, "behind the rear edge", 0.15),
        -0.4,
        photo(z, "REAR", "head", 0.3),
        face="rear",
        parent="rear_panel",
    )
# front
P.put(
    "jack_phones",
    "front.phones",
    (fr(252.98, "front view"), fr(26.5, "front view")),
    "front",
    "Headphones 6.35 mm",
    face="front",
    label="HEADPHONES",
    manual_ref="front 1",
)
P.put(
    "jack_35",
    "front.phones_mini",
    (fr(273.49, "front view"), fr(26.49, "front view")),
    "front",
    "Headphones 3.5 mm",
    face="front",
    label="HEADPHONES",
    manual_ref="front 1",
)
P.put(
    "knob_contour",
    "front.contour",
    (fr(409.99, "front view"), fr(26.5, "front view")),
    "front",
    "Crossfader contour",
    face="front",
    label="X FADER CONTOUR",
    scale=dict(dots=9, r_mm=9.86),
    manual_ref="front 2",
)
for i, (x, z) in enumerate(
    ((14.5, 30.7), (102.0, 19.2), (186.6, 26.4), (291.9, 26.5), (370.6, 26.5), (475.6, 26.5), (560.7, 19.2), (647.5, 30.7))
):
    P.place(
        "screw_flat",
        f"front.screw_{i + 1}",
        photo(x, "HERO", "head on the wall laid flat; the real unit agrees within 1.7", 0.8),
        D + 0.4,
        photo(z, "HERO", "head on the wall laid flat", 0.8),
        face="front",
        parent="front_panel",
    )
for side, x, src in (("left", 0, "SV_LEFT"), ("right", W, "HERO")):
    for i, y in enumerate((20.2, 112.0, 234.2, 329.7)):
        P.place(
            "screw_flat",
            f"{side}.screw_{i + 1}",
            x,
            photo(y, "SV_LEFT", "left end; the right end shows the same row at an angle", 1.5),
            photo(30.0, "SV_LEFT", "left end", 1.5),
            face=side,
            parent="body",
        )

# ==== 10. PRINTING ========================================================================================================
WH, OR, INK = "#f2f2f2", "#e8a58c", "#1b1d1f"
px = lambda v, how="letters on the straight picture", tol=0.35: photo(v, "FLAT", how, tol)


def W_(text, x0, y0, x1, y1, src="M7", **kw):
    P.text(text, [f2(x0), f2(y0), f2(x1), f2(y1)], src, **{"color": WH, **kw})


def tag(text, box, src="M7", cap=1.85, wid=None, **kw):  # white field with dark letters
    x0, y0, x1, y1 = box
    P.print("printed_box", [f2(v) for v in box], src, color=WH, corner_r=0.6, filled=True)
    if text:
        w = wid or (x1 - x0) - 2.2
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        W_(text, cx - w / 2, cy - cap / 2, cx + w / 2, cy + cap / 2, src, color=INK)


def frame(box, gap, col, src="M7", lw=0.6, r=1.5):  # frame open at the top for its title
    x0, y0, x1, y1 = [v + s * lw / 2 for v, s in zip(box, (1, 1, -1, -1))]
    a, b = gap
    c = r * 0.3
    pts = [
        [a, y0],
        [x0 + r, y0],
        [x0 + c, y0 + c],
        [x0, y0 + r],
        [x0, y1 - r],
        [x0 + c, y1 - c],
        [x0 + r, y1],
        [x1 - r, y1],
        [x1 - c, y1 - c],
        [x1, y1 - r],
        [x1, y0 + r],
        [x1 - c, y0 + c],
        [x1 - r, y0],
        [b, y0],
    ]
    P.print("printed_path", [f2(v) for v in box], src, points=[[f2(p), f2(q)] for p, q in pts], line_mm=lw, color=col)


TRI = lambda x0, x1, y0, col: P.print(
    "printed_icon",
    [f2(x0), f2(y0), f2(x1), f2(y0 + 1.7)],
    "M7",
    icon="arrow_down",
    outline=[[f2(x0), f2(y0)], [f2(x1), f2(y0)], [f2((x0 + x1) / 2), f2(y0 + 1.7)]],
    color=col,
)
for s in ("l", "r"):
    L = s == "l"
    dx = 0.0 if L else 423.1
    # mic column
    for w, a, b in (
        (("MIC 1", (18.3, 9.83, 29.6, 13.33), None) if L else ("MIC 2", None, (633.4, 9.83, 645.9, 13.33))),
        (("LEVEL", (20.01, 33.25, 28.39, 35.26), None) if L else ("LEVEL", None, (636.0, 33.25, 644.9, 35.26))),
        (("-∞", (14.83, 31.64, 19.44, 33.1), None) if L else ("-∞", None, (630.8, 31.64, 635.4, 33.1))),
        (("+20", (28.23, 31.06, 33.43, 33.1), None) if L else ("+20", None, (644.0, 31.06, 649.2, 33.1))),
        (("MIC 1", (9.31, 33.19, 14.55, 34.78), None) if L else ("MIC 2", None, (649.6, 33.19, 655.3, 34.78))),
        (("ON/OFF", (7.7, 44.72, 15.77, 46.3), None) if L else ("ON/OFF", None, (648.0, 44.72, 656.0, 46.3))),
        (("HI", (22.87, 59.61, 25.32, 61.62), None) if L else ("TONE", None, (636.1, 59.61, 643.5, 61.62))),
        (("TALK", (9.2, 57.91, 14.3, 59.5), None) if L else ("ECHO", None, (649.1, 59.75, 655.0, 61.4))),
        (("LOW", (21.02, 86.9, 27.4, 88.95), None) if L else ("ECHO", None, (636.0, 86.8, 643.9, 89.0))),
        ("MIC", (9.78, 72.36, 13.57, 73.94), (650.1, 72.36, 654.0, 73.94)),
        ("1&2", (9.79, 74.68, 13.32, 76.22), (650.1, 74.68, 654.0, 76.22)),
    ):
        W_(w, *(a or b) if L else (b or a), "M7" if L else "FLAT")
    if L:
        W_("OVER", 9.1, 59.98, 14.6, 61.58)
        for y in (58.8, 85.81):
            W_("-15", 15.43, y, 19.57, y + 2.06)
            W_("+15", 28.41, y, 32.94, y + 2.06)
    else:
        W_("(MIC 1 & 2)", 633.6, 89.75, 647.0, 92.0, "FLAT")
    # key
    kx = 0.0 if L else 617.7
    if L:
        W_("KEY", 20.20, 96.21, 26.41, 98.23)
        P.print("printed_line", [9.19, 97.01, 19.20, 97.43], "M7", color=WH)
        P.print("printed_line", [27.20, 97.01, 37.20, 97.43], "M7", color=WH)
        W_("LOCK", 29.1, 99.69, 35.52, 101.28)
        W_("SELECT/RESET", 7.12, 116.27, 24.13, 117.86)
        tag("SYNC", [27.63, 115.48, 36.46, 118.50])
        W_("CENSOR", 46.12, 99.03, 60.73, 101.41)
        tag("REVERSE", [45.23, 115.12, 61.65, 118.73], cap=2.11)
    else:
        W_("KEY", 637.7, 96.21, 643.9, 98.23, "FLAT")
        P.print("printed_line", [626.8, 97.01, 636.8, 97.43], "FLAT", color=WH)
        P.print("printed_line", [644.8, 97.01, 654.8, 97.43], "FLAT", color=WH)
        W_("LOCK", 628.9, 99.69, 635.3, 101.28, "FLAT")
        W_("SELECT/RESET", 639.3, 116.27, 656.2, 117.86, "FLAT")
        tag("SYNC", [627.54, 115.48, 636.37, 118.50], "FLAT")
        W_("CENSOR", 602.9, 99.03, 617.6, 101.41, "FLAT")
        tag("REVERSE", [602.35, 115.12, 618.77, 118.73], "FLAT", cap=2.11)
    # effects
    W_("FX 1" if L else "FX 2", *((115.51, 21.07, 123.7, 24.04) if L else (538.5, 21.07, 547.8, 24.04)), "M7" if L else "FLAT")
    P.print(
        "printed_path",
        [f2(51.56 + dx), 22.29, f2(113.99 + dx), 27.74],
        "M7",
        points=[[f2(x + dx), y] for x, y in ((51.88, 27.74), (51.88, 23.8), (52.2, 22.95), (53.05, 22.61), (113.99, 22.61))],
        line_mm=0.65,
        color=WH,
    )
    P.print(
        "printed_path",
        [f2(125.63 + dx), 22.29, f2(182.73 + dx), 27.74],
        "M7",
        points=[[f2(x + dx), y] for x, y in ((125.63, 22.61), (180.9, 22.61), (182.05, 22.95), (182.4, 23.8), (182.4, 27.74))],
        line_mm=0.65,
        color=WH,
    )
    for i, x in enumerate((51.99, 83.73, 115.57)):
        W_("MIN", x - 9.52 + dx, 48.55, x - 4.61 + dx, 50.31)
        W_("MAX", x + 4.35 + dx, 48.55, x + 10.4 + dx, 50.31)
        W_(str(i + 1), x - (0.6 if i == 0 else 1.0) + dx, 52.6, x + (0.5 if i == 0 else 1.0) + dx, 54.85, "FLAT")
        tag("FX SELECT", [(43.80, 75.51, 107.23)[i] + dx, 68.13, (60.07, 91.78, 123.51)[i] + dx, 71.15])
    tag("FX MODE", [139.09 + dx, 68.13, 155.36 + dx, 71.15])
    W_("BEATS", 141.89 + dx, 50.07, 152.71 + dx, 52.45)
    W_("ASSIGN", 175.96 + dx, 29.97, 188.71 + dx, 32.35)
    frame([162.64 + dx, 30.67, 201.12 + dx, 70.92], (174.1 + dx, 190.8 + dx), WH, lw=0.5)
    for i in range(51):
        P.print(
            "printed_line",
            [f2(48.27 + 2.8872 * i + dx), 81.82, f2(48.66 + 2.8872 * i + dx), 87.76],
            "M7",
            color=WH,
            on=f"{'deck_left' if L else 'deck_right'}.needle",
            level=0.1,
        )
    for a, b in ((45.28, 45.87), (195.42, 196.02)):
        P.print(
            "printed_line",
            [f2(a + dx), 80.49, f2(b + dx), 89.09],
            "M7",
            color=WH,
            on=f"{'deck_left' if L else 'deck_right'}.needle",
            level=0.1,
        )
    nx = 0.0 if L else 415.1
    W_("NEEDLE DROP", 111.92 + nx, 97.56, 136.54 + nx, 99.89)
    sx = 0.0 if L else 283.16
    W_("MIN", 180.81 + sx, 115.34, 185.73 + sx, 117.1)
    W_("MAX", 195.03 + sx, 115.34, 200.96 + sx, 117.1)
    W_("STOP TIME", 181.04 + sx, 118.42, 199.55 + sx, 120.8)
    # browser column
    cx = 0.0 if L else 212.3
    for w, b in (
        ("FWD", (221.32, 45.06, 230.16, 48.08)),
        ("OPEN PREP", (217.06, 91.31, 234.0, 94.32)),
        ("HISTORY", (218.82, 110.2, 232.24, 113.22)),
        ("VIEW", (221.15, 129.06, 229.98, 132.08)),
    ):
        tag(w, [b[0] + cx, b[1], b[2] + cx, b[3]], cap=1.75)
    for w, x0, x1, y, a in (
        ("BPM", 224.3, 230.91, 49.0, 220.5),
        ("KEY", 224.6, 230.72, 95.1, 220.8),
        ("ARTIST", 222.3, 232.76, 114.0, 218.72),
        ("TITLE", 223.8, 231.78, 132.87, 219.58),
    ):
        W_(w, x0 + cx, y, x1 + cx, y + 2.01, color=OR)
        TRI(a + cx, a + 3.2 + cx, y + 0.15, OR)
    W_("SELECT/LOAD", 215.03 + cx, 72.4, 236.37 + cx, 74.51)
    W_("SORT", 221.63 + cx, 147.2, 229.89 + cx, 149.32, color=OR)
    W_("DECK", 220.49 + cx, 153.06, 231.04 + cx, 155.7)
    # beat grid, sync, cue, play
    gx = 0.0 if L else 228.37
    frame([202.01 + gx, 250.02, 233.40 + gx, 272.94], (207.37 + gx, 228.4 + gx), OR)
    W_("BEAT GRID", 208.8 + gx, 249.35, 227.04 + gx, 251.61, color=OR)
    W_("ADJUST", 204.31 + gx, 254.1, 214.79 + gx, 255.95)
    W_("SLIDE", 222.02 + gx, 253.98, 229.46 + gx, 255.83)
    tag("SET", [205.16 + gx, 266.8, 214.35 + gx, 269.81], wid=5.31)
    tag("CLR", [221.12 + gx, 266.81, 230.31 + gx, 269.82], wid=5.64)
    tag("OFF", [212.87 + gx, 284.57, 222.54 + gx, 287.57], wid=5.49)
    tag(None, [212.87 + gx, 319.44, 222.54 + gx, 322.43])
    tag("STUTTER", [210.24 + gx, 350.46, 225.27 + gx, 353.46], cap=1.91)
    P.print(
        "printed_icon",
        [f2(216.6 + gx), 320.1, f2(219.1 + gx), 321.8],
        "M7",
        icon="back to the start: bar and arrow to the left",
        outlines=[
            [[f2(216.6 + gx), 320.1], [f2(216.95 + gx), 320.1], [f2(216.95 + gx), 321.8], [f2(216.6 + gx), 321.8]],
            [[f2(219.1 + gx), 320.1], [f2(219.1 + gx), 321.8], [f2(217.0 + gx), 320.95]],
        ],
        color=INK,
    )
    # tempo, pitch bend, shift, loop
    ex = lambda x: x if L else mir(x)
    a, b = sorted((ex(38.85), ex(41.51)))
    P.print("printed_line", [a, 128.95, b, 129.61], "M7", color=WH)
    a, b = sorted((ex(38.61), ex(41.26)))
    P.print(
        "printed_lines",
        [a, 234.87, b, 237.53],
        "M7",
        points=[[a, 236.2, b, 236.2], [f2((a + b) / 2), 234.87, f2((a + b) / 2), 237.53]],
        line_mm=0.67,
        color=WH,
    )
    lx = 0.0 if L else 614.6
    W_("PITCH BEND", 14.11 + lx, 245.92, 35.22 + lx, 248.3)
    tag("RANGE", [18.17 + lx, 266.8, 31.84 + lx, 270.0], wid=9.96)
    frame([6.37 + lx, 294.54, 43.72 + lx, 334.17], (18.85 + lx, 31.0 + lx), OR)
    W_("LOOP", 20.26 + lx, 293.55, 29.70 + lx, 295.93, color=OR)
    tag("RELOOP", [18.15 + lx, 307.65, 31.81 + lx, 310.85], wid=11.6)
    tag("IN", [8.94 + lx, 328.39, 22.07 + lx, 331.59], cap=1.76, wid=2.57)
    tag("OUT", [27.93 + lx, 328.39, 41.07 + lx, 331.59], wid=5.91)
    W_("PARAM 1", 16.0 + lx, 349.48, 28.9 + lx, 351.5)
    tag("2", [30.26 + lx, 348.89, 33.75 + lx, 352.14], wid=1.5)
    # pads
    for w, a, b in (("CUE LOOP", 65.95, 81.94), ("SAVED LOOP", 95.09, 114.8), ("SLICER LOOP", 125.66, 146.05)):
        W_(w, a + dx, 271.05, b + dx, 273.16)
    W_("VELOCITY SAMP.", 154.07 + dx, 271.28, 179.46 + dx, 273.4)
    tag(None, [68.50 + dx, 284.56, 79.45 + dx, 287.57])
    W_("FLIP", 73.0 + dx, 285.13, 78.4 + dx, 286.99, "FLAT", color=INK)
    P.print(
        "printed_icon",
        [f2(69.3 + dx), 284.89, f2(72.2 + dx), 287.2],
        "M7",
        icon="flip: arrow bent over to the right",
        outline=[
            [f2(69.6 + dx), 287.0],
            [f2(69.6 + dx), 286.1],
            [f2(70.1 + dx), 285.3],
            [f2(70.9 + dx), 285.2],
            [f2(71.5 + dx), 285.8],
            [f2(71.6 + dx), 286.9],
        ],
        line_mm=0.35,
        color=INK,
    )
    tag("PITCH", [161.30 + dx, 284.56, 172.60 + dx, 287.57], wid=8.33)
    # search tag along the jog
    q0 = [(55.7, 238.95), (71.0, 252.9), (69.4, 255.6), (68.7, 255.6), (54.3, 241.4), (54.2, 240.7)]
    pts = [[f2(ex(a)), b] for a, b in q0]
    P.print(
        "printed_icon",
        [min(p[0] for p in pts), 238.95, max(p[0] for p in pts), 255.7],
        "M7",
        icon="white field with the word SEARCH between two arrows",
        outline=pts,
        color=WH,
    )
    P.print(
        "printed_arc_text",
        [min(p[0] for p in pts), 238.95, max(p[0] for p in pts), 255.7],
        "M7",
        text="◄SEARCH►",
        centre=[f2(ex(124.45)), 185.89],
        r_mm=88.2,
        from_deg=231.5 if L else 141.5,
        to_deg=218.5 if L else 128.5,
        size_mm=2.3,
        color=INK,
        reads="from outside",
    )
# mixer
for x, y1 in ((241.73, 357.13), (422.27, 357.13)):
    P.print("printed_line", [x - 0.25, 2.68, x + 0.25, y1], "M7", color=WH)
for x, y0, y1 in ((277.69, 28.78, 316.96), (385.95, 28.78, 316.96), (313.66, 28.41, 308.5), (349.98, 28.41, 308.5)):
    P.print("printed_line", [f2(x - 0.25), y0, f2(x + 0.25), y1], "M7", color=WH)
for d in (0.0, 140.22):
    W_("USB1", 248.28 + d, 14.17, 255.25 + d, 16.28)
    W_("USB2", 268.07 + d, 14.17, 275.82 + d, 16.28)
CR = [p for p in T["F6560"].pts]
for c, x in CX.items():
    d = x - 261.89
    e = x - 298.44
    if c in (3, 4):
        W_("LINE/", 252.36 + d, 26.26, 259.46 + d, 28.16)
        W_("PHONO", 251.17 + d, 28.8, 261.02 + d, 30.71)
        W_("USB", 265.11 + d, 28.8, 270.49 + d, 30.71)
    else:
        W_("LINE", 289.55 + e, 28.89, 295.51 + e, 30.71)
        W_("USB", 301.60 + e, 28.8, 306.98 + e, 30.71)
    P.print(
        "printed_path",
        [f2(255.8 + d), 31.2, f2(258.8 + d), 32.4],
        "M7",
        points=[[f2(255.95 + d), 31.21], [f2(255.95 + d), 32.05], [f2(256.2 + d), 32.3], [f2(258.8 + d), 32.3]],
        line_mm=0.22,
        color=WH,
    )
    P.print(
        "printed_path",
        [f2(264.94 + d), 31.2, f2(267.92 + d), 32.4],
        "M7",
        points=[[f2(267.8 + d), 31.21], [f2(267.8 + d), 32.05], [f2(267.55 + d), 32.3], [f2(264.94 + d), 32.3]],
        line_mm=0.22,
        color=WH,
    )
    P.print(
        "printed_dots",
        [f2(259.4 + d), 31.95, f2(264.3 + d), 32.7],
        "M7",
        points=[[f2(259.78 + d), 32.33], [f2(263.91 + d), 32.33]],
        dot_mm=0.75,
        color=WH,
    )
    W_("MIN", 252.38 + d, 73.81, 257.29 + d, 75.58)
    W_("MAX", 266.59 + d, 73.81, 272.52 + d, 75.58)
    W_("LEVEL", 256.67 + d, 77.01, 267.14 + d, 79.28)
    for y in (106.04, 139.03):
        W_("+10", 266.13 + d, y, 270.7 + d, y + 2.06)
        W_("-∞", 252.73 + d, y + 0.6, 257.33 + d, y + 2.06)
    W_("+6", 266.65 + d, 172.04, 270.18 + d, 174.09)
    W_("-∞", 252.71 + d, 172.63, 257.32 + d, 174.09)
    W_("HI", 260.39 + d, 108.65, 263.46 + d, 110.92)
    W_("MID", 258.77 + d, 141.88, 265.03 + d, 144.15)
    W_("LOW", 257.89 + d, 174.82, 265.89 + d, 177.2)
    P.print(
        "printed_icon",
        [f2(250.71 + d), 187.2, f2(272.95 + d), 205.82],
        "M7",
        icon="crescent round the FILTER knob, thin at the rear, wide at the front",
        outline=[[f2(p[0] + d), f2(p[1])] for p in simplify([list(p) for p in CR], 0.03)],
        color=WH,
    )
    W_("LPF", 251.37 + d, 206.84, 256.09 + d, 208.6)
    W_("HPF", 267.4 + d, 206.84, 272.65 + d, 208.6)
    W_("FILTER", 256.32 + d, 209.21, 267.29 + d, 211.48)
    W_("A", 254.7 + d, 224.15, 256.6 + d, 225.91)
    W_("THRU", 258.6 + d, 224.15, 265.21 + d, 225.96)
    W_("B", 267.49 + d, 224.15, 269.1 + d, 225.91)
    P.print(
        "printed_path",
        [f2(255.51 + d), 226.8, f2(258.49 + d), 228.0],
        "M7",
        points=[[f2(255.63 + d), 226.81], [f2(255.63 + d), 227.65], [f2(255.9 + d), 227.9], [f2(258.49 + d), 227.9]],
        line_mm=0.22,
        color=WH,
    )
    P.print(
        "printed_path",
        [f2(265.34 + d), 226.8, f2(268.32 + d), 228.0],
        "M7",
        points=[[f2(268.2 + d), 226.81], [f2(268.2 + d), 227.65], [f2(267.95 + d), 227.9], [f2(265.34 + d), 227.9]],
        line_mm=0.22,
        color=WH,
    )
    P.print(
        "printed_dots",
        [f2(259.1 + d), 227.5, f2(264.7 + d), 228.3],
        "M7",
        points=[[f2(v + d), 227.93] for v in (259.5, 261.91, 264.31)],
        dot_mm=0.75,
        color=WH,
    )
    P.print("printed_frame", [f2(250.07 + d), 244.87, f2(273.76 + d), 251.62], "M7", line_mm=0.67, corner_r=1.2, color=WH)
    w = {3: 3.0, 1: 1.7, 2: 2.9, 4: 3.1}[c]
    W_(str(c), x - w / 2 + 0.07, 246.38, x + w / 2 + 0.07, 250.15)
    tag("FADER START", [250.15 + d, 312.57, 273.68 + d, 316.18], cap=2.13, wid=21.66)
for w, b, (g0, g1), lab in (
    ("MASTER", (317.59, 28.61, 346.05, 116.54), (322.7, 340.9), (323.9, 27.44, 339.62, 30.08)),
    ("BOOTH", (317.59, 118.87, 346.05, 148.27), (323.6, 339.8), (324.95, 117.92, 338.57, 120.56)),
    ("PHONES", (317.59, 151.85, 346.05, 223.91), (322.4, 341.0), (323.7, 150.92, 339.95, 153.56)),
    ("SAMPLER", (317.59, 234.93, 346.04, 262.57), (322.4, 341.4), (323.63, 233.93, 340.2, 236.31)),
):
    frame(b, (g0, g1), WH)
    W_(w, *lab)
for y in (47.9, 139.04):
    W_("+10", 336.08, y, 340.65, y + 2.05)
    W_("-∞", 322.67, y + 0.59, 327.28, y + 2.05)
    W_("LEVEL", 326.95, y + 3.12, 337.42, y + 5.38)
for w, a, y0, b, y1 in (
    ("PEAK", 329.18, 62.59, 335.23, 64.1),
    ("+10", 330.01, 69.57, 334.01, 71.37),
    ("+6", 330.56, 76.77, 333.48, 78.56),
    ("0", 331.3, 84.02, 332.72, 85.81),
    ("-6", 330.75, 90.96, 333.33, 92.75),
    ("-10", 330.2, 98.35, 333.87, 100.15),
    ("-20", 329.93, 105.79, 334.14, 107.58),
    ("L", 324.51, 112.57, 326.03, 114.58),
    ("dB", 330.06, 112.55, 333.93, 114.63),
    ("R", 337.81, 112.57, 339.66, 114.58),
    ("CUE", 323.31, 172.69, 328.03, 174.27),
    ("MASTER", 333.58, 172.69, 343.0, 174.27),
    ("MIX", 328.83, 175.53, 334.94, 177.79),
    ("-10", 322.82, 204.92, 326.48, 206.72),
    ("+10", 336.57, 205.01, 340.57, 206.82),
    ("LEVEL", 326.81, 207.26, 337.29, 209.53),
    ("MIN", 322.38, 253.82, 327.3, 255.58),
    ("MAX", 336.59, 253.82, 342.53, 255.58),
    ("LEVEL", 326.67, 257.02, 337.15, 259.28),
    ("PROFESSIONAL", 316.63, 309.81, 347.4, 312.63),
    ("DJ CONTROLLER", 316.48, 313.76, 347.4, 316.35),
):
    W_(w, a, y0, b, y1)
P.print(
    "printed_lines",
    [309.16, 331.16, 354.36, 353.43],
    "M7",
    points=[
        [309.66, 331.16, 309.66, 340.79],
        [309.66, 343.79, 309.66, 353.43],
        [353.86, 331.16, 353.86, 340.79],
        [353.86, 343.79, 353.86, 353.43],
        [331.88, 331.0, 331.88, 340.79],
        [331.88, 343.79, 331.88, 353.43],
    ],
    line_mm=1.0,
    color=WH,
    note="only these three marks are on the real unit (USED_TOP) and on the maker picture; the drawing shows finer marks between them",
)
P.brand([290.71, 8.06, 373.02, 14.14], "M7", "maker name, white")
P.brand([306.79, 17.51, 357.05, 22.82], "M7", "product name, white: write the neutral name of your model here")
P.brand([316.44, 277.77, 347.57, 285.19], "M7", "software maker logo, white")
P.brand([316.89, 291.29, 347.2, 304.1], "M7", "round DVS badge of the software maker with a grey field beside it")
# rear, x as on the top, z above the desk: rect = [x0, z0, x1, z1]
RT = lambda w, x0, z0, x1, z1, **kw: P.text(w, [x0, z0, x1, z1], "REAR", face="rear", **{"color": WH, **kw})
for w, b in (
    ("POWER", (545.0, 6.2, 556.3, 8.1)),
    ("5V DC 4A", (521.4, 8.0, 535.6, 9.9)),
    ("USB", (495.1, 40.2, 502.1, 42.4)),
    ("1", (507.7, 25.6, 509.3, 27.7)),
    ("2", (488.2, 25.6, 490.1, 27.7)),
    ("MIC 1", (460.1, 40.3, 468.2, 42.5)),
    ("MIC 2", (423.7, 39.6, 432.4, 41.8)),
    ("TIP: HOT", (405.4, 26.8, 415.3, 28.5)),
    ("RING: COLD", (401.4, 23.9, 415.3, 25.6)),
    ("SLEEVE: GND", (399.8, 21.1, 415.3, 22.8)),
    ("CH 4", (366.9, 5.7, 374.4, 7.7)),
    ("CH 2", (330.5, 5.7, 338.1, 7.7)),
    ("CH 1", (317.0, 5.7, 324.0, 7.7)),
    ("CH 3", (296.7, 5.7, 304.2, 7.7)),
    ("1: GND", (251.8, 26.8, 259.4, 28.5)),
    ("2: HOT", (252.1, 23.9, 259.4, 25.6)),
    ("3: COLD", (250.6, 21.1, 259.4, 22.8)),
    ("BOOTH OUT", (211.6, 40.0, 230.4, 42.0)),
    ("MASTER OUT", (152.6, 40.3, 172.9, 42.2)),
    ("(BALANCED)", (154.3, 5.7, 171.2, 7.8)),
    ("UNBALANCED", (114.2, 5.8, 133.3, 7.8)),
    ("STEREO", (107.0, 10.8, 116.1, 12.5)),
    ("MONO", (97.7, 10.8, 105.0, 12.5)),
):
    RT(w, *b)
for a, b in ((354.1, 347.4), (284.0, 277.2)):
    RT("PHONO", a, 10.9, a + 8.8, 12.6)
    RT("LINE", b, 10.9, b + 5.2, 12.6)
for w, x, z in (
    ("L", 379.6, 38.3),
    ("R", 379.6, 24.3),
    ("L", 342.5, 37.9),
    ("R", 342.5, 24.0),
    ("L", 312.0, 38.3),
    ("R", 312.0, 24.3),
    ("L", 290.7, 38.3),
    ("R", 290.7, 24.3),
    ("R", 225.5, 34.6),
    ("L", 197.7, 34.6),
    ("R", 163.9, 34.6),
    ("L", 136.2, 34.6),
    ("L", 114.7, 34.6),
    ("R", 114.7, 20.6),
):
    RT(w, f2(x - 0.85), z, f2(x + 0.85), f2(z + 1.9))
for x in (518.7, 478.45, 394.45, 344.95, 327.9, 309.1, 265.6, 190.5, 93.0):
    P.print(
        "printed_dots",
        [x - 0.25, 4.9, x + 0.25, 43.5],
        "REAR",
        face="rear",
        points=[[x, f2(5.1 + 0.98 * i)] for i in range(40) if not (x == 518.7 and 32 < 5.1 + 0.98 * i < 41.2)],
        dot_mm=0.5,
        color=WH,
        note="dotted line from the lower to the upper edge of the panel",
    )
P.print("printed_frame", [398.75, 19.95, 416.45, 29.85], "REAR", face="rear", line_mm=0.35, corner_r=1.0, color=WH)
P.print("printed_frame", [249.2, 19.95, 260.7, 29.85], "REAR", face="rear", line_mm=0.35, corner_r=1.0, color=WH)
P.print(
    "printed_icon",
    [524.3, 5.2, 532.6, 7.0],
    "REAR",
    face="rear",
    icon="centre-positive mark of the DC inlet: minus, ring with dot, plus",
    outlines=[
        [[532.6, 6.0], [530.0, 6.0]],
        [[526.9, 6.0], [524.3, 6.0]],
        [[525.0, 5.3], [525.0, 6.7]],
        [[529.3, 6.0], [528.9, 6.8], [528.3, 6.9], [527.7, 6.4], [527.7, 5.6], [528.3, 5.1], [528.9, 5.2], [529.3, 6.0]],
    ],
    line_mm=0.3,
    color=WH,
)
P.print(
    "printed_dots",
    [280.2, 13.0, 355.5, 13.8],
    "REAR",
    face="rear",
    points=[[354.9, 13.4], [351.4, 13.4], [284.7, 13.4], [281.2, 13.4]],
    dot_mm=0.6,
    color=WH,
)
P.print(
    "printed_dots", [104.0, 13.2, 109.0, 14.0], "REAR", face="rear", points=[[108.2, 13.6], [104.6, 13.6]], dot_mm=0.6, color=WH
)
P.print(
    "printed_icon",
    [85.4, 15.4, 88.4, 20.0],
    "REAR",
    face="rear",
    icon="padlock with a K",
    outlines=[
        [[85.4, 15.4], [88.4, 15.4], [88.4, 18.3], [85.4, 18.3]],
        [[86.0, 18.3], [86.0, 19.3], [86.5, 19.9], [87.3, 19.9], [87.8, 19.3], [87.8, 18.3]],
    ],
    line_mm=0.4,
    color=WH,
)
P.brand([528.6, 32.4, 642.5, 41.1], "M13", "maker name, white, 8.4 mm high", face="rear")
P.brand([19.6, 33.2, 88.8, 41.1], "M13", "product name, white", face="rear")
# front
FT = lambda w, x0, z0, x1, z1, src="M12", **kw: P.text(w, [x0, z0, x1, z1], src, face="front", **{"color": WH, **kw})
FT("HEADPHONES", 241.1, 37.4, 265.4, 39.6)
P.print(
    "printed_dots",
    [262.79, 26.4, 269.16, 26.9],
    "M12",
    face="front",
    points=[[f2(263.15 + 1.413 * i), 26.64] for i in range(5)],
    dot_mm=0.5,
    color=WH,
    note="five short dashes between the two jacks",
)
P.brand(
    [33.2, 24.6, 169.3, 34.5],
    "SV_FRONT",
    "maker name, white, as the real unit has it: smaller and lower than in the drawing (x 27.3 to 176.0, z 28.3 to 39.1)",
    face="front",
)
P.brand(
    [538.5, 23.8, 632.5, 33.8],
    "SV_FRONT",
    "product name, white, as the real unit has it; the drawing has x 533.4 to 637.3, z 27.1 to 38.0, the maker picture x 499 to 615",
    face="front",
)
FT("X FADER CONTOUR", 394.76, 39.1, 425.0, 41.48)
P.print(
    "printed_dots",
    [399.7, 21.2, 420.2, 36.75],
    "M12",
    face="front",
    points=[
        [401.42, 21.58],
        [400.09, 26.5],
        [401.42, 31.42],
        [405.03, 35.03],
        [409.96, 36.35],
        [414.89, 35.03],
        [418.51, 31.42],
        [419.83, 26.5],
        [418.51, 21.58],
    ],
    dot_mm=0.75,
    color=WH,
    note="nine dots, one every 30 degrees",
)
P.print(
    "printed_icon",
    [400.39, 15.95, 405.28, 18.18],
    "M12",
    face="front",
    icon="slow cut: two crossing slopes",
    outlines=[
        [[405.13, 15.95], [401.16, 17.83], [400.47, 17.83], [400.47, 18.18], [401.27, 18.16], [405.28, 16.27], [405.13, 15.95]],
        [[400.54, 15.95], [400.39, 16.27], [404.48, 18.18], [405.21, 18.18], [405.21, 17.83], [404.52, 17.83], [400.54, 15.95]],
    ],
    color=WH,
)
P.print(
    "printed_icon",
    [414.55, 16.04, 418.41, 18.16],
    "M12",
    face="front",
    icon="sharp cut: flat top with two steep sides",
    outlines=[
        [[415.01, 16.04], [414.66, 16.07], [414.82, 17.88], [415.17, 17.85], [415.01, 16.04]],
        [[417.95, 16.04], [417.79, 17.85], [418.15, 17.88], [418.3, 16.07], [417.95, 16.04]],
        [[414.55, 18.16], [418.41, 18.16], [418.41, 17.81], [414.55, 17.81], [414.55, 18.16]],
    ],
    color=WH,
)
P.brand([118.3, 29.4, 229.5, 38.6], "SV_LEFT", "maker name, white, on the black left end", face="left")
P.brand(
    [118.3, 29.4, 229.5, 38.6],
    "SV_LEFT",
    "maker name, white, on the black right end: the same place, read on the left end",
    face="right",
)

# ==== 11. PROOF AND WORDS =================================================================================================
PG = "https://instrumentalparts.com/denon-audio-and-dj-parts/denon-pro-mc7000-spare-parts/"
CDN = "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/"
for parts, no, pic, shows in (
    (["knob"], "100-JC06-2634A", "362131/113432/100-JC06-2634A__13112.1550566794.jpg", "dark grey fluted knob with a white line"),
    (["knob_level"], "100-7K-2634A", "362102/109142/knob-gain-level-denon-dj-3__23491.1544684408.jpg", "grey LEVEL knob"),
    (
        ["knob_filter"],
        "100-7K-2633",
        "362101/109141/knob-filter-denon-dj-2__83510.1544684407.jpg",
        "FILTER knob with its wide skirt",
    ),
    (
        ["tempo_cap"],
        "100-7K-3215",
        "362110/109144/knob-pitch-denon-dj-3__57930.1544684409.jpg",
        "saddle-shaped slider cap with a white line",
    ),
    (["fader_cap"], "100-22-2824", "370400/116272/100-22-2824__86745.1648483803.jpg", "fader cap with a white line"),
    (
        ["key_wide"],
        "100-MC7KF-2909",
        "362147/115451/100-MC7KF-2909__34227.1574274649.jpg",
        "milky key body with a black field and the word CUE",
    ),
    (
        ["xfader_panel"],
        "300-MC7K-2289",
        "362742/115450/300-MC7K-2289__12948.1574274636.jpg",
        "crossfader panel with two holes and three printed marks",
    ),
    (["key_transport"], "501-7K-2699", "362853/113437/501-7K-2699__58377.1550567213.jpg", "cover plate of PLAY/PAUSE"),
    (["key_transport"], "501-7K-2700", "362854/109232/overlay-cue-button-denon-dj-1__66898.1544684490.jpg", "cover plate of CUE"),
):
    P.spare(parts, no, CDN + pic, PG, shows)
P.spare(
    ["key_transport", "key_sync"],
    "100-7K-3208",
    CDN + "380457/112069/play-pause-cue-sync-button-set-denon-mcx8000-8__20916.1544686667.jpg",
    PG,
    "PLAY, CUE and SYNC bodies: milky blocks with a dark cover",
    of="MCX8000",
)
P.flat_file(
    "FLAT",
    "work/flat.json",
    note="the lit edges of keys and faders pull the edge finder by up to 1.5 mm; the drawing is the reference",
)
P.camera_file(
    "HERO",
    "work/cam-hero.json",
    note="maker render, not a photo; below the top face it reads both walls up to 5 mm further in than the real unit does, so no wall size is taken from it",
)
P.camera_file("ANGLE", "work/cam-angle.json", note="the same viewpoint as HERO in a second copy: not an independent check")
P.camera_file("SV_LEFT", "work/cam-left.json", note="real unit; 25 pad corners and 4 case corners")
P.camera_file("SV_FRONT", "work/cam-front.json", note="real unit; 30 pad corners and 2 case corners")
P.gaps = [
    "Lit colours: two real review photos (NIGHT, DDT_PAD) and the maker picture differ. SORT, VINYL, SLIP, BEAT GRID, the keys beside the right MIC knobs, PARAM and CUE 3 and 4 are red on the real unit and amber in the maker picture; CUE 1 and 2, FX, ASSIGN, loop and SYNC are deep blue on the real unit and sky blue in the maker picture. The values follow the real unit. The right VINYL key gave the red (its most saturated part); on small keys the blue room light turns the photo toward violet, so they carry the same red.",
    "Lit colours not seen on a real photo: PITCH BEND, CENSOR, the left MIC keys and KEY LOCK (red taken from the keys that share their amber in the maker picture), SLICER (red after the guide, pink in the maker picture), SAMPLER (purple after the guide), DECK 3 and 4 (left amber).",
    "Bottom: no picture from below was found (looked for in the user guide, on the maker pages, in shop and review galleries, a used unit in a shop, a parts shop and a second-hand search). Depth and y of the feet and pads, and any screws, vents and label of the underside, are unknown or estimates.",
    "Right end: looked for a picture and found only the maker render at a steep angle. Its four screws and its lettering are placed as on the left end, which a real photo shows.",
    "Left end: only from above at an angle (real unit, 780 px), no straight side view. Heights on both ends are good to 1.5 mm.",
    "Front wall: taken as upright. A real photo of the left end shows the front corner upright within about 1 mm; the real front photo allows up to 2 mm; the maker render, read through its solved camera, puts the lower edge 5 mm further in. Not settled.",
    "Front lettering: drawing, maker render and real unit differ in size and place. The blank zones follow the real unit, good to about 1.5 mm.",
    "Inside: no exploded view, service manual or picture of the inside was found; board pictures of a parts shop show the pad and the mixer board only.",
    "The three front pedestals hang free of any wall in the drawings; how they are fixed is not shown.",
    "Year 2016 comes from shop and review pages; the user guide gives none. The task size of 724 x 406 mm is not this unit: the guide says 664 x 378 x 68 mm.",
    "Two pages refused the download (a shop manual and one maker picture); they were left alone.",
]
P.brief = dict(
    summary="Wide four-deck club controller: a black wedge-shaped case with cut-away lower ends, matt black top, two 150 mm jog wheels with a spun black plate, 18 finger hollows and a ring of 48 blue lamps, sixteen colour pads, a five-column mixer with tall fluted knobs, and dark grey front and rear panels.",
    start_from="Shares its knob, fader cap and key family with the MCX8000 and MC4000 of the same maker; no piece was copied from them, every size here is measured on this unit.",
    new_shapes=[
        "Jog rim that leans in at 25 degrees, with 18 arched hollows in a bright band.",
        "Ring of 48 lit dashes in the black well round the jog wheel.",
        "FILTER knob with a wide skirt on a printed white crescent.",
        "Saddle-shaped tempo cap with a white line.",
        "Case whose lower ends are cut on one plane of 14 degrees, on three trapezoid pedestals.",
        "Knurled ground screw that stands 10 mm behind the case.",
    ],
)
P.play = [
    "PLAY/PAUSE, CUE, SYNC: transport.",
    "Jog wheel: scratch on the plate, nudge on the rim; VINYL turns scratching on, STOP TIME sets how fast the record stops.",
    "NEEDLE DROP strip: touch to jump in the track.",
    "CUE, ROLL, SLICER, SAMPLER choose what the eight pads do; with SHIFT the second name printed beside them.",
    "PARAM arrows: options of the pad mode.",
    "AUTO LOOP, X1/2, X2: loops; with SHIFT RELOOP, IN and OUT.",
    "DECK 1/3 and 2/4: which deck this side controls.",
    "KEY dial and LOCK: transpose, and keep the key when the tempo changes. PITCH BEND: short nudges.",
    "BEAT GRID ADJUST and SLIDE: move the grid with the jog wheel. SLIP and CENSOR.",
    "FX 1 to 3 with ON, BEATS with TAP, ASSIGN 1 to 4: effects of the software.",
    "SELECT/LOAD with BACK, PREP, FILES, PANEL, SORT: browse and load.",
    "Mixer per channel: USB/LINE switch, LEVEL, HI, MID, LOW, FILTER, CUE, fader, crossfader assign.",
    "Front: X FADER CONTOUR from a slow to a sharp cut.",
    "Two USB sockets: two computers at once.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
