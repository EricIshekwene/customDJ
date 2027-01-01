"""Stanton SCS.1d packet. Run from the packet folder: /home/user/envs/measure/bin/python tools/packet.py   (needs the private raw folder; see sources.json)
Frame: x from the left edge and y from the rear edge of the case at its foot, z above the desk. The top has two levels: the black face (z = H) and the raised grey plate (+5.15).
"""

import os, sys, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "stanton-scs-1d"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
S = lambda key, file, title, **k: P.source(key, file, title=title, **k)
S(
    "TOP",
    "djresource_165bd0-stantonscs1d_top.jpg",
    "Maker photo, straight from above, lights on, 6 px per mm",
    tag="photo",
    tol=0.3,
)
S(
    "TOTAL",
    "googleapis_StantonSCS1d_total.jpg",
    "Review photo of a production unit from high in front, 2837 x 3362 px",
    tag="photo",
    tol=0.3,
)
S(
    "REAR",
    "djresource_26eb57-stantonscs1d_back.jpg",
    "Maker photo, straight on the rear, early unit, 7.2 px per mm",
    tag="photo",
    tol=0.4,
)
S("ANGLE", "djresource_51e582-stantonscs1dangle.jpg", "Maker photo from above the left end")
S(
    "SOCK",
    "googleapis_StantonSCS1d_Anschluesse.jpg",
    "Review photo, rear recess of a production unit close up, 29 px per mm",
    tag="photo",
    tol=0.3,
)
S(
    "QUICK",
    "googleapis_StantonSCS1d_Quickswitches.jpg",
    "Review photo, preset keys, label strips and platter edge close up, 24 px per mm",
    tag="photo",
    tol=0.2,
)
S("FADER", "googleapis_StantonSCS1d_Motorfader.jpg", "Review photo, pitch fader and keys of an early unit")
S("FAM", "bonedo_SCS_Family.jpg", "Picture of the SCS.1d (right) beside the mixer SCS.1m, front wall with its arch")
S("FAMQ", "googleapis_SCS_FamilyLaptop_3Qtr.jpg", "Picture of the system with a laptop, three-quarter view")
S("ENC", "digitaldjtips_IMG_0177.jpg", "Review photo, encoders with LED rings and displays")
S("PRE", "digitaldjtips_IMG_0178.jpg", "Review photo, preset keys and label strips")
S("TRN", "digitaldjtips_IMG_0179.jpg", "Review photo, transport keys lit")
S("EDGE", "digitaldjtips_IMG_0180.jpg", "Review photo, platter edge, step of the grey plate, SNAP key")
S("U1", "marktplaats_192507c0-af6f-49da-b156-5913fb4f80d2.jpg", "Used unit from above, lights off")
S("U2", "marktplaats_2cd19f9a-2779-42b8-a678-46a1288807a4.jpg", "Second used unit from above, lights off")
S("U3", "marktplaats_56e2d718-dfe7-4049-92ea-8d2aa2f7c589.jpg", "Two used units with the mixer")
S("U4", "marktplaats_a51426a5-53d0-4e64-92dd-386b88e04e49.jpg", "Used unit, pads and lower displays")
S("U5", "marktplaats_a630f483-aa46-4543-bc00-c355ad28cd2b.jpg", "Used unit, encoders and displays")
S("U6", "marktplaats_e7e4a43e-a5d2-42dc-a98d-755f3ee41e97.jpg", "Used unit, encoders and displays, second picture")
S("BOX", "marktplaats_096266c5-5d25-445d-bbf8-21f39a50d2a8.jpg", "Printed box of the SCS.1d")
S("CABLE", "marktplaats_b79440ae-de08-4bdc-a6c5-f55f50595658.jpg", "Supplied cables of a used set")
S("EARLY", "8thstreet_44690-large1.jpg", "Brochure picture of the early design, from above")
P.source(
    "BRO", "manual/10889-StantonSCSystemsBrochure.pdf", page=2, title="Stanton SC Systems brochure: features and specifications"
)
P.source("BONE", url="https://www.bonedo.de/?p=472934", title="Review with table of data: 369 x 426 x 83 mm, 6.3 kg", kind="page")
P.source(
    "DJR", url="https://www.djresource.eu/Gearbase/gear/3059", title="Gear database page with sizes and maker photos", kind="page"
)

P.source(
    "VDJ",
    url="https://virtualdj.com/manuals/hardware/stanton/scs1d/controls.html",
    title="DJ software manual: what each control of the SCS.1d does",
    kind="page",
)
P.source(
    "MIXX",
    url="https://manual.mixxx.org/2.5/id/hardware/controllers/stanton_scs1d",
    title="DJ software manual: sections and keys of the SCS.1d",
    kind="page",
)

F = {l: P.drawing(f"work/final_{l}.json", "TOP") for l in ("k0", "k1", "k2", "g0", "g1")}
A = lambda v, how=None, tol=0.3: photo(v, "TOP", how, tol)
AB = lambda v, how=None, tol=0.3: photo(v, "TOP+TOTAL", how or "both pictures together, own bundle adjustment (1.2 px rms)", tol)
ph = lambda v, src, how=None, tol=0.3: photo(v, src, how, tol)
r2 = lambda L: [[round(float(q), 3) for q in p] for p in L]

# ---- body ----------------------------------------------------------------------------------------------------------------
HH, UND, UP, WW, DD = 50.3, 4.7, 5.15, 368.3, 412.0
W = pub(WW, "BRO", "14.5 in, over the foot of the walls; it is the scale of every picture")
D = AB(
    DD,
    "depth over width in the straight picture, corrected in the review photo; the printed 16.75 in (425.5) does not fit any picture, 16.25 in (412.8) would",
    1.0,
)
H = ph(HH, "REAR+TOTAL", "black face above the desk: 45.6 of wall and 4.7 of foot", 0.8)
P.identity = dict(
    brand="Stanton",
    model="SCS.1d",
    maker="Stanton Magnetics",
    category="controller",
    decks=1,
    mixer_channels=0,
    year_released=pub(2008, "BRO", "brochure (c) 2008"),
    status="discontinued",
    naming='Show as "in the style of a motorised deck controller"; never as the maker\'s product.',
    colours=["black and dark silver"],
    variants=[
        "This packet builds the PRODUCTION unit: every free key carries a ring, the rear print says SCS.1d, POWER, 24V DC / 3 AMPS, FIREWIRE, the pitch cap is a dark wedge with a fine line.",
        "EARLY unit (rear picture, family picture, brochure, fader close-up): the words SNAP, BANK, SAVE, DELETE on four keys, ON and OFF beside the switch, a sticker DC 24V, the round display about 4.6 mm nearer to the middle, another pitch cap with a white line, printed headings over the preset keys.",
    ],
)
P.body(
    W,
    D,
    H,
    ph(UND, "REAR", "desk to the underside of the case", 0.6),
    corner_r=AB(28.0, "upright corners at the foot, 27.7 to 31 read", 1.0),
    published=dict(
        width_mm=pub(368.3, "BRO", "14.5 in"),
        depth_mm=pub(425.45, "BRO", "16.75 in; does not fit the pictures, see gaps"),
        height_mm=pub(82.55, "BRO", "3.25 in; the pictures give 77.2"),
        weight_kg=pub(6.29, "BRO", "13.88 lb"),
    ),
    measured=dict(
        raised_plate_above_black_face_mm=AB(UP, tol=0.25),
        wall_height_mm=ph(45.6, "REAR+TOTAL", tol=0.6),
        platter_top_above_desk_mm=AB(HH + 20.6, tol=0.8),
        disc_top_above_desk_mm=AB(HH + 22.87, tol=0.8),
        spindle_tip_above_desk_mm=AB(HH + 26.4, tol=0.9),
        knob_top_above_desk_mm=ph(HH + 26.9, "REAR+TOTAL", "highest point; 74.8 in the solved family picture", 1.2),
    ),
    feet=dict(
        count=4,
        dia_mm=21.0,
        centres_mm=[[43.4, 35.0], [325.6, 35.0], [43.4, 377.0], [325.6, 377.0]],
        note="x of the rear pair read in the rear picture; y and the front pair are estimates",
    ),
    engine=dict(
        body_color="#1e2125",
        face_color="#1e2125",
        top_color="#19191a",
        legend_color="#f2f2ee",
        legend_dim_color="#8b8d8a",
        top_roughness=0.6,
        top_metalness=0.0,
    ),
)
P.plane("raised", (0, 0, HH + UP), 0.0, (WW, DD), "TOP+TOTAL", "upper face of the raised grey plate", tol=0.25)
P.materials = [
    dict(part="case and black face", material="ABS (est)", finish="black, fine matt texture", color="#19191a", src="TOTAL"),
    dict(
        part="raised plate",
        material="ABS, painted (est)",
        finish="dark silver paint with a fine metallic grain, matt",
        color="#7d7e7b",
        src="TOP+TOTAL",
    ),
    dict(
        part="keys",
        material="translucent plastic, painted",
        finish="dark silver, matt; ring or word lets the light through",
        color="#8b8982",
        src="TOP+QUICK",
    ),
    dict(
        part="platter",
        material="cast aluminium (est)",
        finish="turned bright lips, black cone, bright dots",
        color="#d5d6d7",
        src="QUICK+EDGE",
    ),
]
P.specs = dict(
    motor="16 poles, 3 phases, brushless DC",
    speeds="33 1/3 and 45 rpm",
    start_torque_kgfcm="above 4.5",
    start_time_s=0.2,
    brake_time_s=0.2,
    pitch_fader="100 mm, motorised",
    encoders="4, each with a ring of 18 LEDs",
    pads="4, velocity sensitive",
    keys="46, backlit",
    displays="8 of 8 characters and one round cue position display",
    power="24 V DC, 3 A",
    data="FireWire, two 6-pin sockets",
    weight_kg=6.29,
)
P.io = [
    dict(panel="rear", what="power switch", count=1),
    dict(panel="rear", what="DC inlet 24 V, middle pin +", count=1),
    dict(panel="rear", what="FireWire 400, 6-pin", count=2),
]
P.check("depth measured against 16.25 in (the printed 16.75 in looks like a slip)", DD, 412.75, "BRO", 0.5)
P.check("depth measured against the printed 16.75 in: does NOT agree, reported in gaps", DD, 425.45, "BRO", 4)
P.check("height to the knob tops against the printed 3.25 in: does NOT agree, reported in gaps", HH + 26.9, 82.55, "BRO", 7)
P.check(
    "pitch fader: length of the slot less the lever against the published 100 mm of travel (slot 111.1, lever about 10)",
    111.07 - 10.5,
    100,
    "BRO",
    2,
)
P.check("rocker switch frame against the usual 15 x 21 mm cut: height", 20.7, 21.0, "SOCK", 2)
P.check("encoder pitch: maker top photo against the rear photo", 42.66, 42.5, "REAR", 1)

# ---- outlines ------------------------------------------------------------------------------------------------------------
CX, CY, RF, RUN = 184.4, 208.8, 140.9, 6.3  # platter axis; foot of the ring; width of the slope


def arc(cx, cy, r, a0, a1, n=14):
    return [
        [cx + r * math.cos(math.radians(a0 + (a1 - a0) * k / n)), cy + r * math.sin(math.radians(a0 + (a1 - a0) * k / n))]
        for k in range(n + 1)
    ]  # degrees from +x toward the player


def plate_line(t):
    "edge of the grey plate, t mm inside its foot"
    a = math.degrees(math.atan2(273.4 - CY, 42.5 - CX))  # where the left step runs into the ring
    L = (
        arc(29.3, 29.9, 21 - t, 180, 270)
        + arc(339.4, 29.9, 21 - t, 270, 360)
        + arc(341.2, 141.7, 19.2 - t, 0, 90)
        + arc(339.5, 174.9, 14 + t, 270, 180)
    )
    L += arc(CX, CY, RF - t, 0, a, 90)
    return L + arc(42.5, 273.4, 15 + t, a - 180, -90, 10) + arc(28.2, 238.3, 20.1 - t, 90, 180)


def rr(x, y, w, h, r):
    r = min(r, w / 2 - 0.01, h / 2 - 0.01)
    return (
        arc(x + w / 2 - r, y + h / 2 - r, r, 0, 90, 8)
        + arc(x - w / 2 + r, y + h / 2 - r, r, 90, 180, 8)
        + arc(x - w / 2 + r, y - h / 2 + r, r, 180, 270, 8)
        + arc(x + w / 2 - r, y - h / 2 + r, r, 270, 360, 8)
    )


def half(x, y, w, h, left, r=0.8):
    "key or opening with one round and one straight end"
    R = h / 2 - 0.01
    a, b = (R, r) if left else (r, R)
    return (
        arc(x + w / 2 - b, y + h / 2 - b, b, 0, 90, 8)
        + arc(x - w / 2 + a, y + h / 2 - a, a, 90, 180, 8)
        + arc(x - w / 2 + a, y - h / 2 + a, a, 180, 270, 8)
        + arc(x + w / 2 - b, y - h / 2 + b, b, 270, 360, 8)
    )


ctr = lambda L: r2([[x - WW / 2, y - DD / 2] for x, y in L])


# places on the grey plate: mean of the key and of its opening
def pos(i, a="g1", b="g0"):
    k, o = F[a][i], F[b][i + "_o"]
    return float(k.x + o.x) / 2, float(k.y + o.y) / 2


OV = {i: pos(i) for i in ["enc_sel"] + [f"enc_k{n}" for n in (1, 2, 3, 4)] + [f"pre_b{n}" for n in (1, 2, 3)]}
NAV = {i: pos(i) for i in ("setup", "control", "browse", "vinyl")}
BIG = {i: pos(i) for i in ("enter", "deck", "cancel")}
PX = [
    round(sum(pos(f"pre_{r}{c}")[0] for r in ((1, 2) if c == 3 else (1, 2, 3))) / (2 if c == 3 else 3), 2) for c in (1, 2, 3, 4)
]
PY = [round(sum(pos(f"pre_{r}{c}")[1] for c in (1, 2, 4)) / 3, 2) for r in (1, 2, 3)]
EX = [120.6, 163.3, 205.97, 248.62]
EY = 31.2
LY, LX = 55.5, [round(float(F["g0"][f"lcd_o{n}"].x + F["g0"][f"lcd{n}"].x) / 2, 2) for n in (1, 2, 3, 4)]
QX, QY = 42.8, 42.5
OW, OH = 16.89, 9.09
holes = (
    [arc(CX, CY, 133.65, 0, 354, 118), arc(QX, QY, 23.2, 0, 350, 70)]
    + [arc(x, EY, 15.1, 0, 350, 70) for x in EX]
    + [rr(x, y, OW, OH, 9) for x, y in OV.values()]
)
holes += [rr(x, y, 34.78, 9.17, 9) for x, y in NAV.values()] + [
    rr(*BIG["enter"], 28.02, 19.09, 2.6),
    rr(*BIG["deck"], 28.04, 27.96, 2.6),
    rr(*BIG["cancel"], 28.0, 19.07, 2.6),
]
holes += (
    [half(x, y, 17.0, 9.13, k % 2 == 0) for y in PY for k, x in enumerate(PX)]
    + [rr(x, LY, 36.7, 12.1, 9) for x in LX]
    + [rr(314.5, 31.3, 48.6, 14.95, 3.3)]
)
STRIPS = [(x, y) for y in (55.8, 72.1, 88.4) for x in (295.1, 333.8)] + [(333.9, y) for y in (101.6, 113.0, 124.3)]
N = 12
layers = [dict(xy=ctr(plate_line(0)), holes=[ctr(h) for h in holes], h=0.6)]
for k in range(N):
    z0, z1 = 0.6 + (UP - 0.6) * k / N, 0.6 + (UP - 0.6) * (k + 1) / N
    layers.append(
        dict(xy=ctr(plate_line(RUN * (k + 0.5) / N)), holes=[ctr(h) for h in holes], h=round(z1 - z0, 4), at=[0, 0, round(z0, 4)])
    )

# ---- case ----------------------------------------------------------------------------------------------------------------
WH = 45.6
ARCH = [[88, 15], [91, 14.2], [94.6, 11.9], [97.3, 9], [98.5, 6.4], [98.8, 4.5], [99.6, 1.6], [101.2, 0], [101.2, -5]]
ARCH = ARCH[::-1] + [[-x, z] for x, z in ARCH]
XR, RW, RT, RR = 284.45, 92.7, 35.85 - UND, 10.5
rec = (
    lambda g, b=-5: [[-RW / 2 - g, b]]
    + [[-RW / 2 - g, RT - RR]]
    + r2(
        [
            [-RW / 2 + RR - (RR + g) * math.cos(math.radians(a)), RT - RR + (RR + g) * math.sin(math.radians(a))]
            for a in range(0, 91, 9)
        ]
    )
    + r2(
        [
            [RW / 2 - RR + (RR + g) * math.sin(math.radians(a)), RT - RR + (RR + g) * math.cos(math.radians(a))]
            for a in range(0, 91, 9)
        ]
    )
    + [[RW / 2 + g, b]]
)
RD = 16.0
P.part(
    "case_shell",
    "Case: four walls with the rim round the top",
    "chassis",
    dict(w=W, d=D, h=ph(WH, "REAR+TOTAL", "from the lower edge to the rim", 0.6)),
    dims=dict(
        wall_draft=ph(1.1, "REAR", "each side, foot to top", 0.4),
        rim_band_w=AB(3.3, "light band round the black face, from 2.6 to 5.9 inside the foot of the wall"),
        rim_edge_r=ph(1.5, "REAR", tol=0.5),
        top_corner_r=AB(22.1, "inner line of the band", 1.0),
        wall_thickness=est(3.0, "usual for a moulded case of this size", 1.0),
        arch_w=AB(202.4, "front, at the lower edge, over the flared feet", 1.0),
        arch_top_w=AB(176.0, "straight upper edge", 2.0),
        arch_h=AB(15.0, "above the lower edge of the wall", 0.8),
        recess_w=ph(RW, "REAR+SOCK", tol=0.6),
        recess_top_z=ph(35.85, "REAR", tol=0.5),
        recess_corner_r=ph(RR, "REAR+SOCK", tol=1.0),
        recess_depth=ph(RD, "REAR+SOCK", "from the scale of the FireWire sockets in both pictures; 10 to 25 possible", 5),
        recess_x0=ph(238.1, "REAR"),
        recess_x1=ph(330.8, "REAR"),
        ledge_w=est(9.0, "inner ledge that carries the cover", 4),
        seam_above_edge=ph(1.3, "REAR", "fine line round the foot of the walls", 0.4),
    ),
    profile=dict(
        kind="solids",
        base="lower edge of the walls, 4.7 above the desk",
        solids=[
            dict(inset=[[0, 0], [0.95, 43.4], [1.25, 44.5], [1.8, 45.1], [2.6, 45.3], [5.95, WH]], w=WW, d=DD, r=28.0),
            dict(box=[WW - 7, DD - 7, 42.0], r=24.5, at=[0, 0, -1], cut=True),
            dict(box=[WW - 11.8, DD - 11.8, 20], r=22.1, at=[0, 0, WH - 2.55], cut=True),
            dict(box=[WW - 30, DD - 30, 80], r=14, at=[0, 0, -10], cut=True),
            dict(pts=rec(2.0, 0), d=RD - 2.2, at=[XR - WW / 2, -DD / 2 + 2.2 + (RD - 2.2) / 2, 0]),
            dict(pts=rec(0), d=RD * 2 + 2, at=[XR - WW / 2, -DD / 2, 0], cut=True),
            dict(pts=ARCH, d=24, at=[0, DD / 2, 0], cut=True),
        ],
        c="photo",
        src="TOP+TOTAL+REAR",
        tol=0.6,
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#1e2125",
    finish="black, fine matt texture",
    detail=[
        "Rounded box with leaning walls. A light band 3.3 mm wide runs round the black face; it is nearly level and catches the light.",
        "The front wall has a wide arch between two feet, so a hand can reach under it.",
        "The rear wall has a recess for the sockets, open below, with two round upper corners.",
        "Front, rear and left wall carry the maker logo in white and blue: keep these zones blank.",
    ],
    refs=[
        ("TOP", "outline and band from above"),
        ("TOTAL", "front wall and arch"),
        ("REAR", "rear wall and recess"),
        ("SOCK", "recess close up"),
        ("FAM", "front wall, arch, right end"),
        ("ANGLE", "left wall"),
    ],
    build=[
        "Rounded box with leaning walls, hollow.",
        "Cut the arch into the front wall and the recess into the rear wall.",
        "Line the recess with walls 2 mm thick.",
        "Round every edge about 0.5.",
    ],
    unknown=[
        "wall thickness",
        "how deep the space behind the front arch goes",
        "the right end was never photographed straight on",
    ],
)
P.part(
    "top_cover",
    "Black top cover",
    "plate",
    dict(w=AB(WW - 11.9), d=AB(DD - 11.9), h=est(2.5, "usual wall of a moulded cover", 0.8)),
    dims=dict(corner_r=AB(22.0, tol=1.0)),
    look=dict(type="plate"),
    material="ABS (est)",
    colour="#19191a",
    finish="black, fine matt texture",
    detail=[
        "A fine line parts it from the band of the case; whether it is a piece of its own can not be seen for certain.",
        "The grey plate lies on its rear part.",
    ],
    refs=[
        ("TOTAL", "black face with keys and fader"),
        ("TOP", "the same from above"),
        ("EDGE", "texture close up"),
        ("U1", "used unit"),
    ],
    build=["Flat plate, cut one opening per key, display, fader and light from assembly.json."],
    unknown=["whether cover and case are one moulding"],
)
P.part(
    "raised_plate",
    "Raised grey plate with the ring round the platter",
    "panel",
    dict(w=A(352.1, "at its foot"), d=A(340.8, "at its foot, from y 8.9 to the front of the ring at 349.7"), h=AB(UP, tol=0.25)),
    dims=dict(
        slope_run=ph(RUN, "TOP+REAR", "the slope is this wide in plan, 5.15 high", 0.4),
        foot_lip_h=ph(0.6, "REAR+SOCK", "bright upright lip at its foot", 0.3),
        ring_foot_r=A(RF),
        ring_hole_r=A(133.65, "edge of the well"),
        rear_corner_r=A(21.0, tol=0.7),
        step_right_y=A(160.9),
        step_right_x=A(325.5),
        step_left_y=A(258.4),
        step_right_corner_r=A(19.2),
        step_right_hollow_r=A(14.0),
        step_left_corner_r=A(20.1),
        step_left_hollow_r=A(15.0),
        divider_w=ph(1.65, "QUICK", "bar between two half keys"),
        foot_x0=A(8.3),
        foot_x1=A(360.4),
        foot_y0=A(8.9),
    ),
    profile=dict(kind="solids", base="black face", solids=layers, c="photo", src="TOP+TOTAL+REAR", tol=0.4),
    look=dict(type="panel"),
    material="ABS, painted (est)",
    colour="#7d7e7b",
    finish="dark silver paint, matt, fine grain",
    detail=[
        "Build the slope as ONE smooth flat bevel, 6.3 wide and 4.55 high above a lip of 0.6; the twelve steps in this file only stand for it.",
        "In front it steps back in two S-curves and goes on as a sloping ring round the platter.",
        "Between the two halves of each preset pair a bar 1.65 wide stays level with the plate.",
    ],
    refs=[
        ("TOP", "whole outline, traced"),
        ("TOTAL", "the same on a production unit"),
        ("EDGE", "left step and ring close up"),
        ("REAR", "height and slope"),
        ("SOCK", "slope and lip"),
        ("QUICK", "openings close up"),
        ("FAM", "ring round the platter"),
    ],
    build=[
        "Extrude the outline 0.6, then bevel inward to the upper face.",
        "Cut the well, the keys, displays, encoder dishes and the badge.",
        "Break every edge 0.3.",
    ],
    unknown=["whether it is a piece of its own or one moulding with the cover", "what lies below the platter"],
)
P.part(
    "bottom_plate",
    "Bottom plate",
    "panel",
    dict(
        w=est(WW - 7.6, "inside the walls", 3),
        d=est(DD - RD - 20, "from the socket panel to behind the front arch", 12),
        h=est(1.2, "steel sheet: a bright sheet edge shows below the sockets", 0.4),
    ),
    dims=dict(edge_z0=ph(4.3, "REAR", "sheet edge under the socket panel", 0.5), edge_z1=ph(5.55, "REAR", tol=0.5)),
    profile=dict(kind="solids", solids=[dict(box=[WW - 7.6, DD - RD - 20, 1.2], r=14)], c="est", src="REAR", tol=3),
    look=dict(type="panel"),
    material="steel sheet (est)",
    colour="#141415",
    finish="black",
    refs=[("REAR", "its edge below the sockets, screw heads and feet"), ("SOCK", "sheet edge and dark parts below")],
    build=["Flat sheet; the socket panel stands on its rear edge."],
    unknown=["no picture from below: outline, vents, label and screws are not known", "how it goes round the front arch"],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=ph(21.0, "REAR", "21.3 and 20.0 read", 0.7), h=ph(UND, "REAR", "case to desk", 0.6)),
    profile=dict(kind="solids", solids=[dict(cyl=[21.0, UND], bevel=0.6)], c="photo", src="REAR", tol=0.7),
    look=dict(type="foot"),
    material="rubber",
    colour="#0e0e0e",
    finish="matt",
    refs=[("REAR", "two feet under the rear edge"), ("SOCK", "left foot, dark, behind the wall")],
    build=["Low cylinder."],
    unknown=["shape of the sole", "round or square: only seen from the side"],
)
P.part(
    "base_screw",
    "Screw head under the case",
    "screw",
    dict(dia=ph(5.1, "REAR", tol=0.5), h=ph(2.9, "REAR", "from 1.8 to the sheet", 0.6)),
    profile=dict(
        kind="solids", solids=[dict(rz=[[0, 0], [2.55, 0], [2.55, 1.6], [2.0, 2.5], [0, 2.9]])], c="photo", src="REAR", tol=0.5
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#2a2a2b",
    finish="black",
    refs=[("REAR", "five heads below the edge"), ("SOCK", "two of them close up")],
    build=["Pan head."],
    unknown=["how many there are and how far in they stand"],
)

# ---- platter -------------------------------------------------------------------------------------------------------------
PT = 20.6
ROWS = [(122.26, 18.30, 139, 1.86, -1.01), (125.52, 15.06, 144, 2.68, -0.776), (128.76, 11.79, 149, 1.90, -0.559)]
P.part(
    "platter",
    "Motor platter",
    "platter",
    dict(dia=AB(265.2, "lower lip"), h=AB(PT, "top above the black face", 0.3)),
    dims=dict(
        lip_r=AB(132.6),
        lip_top_z=AB(8.1, "above the black face"),
        cone_bottom_r=AB(130.96),
        cone_bottom_z=AB(9.99),
        cone_top_r=AB(120.08),
        cone_top_z=AB(20.57),
        cone_angle_deg=AB(44.4, tol=1),
        top_band_inner_r=AB(117.9, "bright turned band seen beside the disc"),
        dot_rows=3,
        row_1_r=AB(122.26, tol=0.1),
        row_2_r=AB(125.52, tol=0.1),
        row_3_r=AB(128.76, tol=0.1),
        dot_small_dia=AB(1.88, tol=0.15),
        dot_big_dia=AB(2.68, tol=0.15),
        dot_rise=est(0.4, "low studs with a soft foot in the close-up", 0.2),
        lower_end_z=est(2.5, "hidden in the well", 2),
    ),
    profile=dict(
        kind="solids",
        base="black face",
        solids=[
            dict(
                rz=[
                    [4.0, 2.5],
                    [131.9, 2.5],
                    [132.6, 3.2],
                    [132.6, 8.1],
                    [130.96, 9.95],
                    [120.05, 20.55],
                    [119.9, PT],
                    [4.0, PT],
                    [4.0, 2.5],
                ],
                colour="#d5d6d7",
                metal=True,
            ),
            dict(rz=[[129.0, 9.9], [130.99, 9.99], [120.11, 20.57], [118.6, 20.4], [129.0, 9.9]], colour="#141416"),
        ],
        dots=[
            dict(r=r, count=n, dia=round(d + 0.5, 2), top_dia=d, z=z, lean_deg=45, rise=0.4, first_deg=q)
            for r, z, n, d, q in ROWS
        ],
        c="photo",
        src="TOP+TOTAL",
        tol=0.2,
    ),
    look=dict(type="turntable_platter", dot_color="#eceded"),
    material="aluminium (est)",
    colour="#d5d6d7",
    finish="both lips turned bright, cone satin black, dots bright",
    detail=[
        "Three rows of round studs, counted from the spindle: 139 small, 144 big, 149 small.",
        "first_deg counts from the rear edge, clockwise seen from above.",
        "Between the lower lip and the grey ring runs a dark gap of 1 mm.",
    ],
    motion=dict(kind="rotate", axis="z", rpm=[33.333, 45], note="driven by a 16-pole, 3-phase brushless motor"),
    refs=[
        ("TOP", "432 dots from above"),
        ("TOTAL", "the same dots from the front"),
        ("QUICK", "dots and lips close up"),
        ("EDGE", "edge from the side"),
        ("SOCK", "edge at desk level"),
    ],
    build=["Revolve the profile.", "Paint the cone black.", "Add the 432 studs."],
    unknown=["its top and its underside: no picture without the disc", "the well under it"],
)
P.part(
    "slip_mat",
    "Slip mat",
    "other",
    dict(
        dia=est(226.0, "smaller than the disc: a light gap shows under the disc edge in the socket close-up", 8),
        h=est(0.8, "felt or paper of usual thickness", 0.4),
    ),
    profile=dict(kind="revolve", rz=[[3.6, 0], [113, 0], [113, 0.8], [3.6, 0.8], [3.6, 0]], c="est", src="SOCK", tol=8),
    look=dict(type="platter"),
    material="felt (est)",
    colour="#1a1a1a",
    finish="matt",
    refs=[("SOCK", "gap between disc and platter"), ("BONE", "named among the supplied parts")],
    build=["Thin ring."],
    unknown=["print, material and size: never seen without the disc"],
)
g = [117.0 - k * 5.2 for k in range(1, 11)]
P.part(
    "control_disc",
    "Vinyl disc",
    "platter",
    dict(dia=AB(235.9, "edge of the disc"), h=est(1.5, "thin edge in the socket close-up", 0.4)),
    dims=dict(
        top_z=AB(22.87, "above the black face"),
        label_dia=AB(97.3),
        groove_outer_r=ph(116.0, "TOP", tol=1.5),
        groove_inner_r=ph(61.0, "TOP", "smooth field between grooves and label", 2.0),
    ),
    profile=dict(
        kind="revolve",
        rz=[[3.7, 0], [117.4, 0], [117.95, 0.5], [117.95, 1.0], [117.4, 1.5], [3.7, 1.5], [3.7, 0]],
        c="photo",
        src="TOP+TOTAL",
        tol=0.4,
    ),
    look=dict(type="platter"),
    material="vinyl",
    colour="#101112",
    finish="gloss black; fine grooves with about ten wider dark rings, a smooth field round the label",
    refs=[
        ("TOP", "grooves and label"),
        ("TOTAL", "edge"),
        ("SOCK", "edge from the side"),
        ("ANGLE", "gloss and light rays"),
        ("U1", "used unit"),
    ],
    motion=dict(
        kind="rotate", axis="z", rpm=[33.333, 45], note="held on the platter by the adapter in its middle; slips on the mat"
    ),
    build=["Revolve the profile.", "Fine circular bump from r 116 to r 61."],
    unknown=["exact spacing of the grooves"],
)
P.part(
    "disc_label",
    "Label of the disc",
    "label",
    dict(dia=AB(97.3), h=est(0.05, "paper", 0.03)),
    profile=dict(kind="revolve", rz=[[8.3, 0], [48.65, 0], [48.65, 0.05], [8.3, 0.05], [8.3, 0]], c="photo", src="TOP", tol=0.3),
    look=dict(type="label"),
    material="paper",
    colour="#0164a4",
    finish="satin, bright blue in the middle, darker below",
    detail=["It carries the series logo and a line drawing made of the maker's sign: leave the whole print out, keep the blue."],
    refs=[("TOP", "whole label"), ("TOTAL", "the same on a production unit"), ("ANGLE", "the same")],
    build=["Thin blue disc."],
)
LUG = [
    dict(
        xy=r2(
            [
                [
                    (8.0 + s * 4.9) * math.sin(math.radians(a)) + c * 1.5 * math.cos(math.radians(a)),
                    -(8.0 + s * 4.9) * math.cos(math.radians(a)) + c * 1.5 * math.sin(math.radians(a)),
                ]
                for s, c in ((-0.3, -1), (-0.3, 1), (0.9, 1), (1, 0.5), (1, -0.5), (0.9, -1))
            ]
        ),
        h=2.0,
        colour="#141415",
    )
    for a in (0, 120, 240)
]
P.part(
    "adapter",
    "Disc clamp with three lugs",
    "other",
    dict(dia=A(25.0, "over the three lugs", 0.6), h=AB(3.6, "from the disc to its top at 26.5", 0.6)),
    dims=dict(ring_dia=A(16.2), hole_dia=A(11.6), lug_w=A(3.0, tol=0.4), lug_h=est(2.0, "lower than the ring", 0.8)),
    profile=dict(
        kind="solids",
        solids=LUG + [dict(rz=[[5.8, 0], [8.1, 0], [8.1, 3.1], [7.6, 3.6], [5.8, 3.6], [5.8, 0]])],
        c="photo",
        src="TOP",
        tol=0.6,
    ),
    look=dict(type="other"),
    material="plastic (est)",
    colour="#141415",
    finish="satin black",
    detail=["Three lugs, one pointing to the rear, 120 degrees apart; they lie in notches of the disc label."],
    refs=[
        ("TOP", "ring and lugs from above"),
        ("TOTAL", "the same from the front"),
        ("EDGE", "at the upper right edge of the picture"),
        ("ANGLE", "on the disc"),
    ],
    build=["Ring with three lugs."],
    unknown=["how it locks on the spindle"],
)
P.part(
    "spindle",
    "Spindle",
    "other",
    dict(dia=A(11.4, "collar", 0.4), h=AB(5.7, "from the platter top at 20.6 to 26.3", 0.6)),
    dims=dict(head_dia=A(8.0, tol=0.4), collar_step=est(0.6, "light edge only", 0.4)),
    profile=dict(
        kind="solids",
        solids=[dict(cyl=[11.4, 5.1], bevel=0.3), dict(cyl=[8.0, 5.7], bevel=0.6)]
        + [dict(box=[1.6, 3.0, 3], at=[s * 5.2, 0, 4.2], cut=True) for s in (-1, 1)],
        c="photo",
        src="TOP",
        tol=0.5,
    ),
    look=dict(type="spindle"),
    material="steel",
    colour="#b9bab8",
    finish="turned, bright",
    detail=["Two small notches in the collar."],
    refs=[("TOP", "head, collar and notches"), ("TOTAL", "from the front")],
    build=["Two cylinders and two notches."],
    unknown=["its lower part"],
)

# ---- encoders and displays -------------------------------------------------------------------------------------------------
KN = [[0, -1.8], [7.5, -1.8], [7.5, 0.2], [7.3, 2.0], [6.6, 6.0], [5.9, 11.0], [5.4, 16.0], [5.05, 20.6], [4.6, 21.4], [0, 21.75]]
P.part(
    "knob",
    "Encoder knob",
    "encoder",
    dict(dia=AB(15.0, "at its foot"), h=ph(21.75, "REAR+TOTAL", "above the grey plate", 0.6)),
    dims=dict(top_dia=AB(9.8), opening_dia=est(15.6, "the dish leaves a narrow gap", 0.4)),
    profile=dict(kind="revolve", rz=KN, base="upper face of the grey plate", c="photo", src="REAR+SOCK", tol=0.4),
    look=dict(type="encoder", style="rubber_tall", cap_color="#1a1a1a"),
    material="soft rubber",
    colour="#1a1a1a",
    finish="matt, no pointer",
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.5, "usual tact travel", 0.4)),
    refs=[
        ("SOCK", "outline from the side"),
        ("REAR", "four of them"),
        ("ENC", "close up"),
        ("TOP", "from above"),
        ("U5", "used unit"),
    ],
    build=["Revolve the profile."],
    unknown=["whether pressing it does something: not stated in the sources read"],
)
SL = [
    dict(
        box=[1.35, 3.9, 6],
        r=0.6,
        turn=a,
        at=[round(11.25 * math.sin(math.radians(a)), 3), round(-11.25 * math.cos(math.radians(a)), 3), -3],
        cut=True,
    )
    for a in range(0, 360, 20)
]
P.part(
    "encoder_dish",
    "Dish with the LED ring",
    "dial",
    dict(dia=A(31.75), h=ph(0.8, "REAR+SOCK", "its rim stands this much above the plate", 0.3)),
    dims=dict(
        groove_r=A(15.2, "fine dark line", 0.2),
        slot_count=A(18, "counted", 0),
        slot_w=A(1.35, tol=0.2),
        slot_r0=A(9.3),
        slot_r1=A(13.2),
        dish_depth=ph(1.8, "TOP", "from the shift of the knob foot against the rim", 0.7),
        hole_dia=A(15.6, tol=0.4),
    ),
    profile=dict(
        kind="solids",
        base="upper face of the grey plate",
        solids=[dict(rz=[[7.8, -2.6], [14.9, -0.9], [14.9, 0.1], [7.8, -1.8], [7.8, -2.6]])]
        + SL
        + [
            dict(rz=[[7.8, -3.2], [14.9, -1.5], [14.9, -0.7], [7.8, -2.4], [7.8, -3.2]], colour="#241012"),
            dict(rz=[[14.8, -1.2], [15.07, -1.2], [15.07, 0.1], [14.8, 0.1], [14.8, -1.2]], colour="#141414"),
            dict(rz=[[15.07, -0.5], [15.875, 0], [15.875, 0.3], [15.6, 0.8], [15.3, 0.8], [15.07, 0.5], [15.07, -0.5]]),
        ],
        c="photo",
        src="TOP+ENC",
        tol=0.4,
    ),
    look=dict(type="led_ring", leds=18, style="slots"),
    material="painted plastic, clear red windows",
    colour="#7d7e7b",
    finish="as the plate",
    light=dict(colour="#ff1e14", where="each of the 18 slots; also shines into the foot of the knob"),
    detail=["Slot 1 points to the rear, the others follow every 20 degrees; dark when off."],
    refs=[
        ("TOP", "slots lit and dark"),
        ("ENC", "close up"),
        ("TOTAL", "all four from the front"),
        ("U5", "used unit"),
        ("REAR", "raised rims"),
    ],
    build=["Revolve the dish.", "Cut 18 slots with round ends and close them with a red window."],
    unknown=["exact depth of the dish"],
)
LCDREF = [
    ("TOP", "lit, with text"),
    ("ENC", "close up"),
    ("TOTAL", "switched off"),
    ("U5", "used unit"),
    ("U4", "the lower four"),
]


def lcd(id, name, w, d, gw, gd, back, light, src):
    P.part(
        id,
        name,
        "display",
        dict(w=A(gw, "visible glass"), d=A(gd, "visible glass"), h=est(0.1, "glass lies below the face", 0.1)),
        dims=dict(
            opening_w=A(w),
            opening_d=A(d),
            opening_corner_r=A(d / 2 - 0.05),
            frame_depth=est(
                -back,
                "dark tray with a sloping edge; its shift in the straight picture says 1.8, both pictures together say less",
                0.9,
            ),
            characters=8,
        ),
        profile=dict(
            kind="solids",
            base="face round it",
            solids=[
                dict(
                    xy=r2(rr(0, 0, w - 0.1, d - 0.1, 9)),
                    holes=[r2(rr(0, 0, w - 1.7, d - 1.7, 9))],
                    h=round(-back + 0.1, 2),
                    at=[0, 0, back],
                    colour="#101010",
                ),
                dict(xy=r2(rr(0, 0, w - 0.2, d - 0.2, 9)), h=0.6, at=[0, 0, back - 0.6], colour="#101010"),
                dict(box=[gw, gd, 0.1], at=[0, 0, back], colour=light, glow=0.5),
            ],
            c="photo",
            src="TOP+TOTAL",
            tol=0.8,
        ),
        look=dict(type="display", style="lcd", light=light),
        material="LCD behind a clear window",
        colour="#141414",
        finish="gloss",
        light=dict(colour=light, where="whole field; dark grey-green when off"),
        refs=LCDREF,
        build=["Dark tray with round ends, glass on its floor."],
        unknown=["exact depth"],
        detail=["One line of 8 characters, 5 x 7 dots each."],
    )


lcd("lcd_top", "Character display on the grey plate", 36.7, 12.1, 28.5, 6.98, -1.6, "#a7af02", "g0")
lcd("lcd_low", "Character display on the black face", 36.97, 12.49, 28.49, 6.85, -1.6, "#a7af02", "k0")
P.part(
    "cue_display",
    "Round cue position display",
    "display",
    dict(dia=A(36.4, "visible glass"), h=est(0.1, "glass lies below the face", 0.1)),
    dims=dict(
        opening_dia=A(46.4, "inner edge of the grey ring"),
        ring_outer_dia=A(51.5),
        ring_h=ph(1.0, "REAR", "above the plate", 0.3),
        cone_depth=est(3.0, "read by eye in the review photo", 1.0),
    ),
    profile=dict(
        kind="solids",
        base="upper face of the grey plate",
        solids=[
            dict(
                rz=[[23.2, -0.5], [25.75, -0.5], [25.75, 0], [25.2, 0.7], [24.5, 1.0], [23.6, 0.8], [23.2, 0.3], [23.2, -0.5]],
                colour="#7d7e7b",
            ),
            dict(rz=[[19.4, -1.2], [23.19, -1.2], [23.19, 0.1], [19.4, -0.1], [19.4, -1.2]], colour="#131313"),
            dict(rz=[[18.2, -3.0], [19.4, -3.0], [19.4, -0.1], [19.0, -0.1], [18.2, -3.0]], colour="#5a5a58"),
            dict(cyl=[36.6, 0.6], at=[0, 0, -3.5], colour="#036bdb", glow=0.6),
        ],
        c="photo",
        src="TOP+TOTAL",
        tol=0.8,
    ),
    look=dict(type="display", style="lcd round", light="#036bdb"),
    material="LCD behind a clear window",
    colour="#036bdb",
    finish="gloss",
    light=dict(colour="#036bdb", where="whole field; grey-green when off"),
    detail=[
        "Shows a turning mark for the platter and a figure or letter for the virtual deck.",
        "Order from outside: grey raised ring, black ring, grey cone going down, glass.",
    ],
    refs=[
        ("TOP", "lit"),
        ("TOTAL", "off, with ring and cone"),
        ("ANGLE", "lit, letter A"),
        ("REAR", "height of the ring, early unit"),
        ("U1", "used unit"),
    ],
    build=["Revolve the rings.", "Blue glass on the floor."],
    unknown=["exact depth"],
)
P.part(
    "badge",
    "Logo window",
    "lens",
    dict(w=A(48.6), d=A(14.95), h=est(0.1, "flush", 0.1)),
    dims=dict(corner_r=A(3.3)),
    profile=dict(
        kind="solids", solids=[dict(xy=r2(rr(0, 0, 48.4, 14.8, 3.2)), h=1.1, at=[0, 0, -1.0])], c="photo", src="TOP", tol=0.3
    ),
    look=dict(type="other", style="gloss window"),
    material="clear plastic, black behind",
    colour="#17191a",
    finish="gloss",
    light=dict(colour="#3a3cff", where="two letters of the logo light blue-white; leave the logo out"),
    refs=[("TOP", "lit"), ("TOTAL", "off"), ("PRE", "close up"), ("U1", "used unit")],
    build=["Flush dark window without any logo."],
)
P.part(
    "label_strip",
    "Writing strip",
    "label",
    dict(w=A(35.17), d=A(4.24), h=est(0.1, "flush inlay", 0.1)),
    profile=dict(kind="solids", solids=[dict(xy=r2(rr(0, 0, 35.17, 4.24, 2.12)), h=0.1)], c="photo", src="TOP", tol=0.2),
    look=dict(type="label"),
    material="white plastic film (est)",
    colour="#dfe5e6",
    finish="satin",
    refs=[("TOP", "nine strips"), ("QUICK", "close up"), ("PRE", "close up"), ("U1", "used unit")],
    build=["White inlay with round ends, level with the plate."],
)

# ---- keys ----------------------------------------------------------------------------------------------------------------
GREY = "#8b8982"
LIT = "ring or word lights white, red, green or orange (seen in the pictures); light grey when off"


def key(id, name, w, d, r, h, ow, od, refs, hs, shape=None, kind="button", extra=(), **k):
    low = -2.5
    body = shape or [dict(inset=[[0, low], [0, h - 0.35], [0.12, h - 0.12], [0.38, h]], w=w, d=d, r=r)]
    P.part(
        id,
        name,
        kind,
        dict(w=A(w), d=A(d), h=ph(h, hs, "above the face it stands on", 0.4)),
        dims=dict(
            opening_w=A(ow),
            opening_d=A(od),
            opening_corner_r=A(k.pop("or_", min(r + 0.8, od / 2 - 0.05)), tol=0.4),
            corner_r=A(r, tol=0.4),
            top_bevel=ph(0.35, "QUICK", tol=0.2),
            **k.pop("dims", {}),
        ),
        profile=dict(kind="solids", base="face it stands on", solids=body + list(extra), c="photo", src="TOP+TOTAL", tol=0.4),
        look=dict(type=k.pop("type", "button"), style=k.pop("style", "pill"), light="#ffffff", cap_color=GREY, photo_color=GREY),
        material="translucent plastic, painted",
        colour=GREY,
        finish="dark silver paint, matt, soft edge",
        light=dict(colour="#ffffff", where=LIT),
        motion=dict(kind="press", axis="z", travel_mm=est(0.5 if kind == "button" else 0.8, "usual for keys of this kind", 0.4)),
        refs=refs,
        build=["Rounded block with a soft upper edge.", "Let ring, sign or word glow through the paint."],
        **k,
    )


OVAL = (15.27, 7.4)
key(
    "key_oval_grey",
    "Oval key on the grey plate",
    *OVAL,
    3.69,
    1.3,
    OW,
    OH,
    [("TOP", "eight of them"), ("QUICK", "close up"), ("ENC", "four lit"), ("TOTAL", "from the front"), ("REAR", "height")],
    "REAR+TOTAL",
)
key(
    "key_oval_black",
    "Oval key on the black face",
    15.37,
    7.64,
    3.81,
    1.55,
    17.0,
    9.2,
    [("TOP", "six of them"), ("EDGE", "SNAP key close up"), ("TOTAL", "from the front"), ("FADER", "early unit with words")],
    "TOTAL",
)


def halves(id, name, w, d, h, ow, od, refs, hs):
    for s, left in (("l", True), ("r", False)):
        sh = lambda e: r2(half(0, 0, w - 2 * e, d - 2 * e, left))
        key(
            f"{id}_{s}",
            f'{name}, {"left" if left else "right"} half',
            w,
            d,
            0.8,
            h,
            ow,
            od,
            refs,
            hs,
            shape=[
                dict(xy=sh(0), h=round(h - 0.35 + 2.5, 3), at=[0, 0, -2.5]),
                dict(xy=sh(0.15), h=0.2, at=[0, 0, round(h - 0.35, 3)]),
                dict(xy=sh(0.35), h=0.15, at=[0, 0, round(h - 0.15, 3)]),
            ],
            detail=[f'Outer end ({"left" if left else "right"}) round, the end beside its partner straight.'],
            or_=4.4,
        )


halves(
    "key_preset",
    "Preset key",
    15.34,
    7.55,
    1.3,
    17.0,
    9.13,
    [("TOP", "twelve halves in six pairs"), ("QUICK", "close up, 24 px per mm"), ("PRE", "lit"), ("REAR", "height")],
    "REAR+TOTAL",
)
halves(
    "key_search",
    "Search key",
    15.45,
    7.64,
    1.55,
    16.9,
    9.2,
    [("TOP", "four halves in two pairs"), ("TRN", "lit"), ("TOTAL", "from the front"), ("U1", "used unit")],
    "TOTAL",
)
key(
    "key_nav",
    "Page key",
    33.0,
    7.47,
    3.72,
    1.3,
    34.78,
    9.17,
    [("TOP", "four of them"), ("TOTAL", "from the front"), ("EDGE", "behind the platter, lit blue"), ("U1", "used unit")],
    "REAR+TOTAL",
)
key(
    "key_enter",
    "ENTER and CANCEL key",
    26.23,
    17.37,
    1.8,
    1.3,
    28.0,
    19.08,
    [("TOP", "two of them"), ("EDGE", "close up, lit"), ("TOTAL", "from the front"), ("ANGLE", "from the left")],
    "TOTAL",
    style="square",
)
key(
    "key_deck",
    "DECK SELECT key",
    26.19,
    26.31,
    1.8,
    1.3,
    28.04,
    27.96,
    [("TOP", "from above"), ("EDGE", "close up, lit red"), ("TOTAL", "from the front"), ("ANGLE", "from the left")],
    "TOTAL",
    style="square",
)


def slit(h, w, y):
    return [
        dict(box=[w, 2.26, 3], r=1.1, at=[0, y, round(h - 0.5, 2)], cut=True),
        dict(box=[w - 0.1, 2.2, 0.3], r=1.05, at=[0, y, round(h - 0.8, 2)], colour="#3a3b3a"),
    ]


TH = 2.2
TR = [
    ("TOP", "from above, CUE and PLAY lit"),
    ("TRN", "close up, lit"),
    ("TOTAL", "slits when off"),
    ("ANGLE", "from the left"),
    ("U1", "used unit"),
]
for id, name, w, d, ow, lw, dy in (
    ("key_cue", "CUE and PLAY/PAUSE key", 33.32, 18.3, 35.1, 14.4, -4.75),
    ("key_sync", "SYNC and BPM key", 26.45, 18.33, 28.2, 14.8, -4.9),
):
    key(
        id,
        name,
        w,
        d,
        3.2,
        TH,
        ow,
        20.1,
        TR,
        "TOTAL",
        extra=slit(TH, lw, dy),
        style="square led_slit",
        dims=dict(
            slit_w=A(lw),
            slit_d=A(2.26),
            slit_from_middle=A(dy, "toward the rear"),
            slit_depth=est(0.5, "soft shade in the review photo", 0.3),
        ),
        detail=["A sunk light slit with round ends near the rear edge: red, green or orange when lit, dark grey when off."],
    )
key(
    "key_trigger",
    "Trigger key",
    25.52,
    8.6,
    0.9,
    1.55,
    27.2,
    10.3,
    [("TOP", "four of them"), ("U4", "used unit"), ("TOTAL", "from the front"), ("FAM", "early unit")],
    "TOTAL",
    style="square",
)
key(
    "pad",
    "Pad",
    25.46,
    20.13,
    0.9,
    1.55,
    27.1,
    21.8,
    [("TOP", "four of them"), ("U4", "used unit"), ("TOTAL", "from the front"), ("FAM", "early unit")],
    "TOTAL",
    kind="pad",
    type="performance_pad",
    style="square",
    detail=["Velocity sensitive (brochure)."],
)

# ---- pitch fader, range window, eject light -------------------------------------------------------------------------------------------------
FH = 14.3
TT_ = lambda v, how=None, tol=0.6: ph(v, "TOTAL", how or "corners read in the solved review photo", tol)
P.part(
    "pitch_cap",
    "Cap of the pitch fader",
    "fader_cap",
    dict(
        cap=dict(
            w=TT_(19.3, tol=0.4),
            d=TT_(9.2, "foot of the rear face to foot of the front flank; the rear foot is half hidden", 1.0),
            h=ph(FH, "SOCK+FAM", "body 12.7 high in the soft rear close-up, 1.6 above the face; 15.5 read on the early cap", 1.2),
            color="#1c1c1d",
            finish="satin",
            line=True,
            line_color="#8d8d90",
        )
    ),
    dims=dict(
        top_w=TT_(18.7, tol=0.4),
        top_d=TT_(5.2, "flat top from the rear edge to the round front edge"),
        line_from_rear=TT_(1.8, "fine groove across the top", 0.4),
        line_w=TT_(0.4, tol=0.2),
        gap_below=est(1.5, "dark shade under the cap", 0.7),
    ),
    profile=dict(
        kind="two outlines",
        wide=[[-9.65, 1.5], [9.65, 1.5], [9.35, FH - 0.3], [9.1, FH], [-9.1, FH], [-9.35, FH - 0.3]],
        narrow=[
            [-4.6, 1.5],
            [4.6, 1.5],
            [1.6, FH - 2.2],
            [1.2, FH - 1.1],
            [0.5, FH - 0.3],
            [-0.4, FH],
            [-2.3, FH],
            [-2.35, FH - 0.35],
            [-2.65, FH - 0.35],
            [-2.7, FH],
            [-4.2, FH],
            [-4.4, FH - 0.3],
        ],
        c="photo",
        src="TOTAL+SOCK",
        tol=0.8,
    ),
    look=dict(type="pitch_fader"),
    material="plastic",
    colour="#1c1c1d",
    finish="satin black, a fine line across the top that shines silver in some light",
    motion=dict(kind="slide", axis="y", travel_mm=pub(100, "BRO", "motorised, moves by itself")),
    refs=[
        ("TOTAL", "production unit: top, front flank, line"),
        ("U1", "used unit, seen from above"),
        ("U2", "second used unit"),
        ("SOCK", "outline from the rear"),
        ("FAM", "other cap of the early unit, with a white line"),
        ("FADER", "the early cap from above"),
    ],
    detail=[
        "A wedge: upright rear face, flat top with a fine line, front flank leaning forward.",
        "The early cap (maker photo, fader close-up) is another one: 15.9 x 19.8, a saddle with a thin blade across and a white line.",
    ],
    build=["Body both outlines share.", "Fine line across the top."],
    unknown=["the rear face", "where the lever stands under it"],
)
P.part(
    "fader_slot",
    "Slot of the pitch fader",
    "fader_slot",
    dict(w=AB(2.6, "2.3 and 2.7 read", 0.3), d=A(111.07, tol=0.6), h=est(0.1, "cut in the face", 0.1)),
    dims=dict(depth=est(6, "dark", 3)),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[2.6, 111.0, 0.3], at=[0, 0, -2.6], colour="#050505"),
            dict(box=[2.5, 111.0, 0.1], at=[0, 0, -2.5], colour="#050505"),
        ],
        c="photo",
        src="TOP",
        tol=0.4,
    ),
    look=dict(type="fader_slot"),
    material="opening in the cover",
    colour="#050505",
    finish="matt",
    refs=[("TOP", "whole slot"), ("FADER", "lower end"), ("TOTAL", "from the front")],
    build=["Narrow slit with square ends."],
)
P.part(
    "range_window",
    "Window of the pitch range lights",
    "lens",
    dict(w=A(9.2), d=A(35.27), h=est(0.1, "flush", 0.1)),
    dims=dict(opening_w=A(9.3), opening_d=A(35.4), opening_corner_r=A(4.55), leds=4, led_pitch=A(8.9, "between the figures")),
    profile=dict(
        kind="solids", solids=[dict(xy=r2(rr(0, 0, 9.2, 35.27, 4.6)), h=1.1, at=[0, 0, -1.0])], c="photo", src="TOP", tol=0.3
    ),
    look=dict(type="other", style="gloss window"),
    material="smoked plastic",
    colour="#0a0a0b",
    finish="gloss",
    light=dict(colour="#ff2a20", where="the figure of the chosen range"),
    refs=[("TOP", "figures 8, 16, 25, 50"), ("TOTAL", "off"), ("ANGLE", "one figure lit red"), ("FAM", "early unit")],
    build=["Flush gloss window; the figures light from behind."],
)
P.part(
    "zero_led",
    "Pitch zero light",
    "led",
    dict(dia=A(2.9), h=est(0.3, "dome just below the face", 0.3)),
    dims=dict(opening_dia=ph(5.1, "TOTAL", "round sink", 0.4)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[1.5, -1.6], [2.5, -0.1], [2.54, 0], [2.5, -1.8], [1.5, -1.8], [1.5, -1.6]], colour="#0e0e0e"),
            dict(rz=[[0, -1.8], [1.45, -1.8], [1.45, -0.6], [1.0, 0.1], [0, 0.3]], colour="#ff2a20", glow=0.8),
        ],
        c="photo",
        src="TOTAL+TOP",
        tol=0.4,
    ),
    look=dict(type="led", color="#ff2a20"),
    material="clear LED",
    colour="#ff2a20",
    finish="gloss",
    light=dict(colour="#ff2a20", where="whole dome; clear glass when off"),
    refs=[
        ("FADER", "lit red"),
        ("TOTAL", "off: clear dome in its sink"),
        ("TOP", "from above"),
        ("VDJ", "red light beside the fader: pitch at zero"),
    ],
    build=["Small dome in a round sink."],
    detail=["Lit while the pitch stands at zero."],
)

# ---- rear ----------------------------------------------------------------------------------------------------------------
s_ = lambda v, how=None, tol=0.3: ph(v, "SOCK+REAR", how, tol)
PZ0, PZ1 = 5.6, 35.4
HO = [
    [
        [c - 4.66, a],
        [c - 4.66, a + 9.2],
        [c - 3.0, a + 9.2 + 1.2],
        [c + 3.0, a + 9.2 + 1.2],
        [c + 4.66, a + 9.2],
        [c + 4.66, a],
        [c + 2.6, a - 3.9],
        [c - 2.6, a - 3.9],
    ]
    for c, a in ()
]
P.part(
    "socket_panel",
    "Socket panel in the recess",
    "panel",
    dict(w=s_(92.0, tol=0.8), d=s_(PZ1 - PZ0, "height on the wall", 0.8), h=est(1.2, "steel sheet", 0.4)),
    profile=dict(kind="solids", solids=[dict(box=[92.0, round(PZ1 - PZ0, 2), 1.2], r=1.0)], c="photo", src="SOCK+REAR", tol=0.8),
    look=dict(type="panel"),
    material="steel sheet (est)",
    colour="#1b1c1f",
    finish="black, smooth matt; white printing",
    refs=[("SOCK", "whole panel, production print"), ("REAR", "the same, early print"), ("BOX", "printed on the box")],
    build=["Flat panel standing at the end of the recess, two screws hold it."],
    unknown=["exact depth of the recess"],
)
P.part(
    "rocker",
    "Power switch",
    "switch",
    dict(w=s_(15.2), hgt=s_(20.7), protrude=est(2.2, "frame 1.2, the pressed half stands out more", 0.8)),
    dims=dict(rocker_w=s_(10.2), rocker_h=s_(15.0), frame_h=est(1.2, "usual", 0.4)),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=r2(rr(0, 0, 15.2, 20.7, 0.5)), holes=[r2(rr(0, 0, 10.6, 15.6, 1.2))], h=1.2),
            dict(box=[10.4, 15.4, 0.3], r=1.0),
            dict(side=[[-7.4, 0], [-7.4, 1.0], [-3.5, 1.0], [0, 0.9], [5.5, 2.2], [7.4, 1.6], [7.4, 0]], w=10.0, round=0.2),
            dict(box=[0.6, 3.4, 0.06], at=[0, -4.3, 0.95], colour="#f2f2ee"),
        ],
        c="photo",
        src="SOCK",
        tol=0.6,
    ),
    look=dict(type="power_switch", style="rocker"),
    material="plastic",
    colour="#17171a",
    finish="satin; white I above, white O below",
    motion=dict(kind="tilt", axis="x", range_deg=est(14, "usual rocker", 5)),
    refs=[("SOCK", "close up"), ("REAR", "straight on"), ("U6", "cable side of a used unit")],
    build=["Frame with a tilting rocker, white I and O."],
    unknown=["exact tilt"],
)
P.part(
    "dc_inlet",
    "DC inlet",
    "socket",
    dict(w=s_(9.3), hgt=s_(11.2), protrude=est(0.6, "frame just in front of the panel", 0.4)),
    dims=dict(hole_dia=s_(6.1), pin_dia=s_(2.0, tol=0.2), hole_above_middle=s_(0.75)),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[9.3, 11.2, 0.6], r=0.2),
            dict(cyl=[6.1, 3], at=[0, -0.75, 0.15], cut=True),
            dict(cyl=[6.0, 0.1], at=[0, -0.75, 0.1], colour="#060606"),
            dict(cyl=[2.0, 0.4], at=[0, -0.75, 0.15], colour="#c9c9c9", metal=True),
        ],
        c="photo",
        src="SOCK",
        tol=0.3,
    ),
    look=dict(type="socket", style="dc_jack"),
    material="plastic, nickel pin",
    colour="#17171a",
    finish="satin",
    refs=[("SOCK", "close up"), ("REAR", "straight on")],
    build=["Block with a round hole and a pin."],
)
oct_ = lambda e: [
    [-4.66 + e, -7.16 + e + 1.0],
    [-3.7 + e * 0.6, -7.16 + e],
    [3.7 - e * 0.6, -7.16 + e],
    [4.66 - e, -7.16 + e + 1.0],
    [4.66 - e, 3.6],
    [2.6 - e * 0.4, 7.16 - e],
    [-2.6 + e * 0.4, 7.16 - e],
    [-4.66 + e, 3.6],
]
P.part(
    "firewire",
    "FireWire socket, 6-pin",
    "socket",
    dict(
        w=s_(9.33, "opening in the panel"),
        hgt=s_(14.3, "opening in the panel"),
        protrude=est(0.3, "shell level with the panel", 0.3),
    ),
    dims=dict(shell_w=s_(8.4), shell_h=s_(12.9), tongue_w=s_(2.0), tongue_h=s_(6.6)),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=r2(oct_(0)), h=0.05, colour="#050505"),
            dict(xy=r2(oct_(0.45)), holes=[r2(oct_(1.0))], h=0.3, colour="#d6d7d8", metal=True),
            dict(box=[2.0, 6.6, 0.25], at=[0, -0.8, 0], colour="#2c2c2e"),
        ],
        c="photo",
        src="SOCK",
        tol=0.3,
    ),
    look=dict(type="socket", style="firewire"),
    material="plated steel shell, black tongue",
    colour="#d6d7d8",
    finish="bright",
    refs=[("SOCK", "close up"), ("REAR", "straight on"), ("CABLE", "the plug of the supplied cable")],
    build=["Shell: rectangle whose lower end is cut to a point on both sides.", "Tongue in the middle."],
    unknown=["depth"],
)
P.part(
    "panel_screw",
    "Screw of the socket panel",
    "screw",
    dict(dia=s_(5.0), h=est(1.4, "low pan head", 0.4)),
    dims=dict(cross_w=s_(2.8, tol=0.4)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [2.5, 0], [2.5, 0.5], [1.9, 1.2], [0, 1.4]]),
            dict(box=[2.8, 0.6, 1.5], at=[0, 0, 0.7], cut=True),
            dict(box=[0.6, 2.8, 1.5], at=[0, 0, 0.7], cut=True),
        ],
        c="photo",
        src="SOCK",
        tol=0.3,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#17171a",
    finish="black",
    refs=[("SOCK", "two of them close up"), ("REAR", "the same")],
    build=["Pan head with a cross."],
    unknown=["thread"],
)

# ---- places --------------------------------------------------------------------------------------------------------------
MX, MY = est(WW / 2, "middle", 0.3), est(DD / 2, "middle", 0.5)
P.place("case_shell", "body", MX, MY, UND)
P.place("top_cover", "cover", MX, MY, HH - 2.5, parent="body")
P.place("raised_plate", "raised_plate", MX, MY, HH, parent="cover")
P.place("bottom_plate", "bottom", MX, est(RD + 1 + (DD - RD - 20) / 2, "inside the walls", 4), 4.35, parent="body")
for n, (x, y) in enumerate(((43.4, 35.0), (325.6, 35.0), (43.4, 377.0), (325.6, 377.0))):
    P.place(
        "foot",
        f"foot_{n + 1}",
        ph(x, "REAR", tol=0.8) if n < 2 else est(x, "below the rear foot", 6),
        est(y, "not seen from below", 12),
        0.0,
        parent="bottom",
    )
for n, x in enumerate((352.4, 312.5, 292.6, 227.3, 105.8)):
    P.place(
        "base_screw",
        f"base_screw_{n + 1}",
        ph(x, "REAR", tol=1.0),
        est(26.0, "just behind the rear edge", 10),
        UND,
        face="bottom",
        parent="bottom",
    )
AX, AY = AB(CX, "centre of 432 dots", 0.2), AB(CY, "centre of 432 dots", 0.3)
P.put(
    "platter",
    "platter.platter",
    (AX, AY),
    "platter",
    "Motor platter",
    rim=dict(
        bottom_r=132.6, bottom_h=2.5, lip_r=132.6, lip_h=8.1, cone_bottom_h=9.99, cone_top_r=120.08, cone_top_h=20.57, top_h=PT
    ),
    strobe=dict(rows=[dict(r_top_view=r, count=n, dot_mm=d, first_deg=q) for r, z, n, d, q in ROWS], rise_mm=0.4),
    slipmat=dict(dia=226.0, top_h=PT + 0.8, thickness=0.8),
    control_disc=dict(dia=235.9, top_h=22.87, thickness=1.5, label_dia=97.3),
    motorised=True,
    top_dia=239.8,
)
P.place("slip_mat", "platter.slip_mat", AX, AY, HH + PT, parent="platter.platter")
P.place("control_disc", "platter.disc", AX, AY, HH + PT + 0.8, parent="platter.slip_mat")
P.place("disc_label", "platter.label", AX, AY, HH + 22.9, parent="platter.disc")
P.place("adapter", "platter.clamp", AX, AY, HH + 22.92, parent="platter.disc")
P.put("spindle", "platter.spindle", (AX, AY), "platter", "Spindle", z_base=HH + PT)
R = dict(on="raised")
P.put("cue_display", "display.cue_position", (A(QX), A(QY)), "display", "Cue position and virtual deck", **R)
for n, x in enumerate(EX, 1):
    P.place("encoder_dish", f"encoder.dish_{n}", A(x), A(EY), 0, on="raised", parent="raised_plate")
    P.put("knob", f"encoder.knob_{n}", (A(x), A(EY)), "encoders", f"Encoder {n}", led_ring=18, **R)
    P.put("lcd_top", f"encoder.display_{n}", (A(LX[n - 1]), A(LY)), "encoders", f"Display of encoder {n}", **R)
    P.put("key_oval_grey", f"encoder.key_{n}", tuple(A(v) for v in OV[f"enc_k{n}"]), "encoders", f"Key of encoder {n}", **R)
P.put("key_oval_grey", "encoder.select", tuple(A(v) for v in OV["enc_sel"]), "encoders", "Encoder page key (no word on it)", **R)
for i, (x, y) in NAV.items():
    P.put("key_nav", f"page.{i}", (A(x), A(y)), "page", i.upper(), label=i.upper(), cap_text=i.upper(), **R)
for i, w in (("enter", "ENTER"), ("deck", "DECK SELECT"), ("cancel", "CANCEL")):
    P.put(
        "key_deck" if i == "deck" else "key_enter", f"page.{i}", (A(BIG[i][0]), A(BIG[i][1])), "page", w, label=w, cap_text=w, **R
    )
P.place("badge", "badge", A(314.5), A(31.3), 0, on="raised", parent="raised_plate")
for r, y in enumerate(PY):
    for c, x in enumerate(PX):
        P.put(
            "key_preset_" + ("l" if c % 2 == 0 else "r"),
            f"preset.key_{r * 4 + c + 1}",
            (A(x), A(y)),
            "preset",
            f"Preset key {r * 4 + c + 1} (row {r + 1})",
            **R,
        )
for n in (1, 2, 3):
    P.put("key_oval_grey", f"preset.bank_{n}", tuple(A(v) for v in OV[f"pre_b{n}"]), "preset", f"Preset bank {n}", **R)
for n, (x, y) in enumerate(STRIPS, 1):
    P.place("label_strip", f"strip_{n}", A(x), A(y), 0, on="raised", parent="raised_plate")
K1, K2, K0 = F["k1"], F["k2"], F["k0"]
at = lambda f: (f.x, f.y)
P.put("key_oval_black", "transport.snap", at(K1["snap"]), "transport", "SNAP key (named after the early unit)")
for i, w in (("bank", "BANK"), ("save", "SAVE"), ("delete", "DELETE")):
    P.put("key_oval_black", f"pads.{i}", (A(284.8), K1[i].y), "pads", f"{w} key (named after the early unit)")
for i, w in (("range", "RANGE"), ("reset", "RESET")):
    P.put("key_oval_black", f"pitch.{i}", at(K1[i]), "pitch", f"Pitch {w.lower()}", label=w, cap_text=w)
for i, s, w in (
    ("rew", "l", "Search back"),
    ("ff", "r", "Search forward"),
    ("prev", "l", "Track back"),
    ("nxt", "r", "Track forward"),
):
    P.put("key_search_" + s, f"transport.{i}", at(K1[i]), "transport", w, icon=i)
for i, p, w in (
    ("cue", "key_cue", "CUE"),
    ("play", "key_cue", "PLAY/PAUSE"),
    ("sync", "key_sync", "SYNC"),
    ("bpm", "key_sync", "BPM"),
):
    P.put(
        p,
        f"transport.{i}",
        at(K2[i]),
        "transport",
        w,
        label=w,
        cap_text=w,
        slit_color={"cue": "#ff2a20", "play": "#7fe000"}.get(i),
    )
for n in (1, 2, 3, 4):
    P.put("key_trigger", f"pads.trigger_{n}", at(K1[f"trig{n}"]), "pads", f"Trigger key {n}")
    P.put("lcd_low", f"pads.display_{n}", at(K0[f"klcd{n}"]), "pads", f"Display of pad {n}")
    P.put("pad", f"pads.pad_{n}", at(K1[f"pad{n}"]), "pads", f"Pad {n}")
P.put("range_window", "pitch.range_lights", (A(343.9), A(198.8)), "pitch", "Pitch range lights 8, 16, 25, 50")
SX, SY = K0["slot"].x, K0["slot"].y
P.put(
    "pitch_cap",
    "pitch.fader",
    (SX, TT_(335.5, "where it stands in the review photo; the middle of its way is about 318.8", 1.0)),
    "pitch",
    "Pitch fader, motorised",
    slot=dict(x=SX, y0=A(263.3), y1=A(374.35), w=AB(2.6, "2.3 and 2.7 read", 0.3)),
    travel_mm=100.0,
    motorised=True,
)
P.place("fader_slot", "pitch.slot", SX, SY, HH, parent="cover")
P.put("zero_led", "pitch.zero_light", (A(324.6), A(320.4)), "pitch", "Pitch zero light")
FY = RD
P.place("socket_panel", "rear.panel", s_(XR), s_(RD, "see recess depth", 5), (PZ0 + PZ1) / 2, face="rear", parent="bottom")
FYY = RD - 1.2
P.put("rocker", "rear.power", (s_(320.93), s_(19.72)), "rear", "Power switch", face="rear", face_y=FYY, label="POWER")
P.put("dc_inlet", "rear.dc_in", (s_(299.9), s_(18.86)), "rear", "DC inlet 24 V", face="rear", face_y=FYY, label="24V DC / 3 AMPS")
for n, x in ((1, 283.85), (2, 267.8)):
    P.put(
        "firewire",
        f"rear.firewire_{n}",
        (s_(x), s_(19.58)),
        "rear",
        f"FireWire {n}",
        face="rear",
        face_y=FYY,
        group_label="FIREWIRE",
    )
for n, x in ((1, 309.8), (2, 242.6)):
    P.place("panel_screw", f"rear.screw_{n}", s_(x), FYY, s_(20.2), face="rear", rot=(20, 65)[n - 1], parent="rear.panel")

# ---- printing ------------------------------------------------------------------------------------------------------------
WHT = "#f2f2ee"
GL, BL, TL = round(UP + 1.3 + 0.02, 2), 1.57, 2.22


def ring(x, y, lev, r=2.52, w=0.7):
    x, y = float(x), float(y)
    P.print(
        "printed_arc",
        [round(x - r, 2), round(y - r, 2), round(x + r, 2), round(y + r, 2)],
        "TOP+QUICK",
        centre=[round(x, 2), round(y, 2)],
        r_outer=r,
        arcs=[dict(a0=0, a1=360, w0=w, w1=w)],
        level=lev,
        color=WHT,
        note="ring on the key, lights up",
    )


for x, y in OV.values():
    ring(x, y, GL)
for y in PY:
    for x in PX:
        ring(x, y, GL)
for i in ("snap", "bank", "save", "delete"):
    ring(284.8 if i != "snap" else K1[i].x, K1[i].y, BL)
for n in (1, 2, 3, 4):
    ring(K1[f"trig{n}"].x, K1[f"trig{n}"].y, BL)
    ring(K1[f"pad{n}"].x, K1[f"pad{n}"].y, BL, 4.0, 0.9)


def word(t, x, y, w, h, lev, src="TOP", **k):
    P.text(
        t, [round(x - w / 2, 2), round(y - h / 2, 2), round(x + w / 2, 2), round(y + h / 2, 2)], src, level=lev, color=WHT, **k
    )


for i, w in (("setup", 10.5), ("control", 16.0), ("browse", 14.2), ("vinyl", 10.1)):
    word(i.upper(), *NAV[i], w, 2.5, GL)
word("ENTER", BIG["enter"][0] + 0.2, 184.65, 10.4, 2.5, GL)
word("DECK", BIG["deck"][0] + 0.25, 206.85, 8.7, 2.5, GL)
word("SELECT", BIG["deck"][0] + 0.25, 210.65, 11.7, 2.5, GL)
word("CANCEL", BIG["cancel"][0] + 0.2, 238.8, 13.1, 2.5, GL)
for y in (181.6, 235.7):
    P.print(
        "printed_line", [25.3, y - 0.3, 37.5, y + 0.3], "TOP", points=[[25.3, y], [37.5, y]], line_mm=0.6, level=GL, color=WHT
    )
P.print(
    "printed_icon",
    [30.5, 177.6, 32.2, 180.6],
    "TOP",
    icon="triangle pointing right",
    outline=[[30.5, 177.6], [32.2, 179.1], [30.5, 180.6]],
    level=GL,
    color=WHT,
)
P.print(
    "printed_icon",
    [30.5, 231.5, 32.3, 234.5],
    "TOP",
    icon="triangle pointing left",
    outline=[[32.3, 231.5], [30.5, 233.0], [32.3, 234.5]],
    level=GL,
    color=WHT,
)
tri = lambda x0, x1, y: [[x0, y - 1.05], [x1, y], [x0, y + 1.05]]
for i, o in (
    ("rew", [tri(21.8, 19.5, 312.4), tri(24.1, 21.8, 312.4)]),
    ("ff", [tri(38.0, 40.3, 312.4), tri(40.3, 42.6, 312.4)]),
    ("prev", [tri(22.1, 19.9, 326.2), tri(24.3, 22.1, 326.2), [[19.3, 325.1], [19.7, 325.1], [19.7, 327.3], [19.3, 327.3]]]),
    ("nxt", [tri(37.9, 40.1, 326.2), tri(40.1, 42.4, 326.2), [[42.5, 325.1], [42.9, 325.1], [42.9, 327.3], [42.5, 327.3]]]),
):
    X, Y = [p[0] for q in o for p in q], [p[1] for q in o for p in q]
    P.print(
        "printed_icon",
        [min(X), min(Y), max(X), max(Y)],
        "TOP",
        icon={
            "rew": "two triangles left",
            "ff": "two triangles right",
            "prev": "bar and two triangles left",
            "nxt": "two triangles right and bar",
        }[i],
        outlines=o,
        level=BL,
        color=WHT,
    )
word("CUE", 31.2, 355.15, 6.2, 2.5, TL)
word("PLAY/PAUSE", 31.55, 384.05, 21.1, 2.5, TL)
word("SYNC", 68.35, 355.75, 8.7, 2.5, TL)
word("BPM", 68.65, 384.05, 7.3, 2.4, TL)
word("RANGE", 344.6, 227.35, 12.0, 2.5, BL)
word("RESET", 344.3, 239.6, 10.2, 2.5, BL)
for t, y, w in (("8", 185.55, 1.8), ("16", 194.4, 3.6), ("25", 203.35, 3.7), ("50", 212.2, 4.5)):
    word(t, 344.25, y, w, 2.6, 0.13)
P.text("SCS.1d", [306.2, 18.2, 324.0, 22.6], "TOP", on="raised", color="#101011", note="black model name")
P.brand([298.0, 25.5, 331.0, 36.5], "TOP", "maker logo in the window, lit", on="raised")
P.brand([136.0, 160.0, 233.0, 257.0], "TOP", "series logo and line art on the disc label", level=22.95)
rt = lambda t, x0, z0, x1, z1: P.text(
    t, [x0, z0, x1, z1], "SOCK", face="rear", color=WHT, depth_mm=RD - 1.2, note="on the panel in the recess"
)
rt("SCS.1d", 267.68, 28.5, 283.99, 32.05)
rt("POWER", 315.77, 7.12, 325.5, 8.77)
rt("24V DC / 3 AMPS", 290.29, 7.39, 309.13, 8.93)
rt("FIREWIRE", 269.28, 7.64, 281.88, 9.36)
P.print(
    "printed_lines",
    [293.08, 10.8, 306.21, 11.1],
    "SOCK",
    face="rear",
    points=[
        [293.08, 10.94, 298.25, 10.94],
        [301.2, 10.94, 306.21, 10.94],
        [306.9, 10.94, 309.22, 10.94],
        [290.14, 11.02, 292.47, 11.02],
        [291.31, 9.94, 291.31, 12.09],
    ],
    line_mm=0.35,
    color=WHT,
    note="polarity sign: minus on the outside, plus on the pin",
)
P.print("printed_dots", [298.87, 9.9, 301.2, 12.05], "SOCK", face="rear", points=[[300.03, 10.98]], dot_mm=2.2, color=WHT)
P.print(
    "printed_arc",
    [298.0, 9.3, 301.7, 12.7],
    "SOCK",
    face="rear",
    centre=[300.03, 11.0],
    r_outer=1.75,
    arcs=[dict(a0=300, a1=600, w0=0.25, w1=0.25)],
    color=WHT,
    note="open ring round the dot, gap toward the minus",
)
P.brand([145.9, 22.3, 216.0, 36.3], "REAR", "maker logo in white and blue", face="rear")
P.brand([148.6, 27.4, 220.0, 49.0], "TOTAL", "maker logo in white and blue", face="front")
P.brand([170.0, 22.0, 240.0, 37.0], "ANGLE", "maker logo in white and blue; its place is read by eye", face="left")

# ---- words ---------------------------------------------------------------------------------------------------------------
P.gaps = [
    "No manual of the SCS.1d and no drawing of it was found: every size comes from pictures. Two pictures (maker top photo, review photo from the front) were solved together over the dots, keys and letters; published width 368.3 sets the scale.",
    "Depth: the brochure prints 16.75 in (425.5 mm), the review 426. Every picture gives 412 for a width of 368.3. The matching mixer has the same misfit. 16.25 in would fit; a real unit should be measured.",
    "Height: 3.25 in (82.6 mm) is printed; two pictures give 77.2 to the top of the knobs, a third 74.8. Not explained; the heights of case and feet have the largest error in this packet.",
    "Our own list said 360 x 430 x 110 mm: no source for it was found.",
    "bottom: no picture from below was found. Feet (y, the front pair), screws, plate, vents and rating label of the underside are estimates.",
    "front: no straight picture; the front wall comes from the review photo and the family picture.",
    "right: no picture of the right end; it is taken as plain, like the left one but without knowing whether it has a logo.",
    "left: only seen from above at an angle; the place of the logo is read by eye.",
    "inside: no picture of motor, boards or the well under the platter.",
    "Platter without disc was never pictured: its top, the slip mat and the lower part of the spindle are estimates.",
    "Depth of the rear recess 16 mm (10 to 25 possible), of the displays about 2 to 3 mm, height of the pitch cap 14.3 mm +-1.2: read from soft or single pictures.",
    "Heights of keys were read to about +-0.4 mm.",
    "Names of the keys that only carry a ring come from an early unit with words (SNAP, BANK, SAVE, DELETE); names of the other round-marked keys follow the manuals of two DJ programs; each program gives them its own work.",
    "Looked for more pictures at Reverb, eBay, Yahoo Auctions Japan, Thomann, Gearspace, Equipboard, VirtualDJ (page gone), manualslib and manualsdir: refused, gone or nothing of this unit.",
]
P.brief = dict(
    summary="One motorised deck: a black box, 368 x 412 mm, with a raised dark silver plate that runs as a ring round a 265 mm platter with vinyl; 4 tall encoders with LED rings, 8 small text displays, a round blue display, 15 preset keys with writing strips, 4 pads, transport keys and a motorised pitch fader.",
    start_from="The motorised platter of the Rane Twelve packet (dots, disc, clamp) and the display keys of a pad controller.",
    new_shapes=[
        "Raised plate with a flat bevel and two S-shaped steps.",
        "Pairs of half-oval keys with a bar between them.",
        "Dish with 18 radial light slots round a tall rubber knob.",
        "Wide arch in the front wall, socket recess in the rear wall.",
    ],
)
P.play = [
    "Platter: turns by itself at 33 1/3 or 45 rpm; hold or push the disc to scratch.",
    "CUE, PLAY/PAUSE, SYNC, BPM: transport; the slit shows the state.",
    "Double arrows: search and next or last track.",
    "SETUP, CONTROL, BROWSE, VINYL: what displays and encoders do.",
    "ENTER, DECK SELECT, CANCEL: menu; DECK SELECT changes the virtual deck and moves the pitch fader by motor.",
    "Encoders: turn; the ring of 18 lights shows the value, the display its name.",
    "Pads: velocity sensitive, with a display and a trigger key each.",
    "Pitch fader: tempo; RANGE steps through 8, 16, 25 and 50 percent, RESET goes to zero; the red light shows zero.",
    "Twelve preset keys in six pairs with writing strips; the three keys below choose bank 1, 2 or 3.",
    "Key with a ring on the left (SNAP on early units): key lock in one program, headphone cue in another.",
]
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file(
        "TOP",
        "work/flat.json",
        note="the picture's own edge was cut about 1 mm inside the case, and high pieces lean outward in it",
    )
for k, f in (("TOTAL", "total0"), ("ANGLE", "angle"), ("FAM", "fam"), ("REAR", "rear")):
    if os.path.exists(f"{P.raw}/work/cam-{f}.json"):
        P.camera_file(k, f"work/cam-{f}.json")
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
