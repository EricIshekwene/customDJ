"""Traktor Z1 MK2 packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)
How it was measured: x and y from the maker's outline drawing, proved on a 3,000 px photo of a real unit from straight above; heights, side outlines
and the underside from ten more 3,000 px photos of the same unit, each with its own solved camera (one ring or edge seen by 3 to 6 of them).
"""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "native-instruments-traktor-z1-mk2"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
S = P.source
S(
    "DRAW",
    "Traktor-Z1-specifications-page-02-outline.jpg",
    title="Maker's outline drawing from straight above, 2.78 px per mm",
    tag="drw",
    tol=0.1,
)
S("SPEC", "page/native-instruments_traktor-z1.html", title="Maker's product page: size, weight, audio data", kind="page")
S(
    "GUIDE",
    "page/native-instruments_traktor-z1-mk2-hardware-reference.html",
    title="Maker's web manual: what every control does",
    kind="page",
)
S("MAN", "manual/Traktor_Z1_Manual_EN_30102024.pdf", page=11, title="Manual p.11: top panel")
S("TOP", "thomann_19633764.jpg", title="Real unit, straight from above, lit, 3000 x 6666 px")
S("BOT", "thomann_19633769.jpg", title="Real unit, underside, lights off, 3000 x 7059 px")
S("BOTR", "thomann_19633774.jpg", title="Real unit, underside, red light, 3000 x 7057 px")
S("BOTB", "thomann_19633779.jpg", title="Real unit, underside, blue light, 3000 x 7057 px")
S("REAR", "thomann_19635969.jpg", title="Real unit, rear end straight on, 3000 x 1305 px")
S("CORNER", "thomann_19635974.jpg", title="Real unit, front right corner, close, 3000 px")
S("KEYS", "thomann_19635979.jpg", title="Real unit, display window and mode keys, close, 3000 px")
S("MID", "thomann_19635984.jpg", title="Real unit, knobs, keys and caps, close, 3000 px")
S("HIGHF", "thomann_19635954.jpg", title="Real unit, from the front and above, 3000 x 5370 px")
S("HIGHR", "thomann_19635959.jpg", title="Real unit, from the rear and above, 3000 x 5566 px")
S("TURNR", "thomann_19633759.jpg", title="Real unit, turned right, 3000 px")
S("TURNL", "thomann_19635944.jpg", title="Real unit, turned left, 3000 px")
S("OFF", "thomann_19640739.jpg", title="Real unit, switched off, with its USB cable, 3000 px")
S(
    "SIDE",
    "bigcommerce_DS-PC-X1MK3Z1MK2_20_4___47560.1774446276.jpg",
    title="Real unit, left long side straight on, under a clear cover",
)
S(
    "REARC",
    "bigcommerce_DS-PC-X1MK3Z1MK2_20_5___11153.1774446276.jpg",
    title="Real unit, rear end from slightly above, under a clear cover",
)
S("HERO", "Traktor-Z1-specifications-page-01-hero.png", title="Maker render, rear end from above, 3840 px")
S("KEYR", "shopify_blog-traktor-correct.jpg", title="Maker render, rear third from straight above, 1920 px")
S("FADR", "shopify_blog-faders.jpg", title="Maker render, front end with faders, 1920 px")
S("LIGHT", "shopify_blog-Traktor-Z1-MK2-lights.jpg", title="Maker render, underside with the floor lights, 1920 px")
S("FOOTR", "Traktor-Z1-product-page-09-footer.jpg", title="Maker render, right long side, 3200 px")
S("COVER", "manual_cover_page1.jpg", title="Maker render on the cover of the manual, 2480 px")
S("USED", "marktplaats_b0f42e6f-a882-4ca0-89d5-f57a22111eb3.jpg", title="Used unit in the hand, switched off, from above")
S("USED2", "marktplaats_aed49ec0-68ec-45c9-ade9-49b8e0e23b1a.jpg", title="Used unit beside its box, switched off, at a slant")
S(
    "BONE",
    "bonedo_002_Traktor-Z1-MK2-Test-Native-Instruments-Review-1024x614.jpg",
    title="bonedo review, front end close up in the hand",
)

# numbers: plan places are drawn by the maker and proved on the real unit (mean 0.03 mm); heights are read on real photos
plan = lambda v, how="drawing, proved on the top photo", tol=0.1: drw(v, "DRAW+TOP", how, tol)
top = lambda v, how="laid flat with the solved camera, 20 px per mm", tol=0.1: photo(v, "TOP", how, tol)
hgt = lambda v, how="one edge seen by several solved photos", tol=0.1: photo(v, "HIGHF+HIGHR+TURNL+TURNR", how, tol)
rear = lambda v, how="straight rear photo with its solved camera, 0.02 mm per px", tol=0.1: photo(v, "REAR", how, tol)
low = lambda v, how="three photos of the underside with solved cameras, 21 px per mm", tol=0.15: photo(
    v, "BOT+BOTR+BOTB", how, tol
)

# ---- body ----------------------------------------------------------------------------------------------------------------
W, D = pub(129.22, "SPEC"), pub(323.22, "SPEC")
H = rear(
    37.92, "desk to the flat top face; desk = lower face of the feet", 0.1
)  # every z below counts from the top face, down is minus
z = lambda v: round(float(H) + v, 2)  # the same height above the desk
FOOT = rear(2.02, "desk to the lower face of the smoky case", 0.1)
XL, XM, XR = 19.62, 64.61, 109.60
P.identity = dict(
    brand="Native Instruments",
    model="Traktor Z1 MK2",
    maker="Native Instruments GmbH, Berlin",
    category="mixer",
    decks=0,
    mixer_channels=2,
    year_released=tp(2024, "BONE", "review and manual date"),
    status="current",
    part_number="NI-29149 on the type label, 34298 in the shop",
    naming='Show as "in the style of a compact 2-channel software mixer with audio interface"; never as the maker\'s product.',
    colours=["black"],
    not_to_confuse_with="Traktor Kontrol Z1 of 2013: no screens, other case",
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=top(1.2, "corner of the upper case in plan", 0.3),
    published=dict(
        width_mm=W,
        depth_mm=D,
        height_mm=pub(55.96, "SPEC", "desk to the tip of the tallest knob fins"),
        weight_kg=pub(0.754, "SPEC"),
    ),
    measured=dict(
        upper_case_height_mm=rear(17.9, "top face to the lower edge of the upper case", 0.1),
        lower_case_top_width_mm=rear(113.78, "x 7.72 to 121.50 just under the upper case", 0.1),
        lower_case_bottom_width_mm=rear(111.99, "x 8.62 to 120.61 just above the lower edge", 0.1),
        lower_case_height_mm=rear(18.0, "lower edge of the upper case to the underside", 0.1),
        overall_height_mm=hgt(55.96, "top face 37.92 + knob fin 18.04", 0.1),
        lower_case_set_back_mm=rear(7.7, "the smoky lower case stands back from the upper case on all four sides", 0.15),
    ),
    feet=dict(
        count=4,
        dia_mm=19.95,
        centres_mm=[[19.7, 20.2], [109.47, 20.2], [19.7, 303.12], [109.4, 303.12]],
        note="round rubber feet, a shallow dome each",
    ),
    engine=dict(
        body_color="#141517",
        face_color="#141517",
        top_color="#1b1c1f",
        legend_color="#eceef1",
        legend_dim_color="#5d6166",
        top_roughness=0.62,
        top_metalness=0.0,
        lower_case=dict(
            color="#23262c",
            alpha=0.45,
            set_back_mm=7.7,
            top_mm=20.02,
            note="smoky clear plastic, lit from inside by 12 RGB lamps",
        ),
    ),
)
P.materials = [
    dict(
        part="upper case",
        material="ABS or PC/ABS (est)",
        finish="very fine matt texture, soft sheen",
        color="#1b1c1f",
        src="TOP+USED",
    ),
    dict(
        part="lower case",
        material="smoky clear polycarbonate (est)",
        finish="smooth, half gloss, boards and sockets show through dimly",
        color="#23262c",
        src="BOT",
    ),
    dict(
        part="knobs",
        material="plastic with a satin, slightly rubbery skin; the fin is gloss black",
        finish="satin body, gloss fin, white line",
        color="#1a1b1d",
        src="MID",
    ),
    dict(part="display window", material="smoked acrylic (est)", finish="gloss, flush", color="#0c0d10", src="KEYS"),
]
P.specs = dict(
    power="USB bus",
    audio="24 bit; 44.1, 48, 88.2 and 96 kHz",
    main_out="3.5 mm TRS and RCA, +12.1 dBu",
    headphones="3.5 mm, 2 x 62 mW",
    displays="3 OLED",
    software="Traktor Pro 4",
    weight_kg=0.754,
    in_the_box="USB-B cable (black), black cloth bag, stickers",
)
P.io = [
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="OUT, 3.5 mm stereo mini jack", count=1),
    dict(panel="rear", what="OUT, RCA pair (red right, white left)", count=1),
    dict(panel="front", what="PHONES, 3.5 mm stereo mini jack", count=1),
]
P.check("case width on the straight top photo, scale from the drawn rows of controls", 129.15, 129.22, "SPEC", 0.3)
P.check("case depth on the straight top photo, same scale", 323.22, 323.22, "SPEC", 0.3)
P.check(
    "height on the rear photo, camera solved with all heights free: foot to the tip of the EQ knob fins",
    56.36,
    55.96,
    "SPEC",
    1.0,
)

# ---- case pieces -----------------------------------------------------------------------------------------------------------
UP = [
    [0.35, 0],
    [0.11, 0.15],
    [0.05, 0.5],
    [0.08, 2.05],
    [0.135, 3.9],
    [0.2, 5.7],
    [0.255, 7.5],
    [0.32, 9.35],
    [0.385, 11.2],
    [0.455, 13.0],
    [0.52, 14.8],
    [0.56, 15.75],
    [0.58, 16.56],
    [0.62, 16.84],
    [0.85, 17.12],
    [1.1, 17.38],
    [1.55, 17.8],
    [2.0, 17.9],
]
P.part(
    "upper_shell",
    "Upper case: the wall round the unit",
    "chassis",
    dict(w=W, d=D, h=rear(17.9, "top face to its lower edge", 0.1)),
    dims=dict(
        wall_at_lower_edge=low(1.4, "light rim round the underside, 1.25 to 1.5", 0.2),
        corner_r=top(1.2, "corner in plan", 0.3),
        top_edge_round=rear(1.05, "height of the rounding between wall and top face; it runs 2.0 mm inward", 0.15),
        wall_lean=rear(0.53, "the wall leans inward by 0.53 mm over 16 mm, about 2 degrees", 0.08),
        lower_edge_above_desk=rear(20.02, "straight rear photo", 0.1),
        wall_above_edge=est(1.45, "taken as thick as the visible lower edge", 0.5),
    ),
    profile=dict(
        what="rounded box whose sides lean in; heights from its lower edge up; open below, the top plate is let in",
        c="photo",
        src="REAR+CORNER",
        tol=0.08,
        solids=[
            dict(inset=UP, w=129.22, d=323.22, r=1.2),
            dict(box=[126.32, 320.32, 16.9], r=0.6, at=[0, 0, -1], cut=True),
            dict(box=[125.22, 319.22, 3], r=1.2, at=[0, 0, 15.9], cut=True),
        ],
    ),
    look=dict(type="chassis"),
    material="ABS or PC/ABS (est)",
    colour="#1b1c1f",
    finish="very fine matt texture with a soft sheen; the photos have a blue cast, the renders of the maker are neutral black",
    detail=[
        "One moulding with the top face; the top face is listed as top_cover only so that its openings can be cut.",
        "Edge between wall and top: a tight rounding, 1.0 mm high and 2.0 mm wide, flatter toward the top.",
        "The walls lean inward by 2 degrees toward the top.",
        "The lower edge is sharp; behind it runs a fine dark groove, then the rim of the lower case.",
        "White maker signs: rear wall and front wall (blank zones).",
    ],
    refs=[
        ("REAR", "side outline of both ends, upper edge and lower edge"),
        ("CORNER", "front right corner with edge rounding"),
        ("BOT", "lower edge from below"),
        ("FOOTR", "right long side"),
        ("USED2", "used unit, front and right side"),
    ],
    build=[
        "Rounded box from the inset outline.",
        "Hollow it from below to a 1.45 mm wall and a 2 mm top.",
        "Bevel nothing else: the outline already has the rounded top edge.",
    ],
    unknown=["wall thickness above the lower edge", "ribs and screw posts inside"],
)
P.part(
    "top_cover",
    "Top face of the upper case, with every opening",
    "plate",
    dict(w=W - 4.0, d=D - 4.0, h=est(2.0, "usual wall of a moulded case; not visible", 0.7)),
    dims=dict(opening_edge_round=top(0.28, "light rim round every key opening", 0.1), corner_r=top(1.2, "as the case", 0.3)),
    look=dict(type="plate"),
    material="ABS or PC/ABS (est)",
    colour="#1b1c1f",
    finish="very fine matt texture with a soft sheen",
    detail=[
        "Same moulding as upper_shell: no joint is visible at its edge.",
        "All openings have a fine rounded edge (0.15 to 0.28 mm).",
        "Letters are white, screen printed, with round stroke ends (stroke 0.45 mm).",
    ],
    refs=[("DRAW", "outline and every opening"), ("TOP", "top face with print"), ("USED", "switched off, in room light")],
    build=[
        "Flat plate 2 mm thick, flush with the wall outline.",
        "Cut one opening for every control from assembly.json.",
        "Round the edges of the openings by 0.15 to 0.28 mm.",
    ],
    unknown=["true thickness"],
)

# lower case: a smoky clear tray that hangs in the upper case. Heights from its underside (z 2.02 above the desk)
TW, TD = 113.78, 307.52
circle = lambda x, y, r, n=28: [
    [round(x + r * math.cos(2 * math.pi * i / n), 3), round(y + r * math.sin(2 * math.pi * i / n), 3)] for i in range(n)
]
rect = lambda w, d, r=1.0: [
    [round(sx * (w / 2 - r) + r * math.cos(math.radians(a)), 3), round(sy * (d / 2 - r) + r * math.sin(math.radians(a)), 3)]
    for sx, sy, a0 in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270))
    for a in range(a0, a0 + 91, 30)
]
SX, SY = (4.97, 124.24), (4.95, 78.65, 161.61, 244.57, 318.22)
SCREWS = [(x, y) for y in SY for x in SX]
own = lambda x, y: (x - 64.61, y - 161.61)
FEET = [("rear_left", 19.7, 20.2), ("rear_right", 109.47, 20.2), ("front_left", 19.7, 303.12), ("front_right", 109.4, 303.12)]
POSTS = [(46.8, 13.2), (83.0, 12.7), (52.5, 309.2), (77.0, 309.2)]
RIBX, RIBY = (46.63, 82.57), [44.8, 78.2, 111.6, 145.1, 178.5, 211.9, 245.35, 278.7]
hole = lambda x, zz, dia, rear_wall: dict(
    cyl=[dia, 6],
    at=[x - 64.61, (-1 if rear_wall else 1) * (TD / 2 + 2), zz - float(FOOT)],
    axis=[0, 1 if rear_wall else -1, 0],
    cut=True,
)
UZ, OZ, RZ, PZ = z(-25.4), z(-26.4), z(-26.25), z(-27.6)  # sockets, above the desk
tray = [
    dict(inset=[[1.4, 0], [1.08, 0.12], [0.93, 0.4], [0.9, 0.6], [0, 17.7], [0, 18.55]], w=TW, d=TD, r=2.0),
    dict(inset=[[0.95, 2.5], [0, 18.4], [0, 20]], w=109.2, d=302.9, r=1.0, cut=True),
    dict(cyl=[6.95, 4], at=[own(64.5, 161.9)[0], own(64.5, 161.9)[1], -0.5], cut=True),
    *[dict(cyl=[20.14, 1], at=[*own(x, y), -0.52], cut=True) for _, x, y in FEET],
    dict(box=[12.4, 6, 11.2], r=0.6, at=[107.3 - 64.61, -TD / 2 - 1, UZ - float(FOOT) - 5.6], cut=True),
    hole(64.61, OZ, 7.34, True),
    hole(36.62, RZ, 9.95, True),
    hole(22.63, RZ, 9.95, True),
    hole(64.65, PZ, 7.3, False),
]
flange = [
    dict(
        xy=rect(125.42, 319.42, 0.9),
        holes=[rect(109.2, 302.9)] + [circle(*own(x, y), 2.25) for x, y in SCREWS],
        h=2.4,
        at=[0, 0, 18.5],
    ),
    dict(
        xy=rect(125.42, 319.42, 0.9),
        holes=[rect(109.2, 302.9)] + [circle(*own(x, y), 1.3) for x, y in SCREWS],
        h=1.1,
        at=[0, 0, 20.9],
    ),
]
ribs = [dict(box=[1.35, 298.0, 4.7], at=[x - 64.61, 0, 2.45]) for x in RIBX] + [
    dict(box=[106.8, 1.35, 4.7], at=[0, y - 161.61, 2.45]) for y in RIBY
]
posts = [dict(cyl=[4.5, 13.0], at=[*own(x, y), 2.45]) for x, y in POSTS] + [
    dict(rz=[[3.47, 0], [4.8, 0], [4.3, 13.0], [1.6, 13.0], [1.6, 11.5], [3.1, 11.5], [3.47, 0]], at=[*own(64.5, 161.9), 2.4])
]
P.part(
    "lower_shell",
    "Lower case: smoky clear tray",
    "chassis",
    dict(
        w=rear(TW, "x 7.72 to 121.50 at its upper end", 0.1),
        d=low(TD, "y 7.85 to 315.37 at its upper end", 0.2),
        h=rear(18.0, "visible height, underside to the lower edge of the upper case", 0.1),
    ),
    dims=dict(
        bottom_w=rear(111.99, "x 8.62 to 120.61", 0.1),
        bottom_d=low(305.46, "y 8.88 to 314.34", 0.15),
        wall_lean=rear(0.9, "each side leans in by 0.90 mm toward the desk, about 3 degrees", 0.1),
        corner_r=low(2.0, "corner in plan", 0.4),
        lower_edge_round=rear(0.5, "small rounding at the underside", 0.15),
        wall_t=low(2.35, "inner line of the wall at x 10.92 and 118.17, seen through the plastic", 0.25),
        floor_t=low(2.5, "inner face of the floor, from the parallax of the ribs", 0.5),
        flange_w=low(125.42, "the rim with the screws ends 1.9 mm inside the upper case", 0.2),
        flange_recess=est(0.5, "its face lies a little deeper than the lower edge of the upper case; shadow only", 0.3),
        flange_t=est(3.5, "screw head 1.5 mm high and 0.9 mm deep, plus a floor under it", 1),
        screw_pocket_dia=low(4.5, "ring round each screw head", 0.2),
        screw_head_below_rim=low(0.9, "parallax of the screw heads", 0.4),
        middle_well_dia=low(6.95, "round well in the middle of the floor, at (64.5, 161.9)", 0.15),
        middle_well_depth=est(13.9, "black in every photo, a cross recess shows dimly at its floor", 5),
        rib_t=low(1.35, "dark lines across and along the floor", 0.15),
        rib_h=low(4.7, "parallax between the foot and the top of the ribs", 0.7),
        ribs_along_x=[low(v, "centre of the rib", 0.15) for v in RIBX],
        ribs_across_y=[low(v, "centre of the rib, pitch 33.42", 0.15) for v in RIBY],
        post_dia=low(4.5, "round posts at the front and rear end", 0.4),
        post_h=est(13.0, "they reach up to the board", 4),
        usb_hole_w=rear(12.4, "opening in the rear wall", 0.1),
        usb_hole_h=rear(11.2, "opening in the rear wall", 0.1),
        out_hole_dia=rear(7.34, "opening in the rear wall", 0.1),
        rca_hole_dia=rear(9.95, "two openings in the rear wall", 0.1),
        phones_hole_dia=photo(7.3, "CORNER", "opening in the front wall", 0.2),
    ),
    profile=dict(
        what="tray with leaning walls, a screw rim at the top, ribs and posts inside; heights from the underside up",
        c="photo",
        src="REAR+BOT+BOTR+BOTB",
        tol=0.15,
        solids=[dict(q, alpha=0.45) if not q.get("cut") else q for q in tray + flange + ribs + posts],
    ),
    look=dict(type="chassis"),
    material="smoky clear polycarbonate (est)",
    colour="#23262c",
    finish="smooth and half gloss; light passes: the board, solder points and socket bodies show through as soft shapes",
    light=dict(
        colour="red, green, blue and every mix (12 RGB lamps inside)",
        where="the whole lower case glows; bright spots under the lamps; seen from above as a coloured glow on the desk",
    ),
    detail=[
        "It stands 7.7 mm back from the upper case on every side, so the unit seems to float.",
        "Debossed word OUT below the rear mini jack and a debossed headphone sign below the front one.",
        "The floor shows a grid of ribs: two along the depth, eight across, 33.4 mm apart.",
        "Big pale maker lettering on the board shines through the floor twice (blank zones).",
        "No vents, no security slot.",
    ],
    refs=[
        ("BOT", "whole underside, lights off"),
        ("BOTB", "whole underside, blue light: ribs and wall"),
        ("REAR", "rear wall with its openings"),
        ("LIGHT", "glowing lower case of the render"),
        ("SIDE", "left long side with the leaning wall"),
    ],
    build=[
        "Rounded box from the leaning outline, hollowed to 2.35 mm walls and a 2.5 mm floor.",
        "Screw rim with 10 pockets round the top.",
        "Ribs and posts on the floor.",
        "Cut the USB, OUT and two RCA holes in the rear wall, the headphone hole in the front wall and the round well in the middle of the floor.",
        "Glass-like material: dark grey, about 45 % cover, rough 0.25.",
    ],
    unknown=["true material", "how far the screw rim lies above the edge of the upper case", "depth of the middle well"],
)
P.part(
    "foot",
    "Rubber foot, a shallow round dome",
    "foot",
    dict(dia=low(19.9, "twelve readings: dark ring round each foot at 19.94", 0.12), h=FOOT),
    dims=dict(
        crown_radius=rear(26.0, "outline of both rear feet against the white ground, 0.03 mm spread", 1),
        height_at_r4=rear(0.34, "rise of the dome 4 mm beside its middle", 0.06),
        height_at_r6=rear(0.75, "rise 6 mm beside the middle", 0.06),
        height_at_r8=rear(1.36, "rise 8 mm beside the middle", 0.08),
        sunk=est(0.45, "the rim seems to sit in a shallow recess: a dark line 0.15 mm wide runs round it", 0.3),
    ),
    profile=dict(
        what="shallow dome, from the desk up",
        c="photo",
        src="REAR+BOT",
        tol=0.08,
        rz=[
            [0, 0],
            [1, 0.02],
            [2, 0.08],
            [3, 0.19],
            [4, 0.34],
            [5, 0.52],
            [6, 0.75],
            [7, 1.03],
            [8, 1.36],
            [9, 1.72],
            [9.6, 1.97],
            [9.92, 2.12],
            [9.92, 2.47],
        ],
    ),
    look=dict(type="foot"),
    material="rubber",
    colour="#0f1011",
    finish="matt, fine grain, catches dust",
    detail=["Only a spot of about 4 mm in the middle touches the desk.", "A thin dark line runs round the rim."],
    refs=[("BOT", "four round feet"), ("REAR", "the domes from behind, against white"), ("LIGHT", "the same feet on the render")],
    build=["Lathe the outline; crown radius 26 mm.", "Set it 0.45 mm into the floor."],
    unknown=["depth of the recess"],
)
cross = [dict(box=[2.4, 0.62, 1.0], at=[0, 0, 0.75], cut=True), dict(box=[0.62, 2.4, 1.0], at=[0, 0, 0.75], cut=True)]
P.part(
    "case_screw",
    "Case screw with a cross recess",
    "screw",
    dict(dia=low(4.05, "head", 0.15), h=est(1.5, "usual low head of this width", 0.4)),
    dims=dict(cross_w=low(2.4, "cross recess", 0.2)),
    profile=dict(
        what="low head with a cross recess",
        c="photo",
        src="BOT",
        tol=0.15,
        solids=[dict(rz=[[1.2, 0], [2.02, 0], [2.02, 0.95], [1.7, 1.4], [1.2, 1.5]])] + cross,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#121316",
    finish="black, satin",
    detail=["10 in the screw rim, one more at the floor of the well in the middle of the underside."],
    refs=[
        ("BOT", "ten screws round the edge and the well in the middle"),
        ("BOTR", "the same screws with the red light"),
        ("LIGHT", "screws on the render"),
    ],
    build=["Low round head.", "Phillips cross recess."],
    unknown=["thread", "whether the middle one is the same screw"],
)

# ---- underside label and what shows through the smoky case -------------------------------------------------------------------
P.part(
    "type_label",
    "Type label on the underside",
    "label",
    dict(
        w=low(96.96, "x 16.16 to 113.12", 0.15),
        d=low(45.97, "y 32.70 to 78.67", 0.15),
        h=est(0.1, "printed film", 0.05),
        corner_r=low(1.2, "corners", 0.3),
    ),
    dims=dict(
        white_strip_y0=low(75.25, "white strip along its front edge, up to 78.67", 0.15),
        text_big_mm=low(1.9, "height of a capital, address lines", 0.1),
        text_small_mm=low(1.28, "height of a capital, FCC lines", 0.1),
    ),
    profile=dict(
        what="thin film; base = the underside, local y points to the rear edge",
        c="photo",
        src="BOT",
        tol=0.15,
        solids=[dict(box=[96.96, 45.97, 0.1], r=1.2), dict(box=[96.0, 3.42, 0.02], at=[0, -21.27, 0.09], colour="#e9ebee")],
    ),
    look=dict(type="label"),
    material="printed plastic film",
    colour="#1c1d21",
    finish="satin black with white print",
    printed=dict(
        note="all words in the list bottom_panel of dossier.json, with their places; maker logo and barcode numbers stay blank"
    ),
    detail=[
        "White strip 3.4 mm high along the front edge with dark words.",
        "It reads right when you look from below with the rear edge up; x then runs from right to left.",
    ],
    refs=[("BOT", "whole label, 21 px per mm"), ("BOTR", "the same label with the red light")],
    build=["Thin rounded sheet on the underside.", "Print from bottom_panel."],
)
P.part(
    "number_sticker",
    "White number sticker (two of them)",
    "label",
    dict(
        w=low(45.0, "x 18.0 to 63.0 and 17.75 to 62.75", 0.15),
        d=low(16.1, "the rear one; the front one is 12.1", 0.15),
        h=est(0.1, "paper sticker", 0.05),
        corner_r=low(1.2, "corners", 0.3),
    ),
    dims=dict(barcode_w=low(39.3, "x 20.9 to 60.2", 0.3), barcode_h=low(3.9, "y 44.2 to 48.1", 0.2)),
    profile=dict(
        what="thin sheet with a neutral barcode",
        c="photo",
        src="BOT",
        tol=0.15,
        solids=[dict(box=[45.0, 16.1, 0.1], r=1.2)]
        + [
            dict(box=[0.45 + 0.35 * (i * 7 % 3), 3.9, 0.01], at=[-19.4 + i * 1.32, -3.7, 0.1], colour="#1a1a1c")
            for i in range(30)
        ],
    ),
    look=dict(type="label"),
    material="paper or film",
    colour="#eceef0",
    finish="matt white, black print",
    detail=[
        "Rear one: HW SN with a barcode. Front one: DEVICE ID with a barcode. The numbers belong to one unit: use neutral bars and no number."
    ],
    refs=[("BOT", "both stickers"), ("BOTR", "both stickers with the red light")],
    build=["Rounded white sheet on the type label.", "Neutral barcode."],
)
P.part(
    "id_sticker",
    "White number sticker, the lower one",
    "label",
    dict(
        w=low(45.0, "x 17.75 to 62.75", 0.15),
        d=low(12.1, "y 51.05 to 63.15", 0.15),
        h=est(0.1, "paper sticker", 0.05),
        corner_r=low(1.2, "corners", 0.3),
    ),
    dims=dict(barcode_w=low(35.7, "x 23.2 to 58.9", 0.3), barcode_h=low(5.4, "y 52.9 to 58.3", 0.2)),
    profile=dict(
        what="thin sheet with a neutral barcode",
        c="photo",
        src="BOT",
        tol=0.15,
        solids=[dict(box=[45.0, 12.1, 0.1], r=1.2)]
        + [
            dict(box=[0.45 + 0.35 * (i * 5 % 3), 5.4, 0.01], at=[-17.05 + i * 1.32, 1.5, 0.1], colour="#1a1a1c")
            for i in range(27)
        ],
    ),
    look=dict(type="label"),
    material="paper or film",
    colour="#eceef0",
    finish="matt white, black print",
    detail=["DEVICE ID with a barcode; the number belongs to one unit, leave it out."],
    refs=[("BOT", "lower sticker"), ("BOTB", "lower sticker with the blue light")],
    build=["Rounded white sheet on the type label.", "Neutral barcode."],
)
BZ = -15.0  # lower face of the board, from the top face
P.part(
    "main_board",
    "Circuit board, seen dimly through the floor",
    "panel",
    dict(
        w=est(107.0, "fills the lower case between its walls; no edge is visible", 4),
        d=est(300.0, "fills the lower case between its walls; no edge is visible", 5),
        h=est(1.6, "usual board", 0.3),
    ),
    dims=dict(letters_h=low(25.6, "pale letters on the board, two words of 210 mm", 0.5)),
    profile=dict(
        what="board with pale solder points",
        c="est",
        src="BOTB",
        tol=4,
        solids=[dict(box=[107, 300, 1.6], r=1)]
        + [
            dict(cyl=[2.6, 0.5], at=[x - 64.61, y - 161.61, -0.5], colour="#8d8f94", metal=True)
            for y in (96.0, 124.0, 152.0, 181.0)
            for x in (15.6, 24.2, 105.6, 113.9)
        ]
        + [
            dict(cyl=[2.6, 0.5], at=[x - 64.61, y - 161.61, -0.5], colour="#8d8f94", metal=True)
            for y in (109.4, 137.3)
            for x in (60.2, 69.4)
        ],
    ),
    look=dict(type="board"),
    material="glass fibre board, dark solder mask",
    colour="#20242b",
    finish="only a soft shape through the smoky floor",
    detail=[
        "Pairs of bright solder points under each knob (the knob potentiometers).",
        "Two big pale words along the depth: maker lettering, leave them out or blank them (x 19 to 45 and 85 to 111, y 97 to 307).",
    ],
    refs=[("BOTB", "board, solder points and lamps with the blue light"), ("BOT", "board and lettering without light")],
    build=["Dark plate; pale round solder points.", "Keep it simple: it is only seen through 2.5 mm of smoky plastic."],
    unknown=["its true outline and height", "whether it is one board or two"],
)
P.part(
    "floor_lamp",
    "RGB lamp for the floor light",
    "led",
    dict(
        w=est(5.0, "usual RGB lamp of this kind; only its glare is visible", 1.5),
        d=est(5.0, "usual RGB lamp of this kind; only its glare is visible", 1.5),
        h=est(1.6, "usual height of such a lamp", 0.5),
    ),
    dims=dict(glare_dia=low(4.2, "white core of the glare", 0.8)),
    look=dict(type="led"),
    light=dict(
        colour="#2a5cff",
        colours=["#ff2a3c", "#2a5cff", "#17c8b4"],
        where="12 lamps on the underside of the board, they shine down through the smoky case",
        count=12,
    ),
    material="RGB lamp",
    colour="#e8eaee",
    finish="white housing, clear window",
    refs=[("BOTR", "twelve red spots"), ("BOTB", "twelve blue spots"), ("LIGHT", "the same light on the render")],
    build=["Small white square lamp, facing down.", "Area light 5 x 5 mm, colour from the software."],
    unknown=["type of the lamp"],
)


# ---- controls: knobs ----------------------------------------------------------------------------------------------------------
def star(step, skip, floor, w=0.42, out=7.9, half=False):
    """seen from above: a disc with a parallel groove at every step, none beside the fin (0 = rear, clockwise)"""
    n, L = round(360 / step), []
    A = [(k + (0.5 if half else 0)) * step for k in range(n)]
    A = [a for a in A if min(a, 360 - a) > skip]
    at = lambda a, r, t: [round(r * math.sin(a) + t * math.cos(a), 3), round(-r * math.cos(a) + t * math.sin(a), 3)]
    for a in A:
        a = math.radians(a)
        L += [
            at(a, out, -w / 2),
            at(a, floor + 0.24, -w / 2.2),
            at(a, floor + 0.1, -w / 3),
            at(a, floor + 0.02, -w / 7),
            at(a, floor + 0.02, w / 7),
            at(a, floor + 0.1, w / 3),
            at(a, floor + 0.24, w / 2.2),
            at(a, out, w / 2),
        ]
    return L, len(A)


def knob(id, name, foot, body, z0, floor, half, step, fin, line, what, spots, size, gmm):
    """foot: outline below the grooves, body: outline above their lower end, fin = (width at the foot, width on top, top z, inner y, outer y on top, outer y at the foot)"""
    S1, n = star(step, 9 if half else 11, floor, half=half)
    wf, wt, zt, yi, yo, yf = fin
    t = (wf - wt) / 2
    long = (yi - yo) + 2 * t
    yc = yf + long / 2
    yt = (yi + yo) / 2
    hgt_ = body[-1][1]
    P.part(
        id,
        name,
        "knob",
        dict(
            dia=hgt(2 * body[0][0], f"ring of groove ends seen by {spots} photos", 0.08),
            h=hgt(hgt_, "flat top of the round body; the fin stands higher", 0.15),
        ),
        dims=dict(
            foot_dia=hgt(2 * foot[1][0], "widest place just above the disc", 0.25),
            body_dia_at_groove_foot=hgt(2 * body[0][0], "ring of the lower groove ends, mean of all knobs of this kind", 0.08),
            body_dia_at_groove_top=hgt(2 * floor + 0.02, "ring of the upper groove ends", 0.1),
            top_flat_dia=hgt(2 * body[-1][0], "fine ring where the flat top begins", 0.3),
            groove_z0=hgt(z0, "lower end of the grooves", 0.1),
            groove_z1=hgt(gmm, "upper end of the grooves", 0.15),
            groove_pitch_deg=photo(step, "HIGHF+HIGHR+MID", "groove ends counted over 300 degrees", 0.15),
            groove_count=photo(n, "HIGHF+HIGHR+MID", "two or three places beside the fin have none", 1),
            groove_w=photo(
                0.42,
                "MID+HIGHF+TURNL+TURNR",
                "half-dark width .37 on 24 readings, a little wider at the skin; the edges are soft",
                0.06,
            ),
            groove_depth_at_foot=photo(
                round(body[0][0] - floor, 2),
                "MID+HIGHR",
                "the grooves run out in the rounded top edge, so their floor stands upright",
                0.1,
            ),
            fin_top_z=hgt(zt, "top face of the fin", 0.08),
            fin_w_top=top(wt, "fin on the top photo", 0.1),
            fin_w_foot=photo(wf, "HIGHR", "fin where it meets the disc", 0.15),
            fin_inner_y=top(yi, "inner end of the fin, from the knob centre; minus = toward the rear", 0.1),
            fin_outer_y_top=top(yo, "outer end on top", 0.1),
            fin_outer_y_foot=hgt(yf, "outer end at the disc", 0.15),
            line_w=top(line[2], "white line", 0.06),
            line_y0=top(line[0], "inner end of the white line", 0.08),
            line_y1=top(line[1], "outer end of the white line", 0.08),
        ),
        profile=dict(
            what="turned body with upright grooves, and a fin that stands on the disc and rises over the top; y minus = toward the rear",
            c="photo",
            src="HIGHF+HIGHR+TURNL+TURNR+MID",
            tol=0.1,
            solids=[
                dict(rz=foot + [body[0]]),
                dict(xy=S1, h=round(hgt_ - z0 + 0.01, 2), at=[0, 0, z0 - 0.01], within=dict(rz=[[body[0][0], z0 - 0.01]] + body)),
                dict(
                    inset=[[0, -0.15], [round(t * (zt + 0.6) / zt, 4), round(zt + 0.6, 2)]],
                    w=wf,
                    d=round(long, 3),
                    r=wf / 2,
                    at=[0, round(yc, 3), 0],
                    axis=[0, round(yt - yc, 4), zt],
                    within=dict(box=[8, 40, round(zt + 0.15, 2)], at=[0, 0, -0.15]),
                    round=0.16,
                    colour="#0d0e10",
                ),
                dict(
                    box=[line[2], round(line[0] - line[1], 2), 0.05],
                    r=line[2] / 2,
                    at=[0, round((line[0] + line[1]) / 2, 3), zt - 0.03],
                    colour="#f1f3f5",
                ),
            ],
        ),
        look=dict(
            type="knob",
            style="smooth top_pointer_only",
            skirt_dia=20.0,
            hole_dia=20.9,
            cap_color="#1c1d20",
            body_color="#17181b",
            angle_deg=0,
            knurl=dict(z0=z0, z1=gmm, count=n, note="upright grooves, none beside the fin; smooth band below them"),
            pointer_fin=dict(
                h_mm=round(zt - hgt_, 2),
                w_mm=wt,
                len_mm=round(yi - yo, 2),
                top_color="#f1f3f5",
                side_color="#0d0e10",
                note="a gloss black fin that runs down the outside of the knob to the disc",
            ),
        ),
        material="plastic with a satin skin (est); gloss black fin with a white inlay",
        colour="#1a1b1d",
        finish="satin body, a little lighter where the edge is rubbed; gloss fin",
        detail=[
            f"{n} upright grooves, 0.42 mm wide at the skin with a round floor and soft edges, round upper ends, {step:g} degrees apart: groove and rib are about equally wide.",
            "Below the grooves a smooth band; each groove ends there in a small ledge that catches the light.",
            "The top is flat with a soft round edge; a very fine ring marks where the flat begins.",
            "The fin is a rounded slab: from the middle of the top out over the edge and down to the disc, about 1.4 mm outside the body. Its top is one white line with round ends.",
            "It turns in the middle of a 20.0 mm disc (knob_disc or knob_disc_round).",
        ],
        motion=dict(
            kind="rotate",
            axis="z",
            range_deg=est(300, "usual range of such a control; no end marks are printed", 15),
            detent="centre detent on EQ and FX is likely (est)",
            rest_deg=0,
        ),
        mount="push fit on a shaft (est)",
        refs=what,
        build=[
            "Lathe the body.",
            f"Cut {n} upright grooves, floor radius {floor:g} mm, from z {z0:g} up through the rounded edge.",
            "Add the fin: a slab with round ends that tapers from foot to top.",
            "Lay the white line into its top.",
            "Place knob_disc under it.",
        ],
        unknown=["shaft", "whether the disc turns with the knob", "true range"],
    )


knob(
    "knob_s",
    "Small knob (GAIN, headphone MIX and VOL)",
    [[5.66, -0.15], [5.5, 0.1], [5.4, 0.6], [5.34, 2.2]],
    [
        [5.28, 4.5],
        [5.23, 6.25],
        [5.2, 8.0],
        [5.15, 10.5],
        [5.07, 12.2],
        [4.98, 12.8],
        [4.86, 13.2],
        [4.62, 13.55],
        [4.3, 13.8],
        [3.9, 13.9],
    ],
    4.5,
    4.93,
    False,
    7.5,
    (2.45, 1.8, 15.37, 0.0, -6.6, -7.25),
    (-0.35, -6.3, 1.1),
    [
        ("MID", "VOL and MIX close up"),
        ("HIGHR", "rear side with the fin"),
        ("TOP", "plan"),
        ("SIDE", "side view under the cover"),
        ("COVER", "maker render"),
    ],
    5,
    "s",
    12.97,
)
knob(
    "knob_m",
    "Middle knob (MAIN, HI, MID, LOW)",
    [[6.45, -0.15], [6.3, 0.15], [6.2, 0.7], [6.12, 2.6]],
    [
        [6.07, 5.87],
        [5.98, 7.0],
        [5.94, 8.4],
        [5.89, 10.5],
        [5.84, 12.6],
        [5.79, 14.4],
        [5.74, 15.0],
        [5.58, 15.45],
        [5.25, 15.85],
        [4.9, 16.08],
        [4.5, 16.2],
    ],
    5.87,
    5.7,
    False,
    7.5,
    (2.6, 1.9, 18.04, -0.5, -7.35, -8.15),
    (-0.85, -7.05, 1.1),
    [
        ("HIGHF", "front side of all seven"),
        ("HIGHR", "rear side with the fin"),
        ("TOP", "plan"),
        ("SIDE", "side view under the cover"),
        ("KEYR", "maker render"),
    ],
    6,
    "m",
    15.2,
)
knob(
    "knob_l",
    "Large knob (FX)",
    [[7.75, -0.15], [7.64, 0.15], [7.57, 0.8], [7.5, 2.4]],
    [[7.42, 5.13], [7.37, 7.5], [7.31, 10.0], [7.25, 11.8], [7.18, 12.45], [7.04, 12.78], [6.8, 13.0], [6.5, 13.1]],
    5.13,
    7.1,
    True,
    7.2,
    (2.5, 1.8, 15.45, -0.05, -8.7, -9.35),
    (-0.35, -8.35, 1.15),
    [("MID", "FX knob close up"), ("HIGHR", "rear side with the fin"), ("TOP", "plan"), ("FADR", "maker render")],
    4,
    "l",
    12.92,
)
six = "half-bright edge on seven photos, circle through 60 to 120 places each"
OPEN = dict(
    opening_dia=drw(20.9, "DRAW", "outer one of the two circles, r 10.0 and 10.43 to 10.45", 0.1),
    opening_edge_dia=photo(
        21.35, "TOP+HIGHF+HIGHR+TURNL+TURNR", "here the dark ring begins, 13 openings, spread 0.03: the edge is rounded", 0.06
    ),
    opening_edge_z=hgt(-0.18, "height of that place, from its shift between the photos", 0.08),
    opening_edge_round=photo(0.24, "TOP+DRAW", "half the difference of the two", 0.08),
    top_below_face=hgt(0.15, "the flat of the disc lies a little lower than the top face", 0.1),
)
for id_, name_, r_, z_, line_, where in (
    (
        "knob_disc",
        "Disc round the foot of a middle knob",
        9.92,
        -0.39,
        [[10, 0], [10, 0.85], [9.97, 1.1], [9.92, 1.26], [9.82, 1.38], [9.66, 1.46], [9.4, 1.5]],
        "MAIN, HI, MID, LOW (seven)",
    ),
    (
        "knob_disc_round",
        "Disc round the foot of a small or large knob",
        9.77,
        -0.56,
        [[10, 0], [10, 0.6], [9.93, 0.88], [9.77, 1.09], [9.58, 1.26], [9.3, 1.4], [8.9, 1.48], [8.5, 1.5]],
        "GAIN, MIX, VOL, FX (six)",
    ),
):
    P.part(
        id_,
        name_,
        "ring",
        dict(dia=drw(20.0, "DRAW", "inner one of the two circles", 0.1), h=est(1.5, "only its top is visible", 0.7)),
        dims=dict(
            OPEN,
            bright_edge_dia=photo(2 * r_, "TOP+HIGHF+HIGHR+TURNL+TURNR", "here the flat turns dark, " + six, 0.05),
            bright_edge_z=hgt(z_, "height of that place, from its shift between the photos", 0.12),
            dark_ring_w=photo(round(10.675 - r_, 2), "TOP+HIGHF+HIGHR", "what the eye sees as the black gap", 0.05),
            true_gap=drw(0.45, "DRAW", "between the two circles", 0.1),
        ),
        profile=dict(
            what="flat disc with a round edge, heights from its lower face up",
            c="photo",
            src="TOP+HIGHF+HIGHR+DRAW",
            tol=0.12,
            rz=line_,
        ),
        look=dict(type="ring"),
        material="plastic",
        colour="#1b1c1f",
        finish="the same fine matt texture as the top face; its round edge carries a thin bright line toward the light",
        same_as="knob_disc" if id_ != "knob_disc" else None,
        detail=[
            f"Under {where}.",
            f"It fills the round opening up to a black ring that looks {10.675 - r_:.2f} mm wide, because both edges are rounded.",
            "The two kinds differ only at the edge: the disc of the middle knobs has the sharper one. It may be the skirt of the knob and turn with it.",
            "No scale is printed on it.",
        ],
        refs=[("TOP", "thirteen discs"), ("MID", "disc and gap close up"), ("DRAW", "openings")],
        build=[
            "Flat disc, top 0.15 mm below the face, round edge as in the outline.",
            "Round the edge of the opening in the top face by 0.24 mm.",
        ],
        unknown=["whether it turns with the knob", "thickness"],
    )

# ---- controls: keys -----------------------------------------------------------------------------------------------------------
WHITE, CY, VIO, OR, YE = "#eceef1", "#19d3ff", "#6a78ff", "#ff5a2a", "#ffd24a"
KH = hgt(2.17, "upper edge of the keys, five solved photos", 0.06)
edge = [[0, -1.6], [0, 1.87], [0.09, 2.08], [0.28, 2.17]]
UNLIT = "Switched off, the sign is grey-blue (#3e5d79 to #2f3f4e on the photo) and hardly stands out from the black key."


def key(id, name, w, d, ow, od, light, refs, detail=(), solids=None, dims=None, **kw):
    P.part(
        id,
        name,
        "button",
        dict(w=top(w, "key, 12 px on each edge", 0.08), d=top(d, "key", 0.08), h=KH, corner_r=top(1.15, "corners in plan", 0.2)),
        dims=dict(
            opening_w=top(ow, "wall of the opening", 0.08),
            opening_d=top(od, "wall of the opening", 0.08),
            opening_corner_r=top(1.4, "corners of the opening", 0.3),
            opening_rim_round=top(0.28, "light round edge of the opening", 0.1),
            top_edge_round=photo(0.3, "KEYS+MID", "light line round the top", 0.1),
            **(dims or {}),
        ),
        profile=dict(
            what="rounded box, heights from the top face",
            c="photo",
            src="TOP+KEYS+HIGHF",
            tol=0.08,
            solids=solids or [dict(inset=edge, w=w, d=d, r=1.15)],
        ),
        look=dict(type="button", style="legend", cap_color="#26272b", light=light, hole=dict(w=ow, d=od), corner_r=1.15),
        material="plastic, black skin over a clear body (est); the sign is cut out of the skin",
        colour="#26272b",
        finish="fine matt texture, a little lighter than the top face",
        light=dict(colour=light, where="only the sign glows, with a faint halo on the skin round it"),
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "usual key of this size", 0.3)),
        detail=[UNLIT, *detail],
        refs=refs,
        build=[
            "Rounded box with a 0.3 mm round top edge.",
            f"Opening in the top face {ow:g} x {od:g} mm, so a dark gap of 0.33 mm shows all round.",
            "Glowing sign from the print list, flush with the skin.",
        ],
        unknown=["travel", "what lies under the key"],
        **kw,
    )


valley = [
    [-1.75, 2.17],
    [-1.45, 2.0],
    [-1.1, 1.5],
    [-0.75, 0.7],
    [-0.4, -0.1],
    [0, -0.35],
    [0.4, -0.1],
    [0.75, 0.7],
    [1.1, 1.5],
    [1.45, 2.0],
    [1.75, 2.17],
]
key(
    "key_pair",
    "Mode key pair (EQ and STEMS) in one opening",
    22.0,
    12.0,
    22.7,
    12.7,
    CY,
    [("TOP", "both pairs"), ("KEYS", "pair close up"), ("KEYR", "maker render"), ("OFF", "switched off")],
    [
        "Two keys with one valley between them: the surface sinks in a soft curve 3.5 mm wide to 0.35 mm below the top face. It looks like one moulding.",
        "Left sign: three bars of an equaliser. Right sign: two stepped arrows.",
        "The chosen mode glows cyan, the other one dim violet-blue.",
    ],
    solids=[
        dict(
            pts=[[-12, -1.6], [-12, 2.17]] + valley + [[12, 2.17], [12, -1.6]],
            d=14,
            within=dict(inset=edge, w=22.0, d=12.0, r=1.15),
        )
    ],
    dims=dict(
        valley_w=top(3.5, "lens-shaped dark notch at the rear edge, x 17.8 to 21.3", 0.3),
        valley_z=hgt(-0.35, "lowest place of the valley", 0.3),
    ),
)
key(
    "key_square",
    "Square key (menu, 1 to 4, headphone cue)",
    12.04,
    12.04,
    12.7,
    12.7,
    CY,
    [("TOP", "seven square keys"), ("MID", "keys 1 to 4 close up"), ("FADR", "cue keys on the render"), ("OFF", "switched off")],
    ["Lights: menu orange-red; 1 red, 2 green, 3 violet-blue, 4 yellow; cue cyan."],
)
key(
    "key_wide",
    "Wide key (filter only)",
    28.0,
    12.0,
    28.7,
    12.7,
    YE,
    [("TOP", "plan"), ("MID", "close up"), ("FADR", "maker render"), ("OFF", "switched off")],
    ["One thin line across, 18.3 mm long and 0.78 mm wide, warm white with an orange halo."],
)
RS, ZC = 23.5, 2.04
dome = lambda r: round(ZC - RS + math.sqrt(RS * RS - r * r), 3)
P.part(
    "key_touch",
    "Round FX key with a light ring",
    "button",
    dict(dia=hgt(20.0, "outer rim, six solved photos", 0.06), h=hgt(2.04, "middle of the dome", 0.08)),
    dims=dict(
        opening_dia=drw(20.66, "DRAW", "outer one of the two circles", 0.1),
        opening_edge_dia=photo(
            20.95,
            "TOP+HIGHF+HIGHR+TURNL+TURNR",
            "here the dark ring begins, half-bright edge on seven photos: the edge is rounded by 0.14 mm",
            0.04,
        ),
        rim_z=hgt(-0.16, "the rim is flush with the top face", 0.06),
        dome_r=hgt(23.5, "sphere through rim, light ring and middle", 0.8),
        ring_outer_dia=top(10.57, "light ring", 0.06),
        ring_inner_dia=top(9.31, "light ring", 0.06),
        ring_z=hgt(1.49, "light ring", 0.08),
        dark_ring_w=top(0.45, "what the eye sees as the black gap", 0.04),
    ),
    profile=dict(
        what="shallow dome with a glowing ring in its skin; heights from the top face",
        c="photo",
        src="TOP+HIGHF+HIGHR+TURNL+TURNR+SIDE",
        tol=0.06,
        solids=[
            dict(rz=[[10.0, -1.8], [10.0, -0.45], [9.88, -0.24]] + [[r, dome(r)] for r in (9.6, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0.2)]),
            dict(
                rz=[
                    [4.655, dome(4.655) - 0.2],
                    [5.285, dome(5.285) - 0.2],
                    [5.285, dome(5.285) + 0.012],
                    [4.97, dome(4.97) + 0.012],
                    [4.655, dome(4.655) + 0.012],
                    [4.655, dome(4.655) - 0.2],
                ],
                colour="#ff9a4a",
                glow=1.6,
            ),
        ],
    ),
    look=dict(
        type="button",
        style="round_ring cap_lit",
        cap_color="#1e1f22",
        light="#ff9a4a",
        hole_dia=20.66,
        ring_light=dict(dia=9.94, line_mm=0.63, color="#ff9a4a", note="thin lit ring in the skin of the dome"),
    ),
    material="plastic, black skin over a clear body (est)",
    colour="#1e1f22",
    finish="fine matt texture",
    light=dict(
        colour="#ff9a4a",
        where="only the ring; warm orange-white on the photos, blue when the effect is on after the manual; switched off it is grey-blue #374858",
    ),
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "usual key of this size", 0.3)),
    detail=["The rim is flush with the top face, the middle stands 2.0 mm higher.", "No word is printed on it or beside it."],
    refs=[("TOP", "plan and ring"), ("MID", "dome close up"), ("SIDE", "dome from the side"), ("OFF", "switched off")],
    build=["Lathe the dome.", "Lay the 0.63 mm wide ring into its skin.", "Round opening of 20.66 mm in the top face."],
    unknown=["whether it is a key or a touch field: the manual calls it a button", "travel"],
)

# ---- controls: faders, lamps, display ---------------------------------------------------------------------------------------------
FRONT_ = [
    [-10.0, 1.45],
    [-9.95, 5.0],
    [-9.82, 10.0],
    [-9.7, 13.6],
    [-9.62, 15.2],
    [-9.42, 16.0],
    [-9.0, 16.72],
    [-8.4, 17.14],
    [-7.7, 17.3],
]
SIDE_ = [[-3.75, 1.45], [-3.62, 9.0], [-3.5, 17.08], [-3.3, 17.3]]
both_sides = lambda L: L + [[-x, q] for x, q in reversed(L)]
CAPH = hgt(17.3, "top face of the cap, five solved photos", 0.1)
P.part(
    "fader_cap",
    "Fader cap (two channel faders and crossfader)",
    "fader_cap",
    dict(
        cap=dict(
            w=top(20.0, "at its foot", 0.12),
            d=top(7.5, "at its foot", 0.1),
            h=CAPH,
            color="#1c1d20",
            finish="satin",
            line=True,
            line_color="#f1f3f5",
        )
    ),
    dims=dict(
        base_above_panel=photo(1.45, "CORNER+HIGHF", "dark gap below the cap", 0.2),
        body_h=photo(15.85, "CORNER+HIGHF", "foot to top", 0.2),
        top_w=top(19.25, "just below the round corners", 0.15),
        top_d=top(7.0, "top face", 0.1),
        top_corner_r=photo(2.0, "CORNER+FADR", "round upper corners seen from the front", 0.3),
        edge_round=photo(0.2, "CORNER", "long upper edges", 0.1),
        line_w=top(14.9, "white line, round ends", 0.1),
        line_d=top(1.1, "white line", 0.06),
    ),
    profile=dict(
        kind="two outlines",
        what="tall block seen from the front and from the side, heights from the top face",
        c="photo",
        src="CORNER+HIGHF+TOP",
        tol=0.15,
        solids=[
            dict(pts=both_sides(FRONT_), d=12, within=dict(pts=both_sides(SIDE_), d=30, turn=90)),
            dict(box=[14.9, 1.1, 0.05], r=0.55, at=[0, 0, 17.27], colour="#f1f3f5"),
        ],
    ),
    look=dict(type="channel_fader"),
    material="plastic with a satin skin (est), white inlay",
    colour="#1c1d20",
    finish="satin black; white line flush in the top",
    motion=dict(kind="slide", travel_mm=photo(45, "TOP", "slot length less the lever: 52.0 - 7; the crossfader runs 40", 1.5)),
    mount="pushed on the lever of the fader",
    detail=[
        "Tall plain block, 15.9 mm high, a little narrower at the top.",
        "The white line only lies on the top face, 14.9 x 1.1 mm with round ends; the long sides are plain.",
        "The crossfader cap is the same piece turned by 90 degrees.",
    ],
    refs=[
        ("TOP", "three caps from above"),
        ("CORNER", "crossfader cap and right cap from the front corner"),
        ("FADR", "three caps on the render"),
        ("BONE", "front view in the hand"),
    ],
    build=[
        "Block from the two outlines.",
        "Round the long upper edges by 0.2 mm.",
        "White line into the top.",
        "It hangs 1.45 mm above the top face on fader_lever.",
    ],
    unknown=["whether it is hollow below"],
)
P.part(
    "fader_lever",
    "Metal lever of a fader, seen in its slot",
    "lever",
    dict(
        w=photo(1.2, "TOP", "bright strip in the slot, 1.0 wide", 0.4),
        d=photo(9.4, "TOP", "bright ends on both sides of the crossfader cap, x 59.9 to 69.4", 0.5),
        h=est(10.0, "from inside the slot up into the cap", 4),
    ),
    look=dict(type="lever"),
    material="steel, nickel plated",
    colour="#b7babd",
    finish="bright metal",
    detail=["Its ends show as small bright spots in the slot beside the cap."],
    refs=[("TOP", "bright ends beside all three caps"), ("KEYR", "maker render")],
    build=["Flat tongue, 9.4 mm along the slot.", "It carries the cap and moves with it."],
    unknown=["its height and lower end"],
)
for n, c, what in (("blue", "#19d3ff", "eight lower ones of each row"), ("orange", "#ffb53a", "two upper ones of each row")):
    P.part(
        f"meter_lamp_{n}",
        f"Level lamp, {n}",
        "led",
        dict(dia=top(2.43, "mean of 20 lamps", 0.06), h=est(2.0, "clear rod through the top plate", 0.8)),
        dims=dict(
            opening_dia=top(2.45, "no gap is visible round the lamp", 0.06),
            pitch=plan(5.5, "10 lamps, 49.50 mm from first to last", 0.05),
        ),
        profile=dict(
            what="clear rod, flush with the top face",
            c="photo",
            src="TOP",
            tol=0.06,
            solids=[dict(cyl=[2.43, 1.99], colour=c, glow=1.3)],
        ),
        look=dict(type="lamp"),
        light=dict(
            colour=c,
            where="the whole round face; "
            + what
            + ("; the very top one orange #ffbc38, the second yellow #fff24c" if n == "orange" else ""),
        ),
        material="clear or milky plastic",
        colour="#4a5058",
        finish="satin; pale grey when off (#545c67)",
        same_as="meter_lamp_blue" if n == "orange" else None,
        refs=[("TOP", "both rows"), ("MID", "rows close up"), ("OFF", "switched off"), ("FADR", "maker render")],
        build=["Round rod 2.43 mm, flush.", "Glows when lit, pale grey when off."],
    )
P.part(
    "display_glass",
    "Display window",
    "lens",
    dict(w=top(115.87, "glass", 0.06), d=top(21.86, "glass", 0.06)),
    dims=dict(
        opening_w=top(116.45, "pocket in the top face", 0.08),
        opening_d=top(22.4, "pocket in the top face", 0.08),
        opening_corner_r=top(2.5, "corners of the pocket", 0.4),
        corner_r=top(2.2, "corners of the glass", 0.3),
        gap_w=top(0.28, "dark gap round the glass", 0.06),
        thickness=est(1.2, "usual window; not visible", 0.5),
        sunk=hgt(0.0, "flush with the top face", 0.1),
    ),
    profile=dict(
        what="flat smoked window, its face on the level of the top face",
        c="photo",
        src="TOP+KEYS",
        tol=0.08,
        solids=[dict(inset=[[0, -1.2], [0, -0.08], [0.08, 0]], w=115.87, d=21.86, r=2.2, colour="#0c0d10", alpha=0.62)],
    ),
    look=dict(type="display", style="oled", accent="#e4f9fe"),
    material="smoked acrylic (est)",
    colour="#0c0d10",
    finish="gloss, reflects the room; nearly black when off",
    detail=[
        "One window over three separate small screens. When off the three screens show as slightly lighter grey fields (used unit).",
        "No frame and no print on it.",
    ],
    refs=[
        ("KEYS", "window close up, lit"),
        ("TOP", "plan"),
        ("USED", "switched off: three grey fields"),
        ("KEYR", "maker render"),
    ],
    build=["Rounded sheet, flush, with a dark gap of 0.28 mm.", "Three screens 1 mm below its face."],
    unknown=["thickness", "print on its back"],
)
PXL = 0.17  # one pixel, mm; the pixel field begins OFFX to the right of the dim window's left edge, level with its rear edge
OFFX = dict(left=0.5, middle=0.8, right=0.87)


def dots2(x, y):
    return [[x, y, x + 3, y + 3], [x + 4, y, x + 7, y + 3]]  # a pair of 3 x 3 px dots, one pixel apart


def seven(x, y, segs, w=16, h=23, t=5):  # a big digit of 5 px strokes
    m = y + h // 2 - 2
    S_ = dict(
        a=[x, y, x + w, y + t],
        g=[x, m, x + w, m + t],
        d=[x, y + h - t, x + w, y + h],
        f=[x, y, x + t, m + t],
        b=[x + w - t, y, x + w, m + t],
        e=[x, m, x + t, y + h],
        c=[x + w - t, m, x + w, y + h],
    )
    return [S_[k] for k in segs]


SPK = [[2, 49, 11, 54], [6, 47, 15, 56], [9, 44, 15, 60], [16, 48, 20, 55]]  # loudspeaker sign
PICT = dict(
    left=[[0, 0, 26, 25]]
    + SPK
    + seven(42, 40, "afgcd")
    + seven(60, 40, "abgcd")
    + [[x, 12, x + 2, 20] for x in (85, 97, 109, 121)]
    + [[x + 5, 12, x + 7, 20] for x in (97, 109)]
    + [q for x in (85, 97, 109, 121) for y in (23, 28, 33, 38) for q in dots2(x, y)]
    + [[x, 43, x + 7, 46] for x in (85, 97, 109)]
    + [q for x in (85, 97, 109) for y in (48, 53, 58) for q in dots2(x, y)]
    + [[120, 43, 128, 64]],
    middle=[[9, 11, 52, 18]]
    + [[x, y, x + 3, y + 3] for x in range(54, 91, 5) for y in (11, 15)]
    + [[93, 7, 97, 22]]
    + [[x, y, x + 3, y + 3] for x in range(99, 116, 5) for y in (11, 15)]
    + [[0, 29, 37, 64], [91, 29, 128, 64]]
    + [[x, 36 + abs(8 - (x // 4 % 16)) // 2, x + 1, 60] for x in range(42, 86, 2)],
    right=[[0, 1, 25, 25]]
    + SPK
    + seven(42, 41, "afgcd")
    + seven(60, 41, "abc")
    + [[81, y, 87, y + 8] for y in (20, 32, 45, 57)]
    + [[91, y, 113, y + 8] for y in (20, 32, 45, 57)]
    + [[x, yy, x + 3, yy + 3] for y in (20, 32, 45, 57) for x in (114, 119, 124) for yy in (y + 1, y + 5)],
)
SAYS = dict(
    left="white box with a dark headphone sign, loudspeaker sign, a big number (level), four columns of dots with the letters L, M, H, G over them: each column is the place of one knob, filled up to its value, with a line at the middle",
    middle="at the top the crossfader as a dotted line with a filled part and an upright handle; below two white boxes with the dark letters of the two channels, between them a small picture of the chosen filter: upright lines over a grid of dots",
    right="white box with a dark headphone sign, loudspeaker sign, a big number (level), four rows with the letters D, B, O, V and a bar each (stems mode), dots for the unlit rest",
)
for side in ("left", "middle", "right"):
    P.part(
        f"oled_{side}",
        f"OLED screen, 128 x 64 pixels ({side})",
        "display",
        dict(
            w=top(23.35, "dim grey window of the panel, the same on all three", 0.15),
            d=top(11.5, "dim grey window", 0.15),
            h=est(1.4, "usual glass panel", 0.4),
        ),
        dims=dict(
            pixel_field_w=top(21.76, "128 pixels", 0.1),
            pixel_field_d=top(10.88, "64 pixels", 0.1),
            pixel_pitch=top(0.17, "dot rows every 5 pixels are 0.85 mm apart; .1688, .1706 and .1697 on the three", 0.001),
            field_from_left=top(OFFX[side], "dim edge to the first pixel", 0.12),
            field_from_rear=top(0.0, "dim edge to the first pixel", 0.12),
            field_from_right=top(round(23.35 - 21.76 - OFFX[side], 2), "last pixel to the dim edge", 0.12),
            field_from_front=top(0.62, "last pixel to the dim edge", 0.12),
            pixels_x=top(128, "counted on the photo", 0),
            pixels_y=top(64, "counted on the photo", 0),
            module_w=photo(27.0, "USED", "grey field on the switched-off unit", 1.5),
            module_d=photo(15.0, "USED", "grey field on the switched-off unit", 1.5),
            below_window_face=hgt(1.0, "parallax of the lit pixels", 0.4),
        ),
        same_as="oled_left" if side != "left" else None,
        profile=dict(
            what="thin glass panel; its face is the picture",
            c="photo",
            src="TOP+KEYS",
            tol=0.15,
            solids=[dict(box=[23.35, 11.5, 1.4], colour="#0b1322", glow=0.25)]
            + [
                dict(
                    box=[round((x1 - x0) * PXL, 3), round((y1 - y0) * PXL, 3), 0.02],
                    at=[round(-11.675 + OFFX[side] + (x0 + x1) / 2 * PXL, 3), round(-5.75 + (y0 + y1) / 2 * PXL, 3), 1.4],
                    colour="#dff6ff",
                    glow=1.6,
                )
                for x0, y0, x1, y1 in PICT[side]
            ],
        ),
        look=dict(type="display", style="oled", picture_px=PICT[side], says=SAYS[side]),
        light=dict(colour="#e4f9fe", where="pixels blue-white on black, blue halo #2790d1"),
        material="glass",
        colour="#0a0c10",
        finish="gloss",
        detail=[
            "Picture on the photo: " + SAYS[side] + ".",
            "picture_px holds its lit blocks as [x0, y0, x1, y1] in pixels from the rear left corner. Letters and small signs in it are only told in words.",
        ],
        refs=[("KEYS", "three lit screens close up"), ("TOP", "plan, 20 px per mm"), ("COVER", "maker render")],
        build=["Panel under the window.", "Picture as a texture with 128 x 64 pixels."],
        unknown=["outer size of the panel", "maker of the panel"],
    )

# ---- sockets: heights from the wall outward; own y runs down ---------------------------------------------------------------------------
cav = lambda a, b, c=1.95: [[-a, -b], [a, -b], [a, b - c], [a - c, b], [-a + c, b], [-a, b - c]]
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=rear(11.06, "metal face", 0.1),
        hgt=rear(10.08, "metal face", 0.1),
        recess=rear(5.9, "shift between two solved photos", 0.5),
    ),
    dims=dict(
        hole_w=rear(12.4, "opening in the smoky wall", 0.1),
        hole_h=rear(11.2, "opening in the smoky wall", 0.1),
        mouth_w=rear(9.08, "opening in the metal face", 0.1),
        mouth_h=rear(8.27, "opening in the metal face", 0.1),
        mouth_chamfer=rear(1.95, "both lower corners are cut", 0.2),
        tongue_w=rear(5.55, "red tongue", 0.1),
        tongue_h=rear(3.07, "red tongue", 0.1),
        tongue_below_middle=rear(0.28, "red tongue", 0.1),
        body_l=low(21.0, "metal body reaches to y 29.2", 0.8),
    ),
    profile=dict(
        what="socket behind the wall; 0 = outer face of the smoky wall, minus = inward",
        c="photo",
        src="REAR+HIGHR+BOT",
        tol=0.15,
        solids=[
            dict(box=[11.06, 10.08, 14.9], r=0.4, at=[0, 0, -20.8], colour="#c2c5c8", metal=True),
            dict(xy=cav(4.54, 4.135), h=10, at=[0, 0, -14.8], cut=True),
            dict(xy=cav(4.5, 4.1), h=0.6, at=[0, 0, -14.8], colour="#7d1420"),
            dict(box=[5.55, 3.07, 7.6], at=[0, 0.28, -14.4], colour="#e8364c"),
        ]
        + [
            dict(box=[1.3, 0.5, 5.5], at=[x, y, -14.3], colour="#c9a14a", metal=True) for x in (-1.25, 1.25) for y in (-1.5, 2.06)
        ],
    ),
    look=dict(type="socket", style="usb_b red"),
    material="steel shell, red plastic inside",
    colour="#c2c5c8",
    finish="bright metal; the plastic is clear red",
    standard="usb-b-receptacle",
    detail=["It stands upside down: the two cut corners are below.", "Red tongue with two contacts above and two below."],
    refs=[("REAR", "face straight on"), ("REARC", "from slightly above"), ("HERO", "maker render")],
    build=[
        "Rounded opening in the smoky wall.",
        "Metal face 5.9 mm deeper, mouth with two cut corners below.",
        "Red tongue in it.",
    ],
    unknown=["its data plate and ears"],
)


def mini(id, name, refs, src, ztip, extra, **kw):
    P.part(
        id,
        name,
        "socket",
        dict(
            dia=photo(6.85, src, "black nose", 0.15),
            protrude=photo(ztip, src, "its face against the wall", 0.25),
            hole_dia=photo(3.65, src, "bore", 0.12),
        ),
        dims=dict(
            wall_hole_dia=photo(7.32, src, "opening in the smoky wall", 0.12),
            funnel_dia=photo(5.1, src, "where the funnel to the bore begins", 0.3),
            body_w=low(13.1, "black body behind the wall", 0.4),
            body_l=low(8.0, "black body behind the wall", 0.5),
        ),
        profile=dict(
            what="black nose with a funnel; 0 = outer face of the smoky wall",
            c="photo",
            src=src,
            tol=0.2,
            solids=[
                dict(rz=[[1.83, -7], [3.42, -7], [3.42, ztip - 0.15], [3.3, ztip], [2.55, ztip], [1.83, ztip - 0.6], [1.83, -7]]),
                dict(cyl=[3.6, 0.3], at=[0, 0, -7], colour="#050506"),
                dict(box=[13.1, 9.5, 8.0], at=[0, 1.0, -12.2], r=0.3),
            ]
            + extra,
        ),
        look=dict(type="socket", style="jack_3_5 black"),
        material="black plastic",
        colour="#15161a",
        finish="satin",
        standard="jack-3.5-panel",
        refs=refs,
        build=[
            "Round opening of 7.3 mm in the smoky wall.",
            "Black nose in it, flush, with a soft funnel to the 3.65 mm bore.",
            "Bright contact springs deep in the bore.",
        ],
        unknown=["height of the body behind the wall"],
        **kw,
    )


mini(
    "jack_out",
    "OUT, 3.5 mm mini jack",
    [("REAR", "face straight on"), ("REARC", "from slightly above"), ("HERO", "maker render")],
    "REAR",
    0.1,
    [dict(box=[0.7, 2.6, 1.2], at=[-0.9, 0, -4.5], colour="#c9ccd0", metal=True)],
    detail=["The word OUT is debossed below it.", "Two bright springs show in the bore."],
)
mini(
    "jack_phones",
    "Headphones, 3.5 mm mini jack",
    [("CORNER", "socket and its sign"), ("BONE", "front end in the hand"), ("HIGHF", "from the front and above")],
    "CORNER",
    0.3,
    [],
    detail=["A small headphone sign is debossed below it."],
)
for n, col in (("red", "#c4202a"), ("white", "#e8e8e4")):
    P.part(
        f"rca_{n}",
        f"RCA socket, {n}",
        "socket",
        dict(
            dia=rear(8.15, "metal barrel", 0.1),
            protrude=photo(6.85, "HIGHR+REAR", "the tip stands at y 1.5, still 1.3 mm inside the upper case", 0.3),
        ),
        dims=dict(
            wall_hole_dia=rear(9.95, "opening in the smoky wall", 0.1),
            insert_dia=rear(5.97, "coloured ring", 0.08),
            pin_hole_dia=rear(3.45, "dark hole", 0.08),
            pitch=rear(13.99, "middle to middle", 0.1),
            body_w=rear(9.8, "block behind the wall", 0.2),
            body_h=rear(11.6, "block behind the wall, z -19.9 to -31.5", 0.2),
            flange_t=low(3.3, "coloured flange, y 8.3 to 11.6", 0.4),
            body_l=low(10.7, "y 8.3 to 19", 0.6),
        ),
        profile=dict(
            what="barrel, coloured ring and the block behind the wall; 0 = outer face of the smoky wall",
            c="photo",
            src="REAR+HIGHR+BOT",
            tol=0.15,
            solids=[
                dict(
                    rz=[[1.725, -3], [2.98, -3], [2.98, 6.3], [2.75, 6.45], [1.95, 6.45], [1.725, 6.3], [1.725, -3]], colour=col
                ),
                dict(
                    rz=[[2.99, -1], [4.075, -1], [4.075, 6.5], [3.9, 6.85], [3.2, 6.85], [2.99, 6.6], [2.99, -1]],
                    colour="#d4d6d9",
                    metal=True,
                ),
                dict(cyl=[3.45, 0.4], at=[0, 0, -2.2], colour="#1a1b1d"),
                dict(box=[9.8, 11.6, 3.2], at=[0, -0.55, -3.3], colour=col),
                dict(box=[9.8, 11.6, 7.4], at=[0, -0.55, -10.7], colour="#d9dbdd"),
            ],
        ),
        look=dict(type="socket", style=f"rca_{n}"),
        material="nickel barrel, plastic ring",
        colour=col,
        same_as="rca_red" if n == "white" else None,
        finish="bright nickel",
        standard="rca-panel-jack",
        detail=[
            "Red ring = right channel (nearer to the middle), white ring = left channel (at the corner).",
            "The flange behind the smoky wall has the same colour as the ring and shows through it.",
            "Metal tabs show in the gap above and below the barrel.",
        ],
        refs=[
            ("REAR", "both sockets straight on"),
            ("REARC", "from slightly above"),
            ("HERO", "maker render"),
            ("BOT", "blocks behind the wall"),
        ],
        build=[
            "Round opening of 9.95 mm in the smoky wall.",
            "Nickel barrel 8.15 mm, 6.85 mm out of the wall.",
            "Coloured ring in it, dark hole in the middle.",
        ],
        unknown=["how it is fixed"],
    )

# ---- placement: case ---------------------------------------------------------------------------------------------------------------------
up = lambda v, how="from the top face down", tol=0.1: rear(z(v), how, tol)
P.place("upper_shell", "body", W / 2, D / 2, up(-17.9))
P.place("top_cover", "cover", W / 2, D / 2, H - 2.0, parent="body")
P.place(
    "lower_shell",
    "lower_case",
    rear(64.61, "middle of its two ends", 0.1),
    low(161.61, "middle of its two long sides", 0.15),
    FOOT,
    parent="body",
)
for n, x, y in FEET:
    P.place(
        "foot",
        f"foot_{n}",
        low(x, "middle of the rim on three photos", 0.15),
        low(y, "middle of the rim on three photos", 0.15),
        0,
        parent="lower_case",
    )
for i, (x, y) in enumerate(SCREWS):
    P.place(
        "case_screw",
        f"case_screw_{i + 1}",
        low(x, "head centre, both sides mirrored", 0.15),
        low(y, "head centre", 0.15),
        est(z(-15.0), "its head lies 0.9 mm below the screw rim", 0.6),
        parent="lower_case",
        face="bottom",
    )
P.place(
    "case_screw",
    "case_screw_middle",
    low(64.5, "well centre", 0.15),
    low(161.9, "well centre", 0.15),
    est(15.92, "on the floor of the well, whose depth can not be read", 5),
    parent="lower_case",
    face="bottom",
)
P.place(
    "type_label",
    "type_label",
    low(64.64, "middle of its edges", 0.15),
    low(55.69, "middle of its edges", 0.15),
    FOOT,
    parent="lower_case",
    face="bottom",
)
P.place(
    "number_sticker",
    "number_sticker",
    low(40.5, "middle of its edges", 0.15),
    low(42.45, "middle of its edges", 0.15),
    FOOT - 0.1,
    parent="type_label",
    face="bottom",
)
P.place(
    "id_sticker",
    "id_sticker",
    low(40.25, "middle of its edges", 0.15),
    low(57.1, "middle of its edges", 0.15),
    FOOT - 0.1,
    parent="type_label",
    face="bottom",
)
P.place(
    "main_board",
    "main_board",
    64.61,
    est(161.61, "centred in the case", 3),
    est(z(BZ), "the glare of the lamps lies 16.5 mm below the top face", 3),
    parent="body",
)
for i in range(6):
    P.place(
        "floor_lamp",
        f"floor_lamp_l{i + 1}",
        low(37.38, "middle of the glare, same row on both lit photos", 0.2),
        low(round(83.52 + 38.99 * i, 2), "pitch 38.99", 0.25),
        est(z(BZ), "on the lower face of the board", 3),
        parent="main_board",
        face="bottom",
    )
    P.place(
        "floor_lamp",
        f"floor_lamp_r{i + 1}",
        low(91.8, "middle of the glare, same row on both lit photos", 0.2),
        low(round(84.31 + 38.96 * i, 2), "pitch 38.96", 0.25),
        est(z(BZ), "on the lower face of the board", 3),
        parent="main_board",
        face="bottom",
    )

# ---- placement: controls (channel A left, channel B right; with the menu key they become C and D) --------------------------------------------
Y = dict(gain=64.60, hi=92.60, mid=120.60, low=148.60, fx=180.14, fx_on=209.35)
q = lambda x, y: (plan(x), plan(y))


def disc(id, x, y):
    P.place(
        "knob_disc" if id.split(".")[-1] in ("main", "hi", "mid", "low") else "knob_disc_round",
        id + ".disc",
        plan(x),
        plan(y),
        H - 1.65,
        parent=id,
    )


for ch, letter, x, xm, side in (("ch_a", "A", XL, 56.62, "left"), ("ch_b", "B", XR, 72.60, "right")):
    g = f"mixer.{ch}"
    for i, part, word, stem in (
        ("gain", "knob_s", "GAIN", "drums"),
        ("hi", "knob_m", "HI", "bass"),
        ("mid", "knob_m", "MID", "other"),
        ("low", "knob_m", "LOW", "vocals"),
    ):
        P.put(
            part,
            f"{g}.{i}",
            q(x, Y[i]),
            "mixer",
            f"{word}, channel {letter}",
            label=word,
            function=f"{word} of the channel; in stems mode the level of the {stem} stem",
            manual_ref="GAIN knobs" if i == "gain" else "EQ",
        )
        disc(f"{g}.{i}", x, Y[i])
    P.put(
        "knob_l",
        f"{g}.fx",
        q(x, Y["fx"]),
        "mixer",
        f"FX amount, channel {letter}",
        label="FX",
        function="one-knob mixer effect, neutral in the middle",
        manual_ref="FX knobs",
    )
    disc(f"{g}.fx", x, Y["fx"])
    P.put(
        "key_touch",
        f"{g}.fx_on",
        q(x, Y["fx_on"]),
        "mixer",
        f"FX on, channel {letter}",
        function="effect of this channel on or off",
        manual_ref="FX knobs",
    )
    dx = float(x) - XL
    mx = 19.62 if ch == "ch_a" else 109.60
    P.place("key_pair", f"{g}.mode_keys", plan(mx), plan(14.71), H, parent="cover")
    P.control_of(
        [f"{g}.mode_keys"],
        f"{g}.eq_mode",
        q(round(mx - 5.5, 2), 14.71),
        "mixer",
        f"EQ mode, channel {letter}",
        "button",
        w=11.0,
        d=12.0,
        h=2.17,
        corner_r=1.15,
        style="legend",
        cap_color="#26272b",
        light=CY if ch == "ch_a" else VIO,
        cap_icon="equaliser: three bars",
        hole=dict(w=22.7, d=12.7),
        function="the four knobs work as gain and EQ",
        manual_ref="EQ and Stems Mode",
    )
    P.control_of(
        [f"{g}.mode_keys"],
        f"{g}.stems_mode",
        q(round(mx + 5.5, 2), 14.71),
        "mixer",
        f"Stems mode, channel {letter}",
        "button",
        w=11.0,
        d=12.0,
        h=2.17,
        corner_r=1.15,
        style="legend",
        cap_color="#26272b",
        light=VIO if ch == "ch_a" else CY,
        cap_icon="stems: two stepped arrows",
        hole=dict(w=22.7, d=12.7),
        function="the four knobs become the levels of the four stems",
        manual_ref="EQ and Stems Mode",
    )
    P.put(
        "key_square",
        f"{g}.cue",
        q(xm, 224.16),
        "mixer",
        f"Headphone cue, channel {letter}",
        cap_icon="headphones",
        light=CY,
        function="sends the channel to the headphones",
        manual_ref="Headphone and Cue Control Area",
    )
    sx = 19.605 if ch == "ch_a" else 109.605
    cy = 262.80 if ch == "ch_a" else 261.68
    P.put(
        "fader_cap",
        f"{g}.fader",
        (top(sx, "slot centre", 0.06), top(cy, "where the cap stands on all photos of this unit", 0.1)),
        "mixer",
        f"Channel fader {letter}",
        slot=dict(x=sx, y0=238.60, y1=290.65, w=2.5, rim_w=2.79, rim_y0=238.45, rim_y1=290.80),
        travel=dict(y0=242.2, y1=287.0, note="cap centre at both ends, +-0.8; slot less the lever"),
        function="level of the channel",
        manual_ref="Volume Faders and Crossfader",
    )
    P.place(
        "fader_lever",
        f"{g}.fader_lever",
        top(sx, "slot centre", 0.1),
        top(cy, "with its cap", 0.2),
        est(z(-6.0), "inside the slot", 4),
        parent=f"{g}.fader",
    )
    lx = 51.88 if ch == "ch_a" else 77.36
    for i in range(10):
        P.place(
            "meter_lamp_orange" if i < 2 else "meter_lamp_blue",
            f"{g}.lamp_{i + 1}",
            plan(lx),
            plan(round(239.85 + 5.5 * i, 2)),
            H - 2.0,
            parent="cover",
        )
    P.control_of(
        [f"{g}.lamp_{i + 1}" for i in range(10)],
        f"{g}.meter",
        q(lx, 264.60),
        "mixer",
        f"Level meter, channel {letter}",
        "led_meter",
        w=2.43,
        d=51.93,
        leds=dict(
            count=10,
            pitch=5.5,
            y0=239.85,
            dia=2.43,
            colors=["#ffb53a", "#fff24c"] + ["#19d3ff"] * 8,
            lit=10,
            shape="round",
            off_color="#545c67",
        ),
        orientation="vertical",
        function="level before the fader; the lamps light from the front upward",
        manual_ref="Level Meters",
    )
P.put(
    "knob_m",
    "mixer.main",
    q(XM, 64.60),
    "mixer",
    "MAIN, output level",
    label="MAIN",
    function="level of the main output",
    manual_ref="MAIN knob",
)
disc("mixer.main", XM, 64.60)
P.put(
    "knob_s",
    "mixer.phones_mix",
    q(XM, 106.40),
    "mixer",
    "Headphone MIX",
    label="MIX",
    function="blend of cue (left) and main (right) in the headphones",
    manual_ref="Headphone and Cue Control Area",
)
disc("mixer.phones_mix", XM, 106.40)
P.put(
    "knob_s",
    "mixer.phones_vol",
    q(XM, 134.40),
    "mixer",
    "Headphone VOL",
    label="VOL",
    function="level of the headphones",
    manual_ref="Headphone and Cue Control Area",
)
disc("mixer.phones_vol", XM, 134.40)
P.put(
    "key_square",
    "mixer.menu",
    q(XM, 14.71),
    "mixer",
    "Menu key",
    cap_icon="menu: three bars",
    light=OR,
    function="switches the unit between channels A, B and C, D; with the filter key into MIDI mode",
    manual_ref="Controlling Decks C and D",
)
for n, x, y, c in (
    (1, 56.62, 172.16, "#ff2e57"),
    (2, 72.60, 172.16, "#03e590"),
    (3, 56.62, 188.15, "#666cff"),
    (4, 72.60, 188.15, "#ffe25a"),
):
    P.put(
        "key_square",
        f"mixer.fx_{n}",
        q(x, y),
        "mixer",
        f"Mixer effect {n}",
        cap_text=str(n),
        light=c,
        function=f"puts mixer effect {n} on the FX knobs",
        manual_ref="FX knobs",
    )
P.put(
    "key_wide",
    "mixer.filter",
    q(64.61, 204.16),
    "mixer",
    "Filter only",
    cap_icon="one thin line",
    light=YE,
    function="FX knobs work as filter only",
    manual_ref="FX knobs",
)
P.put(
    "fader_cap",
    "mixer.crossfader",
    (top(64.85, "where the cap stands on all photos of this unit", 0.1), top(304.60, "slot centre", 0.08)),
    "mixer",
    "Crossfader",
    cap=dict(
        w=top(7.5, "at its foot", 0.1),
        d=top(20.0, "at its foot", 0.12),
        h=CAPH,
        color="#1c1d20",
        finish="satin",
        line=True,
        line_color="#f1f3f5",
    ),
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=304.60, x0=41.36, x1=87.91, w=2.5, rim_w=2.9, rim_x0=41.22, rim_x1=88.05),
    travel=dict(x0=44.6, x1=84.6, note="cap centre at both ends, +-0.8; slot less the lever"),
    function="fades between the two channels",
    manual_ref="Volume Faders and Crossfader",
)
P.place(
    "fader_lever",
    "mixer.crossfader_lever",
    top(64.85, "with its cap", 0.2),
    top(304.60, "slot centre", 0.1),
    est(z(-6.0), "inside the slot", 4),
    rot=90,
    parent="mixer.crossfader",
)
OLED = [("left", 23.25, "channel A"), ("middle", 64.65, "main, crossfader and filter"), ("right", 105.90, "channel B")]
P.put(
    "display_glass",
    "mixer.display",
    (top(64.605, "glass", 0.05), top(35.49, "glass", 0.05)),
    "mixer",
    "Display window with three OLED screens",
    screen=dict(x=64.6, y=33.9, w=106.0, d=11.5),
    oleds=[
        dict(x=x, y=33.9, w=23.35, d=11.5, pixels_x0=round(x - 11.675 + OFFX[n], 2), pixels_y0=28.15, pixel=0.17, shows=t)
        for n, x, t in OLED
    ],
    light="#e4f9fe",
    function="levels, EQ or stem values, chosen mixer effect, main level",
)
for n, x, t in OLED:
    P.place(
        f"oled_{n}",
        f"mixer.display.{n}",
        top(x, "middle of the dim window", 0.1),
        top(33.9, "middle of the dim window", 0.12),
        hgt(z(-1.0) - 1.4, "its face lies 1.0 mm below the window face", 0.4),
        parent="mixer.display",
        note=f"shows {t}",
    )
# ---- placement: sockets -----------------------------------------------------------------------------------------------------------------------
sock = lambda x, v, src="REAR", tol=0.1: (photo(x, src, "centre", tol), photo(z(v), src, "centre, from the top face down", tol))
P.put(
    "usb_b",
    "rear.usb",
    sock(107.3, -25.4),
    "rear",
    "USB",
    face="rear",
    face_y=8.35,
    function="power and data",
    manual_ref="USB Connection",
)
P.put(
    "jack_out",
    "rear.out",
    sock(64.61, -26.4),
    "rear",
    "Main out, 3.5 mm",
    face="rear",
    face_y=8.35,
    label="OUT",
    manual_ref="OUTPUT Section",
)
P.put(
    "rca_red", "rear.out_r", sock(36.62, -26.55), "rear", "Main out, right", face="rear", face_y=8.35, manual_ref="OUTPUT Section"
)
P.put(
    "rca_white",
    "rear.out_l",
    sock(22.63, -26.55),
    "rear",
    "Main out, left",
    face="rear",
    face_y=8.35,
    manual_ref="OUTPUT Section",
)
P.put(
    "jack_phones",
    "front.phones",
    sock(64.65, -27.6, "CORNER", 0.3),
    "front",
    "Headphones",
    face="front",
    face_y=round(323.22 - 8.4, 2),
    manual_ref="PHONES Section",
)


# ---- printing: top ------------------------------------------------------------------------------------------------------------------------------
def say(t, x0, y0, x1, y1, src="TOP", **k):
    P.print(
        "printed_text",
        [x0, y0, x1, y1],
        src,
        text=t,
        size_mm=round(y1 - y0, 2),
        text_size=round((y1 - y0) / 0.716, 2),
        color=k.pop("color", WHITE),
        font=k.pop("font", "geometric sans with round stroke ends, medium; stroke 0.45 mm"),
        **k,
    )


for t, *b in (
    ("GAIN", 15.88, 77.58, 22.80, 79.70),
    ("MAIN", 60.75, 77.60, 68.20, 79.67),
    ("GAIN", 106.00, 77.60, 112.88, 79.67),
    ("HI", 18.07, 105.78, 20.70, 107.85),
    ("HI", 108.12, 105.75, 110.75, 107.80),
    ("MID", 16.82, 133.65, 22.05, 135.72),
    ("MID", 106.90, 133.62, 112.10, 135.68),
    ("LOW", 16.48, 161.78, 22.48, 163.90),
    ("LOW", 106.55, 161.75, 112.55, 163.85),
    ("MIX", 63.45, 119.42, 68.72, 121.55),
    ("VOL", 63.20, 147.45, 68.83, 149.58),
    ("FX", 17.80, 193.35, 21.10, 195.42),
    ("FX", 107.88, 193.32, 111.20, 195.38),
):
    say(t, *b)


def phones(x0, y0, x1, y1, stroke, pad_w, pad_y, **k):
    """headphone sign: a bow and two ear pads"""
    r = (x1 - x0 - stroke) / 2
    cx = (x0 + x1) / 2
    cy = y0 + stroke / 2 + r
    bow = (
        [[round(cx - r, 3), pad_y + 0.3]]
        + [
            [round(cx + r * math.sin(math.radians(a)), 3), round(cy - r * math.cos(math.radians(a)), 3)]
            for a in range(-90, 91, 10)
        ]
        + [[round(cx + r, 3), pad_y + 0.3]]
    )
    P.print("printed_path", [x0, y0, x1, y1], "TOP", points=bow, line_mm=stroke, note="bow of a headphone sign", **k)
    for a, b in ((x0, x0 + pad_w), (x1 - pad_w, x1)):
        P.print(
            "printed_box",
            [round(a, 2), pad_y, round(b, 2), y1],
            "TOP",
            corner_r=round(pad_w * 0.26, 2),
            note="ear pad of a headphone sign",
            **k,
        )


phones(60.28, 119.43, 62.39, 121.52, 0.4, 0.63, 120.62, color=WHITE)
phones(60.22, 147.45, 62.35, 149.56, 0.4, 0.63, 148.65, color=WHITE)
phones(54.64, 222.46, 58.51, 226.30, 0.56, 1.2, 224.57, color=CY, on="mixer.ch_a.cue")
phones(70.76, 222.46, 74.64, 226.30, 0.56, 1.2, 224.57, color=CY, on="mixer.ch_b.cue")
bar = lambda x0, y0, x1, y1, c, on, r=0.12, **k: P.print(
    "printed_box", [x0, y0, x1, y1], "TOP", corner_r=r, color=c, on=on, glow=True, **k
)
for x0, x1, y0 in ((10.73, 11.38, 14.55), (12.63, 13.28, 12.65), (14.53, 15.18, 13.60)):
    bar(x0, y0, x1, 17.10, CY, "mixer.ch_a.eq_mode")
for x0, x1, y0 in ((100.80, 101.42, 14.40), (102.70, 103.33, 12.50), (104.58, 105.22, 13.45)):
    bar(x0, y0, x1, 16.88, VIO, "mixer.ch_b.eq_mode")
STEP = (
    (0, 0.87, 0, 1.98),
    (0.86, 1.57, 0.40, 1.58),
    (1.56, 2.12, 0.72, 1.27),
    (2.11, 3.02, 0, 1.98),
    (3.01, 3.71, 0.40, 1.58),
    (3.70, 4.40, 0.72, 1.27),
)  # one stepped arrow out of six blocks
for on, c, x, ys in (
    ("mixer.ch_a.stems_mode", VIO, 23.63, (12.65, 15.00)),
    ("mixer.ch_b.stems_mode", CY, 113.75, (12.49, 14.84)),
):
    for y in ys:
        for a, b, e, f in STEP:
            bar(round(x + a, 2), round(y + e, 2), round(x + b, 2), round(y + f, 2), c, on, 0.06)
for y0, y1 in ((12.48, 13.14), (14.36, 15.04), (16.24, 16.94)):
    bar(62.34, y0, 66.77, y1, OR, "mixer.menu", 0.15)
for t, on, c, *b in (
    ("1", "mixer.fx_1", "#ff2e57", 55.85, 171.20, 56.86, 173.56),
    ("2", "mixer.fx_2", "#03e590", 71.82, 171.10, 73.43, 173.48),
    ("3", "mixer.fx_3", "#666cff", 55.89, 187.22, 57.46, 189.63),
    ("4", "mixer.fx_4", "#ffe25a", 71.77, 187.22, 73.56, 189.62),
):
    say(t, *b, color=c, on=on, glow=True)
bar(55.50, 203.97, 73.84, 204.75, YE, "mixer.filter", 0.2)
P.brand(
    [61.3, 237.0, 67.2, 292.2],
    "TOP",
    "product line and model name with the maker sign, white, one line that reads from the front edge to the rear",
)
# ---- printing: walls --------------------------------------------------------------------------------------------------------------------------------
P.brand([53.3, z(-15.95), 75.1, z(-3.07)], "REAR", "maker sign, white, on the upper case", face="rear")
P.brand([54.7, z(-14.9), 76.6, z(-2.95)], "CORNER", "model name in outline letters, white, on the upper case", face="front")
P.print(
    "printed_text",
    [61.96, z(-33.11), 67.31, z(-31.01)],
    "REAR",
    face="rear",
    text="OUT",
    size_mm=2.1,
    text_size=2.93,
    color="#30343a",
    relief="debossed into the smoky lower case, no paint",
    depth_mm=0.3,
    depth_tag="est",
    wall_y_mm=8.7,
)
fx = [63.55, z(-34.6), 66.1, z(-32.0)]
r_ = 0.95
P.print(
    "printed_path",
    fx,
    "CORNER",
    face="front",
    points=[[63.85, z(-33.6)]]
    + [
        [round(64.82 + r_ * math.sin(math.radians(a)), 3), round(z(-33.1) + r_ * math.cos(math.radians(a)), 3)]
        for a in range(-90, 91, 15)
    ]
    + [[65.78, z(-33.6)]],
    line_mm=0.38,
    color="#30343a",
    relief="debossed headphone sign on the smoky lower case, no paint",
    depth_mm=0.3,
    depth_tag="est",
    wall_y_mm=314.5,
)
for x in (63.95, 65.68):
    P.print(
        "printed_box",
        [round(x - 0.3, 2), z(-34.6), round(x + 0.3, 2), z(-33.5)],
        "CORNER",
        face="front",
        corner_r=0.15,
        color="#30343a",
        relief="debossed, ear pad of the same sign",
        wall_y_mm=314.5,
    )

# ---- printing: underside ---------------------------------------------------------------------------------------------------------------------------
# x as on the top: seen from below with the rear edge up, the words run from high x to low x. Read on BOT (21 px per mm, solved camera, edges to 0.05 mm).
bp = lambda kind, rect, what, **k: dict(kind=kind, rect=rect, what=what, src=k.pop("src", "BOT"), **k)
LW, DK = "#eceff2", "#17181c"


def lines(rows, x0, size, color=LW, **k):
    return [
        bp("printed_text", [a, b, c, d], "one line", text=t, size_mm=size, color=color, on="type_label", **k)
        for t, a, b, c, d in rows
    ]


U_ = lines(
    [
        ("Designed by NATIVE INSTRUMENTS", 66.83, 35.90, 109.40, 37.80),
        ("[Schlesische Str. 29-30, 10997 Berlin]", 66.92, 39.05, 109.42, 40.98),
        ("in Germany. Manufactured in China.", 66.95, 42.22, 109.40, 44.12),
    ],
    0,
    1.9,
    note="set to full width",
)
U_ += lines(
    [
        (t, x, round(47.12 + 1.946 * i, 2), 109.55, round(48.43 + 1.946 * i, 2))
        for i, (t, x) in enumerate(
            (
                ("This device complies with Part 15 of the FCC rules and", 67.0),
                ("CAN ICES-003(B) / NMB-3(B). Operation is subject to the", 67.0),
                ("following two conditions: (1) This device may not cause", 67.0),
                ("harmful interference, and (2) this device must accept any", 67.0),
                ("interference received, including interference that may", 67.0),
                ("cause undesired operation.", 89.1),
            )
        )
    ],
    0,
    1.31,
    note="set to full width, last line short",
)
U_ += [
    bp("brand_mark", [103.50, 66.88, 109.58, 70.28], "maker sign: leave blank"),
    bp("printed_fill", [99.70, 64.97, 100.03, 72.22], "thin upright line", color=LW, on="type_label"),
    bp("approval_mark", [89.03, 66.20, 95.78, 71.03], "CE"),
    bp("approval_mark", [77.22, 66.22, 84.22, 71.05], "FCC"),
    bp("approval_mark", [67.35, 65.97, 72.60, 71.25], "UKCA"),
    bp("approval_mark", [57.78, 64.80, 62.73, 69.80], "crossed-out bin"),
    bp("printed_fill", [58.15, 71.42, 62.40, 72.42], "bar under the bin", color=LW, on="type_label"),
    bp("approval_mark", [47.57, 64.38, 53.55, 70.12], "recycling man in a broken circle with three arrows"),
    bp(
        "printed_frame",
        [19.27, 64.90, 47.00, 71.53],
        "French recycling box: white frame 0.45 mm, round at its rear corner on the low-x side and at its front corner on the high-x side (r 2)",
        line_mm=0.45,
        corner_r=2.0,
        color=LW,
        on="type_label",
    ),
    bp(
        "printed_fill",
        [19.27, 65.0, 38.9, 71.5],
        "white right-hand field of the box; its left edge is an arrow head that points to x 37.4 at y 68.2",
        color=LW,
        on="type_label",
    ),
    bp(
        "printed_text",
        [43.6, 64.4, 45.98, 65.68],
        "dark letters in a white oval 2.6 x 1.4 mm on the upper frame line",
        text="FR",
        size_mm=0.85,
        color=DK,
    ),
]
U_ += lines(
    [
        ("Cet appareil", 38.90, 66.0, 45.70, 66.98),
        ("et ses", 42.52, 67.30, 45.70, 68.10),
        ("accessoires", 39.38, 68.25, 45.70, 69.20),
        ("se recyclent", 38.40, 69.45, 45.70, 70.35),
    ],
    0,
    0.95,
) + lines(
    [
        ("À DÉPOSER", 30.20, 65.50, 36.60, 66.40),
        ("EN MAGASIN", 29.67, 66.75, 37.07, 67.65),
        ("À DÉPOSER", 21.25, 65.50, 27.65, 66.42),
        ("EN DÉCHÈTERIE", 20.05, 66.75, 28.80, 67.65),
        ("OU", 28.60, 68.75, 30.32, 69.67),
    ],
    0,
    0.9,
    DK,
)
U_ += [
    bp("printed_icon", [31.80, 68.00, 34.98, 70.98], "small shop with an awning, dark lines", color=DK),
    bp("printed_icon", [23.05, 68.03, 25.80, 70.93], "a hand over three arrows, dark lines", color=DK),
] + lines([("Points de collecte sur www.quefairedemesdechets.fr", 19.25, 71.75, 52.42, 72.80)], 0, 1.0)
U_ += [
    bp(
        "printed_fill",
        [16.18, 75.18, 113.10, 78.70],
        "white strip along the front edge of the label",
        color="#f2f4f6",
        on="type_label",
    )
] + lines([("NI-29149", 101.25, 76.40, 109.67, 77.98), ("DO NOT OPEN THIS DEVICE", 51.45, 76.38, 77.15, 77.95)], 0, 1.57, DK)
U_ += [
    bp(
        "printed_fill",
        [18.02, 34.38, 63.02, 50.53],
        "white number sticker, corner radius 1.2",
        color="#f4f5f6",
        on="number_sticker",
    ),
    bp(
        "printed_text",
        [60.70, 37.95, 62.05, 45.50],
        "turned by 90 degrees: reads toward the front edge",
        text="HW SN",
        size_mm=1.33,
        rot=90,
        color=DK,
    ),
    bp("barcode", [20.80, 44.42, 60.02, 48.70], "about 95 upright bars: use plain neutral bars, no real number", color=DK),
    bp("number_zone", [18.88, 39.27, 20.30, 47.92], "a short number of this unit, turned the other way: leave it out"),
    bp("printed_fill", [17.77, 50.98, 62.80, 63.18], "second white sticker, corner radius 1.2", color="#f4f5f6", on="id_sticker"),
    bp(
        "printed_text",
        [59.45, 52.85, 60.73, 61.33],
        "turned by 90 degrees: reads toward the front edge",
        text="DEVICE ID",
        size_mm=1.25,
        rot=90,
        color=DK,
    ),
    bp("barcode", [23.03, 53.02, 58.70, 58.80], "upright bars: use plain neutral bars, no real number", color=DK),
    bp("number_zone", [20.18, 53.05, 21.77, 60.70], "a short number of this unit, turned the other way: leave it out"),
]
U_ += [
    bp(
        "brand_mark",
        [19.0, 97.0, 45.0, 307.0],
        "on the board, seen through the floor: big pale product word, letters 25.6 mm high, reads from the front to the rear",
        z_mm=z(BZ),
    ),
    bp("brand_mark", [85.0, 97.0, 111.0, 307.0], "the same word turned by 180 degrees", z_mm=z(BZ)),
]
P.extra["bottom_panel"] = dict(
    note="x from the left as seen from above, y from the rear edge, both as on the top: seen from below with the rear edge up the words run from high x to low x and stand upright. Places +- 0.15 mm (label), read with a solved camera at the level of the label",
    prints=U_,
)

# ---- words, checks, cameras ---------------------------------------------------------------------------------------------------------------------------
NOTE = {
    "HIGHF": ("from the front and above", -0.111),
    "HIGHR": ("from the rear and above", 0.102),
    "TURNL": ("turned left", -0.036),
    "TURNR": ("turned right", -0.055),
    "CORNER": ("front right corner, close", -0.108),
    "KEYS": ("display window and mode keys, close", -0.117),
    "MID": ("knobs, keys and caps, close", -0.344),
    "OFF": ("switched off, whole unit", -0.102),
    "REAR": ("rear end straight on", 0),
    "BOT": ("underside", -0.064),
    "BOTR": ("underside, red light", -0.062),
}
for (k, (n, k1)), f in zip(
    NOTE.items(), ("highf", "highr", "turnl", "turnr", "corner", "keys", "mid", "off", "rear", "bot", "botred")
):
    if os.path.exists(f"{P.raw}/work/cam-{f}.json"):
        P.camera_file(
            k,
            f"work/cam-{f}.json",
            "photo " + n,
            "Camera without lens distortion."
            + (
                f" The lens bends the picture a little: with k1 = {k1:+.3f} (radius in focal lengths) the letters fit to 0.03 to 0.06 mm."
                if k1
                else ""
            ),
        )
P.flat_file(
    "TOP",
    "work/flat.json",
    "Each control read at its own height through the solved camera of the photo (the camera stood only 0.72 m above the unit, so upper edges lean outward by up to 1 mm on the plain picture): keys by the edge of their top, knobs by the gap round the foot disc, faders by the slot, meters by the ten lamps. Mean 0.12 mm off, worst 0.39 mm (a knob ring seen on a quarter of its round only).",
)
P.gaps = [
    "Inside: no picture of an open unit was found (looked for: teardown, repair pages, FCC and UKCA papers, spare parts, the test reports of 2024 and 2025). What the packet has of the inside is what shows through the smoky floor.",
    "Material names: no source names the plastic of the case, the knobs or the keys. The look is measured, the names are the usual ones.",
    "Depths no picture shows: thickness of the top plate and of the display window, the part of the knob discs and lamps below the top face, the lower end of the fader levers, the depth of the round well in the middle of the underside.",
    "Outline and height of the circuit board: only its solder points, lamps and big pale letters show through the floor.",
    "The word marks TRAKTOR, Z1 and the maker sign are blank zones on purpose (top, front, rear, label, board). Numbers and barcodes on the two white stickers belong to one unit and are left out.",
    "No spare part of this unit is on sale anywhere that was found, so no maker part number of a single piece is known.",
    "Travel of the keys and turning range of the knobs: usual values, not measured.",
]
P.brief = dict(
    summary="A slim black stick, 129 mm wide and 323 mm long: a satin black upper case with rounded edges hangs over a set-back lower case of smoky clear plastic, so the unit seems to float on its own coloured light. On top a row of keys, one black glass window with three tiny screens, ten slim knobs and two larger ones, each with a gloss black fin that runs down its side and carries a white line, black square keys whose signs glow, two shallow dome keys with a thin light ring, two rows of ten round lamps, two channel faders and a crossfader with tall plain caps.",
    start_from="The sister Traktor X1 MK3 packet (native-instruments-traktor-x1-mk3): the same case, feet, screws, label, mode keys and middle knob. Older units of the maker have other knobs and keys: do not reuse them.",
    new_shapes=[
        "Knob with a fin: turned body with upright grooves, and a slab that runs from the middle of the top over the edge and down to the disc.",
        "Mode key pair: two keys with one soft valley between them.",
        "Dome key with a hair-thin light ring, its rim flush with the top face.",
        "Smoky clear tray with leaning walls, a screw rim, ribs and a round well; board, solder points and lamps show through.",
        "Three small screens under one flush smoked window.",
    ],
    order=[
        "lower case, feet, screws and label",
        "board and the twelve floor lamps",
        "upper case with all openings",
        "display window and screens",
        "discs, knobs, keys, dome keys, lamps",
        "fader levers and caps",
        "signs of the keys as light windows, letters on the top",
        "rear sockets and headphone socket",
        "floor light and its glow on the desk",
    ],
)
P.play = [
    "GAIN, one per channel: level of the channel before the equaliser.",
    "HI, MID and LOW: equaliser of the channel; neutral in the middle. In stems mode the four knobs of a channel (with GAIN) are the levels of drums, bass, other and vocals.",
    "Mode keys in the corners: the bars choose the equaliser, the stepped arrows choose stems.",
    "Menu key in the middle: switches the unit from channels A and B to C and D.",
    "MAIN: level of the outputs at the rear.",
    "MIX: blend of the cued channel (left) and the main signal (right) in the headphones. VOL: headphone level.",
    "Keys 1 to 4: choose the mixer effect of the FX knobs. The wide key: filter only.",
    "FX knobs: amount of the effect; neutral in the middle. The round keys with the light ring switch the effect of a channel on and off.",
    "Headphone keys: send a channel to the headphones.",
    "Lamps between the faders: level of each channel before its fader, from the front upward: blue, then yellow, then orange.",
    "Two channel faders and the crossfader.",
    "Display window: left and right screen show the channels, the middle one the chosen effect and the main level.",
    "Rear: USB to the computer (also power), main out as a 3.5 mm mini jack and as an RCA pair. Front: headphones, 3.5 mm.",
]
if __name__ == "__main__":
    OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    sys.exit(0 if P.write(OUT) else 1)
