"""Akai Professional AFX packet. Run it from the packet folder:
     /home/user/envs/measure/bin/python tools/packet.py            (needs the private raw folder; see sources.json)
x, y and plan sizes come from the vector drawing on page 4 of the maker's guide (proved on a straight photo of a real unit), heights from the
straight picture of the left end, checked with a solved photo of a real unit from the rear and above."""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "akai-afx"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
sin, cos = lambda a: math.sin(math.radians(a)), lambda a: math.cos(math.radians(a))
r2 = lambda L: [[round(float(v), 2) for v in q] for q in L]

# ---- 1. sources ----------------------------------------------------------------------------------------------------------
G = "manual/download_110171_1.pdf"
P.source("G4", G, page=4, title="User guide v1.1 p.4: top view drawing with numbers", tag="drw", tol=0.15)
P.source("G38", G, page=38, title="User guide v1.1 p.38: technical specifications")
SE, AF, DJ, SN, NI = "sera_akai-pro-afx-", "audiofanzine_akai-professional-afx-", "djworx_", "sonovente_45628", "nitrocdn_"
P.source("FLAT", SE + "top-down-flat-xl.jpg", title="Maker press picture, straight-on top view, 1800 px", tag="photo", tol=0.3)
P.source(
    "ANGLE", SE + "top-down-angle-xl.jpg", title="Maker press picture from the front and above, 1800 px", tag="photo", tol=0.4
)
P.source(
    "REAR_R",
    SE + "reverse-xl.jpg",
    title="Maker press picture from the rear and above, 1800 px (early model: other rear print and lock slot)",
    tag="photo",
    tol=0.4,
)
P.source("HERO", SE + "hero-shot-xl.jpg", title="Maker press picture, low three-quarter view, 1800 px")
P.source("RENDER", DJ + "akai-afx-orther.jpg", title="Maker press picture, three-quarter view from the left, 2000 px")
P.source(
    "END",
    SN + "_5_9f7790.jpg",
    title="Shop copy of a maker picture, straight view of the left end, 1000 px",
    tag="photo",
    tol=0.3,
)
P.source("UNIT_T", AF + "6476941.jpg", title="Used unit switched on, straight from above, 4032 px", tag="photo", tol=0.25)
P.source("UNIT_T2", AF + "6886518.jpg", title="Used unit switched off, from above, 4032 px")
P.source("UNIT_B", AF + "6886519.jpg", title="Used unit from the rear and above, 4032 px", tag="photo", tol=0.2)
P.source("UNIT_L", AF + "6886520.jpg", title="Used unit, left end and its cable, 4032 px")
P.source("UNDER", AF + "6886521.jpg", title="Used unit, whole underside, 4032 px", tag="photo", tol=0.5)
P.source("UNIT_BOX", AF + "6476942.jpg", title="Used unit in its box, 4032 px")
P.source("CLOSE1", DJ + "afx-closeup-1.jpg", title="Magazine close-up of the lit pads, keys and knobs, 2000 px")
P.source("CLOSE3", DJ + "afx-closeup-3.jpg", title="Magazine close-up, 2000 px")
P.source("HERO_D", DJ + "afx-hero-shot.jpg", title="Magazine photo of the test unit")
P.source("VIEW2", DJ + "afx-view2.jpg", title="Magazine photo, rear of the test unit")
for i in range(1, 21):
    P.source(f"SPIN{i:02d}", f"{SN}-{i}.jpg", title=f"Shop turntable photo {i} of 20 of a real unit, 780 px")
P.source("LEDS", NI + "AFX-LED.png", title="Magazine close-up of the lights")
P.source("STRIP", NI + "AFX-strip.png", title="Magazine close-up of the touch strip")
P.source("PADS", NI + "afx-pads.jpg", title="Magazine close-up of the pads")

T4 = lambda v, how, tol=0.12: drw(v, "G4", how, tol)
E = lambda v, how, tol=0.3: photo(v, "END", how, tol)
B = lambda v, how, tol=0.3: photo(v, "UNIT_B", how + "; camera solved on 19 printed labels", tol)
U = lambda v, how="photo from below, perspective taken out with the case outline", tol=0.5: photo(v, "UNDER", how, tol)

# ---- 2. body -------------------------------------------------------------------------------------------------------------
W = T4(
    133.4, "outline of the case; the scale of the drawing is set so that both published roundings hold: 13.3 cm and 5.3 in", 0.5
)
D = T4(252.76, "outline of the case at the same scale; published 25.4 cm / 10.0 in", 0.7)
FOOT = E(3.3, "sole to flat underside")
H = E(30.5, "desk to top face; line fit of the whole outline, every edge within 0.4 px", 0.4)
JOINT, LOWTOP = E(12.35, "lower edge of the black upper half; the photo of the real unit from the rear gives 12.4"), E(
    11.95, "upper edge of the red lower half"
)
BAND = E(8.95, "lower edge of the upright red band")
CH_W, CH_H = T4(2.25, "chamfer round the top face, seen from above", 0.1), E(2.35, "chamfer, measured down the wall", 0.25)
FXH, BTH, PAH = (
    E(18.2, "top face to the top of an FX knob"),
    E(16.9, "top face to the top of a BEAT knob"),
    E(19.3, "top face to the top of the PARAMETER knob"),
)
FEET = [("rear_left", 18.0, 16.4), ("rear_right", 115.4, 16.4), ("front_left", 18.0, 234.9), ("front_right", 115.4, 234.9)]
SCREWS = [(51.1, 21.5), (81.8, 21.6), (34.4, 111.9), (98.9, 111.9), (39.6, 223.0), (93.8, 223.0)]
P.identity = dict(
    brand="Akai Professional",
    model="AFX",
    maker="inMusic Brands",
    category="controller",
    decks=0,
    mixer_channels=0,
    status="discontinued: the maker's product page is gone (December 2026)",
    colours=["black over red"],
    made_for="Serato DJ: effects, loops, pads and strip search",
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=T4(8.0, "plan corner of the case outline", 0.3),
    published=dict(
        width_mm=pub(133, "G38", "5.3 in"),
        depth_mm=pub(254, "G38", "10.0 in"),
        height_mm=pub(51, "G38", "2.0 in; desk to the top of the highest knob"),
        weight_kg=pub(0.8, "G38", "1.7 lb"),
    ),
    measured=dict(
        flat_underside_above_desk_mm=FOOT,
        lower_half_top_edge_above_desk_mm=LOWTOP,
        upper_half_lower_edge_above_desk_mm=JOINT,
        highest_knob_above_desk_mm=H + PAH,
        chamfer_w_mm=CH_W,
        chamfer_h_mm=CH_H,
    ),
    feet=dict(count=4, dia_mm=11.6, centres_mm=[[x, y] for _, x, y in FEET], note="read on the photo from below, +-0.5 mm"),
    engine=dict(
        body_color="#17171a",
        face_color="#17171a",
        top_color="#1b1b1e",
        legend_color="#e6e8ec",
        legend_dim_color="#c4404a",
        top_roughness=0.6,
        top_metalness=0.0,
        lower_case_color="#c3131d",
        edge_chamfer_mm=2.25,
    ),
)
P.materials = [
    dict(
        part="upper half",
        material="ABS (est)",
        finish="satin black, very fine even grain",
        color="#1b1b1e",
        src="FLAT",
        note="patches read #171719 to #1f1f21 on the straight press picture",
    ),
    dict(
        part="lower half",
        material="ABS (est)",
        finish="satin red, coloured through",
        color="#c3131d",
        src="UNDER",
        note="judged by eye",
    ),
    dict(
        part="pads",
        material="translucent silicone rubber (est)",
        finish="grey-white frame, dark smooth window",
        color="#8d9398",
        src="UNIT_T2",
    ),
    dict(
        part="keys",
        material="translucent plastic (est)",
        finish="grey-white frame, black gloss window with the legend left clear",
        color="#8d9398",
        src="UNIT_T",
    ),
]
P.specs = dict(
    power="over USB, no other supply",
    pads="8, velocity sensitive, RGB",
    knobs="6 touch-sensitive knobs that turn 270 degrees, 3 touch-sensitive endless encoders",
    display="two digits of seven segments",
    weight_kg=0.8,
)
P.io = [dict(panel="rear", what="USB type B", count=1), dict(panel="rear", what="security lock slot", count=1)]
P.check("width of the drawn case", W, 133, "G38", 0.5)
P.check("depth of the drawn case, scale set by the width", D, 254, "G38", 0.7)
P.check("height, desk to the top of the PARAMETER knob", H + PAH, 51, "G38", 2.6)
P.check("depth divided by width of the drawn case against the published numbers in inches", D / W, 10.0 / 5.3, "G38", 0.6)

# ---- 3. pieces -----------------------------------------------------------------------------------------------------------
WHITE, RED, LED_A, BLUE, OFF, WIN = "#e6e8ec", "#c4404a", "#ffae1a", "#3a56ff", "#8d9398", "#0d0e10"


def bodies(id, solids, assumed=(), **k):
    f = P.parts[id]["profile"] = P.parts[id]["profile"] or dict(kind="solids", c="drw", src="G4+END", tol=0.2)
    f.update(solids=solids, **k)
    if assumed:
        f["assumed"] = list(assumed)


flip = lambda L: [[-a, b] for a, b in L[::-1]]
w_, d_, h, jt, lt, ft, bd = float(W), float(D), float(H), float(JOINT), float(LOWTOP), float(FOOT), float(BAND)
cx, cy = lambda x: round(float(x) - w_ / 2, 3), lambda y: round(float(y) - d_ / 2, 3)

P.part(
    "lower_case",
    "Lower half of the case, red",
    "chassis",
    dict(
        w=est(
            132.8, "taken 0.3 mm inside the black wall, as on the Akai Fire; the end picture shows no step larger than that", 0.4
        ),
        d=est(252.16, "taken 0.3 mm inside the black wall", 0.4),
        h=LOWTOP - FOOT,
    ),
    dims=dict(
        band_h=E(3.0, "upright red band under the joint, z 8.95 to 11.95"),
        slope_run=E(7.4, "the sides turn in to the flat underside: 7.2 at the rear, 7.7 at the front", 0.4),
        slope_rise=E(5.65, "from the band to the flat underside"),
        joint_gap=E(0.4, "dark line between both halves", 0.15),
        corner_r=T4(8.0, "as the upper half", 0.4),
        screw_well_dia=U(8.4, "upper rim of the conical wells"),
        screw_well_depth=est(6, "the screw heads lie deep and dark", 3),
        foot_seat_dia=E(15.8, "raised seat round a foot", 0.5),
        foot_seat_h=E(0.55, "raised seat", 0.3),
        label_bed_w=U(77.0),
        label_bed_d=U(52.3),
        label_bed_depth=est(0.3, "a thin edge line only", 0.2),
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#c3131d",
    finish="satin, coloured through",
    detail=[
        "From the side a red band 3 mm high shows under the black half, then the case turns in at about 37 degrees to the flat underside.",
        "Underside: four feet on low round seats, six conical screw wells, a bar code label and a caution label in a shallow bed. No vents.",
    ],
    refs=[
        ("UNDER", "whole underside"),
        ("END", "left end: band, slope, seats"),
        ("UNIT_B", "red band at the rear"),
        ("SPIN05", "right side"),
    ],
    build=[
        "Rounded rectangle 132.8 x 252.2 mm, corner radius 7.7, z 8.95 to 11.95.",
        "Turn the sides in over 7.4 mm down to z 3.3.",
        "Rim into the upper half, six wells, four seats, one label bed.",
    ],
    unknown=["wall thickness", "ribs and posts inside", "depth of the screw wells"],
)
WELL = lambda x, y: dict(
    rz=[[0, ft - 1], [4.3, ft - 1], [4.2, ft], [2.9, ft + 2.5], [2.9, ft + 6], [0, ft + 6]], at=[cx(x), cy(y), 0], cut=True
)
bodies(
    "lower_case",
    [
        dict(inset=r2([[7.7, ft], [0.3, bd], [0.3, lt]]), w=w_, d=d_, r=8.0),
        dict(inset=r2([[1.2, lt - 0.1], [1.2, jt + 0.05]]), w=w_, d=d_, r=8.0),
    ]
    + [
        dict(rz=r2([[0, ft - 0.55], [7.4, ft - 0.55], [7.9, ft], [7.9, ft + 0.2], [0, ft + 0.2]]), at=[cx(x), cy(y), 0])
        for _, x, y in FEET
    ]
    + [WELL(x, y) for x, y in SCREWS]
    + [dict(box=[77.0, 52.3, 1.3], r=0.5, at=[cx(66.8), cy(148.5), ft - 1], cut=True)],
    ["depth of the wells 6", "step of 0.3 behind the black wall", "depth of the label bed 0.3"],
    what="heights from the desk, x and y from the middle of the unit",
)

P.part(
    "upper_walls",
    "Upper half of the case, black: walls and chamfer",
    "chassis",
    dict(w=W, d=D, h=H - JOINT),
    dims=dict(
        corner_r=T4(8.0, "plan corner", 0.3),
        chamfer_w=CH_W,
        chamfer_h=CH_H,
        wall_thickness=est(2.25, "usual wall of a moulded case", 0.7),
        usb_cutout_w=B(13.0, "opening in the wall, x 60.2 to 73.2", 0.4),
        usb_cutout_h=B(11.4, "opening in the wall, z 15.6 to 27.0", 0.5),
        lock_slot_w=B(3.0, "reads 2.7; the usual slot is 3", 0.4),
        lock_slot_h=B(7.0, "reads 7.5; the usual slot is 7", 0.6),
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#17171a",
    finish="satin black, fine even grain; the chamfer catches the light as a paler grey line",
    detail=[
        "One moulding with top_cover: the line where both bodies meet, at the inner edge of the chamfer, must not show as a gap.",
        "The walls are plain and upright. Rear: USB socket, lock slot and lettering. Front: two groups of lettering. Ends: bare.",
    ],
    refs=[
        ("END", "left end wall and chamfer"),
        ("UNIT_B", "rear wall"),
        ("VIEW2", "rear wall"),
        ("SPIN01", "front wall"),
        ("RENDER", "chamfer"),
    ],
    build=[
        "Rounded rectangle 133.4 x 252.8 mm, corner radius 8, z 12.35 to 30.5.",
        "Chamfer 2.25 wide and 2.35 high round the top.",
        "Hollow with 2.25 mm walls; cut the USB opening and the lock slot.",
    ],
    unknown=["wall thickness", "ribs and screw posts inside"],
)
bodies(
    "upper_walls",
    [
        dict(inset=r2([[0, jt], [0, h - 2.35], [2.25, h]]), w=w_, d=d_, r=8.0),
        dict(box=[w_ - 4.5, d_ - 4.5, 30], r=8.0, at=[0, 0, round(jt - 1, 2)], cut=True),
        dict(box=[13.0, 11.4, 8], r=0.5, at=[cx(66.7), round(-d_ / 2 + 4, 2), 21.3], axis=[0, -1, 0], cut=True),
        dict(box=[3.0, 7.0, 8], r=1.0, at=[cx(44.7), round(-d_ / 2 + 4, 2), 20.4], axis=[0, -1, 0], cut=True),
    ],
    ["wall thickness 2.25"],
    what="heights from the desk, x and y from the middle of the unit",
)
P.part(
    "top_cover",
    "Top face of the upper case (flat part, one moulding with upper_walls)",
    "plate",
    dict(
        w=T4(128.9, "inside the chamfer"),
        d=T4(248.26, "inside the chamfer"),
        h=est(2.0, "usual wall of a moulded case", 0.7),
        corner_r=est(
            8.0,
            "only where the two bodies of the model meet, inside the one moulding; the real inner line of the chamfer has radius 5.75",
            2,
        ),
    ),
    dims=dict(
        chamfer_inner_corner_r=T4(5.75, "inner line of the chamfer", 0.4),
        pad_field_w=T4(115.56, "fine groove round the pads and mode keys"),
        pad_field_d=T4(61.32, "the same"),
        pad_field_groove_w=T4(0.5, "between both lines"),
        pad_field_groove_depth=est(0.4, "reads as a thin dark line", 0.3),
    ),
    look=dict(type="plate"),
    material="ABS (est)",
    colour="#1b1b1e",
    finish="satin black, fine even grain; white and dull red print",
    detail=[
        "One opening for every key, pad, knob, the strip and the display.",
        "A fine groove with round corners frames the eight pads and the five mode keys; the field inside lies level with the rest.",
        "No screw or vent shows.",
    ],
    refs=[
        ("G4", "outline, openings, groove and print"),
        ("UNIT_T", "real unit straight on"),
        ("FLAT", "straight on"),
        ("CLOSE1", "grain, groove and print"),
    ],
    build=[
        "Flat plate flush in upper_walls.",
        "Cut one opening per control from assembly.json.",
        "Groove 0.5 mm wide round the pad field.",
        "Print white and red.",
    ],
    unknown=["thickness", "depth of the groove"],
)
bodies("top_cover", [dict(box=[w_ - 4.5, d_ - 4.5, 2.0], r=8.0)], ["thickness 2.0"])
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=U(11.6, "the photo from below reads 12.4, the end picture 11.3", 0.7), h=E(2.75, "from the seat to the desk")),
    dims=dict(sole_dia=U(10.8, "flat sole", 0.6)),
    look=dict(type="foot"),
    material="rubber (est)",
    colour="#121213",
    finish="matt black",
    detail=["Low round foot with a slightly hollow sole, on a low red seat."],
    refs=[("UNDER", "all four feet"), ("END", "side outline")],
    build=["Revolve the profile."],
    unknown=["how it is fixed"],
)
bodies(
    "foot",
    [dict(rz=[[0, 0.15], [4.6, 0.15], [4.9, 0], [5.4, 0], [5.75, 0.4], [5.8, 2.75], [0, 2.75]])],
    ["hollow of the sole 0.15"],
)
P.part(
    "case_screw",
    "Case screw in its well",
    "screw",
    dict(dia=U(5.4, "black head at the bottom of the well", 0.6), h=est(2.0, "usual pan head", 0.6)),
    look=dict(type="screw"),
    material="black steel (est)",
    colour="#17171a",
    finish="black",
    detail=["Six of them hold both halves together; their heads lie deep in the wells."],
    refs=[("UNDER", "all six")],
    build=["Pan head with a cross recess."],
    unknown=["length", "kind of cross recess"],
)
bodies(
    "case_screw",
    [
        dict(rz=[[0, 0], [2.7, 0], [2.7, 1.2], [2.0, 1.8], [0, 2.0]]),
        dict(box=[0.9, 2.8, 2], r=0.3, at=[0, 0, 1.0], cut=True),
        dict(box=[2.8, 0.9, 2], r=0.3, at=[0, 0, 1.0], cut=True),
    ],
    ["height and recess"],
)


def label(id, name, w, d, detail):
    P.part(
        id,
        name,
        "label",
        dict(w=U(w), d=U(d), h=est(0.1, "thin paper or foil", 0.05)),
        look=dict(type="label"),
        material="printed paper or foil (est)",
        colour="#e6e7e6",
        finish="white, black print",
        detail=detail,
        refs=[("UNDER", "the only photo that shows it close")],
        build=["Flat label. Print neutral text blocks only: no maker mark, no approval marks, no serial number."],
    )


label(
    "label_barcode", "Bar code label", 69.5, 15.2, ["White label with a bar code and one line of figures. Use a made-up pattern."]
)
label(
    "label_caution",
    "Caution label",
    75.1,
    50.2,
    [
        "White label in a shallow bed: two warning triangles and a dark caution box above, small print below. Leave approval marks blank."
    ],
)


# keys
def rkey(id, name, opening, foot, top, win, ht, r, refs, detail, states, tol=0.3):
    (ow, od, orr), (fw, fd), (tw, td), (ww, wd) = opening, foot, top, win
    P.part(
        id,
        name,
        "button",
        dict(
            w=T4(fw, "foot of the key"),
            d=T4(fd, "foot of the key"),
            h=photo(
                ht,
                "UNIT_B+ANGLE+REAR_R",
                "dark window of the keys found in three solved pictures; h where its middle falls on the drawn middle",
                tol,
            ),
            corner_r=T4(r, "foot", 0.2),
        ),
        dims=dict(
            opening_w=T4(ow, "opening in the top"),
            opening_d=T4(od, "opening in the top"),
            opening_corner_r=T4(orr, "opening in the top", 0.2),
            top_w=T4(tw, "upper edge"),
            top_d=T4(td, "upper edge"),
            window_w=photo(ww, "UNIT_T", "black window on the real unit; drawn 0.4 larger"),
            window_d=photo(wd, "UNIT_T", "black window on the real unit; drawn 0.3 to 0.5 larger"),
        ),
        look=dict(type="button", style="framed", hole=dict(w=ow, d=od)),
        material="translucent plastic (est)",
        colour=f"{OFF} frame when off, black window",
        finish="satin translucent frame, smooth black window",
        light=dict(where="frame and legend glow", states=states, source="CLOSE1"),
        motion=dict(kind="press", axis="z", travel_mm=est(0.4, "short click of a tact switch", 0.3)),
        detail=["A clear grey frame round a flush black window; the legend is left clear in the black and lights with the frame."]
        + detail,
        refs=refs,
        build=[
            "Rounded box with the foot size; upper edge 0.2 mm further in with a small round.",
            "Black window 0.03 mm above the top.",
            "Opening in the cover 0.34 mm larger on every side.",
        ],
        unknown=["switch under it", "shape below the cover"],
    )
    i = (fw - tw) / 2
    bodies(
        id,
        [
            dict(inset=r2([[0, -2.0], [0, ht - 0.45], [i * 0.4, ht - 0.15], [i + 0.1, ht]]), w=fw, d=fd, r=r, colour=OFF),
            dict(box=[ww, wd, 0.05], r=0.3, at=[0, 0, round(ht - 0.02, 2)], colour=WIN),
        ],
        ["reaches 2.0 below the top face", "edge round 0.4"],
    )


KREF = [
    ("G4", "plan with its outlines"),
    ("UNIT_T", "real unit, lit and unlit keys"),
    ("UNIT_B", "height"),
    ("CLOSE1", "lit, close"),
]
rkey(
    "key_wide",
    "Key with window (DECK, FX and TAP)",
    (18.25, 8.22, 0.8),
    (17.56, 7.53),
    (17.16, 7.13),
    (15.65, 5.75),
    1.5,
    0.6,
    KREF,
    ["Ten of them, all alike."],
    dict(DECK="amber", FX_TAP="blue"),
)
rkey(
    "key_strip",
    "Key with window (SEARCH, PITCH, S-FX)",
    (12.83, 8.75, 0.8),
    (12.14, 8.06),
    (11.74, 7.66),
    (10.1, 6.2),
    1.4,
    0.6,
    KREF,
    ["Three under the strip."],
    dict(all="amber"),
    0.4,
)
rkey(
    "key_mode",
    "Key with window (CUES, AUTO, MANUAL, SLICER, SAMPLER)",
    (17.9, 8.67, 0.8),
    (17.21, 7.98),
    (16.81, 7.58),
    (15.2, 6.05),
    1.7,
    0.6,
    KREF,
    ["Five above the pads."],
    dict(CUES="red", AUTO="blue", MANUAL="green", SLICER="amber", SAMPLER="white"),
    0.5,
)
P.part(
    "pad",
    "Pad",
    "pad",
    dict(
        w=T4(22.12, "foot"),
        d=T4(15.09, "foot"),
        h=photo(2.7, "END+UNIT_B+ANGLE+REAR_R", "2.6 on the end picture, 2.8 +-0.2 from three solved pictures"),
        corner_r=T4(1.1, "foot", 0.3),
    ),
    dims=dict(
        opening_w=T4(22.72, "opening"),
        opening_d=T4(15.69, "opening"),
        opening_corner_r=T4(1.35, "opening", 0.2),
        window_w=photo(19.9, "UNIT_T", "dark field on the real unit; drawn 21.05"),
        window_d=photo(12.8, "UNIT_T", "dark field on the real unit; drawn 14.05"),
        pitch_x=T4(27.08, "centre to centre"),
        pitch_y=T4(21.82, "centre to centre"),
    ),
    look=dict(type="performance_pad", style="framed", pad_color="#191c20", hole=dict(w=22.72, d=15.69)),
    material="translucent silicone rubber (est)",
    colour=f"{OFF} frame when off, #191c20 field",
    finish="soft matt frame, smooth dark field",
    light=dict(colour="RGB", where="the frame round the dark field glows", source="CLOSE1"),
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "soft pad", 0.4)),
    detail=[
        "A light frame with a large dark field in it; only the frame lights, in any colour.",
        "Soft round upper edges; the corners are nearly square.",
    ],
    refs=[("G4", "plan"), ("CLOSE1", "lit in many colours"), ("UNIT_T2", "off"), ("END", "height"), ("PADS", "close up")],
    build=["Rounded box 22.1 x 15.1 x 2.7 mm, upper edge round 0.6.", "Dark field 19.9 x 12.8 mm flush in the top."],
    unknown=["whether all pads are one mat", "shape below the cover"],
)
bodies(
    "pad",
    [
        dict(inset=[[0, -2.0], [0, 1.7], [0.12, 2.3], [0.4, 2.6], [0.75, 2.7]], w=22.12, d=15.09, r=1.1, colour=OFF),
        dict(box=[19.9, 12.8, 0.05], r=0.5, at=[0, 0, 2.68], colour="#191c20"),
    ],
    ["reaches 2.0 below the top face", "edge round 0.6"],
)


def okey(id, name, op, foot, top, disc, ht, tol, refs, detail, light, frame=OFF, look=None, build=()):
    P.part(
        id,
        name,
        "button",
        dict(dia=T4(foot, "foot"), h=photo(ht, "UNIT_B", "upper edge seen from the rear", tol)),
        dims=dict(
            opening_dia=T4(op, "opening in the top"),
            top_dia=T4(top, "upper edge"),
            **(dict(disc_dia=T4(disc, "black disc")) if disc else {}),
        ),
        look=look or dict(type="button", style="round_icon", hole_dia=op),
        material="translucent plastic (est)" if frame == OFF else "black plastic or rubber (est)",
        colour=f"{frame} ring, black disc" if frame == OFF else frame,
        finish="satin",
        light=light,
        motion=dict(kind="press", axis="z", travel_mm=est(0.4, "short click", 0.3)),
        detail=detail,
        refs=refs,
        build=["Turned button with a bevelled rim.", *build],
        unknown=["switch under it"],
    )
    a = (foot - top) / 2
    bodies(
        id,
        [
            dict(
                rz=r2(
                    [
                        [0, -2],
                        [foot / 2, -2],
                        [foot / 2, ht - a * 0.9],
                        [foot / 2 - a * 0.3, ht - a * 0.4],
                        [top / 2, ht],
                        [0, ht],
                    ]
                ),
                colour=frame,
            )
        ]
        + ([dict(cyl=[disc, 0.05], at=[0, 0, round(ht - 0.02, 2)], colour=WIN)] if disc else []),
        ["reaches 2.0 below the top face", "form of the rim"],
    )


okey(
    "key_assign",
    "Round key (FXA and FXB ASSIGN 1 and 2)",
    9.03,
    8.22,
    7.04,
    6.82,
    1.3,
    0.4,
    KREF,
    ["Grey ring round a black disc with a clear figure."],
    dict(where="ring and figure", colour="amber"),
)
okey(
    "key_round",
    "Round key (TOUCH and QUANTIZE)",
    8.83,
    8.03,
    7.02,
    6.82,
    1.3,
    0.4,
    KREF,
    ["As the assign keys; TOUCH has a plain black disc, QUANTIZE a clear letter."],
    dict(where="ring and letter", colour="amber"),
)
okey(
    "key_loop",
    "Round key (RECORD and START)",
    8.83,
    8.03,
    7.02,
    None,
    1.3,
    0.4,
    KREF,
    ["Black all over; only the sign, a bent arrow over a dot, lights red."],
    dict(where="the sign", colour="red"),
    frame="#141416",
    look=dict(type="button", style="round_icon", hole_dia=8.83, cap_color="#141416", light="#ff3038"),
)
okey(
    "key_shift",
    "SHIFT key",
    14.85,
    14.04,
    13.1,
    None,
    1.45,
    0.4,
    KREF,
    ["Large round black button with a flat top; the word is printed in dull red."],
    None,
    frame="#17171a",
    look=dict(type="button", style="rubber", hole_dia=14.85, cap_color="#17171a"),
)


# knobs
def knob(id, name, kind, n, first, op, skirt, prof, disc, rec, ht, g_top, g_low, pointer, motion, refs, detail, look, tolh=0.3):
    P.part(
        id,
        name,
        kind,
        dict(dia=T4(skirt, "skirt"), h=ht),
        dims=dict(
            opening_dia=T4(op, "round opening in the top"),
            top_dia=T4(2 * prof[-1][0], "inner edge of the rim"),
            disc_dia=T4(disc, "silver disc"),
            body_low_dia=T4(2 * prof[3][0], "lower end of the grip", 0.3),
            body_top_dia=E(2 * prof[-3][0], "upper end of the grip", 0.3),
            groove_count=T4(n, "grooves round the grip", 0),
            groove_w=T4(1.4, "at the upper edge", 0.2),
            groove_depth=T4(0.55, "at the upper edge; runs out at the skirt", 0.2),
            **(dict(pointer_w=T4(1.1, "white line", 0.2)) if pointer else {}),
        ),
        look=look,
        material="hard plastic with a turned metal disc (est)",
        colour="#151517, disc #c9cbcd",
        finish="satin black; bright spun disc",
        motion=motion,
        detail=detail,
        refs=refs,
        build=[
            "Revolve the profile.",
            f"Cut {n} upright grooves that run out above the skirt.",
            "Silver disc 0.2 mm below the rim.",
        ]
        + (
            ["White line 1.1 mm wide from the middle of the disc over the rim and down the grip to the skirt."] if pointer else []
        ),
        unknown=["shaft and the form below the cover"],
    )
    top = float(ht)
    S = [
        dict(rz=r2([[0, prof[0][1]]] + prof + [[rec, top], [rec, top - 0.5], [0, top - 0.5]]), colour="#151517"),
        dict(cyl=[disc, 0.3], at=[0, 0, round(top - 0.5, 2)], colour="#c9cbcd", metal=True),
    ]
    z0, z1 = prof[3][1] - 0.5, top + 0.6
    for i in range(n + (1 if pointer else 0)):
        a = first + 360 / (n + (1 if pointer else 0)) * i
        if pointer and min(a % 360, 360 - a % 360) < 5:
            continue
        S.append(
            dict(
                path=r2(
                    [
                        [(g_low + 0.75) * sin(a), -(g_low + 0.75) * cos(a), z0],
                        [(g_top + 0.75) * sin(a), -(g_top + 0.75) * cos(a), z1],
                    ]
                ),
                dia=1.5,
                cut=True,
            )
        )
    if pointer:
        r_hi, r_lo = prof[-3][0], prof[3][0]
        S += [
            dict(
                side=r2(
                    [
                        [-r_lo - 0.12, prof[3][1] - 0.3],
                        [-r_hi - 0.12, top - 0.75],
                        [-r_hi + 0.5, top + 0.06],
                        [-0.2, top + 0.06],
                        [-0.2, top - 0.3],
                        [-r_hi + 1.2, top - 0.6],
                        [-r_lo + 0.6, prof[3][1] - 0.3],
                    ]
                ),
                w=1.1,
                colour="#eef0f2",
            )
        ]
    bodies(id, S, ["reaches 2 mm below the top face", "disc 0.2 below the rim"], what="heights over the top face")


KN = [("G4", "plan"), ("END", "side outline"), ("ANGLE", "grooves, disc"), ("UNIT_B", "side view"), ("CLOSE1", "natural look")]
R270 = dict(kind="rotate", axis="z", range_deg=pub(270, "G38", "270-degree knobs"))
R360 = dict(kind="rotate", axis="z", range_deg=pub(360, "G38", "360-degree encoders"), endless=True)
knob(
    "knob_fx",
    "FX knob with white line",
    "knob",
    12,
    0,
    15.05,
    13.45,
    [[6.72, -2], [6.72, 2.4], [5.75, 4.4], [5.6, 4.9], [5.45, 10.9], [5.2, 16.9], [5.05, 17.7], [4.45, 18.2]],
    7.54,
    3.97,
    FXH,
    4.55,
    5.5,
    True,
    R270,
    KN,
    [
        "Slim fluted grip on a wider plain skirt that stands in a dark round opening.",
        "A white line runs over the silver disc and down the grip. The metal cap senses touch.",
    ],
    dict(type="knob", style="cap", cap_color="#c9cbcd", body_color="#151517", pointer_color="#eef0f2"),
)
knob(
    "knob_beat",
    "BEAT encoder",
    "encoder",
    11,
    19.5,
    13.6,
    12.0,
    [[6.0, -2], [6.0, 2.4], [5.2, 4.4], [4.99, 4.9], [4.88, 8.0], [4.74, 13.4], [4.58, 16.1], [4.0, 16.9]],
    6.5,
    3.5,
    BTH,
    4.1,
    5.0,
    False,
    R360,
    KN,
    ["As the FX knob but smaller and without a line: it turns without end."],
    dict(type="knob", style="no_pointer", cap_color="#c9cbcd", body_color="#151517"),
)
knob(
    "knob_parameter",
    "PARAMETER encoder",
    "encoder",
    18,
    1.25,
    21.3,
    19.45,
    [[9.72, -2], [9.62, 3.5], [8.72, 5.2], [8.25, 6.3], [8.08, 8.5], [7.68, 14.1], [7.34, 18.0], [6.0, 19.3]],
    10.7,
    5.6,
    PAH,
    6.9,
    8.2,
    False,
    R360,
    KN,
    ["The large one: 18 grooves, wide silver disc, no line; it turns without end. White and red arcs are printed round it."],
    dict(type="encoder", style="large", cap_color="#c9cbcd", body_color="#151517"),
)

# strip
SX, SY = 66.7, 36.72
sx, sy = lambda x: round(x - SX, 2), lambda y: round(y - SY, 2)
BAR = [
    [21.88, 30.77],
    [22.11, 30.99],
    [22.42, 31.1],
    [110.99, 31.1],
    [111.31, 30.98],
    [111.52, 30.78],
    [113.18, 28.34],
    [113.23, 28.05],
    [113.08, 27.74],
    [112.79, 27.59],
    [20.61, 27.59],
    [20.4, 27.67],
    [20.25, 27.82],
    [20.17, 28.07],
    [20.19, 28.26],
]
P.part(
    "strip_frame",
    "Frame of the touch strip",
    "bezel",
    dict(
        w=T4(100.15, "outer line"),
        d=T4(23.92, "outer line"),
        h=photo(0.8, "UNIT_B+ANGLE", "its rear edge stands about this high, its front edge about 0.2", 0.4),
        corner_r=T4(1.93, "outer line", 0.2),
    ),
    dims=dict(
        opening_w=T4(100.15, "outer line"),
        opening_d=T4(23.92, "outer line"),
        opening_corner_r=T4(1.93, "outer line", 0.2),
        edge_w=T4(0.4, "bevel along the outer edge"),
        pocket_top_w=T4(92.17, "upper edge of the sunk field"),
        pocket_top_d=T4(12.45, "upper edge of the sunk field"),
        pocket_floor_w=T4(90.16, "floor"),
        pocket_floor_d=T4(10.44, "floor"),
        pocket_depth=photo(1.4, "UNIT_B", "floor below the top face", 0.5),
        front_edge_h=photo(0.2, "UNIT_B+ANGLE", "front edge over the top face", 0.3),
    ),
    look=dict(type="bezel"),
    material="black plastic (est)",
    colour="#1a1a1d",
    finish="satin black; bright line on its bevels",
    detail=[
        "Shallow wedge: higher at the rear than at the front.",
        "Upper part: a slim trapezoid window with 15 lights. Lower part: the sunk touch field with sloping sides.",
    ],
    refs=[
        ("G4", "plan"),
        ("ANGLE", "from the front"),
        ("UNIT_B", "from the rear"),
        ("STRIP", "close up"),
        ("UNIT_T", "straight on"),
    ],
    build=[
        "Rounded plate 100.2 x 23.9 mm, leaning from 0.8 at the rear to 0.2 at the front.",
        "Bevel 0.4 mm round its edge.",
        "Cut the sunk field and the window of the lights.",
    ],
    unknown=["exact lean", "thickness"],
)
bodies(
    "strip_frame",
    [
        dict(
            box=[100.15, 23.92, 4.5],
            r=1.93,
            at=[0, 0, -2.5],
            within=[
                dict(side=[[-11.96, -2.5], [-11.96, 0.4], [-11.56, 0.8], [11.56, 0.2], [11.96, -0.1], [11.96, -2.5]], w=110),
                dict(pts=[[-50.08, -2.5], [-50.08, 0.1], [-49.6, 0.85], [49.6, 0.85], [50.08, 0.1], [50.08, -2.5]], d=30),
            ],
        ),
        dict(inset=[[1.4, -1.8], [1.0, -1.4], [0, 0.3], [0, 3]], w=92.17, d=12.45, r=1.8, at=[0, sy(38.97), 0], cut=True),
        dict(xy=r2([[sx(x), sy(y)] for x, y in BAR]), h=5, at=[0, 0, -0.6], cut=True),
    ],
    ["lean taken as straight", "thickness 2.5"],
)
P.part(
    "touch_strip",
    "Touch strip",
    "strip",
    dict(w=T4(90.16, "floor of the sunk field"), d=T4(10.44, "floor of the sunk field"), h=est(0.4, "only its face shows", 0.3)),
    look=dict(type="touch_strip", light=LED_A, leds=dict(count=15)),
    material="plastic sheet (est)",
    colour="#2a2b2e",
    finish="smooth, matt dark grey, a little paler than the frame",
    motion=dict(kind="slide a finger", axis="x", travel_mm=T4(90.16, "whole field")),
    light=dict(colour="amber", where="15 lights above it"),
    detail=["Plain dark field without marks."],
    refs=[("ANGLE", "field from the front"), ("UNIT_T", "straight on"), ("STRIP", "close up")],
    build=["Flat sheet at the floor of the sunk field."],
    unknown=["thickness"],
)
bodies("touch_strip", [dict(box=[90.16, 10.44, 0.4], r=0.8, at=[0, 0, -0.4])], ["thickness 0.4"])
P.part(
    "strip_window",
    "Window over the 15 strip lights",
    "lens",
    dict(w=T4(93.06, "rear edge of the trapezoid"), d=T4(3.51, "window"), h=est(0.8, "only its face shows", 0.4)),
    dims=dict(led_pitch=T4(6.02, "centre to centre", 0.03)),
    look=dict(type="bezel"),
    material="clear or tinted plastic (est)",
    colour="#17181b",
    finish="gloss dark",
    detail=["A trapezoid, a little shorter at its front edge."],
    refs=[("G4", "outline"), ("LEDS", "close up"), ("UNIT_T", "lights off")],
    build=["Plate with the trapezoid outline, flush in the frame."],
    unknown=["thickness"],
)
bodies("strip_window", [dict(xy=r2([[sx(x), y - 29.35] for x, y in BAR]), h=0.8, at=[0, 0, -0.8])], ["thickness 0.8"])
P.part(
    "strip_led",
    "Strip light",
    "led",
    dict(w=T4(4.17, "field"), d=T4(1.67, "field"), h=est(0.1, "level with the window", 0.1)),
    look=dict(type="led", style="rect", light=LED_A),
    material="translucent plastic (est)",
    colour="#4b4f53 off, amber lit",
    finish="satin",
    light=dict(colour=LED_A, where="whole field"),
    detail=["15 alike; off they are dull blue-grey."],
    refs=[("G4", "all 15"), ("UNIT_T", "off"), ("RENDER", "lit")],
    build=["Flat rectangle in the window."],
)
bodies("strip_led", [dict(box=[4.17, 1.67, 0.06], at=[0, 0, 0], colour="#4b4f53")])

# display
P.part(
    "display",
    "Display window",
    "display",
    dict(
        w=T4(21.63, "window"), d=T4(19.43, "window"), h=est(1.0, "only its face shows, flush", 0.5), corner_r=T4(1.07, "window")
    ),
    dims=dict(
        opening_w=T4(21.7, "opening"),
        opening_d=T4(19.43, "opening"),
        opening_corner_r=T4(1.16, "opening", 0.2),
        digit_field_w=T4(15.47, "field of both digits"),
        digit_field_d=T4(10.49, "field of both digits"),
    ),
    look=dict(type="display", style="segment", screen=dict(x=66.7, y=150.05, w=15.47, d=10.49), accent="#3448ff"),
    material="dark clear plastic (est)",
    colour="#08080b",
    finish="gloss black, flush with the cover",
    light=dict(colour="#3448ff", where="two digits of seven segments"),
    detail=["Two leaning blue digits in a gloss black window; the digits sit a little toward the player."],
    refs=[("G4", "window and digit field"), ("UNIT_T", "digits lit"), ("CLOSE1", "digits lit")],
    build=["Gloss black plate 21.6 x 19.4 mm, flush.", "Two seven-segment digits, blue, leaning to the right."],
    unknown=["thickness", "depth of the digits below the window"],
)
dw, dh, sg, ln = 5.3, 8.3, 1.0, 0.17


def digit(x0, on):
    Y = [-dh / 2, 0, dh / 2]
    S = []
    sh = lambda x, y: [round(x0 + x - ln * y, 2), round(y + (150.05 - 148.707), 2)]
    q = lambda a, b, c, d: S.append(
        dict(xy=[sh(a, b), sh(c, b), sh(c, d), sh(a, d)], h=0.02, at=[0, 0, 0], colour="#3448ff", glow=1.0)
    )
    X = dw / 2
    g = 0.15
    for k in on:
        if k in "agd":
            y = dict(a=Y[0] + sg / 2, g=0, d=Y[2] - sg / 2)[k]
            q(-X + sg + g, y - sg / 2, X - sg - g, y + sg / 2)
        else:
            x = -X if k in "fe" else X - sg
            y = Y[0] if k in "fb" else 0
            q(x, y + g, x + sg, y + dh / 2 - g)
    return S


bodies(
    "display",
    [dict(box=[21.63, 19.43, 1.0], r=1.07, at=[0, 0, -1.0], colour="#08080b")] + digit(-3.7, "abgcd") + digit(3.9, "abged"),
    ["segment width 1.0 and digit size 5.3 x 8.3, judged by eye inside the digit field"],
)

# rear
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=B(12.0, "metal shell"), hgt=B(10.8, "metal shell", 0.4), recess=est(0.8, "a little behind the wall", 0.5)),
    dims=dict(cutout_w=B(13.0, "opening", 0.4), cutout_h=B(11.4, "opening", 0.5)),
    look=dict(type="socket", style="usb_b"),
    standard="usb-b-receptacle",
    material="metal shell, plastic insert",
    colour="#b9bcc0 shell, #c98a4a insert",
    finish="bright metal, tan insert on the real unit",
    detail=[
        "The plug opening has its two upper corners cut; the insert of the photographed unit is tan, on the maker's picture black."
    ],
    refs=[("UNIT_B", "real unit"), ("VIEW2", "real unit"), ("REAR_R", "early model")],
    build=["Metal frame 12.0 x 10.8 mm, insert, plug opening with cut upper corners, tongue."],
    unknown=["how deep it lies"],
)
MOUTH = [[-4.2, 3.9], [-4.2, -2.3], [-2.7, -3.9], [2.7, -3.9], [4.2, -2.3], [4.2, 3.9]]
bodies(
    "usb_b",
    [
        dict(box=[12.0, 10.8, 9.2], r=0.4, at=[0, 0, -10.0], colour="#b9bcc0", metal=True),
        dict(box=[11.0, 9.8, 0.06], r=0.3, at=[0, 0, -0.82], colour="#c98a4a"),
        dict(xy=MOUTH, h=9.0, at=[0, 0, -9.5], cut=True),
        dict(box=[5.6, 3.1, 7.0], r=0.2, at=[0, 0, -9.6], colour="#c98a4a"),
    ],
    ["plug opening 8.4 x 7.8 and tongue 5.6 x 3.1 as on common type B sockets", "depth 9"],
)
P.part(
    "lock_slot",
    "Security lock slot, upright",
    "socket",
    dict(w=B(3.0, "reads 2.7", 0.4), hgt=B(7.0, "reads 7.5", 0.6), recess=est(4, "usual depth", 1.5)),
    look=dict(type="socket", style="kensington"),
    standard="kensington_slot",
    material="opening in the upper half",
    colour="#050505",
    finish="dark opening",
    detail=["Plain upright slot with round ends. The maker's early picture shows a smaller one."],
    refs=[("UNIT_B", "real unit"), ("VIEW2", "real unit")],
    build=["Slot 3 x 7 mm cut in the rear wall."],
    unknown=["what lies behind it"],
)
bodies(
    "lock_slot", [dict(box=[3.0, 7.0, 0.2], r=1.0, at=[0, 0, -4.0])], ["a dark sheet 4 mm behind the wall stands for the inside"]
)

# ---- 4. places -----------------------------------------------------------------------------------------------------------
P.place("lower_case", "case.lower", W / 2, D / 2, 0)
P.place("upper_walls", "case.upper", W / 2, D / 2, 0)
P.place("top_cover", "case.top", W / 2, D / 2, H - 2.0)
for n, x, y in FEET:
    P.place("foot", f"foot.{n}", U(x), U(y), 0)
for i, (x, y) in enumerate(SCREWS, 1):
    P.place("case_screw", f"bottom.screw_{i}", U(x), U(y), FOOT + est(5.0, "deep in its well", 2.0), face="bottom")
P.place("label_barcode", "bottom.label_barcode", U(66.7), U(94.3), FOOT, face="bottom")
P.place("label_caution", "bottom.label_caution", U(66.8), U(148.5), FOOT + 0.3, face="bottom")
M = lambda x, y: (T4(x, "middle"), T4(y, "middle"))
LEG = []


def rk(part, id, x, y, sec, name, legend, box, ref, light, col=None, **kw):
    P.put(
        part,
        id,
        M(x, y),
        sec,
        name,
        manual_ref=ref,
        **(dict(light=light) if light else {}),
        **(dict(cap_text=legend) if legend else {}),
        **kw,
    )
    if box:
        LEG.append((legend, box, id, col or "#aeb4b9"))


rk("key_wide", "deck.1_3", 18.56, 12.46, "deck", "Deck 1/3", "DECK 1/3", [11.16, 11.07, 25.94, 13.83], None, LED_A)
rk("key_wide", "deck.2_4", 114.85, 12.46, "deck", "Deck 2/4", "DECK 2/4", [107.55, 11.06, 122.14, 13.84], None, LED_A)
for k, x, l, b, s in (
    ("search", 48.64, "SEARCH", [43.85, 57.84, 53.22, 59.56], "ABS"),
    ("pitch", 66.7, "PITCH", [63.4, 57.84, 69.87, 59.56], "REL"),
    ("sfx", 84.75, "S-FX", [82.31, 57.84, 87.28, 59.56], "INT"),
):
    rk("key_strip", f"strip.{k}", x, 58.65, "strip", l + " / " + s, l, b, None, LED_A, sublabel=s)
P.place("strip_frame", "strip.frame", T4(SX, "middle"), T4(SY, "middle"), H)
P.put("touch_strip", "strip.touch", M(66.7, 38.97), "strip", "Touch strip", h_seat=-1.4)
P.place("strip_window", "strip.window", T4(66.7, "middle"), T4(29.35, "middle"), H + 0.5)
for i in range(15):
    P.place("strip_led", f"strip.led_{i + 1:02d}", T4(24.57 + 6.0186 * i, "middle", 0.05), T4(29.385, "middle"), H + 0.5)
for side, nm, xs, bx in (
    ("fxa", "FXA", (11.53, 25.57), ([10.6, 62.55, 12.03, 65.8], [24.45, 62.59, 26.83, 65.86])),
    ("fxb", "FXB", (107.83, 121.87), ([106.86, 62.56, 108.3, 65.81], [120.72, 62.59, 123.1, 65.86])),
):
    for i in (0, 1):
        rk(
            "key_assign",
            f"{side}.assign_{i + 1}",
            xs[i],
            64.19,
            side,
            f"{nm} assign to deck {i + 1} / {i + 3}",
            str(i + 1),
            bx[i],
            None,
            LED_A,
            sublabel=str(i + 3),
        )
FXB = dict(
    fxa=(
        [15.23, 81.23, 21.79, 84.19],
        [14.98, 104.82, 22.04, 107.79],
        [15.03, 128.42, 21.99, 131.38],
        [14.68, 152.01, 22.34, 154.98],
    ),
    fxb=(
        [111.83, 81.23, 118.39, 84.19],
        [111.58, 104.82, 118.64, 107.79],
        [111.63, 128.42, 118.6, 131.38],
        [111.28, 152.01, 118.95, 154.98],
    ),
)
for side, x, kx in (("fxa", 18.56, 43.63), ("fxb", 114.85, 89.77)):
    for i, y in enumerate((82.75, 106.32, 129.89)):
        rk(
            "key_wide",
            f"{side}.fx_{i + 1}",
            x,
            y,
            side,
            f"FX {i + 1} on / FX select",
            f"FX{i + 1}",
            FXB[side][i],
            None,
            BLUE,
            sublabel="FX SELECT",
        )
        P.put("knob_fx", f"{side}.knob_{i + 1}", M(kx, (82.70, 106.32, 129.89)[i]), side, f"FX {i + 1} depth")
    rk("key_wide", f"{side}.tap", x, 153.46, side, "Tap tempo / FX mode", "TAP", FXB[side][3], None, BLUE, sublabel="FX MODE")
    P.put("knob_beat", f"{side}.beat", M(kx, 153.46), side, "Beat", label="BEAT")
rk("key_round", "touch", 66.7, 95.54, "middle", "Touch", None, None, None, LED_A, label="TOUCH")
rk("key_round", "quantize", 66.7, 119.11, "middle", "Quantize", "Q", [65.16, 117.39, 68.3, 121.04], None, LED_A, label="QUANTIZE")
P.put("display", "display", M(66.67, 148.71), "middle", "Display")
P.put("knob_parameter", "parameter", M(66.7, 173.84), "middle", "Parameter 1 / 2", label="PARAMETER", manual_ref="16")
P.put("key_loop", "loop.record", M(43.63, 175.03), "loop", "Loop record / loop", label="RECORD", sublabel="LOOP", cap_icon="loop")
P.put("key_loop", "loop.start", M(89.77, 175.03), "loop", "Loop start / on", label="START", sublabel="ON", cap_icon="loop")
for k, x, b in (("left", 18.55, [13.97, 174.29, 23.28, 176.8]), ("right", 114.85, [110.12, 174.29, 119.43, 176.8])):
    rk("key_shift", f"shift.{k}", x, 175.53, "shift", f"Shift, {k}", "SHIFT", b, None, None, RED)
for k, x, l, b, s, c in (
    ("cues", 23.56, "CUES", [18.81, 192.41, 28.38, 195.38], "TRANSPORT", "#ff2f3d"),
    ("auto", 45.09, "AUTO", [40.24, 192.48, 49.95, 195.45], "ROLL", BLUE),
    ("manual", 66.7, "MANUAL", [59.49, 192.45, 73.89, 195.35], None, "#35d04a"),
    ("slicer", 88.31, "SLICER", [82.01, 192.41, 94.56, 195.38], "SLICER LOOP", LED_A),
    ("sampler", 109.84, "SAMPLER", [102.65, 192.41, 116.99, 195.38], "VELOCITY", "#f2f5f7"),
):
    rk("key_mode", f"mode.{k}", x, 193.92, "pads", l.title(), l, b, None, c, **(dict(sublabel=s) if s else {}))
for r, y in enumerate((212.72, 234.54)):
    for c in range(4):
        P.put(
            "pad",
            f"pad.{r * 4 + c + 1}",
            M(26.07 + 27.085 * c, y),
            "pads",
            f"Pad {r * 4 + c + 1}",
            **(dict(sublabel=("PLAY", "CUE", "SYNC", "STUTTER")[c]) if r else {}),
        )
P.put(
    "usb_b",
    "rear.usb",
    (B(66.6, "middle of the shell", 0.9), B(20.9, "middle of the shell")),
    "rear",
    "USB to the computer, also the power supply",
    face="rear",
    label="USB",
)
P.put(
    "lock_slot",
    "rear.lock",
    (B(44.7, "middle of the slot", 0.9), B(20.4, "middle of the slot")),
    "rear",
    "Security lock slot",
    face="rear",
)

# ---- 5. printing: boxes round the letters, read from the letter outlines of the drawing ---------------------------------------
t = lambda s, *b, **k: P.text(s, list(b), "G4", color=k.pop("color", WHITE), **k)
for s, *b in (
    ("FXA ASSIGN", 9.54, 55.43, 26.97, 57.65),
    ("FXB ASSIGN", 106.06, 55.43, 123.47, 57.65),
    ("TOUCH", 61.72, 87.14, 71.9, 89.36),
    ("QUANTIZE", 60.19, 110.73, 73.43, 112.95),
    ("BEAT", 40.16, 143.05, 47.28, 145.17),
    ("BEAT", 86.16, 143.05, 93.28, 145.17),
    ("PARAMETER", 58.8, 160.05, 72.49, 161.7),
    ("RECORD", 37.38, 167.14, 49.8, 169.36),
    ("START", 85.36, 167.14, 94.69, 169.36),
    ("ROLL", 41.44, 199.71, 49.03, 201.93),
    ("SLICER LOOP", 79.32, 199.7, 98.03, 201.93),
    ("VELOCITY", 102.92, 199.71, 116.82, 201.93),
):
    t(s, *b)
for s, *b in (
    ("ABS", 45.48, 64.36, 51.48, 66.59),
    ("REL", 64.25, 64.36, 69.99, 66.59),
    ("INT", 82.91, 64.36, 87.58, 66.59),
    ("3", 10.6, 70.01, 12.51, 72.82),
    ("4", 24.52, 70.01, 26.49, 72.82),
    ("3", 106.85, 70.01, 108.76, 72.82),
    ("4", 120.77, 70.01, 122.74, 72.82),
    ("FX SELECT", 10.53, 88.07, 26.17, 90.29),
    ("FX SELECT", 106.74, 88.07, 122.38, 90.29),
    ("FX SELECT", 10.7, 111.69, 26.34, 113.91),
    ("FX SELECT", 106.91, 111.69, 122.56, 113.91),
    ("FX SELECT", 10.53, 135.31, 26.17, 137.53),
    ("FX SELECT", 106.74, 135.31, 122.38, 137.53),
    ("FX MODE", 11.7, 158.91, 24.89, 161.14),
    ("FX MODE", 107.91, 158.91, 121.11, 161.14),
    ("2", 73.05, 160.06, 74.16, 161.71),
    ("LOOP", 39.53, 180.59, 47.2, 182.81),
    ("ON", 87.58, 180.76, 91.61, 182.99),
):
    t(s, *b, color=RED)
for s, b in (
    ("TRANSPORT", [14.7, 199.24, 32.57, 202.3]),
    ("PLAY", [21.59, 243.17, 30.17, 246.23]),
    ("CUE", [48.92, 243.16, 57.5, 246.21]),
    ("SYNC", [75.58, 243.17, 84.76, 246.23]),
    ("STUTTER", [100.33, 243.17, 114.46, 246.23]),
):
    P.print(
        "printed_fill",
        b,
        "G4",
        color=WHITE,
        corner_r=0.1,
        note="white box; the word is left free in it and shows the black of the cover",
    )
    t(s, b[0] + 0.75, b[1] + 0.42, b[2] - 0.75, b[3] - 0.42, color="#17181a")
for s, b, on, c in LEG:
    P.text(
        s,
        b,
        "G4",
        on=on,
        color=c,
        note="left clear in the black window; lights with the frame" if c != RED else "printed on the button",
    )
P.print(
    "printed_path",
    [36.28, 48.49, 42.31, 58.64],
    "G4",
    points=[[36.46, 48.49], [36.46, 57.4], [36.5, 57.7], [36.65, 58.05], [36.95, 58.33], [37.45, 58.46], [42.31, 58.46]],
    line_mm=0.35,
    color=WHITE,
    note="bracket from the strip to SEARCH",
)
P.print(
    "printed_path",
    [91.19, 48.49, 97.21, 58.64],
    "G4",
    points=[[97.04, 48.49], [97.04, 57.4], [97.0, 57.7], [96.85, 58.05], [96.55, 58.33], [96.05, 58.46], [91.19, 58.46]],
    line_mm=0.35,
    color=WHITE,
    note="bracket from the strip to S-FX",
)
for a, b in ((54.93, 60.44), (73.06, 78.56)):
    P.print("printed_line", [a, 58.29, b, 58.64], "G4", points=[[a, 58.46], [b, 58.46]], line_mm=0.35, color=WHITE)


def arc(r0, r1, xl, xr, col, note):
    ro = r1
    a = lambda x, r: math.degrees(
        math.acos(min(1, abs(x - 66.7) / r))
    )  # degrees above and below the level line where the arc is cut off
    L, R = a(xl, ro), a(xr, ro)
    P.print(
        "printed_arc",
        [66.7 - ro, 173.84 - ro * sin(L), 66.7 + ro, 173.84 + ro * sin(L)],
        "G4",
        centre=[66.7, 173.84],
        r_outer=round(ro, 2),
        line_mm=round(r1 - r0, 2),
        arcs=[
            dict(a0=round(270 - L, 1), a1=round(270 + L, 1), w0=round(r1 - r0, 2), w1=round(r1 - r0, 2)),
            dict(a0=round(90 - R, 1), a1=round(90 + R, 1), w0=round(r1 - r0, 2), w1=round(r1 - r0, 2)),
        ],
        color=col,
        note=note,
    )


arc(13.59, 13.95, 58.45, 74.69, WHITE, "outer arcs beside the PARAMETER knob, cut off upright near the knob")
arc(12.56, 12.88, 58.45, 74.69, RED, "inner red arcs beside the PARAMETER knob")
LOOP = [
    [2.18, -0.54],
    [1.89, -0.57],
    [1.89, -1.0],
    [1.82, -1.5],
    [1.62, -1.94],
    [1.32, -2.32],
    [0.93, -2.62],
    [0.47, -2.81],
    [-0.05, -2.88],
    [-0.31, -2.86],
    [-0.8, -2.73],
    [-1.02, -2.62],
    [-1.41, -2.32],
    [-1.72, -1.94],
    [-1.91, -1.5],
    [-1.96, -1.25],
    [-1.98, 0.13],
    [-1.93, 0.25],
    [-1.79, 0.33],
    [-1.64, 0.34],
    [-1.51, 0.25],
    [-1.45, 0.13],
    [-1.45, -1.0],
    [-1.34, -1.52],
    [-1.15, -1.82],
    [-0.9, -2.06],
    [-0.59, -2.24],
    [-0.24, -2.33],
    [0.14, -2.33],
    [0.5, -2.24],
    [0.81, -2.06],
    [1.06, -1.82],
    [1.24, -1.52],
    [1.34, -1.18],
    [1.35, -0.57],
    [0.99, -0.53],
    [0.94, -0.43],
    [1.53, 0.25],
    [1.58, 0.28],
    [1.69, 0.25],
    [2.26, -0.4],
    [2.27, -0.49],
]


def loop(x, y, k, dot, col, **kw):
    L = r2([[x + k * a, y + k * b] for a, b in LOOP])
    c = r2([[x + dot[0] + dot[1] * sin(q), y + dot[2] + dot[1] * cos(q)] for q in range(0, 360, 20)])
    A = L + c
    P.print(
        "printed_icon",
        [min(p[0] for p in A), min(p[1] for p in A), max(p[0] for p in A), max(p[1] for p in A)],
        "G4",
        icon="bent arrow over a dot (loop)",
        outlines=[L, c],
        color=col,
        **kw,
    )


loop(66.62, 202.16, 1.0, (-0.12, 0.495, -0.15), WHITE)
loop(43.7, 176.03, 1.274, (-0.15, 0.63, -0.21), "#ff3038", on="loop.record", note="clear sign in the black button, lights red")
loop(89.77, 176.03, 1.274, (-0.14, 0.63, -0.21), "#ff3038", on="loop.start", note="clear sign in the black button, lights red")
P.print(
    "printed_frame",
    [9.17, 186.88, 124.23, 247.7],
    "G4",
    line_mm=0.5,
    corner_r=3.4,
    color="#0a0a0b",
    note="not printed: a fine groove 0.5 mm wide round the pad field, about 0.4 deep (est)",
)
P.text("USB", [53.0, 19.1, 58.4, 21.4], "UNIT_B", face="rear", color=WHITE)
P.brand([47.4, 8.49, 85.4, 20.15], "G4", "maker logo and lettering between the deck keys, white")
P.brand([55.42, 76.66, 78.49, 82.14], "G4", "model lettering, white")
P.brand([55.42, 129.83, 78.49, 135.32], "G4", "partner lettering above the display, white")
P.brand([9.8, 16.9, 39.4, 24.05], "UNIT_B", "model lettering on the rear wall", face="rear")
P.brand([87.3, 14.9, 123.9, 26.4], "UNIT_B", "maker logo and lettering on the rear wall", face="rear")
P.brand([46.5, 18.8, 48.7, 21.8], "UNIT_B", "small lock sign beside the slot", face="rear")
P.brand([9.7, 14.3, 45.6, 26.1], "SPIN01", "maker logo and lettering on the front wall", face="front")
P.brand([85.7, 17.2, 121.9, 26.1], "SPIN01", "partner lettering on the front wall", face="front")

# ---- 6. proof and words ----------------------------------------------------------------------------------------------------
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("FLAT", "work/flat.json")
for k, f in (("UNIT_B", "cam-userrear"), ("REAR_R", "cam-rear"), ("ANGLE", "cam-angle")):
    if os.path.exists(f"{P.raw}/work/{f}.json"):
        P.camera_file(k, f"work/{f}.json")
P.gaps = [
    "Inside: no teardown, service manual or inside picture was found (looked at: the guide, shops, magazines and used listings named in images.json). Boards, posts, switches and wall thickness are not known.",
    "Right end: only the small turntable photos (SPIN) show it; it is bare like the left end, which has a straight picture.",
    "No spare part page or exploded view for this unit was found.",
    "Touch strip: the lean of its frame (0.8 to 0.2 mm) and the depth of the field (1.4 mm) are read within 0.5 mm only.",
    "Key heights are read within 0.3 to 0.5 mm; depth of screw wells, pad field groove, label bed and lens thickness are estimates.",
    "Published height 51 mm: the measured height to the PARAMETER knob is 49.8 mm, 2.4 % less.",
    "The early model on the maker's rear picture has a smaller lock slot and smaller rear lettering; the packet follows the real unit.",
    "Width and depth of the red lower half are estimates (0.3 mm inside the black wall); no picture shows the step sharply.",
    "Case screws and both labels are seen on one photo only (UNDER).",
    "The press picture ANGLE fits the top within about 0.4 mm in its middle, but its front edge lies 0.8 mm and its joint line 1.9 mm higher than the packet; the real unit (UNIT_B) shows joint and red band within 0.3 mm, so the packet follows that.",
    "Rear wall, x only: on UNIT_B both lower corners of the case lie about 1 mm to the same side of the packet outline (the camera is solved on the top face only), so x of the USB socket, the lock slot and the rear print is good to 0.9 mm.",
    "Colours were judged by eye, partly from patches on the straight press picture.",
]
P.brief = dict(summary="", start_from="", new_shapes=[])
P.play = []
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
