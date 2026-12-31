"""American Audio VMS4.1 packet. Run: python3 -I packet.py [out folder]   (needs the private raw folder, see sources.json)
Frame: origin = rear left corner of the steel face plate, x right, y toward the player, z above the desk. The rubber bumpers stick out of it.
"""

import os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "american-audio-vms4-1"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
US, EU = "manual/ff738b22-7517-48b5-b80e-1dd5f78e69cd.pdf", "manual/485.pdf"
P.source(
    "TOP",
    US,
    page=1,
    title="VMS4 user manual (US, 7/2010) p.1: top view drawing (same housing and same places as the VMS4.1)",
    tag="drw",
    tol=0.3,
)
P.source("FRONTD", US, page=13, title="VMS4 user manual p.13: front view drawing", tag="drw", tol=0.25)
P.source("REARD", US, page=15, title="VMS4 user manual p.15: rear view drawing", tag="drw", tol=0.25)
P.source("XF", US, page=25, title="VMS4 user manual p.25: changing the crossfader", tag="drw", tol=1)
P.source("TEXT", US, page=9, title="VMS4 user manual p.9 to 16: what each control does")
P.source("SPEC4", US, page=27, title="VMS4 user manual p.27: specifications")
P.source("SPEC", EU, page=51, title="VMS4.1 user instructions (EU) p.51: specifications")
P.source("EU24", EU, page=24, title="VMS4.1 user instructions (EU) p.24: top view of the VMS4.1", tag="drw", tol=0.6)
P.source("FLAT", "audiofanzine_132114.jpg", title="VMS4.1: maker picture from straight above, 1100 px", tag="photo", tol=0.35)
P.source(
    "U1",
    "audiofanzine_american-audio-vms4-1-2741986.jpg",
    title="VMS4.1: used unit, high front view, 4608 px",
    tag="photo",
    tol=0.4,
)
P.source(
    "U2",
    "audiofanzine_american-audio-vms4-1-2741987.jpg",
    title="VMS4.1: used unit, low front view, 4608 px",
    tag="photo",
    tol=0.4,
)
P.source("CASE", "audiofanzine_american-audio-vms4-1-2842380.jpg", title="VMS4.1: used unit from above in its flight case")
P.source(
    "REAR41",
    "digitaldjtips_american-audio-vms-4.1-front.png",
    title="VMS4.1: maker picture of the rear (the file name says front)",
    tag="photo",
    tol=0.8,
)
P.source(
    "FRONT41",
    "adj_a79d7cb8336e39692e19a6537ff7f64caeaaf9fe_VMS743__IMG__002__f6ebb144c594.jpg",
    title="VMS4.1: maker picture, front view",
)
P.source(
    "HERO",
    "digitaldjtips_American-Audio-VMS4.11.jpg",
    title="VMS4 (2010): maker picture, three-quarter view, 1204 px",
    tag="photo",
    tol=0.5,
)
P.source("JOG", "pcdn_VMS4_American_Audio-1501.jpg", title="VMS4 (2010): review photo, right deck, jog wheel and right end")
P.source(
    "CAPPIC", "pcdn_VMS4_American_Audio-1511.jpg", title="VMS4 (2010): review photo, pitch fader cap, knobs and rear right corner"
)
P.source("FPANEL", "pcdn_VMS4_American_Audio-1591.jpg", title="VMS4 (2010): review photo, front panel")
P.source(
    "CORNER", "djworx_vms4_59.jpg", title="VMS4 (2010): review photo, rear right corner: plate screw, plate edge, rubber corner"
)
P.source("UNDER", "djworx_vms4_inno.jpg", title="VMS4 (2010): review photo, underside behind the front edge")
P.source(
    "END",
    "adj_9abb889815e7cc378b4e487b8806cbc363da2296_VMS532__IMG__005__9b499ebd3e1e.jpg",
    title="VMS4 (2010): maker picture with the right end and its small screw",
)
P.source(
    "CABLES",
    "marktplaats_d3afdf05-b9e1-46d5-9dd1-0b9cb1cb3430.jpg",
    title="VMS4 (2010): used unit, power supply, cables and the phono sockets from above",
)
T, F, R = P.drawing("work/top.json", "TOP"), P.drawing("work/front.json", "FRONTD"), P.drawing("work/rear.json", "REARD")
f2 = lambda v: round(float(v), 2)

# ---- 1. body -------------------------------------------------------------------------------------------------------------------
W, D = photo(458.1, "FLAT+TOP", "face plate; the scale comes from the published 482 mm over the rubber bumpers", 0.8), photo(
    296.0, "FLAT+TOP", "face plate, rear edge to front edge", 0.6
)
H, FOOT = drw(48.0, "FRONTD", "desk to the top of the face plate", 0.3), drw(
    8.09, "FRONTD", "desk to the flat bottom of the case", 0.3
)
OUT = photo(11.95, "FLAT+HERO", "how far the rubber bumpers stick out of the plate, all four sides", 0.5)
P.identity = dict(
    brand="American Audio",
    model="VMS4.1",
    maker="ADJ Products (American DJ)",
    category="controller",
    decks=2,
    mixer_channels=4,
    year_released=tp(2012, "FLAT", "VMS4.1 pages of the shops and the maker"),
    status="discontinued",
    colours=["black with dark red lines (VMS4.1)"],
    variants=[
        "VMS4 (2010): the same housing, places, keys, knobs, faders, jog wheels and sockets. Its face plate has a plain grey band along the rear and the front edge (rear band to about y 21, front band from about y 274, slanted round the crossfader) where the VMS4.1 is black with a thin dark red line; the name reads VMS4; it has no DSP mark at the front right; no white dashes between the four loop keys.",
        'VMS4.1 (2012): black plate, dark red lines, DSP mark, white dashes between the loop keys, new sound chip inside (DSP). Front print of the used VMS4.1: "USB  ANALOG" as two words over each slide switch; the VMS4 manual drawing says "USB1/ANALOG".',
        "VMS4 Traktor edition (2011): the same housing; black plate, the model name in red, keys CUE, play/pause and a third orange key in front of the jog wheels, other key colours. Not measured here.",
    ],
    naming='Show as "in the style of a 4-channel DJ controller"; never as the maker\'s product.',
)
CC = [[f2(a), f2(b)] for a in (29.4, 458.1 - 29.4) for b in (29.4, 296 - 29.4)]
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=drw(7.5, "TOP", "corners cut at 45 degrees, 7.5 mm; not round", 0.6),
    published=dict(
        width_mm=pub(482, "SPEC", "482 (L) x 325 (W) x 40 (H) mm, over the rubber bumpers"),
        depth_mm=pub(325, "SPEC", "12.75 inch; the drawings and three solved photos give 320"),
        height_mm=pub(40, "SPEC", "the steel case alone, without feet and knobs"),
        weight_kg=pub(6, "SPEC", "13 lb"),
    ),
    measured=dict(
        overall_width_mm=W + OUT * 2,
        overall_depth_mm=D + OUT * 2,
        case_height_mm=H - FOOT,
        overall_height_mm=H + photo(18.0, "U1+U2", "knob tops", 0.4),
        bumper_top_above_desk_mm=drw(48.6, "FRONTD", "F1425", 0.2),
        corner=dict(shape="45 degree cut", run_mm=drw(7.5, "TOP", "plate corners", 0.6)),
    ),
    feet=dict(count=4, dia_mm=29.7, centres_mm=CC, note="round pads moulded under the four rubber corners"),
    engine=dict(
        body_color="#161617",
        face_color="#1a1a1b",
        top_color="#1b1b1c",
        legend_color="#ececec",
        legend_dim_color="#7a2d2d",
        top_roughness=0.28,
        top_metalness=0.0,
    ),
)
P.materials = [
    dict(
        part="face plate",
        material="sheet steel, painted",
        finish="gloss black with a fine speckle like sand in the paint",
        color="#1b1b1c",
        src="CORNER",
    ),
    dict(part="case", material="sheet steel, painted", finish="satin black", color="#161617", src="JOG"),
    dict(part="corner bumpers", material="rubber", finish="matt, very fine grain", color="#2b2b2c", src="CORNER"),
    dict(part="keys", material="milky silicone rubber", finish="satin, glows through", color="#c8cfd0", src="JOG"),
]
P.specs = dict(
    power="DC 5 V supply or USB",
    power_w=5,
    weight_kg=6,
    software="Virtual DJ LE",
    crossfader="Innofader compatible",
    midi="4 channels MIDILOG: MIDI or analog",
)
P.io = [
    dict(panel="rear", what="MIC 1 and MIC 2, XLR / 6.35 mm combo", count=2),
    dict(panel="rear", what="phono sockets in, 4 stereo pairs (MIDILOG 1 to 4)", count=8),
    dict(panel="rear", what="phono sockets out, MASTER and BOOTH", count=4),
    dict(panel="rear", what="XLR male, balanced master", count=2),
    dict(panel="rear", what="Q-START 3.5 mm jacks", count=2),
    dict(panel="rear", what="USB type B (PC)", count=1),
    dict(panel="rear", what="DC 5 V", count=1),
    dict(panel="rear", what="ground posts", count=2),
    dict(panel="front", what="headphones 6.35 mm", count=1),
]
P.check("overall width over the bumpers", W + OUT * 2, 482, "SPEC", 0.5)
P.check("overall depth over the bumpers (published 325 = 12.75 inch, rounded; list value 320)", D + OUT * 2, 325, "SPEC", 2)
P.check("steel case, bottom to face plate", H - FOOT, 40, "SPEC", 0.7)
P.check("pitch of two phono sockets against the usual 14 mm block", R["F592"].x - R["F620"].x, 14, "REARD", 1.2)
P.check("mixer knob pitch against the usual 1 inch", 25.29, 25.4, "TOP", 0.7)
P.check(
    "place of the pitch slots, right minus left: drawing against the straight photo",
    T["F382"].x - T["F674"].x,
    420.6,
    "FLAT",
    0.3,
)

# ---- 2. case, plate, bumpers ----------------------------------------------------------------------------------------------------
PT = est(1.2, "usual sheet for a steel face plate; the edge on the corner photo looks about so thick", 0.4)
cw, cd, hw, hd = 7.5, 7.5, 458.1 / 2, 296 / 2
octo = lambda a, b, c: [[-a + c, -b], [a - c, -b], [a, -b + c], [a, b - c], [a - c, b], [-a + c, b], [-a, b - c], [-a, -b + c]]
KX = [F[f"F{n}"] if False else None for n in ()]
FK = {}  # front wall: centres, x and z
FK["mic1.gain"], FK["mic1.treble"], FK["mic1.mid"], FK["mic1.bass"] = [
    (drw(x, "FRONTD", "centre of the knob circles", 0.2), drw(36.66, "FRONTD", "centre of the knob circles", 0.2))
    for x in (101.62, 123.45, 145.26, 167.08)
]
FK["mic2.gain"], FK["mic2.treble"], FK["mic2.mid"], FK["mic2.bass"] = [
    (drw(x, "FRONTD", "centre of the knob circles", 0.2), drw(18.81, "FRONTD", "centre of the knob circles", 0.2))
    for x in (101.62, 123.45, 145.26, 167.08)
]
for n, x in (("assign_a", 204.25), ("assign_b", 253.85), ("curve", 293.01), ("cue_mix", 317.8), ("phones_gain", 342.6)):
    FK[n] = (drw(x, "FRONTD", "centre of the knob circles", 0.2), drw(21.48, "FRONTD", "centre of the knob circles", 0.2))
SL = {
    "ch1_input": "F1200",
    "ch2_input": "F1217",
    "ch3_input": "F1234",
    "ch4_input": "F1251",
    "crossfader_reverse": "F1268",
    "outputs_4_8": "F1285",
}
wall = lambda x, z: [f2(x) - hw, hd + 3, f2(z) - 8.09]
cuts = (
    [dict(cyl=[13.4, 6], at=wall(x, z), axis=[0, -1, 0], cut=True) for x, z in FK.values()]
    + [dict(cyl=[8.5, 6], at=wall(79.82, z), axis=[0, -1, 0], cut=True) for z in (36.66, 18.81)]
    + [dict(box=[9.38, 6.25, 6], r=3, at=wall(F[i].x, F[i].z), axis=[0, -1, 0], cut=True) for i in SL.values()]
)
rear_ = lambda x, z: [f2(x) - hw, -hd - 3, f2(z) - 8.09]
cuts += [
    dict(cyl=[q, 6], at=rear_(x, z), axis=[0, 1, 0], cut=True)
    for x, z, q in (
        (285.56, 26.46, 19.6),
        (317.29, 26.46, 19.6),
        (342.08, 32.88, 4),
        (359.93, 32.88, 4),
        (81.31, 28.94, 17),
        (109.56, 28.94, 17),
    )
] + [
    dict(box=[a, c, 6], at=rear_(x, z), axis=[0, 1, 0], cut=True)
    for x, z, a, c in ((342.08, 19.99, 11.6, 10.4), (359.93, 19.54, 9, 11), (382.74, 27.42, 12, 19))
]
P.part(
    "case",
    "Steel case: bottom and four walls",
    "chassis",
    dict(w=W, d=D, h=H - FOOT - PT),
    dims=dict(
        sheet=est(1.2, "usual sheet steel case", 0.4),
        corner_cut=drw(7.5, "TOP", "45 degree corners", 0.6),
        knob_hole_dia=photo(13.4, "U1+U2", "dark holes round the front knobs", 0.5),
        button_hole_dia=est(8.5, "button 7.9 mm plus a small gap", 0.4),
    ),
    profile=dict(
        what="open box of sheet steel seen from above, heights from its flat bottom (8.09 mm above the desk); the holes of the front and rear wall are cut",
        c="drw",
        src="FRONTD",
        tol=0.3,
        solids=[
            dict(xy=octo(hw, hd, cw), h=f2(H - FOOT - PT)),
            dict(xy=octo(hw - 1.2, hd - 1.2, cw - 0.5), h=60, at=[0, 0, 1.2], cut=True),
        ]
        + cuts,
    ),
    look=dict(type="chassis"),
    material="sheet steel, painted",
    colour="#161617",
    finish="satin black",
    detail=[
        "Plain flat walls between the rubber corners; no seams seen on the front, rear and ends.",
        "White print on the front and rear wall; the maker name on both ends (leave blank).",
        "Every knob of the front row stands in a round hole 13.4 mm wide, every slide switch in a rounded slot 9.4 x 6.2 mm.",
    ],
    refs=[("FRONTD", "front wall"), ("REARD", "rear wall"), ("U2", "front wall close up"), ("JOG", "right end")],
    build=[
        "Prism with 45 degree corners, open at the top.",
        "Cut the holes of the front and rear wall.",
        "Bend radius 1 mm at the lower edges.",
    ],
    unknown=["thickness of the sheet", "how plate and walls meet inside", "screws and vents of the underside"],
)
P.part(
    "top_cover",
    "Face plate",
    "plate",
    dict(w=W, d=D, h=PT),
    dims=dict(
        corner_cut=drw(7.5, "TOP", "corners cut at 45 degrees", 0.6),
        edge_r=est(0.5, "bright line along the edge on the corner photo", 0.3),
        weight_kg=pub(1.588, "FLAT", "shop page of the spare face plate Z-VMS4.1-FP: 1588 g"),
    ),
    look=dict(type="plate"),
    material="sheet steel, painted",
    colour="#1b1b1c",
    finish="gloss black, fine speckle; white and dark red print",
    detail=[
        "The four corners are cut at 45 degrees, 7.5 mm, not rounded.",
        "Stamped round dishes under the 21 knobs (own piece knob_dish).",
        "Eight black cross-head screws along the rear and front edge.",
        "The screw heads sit in shallow dimples (bright ring on the corner photo).",
    ],
    refs=[
        ("TOP", "outline and every opening"),
        ("FLAT", "VMS4.1 from straight above"),
        ("CORNER", "edge, corner, speckle and screw"),
        ("U1", "used VMS4.1"),
    ],
    build=[
        "Flat plate, corners cut at 45 degrees.",
        "Cut one opening for every control from assembly.json.",
        "Fine noise in the paint colour, gloss coat.",
    ],
    unknown=["true thickness"],
)
P.part(
    "plate_screw",
    "Screw of the face plate",
    "screw",
    dict(dia=T["F202"].w, h=photo(0.6, "CORNER", "flat head that hardly stands out of its dimple", 0.4)),
    dims=dict(
        cross_w=photo(3.0, "CORNER", "cross recess", 0.5), dimple_dia=photo(8.0, "CORNER", "bright ring round the head", 1)
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#18181a",
    finish="black, glossy",
    refs=[("CORNER", "one screw close up"), ("TOP", "eight screws")],
    build=["Low round head with a cross recess in a shallow dimple."],
    unknown=["thread"],
)
b = 39.5
z = lambda v: round(v - 3.96, 2)
prof = [
    [-32, z(48.6)],
    [-b, z(43.2)],
    [-b, z(33)],
    [-38, z(32)],
    [-38, z(20.5)],
    [-b, z(19.5)],
    [-b, z(9.3)],
    [-32.5, 0],
    [45, 0],
    [45, z(48.6)],
]
diag = [
    [-46.7 + 7, z(48.6)],
    [-46.7, z(43.2)],
    [-46.7, z(33)],
    [-45.2, z(32)],
    [-45.2, z(20.5)],
    [-46.7, z(19.5)],
    [-46.7, z(9.3)],
    [-39.7, 0],
    [70, 0],
    [70, z(48.6)],
]
plan = [[-26.5, -b], [b - 9, -b], [b, -b + 9], [b, 11.5], [11.5, b], [-b + 9, b], [-b, b - 9], [-b, -26.5]]
io = b - 67.05 + 0  # the plate corner in the piece's own axes
co = -(27.55)
corner = [[co + 7.5, co], [60, co], [60, 60], [co, 60], [co, co + 7.5]]
P.part(
    "bumper",
    "Rubber corner bumper",
    "panel",
    dict(
        w=photo(79.0, "FLAT", "length of each arm along the case", 1),
        d=photo(79.0, "FLAT", "length of each arm along the case", 1),
        h=drw(44.6, "FRONTD", "F1425: z 3.96 to 48.6", 0.3),
    ),
    dims=dict(
        stick_out=OUT,
        corner_cut=photo(13.0, "FLAT", "45 degree cut of the outer corner", 0.6),
        arm_end_cut=photo(9.0, "FLAT", "45 degree cut at both ends of the arms", 0.8),
        top_bevel_run=drw(7.5, "FRONTD", "F1425", 0.5),
        top_bevel_drop=drw(5.4, "FRONTD", "F1425", 0.3),
        band_depth=drw(1.5, "FRONTD", "F1433", 0.3),
        band_z0=drw(20.5, "FRONTD", "above the desk", 0.3),
        band_z1=drw(32.0, "FRONTD", "above the desk", 0.3),
        bottom_bevel_run=drw(7.0, "FRONTD", "F1427", 0.5),
        bottom_bevel_rise=drw(5.3, "FRONTD", "F1427", 0.3),
        lip_above_plate=drw(0.6, "FRONTD", "48.6 against 48.0", 0.2),
        under_case_cut=est(28, "inner corner of the part below the case, seen in one photo only", 6),
    ),
    profile=dict(
        what="rear left corner; own axes start at the middle of its 79 x 79 mm square, heights from its underside (3.96 mm above the desk)",
        c="drw",
        src="FRONTD",
        tol=0.4,
        solids=[
            dict(xy=plan, h=44.64, within=[dict(pts=prof, d=160), dict(side=prof, w=160), dict(pts=diag, d=200, turn=45)]),
            dict(xy=corner, h=60, at=[0, 0, 4.13], cut=True),
        ],
    ),
    look=dict(type="plate"),
    material="rubber",
    colour="#2b2b2c",
    finish="matt",
    detail=[
        "One rubber moulding for each corner; the four are the same piece turned by 90 degrees.",
        "All round: flat rim 4.4 mm wide at the top, slope outward, upright band, a second band sunk 1.5 mm, upright band, slope inward at the bottom.",
        "It reaches under the case and carries the round foot.",
    ],
    refs=[
        ("FRONTD", "side view of two bumpers"),
        ("FLAT", "length, corner cut and end cuts"),
        ("CORNER", "corner from above"),
        ("CAPPIC", "corner at desk level"),
        ("REAR41", "both rear corners with the sunk band"),
    ],
    build=[
        "Share the bodies of the outline from above and the side outline in x, y and along the diagonal.",
        "Take the case (corner cut 7.5 mm) away above z 8.09.",
    ],
    unknown=["fixing screws below", "inner outline under the case"],
)
P.part(
    "foot",
    "Round foot pad",
    "foot",
    dict(dia=F["F1423"].w, h=drw(4.56, "FRONTD", "F1423 top", 0.2)),
    dims=dict(bottom_dia=drw(26.7, "FRONTD", "F1424", 0.3), bottom_bevel=drw(1.0, "FRONTD", "F1424", 0.2)),
    profile=dict(kind="revolve", rz=[[13.35, 0], [14.87, 0.99], [14.87, 4.56]], base="desk", c="drw", src="FRONTD", tol=0.2),
    look=dict(type="foot"),
    material="rubber, one piece with the bumper",
    colour="#232324",
    finish="matt",
    refs=[("FRONTD", "both front feet"), ("CORNER", "rubber of the same moulding")],
    build=["Low cylinder with a 1 mm bevel at the desk."],
    unknown=["pattern of the sole"],
)
DISH = [[10.0, 0], [9.2, -0.35], [8.6, -1.6], [4.0, -1.6], [4.0, -2.8], [9.4, -2.8], [10.0, -1.4], [10.0, 0]]
P.part(
    "knob_dish",
    "Stamped dish round a knob",
    "panel",
    dict(dia=photo(20.0, "U1+FLAT", "upper edge of the dish", 0.8), h=est(2.8, "depth plus sheet", 0.6)),
    dims=dict(
        depth=est(1.6, "the knob skirt goes below the plate; depth read from the solved photo by eye", 0.6),
        hole_dia=photo(8, "JOG", "hole of the loose plate", 1),
        opening_dia=est(20.0, "the dish is stamped out of the plate: model it as part of it", 0.8),
    ),
    profile=dict(what="closed ring, heights from the plate surface down", c="photo", src="U1", tol=0.6, solids=[dict(rz=DISH)]),
    look=dict(type="plate"),
    material="part of the face plate",
    colour="#1b1b1c",
    finish="gloss black like the plate",
    refs=[("U1", "dishes under the knobs"), ("CAPPIC", "dish round a knob close up"), ("HERO", "dishes")],
    build=["Not a loose piece: stamp it into the plate; round the upper edge 0.8 mm."],
    unknown=["exact depth"],
)


# ---- 3. knobs -------------------------------------------------------------------------------------------------------------------
def ribs(lift):
    a = [
        [7.5, -1.6 + lift],
        [7.5, 2.7 + lift],
        [7.2, 3.0 + lift],
        [6.3, 3.3 + lift],
        [5.85, 15.6 + lift],
        [5.65, 16.6 + lift],
        [5.1, 17.3 + lift],
        [4.4, 17.6 + lift],
        [0, 17.6 + lift],
    ]
    import math

    out = [dict(rz=a)]
    for k in range(8):
        t = math.radians(22.5 + 45 * k)
        s, c = math.sin(t), -math.cos(t)
        out.append(
            dict(
                cyl=[5.0, 17],
                at=[round(8.8 * s, 3), round(8.8 * c, 3), 4.5 + lift],
                axis=[round(-0.115 * s, 4), round(-0.115 * c, 4), 1],
                cut=True,
            )
        )
    return out


def pointer(col, glow, lift, foot=3.4):
    g = dict(glow=glow) if glow else {}
    return [
        dict(box=[1.2, 5.4, 0.4], at=[0, -2.7, 17.6 + lift], colour=col, **g),
        dict(box=[1.2, 0.9, 14.3], at=[0, -6.0, foot + lift], axis=[0, 0.042, 1], colour=col, **g),
    ]


KH = photo(18.0, "U1+U2", "top of the pointer rib; the flat top lies at 17.6", 0.4)
kd = dict(
    skirt_h=photo(3.0, "U1+U2", "step above the plate", 0.4),
    body_dia_bottom=drw(12.8, "TOP", "F799", 0.3),
    body_dia_top=photo(11.3, "U1+U2", "over the ribs below the round shoulder", 0.3),
    flat_top_dia=photo(8.8, "U1", "flat top between the ribs", 0.5),
    ribs=photo(8, "CAPPIC+U1", "counted", 0),
    pointer_w=photo(1.2, "U1", "pointer rib", 0.2),
    pointer_rises_above_cap=photo(0.4, "U1", "pointer rib", 0.2),
    skirt_below_plate=est(1.6, "as deep as the dish", 0.6),
)


def knob(id, name, col, glow, colname, kind="knob", style="knob_pointer lit", refs=(), **kw):
    P.part(
        id,
        name,
        kind,
        dict(dia=drw(12.8, "TOP", "F799", 0.3), skirt_dia=T["F797"].w, h=KH),
        dims=kd,
        profile=dict(
            what="turned body with 8 round grooves and a clear pointer rib; heights from the face plate",
            c="photo",
            src="U1",
            tol=0.3,
            solids=ribs(0) + pointer(col, glow, 0),
        ),
        look=dict(
            type="encoder" if kind == "encoder" else "knob", style=style, cap_color="#1c1c1e", body_color="#141416", light=col
        ),
        material="soft-touch plastic, clear plastic pointer",
        colour="#1c1c1e",
        finish="satin black, " + colname,
        detail=[
            "Eight round grooves, deepest at the top, fade out toward the skirt; between them stand eight ribs with round shoulders.",
            "The pointer is a clear rib from the middle of the top over the edge and down the side to the skirt.",
            "The skirt goes into a round dish of the face plate.",
        ],
        refs=[("TOP", "plan"), ("U1", "heights"), ("CAPPIC", "three knobs close up")] + list(refs),
        build=[
            "Revolve the body.",
            "Cut eight tilted round grooves, shallow at the foot, 1 mm deep at the top.",
            "Set the pointer rib in.",
        ],
        unknown=["shaft bore"],
        **kw,
    )


knob(
    "knob",
    "Rotary knob with red pointer",
    "#ff4a2a",
    0.9,
    "pointer lit red",
    light=dict(colour="#1c1c1e", pointer="#ff4a2a", where="pointer rib only"),
    motion=dict(kind="rotate", axis="z", range_deg=drw(300, "TOP", "first and last tick", 4)),
    mount="push fit on the shaft of a 7 pin pot (spare part Z-VR6B104815)",
)
knob(
    "knob_master",
    "Rotary knob with yellow pointer (MASTER)",
    "#ffcf20",
    0.9,
    "pointer lit yellow",
    light=dict(colour="#1c1c1e", pointer="#ffcf20", where="pointer rib only"),
    motion=dict(kind="rotate", axis="z", range_deg=drw(300, "TOP", "first and last tick", 4)),
    same_as="knob",
    refs=[("FLAT", "yellow pointer")],
)
knob(
    "encoder_knob",
    "SELECT knob with white pointer",
    "#f0f0f0",
    0,
    "white pointer, not lit",
    kind="encoder",
    style="pointer",
    motion=dict(kind="rotate without end and push", axis="z", range_deg=None, push_mm=est(0.6, "usual encoder with push", 0.3)),
    same_as="knob",
    refs=[("FLAT", "white pointers of the two SELECT knobs of each deck")],
)


def front_knob(id, name, out, tol, col, words):
    lift = out - 18.0
    P.part(
        id,
        name,
        "knob",
        dict(
            dia=photo(12.0, "U1+U2", "knob where it comes out of the wall", 0.4),
            protrude=photo(out, "U1+U2", "two solved pictures", tol),
        ),
        dims=dict(
            kd,
            behind_wall=est(-lift, "the same knob as on the top; the rest stands behind the wall", 1),
            hole_dia=photo(13.4, "U1+U2", "hole in the wall", 0.5),
        ),
        profile=dict(
            what="the top knob, sunk into the wall; heights from the wall",
            c="photo",
            src="U2",
            tol=0.6,
            solids=ribs(lift) + pointer(col, 0, lift),
        ),
        look=dict(type="knob", style="pointer", cap_color="#1c1c1e", body_color="#141416"),
        material="soft-touch plastic, clear plastic pointer",
        colour="#1c1c1e",
        finish="satin black, " + words,
        motion=dict(kind="rotate", axis="y", range_deg=drw(280, "FRONTD", "first and last tick", 8)),
        same_as="knob",
        refs=[
            ("U2", "front knobs close up"),
            ("U1", "the same from above"),
            ("FRONTD", "places and grooves"),
            ("FPANEL", "front panel of the VMS4"),
        ],
        build=["Same mesh as the knob on the top; push it into the wall until so much stands out."],
        unknown=["whether the skirt is there behind the wall"],
    )


front_knob("front_knob", "Front knob, white pointer", 8.6, 0.5, "#e9e9e6", "white pointer")
front_knob("front_knob_red", "Front knob, red pointer", 8.6, 0.5, "#c8202a", "red pointer")
front_knob("assign_knob", "ASSIGN selector knob", 6.0, 0.6, "#e9e9e6", "white pointer; it stands less far out")

# ---- 4. keys --------------------------------------------------------------------------------------------------------------------
OFF = "Not lit it is milky grey white (about #c8cfd0); lit it glows as a whole in the colour of its place."


def key(id, name, w, d, shape, light, refs, **kw):
    h = photo(2.0, "U1+U2", "flat top; the bevel begins at 1.4, both matched on two solved pictures", 0.25)
    P.part(
        id,
        name,
        "button",
        dict(w=w - 0.1, d=d - 0.1, h=h, corner_r=drw(0.9, "TOP", shape, 0.3)),
        dims=dict(
            opening_w=w + 0.3,
            opening_d=d + 0.3,
            opening_corner_r=drw(1.0, "TOP", shape, 0.3),
            top_bevel=photo(0.5, "JOG", "soft edge", 0.2),
            skirt_below_plate=est(2, "the rubber goes on below the plate", 1),
        ),
        profile=dict(
            what="rounded box, heights from the plate",
            c="photo",
            src="U1",
            tol=0.2,
            inset=[[0, -2], [0, 1.35], [0.15, 1.75], [0.5, 2.0]],
        ),
        look=dict(
            type="button", style="rect lit_full", light=light, cap_color="#c8cfd0", hole=dict(w=plain(w + 0.3), d=plain(d + 0.3))
        ),
        light=dict(colour="#dfe3e4", lit=light, where="the whole key glows"),
        material="silicone rubber",
        colour="#c8cfd0",
        finish="satin, milky",
        detail=[OFF] + kw.pop("detail", []),
        motion=dict(kind="press", axis="z", travel_mm=est(0.8, "rubber dome over a tact switch", 0.5)),
        refs=refs,
        build=[
            "Rounded box 0.2 mm smaller than its opening all round, soft 0.5 mm edge.",
            "Light from below through the whole key.",
        ]
        + kw.pop("build", []),
        unknown=["shape below the plate"],
        **kw,
    )


key(
    "key_rect",
    "Rubber key, 13.3 x 6.8 mm",
    T["F708"].w,
    T["F708"].h,
    "F708",
    "#c79bff",
    [("TOP", "openings"), ("JOG", "keys close up, not lit"), ("U1", "height"), ("FLAT", "lit keys")],
)
key(
    "key_square",
    "Rubber key, 7.8 mm square",
    T["F682"].w,
    T["F682"].h,
    "F682",
    "#ff5148",
    [("TOP", "openings"), ("JOG", "keys close up, not lit"), ("U1", "height"), ("FLAT", "lit keys")],
)
for n, light, sign in (("cue", "#e8203c", "CUE"), ("play", "#35d03a", "a filled triangle"), ("pause", "#f0461e", "two bars")):
    key(
        f"key_{n}",
        f"{n.upper()} key",
        T["F4382"].w,
        T["F4382"].h,
        "F4382",
        light,
        [("TOP", "opening"), ("JOG", "the three keys close up"), ("FLAT", "lit")],
        detail=[f"Black print on its top: {sign}."],
        same_as=None if n == "cue" else "key_cue",
    )


# ---- 5. faders ------------------------------------------------------------------------------------------------------------------
def cap(id, name, w, d, edge, ridge, inx, refs, why, across=False, **kw):
    a, b_ = w / 2, d / 2
    s = 1.05  # across: the long side runs along y (crossfader)
    sw = (lambda L: [[q[1], q[0]] for q in L]) if across else (lambda L: L)
    bx = lambda x, y, z_: [y, x, z_] if across else [x, y, z_]
    one, two = ("side", "pts") if across else ("pts", "side")
    W_, D_ = photo(w, "FLAT+TOP", "end to end along the white line", 0.3), photo(d, "FLAT+TOP", "foot of the cap", 0.4)
    q = 1.0
    prof_w = [[-a, 0.5], [-a, 3], [-a + q, ridge], [a - q, ridge], [a, 3], [a, 0.5]]
    t_ = round(q / (ridge - 3), 3)
    prof_d = [
        [-b_, 0.5],
        [-b_, 2],
        [-b_ + s, edge],
        [-0.7, ridge - 0.15],
        [0.7, ridge - 0.15],
        [b_ - s, edge],
        [b_, 2],
        [b_, 0.5],
    ]
    hexa = [[-a, 0], [-a + inx, -b_], [a - inx, -b_], [a, 0], [a - inx, b_], [-a + inx, b_]]
    line = "#f2f2f0"
    P.part(
        id,
        name,
        "fader_cap",
        dict(
            cap=dict(
                w=D_ if across else W_,
                d=W_ if across else D_,
                h=photo(ridge, "U1+U2", why, 0.5),
                color="#1a1a1c",
                finish="gloss",
                line=True,
                line_color=line,
            )
        ),
        dims=dict(
            base_above_panel=est(0.5, "small gap under the cap", 0.3),
            side_edge_h=photo(edge, "U1+U2", "upper edge of the front and rear face", 0.5),
            top_edge_d=photo(d - 2 * s, "U1+FLAT", "front to rear at the upper edges", 0.4),
            ridge_w=photo(w - 2 * q, "U1+U2", "end to end at the ridge; the ends lean in by 1 mm", 0.3),
            line_w=photo(0.9, "U1", "white line", 0.2),
        ),
        profile=dict(
            what="heights from the plate; own axes: long side along " + ("y" if across else "x"),
            c="photo",
            src="U1",
            tol=0.4,
            solids=[
                dict(
                    xy=sw(hexa),
                    h=30,
                    within=[{one: prof_w, ("w" if across else "d"): 60}, {two: prof_d, ("d" if across else "w"): 60}],
                ),
                dict(box=bx(w - 2 * q, 0.9, 0.3), at=[0, 0, ridge - 0.3], colour=line),
                dict(box=bx(0.3, 0.9, ridge - 3.2), at=bx(-a + 0.05, 0, 3), axis=bx(t_, 0, 1), colour=line),
                dict(box=bx(0.3, 0.9, ridge - 3.2), at=bx(a - 0.05, 0, 3), axis=bx(-t_, 0, 1), colour=line),
            ],
        ),
        look=dict(type=kw.pop("type")),
        material="plastic",
        colour="#1a1a1c",
        finish="smooth black, a little glossy",
        detail=[
            "Roof shape: the top rises from the front and rear edge to a blunt ridge in the middle.",
            "A white line 0.9 mm wide lies on that ridge and runs down both ends.",
            "Both ends are plain faces that lean in by 1 mm; the front and rear face are glossier than the roof.",
        ],
        refs=refs,
        build=[
            "Share the bodies of the plan outline, the front view and the side view.",
            "Lay the white line on the ridge and down both ends.",
        ],
        unknown=["hollow underside", "stem"],
        **kw,
    )


cap(
    "pitch_cap",
    "Pitch fader cap",
    20.0,
    9.9,
    13.9,
    14.75,
    0.1,
    [("CAPPIC", "the cap close up"), ("U1", "height"), ("FLAT", "from above")],
    "white line on two solved pictures",
    type="pitch_fader",
    motion=dict(kind="slide", axis="y", travel_mm=photo(56, "FLAT", "60 mm fader Z-APDD006008; the slot is 66.5 mm long", 5)),
)
cap(
    "channel_cap",
    "Channel fader cap",
    20.0,
    9.9,
    13.2,
    14.1,
    0.1,
    [("U1", "height"), ("JOG", "two caps"), ("FLAT", "from above")],
    "white line on two solved pictures",
    type="channel_fader",
    motion=dict(kind="slide", axis="y", travel_mm=tp(45, "FLAT", "spare part name: 45 mm channel fader", 2)),
    same_as="crossfader_cap",
)
cap(
    "crossfader_cap",
    "Crossfader cap",
    20.0,
    9.9,
    13.2,
    14.2,
    0.1,
    [("U1", "height"), ("FLAT", "from above")],
    "white line on two solved pictures",
    across=True,
    type="crossfader",
    motion=dict(kind="slide", axis="x", travel_mm=photo(45, "FLAT", "slot 56.4 mm less the cap", 3)),
    same_as="channel_cap",
)
XP = T["F721"]
cx, cy = float(XP.x), float(XP.y)
XS = T["F751"]
slot = [
    [a, b] for a, b in ((XS.x0 - cx, XS.y0 - cy), (XS.x1 - cx, XS.y0 - cy), (XS.x1 - cx, XS.y1 - cy), (XS.x0 - cx, XS.y1 - cy))
]
slot = [[f2(a), f2(b)] for a, b in slot]
P.part(
    "crossfader_plate",
    "Crossfader plate",
    "plate",
    dict(w=XP.w - 0.5, d=XP.h - 0.5, h=PT),
    dims=dict(
        opening_w=XP.w,
        opening_d=XP.h,
        slot_w=XS.w,
        slot_d=XS.h,
        inner_screw_pitch=photo(64.2, "FLAT", "two screws that hold the fader", 0.5),
        outer_screw_pitch=photo(88.4, "FLAT", "two screws that hold the plate", 0.5),
    ),
    profile=dict(
        what="flat plate with the slit of the fader",
        c="drw",
        src="TOP",
        tol=0.3,
        xy=[[f2(a * (XP.w - 0.5) / 2), f2(c * (XP.h - 0.5) / 2)] for a, c in ((-1, -1), (1, -1), (1, 1), (-1, 1))],
        holes=[slot],
    ),
    look=dict(type="plate"),
    material="sheet steel, painted",
    colour="#1b1b1c",
    finish="gloss black like the face plate",
    detail=[
        "It lies level with the face plate in an opening of its own; a thin dark gap runs round it.",
        "Take out the two outer screws and it comes out with the fader.",
    ],
    refs=[
        ("TOP", "plate, slit and screws"),
        ("XF", "how it comes out"),
        ("FLAT", "print and screws"),
        ("U1", "gap round the plate"),
    ],
    build=["Flat plate, sharp corners.", "Slit for the fader; two outer and two inner screws."],
    unknown=["thickness"],
)
P.part(
    "crossfader_screw",
    "Screw of the crossfader plate",
    "screw",
    dict(dia=photo(5.6, "FLAT", "ring of the head", 0.4), h=est(0.8, "low round head", 0.4)),
    look=dict(type="screw"),
    dims=dict(cross_w=est(2.8, "half the head", 0.5)),
    material="steel",
    colour="#18181a",
    finish="black, glossy",
    refs=[("FLAT", "four heads"), ("XF", "outer and inner screws")],
    build=["Low round head with a cross recess."],
    unknown=["thread"],
)

# ---- 6. jog wheel ---------------------------------------------------------------------------------------------------------------
JL, JRX = (70.45, 187.42), 387.97
P.part(
    "jog_rim",
    "Jog wheel: ring with strobe dots",
    "jog",
    dict(
        dia=drw(119.2, "TOP", "outer circle; r 59.6 on two solved pictures", 0.4),
        top_dia=photo(100.6, "U1+U2", "inner bright ring", 0.6),
        h=photo(16.4, "U1+U2", "inner bright ring", 0.5),
        hub_dia=drw(29.8, "TOP", "metal hub", 0.3),
    ),
    dims=dict(
        opening_dia=photo(99.0, "JOG+HERO", "round opening of the plate below the wheel", 2),
        gap_to_plate=photo(2.7, "U1+U2", "lower edge of the wheel above the plate", 0.5),
        outer_dot_radius=photo(56.2, "U1", "middle of the outer row", 0.3),
        outer_dots=photo(70, "U1+FLAT", "counted", 2),
        inner_dot_radius=photo(53.8, "U1", "middle of the inner row", 0.3),
        inner_dots=photo(60, "U1+FLAT", "counted", 2),
        dot_dia=photo(2.65, "JOG", "against the ring", 0.25),
        slope_deg=photo(54, "U1+U2", "slope of the dotted band", 3),
    ),
    profile=dict(
        what="three rings in one piece: carrier with the dark dotted band, clear outer rim, silver inner crest; heights",
        solids=[
            dict(
                rz=[
                    [49.6, 13.0],
                    [40, 13.0],
                    [40, 1.2],
                    [49, 1.2],
                    [50, 2.7],
                    [57.6, 2.7],
                    [57.6, 7.4],
                    [51.9, 15.0],
                    [51.5, 15.2],
                    [49.6, 15.0],
                    [49.6, 13.0],
                ],
                colour="#2b313c",
            ),
            dict(
                rz=[[57.5, 2.7], [59.3, 2.7], [59.6, 3.0], [59.6, 4.2], [59.2, 5.0], [58.0, 6.9], [57.5, 7.5], [57.5, 2.7]],
                colour="#cdd0d2",
            ),
            dict(
                rz=[[49.6, 15.0], [51.95, 14.95], [51.3, 16.0], [50.9, 16.4], [50.2, 16.4], [49.8, 16.0], [49.6, 15.0]],
                colour="#cfd0d2",
                metal=True,
            ),
        ],
        base="face plate",
        c="photo",
        src="U1",
        tol=0.4,
        dots=[
            dict(r=56.2, count=70, dia=2.65, top_dia=2.5, z=9.3, lean_deg=54, rise=0.12, first_deg=0),
            dict(r=53.8, count=60, dia=2.65, top_dia=2.5, z=12.5, lean_deg=54, rise=0.12, first_deg=0),
        ],
    ),
    look=dict(
        type="jog_wheel",
        style="jog strobe dots",
        dot_color="#aeb9c2",
        top_finish="grooved",
        top_color="#111112",
        rim_color="#c9c9cc",
        hub_color="#b9b9bb",
        ring_count=14,
    ),
    light=dict(
        colour="#232026",
        dots="#ffd9e8 to purple, red and green",
        where="the dots and the clear outer rim glow from inside: purple, red, green by mode",
    ),
    material="plastic with a bright coat, clear dots",
    colour="#232026",
    finish="bright silver outer edge and inner ring, dark sloping band with two rows of milky dots",
    detail=[
        "Two bright rings: the outer edge (r 58.0 to 59.6) and the inner crest (r 50.2 to 51.9) are silver, the band between is blue black.",
        "The two rows do not keep step: 60 dots inside, 70 outside.",
        "On the lit maker picture the dots glow purple at the rear, red at the sides and green at the front.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None, touch="the rubber top feels the hand (sensing plate Z-EXINDD0061)"),
    refs=[("U1", "profile"), ("U2", "profile from low"), ("JOG", "close up"), ("FLAT", "lit, from above")],
    build=[
        "Revolve the ring.",
        "Set two rows of round dots into the sloping band.",
        "Silver for the outer edge and the inner crest.",
    ],
    unknown=["inside of the wheel", "dots counted with +-2"],
)
rz = [[0, 0]]
top = 2.5
rz = [[49.6, 0], [49.6, 2.0]]
for i in range(14):
    r0 = 49.4 - 2.5 * i
    rz += [[r0, 2.5], [r0 - 1.45, 2.5], [r0 - 1.75, 1.7], [r0 - 2.2, 1.7]]
rz += [[15.0, 2.3], [14.9, 0]]
P.part(
    "jog_plate",
    "Jog wheel: ribbed rubber top",
    "jog",
    dict(dia=photo(99.2, "U1", "inside the bright ring", 0.5), h=photo(2.5, "JOG", "ribs over the floor of the ring", 0.8)),
    dims=dict(
        ridges=photo(14, "FLAT+JOG", "counted", 1),
        ridge_pitch=photo(2.5, "FLAT", "14 ridges between r 15.3 and 49.9", 0.1),
        groove_depth=est(0.8, "about a third of the pitch", 0.4),
        top_above_plate=photo(15.5, "U1+U2", "level of the ribs", 0.4),
    ),
    profile=dict(
        kind="revolve",
        what="ring with 14 round ridges; heights from its underside (13.0 mm above the plate)",
        rz=[[round(a, 2), b] for a, b in rz],
        base="underside",
        c="photo",
        src="FLAT",
        tol=0.4,
    ),
    look=dict(type="jog_plate"),
    material="rubber",
    colour="#111112",
    finish="matt black with soft shine on every ridge",
    refs=[("JOG", "close up"), ("FLAT", "from above")],
    build=["Revolve the ribbed profile.", "Round every ridge 0.4 mm."],
    unknown=["depth of the grooves"],
)
P.part(
    "jog_hub",
    "Jog wheel: metal hub",
    "jog",
    dict(dia=drw(29.8, "TOP", "centre disc", 0.3), h=est(2.3, "thin disc in the rubber", 1)),
    dims=dict(top_above_plate=photo(15.3, "U1+U2", "level of the disc", 0.4)),
    profile=dict(
        kind="revolve", rz=[[14.85, 0], [14.9, 2.0], [14.6, 2.3], [0, 2.3]], base="underside", c="photo", src="U1", tol=0.4
    ),
    look=dict(type="jog_plate"),
    material="aluminium",
    colour="#b9b9bb",
    finish="spun metal, bright fan highlights",
    refs=[("JOG", "close up"), ("FLAT", "from above")],
    build=["Flat disc with circular brushing (radial highlights)."],
    unknown=["thickness"],
)

# ---- 7. touch fields and meter --------------------------------------------------------------------------------------------------
SUNK = photo(1.0, "U1+U2", "the fields lie below the plate", 0.3)


def field(id, name, w, d, typ, refs, **kw):
    P.part(
        id,
        name,
        kw.pop("kind", "pad"),
        dict(w=w, d=d, h=est(1.2, "thin film on a carrier", 0.6)),
        dims=dict(opening_w=w, opening_d=d, opening_corner_r=est(0.4, "nearly sharp", 0.3), below_plate=SUNK),
        look=dict(type=typ, style="unlit", cap_color="#4b4b4e"),
        material="plastic film",
        colour="#3a3a3d",
        finish="matt dark grey, fine grain",
        detail=["It lies 1 mm below the face plate; the edge of its opening shows a bright line."],
        refs=refs,
        build=["Flat plate 1 mm below the surface."],
        unknown=["thickness"],
        **kw,
    )


SX0, SX1, SY0, SY1 = 135.6, 154.3, 144.4, 224.0
field(
    "touchpad",
    "Touchpad (mouse)",
    T["F220"].w,
    T["F220"].h,
    "touch_strip",
    [("TOP", "opening"), ("FLAT", "from above"), ("U1", "depth")],
    motion=dict(kind="touch"),
)
field(
    "mouse_key",
    "Mouse key / LOAD field",
    T["F218"].w,
    T["F218"].h,
    "button",
    [("TOP", "opening"), ("FLAT", "from above"), ("U1", "depth")],
    motion=dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch below", 0.3)),
)
field(
    "touch_strip",
    "Touch strip",
    photo(18.7, "FLAT", "bright edge to bright edge", 0.4),
    photo(79.6, "FLAT", "bright edge to bright edge", 0.5),
    "touch_strip",
    [("FLAT", "both strips"), ("U1", "depth"), ("JOG", "strip beside the right jog wheel")],
    motion=dict(kind="touch"),
)
P.part(
    "meter_lens",
    "Level meter window",
    "lens",
    dict(
        w=photo(5.2, "FLAT", "bright outline of the slot", 0.4),
        d=photo(73.7, "FLAT", "bright outline of the slot", 0.6),
        h=photo(0.1, "U1", "about level with the plate", 0.3),
    ),
    dims=dict(
        opening_w=photo(5.2, "FLAT", "bright outline", 0.4),
        opening_d=photo(73.7, "FLAT", "bright outline", 0.6),
        leds_below_window_top=est(0.9, "the LEDs lie behind the window", 0.6),
        led_w=T["F449"].w,
        led_d=T["F449"].h,
        led_pitch=drw(6.10, "TOP", "F449 to F450: 12 windows", 0.05),
    ),
    look=dict(type="led_meter", style="window"),
    light=dict(colour="4 red, 1 yellow, 7 green from the rear", count=12),
    material="smoked clear plastic",
    colour="#1c1c1e",
    finish="gloss",
    refs=[("TOP", "twelve segments"), ("FLAT", "lit, colours"), ("U1", "not lit")],
    build=["One long slot with a smoked window; twelve LED fields below it."],
    unknown=["depth of the LEDs"],
)

# ---- 8. front and rear wall pieces ----------------------------------------------------------------------------------------------
P.part(
    "mic_button",
    "MIC ON/OFF button",
    "button",
    dict(dia=F["F59"].w, protrude=photo(3.5, "U1+U2", "two solved pictures", 0.5)),
    dims=dict(hole_dia=est(8.5, "small dark gap round the button", 0.4), edge_r=photo(0.5, "U2", "soft edge", 0.2)),
    profile=dict(
        what="turned, heights from the wall",
        c="photo",
        src="U2",
        tol=0.4,
        solids=[dict(rz=[[3.95, -3], [3.95, 3.0], [3.75, 3.4], [3.4, 3.5], [0, 3.5]])],
    ),
    look=dict(type="button", style="rect lit_full", light="#ff3030", cap_color="#d8cfcc"),
    light=dict(colour="#e6dedb", lit="#ff3030", where="whole button when the microphone is on"),
    material="milky plastic",
    colour="#d8cfcc",
    finish="satin",
    motion=dict(kind="press", axis="y", travel_mm=est(1.5, "push button that locks", 1)),
    refs=[("U2", "both buttons"), ("U1", "from above"), ("FRONTD", "diameter")],
    build=["Round pin with a soft edge."],
    unknown=["travel"],
)
P.part(
    "slide_switch",
    "Slide switch with round metal lever",
    "switch",
    dict(dia=drw(5.2, "FRONTD", "F1201 circle", 0.3), protrude=photo(6.8, "U1+U2", "two solved pictures", 0.5)),
    dims=dict(slot_w=F["F1200"].w, slot_h=F["F1200"].h, lever_travel=drw(4.4, "FRONTD", "slot less the lever", 0.4)),
    profile=dict(
        what="round lever, heights from the wall",
        c="photo",
        src="U2",
        tol=0.5,
        solids=[
            dict(rz=[[2.6, -4], [2.6, 6.4], [2.2, 6.8], [0, 6.8]]),
            dict(box=[13, 9, 0.6], at=[0, 0, -4.5], colour="#0a0a0b"),
        ],
    ),
    look=dict(type="switch", style="slide", position=0),
    material="metal lever",
    colour="#b9b3a4",
    finish="brushed nickel",
    motion=dict(kind="slide", axis="x", travel_mm=drw(4.4, "FRONTD", "slot less the lever", 0.4)),
    refs=[("U2", "six levers close up"), ("U1", "from above"), ("FRONTD", "slots")],
    build=["Round lever in a rounded slot; it stands at the left end in the drawing."],
    unknown=["switch body behind the wall"],
)
P.part(
    "phones_jack",
    "Headphone jack 6.35 mm",
    "socket",
    dict(dia=drw(10.4, "FRONTD", "F250", 0.3), protrude=photo(0.8, "U2", "thin bright ring", 0.5)),
    dims=dict(hole_dia=photo(6.9, "U2", "dark hole", 0.5)),
    profile=dict(
        what="turned ring, heights from the wall",
        c="photo",
        src="U2",
        tol=0.4,
        solids=[
            dict(rz=[[5.2, -2], [5.2, 0.5], [4.9, 0.8], [4.2, 0.8], [3.45, -0.2], [3.45, -6], [5.2, -6], [5.2, -2]]),
            dict(cyl=[7, 0.5], at=[0, 0, -6.5], colour="#050505"),
        ],
    ),
    look=dict(type="socket", style="jack_6_35"),
    material="metal bush",
    colour="#b8a88c",
    finish="bright metal, dished",
    standard="jack-6.35-panel",
    refs=[("U2", "close up"), ("FRONTD", "two circles"), ("FRONT41", "front view")],
    build=["Dished metal ring round a dark hole."],
    unknown=["nut behind the wall"],
)
P.part(
    "combo",
    "XLR / 6.35 mm combo socket",
    "socket",
    dict(dia=R["F952"].w, protrude=photo(7.0, "FLAT", "seen from above behind the plate", 0.8)),
    dims=dict(
        front_dia=R["F1053"].w,
        insert_dia=R["F1061"].w,
        shoulder_h=photo(5.0, "FLAT", "the drum goes straight up, then rounds in", 0.8),
    ),
    profile=dict(
        what="heights from the wall",
        c="drw",
        src="REARD",
        tol=0.6,
        solids=[
            dict(
                rz=[
                    [11.85, 0],
                    [11.6, 5.0],
                    [10.9, 6.3],
                    [10.2, 7.0],
                    [9.6, 7.0],
                    [9.3, 5.6],
                    [8.45, 5.6],
                    [8.45, -4],
                    [11.85, -4],
                    [11.85, 0],
                ]
            ),
            dict(cyl=[16.9, 9.5], at=[0, 0, -4], colour="#0f0f10"),
            dict(cyl=[8.4, 12], at=[0, 0, -2], cut=True),
            dict(cyl=[3, 12], at=[4.8, 0, -2], cut=True),
            dict(cyl=[3, 12], at=[-4.8, 0, -2], cut=True),
            dict(cyl=[3, 12], at=[0, 4.9, -2], cut=True),
        ],
    ),
    look=dict(type="socket", style="combo"),
    material="black plastic",
    colour="#19191a",
    finish="satin black",
    standard="xlr-combo-jack-panel",
    refs=[("REARD", "all circles"), ("REAR41", "both sockets"), ("CABLES", "from above")],
    build=[
        "Round drum 23.7 mm wide with a rounded shoulder, a narrow ring groove, sunk insert with the three-lobed hole.",
        "Latch at the top.",
    ],
    unknown=["how the latch is shaped"],
)


def rca(id, name, colour, style, words):
    P.part(
        id,
        name,
        "socket",
        dict(dia=R["F628"].w + 0.5, protrude=photo(7.8, "FLAT", "seen from above behind the plate", 0.6)),
        dims=dict(
            collar_dia=R["F620"].w * 0 + drw(9.9, "REARD", "circle round the socket", 0.2),
            washer_dia=drw(10.91, "REARD", "outermost circle", 0.2),
            insert_dia=R["F628"].w,
            pin_hole_dia=R["F630"].w,
        ),
        profile=dict(
            what="heights from the wall",
            c="drw",
            src="REARD",
            tol=0.4,
            solids=[
                dict(cyl=[7.25, 6.6], at=[0, 0, 0.6], colour=colour),
                dict(
                    rz=[
                        [5.45, 0],
                        [5.45, 0.5],
                        [4.95, 0.5],
                        [4.95, 1.6],
                        [4.0, 1.7],
                        [4.0, 7.5],
                        [3.85, 7.8],
                        [3.65, 7.8],
                        [3.65, 0],
                        [5.45, 0],
                    ],
                    colour="#d6b25a",
                    metal=True,
                ),
                dict(cyl=[3.46, 9], at=[0, 0, 1], cut=True),
            ],
        ),
        look=dict(type="socket", style=style),
        material="gold-coloured metal, plastic insert",
        colour=f"{colour} {words} insert, #d6b25a barrel",
        finish="gold plated",
        standard="rca-panel-jack",
        refs=[("REARD", "circles"), ("REAR41", "colours"), ("CABLES", "gold barrels from above")],
        build=["Gold barrel with a foot ring, coloured insert, dark pin hole."],
        unknown=["barrel width: 7.5 in the drawing, 7.8 from above, 8.3 is usual"],
    )


rca("rca_white", "Phono socket, left (white)", "#ece9e2", "rca_white", "white")
rca("rca_red", "Phono socket, right (red)", "#b5231c", "rca_red", "red")
P.part(
    "ground_post",
    "Ground terminal",
    "terminal",
    dict(
        dia=R["F786"].w * 0 + drw(6.9, "REARD", "F791 knurled ring", 0.2),
        protrude=photo(7.5, "FLAT", "seen from above behind the plate", 0.8),
    ),
    dims=dict(neck_dia=drw(3.97, "REARD", "F786", 0.2)),
    profile=dict(
        what="turned, heights from the wall",
        c="photo",
        src="FLAT",
        tol=0.6,
        solids=[
            dict(
                rz=[
                    [3.45, 0],
                    [3.45, 1.4],
                    [2.0, 1.5],
                    [2.0, 3.4],
                    [3.45, 3.6],
                    [3.45, 6.6],
                    [3.1, 7.0],
                    [1.4, 7.0],
                    [1.4, 7.5],
                    [0, 7.5],
                ]
            )
        ],
    ),
    look=dict(type="terminal", style="ground"),
    material="nickel plated metal",
    colour="#b8b8ba",
    finish="nickel, fine knurl",
    refs=[("REARD", "knurled nut from behind"), ("FLAT", "side view from above"), ("CABLES", "two posts")],
    build=["Threaded post with a knurled nut.", "Fine knurl on the nut."],
    unknown=["thread"],
)
P.part(
    "phono_switch",
    "LINE/PHONO slide switch",
    "switch",
    dict(w=R["F928"].w, hgt=R["F928"].h, protrude=est(1.0, "short lever in a sunk frame", 0.7)),
    dims=dict(
        frame_w=drw(9.92, "REARD", "F907", 0.2),
        frame_h=drw(5.95, "REARD", "F823", 0.2),
        lever_w=drw(4.6, "REARD", "ribbed half", 0.3),
    ),
    profile=dict(
        what="heights from the wall",
        c="drw",
        src="REARD",
        tol=0.6,
        solids=[dict(box=[8.92, 4.56, 0.3], at=[0, 0, -0.2], colour="#070707")]
        + [dict(box=[4.6, 4.2, 0.9], at=[-2.1, 0, 0.1], colour="#1d1d1f")],
    ),
    look=dict(type="switch", style="slide", position=0),
    material="black plastic",
    colour="#111112",
    finish="satin, ribbed lever",
    motion=dict(kind="slide", axis="x", travel_mm=drw(4.3, "REARD", "frame less the lever", 0.4)),
    refs=[("REARD", "frame and ribbed lever"), ("REAR41", "both switches")],
    build=["Sunk frame with a ribbed lever that fills one half."],
    unknown=["how far the lever stands out"],
)
P.part(
    "xlr_male",
    "XLR socket, male",
    "socket",
    dict(dia=R["F754"].w, protrude=est(1.8, "hardly seen from above: less than about 1.5 mm", 0.7)),
    dims=dict(cavity_dia=R["F762"].w, pin_dia=R["F766"].w, pin_circle=drw(3.97, "REARD", "pins from the centre", 0.2)),
    profile=dict(
        what="heights from the wall",
        c="drw",
        src="REARD",
        tol=0.6,
        solids=[
            dict(rz=[[11.65, 0], [11.65, 1.3], [11.2, 1.8], [9.67, 1.8], [9.67, -11], [11.65, -11], [11.65, 0]]),
            dict(cyl=[19.4, 0.6], at=[0, 0, -11], colour="#0d0d0e"),
        ]
        + [dict(cyl=[2.48, 9.5], at=[x, y, -10.4], colour="#d8d4c8", metal=True) for x, y in ((-3.97, 0), (3.97, 0), (0, 3.97))],
    ),
    look=dict(type="socket", style="xlr_male"),
    material="black plastic, silver pins",
    colour="#19191a",
    finish="satin black",
    standard="xlr-male-panel",
    refs=[("REARD", "circles and pins"), ("REAR41", "both sockets")],
    build=["Flange, deep round hole, three pins.", "Key slot at the top."],
    unknown=["depth of the hole"],
)
P.part(
    "qstart_jack",
    "Q-START jack 3.5 mm",
    "socket",
    dict(
        dia=drw(8.4, "REARD+FLAT", "nut: 8.23 in the drawing, 8.5 from above", 0.3),
        protrude=photo(4.3, "FLAT", "seen from above behind the plate", 0.5),
    ),
    dims=dict(hole_dia=R["F197"].w, bush_dia=R["F196"].w),
    profile=dict(
        what="turned, heights from the wall",
        c="drw",
        src="REARD",
        tol=0.5,
        solids=[
            dict(rz=[[4.2, 0], [4.2, 2.2], [3.9, 3.3], [3.15, 3.9], [3.0, 4.3], [1.7, 4.3], [1.7, -5], [4.2, -5], [4.2, 0]]),
            dict(cyl=[3.6, 0.4], at=[0, 0, -5], colour="#050505"),
        ],
    ),
    look=dict(type="socket", style="jack_3_5"),
    material="metal nut and bush",
    colour="#a9a79f",
    finish="nickel",
    standard="jack-3.5-panel",
    refs=[("REARD", "circles"), ("REAR41", "bright rings")],
    build=["Round slotted nut on a threaded bush."],
    unknown=["height of the nut"],
)
P.part(
    "usb_b",
    "USB type B socket (PC)",
    "socket",
    dict(w=R["F674"].w, hgt=R["F674"].h, protrude=est(0.4, "about level with the wall", 0.5)),
    dims=dict(inner_w=R["F675"].w, inner_h=R["F675"].h, tongue_w=R["F680"].w, tongue_h=R["F680"].h),
    profile=dict(
        what="heights from the wall",
        c="drw",
        src="REARD",
        tol=0.4,
        solids=[
            dict(
                xy=[[-6.2, -5.62], [6.2, -5.62], [6.2, 5.62], [-6.2, 5.62]],
                holes=[[[-3.5, -4.63], [3.5, -4.63], [5.2, -3], [5.2, 4.63], [-5.2, 4.63], [-5.2, -3]]],
                h=7.4,
                at=[0, 0, -7],
            ),
            dict(box=[12, 11, 0.4], at=[0, 0, -7.2], colour="#0b0b0c"),
            dict(box=[5.95, 2.98, 6.5], at=[0, 0, -6.9], colour="#e4e4e0"),
        ],
    ),
    look=dict(type="socket", style="usb_b"),
    material="steel shell, white tongue",
    colour="#a8a8a6",
    finish="plated",
    standard="usb-b-receptacle",
    refs=[("REARD", "shell and tongue"), ("REAR41", "silver shell, white inside")],
    build=["Metal shell with two cut corners at the top, white tongue inside."],
    unknown=["depth"],
)
P.part(
    "dc_jack",
    "DC 5 V socket",
    "socket",
    dict(w=R["F648"].w, hgt=R["F648"].h, protrude=est(0.4, "about level with the wall", 0.5)),
    dims=dict(hole_dia=R["F671"].w, pin_dia=R["F672"].w),
    profile=dict(
        what="heights from the wall",
        c="drw",
        src="REARD",
        tol=0.4,
        solids=[
            dict(box=[9.42, 11.4, 6.4], r=0.3, at=[0, 0, -6]),
            dict(cyl=[6.92, 8], at=[0, -0.78, -5], cut=True),
            dict(cyl=[1.9, 4.8], at=[0, -0.78, -5], colour="#c8c4b8", metal=True),
        ],
    ),
    look=dict(type="socket", style="dc"),
    material="black plastic, metal pin",
    colour="#141415",
    finish="satin black",
    standard="dc-barrel-socket",
    refs=[("REARD", "square body, round hole, pin"), ("REAR41", "black socket")],
    build=["Square black body with a round hole and a pin."],
    unknown=["depth"],
)
P.part(
    "power_switch",
    "POWER rocker switch",
    "switch",
    dict(
        w=R["F643"].w,
        hgt=R["F643"].h,
        protrude=photo(5.7, "FLAT", "raised end of the rocker, seen from above behind the plate", 0.6),
    ),
    dims=dict(rocker_w=R["F644"].w, rocker_h=R["F644"].h, frame_h=photo(2.9, "FLAT", "frame, seen from above", 0.5)),
    profile=dict(
        what="heights from the wall; the piece's own y runs down",
        c="drw",
        src="REARD",
        tol=0.8,
        solids=[
            dict(box=[12.89, 19.83, 2.9], r=1, bevel=0.6),
            dict(box=[10.4, 15.9, 6], r=0.3, at=[0, 0.5, 0.8], cut=True),
            dict(side=[[-7.2, 0], [-7.2, 5.7], [0, 3.4], [7.9, 2.6], [8.2, 0]], w=10.14, colour="#1d1d1f"),
            dict(box=[0.6, 3.4, 0.12], at=[0, -3.6, 4.55], axis=[0, 0.29, 1], colour="#f0f0f0"),
            dict(
                rz=[[1.7, 0], [1.7, 0.12], [1.2, 0.12], [1.2, 0], [1.7, 0]], at=[0, 4.0, 3.0], axis=[0, 0.1, 1], colour="#f0f0f0"
            ),
        ],
    ),
    look=dict(type="switch", style="rocker", position=0),
    material="black plastic",
    colour="#151516",
    finish="satin black, white I and O",
    standard="rocker-switch",
    refs=[("REARD", "frame and rocker"), ("REAR41", "I above O"), ("CABLES", "rear edge")],
    motion=dict(kind="rock", axis="x", range_deg=est(16, "usual rocker", 4)),
    build=["Frame with a rocker that leans to one side.", "White I above, O below."],
    unknown=["true height of the rocker"],
)
P.part(
    "wall_screw",
    "Screw of the XLR and combo sockets",
    "screw",
    dict(dia=R["F950"].w, h=photo(2.9, "FLAT", "heads of the two upper XLR screws, seen from above behind the plate", 0.5)),
    dims=dict(cross_w=est(1.8, "half the head", 0.4)),
    look=dict(type="screw"),
    material="steel",
    colour="#141415",
    finish="black",
    refs=[("REARD", "cross heads"), ("REAR41", "black heads")],
    build=["Round head with a cross recess."],
    unknown=["thread"],
)
P.part(
    "rca_screw",
    "Screw of a phono block",
    "screw",
    dict(dia=R["F589"].w, h=est(1.4, "low round head", 0.5)),
    dims=dict(cross_w=est(1.8, "half the head", 0.4)),
    look=dict(type="screw"),
    material="steel",
    colour="#141415",
    finish="black",
    refs=[("REARD", "three heads between the sockets"), ("REAR41", "black heads")],
    build=["Round head with a cross recess."],
    unknown=["thread"],
)
P.part(
    "end_screw",
    "Small screw of the end wall",
    "screw",
    dict(dia=est(4.5, "about a third of the letter height on one dark picture", 1), h=est(1.0, "flat head", 0.5)),
    look=dict(type="screw"),
    dims=dict(cross_w=est(2.2, "half the head", 0.5)),
    material="steel",
    colour="#141415",
    finish="black",
    refs=[("END", "one head below the middle of the letters, right end"), ("JOG", "right end")],
    build=["Low head with a cross recess."],
    unknown=["size"],
)
P.part(
    "power_supply",
    "Power supply 5 V with cable",
    "cable",
    dict(
        w=est(75, "plug-in supply, compared with the plugs beside it", 15),
        d=est(45, "plug-in supply", 12),
        h=est(35, "plug-in supply", 10),
    ),
    look=dict(type="accessory"),
    material="black plastic",
    colour="#151516",
    finish="matt",
    refs=[("CABLES", "supply with cable"), ("SPEC", "DC 5 V, 5 W")],
    build=["Small plug-in box with a thin cable; in the box, not on the unit."],
    unknown=["true size", "plug type by country"],
)
P.part(
    "usb_cable",
    "USB cable type A to B",
    "cable",
    dict(w=est(300, "coiled", 80), d=est(250, "coiled", 80), h=est(12, "coiled", 5)),
    dims=dict(cable_dia=est(4.5, "usual USB cable", 0.5)),
    look=dict(type="accessory"),
    material="black PVC",
    colour="#141415",
    finish="matt",
    refs=[("CABLES", "cable with both plugs")],
    build=["Loose cable; in the box, not on the unit."],
    unknown=["length"],
)

# ---- 9. places: case ------------------------------------------------------------------------------------------------------------
P.place("case", "body", f2(W / 2), f2(D / 2), 8.09)
P.place("top_cover", "cover", f2(W / 2), f2(D / 2), 46.8)
E = 27.55
for n, x, y, r in (
    ("rear_left", E, E, 0),
    ("rear_right", 458.1 - E, E, 90),
    ("front_right", 458.1 - E, 296 - E, 180),
    ("front_left", E, 296 - E, 270),
):
    P.place(
        "bumper",
        f"bumper_{n}",
        photo(x, "FLAT", "middle of its 79 mm square", 0.5),
        photo(y, "FLAT", "middle of its 79 mm square", 0.5),
        3.96,
        rot=r,
        parent="body",
    )
    P.place(
        "foot",
        f"foot_{n}",
        drw(29.45 if x < 200 else 458.1 - 29.45, "FRONTD", "F1423 centre", 0.3),
        drw(
            29.4 if y < 100 else 296 - 29.4,
            "FRONTD",
            "as far from the front and rear edge as from the ends: the rubber corner is symmetric",
            1,
        ),
        0,
        parent=f"bumper_{n}",
    )
for i in range(202, 210):
    P.place("plate_screw", f"plate_screw_{i - 201}", T[f"F{i}"].x, T[f"F{i}"].y, 48.0 - 0.05, parent="cover", face="top")
P.place("crossfader_plate", "crossfader_plate", XP.x, XP.y, 46.8, parent="cover")
for i, (x, q) in enumerate(((184.9, "outer"), (197.2, "inner"), (261.4, "inner"), (273.3, "outer"))):
    P.place(
        "crossfader_screw",
        f"crossfader_screw_{i + 1}",
        photo(x, "FLAT", q + " screw", 0.3),
        photo(261.4, "FLAT", "screw line", 0.3),
        48.0,
        parent="crossfader_plate",
        face="top",
    )
for i, (x, zz) in enumerate(
    (
        (71.39, 17.61),
        (91.22, 40.41),
        (99.65, 17.61),
        (119.48, 40.41),
        (276.64, 14.63),
        (294.49, 38.43),
        (308.37, 14.63),
        (326.21, 38.43),
    )
):
    P.place(
        "wall_screw",
        f"wall_screw_{i + 1}",
        drw(x, "REARD", "centre", 0.2),
        0,
        drw(zz, "REARD", "centre", 0.2),
        face="rear",
        parent="body",
    )
for i, x in enumerate((141.79, 217.15, 251.85)):
    P.place(
        "rca_screw",
        f"rca_screw_{i + 1}",
        drw(x, "REARD", "centre", 0.2),
        0,
        drw(27.45, "REARD", "centre", 0.2),
        face="rear",
        parent="body",
    )
P.place(
    "end_screw",
    "end_screw_right",
    458.1,
    photo(148, "END", "below the middle of the letters", 6),
    est(15, "one dark, slanted picture", 4),
    face="right",
    parent="body",
)
P.place("power_supply", "power_supply", 560, -60, 0, shown=False)
P.place("usb_cable", "usb_cable", 640, 200, 0, shown=False)

# ---- 10. places: decks ----------------------------------------------------------------------------------------------------------
WHITE, RED = "#ececec", "#74282b"
PUR, REDL = "#c79bff", "#ff5a52"
LEFTX, RIGHTX = (72.43, 94.25, 116.07, 137.89), (320.38, 342.20, 364.02, 385.84)
DX, PX_, SX = RIGHTX[0] - LEFTX[0], 419.54, 363.99  # right deck against the left: block of four columns, pitch bend, sync column
t = lambda x, i: drw(x, "TOP", i, 0.25)


def deck(s, n, xs, dx, sync, pitch, bend):
    kx = [v for v in xs]
    for i, (nm, lab, p) in enumerate(
        (
            ("fx_select", "SELECT", "encoder_knob"),
            ("fx_control", "CONTROL", "knob"),
            ("sample_select", "SELECT", "encoder_knob"),
            ("sample_volume", "VOLUME", "knob"),
        )
    ):
        at = (t(kx[i] + 0.07, "knob circle"), t(38.74, "knob circle"))
        P.put(
            p,
            f"{s}.{nm}",
            at,
            s,
            f'{"Effect" if i < 2 else "Sample"} {lab.lower()}, deck {n}',
            sublabel=lab,
            manual_ref="VMS4 manual p.9 to 12",
        )
        P.place("knob_dish", f"{s}.{nm}_dish", at[0], at[1], 48.0, parent="cover")
    row = lambda y, L, light: [
        P.put("key_rect", f"{s}.{nm}", (t(kx[i], "key opening"), t(y, "key opening")), s, f"{what}, deck {n}", light=light, **kw)
        for i, (nm, what, kw) in enumerate(L)
    ]
    row(
        59.97,
        (
            ("fx_on", "Effect on/off", dict(sublabel="ON/OFF")),
            ("fx_parameter", "Effect parameter", dict(sublabel="PARAMETER")),
            ("sample_play", "Sample play", dict(sublabel="PLAY")),
            ("sample_rec", "Sample record", dict(sublabel="REC")),
        ),
        REDL,
    )
    row(
        86.75,
        (
            ("loop_in", "Loop in", dict(label="IN")),
            ("loop_out", "Loop out", dict(label="OUT")),
            ("reloop", "Reloop", dict(label="RELOOP")),
            ("smart_loop", "Loop / smart loop", dict(label="LOOP", sublabel="SMART")),
        ),
        PUR,
    )
    row(
        113.53,
        (
            ("shift", "Shift", dict(sublabel="SHIFT")),
            ("vinyl", "Vinyl mode / keylock", dict(label="VINYL", sublabel="KEYLOCK")),
            ("search_back", "Search back / loop half", dict(group_label="SEARCH")),
            ("search_forward", "Search forward / loop double", dict(group_label="SEARCH")),
        ),
        REDL,
    )
    P.put(
        "key_rect",
        f"{s}.sync",
        (t(sync, "F708"), t(38.64, "F708")),
        s,
        f"Sync / pitch range, deck {n}",
        label="SYNC",
        sublabel="RANGE",
        light=PUR,
    )
    for i, y in enumerate((59.97, 77.82, 95.67, 113.53)):
        P.put(
            "key_rect",
            f"{s}.bank{i + 1}",
            (t(sync, "key opening"), t(y, "key opening")),
            s,
            f"Hot cue / sample {i + 1} and {i + 5}, deck {n}",
            label=str(i + 1),
            sublabel=str(i + 5),
            light=PUR,
        )
    P.put(
        "pitch_cap",
        f"{s}.pitch",
        (t(pitch, "slot"), photo(58.65, "FLAT", "middle of the scale, as in the maker picture", 0.5)),
        s,
        f"Pitch fader, deck {n}",
        slot=dict(x=f2(pitch), y0=25.43, y1=91.88, w=1.98),
    )
    for i, x in enumerate(bend):
        P.put(
            "key_square",
            f'{s}.bend_{("down", "up")[i]}',
            (t(x, "key opening"), t(119.73, "key opening")),
            s,
            f'Pitch bend {"-+"[i]}, deck {n}',
            light=REDL,
            group_label="PITCH BEND",
        )
    jx = JL[0] if n == 1 else JRX
    P.put("jog_rim", f"{s}.jog", (t(jx, "jog circles"), t(187.42, "jog circles")), s, f"Jog wheel, deck {n}")
    P.place("jog_plate", f"{s}.jog_plate", t(jx, "jog circles"), t(187.42, "jog circles"), 61.0, parent=f"{s}.jog")
    P.place("jog_hub", f"{s}.jog_hub", t(jx, "jog circles"), t(187.42, "jog circles"), 61.0, parent=f"{s}.jog")
    for i, nm in enumerate(("cue", "play", "pause")):
        P.put(
            f"key_{nm}",
            f"{s}.{nm}",
            (t((30.81, 70.45, 110.12)[i] if n == 1 else (348.17, 387.79, 427.47)[i], "key opening"), t(258.33, "key opening")),
            s,
            f"{nm.title()}, deck {n}",
            **(dict(cap_text="CUE") if nm == "cue" else dict(cap_icon=nm)),
        )
    sx = photo(144.95 if n == 1 else 313.5, "FLAT", "bright edges of the opening", 0.3)
    P.put(
        "touch_strip",
        f"{s}.touch_strip",
        (sx, photo(184.2, "FLAT", "bright edges of the opening", 0.3)),
        s,
        f"Touch strip, deck {n}",
        z_base=45.8,
    )


deck("deck_left", 1, LEFTX, 0, 47.14, 18.78, (12.43, 26.32))
deck("deck_right", 2, RIGHTX, DX, 411.13, 439.50, (431.97, 445.86))

# ---- 11. places: mixer ----------------------------------------------------------------------------------------------------------
MX, RY = (165.24, 196.97, 261.43, 293.20), (38.74, 64.03, 89.32, 114.61)


def mk(p, id, x, y, name, lab):
    P.put(
        p,
        id,
        (t(x, "knob circle"), t(y, "knob circle")),
        "mixer",
        name,
        sublabel=lab,
        scale=dict(ticks_drawn=11, r0=10.1, r1=12.1),
    )
    P.place("knob_dish", id + "_dish", t(x, "knob circle"), t(y, "knob circle"), 48.0, parent="cover")


for c, x in enumerate(MX, 1):
    for y, k in zip(RY, ("gain", "treble", "mid", "bass")):
        mk("knob", f"mixer.{k}_{c}", x, y, f"{k.title()}, channel {c}", k.upper())
    q = (165.17, 196.92, 261.38, 293.12)[c - 1]
    P.put(
        "key_square",
        f"mixer.cue_{c}",
        (t(q, "key opening"), t(147.74, "key opening")),
        "mixer",
        f"Headphone cue, channel {c}",
        sublabel="CUE",
        light=REDL,
    )
    P.put(
        "channel_cap",
        f"mixer.fader_{c}",
        (
            t((165.17, 196.92, 261.38, 293.17)[c - 1], "slot"),
            photo((196.7, 207.4, 200.3, 191.5)[c - 1], "FLAT", "as in the maker picture", 0.5),
        ),
        "mixer",
        f"Channel fader {c}",
        slot=dict(x=(165.17, 196.92, 261.38, 293.17)[c - 1], y0=179.22, y1=230.8, w=1.98),
    )
for y, k, p in zip(RY, ("master", "balance", "booth"), ("knob_master", "knob", "knob")):
    mk(p, f"mixer.{k}", 229.22, y, f"{k.title()} level" if k != "balance" else "Balance", k.upper())
P.put("touchpad", "mixer.touchpad", T["F220"], "mixer", "Touchpad", z_base=45.8)
for i, n in (("F218", "left"), ("F219", "right")):
    P.put("mouse_key", f"mixer.mouse_{n}", T[i], "mixer", f"{n.title()} mouse key / load to deck", sublabel="LOAD", z_base=45.8)
COL = ["#ff2a12"] * 4 + ["#ffc400"] + ["#8fd61e"] * 7
for x, n in ((218.23, "left"), (240.05, "right")):
    P.put(
        "meter_lens",
        f"mixer.meter_{n}",
        (t(x, "segments"), photo(206.9, "FLAT", "bright outline", 0.3)),
        "mixer",
        f"Level meter {n}",
        leds=dict(count=12, pitch=6.105, y0=173.18, columns=[x], w=2.2, d=5.2, colors=COL, shape="rect"),
    )
P.put(
    "crossfader_cap",
    "mixer.crossfader",
    (photo(229.1, "FLAT", "as in the maker picture: middle", 0.4), XS.y),
    "mixer",
    "Crossfader",
    slot=dict(y=f2(XS.y), x0=f2(XS.x0), x1=f2(XS.x1), w=f2(XS.h)),
)

# ---- 12. places: front and rear -------------------------------------------------------------------------------------------------
for m in ("1", "2"):
    P.put(
        "mic_button",
        f"front.mic{m}_on",
        F["F59" if m == "1" else "F76"],
        "front",
        f"Microphone {m} on/off",
        face="front",
        label="ON/OFF",
        manual_ref="VMS4 manual p.13",
    )
    for k in ("gain", "treble", "mid", "bass"):
        P.put(
            "front_knob_red" if k == "gain" else "front_knob",
            f"front.mic{m}_{k}",
            FK[f"mic{m}.{k}"],
            "front",
            f"Microphone {m} {k}",
            face="front",
            label=k.upper(),
        )
for i, (n, w, a, bb) in enumerate(
    (
        ("ch1_input", "Channel 1: USB or analog", "USB", "ANALOG"),
        ("ch2_input", "Channel 2: USB or analog", "USB", "ANALOG"),
        ("ch3_input", "Channel 3: USB or analog", "USB", "ANALOG"),
        ("ch4_input", "Channel 4: USB or analog", "USB", "ANALOG"),
        ("crossfader_reverse", "Crossfader normal or reverse", "NORMAL", "REVERSE"),
        ("outputs_4_8", "4 or 8 outputs", "4 OUT", "8 OUT"),
    )
):
    q = F[SL[n]]
    P.put("slide_switch", f"front.{n}", (q.x0 + 2.78, q.z), "front", w, face="front", side_labels=[a, bb])
P.put("assign_knob", "front.assign_a", FK["assign_a"], "front", "Crossfader side A: assign", face="front", sublabel="ASSIGN")
P.put("assign_knob", "front.assign_b", FK["assign_b"], "front", "Crossfader side B: assign", face="front", sublabel="ASSIGN")
P.put("front_knob", "front.curve", FK["curve"], "front", "Crossfader curve", face="front", sublabel="CURVE")
P.put("front_knob", "front.cue_mix", FK["cue_mix"], "front", "Headphone cue / master mix", face="front", label="CUE MIX")
P.put("front_knob_red", "front.phones_gain", FK["phones_gain"], "front", "Headphone gain", face="front", label="GAIN")
P.put("phones_jack", "front.phones", F["F250"], "front", "Headphones", face="front")
P.put("combo", "rear.mic1", R["F952"], "rear", "Microphone 1", face="rear", sublabel="MIC 1")
P.put("combo", "rear.mic2", R["F953"], "rear", "Microphone 2", face="rear", sublabel="MIC 2")
for n, x, w in (
    ("in1", 134.85, "MIDILOG 1 in"),
    ("in2", 148.73, "MIDILOG 2 in"),
    ("in3", 210.21, "MIDILOG 3 in"),
    ("in4", 224.09, "MIDILOG 4 in"),
    ("master", 244.91, "Master out"),
    ("booth", 258.79, "Booth out"),
):
    for c, zz in (("l", 34.39), ("r", 20.51)):
        P.put(
            "rca_white" if c == "l" else "rca_red",
            f"rear.{n}_{c}",
            (drw(x, "REARD", "circles", 0.15), drw(zz, "REARD", "circles", 0.15)),
            "rear",
            f'{w}, {"left" if c == "l" else "right"}',
            face="rear",
        )
P.put("ground_post", "rear.ground_1", R["F786"], "rear", "Ground, channel 2", face="rear", label="GND")
P.put("ground_post", "rear.ground_2", R["F787"], "rear", "Ground, channel 3", face="rear", label="GND")
P.put("phono_switch", "rear.phono_2", R["F939"], "rear", "Phono or line, channel 2", face="rear", side_labels=["PHONO", "LINE"])
P.put("phono_switch", "rear.phono_3", R["F928"], "rear", "Phono or line, channel 3", face="rear", side_labels=["PHONO", "LINE"])
P.put("xlr_male", "rear.xlr_left", R["F771"], "rear", "Balanced master out, left", face="rear", sublabel="LEFT")
P.put("xlr_male", "rear.xlr_right", R["F754"], "rear", "Balanced master out, right", face="rear", sublabel="RIGHT")
P.put("qstart_jack", "rear.qstart_1", R["F199"], "rear", "Q-START 1", face="rear", label="Q-START")
P.put("qstart_jack", "rear.qstart_2", R["F195"], "rear", "Q-START 2", face="rear", label="Q-START")
P.put("usb_b", "rear.usb", R["F674"], "rear", "USB to the computer", face="rear", sublabel="PC")
P.put("dc_jack", "rear.dc", R["F648"], "rear", "DC 5 V in", face="rear", sublabel="DC 5V")
P.put("power_switch", "rear.power", R["F643"], "rear", "Power", face="rear", label="POWER", side_labels=["ON", "OFF"])


# ---- 13. print on the face plate --------------------------------------------------------------------------------------------------
def word(s, x0, y0, x1, y1, dx=0.0, src="FLAT", grow=0.75, D_=T, face="top", **k):
    """the letters of the drawing inside this field; where the drawing has none, the field read on the straight photo"""
    try:
        q = D_.box(x0 - grow, y0 - grow, x1 + grow, y1 + grow)
        r = [q.x0, q.y0, q.x1, q.y1]
        src = q.src
    except SystemExit:
        r = [x0, y0, x1, y1]
        LOST.append((s, x0))
    r = [f2(r[0] + dx), f2(r[1]), f2(r[2] + dx), f2(r[3])]
    P.text(s, r, src, face=face, color=k.pop("color", WHITE), **k)


LOST = []


def tag(s, r, dx=0.0, src="TOP", face="top", **k):
    P.print(
        "printed_box",
        [f2(r[0] + dx), f2(r[1]), f2(r[2] + dx), f2(r[3])],
        src,
        face=face,
        text=s,
        text_color="#2a2a2c",
        color=WHITE,
        corner_r=0.5,
        **k,
    )


def ring(sign, x, y, w, h):
    P.print(
        "printed_box",
        [f2(x - w / 2), f2(y - h / 2), f2(x + w / 2), f2(y + h / 2)],
        "FLAT",
        text=sign,
        text_color="#1b1b1c",
        color=WHITE,
        corner_r=f2(h / 2 - 0.05),
        note="white oval with a black sign",
    )


for n, dx, sy, bend0, pitch in ((1, 0.0, 0.0, 0.0, 18.78), (2, DX, SX, PX_, 439.50)):
    for s, *q in (
        ("SELECT", 66.9, 49.7, 77.9, 52.7),
        ("CONTROL", 87.6, 49.7, 100.7, 52.7),
        ("SELECT", 110.6, 49.7, 121.4, 52.7),
        ("VOLUME", 131.9, 49.7, 143.9, 52.7),
        ("ON/OFF", 66.8, 64.8, 78, 67.7),
        ("PARAMETER", 85.4, 64.8, 102.6, 67.7),
        ("PLAY", 112.2, 64.8, 119.5, 67.7),
        ("REC", 135, 64.8, 140.5, 67.7),
        ("LOOP", 98.2, 72.6, 111.8, 76.7),
        ("IN", 70.8, 78.9, 74, 81.6),
        ("OUT", 91.3, 78.9, 97.5, 81.6),
        ("RELOOP", 109.7, 78.9, 122.3, 81.6),
        ("LOOP", 133.6, 78.9, 142, 81.6),
        ("VINYL", 90.2, 105.6, 98.4, 108.3),
        ("SEARCH", 120.7, 105.6, 133.2, 108.3),
        ("EFFECT", 76, 25.7, 90.2, 28),
        ("SAMPLE", 119.1, 25.7, 134.8, 28),
    ):
        word(s, *q, dx=dx)
    word("SYNC", 42.2, 30.6, 51.7, 33.3, dx=sy)
    for s, a, c in (("1", 52.3, 55.2), ("2", 70.2, 73.1), ("3", 88.3, 91.3), ("4", 106.3, 109.1)):
        word(s, 45.9, a, 48.4, c, dx=sy, grow=0.5)
    word("PITCH BEND", 10.9, 111.5, 27.5, 114.3, dx=bend0)
    for s, i in (
        ("IN", "F3152"),
        ("OUT", "F3155"),
        ("RELOOP", "F3160"),
        ("SMART", "F3171"),
        ("SMART", "F3221"),
        ("SHIFT", "F109"),
        ("KEYLOCK", "F123"),
        ("\u00f72", "F134"),
        ("\u00d72", "F136"),
        ("LOOP", "F115"),
    ):
        k = (
            dict(note="second use of the key with SHIFT")
            if s[0] not in "\u00f7\u00d7"
            else dict(note=f"reads {s} between two halves of a loop sign: a bracket with an arrow at each side")
        )
        tag(s, [float(v) for v in T[i].rect], dx, **k)
    for s, i in (("RANGE", "F3497"), ("5", "F719"), ("6", "F716"), ("7", "F714"), ("8", "F710")):
        tag(s, [float(v) for v in T[i].rect], sy)
    for x in (12.12, 26.25):
        ring("\u2212" if x < 20 else "+", x + bend0, 127.85, 4.1, 4.1)
    ring("\u2212", pitch, 22.8, 3.9, 3.0)
    ring("+", pitch, 93.8, 3.9, 3.0)
    for a in (
        [[114.1, 107.0], [116.1, 105.7], [116.1, 108.3]],
        [[116.2, 107.0], [118.4, 105.7], [118.4, 108.3]],
        [[139.8, 107.0], [137.7, 105.7], [137.7, 108.3]],
        [[137.6, 107.0], [135.5, 105.7], [135.5, 108.3]],
    ):
        P.print(
            "printed_icon",
            [f2(min(p[0] for p in a) + dx), 105.7, f2(max(p[0] for p in a) + dx), 108.3],
            "FLAT",
            icon="filled triangle",
            outline=[[f2(p[0] + dx), p[1]] for p in a],
            color=WHITE,
        )
    for a, c, g in ((61.46, 105.17, [75.0, 91.2]), (105.17, 148.87, [118.0, 135.9])):
        P.print(
            "printed_frame",
            [f2(a + dx), 27.43, f2(c + dx), 69.09],
            "TOP",
            color=WHITE,
            line_mm=0.55,
            corner_r=2.2,
            gaps_top=[[f2(g[0] + dx), f2(g[1] + dx)]],
            note="white frame; its name stands in the gap of the rear line",
        )
    for a, c in ((80.0, 86.4), (101.9, 108.2), (123.7, 130.0)):
        P.print(
            "printed_line",
            [f2(a + dx), 86.5, f2(c + dx), 87.0],
            "FLAT",
            points=[[f2(a + dx), 86.75], [f2(c + dx), 86.75]],
            line_mm=0.5,
            color=WHITE,
            note="VMS4.1 only: dash between the loop keys",
        )
    bars = []
    seen = set()
    for i in range(594, 674):
        q = T.F[f"F{i}"]
        side = q["x"] > 18.78
        k = (side, round(q["y"], 1))
        if k in seen:
            continue
        seen.add(k)
        long = q["h"] > 0.5
        x0, x1 = (20.35, q["x1"]) if side else (q["x0"], 17.2)
        bars.append((f2(x0 + pitch - 18.78), f2(q["y"]), f2(x1 + pitch - 18.78), f2(q["y"]), long))
    for long in (0, 1):
        P.print(
            "printed_lines",
            [f2(pitch - 5.6), 27.9, f2(pitch + 5.6), 89.4],
            "TOP",
            points=[list(v[:4]) for v in bars if v[4] == bool(long)],
            line_mm=0.7 if long else 0.35,
            color=WHITE,
            note="pitch scale, a gap of about 0.6 mm to the slot",
        )
    P.print(
        "printed_line",
        [f2(pitch - 6.9), 58.35, f2(pitch + 6.9), 58.9],
        "TOP",
        points=[[f2(pitch - 6.9), 58.62], [f2(pitch + 6.9), 58.62]],
        line_mm=0.55,
        color=WHITE,
        note="centre mark",
    )
for i, (x, n) in enumerate(((153.3, "1"), (183.9, "2"), (248.5, "3"), (280.0, "4"))):
    word(f"MIDILOG {n}", x, 19.4, x + (24.0, 26.0, 25.8, 26.4)[i], 23.4, grow=0.4)
for x, words in [(x, ("GAIN", "TREBLE", "MID", "BASS")) for x in MX] + [(229.22, ("MASTER", "BALANCE", "BOOTH"))]:
    for y, s in zip(RY, words):
        hw_ = dict(GAIN=2.95, TREBLE=4.45, MID=2.35, BASS=3.45, MASTER=4.75, BALANCE=5.0, BOOTH=3.85)[s]
        word(s, x - hw_, y + 10.6, x + hw_, y + 13.1, grow=0.55)
        a, c = ("L", "R") if s == "BALANCE" else ("0", "10")
        P.text(a, [f2(x - 7.95), f2(y + 10.7), f2(x - 6.6), f2(y + 13.0)], "FLAT", color=WHITE)
        P.text(c, [f2(x + (6.6 if c == "R" else 5.9)), f2(y + 10.7), f2(x + 8.1), f2(y + 13.0)], "FLAT", color=WHITE)
        P.print(
            "printed_ticks",
            [f2(x - 12.1), f2(y - 12.1), f2(x + 12.1), f2(y + 10.6)],
            "FLAT",
            centre=[x, y],
            r0=10.1,
            r1=12.1,
            marks=[[a, 1.0] for a in range(-150, 151, 30)],
            color=WHITE,
            note="eleven short bars with round ends",
        )
for x in (165.17, 196.92, 261.38, 293.12):
    word("CUE", x - 2.4, 153.7, x + 2.4, 156.0, grow=0.5)
for x in (165.17, 196.92, 261.38, 293.17):
    L = []
    for y, a in (
        (182.17, 11.1),
        (186.82, 10.3),
        (191.46, 9.55),
        (195.6, 8.75),
        (200.2, 9.3),
        (205.3, 8.3),
        (210.05, 6.4),
        (214.7, 5.6),
        (219.35, 4.7),
        (223.54, 4.0),
    ):
        L += [[f2(x - a), y, f2(x - 1.45), y], [f2(x + 1.45), y, f2(x + a), y]]
    P.print(
        "printed_lines",
        [f2(x - 11.1), 182.0, f2(x + 11.1), 223.8],
        "FLAT",
        points=L,
        line_mm=0.45,
        color=WHITE,
        note="ten lines on each side of the slot, shorter toward the player",
    )
for i, s in enumerate(
    ("+10", "+7", "+4", "+2", "0", "\u22122", "\u22124", "\u22127", "\u221210", "\u221220", "\u221230", "\u221240")
):
    c, a, e = (
        173.35 + 6.105 * i,
        (226.0, 226.7, 226.7, 226.8, 228.6, 226.8, 226.8, 226.8, 226.1, 225.3, 225.3, 225.3)[i],
        (232.1, 231.3, 231.4, 231.5, 231.6, 231.6, 231.6, 231.4, 232.1, 232.8, 232.8, 232.9)[i],
    )
    P.text(s, [a, f2(c - 1.45), e, f2(c + 1.45)], "FLAT", color=WHITE)
for i in ("F210", "F4530"):
    tag("LOAD", [float(v) for v in T[i].rect])
XT = [203.05 + 5.28 * i for i in range(11)]
P.print(
    "printed_lines",
    [202.8, 249.2, 256.1, 273.3],
    "FLAT",
    points=[[f2(x), a, f2(x), c] for x in XT for a, c in ((249.3, 259.2), (263.0, 273.2))],
    line_mm=0.6,
    color=WHITE,
    level=0.03,
    note="eleven lines on the crossfader plate, above and below the slit",
)
arc = lambda cx, cy, r, a0, a1, n=7: [
    [
        f2(cx + r * __import__("math").sin(__import__("math").radians(a0 + (a1 - a0) * i / (n - 1)))),
        f2(cy - r * __import__("math").cos(__import__("math").radians(a0 + (a1 - a0) * i / (n - 1)))),
    ]
    for i in range(n)
]
C = 229.3
mir = lambda L: [[f2(2 * C - a), c] for a, c in L][::-1]
outer = [[0.6, 20.8]] + arc(147.6, 25.3, 4.5, 0, 90) + arc(162.1, 138.0, 10, 270, 180)
P.print(
    "printed_path",
    [0.6, 20.8, 457.5, 148.0],
    "FLAT",
    points=outer + mir(outer),
    line_mm=0.5,
    color=RED,
    note="VMS4.1 only (the VMS4 has a grey band here); runs behind the CUE keys and the touchpad",
)
inner = [[181.3, 19.6]] + arc(194.0, 128.0, 12.7, 270, 180)
P.print(
    "printed_path",
    [181.3, 19.6, 208.1, 140.7],
    "FLAT",
    points=inner + [[208.0, 140.7]],
    line_mm=0.5,
    color=RED,
    note="ends at the touchpad",
)
P.print(
    "printed_path",
    [250.2, 19.6, 277.6, 140.7],
    "FLAT",
    points=[[250.4, 140.7]] + mir(inner),
    line_mm=0.5,
    color=RED,
    note="ends at the touchpad",
)
low = [[0.6, 274.4], [167.4, 274.4], [176.4, 261.0], [180.2, 261.0]]
P.print("printed_path", [0.6, 261.0, 180.3, 274.4], "FLAT", points=low, line_mm=0.5, color=RED, note="VMS4.1 only")
P.print("printed_path", [278.2, 261.0, 457.5, 274.4], "FLAT", points=mir(low), line_mm=0.5, color=RED, note="VMS4.1 only")
P.brand([11.0, 9.0, 127.3, 17.6], "FLAT", "maker name, rear left")
P.brand([413.3, 4.0, 454.6, 17.0], "FLAT", 'model name and "digital work station" field, rear right')
P.brand([427.2, 277.3, 450.6, 292.8], "FLAT", "sound chip mark on a black field, VMS4.1 only")
for s in ("deck_left", "deck_right"):
    x = 30.81 if s == "deck_left" else 348.17
    P.text("CUE", [f2(x - 6.4), 255.7, f2(x + 6.6), 260.9], "FLAT", color="#101010", on=f"{s}.cue")
    x = 70.45 if s == "deck_left" else 387.79
    q = [[f2(x - 3.9), 255.9], [f2(x + 2.7), 258.35], [f2(x - 3.9), 260.8]]
    P.print("printed_icon", [q[0][0], 255.9, q[1][0], 260.8], "FLAT", icon="play", outline=q, color="#101010", on=f"{s}.play")
    x = 110.12 if s == "deck_left" else 427.47
    P.print(
        "printed_icon",
        [f2(x - 2.2), 255.9, f2(x + 2.2), 260.8],
        "FLAT",
        icon="pause",
        outlines=[
            [[f2(x + a), 255.9], [f2(x + a + 1.4), 255.9], [f2(x + a + 1.4), 260.8], [f2(x + a), 260.8]] for a in (-2.2, 0.8)
        ],
        color="#101010",
        on=f"{s}.pause",
    )

# ---- 14. print on the front wall ------------------------------------------------------------------------------------------------
fw = lambda s, x0, z0, x1, z1, **k: word(s, x0, z0, x1, z1, D_=F, face="front", src="U2", **k)
for m, dz in ((1, 0.0), (2, -17.85)):
    for s, a, c in (
        ("ON/OFF", 74.0, 85.8),
        ("GAIN", 89.2, 97.1),
        ("TREBLE", 106.2, 119.3),
        ("MID", 135.2, 141.1),
        ("BASS", 153.0, 163.0),
    ):
        fw(s, a, 43.0 + dz, c, 45.1 + dz, grow=0.4)
    r = [float(v) for v in F["F464" if m == 1 else "F469"].rect]
    tag(f"MIC {m}", r, src="FRONTD", face="front")
    for k in ("gain", "treble", "mid", "bass"):
        x, zz = FK[f"mic{m}.{k}"]
        P.print(
            "printed_ticks",
            [f2(x - 6), f2(zz - 7.5), f2(x + 6), f2(zz + 8.6)],
            "FRONTD",
            face="front",
            centre=[f2(x), f2(zz)],
            r0=7.0,
            r1=8.4,
            marks=[[-140, 0.7], [0, 0.7], [140, 0.7]],
            color=WHITE,
        )
for n, a2, w2, a, bb in (
    ("CH1", 1.3, 5.2, (182.8, 188.2), (191.5, 201.8)),
    ("CH2", 0.6, 6.7, (207.5, 212.9), (216.3, 226.5)),
    ("CH3", 0.7, 6.4, (232.4, 237.8), (241.0, 251.5)),
    ("CH4", 0.6, 6.6, (257.0, 262.5), (265.7, 276.2)),
):
    P.text(n, [f2(a[1] + a2), 43.1, f2(a[1] + a2 + w2), 45.1], "U2", face="front", color=WHITE)
    P.text("USB", [a[0], 40.4, a[1], 42.0], "U2", face="front", color=WHITE)
    P.text("ANALOG", [bb[0], 40.4, bb[1], 42.0], "U2", face="front", color=WHITE)
for s, a, c, z0 in (
    ("NORMAL", 281.0, 291.8, 40.4),
    ("REVERSE", 294.0, 306.4, 40.4),
    ("4 OUT", 220.2, 227.7, 25.2),
    ("8 OUT", 230.8, 238.3, 25.2),
):
    P.text(s, [a, z0, c, f2(z0 + 1.7)], "U2", face="front", color=WHITE)
for x in (204.25, 253.85):
    d = x - 204.25
    for s, a, z0, c, z1 in (
        ("OFF", 190.0, 21.0, 194.2, 22.6),
        ("CH1", 192.3, 25.7, 196.4, 27.3),
        ("CH2", 194.5, 29.2, 199.7, 30.8),
        ("CH3", 202.1, 30.9, 207.1, 32.5),
        ("CH4", 209.2, 29.2, 214.2, 30.8),
    ):
        P.text(s, [f2(a + d), z0, f2(c + d), z1], "U2", face="front", color=WHITE)
    P.print(
        "printed_ticks",
        [f2(x - 9), 21.4, f2(x + 5), 30.6],
        "FRONTD",
        face="front",
        centre=[f2(x), 21.48],
        r0=7.3,
        r1=8.9,
        marks=[[-86, 0.6], [-58, 0.6], [-29, 0.6], [0, 0.6], [29, 0.6]],
        color=WHITE,
    )
    fw("ASSIGN", 197.6 + d, 11.5, 210.8 + d, 13.6, grow=0.4)
P.text("CF A", [180.5, 20.8, 187.7, 22.8], "U2", face="front", color=WHITE)
P.text("CF B", [265.9, 20.5, 273.0, 22.6], "U2", face="front", color=WHITE)
fw("CURVE", 287.3, 11.5, 298.7, 13.6, grow=0.4)
fw("CUE MIX", 310.7, 31.8, 324.7, 34.0, grow=0.4)
fw("CUE", 306.6, 11.5, 313.3, 13.6, grow=0.4)
fw("MASTER", 317.7, 11.5, 332.1, 13.6, grow=0.3)
fw("GAIN", 338.4, 31.8, 346.8, 34.0, grow=0.4)
fw("0", 335.2, 11.6, 336.7, 13.6, grow=0.3)
fw("10", 348.3, 11.6, 351.4, 13.6, grow=0.3)
for x in (317.8, 342.6):
    P.print(
        "printed_ticks",
        [f2(x - 6), 14, f2(x + 6), 30.6],
        "FRONTD",
        face="front",
        centre=[x, 21.48],
        r0=7.3,
        r1=8.7,
        marks=[[-140, 0.7], [0, 0.7], [140, 0.7]],
        color=WHITE,
    )
for cx_, cz_, L in (
    (284.0, 23.4, [[[-1.5, 0.8], [1.5, 0.8]], [[-1.6, -1.0], [-0.2, 0.9], [1.5, 1.0]], [[1.6, -1.0], [0.2, 0.9], [-1.5, 1.0]]]),
    (293.0, 29.9, [[[-1.6, 0.9], [1.6, 0.9]], [[-1.5, -1.0], [-0.5, 0.8]], [[1.5, -1.0], [0.5, 0.8]]]),
    (302.0, 23.2, [[[-1.6, 0.8], [1.6, 0.8]], [[-1.5, -0.8], [-1.2, 0.8]], [[1.5, -0.8], [1.2, 0.8]]]),
):
    for q in L:
        P.print(
            "printed_path",
            [f2(cx_ - 1.6), f2(cz_ - 1), f2(cx_ + 1.6), f2(cz_ + 1)],
            "FRONTD",
            face="front",
            points=[[f2(cx_ + a), f2(cz_ + c)] for a, c in q],
            line_mm=0.35,
            color=WHITE,
            note="curve sign",
        )
P.print(
    "printed_icon",
    [float(v) for v in F["F338"].rect],
    "FRONTD",
    face="front",
    icon="headphones",
    outline=[[f2(a), f2(c)] for a, c in F["F338"].pts],
    color=WHITE,
)

# ---- 15. print on the rear wall and the ends ------------------------------------------------------------------------------------
rw = lambda s, x0, z0, x1, z1, **k: word(s, x0, z0, x1, z1, D_=R, face="rear", src="REAR41", **k)
for s, *q in (
    ("MIC 1", 77.4, 13.8, 85.1, 15.9),
    ("MIC 2", 104.9, 13.8, 114.2, 15.9),
    ("MIDILOG 1", 129.4, 41.1, 144.1, 43.2),
    ("MIDILOG 2", 146.1, 41.1, 161.3, 43.2),
    ("MIDILOG 3", 197.6, 41.1, 212.3, 43.2),
    ("MIDILOG 4", 214.2, 41.1, 229.2, 43.2),
    ("LINE", 132.1, 11.5, 137.7, 13.2),
    ("PHONO/LINE", 140.5, 11.5, 157.0, 13.2),
    ("PHONO/LINE", 201.9, 11.5, 218.5, 13.2),
    ("LINE", 221.3, 11.5, 226.9, 13.2),
    ("GND", 166.8, 40.1, 170.3, 41.0),
    ("GND", 188.6, 40.1, 192.1, 41.0),
    ("PHONO", 159.1, 14.3, 168.2, 16.0),
    ("LINE", 172.4, 14.3, 178.0, 16.0),
    ("PHONO", 180.9, 14.3, 190.0, 16.0),
    ("LINE", 194.2, 14.3, 199.8, 16.0),
    ("OUTPUT", 244.9, 41.1, 258.8, 43.2),
    ("MASTER", 237.8, 11.5, 252.0, 13.5),
    ("BOOTH", 254.0, 11.5, 265.5, 13.5),
    ("OUTPUT", 278.6, 41.1, 292.5, 43.2),
    ("BALANCED", 305.9, 41.1, 323.3, 43.2),
    ("LEFT", 281.4, 11.5, 289.9, 13.5),
    ("RIGHT", 312.2, 11.5, 322.4, 13.5),
    ("Q-START", 334.6, 39.2, 349.6, 41.2),
    ("Q-START", 352.5, 39.2, 367.5, 41.2),
    ("POWER", 376.4, 39.2, 389.2, 41.2),
    ("ON", 370.2, 33.9, 375.0, 35.9),
    ("OFF", 368.1, 18.9, 375.0, 21.0),
    ("PC", 340.0, 10.5, 344.4, 12.5),
    ("DC 5V", 354.7, 10.4, 365.4, 12.5),
):
    rw(s, *q, grow=0.35)
for x in (127.2, 231.9, 266.5):
    rw("L", x - 0.75, 33.4, x + 0.75, 35.4, grow=0.4)
    rw("R", x - 1, 19.5, x + 1, 21.5, grow=0.4)
for i in ("F350", "F351", "F425", "F426", "F559", "F561"):
    q = R[i]
    P.print(
        "printed_path",
        [f2(v) for v in q.rect],
        "REARD",
        face="rear",
        points=[[f2(a), f2(c)] for a, c in simplify([list(p) for p in q.pts], 0.05)],
        line_mm=0.5,
        color=WHITE,
        note="end of a white frame",
    )
P.print(
    "printed_lines",
    [158.4, 12.4, 331.6, 42.1],
    "REARD",
    face="rear",
    points=[[158.4, 12.4, 200.5, 12.4], [162.1, 42.1, 196.8, 42.1], [291.3, 12.4, 311.5, 12.4], [293.4, 42.1, 304.9, 42.1]],
    line_mm=0.5,
    color=WHITE,
    note="long lines of the white frames",
)
for a, s in ((168.55, -1), (190.38, 1)):
    P.print(
        "printed_path",
        [f2(min(a, a + s * 14)), 22.6, f2(max(a, a + s * 14)), 28.05],
        "REARD",
        face="rear",
        points=[[f2(a + s * 14.05), 28.03], [f2(a + s * 3.2), 28.03], [f2(a + s * 1.0), 27.2], [a, 25.2], [a, 22.8]],
        line_mm=0.5,
        color=WHITE,
        note="line from the sockets to their phono/line switch",
    )
for a in (168.55, 190.38):
    P.print(
        "printed_lines",
        [f2(a - 2), 28.4, f2(a + 3), 32.1],
        "REARD",
        face="rear",
        points=[
            [a, 32.0, a, 30.1],
            [f2(a - 1.9), 30.1, f2(a + 1.9), 30.1],
            [f2(a - 1.6), 30.1, f2(a - 0.2), 28.6],
            [f2(a), 30.1, f2(a + 1.4), 28.6],
            [f2(a + 1.6), 30.1, f2(a + 3), 28.6],
        ],
        line_mm=0.3,
        color=WHITE,
        note="ground sign",
    )
P.print(
    "printed_icon",
    [380.7, 11.0, 384.7, 15.6],
    "REARD",
    face="rear",
    icon="crossed-out bin with a bar below it",
    color=WHITE,
    outlines=[
        [[381.2, 11.0], [384.3, 11.0], [384.3, 11.7], [381.2, 11.7]],
        [[381.7, 12.4], [383.9, 12.4], [384.3, 15.0], [381.3, 15.0]],
    ],
)
P.brand([79.5, 18.8, 213.0, 31.2], "JOG", "maker name across the right end, white letters 12 mm high", face="right")
P.brand([68.0, 18.5, 215.0, 31.2], "HERO", "maker name across the left end, white letters 12 mm high", face="left")

# ---- 16. spare parts, cameras, words --------------------------------------------------------------------------------------------
IMG, PG = "https://cdn.shopify.com/s/files/1/0747/4102/2962/files/", "https://www.adj.com/products/"
for part, no, page, shows in (
    (["bumper", "foot"], "Z-EXRUBD0061", "rubber-foot-for-vms4", "the rubber corner with its foot"),
    ("top_cover", "Z-VMS4.1-FP", "soi-face-plate-for-vms4-1", "the bare printed face plate of the VMS4.1"),
    (["pitch_cap"], "Z-APDD006008", "60mm-pitch-fader-for-vms4", "the 60 mm pitch fader on its board"),
    ("channel_cap", "Z-APDD006009", "45mm-channel-fader-for-vms4", "the 45 mm channel fader on its board"),
    ("crossfader_plate", "Z-APDD006021", "cross-fader-plate-for-vms4", "the crossfader plate"),
    ("crossfader_cap", "Z-APDD006022", "cross-fader-for-vms4", "the crossfader with its plate"),
    ("key_rect", "Z-KPRRD00061", "soi-12-button-silicon-knob-for-vms4", "mat of twelve keys"),
    (["key_rect", "key_square"], "Z-KPRRD00062", "soi-5-button-silicon-knob-for-vms4", "mat of five keys"),
    (["key_cue", "key_play", "key_pause"], "Z-KPRRD00065", "soi-3-button-silicon-knob-for-vms4", "mat with CUE, play and pause"),
    ("jog_plate", "Z-EXINDD0061", "sensing-plate-for-vms4", "sensing plate below the jog wheel"),
    ("mouse_key", "Z-APDD006018", "mouse-pad-pcb-for-vms4", "board of the touchpad and its keys"),
    ("phones_jack", "Z-APDD006017", "headphone-output-pcb-for-vms4-vms2", "board of the headphone jack"),
    ("qstart_jack", "Z-APDD006012", "q-start-pcb-for-vms4", "board of the Q-START jacks"),
    ("power_switch", "Z-SW18210001", "4pin-power-switch-for-vms4", "the rocker switch"),
    ("power_supply", "Z-6VDC-1A", "power-supply-for-vms4-1-vms2", "the power supply"),
    ("usb_cable", "Z-WR28240201", "use-z-3017013089-usb-cable-for-vms4", "the USB cable"),
    ("knob", "Z-VR6B104815", "b104-7pin-treble-mid-bass-pot-for-vms4", "the pot under the tone knobs"),
    ("encoder_knob", "Z-SW04110004", "3pin-effect-pot-for-vms4", "the encoder under the SELECT knobs"),
    ("assign_knob", "Z-SW17110001", "10pin-assign-pot-for-vms4", "the switch under the ASSIGN knobs"),
):
    P.spare(part, no, IMG + no + (".jpg" if no.endswith("FP") else "_1.jpg"), PG + page, shows)
P.flat_file(
    "FLAT",
    "work/flat.json",
    note="The camera of the maker picture stands about 1.5 m above the plate, so tall pieces lean outward by up to 1 %.",
)
P.camera_file("HERO", "work/cam-hero.json", note="VMS4 of 2010, the same housing")
P.camera_file("U1", "work/cam-u1.json")
P.camera_file("U2", "work/cam-u2.json")
P.gaps = [
    "bottom: no picture of the whole underside was found, only the strip behind the front edge (VMS4, a long narrow slot below the crossfader, small screws). Screws, vents, labels and the inner outline of the rubber corners are open.",
    "inside: no picture of the inside was found; the service manual on elektrotanya (americanaudio_vms4.rar) asks for a login, so it was left alone.",
    "left and right: no straight picture of an end; the right end is seen at an angle on two photos of the VMS4, the left end was laid flat from the solved maker picture (1.5 px per mm). The small end screw is an estimate.",
    "Scale: everything hangs on the published width of 482 mm, taken over the rubber bumpers. Standard parts in the drawings (phono pitch 13.88 for 14.0, knob pitch 25.29 for 25.4, case 39.9 for 40) hint that all may be 0.3 to 0.9 % larger.",
    "Published depth 325 mm (12.75 inch) against 320 mm in the drawings and in three solved pictures; 320 is used. Published height 40 mm is the steel case alone; from desk to knob tops it is 66 mm (the list value 65).",
    "The to-scale drawings come from the VMS4 manual of 2010. The VMS4.1 pictures lie on them within 0.2 mm, so the places are the same; print that differs is read from VMS4.1 pictures.",
    "Estimates: sheet thickness, depth of the knob dishes, groove depth of the jog top, how far slide switch, USB, DC and XLR stand out of the rear wall, size of the power supply and the cable.",
    "The small pictures of the spare part shop have no scale and were not measured; several shops (thomann, zzounds, bhphotovideo, ebay, guitarcenter) refused the reader and were left alone.",
    "Feet: their place in y is taken from the symmetry of the rubber corner.",
    "end_screw, power_supply and usb_cable: width and depth are estimates, no picture shows them with a scale.",
    "Rear wall: no solved camera looks at it; proved on the 512 px straight maker picture (1 px per mm) and on how far things stand out behind the plate in the straight top picture.",
]
P.brief = dict(
    summary="Heavy 4-channel, 2-deck controller: a flat gloss black steel box with rubber corners, 29 lit milky keys, 21 grooved knobs with lit pointers and two jog wheels with two rows of strobe dots.",
    start_from="Shares sockets, faders and knob rules with other packets; the housing is its own.",
    new_shapes=[
        "rubber corner bumper with a sunk band and 45 degree cuts",
        "grooved knob with a clear pointer rib that runs over the top and down the side",
        "roof-shaped fader cap with a white line over the ridge and down both ends",
        "jog wheel with two dotted rows (60 and 70) on a sloping band and a ribbed rubber top",
    ],
)
P.play = [
    "CUE, play and pause: three keys in front of each jog wheel.",
    "Jog wheel: with VINYL lit the touch of the rubber top stops the track, else it bends the pitch.",
    "LOOP row: IN, OUT, RELOOP, LOOP; with SHIFT the white fields count.",
    "1 to 4: hot cues; with SHIFT 5 to 8.",
    "Mixer: GAIN, TREBLE, MID, BASS for four channels, CUE sends a channel to the headphones.",
    "Front: two microphone strips, input switch for every channel, crossfader assign, curve and reverse, headphone mix and level.",
    "LOAD: the two fields below the touchpad are its mouse keys; with SHIFT they load the deck.",
]
if LOST and "-v" in sys.argv:
    print("words not in the drawing, read on a photo:", LOST)
if __name__ == "__main__":
    a = [v for v in sys.argv[1:] if v != "-v"]
    sys.exit(0 if P.write(a[0] if a else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1)
