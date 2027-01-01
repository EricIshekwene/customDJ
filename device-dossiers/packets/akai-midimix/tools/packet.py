"""Akai Professional MIDImix packet. Run it from the packet folder:
     /home/user/envs/measure/bin/python tools/packet.py            (needs the private raw folder; see sources.json)
x, y and plan sizes: the vector drawing on page 5 of the maker's guide (tools/helpers/top.txt says how it was read). Heights: no drawing
shows them, so they come from five pictures whose cameras were solved on the 264 scale dots that are printed round the knobs."""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "akai-midimix"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
sin, cos = lambda a: math.sin(math.radians(a)), lambda a: math.cos(math.radians(a))
r2 = lambda L: [[round(float(v), 2) for v in q] for q in L]

# ---- 1. sources ----------------------------------------------------------------------------------------------------------
G = "manual/MIDImix-UserGuide-v1.0.pdf"
P.source("G3", G, page=3, title="User guide p.3: features and what is in the box")
P.source(
    "G5", G, page=5, title="User guide p.5: top view drawing with numbers, and what the controls 1 to 10 do", tag="drw", tol=0.1
)
P.source("G18", G, page=18, title="User guide p.18: technical specifications")
B = "builder_assets_47c5d023e7b3451a86ac03602c65dce8_"
P.source(
    "HERO",
    B + "6f62b99a770c46c394f60f33ffa71c9d.webp",
    title="Maker picture on the product page, from the front right, 2000 px",
    tag="photo",
    tol=0.3,
)
P.source(
    "FRONT",
    B + "056b6ade5c304a8d8d82bcbd6290ccf5.webp",
    title="Maker picture on the product page, from the front, 1120 px",
    tag="photo",
    tol=0.4,
)
P.source(
    "TOP2", B + "15bbc8c35dad4e4e9aff947edabd86d2.webp", title="Maker picture on the product page, straight from above, 1120 px"
)
P.source(
    "HANDS", B + "2f67c702f6794604b293c9fdfaaf0a95.webp", title="Maker photo with hands on the unit, some keys lit and some off"
)
P.source("CLOSE", B + "777b8af42022460cbb5840ccbf849ade.webp", title="Maker photo, low view over knobs and lit keys")
P.source("TABLE", B + "94e1d01399284d9b9a6f563ef9d8e309.webp", title="Maker photo of the unit on a wooden table, 2000 px")
P.source(
    "TOP", "gear4music_preview.jpg", title="Shop copy of the maker picture straight from above, 1200 px", tag="photo", tol=0.15
)
P.source("ANGLE", "gear4music_preview_1.jpg", title="Shop copy of the maker picture from the front right, 1200 px")
P.source(
    "REAR",
    "gear4music_preview_1_58b300.jpg",
    title="Shop copy of the maker picture straight from the rear, 1200 px",
    tag="photo",
    tol=0.3,
)
AF = "audiofanzine_akai-professional-midimix-"
P.source("USED_L", AF + "6699541.jpg", title="Used unit switched off, left two thirds of the top, 2048 px", tag="photo", tol=0.3)
P.source("USED_M", AF + "6699542.jpg", title="Used unit switched off, middle and right of the top, 2048 px")
P.source("USED_R", AF + "6699543.jpg", title="Used unit switched off, right part of the top, 2048 px")
P.source("USED_B", AF + "6699544.jpg", title="Used unit switched off, rear wall close up, 2048 px")
P.source("USED_4K", AF + "6714307.jpg", title="Used unit on its box, straight from above, with its USB cable, 4032 px")
P.source("BOXED", AF + "6812060.jpg", title="Unit in its open box with the USB cable, 4000 px")
MK = "marktplaats_"
P.source("WOOD", MK + "4c7cae5f-4aef-4f5d-8b0b-7764837d982f.jpg", title="Used unit on a wooden table, from above, 1024 px")
P.source(
    "WOOD_B", MK + "d4a5b7ce-ff4a-46b0-b7ee-0272d68ff02c.jpg", title="The same unit from the rear, 1024 px", tag="photo", tol=0.6
)
P.source("RED", MK + "9af94cbb-5962-45d8-87e0-188ca9e9944d.jpg", title="Used unit from above, faders in several places, 1600 px")
P.source("END", MK + "f874e736-0a20-46e4-ae44-3f9a57e6f252.jpg", title="Used unit seen from its right end, 1024 px")

T = lambda v, how, tol=0.1: drw(v, "G5", how, tol)  # read off the top drawing
Hh = lambda v, how, tol=0.3, src="HERO+REAR": photo(v, src, how, tol)  # a height read with solved cameras

# ---- 2. body -------------------------------------------------------------------------------------------------------------
W, D = pub(239, "G18", "9.4 in; the outline of the drawing"), pub(201, "G18", "7.9 in; the drawing gives 200.84")
KNOB_H = Hh(7.6, "top face to the flat top of a knob: rings laid over HERO and USED_L fit within one pixel", 0.3, "HERO+USED_L")
BAR_H = Hh(8.0, "top face to the top of the white bar on a knob, the highest point of the unit", 0.3, "HERO+USED_L+REAR")
H = photo(22.0, "G18+HERO", "published height of 30 mm less 8.0 mm for the bar on the knobs, the highest point", 0.6)
UNDER = photo(2.1, "REAR+G18", "where the slope of the red half ends, 19.9 mm under the top face (19.6 to 20.2)", 0.7)
JOINT = photo(
    8.7,
    "REAR+HERO+FRONT+WOOD_B",
    "line between black and red, 13.3 mm under the top face; 27 points on four solved pictures: 0.1 mm off on average, single ones up to 1.0",
    0.3,
)
BAND = photo(5.1, "REAR", "lower edge of the upright red band, 16.9 mm under the top face", 0.3)
SHOULDER = photo(19.8, "REAR+FRONT", "lower edge of the bevel, 2.2 mm under the top face", 0.3)
P.identity = dict(
    brand="Akai Professional",
    model="MIDImix",
    maker="inMusic Brands",
    category="controller",
    what="USB mixer controller for music programs",
    decks=0,
    mixer_channels=8,
    year_released=tp(2015, "HERO", "press pictures and trade fair news of April 2015 (digitaldjtips.com, djtechtools.com)"),
    status="product page of the maker still open in December 2026",
    colours=["black over red"],
)
FEET = [("rear_left", 22.0, 22.0), ("rear_right", 217.0, 22.0), ("front_left", 22.0, 179.0), ("front_right", 217.0, 179.0)]
P.body(
    W,
    D,
    H,
    UNDER,
    corner_r=T(7.03, "plan corner of the outer line"),
    published=dict(
        width_mm=W,
        depth_mm=D,
        height_mm=pub(30, "G18", "1.2 in; desk to the top of the knobs"),
        weight_kg=pub(0.7, "G18", "1.5 lb"),
    ),
    measured=dict(
        flat_underside_above_desk_mm=UNDER,
        red_band_lower_edge_above_desk_mm=BAND,
        joint_above_desk_mm=JOINT,
        bevel_lower_edge_above_desk_mm=SHOULDER,
        knob_top_above_desk_mm=H + KNOB_H,
        knob_bar_top_above_desk_mm=H + BAR_H,
        key_top_above_desk_mm=H + Hh(2.2, "keys"),
        fader_cap_top_above_desk_mm=H + Hh(4.2, "fader caps"),
        top_edge_bevel_w_mm=T(2.01, "between the second and the third outline"),
        wall_lean_mm=T(0.47, "the walls lean in by this much from the joint to the bevel"),
    ),
    feet=dict(
        count=4,
        centres_mm=[[x, y] for _, x, y in FEET],
        note="ESTIMATE: no picture of the underside exists online; only their height (the gap under the case) follows from the published 30 mm",
    ),
    engine=dict(
        body_color="#1a1b1d",
        face_color="#1a1b1d",
        top_color="#1d1e20",
        legend_color="#f0f1f2",
        legend_dim_color="#1a1b1d",
        top_roughness=0.6,
        top_metalness=0.0,
        lower_case_color="#d9201f",
        edge_round_mm=0.4,
    ),
)
P.materials = [
    dict(
        part="upper half",
        material="ABS (est)",
        finish="satin black, very fine even grain",
        color="#1d1e20",
        src="USED_B",
        note="reads #202123 on the shaded wall, #3f4140 where the lamp shines on the top",
    ),
    dict(
        part="lower half",
        material="ABS (est)",
        finish="satin red, coloured through",
        color="#d9201f",
        src="REAR",
        note="reads #ee2424 on the maker picture, #7d2d2b in the dim photo USED_B",
    ),
    dict(
        part="keys",
        material="translucent plastic or silicone rubber (est)",
        finish="satin, milky light grey",
        color="#c2cccc",
        src="RED",
        note="reads #bac4c0 to #c6d0d3 on three keys",
    ),
    dict(
        part="knobs and fader caps",
        material="ABS (est)",
        finish="knob sides glossy black, knob top dull; caps satin to glossy",
        color="#17181a",
        src="USED_4K",
    ),
]
P.specs = dict(
    power="over USB, no other supply",
    knobs="24 knobs, 270 degrees",
    faders="8 channel faders and 1 master fader, 30 mm",
    keys="8 MUTE, 1 SOLO, 8 REC ARM, 2 BANK, 1 SEND ALL",
    weight_kg=0.7,
    in_the_box="MIDImix, USB cable, software card, user guide, safety booklet",
)
P.io = [dict(panel="rear", what="USB type B", count=1), dict(panel="rear", what="security lock slot", count=1)]
P.check(
    "depth of the drawn outline, with the scale set by the width of 239 mm",
    T(200.84, "outer line; the page is squeezed by 0.9 % in one direction, put right on 48 round knobs"),
    201,
    "G18",
    0.5,
)
P.check(
    "width against depth of the body on the straight picture",
    photo(1.189, "TOP", "outline found as the steepest edge", 0.01),
    239 / 201,
    "G18",
    0.6,
)
P.check(
    "travel of the faders: first to last cap seen on the maker pictures",
    photo(30.36, "HERO+G5", "cap middles y 156.42 (master) and 186.78 (drawing)", 0.4),
    30,
    "G18",
    2,
)

# ---- 3. pieces -----------------------------------------------------------------------------------------------------------
WHITE, BLACK, RED, FACE, MILK, GLOSS = "#f0f1f2", "#0c0c0d", "#d9201f", "#1d1e20", "#c2cccc", "#17181a"
AMBER, REDLIT = "#ffa531", "#ff3f5c"


def bodies(id, solids, assumed=(), **k):
    f = P.parts[id]["profile"] = P.parts[id]["profile"] or dict(kind="solids", c="photo", src="G5+HERO", tol=0.3)
    f.update(solids=solids, **k)
    if assumed:
        f["assumed"] = list(assumed)


flip = lambda L: [[-a, b] for a, b in L[::-1]]
w, d, h, jt, bd, ub, sh = float(W), float(D), float(H), float(JOINT), float(BAND), float(UNDER), float(SHOULDER)
cx, cy = lambda x: round(float(x) - w / 2, 3), lambda y: round(float(y) - d / 2, 3)
USBX, USBZ = T(24.10, "middle of the socket, x 18.08 to 30.13; the rear picture says 23.8"), photo(
    12.94, "REAR", "middle of the metal frame", 0.3
)
LOCKX, LOCKZ = T(49.31, "x 45.80 to 52.83; the rear picture says 49.05"), photo(14.47, "REAR", "middle of the slot", 0.3)

P.part(
    "lower_case",
    "Lower half of the case, red",
    "chassis",
    dict(w=W, d=D, h=JOINT - UNDER),
    dims=dict(
        band_h=photo(3.6, "REAR", "upright red band under the joint", 0.3),
        band_lean=photo(0.5, "REAR+WOOD_B", "the band leans in by this much toward its lower edge", 0.3),
        slope_run=photo(6.5, "REAR+WOOD_B", "from the band to the flat underside", 0.8),
        slope_rise=photo(3.0, "REAR", "from the band to the flat underside", 0.5),
        corner_r=T(7.03, "plan corner"),
        usb_notch_w=photo(13.3, "REAR", "notch in the upper edge for the socket", 0.3),
        usb_notch_depth=photo(1.3, "REAR", "below the joint", 0.3),
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour=RED,
    finish="satin, coloured through",
    detail=[
        "A red band 3.6 mm high runs round all four sides under the black half; below it the case turns in by a flat slope to the underside, so from above only the thin red line shows.",
        "The band has one notch, under the USB socket.",
        "The underside itself is not shown on any picture that was found.",
    ],
    refs=[
        ("REAR", "band, slope and notch"),
        ("HERO", "band on the front and the right end"),
        ("FRONT", "band on the front"),
        ("USED_B", "band of a real unit"),
        ("WOOD_B", "band and slope of a real unit"),
    ],
    build=[
        "Rounded rectangle 239 x 201 mm, corner radius 7, from z 5.1 to 8.7, leaning in by 0.5 mm at its lower edge.",
        "Slope in by 6.5 mm down to the flat underside at z 2.1.",
        "Notch 13.3 x 1.3 mm in the upper edge of the rear wall for the USB socket.",
    ],
    unknown=["underside: screws, vents, labels", "wall thickness", "ribs and posts inside"],
)
bodies(
    "lower_case",
    [
        dict(inset=r2([[7.0, ub], [0.5, bd], [0.12, jt]]), w=w, d=d, r=7.03),
        dict(box=[13.3, 12, 8], at=[cx(USBX), -d / 2, 7.4], cut=True),
    ]
    + [dict(box=[w - 8, d - 14, 0.3], r=3, at=[0, 3, jt - 0.1], colour="#08080a")],
    ["solid inside", "the dark sheet on it stands for the black inside that shows through slits and gaps"],
    what="heights from the desk, x and y from the middle of the unit",
)

P.part(
    "upper_walls",
    "Upper half of the case, black: the four walls and the bevel round the top",
    "chassis",
    dict(w=W, d=D, h=H - JOINT),
    dims=dict(
        corner_r=T(7.03, "plan corner; 6.55 at the lower edge of the bevel, 4.55 at its upper edge"),
        bevel_w=T(2.01, "between the second and the third outline"),
        bevel_h=photo(2.2, "REAR+FRONT", "top face to the lower edge of the bevel", 0.3),
        lean=T(0.47, "the walls lean in from the joint to the bevel"),
        wall_thickness=est(2.5, "usual wall of a moulded case", 0.8),
        usb_cutout_w=T(12.55, "x 17.83 to 30.37"),
        usb_cutout_top_z=photo(18.4, "REAR", "upper edge of the opening", 0.3),
        lock_slot_w=T(7.03, "opening"),
        lock_slot_h=photo(2.9, "REAR", "opening", 0.2),
        lock_slot_r=photo(1.1, "REAR", "corners", 0.3),
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#1a1b1d",
    finish="satin black, very fine even grain",
    detail=[
        "In the real unit one moulding with top_cover: the line where both bodies meet, at the upper edge of the bevel, must not show as a gap.",
        "A flat bevel of about 45 degrees, 2 mm wide, runs all round the top; its edges are slightly round.",
        "Front and both ends are plain: no print, no screw, no opening.",
        "The rear wall carries the USB socket, the lock slot, their white signs and two groups of silver-white lettering (leave those blank).",
    ],
    refs=[
        ("REAR", "rear wall"),
        ("G5", "three outlines in plan"),
        ("HERO", "front and right end"),
        ("FRONT", "front wall"),
        ("USED_B", "rear wall and bevel of a real unit"),
        ("END", "right end"),
    ],
    build=[
        "Rounded rectangle 239 x 201 mm, corner radius 7, from the joint up; lean the walls in by 0.47 mm.",
        "Bevel 2.0 wide and 2.2 high round the top.",
        "Open below; hollow.",
        "Cut the USB opening (open to the joint) and the lock slot in the rear wall.",
    ],
    unknown=["wall thickness", "ribs and screw posts inside"],
)
bodies(
    "upper_walls",
    [
        dict(inset=r2([[0, jt], [0.47, sh], [0.55, sh + 0.12], [2.4, h - 0.06], [2.48, h]]), w=w, d=d, r=7.03),
        dict(box=[w - 4.96, d - 4.96, 30], r=4.55, at=[0, 0, round(jt - 1, 2)], cut=True),
        dict(box=[12.55, 12, 10.7], r=0.2, at=[cx(USBX), -d / 2, 7.7], cut=True),
        dict(box=[7.03, 2.9, 12], r=1.1, at=[cx(LOCKX), -d / 2 + 6, float(LOCKZ)], axis=[0, -1, 0], cut=True),
    ],
    ["wall thickness 2.48"],
    what="heights from the desk, x and y from the middle of the unit: walls and bevel, hollowed; then the USB opening and the lock slot",
)

P.part(
    "top_cover",
    "Top face of the upper case (flat part, one moulding with upper_walls)",
    "plate",
    dict(
        w=T(234.04, "flat part inside the bevel"),
        d=T(196.04, "flat part inside the bevel; 195.88 drawn"),
        h=est(2.0, "usual wall of a moulded case", 0.7),
        corner_r=T(4.55, "inner outline"),
    ),
    look=dict(type="plate"),
    material="ABS (est)",
    colour=FACE,
    finish="satin black, very fine even grain; white silk-screen print",
    detail=[
        "One opening for each key and knob and nine large ones for the fader wells.",
        "White print: 11 scale dots round every knob (the two at the ends of the scale larger), a name over every key, numbers 1 to 8 and MASTER over the faders, and a double line that joins the eight MUTE keys and SOLO.",
        "No screw, lamp or seam on the whole top.",
    ],
    refs=[
        ("G5", "outline, openings and print"),
        ("TOP", "straight on"),
        ("USED_4K", "real unit straight on, 4032 px"),
        ("USED_B", "natural finish"),
        ("HERO", "at an angle"),
    ],
    build=[
        "Flat plate, flush in upper_walls and joined with them.",
        "Cut one opening per control from assembly.json.",
        "Print the white lettering.",
    ],
    unknown=["thickness"],
)

P.part(
    "foot",
    "Foot (estimate)",
    "foot",
    dict(dia=est(12, "never seen; as on the Akai Fire of the same maker", 4), h=UNDER),
    look=dict(type="foot"),
    material="rubber (est)",
    colour="#121213",
    finish="matt black",
    detail=[
        "Nobody shows the underside online. That the unit stands on something is certain: the case is 27.9 mm high from its flat underside to the highest point and the maker says 30 mm.",
        "Number, shape and place are estimates, taken over from the Akai Fire.",
        "The maker's straight rear picture shows no feet under the red slope: they were painted out, or the real ones are lower or stand further in than here.",
    ],
    refs=[("REAR", "the dark gap under the red slope"), ("G18", "height of 30 mm")],
    build=["Plain round foot with a small bevel. Replace it when a photo from below turns up."],
    unknown=["number", "shape", "place", "size"],
)
bodies(
    "foot", [dict(rz=r2([[0, 0], [5.5, 0], [6, 0.5], [6, ub], [0, ub]]))], ["every number except the height"], c="est", src=None
)

# fader well and cap
P.part(
    "fader_well",
    "Sunk field for one fader, with its slot (part of the top moulding)",
    "fader_slot",
    dict(
        w=T(20.25, "upper rim"),
        d=T(50.38, "upper rim"),
        h=est(4.0, "depth of 2.5 plus a wall of 1.5", 0.8),
        corner_r=T(2.59, "upper rim"),
    ),
    dims=dict(
        opening_w=T(20.25, "upper rim"),
        opening_d=T(50.38, "upper rim"),
        opening_corner_r=T(2.59, "upper rim"),
        floor_w=T(15.71, "flat floor"),
        floor_d=T(45.84, "flat floor"),
        floor_corner_r=T(0.32, "flat floor"),
        depth=photo(2.5, "HERO+USED_L", "floor under the top face", 0.5),
        slot_w=T(3.06, "slit"),
        slot_l=photo(
            37.2,
            "G5+TOP",
            "slit, y 153.12 to 190.32; its front end is hidden by the cap in the drawing and was read on the picture",
            0.3,
        ),
    ),
    look=dict(type="fader_slot"),
    material="part of the upper case",
    colour="#1a1b1c",
    finish="as the top face; the sloping sides catch the light at the left and at the front",
    detail=[
        "The four sides slope in by 2.3 mm over a depth of about 2.5 mm to a flat floor.",
        "The slit is black inside; used units show dust in it.",
        "Listed by itself only for the shape: there is no joint to the top face.",
    ],
    refs=[
        ("G5", "rim, floor and slit"),
        ("HERO", "slopes, floor and slit at an angle"),
        ("USED_4K", "real unit straight on"),
        ("RED", "slits of a real unit"),
        ("USED_L", "real unit, close"),
    ],
    build=[
        "Opening 20.25 x 50.38 mm, corner radius 2.6.",
        "Sides sloping in to a floor of 15.7 x 45.8 mm, 2.5 mm down.",
        "Slit 3.06 x 37.2 mm in the middle.",
    ],
    unknown=["what lies under the slit"],
)
bodies(
    "fader_well",
    [
        dict(box=[20.25, 50.38, 4.0], r=2.59),
        dict(inset=[[2.27, 1.5], [0, 4.0], [0, 6.0]], w=20.25, d=50.38, r=2.59, cut=True),
        dict(box=[3.06, 37.2, 10], r=0.1, at=[0, 0, -3], cut=True),
    ],
    ["1.5 of wall below the floor"],
    what="heights from the lower side of the floor, 4.0 mm under the top face",
)

HALF = [
    [-7.53, -1.0],
    [-7.35, 0.6],
    [-6.95, 0.95],
    [-6.6, 1.0],
    [-4.95, 1.0],
    [-4.6, 0.95],
    [-4.3, 0.75],
    [-3.6, 1.9],
    [-2.75, 3.4],
    [-2.2, 4.0],
    [-1.76, 4.2],
]
P.part(
    "fader_cap",
    "Fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=T(15.06, "foot, left to right"),
            d=T(15.06, "foot, rear to front"),
            h=Hh(
                4.2,
                "highest part above the top face: 3.9 to 4.7 from two solved pictures, 4.1 from the rear",
                0.3,
                "HERO+FRONT+REAR",
            ),
            color=GLOSS,
            finish="satin to glossy",
            line=True,
            line_color=WHITE,
        )
    ),
    dims=dict(
        ridge_h=Hh(1.0, "front and rear ledge above the top face", 0.4, "HERO+USED_L"),
        ledge_y0=T(4.95, "flat top of the ledge, from the middle of the cap"),
        ledge_y1=T(6.6, "flat top of the ledge"),
        block_top_half_d=T(1.76, "flat top of the raised block"),
        top_w=T(14.06, "raised block"),
        foot_h=Hh(-1.0, "lower edge: 1.0 under the top face, about 1.5 above the floor of the well", 0.5, "HERO"),
        corner_chamfer=T(0.5, "four corners of the foot"),
        line_w=T(1.6, "white line"),
    ),
    look=dict(type="channel_fader", style="block with two ledges"),
    material="ABS (est)",
    colour=GLOSS,
    finish="satin to glossy black; the edges shine as fine bright lines",
    motion=dict(kind="slide", axis="y", travel_mm=pub(30, "G18", "30 mm faders")),
    mount="push fit on the lever of the slide pot (est)",
    detail=[
        "Square in plan. A raised block runs from left to right through the middle; its front and rear walls are slightly hollow and end on a lower ledge at the front and at the rear.",
        "A white line 1.6 mm wide lies across the top of the block from end to end.",
        "The nine caps are alike, the master has no other colour.",
    ],
    refs=[
        ("G5", "plan with nine lines"),
        ("HERO", "nine caps at an angle"),
        ("USED_L", "real caps, close"),
        ("USED_4K", "real caps straight on"),
        ("RED", "real caps in several places"),
        ("REAR", "height"),
    ],
    build=[
        "Pull the side outline (profile.side) across 15.06 mm.",
        "Lean both ends in from 15.06 at the foot to 14.06 mm at the top.",
        "White line 1.6 mm wide across the top, 0.02 mm proud.",
        "Round every edge by 0.15 mm.",
    ],
    unknown=["underside", "lever"],
)
SIDE = r2(HALF + flip(HALF))
PF = [[-7.53, -1.0], [-7.34, 1.0], [-7.03, 4.3]]
bodies(
    "fader_cap",
    [
        dict(box=[15.06, 15.06, 5.4], r=0.5, at=[0, 0, -1.0], within=[dict(side=SIDE, w=20), dict(pts=PF + flip(PF), d=20)]),
        dict(box=[13.95, 1.6, 0.06], r=0.2, at=[0, 0, 4.17], colour=WHITE),
        dict(box=[1.2, 4.0, 5.0], at=[0, 0, -5.5], colour="#0a0a0b"),
    ],
    ["the lever below the cap: 1.2 x 4.0 mm"],
    what="height over the top face; y from the middle of the cap toward the player",
    side=SIDE,
)


# keys
def key(id, name, light, glow, detail, refs):
    lit = light or "#ffffff"
    P.part(
        id,
        name,
        "button",
        dict(
            w=T(10.44, "foot"),
            d=T(5.52, "foot"),
            h=Hh(2.2, "flat top above the top face: 1.96 and 2.18 from the rear, 2.0 to 2.5 on HERO", 0.3),
            corner_r=T(0.85, "foot"),
        ),
        dims=dict(
            opening_w=T(11.47, "opening in the top"),
            opening_d=T(6.54, "opening in the top"),
            opening_corner_r=T(1.36, "opening in the top"),
            top_w=T(9.44, "flat top"),
            top_d=T(4.52, "flat top"),
            edge_w=T(0.5, "round edge between side and top"),
        ),
        look=dict(type="button", style="rect", cap_color=MILK, light=lit, hole=dict(w=11.47, d=6.54)),
        material="translucent plastic or silicone rubber (est)",
        colour=f"{MILK} off" + (f", {light} lit" if light else ""),
        finish="satin, milky, soft round edges",
        light=glow,
        motion=dict(kind="press", axis="z", travel_mm=est(0.8, "usual small key, not measured", 0.5)),
        detail=[
            "Small lying tile with a flat top and soft round edges; no print on it.",
            "Off, every key has the same milky light grey.",
        ]
        + detail,
        refs=refs,
        build=[
            "Rounded box 10.44 x 5.52 mm, corner radius 0.85.",
            "Round the upper edge by 0.5 mm.",
            "Stands in an opening 0.5 mm larger on every side.",
        ],
        unknown=["switch under it", "shape below the top face"],
    )
    bodies(
        id,
        [dict(inset=[[0, -2.0], [0, 1.2], [0.06, 1.55], [0.2, 1.9], [0.35, 2.1], [0.5, 2.2]], w=10.44, d=5.52, r=0.85)],
        ["reaches 2.0 below the top face"],
    )


KR = [("G5", "plan with three outlines"), ("USED_4K", "off, straight on, 4032 px"), ("USED_B", "off, at an angle")]
key(
    "key_amber",
    "Key lit amber (MUTE, BANK)",
    AMBER,
    dict(
        colour=AMBER,
        where="the whole cap glows, a little lighter in the middle",
        states=["amber", "off"],
        source="G18: amber-backlit; HERO",
    ),
    ["Lit, the picture reads #fcb97e in the middle and stronger orange at the edge."],
    KR + [("HERO", "lit"), ("HANDS", "lit and off side by side")],
)
key(
    "key_red",
    "Key lit red (REC ARM)",
    REDLIT,
    dict(
        colour=REDLIT,
        where="the whole cap glows, pink in the middle, red at the edge",
        states=["red", "off"],
        source="G18: red-backlit; HERO",
    ),
    ["Lit, the picture reads #f37893 in the middle and red at the edge."],
    KR + [("HERO", "lit"), ("HANDS", "lit and off side by side")],
)
key(
    "key_plain",
    "Key without a light (SOLO, SEND ALL)",
    None,
    None,
    ["The guide names no light for it, and it is grey on every picture."],
    KR + [("HERO", "SOLO and SEND ALL grey while the others are lit")],
)

# knob
KRZ = [
    [0, 0],
    [7.53, 0],
    [7.5, 0.25],
    [7.07, 0.73],
    [6.44, 1.87],
    [5.89, 3.25],
    [5.45, 5.0],
    [5.2, 6.7],
    [5.02, 7.3],
    [4.8, 7.6],
    [0, 7.6],
]
BAR_SIDE = [
    [1.25, 6.8],
    [1.25, 8.0],
    [-5.9, 8.0],
    [-6.3, 7.85],
    [-6.45, 7.4],
    [-6.4, 5.0],
    [-6.5, 3.2],
    [-6.75, 2.1],
    [-6.95, 1.3],
    [-4.6, 1.3],
    [-4.6, 6.8],
]
BAR_BACK = [
    [-0.12, 1.25],
    [-0.55, 2.1],
    [-0.85, 3.2],
    [-1.0, 5.0],
    [-1.02, 8.1],
    [1.02, 8.1],
    [1.0, 5.0],
    [0.85, 3.2],
    [0.55, 2.1],
    [0.12, 1.25],
]
BAR_TOP = [[-1.02, 0.23], [-1.02, -8], [1.02, -8], [1.02, 0.23]] + r2(
    [1.02 * cos(a), 0.23 + 1.02 * sin(a)] for a in range(15, 180, 15)
)


def rad(z):
    return next(
        a[0] + (b[0] - a[0]) * (z - a[1]) / (b[1] - a[1]) for a, b in zip(KRZ[1:], KRZ[2:]) if a[1] <= z <= b[1] and b[1] > a[1]
    )


GR = [[4.85, 7.9], [4.98, 7.2]] + [
    [round(rad(z) + o, 2), z] for z, o in ((6.5, 0.02), (5.5, 0.1), (4.5, 0.2), (3.6, 0.32), (3.0, 0.42))
]  # middle line of a groove: radius, height
P.part(
    "knob",
    "Knob",
    "knob",
    dict(dia=T(15.06, "skirt, lower edge"), h=KNOB_H, top_dia=photo(9.6, "HERO+USED_L", "flat top", 0.4)),
    dims=dict(
        opening_dia=T(16.5, "opening in the top round the skirt"),
        dia_at_5=photo(10.9, "REAR+HERO", "side outline 5.0 above the top face", 0.3),
        bar_top_h=BAR_H,
        bar_w=T(2.04, "white bar"),
        bar_front_end=photo(
            1.25, "HERO+TOP+USED_L", "round end this far in front of the axis; the drawing shows 2.0 with square corners", 0.2
        ),
        bar_rear_reach=photo(6.45, "HERO+USED_L", "shoulder of the bar, 1.4 mm outside the edge of the flat top", 0.3),
        bar_tip_h=photo(1.3, "REAR", "pointed lower end of the bar", 0.3),
        groove_count=photo(
            18,
            "REAR",
            "one every 20 degrees counted from the bar: seen at 20, 40 and 60 degrees on both sides of it on two knobs; the bar takes the place of one, so 17 show",
            0,
        ),
        groove_w=photo(0.6, "REAR", "at the top edge; each runs out in a point", 0.25),
        groove_depth=est(0.35, "half its width; the edge of the top looks scalloped by about that much", 0.2),
        groove_low_end=photo(3.3, "REAR", "ends of the grooves lie 3.1 to 4.7 above the top face", 0.8),
    ),
    profile=dict(kind="revolve", what="height over the top face", rz=KRZ, c="photo", src="REAR+HERO+USED_L", tol=0.25),
    look=dict(type="knob", style="line", cap_color="#2a2b2d", body_color=GLOSS, indicator_color=WHITE),
    material="ABS (est)",
    colour="#17181a sides, #2a2b2d top",
    finish="glossy black flared side, dull flat top, white bar",
    motion=dict(kind="rotate", axis="z", range_deg=pub(270, "G18", "270 degree knobs"), detents=None),
    mount="push fit on the shaft of a pot (est)",
    detail=[
        "Short knob with a flared, hollow side like a bell: 15.1 mm at the foot, 10.4 mm near the top, then a small bevel to the flat dull top.",
        "Short V-shaped grooves cut the upper edge every 20 degrees and run out halfway down the side, so the edge of the top looks slightly toothed.",
        "A raised white bar starts just past the middle of the top, reaches 1.4 mm out over the edge and runs down the side to a point near the foot; from the rear it looks like a tie.",
        "The drawing in the guide shows ten fine ribs on the left and right only; no picture shows them, so the grooves of the pictures are followed.",
        "It stands in a round opening of the cover that shows as a dark ring 0.7 mm wide.",
    ],
    refs=[
        ("G5", "plan"),
        ("REAR", "side outline, grooves and bar from behind"),
        ("HERO", "side outline and bar"),
        ("TOP", "top, bar and grooves"),
        ("USED_L", "real knobs close up: toothed edge and bar"),
        ("USED_B", "real knobs from the rear, close"),
        ("USED_4K", "real knobs straight on"),
        ("CLOSE", "low view"),
    ],
    build=[
        "Revolve the profile.",
        "Cut 17 grooves along profile.grooves with a round or V cutter 0.66 mm wide.",
        "White bar: side outline profile.bar.side, narrowed to a point by profile.bar.back, round front end.",
        "Opening 16.5 mm.",
    ],
    unknown=["shaft", "underside"],
)
bodies(
    "knob",
    [dict(rz=KRZ)]
    + [dict(path=r2([r * sin(20 * n), -r * cos(20 * n), z] for r, z in GR), dia=0.66, cut=True) for n in range(1, 18)]
    + [dict(side=BAR_SIDE, w=2.04, within=[dict(pts=BAR_BACK, d=20), dict(xy=BAR_TOP, h=9)], colour=WHITE)]
    + [dict(cyl=[4.0, 2.2], at=[0, 0, -2.1], colour="#0a0a0b")],
    ["collar below the skirt 4.0 mm wide"],
    grooves=dict(middle_line_radius_height=r2(GR), step_deg=20, count=17, first_deg=20, cutter_dia=0.66),
    bar=dict(
        side=BAR_SIDE,
        back=BAR_BACK,
        top=BAR_TOP,
        note="side: y toward the player and height; back: x and height; top: x and y. The bar points to the rear when the knob stands in the middle",
    ),
)

# rear
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=T(12.05, "metal frame"),
        hgt=photo(10.76, "REAR", "metal frame", 0.3),
        protrude=T(0.2, "its face stands this much behind the line of the joint", 0.15),
    ),
    dims=dict(
        cutout_w=T(12.55, "opening in the case"),
        mouth_w=photo(9.18, "REAR", "opening for the plug", 0.25),
        mouth_h=photo(8.17, "REAR", "opening for the plug", 0.25),
        mouth_corner=photo(1.8, "REAR", "both upper corners cut", 0.25),
        tongue_w=photo(5.65, "REAR", "tongue", 0.25),
        tongue_h=photo(2.84, "REAR", "tongue", 0.25),
    ),
    look=dict(type="socket", style="usb_b"),
    standard="usb-b-receptacle",
    material="metal frame, black plastic inside",
    colour="#c9cbcd frame, #0f0f10 inside",
    finish="bright metal frame, black mouth",
    detail=[
        "The frame reaches 1.1 mm down into the notch of the red half.",
        "The plug opening has its two upper corners cut at 45 degrees; the tongue stands a little above its middle.",
    ],
    refs=[
        ("REAR", "straight on"),
        ("G5", "plan: width and how far it stands out"),
        ("USED_B", "real unit"),
        ("WOOD_B", "real unit"),
    ],
    build=["Metal frame 12.05 x 10.8 mm, black insert, plug opening 9.2 x 8.2 mm with cut upper corners, tongue 5.7 x 2.8 mm."],
    unknown=["how deep the mouth is"],
)
MOUTH = [[-4.59, 3.8], [-4.59, -2.35], [-2.93, -4.37], [2.93, -4.37], [4.59, -2.35], [4.59, 3.8]]
bodies(
    "usb_b",
    [
        dict(box=[12.05, 10.76, 0.8], r=0.4, at=[0, 0, -0.6], colour="#c9cbcd", metal=True),
        dict(box=[11.9, 10.6, 9.0], r=0.4, at=[0, 0, -9.6], colour="#0f0f10"),
        dict(xy=MOUTH, h=10.0, at=[0, 0, -9.0], cut=True),
        dict(box=[5.65, 2.84, 7.5], r=0.2, at=[0, -0.6, -9.1], colour="#2b2c2e"),
    ],
    ["depth of the mouth 9"],
)
P.part(
    "lock_slot",
    "Security lock slot",
    "socket",
    dict(w=T(7.03, "opening"), hgt=photo(2.9, "REAR", "opening", 0.2), recess=est(3, "usual depth behind such a slot", 1.5)),
    dims=dict(corner_r=photo(1.1, "REAR", "corners", 0.3)),
    look=dict(type="socket", style="kensington"),
    standard="kensington_slot",
    material="opening in the upper half",
    colour="#050505",
    finish="dark opening",
    detail=["A plain lying slot with well rounded corners."],
    refs=[("REAR", "straight on"), ("G5", "place in plan"), ("USED_B", "real unit")],
    build=["Slot 7.0 x 2.9 mm, corner radius 1.1, cut in the rear wall."],
    unknown=["what lies behind it"],
)
bodies(
    "lock_slot", [dict(box=[7.6, 3.4, 0.2], r=1.1, at=[0, 0, -3.0])], ["a dark sheet 3 mm behind the wall stands for the inside"]
)

# ---- 4. places -----------------------------------------------------------------------------------------------------------
P.place("lower_case", "case.lower", W / 2, D / 2, 0)
P.place("upper_walls", "case.upper", W / 2, D / 2, 0)
P.place("top_cover", "case.top", W / 2, D / 2, H - 2.0)
for n, x, y in FEET:
    P.place(
        "foot",
        f"foot.{n}",
        est(x, "as on the Akai Fire, a good way in from the corner", 12),
        est(y, "as on the Akai Fire, a good way in from the corner", 12),
        0,
    )
X = [19.08, 44.19, 69.29, 94.40, 119.50, 144.61, 169.71, 194.81]
XM = 219.92
KY = [28.13, 60.27, 92.42]
CAPY = [185.26, 182.64, 179.22, 174.95, 170.95, 167.0, 163.24, 159.55]
xx = lambda x: T(x, "middle")


def fader(id, x, y, name, sec, label, ref):
    P.place("fader_well", f"well.{id}", xx(x), T(171.72, "middle"), H - 4.0)
    P.put(
        "fader_cap",
        f"fader.{id}",
        (
            xx(x),
            photo(
                y,
                "HERO",
                "where the cap stands on the maker picture (up to 1.4 mm elsewhere on TOP); it slides from 156.7 to 186.7",
                0.2,
            ),
        ),
        sec,
        name,
        label=label,
        manual_ref=ref,
        slot=dict(x=xx(x), y0=T(153.12, "rear end"), y1=photo(190.32, "TOP", "front end", 0.2), w=T(3.06, "")),
        travel=dict(y0=156.7, y1=186.7, counts="the white line"),
    )


for i, x in enumerate(X):
    n = i + 1
    sec = f"channel_{n}"
    for r, y in enumerate(KY, 1):
        P.put(
            "knob",
            f"knob.{n}_{r}",
            (xx(x), T(y, "middle of its printed scale")),
            sec,
            f"Knob, channel {n}, row {r}",
            manual_ref="3",
        )
    P.put(
        "key_amber",
        f"mute.{n}",
        (xx(x), T(119.5, "middle")),
        sec,
        f"Mute, channel {n}",
        label="MUTE",
        manual_ref="4",
        light=AMBER,
    )
    P.put(
        "key_red",
        f"rec_arm.{n}",
        (xx(x), T(135.96, "middle")),
        sec,
        f"Record arm, channel {n}",
        label="REC ARM",
        manual_ref="6",
        light=REDLIT,
    )
    fader(str(n), x, CAPY[i], f"Fader, channel {n}", sec, str(n), "7")
P.put("key_plain", "key.send_all", (xx(XM), T(28.11, "middle")), "master", "Send all", label="SEND ALL", manual_ref="10")
P.put(
    "key_amber",
    "key.bank_left",
    (xx(XM), T(60.27, "middle")),
    "master",
    "Bank left",
    label="BANK LEFT",
    manual_ref="9",
    light=AMBER,
)
P.put(
    "key_amber",
    "key.bank_right",
    (xx(XM), T(92.42, "middle")),
    "master",
    "Bank right",
    label="BANK RIGHT",
    manual_ref="9",
    light=AMBER,
)
P.put("key_plain", "key.solo", (xx(XM), T(119.5, "middle")), "master", "Solo", label="SOLO", manual_ref="5")
fader("master", XM, 156.42, "Master fader", "master", "MASTER", "8")
P.put(
    "usb_b",
    "rear.usb",
    (USBX, USBZ),
    "rear",
    "USB to the computer, also the power supply",
    face="rear",
    label="USB",
    manual_ref="1",
)
P.put("lock_slot", "rear.lock", (LOCKX, LOCKZ), "rear", "Security lock slot", face="rear", manual_ref="2")

# ---- 5. printing: boxes round the letters, read from the letter outlines of the drawing ---------------------------------------
t = lambda s, *b, **k: P.text(s, list(b), k.pop("src", "G5"), color=WHITE, **k)
MUTEX = [
    (15.58, 22.51),
    (40.82, 47.75),
    (65.71, 72.63),
    (90.95, 97.87),
    (115.84, 122.76),
    (141.08, 148.0),
    (166.32, 173.24),
    (191.56, 198.48),
]
ARMX = [
    (13.21, 24.8),
    (38.45, 50.04),
    (63.34, 74.93),
    (88.58, 100.17),
    (113.46, 125.06),
    (138.7, 150.29),
    (163.94, 175.54),
    (189.19, 200.78),
]
NUMX = [
    (18.52, 19.3),
    (43.59, 44.86),
    (68.46, 69.76),
    (93.7, 95.02),
    (118.59, 119.88),
    (143.86, 145.15),
    (169.13, 170.39),
    (194.33, 195.63),
]
for i in range(8):
    t("MUTE", MUTEX[i][0], 112.66, MUTEX[i][1], 114.59)
    t("REC ARM", ARMX[i][0], 129.71, ARMX[i][1], 131.69)
    t(str(i + 1), NUMX[i][0], 142.25, NUMX[i][1], 144.16)
for s, *b in (
    ("SEND ALL", 213.99, 21.84, 226.29, 23.81),
    ("BANK LEFT", 213.37, 53.76, 227.06, 55.65),
    ("BANK RIGHT", 212.51, 85.69, 227.93, 87.67),
    ("SOLO", 216.67, 112.61, 223.54, 114.59),
    ("MASTER", 214.97, 142.2, 225.35, 144.17),
):
    t(s, *b)
for i, x in enumerate(X):
    for y in KY:
        pt = lambda A: r2([x + 9.51 * sin(a), y - 9.51 * cos(a)] for a in A)
        P.print(
            "printed_dots",
            r2([[x - 10.03, y - 10.03], [x + 10.03, y + 5.27]])[0] + r2([[x + 10.03, y + 5.27]])[0],
            "G5",
            points=pt(range(-120, 121, 30)),
            dot_mm=1.03,
            color=WHITE,
            note="scale of a knob: nine dots, every 30 degrees",
        )
        P.print(
            "printed_dots",
            r2([[x - 5.53, y + 7.47], [x + 5.53, y + 9.01]])[0] + r2([[x + 5.53, y + 9.01]])[0],
            "G5",
            points=pt((-150, 150)),
            dot_mm=1.54,
            color=WHITE,
            note="both ends of the scale: larger dots",
        )
for yy in (117.94, 121.08):
    P.print(
        "printed_lines",
        [24.82, round(yy - 0.19, 2), 214.19, round(yy + 0.19, 2)],
        "G5+TOP",
        points=r2([a + 5.735, yy, b - 5.735, yy] for a, b in zip(X, X[1:] + [XM])),
        line_mm=0.37,
        color=WHITE,
        note="double line from key to key, MUTE 1 to SOLO; width read on the straight picture, 0.35 to 0.38",
    )
P.brand([18.6, 6.3, 44.9, 14.5], "G5", "maker logo and lettering, white")
P.brand([178.0, 7.0, 220.3, 13.7], "G5", "model name lettering, white")
P.brand([194.9, 9.7, 222.3, 18.4], "REAR", "maker logo and lettering on the rear wall, silver-white", face="rear")
P.brand([143.7, 10.6, 187.5, 17.7], "REAR", "model name lettering on the rear wall, silver-white", face="rear")
P.brand(
    [41.2, 13.0, 43.9, 16.6],
    "REAR",
    "small white lock sign of the lock maker, a trade mark; a plain padlock of our own may stand here",
    face="rear",
)
P.text("USB", [10.93, 11.51, 16.22, 13.65], "REAR", face="rear", color=WHITE)

# ---- 6. proof and words ----------------------------------------------------------------------------------------------------
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file(
        "TOP",
        "work/flat.json",
        note="faders 1 to 4 stand 0.8 to 1.5 mm further to the rear on this picture than on HERO, whose places are used",
    )
for k, f in (
    ("HERO", "cam-hero"),
    ("FRONT", "cam-front"),
    ("REAR", "cam-rear"),
    ("USED_L", "cam-used-l"),
    ("WOOD_B", "cam-wood-b"),
):
    if os.path.exists(f"{P.raw}/work/{f}.json"):
        P.camera_file(k, f"work/{f}.json")
P.gaps = [
    "bottom: no picture of the underside was found (maker, shops, magazines, second-hand listings on Audiofanzine and Marktplaats; the Japanese auction search showed no listing of it). Feet are an estimate in number, size and place, and the maker's rear picture shows none (painted out, low, or far in); screws, vents and labels are not known. Needs a photo from below.",
    "inside: no teardown, service manual or spare part was found. Boards, posts, switches, pots and wall thickness are not known.",
    "left and right: no straight picture of an end. HERO, TABLE and END show the right end at an angle and FRONT, WOOD_B the left end only at its edge: they look like plain walls with the red band, nothing is seen on them.",
    "front: no straight picture of the front wall. FRONT and HERO show all of it at an angle: plain, nothing on it.",
    "Heights: no side drawing exists. They come from solved cameras and hang on the published height of 30 mm, which the maker rounds to a millimetre: absolute heights are good to 0.6 mm, differences to 0.3 mm.",
    "The published size (239 x 201 x 30 mm) replaces the 239 x 200 x 30 mm that the task listed.",
    "On the maker hero picture the words SEND ALL, BANK LEFT, BANK RIGHT and some REC ARM stand 0.6 to 1.2 mm away from their place on every other picture and on real units: an early artwork. The drawing and the real units were followed.",
]
P.brief = dict(
    summary="Flat black slab, 239 x 201 mm and 22 mm high to the top face, with a 2 mm bevel round the top and a thin red band round its foot. Eight channels with three bell-shaped knobs, two small lit keys and a short fader in a sunk field; a ninth column with SEND ALL, BANK, SOLO and MASTER.",
    start_from="Akai Fire (same maker, same black over red case, grooves and USB socket). Knobs, keys, fader fields and caps are new.",
    new_shapes=[
        "Bell-shaped knob with a white bar that runs over the top and down the side",
        "Square fader cap: raised block with a lower ledge in front and behind, white line",
        "Sunk field with four sloping sides round every fader",
        "Bevel all round the top, 2 mm",
    ],
)
P.play = [
    "Knobs: turn 270 degrees; each sends a value to the music program.",
    "MUTE: mutes the track, lit amber. With SOLO held, the same key solos the track.",
    "SOLO: hold it and press MUTE keys.",
    "REC ARM: readies the track for recording, lit red.",
    "Channel faders 1 to 8 and MASTER: slide 30 mm.",
    "BANK LEFT / RIGHT: moves the eight channels to the next eight tracks.",
    "SEND ALL: sends the place of every knob and fader at once.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
