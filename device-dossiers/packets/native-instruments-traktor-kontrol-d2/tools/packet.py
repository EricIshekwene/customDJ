"""Native Instruments Traktor Kontrol D2 (2015) packet. Run:  python3 packet.py [out folder]   (needs the private raw folder; see sources.json)

Frame: x 0 to 196 from the left edge, y 0 to 377.7 from the rearmost edge of the case toward the player, z from the desk.
HEIGHTS ARE GIVEN WITH THE FOUR FOLD-OUT LEGS FOLDED INTO THE UNDERSIDE, the unit standing on its four small round rubber feet: that is the
position of the published 66 mm. With the legs unfolded everything stands LEGS_UP mm higher (see the piece `leg`).
Places and heights: seven maker renders solved together (one set of places fits all seven to about 0.1 mm) and proven on photos of real units.
The first reading counted y from the rear edge of the top face; Y() adds the 2.03 mm that the rear wall bulges out behind it."""

import os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "native-instruments-traktor-kontrol-d2"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
MAN = "traktor_kontrol_d2_manual_english.pdf"
rnd = lambda v, n=2: round(float(v), n)
Y0 = 2.03
Y = lambda v: rnd(v + Y0)
# ---- 1. sources ------------------------------------------------------------------------------------------------------------
P.source(
    "ILL",
    "manual/" + MAN,
    title="Manual p.14, 48, 77, 105, 151, 167, 173: line drawings of the top, straight on, put together",
    tag="drw",
    tol=0.4,
)


def words(key, file, page, title):
    P.source(key, url=next(q["url"] for q in P.saved if q["file"].endswith(file)) + f"#page={page}", title=title, kind="page")


def full(part):
    """the one saved picture whose name holds `part` (the big copy when an old small one was replaced)"""
    hit = [
        q["file"]
        for q in P.saved
        if q.get("file") and part in q["file"] and (not os.path.isdir(P.raw + "/photo") or os.path.exists(f"{P.raw}/{q['file']}"))
    ]
    if len(set(hit)) != 1:
        raise SystemExit(f"{part}: {len(hit)} pictures")
    return hit[0]


words("SPEC", MAN, 213, "Manual p.213 (Technical Specification): 37.8 x 19.6 x 6.6 cm, 1.5 kg, 15 V 2,660 mA, sockets")
words("LEDS", MAN, 201, "Manual p.201: what the lights show")
Z, B, A, K = (
    "zzounds_NI_TRAKTOR_KONTROL_D2_rendering",
    "bonedo_%s_Native_Instruments_Traktor_Kontrol_D2",
    "audiofanzine_native-instruments-traktor-kontrol-d2-%s.jpg",
    "kleinanzeigen_%s",
)
for key, file, title, tol in (
    ("RTOP", Z + "-topview", "Maker render of the whole top, straight on, lights on (627 x 1,200 px)", 0.15),
    ("R1", Z + "01", "Maker render from the front left above (1,196 px)", 0.1),
    ("R2", Z + "02", "Maker render from the front right above (1,198 px)", 0.1),
    ("R3", Z + "03", "Maker render, low view (1,200 px)", 0.1),
    ("R4", Z + "04", "Maker render, low view (1,200 px)", 0.1),
    ("R5", Z + "05", "Maker render from above at an angle (1,152 px)", 0.1),
    ("R6", Z + "06", "Maker render, low view (1,200 px)", 0.1),
    ("RBACK", Z + "-backview", "Maker render of the rear (1,200 px)", 0.2),
    (
        "LEAD",
        "bonedo_Native_Instruments_Traktor_Kontrol_D2.jpg",
        "Photo of the whole unit at an angle, lights on (1,280 px)",
        0.2,
    ),
    ("B7003", "bonedo_NITKD2_7003", "Photo of the whole unit at an angle, lights on (1,280 px)", 0.3),
    ("B0584", B % "N_0584", "Photo of the whole top (2,048 px)", 0.5),
    ("B0587", B % "N_0587", "Photo of the rear (2,048 px)", 0.8),
    ("B0594", B % "0594", "Photo of the touch strip, the transport keys and the front edge, close (2,048 px)", 0.3),
    ("B0595", B % "0595", "Photo of knobs, keys and faders, close (2,048 px)", 0.3),
    ("B0598", B % "0598", "Photo of the BROWSE knob, display keys and the right end, close (2,048 px)", 0.3),
    ("B0599", B % "0599", "Photo of the rear right corner with the A to D keys, close (2,048 px)", 0.3),
    ("B0074", B % "0074", "Photo of the lit touch strip (2,048 px)", 0.3),
    ("B0609", B % "0609", "Photo of the whole underside, legs folded (2,048 px)", 0.4),
    ("B0610", B % "0610", "Photo of the underside, legs unfolded (2,048 px)", 0.6),
    ("B0616", B % "0616", "Photo of the left end, standing on its unfolded legs (2,048 px)", 0.5),
    ("B0078", B % "0078", "Photo of the display with its keys (2,048 px)", 0.4),
    ("AF2358", A % "2358688", "Photo of the rear with a part of the underside, legs folded (3,938 px)", 0.2),
    ("AF2412", A % "2412241", "Photo of the rear, legs unfolded", 0.5),
    ("AF6248", A % "6248399", "Photo of an unfolded leg from the side, close", 0.5),
    ("AF6248R", A % "6248400", "Photo of the rear of a used unit", 0.6),
    ("AF3101", A % "3101174", "Photo of the right end with the embossed maker mark", 0.8),
    ("AF6340", A % "6340332", "Photo of the whole top, straight on, lights on", 0.6),
    ("AF6601", A % "6601380", "Photo of the whole top, straight on, lights off, very sharp", 0.3),
    ("AF6847", A % "6847958", "Photo of the whole top, straight on, lights off", 0.3),
    ("AF2007", A % "2007446", "Photo of the whole top, lights on", 0.5),
    ("AF5588", A % "5588536", "Photo of the power supply", 1.0),
    ("KBOT", K % "3378d78d", "Used unit: the whole underside, legs unfolded", 0.8),
    ("KLAB", K % "af58a267", "Used unit: underside with the rating label, close", 0.8),
    ("KENC", K % "378e9830", "Used unit: encoder knob from the side, pulled up from its shaft", 0.5),
    ("KSUP", K % "3234d3dc", "Used unit: label of the power supply", 1.0),
    ("FUR", "futurecdn_4df52a", "Maker press picture: rear and left end (1,200 px)", 0.4),
    ("FUT", "futurecdn_dd9342", "Maker press picture: whole unit at an angle, lights on", 0.5),
):
    P.source(key, full(file), title=title, tag="photo", tol=tol)
P.source(
    "NIPAGE",
    url="https://www.native-instruments.com/fileadmin/ni_media/downloads/manuals/traktor/traktor_kontrol_d2_manual_english.pdf",
    title="The maker's manual of the D2",
    kind="page",
)
T = P.drawing("work/ill.json", "ILL")
SEVEN = "RTOP+R1+R2+R3+R4+R5+R6"
rd = lambda v, how, tol=0.1, src=SEVEN: photo(v, src, how, tol)

# ---- 2. body ---------------------------------------------------------------------------------------------------------------
W, D = pub(196, "SPEC", "19.6 cm; the scale of all pictures hangs on it"), rd(
    377.7, "rearmost edge y -2.03 to front wall 375.67; stated 37.8 cm", 0.3
)
CASE = photo(42.4, "R3+R4+B0609", "top face to the flat underside", 0.3)
FOOT = photo(2.2, "B0616", "round rubber feet under the case, seen from the side: 1.9 to 2.6", 0.3)
H = FOOT + CASE
LEGS_UP = photo(45.2, "B0616+B0610", "top face 89.8 above the desk on the unfolded legs, less 44.6 on the round feet", 0.6)
CX, CY = 98.0, rnd(float(D) / 2, 3)
h_ = float(H)
P.identity = dict(
    brand="Native Instruments",
    model="Traktor Kontrol D2",
    maker="Native Instruments GmbH",
    category="modular controller",
    list_category="modular",
    decks=1,
    mixer_channels=0,
    year_released=2015,
    status="discontinued",
    colours=["black"],
    naming='The D2 is one deck of the Kontrol S8 in a case of its own. The file of the manual calls itself "S5 Manual" in its title, a slip of the maker.',
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=rd(0.3, "the corners look sharp from above", 0.3),
    published=dict(
        width_mm=pub(196, "SPEC"),
        depth_mm=pub(378, "SPEC"),
        height_mm=pub(66, "SPEC", "desk to the top of the FX knobs with the legs folded"),
        weight_kg=pub(1.5, "SPEC"),
    ),
    measured=dict(
        case_height_without_feet_mm=CASE,
        legs_folded_top_face_above_desk_mm=H,
        legs_unfolded_top_face_above_desk_mm=H + LEGS_UP,
        legs_lift_mm=LEGS_UP,
    ),
    feet=dict(
        count=4,
        dia_mm=7.9,
        note="four small round rubber feet in the corners; four large legs fold out of the underside and lift the unit to the height of a club mixer",
    ),
    engine=dict(
        body_color="#1b1b1c",
        face_color="#1c1c1d",
        top_color="#1d1d1e",
        legend_color="#dddcda",
        legend_dim_color="#e27a30",
        top_roughness=0.42,
        top_metalness=0.6,
    ),
    modules=[
        dict(id="deck", x=[0, 196], finish="three plates: effects (brushed black), display (gloss black), deck (brushed black)")
    ],
)
P.materials = [
    dict(
        part="top plates",
        material="aluminium, brushed and black (est)",
        finish="fine hairlines from left to right",
        color="#1d1d1e",
        src="B0595",
    ),
    dict(part="cover", material="sheet metal, powder coated (est)", finish="fine matt", color="#1b1b1c", src="B0599"),
    dict(
        part="display plate",
        material="clear plastic or glass, black from behind",
        finish="high gloss",
        color="#050506",
        src="B0598",
    ),
    dict(part="legs", material="black plastic", finish="fine grain, matt", color="#19191a", src="B0610"),
]
P.specs = dict(
    power=pub(15, "SPEC", "V DC, 2.66 A, from a power supply"),
    displays=pub(4.3, "SPEC", "inch, colour"),
    weight_kg=pub(1.5, "SPEC"),
    usb="USB 2.0, with a hub of two sockets",
    software="Traktor",
)
P.io = [
    dict(panel="rear", what="USB type A (hub)", count=2),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="power supply 15 V DC", count=1),
    dict(panel="rear", what="ON / OFF button", count=1),
    dict(panel="rear", what="security slot", count=1),
]
P.check("depth: seven renders with the width as the only scale, against the manual", 377.7, 378, SEVEN, 0.5)
P.check("desk to the top of the FX knobs, legs folded: feet 2.2 + case 42.4 + knob 20.2", 64.8, 66, "B0616", 2.5)
P.check("lit picture of the display against a 4.3 inch panel (standard-parts lcd_4_3_480x272): width", 95.0, 95.04, "AF6340", 1)
P.check("lit picture of the display against a 4.3 inch panel: depth", 54.0, 53.86, "AF6340", 1)
P.check("width of the USB type B shell in its opening, against the standard shell", 12.0, 12.04, "AF2358", 2)


# ---- 3. shapes used by several pieces -----------------------------------------------------------------------------------------
def turned_strip(line, w, lift=0.03, colour="#ecebe8"):
    """a thin printed line w wide that runs over a turned body along [[radius, height], ...], at 12 o'clock"""
    out = []
    for (r0, z0), (r1, z1) in zip(line, line[1:]):
        L = math.hypot(r1 - r0, z1 - z0)
        nr, nz = (z0 - z1) / -L, (r0 - r1) / L
        if nz < 0 or (abs(nz) < 1e-9 and nr < 0):
            nr, nz = -nr, -nz
        out.append(
            dict(
                box=[w, rnd(L + 0.02, 3), 0.06],
                at=[0, rnd(-((r0 + r1) / 2 + nr * (lift - 0.06)), 3), rnd((z0 + z1) / 2 + nz * (lift - 0.06), 3)],
                axis=[0, rnd(-nr, 5), rnd(nz, 5)],
                colour=colour,
            )
        )
    return out


def grooves(n, w, deep, foot, head):
    """n grooves cut into the side of a turned body whose side runs from foot (radius, height) to head (radius, height), open at the top"""
    (r0, z0), (r1, z1) = foot, head
    s, c = (r0 - r1), (z1 - z0)
    L = math.hypot(s, c)
    s, c = s / L, c / L
    out = []
    for i in range(n):
        a = 2 * math.pi * (i + 0.5) / n
        r = r0 - deep + 1.5
        out.append(
            dict(
                box=[w, 3, rnd(L + 2, 2)],
                r=rnd(w / 2 - 0.06, 2),
                at=[rnd(r * math.sin(a), 3), rnd(-r * math.cos(a), 3), rnd(z0 + 0.25, 2)],
                axis=[rnd(-math.sin(a) * s, 5), rnd(math.cos(a) * s, 5), rnd(c, 5)],
                cut=True,
            )
        )
    return out


def cap_edge(h, r, n=4):
    return [[rnd(r * (1 - math.cos(math.pi / 2 * i / n))), rnd(h - r + r * math.sin(math.pi / 2 * i / n))] for i in range(n + 1)]


def soft_key(h, fillet=0.4, foot=-1.0, lean=0.0):
    return [[0, foot], [0, 0]] + [
        [rnd(lean + a), b] for a, b in cap_edge(h, fillet)
    ]  # rounded box, sides lean in by `lean`, round top edge


MILK, BLACKTOP, INK, WHITE, ORANGE, GREY = "#dfe3e4", "#101011", "#141415", "#dddcda", "#e27a30", "#93989a"

# ---- 4. case ---------------------------------------------------------------------------------------------------------------------
JOINT = photo(
    h_ - 34.2,
    "AF2358+R4",
    "dark line between the cover and the bottom tray: 33.95 below the top face at the rear, 34.9 at the front",
    0.4,
)
SKIN = est(1.2, "usual sheet thickness of such a cover; no picture shows a cut edge", 0.5)
c_ = lambda y: rnd(y + Y0 - CY)  # first reading -> from the middle of the case
z_ = lambda z: rnd(h_ + z)  # below the top face -> above the desk
hole = lambda x, z, w, h, r, deep=5: dict(
    box=[w, h, deep + 3], r=r, at=[rnd(x - CX), rnd(-CY + deep - 1), z_(z)], axis=[0, -1, 0], cut=True
)
bore = lambda x, z, dia, deep=5: dict(
    cyl=[dia, deep + 3], at=[rnd(x - CX), rnd(-CY + deep - 1), z_(z)], axis=[0, -1, 0], cut=True
)
REAR = dict(
    hub_1=(131.85, -15.7, 13.8, 6.5),
    hub_2=(131.9, -24.7, 13.8, 6.5),
    usb=(104.05, -22.75, 13.3, 11.8),
    dc=(84.2, -23.0, 10.2, 12.0),
    power=(65.75, -22.95, 18.3),
    lock=(24.45, -21.3, 8.4, 4.3),
    led_1=(119.65, -15.67, 2.4),
    led_2=(119.67, -24.65, 2.4),
)
HOLES = [hole(*REAR[k], 0.8) for k in ("hub_1", "hub_2", "usb")] + [
    hole(*REAR["dc"], 0.5),
    hole(*REAR["lock"], 0.7),
    bore(*REAR["power"]),
    bore(*REAR["led_1"]),
    bore(*REAR["led_2"]),
]
t = float(SKIN)
SH_REAR = [
    [c_(-2.0), z_(-34.0)],
    [c_(-1.1), z_(-1.2)],
    [c_(-0.6), z_(-0.45)],
    [c_(0.2), h_],
    [c_(12.87), h_],
    [c_(12.87), z_(-t)],
    [c_(0.2 + t), z_(-t)],
    [c_(-2.0 + t), z_(-34.0)],
]
SH_FRONT = [
    [c_(375.65 - t), z_(-34.7)],
    [c_(375.65 - t), z_(-t)],
    [c_(361.25), z_(-t)],
    [c_(361.25), h_],
    [c_(374.7), h_],
    [c_(375.35), z_(-0.3)],
    [c_(375.65), z_(-1.0)],
    [c_(375.65), z_(-34.7)],
]
P.part(
    "upper_shell",
    "Cover: rear wall with the rear strip, front wall with the front strip",
    "chassis",
    dict(w=W, d=D, h=H - JOINT),
    look=dict(type="chassis"),
    dims=dict(
        rear_strip_d=rd(12.9, "top face from the rear edge to the first plate"),
        front_strip_d=rd(13.45, "last plate to the front edge"),
        wall=SKIN,
        rear_wall_lean_mm=rd(0.9, "the rear wall comes forward by this much from its foot to its top", 0.2),
        top_fold=rd(1.1, "round edge between wall and strip", 0.3),
        rear_hole_hub_w=photo(13.8, "AF2358", "opening of a hub socket", 0.2),
        rear_hole_hub_h=photo(6.5, "AF2358", "opening of a hub socket", 0.2),
        rear_hole_usb_w=photo(13.3, "AF2358", "opening", 0.2),
        rear_hole_usb_h=photo(11.8, "AF2358", "opening", 0.2),
        rear_hole_dc_w=photo(10.2, "AF2358", "opening", 0.2),
        rear_hole_dc_h=photo(12.0, "AF2358", "opening", 0.2),
        rear_hole_power_dia=photo(18.3, "AF2358", "outer edge of the dish round the button", 0.3),
        rear_hole_lock_w=photo(8.4, "AF2358", "opening", 0.2),
        rear_hole_lock_h=photo(4.3, "AF2358", "opening", 0.2),
        rear_hole_led=photo(2.4, "AF2358", "two holes", 0.2),
    ),
    profile=dict(
        kind="folded sheet",
        what="cross section [y from the middle, z above the desk], pulled along the width; then every opening of the rear wall",
        solids=[dict(pts=SH_REAR, d=195.9, turn=90), dict(pts=SH_FRONT, d=195.9, turn=90)] + HOLES,
        c="photo",
        src=SEVEN + "+AF2358",
        tol=0.2,
        base="the desk",
    ),
    material="sheet metal (est)",
    colour="#1b1b1c",
    finish="fine matt powder coat",
    detail=[
        "The rear strip (12.9 mm) and the front strip (13.45 mm) are one piece with the walls and reach from end to end.",
        "Three plates about 1 mm thick lie between the strips, level with them.",
        "Every opening of the rear wall has a small round edge.",
    ],
    refs=[
        ("AF2358", "rear wall with every opening, very sharp"),
        ("B0599", "rear right corner: round edge, strip, plate"),
        ("B0594", "front edge"),
        ("RBACK", "whole rear"),
        ("AF6248R", "rear of a used unit"),
    ],
    build=["Pull the two cross sections along the width.", "Cut the openings of the rear wall."],
    unknown=["wall thickness", "how the cover is screwed to the tray"],
)
WELLS = dict(rear_left=(30.0, 69.15), rear_right=(166.05, 69.15), front_left=(30.05, 305.2), front_right=(166.1, 305.2))
WELL_D = est(16.0, "the toe of the folded leg needs 14.4 mm; the floor itself is not measured yet", 2)
TRAY = [
    [c_(3.6), z_(-42.4)],
    [c_(-2.0), z_(-36.4)],
    [c_(-2.0), z_(-34.4)],
    [c_(375.65), z_(-34.9)],
    [c_(375.1), z_(-36.4)],
    [c_(369.3), z_(-42.4)],
]
P.part(
    "bottom_tray",
    "Bottom tray with four wells for the legs",
    "chassis",
    dict(w=W, d=D, h=JOINT - FOOT),
    look=dict(type="chassis"),
    dims=dict(
        chamfer_d=rd(5.7, "slanted edge at the front and the rear", 0.3),
        chamfer_h=rd(6.0, "slanted edge at the front and the rear", 0.3),
        well_w=photo(39.0, "B0609", "four alike", 0.4),
        well_d=photo(71.5, "B0609", "four alike", 0.4),
        well_depth=WELL_D,
    ),
    profile=dict(
        kind="tray",
        what="outline seen from the end, pulled along the width, less the four wells",
        solids=[dict(side=TRAY, w=195.9)]
        + [
            dict(box=[39.0, 71.5, rnd(float(WELL_D) + 2)], r=1.0, at=[rnd(x - CX), c_(y), rnd(float(FOOT) - 2)], cut=True)
            for x, y in WELLS.values()
        ],
        c="photo",
        src="R3+R4+B0609",
        tol=0.4,
        base="the desk",
    ),
    material="black plastic (est)",
    colour="#19191a",
    finish="fine grain, matt",
    detail=[
        "Front and rear edges are slanted by about 45 degrees.",
        "Four wells hold the folded legs.",
        "Five deep screw holes, four round rubber feet, a rating label, a round sticker and a large embossed maker mark (leave blank).",
    ],
    refs=[
        ("B0609", "whole underside, legs folded"),
        ("B0610", "wells with the legs out"),
        ("AF2358", "rear edge and the wells"),
        ("KBOT", "whole underside, legs out"),
    ],
    build=["Pull the outline along the width.", "Cut four wells.", "Leave the embossed maker mark away."],
    unknown=["depth of the wells to 2 mm", "ribs inside"],
)
ENDS = [(2.5, -4.7), (371.5, -4.7), (371.5, -33.2), (367.0, -38.0), (7.0, -38.0), (2.5, -33.2)]
P.part(
    "end_panel",
    "Panel let into the end of the case",
    "panel",
    dict(
        w=photo(369.0, "AF3101+FUR", "y 2.5 to 371.5", 0.8),
        d=photo(33.3, "AF3101+FUR", "z -4.7 to -38 from the top face", 0.6),
        h=est(1.0, "it lies about level with the rim round it; only its joint is seen", 0.7),
    ),
    look=dict(type="panel"),
    dims=dict(
        rim_top=photo(4.7, "FUR", "rim above the panel, down from the top face", 0.5),
        corner_cut=photo(4.6, "FUR", "lower corners, cut parallel to the case", 0.6),
    ),
    profile=dict(
        kind="plan",
        xy=[[c_(y), rnd(-z - 21.35)] for y, z in ENDS],
        c="photo",
        src="AF3101+FUR+R3",
        tol=0.6,
        base="inner side of the panel; x right, y down, seen from the end",
    ),
    material="plastic (est)",
    colour="#171718",
    finish="fine matt",
    detail=[
        "Lower corners slanted like the case.",
        "Large embossed maker mark in its middle, y 168 to 203 and 8 to 33 below the top face: leave it blank.",
    ],
    refs=[("AF3101", "right end"), ("FUR", "left end"), ("B0616", "left end, whole length"), ("R3", "end at an angle")],
    build=["Flat outline with slanted lower corners."],
    unknown=["thickness", "depth of its joint"],
)
PLATE = photo(1.0, "B0598+B0599+R1", "edge lines of the plates at the ends: 0.4 and 1.4 below the top face", 0.3)
GLASS = photo(1.8, "B0598+R1", "walls of the key openings show through the clear plate, apparent 1.3 deep", 0.4)


def plate(id, name, y0, y1, colour, finish, material, refs, detail, low=0.0, thick=None, **k):
    P.part(
        id,
        name,
        "plate",
        dict(
            w=rd(195.6, "edge to edge, a hair narrower than the case", 0.3),
            d=rd(y1 - y0, f"y {Y(y0):g} to {Y(y1):g}", 0.15),
            h=thick or PLATE,
            corner_r=est(0.2, "corners look sharp", 0.2),
        ),
        look=dict(type="plate"),
        dims=dict(
            edge_chamfer=photo(0.4, "B0598+B0599", "bright bevel along both ends", 0.2),
            below_top_face=rd(low, "against the strips", 0.15),
        ),
        material=material,
        colour=colour,
        finish=finish,
        refs=refs,
        detail=detail,
        build=["Cut the openings of the pieces that stand on it.", "Bright bevel along both ends."],
        unknown=["thickness to 0.3 mm"],
        **k,
    )


ALU, HAIR = "aluminium (est)", "brushed from left to right, black, half gloss, bright bevelled ends"
plate(
    "plate_fx",
    "Effect plate behind the display",
    12.87,
    58.45,
    "#1d1d1e",
    HAIR,
    ALU,
    [("B0599", "plate, bevel and joint"), ("RTOP", "plan"), ("B0584", "from above")],
    ["Four knobs, four long keys, FX SELECT, four small keys A to D in a field of dots."],
)
plate(
    "plate_display",
    "Display plate",
    59.6,
    138.43,
    "#050506",
    "high gloss",
    "clear plastic or glass, black from behind",
    [("B0598", "gloss, keys, joint"), ("B0078", "display on"), ("RTOP", "plan")],
    [
        "One flush black panel over the display; eight keys, the BROWSE knob and the BACK key stand in it.",
        "The plate is clear and printed black from behind: the walls of its openings catch the light.",
    ],
    low=0.64,
    thick=GLASS,
)
plate(
    "plate_deck",
    "Deck plate",
    138.43,
    361.25,
    "#1d1d1e",
    HAIR,
    ALU,
    [("B0595", "knobs, keys, faders"), ("B0594", "front edge"), ("RTOP", "plan")],
    ["Knobs, keys, four faders, pads, touch strip and the LOOP square."],
)
P.part(
    "inner_frame",
    "Inner frame under the plates, its rib shows in the joint before the display",
    "panel",
    dict(
        w=est(192, "fills the case between the ends", 3),
        d=rd(348.3, "between the two strips", 0.5),
        h=est(3.0, "depth of the rib is hidden", 1.5),
    ),
    look=dict(type="panel"),
    dims=dict(
        rib_w=rd(0.5, "rib in the double joint at y 60.5 to 61.6", 0.2), gap=rd(0.3, "dark gap on each side of the rib", 0.15)
    ),
    profile=dict(
        kind="tray with a rib",
        solids=[dict(box=[192, 348.3, 1.2])] + [dict(box=[195.4, 0.5, 2.7], at=[0, c_(59.02) - c_(187.06), 0])],
        c="est",
        src="B0599+R1",
        tol=0.5,
        base="1.2 mm thick floor under the plates",
    ),
    material="black plastic (est)",
    colour="#0c0c0d",
    finish="matt",
    refs=[("B0599", "double joint between effect and display plate"), ("R1", "double joint")],
    build=["Flat tray with one thin rib in the joint."],
    unknown=["everything but the visible rib"],
)
P.part(
    "foot",
    "Round rubber foot",
    "foot",
    dict(dia=photo(7.9, "B0609", "four alike", 0.4), h=FOOT),
    look=dict(type="foot"),
    dims=dict(tip_dia=photo(7.2, "B0609", "flat end", 0.4)),
    profile=dict(
        kind="revolve",
        rz=[[0, 0], [3.0, 0], [3.6, 0.35], [3.95, 2.2], [0, 2.2]],
        c="photo",
        src="B0609+B0616",
        tol=0.3,
        base="the desk",
    ),
    material="rubber",
    colour="#0d0d0e",
    finish="matt",
    refs=[("B0609", "four feet from below"), ("B0616", "height, from the side")],
    build=["Low turned foot with a round edge."],
)
LEG_ANGLE = photo(118.6, "B0616", "outer face of the unfolded leg leans 28.6 degrees from upright, feet outward", 1.5)
AX_Y, AX_Z = 2.8, 5.5  # hinge axis: from the hinge end of the leg, above its outer face
LEG = [[2.0, 0], [60.6, 0], [63.3, 3.5], [57.4, 14.4], [49.1, 10.6], [3.0, 10.4], [0.6, 9.0], [0, 6.0], [0.4, 2.0]]
P.part(
    "leg",
    "Fold-out leg",
    "foot",
    dict(
        w=photo(37.9, "B0609", "four alike", 0.4),
        d=photo(63.3, "B0609+B0616", "hinge end to the tip of the foot", 0.8),
        h=photo(14.4, "B0616", "outer face to the toe", 0.8),
    ),
    look=dict(type="foot"),
    dims=dict(
        thickness=photo(10.5, "B0616", "outer face to the rim on the inner side", 0.6),
        window_w=photo(24.5, "B0609", "opening", 0.4),
        window_d=photo(28.9, "B0609", "opening", 0.4),
        window_corner_r=photo(2.0, "B0609", "corner", 0.5),
        sole_d=photo(12.4, "B0616", "flat sole on the desk when unfolded", 0.8),
        hinge_from_end=photo(AX_Y, "B0616", "computed: the turn that brings the folded onto the unfolded outline", 1.0),
        hinge_above_outer_face=photo(AX_Z, "B0616", "computed in the same way", 1.0),
        unfolded_angle_deg=LEG_ANGLE,
        lift_when_unfolded=LEGS_UP,
    ),
    profile=dict(
        kind="folded leg",
        what="outline seen from the end, outer face down, hinge end at the left; less the window and the hollow of the inner side",
        solids=[
            dict(pts=[[rnd(31.65 - a), b] for a, b in LEG][::-1], d=37.9, turn=90),
            dict(box=[24.5, 28.9, 20], r=2.0, at=[0, rnd(31.65 - 32.0), -2], cut=True),
        ],
        c="photo",
        src="B0616+B0609",
        tol=0.8,
        base="outer face, level with the underside when folded",
    ),
    material="black plastic",
    colour="#19191a",
    finish="fine grain, matt",
    motion=dict(
        kind="rotate",
        axis="x",
        range_deg=LEG_ANGLE,
        note="folded: lies in its well, outer face level with the underside. Unfolded: turns about the hinge at the outer end of the well until the foot points outward and down; the sole then lies flat on the desk and the case stands 45.2 mm higher",
    ),
    detail=[
        "Rear legs are hinged at the rear end of their wells, front legs at the front end; unfolded they lean away from each other.",
        "Inner side hollow with truss ribs, one large window.",
        "Foot end bevelled; its sole lies flat on the desk when unfolded.",
    ],
    refs=[
        ("B0609", "folded, straight from below"),
        ("B0616", "unfolded, from the left end"),
        ("B0610", "unfolded, inner side with ribs"),
        ("AF6248", "unfolded, close from the side"),
        ("AF2412", "unfolded, from the rear"),
    ],
    build=["Pull the side outline over the width.", "Cut the window.", "Hollow the inner side and set truss ribs in it."],
    unknown=["exact pattern of the ribs", "shape of the hinge"],
)
P.part(
    "screw_bottom",
    "Screw hole of the underside",
    "screw",
    dict(dia=photo(6.5, "B0609", "five dark holes", 0.4), h=est(0.05, "sunk screw, drawn as a dark disc", 0.1)),
    look=dict(type="screw"),
    dims=dict(sink=est(6, "the screw sits deep in its hole", 4)),
    profile=dict(
        kind="disc", solids=[dict(cyl=[6.5, 0.05], colour="#050505")], c="photo", src="B0609", tol=0.4, base="underside"
    ),
    material="hole with a cross-head screw at its bottom",
    colour="#050505",
    finish="dark",
    refs=[("B0609", "five holes"), ("KBOT", "five holes")],
    build=["Dark hole with a screw at its bottom."],
    unknown=["depth"],
)
P.part(
    "rating_label",
    "Rating label",
    "label",
    dict(
        w=photo(74.7, "B0609", "x 60.5 to 135.2", 0.5),
        d=photo(73.1, "B0609", "printed field between the front legs", 0.6),
        h=est(0.1, "sticker", 0.1),
    ),
    look=dict(type="label"),
    material="printed film",
    colour="#1c1c1d",
    finish="matt, grey print",
    refs=[("KLAB", "label, close"), ("B0609", "place")],
    build=["Thin dark sticker with small grey lines; two white bar code stickers on it. No maker marks."],
)
P.part(
    "code_label",
    "Bar code sticker",
    "label",
    dict(w=photo(46.1, "B0609", "two alike", 0.4), d=photo(15.0, "B0609", "16.9 and 13.0", 2.0), h=est(0.1, "sticker", 0.1)),
    look=dict(type="label"),
    material="paper",
    colour="#d8d8d4",
    finish="matt",
    refs=[("KLAB", "both stickers"), ("B0609", "place")],
    build=["White sticker with a plain bar code of our own."],
)
P.part(
    "sticker_round",
    "Round sticker",
    "label",
    dict(dia=photo(18.6, "B0609", "round sticker behind the middle", 0.5), h=est(0.1, "sticker", 0.1)),
    look=dict(type="label"),
    material="paper or film",
    colour="#c9c9c4",
    finish="matt",
    refs=[("B0609", "place")],
    build=["Plain round sticker."],
)

# ---- 5. knobs ------------------------------------------------------------------------------------------------------------------------
SHAFT = est(8.0, "opening for the shaft, hidden under the knob", 2)


def knob(
    id, name, rz, n, gw, deep, pointer, src, refs, detail, kind="knob", style="pointer", tol=0.15, press=False, dish=None, **k
):
    base, foot, head = max(r for r, z in rz), rz[-3], rz[-2]
    line = [q for q in rz if q[1] >= foot[1]] + [[pointer[1], rz[-1][1]]] if pointer else []
    body = [[0, rz[0][1]]] + rz + ([[r, z] for r, z in dish] if dish else []) + [[0, (dish or rz)[-1][1]]]
    h = rz[-1][1]
    turn = dict(
        kind="rotate",
        axis="z",
        range_deg=(
            est(300, "the printed ring is open for 54 degrees at the front and the pointer turns inside it", 12)
            if style == "pointer"
            else None
        ),
    )
    if press:
        turn["press_mm"] = est(0.5, "push encoder", 0.3)
    P.part(
        id,
        name,
        kind,
        dict(
            dia=photo(2 * base, src, "collar", tol * 2),
            h=photo(h, src, "top above the plate", 0.2),
            top_dia=photo(2 * rz[-1][0], src, "flat top inside the round edge", 0.3),
        ),
        look=dict(
            type=kind,
            style="pointer" if pointer else "encoder_small",
            cap_color="#1c1c1d",
            body_color="#1c1c1d",
            **(dict(pointer_color="#ecebe8") if pointer else {}),
        ),
        dims=dict(
            opening_dia=SHAFT,
            collar_h=photo(rz[1][1] - rz[0][1], src, "upright edge of the collar", 0.3),
            collar_above_plate=photo(rz[0][1], src, "gap under the collar", 0.3),
            grip_dia_low=photo(2 * foot[0], src, "grip just above the collar", 0.2),
            grip_dia_high=photo(2 * head[0], src, "grip just under the top edge", 0.2),
            flutes=photo(n, src, "counted", 0),
            flute_w=photo(gw, src, "width of a groove", 0.2),
            flute_depth=photo(deep, src, "depth of a groove", 0.15),
            **(
                dict(
                    pointer_w=photo(pointer[0], src, "white line", 0.1),
                    pointer_len=photo(
                        rnd(line[-2][0] - pointer[1]),
                        src,
                        "on the flat top; it goes on over the edge and down the side to the collar",
                        0.2,
                    ),
                )
                if pointer
                else {}
            ),
        ),
        profile=dict(
            kind="revolve",
            rz=body,
            solids=[dict(cyl=[6, rz[0][1] + 1], at=[0, 0, -0.5], colour="#0a0a0b"), dict(rz=body, colour="#1c1c1d")]
            + grooves(n, gw, deep, foot, head)
            + (turned_strip(line, pointer[0]) if pointer else []),
            c="photo",
            src=src,
            tol=tol,
            base="face of the plate the knob stands on",
        ),
        material="plastic with a soft matt skin (est)",
        colour="#1c1c1d",
        finish="matt black" + (", white pointer" if pointer else ""),
        detail=detail,
        motion=turn,
        refs=refs,
        build=["Turn the outline.", f"Cut {n} grooves into the side, open at the top."]
        + (["Lay the white line over the top, the round edge and down the side to the collar."] if pointer else []),
        unknown=["shaft bore"],
        **k,
    )


KN = SEVEN + "+B0595"
knob(
    "knob_fx",
    "Touch-sensitive effect knob",
    [[7.6, 1.5], [7.6, 3.6], [5.9, 5.1], [5.37, 19.5], [4.7, 20.2]],
    12,
    0.9,
    0.35,
    (1.27, 0.8),
    KN,
    [("B0595", "knobs from above, close"), ("R3", "side outline"), ("LEAD", "at an angle"), ("B0599", "rear row")],
    [
        "A thin collar floats about 1.5 mm above the plate; the grip above it tapers a little and has 12 grooves.",
        "White pointer line from beside the middle over the edge and down to the collar.",
        "It feels when it is touched (manual).",
    ],
)
knob(
    "encoder_perf",
    "Performance knob (endless)",
    [[7.6, 1.5], [7.6, 3.6], [5.9, 5.1], [5.37, 18.3], [4.7, 19.0]],
    12,
    0.9,
    0.35,
    None,
    KN,
    [("B0595", "four knobs in front of the display, close"), ("R3", "side outline"), ("RTOP", "plan")],
    ["The same body as knob_fx without a pointer and 1.2 mm lower."],
    kind="encoder",
    style="endless",
    same_as="knob_fx",
)
knob(
    "encoder_browse",
    "Push encoder knob (BROWSE, LOOP)",
    [[9.6, 1.5], [9.6, 3.6], [8.0, 5.2], [7.55, 14.6], [6.65, 15.3]],
    16,
    1.0,
    0.4,
    None,
    SEVEN + "+B0598+KENC",
    [("B0598", "BROWSE knob, close"), ("KENC", "knob from the side, pulled up"), ("R3", "side outline"), ("RTOP", "plan")],
    ["A thin collar below, 16 grooves in the side; it turns without an end and can be pressed."],
    kind="encoder",
    style="endless",
    press=True,
    dish=[[6.0, 15.3], [5.2, 15.05], [3.5, 14.7]],
)

# ---- 6. keys, pads, windows --------------------------------------------------------------------------------------------------------------
GAP = photo(0.45, "ILL+B0595", "dark gap round the keys", 0.15)


def key(
    id,
    name,
    w,
    d,
    h,
    r,
    top,
    src,
    light,
    refs,
    opening,
    kind="button",
    type="button",
    style="rect",
    black=None,
    blackr=0.5,
    colour=MILK,
    travel=0.5,
    fillet=0.4,
    tol=0.15,
    material="frosted translucent plastic",
    finish="satin, milky white with the light off",
    detail=(),
    where="the whole key glows",
    **k,
):
    lean = rnd(((w - top[0]) + (d - top[1])) / 4)
    solids = [dict(inset=soft_key(h, fillet, lean=lean), w=w, d=d, r=r)] + (
        [dict(box=[black[0], black[1], 0.06], r=blackr, at=[0, 0, rnd(h - 0.02)], colour=BLACKTOP)] if black else []
    )
    P.part(
        id,
        name,
        kind,
        dict(
            w=photo(w, src, "at the level of the plate", tol),
            d=photo(d, src, "at the level of the plate", tol),
            h=photo(h, src, "top above the top face", 0.15),
            corner_r=photo(r, src, "corner seen from above", 0.3),
        ),
        look=dict(type=type, style=style, light=light, hole=dict(w=opening[0], d=opening[1])),
        dims=dict(
            top_w=photo(top[0], src, "upper outline", tol),
            top_d=photo(top[1], src, "upper outline", tol),
            opening_w=drw(opening[0], "ILL", "outline of the opening on the drawing", 0.3),
            opening_d=drw(opening[1], "ILL", "outline of the opening on the drawing", 0.3),
            opening_corner_r=est(r + 0.4, "follows the key", 0.3),
            top_edge_round=photo(fillet, src, "round top edge", 0.2),
            gap=GAP,
            **(
                dict(
                    black_w=photo(black[0], src, "black print on the top", 0.2),
                    black_d=photo(black[1], src, "black print on the top", 0.2),
                )
                if black
                else {}
            ),
        ),
        profile=dict(kind="rounded box", solids=solids, c="photo", src=src, tol=tol, base="top face"),
        material=material,
        colour=colour,
        finish=finish,
        light=dict(lit=light, where=where),
        motion=dict(kind="press", axis="z", travel_mm=est(travel, "short stroke of a switch under the key", 0.3)),
        detail=list(detail),
        refs=refs,
        build=[
            "Rounded box, sides lean in a little, round top edge.",
            "Cut the opening in the plate a little wider than the key.",
        ]
        + (["Print the black field on the top; the milky rim and the letters let the light through."] if black else []),
        **k,
    )


key(
    "key_fx",
    "Long key (FX 1 to 4 behind the display, ON 1 to 4 in front of the knobs)",
    23.55,
    8.6,
    2.6,
    0.8,
    (23.0, 8.1),
    SEVEN,
    "#f5b81e bright, #9c6b3a dim",
    [("B0595", "ON keys, close"), ("RTOP", "plan"), ("LEAD", "lit")],
    (24.5, 9.4),
)
key(
    "key_mode",
    "Long key with a black top (FX SELECT, BACK, CAPTURE, EDIT, HOTCUE, LOOP, FREEZE, REMIX)",
    23.9,
    8.8,
    2.65,
    0.8,
    (23.0, 7.9),
    SEVEN,
    "#2f8fe6 blue, #f5b81e or #ffffff",
    [("B0598", "BACK, CAPTURE, close"), ("RTOP", "plan"), ("LEAD", "lit")],
    (24.67, 9.47),
    style="framed",
    black=(20.97, 5.96),
    where="the rim and the letters glow",
)
key(
    "key_mode_tall",
    "Tall key with a black top (FLUX, DECK)",
    23.97,
    15.14,
    2.55,
    0.8,
    (22.93, 13.75),
    SEVEN,
    "#2f8fe6 blue, #ff3b30 red, #f5b81e",
    [("LEAD", "both keys, lit"), ("RTOP", "plan"), ("B7003", "at an angle")],
    (24.99, 15.6),
    style="framed",
    black=(20.95, 11.98),
    where="the rim and the letters glow",
)
key(
    "key_transport",
    "Transport key (SYNC, CUE, PLAY)",
    23.6,
    15.1,
    2.5,
    0.8,
    (23.0, 13.9),
    SEVEN,
    "#1fd01a green, #2f7fd6 blue",
    [("B0594", "three keys, close"), ("RTOP", "plan"), ("LEAD", "lit")],
    (24.57, 15.6),
)
key(
    "key_shift",
    "SHIFT key",
    23.6,
    15.1,
    2.5,
    0.8,
    (23.0, 13.9),
    SEVEN,
    "#ffffff",
    [("B0594", "milky key with a black field, close"), ("RTOP", "plan"), ("LEAD", "lit")],
    (24.57, 15.6),
    black=(13.61, 7.93),
    blackr=0.3,
    same_as="key_transport",
)
key(
    "key_assign",
    "Small square key (effect assign A, B, C, D)",
    6.68,
    6.55,
    2.9,
    0.6,
    (5.9, 6.0),
    SEVEN,
    "#f5b81e bright, #9c6b3a dim",
    [("B0599", "four keys, close"), ("RTOP", "plan")],
    (7.2, 7.2),
    style="framed",
    black=(4.83, 4.88),
    blackr=0.4,
    where="the rim and the letter glow",
    fillet=0.35,
)
key(
    "key_display",
    "Key beside the display",
    6.5,
    6.3,
    2.58,
    0.8,
    (6.0, 5.8),
    SEVEN + "+B0598+AF6601",
    "#ff5a2a (gear, squares) and #ffffff (arrows)",
    [
        ("B0598", "keys, close"),
        ("B0078", "keys with lit signs"),
        ("AF6601", "eight keys from above, off"),
        ("AF6340", "eight keys, lit"),
        ("ILL", "eight places"),
    ],
    (7.4, 7.5),
    colour="#151516",
    material="black plastic with a translucent sign",
    finish="satin black, sign pale blue-grey with the light off",
    where="only the sign on the top glows",
    tol=0.2,
    fillet=0.3,
)
key(
    "pad",
    "Pad",
    24.7,
    24.9,
    2.55,
    0.8,
    (24.0, 24.1),
    SEVEN,
    "#2f8fe6 and any colour",
    [("LEAD", "eight lit pads"), ("RTOP", "plan"), ("B0584", "from above")],
    (25.52, 25.53),
    kind="pad",
    type="performance_pad",
    travel=0.6,
    material="translucent rubber (est)",
    finish="matt, milky white with the light off",
    where="the whole pad glows, brighter in the middle",
)
LCDX, LCDY = 78.5, 99.7
LIT = "AF6340+AF2007+B0598"
P.part(
    "display",
    "Display, 4.3 inch",
    "display",
    dict(
        w=photo(95.0, LIT, "lit picture, x 31.0 to 126.0", 0.3),
        d=photo(54.0, LIT, "lit picture, y 72.6 to 126.9", 0.3),
        h=est(0.4, "thin sheet for the picture", 0.3),
    ),
    look=dict(type="display", style="lcd"),
    dims=dict(
        opening_w=photo(96.3, LIT, "clear window in the black print", 0.4),
        opening_d=photo(55.2, LIT, "clear window in the black print", 0.4),
        picture_below_surface=est(1.8, "behind the clear plate, whose key openings show walls 1.5 to 2 deep", 0.6),
    ),
    material="LCD",
    colour="#1a2024",
    finish="behind the gloss panel",
    light=dict(where="picture area", note="show our own generic picture, never the maker's screen"),
    refs=[
        ("B0078", "display on"),
        ("LEAD", "display on"),
        ("AF6340", "display on, straight from above"),
        ("SPEC", "size in words"),
    ],
    build=[
        "Emissive picture right under the clear plate.",
        "Lay the clear window over it, level with the display plate.",
        "With the picture off the window is hardly lighter than the black print round it.",
    ],
    standard="lcd_4_3_480x272",
)
P.part(
    "display_window",
    "Clear part of the display plate over the picture",
    "lens",
    dict(
        w=photo(96.3, LIT, "clear window in the black print", 0.4),
        d=photo(55.2, LIT, "clear window in the black print", 0.4),
        h=GLASS,
    ),
    look=dict(type="lens"),
    profile=dict(
        kind="clear slab",
        solids=[dict(box=[96.3, 55.2, 1.8], colour="#20262a", alpha=0.12)],
        c="photo",
        src=LIT,
        tol=0.4,
        base="underside of the plate",
    ),
    material="clear plastic or glass, one piece with plate_display",
    colour="#20262a",
    finish="high gloss, clear",
    refs=[("B0078", "reflections"), ("B0598", "gloss")],
    build=["Clear slab, flush with the display plate (in truth one piece with it)."],
)
STRIP = "AF6601+AF6847+B0594"
P.part(
    "strip_window",
    "Touch strip: gloss frame with a sunk tray and 25 lights",
    "lens",
    dict(
        w=photo(122.7, STRIP, "inside the dark joint, x 17.0 to 139.7", 0.3),
        d=photo(21.5, STRIP, "inside the dark joint, y 307.05 to 328.55", 0.3),
        h=est(2.0, "depth is hidden", 1),
        corner_r=photo(1.1, STRIP, "corner", 0.4),
    ),
    look=dict(type="led_meter", style="gloss window"),
    dims=dict(
        opening_w=photo(123.0, STRIP, "dark joint round the frame, x 16.9 to 139.9", 0.3),
        opening_d=photo(21.85, STRIP, "dark joint, y 306.85 to 328.7", 0.3),
        opening_corner_r=photo(1.2, STRIP, "corner", 0.4),
        led_count=photo(25, "AF6601+B0074", "counted, off and lit", 0),
        led_pitch=photo(4.80, "AF6601", "first at x 21.0, last at 136.25", 0.03),
        led_w=photo(2.3, "AF6601", "lit window, along the strip", 0.4),
        led_d=photo(1.5, "AF6601", "lit window, across the strip", 0.4),
        tray_w=photo(118.9, STRIP, "upper edge of the tray, x 18.7 to 138.2", 0.5),
        tray_d=photo(14.7, STRIP, "upper edge of the tray, y 312.5 to 327.2", 0.4),
        tray_floor_w=photo(116.5, STRIP, "floor", 0.5),
        tray_floor_d=photo(12.6, STRIP, "floor", 0.4),
        tray_depth=photo(0.9, "AF6601+B0594", "floor under the face, from the shift between two views", 0.3),
        edge_round=est(0.35, "polished round edge; every light shows a second time in the rear one", 0.2),
    ),
    profile=dict(
        kind="slab with a sunk tray",
        solids=[
            dict(inset=[[0, 0], [0, 1.65], [0.1, 1.9], [0.35, 2.0]], w=122.7, d=21.5, r=1.1),
            dict(inset=[[1.2, 0], [0, 0.91]], w=118.9, d=14.7, r=1.6, at=[0.05, -2.05, 1.1], cut=True),
        ],
        c="photo",
        src=STRIP,
        tol=0.4,
        base="2 mm under the face of the plate",
    ),
    material="black gloss plastic",
    colour="#060607",
    finish="high gloss",
    light=dict(
        lit="#2f8fe6 blue, one light red-orange at the play position",
        count=25,
        where="a row of small windows behind the tray, seen through the gloss",
    ),
    refs=[
        ("B0074", "strip and lights, lit, close"),
        ("AF6601", "strip from above, off, very sharp"),
        ("B0594", "strip at an angle, off"),
        ("AF6847", "strip from above"),
    ],
    build=[
        "Gloss slab level with the plate, round polished edge.",
        "Cut the tray with slanted walls.",
        "25 small lit windows in a row behind the tray.",
    ],
    unknown=["depth of the slab"],
)
P.part(
    "touch_strip",
    "Touch strip surface",
    "strip",
    dict(
        w=photo(116.5, STRIP, "floor of the tray", 0.5),
        d=photo(12.6, STRIP, "floor of the tray", 0.4),
        h=est(0.05, "skin on the floor of the tray", 0.05),
    ),
    look=dict(type="touch_strip"),
    dims=dict(below_plate=photo(0.9, "AF6601+B0594", "floor under the face of the plate", 0.3)),
    material="plastic",
    colour="#19191a",
    finish="fine grain, matt",
    refs=[("B0594", "grain of the floor, close"), ("B0074", "lit"), ("AF6601", "from above")],
    build=["Flat matt skin with a fine grain on the floor of the tray."],
)
P.part(
    "loop_window",
    "LOOP square with a light ring",
    "lens",
    dict(
        w=photo(32.8, "AF6601+AF6847+RTOP", "inside the dark joint", 0.3),
        d=photo(32.7, "AF6601+AF6847+RTOP", "inside the dark joint", 0.3),
        h=est(2.0, "depth is hidden", 1),
        corner_r=est(0.7, "corner", 0.4),
    ),
    look=dict(type="lamp", style="ring", light="#2f8fe6"),
    dims=dict(
        opening_w=photo(33.15, "AF6601+AF6847", "dark joint, x 150.5 to 183.65", 0.3),
        opening_d=photo(33.0, "AF6601+AF6847", "dark joint, y 191.7 to 224.7", 0.3),
        opening_corner_r=est(0.9, "corner", 0.4),
        ring_r_in=rd(10.04, "light ring", 0.15),
        ring_r_out=rd(12.09, "light ring", 0.15),
        ring_below_face=rd(1.0, "seen under the gloss face", 0.3),
    ),
    profile=dict(
        kind="gloss insert with a ring",
        solids=[
            dict(inset=[[0, 0], [0, 1.8], [0.2, 2.0]], w=32.8, d=32.7, r=0.7),
            dict(rz=[[10.04, 1.99], [12.09, 1.99], [12.09, 2.02], [10.04, 2.02], [10.04, 1.99]], colour="#2f8fe6", glow=0.8),
        ],
        c="photo",
        src="AF6601+AF6847+RTOP",
        tol=0.3,
        base="2 mm under the face of the plate",
    ),
    material="black gloss plastic",
    colour="#060607",
    finish="high gloss",
    light=dict(lit="#2f8fe6 blue", where="a ring round the LOOP knob; parts of it can be lit alone"),
    refs=[
        ("RTOP", "lit ring"),
        ("AF6340", "lit ring on a real unit"),
        ("LEAD", "lit ring at an angle"),
        ("B7003", "lit ring at an angle"),
    ],
    build=["Gloss square in the plate with a dark gap.", "A light ring shines through from about 1 mm below."],
    unknown=["number of lights in the ring"],
)


def fader(low, top, L=20.05, lt=19.65, th=6.45, tb=9.0, r=1.2, lw=1.2):
    """cross section over the thickness [across, height], pulled along the length; white line over the top and down both ends"""
    t, b = th / 2, tb / 2
    slope = (b - t) / (top - low)
    s = lambda z: t + slope * (top - z)
    arc = [
        [rnd(s(top - r) - r + r * math.cos(math.radians(a))), rnd(top - r + r * math.sin(math.radians(a)))]
        for a in (0, 22, 45, 68, 90)
    ]
    pts = [[-b, low], [b, low]] + arc + [[-x, z] for x, z in arc[::-1]]
    ends = [
        dict(
            box=[lw, rnd(top - low - 0.8), 0.05],
            at=[k * rnd(L / 2 - 0.02), 0, rnd((top + low) / 2)],
            axis=[k, 0, 0],
            colour="#ecebe8",
        )
        for k in (-1, 1)
    ]
    return [
        dict(box=[1.2, 5.0, rnd(low + 6)], at=[0, 0, -5], colour="#8f7a45", metal=True),
        dict(pts=pts, d=L, turn=90, round=0.45),
        dict(box=[L - 0.3, lw, 0.05], at=[0, 0, rnd(top - 0.02)], colour="#ecebe8"),
    ] + ends


P.part(
    "volume_cap",
    "Volume fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=rd(20.05, "length, across the slot", 0.2),
            d=rd(9.0, "thickness at the foot, along the slot", 0.2),
            h=rd(14.6, "top above the plate", 0.2),
            color="#1b1b1c",
            line=True,
            line_color="#ecebe8",
        )
    ),
    look=dict(type="channel_fader"),
    dims=dict(
        length_top=rd(19.65, "at the top", 0.2),
        thickness_top=rd(6.45, "at the top", 0.2),
        underside=rd(1.1, "gap between cap and plate", 0.2),
        top_edge_round=est(1.2, "long edges of the top", 0.4),
        line_width=photo(1.2, "B0595", "white line over the top and down both ends", 0.2),
    ),
    profile=dict(
        kind="tapered bar",
        solids=fader(1.1, 14.6),
        c="photo",
        src=SEVEN,
        tol=0.2,
        base="face of the plate; x = length, y = along the slot",
    ),
    material="plastic",
    colour="#1b1b1c",
    finish="matt black, white line",
    detail=["The white line runs along the middle of the top and down both ends."],
    motion=dict(kind="slide", axis="y", travel_mm=rd(30.24, "first to last bar of the scale", 0.2)),
    refs=[("B0595", "caps, close"), ("R3", "caps from the side"), ("RTOP", "plan")],
    build=[
        "Pull the tapered section along the length and round the edges.",
        "White line over the top and down both ends.",
        "Thin metal stem into the slot.",
    ],
    unknown=["stem under the cap"],
)

# ---- 7. sockets ------------------------------------------------------------------------------------------------------------------
std = lambda v, id, how, tol=0.2: Num(v, "pub", "std:" + id, tol, how)
USB, USBA, DCJ = "usb_b_receptacle", "usb_a_receptacle", "dc_jack_pcb_5_5x2_1"
P.part(
    "usb_a",
    "USB socket, type A (hub)",
    "socket",
    dict(
        w=photo(13.2, "AF2358", "metal shell in its opening", 0.3),
        hgt=photo(5.8, "AF2358", "metal shell in its opening", 0.4),
        protrude=est(0.1, "just inside its opening", 0.4),
    ),
    look=dict(type="socket", style="usb_a"),
    dims=dict(hole_w=std(12.5, USBA, "USB 2.0 standard", 0.1), hole_h=std(5.12, USBA, "USB 2.0 standard", 0.1)),
    profile=dict(
        kind="shell with a tongue",
        solids=[
            dict(
                xy=[[-6.6, -2.9], [6.6, -2.9], [6.6, 2.9], [-6.6, 2.9]],
                holes=[[[-6.25, -2.56], [6.25, -2.56], [6.25, 2.56], [-6.25, 2.56]]],
                h=9.0,
                at=[0, 0, -9.3],
                colour="#b9babc",
                metal=True,
            ),
            dict(box=[13, 5.6, 0.4], at=[0, 0, -9.4], colour="#0a0a0b"),
            dict(box=[11.1, 1.84, 8.2], at=[0, -1.0, -9.2], colour="#101011"),
        ],
        c="pub",
        src="std:" + USBA,
        tol=0.3,
        base="face of the rear wall",
    ),
    material="steel shell, black plastic tongue",
    colour="#b9babc",
    finish="plated",
    refs=[("AF2358", "both sockets, close"), ("B0587", "from slightly above"), ("RBACK", "place")],
    build=["Metal shell just inside its opening, black tongue in the upper half."],
    standard=USBA,
)
P.part(
    "usb_b",
    "USB socket, type B",
    "socket",
    dict(
        w=photo(12.0, "AF2358", "metal shell in its opening", 0.3),
        hgt=photo(10.9, "AF2358+B0587", "metal shell in its opening", 0.5),
        protrude=est(0.1, "behind the face of the wall", 0.5),
    ),
    look=dict(type="socket", style="usb_b"),
    dims=dict(
        hole_w=std(8.45, USB, "USB 2.0 standard", 0.1),
        hole_h=std(7.78, USB, "USB 2.0 standard", 0.1),
        top_corner_chamfer=std(1.63, USB, "USB 2.0 standard", 0.1),
        tongue_w=std(5.6, USB, "USB 2.0 standard", 0.1),
        tongue_h=std(3.18, USB, "USB 2.0 standard", 0.1),
    ),
    profile=dict(
        kind="shell with a D-shaped hole",
        solids=[
            dict(
                xy=[[-6, -5.45], [6, -5.45], [6, 5.45], [-6, 5.45]],
                holes=[[[-4.22, 3.9], [-4.22, -2.26], [-2.6, -3.88], [2.6, -3.88], [4.22, -2.26], [4.22, 3.9]]],
                h=9.2,
                at=[0, 0, -10.2],
                colour="#b9babc",
                metal=True,
            ),
            dict(box=[11.6, 10.7, 0.4], at=[0, 0, -10.4], colour="#c7431a"),
            dict(box=[5.6, 3.18, 8.4], at=[0, -0.8, -10.1], colour="#e0592a"),
        ],
        c="pub",
        src="std:" + USB,
        tol=0.3,
        base="face of the rear wall",
    ),
    material="steel shell, orange-red plastic inside",
    colour="#b9babc",
    finish="plated",
    refs=[("AF2358", "socket with the orange inside, close"), ("B0587", "from slightly above"), ("RBACK", "place")],
    build=["Metal shell behind the wall, D-shaped hole, orange-red tongue."],
    standard=USB,
)
P.part(
    "dc_jack",
    "Power socket",
    "socket",
    dict(
        w=photo(8.9, "AF2358", "black block in its opening", 0.3),
        hgt=photo(11.0, "AF2358", "black block in its opening", 0.3),
        protrude=est(0.1, "level with the wall", 0.3),
    ),
    look=dict(type="socket", style="dc"),
    dims=dict(
        bore_dia=photo(6.6, "AF2358", "round bore", 0.2),
        pin_dia=std(2.0, DCJ, "usual pin", 0.2),
        bore_above_middle=photo(1.2, "AF2358", "the bore sits above the middle of the block", 0.3),
    ),
    profile=dict(
        kind="block with a bore",
        solids=[
            dict(box=[8.9, 11.0, 9], at=[0, 0, -9]),
            dict(cyl=[6.6, 10], at=[0, -1.2, -8.2], cut=True),
            dict(cyl=[2.0, 7.4], at=[0, -1.2, -8.4], colour="#b9babc", metal=True),
        ],
        c="photo",
        src="AF2358",
        tol=0.3,
        base="face of the rear wall",
    ),
    material="black plastic",
    colour="#0f0f10",
    finish="satin",
    refs=[("AF2358", "block, bore and pin, close"), ("B0587", "from slightly above")],
    build=["Black block with a round bore and a metal pin."],
    standard=DCJ,
)
P.part(
    "power_button",
    "Power button in a round dish",
    "switch",
    dict(
        dia=photo(12.0, "AF2358+B0587", "cap", 0.3),
        protrude=photo(2.0, "AF2358+B0587", "front face against the wall; first reading", 1.0),
    ),
    look=dict(type="switch", style="push_round"),
    dims=dict(
        recess_dia=photo(18.3, "AF2358", "outer edge of the dish", 0.3),
        hole_dia=photo(13.1, "AF2358", "dark ring round the cap", 0.3),
    ),
    profile=dict(
        kind="turned",
        solids=[
            dict(rz=[[0, -6], [5.95, -6], [5.95, 1.6], [5.6, 2.0], [0, 2.0]], colour="#242425"),
            dict(rz=[[6.55, -2.2], [9.1, -0.1], [9.15, -0.1], [9.15, -3], [6.55, -3], [6.55, -2.2]], colour="#1b1b1c"),
        ],
        c="photo",
        src="AF2358+B0587",
        tol=0.5,
        base="face of the rear wall",
    ),
    material="plastic",
    colour="#242425",
    finish="satin black",
    motion=dict(kind="press", axis="y", travel_mm=est(3, "latching push switch", 1.5)),
    refs=[("AF2358", "button and dish, close"), ("B0587", "button and dish"), ("RBACK", "place")],
    build=["Round cap in a dish that slopes down to it."],
)
P.part(
    "kensington",
    "Security slot",
    "socket",
    dict(
        w=photo(8.4, "AF2358", "opening", 0.2),
        hgt=photo(4.3, "AF2358", "opening", 0.2),
        protrude=est(0.05, "opening in the wall", 0.1),
    ),
    look=dict(type="socket", style="kensington"),
    dims=dict(
        slot_w=std(7.0, "kensington_slot", "standard opening", 0.3), slot_h=std(3.0, "kensington_slot", "standard opening", 0.3)
    ),
    profile=dict(
        kind="dark opening",
        solids=[dict(box=[8.4, 4.3, 0.3], r=0.7, at=[0, 0, -3], colour="#030304")],
        c="photo",
        src="AF2358",
        tol=0.3,
        base="face of the rear wall",
    ),
    material="opening in the case",
    colour="#030304",
    finish="dark",
    refs=[("AF2358", "slot and lock sign, close"), ("RBACK", "place")],
    build=["Cut the slot with a small round edge."],
    standard="kensington_slot",
)
P.part(
    "led_hub",
    "Light beside a hub socket",
    "led",
    dict(dia=photo(1.6, "AF2358", "clear end of the light in its hole", 0.3), protrude=est(0.05, "just inside its hole", 0.2)),
    look=dict(type="led", style="round"),
    dims=dict(hole_dia=photo(2.4, "AF2358", "hole in the wall", 0.2)),
    profile=dict(
        kind="turned",
        solids=[dict(rz=[[0, -3], [0.8, -3], [0.8, -0.5], [0, -0.2]], colour="#cfd6d2")],
        c="photo",
        src="AF2358",
        tol=0.3,
        base="face of the rear wall",
    ),
    material="clear plastic",
    colour="#cfd6d2",
    finish="clear",
    light=dict(lit="not seen lit; the manual names no colour", where="tip"),
    refs=[("AF2358", "both, close"), ("RBACK", "place")],
    build=["Small clear light in a dark hole."],
)
P.part(
    "power_supply",
    "Power supply (in the box)",
    "other",
    dict(
        w=est(90, "not measured; only a photo without a scale", 20), d=est(55, "not measured", 15), h=est(35, "not measured", 10)
    ),
    look=dict(type="other"),
    material="black plastic",
    colour="#151516",
    finish="fine grain",
    refs=[("AF5588", "supply"), ("KSUP", "its label")],
    build=["Not part of the unit; shown only as a hint."],
    unknown=["its size"],
)

# ---- 8. places: case ------------------------------------------------------------------------------------------------------------------------
ZERO = est(0, "the outline counts from the desk", 0)
P.place("upper_shell", "case", W / 2, D / 2, ZERO)
P.place("bottom_tray", "bottom", W / 2, D / 2, ZERO, parent="case")
for side, x in (("left", 0.5), ("right", 195.5)):
    P.place(
        "end_panel",
        f"end_panel_{side}",
        est(x, "inner side of the panel", 0.5),
        rd(Y(187.0), "middle of the panel", 0.4),
        photo(h_ - 21.35, "AF3101+FUR", "middle of the panel", 0.5),
        face=side,
        parent="case",
    )
P.place(
    "inner_frame",
    "inner_frame",
    W / 2,
    rd(Y(187.06), "between the two strips", 0.3),
    est(h_ - 3.2, "under the plates", 0.5),
    parent="case",
)
for n, y0, y1, low in (("fx", 12.87, 58.45, 0), ("display", 59.6, 138.43, 0.64), ("deck", 138.43, 361.25, 0)):
    P.place(
        f"plate_{n}",
        f"plate_{n}",
        W / 2,
        rd(Y((y0 + y1) / 2), f"edges at y {Y(y0):g} and {Y(y1):g}", 0.1),
        H - (GLASS if n == "display" else PLATE) - low,
        parent="case",
    )
under = lambda x, y, tol=0.4: (
    photo(x, "B0609", "middle, on the flattened photo of the underside", tol),
    photo(Y(y), "B0609", "middle", tol),
)
for n, q in dict(
    rear_left=(15.55, 10.2), rear_right=(182.0, 10.5), front_left=(15.6, 367.1), front_right=(179.9, 367.06)
).items():
    P.place("foot", f"foot_{n}", *under(*q), 0, parent="bottom")
for n, q in dict(
    rear_left=(30.05, 70.0), rear_right=(166.05, 70.0), front_left=(30.1, 304.3), front_right=(166.1, 304.3)
).items():
    P.place("leg", f"leg_{n}", *under(*q, 0.8), FOOT, rot=180 if n.startswith("rear") else 0, parent="bottom")
for i, q in enumerate(((12.6, 190.2), (181.7, 186.9), (78.6, 219.4), (111.5, 219.4), (78.6, 366.8))):
    P.place("screw_bottom", f"bottom_screw_{i + 1}", *under(*q), FOOT, face="bottom", parent="bottom")
P.place("rating_label", "rating_label", *under(97.85, 304.95), FOOT, face="bottom", parent="bottom")
P.place("sticker_round", "sticker_round", *under(77.9, 25.7), FOOT, face="bottom", parent="bottom")
for i, q in enumerate(((98.8, 297.95), (99.15, 314.2))):
    P.place("code_label", f"code_label_{i + 1}", *under(*q), FOOT - 0.1, face="bottom", parent="bottom")
P.place("power_supply", "power_supply", 0, 0, 0, shown=False)

# ---- 9. places: top -------------------------------------------------------------------------------------------------------------------------
at = lambda x, y, how="middle, from seven renders solved together", tol=0.05, src=SEVEN: (
    photo(x, src, how, tol),
    photo(Y(y), src, how, tol),
)
s = "deck"
KX = (28.9, 61.97, 95.0, 128.07)
for i, (x, y) in enumerate(((28.95, 28.66), (61.97, 28.69), (95.0, 28.69), (128.05, 28.65))):
    P.put("knob_fx", f"{s}.fx_knob_{i + 1}", at(x, y), s, f"Effect knob {i + 1}" + (" (DRY/WET)" if i == 0 else ""))
for i, x in enumerate((28.95, 62.02, 94.99, 128.05)):
    P.put("key_fx", f"{s}.fx_key_{i + 1}", at(x, 47.9), s, f"Effect key {i + 1}")
    P.put("key_fx", f"{s}.on_{i + 1}", at(x, 172.1), s, f"ON key {i + 1}", cap_text="ON")
for i, (x, y) in enumerate(((28.83, 152.86), (61.96, 152.85), (94.95, 152.84), (128.06, 152.83))):
    P.put("encoder_perf", f"{s}.perf_knob_{i + 1}", at(x, y), s, f"Performance knob {i + 1}")
for i, (x, y, xs) in enumerate(
    ((28.89, 217.56, 28.87), (61.95, 204.32, 61.97), (95.01, 193.49, 95.03), (128.08, 193.46, 128.09))
):
    P.put(
        "volume_cap",
        f"{s}.volume_{i + 1}",
        at(x, y, "where the cap stands in the renders; it moves", 0.1),
        s,
        f"Volume fader {i + 1}",
        slot=dict(x=xs, y0=Y(190.03), y1=Y(226.03), w=2.98),
    )
for r, y in ((0, 251.7), (1, 284.77)):
    for i, x in enumerate((28.9, 61.97, 95.03, 128.1)):
        P.put("pad", f"{s}.pad_{i + 1 + 4 * r}", at(x, y), s, f"Pad {i + 1 + 4 * r}")
for t, x, c in (("SHIFT", 28.88, "#ffffff"), ("SYNC", 61.96, "#1fd01a"), ("CUE", 95.0, "#2f7fd6"), ("PLAY", 128.09, "#1fd01a")):
    P.put("key_shift" if t == "SHIFT" else "key_transport", f"{s}.{t.lower()}", at(x, 344.85), s, t, cap_text=t, light=c)
SIGNS = dict(left=("gear", "square", "square", "arrow left"), right=("two squares", "square", "square", "arrow right"))
DKX, DKY = dict(left=16.8, right=140.2), (76.45, 92.1, 107.85, 123.6)
for side, x in DKX.items():
    for i, y in enumerate(DKY):
        P.put(
            "key_display",
            f"{s}.display_{side}_{i + 1}",
            at(x, y, "middle, on three straight photos and the renders", 0.3, "AF6601+AF6340+AF6847+RTOP"),
            s,
            f"Display key {side} {i + 1} ({SIGNS[side][i]})",
            cap_icon=SIGNS[side][i],
        )
P.put(
    "display", f"{s}.display", at(LCDX, LCDY, "middle of the lit picture", 0.3, LIT), s, "Display", z_base=H - 0.64 - GLASS - 0.4
)
P.place(
    "display_window",
    f"{s}.display_window",
    photo(78.4, LIT, "clear window in the black print", 0.4),
    photo(Y(99.85), LIT, "clear window in the black print", 0.4),
    H - 0.64 - GLASS,
    parent="plate_display",
)
P.put("encoder_browse", f"{s}.browse", at(167.15, 94.29), s, "BROWSE", label="BROWSE", z_base=H - 0.64)
for i, (t, x, y) in enumerate((("A", 161.08, 22.93), ("B", 173.11, 23.04), ("C", 161.11, 35.01), ("D", 173.08, 35.01))):
    P.put("key_assign", f"{s}.assign_{t.lower()}", at(x, y), s, f"Effect unit to deck {t}", cap_text=t, light="#f5b81e")
for t, k, x, y, c in (
    ("FX SELECT", "fx_select", 167.33, 48.16, "#f5b81e"),
    ("BACK", "back", 167.18, 123.08, "#f5b81e"),
    ("CAPTURE", "capture", 167.17, 153.07, "#f5b81e"),
    ("EDIT", "edit", 167.13, 172.1, "#f5b81e"),
    ("HOTCUE", "hotcue", 167.23, 243.64, "#2f8fe6"),
    ("LOOP", "loop_mode", 167.18, 259.73, "#2f8fe6"),
    ("FREEZE", "freeze", 167.22, 276.66, "#2f8fe6"),
    ("REMIX", "remix", 167.13, 292.76, "#ffffff"),
):
    P.put("key_mode", f"{s}.{k}", at(x, y), s, t, cap_text=t, light=c)
P.put("key_mode_tall", f"{s}.flux", at(167.16, 317.26), s, "FLUX", cap_text="FLUX", light="#ff3b30")
P.put("key_mode_tall", f"{s}.deck", at(167.18, 344.82), s, "DECK", cap_text="DECK", light="#2f8fe6")
P.put(
    "loop_window",
    f"{s}.loop_light",
    at(167.1, 208.2, "middle of the square", 0.3, "AF6601+AF6847"),
    s,
    "Light ring of the LOOP knob",
    z_base=H - 2.0,
)
P.put("encoder_browse", f"{s}.loop", at(167.15, 208.03), s, "LOOP")
P.put(
    "strip_window",
    f"{s}.strip_window",
    at(78.35, 317.8, "middle of the frame", 0.3, STRIP),
    s,
    "Lights of the touch strip",
    z_base=H - 2.0,
    leds=dict(
        count=1, pitch=1, y0=Y(308.8), columns=[rnd(21.0 + 4.802 * i) for i in range(25)], w=2.3, d=1.5, colors=["#2f8fe6"]
    ),
)
P.put(
    "touch_strip",
    f"{s}.touch_strip",
    at(78.45, 319.6, "middle of the floor of the tray", 0.4, STRIP),
    s,
    "Touch strip",
    z_base=H - 0.9,
)
# ---- 10. places: rear -----------------------------------------------------------------------------------------------------------------------
rear = lambda k, how="middle of the opening", tol=0.2: (
    photo(REAR[k][0], "AF2358", how, tol),
    photo(z_(REAR[k][1]), "AF2358", how, tol),
)
P.put("usb_a", "rear.hub_1", rear("hub_1"), "rear", "USB hub, upper socket", face="rear", label="HUB")
P.put("usb_a", "rear.hub_2", rear("hub_2"), "rear", "USB hub, lower socket", face="rear")
P.put("led_hub", "rear.led_1", rear("led_1"), "rear", "Light of the upper hub socket", face="rear")
P.put("led_hub", "rear.led_2", rear("led_2"), "rear", "Light of the lower hub socket", face="rear")
P.put("usb_b", "rear.usb", rear("usb"), "rear", "USB to the computer", face="rear", label="USB")
P.put("dc_jack", "rear.dc", rear("dc"), "rear", "Power supply 15 V", face="rear", label="POWER")
P.put("power_button", "rear.power", rear("power"), "rear", "ON / OFF", face="rear", label="ON / OFF")
P.put("kensington", "rear.lock", rear("lock"), "rear", "Security slot", face="rear")

# ---- 11. printing on the top ---------------------------------------------------------------------------------------------------------------------
KT, NOTE = 2.6, dict()


def say(t, x0, y0, x1, y1, src="RTOP+R1", color=WHITE, **k):
    P.print(
        "printed_text",
        [rnd(x0), Y(y0), rnd(x1), Y(y1)],
        src,
        text=t,
        size_mm=rnd(abs(y1 - y0)),
        text_size=rnd(abs(y1 - y0) / 0.716),
        color=color,
        **k,
    )


def line(x0, y0, x1, y1, w, src="RTOP+R1", color=WHITE, **k):
    P.print(
        "printed_line",
        [
            rnd(min(x0, x1) - (w / 2 if x0 == x1 else 0)),
            Y(min(y0, y1) - (w / 2 if y0 == y1 else 0)),
            rnd(max(x0, x1) + (w / 2 if x0 == x1 else 0)),
            Y(max(y0, y1) + (w / 2 if y0 == y1 else 0)),
        ],
        src,
        points=[[rnd(x0), Y(y0)], [rnd(x1), Y(y1)]],
        color=color,
        line_mm=w,
        **k,
    )


def ring(x, y, r_mid, w, color, arcs, src="RTOP+R1+R5", **k):
    r = r_mid + w / 2
    P.print(
        "printed_arc",
        [rnd(x - r), Y(y - r), rnd(x + r), Y(y + r)],
        src,
        centre=[rnd(x), Y(y)],
        r_outer=rnd(r),
        w_centre=w,
        w_ends=w,
        color=color,
        arcs=arcs,
        note="ring round the knob; degrees from the rear edge, clockwise",
        **k,
    )


OPEN, FULL = [dict(a0=-153, a1=153)], [dict(a0=0, a1=360)]
for x, y in ((28.95, 28.66), (61.97, 28.69), (95.0, 28.69), (128.05, 28.65)):
    ring(x, y, 8.49, 0.58, ORANGE, OPEN)
for x, y in ((28.83, 152.86), (61.96, 152.85), (94.95, 152.84), (128.06, 152.83)):
    ring(x, y, 8.49, 0.64, WHITE, FULL)
ring(167.23, 94.42, 10.87, 0.78, WHITE, FULL)
say("BROWSE", 160.20, 73.35, 174.0, 76.65)
for t, k, x0, x1, y0, y1 in (
    ("FX SELECT", "fx_select", 159.12, 174.80, 46.23, 49.23),
    ("BACK", "back", 162.97, 170.97, 121.31, 124.31),
    ("CAPTURE", "capture", 160.06, 173.76, 151.36, 154.41),
    ("EDIT", "edit", 163.62, 170.30, 170.44, 173.56),
    ("HOTCUE", "hotcue", 161.11, 173.06, 242.05, 245.13),
    ("LOOP", "loop_mode", 163.15, 171.17, 258.10, 261.18),
    ("FREEZE", "freeze", 161.37, 172.77, 275.19, 278.24),
    ("REMIX", "remix", 162.26, 171.94, 291.22, 294.27),
    ("FLUX", "flux", 163.34, 170.84, 315.77, 318.85),
    ("DECK", "deck", 163.09, 171.14, 343.38, 346.48),
    ("SHIFT", "shift", 24.51, 33.24, 343.50, 346.45),
    ("A", "assign_a", 160.18, 161.90, 21.22, 24.17),
    ("B", "assign_b", 172.21, 173.96, 21.25, 24.27),
    ("C", "assign_c", 160.12, 161.85, 33.16, 36.31),
    ("D", "assign_d", 172.35, 174.20, 33.20, 36.25),
):
    say(t, x0, y0, x1, y1, color="#e6e9ea", on=f"{s}.{k}")
for t, x0, x1 in (("SYNC", 57.94, 65.78), ("CUE", 91.85, 97.70), ("PLAY", 124.19, 131.42)):
    say(t, x0, 343.45, x1, 346.45, color=INK, on=f"{s}.{t.lower()}")
for i, (x0, x1) in enumerate(((26.68, 30.63), (59.77, 63.62), (92.76, 96.71), (125.73, 129.78))):
    say("ON", x0, 170.45, x1, 173.3, color=INK, on=f"{s}.on_{i + 1}")
for t, x0, x1, y0, y1, y, a, b, c, d in (
    ("VOLUME", 72.88, 83.70, 181.45, 184.18, 182.76, 17.2, 71.0, 85.9, 139.5),
    ("PERFORMANCE", 68.05, 88.50, 231.15, 233.90, 232.52, 17.1, 66.25, 90.35, 139.6),
    ("TRANSPORT", 70.58, 86.58, 331.35, 334.05, 332.72, 17.33, 68.78, 88.35, 139.82),
):
    say(t, x0, y0, x1, y1)
    line(a, y, b, y, 0.55)
    line(c, y, d, y, 0.55)
TICKS = [rnd(196.33 + 3.259 * i) for i in range(8)]  # scale of the volume faders
for x, (l0, l1, r0, r1) in zip(
    (28.84, 61.88, 94.91, 127.95),
    ((17.37, 21.86, 35.95, 40.42), (50.46, 54.91, 69.0, 73.51), (83.42, 87.87, 101.96, 106.47), (116.48, 120.94, 135.02, 139.53)),
):
    for q, o, i in ((-1, l0, l1), (1, r1, r0)):
        n = x + q * 2.69
        P.print(
            "printed_lines",
            [rnd(min(n, o)), Y(192.64), rnd(max(n, o)), Y(222.88)],
            "RTOP+R1",
            points=[[rnd(o), Y(y), rnd(n), Y(y)] for y in (192.64, 222.88)],
            line_mm=0.79,
            color=WHITE,
            note="end bars of the scale",
        )
        P.print(
            "printed_lines",
            [rnd(min(i, o)), Y(TICKS[0]), rnd(max(i, o)), Y(TICKS[-1])],
            "RTOP+R1",
            points=[[rnd(i), Y(y), rnd(o), Y(y)] for y in TICKS],
            line_mm=0.39,
            color=WHITE,
            note="marks of the scale",
        )
        line(n, 192.64, n, 222.88, 0.38, note="line beside the slot")
# two fields of small grey dots; every second row is moved by half a step
KEYS = [
    (161.08, 22.93, 6.7, 6.6),
    (173.11, 23.04, 6.7, 6.6),
    (161.11, 35.01, 6.7, 6.6),
    (173.08, 35.01, 6.7, 6.6),
    (167.33, 48.16, 23.9, 8.8),
    (167.17, 153.07, 23.9, 8.8),
    (167.13, 172.1, 23.9, 8.8),
    (167.1, 208.2, 33.0, 32.9),
    (167.23, 243.64, 23.9, 8.8),
    (167.18, 259.73, 23.9, 8.8),
    (167.22, 276.66, 23.9, 8.8),
    (167.13, 292.76, 23.9, 8.8),
]


def dots(x0, px, y0, py, rows, dot):
    pts = []
    for i in range(rows):
        for j in range(15 + i % 2):
            x, y = x0 + (j - 0.5 * (i % 2)) * px, y0 + i * py
            if any(abs(x - kx) < w / 2 + 0.75 and abs(y - ky) < d / 2 + 0.75 for kx, ky, w, d in KEYS):
                continue
            pts.append([rnd(x), Y(y)])
    P.print(
        "printed_dots",
        [min(q[0] for q in pts) - 0.4, min(q[1] for q in pts) - 0.4, max(q[0] for q in pts) + 0.4, max(q[1] for q in pts) + 0.4],
        "RTOP+R1+R5",
        points=pts,
        dot_mm=dot,
        color=GREY,
        note="field of small grey dots round the keys",
    )


dots(151.79, 2.200, 15.30, 1.0995, 37, 0.80)
dots(151.67, 2.2067, 144.007, 1.1032, 145, 0.70)
for r, what in (
    ([5.75, 3.2, 13.0, 10.45], "maker mark"),
    ([15.0, 3.9, 54.9, 9.8], "product line lettering"),
    ([179.8, 3.25, 190.2, 10.6], "maker logo"),
    ([6.4, 364.45, 42.83, 370.4], "model lettering"),
):
    P.brand([r[0], Y(r[1]), r[2], Y(r[3])], "RTOP", what)


# ---- 12. printing on the rear (x as on the top, z above the desk) ---------------------------------------------------------------------------------------
def back(t, x0, x1, z0, z1, **k):
    P.print(
        "printed_text",
        [rnd(x0), z_(z0), rnd(x1), z_(z1)],
        "AF2358",
        face="rear",
        text=t,
        size_mm=rnd(z1 - z0),
        text_size=rnd((z1 - z0) / 0.716),
        color=WHITE,
        **k,
    )


def bar(x0, x1, z, w=0.5):
    P.print(
        "printed_line",
        [rnd(x0), z_(z - w / 2), rnd(x1), z_(z + w / 2)],
        "AF2358",
        face="rear",
        points=[[rnd(x0), z_(z)], [rnd(x1), z_(z)]],
        line_mm=w,
        color=WHITE,
    )


for x0, x1 in ((121.5, 138.55), (97.0, 114.4), (80.1, 92.65), (55.9, 68.6)):
    bar(x0, x1, -5.3)
for q in (
    ("USB", 115.25, 120.0, -6.65, -3.95),
    ("HUB", 128.8, 134.3, -11.15, -8.45),
    ("POWER", 69.45, 79.3, -6.65, -3.9),
    ("15V⎓2.66A", 75.3, 92.65, -11.15, -8.4),
    ("ON / OFF", 59.6, 71.5, -11.2, -8.45),
):
    back(*q)
P.print(
    "printed_icon",
    [100.9, z_(-11.15), 106.5, z_(-8.45)],
    "AF2358",
    face="rear",
    icon="USB trident",
    color=WHITE,
    note="the general USB sign",
)
P.print(
    "printed_icon",
    [23.25, z_(-14.7), 25.65, z_(-11.3)],
    "AF2358",
    face="rear",
    icon="padlock with a K",
    color=WHITE,
    note="sign of the security slot; draw a plain padlock",
)
P.brand([150.5, z_(-32.5), 188.5, z_(-5.1)], "AF2358", "large maker logo", face="rear")

# ---- 13. proof and words -----------------------------------------------------------------------------------------------------------------------------
P.gaps = [
    "Wall thickness of cover and tray: no picture shows a cut edge.",
    "Inside: no picture of an open unit was found.",
    "Depth of the wells and the exact ribs of the legs are read from angled photos only.",
    "Size of the power supply: only photos without a scale.",
]
for k_, src_ in (
    ("af6601", "AF6601"),
    ("af6340", "AF6340"),
    ("af6847", "AF6847"),
    ("lead", "LEAD"),
    ("b7003", "B7003"),
    ("r1", "R1"),
    ("r2", "R2"),
    ("r3", "R3"),
    ("r4", "R4"),
    ("r5", "R5"),
    ("r6", "R6"),
):
    P.camera_file(src_, f"work/cam-{k_}.json")
P.brief = dict(
    summary="One Traktor deck in a slim black case: effect knobs, a 4.3 inch colour display with eight keys, push encoders, four small faders, eight pads, a touch strip, and four large legs that fold out of the underside.",
    start_from="native-instruments-traktor-kontrol-s8: the D2 is its left deck mirrored in a case of its own (knobs, keys, pads, strip and display look the same; every size here was read on D2 pictures).",
    new_shapes=["Fold-out legs in wells of the underside.", "Plates with bright bevelled ends."],
)
P.play = [
    "PLAY: starts and stops the deck.",
    "CUE: jumps to the cue point.",
    "SYNC: takes the tempo of the master.",
    "Pads: hot cues, loops, freeze slices or remix cells, by the mode keys HOTCUE, LOOP, FREEZE, REMIX.",
    "LOOP knob: turn to set the length, press to start or stop the loop.",
    "BROWSE knob: turn to scroll, press to load.",
    "Touch strip: bend the tempo; with SHIFT it moves the play position.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
