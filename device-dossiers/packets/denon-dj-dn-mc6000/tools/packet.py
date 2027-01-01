"""Denon DJ DN-MC6000 (first version, 2010) packet. Run: /home/user/envs/measure/bin/python tools/packet.py"""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
from kit import Shape

ID = "denon-dj-dn-mc6000"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- 1. sources ------------------------------------------------------------------------------------------------------------------
M = "manual/DN-MC6000_owners.pdf"
P.source("TOP", M, page=31, title="Owner's manual, printed p.24: dimension drawing, top view (vector)", tag="drw", tol=0.1)
P.source("FRONTD", M, page=31, title="Owner's manual, printed p.24: dimension drawing, front view (vector)", tag="drw", tol=0.1)
P.source("REARD", M, page=15, title="Owner's manual, printed p.8: rear panel (vector)", tag="drw", tol=0.1)
P.source("FRONT15", M, page=15, title="Owner's manual, printed p.8: front panel (vector)", tag="drw", tol=0.1)
P.source("SPEC", M, page=31, title="Owner's manual, printed p.24: specifications and dimensions")
P.source("RACK", M, page=9, title="Owner's manual, printed p.2: rack brackets")
P.source("FUNC", M, page=14, title="Owner's manual, printed p.7: mixer section with names")
P.source("DECK", M, page=10, title="Owner's manual, printed p.3: deck section with names")
P.source("CONN", M, page=16, title="Owner's manual, printed p.9: connections")
P.source("EXPL", "service/DNMC6000.pdf", page=1, title="Maker's exploded view", tag="drw", tol=2.0)
P.source("LIST", "service/DNMC6000.pdf", page=2, title="Maker's parts list with part numbers")
P.source("FLAT", "pcdn_den-dnmc6000_1.jpg", title="Maker picture from straight above, lit", tag="photo", tol=0.4)
P.source("RFLAT", "pcdn_den-dnmc6000_31.jpg", title="Maker picture, straight rear", tag="photo", tol=0.5)
P.source("HERO", "pcdn_dennon2.jpg", title="Maker picture, three-quarter from the front right")
P.source("HERO2", "digitaldjtips_denon-dn-mc6000-review.jpg", title="Maker picture, three-quarter, cut out")
P.source("HERO3", "futurecdn_fd4d784a8ab52aee8c00f890fa10c979.jpg", title="Maker picture, three-quarter from the front left")
P.source("BFRONT", "bonedo_Frontpanel_Denon_DN-MC6000.jpg", title="Review photo: whole unit from the front", tag="photo", tol=0.6)
P.source("BSIDE", "bonedo_Teaser_Denon_DN-MC6000.jpg", title="Review photo: right end and rear", tag="photo", tol=0.6)
P.source("BREAR", "bonedo_Outputs_Denon_DN-MC6000.jpg", title="Review photo: rear close-up", tag="photo", tol=0.6)
P.source("BEQ", "bonedo_Mike_EQs_Denon_DN-MC6000.jpg", title="Review photo: front left corner")
P.source("BBOOTH", "bonedo_Booth_Denon_DN-MC6000.jpg", title="Review photo: booth section")
P.source("BPL", "bonedo_Pitch_L_Denon_DN-MC6000.jpg", title="Review photo: left deck keys")
P.source(
    "BPR", "bonedo_Pitch_R_Denon_DN-MC6000.jpg", title="Review photo: right deck keys and pitch slider", tag="photo", tol=0.5
)
P.source("MIXP", "pcdn_mc6000-2.jpg", title="Review photo: mixer section from above")
P.source("JOGP", "digitaldjtips_denon-dn-mc6000-jogwheel.jpg", title="Review photo: right jog wheel close up")
P.source("JOGP2", "pcdn_mc6000-3.jpg", title="Review photo: left jog wheel close up")
P.source(
    "COVERS", "digitaldjtips_denon-dn-mc6000-extras.jpg", title="Review photo: both side covers taken off", tag="photo", tol=0.8
)
P.source("COVERSP", "bigcommerce_941404005120P__34818.1647960592.jpg", title="Spare part shop: side cover")
P.source("AFR1", "audiofanzine_denon-dj-dn-mc6000-6410027.jpg", title="Owner photo: rear edge from above, microphone end")
P.source("AFR2", "audiofanzine_denon-dj-dn-mc6000-6410028.jpg", title="Owner photo: rear edge from above, middle")
P.source("MPR", "marktplaats_e9ff6c0b-5154-4cdc-bb20-4903dd31ef84.jpg", title="Owner photo: rear, USB and power end")
P.source("MPR2", "marktplaats_dab915c2-f355-4a9c-bd80-c724c41b96b6.jpg", title="Owner photo: rear, microphone end")
P.source("PSU", "audiofanzine_denon-dj-dn-mc6000-6410029.jpg", title="Owner photo: power supply")
P.source(
    "SHOP",
    url="https://instrumentalparts.com/denon-audio-and-dj-parts/denon-dn-mc6000-spare-parts-dn-mc6000/",
    title="Spare parts of the DN-MC6000 with pictures",
    kind="page",
)
T, F, R = P.drawing("work/top.json", "TOP"), P.drawing("work/front31.json", "FRONTD"), P.drawing("work/rear.json", "REARD")
UP = 0.2  # the front drawing was read with its outer strokes: every height in it is 0.2 mm too high (feet and top line agree after this)


def sh(D, x, y, w=None, h=None, most=0.6):
    """the drawn shape at this place with this size"""
    h = w if h is None else h
    q = min(D.F.values(), key=lambda f: abs(f["x"] - x) + abs(f["y"] - y) + (abs(f["w"] - w) + abs(f["h"] - h) if w else 0))
    off = abs(q["x"] - x) + abs(q["y"] - y) + (abs(q["w"] - w) + abs(q["h"] - h) if w else 0)
    if off > most:
        raise SystemExit(f"no shape near {x}, {y}, {w}, {h} (nearest is off by {off:.2f})")
    return D[q["id"]]


t_ = lambda v, how, tol=0.1: drw(v, "TOP", how, tol)
f_ = lambda v, how, tol=0.15: drw(v, "FRONTD", how, tol)
r_ = lambda v, how, tol=0.1: drw(v, "REARD", how, tol)
r2 = lambda v: round(float(v), 3)


def rr(w, d, r, n=6, cx=0.0, cy=0.0):
    """rounded rectangle as points, x right, y toward the player"""
    out = []
    for sx, sy, a0 in ((1, -1, -90), (1, 1, 0), (-1, 1, 90), (-1, -1, 180)):
        for i in range(n + 1):
            a = math.radians(a0 + 90 * i / n)
            out.append([r2(cx + sx * (w / 2 - r) + r * math.cos(a)), r2(cy + sy * (d / 2 - r) + r * math.sin(a))])
    return out


def ring(ro, ri, z0, z1):
    return [[ri, z0], [ro, z0], [ro, z1], [ri, z1], [ri, z0]]


circ = lambda r, n=32, cx=0.0, cy=0.0: [
    [r2(cx + r * math.cos(2 * math.pi * i / n)), r2(cy + r * math.sin(2 * math.pi * i / n))] for i in range(n)
]

# ---- 2. body ---------------------------------------------------------------------------------------------------------------------
W, D, H, FOOT = pub(460.0, "SPEC"), pub(255.0, "SPEC"), pub(50.0, "SPEC"), f_(2.0, "foot below the case, F31 and rear view", 0.15)
P.identity = dict(
    brand="Denon DJ",
    model="DN-MC6000",
    maker="D&M Holdings (Denon)",
    category="controller",
    decks=4,
    mixer_channels=4,
    year_released=2010,
    status="discontinued; followed by the MC6000MK2",
    colours=["black, champagne silver side covers"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=t_(2.95, "corner of the side cover in plan", 0.2),
    published=dict(
        width_mm=W,
        depth_mm=D,
        height_mm=H,
        height_over_knobs_mm=pub(71.5, "SPEC", "50.0 + 21.5"),
        depth_over_plugs_mm=pub(283.7, "SPEC", "255.0 + 11.0 rear + 17.7 front"),
        weight_kg=pub(4.6, "SPEC"),
        rack_width_mm=pub(482.6, "SPEC"),
        rack_hole_pitch_mm=pub(465.0, "SPEC"),
    ),
    measured=dict(
        top_panel_width_mm=t_(440.0, "between the side covers"),
        case_underside_above_desk_mm=FOOT,
        highest_point_above_desk_mm=f_(71.57, "pointer of the MASTER knob"),
    ),
    feet=dict(count=4, dia_mm=15, note="stuck on: x from the front and rear drawings, y from the exploded view"),
    engine=dict(
        body_color="#141415",
        face_color="#131314",
        top_color="#171719",
        legend_color="#e9eaec",
        top_roughness=0.55,
        top_metalness=0.0,
        body_roughness=0.55,
    ),
)
P.materials = [
    dict(
        part="top panel, bottom case",
        material="steel sheet, painted (the parts list gives steel for the panel)",
        finish="fine satin black texture",
        color="#171719",
        src="BPR",
    ),
    dict(
        part="side covers",
        material="plastic or light metal, painted (est)",
        finish="champagne silver with fine metallic flakes",
        color="#c3bdb0",
        src="BSIDE",
    ),
    dict(
        part="keys",
        material="silicone rubber mats",
        finish="satin, blue-grey milky when off, dark print",
        color="#94a2b1",
        src="BPR",
    ),
    dict(
        part="knobs",
        material="plastic with a soft matt skin",
        finish="matt black or grey, white pointer",
        color="#222224",
        src="BBOOTH",
    ),
]
P.specs = dict(
    power="external supply, 12 V DC, 3 A; 24 W",
    usb="USB MIDI and 4 channels of audio",
    weight_kg=4.6,
    channel_fader="45 mm, slim type",
    crossfader="45 mm, FLEX FADER",
    rack="19 inch with the two brackets from the box",
)
P.io = [
    dict(panel="rear", what=a, count=b)
    for a, b in (
        ("microphone 1, XLR and 6.35 mm combo", 1),
        ("microphone 2, 6.35 mm", 1),
        ("ground screw", 1),
        ("RCA inputs, line 1, line 2, aux 1, aux 2 (pairs)", 4),
        ("RCA outputs, rec and master (pairs)", 2),
        ("master XLR, balanced", 2),
        ("booth/send 6.35 mm, balanced", 2),
        ("USB type B", 1),
        ("DC 12 V", 1),
        ("security slot", 1),
    )
] + [dict(panel="front", what="headphones 6.35 mm", count=1)]
P.check("depth, drawing scaled by the published width", 255.05, 255.0, "SPEC", 0.2)
P.check("height with knobs, front drawing", 71.77 - 0.2, 71.5, "SPEC", 0.3)
P.check("front knobs stand out of the front wall", 272.7 - 255.05, 17.7, "SPEC", 1.0)
P.check("ground screw stands out of the rear wall", 10.84, 11.0, "SPEC", 2.0)
P.check("height of the case", 49.98, 50.0, "SPEC", 0.3)

# ---- 3. pieces of the case -------------------------------------------------------------------------------------------------------
BLK, WHT, SATIN = "#171719", "#e9eaec", "matt black, fine skin"
CX, CY = 230.0, 127.525
ex = lambda v, how, tol=2.5: drw(v, "EXPL", how, tol)
Hz = 50.0

# front view of the tray: a bent steel sheet, x 10 to 450; walls up to the seam at z 39.5
PANEL_FIELDS = [
    (152.5, 125.0, 130.0, 54.5),
    (307.5, 125.0, 130.0, 54.5),
    (152.5, 187.8, 130.0, 34.0),
    (307.5, 187.8, 130.0, 34.0),
]
VENTS = (
    [(21.0, 143.5 + 5.45 * i, 9.0, 2.2) for i in range(8)]
    + [(20.0, 65.5 + 5.3 * i, 9.0, 2.2) for i in range(8)]
    + [(126.0 + 6.4 * i, 21.5, 2.2, 9.0) for i in range(8)]
    + [(288.5 + 6.1 * i, 23.5, 2.2, 9.0) for i in range(8)]
)
loc = lambda x, y: (r2(x - CX), r2(y - CY))
hole = lambda x, y, w, d: rr(w, d, min(w, d) / 2 - 0.01, 5, *loc(x, y))
BOSSES = [(98, 128.5), (162, 62.5), (183.5, 191), (294, 63.5), (274, 191), (359.5, 130)]
P.part(
    "tray",
    "Bottom case (bent steel tray)",
    "chassis",
    dict(w=t_(440.0, "between the side covers"), d=t_(255.05, "F4685"), h=f_(37.5, "underside z 2.0 to the seam at z 39.5")),
    look=dict(type="chassis"),
    dims=dict(
        sheet=est(1.2, "usual sheet for a case of 4.6 kg", 0.3),
        underside_z=FOOT,
        seam_z=f_(39.52, "line under the top panel"),
        field_w=f_(130.0, "pressed fields in the front view, x 87.5 to 217.5 and 242.5 to 372.5", 0.3),
        field_depth=f_(0.47, "the fields stand 0.5 mm lower than the floor", 0.2),
        rear_field_d=ex(54.5, "pressed field in the floor"),
        front_field_d=ex(34, "pressed field in the floor"),
        vent_count=ex(32, "four rows of eight slots", 0),
        vent_l=ex(9, "slot"),
        vent_w=ex(2.2, "slot", 1.0),
    ),
    profile=dict(
        kind="bent sheet",
        c="drw",
        src="FRONTD+EXPL",
        tol=0.3,
        base="underside of the floor, 2.0 mm above the desk",
        solids=[
            dict(
                xy=rr(440, 255.05, 0.5),
                holes=[hole(*v) for v in VENTS] + [circ(2.6, 20, *loc(x, y)) for x, y in BOSSES],
                h=1.2,
                colour="#141415",
            ),
            dict(box=[440, 1.2, 37.5], at=[0, 126.92, 0], colour="#141415"),
            dict(box=[440, 1.2, 37.5], at=[0, -126.92, 0], colour="#141415"),
            dict(box=[1.2, 253, 37.5], at=[-219.4, 0, 0], colour="#141415"),
            dict(box=[1.2, 253, 37.5], at=[219.4, 0, 0], colour="#141415"),
            *[
                dict(
                    pts=[
                        [r2(x - CX + 9.3 * math.cos(math.radians(10 * k))), r2(20.08 + 9.3 * math.sin(math.radians(10 * k)))]
                        for k in range(36)
                    ],
                    d=4,
                    at=[0, -126.92, 0],
                    cut=True,
                )
                for x in (217.55, 244.05)
            ],
            *[
                dict(inset=[[2.0, -0.47], [0, 0.05]], w=w + 4, d=d + 4, r=6, at=[*loc(x, y), 0], colour="#141415")
                for x, y, w, d in PANEL_FIELDS
            ],
            *[
                dict(rz=[[0, -0.55], [3.2, -0.55], [3.2, 0], [0, 0]], at=[*loc(x, y), 0], colour="#8d8c88", metal=True)
                for x, y in BOSSES
            ],
        ],
    ),
    material="steel sheet, painted",
    colour="#141415",
    finish="fine satin black texture",
    detail=[
        "One sheet: floor, front wall, rear wall and two short ends, open at the top.",
        "The front and rear walls end at z 39.5; the skirt of the top panel stands above them with a dark seam of about 1 mm.",
        "Floor: four pressed fields (two of 130 x 54 and two of 130 x 34 mm) and a system of shallow channels between them, four rows of eight ventilation slots, six pressed stand-offs.",
    ],
    refs=[
        ("FRONTD", "front view: walls, pressed fields, feet"),
        ("REARD", "rear view"),
        ("EXPL", "item 4, floor with fields, slots and stand-offs"),
        ("LIST", "item 4, base ass'y"),
        ("BEQ", "front wall and seam"),
        ("BSIDE", "rear wall"),
    ],
    build=[
        "Bend the tray 440 x 255 x 37.5 from 1.2 mm sheet.",
        "Press the four fields 0.5 mm down with soft edges.",
        "Cut 32 slots.",
        "Cut a hole for every socket and front control.",
    ],
    unknown=[
        "No photo of the underside was found: slots, fields, channels and stand-offs come from the small exploded view alone (within about 3 mm).",
        "shape and place of the serial number plate",
    ],
)
P.part(
    "top_panel",
    "Top cover (steel panel)",
    "plate",
    dict(
        w=t_(440.0, "between the side covers"), d=t_(255.05, "F4685"), h=est(1.2, "sheet of the panel; its edge is hidden", 0.3)
    ),
    look=dict(type="plate"),
    dims=dict(
        corner_r=est(0.5, "square corners between the side covers", 0.4),
        skirt_h=f_(9.47, "front and rear edge bent down from z 50.0 to 40.5"),
    ),
    material="steel sheet, painted",
    colour=BLK,
    finish="satin black, very fine texture, white print",
    maker_part="941403005130P",
    detail=["Its front and rear edges are bent down 9.5 mm (piece top_skirt)."],
    refs=[
        ("TOP", "outline, all openings and print"),
        ("EXPL", "item 31"),
        ("LIST", "item 31, top panel"),
        ("BFRONT", "surface"),
        ("BPR", "surface close up"),
        ("FLAT", "from above"),
    ],
    build=[
        "Plate 440 x 255 mm with an opening for every key, knob, slider and jog wheel.",
        "Lay the white print from the print list on it.",
    ],
    unknown=["sheet thickness"],
)
P.part(
    "top_skirt",
    "Front and rear edge of the top panel, bent down",
    "chassis",
    dict(w=t_(440.0, "between the side covers"), d=t_(255.05, "F4685"), h=f_(9.4, "z 40.53 to 49.95")),
    look=dict(type="chassis"),
    dims=dict(bend_r=est(1.0, "soft bend on the front photo", 0.5)),
    profile=dict(
        kind="two bent strips",
        c="drw",
        src="FRONTD",
        tol=0.2,
        base="lower edge, z 40.53",
        solids=[
            *[
                dict(
                    pts=[[s * -0.6, 0], [s * 0.6, 0], [s * 0.6, 8.4], [s * 0.3, 9.1], [s * -0.4, 9.42], [s * -0.6, 9.42]],
                    d=440,
                    turn=90,
                    at=[0, s * 126.925, 0],
                    colour="#151517",
                )
                for s in (1, -1)
            ]
        ],
    ),
    material="steel sheet, painted",
    colour="#151517",
    finish="as the top panel",
    detail=["Same sheet as the top panel; four black pan-head screws in front and four behind hold it."],
    refs=[
        ("FRONTD", "lines at z 39.5 and 40.5"),
        ("REARD", "lines at z 39.5 and 40.5"),
        ("BEQ", "front skirt with a screw"),
        ("BREAR", "rear skirt with the white name bars"),
    ],
    build=["Bend the plate at the front and rear edge, outer radius about 1 mm."],
)
P.part(
    "inner_frame",
    "Inner frame under the top panel",
    "panel",
    dict(
        w=est(436, "fits between the side walls", 2),
        d=est(250, "fits between front and rear wall", 2),
        h=est(1.0, "only seen as black in the gaps", 0.5),
    ),
    look=dict(type="panel"),
    profile=dict(
        kind="flat dark sheet with openings",
        c="est",
        src="EXPL",
        tol=2,
        base="4.4 mm below the top face",
        solids=[
            dict(
                xy=rr(436, 250, 2),
                holes=[circ(50, 48, *loc(x, 173.68)) for x in (100, 360)]
                + [
                    rr(5, 60, 1, 3, *loc(x, y))
                    for x, y in ((175, 192.67), (205, 192.67), (255, 192.67), (285, 192.67), (145, 90.2), (405, 90.2))
                ]
                + [rr(60, 5, 1, 3, *loc(230, 240.67))],
                h=1.0,
                colour="#0a0a0b",
            )
        ],
    ),
    material="black plastic",
    colour="#0a0a0b",
    finish="matt",
    maker_part="941443005070P",
    refs=[
        ("EXPL", "item 1-1, chassis with the guides of all keys"),
        ("LIST", "item 1, chassis, LED lenses and cloth"),
        ("BPR", "gaps round the keys look black"),
    ],
    build=["Flat dark sheet right under the panel; it closes the gaps round the keys."],
    unknown=["its real shape: a moulded frame with a guide for every key"],
)
COVER_SLOTS = [28.0, 49.5, 71.0, 184.0, 205.5, 227.0]  # y from the rear edge; replaced by the reading on the solved photo below
P.part(
    "side_cover",
    "Side cover",
    "panel",
    dict(w=t_(255.05, "length, F4685"), d=f_(47.98, "z 2.0 to 50.0"), h=t_(10.0, "x 0 to 10")),
    look=dict(type="panel"),
    dims=dict(corner_r=t_(2.95, "round in plan and in the front view", 0.2)),
    profile=dict(
        kind="slab with rounded outer edges, six pockets and six screw holes",
        c="photo",
        src="BSIDE",
        tol=0.6,
        base="inner face, against the tray",
        solids=[],
    ),
    material="plastic or cast light metal, painted (est)",
    colour="#c3bdb0",
    finish="champagne silver, fine metallic flakes, satin",
    maker_part="941404005120P",
    refs=[
        ("BSIDE", "right end"),
        ("COVERS", "both covers taken off"),
        ("COVERSP", "spare part"),
        ("EXPL", "item 27"),
        ("TOP", "thickness and corner radius"),
        ("BEQ", "left end"),
    ],
    build=[
        "Slab 255 x 48 x 10 mm, outer edges rounded 2.9 mm.",
        "Six upright pockets with leaning walls.",
        "Four round sinks in the corners and one screw hole in the pockets next to the name.",
    ],
    unknown=["maker's name in black in the middle: leave blank", "material"],
)
P.part(
    "foot",
    "Foot",
    "foot",
    dict(dia=f_(15.0, "front view, x 24.87 to 39.87"), h=FOOT),
    look=dict(type="foot"),
    dims=dict(loose_thickness=pub(3.0, "LIST", "item 55: 15 x 3 mm, so 1 mm of it is let into the floor or pressed together")),
    profile=dict(
        kind="flat disc", c="drw", src="FRONTD", tol=0.2, base="desk", rz=[[0, 0], [7.2, 0], [7.5, 0.3], [7.5, 2.0], [0, 2.0]]
    ),
    material="PORON foam, self-adhesive",
    colour="#0f0f10",
    finish="matt black",
    refs=[
        ("FRONTD", "two feet"),
        ("REARD", "two feet"),
        ("EXPL", "item 55, four pieces"),
        ("LIST", "item 55, PORON black 15 x 3t"),
    ],
    build=["Flat disc on the floor."],
    unknown=["colour of a clean one: black after the parts list"],
)


def screw(r, h, slot, col, sink=False):
    top = (
        [[0, -1.0], [r * 0.5, -1.0], [r, -0.15], [r, 0], [0, 0]]
        if sink
        else [[0, -0.3], [r, -0.3], [r, h * 0.5], [r * 0.85, h * 0.85], [r * 0.5, h], [0, h]]
    )
    z = -0.7 if sink else h - 0.8
    return [
        dict(rz=[[r2(a), r2(b)] for a, b in top], colour=col),
        dict(box=[slot, 0.9, 2], at=[0, 0, r2(z)], cut=True),
        dict(box=[0.9, slot, 2], at=[0, 0, r2(z)], cut=True),
    ]


P.part(
    "screw_top",
    "Top panel screw, countersunk",
    "screw",
    dict(dia=photo(5.0, "FLAT", "head inside the bright ring of the countersink", 0.4), h=est(0.9, "flush head", 0.4)),
    look=dict(type="screw"),
    dims=dict(
        countersink_dia=photo(6.7, "FLAT", "bright ring on eight screws", 0.3),
        opening_dia=est(5.6, "countersunk hole, narrower at the bottom", 0.6),
        cross=est(2.8, "cross of a 3 mm screw", 0.4),
    ),
    profile=dict(
        kind="flat head with a cross", c="photo", src="FLAT", tol=0.4, base="top face", solids=screw(2.5, 0, 2.8, "#1c1c1d", True)
    ),
    material="steel, black",
    colour="#1c1c1d",
    finish="black, semi-gloss",
    refs=[
        ("FLAT", "eight places"),
        ("BPR", "screw beside the BOOTH field"),
        ("BBOOTH", "front right corner"),
        ("MIXP", "two beside the LOW knobs"),
        ("EXPL", "item 61"),
    ],
    build=["Flat head, 0.2 mm below the panel in a 6.7 mm countersink."],
)
P.part(
    "screw_skirt",
    "Skirt screw, pan head",
    "screw",
    dict(dia=photo(5.2, "BFRONT", "head on the front wall", 0.5), h=est(1.6, "pan head of a 2.6 mm screw", 0.4)),
    look=dict(type="screw"),
    dims=dict(cross=est(2.6, "cross of a 2.6 mm screw", 0.4)),
    profile=dict(
        kind="pan head with a cross", c="photo", src="BFRONT", tol=0.4, base="skirt", solids=screw(2.6, 1.6, 2.6, "#242426")
    ),
    material="steel, black",
    colour="#242426",
    finish="black nickel, semi-gloss",
    refs=[
        ("BEQ", "close up on the front skirt"),
        ("BFRONT", "four in front"),
        ("BREAR", "rear skirt"),
        ("EXPL", "item 17, eight pieces"),
        ("LIST", "item 17, 2.6 x 8"),
    ],
    build=["Pan head with a cross recess."],
)
P.part(
    "screw_socket",
    "Rear socket screw, pan head",
    "screw",
    dict(dia=photo(5.6, "RFLAT", "head beside the XLR sockets", 0.5), h=est(1.7, "pan head of a 3 mm screw", 0.4)),
    look=dict(type="screw"),
    dims=dict(cross=est(3.0, "cross of a 3 mm screw", 0.4)),
    profile=dict(
        kind="pan head with a cross", c="photo", src="RFLAT", tol=0.4, base="rear wall", solids=screw(2.8, 1.7, 3.0, "#1e1e20")
    ),
    material="steel, black",
    colour="#1e1e20",
    finish="black, semi-gloss",
    refs=[("BREAR", "close up"), ("RFLAT", "places"), ("EXPL", "item 71"), ("LIST", "item 71, 3 x 8")],
    build=["Pan head with a cross recess."],
)
P.part(
    "screw_side",
    "Side cover screw",
    "screw",
    dict(dia=est(5.4, "head of a 3 mm screw, sits in the sink", 0.5), h=est(1.6, "usual head", 0.4)),
    look=dict(type="screw"),
    dims=dict(cross=est(3.0, "cross of a 3 mm screw", 0.4)),
    profile=dict(
        kind="flat-topped head", c="est", src="BSIDE", tol=0.6, base="floor of the sink", solids=screw(2.7, 1.6, 3.0, "#2a2a2b")
    ),
    material="steel, black",
    colour="#2a2a2b",
    finish="black, semi-gloss",
    refs=[("BSIDE", "one in the pocket next to the name"), ("EXPL", "item 70, six in each cover"), ("LIST", "item 70, 3 x 8")],
    build=["Head at the bottom of the hole."],
)

# ---- 4. jog wheels ---------------------------------------------------------------------------------------------------------------
A = lambda deg, r: [
    r2(r * math.sin(math.radians(deg))),
    r2(r * math.cos(math.radians(deg))),
]  # degrees from the front, to the right
sector = lambda a0, a1, ri, ro, n=16: [A(a0 + (a1 - a0) * i / n, ro) for i in range(n + 1)] + [
    A(a1 - (a1 - a0) * i / n, ri) for i in range(n + 1)
]
P.part(
    "jog_collar",
    "Fixed collar round the jog wheel",
    "ring",
    dict(dia=t_(111.1, "F948"), h=f_(5.02, "z 50.0 to 55.02")),
    look=dict(type="bezel"),
    dims=dict(
        top_outer_dia=t_(107.3, "F1357"),
        inner_dia=t_(105.3, "F1356"),
        opening_dia=t_(110.0, "the collar comes up through the panel", 1.0),
        notch_for_arc_deg=t_(42.2, "2 x asin(20 / 55.5)", 0.5),
    ),
    profile=dict(
        kind="ring",
        c="drw",
        src="FRONTD+TOP",
        tol=0.15,
        base="top face",
        solids=[
            dict(
                rz=[[52.65, -2], [55.25, -2], [55.25, 0], [55.15, 2.43], [53.65, 5.02], [52.65, 5.02], [52.65, -2]],
                colour="#161617",
            ),
            dict(xy=sector(-21.1, 21.1, 53.5, 58), h=4.4, at=[0, 0, -1], cut=True),
        ],
    ),
    material="black plastic (part of the inner frame)",
    colour="#161617",
    finish="fine satin",
    maker_part="941443005070P",
    refs=[("TOP", "three circles"), ("FRONTD", "side outline"), ("JOGP", "collar and lit arc"), ("EXPL", "item 1-1")],
    build=["Revolve the ring.", "Cut the front 42 degrees for the lit arc."],
)
P.part(
    "jog_arc",
    "Lit arc in front of the jog wheel",
    "lens",
    dict(w=t_(40.0, "F1351, x 79.97 to 119.97"), d=t_(3.9, "F1358"), h=f_(3.4, "z 53.4")),
    look=dict(type="lens"),
    dims=dict(outer_radius=t_(55.7, "a little outside the collar", 0.2), span_deg=t_(42.0, "from its ends", 0.5)),
    profile=dict(
        kind="curved bar",
        c="drw",
        src="TOP+FRONTD",
        tol=0.2,
        base="top face",
        solids=[dict(xy=sector(-21.0, 21.0, 53.55, 55.7), h=3.4, colour="#9aa9ba", glow=0.25)],
    ),
    material="milky plastic",
    colour="#9aa9ba",
    finish="satin, blue-grey when off",
    light=dict(colour="#4f8dff blue for deck A and B, #ff4f5a red for deck C and D", where="whole bar"),
    maker_part="941443005070P",
    refs=[
        ("TOP", "ends and arcs"),
        ("FRONTD", "height"),
        ("JOGP", "lit blue"),
        ("BFRONT", "off"),
        ("EXPL", "item 1-4, jacket cover"),
    ],
    build=["Pull up a ring sector of 42 degrees, 2.1 mm thick, 3.4 mm high."],
)
SLOPE = [[51.44, 5.85], [47.3, 11.7], [46.1, 13.5], [45.8, 14.57], [45.3, 14.95], [44.9, 15.02]]
FL = [
    (30.6, 46.25),
    (25.4, 46.71),
    (19.5, 46.87),
    (7.0, 47.15),
    (-2.1, 47.91),
    (-3.7, 48.31),
    (-4.4, 48.82),
    (-3.9, 49.22),
    (-2.2, 49.75),
    (-0.6, 50.11),
    (0.9, 50.5),
    (2.5, 50.89),
    (1.8, 51.05),
    (-0.2, 50.88),
    (-2.2, 50.77),
    (-6.0, 50.5),
    (-10.6, 49.9),
    (-15.0, 49.14),
    (-16.8, 48.21),
    (-14.3, 47.15),
    (-8.5, 46.47),
    (-2.5, 46.16),
    (6.0, 46.03),
    (14.0, 46.0),
    (22.0, 45.97),
    (31.0, 45.98),
]
fine = [
    q
    for a, b in zip(FL, FL[1:])
    for q in [
        ((a[0] * (n - i) + b[0] * i) / n, (a[1] * (n - i) + b[1] * i) / n)
        for n in [max(1, int(abs(b[0] - a[0]) // 3) + 1)]
        for i in range(n)
    ]
] + [FL[-1]]
P.part(
    "jog_wheel",
    "Jog wheel",
    "jog",
    dict(dia=t_(103.2, "F1343"), h=f_(15.02, "z 65.02"), top_dia=t_(89.8, "rim edge, F962")),
    look=dict(type="jog_wheel", style="jog scalloped", top_finish="satin", top_color="#3a393a", rim_color="#1a1a1b"),
    dims=dict(
        rim_top_edge_dia=t_(91.59, "F965"),
        recess_count=t_(8, "flame-shaped flat recesses, every 45 degrees", 0),
        recess_depth=est(0.45, "flat facet in the leaning rim; shadow edge on the close-up", 0.2),
        dimple_count=t_(16, "eight pairs", 0),
        dimple_dia=t_(3.5, "width along the rim", 0.2),
        dimple_radius=t_(48.77, "distance from the axis"),
        dimple_angles_deg=t_(7.8, "and 17.8, then every 45, counted from the front to the right", 0.3),
        dimple_depth=est(0.6, "round hollow, shading on the close-up", 0.3),
    ),
    profile=dict(
        kind="revolved wheel with cuts",
        c="drw",
        src="FRONTD+TOP",
        tol=0.2,
        base="top face",
        solids=[
            dict(rz=[[44.2, 5.0], [51.6, 5.0], [51.6, 5.33]] + SLOPE + [[44.2, 15.02], [44.2, 5.0]], colour="#1a1a1b"),
            *[dict(xy=[A(a + 45 * k, r) for a, r in fine], h=30, at=[0, 0, 0], cut=True) for k in range(8)],
            dict(
                rz=[[0, 5.0], [51.2, 5.0]]
                + [[r - 0.42, z - 0.28] for r, z in SLOPE[:3]]
                + [[45.45, 14.3], [44.3, 14.6], [0, 14.6]],
                colour="#1b1b1c",
            ),
            *[
                dict(ball=4.6, at=[*A(a + 45 * k, 48.77 + 1.35), r2(9.6 + 0.9 - 2.3 + 0.35)], cut=True)
                for k in range(8)
                for a in (7.8, 17.8)
            ],
        ],
    ),
    material="plastic, black",
    colour="#1a1a1b",
    finish="fine satin; the flat recesses are smoother",
    maker_part="941412004120P",
    motion=dict(kind="rotate", axis="z", range_deg=None, touch_press_mm=None),
    detail=[
        "Leaning rim from 103 mm at the foot to 90 mm at the top.",
        "Eight flame-shaped flat recesses and eight pairs of round dimples, all pointing the same way on both decks.",
        "A gap of about 1 mm between wheel and collar.",
    ],
    refs=[
        ("TOP", "recesses, dimples, circles"),
        ("FRONTD", "side outline"),
        ("JOGP", "rim close up"),
        ("JOGP2", "left wheel"),
        ("BFRONT", "both wheels"),
        ("EXPL", "item 3-1-1"),
    ],
    build=["Revolve the rim.", "Cut the eight recesses 0.45 mm deep.", "Press the dimples.", "Lay the plate on top."],
    unknown=["depth of recesses and dimples"],
)
P.part(
    "jog_plate",
    "Jog wheel top plate",
    "jog",
    dict(dia=t_(89.0, "inside the rim edge", 0.6), h=est(0.5, "thin plate glued on the wheel", 0.2)),
    look=dict(type="jog_plate"),
    dims=dict(
        silver_outer_dia=t_(85.29, "F964"),
        silver_inner_dia=t_(81.0, "F949"),
        ring_lines=t_(13, "fine circles between 81.0 and 85.3", 1),
    ),
    profile=dict(
        kind="flat disc with a silver ring",
        c="drw",
        src="TOP",
        tol=0.2,
        base="0.45 mm below the top of the rim",
        solids=[
            dict(rz=[[0, 0], [44.3, 0], [44.3, 0.45], [0, 0.45]], colour="#1c1c1d"),
            dict(rz=[[0, 0.4], [40.5, 0.4], [40.5, 0.5], [0, 0.5]], colour="#343335"),
            dict(rz=ring(42.65, 40.5, 0.4, 0.5), colour="#c9cace", metal=True),
        ],
    ),
    material="plastic sheet with metal ring print (est)",
    colour="#343335",
    finish="dark grey grain in the middle, bright silver ring turned with fine grooves, black edge",
    refs=[
        ("TOP", "circles"),
        ("JOGP", "silver ring close up"),
        ("BBOOTH", "grain and ring"),
        ("BFRONT", "whole plate"),
        ("EXPL", "item 3-1-2, wheel plate"),
    ],
    build=["Flat disc; middle with a fine grain bump, ring with circular grooves and high gloss."],
    unknown=["whether the ring is metal or print"],
)

# ---- 5. knobs --------------------------------------------------------------------------------------------------------------------
turn = dict(kind="rotate", axis="z", range_deg=t_(300, "dots from -120 to +120 degrees and the end words below them", 20))


def knob(id, name, flange, bot, top, h, colour, body, rib, refs, cap=None, flutes=12, groove=1.1, front=False, z0=1.1, **kw):
    """moulded knob: flange, fluted body with a leaning side, round shoulder, white rib over the side and the top"""
    s = -1 if front else -1
    f1 = z0 + 1.5
    side = [
        [bot / 2, f1],
        [top / 2, h - 1.8],
        [top / 2 - 0.35, h - 0.9],
        [top / 2 - 1.1, h - 0.25],
        [top / 2 - 1.9, h - 0.05],
        [0, h],
    ]
    neck, cap_d = kw.pop("neck", 7.36), 7.3 if front else 7.7
    if cap:
        kw["dims"] = dict(
            kw.get("dims") or {},
            white_disc_dia=photo(cap_d, "BFRONT", "white disc against the body on two photos, the dark rim stays free", 0.6),
        )
    sol = [
        dict(
            rz=[
                [0, -1.5],
                [neck / 2, -1.5],
                [neck / 2, z0],
                [flange / 2, z0],
                [flange / 2, f1 - 0.2],
                [flange / 2 - 0.2, f1],
                [bot / 2, f1],
            ]
            + side[1:],
            colour=colour,
        )
    ]
    sol += [
        dict(
            cyl=[groove, h - f1 - 2.0],
            at=[
                r2((bot / 2 + 0.22) * math.sin(2 * math.pi * (k + 0.5) / flutes)),
                r2((bot / 2 + 0.22) * math.cos(2 * math.pi * (k + 0.5) / flutes)),
                f1 + 0.4,
            ],
            cut=True,
        )
        for k in range(flutes)
    ]
    if cap:
        sol += [
            dict(
                rz=[[0, h - 0.9], [cap_d / 2, h - 0.9], [cap_d / 2, h - 0.12], [cap_d / 2 - 0.3, h + 0.02], [0, h + 0.05]],
                colour=cap,
            )
        ]
    w, ln, up = rib
    sol += [
        dict(
            side=[
                [s * (bot / 2 + 0.25), f1 + 0.1],
                [s * (top / 2 + 0.25), h - 1.7],
                [s * (top / 2 - 0.3), h - 0.3],
                [s * (top / 2 - 1.3), h + up],
                [s * (top / 2 - ln), h + up],
                [s * (top / 2 - ln), h - 0.6],
                [s * (top / 2 - 1.3), h - 1.2],
                [s * (bot / 2 - 0.8), f1 + 0.1],
            ],
            w=w,
            colour="#f2f2ee",
        )
    ]
    P.part(
        id,
        name,
        "knob",
        dict(dia=flange, h=body),
        look=dict(type="knob", style=kw.pop("style", "pointer")),
        dims=dict(
            body_bottom_dia=bot,
            body_top_dia=top,
            flange_z0=f_(z0, "underside of the flange"),
            flange_h=f_(1.5, "flange"),
            pointer_w=t_(w, "white rib", 0.1),
            pointer_l_on_top=t_(ln, "white rib on the top", 0.3),
            flute_count=t_(flutes, "grooves counted", 0),
            flute_w=t_(groove, "groove", 0.3),
            **({} if front else dict(opening_dia=est(8.0, "hole under the flange", 0.6))),
            **kw.pop("dims", {}),
        ),
        profile=dict(
            kind="revolve with flutes and a rib",
            c="drw",
            src="FRONTD+TOP",
            tol=0.2,
            base="top face" if not front else "front wall",
            solids=sol,
        ),
        material="plastic with a soft matt skin",
        colour=colour,
        finish=kw.pop("finish", "matt; white rib"),
        motion=turn if not front else dict(turn, axis="y"),
        mount="push fit on a D-shaped 6 mm shaft (est)",
        refs=refs,
        build=[
            "Revolve the outline.",
            "Cut the grooves from the flange to just under the shoulder.",
            "White rib 1 mm wide up the side and over the shoulder.",
        ]
        + ([f"White disc {cap_d} mm wide let into the end, with a dark rim round it."] if cap else []),
        unknown=["shaft bore"],
        **kw,
    )


BK, GR = "#222224", "#5d5f66"
kr = lambda extra: [("TOP", "plan"), ("FRONTD", "side outline"), ("REARD", "side outline from behind")] + extra
HK = f_(21.21, "z 71.21 with its rib")
t136, b1096, b1048 = f_(13.6, "flange"), f_(10.96, "body at the flange"), f_(10.48, "body under the shoulder")
knob(
    "knob_black",
    "Knob, black (EFX, HI, MID, LOW)",
    t136,
    b1096,
    b1048,
    21.0,
    BK,
    HK,
    (1.0, 4.4, 0.21),
    kr([("BPL", "HI knob close up"), ("MIXP", "twelve tone knobs"), ("EXPL", "item 19, twenty pieces")]),
    maker_part="412510031005P",
)
knob(
    "knob_level",
    "Knob, grey with white top (channel LEVEL)",
    t136,
    b1096,
    b1048,
    21.0,
    GR,
    HK,
    (1.0, 4.4, 0.21),
    kr([("BPL", "two close up"), ("MIXP", "four from above"), ("EXPL", "item 16, four pieces")]),
    cap="#f4f4f0",
    maker_part="941412005090P",
)
knob(
    "knob_grey",
    "Knob, grey (MIC 1, MIC 2, PHONES, BOOTH LEVEL)",
    t136,
    b1096,
    b1048,
    21.0,
    GR,
    HK,
    (1.0, 4.4, 0.21),
    kr([("BEQ", "PHONES close up"), ("BBOOTH", "BOOTH LEVEL close up"), ("EXPL", "item 20, four pieces")]),
    maker_part="941412005100P",
)
knob(
    "knob_master",
    "Knob, large (MASTER)",
    f_(16.6, "flange"),
    f_(13.92, "body at the flange"),
    f_(12.3, "body under the shoulder: 13.0 at 13.1 mm, 11.35 at 19.5 mm", 0.3),
    21.1,
    BK,
    f_(21.5, "with its rib"),
    (1.2, 5.6, 0.35),
    kr([("BSIDE", "from the right"), ("BPR", "from above"), ("EXPL", "item 18, one piece")]),
    flutes=12,
    groove=1.4,
    maker_part="941412000870P",
)
knob(
    "knob_small",
    "Knob, narrow, black (PARAM is wider: PAN, BOOTH HI and LOW)",
    t_(11.6, "F821"),
    t_(9.85, "F876"),
    f_(9.3, "body under the shoulder"),
    21.0,
    BK,
    HK,
    (1.0, 3.4, 0.21),
    kr([("BBOOTH", "HI and LOW close up"), ("BEQ", "PAN close up"), ("EXPL", "item 12, five pieces")]),
    groove=1.0,
    maker_part="00D9587012907",
    dims=dict(hole_dia=t_(14.0, "ring in the panel round the knob, F623")),
)
sm = [
    ("TOP", "stands 17.7 mm out of the wall"),
    ("FRONTD", "front view with grooves"),
    ("BEQ", "three close up"),
    ("BFRONT", "all eight"),
    ("EXPL", "item 15, eight pieces"),
]
knob(
    "knob_front",
    "Front knob, black with white top",
    t_(11.6, "F821 type, x 48.7 to 60.3"),
    t_(9.85, "at the flange"),
    t_(9.17, "at the end"),
    17.45,
    "#1c1c1e",
    t_(17.65, "y 255.05 to 272.7"),
    (1.0, 3.4, 0.2),
    sm,
    cap="#f6f6f2",
    front=True,
    neck=5.0,
    z0=1.45,
    maker_part="00D9587045709",
    dims=dict(ring_dia=f_(14.0, "ring round the knob in the front view"), wall_hole_dia=est(7.0, "hidden by the flange", 1.0)),
    style="pointer white top",
    finish="matt black, white top disc and white rib",
)

BLADE = [
    [-6.1, 0],
    [6.1, 0],
    [5.95, 6.0],
    [5.0, 8.3],
    [3.9, 10.8],
    [2.95, 13.8],
    [2.6, 16.0],
    [2.4, 18.1],
    [2.3, 22],
    [-2.3, 22],
    [-2.4, 18.1],
    [-2.6, 16.0],
    [-2.95, 13.8],
    [-3.9, 10.8],
    [-5.0, 8.3],
    [-5.95, 6.0],
]
P.part(
    "knob_selector",
    "Selector knob (input and ASSIGN)",
    "knob",
    dict(dia=f_(13.6, "flange", 0.2), h=f_(21.0, "top of the blade")),
    look=dict(type="rotary_switch", style="blade pointer"),
    dims=dict(
        body_dia=t_(12.2, "F2488"),
        blade_w_top=t_(4.8, "between the two hollow sides", 0.3),
        blade_l=t_(11.4, "whole width of the body at the top", 0.4),
        pointer_w=t_(1.0, "white mark", 0.1),
        pointer_l=t_(2.8, "white mark on the top", 0.3),
        opening_dia=est(8.0, "hidden under the knob", 0.6),
    ),
    profile=dict(
        kind="round body cut to a blade by two hollows",
        c="drw",
        src="FRONTD+REARD+TOP",
        tol=0.3,
        base="top face",
        solids=[
            dict(
                rz=[[0, 1.1], [6.1, 1.1], [5.95, 6.0], [5.75, 14], [5.45, 18.6], [4.9, 19.9], [3.6, 20.7], [0, 21.0]],
                within=dict(pts=BLADE, d=20),
                colour="#1e1e20",
            ),
            dict(rz=[[0, -1.5], [3.7, -1.5], [3.7, 0.7], [6.8, 0.7], [6.8, 1.4], [6.4, 1.6], [0, 1.6]], colour="#1e1e20"),
            dict(
                side=[
                    [-5.75, 16.6],
                    [-5.62, 18.6],
                    [-4.95, 20.15],
                    [-3.7, 20.95],
                    [-2.6, 21.1],
                    [-2.6, 20.0],
                    [-4.6, 19.0],
                    [-5.0, 16.6],
                ],
                w=1.0,
                colour="#f4f4f0",
            ),
        ],
    ),
    material="plastic with a soft matt skin",
    colour="#1e1e20",
    finish="satin black, short white mark over the end of the blade",
    maker_part="941412005110P",
    motion=dict(
        kind="rotate", axis="z", range_deg=t_(90, "CH1 and CH4: four places 30 degrees apart; CH2 and CH3: two; ASSIGN: five", 2)
    ),
    refs=[
        ("TOP", "plan of five knobs"),
        ("FRONTD", "ASSIGN seen from the side of its blade"),
        ("REARD", "outline of the blade"),
        ("BREAR", "from behind"),
        ("BBOOTH", "ASSIGN close up"),
        ("MIXP", "four selectors"),
        ("EXPL", "item 26, five pieces"),
    ],
    build=["Turn the body.", "Cut two hollow sides from 6 mm up so that a blade 5 mm wide stays.", "White mark over the end."],
    unknown=["how far the hollows reach inward at half height (read off the outline from behind)"],
)
teeth = 24
P.part(
    "encoder",
    "SEL. encoder knob",
    "encoder",
    dict(dia=t_(14.15, "F3848"), h=f_(13.0, "z 63.0")),
    look=dict(type="encoder", style="rubber"),
    dims=dict(
        top_dia=f_(12.66, "at the shoulder"),
        top_flat_dia=t_(9.85, "F3851"),
        groove_count=t_(teeth, "short grooves round the top edge", 2),
        opening_dia=t_(17.0, "the ring fills it", 0.6),
    ),
    profile=dict(
        kind="revolve with grooves",
        c="drw",
        src="FRONTD+TOP",
        tol=0.2,
        base="top face",
        solids=[
            dict(rz=[[0, 0.6], [6.95, 0.6], [6.84, 2.6], [6.33, 12.2], [5.9, 12.75], [4.95, 13.0], [0, 12.85]], colour="#1c1c1e"),
            *[dict(cyl=[0.8, 9.6], at=[*A(360 * (k + 0.5) / teeth, 6.98), 2.6], cut=True) for k in range(teeth)],
        ],
    ),
    material="plastic with a soft skin",
    colour="#1c1c1e",
    finish="matt black",
    maker_part="941412003130P",
    motion=dict(kind="rotate and press", axis="z", range_deg=None),
    refs=[
        ("TOP", "circles and grooves"),
        ("REARD", "side outline"),
        ("MIXP", "from above"),
        ("EXPL", "item 23"),
        ("FUNC", "SEL. knob, press"),
    ],
    build=["Revolve the outline.", "Cut 24 short grooves."],
)
P.part(
    "encoder_ring",
    "Lit ring round the encoder",
    "ring",
    dict(dia=t_(18.5, "F4070"), h=est(0.6, "a little proud of the panel", 0.3)),
    look=dict(type="lens"),
    dims=dict(ring_line_dia=t_(16.9, "F3850"), inner_dia=t_(14.6, "gap round the knob", 0.4)),
    profile=dict(
        kind="ring",
        c="drw",
        src="TOP",
        tol=0.2,
        base="top face",
        solids=[
            dict(
                rz=[[7.3, -1], [8.4, -1], [8.4, 0], [9.25, 0], [9.0, 0.45], [8.45, 0.6], [7.3, 0.6], [7.3, -1]],
                colour="#c9d2dc",
                glow=0.15,
            )
        ],
    ),
    material="milky plastic",
    colour="#c9d2dc",
    finish="satin",
    light=dict(colour="#2f8fff blue", where="whole ring"),
    maker_part="941423004040S",
    refs=[("TOP", "circles"), ("MIXP", "off"), ("FLAT", "lit blue"), ("EXPL", "item 24, jacket ring")],
    build=["Ring with a soft outer edge round the encoder."],
)

# ---- 6. sliders ------------------------------------------------------------------------------------------------------------------
P.part(
    "fader_cap",
    "Fader cap (channels and crossfader)",
    "fader_cap",
    dict(
        cap=dict(
            w=t_(21.8, "x 164.1 to 185.9"),
            d=t_(8.3, "y 188.5 to 196.8"),
            h=f_(16.4, "z 66.4"),
            color="#1b1b1d",
            finish="matt",
            line=True,
            line_color="#f4f4f0",
        )
    ),
    look=dict(type="channel_fader"),
    dims=dict(
        base_above_panel=f_(1.4, "underside"),
        top_w=f_(20.16, "z 65.2"),
        top_d=f_(6.4, "z 65.2, crossfader cap seen from its end"),
        top_edge_r=f_(1.1, "corner"),
        line_w=t_(1.0, "white line"),
    ),
    profile=dict(
        kind="wedge with a white rib over the top and both ends",
        c="drw",
        src="FRONTD+TOP",
        tol=0.15,
        base="top face",
        solids=[
            dict(
                pts=[
                    [-10.9, 1.4],
                    [10.9, 1.4],
                    [10.08, 15.2],
                    [9.75, 16.05],
                    [9.0, 16.4],
                    [-9.0, 16.4],
                    [-9.75, 16.05],
                    [-10.08, 15.2],
                ],
                d=8.4,
                within=dict(
                    side=[
                        [-4.15, 0],
                        [4.15, 0],
                        [3.2, 15.2],
                        [2.85, 16.0],
                        [2.2, 16.5],
                        [-2.2, 16.5],
                        [-2.85, 16.0],
                        [-3.2, 15.2],
                    ],
                    w=30,
                ),
                colour="#1b1b1d",
            ),
            dict(
                pts=[
                    [-10.97, 1.5],
                    [10.97, 1.5],
                    [10.15, 15.2],
                    [9.8, 16.12],
                    [9.05, 16.47],
                    [-9.05, 16.47],
                    [-9.8, 16.12],
                    [-10.15, 15.2],
                ],
                d=1.0,
                colour="#f4f4f0",
            ),
            dict(box=[1.2, 4.0, 3.0], at=[0, 0, -1.5], colour="#0c0c0d"),
        ],
    ),
    material="plastic with a soft matt skin",
    colour="#1b1b1d",
    finish="matt black, white rib",
    maker_part="00D9587013401",
    motion=dict(kind="slide", travel_mm=pub(45, "SPEC")),
    refs=[
        ("TOP", "plan of five caps"),
        ("FRONTD", "front and end outline"),
        ("BSIDE", "caps from the side"),
        ("EXPL", "item 13, five pieces"),
        ("BFRONT", "from the front"),
    ],
    build=["Wedge from 21.8 x 8.3 to 20.2 x 6.4 mm.", "White rib 1 mm wide round it from end to end."],
)
P.part(
    "pitch_cap",
    "Pitch slider cap",
    "fader_cap",
    dict(
        cap=dict(
            w=t_(16.0, "F4749"),
            d=t_(12.5, "F4749"),
            h=f_(14.0, "z 64.0"),
            color="#1b1b1d",
            finish="matt",
            line=True,
            line_color="#f4f4f0",
        )
    ),
    look=dict(type="pitch_fader"),
    dims=dict(
        base_above_panel=f_(1.4, "underside", 0.3),
        top_w=f_(15.2, "at 13.5 mm"),
        step_y=t_(4.2, "double lines at y 86.0 and 94.4, from the middle", 0.2),
        ridge_w=t_(1.2, "white line, y 89.6 to 90.8"),
        step_h=est(9.6, "height where the steep lower wall meets the slope; from the close-up", 1.5),
    ),
    profile=dict(
        kind="roof shape: steep lower walls, two slopes up to a ridge",
        c="drw",
        src="TOP+FRONTD+BPR",
        tol=0.6,
        base="top face",
        solids=[
            dict(
                pts=[[-8.0, 1.4], [8.0, 1.4], [8.0, 3.0], [7.6, 13.5], [7.1, 14.0], [-7.1, 14.0], [-7.6, 13.5], [-8.0, 3.0]],
                d=20,
                within=dict(
                    side=[
                        [-6.25, 0],
                        [6.25, 0],
                        [6.25, 2.2],
                        [4.5, 9.4],
                        [4.1, 9.9],
                        [0.9, 13.8],
                        [0.6, 14.1],
                        [-0.6, 14.1],
                        [-0.9, 13.8],
                        [-4.1, 9.9],
                        [-4.5, 9.4],
                        [-6.25, 2.2],
                    ],
                    w=30,
                ),
                colour="#1b1b1d",
            ),
            dict(
                pts=[[-7.7, 9.0], [7.7, 9.0], [7.66, 13.5], [7.15, 14.07], [-7.15, 14.07], [-7.66, 13.5]], d=1.1, colour="#f4f4f0"
            ),
            dict(box=[4.0, 1.2, 3.0], at=[0, 0, -1.5], colour="#0c0c0d"),
        ],
    ),
    material="plastic with a soft matt skin",
    colour="#1b1b1d",
    finish="matt black, white line on the ridge and down both ends",
    maker_part="941412005080P",
    motion=dict(kind="slide", axis="y", travel_mm=t_(60, "scale y 60.2 to 120.2", 0.5)),
    refs=[
        ("TOP", "plan with its lines"),
        ("FRONTD", "front outline"),
        ("BPR", "close up"),
        ("MIXP", "left cap"),
        ("EXPL", "item 14, two pieces"),
    ],
    build=["Front outline pulled along the depth, cut by the roof outline.", "White line on the ridge."],
    unknown=["side outline: no drawing shows this cap from its end; step height read off the close-up"],
)
P.part(
    "slot_cloth",
    "Dust strip in the slider slot",
    "strip",
    dict(
        w=est(4.6, "wider than the slot, glued under it", 1.0),
        d=t_(68.0, "slot y 56.2 to 124.2", 0.5),
        h=est(0.3, "0.3 mm cloth in the parts list", 0.1),
    ),
    look=dict(type="strip"),
    dims=dict(slit_w=est(0.4, "cut along the middle", 0.3)),
    profile=dict(
        kind="flat strip with a slit",
        c="est",
        src="LIST",
        tol=0.5,
        base="1.6 mm below the top face",
        solids=[dict(xy=rr(4.6, 68, 0.3), holes=[rr(0.4, 62, 0.1)], h=0.3, colour="#141415")],
    ),
    material="felt cloth",
    colour="#141415",
    finish="matt, fibrous",
    maker_part="941443005070P",
    refs=[
        ("BPR", "cloth with its slit"),
        ("BBOOTH", "cloth close up"),
        ("LIST", "items 1-5 (75 x 7 x 0.3) and 1-6 (64 x 7 x 0.3)"),
        ("EXPL", "items 1-5 and 1-6"),
    ],
    build=["Strip of black felt right under the slot with a slit for the stem."],
)

# ---- 7. keys ---------------------------------------------------------------------------------------------------------------------
OFFC, INK = "#94a2b1", "#232a36"
press = dict(kind="press", axis="z", travel_mm=est(0.8, "rubber key on a tact switch", 0.4))
KH = f_(2.0, "z 52.0, keys seen between the jog wheels")


def key(
    id,
    name,
    w,
    d,
    refs,
    r=None,
    light=None,
    colour=OFFC,
    finish="satin, milky blue-grey when off, dark print",
    gap=1.0,
    number=None,
    h=KH,
    outline=None,
    dia=None,
    opening=None,
    material="silicone rubber",
    src="F",
    kind="button",
    style="rect",
    **kw,
):
    r = r or t_(0.5, "corner of the key", 0.1)
    if dia:
        prof = dict(
            kind="cylinder with a rounded edge",
            c="drw",
            src="TOP+FRONTD",
            tol=0.2,
            base="top face",
            rz=[
                [0, -1.5],
                [r2(dia / 2), -1.5],
                [r2(dia / 2), 1.5],
                [r2(dia / 2 - 0.15), 1.85],
                [r2(dia / 2 - 0.5), 2.0],
                [0, 2.0],
            ],
        )
        size, dm = dict(dia=dia, h=h), dict(opening_dia=opening)
    elif outline:
        prof = dict(
            kind="outline pulled up",
            c="drw",
            src="TOP",
            tol=0.15,
            base="top face",
            solids=[dict(xy=outline, h=3.5, at=[0, 0, -1.5], round=0.3, colour=colour)],
        )
        size, dm = dict(w=w, d=d, h=h, corner_r=r), kw.pop("dims")
    else:
        prof = dict(
            kind="rounded box",
            c="drw",
            src="TOP+FRONTD",
            tol=0.2,
            base="top face",
            inset=[[0, -1.5], [0, 1.5], [0.15, 1.85], [0.5, 2.0]],
        )
        size, dm = dict(w=w, d=d, h=h, corner_r=r), dict(
            opening_w=w + gap, opening_d=d + gap, opening_corner_r=t_(1.0, "corner of the opening", 0.1)
        )
    P.part(
        id,
        name,
        kind,
        size,
        dims=dict(dm, edge_r=est(0.5, "soft edge on the close-ups", 0.2)),
        profile=prof,
        look=dict(type="button", style=style, cap_color=colour, **({"light": light.split()[0]} if light else {})),
        material=material,
        colour=colour,
        finish=finish,
        motion=press,
        light=dict(colour=light, where="whole key from below; the print stays dark") if light else None,
        maker_part=number,
        refs=refs,
        build=kw.pop(
            "build", ["Rounded box, 2 mm above the panel, edge rounded about 0.5 mm.", "Opening 0.5 mm wider on every side."]
        ),
        **kw,
    )


AMB, GRN, BLU, RED = "#ffb35a amber", "#d8e86a green", "#6fb0ff blue", "#ff7088 red"
EFXM, MIXM, PLAYM, MICM, CUEM = "941411003870P", "941411003880P", "941411003890P", "941411003900P", "941411003910P"
tk = lambda x, y, w, h=None: sh(T, x, y, w, h)
b = tk(55, 44.68, 17, 6)
key(
    "key_17x6",
    "Key 17 x 6 (EFX.1 to 4, PARAM.1 and 2)",
    b.w,
    b.h,
    [("TOP", "plan"), ("BPR", "EFX keys close up"), ("MIXP", "PARAM keys"), ("EXPL", "items 47 and 48, rubber mats")],
    light=AMB,
    number=EFXM + ", " + MIXM,
)
b = tk(55, 60.68, 17, 7)
key(
    "key_17x7",
    "Key 17 x 7 (DECK CHG., LOOP IN, LOOP OUT, AUTO LOOP)",
    b.w,
    b.h,
    [("TOP", "plan"), ("BPR", "close up"), ("BPL", "left deck"), ("EXPL", "item 47, rubber mat")],
    light=AMB,
    number=EFXM,
)
key(
    "key_shift",
    "SHIFT key, white",
    b.w,
    b.h,
    [("TOP", "plan"), ("MIXP", "white key"), ("BFRONT", "white key"), ("EXPL", "item 47, rubber mat")],
    colour="#e9e8e2",
    finish="satin white, dark print, not lit",
    number=EFXM,
)
b = tk(55, 90.18, 17, 9)
key(
    "key_17x9",
    "Hot cue key 17 x 9 (CUE 1 to 4)",
    b.w,
    b.h,
    [("TOP", "plan"), ("BPR", "CUE 2 to 4 close up"), ("BPL", "left deck"), ("EXPL", "item 47, rubber mat")],
    light=AMB,
    number=EFXM,
)
b = tk(93.76, 60.68, 7, 7)
key(
    "key_7x7",
    "Key 7 x 7 (FX ON, MIC ON, DUCKING, ECHO ON, POST, SPLIT CUE)",
    b.w,
    b.h,
    [("TOP", "plan"), ("BPR", "FX ON keys"), ("BEQ", "SPLIT CUE"), ("EXPL", "items 47 and 50, rubber mats")],
    light=AMB,
    number=EFXM + ", " + MICM,
)
b = tk(172, 152.18, 15, 6)
key(
    "key_15x6",
    "Channel CUE key 15 x 6",
    b.w,
    b.h,
    [("TOP", "plan"), ("MIXP", "four keys"), ("BFRONT", "from the front"), ("EXPL", "item 51, two rubber mats")],
    light=AMB,
    number=CUEM,
)
key(
    "key_cfmode",
    "CF MODE key, black",
    b.w,
    b.h,
    [("TOP", "plan"), ("MIXP", "black key with white words"), ("EXPL", "item 48, rubber mat")],
    colour="#18181a",
    finish="satin black, white print",
    number=MIXM,
)
b = tk(87, 240.67, 21, 14)
key(
    "key_play",
    "CUE and PLAY key 21 x 14",
    b.w,
    b.h,
    [("TOP", "plan"), ("JOGP", "PLAY close up"), ("BFRONT", "off"), ("EXPL", "item 49, two rubber mats")],
    light="#f2f5a0 pale yellow-green",
    number=PLAYM,
    finish="satin, milky blue-grey when off, dark print; lit: CUE red, PLAY green",
)
b = tk(122.51, 60.68, 7)
key(
    "key_lock",
    "KEY LOCK key, round",
    None,
    None,
    [("TOP", "plan"), ("BPR", "close up"), ("BPL", "left deck"), ("EXPL", "item 47, rubber mat")],
    dia=b.w,
    opening=t_(8.0, "opening"),
    light=AMB,
    number=EFXM,
    style="round_icon",
    build=["Low cylinder with a soft edge in an 8 mm opening."],
)
key(
    "key_sync",
    "SYNC key, round",
    None,
    None,
    [("TOP", "plan"), ("JOGP", "close up"), ("BFRONT", "off"), ("EXPL", "item 49, rubber mats")],
    dia=t_(6.56, "circle at 145.0, 222.7"),
    opening=t_(8.0, "opening"),
    light=BLU,
    number=PLAYM,
    style="round",
    build=["Low cylinder with a soft edge in an 8 mm opening."],
)
key(
    "key_round_black",
    "Small round key, black (SAMP., BROWSE, SAMPLE, EFX, RECORD)",
    None,
    None,
    [("TOP", "plan"), ("BPR", "SAMP. close up"), ("MIXP", "row of four"), ("EXPL", "items 47 and 48, rubber mats")],
    dia=t_(6.56, "circle at 122.5, 106.7"),
    opening=t_(8.0, "opening"),
    colour="#18181a",
    finish="satin black, no print",
    number=EFXM + ", " + MIXM,
    style="round rubber",
    build=["Low cylinder with a soft edge in an 8 mm opening."],
)
own = lambda s, cx, cy: [[r2(x - float(cx)), r2(y - float(cy))] for x, y in (s.pts[:-1] if s.pts[0] == s.pts[-1] else s.pts)]
b = tk(93.76, 76.18, 7, 7)
key(
    "key_half",
    "AUTO LOOP - and + key, half round, black",
    b.w,
    b.h,
    [("TOP", "plan"), ("BPR", "close up"), ("BPL", "+ key"), ("EXPL", "item 47, rubber mat")],
    outline=own(b, b.x, b.y),
    dims=dict(
        opening_w=t_(8.0, "opening"),
        opening_d=t_(8.0, "opening"),
        opening_corner_r=t_(2.9, "opening, mean of its round and square end", 0.6),
        round_r=t_(3.5, "round end"),
    ),
    colour="#18181a",
    finish="satin black, white print",
    number=EFXM,
    build=["Pull up the half-round outline.", "The opening has the same shape, 0.5 mm wider; round end away from AUTO LOOP."],
)
b = tk(48.51, 240.67, 8, 8)
key(
    "key_bend",
    "Bend key, half round, black (left and right pairs)",
    b.w,
    b.h,
    [("TOP", "plan"), ("JOGP", "pair close up"), ("BEQ", "left pair close up"), ("EXPL", "item 49, rubber mats")],
    outline=own(b, b.x, b.y),
    dims=dict(round_r=t_(4.0, "round end")),
    colour="#18181a",
    finish="satin black, white print",
    number=PLAYM,
    build=["Pull up the half-round outline.", "Two of them stand in one sunk stadium field; round ends outward."],
)
P.part(
    "bend_field",
    "Sunk field round a pair of bend keys",
    "bezel",
    dict(w=t_(27.0, "F649"), d=t_(14.0, "F649"), h=est(0.3, "floor under the panel edge", 0.2)),
    look=dict(type="bezel"),
    dims=dict(
        corner_r=t_(7.0, "half circle ends"),
        floor_below_top=photo(1.0, "JOGP", "dark step round the field", 0.4),
        opening_w=t_(27.0, "F649"),
        opening_d=t_(14.0, "F649"),
        opening_corner_r=t_(6.98, "half circle ends"),
    ),
    profile=dict(
        kind="stadium plate",
        c="drw",
        src="TOP",
        tol=0.3,
        base="1.3 mm below the top face",
        solids=[
            dict(
                xy=rr(27.4, 14.4, 7.19),
                holes=[[[r2(x + dx), y] for x, y in rr(8.8, 8.8, 2.0)] for dx in (-6.5, 6.5)],
                h=0.3,
                colour="#141416",
            )
        ],
    ),
    material="black plastic (part of the inner frame)",
    colour="#141416",
    finish="satin",
    maker_part="941443005070P",
    refs=[("TOP", "stadium with two openings"), ("JOGP", "close up"), ("BFRONT", "four fields"), ("EXPL", "item 1-1")],
    build=["Stadium opening 27 x 14 mm in the panel, floor about 1 mm lower."],
    unknown=["depth of the field"],
)
LOADS = dict(load_a=("F4075", "F4074"), back=("F4071", "F3847"))
for id, name in (("load_a", "LOAD A key (LOAD B is its mirror image)"), ("back", "BACK key (FWD is its mirror image)")):
    i, o = T[LOADS[id][0]], T[LOADS[id][1]]
    key(
        "key_" + id,
        name,
        i.w,
        i.h,
        [("TOP", "plan"), ("MIXP", "four keys round the encoder"), ("BFRONT", "from the front"), ("EXPL", "item 48, rubber mat")],
        outline=own(i, i.x, i.y),
        dims=dict(arc_r=t_(15.6, "hollow side, round the encoder", 0.3), opening_gap=t_(0.5, "gap round the key")),
        colour="#18181a",
        finish="satin black, white print",
        number=MIXM,
        build=["Pull up the outline from the profile.", "Opening of the same shape, 0.5 mm wider."],
    )

# ---- 8. lights and small top pieces ---------------------------------------------------------------------------------------------
P.part(
    "meter_window",
    "Level meter window",
    "lens",
    dict(w=t_(5.2, "F2155"), d=t_(61.3, "F2155"), h=est(0.3, "nearly flush", 0.2)),
    look=dict(type="led_meter", style="window"),
    dims=dict(
        opening_w=t_(5.2, "F2155"),
        opening_d=t_(61.3, "F2155"),
        opening_corner_r=t_(1.0, "F2155"),
        led_w=t_(2.17, "cell", 0.1),
        led_d=t_(4.4, "cell", 0.1),
        led_pitch=t_(6.0, "cell pitch"),
        leds_below_window_top=est(0.05, "lenses end in the plane of the frame", 0.2),
    ),
    profile=dict(
        kind="flat frame",
        c="drw",
        src="TOP",
        tol=0.2,
        base="top face",
        solids=[dict(xy=rr(5.1, 61.2, 1.0), h=1.3, at=[0, 0, -1.0], colour="#0e0e10")],
    ),
    material="black plastic with ten clear lenses",
    colour="#0e0e10",
    finish="satin black",
    light=dict(colour="red, then orange, yellow, green toward the player", count=10),
    maker_part="941443005070P",
    refs=[
        ("TOP", "window and ten cells"),
        ("FLAT", "lit"),
        ("BFRONT", "off, cells dark"),
        ("EXPL", "item 1-2, twenty LED lenses"),
    ],
    build=["Long rounded window with ten small lenses 2.2 x 4.4 mm."],
    unknown=["height against the panel"],
)
P.part(
    "led_lens",
    "Small status light",
    "led",
    dict(dia=t_(2.1, "circle beside CF MODE and SAMP.", 0.2), h=est(0.2, "domed lens, nearly flush", 0.2)),
    look=dict(type="led"),
    dims=dict(opening_dia=t_(2.3, "hole", 0.3)),
    profile=dict(
        kind="small dome",
        c="drw",
        src="TOP",
        tol=0.2,
        base="top face",
        rz=[[0, -1.2], [1.05, -1.2], [1.05, -0.3], [0.7, 0.05], [0, 0.2]],
    ),
    material="milky plastic",
    colour="#8f8b80",
    finish="satin",
    light=dict(colour="#ffd54a amber or #dff26a green", where="dot"),
    maker_part="941443005070P",
    refs=[
        ("TOP", "four places"),
        ("BPR", "SAMP. light close up"),
        ("MIXP", "CF MODE lights"),
        ("EXPL", "item 1-3, four LED lenses"),
    ],
    build=["2 mm lens in a hole."],
)


def slide(id, name, w, hgt, slotw, sloth, h, refs, src, frame, **kw):
    P.part(
        id,
        name,
        "switch",
        dict(w=w, **{"d" if src == "TOP" else "hgt": hgt}, h=h),
        look=dict(type="switch", style="slide"),
        dims=dict(
            slot_w=slotw,
            slot_h=sloth,
            lever_w=kw.pop("lever", drw(2.9, "FRONTD", "ribbed lever", 0.2)),
            lever_out=h,
            rib_count=drw(6, "FRONTD", "ribs", 1),
            **kw.pop("dims", {}),
        ),
        profile=dict(
            kind="frame with a slot and a ribbed lever",
            c="drw",
            src=src,
            tol=0.3,
            base="wall",
            solids=[
                dict(xy=rr(float(w), float(hgt), 1.0), holes=[rr(float(slotw), float(sloth), 0.2)], h=0.25, colour="#111113"),
                dict(xy=rr(float(slotw) + 0.4, float(sloth) + 0.4, 0.1), h=0.05, colour="#030303"),
                dict(
                    box=[2.9, float(sloth) - 0.4, float(h)],
                    r=0.2,
                    bevel=0.2,
                    at=[(float(slotw) / 2 - 1.75) if frame is None else frame, 0, 0],
                    colour="#232325",
                ),
                *[
                    dict(
                        box=[0.25, float(sloth) - 0.2, 0.6],
                        at=[((float(slotw) / 2 - 1.75) if frame is None else frame) + d, 0, float(h) - 0.3],
                        cut=True,
                    )
                    for d in (-0.9, -0.3, 0.3, 0.9)
                ],
            ],
        ),
        material="black plastic",
        colour="#1a1a1c",
        finish="satin",
        refs=refs,
        build=["Flat frame in the wall, dark slot, ribbed lever at one end."],
        motion=dict(kind="slide", axis="x", travel_mm=kw.pop("travel", drw(3.8, "FRONTD", "slot minus lever", 0.5))),
        **kw,
    )


F_SW = [
    ("FRONTD", "front view"),
    ("BFRONT", "four switches"),
    ("TOP", "lever stands about 1 mm out"),
    ("EXPL", "front board with its switches"),
]
slide(
    "switch_front",
    "Channel A / THRU / B slide switch",
    f_(12.0, "F2119"),
    f_(6.0, "F2119"),
    f_(7.5, "F2121"),
    f_(4.0, "F2121"),
    t_(1.0, "small step in front of the wall in the top view", 0.3),
    F_SW,
    "FRONTD",
    0.0,
)
slide(
    "switch_standby",
    "STANDBY MODE slide switch",
    f_(10.0, "F1759"),
    f_(6.0, "F1759"),
    f_(5.5, "slot", 0.3),
    f_(4.0, "slot"),
    t_(1.0, "small step in front of the wall in the top view", 0.3),
    F_SW,
    "FRONTD",
    None,
)
slide(
    "switch_rear",
    "Rear slide switch",
    r_(10.0, "frame"),
    r_(6.0, "frame"),
    r_(5.5, "slot", 0.2),
    r_(4.0, "slot"),
    t_(0.5, "small step behind the wall in the top view", 0.3),
    [
        ("REARD", "six switches"),
        ("BREAR", "STEREO / MONO close up"),
        ("TOP", "lever stands about 0.5 mm out"),
        ("EXPL", "rear board"),
    ],
    "REARD",
    None,
)
slide(
    "switch_meter",
    "Meter source slide switch (CH2/3, CH1/4, MASTER)",
    t_(12.0, "F289"),
    t_(7.0, "F289"),
    t_(8.0, "F294"),
    t_(4.0, "F294"),
    est(1.0, "as the front switches; a small lever on the front photo", 0.5),
    [("TOP", "opening, slot and lever"), ("MIXP", "from above"), ("BFRONT", "from the front"), ("FUNC", "meter switch")],
    "TOP",
    None,
    dims=dict(opening_w=t_(13.0, "F3844"), opening_d=t_(8.0, "F3844"), opening_corner_r=t_(1.5, "F3844")),
)

# ---- 9. sockets and wall pieces --------------------------------------------------------------------------------------------------
hexa = lambda af: [
    [r2(af / math.sqrt(3) * math.cos(math.radians(60 * k))), r2(af / math.sqrt(3) * math.sin(math.radians(60 * k)))]
    for k in range(6)
]
NI, GOLD = "#b9b4a8", "#c98d3f"


def trs(id, name, out, src, refs, black=False, **kw):
    P.part(
        id,
        name,
        "socket",
        dict(dia=drw(18.0, src, "washer"), protrude=out),
        look=dict(type="socket", style="jack_6_35 hex"),
        dims=dict(
            nut_af=drw(14.0, src, "six-sided nut, flat to flat (16.1 over the corners)", 0.2),
            nut_out=t_(3.15, "nut and washer", 0.2),
            barrel_dia=t_(10.4, "barrel", 0.2),
            end_ring_dia=photo(9.6, "BEQ", "bright ring at the end", 0.4),
            hole_dia=drw(6.6, src, "hole", 0.3),
        ),
        profile=dict(
            kind="washer, nut, barrel with a hole",
            c="drw",
            src=src,
            tol=0.2,
            base="wall",
            solids=[
                dict(rz=[[0, 0], [9.0, 0], [9.0, 0.5], [0, 0.5]], colour=NI, metal=True),
                dict(xy=hexa(14.0), h=2.65, at=[0, 0, 0.5], colour=NI, metal=True),
                dict(
                    rz=[[0, 3.1], [5.2, 3.1], [5.2, float(out) - 0.9], [4.85, float(out) - 0.5], [0, float(out) - 0.5]],
                    colour="#101011",
                ),
                dict(
                    rz=[
                        [0, float(out) - 0.6],
                        [4.8, float(out) - 0.6],
                        [4.8, float(out) - 0.2],
                        [4.5, float(out)],
                        [0, float(out)],
                    ],
                    colour="#cfcdc8",
                    metal=True,
                ),
                dict(cyl=[6.6, 12], at=[0, 0, 0.6], cut=True),
                dict(rz=[[0, 0.55], [3.29, 0.55], [3.29, 0.7], [0, 0.7]], colour="#050505"),
            ],
        ),
        material="nickel plated washer and nut, black plastic barrel with a bright end ring",
        colour=NI,
        finish="polished nickel, black",
        standard="jack-6.35-panel",
        refs=refs,
        build=[
            "Round washer 18 mm, six-sided nut 14 mm across flats (each nut is turned to its own angle on the photos), chamfered corners, black barrel, bright ring at its end, 6.6 mm hole."
        ],
        unknown=["contacts inside"],
        **kw,
    )


trs(
    "jack_phones",
    "PHONES jack 6.35 mm",
    t_(8.65, "y 255.05 to 263.7"),
    "FRONTD",
    [("FRONTD", "front view"), ("TOP", "side view"), ("BEQ", "close up"), ("BFRONT", "from the front")],
)
trs(
    "jack_rear",
    "Rear jack 6.35 mm (MIC2, BOOTH/SEND)",
    t_(7.95, "stands behind the rear wall, F-shapes at x 52, 272, 291", 0.15),
    "REARD",
    [
        ("REARD", "rear view"),
        ("TOP", "side view"),
        ("BREAR", "BOOTH/SEND pair close up"),
        ("AFR1", "MIC2 from above"),
        ("AFR2", "pair from above"),
    ],
)
P.part(
    "combo",
    "MIC1 combo socket (XLR and 6.35 mm)",
    "socket",
    dict(dia=r_(24.0, "outer circle"), protrude=t_(5.85, "y -5.85")),
    look=dict(type="socket", style="combo"),
    dims=dict(
        front_dia=t_(21.1, "end face in the top view, x 16.0 to 37.1", 0.3),
        hole_dia=r_(20.0, "opening", 0.3),
        core_dia=r_(14.8, "inner core", 0.3),
        flange_w=photo(26, "RFLAT", "square flange behind the screws", 1.0),
    ),
    profile=dict(
        kind="round collar with a sunk core",
        c="drw",
        src="REARD+TOP",
        tol=0.3,
        base="rear wall",
        solids=[
            dict(rz=[[0, 0], [12.0, 0], [12.0, 3.7], [10.55, 5.85], [0, 5.85]], colour="#131314"),
            dict(cyl=[20.0, 9], at=[0, 0, 0.6], cut=True),
            dict(rz=[[0, 0.5], [7.4, 0.5], [7.4, 4.6], [0, 4.6]], colour="#19191b"),
            dict(cyl=[6.6, 9], at=[0, 0, 0.8], cut=True),
            *[dict(cyl=[2.6, 9], at=[dx, dy, 1.0], cut=True) for dx, dy in ((-4.9, 0), (4.9, 0), (0, 4.9))],
            dict(box=[4.2, 1.6, 5.0], at=[0, -10.2, 0.4], colour="#19191b"),
        ],
    ),
    material="black plastic",
    colour="#131314",
    finish="satin black",
    standard="xlr-combo-receptacle",
    refs=[
        ("REARD", "rear view with core, holes and latch"),
        ("TOP", "side view"),
        ("AFR1", "from above"),
        ("MPR2", "owner photo"),
        ("RFLAT", "straight on"),
    ],
    build=[
        "Collar 24 mm with a bevel, opening 20 mm, core 14.8 mm with the round jack hole and three XLR holes.",
        "Release tab above.",
    ],
    unknown=["inner depth"],
)
P.part(
    "xlr_male",
    "MASTER OUT XLR plug socket, three pins",
    "socket",
    dict(dia=r_(24.0, "outer circle"), protrude=t_(1.45, "ring in the top view", 0.2)),
    look=dict(type="socket", style="xlr_male"),
    dims=dict(
        inner_dia=r_(16.8, "opening of the shell", 0.2),
        pin_dia=r_(2.3, "pin circle"),
        pin_offset=r_(4.0, "left, right and below the middle"),
        lip_dia=photo(20.5, "BREAR", "raised lip", 0.8),
        pin_tip_behind_wall=photo(5.0, "BREAR", "six pin tips through the solved camera", 0.6),
        cup_depth=photo(18.0, "BREAR", "foot of the upper pin through the solved camera, from the wall", 2.0),
    ),
    profile=dict(
        kind="round flange with a dark cup and three pins",
        c="drw",
        src="REARD+TOP",
        tol=0.3,
        base="rear wall",
        solids=[
            dict(
                rz=[
                    [12.0, 0],
                    [12.0, 0.7],
                    [10.6, 1.45],
                    [9.7, 1.45],
                    [8.4, 0.2],
                    [8.4, -18.0],
                    [0, -18.0],
                    [0, -18.8],
                    [9.2, -18.8],
                    [9.2, 0],
                    [12.0, 0],
                ],
                colour="#141415",
            ),
            *[
                dict(
                    rz=[[0, -18.1], [1.15, -18.1], [1.15, -5.8], [0.7, -5.1], [0, -5.0]], at=[dx, dy, 0], colour=GOLD, metal=True
                )
                for dx, dy in ((-4, 0), (4, 0), (0, 4))
            ],
        ],
    ),
    material="black plastic shell, gold-coloured pins",
    colour="#141415",
    finish="satin black",
    standard="xlr-3-male-receptacle",
    refs=[("REARD", "rear view"), ("TOP", "side view"), ("BREAR", "close up"), ("RFLAT", "straight on"), ("AFR2", "from above")],
    build=[
        "Flange ring 24 mm, cup 16.8 mm wide and about 18 mm deep, three gold pins 2.3 mm thick, 4 mm from the middle.",
        "The pins stand on the floor of the cup and end 5 mm behind the wall.",
    ],
    unknown=["key slot and small ribs inside the cup"],
)
for c, col, w in (("white", "#eeeee9", "L"), ("red", "#d3323e", "R")):
    P.part(
        "rca_" + c,
        f"RCA socket, {c} ({w})",
        "socket",
        dict(dia=r_(10.5, "black foot"), protrude=t_(6.4, "y -6.4")),
        look=dict(type="socket", style="rca_" + c),
        dims=dict(
            barrel_dia=r_(8.3, "barrel"),
            insert_dia=r_(6.3, "coloured insert"),
            pin_hole_dia=r_(3.5, "hole", 0.2),
            foot_out=t_(0.6, "black foot", 0.2),
        ),
        profile=dict(
            kind="barrel with an insert",
            c="drw",
            src="REARD+TOP",
            tol=0.2,
            base="rear wall",
            solids=[
                dict(rz=[[1.75, 0.7], [3.18, 0.7], [3.18, 6.15], [2.4, 5.7], [1.75, 5.1], [1.75, 0.7]], colour=col),
                dict(rz=[[0, 0], [5.25, 0], [5.25, 0.5], [4.9, 0.7], [0, 0.7]], colour="#121213"),
                dict(
                    rz=[[3.3, 0.6], [4.15, 0.6], [4.15, 5.5], [4.0, 6.05], [3.75, 6.3], [3.4, 6.4], [3.15, 6.3], [3.3, 0.6]],
                    colour="#c9c7c1",
                    metal=True,
                ),
                dict(rz=[[1.35, 0.7], [1.76, 0.7], [1.76, 5.0], [1.35, 4.9], [1.35, 0.7]], colour="#b5141f"),
                dict(rz=[[0, 0.9], [1.4, 0.9], [1.4, 1.2], [0, 1.2]], colour="#8a1218"),
            ],
        ),
        detail=[
            "The end of the insert is hollow like a dish, about 1 mm deep.",
            "The hole in the middle is dark red inside, in the white and in the red socket.",
            "The end of the barrel is rounded.",
        ],
        material="nickel plated barrel, plastic insert",
        colour="#121213; " + col + " insert; #c9c7c1 barrel",
        finish="bright nickel",
        standard="rca-panel-jack",
        refs=[("REARD", "circles"), ("TOP", "side view"), ("BREAR", "close up"), ("RFLAT", "straight on")],
        build=["Black foot, barrel 8.3 mm, coloured insert, 3.5 mm hole."],
    )
P.part(
    "ground_screw",
    "SIGNAL GND screw",
    "terminal",
    dict(dia=r_(8.0, "head"), protrude=t_(10.84, "y -10.84")),
    look=dict(type="terminal", style="ground"),
    dims=dict(body_dia=t_(7.4, "knurled part", 0.2), slot_w=r_(1.2, "slot", 0.3), knurl_count=est(36, "fine teeth", 8)),
    profile=dict(
        kind="knurled thumb screw with a domed end",
        c="drw",
        src="TOP+REARD",
        tol=0.2,
        base="rear wall",
        solids=[
            dict(
                rz=[[0, 0], [4.0, 0], [4.0, 0.9], [3.7, 1.1], [3.7, 9.2], [3.2, 10.0], [2.0, 10.6], [0, 10.84]],
                colour="#c4c2bc",
                metal=True,
            ),
            dict(box=[9, 1.2, 3], at=[0, 0, 9.4], cut=True),
        ],
    ),
    material="nickel plated steel",
    colour="#c4c2bc",
    finish="bright nickel, knurled side",
    maker_part=None,
    refs=[
        ("TOP", "side view with teeth"),
        ("REARD", "end with its slot"),
        ("AFR1", "from above"),
        ("MPR2", "owner photo"),
        ("EXPL", "item 28, ground pin"),
    ],
    build=["Turn the screw, fine straight knurl on the side, one slot across the end."],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=r_(12.5, "F2321"), hgt=r_(11.0, "F2321"), protrude=t_(0.9, "step in the top view", 0.2)),
    look=dict(type="socket", style="usb_b"),
    dims=dict(
        opening_w_inside=r_(8.6, "opening", 0.3),
        opening_h_inside=r_(7.9, "opening", 0.3),
        tongue_w=r_(5.2, "tongue", 0.3),
        tongue_h=r_(3.0, "tongue", 0.3),
    ),
    profile=dict(
        kind="block with the usual opening",
        c="drw",
        src="REARD",
        tol=0.3,
        base="rear wall",
        solids=[
            dict(box=[12.5, 11.0, 0.9], r=0.3, bevel=0.2, colour="#ece9de"),
            dict(
                xy=[[-4.3, 3.9], [-4.3, -2.2], [-2.7, -4.0], [2.7, -4.0], [4.3, -2.2], [4.3, 3.9]], h=3, at=[0, 0, 0.15], cut=True
            ),
            dict(box=[5.2, 3.0, 0.75], at=[0, 0, 0.1], colour="#f3f1ea"),
        ],
    ),
    material="cream plastic in a metal shell",
    colour="#ece9de",
    finish="satin",
    standard="usb-b-receptacle",
    refs=[("REARD", "block, opening, tongue"), ("BSIDE", "cream socket"), ("MPR", "owner photo"), ("RFLAT", "straight on")],
    build=["Use the shared USB-B socket in a 12.5 x 11 mm opening."],
)
P.part(
    "dc_jack",
    "DC IN socket",
    "socket",
    dict(w=r_(9.2, "F2320"), hgt=r_(11.3, "F2320"), protrude=t_(0.9, "step in the top view", 0.3)),
    look=dict(type="socket", style="dc"),
    dims=dict(hole_dia=r_(6.0, "F3374"), pin_dia=r_(2.0, "F3395")),
    profile=dict(
        kind="block with a round hole and a pin",
        c="drw",
        src="REARD",
        tol=0.3,
        base="rear wall",
        solids=[
            dict(box=[9.2, 11.3, 0.9], r=0.3, bevel=0.2, colour="#121213"),
            dict(cyl=[6.0, 5], at=[0, -1.0, 0.1], cut=True),
            dict(rz=[[0, 0.05], [1.0, 0.05], [1.0, 0.6], [0.6, 0.85], [0, 0.9]], at=[0, -1.0, 0], colour="#d8d6d0", metal=True),
        ],
    ),
    material="black plastic, metal pin",
    colour="#121213",
    finish="satin",
    standard="dc-barrel-jack",
    refs=[("REARD", "block, hole and pin"), ("MPR", "owner photo"), ("RFLAT", "straight on"), ("CONN", "power supply")],
    build=["Block 9.2 x 11.3 mm with a 6 mm hole; the hole sits 1 mm above the middle."],
)
P.part(
    "power_guard",
    "Frame round the POWER button",
    "bezel",
    dict(w=r_(23.0, "F2319"), hgt=r_(18.0, "F2319"), protrude=t_(4.15, "its two side ribs", 0.2)),
    look=dict(type="bezel"),
    dims=dict(
        rib_w=t_(2.3, "side ribs, x 369.6 to 371.9", 0.3),
        plate_out=t_(1.1, "flat part between them", 0.2),
        inner_w=r_(17.0, "opening", 0.3),
        inner_h=r_(13.0, "opening", 0.3),
    ),
    profile=dict(
        kind="flat frame with a rib on each side",
        c="drw",
        src="TOP+REARD",
        tol=0.3,
        base="rear wall",
        solids=[
            dict(xy=rr(23.0, 18.0, 0.75), holes=[rr(17.0, 13.0, 1.2, 6, 0, 0.5)], h=1.1, colour="#121213"),
            *[dict(box=[2.0, 18.0, 4.15], r=0.6, bevel=0.5, at=[s * 10.5, 0, 0], colour="#121213") for s in (1, -1)],
        ],
    ),
    material="black plastic",
    colour="#121213",
    finish="satin",
    maker_part="90M09CW259020",
    refs=[("TOP", "side view"), ("REARD", "frame"), ("BSIDE", "two ribs at an angle"), ("EXPL", "item 11, knob protector")],
    build=["Frame 23 x 18 mm; the left and right edge stand 4 mm out and guard the button."],
)
P.part(
    "power_button",
    "POWER button",
    "button",
    dict(w=r_(16.4, "button", 0.2), hgt=r_(12.4, "button", 0.2), protrude=t_(3.4, "y -3.4", 0.2)),
    look=dict(type="switch", style="push button, latching"),
    dims=dict(corner_r=r_(1.5, "corner", 0.3), gap=r_(0.3, "gap to the frame", 0.2)),
    profile=dict(
        kind="rounded block",
        c="drw",
        src="TOP+REARD",
        tol=0.2,
        base="rear wall",
        solids=[dict(inset=[[0, 0], [0, 2.7], [0.25, 3.2], [0.8, 3.4]], w=16.4, d=12.4, r=1.5, colour="#1b1b1d")],
    ),
    material="black plastic",
    colour="#1b1b1d",
    finish="satin",
    motion=dict(kind="press", axis="y", travel_mm=est(3.0, "latching push switch: on = pressed in", 1.0)),
    maker_part="00D9410057301",
    refs=[("TOP", "side view"), ("REARD", "front of the button"), ("BSIDE", "at an angle"), ("EXPL", "item 10, power knob")],
    build=["Rounded block between the two ribs of the frame."],
)
P.part(
    "cable_clamp",
    "Cable clamp of the DC lead",
    "other",
    dict(
        w=photo(8.6, "BSIDE", "strap, x 410.0 to 418.6", 0.8),
        hgt=photo(17.0, "BSIDE", "z 23.0 to 40.0", 1.0),
        protrude=photo(6.6, "BSIDE", "loop, from its shift against the wall", 1.2),
    ),
    look=dict(type="clip"),
    dims=dict(loop_dia=t_(5.9, "outside of the loop", 0.6), strap_t=t_(1.1, "strap", 0.2)),
    profile=dict(
        kind="strap with a loop at its lower end",
        c="photo",
        src="BSIDE",
        tol=1.0,
        base="rear wall",
        solids=[
            dict(xy=rr(8.6, 13.0, 4.25, 8, 0, -2.0), h=1.1, colour="#e6e8e4"),
            dict(rz=ring(3.3, 2.2, -4.3, 4.3), at=[0, 5.2, 3.3], axis=[1, 0, 0], colour="#e6e8e4"),
        ],
    ),
    material="nylon",
    colour="#e6e8e4",
    finish="milky white, lets a little light through",
    refs=[("BSIDE", "clamp close up"), ("MPR", "owner photo"), ("TOP", "loop from above"), ("EXPL", "item 22, clamp PC-1S")],
    build=[
        "Bend a strap 8.6 mm wide to a loop of about 6.6 mm at its lower end; round upper end with a black screw through both layers."
    ],
    unknown=["exact loop: soft part, shape differs from unit to unit; the manual draws it smaller (6.5 x 12.5 mm)"],
)
P.part(
    "lock_dimple",
    "Small round recess beside the security slot",
    "other",
    dict(dia=photo(3.4, "BSIDE", "dark round spot with a bright point", 0.6), h=est(0.05, "dark spot, sunk in the wall", 0.03)),
    look=dict(type="recess"),
    dims=dict(recess=est(0.8, "head of a countersunk rivet or an empty hole with metal behind", 0.6)),
    profile=dict(
        kind="dark round spot",
        c="photo",
        src="BSIDE",
        tol=0.6,
        base="rear wall",
        solids=[dict(rz=[[0, 0], [1.7, 0], [1.7, 0.03], [0.6, 0.03], [0.6, 0.05], [0, 0.05]], colour="#0b0b0c")],
    ),
    material="hole in the case with a metal plate behind it",
    colour="#0b0b0c",
    finish="dark",
    refs=[("BSIDE", "two beside the padlock sign"), ("RFLAT", "rear picture"), ("MPR", "owner photo")],
    build=["Round recess of 3.4 mm, about 0.8 mm deep."],
    unknown=["whether these are empty holes or flat rivet heads"],
)
P.part(
    "lock_slot",
    "Security slot",
    "socket",
    dict(w=r_(7.3, "slot", 0.2), hgt=r_(3.3, "slot", 0.2), recess=est(4, "usual depth", 1.5), h=est(0.04, "dark opening", 0.02)),
    look=dict(type="socket", style="kensington"),
    dims=dict(corner_r=r_(1.2, "corner", 0.2)),
    profile=dict(
        kind="dark opening",
        c="drw",
        src="REARD",
        tol=0.2,
        base="rear wall",
        solids=[dict(xy=rr(7.3, 3.3, 1.2), h=0.04, colour="#020202")],
    ),
    material="opening in the case",
    colour="#020202",
    finish="dark",
    standard="kensington-slot",
    refs=[("REARD", "slot under the lock sign"), ("BSIDE", "close up"), ("RFLAT", "straight on")],
    build=["Rounded slot cut into the rear wall."],
)
P.part(
    "restart_button",
    "RESTART button",
    "button",
    dict(dia=f_(6.5, "F1758"), protrude=t_(1.0, "small step in front of the wall", 0.3)),
    look=dict(type="button", style="round rubber unlit"),
    dims=dict(hole_dia=f_(7.5, "F1757"), dimple_dia=f_(2.95, "F1729")),
    profile=dict(
        kind="round button with a small dimple",
        c="drw",
        src="FRONTD",
        tol=0.3,
        base="front wall",
        solids=[
            dict(rz=[[0, 0], [3.75, 0], [3.75, 0.03], [0, 0.03]], colour="#030303"),
            dict(rz=[[0, 0], [3.25, 0], [3.25, 0.75], [2.95, 1.0], [1.5, 1.0], [0, 0.6]], colour="#6d6964"),
        ],
    ),
    material="grey plastic",
    colour="#6d6964",
    finish="satin",
    motion=dict(kind="press", axis="y", travel_mm=est(0.4, "tact switch", 0.3)),
    refs=[("FRONTD", "three circles"), ("BFRONT", "beside the red light"), ("FRONT15", "name")],
    build=["Round button in a 7.5 mm hole."],
)
P.part(
    "standby_led",
    "STANDBY light",
    "led",
    dict(
        dia=f_(5.5, "clear ring in a 6 mm hole", 0.4), protrude=t_(1.6, "round lens in front of the wall, x 414.6 to 418.4", 0.3)
    ),
    look=dict(type="led"),
    dims=dict(hole_dia=f_(6.0, "F1728"), lens_dia=f_(3.0, "F1727")),
    profile=dict(
        kind="3 mm LED in a hole",
        c="drw",
        src="FRONTD+TOP",
        tol=0.3,
        base="front wall",
        solids=[
            dict(rz=[[0, 0], [3.0, 0], [3.0, 0.03], [0, 0.03]], colour="#050505"),
            dict(rz=[[0, 0], [1.5, 0], [1.5, 0.4], [1.2, 1.1], [0.7, 1.45], [0, 1.6]], colour="#7a1512", glow=0.1),
        ],
    ),
    material="red LED",
    colour="#7a1512",
    finish="gloss, dark red when off",
    light=dict(colour="#ff2a1a red", where="lens"),
    refs=[("FRONTD", "circles"), ("TOP", "round lens in front of the wall"), ("BFRONT", "red point")],
    build=["3 mm red LED in a 6 mm hole."],
)
P.part(
    "rack_bracket",
    "Rack bracket (in the box)",
    "other",
    dict(
        w=t_(255, "as long as the unit", 3.0),
        d=pub(19.3, "SPEC", "from 444.0 / 2 to 482.6 / 2"),
        h=est(48, "covers the end of the tray", 4),
    ),
    look=dict(type="bracket"),
    dims=dict(
        hole_pitch_x=pub(465.0, "SPEC"),
        slot_y0=pub(38.5, "SPEC"),
        slot_pitch_y=pub(178.0, "SPEC"),
        slot_w=pub(7.1, "SPEC"),
        slot_l=pub(10.3, "SPEC"),
        sheet=pub(2.0, "SPEC"),
    ),
    profile=dict(
        kind="angle of 2 mm sheet",
        c="drw",
        src="SPEC",
        tol=1.0,
        base="its lower edge",
        solids=[
            dict(box=[255, 2.0, 48], at=[0, -8.65, 0], colour="#1a1b1d"),
            dict(
                xy=rr(255, 19.3, 0.5),
                holes=[rr(10.3, 7.1, 3.5, 6, x, 1.5) for x in (-89, 89)],
                h=2.0,
                at=[0, 0, 46],
                colour="#1a1b1d",
            ),
        ],
    ),
    material="steel sheet, painted",
    colour="#1a1b1d",
    finish="satin black",
    maker_part="941404005160P",
    refs=[("RACK", "fitting them in place of the side covers"), ("SPEC", "rack drawing with sizes"), ("SHOP", "spare part")],
    build=["Angle of 2 mm sheet; screw it on in place of a side cover."],
    unknown=["height of the upright leg"],
)
P.part(
    "power_supply",
    "External power supply (in the box)",
    "other",
    dict(
        w=est(105, "beside a hand on the photo", 12),
        d=est(45, "beside a hand on the photo", 8),
        h=est(30, "usual desktop supply of 36 W", 6),
    ),
    look=dict(type="box"),
    material="black plastic",
    colour="#17171a",
    finish="fine matt texture",
    refs=[("PSU", "in the hand, with its label"), ("CONN", "in use")],
    build=["Black box with a mains lead and a DC lead; give it no maker name."],
    unknown=["all its sizes"],
)

# ---- 10. side cover: pockets and holes, laid flat with the solved camera (see tools: wall right end) ------------------------------
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "side.py")).read())

# ---- 11. places of the case ------------------------------------------------------------------------------------------------------
P.place("tray", "tray", CX, CY, FOOT)
P.place("top_panel", "top", CX, CY, Hz - 1.2, parent="tray")
P.place("top_skirt", "top_skirt", CX, CY, f_(40.53, "lower edge of the skirt"), parent="top")
P.place("inner_frame", "inner_frame", CX, CY, est(45.6, "just under the panel", 1), parent="tray")
P.place("side_cover", "side_left", t_(10.0, "inner face"), CY, f_(26.0, "middle of z 2.0 to 50.0"), face="left", parent="tray")
P.place("side_cover", "side_right", t_(450.0, "inner face"), CY, f_(26.0, "middle of z 2.0 to 50.0"), face="right", parent="tray")
for n, x, y, tol in (
    ("rear_left", r_(25.06, "rear view"), 19.5, 8),
    ("rear_right", r_(434.75, "rear view"), 34.0, 8),
    ("front_left", f_(32.37, "front view"), 228.0, 6),
    ("front_right", f_(427.9, "front view"), 228.0, 6),
):
    P.place("foot", "foot_" + n, x, ex(y, "guide line of the foot in the exploded view", tol), 0, parent="tray")
for i, (x, y) in enumerate(
    ((14.6, 7.2), (445.2, 7.2), (14.6, 154.7), (445.1, 119.7), (155.1, 134.4), (304.7, 134.4), (14.7, 247.8), (445.0, 247.8))
):
    P.place(
        "screw_top",
        f"screw_top_{i + 1}",
        photo(x, "FLAT", "middle of the bright ring", 0.4),
        photo(y, "FLAT", "middle of the bright ring", 0.4),
        Hz - 0.2,
        face="top",
        parent="top",
    )
for x in FRONT_SCREWS:
    P.place(
        "screw_skirt",
        f"screw_front_{round(x)}",
        photo(x, "BFRONT", "front skirt laid flat with the solved camera", 0.6),
        D,
        photo(SKIRT_Z, "BFRONT", "front skirt laid flat", 0.6),
        face="front",
        parent="top",
    )
for x in REAR_SCREWS:
    P.place(
        "screw_skirt",
        f"screw_rear_{round(x)}",
        photo(x, "RFLAT", "straight rear picture", 0.7),
        0,
        photo(44.7, "RFLAT", "straight rear picture", 0.7),
        face="rear",
        parent="top",
    )

# ---- 12. decks -------------------------------------------------------------------------------------------------------------------
top_of = lambda n, y: t_(n, "drawn", y)
for s, dx, deck, other in (("deck_left", 0.0, "A", "C"), ("deck_right", 260.0, "B", "D")):
    c = lambda x, y, w, h=None: sh(T, x + dx, y, w, h)
    P.place("jog_collar", f"{s}.collar", t_(100.0 + dx, "F948"), t_(173.68, "F948"), Hz, parent="top")
    P.put("jog_wheel", f"{s}.jog", c(100, 173.68, 103.2), s, "Jog wheel", manual_ref="jog wheel")
    P.place(
        "jog_plate",
        f"{s}.jog_plate",
        t_(100.0 + dx, "F949"),
        t_(173.68, "F949"),
        f_(64.6, "in the top of the wheel", 0.2),
        parent=f"{s}.jog",
    )
    P.place(
        "jog_arc",
        f"{s}.arc",
        t_(100.0 + dx, "F1351"),
        t_(173.68, "F1351"),
        Hz,
        parent=f"{s}.collar",
        note=f"lit blue for deck {deck}, red for deck {other}",
    )
    for i in range(4):
        P.put(
            "knob_black",
            f"{s}.efx{i + 1}",
            c(55 + 30 * i, 30.68, 13.6),
            s,
            f"Effect {i + 1}",
            scale=dict(dots=9, r_mm=9.0),
            manual_ref="FX control knobs",
        )
        P.put(
            "key_17x6",
            f"{s}.efx{i + 1}_key",
            c(55 + 30 * i, 44.68, 17, 6),
            s,
            f"EFX.{i + 1}",
            cap_text=f"EFX.{i + 1}",
            light="#ffb35a" if dx == 0 else "#d8e86a",
            manual_ref="EFX.1 to 4",
        )
        P.put(
            "key_17x9",
            f"{s}.cue{i + 1}",
            c((55, 77.51, 100, 122.51)[i], 90.18, 17, 9),
            s,
            f"Hot cue {i + 1}",
            cap_text=f"CUE {i + 1}",
            sublabel=f"SAMP.{i + 1}",
            light="#ffc878" if dx == 0 else "#d8e86a",
            manual_ref="CUE 1 to 4",
        )
    P.put(
        "key_17x7",
        f"{s}.deck_change",
        c(55, 60.68, 17, 7),
        s,
        "Deck change",
        cap_text="DECK CHG.",
        light="#6fb0ff" if dx == 0 else "#ff7088",
        manual_ref="DECK CHG.",
    )
    P.put("key_7x7", f"{s}.fx_on1", c(93.76, 60.68, 7, 7), s, "FX on 1", cap_text="1", group_label="FX ON", light="#ffb35a")
    P.put("key_7x7", f"{s}.fx_on2", c(106.26, 60.68, 7, 7), s, "FX on 2", cap_text="2", group_label="FX ON", light="#a8d88a")
    P.put("key_lock", f"{s}.key_lock", c(122.51, 60.68, 7), s, "Key lock", cap_icon="note", label="KEY LOCK", light="#ffb35a")
    P.put("key_17x7", f"{s}.loop_in", c(55, 76.18, 17, 7), s, "Loop in", cap_text="LOOP IN", light="#ffb35a")
    P.put("key_17x7", f"{s}.loop_out", c(77.51, 76.18, 17, 7), s, "Loop out", cap_text="LOOP OUT", light="#ffb35a")
    P.put("key_half", f"{s}.loop_minus", c(93.76, 76.18, 7, 7), s, "Loop shorter", cap_text="-")
    P.put("key_17x7", f"{s}.auto_loop", c(111.26, 76.18, 17, 7), s, "Auto loop", cap_text="AUTO LOOP", light="#ff7088")
    P.put("key_half", f"{s}.loop_plus", c(128.76, 76.18, 7, 7), s, "Loop longer", cap_text="+", rot_deg=180)
    P.put("key_shift", f"{s}.shift", c(55, 106.68, 17, 7), s, "Shift", cap_text="SHIFT", manual_ref="SHIFT")
    P.put("key_round_black", f"{s}.sampler", c(122.51, 106.68, 6.56), s, "Sampler mode", label="SAMP.")
    P.put(
        "led_lens",
        f"{s}.sampler_led",
        (t_(111.2 + dx, "circle", 0.2), t_(106.7, "circle", 0.2)),
        s,
        "Sampler light",
        light="#ffd54a" if dx == 0 else "#dff26a",
    )
    P.put("key_sync", f"{s}.sync", c(145, 222.67, 6.56), s, "Sync", label="SYNC", sublabel="MASTER", light="#6fb0ff")
    P.put("key_play", f"{s}.cue", c(87, 240.67, 21, 14), s, "Cue", cap_text="CUE", light="#ff7f96")
    P.put("key_play", f"{s}.play", c(113, 240.67, 21, 14), s, "Play / pause", light="#f2f5a0")
    for n, x, turned, lab in (
        ("bend_back", 48.51, 0, "VINYL"),
        ("bend_fwd", 61.51, 180, "BEND"),
        ("pitch_minus", 138.51, 0, "PITCH BEND"),
        ("pitch_plus", 151.51, 180, "PITCH BEND"),
    ):
        P.put(
            "key_bend",
            f"{s}.{n}",
            c(x, 240.67, 8, 8),
            s,
            {
                "bend_back": "Track search and bend back",
                "bend_fwd": "Track search and bend forward",
                "pitch_minus": "Pitch bend down",
                "pitch_plus": "Pitch bend up",
            }[n],
            rot_deg=turned,
            **({"label": lab} if "pitch" not in n else {"group_label": lab}),
        )
    for x, n in ((55.01, "bend"), (145.01, "pitch")):
        P.place("bend_field", f"{s}.field_{n}", t_(x + dx, "F649 type"), t_(240.67, "F649 type"), Hz - 1.3, parent="top")
    P.put(
        "pitch_cap",
        f"{s}.pitch",
        c(145.0, 90.24, 16, 12.5),
        s,
        "Pitch slider",
        slot=dict(x=t_(145.0 + dx, "slot"), y0=t_(56.2, "slot"), y1=t_(124.2, "slot"), w=t_(3.0, "slot", 0.2)),
    )
    P.place("slot_cloth", f"{s}.pitch_cloth", t_(145.0 + dx, "slot"), t_(90.2, "slot"), Hz - 1.6, parent="top")

# ---- 13. mixer -------------------------------------------------------------------------------------------------------------------
for i, (x, rot) in enumerate(((172.02, -45), (195.02, -15), (265.02, -15), (288.02, -45))):
    n = i + 1
    P.put(
        "knob_selector",
        f"mixer.input_{n}",
        sh(T, x, 30.6, 12.2, None, 0.9),
        "mixer",
        f"Input selector, channel {n}",
        rot_deg=t_(rot, "as drawn", 1),
        manual_ref="input selector",
    )
    P.put(
        "knob_level",
        f"mixer.level_{n}",
        sh(T, x, 52.63, 13.6),
        "mixer",
        f"Level, channel {n}",
        label="LEVEL",
        scale=dict(dots=9, r_mm=9.0),
    )
    for k, y in (("hi", 78.65), ("mid", 106.6), ("low", 134.62)):
        P.put(
            "knob_black",
            f"mixer.{k}_{n}",
            sh(T, x, y, 13.6),
            "mixer",
            f"{k.upper()}, channel {n}",
            label=k.upper(),
            scale=dict(dots=9, r_mm=9.0, centre_mark=True),
        )
    P.put(
        "key_15x6",
        f"mixer.cue_{n}",
        sh(T, x, 152.18, 15, 6),
        "mixer",
        f"Headphone cue, channel {n}",
        cap_text="CUE",
        light="#ffc65a",
    )
    fx = (175.01, 205.01, 255.01, 285.0)[i]
    P.put(
        "fader_cap",
        f"mixer.fader_{n}",
        (t_(fx, "cap and slot"), t_(192.67, "as drawn, in the middle")),
        "mixer",
        f"Channel fader {n}",
        slot=dict(x=t_(fx, "slot"), y0=t_(166.17, "slot"), y1=t_(219.17, "slot"), w=t_(2.5, "slot")),
    )
P.put(
    "fader_cap",
    "mixer.crossfader",
    (t_(230.01, "as drawn"), t_(240.67, "as drawn")),
    "mixer",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=t_(240.67, "F2100"), x0=t_(203.51, "F2100"), x1=t_(256.51, "F2100"), w=t_(2.5, "F2100")),
)
for n, x in ((1, 217.51), (2, 242.51)):
    P.put("knob_black", f"mixer.param_{n}", sh(T, x, 49.15, 13.6), "mixer", f"Parameter {n}", scale=dict(dots=9, r_mm=9.0))
    P.put(
        "key_17x6", f"mixer.param_{n}_key", sh(T, x, 65.18, 17, 6), "mixer", f"PARAM.{n}", cap_text=f"PARAM.{n}", light="#ffb35a"
    )
P.put("encoder", "mixer.select", T["F3848"], "mixer", "Browse and select", label="SEL.")
P.place("encoder_ring", "mixer.select_ring", T["F3849"].x, T["F3849"].y, Hz, parent="top")
for id, part, i, words, m in (("load_a", "key_load_a", "F4075", "LOAD A", False), ("back", "key_back", "F4071", "BACK", False)):
    P.put(part, f"mixer.{id}", T[i], "mixer", words, cap_text=words)
for id, part, i, words in (("load_b", "key_load_a", "F4075", "LOAD B"), ("forward", "key_back", "F4071", "FWD")):
    P.place(
        part,
        f"mixer.{id}",
        t_(round(460.05 - float(T[i].x), 2), "mirror image about x 230.0, drawn at x 233.5 to 252.7"),
        T[i].y,
        Hz,
        mirror=True,
        parent="top",
    )
    P.control_of(
        [f"mixer.{id}"],
        f"mixer.{id}_key",
        (t_(round(460.05 - float(T[i].x), 2), "mirror image"), T[i].y),
        "mixer",
        words,
        "button",
        src="TOP",
        w=18.0,
        d=float(T[i].h),
        h=2.0,
        corner_r=0.5,
        style="rubber",
        cap_text=words,
        cap_color="#18181a",
    )
for n, x, lab in (
    ("browse", 211.26, "BROWSE"),
    ("sample", 223.76, "SAMPLE"),
    ("efx", 236.26, "EFX"),
    ("record", 248.76, "RECORD"),
):
    P.put("key_round_black", f"mixer.{n}", sh(T, x, 124.18, 6.56), "mixer", lab.title(), label=lab)
P.put("key_cfmode", "mixer.cf_mode", sh(T, 230.0, 138.68, 15, 6), "mixer", "Crossfader mode", cap_text="CF MODE")
for n, x, l in (("audio", 217.45, "#ffd54a"), ("video", 242.5, "#dff26a")):
    P.put(
        "led_lens",
        f"mixer.cf_{n}",
        (t_(x, "circle", 0.2), t_(138.68, "circle", 0.2)),
        "mixer",
        f"Crossfader light, {n}",
        label=n.upper(),
        light=l,
    )
P.put("switch_meter", "mixer.meter_source", T["F289"], "mixer", "Meter source")
for n, x in ((1, "F2155"), (2, "F2142")):
    P.put(
        "meter_window",
        f"mixer.meter_{n}",
        T[x],
        "mixer",
        f"Level meter {'left' if n == 1 else 'right'}",
        leds=dict(
            count=10,
            pitch=6.0,
            y0=165.67,
            columns=[float(T[x].x)],
            w=2.17,
            d=4.4,
            colors=["#ff5a50", "#ff9a3a", "#ffb03a", "#ffc83a", "#ffd83f", "#f2e04a", "#dfe858", "#cfe85a", "#c2e65a", "#b8e45a"],
            shape="rect",
        ),
    )

# ---- 14. microphone, monitor, master, booth --------------------------------------------------------------------------------------
P.put("knob_grey", "mic.level_1", sh(T, 25.52, 38.67, 13.6), "mic", "MIC 1 level", sublabel="LEVEL", scale=dict(dots=9, r_mm=9.0))
P.put("knob_grey", "mic.level_2", sh(T, 25.52, 65.68, 13.6), "mic", "MIC 2 level", sublabel="LEVEL", scale=dict(dots=9, r_mm=9.0))
for n, x, y, name, txt, l in (
    ("on_1", 19.02, 88.68, "MIC 1 on", "1", "#ff7088"),
    ("on_2", 32.01, 88.68, "MIC 2 on", "2", "#ff7088"),
    ("ducking", 25.52, 103.68, "Ducking", None, "#e6f08a"),
    ("echo_1", 19.02, 118.68, "Echo on MIC 1", "1", "#ff7088"),
    ("echo_2", 32.01, 118.68, "Echo on MIC 2", "2", "#ff7088"),
    ("post", 25.52, 133.68, "Mic post", None, "#ff7088"),
):
    P.put("key_7x7", f"mic.{n}", sh(T, x, y, 7, 7), "mic", name, light=l, **({"cap_text": txt} if txt else {}))
P.put("key_7x7", "monitor.split_cue", sh(T, 25.52, 178.68, 7, 7), "monitor", "Split cue", light="#ffd0a0")
P.put(
    "knob_small",
    "monitor.pan",
    sh(T, 25.52, 204.67, 11.6),
    "monitor",
    "Headphone pan, cue to master",
    sublabel="PAN",
    scale=dict(dots=9, r_mm=9.0),
)
P.put(
    "knob_grey",
    "monitor.phones",
    sh(T, 25.52, 229.67, 13.6),
    "monitor",
    "Headphone level",
    sublabel="PHONES",
    scale=dict(dots=9, r_mm=9.0),
)
P.put(
    "knob_master",
    "master.level",
    sh(T, 434.5, 38.73, 16.6),
    "master",
    "Master level",
    sublabel="LEVEL",
    scale=dict(dots=9, r_mm=10.5),
)
P.put(
    "knob_grey",
    "booth.level",
    sh(T, 434.5, 152.12, 13.6),
    "booth",
    "Booth / send level",
    sublabel="LEVEL",
    scale=dict(dots=9, r_mm=9.0),
)
P.put("knob_small", "booth.hi", sh(T, 434.5, 179.17, 11.6), "booth", "Booth HI", sublabel="HI", scale=dict(dots=9, r_mm=9.0))
P.put("knob_small", "booth.low", sh(T, 434.5, 202.17, 11.6), "booth", "Booth LOW", sublabel="LOW", scale=dict(dots=9, r_mm=9.0))
P.put(
    "knob_selector",
    "booth.assign",
    sh(T, 434.5, 229.67, 12.2, None, 0.9),
    "booth",
    "Booth / send source",
    rot_deg=t_(-60, "as drawn, at CH1", 1),
    sublabel="ASSIGN",
)

# ---- 15. front wall --------------------------------------------------------------------------------------------------------------
P.put(
    "jack_phones",
    "front.phones",
    (f_(28.97, "circle"), f_(15.78, "circle, 0.2 taken off")),
    "front",
    "Headphones",
    face="front",
    label="PHONES",
)
for n, x, name, lab in (
    ("mic1_hi", 54.47, "MIC 1 HI", "HI"),
    ("mic1_mid", 75.47, "MIC 1 MID", "MID"),
    ("mic1_low", 96.47, "MIC 1 LOW", "LOW"),
    ("mic2_hi", 126.47, "MIC 2 HI", "HI"),
    ("mic2_mid", 147.47, "MIC 2 MID", "MID"),
    ("mic2_low", 168.47, "MIC 2 LOW", "LOW"),
    ("echo", 195.97, "Echo", "ECHO"),
    ("contour", 336.95, "Crossfader contour", "CONTOUR"),
):
    P.put(
        "knob_front", f"front.{n}", (f_(x, "circle"), f_(15.53, "circle, 0.2 taken off")), "front", name, face="front", label=lab
    )
for i, x in enumerate((294.45, 315.45, 358.45, 379.45)):
    P.put(
        "switch_front",
        f"front.assign_{i + 1}",
        (f_(x, "frame"), f_(14.03, "frame, 0.2 taken off")),
        "front",
        f"Crossfader assign, channel {i + 1}",
        face="front",
        label="THRU",
        sublabel=f"CH{i + 1}",
    )
P.put(
    "restart_button",
    "front.restart",
    (f_(405.95, "F1758"), f_(13.03, "F1758, 0.2 taken off")),
    "front",
    "Restart",
    face="front",
    label="RESTART",
)
P.put(
    "standby_led",
    "front.standby_led",
    (f_(416.95, "F1728"), f_(13.03, "F1728, 0.2 taken off")),
    "front",
    "Standby light",
    face="front",
    label="STANDBY",
)
P.put(
    "switch_standby",
    "front.standby",
    (f_(429.45, "F1759"), f_(14.03, "F1759, 0.2 taken off")),
    "front",
    "Standby mode",
    face="front",
)

# ---- 16. rear wall ---------------------------------------------------------------------------------------------------------------
P.put("combo", "rear.mic1", (r_(26.57, "circle"), r_(23.58, "circle")), "rear", "MIC 1", face="rear", label="MIC")
P.put("jack_rear", "rear.mic2", (r_(52.07, "circle"), r_(15.83, "circle")), "rear", "MIC 2", face="rear", label="MIC")
P.put(
    "ground_screw", "rear.ground", (r_(62.06, "circle"), r_(33.83, "circle")), "rear", "Signal ground", face="rear", label="GND"
)
for n, x, lab in (
    ("line1", 85.56, "LINE"),
    ("line2", 119.06, "LINE"),
    ("aux1", 133.06, "AUX"),
    ("aux2", 147.06, "AUX"),
    ("rec", 161.06, "REC OUT"),
    ("master_rca", 175.06, "(UNBALANCED)"),
):
    P.put(
        "rca_white",
        f"rear.{n}_l",
        (r_(x, "circle"), r_(29.58, "circle")),
        "rear",
        f"{n.replace('_', ' ')} left",
        face="rear",
        label="L",
        group_label=lab,
    )
    P.put(
        "rca_red",
        f"rear.{n}_r",
        (r_(x, "circle"), r_(15.58, "circle")),
        "rear",
        f"{n.replace('_', ' ')} right",
        face="rear",
        label="R",
        group_label=lab,
    )
P.put("xlr_male", "rear.master_l", R["F2324"], "rear", "Master out left", face="rear", label="L")
P.put("xlr_male", "rear.master_r", R["F2325"], "rear", "Master out right", face="rear", label="R")
P.put("jack_rear", "rear.booth_l", R["F2322"], "rear", "Booth / send out left", face="rear", label="L")
P.put("jack_rear", "rear.booth_r", R["F2323"], "rear", "Booth / send out right", face="rear", label="R")
P.put("usb_b", "rear.usb", R["F2321"], "rear", "USB", face="rear", label="USB")
P.place("power_guard", "rear.power_guard", R["F2319"].x, 0, R["F2319"].y, face="rear", parent="tray")
P.put(
    "power_button",
    "rear.power",
    (R["F2319"].x, r_(15.4, "middle of the button", 0.2)),
    "rear",
    "Power",
    face="rear",
    label="POWER",
)
P.put("dc_jack", "rear.dc", R["F2320"], "rear", "DC 12 V in", face="rear", label="DC IN")
P.put(
    "lock_slot",
    "rear.lock",
    (
        photo(435.0, "BSIDE", "slot on the rear wall laid flat", 0.4),
        photo(24.0, "BSIDE", "8 mm higher than the manual draws it", 0.6),
    ),
    "rear",
    "Security slot",
    face="rear",
)
P.place(
    "cable_clamp",
    "rear.clamp",
    r_(414.47, "strap and screw"),
    0,
    photo(31.5, "BSIDE", "middle of z 23.0 to 40.0", 0.8),
    face="rear",
    parent="tray",
)
for i, (x, z) in enumerate(((442.2, 29.6), (429.7, 30.0))):
    P.place(
        "lock_dimple",
        f"rear.lock_dimple_{i + 1}",
        photo(x, "BSIDE", "rear wall laid flat", 0.5),
        0,
        photo(z, "BSIDE", "rear wall laid flat", 0.6),
        face="rear",
        parent="tray",
    )
for n, x, name in REAR_SWITCHES:
    P.put("switch_rear", f"rear.{n}", (r_(x, "frame"), r_(14.0, "frame", 0.15)), "rear", name, face="rear")
for i, (x, z, src, tol, y) in enumerate(SOCKET_SCREWS):
    P.place(
        "screw_socket",
        f"screw_socket_{i + 1}",
        photo(x, src, "head", tol),
        y,
        photo(z, src, "head", tol),
        face="rear",
        parent="tray",
    )
P.place(
    "rack_bracket",
    "rack_left",
    est(-9.65, "in place of the left side cover", 2),
    CY,
    2.0,
    rot=90,
    shown=False,
    note="in the box; replaces the side cover",
)
P.place(
    "rack_bracket",
    "rack_right",
    est(469.65, "in place of the right side cover", 2),
    CY,
    2.0,
    rot=-90,
    shown=False,
    note="in the box; replaces the side cover",
)
P.place("power_supply", "power_supply", est(560, "beside the unit", 50), est(40, "beside the unit", 50), 0, shown=False)

exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "print.py")).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "words.py")).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "notes.py")).read())
P.flat_file(
    "FLAT",
    "work/flat.json",
    "the maker's picture shows the faders and selectors in other positions than the drawing, and an early print",
)
P.camera_file("HERO", "work/cam-hero.json")
P.camera_file("HERO2", "work/cam-hero2.json")
P.camera_file(
    "BSIDE",
    "work/cam-side.json",
    note="solved from marks read by hand on the top face, the rear wall and the four holes of the side cover",
)
P.camera_file("BFRONT", "work/cam-front.json", note="solved from marks read by hand")
P.camera_file("BREAR", "work/cam-rear.json", note="solved from marks read by hand, nearly all on the rear wall")
for q in P.parts.values():  # shapes carry bare numbers; their source and tolerance stand on the profile
    if q["profile"]:
        q["profile"] = plain(q["profile"])
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
