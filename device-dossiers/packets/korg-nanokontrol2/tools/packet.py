"""Korg nanoKONTROL2 packet (2010 case, black; white is the second colour). Run:  python3 tools/packet.py   (from the packet folder; needs the
private raw folder, see sources.json)

How it was measured. Plan: the vector drawing of the parameter guide p.5 (325.0 x 83.05 mm with one scale), checked on 19 photos and maker's
pictures that were solved together and on the teardown photos (body without knobs and caps). Heights and side outlines: the end drawing of the
owner's manual p.3, checked on the solved photos. Where drawing and photos disagree the photo wins and the note says so (TRACK keys, USB socket,
scale lines). Underside, inside: teardown photos laid flat with a solved camera.
y is counted from the rear edge, z from the desk, h from the flat top face."""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "korg-nanokontrol2"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- 1. sources --------------------------------------------------------------------------------------------------------------
GUIDE, OWN = "manual/c8d0cd6808e12d3672845cadcdbbfe9b.pdf", "manual/b61f4da2e9b32e7825edc729e7d71a0d.pdf"
P.source("TOP", GUIDE, page=5, title="Parameter guide p.5: top view drawing (vector)", tag="drw", tol=0.2)
P.source("SIDE", OWN, page=3, title="Owner's manual p.3: left end drawing (vector)", tag="drw", tol=0.2)
P.source("SPEC", OWN, page=3, title="Owner's manual p.3: specifications: 325 x 83 x 30 mm, 293 g, USB mini B, 100 mA or less")
P.source("EDITOR", "manual/a9d1ba932197be6a2503058a6b6be458.pdf", title="KORG KONTROL Editor manual: what every control sends")
P.source("REVIEW", "manual/prod_pdfreview_24680-fmu241rev_korg2.pdf", title="Magazine review (pdf)")
P.source(
    "A",
    "korg_8e62a2423fbee297ee0a8513243a70f9.jpg",
    title="Maker's picture, black, straight from above, keys lit, 1200 px",
    tag="photo",
    tol=0.3,
)
P.source("C", "korg_2294a6127dc059cd9a1a605d94659c58.jpg", title="Maker's picture, black, from the front and above, 1200 px")
P.source("B", "korg_cbaf9eb7755e7c372981efc879c8b325.jpg", title="Maker's picture, white, straight from above, 1200 px")
P.source("DW", "korg_8bc67a17fb154a56a74a462961aa5598.jpg", title="Maker's picture, white, from the front and above, 1200 px")
P.source("A2", "korgusshop_nanoKONTROL2_b_top_RGB_s.jpg", title="Maker's picture, black, straight from above, 1487 px")
P.source("LUSB", "korg_a5b975e47d878f2843ca81f3f25e854f.jpg", title="Maker's close-up of the USB socket in the left end, white")
P.source(
    "MAC1",
    "korgusshop_kontrol_image1_a3f94a32-e791-459d-811c-ab0e9374e2f0.jpg",
    title="Maker's macro photo, white: caps, knobs, S/M/R keys, front edge, 5184 px",
)
P.source(
    "MAC2",
    "korgusshop_kontrol_image2_0bf85823-5c95-4495-8aa7-f25bb4ecb86f.jpg",
    title="Maker's macro photo, white: row of knobs, S keys, caps, 5184 px",
)
P.source(
    "MAC3",
    "korgusshop_kontrol_image3_633a7d93-95b2-4e7d-855c-e7f74f2f0474.jpg",
    title="Maker's macro photo, white: left part with print, first knobs, 5184 px high",
)
P.source(
    "BFRONT", "thomann_7558186.jpg", title="Shop photo, black, from the front and above, keys lit, 3000 px", tag="photo", tol=0.2
)
P.source("BREAR", "thomann_7558211.jpg", title="Shop photo, black, from the rear and above, 3000 px")
P.source("BLEFT", "thomann_7558216.jpg", title="Shop photo, black, from the front left, 3000 px")
P.source("BMID", "thomann_7558236.jpg", title="Shop photo, black, MARKER keys, transport keys, first channels, 3000 px")
P.source("BPRINT", "thomann_7558246.jpg", title="Shop photo, black, left part with LED, TRACK, CYCLE and print, 3000 px")
P.source(
    "WTOP", "thomann_14291858.jpg", title="Shop photo, white, straight from above, keys partly lit, 3000 px", tag="photo", tol=0.2
)
P.source("WFRONT", "thomann_14291828.jpg", title="Shop photo, white, from the front and above, 3000 px")
P.source(
    "WREAR",
    "thomann_14291833.jpg",
    title="Shop photo, white, from the rear and above: rear wall with the two strap holes, 3000 px",
)
P.source("WFR", "thomann_14291838.jpg", title="Shop photo, white, from the front right, 3000 px")
P.source("WFL", "thomann_14291843.jpg", title="Shop photo, white, from the front left, 3000 px")
P.source("WPRINT", "thomann_14291848.jpg", title="Shop photo, white, left part close up, 3000 px")
P.source("WCAPS", "thomann_14291853.jpg", title="Shop photo, white, faders, knobs and keys close up from the right end, 3000 px")
P.source("WUNDER", "thomann_14291863.jpg", title="Shop photo, white, underside, 3000 px")
P.source("WLEFT", "thomann_14291868.jpg", title="Shop photo, white, left end straight on, 3000 px", tag="photo", tol=0.2)
P.source("WCABLE", "thomann_14291873.jpg", title="Shop photo, white, unlit, with its white USB cable, 3000 px")
P.source("UANGLE", "imageflux_20261120_170812.jpg", title="Used black unit from the front left, unlit, 1280 px")
P.source("UTOP", "imageflux_20261120_170904.jpg", title="Used black unit from above, cable plugged in, white LED lit, 1280 px")
P.source("UUNDER", "imageflux_20261120_170927.jpg", title="Used black unit, underside, 1280 px")
P.source("UREAR", "imageflux_20261120_170943.jpg", title="Used black unit, rear wall straight on, 1280 px")
P.source("UFRONT", "imageflux_20261120_170958.jpg", title="Used black unit, front wall straight on, 1280 px")
P.source("ULEFT", "imageflux_20261120_171015.jpg", title="Used black unit, left end straight on, 1280 px")
P.source(
    "URIGHT", "imageflux_20261120_171028.jpg", title="Used black unit, right end straight on: cap and knob from the side, 1280 px"
)
P.source("UCABLE", "imageflux_20261120_171157.jpg", title="Used black unit, its black USB cable, 1280 px")
P.source("MUNDER", "marktplaats_5b86297b-6b08-402a-864d-1af36808a316.jpg", title="Second used black unit, underside, 1600 px")
P.source(
    "MLABEL", "marktplaats_d0ecad6f-80e1-4a10-9d58-750f3a5c0e3c.jpg", title="Second used black unit, label and two feet, 1024 px"
)
P.source(
    "MLEFT",
    "marktplaats_ab831d4b-2284-4d06-978b-2e72695c0b06.jpg",
    title="Second used black unit, left part, keys unlit, 1024 px",
)
P.source(
    "OPEN",
    "ifixit_1yDNXnXlV665ET3L.full.jpg",
    title="Teardown photo, white, without knobs and caps, from above, 4608 px",
    tag="photo",
    tol=0.15,
)
P.source("NOKNOBS", "ifixit_QN2DODXwskFw2ll6.full.jpg", title="Teardown photo, white, without knobs, from above, 4608 px")
P.source(
    "UNDER",
    "ifixit_POV1gwajD5wAXVGv.full.jpg",
    title="Teardown photo, white, underside with screws, feet and label, 4552 px",
    tag="photo",
    tol=0.3,
)
P.source("UNDER2", "ifixit_jJDSWLoBi2QPZmAh.full.jpg", title="Teardown photo, white, underside without the screws, 4608 px")
P.source(
    "IN_BACK", "ifixit_25tDSC2tYQiSOSu1.full.jpg", title="Teardown photo: bottom cover off, solder side of the board, 4491 px"
)
P.source("IN_BACK2", "ifixit_CCQAME1uaGIELgUP.full.jpg", title="Teardown photo: board without its screws, 4513 px")
P.source(
    "IN_END",
    "ifixit_2xrfiQ2DDBl2EjpL.full.jpg",
    title="Teardown photo: open case from the left end, USB socket in its opening, 4608 px",
)
P.source(
    "IN_SHELL",
    "ifixit_YGjci4bGIrkYy6y5.full.jpg",
    title="Teardown photo: empty upper half from inside with the key mats, 4540 px",
    tag="photo",
    tol=0.3,
)
P.source(
    "IN_MATS", "ifixit_Acb5edLGdYNSgl1T.full.jpg", title="Teardown photo: the nine loose key mats, 4460 px", tag="photo", tol=0.3
)
P.source(
    "IN_BOARD",
    "ifixit_1GWAONyHJniC4KVT.full.jpg",
    title="Teardown photo: component side of the board, 4464 px (its coloured frames belong to the web page)",
    tag="photo",
    tol=0.3,
)
P.source("TEARDOWN", "page/ifixit_117910.html", title="Teardown page: the order in which the unit comes apart", kind="page")
P.source("PAD2R", "thomann_15103168.jpg", title="Sister unit nanoPAD2 in the same case, rear wall and left end, 3000 px")
P.source("KEY2F", "thomann_18172926.jpg", title="Sister unit nanoKEY2 in the same case, front wall straight on, 3000 px")
P.source("KEY2L", "thomann_18172791.jpg", title="Sister unit nanoKEY2 in the same case, left end, 3000 px")
T = P.drawing("work/top.json", "TOP")

ph = lambda v, src, how="", tol=0.2: photo(v, src, how or None, tol)
JOINT = "BFRONT+BLEFT+BMID+WFRONT+WREAR+WPRINT+WCAPS+A+C"  # the pictures that were solved together

# ---- 2. body -----------------------------------------------------------------------------------------------------------------
W, D = pub(325.0, "SPEC", "stated by the maker; the top drawing is 325.0 x 83.05 with one scale"), pub(83.0, "SPEC")
H = drw(17.66, "SIDE", "desk to the flat top face", 0.2)
FOOT = drw(0.8, "SIDE", "sole of the feet below the bottom", 0.3)
Z = lambda t: round(float(H) + t, 2)  # height above the desk of a point t mm above the flat top face
SEAM, LEDGE, SKIN = 4.8, 14.14, 1.76  # parting line, upper end of the wall, thickness of the top skin (z, z, mm)
RISE = [
    [1.99, 14.14],
    [2.84, 14.32],
    [3.58, 14.82],
    [4.17, 15.58],
    [4.55, 16.55],
    [4.69, 17.66],
]  # hollow curve from the ledge up to the flat top: [distance from the outer edge, z]
EDGE = 4.69  # the flat top face starts here on all four sides
CORNER = drw(10.06, "TOP", "F2 corner radius", 0.2)

P.identity = dict(
    brand="KORG",
    model="nanoKONTROL2",
    maker="KORG INC., Japan; made in China (label)",
    category="compact MIDI controller",
    list_category="other",
    decks=0,
    mixer_channels=8,
    status="current",
    naming='Show as "in the style of an eight channel slim-line USB controller"; never as the maker\'s product.',
    colours=["black", "white"],
    not_to_be_mixed_up_with="nanoKONTROL (first version, 9 channels, other case) and nanoKONTROL Studio",
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=CORNER,
    published=dict(width_mm=W, depth_mm=D, height_mm=pub(30.0, "SPEC", "with the knobs"), weight_kg=pub(0.293, "SPEC")),
    measured=dict(
        knob_top_above_desk_mm=H + drw(12.05, "SIDE", "knob above the flat top face", 0.2),
        wall_top_above_desk_mm=drw(LEDGE, "SIDE", "the wall ends here in a flat ledge 2 mm wide", 0.2),
        flat_top_starts_from_edge_mm=drw(EDGE, "SIDE", "on all four sides; 4.7 to 5.0 in the photos", 0.2),
        parting_line_above_desk_mm=drw(SEAM, "SIDE", "", 0.2),
        note="The top face is level. It is a flat field 315.6 x 73.6 mm that stands 3.5 mm above a flat ledge that runs round all four sides; a hollow curve joins the two.",
    ),
    feet=dict(
        count=6, dia_mm=8.1, centres_mm=[[19.2, 8.6], [162.8, 8.6], [306.8, 8.5], [19.1, 74.8], [163.0, 74.7], [306.8, 74.8]]
    ),
    engine=dict(
        body_color="#262627",
        face_color="#262627",
        top_color="#2b2b2c",
        legend_color="#a9abae",
        legend_dim_color="#a9abae",
        top_roughness=0.5,
        top_metalness=0.0,
        body_roughness=0.5,
    ),
)
P.materials = [
    dict(
        part="upper case and bottom cover", material="ABS (est)", finish="fine even grain, satin", color="#2b2b2c", src="UANGLE"
    ),
    dict(
        part="keys",
        material="milky silicone rubber, one mat for the left part and one for each channel",
        finish="matt; printed top, the sign is left open",
        color="#aeb2ba",
        src="IN_MATS",
    ),
    dict(part="knobs and fader caps", material="ABS (est)", finish="satin, fine grain", color="#262627", src="URIGHT"),
]
P.specs = dict(
    power="USB bus, 100 mA or less",
    weight_kg=0.293,
    connection="USB mini B",
    controls="8 knobs, 8 faders, 24 S/M/R keys, 11 transport and marker keys",
    lights="white power LED; red under the 24 S/M/R keys, CYCLE and the five transport keys",
)
P.io = [dict(panel="left", what="USB mini B", count=1)]
P.check("width of the top drawing with one scale for both directions (depth 83.05 against 83.0)", 83.05, 83.0, "SPEC", 0.5)
P.check("overall height, desk to the knob tops", 17.66 + 12.05, 30.0, "SPEC", 2)

# ---- 3. pieces ---------------------------------------------------------------------------------------------------------------
CX, CY = 162.5, 41.5
CH = [T[f"F{k}"].x for k in (232, 237)]
PITCH = 27.503
KX = [113.72 + PITCH * i for i in range(8)]  # middle of knob, slot and cap
SX = [x - 12.5 for x in KX]  # the drawing puts them at 12.0; the photos say 12.5
STRAP = [(41.3, 9.2), (47.1, 9.2)]  # rear wall: x, z of the two holes

wall = [[0, 0], [0, round(LEDGE - SEAM, 2)]] + [[a, round(z - SEAM, 2)] for a, z in RISE]
P.part(
    "upper_case",
    "Upper case: walls, ledge and the rise to the top face",
    "chassis",
    dict(w=W, d=D, h=drw(17.66 - SEAM, "SIDE", "parting line to the flat top face", 0.2)),
    dims=dict(
        ledge_w=drw(1.99, "SIDE", "flat ledge on top of the wall", 0.2),
        ledge_z=drw(LEDGE, "SIDE", "", 0.2),
        rise_foot_to_edge=drw(2.7, "SIDE", "width of the hollow curve", 0.2),
        flat_top_w=drw(315.62, "SIDE+TOP", "", 0.4),
        flat_top_d=drw(73.62, "SIDE+TOP", "", 0.4),
        flat_top_corner_r=drw(5.37, "TOP+SIDE", "corner radius 10.06 less 4.69", 0.4),
        wall_rear=ph(2.06, "IN_SHELL", "thickness of the rear wall", 0.3),
        wall_front=ph(1.9, "IN_SHELL", "thickness of the front wall", 0.3),
        wall_ends=ph(3.9, "IN_SHELL", "thickness of the end walls", 0.5),
        skin=ph(SKIN, "IN_SHELL+OPEN", "thickness of the top", 0.3),
        usb_opening_w=ph(8.6, "WLEFT+ULEFT", "", 0.3),
        usb_opening_h=ph(4.35, "WLEFT+ULEFT", "", 0.3),
        strap_hole_w=ph(2.9, "UREAR", "each of the two holes", 0.4),
        strap_hole_h=ph(2.0, "UREAR", "", 0.3),
    ),
    profile=dict(
        what="rounded box whose sides step in at the top [distance from the outer edge, height]; hollow inside; a pocket for the top face that is modelled as a plate of its own",
        base="parting line, 4.8 mm above the desk",
        c="drw",
        src="SIDE",
        tol=0.2,
        solids=[
            dict(inset=wall, w=325, d=83, r=10.06),
            dict(box=[315.62, 73.62, 6], r=10.06, at=[0, 0, round(17.66 - SKIN - SEAM, 2)], cut=True),
            dict(box=[317.2, 79.0, 8.6], r=7.5, at=[0, 0.08, -1], cut=True),
            dict(box=[312.0, 70.0, 6], r=4, at=[0, 0, 6], cut=True),
            dict(box=[8, 8.6, 4.35], at=[-160.5, 29.4 - CY, 9.68 - SEAM - 2.17], cut=True),
        ]
        + [dict(box=[2.9, 8, 2.0], at=[x - CX, 1.5 - CY, z - SEAM - 1.0], cut=True) for x, z in STRAP],
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#2b2b2c",
    finish="fine even grain, satin",
    detail=[
        "Upper case and top cover are ONE moulding in the real unit: join them, no line may show between them.",
        "The same step runs round all four sides: wall, flat ledge 2 mm wide, hollow curve, sharp edge of the flat top face.",
        "Left end: USB socket. Rear wall: two small square holes for a strap, a bridge behind them. Front wall and right end are plain, no printing on any wall.",
    ],
    refs=[
        ("SIDE", "outline of the left end"),
        ("WLEFT", "left end straight on"),
        ("ULEFT", "left end, black"),
        ("URIGHT", "right end, black"),
        ("UREAR", "rear wall"),
        ("UFRONT", "front wall"),
        ("IN_SHELL", "from inside"),
    ],
    build=[
        "Rounded box 325 x 83 with corner radius 10.06 from the parting line up.",
        "Step the sides in at the top as the inset list says.",
        "Hollow it, then cut the USB opening into the left end and the two strap holes into the rear wall.",
    ],
    unknown=["draft of the walls", "radius of the small edge between wall and ledge"],
)
P.part(
    "top_cover",
    "Top cover: the flat top face with its openings",
    "plate",
    dict(
        w=drw(315.6, "SIDE+TOP", "", 0.4),
        d=drw(73.6, "SIDE+TOP", "", 0.4),
        h=ph(SKIN, "IN_SHELL+OPEN", "", 0.3),
        corner_r=drw(5.37, "TOP+SIDE", "", 0.4),
    ),
    look=dict(type="plate"),
    material="ABS (est), same moulding as the upper case",
    colour="#2b2b2c",
    finish="fine even grain, satin; print is silver grey, flat, slightly more glossy than the plastic",
    detail=[
        "The openings of the keys, the slots and the knob holes have a small rounded upper edge (about 0.3 mm).",
        "The grey strip of each channel runs from under the knob to the front; its rear right corner is cut at 45 degrees; the slot takes the left half away.",
    ],
    refs=[
        ("TOP", "openings and print"),
        ("OPEN", "openings, slots and scale lines without knobs and caps"),
        ("A", "whole face, black"),
        ("WTOP", "whole face, white"),
    ],
    build=[
        "Flat plate with 8 round holes, 8 slots and 35 key openings from assembly.json.",
        "Join it to the upper case.",
        "Print strips, lines, words.",
    ],
)
P.part(
    "bottom_cover",
    "Bottom cover",
    "panel",
    dict(
        w=drw(323.98, "SIDE+TOP", "", 0.3),
        d=drw(81.98, "SIDE", "", 0.2),
        h=drw(4.0, "SIDE", "flat bottom to the parting line", 0.2),
        corner_r=drw(9.55, "SIDE+TOP", "", 0.4),
    ),
    dims=dict(
        bevel_in=drw(2.8, "SIDE", "the lower edge is cut off by so much all round", 0.3),
        set_back=drw(0.51, "SIDE", "narrower than the upper case on each side", 0.2),
        floor=est(1.8, "usual wall of a moulded cover", 0.5),
        screw_recess_dia=ph(6.4, "UNDER", "", 0.6),
        label_recess_w=ph(82.0, "UNDER", "", 0.5),
        label_recess_d=ph(21.4, "UNDER", "", 0.5),
    ),
    profile=dict(
        what="flat tray with a bevelled lower edge [distance from the edge, height]",
        base="flat bottom, 0.8 mm above the desk",
        c="drw",
        src="SIDE",
        tol=0.2,
        solids=[
            dict(inset=[[2.8, 0], [0, 4.0]], w=323.98, d=81.98, r=9.55),
            dict(box=[314, 72, 4], r=6, at=[0, 0, 1.8], cut=True),
            dict(box=[82.0, 21.4, 1.0], r=1.0, at=[0, 40.8 - CY, -0.8], cut=True),
        ]
        + [
            dict(cyl=[6.4, 1.9], at=[x - CX, y - CY, -1.0], cut=True) for x in (9.0, 110.75, 230.7, 316.05) for y in (5.35, 77.55)
        ],
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#262627",
    finish="fine even grain, satin",
    refs=[
        ("SIDE", "outline"),
        ("UNDER", "whole underside, white"),
        ("UUNDER", "whole underside, black"),
        ("WUNDER", "whole underside, white"),
        ("UNDER2", "without the screws"),
    ],
    detail=[
        "Eight screws in flat round recesses near the long edges.",
        "Six feet.",
        "The label lies in a shallow recess in the middle.",
    ],
    build=["Rounded tray with a bevel of 2.8 x 4 mm round the lower edge.", "Sink the label field and the eight screw recesses."],
    unknown=["depth of the recesses", "ribs inside"],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=ph(8.05, "UNDER", "mean of six", 0.2), h=FOOT),
    look=dict(type="foot"),
    material="rubber (est)",
    colour="#141415",
    finish="matt, flat sole",
    refs=[("UNDER", "all six"), ("WLEFT", "two feet from the side"), ("UUNDER", "all six, black unit")],
    build=["Flat round disc."],
)
P.part(
    "screw_bottom",
    "Case screw",
    "screw",
    dict(dia=ph(4.3, "UNDER", "mean of eight heads", 0.2), h=est(1.4, "flat pan head", 0.4)),
    dims=dict(length=ph(8, "UNDER2", "not measured closely", 2)),
    profile=dict(
        what="low pan head with a cross recess",
        c="photo",
        src="UNDER",
        tol=0.4,
        solids=[
            dict(rz=[[0, 0], [2.15, 0], [2.15, 0.7], [1.75, 1.2], [0.9, 1.4], [0, 1.4]]),
            dict(box=[2.4, 0.6, 2], at=[0, 0, 0.7], cut=True),
            dict(box=[0.6, 2.4, 2], at=[0, 0, 0.7], cut=True),
        ],
    ),
    look=dict(type="screw"),
    material="steel, black",
    colour="#111112",
    finish="black, cross recess",
    refs=[("UNDER", "all eight"), ("WUNDER", "white unit"), ("UUNDER", "black unit")],
    build=["Low round head with a cross recess, flush with the bottom."],
    unknown=["thread"],
)

# ---- knob ---------------------------------------------------------------------------------------------------------------------------
KNOB = [
    [0, 0.04],
    [3.0, 0.04],
    [3.0, 0.54],
    [7.0, 0.54],
    [7.0, 1.04],
    [5.0, 2.54],
    [4.86, 3.5],
    [4.78, 5.0],
    [4.62, 7.0],
    [4.49, 9.0],
    [4.35, 10.85],
    [3.5, 11.77],
    [0, 11.77],
]
polar = lambda r, deg, h: [round(r * math.sin(math.radians(deg)), 3), round(-r * math.cos(math.radians(deg)), 3), h]
LEAN = (4.95 - 4.35) / (10.85 - 2.6)


def ribs(count, dia, floor, h0, tall, skip=()):
    """round cutters in a ring that lean inward like the wall of the knob; floor = depth of the groove"""
    out = []
    for k in range(count):
        a = 360 / count * k
        if any(abs((a - s + 180) % 360 - 180) < 7 for s in skip):
            continue
        out.append(
            dict(
                cyl=[dia, tall],
                at=polar(4.95 + dia / 2 - floor, a, h0),
                axis=[round(-LEAN * math.sin(math.radians(a)), 5), round(LEAN * math.cos(math.radians(a)), 5), 1],
                cut=True,
            )
        )
    return out


P.part(
    "knob",
    "Knob",
    "knob",
    dict(
        dia=drw(9.95, "SIDE", "ribbed body at its foot", 0.2),
        skirt_dia=drw(14.0, "TOP+SIDE", "", 0.2),
        h=ph(
            11.77,
            "BFRONT+WFRONT+WREAR",
            "top above the flat top face: 11.63 on the black, 11.91 on the white unit; 12.05 in the drawing",
            0.25,
        ),
        top_dia=ph(7.0, "BREAR+WREAR", "flat inside the bevel", 0.3),
    ),
    dims=dict(
        opening_dia=ph(10.0, "OPEN", "hole in the top face, mean of eight", 0.15),
        gap_under_skirt=drw(0.54, "SIDE", "", 0.2),
        skirt_edge=drw(0.5, "SIDE", "upright edge of the skirt", 0.2),
        skirt_top_h=drw(2.54, "SIDE", "", 0.2),
        ribs=ph(60, "WREAR+MAC2", "counted from the pitch", 2),
        rib_depth=est(0.2, "seen in the macro photo", 0.1),
        pointer_w=ph(1.1, "URIGHT", "groove", 0.2),
        pointer_depth=est(0.4, "notch in the outline of the used unit", 0.2),
        body_dia_top=ph(8.7, "BREAR+WREAR", "below the bevel", 0.2),
    ),
    profile=dict(
        kind="revolve",
        rz=KNOB,
        what="turned knob with fine upright ribs, a smooth skirt and a groove as pointer that runs from near the middle over the edge down to the skirt; the pointer looks to the rear at the middle position",
        base="flat top face",
        c="photo",
        src="SIDE+WREAR+BREAR",
        tol=0.2,
        solids=[dict(rz=KNOB)]
        + ribs(60, 0.36, 0.17, 2.75, 7.9, skip=(0,))
        + [dict(box=[1.1, 4.6, 2], at=[0, -2.75, 11.4], cut=True), dict(box=[1.1, 2.0, 9.2], at=[0, -5.25, 2.6], cut=True)],
    ),
    look=dict(type="knob", style="pointer ribbed", cap_color="#262627", body_color="#262627", ribs=60),
    material="ABS (est)",
    colour="#262627",
    finish="satin, fine grain; no colour in the pointer groove",
    detail=[
        "About 60 fine upright ribs from the skirt to the bevel.",
        "The skirt is a smooth cone 14 mm wide with an upright edge of 0.5 mm.",
        "Pointer: a groove, same colour as the knob, seen only by its shadow.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=est(300, "usual turn of a small rotary pot; no end marks are printed", 20)),
    mount="push fit on the 6 mm slotted plastic shaft of the pot",
    refs=[
        ("SIDE", "side outline"),
        ("MAC2", "row of knobs, macro"),
        ("MAC1", "ribs and skirt, macro"),
        ("URIGHT", "black knob from the side"),
        ("WREAR", "from the rear"),
        ("A", "from above"),
    ],
    build=[
        "Revolve the outline.",
        "Cut 60 fine grooves between skirt and bevel.",
        "Cut the pointer groove 1.1 mm wide across the top edge and down the side.",
    ],
    unknown=["bore", "exact depth of the ribs"],
)

# ---- fader cap ---------------------------------------------------------------------------------------------------------------------
CAP = [
    (-11.0, 0.55),
    (-11.0, 1.35),
    (-10.57, 1.77),
    (-10.09, 2.21),
    (-9.48, 2.71),
    (-8.8, 3.21),
    (-8.05, 3.68),
    (-7.3, 4.10),
    (-6.64, 4.44),
    (-6.0, 4.75),
    (-4.75, 4.37),
    (-4.5, 4.0),
    (-4.25, 4.25),
    (-3.75, 4.14),
    (-3.5, 3.78),
    (-3.25, 4.04),
    (-2.75, 3.96),
    (-2.5, 3.62),
    (-2.25, 3.89),
    (-1.75, 3.83),
    (-1.5, 3.51),
    (-1.25, 3.79),
    (1.27, 3.79),
    (1.5, 3.51),
    (1.75, 3.83),
    (2.25, 3.89),
    (2.5, 3.62),
    (2.75, 3.96),
    (3.25, 4.04),
    (3.5, 3.78),
    (3.75, 4.14),
    (4.25, 4.25),
    (4.5, 4.0),
    (4.75, 4.37),
    (6.03, 4.74),
    (7.11, 4.22),
    (8.10, 3.18),
    (9.08, 2.15),
    (9.66, 1.24),
    (9.66, 0.55),
]
MID = -0.67  # the middle of the cap lies 0.67 mm to the rear of its index bar
cap_side = [[round(y - MID, 2), z] for y, z in CAP]
P.part(
    "fader_cap",
    "Fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=ph(9.9, "WCAPS+BFRONT", "across the index bar; the body is 9.0 wide", 0.2),
            d=drw(20.66, "SIDE", "", 0.3),
            h=drw(4.75, "SIDE", "highest edges above the flat top face", 0.2),
            color="#262627",
            line=False,
        )
    ),
    dims=dict(
        body_w=ph(9.0, "WCAPS+BFRONT", "", 0.2),
        bar_l=drw(1.0, "SIDE", "", 0.15),
        bar_proud=drw(0.5, "SIDE", "above the grip, 0.45 on both sides", 0.15),
        bar_from_middle=drw(0.67, "SIDE", "the bar sits so far to the front of the middle of the cap", 0.2),
        gap_under=drw(0.55, "SIDE", "", 0.2),
        grooves=drw(8, "SIDE", "four on each side of the bar", 0),
    ),
    profile=dict(
        what="outline seen from the end [y from the middle of the cap toward the player, height], pulled across the width; the index bar stands out on top and on both sides",
        base="flat top face",
        c="drw",
        src="SIDE",
        tol=0.2,
        solids=[
            dict(side=cap_side, w=9.0, round=0.22),
            dict(side=[[0.17, 0.55], [0.17, 4.26], [1.17, 4.26], [1.17, 0.55]], w=9.9, round=0.12),
            dict(box=[1.0, 3.6, 5.2], at=[0, 0, -4.6], colour="#0c0c0d"),
        ],
    ),
    look=dict(type="channel_fader", style="saddle with bar"),
    material="ABS (est)",
    colour="#262627",
    finish="satin, fine grain; no print, no colour line",
    detail=[
        "Saddle: high edges in front and at the rear, a hollow grip with four fine grooves on each side of a raised bar.",
        "The rear end is rounded and longer, the front end is cut straight.",
        "The bar runs over the top and down both sides.",
    ],
    motion=dict(kind="slide", axis="y", travel_mm=ph(30.0, "BFRONT+A", "from the first to the last long scale line", 0.4)),
    mount="push fit on the black plastic lever of the slide pot",
    refs=[
        ("SIDE", "side outline"),
        ("MAC1", "two caps, macro"),
        ("MAC2", "row of caps, macro"),
        ("URIGHT", "black cap from the side"),
        ("WCAPS", "from the right end"),
        ("BFRONT", "from the front"),
    ],
    build=["Pull the side outline across 9 mm.", "Add the bar, 1 mm long, 9.9 mm wide.", "Round every edge by about 0.2 mm."],
    unknown=["underside of the cap"],
)

# ---- keys ------------------------------------------------------------------------------------------------------------------------
MILK, INK, RED = "#aeb2ba", "#262527", "#e2606f"
P.part(
    "key_smr",
    "Channel key (S, M or R)",
    "button",
    dict(
        w=drw(8.0, "TOP", "F269 foot", 0.15),
        d=drw(8.0, "TOP", "F269 foot", 0.15),
        h=ph(1.94, JOINT, "printed top above the flat top face", 0.1),
        corner_r=drw(1.06, "TOP", "F269", 0.2),
    ),
    dims=dict(
        opening_w=ph(9.05, "OPEN+TOP", "", 0.12),
        opening_d=ph(9.05, "OPEN+TOP", "", 0.12),
        opening_corner_r=drw(1.56, "TOP", "F229", 0.2),
        top_w=ph(7.83, JOINT, "edge of the flat top", 0.15),
        print_w=ph(7.13, JOINT, "printed square", 0.15),
        print_corner_r=drw(0.7, "TOP", "F399", 0.2),
    ),
    profile=dict(
        what="rounded block; the thin sheet on top is the print",
        base="flat top face",
        c="photo",
        src="TOP+BFRONT",
        tol=0.15,
        solids=[
            dict(inset=[[0, -4.5], [0, 1.45], [0.06, 1.72], [0.2, 1.87], [0.4, 1.92]], w=8.0, d=8.0, r=1.06),
            dict(box=[7.13, 7.12, 0.03], r=0.7, at=[0, 0, 1.91], colour=INK),
        ],
    ),
    look=dict(type="button", style="lit_ring", light=RED, photo_color=MILK, text_color=MILK),
    light=dict(colour=RED, where="the milky body: a glowing frame and sides, and the sign that is left open in the print"),
    material="silicone rubber",
    colour=MILK,
    finish="matt milky rubber, printed top",
    detail=[
        "Off: light blue-grey milky rubber with a dark printed top; the letter is left open, so it has the colour of the rubber.",
        "Lit: the sides and the letter glow red to pink.",
    ],
    motion=dict(kind="press", axis="z", travel_mm=est(1.0, "rubber key with a contact pill", 0.5)),
    refs=[
        ("TOP", "plan"),
        ("MAC2", "S keys, macro, white"),
        ("BMID", "lit, black"),
        ("UANGLE", "unlit, black"),
        ("IN_MATS", "loose mats"),
    ],
    build=["Rounded block with a soft upper edge.", "Dark print on top, the letter left open.", "Glow from below."],
)
P.part(
    "key_transport",
    "Transport key",
    "button",
    dict(
        w=drw(10.5, "TOP", "F366 foot", 0.15),
        d=drw(10.5, "TOP", "F366 foot", 0.15),
        h=ph(1.93, JOINT, "printed top above the flat top face", 0.1),
        corner_r=drw(2.31, "TOP", "F366", 0.2),
    ),
    dims=dict(
        opening_w=ph(11.4, "OPEN+TOP", "11.2 in the teardown photo, 11.5 in the drawing", 0.2),
        opening_d=ph(11.4, "OPEN+TOP", "", 0.2),
        opening_corner_r=drw(2.82, "TOP", "F355", 0.2),
        print_w=ph(9.25, JOINT, "printed square", 0.15),
        print_corner_r=drw(2.0, "TOP", "F371", 0.2),
    ),
    profile=dict(
        what="rounded block; the thin sheet on top is the print",
        base="flat top face",
        c="photo",
        src="TOP+BFRONT",
        tol=0.15,
        solids=[
            dict(inset=[[0, -4.5], [0, 1.45], [0.06, 1.72], [0.2, 1.87], [0.4, 1.91]], w=10.5, d=10.5, r=2.31),
            dict(box=[9.25, 9.25, 0.03], r=2.0, at=[0, 0, 1.9], colour=INK),
        ],
    ),
    look=dict(type="button", style="lit_ring transport", light=RED, photo_color=MILK, text_color=MILK),
    light=dict(colour=RED, where="the milky body: a glowing frame and sides, and the sign that is left open in the print"),
    material="silicone rubber",
    colour=MILK,
    finish="matt milky rubber, printed top",
    motion=dict(kind="press", axis="z", travel_mm=est(1.0, "rubber key with a contact pill", 0.5)),
    refs=[("TOP", "plan"), ("BMID", "lit, black"), ("WPRINT", "white, close up"), ("UANGLE", "unlit"), ("IN_MATS", "loose mat")],
    build=["Rounded block with a soft upper edge.", "Dark print on top, the sign left open."],
)
P.part(
    "key_oval",
    "Oval key (TRACK, CYCLE, SET, MARKER)",
    "button",
    dict(
        w=drw(10.5, "TOP", "F360 foot", 0.15),
        d=drw(4.6, "TOP", "F360 foot", 0.15),
        h=ph(1.93, JOINT, "printed top above the flat top face", 0.1),
        corner_r=drw(2.3, "TOP", "F360", 0.1),
    ),
    dims=dict(
        opening_w=ph(11.45, "OPEN+TOP", "", 0.12),
        opening_d=ph(5.7, "OPEN+TOP", "", 0.15),
        opening_corner_r=drw(2.8, "TOP", "F349", 0.1),
        print_w=ph(9.65, JOINT, "printed field", 0.15),
        print_d=ph(3.8, JOINT, "printed field", 0.15),
    ),
    profile=dict(
        what="rounded block with round ends; the thin sheet on top is the print",
        base="flat top face",
        c="photo",
        src="TOP+BFRONT",
        tol=0.15,
        solids=[
            dict(inset=[[0, -4.5], [0, 1.45], [0.06, 1.72], [0.2, 1.87], [0.4, 1.91]], w=10.5, d=4.6, r=2.29),
            dict(box=[9.65, 3.8, 0.03], r=1.89, at=[0, 0, 1.9], colour=INK),
        ],
    ),
    look=dict(type="button", style="lit_ring oval", light=RED, photo_color=MILK, text_color=MILK),
    light=dict(colour=RED, where="CYCLE only: the milky body and the open letters; the other five ovals have no lamp"),
    material="silicone rubber",
    colour=MILK,
    finish="matt milky rubber, printed top",
    motion=dict(kind="press", axis="z", travel_mm=est(1.0, "rubber key with a contact pill", 0.5)),
    refs=[
        ("TOP", "plan"),
        ("BPRINT", "black, close up"),
        ("WPRINT", "white, close up"),
        ("MLEFT", "unlit"),
        ("IN_MATS", "loose mat"),
    ],
    build=["Rounded block with round ends.", "Dark print on top, the sign left open."],
)

# ---- lamp, socket, label, cable --------------------------------------------------------------------------------------------------
P.part(
    "led_window",
    "Window of the power LED",
    "led",
    dict(
        w=drw(6.0, "TOP", "F455", 0.15),
        d=drw(2.0, "TOP", "F455", 0.15),
        h=est(0.05, "flush with the top face", 0.1),
        corner_r=drw(1.0, "TOP", "F455", 0.1),
    ),
    dims=dict(
        opening_w=drw(6.0, "TOP", "F455", 0.15),
        opening_d=drw(2.0, "TOP", "F455", 0.15),
        opening_corner_r=drw(0.99, "TOP", "F455", 0.1),
    ),
    profile=dict(
        what="oblong slot, open to the lamp on the board 8 mm below",
        base="flat top face",
        c="drw",
        src="TOP",
        tol=0.2,
        solids=[dict(box=[6.0, 2.0, 1.7], r=0.99, at=[0, 0, -1.7])],
    ),
    look=dict(type="led", style="oblong", light="#f4f7ff"),
    light=dict(colour="#f4f7ff", where="the whole slot, white"),
    material="open slot or clear window (not to be told from the photos)",
    colour="#5a5c60",
    finish="dark when off",
    refs=[("TOP", "place and size"), ("UTOP", "lit white"), ("BPRINT", "close up"), ("IN_SHELL", "its light box from inside")],
    build=["Oblong opening with round ends, a white glow below it."],
)
mini = [[-3.85, -1.95], [3.85, -1.95], [3.85, 0.2], [3.05, 1.95], [-3.05, 1.95], [-3.85, 0.2]]
inner = [[-3.45, -1.55], [3.45, -1.55], [3.45, 0.1], [2.75, 1.55], [-2.75, 1.55], [-3.45, 0.1]]
P.part(
    "usb_mini_b",
    "USB mini B socket",
    "socket",
    dict(w=drw(7.7, "SIDE", "metal shell", 0.15), hgt=drw(3.9, "SIDE", "metal shell", 0.15)),
    standard="usb_mini_b_receptacle",
    dims=dict(
        opening_in_wall_w=ph(8.6, "WLEFT", "", 0.3),
        opening_in_wall_h=ph(4.35, "WLEFT", "", 0.3),
        behind_wall=est(0.3, "the shell ends a little behind the wall", 0.4),
        body_depth=ph(9.2, "IN_BOARD", "", 0.5),
    ),
    profile=dict(
        what="metal shell with the wide side up and a black tongue; own x to the right and own y down as you look at the left end",
        c="photo",
        src="WLEFT",
        tol=0.2,
        solids=[
            dict(xy=mini, h=9.2, at=[0, 0, -9.5]),
            dict(xy=inner, h=8, at=[0, 0, -8.0], cut=True),
            dict(box=[5.0, 1.0, 6.5], at=[0, 0.2, -8.0], colour="#0d0d0e"),
        ],
    ),
    look=dict(type="socket", style="usb_mini_b"),
    material="nickel plated steel shell, black plastic inside",
    colour="#c3c1ba",
    finish="bright metal rim round a black mouth",
    refs=[
        ("WLEFT", "straight on"),
        ("ULEFT", "straight on, black unit"),
        ("LUSB", "close up"),
        ("IN_BOARD", "on the board"),
        ("IN_END", "in its opening from inside"),
    ],
    build=["Shell with the two slanting lower corners.", "Black tongue with five contacts."],
)
P.part(
    "rating_label",
    "Label underneath",
    "label",
    dict(w=ph(82.0, "UNDER", "", 0.5), d=ph(21.4, "UNDER", "", 0.5), h=est(0.1, "film label", 0.05)),
    look=dict(type="label"),
    material="film label",
    colour="#8f9194",
    finish="silver grey, satin, black print",
    printed=dict(
        read="upright with the front edge of the unit down",
        words=[
            "MODEL: nanoKNTRL2",
            "This device complies with Part 15 of the FCC Rules. Operation is subject to the following two conditions: (1) this device may not cause harmful interference, and (2) this device must accept any interference received.",
            "CAN ICES-3 B / NMB-3 B",
            "MADE IN CHINA",
            "DESIGNED AND ENGINEERED BY KORG INC., JAPAN",
        ],
        signs=["CE", "FCC", "crossed out bin", "10 in a circle of two arrows", "tick mark"],
        brand_zone="maker's lettering at the upper left: leave blank",
    ),
    refs=[("UNDER", "whole label"), ("MLABEL", "black unit"), ("UUNDER", "place")],
    build=["Flat label in its recess; leave the maker's lettering blank."],
)
P.part(
    "usb_cable",
    "USB cable, A to mini B",
    "cable",
    dict(length=est(1000, "not measured; looks like about one metre", 300), dia=est(4.0, "usual cable", 0.6)),
    profile=dict(what="straight piece for the check only", c="est", src="UCABLE", tol=1, path=[[0, 0, 2], [60, 0, 2]], dia=4),
    look=dict(type="cable"),
    material="PVC (est)",
    colour="#141415",
    finish="matt; white with the white unit",
    refs=[("UCABLE", "black cable"), ("WCABLE", "white cable plugged in"), ("UTOP", "plugged in")],
    build=["Leave it off in the normal view."],
    unknown=["length"],
)

# ---- inside ------------------------------------------------------------------------------------------------------------------------
BOARD = 7.75  # component side of the board above the desk
HAIR = lambda pts: [[round(x - CX, 2), round(y - CY, 2)] for x, y in pts]


def notch(x, y0, y1, r, n=8):
    """half round notch in the rear (y0 < y1) or front edge of the board"""
    s = 1 if y1 > y0 else -1
    k = abs(y1 - y0) - r
    arc = [(x - r * math.cos(math.pi * q / n), y0 + s * (k + r * math.sin(math.pi * q / n))) for q in range(n + 1)]
    return [(x - r, y0)] + arc + [(x + r, y0)]


R0, F0, L0, G0 = 3.7, 79.5, 5.5, 318.9  # rear, front, left and right edge of the board
cut = lambda cx, cy, r, a0, a1, n=8: [
    (cx + r * math.cos(math.radians(a0 + (a1 - a0) * q / n)), cy + r * math.sin(math.radians(a0 + (a1 - a0) * q / n)))
    for q in range(n + 1)
]
outline = (
    [(L0, 8.0), (10.6, 8.0), (11.7, 7.0), (11.7, R0)]
    + notch(34.2, R0, 7.6, 1.7)
    + [(63.9, R0), (63.9, 4.8), (66.8, 4.8), (66.8, R0)]
    + notch(110.6, R0, 8.8, 2.9)
    + notch(128.9, R0, 7.6, 1.7)
    + notch(183.7, R0, 7.6, 1.7)
    + notch(231.2, R0, 8.8, 2.9)
    + notch(243.7, R0, 7.6, 1.7)
)
outline += [(313.2, R0), (313.2, 7.0), (314.3, 8.2), (G0, 8.2), (G0, 75.0), (314.3, 75.0), (313.2, 76.2), (313.2, F0)]
outline += (
    notch(243.6, F0, 76.1, 1.7)[::-1]
    + notch(231.2, F0, 74.9, 2.9)[::-1]
    + notch(183.7, F0, 76.1, 1.7)[::-1]
    + notch(128.9, F0, 76.1, 1.7)[::-1]
    + notch(110.6, F0, 74.9, 2.9)[::-1]
    + notch(65.6, F0, 76.1, 1.7)[::-1]
    + [(11.7, F0), (11.7, 76.2), (10.6, 75.2), (L0, 75.2)]
)
outline += [(L0, 36.6), (2.2, 36.6), (2.2, 22.8), (L0, 22.8)]
disc = lambda x, y, r, n=20: [(x + r * math.cos(2 * math.pi * i / n), y + r * math.sin(2 * math.pi * i / n)) for i in range(n)]
PADS = [(18.75, 66.77), (34.25, 66.77), (49.75, 66.77), (65.25, 66.77), (80.75, 66.77)]
OVAL = [(18.73, 39.0), (34.21, 39.0), (18.73, 51.75), (49.7, 51.77), (65.2, 51.77), (80.7, 51.77)]
at = lambda x, y, z=0.0: [round(x - CX, 2), round(y - CY, 2), z]
P.part(
    "main_board",
    "Main board",
    "other",
    dict(w=ph(316.7, "IN_BOARD", "", 0.5), d=ph(75.8, "IN_BOARD", "", 0.4), h=est(1.6, "usual board", 0.1)),
    dims=dict(
        top_above_desk=ph(BOARD, "IN_BOARD+IN_SHELL", "component side", 0.5), hole_dia=ph(2.9, "IN_BOARD", "six screw holes", 0.4)
    ),
    profile=dict(
        what="outline with notches for the screw posts; gold key contacts, chips and lamps on the upper side",
        base="solder side",
        c="photo",
        src="IN_BOARD",
        tol=0.4,
        solids=[
            dict(
                xy=HAIR(outline),
                holes=[
                    HAIR(disc(x, y, 1.45))
                    for x, y in ((8.9, 17.2), (65.4, 24.5), (266.1, 24.4), (316.0, 17.2), (316.0, 66.6), (314.6, 57.7))
                ],
                h=1.6,
            )
        ]
        + [
            dict(box=[3.0, 8.6, 0.05], at=at(x + s * 2.97 - 0.1, y - 0.35, 1.6), colour="#c9b98f")
            for x in SX
            for y in (36.76, 51.77, 66.77)
            for s in (-1, 1)
        ]
        + [dict(box=[3.5, 10.2, 0.05], at=at(x + s * 3.75, y - 0.2, 1.6), colour="#c9b98f") for x, y in PADS for s in (-1, 1)]
        + [dict(box=[3.5, 4.1, 0.05], at=at(x + s * 3.55, y + 0.2, 1.6), colour="#c9b98f") for x, y in OVAL for s in (-1, 1)]
        + [dict(box=[1.6, 0.8, 0.7], at=at(x, y, 1.6), colour="#f0efe2") for x, y in PADS + [(18.73, 51.75), (12.4, 10.2)]]
        + [dict(box=[0.8, 1.6, 0.7], at=at(x, y, 1.6), colour="#f0efe2") for x in SX for y in (36.76, 51.77, 66.77)]
        + [
            dict(box=[10.0, 10.0, 1.4], at=at(38.0, 17.2, 1.6), colour="#1d1d20"),
            dict(box=[4.0, 3.4, 1.4], at=at(62.6, 14.4, 1.6), colour="#1d1d20"),
            dict(box=[4.2, 5.2, 1.2], at=at(89.2, 17.4, 1.6), colour="#1d1d20"),
            dict(box=[10.8, 4.4, 3.4], r=2.1, at=at(43.2, 28.3, 1.6), colour="#b9b6b0", metal=True),
        ],
    ),
    look=dict(type="other"),
    material="green circuit board, white print, parts on the upper side",
    colour="#1f7a3f",
    finish="satin green lacquer",
    refs=[("IN_BOARD", "component side"), ("IN_BACK", "solder side in the case"), ("IN_BACK2", "without its screws")],
    build=["Outline with notches from the profile.", "Key contacts under every key, pots and slide pots as their own pieces."],
    unknown=["small parts are not listed one by one"],
)
P.part(
    "pot",
    "Rotary pot",
    "other",
    dict(
        w=ph(9.7, "IN_BOARD", "", 0.3),
        d=ph(11.3, "IN_BOARD", "without the pins", 0.4),
        h=est(11.5, "from its shift in the photo of the board", 1.0),
    ),
    dims=dict(shaft_dia=ph(6.0, "IN_BOARD", "", 0.2), collar_dia=ph(6.6, "IN_BOARD", "", 0.4)),
    profile=dict(
        what="metal clad block, collar, slotted black shaft",
        base="board",
        c="photo",
        src="IN_BOARD",
        tol=0.6,
        solids=[
            dict(box=[9.7, 11.3, 5.6], r=0.6),
            dict(cyl=[6.8, 2.0], at=[0, 0.6, 5.6], colour="#8d8d8f", metal=True),
            dict(cyl=[6.0, 5.9], at=[0, 0.6, 5.6], colour="#141416"),
            dict(box=[6.4, 1.0, 1.6], turn=45, at=[0, 0.6, 10.2], cut=True),
        ],
    ),
    look=dict(type="other"),
    material="steel cover, black plastic shaft",
    colour="#b9b8b4",
    finish="bright metal",
    refs=[("IN_BOARD", "all eight"), ("NOKNOBS", "shafts in the knob holes")],
    build=["Block with a slotted shaft that comes 2 mm out of the top face; the knob hides it."],
    unknown=["type of the pot"],
)
P.part(
    "slide_pot",
    "Slide pot",
    "other",
    dict(
        w=ph(7.7, "IN_BOARD", "", 0.4),
        d=ph(46.0, "IN_BOARD", "", 0.4),
        h=est(6.5, "from its shift in the photo of the board", 0.8),
    ),
    dims=dict(slot_w=ph(2.4, "IN_BOARD", "", 0.2), slot_l=ph(37.4, "IN_BOARD", "", 0.4), travel=ph(30, "TOP", "scale", 0.4)),
    profile=dict(
        what="metal frame with a slot",
        base="board",
        c="photo",
        src="IN_BOARD",
        tol=0.5,
        solids=[dict(box=[7.7, 46.0, 6.5], r=0.5), dict(box=[2.4, 37.4, 5.5], at=[0, 0, 1.2], cut=True)],
    ),
    look=dict(type="other"),
    material="steel frame",
    colour="#a9a8a6",
    finish="dull metal; its inner edges are seen through the slot in the top face",
    refs=[("IN_BOARD", "all eight"), ("OPEN", "seen through the slots")],
    build=["Metal frame with a slot, right under the slot of the top face."],
    unknown=["type of the pot"],
)
P.part(
    "slide_lever",
    "Lever of the slide pot",
    "other",
    dict(w=ph(2.2, "IN_BOARD", "", 0.3), d=ph(5.0, "IN_BOARD", "", 0.4), h=est(9.5, "ends inside the cap", 1.5)),
    look=dict(type="other"),
    material="black plastic",
    colour="#121214",
    finish="satin",
    refs=[("OPEN", "in the slots"), ("IN_BOARD", "on the board")],
    build=["Black tongue that carries the cap."],
)
mat_l = [
    (11.0, 32.35),
    (43.67, 32.37),
    (44.06, 43.7),
    (90.51, 43.83),
    (90.96, 76.72),
    (68.83, 76.64),
    (68.21, 74.96),
    (62.86, 75.03),
    (62.32, 76.61),
    (12.59, 76.74),
    (12.13, 74.42),
    (8.84, 74.23),
    (8.72, 69.23),
    (10.44, 68.81),
    (10.86, 66.94),
    (10.35, 65.14),
    (8.61, 64.47),
    (8.6, 59.35),
    (11.93, 58.91),
    (11.82, 56.58),
    (8.64, 56.21),
    (8.5, 36.28),
    (10.91, 35.96),
]
P.part(
    "mat_left",
    "Key mat of the left part",
    "other",
    dict(w=ph(82.4, "IN_MATS", "", 0.5), d=ph(44.4, "IN_MATS", "", 0.5), h=est(1.2, "web of a rubber key mat", 0.5)),
    profile=dict(
        what="flat web that carries the six oval and the five transport keys",
        base="lower side",
        c="photo",
        src="IN_MATS",
        tol=0.4,
        solids=[dict(xy=[[round(x - 49.73, 2), round(y - 54.55, 2)] for x, y in mat_l], h=1.2)],
    ),
    look=dict(type="other"),
    material="milky silicone rubber",
    colour="#b9bdc4",
    finish="matt",
    refs=[("IN_MATS", "loose"), ("IN_SHELL", "in the case")],
    build=["One piece with its eleven keys; seen only through the gaps round them."],
    unknown=["thickness of the web"],
)
P.part(
    "mat_channel",
    "Key mat of a channel",
    "other",
    dict(w=ph(16.4, "IN_SHELL", "", 0.5), d=ph(45.3, "IN_SHELL", "", 0.5), h=est(1.2, "web of a rubber key mat", 0.5)),
    look=dict(type="other"),
    material="milky silicone rubber",
    colour="#b9bdc4",
    finish="matt",
    refs=[("IN_MATS", "eight loose mats"), ("IN_SHELL", "in the case")],
    build=["One piece with its S, M and R key; a small notch in the middle of the rear edge."],
    unknown=["thickness of the web"],
)
P.part(
    "board_screw",
    "Board screw",
    "screw",
    dict(dia=ph(4.6, "IN_BACK", "", 0.4), h=est(1.6, "round head", 0.4)),
    look=dict(type="screw"),
    material="steel, black",
    colour="#111112",
    finish="black, cross recess",
    refs=[("IN_BACK", "in the board"), ("IN_BACK2", "holes")],
    build=["Round head on the solder side."],
    unknown=["thread"],
)

# ---- 4. places -----------------------------------------------------------------------------------------------------------------------
P.place("upper_case", "upper", CX, CY, SEAM)
P.place("top_cover", "cover", CX, CY, round(17.66 - SKIN, 2), parent="upper")
P.place("bottom_cover", "bottom", CX, CY, 0.8, parent="upper")
for i, (x, y) in enumerate([(19.2, 8.6), (162.8, 8.6), (306.8, 8.5), (19.1, 74.8), (163.0, 74.7), (306.8, 74.8)]):
    P.place("foot", f"foot_{i + 1}", ph(x, "UNDER", "", 0.3), ph(y, "UNDER", "", 0.3), 0, parent="bottom")
for i, (x, y) in enumerate(
    [(9.0, 5.4), (110.75, 5.4), (230.6, 5.4), (316.0, 5.2), (9.0, 77.7), (110.8, 77.4), (230.8, 77.3), (316.1, 77.7)]
):
    P.place(
        "screw_bottom", f"screw_{i + 1}", ph(x, "UNDER", "", 0.3), ph(y, "UNDER", "", 0.3), 1.7, face="bottom", parent="bottom"
    )
ph_y = lambda v, src: ph(v, src, "", 0.15)
TR = [
    ("cycle", "CYCLE", 18.72, 51.77),
    ("set", "SET (marker)", 49.78, 51.77),
    ("marker_prev", "Previous marker", 65.3, 51.82),
    ("marker_next", "Next marker", 80.85, 51.82),
]
P.put(
    "key_oval",
    "track_prev",
    (drw(18.73, "TOP", "F351", 0.15), ph(39.0, "OPEN+BPRINT+WPRINT", "the drawing puts it at 38.22; six photos say 39.0", 0.15)),
    "Track",
    "Previous track",
    cap_icon="triangle left",
    label="TRACK",
)
P.put(
    "key_oval",
    "track_next",
    (drw(34.21, "TOP", "F350", 0.15), ph(39.0, "OPEN+BPRINT+WPRINT", "the drawing puts it at 38.22; six photos say 39.0", 0.15)),
    "Track",
    "Next track",
    cap_icon="triangle right",
)
for id, name, x, y in TR:
    kw = (
        dict(cap_text=id.upper())
        if id in ("cycle", "set")
        else dict(cap_icon="triangle left" if "prev" in id else "triangle right")
    )
    P.put(
        "key_oval",
        id,
        (ph(x, "OPEN+" + JOINT, "within 0.15 of the drawing", 0.15), ph(y, "OPEN+" + JOINT, "within 0.05 of the drawing", 0.15)),
        "Transport" if id == "cycle" else "Marker",
        name,
        **kw,
    )
for id, name, icon, x in (
    ("rew", "Rewind", "two triangles left", 18.75),
    ("ff", "Fast forward", "two triangles right", 34.3),
    ("stop", "Stop", "square", 49.8),
    ("play", "Play", "triangle right", 65.33),
    ("rec", "Record", "disc", 80.86),
):
    P.put(
        "key_transport",
        id,
        (ph(x, "OPEN+" + JOINT, "within 0.13 of the drawing", 0.15), drw(66.77, "TOP", "F355 to F359", 0.15)),
        "Transport",
        name,
        cap_icon=icon,
    )
MIDY = 51.77  # middle of the travel, between the two long scale lines
for i, x in enumerate(KX):
    n = i + 1
    kx = drw(x, "TOP", "pitch 27.503", 0.15)
    P.put(
        "knob",
        f"knob_{n}",
        (kx, drw(15.27, "TOP", "15.2 for the holes in the teardown photo", 0.15)),
        f"Channel {n}",
        f"Knob, channel {n}",
    )
    P.put(
        "fader_cap",
        f"fader_{n}",
        (kx, drw(round(MIDY + MID, 2), "TOP", "middle of the cap with its bar at the middle of the scale", 0.3)),
        f"Channel {n}",
        f"Fader, channel {n}",
        slot=dict(
            x=ph(round(x + 0.13, 2), "OPEN", "", 0.15),
            y0=ph(32.4, "OPEN", "", 0.2),
            y1=ph(70.95, "OPEN", "", 0.2),
            w=drw(3.0, "TOP", "F232", 0.15),
        ),
        travel=dict(y0=36.7, y1=66.85, counts="the index bar"),
    )
    for l, name, y in (("s", "S (solo)", 36.76), ("m", "M (mute)", 51.77), ("r", "R (record)", 66.77)):
        P.put(
            "key_smr",
            f"{l}_{n}",
            (ph(SX[i], "OPEN+" + JOINT, "the drawing puts it 0.5 mm further right", 0.15), drw(y, "TOP", "", 0.15)),
            f"Channel {n}",
            f"{name}, channel {n}",
            cap_text=l.upper(),
        )
P.put("led_window", "power_led", T["F455"], "Panel", "Power LED")
P.put(
    "usb_mini_b",
    "usb",
    (
        ph(29.35, "WLEFT+ULEFT+IN_BOARD", "the end drawing puts it at 22.5; the photos and the board say 29.3 to 29.5", 0.3),
        ph(9.68, "WLEFT", "", 0.2),
    ),
    "Connector",
    "USB",
    face="left",
)
P.place("rating_label", "label", ph(162.45, "UNDER", "", 0.4), ph(40.8, "UNDER", "", 0.4), 0.95, face="bottom", parent="bottom")
P.place("usb_cable", "cable", -40, 29.4, 0, shown=False)
P.place("main_board", "board", CX, CY, BOARD - 1.6, parent="upper")
for i, x in enumerate(KX):
    P.place("pot", f"pot_{i + 1}", x, 14.65, BOARD, parent="board")
    P.place("slide_pot", f"slide_{i + 1}", round(x + 0.1, 2), 51.6, BOARD, parent="board")
    P.place("slide_lever", f"lever_{i + 1}", round(x + 0.1, 2), MIDY, BOARD + 2.5, parent="board")
    P.place("mat_channel", f"mat_{i + 1}", round(x - 13.0, 2), 51.6, 8.0, parent="upper")
P.place("mat_left", "mat_left", 49.73, 54.55, 8.0, parent="upper")
for i, (x, y) in enumerate(
    [
        (9.07, 17.4),
        (65.3, 24.6),
        (265.9, 24.5),
        (315.9, 17.3),
        (9.2, 67.0),
        (315.8, 66.9),
        (34.1, 5.6),
        (128.9, 5.6),
        (183.7, 5.6),
        (243.7, 5.5),
        (65.5, 77.6),
        (128.9, 77.5),
        (183.7, 77.4),
        (243.5, 77.4),
    ]
):
    P.place(
        "board_screw",
        f"board_screw_{i + 1}",
        ph(x, "IN_BACK+IN_BOARD", "", 0.4),
        ph(y, "IN_BACK+IN_BOARD", "", 0.4),
        BOARD - 1.6,
        face="bottom",
        parent="board",
    )

# ---- 5. printing ------------------------------------------------------------------------------------------------------------------------
LEG = "#a9abae"
JP = "BPRINT+BMID+BFRONT"
P.brand([41.84, 8.5, 56.13, 13.17], JP, "maker's lettering, four letters")
P.brand([16.4, 20.07, 81.84, 25.47], JP, "product lettering in one line")
P.text("TRACK", [22.10, 31.37, 29.62, 33.5], JP, color=LEG)
P.text("MARKER", [60.19, 43.97, 70.91, 46.05], JP, color=LEG)
P.print("printed_line", [42.21, 44.53, 59.26, 45.13], JP, color=LEG, line_mm=0.6, what="line left of MARKER")
P.print("printed_line", [71.1, 44.6, 87.17, 45.2], JP, color=LEG, line_mm=0.6, what="line right of MARKER")
TICK = [36.63, 41.10, 44.48, 49.80, 54.08, 56.38, 58.92, 61.14, 62.96, 64.26, 65.43, 66.80]
for i, x in enumerate(KX):
    o = x - KX[0]
    strip = [[113.72, 16.1], [116.9, 16.1], [119.72, 22.3], [119.72, 77.14], [113.72, 77.14]]
    P.print(
        "printed_icon",
        [113.72 + o, 16.1, 119.72 + o, 77.14],
        "TOP+BFRONT",
        icon="grey strip of the channel",
        outline=[[a + o, b] for a, b in strip],
        color=LEG,
    )
    for k, y in enumerate(TICK):
        long = k in (0, 11)
        P.print(
            "printed_line",
            [(107.6 if long else 109.55) + o, y - 0.26, 111.85 + o, y + 0.26],
            "OPEN+BFRONT",
            color=LEG,
            line_mm=0.52,
            what="scale line left of the slot",
        )
        P.print(
            "printed_line",
            [115.3 + o, y - 0.24, (119.72 if long else 117.6) + o, y + 0.24],
            "OPEN+BFRONT",
            color="#2b2b2c",
            line_mm=0.48,
            what="scale line left open in the strip",
        )
S = lambda F: [[round(a, 2), round(b, 2)] for a, b in F]
for i, x in enumerate(SX):
    n = i + 1
    for l, y, w, h in (("S", 36.76, 2.33, 3.6), ("M", 51.77, 3.15, 3.53), ("R", 66.77, 2.36, 3.53)):
        P.text(
            l,
            [x - w / 2 - 0.1, y - h / 2 - 0.1, x + w / 2 - 0.1, y + h / 2 - 0.1],
            "TOP+BFRONT",
            on=f"{l.lower()}_{n}",
            color=MILK,
        )
tri = lambda x0, x1, y, h: [[x0, y - h / 2], [x1, y], [x0, y + h / 2]]
ICON = dict(
    rew=[tri(20.24, 18.5, 66.57, 3.1), tri(18.6, 16.87, 66.57, 3.1)],
    ff=[tri(32.88, 34.6, 66.59, 3.1), tri(34.5, 36.28, 66.59, 3.1)],
    stop=[[[48.45, 65.26], [50.95, 65.26], [50.95, 67.7], [48.45, 67.7]]],
    play=[tri(64.3, 67.0, 66.56, 3.3)],
    rec=[disc(81.0, 66.62, 1.67, 28)],
    track_prev=[tri(19.08, 17.48, 38.98, 2.2)],
    track_next=[tri(33.37, 34.98, 38.98, 2.2)],
    marker_prev=[tri(65.84, 64.2, 51.57, 2.17)],
    marker_next=[tri(80.09, 81.69, 51.57, 2.2)],
)
for id, shapes in ICON.items():
    xs, ys = [p[0] for q in shapes for p in q], [p[1] for q in shapes for p in q]
    P.print("printed_icon", [min(xs), min(ys), max(xs), max(ys)], "TOP+" + JP, icon=id, outlines=shapes, on=id, color=MILK)
P.text("CYCLE", [14.5, 50.5, 22.16, 52.55], JP, on="cycle", color=MILK)
P.text("SET", [47.67, 50.55, 51.63, 52.6], JP, on="set", color=MILK)

# ---- 6. proof and words ---------------------------------------------------------------------------------------------------------------
for key, file, name in (
    ("C", "cam-C.json", "maker's picture, black, from the front and above"),
    ("DW", "cam-D.json", "maker's picture, white, from the front and above"),
    ("BFRONT", "cam-b86.json", "shop photo, black, front"),
    ("BLEFT", "cam-b16.json", "shop photo, black, front left"),
    ("BREAR", "cam-b11.json", "shop photo, black, rear"),
    ("WFRONT", "cam-w28.json", "shop photo, white, front"),
    ("WREAR", "cam-w33.json", "shop photo, white, rear"),
    ("WFR", "cam-w38.json", "shop photo, white, front right"),
    ("WFL", "cam-w43.json", "shop photo, white, front left"),
):
    P.camera_file(key, f"work/{file}", name=name)
P.check("pitch of the channels in the teardown photo against the drawing", 27.527, 27.503, "TOP", 0.3)
P.gaps = [
    "Thickness of the bottom cover, ribs inside it and depth of its recesses: no photo of its inside is good enough; the values are estimates.",
    "Turning range of the knobs: nothing is printed, 300 degrees is the usual range of such a pot.",
]
P.brief = dict(
    summary="Slim flat bar, 325 x 83 mm and only 17.7 mm high without the knobs: a flat top on a ledge that runs round all sides, eight channels with knob, fader and three small square rubber keys on the right, eleven transport and marker keys on the left.",
    start_from="Nothing measured so far has this case. The rubber keys are a close relative of small pad keys: milky body, printed top, open sign.",
    new_shapes=[
        "Stepped edge with a hollow curve all round",
        "Saddle shaped fader cap with a bar",
        "Ribbed knob with a cone skirt and a groove as pointer",
    ],
)
P.play = [
    "Knob: turns, one per channel.",
    "Fader: slides 30 mm.",
    "S, M, R: solo, mute, record ready; light red.",
    "CYCLE, REW, FF, STOP, PLAY, REC: transport, light red.",
    "TRACK and MARKER keys: jump.",
]
P.extra["variants"] = [dict(id="white", note="to be filled")]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
