"""Gemini G4V packet. Run:  /home/user/envs/measure/bin/python tools/packet.py   (needs the private raw folder; see sources.json)
Frame of every number: x from the left edge, y from the rear edge of the top cover, z above the desk. The body bottom is FOOT above the desk.
"""

import hashlib, json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "gemini-g4v"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
M, G = "manual/269122_m.pdf", "com_Gemini-G4V-4-Channel-Virtual-DJ-Controller000"
J = lambda n: f"djworx_gemini-g4v_{n}.jpg"
P.source(
    "TOP",
    M,
    page=3,
    title="Operations manual p.3: true-to-scale vector drawing of the G4V top (534.0 x 320.0 mm)",
    tag="drw",
    tol=0.2,
)
P.source("MFRONT", M, page=3, title="Operations manual p.3: front wall drawing", tag="drw", tol=0.4)
P.source("M2", M, page=2, title="Operations manual p.2: what every control is")
P.source(
    "SPEC",
    url="https://www.musikhaus-korn.de/en/gemini-g4v-4-kanal-dj-controller/pd/58155",
    title="Shop page with the maker data: 534 x 320 x 45 mm, 5.08 kg",
    kind="page",
)
P.source(
    "SPEC2",
    url="https://www.digitaldjtips.com/reviews/gemini-g4v/",
    title="Review with data: 320 x 533 x 45 mm, 5.1 kg, October 2013",
    kind="page",
)
P.source(
    "REVIEW",
    url="https://djworx.com/review-gemini-g4v-4-channel-dj-controller/",
    title="Review: all-steel body, 100 mm pitch faders, 60 mm line faders",
    kind="page",
)
P.source(
    "FRONT",
    G + "15.jpg",
    title="Real photo from the front, 2500 px (camera solved, 0.27 mm on marks left out)",
    tag="photo",
    tol=0.4,
)
P.source("END", G + "16.jpg", title="Real photo of the right end, 2500 px (camera solved, 0.66 mm)", tag="photo", tol=0.7)
P.source("HERO", G + "18.jpg", title="Three-quarter view, 2500 px, later print version (measure on HERO_S)", tag="photo", tol=0.5)
P.source(
    "HERO1",
    "futurecdn_3e966eea49cdceb832ae9629f5511c1e.jpg",
    title="Three-quarter view, 2400 px, first production print (measure on HERO1_S)",
    tag="photo",
    tol=0.5,
)
P.source(
    "HERO_S",
    G + "18.jpg",
    title="HERO with the lens bend taken out (0.47 mm on print, 0.35 mm on edges left out)",
    tag="photo",
    tol=0.5,
    note="made here from the picture at this address; how: see the note of its camera in references.json",
)
P.source(
    "HERO1_S",
    "futurecdn_3e966eea49cdceb832ae9629f5511c1e.jpg",
    title="HERO1 with the lens bend taken out (0.45 mm on print, 0.32 mm on edges left out)",
    tag="photo",
    tol=0.5,
    note="made here from the picture at this address; how: see the note of its camera in references.json",
)
P.source("FLAT", G + "14.jpg", title="Straight-on top, 2500 px, later print version", tag="photo", tol=0.6)
P.source("LOWFRONT", G + "19.jpg", title="Low front view, 2500 px")
P.source(
    "REARPRE",
    "digitaldjtips_G4V-back.jpg",
    title="Rear wall straight on, pre-production picture: feet, order of the sockets",
    tag="photo",
    tol=3,
)
P.source(
    "REARPRE2",
    "futurecdn_1230a2ca8a72f8eef91b39c3d0d792be.jpg",
    title="Rear wall and top from behind, pre-production picture",
    tag="photo",
    tol=3,
)
P.source("REARC", J(27), title="Review unit, rear corner at an angle")
P.source("REAR_L", J(24), title="Review unit, rear wall, XLR side (camera solved, 0.14 mm)", tag="photo", tol=0.8)
P.source("REAR_M", J(25), title="Review unit, rear wall, middle (camera solved, 0.36 mm)", tag="photo", tol=1.0)
P.source("REAR_R", J(26), title="Review unit, rear wall, power side (camera solved, 0.19 mm)", tag="photo", tol=0.8)
for k, n, t in (
    ("KEYS", 9, "transport keys, jog rim, front jack"),
    ("ASSIGN", 11, "crossfader assign keys"),
    ("PADS", 14, "pads, KEYLOCK key, tempo scale"),
    ("PADS2", 15, "pads, SLIP key"),
    ("PAR", 18, "PAR row and small keys straight on"),
    ("SHIFTKEY", 20, "SHIFT, SCRATCH, filter knob, mode key, top screw"),
    ("XF", 10, "crossfader cap, slot and scale"),
    ("KNOBS", 16, "EQ knobs, load keys, unlit LEDs"),
    ("MIXREAR", 17, "browse knob, BACK key, load keys"),
    ("MIXFRONT", 13, "filter knobs, headphone keys"),
    ("PRINT", 22, "print, headphone key, LED close up"),
    ("CORNER", 7, "front left corner, jog scoops"),
    ("JACK", 12, "MIC jack and front knobs"),
    ("FRONTR", 23, "front wall, right half"),
    ("VU", 8, "level meter lit, fader caps"),
):
    P.source(k, J(n), title=f"Review unit, close-up: {t}")
P.source("PADS3", G + "12.jpg", title="Dark close-up: pads and mode keys")
P.source("FADERS", G + "11.jpg", title="Dark close-up: level meter and faders")
P.source("SIDE8", G + "08.jpg", title="Dark photo of the right side: jog, DECK SEL key, tempo slider")

# ---- body ----------------------------------------------------------------------------------------------------------------
t = lambda v, how=None, tol=0.2: drw(v, "TOP", how, tol)
FOOT = photo(2.5, "REARPRE", "about 1.5 to 2 mm of the feet shows below the rear edge; they stand back from it", 1.2)
W, D = pub(534, "SPEC", "width; the vector drawing gives 534.0", 0.3), pub(
    320, "SPEC", "depth; the vector drawing gives 320.0", 0.3
)
HB = pub(
    45, "SPEC", "body without feet: on the solved front photo the skirt ends 0.2 mm above the zero of a 45 mm high body", 0.4
)
H = HB + FOOT
h, foot = float(H), float(FOOT)
DX = 343.94
REARW, ENDW = 2.8, 4.8  # how far the rear wall and the end walls stand back under the cover
P.identity = dict(
    brand="Gemini",
    model="G4V",
    maker="Gemini Sound Products (GCI Technologies)",
    category="controller",
    decks=4,
    mixer_channels=4,
    year_released=tp(2013, "SPEC2", "October 2013", 0),
    status="discontinued",
    naming='Show as "in the style of a 4-channel DJ controller"; never as the maker\'s product.',
    colours=["dark grey metallic steel with gloss black fields"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=photo(1.0, "END", "corners of the cover are nearly sharp", 0.6),
    published=dict(width_mm=W, depth_mm=D, height_mm=pub(45, "SPEC", "without feet and knobs"), weight_kg=pub(5.08, "SPEC")),
    measured=dict(
        body_height_without_feet_mm=HB,
        height_to_jog_top_mm=H + photo(14.1, "FRONT", "jog plate", 0.4),
        height_to_knob_top_mm=H + photo(20.3, "FRONT", "knob tops", 0.7),
        wall_print_note="all print of the rear wall and of the ends lies on the walls themselves: y 2.8 at the rear, x 4.8 and 529.2 at the ends; the Blender check of the kit draws it on the outer box, 2.8 and 4.8 mm too far out",
        listed_size_note="the list says 540 x 330 x 60 mm; the published size is 534 x 320 x 45 mm",
    ),
    feet=dict(
        count=4,
        dia_mm=20,
        centres_mm=[[56.5, 30], [477.5, 30], [56.5, 290], [477.5, 290]],
        note="rear pair seen in x on the pre-production rear picture; how far they stand from the edge and the front pair are estimates",
    ),
    engine=dict(
        body_color="#38383b",
        face_color="#454548",
        top_color="#4b4b4f",
        legend_color="#ececec",
        top_roughness=0.5,
        top_metalness=0.35,
    ),
)
P.materials = [
    dict(
        part="top cover with front skirt",
        material="bent sheet steel",
        finish="dark grey metallic paint with a fine grain, satin",
        color="#4b4b4f",
        src="FRONT",
    ),
    dict(
        part="fields under the mixer, PAR row, pads and transport keys",
        material="print",
        finish="gloss black",
        color="#101012",
        src="PAR",
    ),
    dict(part="body box", material="bent sheet steel", finish="the same dark grey metallic paint", color="#38383b", src="REAR_L"),
    dict(part="jog rim", material="plastic", finish="high-gloss black", color="#0b0b0c", src="KEYS"),
    dict(part="pads", material="silicone rubber", finish="matt, translucent white", color="#dfe3ea", src="END"),
]
P.specs = dict(
    power="DC 5 V 2.0 A adapter or USB, 480 mA",
    weight_kg=5.08,
    body="all steel",
    pitch_faders="100 mm",
    line_faders="60 mm track (52 mm slit)",
    software="Virtual DJ LE",
)
P.io = [
    dict(panel="rear", what="XLR balanced master out", count=2),
    dict(panel="rear", what="MASTER out, RCA pair", count=1),
    dict(panel="rear", what="BOOTH out, RCA pair", count=1),
    dict(panel="rear", what="INPUT AUX, RCA pair", count=1),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="DC IN 5 V 2.0 A", count=1),
    dict(panel="front", what="HEADPHONES, 6.35 mm", count=1),
    dict(panel="front", what="MIC, 6.35 mm", count=1),
]
P.check("width of the vector drawing at 1.14853 mm per point", 534.0, 534, "SPEC", 0.3)
P.check("depth of the same drawing at the scale found from the width", 320.0, 320, "SPEC", 0.3)
P.check("body height on the solved front photo", 44.8, 45, "SPEC", 1.0)
P.check("length of the end wall and cover on the solved end photo", 319.7, 320, "SPEC", 0.5)
P.check("tempo slit against the 100 mm fader (slit = travel plus lever)", 105.0, 100, "REVIEW", 8)

# ---- chassis pieces ------------------------------------------------------------------------------------------------------
SH = photo(1.2, "END", "edge of the sheet at the rear right corner", 0.3)
sh = float(SH)
BEND = 6.14
arc = lambda r, n=8: [
    (320 - 6.14 + r * math.sin(a), h - 6.14 + r * math.cos(a)) for a in [math.pi / 2 * i / n for i in range(n + 1)]
]
hole = lambda x, z, w, hh, deep: dict(box=[w, deep, hh], at=[x - 267, -157.6 + deep / 2 - 0.5, z - hh / 2], cut=True)
tube = lambda x, z, dia, deep: dict(cyl=[dia, deep], at=[x - 267, -157.6 - 0.5, z], axis=[0, 1, 0], cut=True)
RCUT = [
    tube(404.8, 21, 17.4, 14),
    tube(373.2, 21, 17.4, 14),
    hole(190.9, 13.9, 12.2, 11.2, 10),
    hole(141.2, 14.2, 9.5, 11.5, 11),
    hole(513.1, 17.5, 3.3, 7.0, 3),
    tube(113.0, 21.1, 13.2, 4),
]
P.part(
    "body_box",
    "Body box: rear wall, two end walls and bottom",
    "chassis",
    dict(w=W - ENDW * 2, d=photo(315.2, "END", "from the rear wall to the inside of the skirt", 0.8), h=HB - SH - 0.3),
    look=dict(type="chassis"),
    dims=dict(
        end_wall_inset=photo(ENDW, "FRONT+REAR_L", "each end wall under the cover", 0.5),
        rear_wall_inset=photo(REARW, "END", "the cover stands out over the rear wall", 0.4),
        edge_r=photo(1.0, "END", "folded sheet edges", 0.4),
        sheet=est(1.2, "as the cover", 0.3),
        gap_under_cover=photo(0.5, "END", "black joint between cover and end wall", 0.3),
        end_wall_plug=dict(
            y_mm=313.5,
            z_above_body_bottom_mm=8,
            dia_mm=4,
            note="small dark round plug or hole near the front lower corner of the end wall, seen on END",
        ),
    ),
    profile=dict(
        what="folded box with the holes of the rear wall; it is hollow in reality",
        c="photo",
        src="END+REAR_L+REAR_M+REAR_R",
        tol=0.8,
        solids=[dict(box=[524.4, 315.2, 43.5], r=1.0, bevel=1.0)] + RCUT,
    ),
    material="bent sheet steel",
    colour="#38383b",
    finish="dark grey metallic paint, fine grain",
    refs=[("END", "right end wall"), ("REAR_L", "rear wall and its corner"), ("REAR_R", "rear wall, left corner")],
    detail=[
        "The cover lies on it like a lid: it stands out 2.8 mm at the rear and 4.8 mm at both ends; a thin black joint shows between them."
    ],
    build=["Box with 1 mm rounded edges.", "Holes for the sockets come with each socket."],
    unknown=["underside: screws, vents and label were never pictured"],
)
P.part(
    "top_cover",
    "Top cover (flat part of the bent sheet)",
    "plate",
    dict(w=W, d=t(313.86, "line where the bend begins"), h=SH),
    look=dict(type="plate"),
    dims=dict(bend_radius_outer=photo(6.1, "END", "front edge", 0.6)),
    material="sheet steel",
    colour="#4b4b4f",
    finish="dark grey metallic paint, fine grain; black gloss fields printed on it",
    refs=[("TOP", "outline, bend line and every opening"), ("FRONT", "colour and gloss"), ("END", "thickness")],
    detail=["One sheet with the front skirt: model both without a seam."],
    build=["Plate with one opening for each control.", "Join it to the front skirt."],
)
P.part(
    "front_skirt",
    "Front skirt (the same sheet, bent down)",
    "panel",
    dict(w=W, d=t(6.14, "from the bend line to the front"), h=H - FOOT),
    look=dict(type="plate"),
    material="sheet steel",
    colour="#454548",
    finish="as the cover",
    profile=dict(
        what="bent sheet seen from its end",
        c="photo",
        src="END",
        tol=0.6,
        solids=[
            dict(
                side=[(y - 316.93, z - foot) for y, z in arc(BEND) + [(320, foot), (320 - sh, foot)] + arc(BEND - sh)[::-1]],
                w=534,
            )
        ],
    ),
    refs=[("END", "bend and skirt from the side"), ("FRONT", "front wall"), ("KEYS", "bend with its highlight")],
    build=["Sweep the bent section along the full width."],
    detail=["Runs over the full width and covers the front ends of the end walls."],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=photo(20, "REARPRE", "17 to 19 mm visible", 4), h=FOOT),
    look=dict(type="foot"),
    material="rubber (est)",
    colour="#0d0d0d",
    finish="matt",
    refs=[("REARPRE", "two feet below the rear edge"), ("REARPRE2", "the same pair on the uncut picture")],
    build=["Low round disc with a softly rounded lower edge."],
    unknown=["true height, how it is fixed"],
)


def screw(id, name, dia, refs, colour, detail, base=0.0, rise=0.5):
    r = dia / 2
    P.part(
        id,
        name,
        "screw",
        dict(dia=photo(dia, refs[0][0], "head", 0.5), h=est(rise, "flat to low head", 0.4)),
        look=dict(type="screw"),
        material="steel",
        colour=colour,
        finish="metal",
        refs=refs,
        detail=detail,
        profile=dict(
            what="head with a cross recess",
            c="photo",
            src=refs[0][0],
            tol=0.4,
            solids=[
                dict(rz=[[0, base], [r, base], [r, base + rise * 0.4], [r * 0.8, base + rise], [0, base + rise]]),
                dict(box=[r * 1.15, r * 0.3, 3], r=0.1, at=[0, 0, base + rise * 0.1], cut=True),
                dict(box=[r * 0.3, r * 1.15, 3], r=0.1, at=[0, 0, base + rise * 0.1], cut=True),
            ],
        ),
        build=["Head flush to half a millimetre proud, cross recess turned at random."],
    )


screw(
    "screw_top",
    "Top cover screw, countersunk",
    6.0,
    [
        ("SHIFTKEY", "screw beside the SCRATCH key"),
        ("REAR_L", "three screws along the rear edge"),
        ("XF", "screw at the end of the crossfader"),
    ],
    "#2a2a2c",
    ["Dark, with bright worn rings; sits in a round dimple."],
    0.0,
    0.3,
)
screw(
    "screw_wall",
    "Wall screw (front and ends)",
    5.5,
    [("FRONT", "eight screws on the front"), ("END", "five screws on the right end"), ("CORNER", "two screws close up")],
    "#1c1c1e",
    ["Black, low head with a cross recess."],
    0.0,
    0.6,
)
screw(
    "screw_rear",
    "Socket screw, pan head",
    5.2,
    [("REAR_L", "screws beside the XLR sockets"), ("REAR_M", "screws above the RCA pairs")],
    "#141415",
    ["Black pan head."],
    0.0,
    2.0,
)

# ---- knobs, caps ---------------------------------------------------------------------------------------------------------
fl = photo(0.7, "KNOBS", "depth of a flute", 0.3)
KN = [[0, 1.6], [7.65, 1.6], [7.65, 5.0], [7.3, 5.5], [7.0, 5.7], [6.9, 6.5], [6.25, 19.4], [6.0, 20.0], [5.5, 20.3], [0, 20.3]]


def flutes(n, r0, r1, z0, z1, wide, first=0.0):  # round grooves that follow the lean of the side
    out = []
    for i in range(n):
        a = math.radians(first + 360 / n * i)
        lean = (r0 - r1) / (z1 - z0)
        q = math.hypot(1, lean)
        out.append(
            dict(
                cyl=[wide, (z1 - z0) + 3],
                at=[r0 * math.sin(a), -r0 * math.cos(a), z0],
                axis=[-lean * math.sin(a) / q, lean * math.cos(a) / q, 1 / q],
                cut=True,
            )
        )
    return out


P.part(
    "knob",
    "Rotary knob",
    "knob",
    dict(
        dia=photo(15.3, "FRONT", "skirt; the drawing has 15.0", 0.3),
        h=photo(20.3, "FRONT+END", "top above the panel; the knobs are pressed on unevenly", 0.7),
        top_dia=photo(12.0, "FRONT", "flat top", 0.4),
    ),
    look=dict(type="knob", style="pointer fluted", cap_color="#1a1a1b", body_color="#101011", ribs=12),
    dims=dict(
        skirt_h=photo(3.9, "FRONT", "from 1.6 to 5.5 mm above the panel", 0.4),
        underside_above_panel=photo(1.6, "END", "washer shows below", 0.4),
        body_dia_at_foot=photo(14, "FRONT", "at 5.7 mm", 0.4),
        pointer_w=t(1.0, "drawn line", 0.2),
        pointer_len=t(6.6, "from the rim to near the centre", 0.5),
        flute_count=t(12, "counted", 0),
        flute_depth=fl,
    ),
    profile=dict(
        what="turned body with 12 flutes and a white line on the top that runs down the side",
        c="photo",
        src="FRONT",
        tol=0.5,
        solids=[dict(rz=KN)]
        + flutes(12, 7.35, 6.7, 6.6, 20.0, 1.9, 15)
        + [
            dict(box=[1.0, 6.2, 0.25], at=[0, -3.0, 20.15], colour="#f4f4f4"),
            dict(box=[1.0, 0.3, 13.0], at=[0, -6.72, 6.8], axis=[0, 0.05, 1], colour="#f4f4f4"),
        ],
    ),
    material="plastic",
    colour="#101011",
    finish="satin black, white pointer",
    detail=[
        "12 round flutes start above a smooth skirt ring.",
        "The white line crosses the top from near the centre and goes down the side in one flute to the skirt.",
        "Some knobs of the pictured units sit up to 1.5 mm higher than others; the PAR row of the FRONT photo is pressed down to 19.2 mm.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=t(300, "end marks", 3)),
    mount="push fit on a 6 mm shaft (est)",
    refs=[("FRONT", "side profile"), ("KNOBS", "flutes and pointer close up"), ("PAR", "from above"), ("TOP", "plan")],
    build=["Revolve the profile.", "Cut 12 round flutes.", "Inlay the white line."],
    unknown=["shaft bore"],
)
P.part(
    "knob_washer",
    "Bare metal washer and nut under a knob",
    "ring",
    dict(dia=photo(13.6, "END", "bright ring under the PAR knob", 0.8), h=photo(1.3, "END", "bright ring", 0.4)),
    look=dict(type="ring"),
    material="plated steel",
    colour="#b9bbbe",
    finish="bright metal",
    refs=[("END", "under the PAR 2 knob"), ("REAR_L", "under all four PAR knobs")],
    profile=dict(
        what="washer with a smaller nut on it",
        c="photo",
        src="END",
        tol=0.5,
        solids=[
            dict(cyl=[13.6, 0.7], bevel=0.15, metal=True, colour="#b9bbbe"),
            dict(cyl=[10.4, 1.4], bevel=0.2, metal=True, colour="#a9abae"),
        ],
    ),
    build=["Thin washer, nut on top; both show as a bright line under the knob."],
)
P.part(
    "knob_filter",
    "Filter knob",
    "knob",
    dict(
        dia=t(19.45, "outer circle; 19.2 on the front photo", 0.3),
        h=photo(16.7, "FRONT", "top above the panel", 0.5),
        top_dia=photo(15.2, "FRONT", "flat top inside the bevel", 0.5),
    ),
    look=dict(type="knob", style="pointer wide", cap_color="#1c1c1d", body_color="#111112"),
    dims=dict(
        pointer_w=photo(1.5, "MIXFRONT", "short white mark at the rear edge of the flat top", 0.3),
        pointer_len=photo(1.6, "FRONT", "short white mark at the rear edge of the flat top", 0.4),
        groove_count=t(12, "counted", 0),
    ),
    profile=dict(
        what="wide drum with 12 narrow grooves",
        c="photo",
        src="FRONT",
        tol=0.5,
        solids=[dict(rz=[[0, 1.2], [9.6, 1.2], [9.7, 2.0], [9.55, 14.4], [9.3, 15.3], [7.6, 16.7], [0, 16.7]])]
        + flutes(12, 9.85, 9.7, 3.0, 13.5, 0.9, 0)
        + [dict(box=[1.5, 1.6, 0.2], at=[0, -6.9, 16.6], colour="#f4f4f4")],
    ),
    material="plastic",
    colour="#111112",
    finish="satin black, matt top",
    detail=[
        "Only a short white mark at the rear edge of the flat top, no long line.",
        "Narrow vertical grooves every 30 degrees.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=t(300, "arc ends", 3), detent="centre (est)"),
    refs=[
        ("SHIFTKEY", "close up from the side"),
        ("MIXFRONT", "four filter knobs from the front"),
        ("FRONT", "side profile"),
        ("TOP", "plan"),
    ],
    build=["Revolve the profile.", "Cut 12 narrow grooves.", "White mark at the edge of the top."],
    unknown=["depth of the grooves"],
)
P.part(
    "knob_browse",
    "Browse encoder knob",
    "encoder",
    dict(
        dia=t(20.0, "outer circle; 19.5 on the photo", 0.4),
        h=photo(19.0, "END", "top above the panel", 0.8),
        top_dia=photo(16.0, "END", "flat top", 0.6),
    ),
    look=dict(type="encoder", style="encoder wide", cap_color="#1c1c1d"),
    profile=dict(
        what="wide drum without a mark on a bare metal encoder neck",
        c="photo",
        src="END",
        tol=0.8,
        solids=[
            dict(cyl=[7.0, 3.4], metal=True, colour="#b9bbbe"),
            dict(rz=[[0, 3.0], [9.6, 3.0], [9.75, 3.8], [9.6, 16.6], [9.3, 17.6], [8.0, 19.0], [0, 19.0]]),
        ],
    ),
    material="plastic",
    colour="#121213",
    finish="satin black, no mark",
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.5, "usual for an encoder", 0.4)),
    refs=[("MIXREAR", "from above"), ("END", "side view with the metal neck"), ("KNOBS", "behind the EQ knobs"), ("TOP", "plan")],
    build=["Revolve the profile, metal neck below it."],
    unknown=["detents per turn", "whether it can be pressed"],
)
WIDE, NARROW = [[-9.9, 1.1], [-8.9, 19.4], [-8.4, 20.1], [8.4, 20.1], [8.9, 19.4], [9.9, 1.1]], [
    [-5.2, 1.1],
    [-3.85, 18.9],
    [-3.4, 19.2],
    [-0.6, 20.1],
    [0.6, 20.1],
    [3.4, 19.2],
    [3.85, 18.9],
    [5.2, 1.1],
]
WH = "#f2f2f2"


def cap_solids():
    side = [dict(box=[0.3, 1.0, 17.0], at=[s * 9.72, 0, 2.7], axis=[-s * 0.0545, 0, 0.9985], colour=WH) for s in (-1, 1)]
    return (
        [
            dict(pts=WIDE, d=12, within=dict(side=NARROW, w=24), round=0.35),
            dict(box=[17.2, 1.0, 0.25], at=[0, 0, 19.95], colour=WH),
        ]
        + side
        + [dict(box=[1.6, 4.8, 3.2], at=[0, 0, -1.9], colour="#1a1a1b")]
    )


def cap(id, name, typ, travel, refs, **k):
    P.part(
        id,
        name,
        "fader_cap",
        dict(
            cap=dict(
                w=photo(19.8, "FRONT", "long side at the foot; the drawing has 20.0", 0.3),
                d=photo(10.4, "END", "at the foot; 7.7 at the top; the drawing has 10.0", 0.4),
                h=photo(20.1, "END+FRONT", "ridge above the panel", 0.5),
                color="#141415",
                finish="satin",
                line=True,
                line_color=WH,
            )
        ),
        look=dict(type=typ),
        dims=dict(
            base_above_panel=photo(1.1, "END", "gap under the cap", 0.3),
            top_w=photo(17.8, "FRONT", "long side at the top", 0.3),
            top_d=photo(7.7, "END", "shoulders", 0.3),
            ridge_rise=photo(1.0, "END", "ridge above the shoulders", 0.3),
            line_w=photo(1.0, "FRONT", "white line", 0.2),
            stem_w=photo(4.8, "FRONT", "lever below the cap", 0.5),
        ),
        profile=dict(
            what="cap leaning in on all sides, low ridge along the long side with a white line that runs down both ends",
            c="photo",
            src="FRONT+END",
            tol=0.5,
            solids=cap_solids(),
        ),
        material="plastic",
        colour="#141415",
        finish="satin black, white line",
        motion=dict(kind="slide", travel_mm=travel),
        refs=refs,
        detail=[
            "The white line goes over the ridge and down both short ends to 1.6 mm above the lower edge.",
            "Both long sides of the top are slightly hollowed in the middle.",
        ],
        build=["Common body of the two outlines.", "White line over the ridge and both ends."],
        unknown=["depth of the shallow hollow in the top"],
        **k,
    )


cap(
    "cap_channel",
    "Channel fader cap",
    "channel_fader",
    drw(44, "TOP", "scale from 0 to 10; the maker calls it a 60 mm fader", 1),
    [
        ("VU", "four caps from the front"),
        ("HERO", "cap close to the camera"),
        ("END", "short side"),
        ("FRONT", "long side"),
        ("TOP", "plan"),
    ],
)
cap(
    "cap_tempo",
    "Tempo slider cap",
    "pitch_fader",
    tp(100, "REVIEW", "100 mm pitch faders", 5),
    [
        ("PADS", "cap beside the KEYLOCK key"),
        ("END", "short side"),
        ("HERO", "at the right end"),
        ("TOP", "plan of the slit and scale"),
    ],
)
cap(
    "cap_cross",
    "Crossfader cap",
    "crossfader",
    drw(48, "TOP", "scale from end to end", 1),
    [("XF", "cap, slit and scale close up"), ("FRONT", "seen on its short side"), ("LOWFRONT", "short side"), ("TOP", "plan")],
)

# ---- keys ----------------------------------------------------------------------------------------------------------------
K = lambda v, src="END", how="top edge matched on the solved photo", tol=0.4: photo(v, src, how, tol)
PRESS = dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch under the key", 0.3))
GREEN, ICE = "#1fe08a", "#7fd9ff"


def key(
    id,
    name,
    w,
    d,
    hgt,
    solids,
    colour,
    finish,
    refs,
    light=None,
    where=None,
    look=None,
    kind="button",
    material="plastic",
    detail=(),
    build=(),
    dims=None,
    r=0.8,
    unknown=(),
):
    P.part(
        id,
        name,
        kind,
        dict(w=w, d=d, h=hgt, corner_r=t(r, "drawn corner", 0.3)),
        look=dict(dict(type="button", style="framed"), **(look or {}), **({"light": light} if light else {})),
        dims=dict(dict(opening_w=w + 1.0, opening_d=d + 1.0), **(dims or {})),
        profile=dict(what="key with its lit parts as separate bodies", c="photo", src=refs[0][0], tol=0.4, solids=solids),
        material=material,
        colour=colour,
        finish=finish,
        light=dict(colour=light, where=where) if light else None,
        motion=PRESS,
        refs=refs,
        detail=list(detail),
        build=list(build) or ["Rounded box with a small top bevel.", "Lit field let into the top."],
        unknown=list(unknown),
    )


blk = lambda w, d, top, b=0.35, r=0.8, c="#151516": dict(inset=[[0, -1.5], [0, top - b], [b, top]], w=w, d=d, r=r, colour=c)
key(
    "key_window",
    "Small key with a lit window (KEYLOCK, BANK, SLIP, FX, SHIFT, SCRATCH, DECK SEL)",
    photo(15.0, "PAR+FRONT", "black frame at the panel; the drawing has only 13.8", 0.5),
    photo(10.8, "PAR+FRONT", "black frame at the panel; the drawing has only 9.6", 0.5),
    K(2.3),
    [
        dict(inset=[[0, -1.5], [0, 0.4], [0.35, 1.95], [0.7, 2.3]], w=15.0, d=10.8, r=0.9, colour="#151516"),
        dict(box=[11.9, 8.0, 0.3], r=0.9, at=[0, 0, 2.06], colour="#a9c7bb", glow=0.6),
    ],
    "#151516",
    "satin black frame, frosted window",
    [
        ("PAR", "four keys straight on"),
        ("PADS2", "SLIP key close up"),
        ("SHIFTKEY", "two keys at an angle"),
        ("END", "height"),
        ("TOP", "outline"),
    ],
    GREEN,
    "the frosted window",
    dims=dict(
        window_w=photo(11.9, "FRONT+HERO+HERO1", "mean of three solved pictures", 0.3),
        window_d=photo(8.0, "FRONT+HERO+HERO1", "mean of three solved pictures", 0.3),
    ),
    material="black plastic frame, frosted translucent window",
    detail=[
        "Unlit the window is a pale green-grey (#a9c7bb) on KEYLOCK, SLIP, FX ON/OFF and SCRATCH, and a pale blue-grey (#a3a7b3) on BANK and SHIFT.",
        "Lit: green.",
    ],
)


def framed(w, d, top, fw, fd, line, step=0.45, ins="#141416"):  # black key, lit frame, dark insert
    return [
        dict(inset=[[0, -1.5], [0, 0.4], [step * 0.5, top - 0.3], [step, top]], w=w, d=d, r=0.9, colour="#151516"),
        dict(box=[fw, fd, 0.2], r=0.7, at=[0, 0, top - 0.16], colour="#8fc9b0", glow=0.8),
        dict(box=[fw - 2 * line, fd - 2 * line, 0.22], r=0.5, at=[0, 0, top - 0.15], colour=ins),
    ]


FR = ["Unlit the frame and the figure are a pale blue-grey (#8b93a3).", "Lit: green frame and figure."]
key(
    "key_frame",
    "Small key with a lit frame (load, headphone cue, crossfader assign)",
    photo(15.0, "FRONT", "black body at the panel; the drawing shows only the lit frame, 13.74 x 9.61", 0.5),
    photo(10.9, "FRONT", "black body at the panel", 0.5),
    K(2.0),
    framed(15.0, 10.9, 2.0, 13.4, 9.5, 0.85, 0.65),
    "#141416",
    "dark insert, translucent frame, satin",
    [
        ("ASSIGN", "four keys close up"),
        ("MIXREAR", "load keys"),
        ("PRINT", "headphone key close up"),
        ("HERO", "lit"),
        ("TOP", "outline"),
    ],
    GREEN,
    "frame and figure",
    detail=FR,
    dims=dict(
        lit_frame_w=photo(0.85, "ASSIGN+HERO", "width of the lit line", 0.25), lit_frame_outer=[13.4, 9.5], insert=[11.7, 7.8]
    ),
)
key(
    "key_back",
    "BACK key",
    photo(15.0, "MIXREAR", "as wide as the load keys", 0.6),
    photo(10.9, "MIXREAR", "as deep as the load keys", 0.6),
    K(2.0, "MIXREAR", "as high as the load keys", 0.5),
    [dict(inset=[[0, -1.5], [0, 0.4], [0.3, 1.7], [0.65, 2.0]], w=15.0, d=10.9, r=0.9, colour="#141416")],
    "#141416",
    "satin black, unlit",
    [("MIXREAR", "key below the browse knob"), ("TOP", "outline")],
    look=dict(style="rubber", cap_color="#141416"),
)
key(
    "key_transport",
    "Transport key (CUE, CUP, PLAY/PAUSE, SYNC)",
    t(22.0, "outline"),
    t(12.0, "outline"),
    K(1.7, "FRONT", "height sweep 1.4 / 2.0 / 2.6 on the solved photo"),
    framed(22, 12, 1.7, 20.2, 10.2, 0.9, 0.6),
    "#141416",
    "dark satin insert with fine lettering, translucent frame",
    [
        ("KEYS", "four keys unlit, close up"),
        ("FRONT", "places: pitch 37.9 mm on both decks"),
        ("CORNER", "four keys lit"),
        ("HERO", "lit green"),
        ("FRONT", "seen from the front"),
        ("TOP", "outline"),
    ],
    GREEN,
    "frame and lettering",
    look=dict(style="framed transport"),
    detail=FR,
)
key(
    "key_mode",
    "Pad mode key",
    t(25.0, "outline"),
    t(8.0, "outline"),
    K(3.0),
    [
        dict(inset=[[0, -1.5], [0, 2.7], [0.3, 3.0]], w=25, d=8, r=0.8, colour="#a8c0c8", glow=0.5, alpha=0.95),
        dict(box=[23, 6, 0.3], r=0.2, at=[0, 0, 2.78], colour="#17171a"),
    ],
    "#a8c0c8",
    "glassy translucent body with a dark plate let into the top",
    [
        ("SHIFTKEY", "HOT CUE key at an angle"),
        ("END", "side view, height"),
        ("PADS3", "four keys lit"),
        ("FLAT", "from above"),
        ("TOP", "outline"),
    ],
    GREEN,
    "body and lettering",
    material="translucent plastic",
    detail=[
        "Body glows green when its mode is on, else pale blue-white.",
        "The dark plate is 23 x 6 mm and sits flush or a hair lower than the rim.",
    ],
    dims=dict(plate_w=t(23, "inner plate"), plate_d=t(6, "inner plate")),
)
key(
    "pad",
    "Performance pad",
    t(25.0, "outline"),
    t(25.0, "outline"),
    K(3.0, "HERO_S+END", "height sweep 2.4 / 3.0 / 3.6 on the straightened picture", 0.4),
    [dict(inset=[[0, -1.5], [0, 2.3], [0.25, 2.8], [0.8, 3.0]], w=25, d=25, r=1.3, colour="#dfe3ea", glow=0.5)],
    "#dfe3ea",
    "soft matt white rubber, lit through",
    [
        ("PADS", "pads lit, close up"),
        ("PADS2", "pads lit, close up"),
        ("END", "unlit, side view"),
        ("FLAT", "from above"),
        ("TOP", "outline"),
    ],
    ICE,
    "the whole pad",
    kind="pad",
    material="translucent silicone rubber",
    look=dict(type="performance_pad", style="pad_rgb", photo_color="#dfe3ea"),
    r=1.0,
    detail=[
        "Unlit white, lit ice blue to violet white.",
        "Some corners are cut by a small 1.5 mm flat; the drawing shows square corners.",
    ],
    unknown=["which corners carry the small flat on every pad"],
)

# ---- jog -----------------------------------------------------------------------------------------------------------------
RIM = [
    [70.2, 1.2],
    [73.0, 1.2],
    [74.8, 2.6],
    [75.9, 4.2],
    [76.2, 5.5],
    [75.6, 6.3],
    [74.8, 7.2],
    [71.6, 12.4],
    [70.9, 13.2],
    [70.2, 13.5],
    [70.2, 12.5],
    [60, 12.5],
    [60, 1.2],
    [70.2, 1.2],
]


def scoops(n=10, first=13.0, wide=23.0):
    out = []
    for i in range(n):
        a = math.radians(first + 360 / n * i)
        s, c = math.sin(a), -math.cos(a)
        r, z = 73.2 + 3.73, 6.0 + 1.44
        out.append(dict(box=[wide, 8, 12], r=0.6, at=[r * s, r * c, z], axis=[-0.359 * s, -0.359 * c, 0.934], cut=True))
    return out


P.part(
    "jog_rim",
    "Jog wheel, rim with ten finger scoops",
    "jog",
    dict(
        dia=t(152.4, "outer circle; the same on the front photo", 0.4),
        h=photo(13.5, "FRONT", "top edge of the rim", 0.5),
        top_dia=photo(140.4, "FRONT", "seat of the plate", 0.8),
    ),
    look=dict(
        type="jog_wheel",
        style="jog_large scalloped gloss",
        top_finish="grooved",
        top_color="#18181a",
        rim_color="#0b0b0c",
        hub_color="#1c1c1e",
        scallops=10,
        scallop_len_mm=23.0,
    ),
    dims=dict(
        scoop_count=photo(10, "FRONT+HERO", "counted on the unrolled rim: one every 35.9 degrees; the manual drawing shows 8", 0),
        scoop_pitch_deg=photo(36, "FRONT+HERO", "mean of 9 gaps", 0.5),
        scoop_width=photo(23.0, "FRONT", "18 degrees of the rim", 1),
        first_scoop_deg=photo(13, "HERO", "right jog as pictured; the wheel turns freely", 2),
        widest_at_h=photo(5.5, "FRONT", "bright line", 0.5),
        gap_under_rim=photo(1.2, "END", "dark line under the rim", 0.5),
    ),
    profile=dict(
        what="turned ring, leaning in towards the plate, with ten flat scoops that end on a small ledge",
        c="photo",
        src="FRONT+HERO",
        tol=0.6,
        solids=[dict(rz=RIM)] + scoops(),
    ),
    material="plastic",
    colour="#0b0b0c",
    finish="high-gloss black",
    motion=dict(kind="rotate", axis="z", range_deg=None),
    refs=[
        ("KEYS", "rim close up"),
        ("CORNER", "rim with its scoops"),
        ("FRONT", "whole rim from the front"),
        ("END", "underside of the rim"),
        ("TOP", "outer circle"),
    ],
    detail=[
        "Each scoop is a flat face cut through the upper edge; at its foot a crescent-shaped ledge about 1 mm wide catches the light.",
        "Below the widest line the rim turns in towards the panel.",
    ],
    build=["Revolve the ring.", "Cut ten scoops, 36 degrees apart."],
    unknown=["depth of a scoop to better than 0.5 mm"],
)
GRO = (
    [[0, 0], [69.9, 0], [69.9, 0.9]]
    + [p for i in range(24) for p in ([69.0 - i * 1.96, 1.6], [68.02 - i * 1.96, 1.5])]
    + [[21.6, 1.6], [21.5, 1.45], [0, 1.45]]
)
P.part(
    "jog_plate",
    "Jog wheel, grooved touch plate",
    "jog",
    dict(dia=photo(139.8, "FRONT", "edge of the plate", 0.6), h=photo(1.6, "FRONT", "its top is 14.1 mm above the panel", 0.5)),
    look=dict(type="jog_plate"),
    dims=dict(
        label_dia=t(43.1, "smooth middle; 43.5 on the photo", 0.4),
        groove_pitch_radius=t(0.26, "drawn lines; too fine to count on the photos", 0.1),
        groove_field_outer_dia=t(132, "drawn field; it runs to the edge on the photos", 4),
    ),
    profile=dict(
        kind="revolve",
        rz=GRO,
        what="plate with fine circular grooves (drawn here 7 times too coarse: use a normal map for the real 0.26 mm pitch)",
        c="photo",
        src="FRONT",
        tol=0.4,
    ),
    material="metal or plastic plate (est)",
    colour="#18181a",
    finish="matt black, fine record grooves, round highlights",
    refs=[
        ("KEYS", "grooves close up"),
        ("CORNER", "plate and smooth middle"),
        ("FRONT", "whole plate"),
        ("TOP", "grooves and middle"),
    ],
    detail=["The smooth middle carries a white maker sign: leave it blank or put your own."],
    build=["Disc with a groove normal map between radius 21.6 and 69.5.", "Smooth label in the middle."],
)


# ---- LEDs ----------------------------------------------------------------------------------------------------------------
def leds(id, name, n, pitch, x, y0, cols, colors, refs):
    dia = 4.3
    hh = pitch * (n - 1) + dia
    sol = [
        dict(
            inset=[[0, -1.0], [0, 0.25], [0.35, 0.5]],
            w=dia,
            d=dia,
            r=0.7,
            at=[cx, (i - (n - 1) / 2) * pitch, 0],
            colour=c,
            glow=0.7,
        )
        for cx in cols
        for i, c in enumerate(colors)
    ]
    P.part(
        id,
        name,
        "led",
        dict(
            w=t(dia + (max(cols) - min(cols)), "drawn squares"),
            d=t(hh, "drawn squares"),
            h=photo(0.5, "PRINT", "the lens stands just above the panel", 0.3),
        ),
        look=dict(type="led_meter", style="single square LEDs"),
        dims=dict(led_w=t(4.3, "drawn square"), led_pitch=t(pitch, "drawn", 0.05)),
        profile=dict(what="square lenses", c="drw", src="TOP", tol=0.3, solids=sol),
        material="clear plastic lens",
        colour="#c9ced2",
        finish="clear, unlit silver grey",
        refs=refs,
        light=dict(colour="green below, red above", where="each lens"),
        build=["One small lens for each LED, rounded edges."],
    )


RED, GRN = "#ff4a42", "#35e07a"
leds(
    "leds_channel",
    "Channel level LEDs, column of five",
    5,
    6.6,
    0,
    0,
    [0],
    [RED] * 2 + [GRN] * 3,
    [("MIXREAR", "columns lit and unlit"), ("KNOBS", "unlit lenses"), ("TOP", "five squares")],
)
leds(
    "leds_master",
    "Master level LEDs, two columns of ten",
    10,
    6.6,
    0,
    0,
    [-8.01, 8.01],
    [RED] * 4 + [GRN] * 6,
    [
        ("PRINT", "unlit lenses close up"),
        ("VU", "lit: four red, six green"),
        ("XF", "green lenses close up"),
        ("TOP", "twenty squares"),
    ],
)

# ---- wall pieces ---------------------------------------------------------------------------------------------------------
B = -REARW  # the rear wall stands back this much from the rear edge of the cover
P.part(
    "xlr",
    "XLR output socket, 3-pin male",
    "socket",
    dict(dia=photo(22.3, "REAR_L", "round flange", 0.4), protrude=est(0.8, "flange thickness", 0.4)),
    look=dict(type="socket", style="xlr_male"),
    dims=dict(cup_dia=photo(17.0, "REAR_L", "inner edge", 0.5), pin_pitch=photo(7.8, "REAR_L", "two upper pins", 0.4)),
    profile=dict(
        what="round flange with a deep cup and three pins",
        c="photo",
        src="REAR_L",
        tol=0.5,
        solids=[
            dict(rz=[[8.5, B], [11.15, B], [11.15, B + 0.5], [10.7, B + 0.9], [8.8, B + 0.9], [8.5, B + 0.5], [8.5, B]]),
            dict(rz=[[0, B - 13], [8.5, B - 13], [8.5, B - 12.5], [0, B - 12.5]], colour="#060606"),
        ]
        + [
            dict(
                rz=[[0, B - 12.5], [1.15, B - 12.5], [1.15, B - 2.2], [0.7, B - 1.4], [0, B - 1.2]],
                at=[x, y, 0],
                colour="#d9b45a",
                metal=True,
            )
            for x, y in ((-4.0, -0.9), (3.8, -0.6), (0.1, 3.1))
        ],
    ),
    material="black plastic, gold-plated pins",
    colour="#101011",
    finish="satin black",
    standard="xlr-d-male",
    refs=[("REAR_L", "both sockets close up"), ("REAR_M", "left socket"), ("REARPRE", "order on the wall")],
    build=["Flange ring, deep cup, three pins."],
    detail=["Two screws, up left and down right seen from behind."],
)
for nm, wd, ins in (("rca_red", "red, right channel", "#c5363a"), ("rca_white", "white, left channel", "#e9e9e6")):
    P.part(
        nm,
        f"RCA socket, {wd}",
        "socket",
        dict(
            dia=photo(8.4, "REAR_M", "gold sleeve", 0.3),
            protrude=photo(10.0, "REAR_M", "the end is seen 4.3 mm lower than the foot by the solved camera", 1.0),
        ),
        look=dict(type="socket", style=nm),
        dims=dict(
            foot_dia=photo(10.6, "REAR_M", "black foot ring", 0.5),
            insert_dia=photo(6.4, "REAR_M", "coloured insert", 0.3),
            pin_hole_dia=photo(3.4, "REAR_M", "dark hole", 0.3),
            pitch=photo(14.2, "REAR_M", "mean of three pairs", 0.3),
        ),
        profile=dict(
            what="sleeve with a coloured insert",
            c="photo",
            src="REAR_M",
            tol=0.5,
            solids=[
                dict(cyl=[10.6, 1.2], at=[0, 0, B], colour="#111112"),
                dict(
                    rz=[[3.2, B + 1], [4.2, B + 1], [4.2, B + 9.6], [3.9, B + 10], [3.4, B + 10], [3.2, B + 9.6], [3.2, B + 1]],
                    colour="#d8b45c",
                    metal=True,
                ),
                dict(rz=[[1.7, B + 1], [3.2, B + 1], [3.2, B + 9.5], [1.7, B + 9.5], [1.7, B + 1]], colour=ins),
                dict(cyl=[3.4, 0.3], at=[0, 0, B + 1.2], colour="#050505"),
            ],
        ),
        material="gold-plated sleeve, plastic insert",
        colour=ins,
        finish="polished gold",
        standard="rca-panel-jack",
        detail=["Right is red, left is white; the pairs stand 14.2 mm apart with a screw above the middle."],
        refs=[("REAR_M", "three pairs close up"), ("REAR_L", "one from the side"), ("REARPRE", "order on the wall")],
        build=["Foot ring, gold sleeve, coloured insert, dark hole."],
    )
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=photo(12.0, "REAR_R+REAR_M", "metal shell", 0.4),
        hgt=photo(11.0, "REAR_R+REAR_M", "metal shell", 0.4),
        protrude=est(0.6, "edge of the shell", 0.5),
    ),
    look=dict(type="socket", style="usb_b"),
    profile=dict(
        what="metal shell with a white tongue",
        c="photo",
        src="REAR_R",
        tol=0.5,
        solids=[
            dict(box=[12, 11, 8.6], r=0.5, at=[0, 0, B - 8], colour="#cfd1d2", metal=True),
            dict(
                pts=[[-4.3, -3.9], [4.3, -3.9], [4.3, 1.6], [2.6, 3.6], [-2.6, 3.6], [-4.3, 1.6]],
                d=30,
                at=[0, 0, B + 8],
                axis=[0, 1, 0],
                cut=True,
            ),
            dict(box=[8.6, 7.8, 0.5], at=[0, 0, B - 7.5], colour="#101011"),
            dict(box=[5.6, 3.1, 7], r=0.2, at=[0, -0.3, B - 7.5], colour="#e4e6e6"),
        ],
    ),
    material="plated steel, white tongue",
    colour="#cfd1d2",
    finish="bright metal",
    standard="usb-b-receptacle",
    refs=[("REAR_R", "close up"), ("REAR_M", "from the other side"), ("REARPRE", "straight on")],
    build=["Shell, D-shaped opening, white tongue."],
)
P.part(
    "dc_jack",
    "DC power jack",
    "socket",
    dict(
        w=photo(9.3, "REAR_R", "black block", 0.4),
        hgt=photo(11.3, "REAR_R", "black block", 0.5),
        protrude=est(0.3, "nearly flush", 0.4),
    ),
    look=dict(type="socket", style="dc_barrel"),
    dims=dict(hole_dia=photo(6.2, "REAR_R", "round opening", 0.3), pin_dia=est(2.0, "usual 5.5 x 2.1 mm plug", 0.3)),
    profile=dict(
        what="black block with a round hole and a pin",
        c="photo",
        src="REAR_R",
        tol=0.5,
        solids=[
            dict(box=[9.3, 11.3, 9.3], r=0.3, at=[0, 0, B - 9]),
            dict(cyl=[6.2, 20], at=[0, -0.2, B - 8], cut=True),
            dict(cyl=[2.0, 7], at=[0, -0.2, B - 8], colour="#c9cbcd", metal=True),
        ],
    ),
    material="plastic, metal pin",
    colour="#101011",
    finish="satin black",
    standard="dc-barrel-5.5x2.1",
    refs=[("REAR_R", "close up"), ("REARPRE", "straight on")],
    build=["Block in a square hole, round opening, centre pin."],
)
P.part(
    "power_button",
    "Power button",
    "button",
    dict(
        dia=photo(15.0, "REAR_R", "collar", 0.4), protrude=photo(3.5, "REAR_R", "the cap end is seen lower than the collar", 1.0)
    ),
    look=dict(type="button", style="power round"),
    dims=dict(cap_dia=photo(12.6, "REAR_R", "cap", 0.4)),
    profile=dict(
        what="collar with a round latching cap",
        c="photo",
        src="REAR_R",
        tol=0.6,
        solids=[
            dict(rz=[[6.5, B], [7.5, B], [7.5, B + 1.2], [7.1, B + 1.7], [6.6, B + 1.7], [6.5, B + 1.2], [6.5, B]]),
            dict(cyl=[12.7, 6.3], bevel=0.5, at=[0, 0, B - 3]),
            dict(cyl=[5.2, 0.08], at=[0, 0.1, B + 3.28], colour="#e9e9e9"),
            dict(cyl=[3.6, 0.12], at=[0, 0.1, B + 3.28], colour="#141415"),
            dict(box=[1.6, 2.4, 0.13], at=[0, -1.6, B + 3.28], colour="#141415"),
            dict(box=[0.8, 2.6, 0.16], at=[0, -1.3, B + 3.28], colour="#e9e9e9"),
        ],
    ),
    material="plastic",
    colour="#141415",
    finish="satin black, white power sign",
    motion=dict(kind="press, latching", axis="y", travel_mm=est(2.5, "usual latching switch", 1)),
    refs=[("REAR_R", "close up"), ("REARPRE", "straight on, without the sign")],
    build=["Collar, cap, printed sign."],
)
P.part(
    "cord_clip",
    "Cord clip",
    "other",
    dict(
        w=photo(6.7, "REAR_R", "width", 0.4),
        hgt=photo(13.8, "REAR_R", "height", 0.8),
        protrude=est(5, "hook for the adapter cable", 2),
    ),
    look=dict(type="label"),
    profile=dict(
        what="plastic P-clip held by a screw",
        c="photo",
        src="REAR_R",
        tol=1,
        solids=[
            dict(box=[6.7, 8.6, 1.4], r=3, at=[0, -2.4, B]),
            dict(
                side=[[1.2, B], [1.9, B], [1.9, B + 3.6], [5.6, B + 3.6], [5.6, B], [6.8, B], [6.8, B + 4.8], [1.2, B + 4.8]],
                w=6.7,
            ),
        ],
    ),
    material="plastic",
    colour="#0f0f10",
    finish="satin black",
    refs=[("REAR_R", "only the real unit has it"), ("REARC", "rear corner at an angle")],
    build=["Flat tab with a hook below it, one screw."],
    unknown=["depth of the hook"],
)
P.part(
    "kensington",
    "Security slot",
    "socket",
    dict(w=photo(3.3, "REAR_L", "slot", 0.3), hgt=photo(7.0, "REAR_L", "slot", 0.3), recess=est(3, "sheet and lock plate", 1.5)),
    look=dict(type="socket", style="kensington"),
    profile=dict(
        what="dark slot", c="photo", src="REAR_L", tol=0.4, solids=[dict(box=[3.3, 7.0, 0.1], r=1.0, at=[0, 0, B - 2.4])]
    ),
    material="opening in the sheet",
    colour="#040404",
    finish="dark",
    standard="kensington-slot",
    refs=[("REAR_L", "slot and lock sign"), ("REARPRE", "straight on")],
    build=["Cut a rounded slot through the wall."],
)
P.part(
    "jack_635",
    "6.35 mm jack",
    "socket",
    dict(
        dia=drw(16.0, "MFRONT", "washer; hex nut 14 mm across", 0.6),
        protrude=photo(8.0, "FRONT+JACK", "black bush in front of the nut", 1.5),
    ),
    look=dict(type="socket", style="jack_6_35"),
    dims=dict(
        nut_across=drw(14.0, "MFRONT", "hex", 0.4),
        bush_dia=photo(11.0, "JACK", "black collar", 0.5),
        ring_dia=photo(9.6, "JACK", "gold ring", 0.5),
        hole_dia=photo(6.4, "JACK", "opening", 0.3),
    ),
    profile=dict(
        what="washer, hex nut, black collar with a gold ring",
        c="photo",
        src="JACK",
        tol=0.6,
        solids=[
            dict(cyl=[16, 0.8], bevel=0.2, colour="#c4c6c8", metal=True),
            dict(
                xy=[[8.08 * math.cos(math.radians(60 * i)), 8.08 * math.sin(math.radians(60 * i))] for i in range(6)],
                h=2.2,
                at=[0, 0, 0.8],
                colour="#b9bbbd",
                metal=True,
            ),
            dict(rz=[[4.7, 0], [5.5, 0], [5.5, 7.4], [5.2, 7.8], [4.7, 7.8], [4.7, 0]]),
            dict(rz=[[3.2, 5.8], [4.7, 5.8], [4.7, 8.0], [4.3, 8.0], [3.2, 6.8], [3.2, 5.8]], colour="#d9b865", metal=True),
            dict(cyl=[9.4, 0.4], at=[0, 0, 0.1], colour="#040404"),
        ],
    ),
    material="black plastic bush, gold ring, plated nut and washer",
    colour="#0e0e0f",
    finish="gloss black and bright metal",
    standard="jack-6.35-panel",
    refs=[("JACK", "MIC jack close up"), ("FRONTR", "both jacks"), ("FRONT", "places"), ("MFRONT", "hexagon and circles")],
    build=["Washer, hex nut, collar, gold ring, dark hole."],
)
FK = [[0, 0.8], [7.4, 0.8], [7.6, 1.6], [7.2, 14.7], [6.8, 15.5], [0, 15.5]]
P.part(
    "knob_front",
    "Front wall knob",
    "knob",
    dict(dia=drw(15.0, "MFRONT", "circle", 0.4), protrude=photo(15.5, "END", "as it stands out in the solved end view", 0.8)),
    look=dict(type="knob", style="pointer fluted", body_color="#111112"),
    dims=dict(pointer_w=photo(1.2, "JACK", "white line", 0.2), pointer_len=photo(6.5, "JACK", "white line from the rim", 0.6)),
    profile=dict(
        what="smooth knob with narrow grooves, no skirt",
        c="photo",
        src="JACK",
        tol=0.6,
        solids=[dict(rz=FK)]
        + flutes(6, 7.75, 7.35, 1.5, 16, 1.0, 30)
        + [dict(box=[1.2, 6.0, 0.2], at=[0, -4.2, 15.38], colour="#f4f4f4")],
    ),
    material="plastic",
    colour="#111112",
    finish="satin black, matt grey-black face, white line",
    motion=dict(kind="rotate", axis="y", range_deg=drw(300, "MFRONT", "MIN and MAX marks", 5)),
    refs=[("JACK", "two knobs close up"), ("FRONTR", "three knobs"), ("END", "side view"), ("MFRONT", "circles")],
    detail=["A few narrow grooves run along the side, no skirt ring.", "The white line runs from near the middle over the edge."],
    build=["Revolve the profile.", "Cut narrow grooves.", "White line on the face."],
    unknown=["number of grooves (about six seen on the visible half)"],
)

# ---- placement: chassis --------------------------------------------------------------------------------------------------
P.place("body_box", "body", 267, photo(REARW + 157.6, "END", "between rear wall and skirt", 0.5), FOOT)
P.place("top_cover", "cover", 267, t(156.93, "middle of the flat part"), H - SH)
P.place("front_skirt", "skirt", 267, t(316.93, "middle of the bend"), FOOT)
for n, x, y in (("lrear", 56.5, 30), ("rrear", 477.5, 30), ("lfront", 56.5, 290), ("rfront", 477.5, 290)):
    P.place(
        "foot",
        f"foot_{n}",
        photo(x, "REARPRE", "middle of the visible part", 4),
        est(y, "usual distance from the edge; not visible", 15),
        0,
        parent="body",
    )
TOPSCREWS = [
    (9.2, 163.3),
    (9.1, 308.2),
    (174.3, 176.0),
    (234.7, 293.6),
    (299.7, 293.1),
    (360.1, 175.4),
    (524.9, 164.0),
    (524.5, 308.0),
    (8.7, 18.6),
    (30.5, 8.4),
    (159.0, 9.2),
    (375.3, 8.8),
    (503.5, 8.4),
    (525.2, 17.8),
]
for i, (x, y) in enumerate(TOPSCREWS):
    P.place(
        "screw_top",
        f"screw_top_{i + 1}",
        *(
            (
                photo(q, "FRONT+HERO_S+HERO1_S", "middle of the head, three solved pictures together", 0.5)
                if i not in (9,)
                else photo(q, "FRONT", "hidden in HERO; taken as the mirror of the right one", 1.0)
            )
            for q in (x, y)
        ),
        H,
        parent="cover",
        face="top",
    )
for i, (x, z) in enumerate(
    [(9.6, 29.0), (9.6, 4.6), (137.4, 4.6), (266.5, 29.2), (266.5, 4.7), (395.9, 4.7), (524.7, 29.3), (524.7, 4.8)]
):
    P.place(
        "screw_wall",
        f"screw_front_{i + 1}",
        photo(x, "FRONT", "middle of the head", 0.5),
        320,
        photo(z, "FRONT", "middle of the head", 0.5) + FOOT,
        face="front",
        parent="skirt",
    )
for side, x in (("right", 534 - ENDW), ("left", ENDW)):
    for i, (y, z) in enumerate([(298, 38.5), (207.5, 38.5), (118, 38.5), (28, 38.5), (8.5, 29.8)]):
        P.place(
            "screw_wall",
            f"screw_{side}_{i + 1}",
            x,
            photo(y, "END", "middle of the head", 0.7) if side == "right" else est(y, "taken as the mirror of the right end", 3),
            (photo if side == "right" else lambda v, a, b, c: est(v, "mirror of the right end", 3))(
                z, "END", "middle of the head", 0.7
            )
            + FOOT,
            face=side,
            parent="body",
        )
RS = [(414.6, 31.0), (395.0, 11.0), (383.0, 31.0), (363.3, 11.2), (337.4, 21.7), (298.0, 21.8), (258.9, 21.8), (88.9, 18.2)]
for i, (x, z) in enumerate(RS):
    P.place(
        "screw_rear",
        f"screw_rear_{i + 1}",
        photo(x, "REAR_L" if x > 350 else "REAR_M" if x > 200 else "REAR_R", "middle of the head", 1),
        REARW if i < 7 else REARW - 1.4,
        photo(z, "REAR_L" if x > 350 else "REAR_M" if x > 200 else "REAR_R", "middle of the head", 0.8) + FOOT,
        face="rear",
        parent="body",
    )
P.place(
    "cord_clip",
    "cord_clip",
    photo(89.6, "REAR_R", "middle", 1),
    0,
    photo(15.9, "REAR_R", "middle", 0.8) + FOOT,
    face="rear",
    parent="body",
)


# ---- placement: decks (right deck = left deck + 343.94 mm; tempo slider and DECK SEL are mirrored) ----------------------------
def ref(n):
    return dict(manual_ref=str(n))


def washer(id, x, y):
    P.place("knob_washer", f"{id}.washer", t(x), t(y), H, parent=id)


PX = (50.03, 80.03, 110.05, 140.05)
TKX = (37.9, 75.7, 113.9, 151.7)
for s, dx, tx, dkx, name in (("deck_left", 0.0, 22.0, 21.8, "1 / 3"), ("deck_right", DX, 512.1, 511.95, "2 / 4")):
    pos = lambda x, y: (t(x + dx), t(y))
    for i, (x, a, b) in enumerate(
        zip(PX, ("loop_move", "sample_vol", "par_1", "par_2"), ("LOOP MOVE", "SAMPLE VOL", "PAR 1", "PAR 2"))
    ):
        P.put(
            "knob",
            f"{s}.{a}",
            pos(x, 23.04),
            s,
            b.title().replace("Par", "Effect parameter"),
            label=b,
            scale=dict(arc=True, arc_r_mm=9.7, color="#f0f0f0"),
        )
        washer(f"{s}.{a}", x + dx, 23.04)
    for x, a, b, c in zip(
        (50.03, 80.03, 110.09, 140.08),
        ("keylock", "bank", "slip", "fx_on"),
        ("KEYLOCK", "BANK UP", "SLIP", "FX ON/OFF"),
        ("RANGE", "BANK DOWN", "FX SELECT", None),
    ):
        P.put(
            "key_window",
            f"{s}.{a}",
            pos(x, 45.86),
            s,
            b.title() if b != "FX ON/OFF" else "FX on / off",
            label=b,
            sublabel=c,
            light=GREEN if a != "bank" else "#e8ecff",
        )
    for r, y in ((0, 73.57), (1, 104.56)):
        for i, x in enumerate((50.03, 80.04, 110.04, 140.04)):
            P.put("pad", f"{s}.pad{r * 4 + i + 1}", pos(x, y), s, f"Pad {r * 4 + i + 1}")
    for x, a, b in zip(
        (50.03, 80.04, 110.04, 140.04),
        ("hot_cue", "auto_loop", "sample", "loop_roll"),
        ("HOT CUE", "AUTO LOOP", "SAMPLE", "LOOP ROLL"),
    ):
        P.put(
            "key_mode",
            f"{s}.mode_{a}",
            pos(x, 127.06),
            s,
            f"{b.title()} mode",
            cap_text=b,
            sublabel="MANUAL LOOP" if a == "loop_roll" else None,
        )
    P.put("key_window", f"{s}.shift", pos(169.02 if not dx else 21.05, 120.86), s, "Shift", sublabel="SHIFT", light="#e8ecff")
    P.put(
        "key_window", f"{s}.scratch", pos(169.02 if not dx else 21.05, 153.96), s, "Scratch", label="SCRATCH", sublabel="SEARCH"
    )
    P.put(
        "key_window",
        f"{s}.deck_sel",
        (t(dkx), t(153.96)),
        s,
        f"Deck select {name}",
        label="DECK SEL " + ("3|1" if not dx else "2|4"),
    )
    P.put("jog_rim", f"{s}.jog", pos(95.01, 215.04), s, "Jog wheel")
    P.place(
        "jog_plate",
        f"{s}.jog_plate",
        t(95.01 + dx),
        t(215.04),
        H + photo(12.5, "FRONT", "the plate top is 14.1 mm up", 0.5),
        parent=f"{s}.jog",
    )
    x0 = 14.5 if not dx else 504.6
    P.put(
        "cap_tempo",
        f"{s}.tempo",
        (t(tx), t(78.05)),
        s,
        "Tempo slider",
        label="TEMPO",
        slot=dict(x=t(tx), y0=t(23.0), y1=t(133.03), w=t(2.96)),
        scale=dict(x0=x0, x1=x0 + 15.0, y0=26.0, y1=130.1, ticks=43, major_every=42, line_mm=0.35, major_line_mm=0.7),
    )
    for x, a, b in zip(TKX, ("cue", "cup", "play", "sync"), ("CUE", "CUP", "▶/II", "SYNC")):
        P.put(
            "key_transport",
            f"{s}.{a}",
            (
                photo(
                    x + dx,
                    "FRONT+HERO_S+HERO1_S",
                    "three solved pictures together, mean of both decks; pitch 37.9; the manual drawing has 35",
                    0.4,
                ),
                t(304.07),
            ),
            s,
            dict(cue="Cue", cup="Cue play", play="Play / pause", sync="Sync")[a],
            **(dict(cap_icon="play_pause") if a == "play" else dict(cap_text=b)),
        )
# ---- placement: mixer ----------------------------------------------------------------------------------------------------
COL = {3: 199.05, 1: 234.98, 2: 299.02, 4: 334.98}
KCOL = {3: 199.0, 1: 235.03, 2: 298.98, 4: 335.0}
LCOL = {3: 183.02, 1: 218.99, 2: 315.01, 4: 351.03}
TICK = dict(ticks_deg=30, r_mm=9.8)
for c, x in COL.items():
    P.put("key_frame", f"mixer.load_{c}", (t(KCOL[c]), t(23.0)), "mixer", f"Load to deck {c}", cap_text=str(c), label="LOAD")
    for a, y, b in (("gain", 48.06, "GAIN"), ("high", 76.53, "HIGH"), ("mid", 105.0, "MID"), ("low", 133.57, "LOW")):
        P.put("knob", f"mixer.{a}_{c}", (t(x), t(y)), "mixer", f"{b.title()}, channel {c}", label=b)
        washer(f"mixer.{a}_{c}", x, y)
    P.put(
        "knob_filter",
        f"mixer.filter_{c}",
        (t(x), t(162.04)),
        "mixer",
        f"Filter, channel {c}",
        label="FILTER",
        scale=dict(arc=True, arc_r_mm=11.4, color="#f0f0f0"),
    )
    P.put("key_frame", f"mixer.cue_{c}", (t(KCOL[c]), t(187.87)), "mixer", f"Headphone cue, channel {c}", cap_icon="headphones")
    P.put(
        "leds_channel",
        f"mixer.meter_{c}",
        (t(LCOL[c]), t(58.07)),
        "mixer",
        f"Level, channel {c}",
        leds=dict(count=5, pitch=6.6, y0=44.87, columns=[LCOL[c]], w=4.3, d=4.3, colors=[RED] * 2 + [GRN] * 3, shape="rect"),
    )
    P.put(
        "cap_channel",
        f"mixer.fader_{c}",
        (t(x), t(237.0)),
        "mixer",
        f"Channel fader {c}",
        slot=dict(x=t(x), y0=t(211.0), y1=t(263.0), w=t(2.96)),
        scale=dict(x0=x - 9.35, x1=x + 8.65, y0=214.9, y1=258.9, ticks=11, major_every=5, line_mm=0.35, major_line_mm=0.65),
    )
P.put("knob_browse", "mixer.browse", (t(267), t(48.01)), "mixer", "Browse", label="BROWSE")
P.put("key_back", "mixer.back", (t(267), t(68.87)), "mixer", "Back", cap_text="BACK")
for a, y, b in (("master", 93.22, "MASTER"), ("booth", 120.03, "BOOTH"), ("mix", 146.89, "MIX")):
    P.put(
        "knob",
        f"mixer.{a}",
        (t(267), t(y)),
        "mixer",
        dict(master="Master level", booth="Booth level", mix="Headphone mix, cue to program")[a],
        label=b,
    )
    washer(f"mixer.{a}", 267, y)
P.put(
    "leds_master",
    "mixer.meter_master",
    (t(266.65), t(237.07)),
    "mixer",
    "Master level",
    leds=dict(count=10, pitch=6.6, y0=207.37, columns=[258.64, 274.66], w=4.3, d=4.3, colors=[RED] * 4 + [GRN] * 6, shape="rect"),
)
P.put(
    "cap_cross",
    "mixer.crossfader",
    (t(267), t(292.56)),
    "mixer",
    "Crossfader",
    orientation="horizontal",
    slot=dict(y=t(292.56), x0=t(239.0), x1=t(295.0), w=t(3.52)),
    scale=dict(x0=243.0, x1=291.0, y0=283.7, y1=301.7, ticks=11, major_every=5, line_mm=0.35, major_line_mm=0.7),
)
for sd, xs in (("left", (187.6, 210.41)), ("right", (323.59, 346.41))):
    for i in range(4):
        P.put(
            "key_frame",
            f"mixer.assign_{sd}_{i + 1}",
            (
                t(xs[i % 2]),
                (
                    t(282.14)
                    if i < 2
                    else photo(
                        303.3,
                        "FRONT+HERO_S+HERO1_S",
                        "mean of the four front keys, seen 0.5 mm nearer to the player than the drawing has them",
                        0.5,
                    )
                ),
            ),
            "mixer",
            f"Crossfader {sd} side: channel {i + 1}",
            cap_text=str(i + 1),
        )
# ---- placement: walls ----------------------------------------------------------------------------------------------------
fz = lambda z: photo(z, "FRONT", "front wall laid flat through the solved camera", 0.5) + FOOT
for a, x, b in (("cue_vol", 346.6, "CUE VOL"), ("mic_vol", 457.5, "MIC VOL"), ("aux_vol", 485.5, "AUX VOL")):
    P.put(
        "knob_front",
        f"front.{a}",
        (photo(x, "FRONT", "front wall laid flat", 0.5), fz(20.1)),
        "front",
        dict(cue_vol="Headphone level", mic_vol="Microphone level", aux_vol="Aux level")[a],
        face="front",
        label=b,
    )
P.put(
    "jack_635",
    "front.headphones",
    (photo(384.5, "FRONT", "front wall laid flat", 0.5), fz(20.1)),
    "front",
    "Headphones",
    face="front",
    label="HEADPHONES",
)
P.put(
    "jack_635",
    "front.mic",
    (photo(429.5, "FRONT", "front wall laid flat", 0.5), fz(20.1)),
    "front",
    "Microphone in",
    face="front",
    label="MIC",
)
rr = lambda x, z, s, tol=1.0: (
    photo(x, s, "rear wall laid flat through the solved camera", tol),
    photo(z, s, "rear wall laid flat through the solved camera", 0.8) + FOOT,
)
P.put("kensington", "rear.lock", rr(513.1, 17.5, "REAR_L"), "rear", "Security slot", face="rear")
P.put("xlr", "rear.xlr_r", rr(404.8, 21.0, "REAR_L"), "rear", "Balanced master out, right", face="rear", label="R")
P.put("xlr", "rear.xlr_l", rr(373.2, 21.0, "REAR_L+REAR_M"), "rear", "Balanced master out, left", face="rear", label="L")
for g, xr, xl, b in (
    ("master", 344.3, 330.0, "Master out"),
    ("booth", 304.8, 290.4, "Booth out"),
    ("aux", 265.7, 251.3, "Aux in"),
):
    P.put("rca_red", f"rear.{g}_r", rr(xr, 16.2, "REAR_M"), "rear", f"{b}, right", face="rear", label="R")
    P.put("rca_white", f"rear.{g}_l", rr(xl, 16.2, "REAR_M"), "rear", f"{b}, left", face="rear", label="L")
P.put("usb_b", "rear.usb", rr(190.9, 13.9, "REAR_M+REAR_R"), "rear", "USB", face="rear", label="TO PC")
P.put("dc_jack", "rear.dc", rr(141.2, 14.2, "REAR_R"), "rear", "Power in", face="rear", label="DC IN")
P.put("power_button", "rear.power", rr(113.0, 21.1, "REAR_R"), "rear", "Power", face="rear", label="POWER")

# ---- printing: fields ----------------------------------------------------------------------------------------------------
WHITE, BLACK = "#ececec", "#101012"
field = lambda x0, y0, x1, y1, r=1.2, note=None: P.print(
    "printed_fill", [x0, y0, x1, y1], "TOP", color=BLACK, corner_r=r, finish="gloss black", note=note
)
field(178.5, 0, 355.5, 313.8, 0.1, "mixer field, runs from the rear edge to the bend")


def say(s, x0, y0, x1, y1, src="TOP", **k):
    P.print(
        "printed_text",
        [round(x0, 2), round(y0, 2), round(x1, 2), round(y1, 2)],
        src,
        text=s,
        size_mm=round(abs(y1 - y0), 2),
        color=k.pop("color", WHITE),
        **k,
    )


def tag(s, x0, y0, x1, y1, tx=None):
    P.print("printed_fill", [round(x0, 2), y0, round(x1, 2), y1], "TOP", color=BLACK, corner_r=0.6)
    if tx:
        say(s, *tx)


line = lambda x0, y0, x1, y1, w=0.35, **k: P.print(
    "printed_line",
    [
        min(x0, x1) - (w / 2 if x0 == x1 else 0),
        min(y0, y1) - (w / 2 if y0 == y1 else 0),
        max(x0, x1) + (w / 2 if x0 == x1 else 0),
        max(y0, y1) + (w / 2 if y0 == y1 else 0),
    ],
    "TOP",
    points=[[x0, y0], [x1, y1]],
    line_mm=w,
    color=WHITE,
    **k,
)
RD = lambda *v: [round(q, 2) for q in v]
for dx in (0.0, DX):
    X = lambda v: round(v + dx, 2)
    field(X(34.89), 0, X(155.17), 35.11)
    field(X(34.89), 59.85, X(155.17), 132.4)
    field(X(24.64), 295.78, X(165.36), 313.8, 0.1)
    line(X(95.03), 0, X(95.03), 35.11)
    for x in PX:
        P.print(
            "printed_arc",
            RD(X(x) - 10.04, 13.0, X(x) + 10.04, 31.8),
            "TOP",
            centre=[X(x), 23.04],
            r_outer=10.04,
            w_centre=0.65,
            w_ends=0.65,
            color=WHITE,
            arcs=[dict(a0=-150, a1=0), dict(a0=0, a1=150)],
        )
    for s, *b in (
        ("LOOP MOVE", 42.54, 8.99, 57.52, 10.74),
        ("SAMPLE VOL", 72.11, 8.99, 88.15, 10.74),
        ("PAR 1", 106.9, 8.99, 113.41, 10.74),
        ("PAR 2", 136.71, 8.99, 143.8, 10.74),
        ("KEYLOCK", 43.94, 38.02, 55.78, 39.77),
        ("BANK UP", 74.34, 38.02, 85.65, 39.77),
        ("SLIP", 107.33, 38.02, 112.6, 39.77),
        ("FX ON/OFF", 133.01, 37.78, 147.34, 40.06),
        ("IN", 49.0, 87.76, 51.26, 89.48),
        ("OUT", 77.5, 87.7, 82.8, 89.48),
        ("1/8", 59.04, 87.2, 62.63, 89.48),
        ("1/4", 89.12, 87.2, 92.63, 89.48),
        ("1/2", 119.12, 87.2, 122.63, 89.48),
        ("1", 152.0, 87.5, 152.8, 89.3),
        ("2", 61.3, 118.35, 62.7, 120.1),
        ("4", 91.2, 118.35, 92.65, 120.1),
        ("8", 121.3, 118.35, 122.7, 120.1),
        ("16", 150.25, 118.35, 152.63, 120.1),
    ):
        say(s, X(b[0]), b[1], X(b[2]), b[3])
    tag("RANGE", X(42.55), 52.4, X(57.15), 55.8, (X(45.5), 53.2, X(54.23), 54.95))
    tag("BANK DOWN", X(69.4), 52.4, X(90.5), 55.8, (X(71.9), 53.2, X(87.96), 54.95))
    tag("FX SELECT", X(102.1), 52.4, X(118.3), 55.8, (X(103.57), 53.2, X(116.83), 54.95))
    tag("MANUAL LOOP", X(128.8), 133.3, X(151.0), 137.0, (X(131.06), 134.2, X(149.7), 135.95))
    if not dx:
        tag("DEL", 155.17, 88.2, 164.3, 91.8, (157.84, 89.13, 162.66, 90.88))
        tag("SHIFT", 162.1, 127.3, 176.7, 130.8, (165.76, 128.2, 172.9, 129.95))
        tag("SEARCH", 160.8, 160.4, 177.0, 163.8, (163.84, 161.25, 173.96, 163.0))
        say("SCRATCH", 162.81, 146.06, 174.66, 147.81)
    else:
        tag("DEL", 369.7, 88.2, 378.83, 91.8, (371.34, 89.13, 376.16, 90.88))
        tag("SHIFT", 357.95, 127.3, 372.55, 130.8, (361.61, 128.2, 368.75, 129.95))
        tag("SEARCH", 356.65, 160.4, 372.85, 163.8, (359.69, 161.25, 369.81, 163.0))
        say("SCRATCH", 358.66, 146.06, 370.51, 147.81)
    P.print(
        "printed_icon",
        [X(90.5), 40.9, X(92.7), 42.7],
        "TOP",
        icon="triangle up",
        color=WHITE,
        outline=[[X(91.6), 40.9], [X(92.7), 42.7], [X(90.5), 42.7]],
    )
    P.print(
        "printed_icon",
        [X(90.5), 49.1, X(92.7), 51.0],
        "TOP",
        icon="triangle down",
        color=WHITE,
        outline=[[X(90.5), 49.1], [X(92.7), 49.1], [X(91.6), 51.0]],
    )
    dots = (
        [[38.2, 87.8]]
        + [[68.25 + 1.98 * i, 87.8] for i in range(2)]
        + [[98.25 + 1.98 * i, 87.8] for i in range(3)]
        + [[128.2 + 1.98 * i, 87.8] for i in range(4)]
        + [[x + 1.98 * i, 118.67] for x in (38.25, 68.25, 98.3, 128.25) for i in range(4)]
        + [[x + 1.98 * i, 121.02] for x, n in ((38.25, 1), (68.25, 2), (98.3, 3), (128.25, 4)) for i in range(n)]
    )
    P.print(
        "printed_dots",
        [X(37.6), 87.2, X(134.8), 121.6],
        "TOP",
        points=[[X(a), b] for a, b in dots],
        dot_mm=1.2,
        color=WHITE,
        note="pad numbers as dots, one to eight",
    )
    q = 95.01 + dx
    for sg, wd, b in ((-1, "– REV", (22.02, 262.69, 29.56, 264.44)), (1, "+ FWD", (159.43, 262.69, 167.72, 264.44))):
        P.print(
            "printed_arc",
            RD(min(q + sg * 69.8, q + sg * 60.8), 250.9, max(q + sg * 69.8, q + sg * 60.8), 264.2),
            "TOP",
            centre=[round(q, 2), 215.04],
            r_outer=78.6,
            w_centre=0.35,
            w_ends=0.35,
            color=WHITE,
            arcs=[dict(a0=min(sg * 117.2, sg * 129), a1=max(sg * 117.2, sg * 129), w0=0.35, w1=0.35)],
            arrow_head="lower end, filled, 3.2 mm long",
            note="thin arrow that follows the jog",
        )
        P.print(
            "printed_icon",
            RD(min(q + sg * 60.4, q + sg * 63.6), 261.6, max(q + sg * 60.4, q + sg * 63.6), 264.5),
            "TOP",
            icon="arrow head",
            color=WHITE,
            outline=[RD(q + sg * 60.4, 264.5), RD(q + sg * 63.6, 262.4), RD(q + sg * 62.8, 261.6)],
        )
        say(wd, X(b[0]), b[1], X(b[2]), b[3])
for mx, a, b in (
    (lambda v: v, "DECK SEL 3|1", (13.47, 143.67, 29.84, 146.17)),
    (lambda v: 533.9 - v, "DECK SEL 2|4", (503.21, 143.67, 520.48, 146.17)),
):
    R2 = lambda x0, x1: sorted((round(mx(x0), 2), round(mx(x1), 2)))
    say(a, *b)
    x0, x1 = R2(11.98, 31.68)
    P.print("printed_frame", [x0, 141.7, x1, 161.6], "TOP", line_mm=0.35, corner_r=1.6, color=WHITE)
    x0, x1 = R2(17.6, 26.3)
    say("TEMPO", *((17.49, 18.81, 26.2, 20.56) if a.endswith("1") else (507.8, 18.81, 516.51, 20.56)))
    say("0", *((8.88, 76.61, 11.25, 79.42) if a.endswith("1") else (523.05, 76.61, 525.42, 79.42)))
    c = mx(10.07)
    line(round(c - 1.7, 2), 26.0, round(c + 1.7, 2), 26.0, 0.75)
    line(round(c - 1.4, 2), 130.08, round(c + 1.4, 2), 130.08, 0.55)
    line(round(c, 2), 128.7, round(c, 2), 131.5, 0.55)
    P.print(
        "printed_icon",
        RD(c - 0.9, 70.0, c + 0.9, 72.7),
        "TOP",
        icon="triangle up",
        color=WHITE,
        outline=[RD(c, 70.0), RD(c + 0.9, 72.7), RD(c - 0.9, 72.7)],
    )
    P.print(
        "printed_icon",
        RD(c - 0.9, 83.3, c + 0.9, 86.0),
        "TOP",
        icon="triangle down",
        color=WHITE,
        outline=[RD(c - 0.9, 83.3), RD(c + 0.9, 83.3), RD(c, 86.0)],
    )
# mixer print
for c, x in COL.items():
    for s, w, y0 in (
        ("LOAD", 6.78, 14.99),
        ("GAIN", 6.12, 34.26),
        ("HIGH", 5.9, 62.87),
        ("MID", 4.54, 91.35),
        ("LOW", 5.75, 119.91),
        ("FILTER", 8.78, 147.73),
    ):
        say(s, x - w / 2, y0, x + w / 2, y0 + 1.75)
    for y in (48.06, 76.53, 105.0, 133.57):
        P.print(
            "printed_ticks",
            RD(x - 9.8, y - 9.8, x + 9.8, y + 8.6),
            "TOP",
            centre=[x, y],
            r0=7.9,
            r1=9.85,
            marks=[[a, 0.35] for a in range(-150, 151, 30)],
            color=WHITE,
        )
        say("MIN", x - 9.9, y + 8.47, x - 6.1, y + 9.97)
        say("MAX", x + 5.98, y + 8.47, x + 10.78, y + 9.97)
    P.print(
        "printed_arc",
        RD(x - 11.7, 150.4, x + 11.7, 172.2),
        "TOP",
        centre=[x, 162.04],
        r_outer=11.7,
        w_centre=0.35,
        w_ends=1.2,
        color=WHITE,
        arcs=[dict(a0=-150, a1=-5), dict(a0=5, a1=150)],
        note="grows wider from the middle to both ends",
    )
    say("LO", x - 7.68, 173.64, x - 5.02, 175.14)
    say("HI", x + 5.62, 173.64, x + 7.5, 175.14)
    lx = LCOL[c]
    line(lx, 14.3, lx, 39.9)
    line(lx, 76.0, lx, 263.0)
    left = c in (3, 1)
    a, b, r = (x - 13.95, x - 11.4, 1) if left else (x + 11.4, x + 13.92, 0)
    say("10", a, 214.21, b, 215.93)
    say("5", a + (0.65 if left else 0.55), 236.1, a + (1.9 if left else 1.85), 237.8)
    say("0", a + 0.55, 258.0, a + 2.05, 259.7)
    for s in (str(c),):
        say(s, x - 2.4, 199.4, x + 2.3, 204.6, style="bold italic")
say("BROWSE", 261.55, 34.31, 272.45, 36.06)
say("MASTER", 261.93, 79.92, 272.09, 81.67)
say("BOOTH", 262.61, 106.33, 271.33, 108.08)
say("MIX", 264.74, 133.2, 269.2, 134.95)
for y, a, b in ((93.22, "MIN", "MAX"), (120.03, "MIN", "MAX"), (146.89, "CUE", "PGM")):
    P.print(
        "printed_ticks",
        RD(257.2, y - 9.8, 276.8, y + 8.6),
        "TOP",
        centre=[267, y],
        r0=7.9,
        r1=9.85,
        marks=[[q, 0.35] for q in range(-150, 151, 30)],
        color=WHITE,
    )
    say(a, 257.1, y + 8.45 + (1.4 if a == "CUE" else 0), 261.2, y + 9.95 + (1.4 if a == "CUE" else 0))
    say(b, 272.6, y + 8.45 + (1.4 if a == "CUE" else 0), 277.2, y + 9.95 + (1.4 if a == "CUE" else 0))
P.print(
    "printed_path",
    [250.8, 48.0, 259.7, 69.1],
    "TOP",
    points=[[256.9, 48.01], [251.0, 48.01], [251.0, 68.9], [259.6, 68.9]],
    line_mm=0.35,
    color=WHITE,
    note="bracket that ties BROWSE and BACK together",
)
line(251.0, 73.2, 251.0, 170.6)
line(283.0, 73.2, 283.0, 170.6)
say("L", 258.1, 200.4, 259.4, 202.2)
say("R", 273.79, 200.4, 275.49, 202.2)
line(262.8, 227.17, 271.2, 227.17)
for i, s in enumerate(("12", "6", "3", "0", "-3", "-6", "-9", "-12", "-18", "-24")):
    y = 206.7 + 6.6 * i
    w = (2.17, 1.3, 1.3, 1.5, 2.1, 2.2, 2.2, 3.0, 3.05, 3.7)[i]
    say(s, 255.22 - w, y, 255.22, y + 1.68)
    say(s, 278.31, y, 278.31 + w, y + 1.68)
say("PROFESSIONAL DJ CONTROLLER", 242.3, 275.66, 292.15, 277.38)
P.brand([245.9, 16.3, 288.1, 28.9], "TOP", "maker logo between the load keys")
P.brand([250.5, 183.9, 284.5, 191.9], "TOP", "model name G4V under the MIX knob")
for dx in (0.0, DX):
    P.brand([round(83 + dx, 2), 209, round(108 + dx, 2), 221], "TOP", "maker sign in the middle of the jog plate", level=14.1)
# ---- printing: figures on the keys ----
ring = lambda x, y, r, a0, a1: [
    RD(x + r * math.sin(math.radians(a)), y - r * math.cos(math.radians(a))) for a in range(a0, a1 + 1, 10)
]
PHONES = lambda x, y: [ring(x, y, 2.1, -100, 100) + ring(x, y, 1.65, -100, 100)[::-1]] + [
    [
        RD(x + q * 0.25, y - 0.1),
        RD(x + q * 1.1, y - 0.2),
        RD(x + q * 1.5, y + 0.8),
        RD(x + q * 0.9, y + 1.8),
        RD(x + q * 0.25, y + 1.8),
    ]
    for q in (-1, 1)
]
AK = [
    (x, y, str(i + 1))
    for xs in ((187.6, 210.41), (323.59, 346.41))
    for i, (x, y) in enumerate(((xs[0], 282.14), (xs[1], 282.14), (xs[0], 303.3), (xs[1], 303.3)))
] + [(KCOL[c], 23.0, str(c)) for c in KCOL]
for x, y, s in AK:
    say(s, x - 1.35, y - 1.5, x + 1.35, y + 1.5, level=2.12, color="#a9e6cc", style="bold italic")
for c in KCOL:
    x = KCOL[c]
    P.print(
        "printed_icon",
        RD(x - 2.1, 185.9, x + 2.1, 189.8),
        "HERO",
        icon="headphones",
        color="#a9e6cc",
        level=2.12,
        outlines=PHONES(x, 188.0),
    )
say("BACK", 263.63, 68.0, 270.46, 69.75, level=2.05)
for dx in (0.0, 343.97):
    for s, x0, x1 in (
        ("HOT CUE", 42.36, 54.8),
        ("AUTO LOOP", 71.55, 88.44),
        ("SAMPLE", 104.28, 115.7),
        ("LOOP ROLL", 131.87, 148.12),
    ):
        say(s, x0 + dx, 126.06, x1 + dx, 128.05, level=3.12, color="#dfe8ec")
    for s, x, w in (("CUE", TKX[0], 10.5), ("CUP", TKX[1], 10.6), ("SYNC", TKX[3], 14.2)):
        say(s, x + dx - w / 2, 302.2, x + dx + w / 2, 305.9, "HERO", level=1.82, color="#a9e6cc")
    x = TKX[2] + dx
    P.print(
        "printed_icon",
        RD(x - 5.0, 302.26, x + 4.6, 305.76),
        "TOP",
        icon="play / pause",
        color="#a9e6cc",
        level=1.82,
        outlines=[
            [RD(x - 5.0, 302.3), RD(x - 1.6, 304.0), RD(x - 5.0, 305.75)],
            [RD(x + 0.5, 302.2), RD(x + 1.1, 302.2), RD(x - 0.6, 305.8), RD(x - 1.2, 305.8)],
            [RD(x + 2.2, 302.26), RD(x + 3.0, 302.26), RD(x + 3.0, 305.76), RD(x + 2.2, 305.76)],
            [RD(x + 3.8, 302.26), RD(x + 4.6, 302.26), RD(x + 4.6, 305.76), RD(x + 3.8, 305.76)],
        ],
    )


# ---- printing: walls ----
def wsay(s, x0, z0, x1, z1, src, face):
    say(s, x0, z0 + foot, x1, z1 + foot, src, face=face)


for s, x, w in (
    ("CUE VOL", 346.6, 11.0),
    ("HEADPHONES", 384.5, 17.5),
    ("MIC", 429.5, 5.0),
    ("MIC VOL", 457.5, 10.6),
    ("AUX VOL", 485.5, 11.0),
):
    wsay(s, x - w / 2, 30.9, x + w / 2, 32.6, "FRONT", "front")
for x in (384.5, 429.5):
    P.print(
        "printed_line",
        RD(x - 0.15, 28.7 + foot, x + 0.15, 30.2 + foot),
        "FRONT",
        points=[RD(x, 28.7 + foot), RD(x, 30.2 + foot)],
        line_mm=0.3,
        face="front",
        color=WHITE,
    )
for x in (346.6, 457.5, 485.5):
    P.print(
        "printed_ticks",
        RD(x - 9.8, 10.2 + foot, x + 9.8, 29.9 + foot),
        "FRONT",
        centre=RD(x, 20.1 + foot),
        r0=8.2,
        r1=9.8,
        marks=[[a, 0.3] for a in range(-150, 151, 30)],
        face="front",
        color=WHITE,
        note="angles from the top, clockwise",
    )
    wsay("MIN", x - 10.4, 9.8, x - 6.4, 11.3, "FRONT", "front")
    wsay("MAX", x + 6.2, 9.8, x + 10.9, 11.3, "FRONT", "front")
MX = (
    lambda x: 282.6 + (x - 282.6) * 1.0132
)  # places read on REAR_M alone: stretched so that XLR L and USB agree with the neighbouring photos


def rsay(s, x0, z0, x1, z1, src):
    if src == "REAR_M":
        x0, x1 = MX(x0), MX(x1)
    wsay(s, min(x0, x1), z0, max(x0, x1), z1, src, "rear")


P.print(
    "printed_lines",
    RD(318.5, 9.0 + foot, 413.7, 37.7 + foot),
    "REAR_L+REAR_M",
    points=[RD(318.8, 37.6 + foot, 413.7, 37.6 + foot), RD(318.9, 9.0 + foot, 318.9, 37.6 + foot)],
    line_mm=0.35,
    face="rear",
    color=WHITE,
)
for x0, x1 in ((278.0, 311.8), (238.8, 271.7)):
    P.print(
        "printed_lines",
        RD(x0 - 0.2, 9.0 + foot, x1, 38.0 + foot),
        "REAR_M",
        points=[RD(x0, 37.8 + foot, x1, 37.8 + foot), RD(x0 + 0.4, 9.0 + foot, x0 + 0.4, 37.8 + foot)],
        line_mm=0.35,
        face="rear",
        color=WHITE,
    )
for s, a, b, z0, z1, src in (
    ("XLR BALANCED", 406, 386.3, 35.0, 36.8, "REAR_L"),
    ("R", 405.4, 403.7, 6.0, 8.1, "REAR_L"),
    ("L", 374.7, 373.2, 6.0, 8.1, "REAR_L"),
    ("MASTER", 342, 331.7, 27.4, 29.2, "REAR_M"),
    ("BOOTH", 301.5, 292.4, 27.4, 29.2, "REAR_M"),
    ("INPUT AUX.", 266, 251.7, 27.4, 29.2, "REAR_M"),
    ("R", 344.3, 342.5, 5.4, 7.4, "REAR_M"),
    ("L", 330.4, 329.0, 5.4, 7.4, "REAR_M"),
    ("R", 305.6, 303.8, 5.4, 7.4, "REAR_M"),
    ("L", 291.7, 290.2, 5.4, 7.4, "REAR_M"),
    ("R", 267.6, 265.9, 5.4, 7.4, "REAR_M"),
    ("L", 253.8, 252.3, 5.4, 7.4, "REAR_M"),
    ("TO PC", 183.6, 176.4, 14.9, 16.6, "REAR_R"),
    ("DC IN", 155.8, 149.0, 13.1, 14.8, "REAR_R"),
    ("5V 2.0A", 157.1, 147.7, 10.2, 11.9, "REAR_R"),
    ("POWER", 117.8, 108.4, 31.9, 33.7, "REAR_R"),
    ("DESIGNED & ENGINEERED IN THE U.S.A.", 161.6, 130.5, 36.6, 37.8, "REAR_R"),
    ("PRODUCED IN CHINA EXCLUSIVELY FOR (maker)", 161.6, 124.6, 34.2, 35.4, "REAR_R"),
):
    rsay(s, a, z0, b, z1, src)
P.print("printed_icon", RD(505.5, 15.5 + foot, 508.4, 19.6 + foot), "REAR_L", face="rear", icon="padlock", color=WHITE)
P.print("printed_icon", RD(177.4, 11.5 + foot, 182.6, 13.8 + foot), "REAR_R", face="rear", icon="USB sign", color=WHITE)
P.print(
    "printed_icon",
    RD(148.3, 15.8 + foot, 156.7, 18.0 + foot),
    "REAR_R",
    face="rear",
    icon="DC polarity, plus in the middle",
    color=WHITE,
)
P.print(
    "printed_frame", RD(196.9, 25.9 + foot, 235.7, 37.5 + foot), "REAR_M", face="rear", line_mm=0.3, corner_r=0.1, color=WHITE
)
P.print(
    "printed_line",
    RD(196.9, 33.2 + foot, 235.7, 33.5 + foot),
    "REAR_M",
    points=[RD(196.9, 33.3 + foot), RD(235.7, 33.3 + foot)],
    line_mm=0.3,
    face="rear",
    color=WHITE,
)
rsay("CAUTION", 224.3, 34.0, 208.5, 36.6, "REAR_M")
rsay("RISK OF ELECTRIC SHOCK", 229.0, 29.7, 204.6, 31.1, "REAR_M")
rsay("DO NOT OPEN", 224.6, 26.7, 208.0, 28.3, "REAR_M")
P.print(
    "printed_icon",
    RD(229.0, 26.6 + foot, 235.0, 32.5 + foot),
    "REAR_M",
    face="rear",
    icon="warning triangle with a flash",
    color=WHITE,
)
P.print(
    "printed_icon", RD(197.5, 26.6 + foot, 203.4, 32.5 + foot), "REAR_M", face="rear", icon="warning triangle with !", color=WHITE
)
P.print(
    "printed_frame", RD(171.6, 25.9 + foot, 194.9, 37.7 + foot), "REAR_R", face="rear", line_mm=0.3, corner_r=0.1, color=WHITE
)
rsay("WARNING:", 193.8, 34.4, 177.5, 36.8, "REAR_R")
for i, (s, b) in enumerate(
    (
        ("TO REDUCE THE RISK OF FIRE", 172.6),
        ("OR ELECTRIC SHOCK, DO NOT", 172.5),
        ("EXPOSE THIS EQUIPMENT TO", 173.2),
        ("RAIN OR MOISTURE", 179.7),
    )
):
    rsay(s, 193.3, 32.3 - 1.83 * i, b, 33.4 - 1.83 * i, "REAR_R")
P.print(
    "printed_icon",
    RD(163.8, 32.0 + foot, 169.7, 37.7 + foot),
    "REAR_R",
    face="rear",
    icon="crossed-out bin in a frame",
    color=WHITE,
)
P.print("printed_icon", RD(163.6, 25.7 + foot, 169.4, 29.7 + foot), "REAR_R", face="rear", icon="CE sign", color=WHITE)
P.print(
    "printed_fill",
    RD(127.7, 23.4 + foot, 162.4, 33.0 + foot),
    "REAR_R",
    face="rear",
    color="#f1f1ee",
    corner_r=1.2,
    note="white sticker with a bar code and a serial number: use an invented number",
)
P.brand(RD(16.8, 9.5 + foot, 82.2, 29.4 + foot), "FRONT", "maker logo", face="front")
P.brand(RD(103, 7 + foot, 203.5, 37 + foot), "END", "maker logo", face="right")
P.brand(RD(103, 7 + foot, 203.5, 37 + foot), "END", "maker logo, taken as on the right end", face="left")
P.brand(RD(429, 13 + foot, 494, 32.2 + foot), "REAR_L", "maker logo", face="rear")
P.brand(RD(21.8, 17.4 + foot, 65.8, 27.3 + foot), "REAR_R", "model name G4V", face="rear")

# ---- cameras and words ---------------------------------------------------------------------------------------------------
for k, f in (
    ("FRONT", "p15"),
    ("HERO_S", "p18"),
    ("HERO1_S", "h3e"),
    ("END", "p16"),
    ("REAR_L", "d24"),
    ("REAR_M", "d25"),
    ("REAR_R", "d26"),
):
    j = json.load(open(f"{P.raw}/work/cam-{f}.json"))
    j["camera_position_mm"][2] += foot
    json.dump(j, open(f"{P.raw}/work/camz-{f}.json", "w"), indent=1)
    L = j.get("lens")
    P.camera_file(
        k,
        f"work/camz-{f}.json",
        note=(
            None
            if not L
            else f"This camera is for the straightened copy. Make it from the original: pad {L['pad_px']} px on every side; for a straight pixel (u, v): x = (u - {L['pad_px']} - {L['centre_px'][0]}) / {L['focal_px']}, y = (v - {L['pad_px']} - {L['centre_px'][1]}) / {L['focal_px']}, r2 = x*x + y*y, g = 1 + {L['k1']} r2 + {L['k2']} r2^2 + {L['k3']} r2^3, x' = x g + 2 p1 x y + p2 (r2 + 2 x x), y' = y g + p1 (r2 + 2 y y) + 2 p2 x y, p1 = {L['p1']}, p2 = {L['p2']}; read the original at ({L['focal_px']} x' + {L['centre_px'][0]}, {L['focal_px']} y' + {L['centre_px'][1]}). Mean error on edges left out: {j['edge_test_mm']} mm."
        ),
    )
    if L:
        P.src[k]["sha256"] = hashlib.sha256(open(f"{P.raw}/work/{os.path.basename(j['picture'])}", "rb").read()).hexdigest()
        P.src[k]["px"] = j["frame"]
        P.src[k]["private_file"] = "work/" + os.path.basename(j["picture"])
P.gaps = [
    "Cameras: FRONT is a plain pinhole camera (0.27 mm on marks left out of the solve). HERO and HERO1 are one maker photo with two different print layers, bent by the lens and retouched; their cameras belong to straightened copies (HERO_S, HERO1_S) and still leave 0.3 mm (median) and up to 0.8 mm at single words, because the later print stands a little differently. Do not lay the packet over the untouched HERO: it is up to 8 mm off at the front left corner.",
    "Keys seen more than 0.5 mm from their packet place on the three solved pictures (real units vary, the packet keeps the regular grid): crossfader assign keys left 2 and right 4 (0.6 to 0.7 mm to the right), right SHIFT (1.0 mm to the front) and left SHIFT (0.6 mm left, 1.0 mm to the rear), headphone keys 1 and 4 (0.8 mm in depth, opposite ways), right pads 2 and 3 (0.6 to 0.7 mm to the rear). The left KEYLOCK, BANK, SLIP and FX keys read 0.9 to 1.9 mm to the front and about 3 mm high; there FRONT is blurred and HERO is steep, so the drawing is kept. Load keys and pad mode keys could not be read by the automatic outline search; they were looked at only.",
    "No straight-on photo is good enough to check single places: the only one (FLAT) is a steep perspective put together by the maker from single pasted pieces, so the automatic flat check says nothing there (its search ran into its limit). Places were checked on the solved FRONT photo instead.",
    "The manual drawing is exact for the outline, print, knobs, pads, slits and LEDs (0.1 to 0.2 mm on the solved front photo) but simplified for keys: transport keys stand 37.9 mm apart in the photos (drawn 35), small keys are 15 x 10.9 mm at the panel (drawn 13.8 x 9.6). The photos are followed there.",
    "Underside: no picture of any kind was found (eight shops, two used-gear searches, the review and the maker pages). Feet: number, diameter and distance from the edge are estimates from the two that show under the rear edge; bottom screws, vents and rating plate are unknown.",
    "Left end: only seen at a steep angle on dark photos. Its screws and logo zone are taken as the mirror of the right end.",
    "Inside: no picture, no service manual, no spare part of the G4V was found.",
    "Total height with feet is not published; 45 mm is the body alone (proved on the solved front photo). FOOT is 2.5 mm +-1.2.",
    "Sites that turned us away and were left alone: zzounds, muziker, onlinecarstereo, adorama, sonicelectronix, device.report, guitarcenter used, equipboard, newegg, manualslib, juno; two Reverb and one eBay listing may show the underside.",
    'Two print versions exist. This packet is the first production version (manual drawing, review unit): "DECK SEL 3|1", nothing written at the crossfader assign keys. A later one (FLAT, HERO) says "DECK", "X-FADER", "SHIFT + ASSIGN" and "CUE MIX". The pieces are the same. In HERO and HERO1 (one photo, both with print laid over it) three words do not stand where the drawing and the FRONT photo have them: "- REV" and "+ FWD" with their arrows about 6.5 mm nearer to the player and 3 mm farther inwards, "MANUAL LOOP" 2.4 mm nearer to the player. The packet follows the drawing and FRONT; the close-up of the review unit is too blurred to decide.',
    "The manual draws 8 scoops on the jog rim; every photo shows 10. The photos are followed.",
    "Rear wall: read on three solved close-ups of a review unit (0.5 to 1.3 mm between neighbouring photos). The rear drawing of the manual and the pre-production rear picture have other distances and were not used for places.",
    "Height of the DC jack, power cap, cord clip and depth of all sockets: estimates, seen from one side only.",
]
P.brief = dict(
    summary="Four-deck, four-channel steel controller: dark grey metallic lid with gloss black fields, two big black gloss jog wheels, white pads, green lit keys.",
    start_from="Pioneer DDJ-S1/Numark-class flat controller body: a plain box with a bent sheet lid. Nothing is shared with a measured device yet; compare the knobs with the Gemini GMX packet when it is done.",
    new_shapes=[
        "Lid of one bent sheet: standing out 2.8 mm at the rear and 4.8 mm at the ends, wrapped down the front with a 6 mm radius.",
        "Gloss black jog rim with ten flat scoops and a grooved plate.",
        "Keys in three kinds: black frame with a lit window, black key with a lit frame, glassy mode key with a dark plate.",
        "Fader cap with a low ridge and a white line that runs down both ends.",
    ],
)
P.play = [
    "LOOP MOVE, SAMPLE VOL, PAR 1, PAR 2: loop shift, sampler level, effect parameters.",
    "KEYLOCK keeps the key; with SHIFT it changes the tempo RANGE.",
    "BANK UP / DOWN: next bank of samples or cues.",
    "SLIP: the track runs on silently; with SHIFT: FX SELECT. FX ON/OFF: effect.",
    "HOT CUE, AUTO LOOP, SAMPLE, LOOP ROLL: what the eight pads do. With SHIFT, LOOP ROLL gives MANUAL LOOP (IN and OUT).",
    "SCRATCH: jog scratches instead of nudging; with SHIFT: SEARCH.",
    "DECK SEL: switches the side between two decks (3|1, 2|4).",
    "CUE, CUP (cue play), PLAY/PAUSE, SYNC: transport.",
    "BROWSE turns through the library, BACK goes up one level, LOAD 1 to 4 puts the track on a deck.",
    "GAIN, HIGH, MID, LOW, FILTER, headphone key, channel fader: per channel.",
    "MASTER, BOOTH: levels. MIX: headphones between CUE and PGM.",
    "Assign keys 1 to 4 on each side: which channels the crossfader takes on that side.",
    "Front: CUE VOL, HEADPHONES, MIC, MIC VOL, AUX VOL.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
