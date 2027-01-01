"""Reloop Touch packet.  Run: /home/user/envs/measure/bin/python tools/packet.py   (needs the private raw folder; see sources.json)
x from the left, y from the rear edge of the body toward the player, z above the desk; Z(h) = h above the panel."""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "reloop-touch"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
RAW = P.raw
MAN = "manual/rukovodstvo_polzovatelya_reloop_touch.pdf"
P.source(
    "M4",
    MAN,
    page=4,
    title="Reloop user manual p.4: maker artwork, true to scale: top, front and rear with numbers",
    tag="drw",
    tol=0.3,
)
P.source("M5", MAN, page=5, title="Reloop user manual p.5: what the numbered controls are")
P.source("MSPEC", MAN, page=58, title="Reloop user manual: technical data")
P.source(
    "WEB",
    url="https://www.reloop.com/reloop-touch",
    title="Reloop product page: sizes, weight, power supply, fader lengths",
    kind="page",
)
P.source("TP", "djworx_Reloop-Touch_TP.jpg", title="Maker picture, straight-on top view, 2048 px", tag="photo", tol=0.4)
P.source("PP", "djworx_Reloop-Touch_PP.jpg", title="Maker picture, three-quarter view, 2048 px", tag="photo", tol=0.5)
P.source("FR", "djworx_Reloop-Touch_FR.jpg", title="Maker picture, front", tag="photo", tol=0.7)
P.source("BA", "djworx_Reloop-Touch_BA.jpg", title="Maker picture, rear", tag="photo", tol=0.7)
P.source("AB1", "djworx_Reloop-Touch_AB1.jpg", title="Maker picture, angled from the left", tag="photo", tol=0.5)
P.source("AB2", "djworx_Reloop-Touch_AB2.jpg", title="Maker picture, angled from the right", tag="photo", tol=0.5)
P.source("AB4", "djworx_Reloop-Touch_AB4.jpg", title="Maker close-up")
P.source("CONN", "pcdn_Reloop-Touch-Connection-Shot.jpg", title="Maker picture, front and rear above each other")
P.source("B1", "bonedo_001_Reloop_Touch.jpg", title="Real photo, whole unit from the front and above", tag="photo", tol=0.6)
P.source("B6", "bonedo_006_Reloop_Touch.jpg", title="Real photo, whole unit at an angle", tag="photo", tol=0.6)
P.source("B7", "bonedo_07_Reloop_Touch.jpg", title="Real photo, rear from above", tag="photo", tol=0.8)
P.source("B10", "bonedo_010_Reloop_Touch.jpg", title="Real photo, left deck")
P.source("B11", "bonedo_11_Reloop_Touch.jpg", title="Real photo, mixer straight on")
P.source(
    "B12", "bonedo_012_Reloop_Touch.jpg", title="Real photo, channel faders and crossfader straight on", tag="photo", tol=0.5
)
P.source("B13", "bonedo_13_Reloop_Touch.jpg", title="Real photo, fader effects unit straight on")
P.source("B14", "bonedo_014_Reloop_Touch.jpg", title="Real photo, pads and deck keys straight on", tag="photo", tol=0.5)
P.source("B16", "bonedo_16_Reloop_Touch.jpg", title="Real photo, headphone recess in the front wall")
P.source("B27", "bonedo_27_Reloop_Touch_at.jpg", title="Real photo, unit lit, at an angle")
P.source("LIT", "djworx_reloop-touch-8.jpg", title="Real photo, lit pads and keys close up")
P.source("SCR", "djworx_reloop-touch-6.jpg", title="Real photo, the screen")
P.source(
    "BTEXT",
    url="https://www.bonedo.de/artikel/reloop-touch-test/2",
    title="Bonedo review: sizes of jog wheel, pads and faders",
    kind="page",
)
P.source("VDJ", "virtualdj_layout.png", title="VirtualDJ hardware manual: numbered layout")
P.source("VDJR", "virtualdj_rearpanel.png", title="VirtualDJ hardware manual: rear panel")
P.source("VDJF", "virtualdj_Frontpanel.png", title="VirtualDJ hardware manual: front panel")
T = P.drawing("work/top.json", "M4")
TXT = json.load(open(f"{RAW}/work/txt.json"))
S = 1949 / 594.0  # manual artwork: px in one mm
X = lambda px: round(px / S, 2)
Y = lambda py: round((py - 70.4) / S, 2)
R4 = lambda a, b, c, d: [X(a), Y(b), X(c), Y(d)]
at_ = lambda x, y: (
    drw(round(float(x), 2), "M4", "centre in the artwork, scaled by the published width", 0.3),
    drw(round(float(y), 2), "M4", "centre in the artwork", 0.3),
)

# ---- body ------------------------------------------------------------------------------------------------------------------
W = pub(594, "WEB")
D = drw(354.95, "M4", "body without the screen housing, which reaches 21.5 mm further back", 0.4)
FOOT = drw(3.0, "M4", "feet in the front and rear views", 0.4)
H = FOOT + drw(37.6, "M4", "case below the panel, front and rear views; photos give 36.6 to 38.7", 0.6)
h0 = float(H)
Z = lambda h: H + h
MX0, MX1 = drw(210.3, "M4", "seam between left deck and mixer", 0.6), drw(383.1, "M4", "seam between mixer and right deck", 0.6)
P.identity = dict(
    brand="Reloop",
    model="Touch",
    maker="Global Distribution GmbH (Reloop)",
    category="controller",
    decks=4,
    mixer_channels=4,
    year_released=est(
        2017,
        "year of our own list; a DJ TechTools article dated 17 October 2017 in its address presents it as new, the reviews carry pictures filed in January and March 2018; first day of sale not found",
        1,
    ),
    status="discontinued",
    naming='Show as "in the style of a 4-channel controller with a built-in touchscreen"; never as the maker\'s product.',
    colours=["black"],
    size_note="The published 594 x 377 x 43 mm: depth 377 = body 355.0 + 21.5 of the overhanging screen housing; height 43 = desk to the tops of the keys (42.1 measured), without knobs and screen. The maker also states 73 mm with the screen; the artwork gives 80.8.",
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=drw(3.0, "M4", "plan corners", 0.6),
    published=dict(
        width_mm=pub(594, "WEB"),
        depth_mm=pub(377, "WEB", "with the screen housing"),
        height_mm=pub(43, "WEB", "desk to the key tops; knobs and screen stand higher"),
        height_with_screen_mm=pub(73, "WEB", "not reproduced: drawing 80.8, photos about 80"),
        weight_kg=pub(3.7, "WEB"),
    ),
    measured=dict(
        overall_depth_mm=drw(376.4, "M4", "housing rear edge to front edge", 0.4),
        screen_top_above_desk_mm=drw(80.7, "M4", "front and rear views", 0.8),
        wall_slope=dict(
            run_mm=drw(22.0, "M4", "front view, both ends; the same on all four walls in PP and B7", 0.7),
            rise_mm=drw(30.7, "M4", "front view", 0.6),
        ),
        lip_h_mm=drw(6.35, "M4", "vertical edge of the top shell", 0.4),
    ),
    feet=dict(count=4, centres_mm=None, note="two are seen from the front, 29.6 mm wide; place along the depth not seen"),
    engine=dict(
        body_color="#141416",
        face_color="#161618",
        top_color="#19191a",
        legend_color="#e6e8ea",
        legend_dim_color="#7e868c",
        top_roughness=0.5,
        top_metalness=0.0,
    ),
    modules=[dict(id="deck_left", x=[0, 210.3]), dict(id="mixer", x=[210.3, 383.1]), dict(id="deck_right", x=[383.1, 594])],
    seams=[dict(x=210.3), dict(x=383.1)],
)
P.materials = [
    dict(part="top shell", material="ABS plastic", finish="satin black, very fine texture", color="#19191a", src="B12"),
    dict(
        part="lower case",
        material="ABS plastic",
        finish="satin black, a little smoother than the top",
        color="#161618",
        src="B16",
    ),
    dict(part="jog plate", material="aluminium", finish="spun, bright fan highlights", color="#c9cbcd", src="B1"),
    dict(part="screen housing", material="ABS plastic", finish="satin black; the glass is glossy", color="#1a1b1e", src="B7"),
    dict(part="field above the mixer", material="print", finish="slate blue-grey, satin", color="#6b7a84", src="B11"),
]
P.specs = dict(
    power="PSU 12 V, 3 A (supplied)",
    weight_kg=pub(3.7, "WEB"),
    screen="7 inch touchscreen, driven over USB",
    pads="8 RGB pads for each deck",
    software="VirtualDJ LE",
    pitch_fader_mm=pub(50, "WEB"),
    supplied="power supply and USB cable (seen in the review)",
)
P.io = [
    dict(panel="rear", what="power button", count=1),
    dict(panel="rear", what="DC in, 12 V 3 A, centre positive", count=1),
    dict(panel="rear", what="cord clamp with screw", count=1),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="MASTER OUT 2, 6.35 mm jack, R and L", count=2),
    dict(panel="rear", what="MASTER OUT 1, RCA, R and L", count=2),
    dict(panel="rear", what="lock slot", count=1),
    dict(panel="front", what="phones 6.35 mm and 3.5 mm", count=2),
    dict(panel="front", what="microphone, 6.35 mm jack, with level knob", count=1),
]
P.check("overall depth with the screen housing", 376.4, 377, "WEB", 0.5)
P.check("height from the desk to the key tops", h0 + 1.5, 43, "WEB", 3)
P.check("active screen, diagonal in inches", math.hypot(154.35, 85.6) / 25.4, 7.0, "WEB", 1.5)
P.check("jog wheel, widest diameter (the review says 13 cm)", 130.5, 130, "BTEXT", 1)
P.check("performance pad, side (the review says 3 cm)", 30.2, 30, "BTEXT", 1.5)
P.check("channel fader, slot length less the cap foot (the review says 4.5 cm)", 51.1 - 6.0, 45, "BTEXT", 2)
P.check(
    "body width on the straight-on photo after fitting 57 printed marks of the artwork (scale of the photo against the artwork)",
    594.2,
    594,
    "WEB",
    0.5,
)
P.gaps = [
    "No bottom picture was found: number of feet, their place along the depth, screws, vents and the rating plate are not known. Looked for pictures on reloop.com, djworx, bonedo, virtualdj.com, DJ TechTools, Audiofanzine, Chuck Levin's, Bajaao, Digital DJ Tips and in used listings (Yahoo Auctions Japan has none; Reverb, Thomann, B&H, Adorama turn the tool away, their links are kept).",
    "No inside picture, no exploded view and no spare part (SPARES.md) was found for this unit.",
    "No straight left or right picture was found; the end walls are known from the front and rear views and from two angled pictures.",
    "Published height with the screen (73 mm) does not agree with the maker's own artwork (80.8 mm) or the photos (about 80); the artwork is kept.",
    "Published height 43 mm fits the key tops only: the knobs stand 56.9 mm, the screen 80.7 mm above the desk.",
    "The artwork of the manual swaps the two pairs of outputs: it prints RCA over MASTER OUT 2. Every photo and the text show 6.35 mm jacks for MASTER OUT 2 and RCA for MASTER OUT 1; the photos are kept.",
    "Pitch fader: the maker says 50 mm travel, a review 60 mm. The printed scale is 60.1 mm long, the slot 69.6 mm, so 60 mm fits what is seen; the slot and scale are measured, the travel is left open.",
    "Depth of the wells (pitch tray, SLIP and DECK dishes, ring round the jog wheel, EQ switch) is estimated: no picture shows it from the side.",
    "The signs and lines on the rear and front walls lie on the sunk planes, not on the outer edge of the case: level -12.0 behind (y = 12.0), level -20.5 in front (y = 334.5).",
    "All six solved cameras (PP, AB1, AB2, B1, B6, B7) fit only lens-corrected pictures, not the originals at their URLs. The note of each camera in references.json gives the whole recipe: x = u + (u - cx) * k1 * r2, y = v + (v - cy) * k1 * r2, r2 = ((u - cx)^2 + (v - cy)^2) / f^2, from corrected (u, v) to original (x, y), with its own f, cx, cy and k1; no padding, no scaling.",
    "The word POWER on the rear: the packet follows the maker picture BA (12.1 mm wide). On the real photo B7 it is only about 9.6 mm wide, scaled by the socket box, and ends about 1 mm nearer the button; the other rear words agree.",
    "The solved cameras drift at the case corners, because the printed marks end 13 to 37 mm inside the edges: up to 1.0 mm across the view (1.9 mm along the panel) in PP and AB1, up to 3.6 mm in B7 (front corners). The case itself is right: the straight-on photo TP, placed by 56 printed marks alone, puts all its edges within 0.6 mm of 594 x 354.95. Lay a corner over TP, not over an angled picture.",
    "The screen is reported outside the top face because its housing really hangs 21.5 mm over the rear edge.",
    "How far the microphone knob and the power button stand out is estimated.",
    "Thickness of every shell is estimated.",
]

# ---- chassis pieces -----------------------------------------------------------------------------------------------------------
WD, DD = float(W), float(D)
cx, cy = WD / 2, DD / 2
WALLY = drw(12.0, "M4", "socket plane, where the sloping rear wall is met by the top of the lower box", 0.8)
FY = drw(334.5, "M4", "plane of the two front panels: flush with the sloping wall at its foot", 1.0)
ZT = lambda h: round(h0 + h, 2)
P.part(
    "case",
    "Lower case with four sloping walls",
    "chassis",
    dict(w=W, d=D, h=drw(35.6, "M4", "from the foot to the top plate", 0.6)),
    dims=dict(
        bottom_w=drw(550, "M4", "front view", 1.2),
        bottom_d=drw(311, "M4", "from the slope of the walls", 1.6),
        wall_run=drw(22, "M4", "front view", 0.7),
        lip_h=drw(6.35, "M4", "vertical edge", 0.4),
        groove_h=drw(0.6, "M4", "dark line under the lip", 0.3),
        groove_depth=est(0.9, "a dark line in every picture", 0.5),
        front_recess_w=drw(71.5, "M4", "both recesses", 0.8),
        front_recess_top=drw(26.4, "M4", "above the desk; 27.3 in the artwork, 25.8 in FR", 0.8),
        rear_recess_w=drw(172.5, "M4", "upper part", 0.8),
        rear_box_w=drw(178.9, "M4", "lower box that stands out of the slope", 0.8),
    ),
    profile=dict(
        what="frustum under a vertical lip, two recesses in front, one socket bay behind; heights from the desk",
        c="drw",
        src="M4",
        tol=0.6,
        solids=[
            dict(inset=[[22.0, 3.0], [0.9, 33.05], [0.9, 34.25]], w=WD, d=DD, r=3.0),
            dict(inset=[[0, 34.25], [0, 38.5]], w=WD, d=DD, r=3.0),
            dict(inset=[[0, 38.5], [0, 38.6]], w=WD, d=DD, r=3.0, colour="#050506"),
            dict(box=[178.9, 14.0, ZT(-23.9) - 3.0], at=[0, 12.0 + 7.0 - cy, 3.0]),
            dict(box=[172.5, 40, 12.6], at=[0, 12.0 - 20 - cy, ZT(-23.9)], cut=True, colour="#141416"),
            dict(box=[71.7, 40, ZT(-14.2) - 3.9], at=[127.55 - cx, 334.5 + 20 - cy, 3.9], cut=True),
            dict(box=[71.3, 40, ZT(-14.2) - 3.9], at=[466.65 - cx, 334.5 + 20 - cy, 3.9], cut=True),
        ],
    ),
    look=dict(type="chassis"),
    material="ABS plastic",
    colour="#161618",
    finish="satin black, very fine texture",
    detail=[
        "All four walls lean in by 22 mm on 30.7 mm height, so the unit seems to float.",
        "A 6.35 mm high vertical lip of the top shell runs round it; a dark groove 0.6 mm high separates it from the walls.",
        "Both front recesses are cut straight into the sloping wall: their side walls are dark triangles, 14 mm deep at the top and flush at the bottom.",
        "Behind, the lower box with the sockets stands out of the slope; above it the bay is cut into the slope as wide as 172.5 mm.",
    ],
    refs=[
        ("M4", "front and rear views"),
        ("FR", "front wall"),
        ("BA", "rear wall and socket bay"),
        ("B16", "one front recess close up"),
        ("B7", "rear wall from above"),
    ],
    build=[
        "Box with leaning walls (inset 22 mm at the foot).",
        "Vertical lip on top, groove under it.",
        "Cut the two front recesses and the socket bay, add the lower box.",
    ],
    unknown=["wall thickness", "underside: screws, vents, label"],
)
P.part(
    "top_cover",
    "Top plate: two decks and the mixer",
    "plate",
    dict(w=W, d=D, h=est(2.0, "usual wall of a moulded cover", 0.7)),
    dims=dict(seam_x0=MX0, seam_x1=MX1, edge_r=photo(0.7, "B16", "soft upper edge", 0.4)),
    look=dict(type="plate"),
    material="ABS plastic",
    colour="#19191a",
    finish="satin black, fine texture, white and slate-grey print",
    detail=[
        "Two fine seams run from the screen to the front edge between the decks and the mixer.",
        "The slate-grey field with the LOAD keys and the ring round the browse knob is print.",
    ],
    refs=[("M4", "outline, openings, print"), ("TP", "straight on"), ("B12", "seams and finish"), ("B1", "whole top")],
    build=["Flat plate, plan corners 3 mm, soft upper edge.", "Cut the openings from assembly.json.", "Two seams 0.3 mm wide."],
    unknown=["true thickness", "whether the three fields are separate plates"],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(w=drw(29.6, "M4", "front and rear views", 0.6), d=est(12, "only the width is seen", 6), h=FOOT),
    look=dict(type="foot"),
    material="rubber",
    colour="#0c0c0d",
    finish="matt",
    refs=[("M4", "two feet in the front view and in the rear view"), ("FR", "shadow under the case")],
    build=["Flat rubber block; make it an oblong pad until a picture of the underside turns up."],
    unknown=["depth and outline", "how many in the middle"],
)
P.place("case", "case", cx, cy, 0)
P.place("top_cover", "top_cover", cx, cy, H - 2.0)
for i, x in enumerate((drw(71.8, "M4", "front view", 0.8), drw(522.0, "M4", "front view", 0.8))):
    for j, y in enumerate(
        (est(55, "not seen; set in from the sloping wall", 25), est(300, "not seen; set in from the sloping wall", 25))
    ):
        P.place("foot", f"foot_{i}{j}", x, y, 0, parent="case")

# screen housing: leans 19.9 degrees; A = its upper edge
LEAN, YA, ZA = 19.9, -14.75, 40.1
SX0 = drw(206.15, "M4", "left side of the housing", 0.4)
SW, SL = drw(181.7, "M4", "housing, width", 0.4), drw(115.4, "M4", "face of the housing, measured down the slope", 0.8)
P.plane(
    "screen",
    (SX0, drw(YA, "M4", "upper edge of the face", 0.5), Z(drw(ZA, "M4", "front and rear views", 0.8))),
    drw(LEAN, "M4", "drawing 19.9, cameras 20.0 degrees", 0.6),
    (SW, SL),
    "M4",
    "face of the raised touchscreen, stands above the top and hangs over the rear edge",
)
c_, s_ = math.cos(math.radians(LEAN)), math.sin(math.radians(LEAN))
YM, HB = 37.67, 1.5  # middle of the housing along y, how far it goes down behind the body
sd = lambda *q: [[round(y - YM, 2), round(z + HB, 2)] for y, z in q]
A2 = (YA - 2.5 * s_, ZA - 2.5 * c_)
yz0 = A2[0] + A2[1] / math.tan(math.radians(LEAN))
P.part(
    "screen_shell",
    "Screen housing, rear shell",
    "panel",
    dict(
        w=SW,
        d=drw(118.26, "M4", "rear edge to front foot", 0.8),
        h=drw(39.3, "M4", "rear lower edge to the seam at the top", 0.8),
    ),
    dims=dict(
        rear_overhang=drw(21.46, "M4", "behind the body", 0.4),
        side_edge_r=drw(1.8, "M4", "plan corners", 0.5),
        screw_recess_dia=photo(7.7, "BA", "three round-topped recesses", 0.4),
    ),
    profile=dict(
        what="housing seen from its end, pulled along the width; heights from 1.5 mm under the panel",
        c="drw",
        src="M4",
        tol=0.8,
        solids=[
            dict(
                side=sd(A2, (-21.46, 24.2), (-21.46, 10.3), (-9.0, -1.5), (-0.15, -1.5), (-0.15, 0.0), (yz0, 0.0)),
                w=181.7,
                round=1.0,
            ),
            dict(side=sd((88.0, 0), (96.8, 0), (93.9, 1.1), (88.0, 2.0)), w=181.7),
            *[dict(cyl=[7.7, 14.0], at=[dx, -24.0 - YM, 4.6], axis=[0, 1, 0], cut=True) for dx in (-76.4, 0, 76.4)],
            *[dict(box=[7.7, 14.0, 6], at=[dx, -17.0 - YM, -1.4], cut=True) for dx in (-76.4, 0, 76.4)],
        ],
    ),
    look=dict(type="plate"),
    material="ABS plastic",
    colour="#1a1b1e",
    finish="satin black",
    detail=[
        "The housing is fixed: it does not tilt.",
        "Seen from behind it is a plain box, 181.7 mm wide, that overhangs the rear wall; a seam runs round it a few mm below the face.",
        "Three round-topped screw recesses in its lower rear edge.",
    ],
    refs=[
        ("M4", "top, front and rear views"),
        ("B7", "rear and top from above"),
        ("BA", "rear, three screw recesses"),
        ("PP", "front foot of the housing"),
    ],
    build=[
        "Pull the end outline along the width, round the edges 1 mm.",
        "Cut the three screw recesses.",
        "Set the bezel on it with a fine seam.",
    ],
    unknown=["shape of the underside behind the body: read from the rear view only", "how the housing is fixed"],
)
P.place("screen_shell", "screen_shell", cx, drw(YM, "M4", "middle between its rear edge and its foot", 0.5), H - 1.5)
P.part(
    "housing_screw",
    "Screw of the screen housing",
    "screw",
    dict(dia=est(5.5, "fits the 7.7 mm recess", 0.8), h=est(2.0, "usual pan head", 0.5)),
    look=dict(type="screw"),
    material="steel",
    colour="#0f0f10",
    finish="black",
    refs=[("BA", "dark recesses, the head is not clearly seen"), ("B7", "two of the recesses")],
    build=["Pan head with a cross recess, deep in the recess."],
    unknown=["head type"],
)
for i, dx in enumerate((-76.4, 0, 76.4)):
    P.place(
        "housing_screw",
        f"housing_screw_{i}",
        photo(cx + dx, "BA", "three recesses, scaled by the housing", 0.8),
        est(-10.4, "bottom of the recess", 2),
        Z(photo(2.6, "BA", "middle of the recess", 1.2)),
        parent="screen_shell",
        face="rear",
    )
P.part(
    "screen_bezel",
    "Screen housing, front frame",
    "bezel",
    dict(w=SW, d=SL, h=photo(2.5, "B7", "seam below the face", 0.8)),
    dims=dict(window_w=drw(177.3, "M4", "glass", 0.5), window_l=drw(109.9, "M4", "glass, down the slope", 0.8)),
    profile=dict(
        what="flat frame round the glass",
        c="drw",
        src="M4",
        tol=0.6,
        solids=[
            dict(inset=[[0, 0], [0, 1.7], [0.8, 2.5]], w=181.7, d=115.4, r=2.0),
            dict(box=[177.7, 110.3, 3], r=2.0, at=[0, (1.3 + 109.9 / 2) - 57.7, 1.0], cut=True),
        ],
    ),
    look=dict(type="plate"),
    material="ABS plastic",
    colour="#131315",
    finish="satin black",
    refs=[("M4", "frame round the glass"), ("SCR", "frame and glass"), ("PP", "seam")],
    build=["Rounded frame, 2.2 mm wide at the sides, 4.2 mm at the front.", "Let the glass in flush."],
)
P.place(
    "screen_bezel",
    "screen_bezel",
    None,
    None,
    -2.5,
    on="screen",
    uv=(drw(90.85, "M4", "middle", 0.4), drw(57.7, "M4", "middle", 0.6)),
)
P.part(
    "screen_glass",
    "Touch glass",
    "lens",
    dict(
        w=drw(177.3, "M4", "inner outline", 0.5), d=drw(109.9, "M4", "down the slope", 0.8), h=est(1.4, "usual cover glass", 0.5)
    ),
    dims=dict(corner_r=drw(2.0, "M4", "corners", 0.6)),
    look=dict(type="glass"),
    material="glass with a black printed edge",
    colour="#08090b",
    finish="high gloss",
    refs=[("M4", "outline"), ("SCR", "the lit screen"), ("PP", "reflection")],
    profile=dict(
        what="flat glass, black edge print",
        c="drw",
        src="M4",
        tol=0.6,
        solids=[dict(inset=[[0, 0], [0, 1.2], [0.2, 1.4]], w=177.3, d=109.9, r=2.0)],
    ),
    build=["Flat plate, black behind the glass outside the active field."],
    unknown=["thickness"],
)
P.place(
    "screen_glass",
    "screen_glass",
    None,
    None,
    -1.45,
    on="screen",
    uv=(drw(90.85, "M4", "middle", 0.4), drw(56.25, "M4", "middle", 0.6)),
)
P.part(
    "display",
    "Active field of the 7 inch screen",
    "display",
    dict(
        w=drw(154.35, "M4", "active field; cameras 154.2 to 154.5", 0.4),
        d=photo(85.6, "PP+AB1", "down the slope, two solved cameras", 0.5),
        h=est(0.1, "a picture under the glass, modelled as a thin film", 0.1),
    ),
    look=dict(type="display"),
    material="LCD",
    colour="#0c1420",
    finish="glossy, under the glass",
    detail=[
        "Shows the software: two waveforms side by side on top, one deck block for each side, a mixer strip, a browser list below. Draw a neutral DJ screen, no maker or software logo."
    ],
    light=dict(colour="#5aa0ff", where="whole field"),
    refs=[("SCR", "screen content"), ("B27", "lit screen at an angle"), ("M4", "place")],
    build=["Emissive picture 0.1 mm above the black edge print, or 1.5 mm under the glass."],
)
P.put(
    "display",
    "screen",
    None,
    "screen",
    "7 inch touchscreen",
    on="screen",
    uv=(drw(90.7, "M4", "middle of the active field", 0.4), photo(53.6, "PP+AB1", "middle of the active field", 0.6)),
    h_seat=0.0,
)

# ---- control pieces -------------------------------------------------------------------------------------------------------------
LIGHT = dict(
    lime="#c9dd2e", white="#f1f4f6", blue="#2f8dff", yellow="#f3e33a", orange="#ff8a3c", green="#3fcf6a", amber="#ff9a2e"
)
KH = photo(1.5, "PP+AB1+B7", "upper edge matched on solved pictures: 0.6 to 2.0", 0.5)


def key(id, name, w, d, light, refs, gap=0.6, rim=1.25, **kw):
    """framed key: a translucent body whose sides lean in; a dark printed face leaves a light frame"""
    ww, dd, hh = float(w), float(d), float(KH)
    P.part(
        id,
        name,
        "button",
        dict(w=w, d=d, h=KH),
        dims=dict(
            opening_w=w + gap,
            opening_d=d + gap,
            top_w=w - 1.1,
            top_d=d - 1.1,
            face_print_w=w - rim * 2,
            face_print_d=d - rim * 2,
            frame_w=photo(0.75, "B14", "light frame round the dark face", 0.25),
        ),
        profile=dict(
            what="key with sides that lean in, dark face inside a light frame",
            c="photo",
            src="B14",
            tol=0.4,
            solids=[
                dict(inset=[[0, -1.6], [0, 0.35], [0.45, 1.3], [0.6, hh]], w=ww, d=dd, r=0.5, colour=light, glow=0.35),
                dict(box=[ww - 2 * rim, dd - 2 * rim, 0.03], r=0.25, at=[0, 0, hh], colour="#19191b"),
            ],
        ),
        look=dict(type="button", style="framed", light=light, cap_color="#1a1a1c"),
        light=dict(colour=light, where="body, frame and lettering glow; the printed face stays dark"),
        material="translucent plastic with a printed dark face",
        colour=light,
        finish="satin",
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "short click key", 0.3)),
        refs=refs,
        detail=[
            "Off, the body, the frame and the lettering are a dull grey (about #6d7378); the colour comes only from the light."
        ]
        + kw.pop("detail", []),
        build=[
            "Rounded block, sides lean in 0.6 mm.",
            "Dark printed face, light frame 0.75 mm wide left round it.",
            "Opening 0.3 mm larger all round.",
        ],
        **kw,
    )


ph = lambda v, w, tol=0.35: photo(v, "TP", w + ", foot of the key on the straight picture", tol)
key(
    "key_bend",
    "Pitch bend key",
    ph(15.6, "width"),
    ph(11.4, "depth"),
    LIGHT["lime"],
    [("M4", "plan"), ("TP", "foot"), ("AB2", "side"), ("LIT", "close up")],
)
key(
    "key_shift",
    "SHIFT key",
    ph(30.6, "width"),
    ph(9.6, "depth"),
    LIGHT["white"],
    [("M4", "plan"), ("TP", "lettering upper left"), ("B6", "off")],
)
key(
    "key_mode",
    "Blue key: MODE and the FX ON keys",
    ph(30.9, "width"),
    ph(9.9, "depth"),
    LIGHT["blue"],
    [("M4", "plan"), ("LIT", "blue keys close up"), ("B14", "off")],
)
key(
    "key_sync",
    "SYNC key",
    ph(37.6, "width"),
    ph(14.4, "depth"),
    LIGHT["yellow"],
    [("M4", "plan"), ("LIT", "close up"), ("B14", "off")],
)
key(
    "key_cue",
    "CUE key",
    ph(37.6, "width"),
    ph(30.4, "depth"),
    LIGHT["orange"],
    [("M4", "plan"), ("LIT", "close up"), ("B14", "off")],
)
key(
    "key_play",
    "PLAY/PAUSE key",
    ph(37.6, "width"),
    ph(30.4, "depth"),
    LIGHT["green"],
    [("M4", "plan"), ("LIT", "close up"), ("B14", "off")],
)
key(
    "key_pad_mode",
    "Orange key: PAD MODE and PARAM",
    ph(30.9, "width"),
    ph(9.9, "depth"),
    LIGHT["orange"],
    [("M4", "plan"), ("TP", "lit"), ("B14", "off")],
)
key(
    "key_load",
    "LOAD key",
    ph(25.4, "width"),
    ph(10.3, "depth"),
    LIGHT["lime"],
    [("M4", "plan"), ("AB2", "side"), ("B11", "off, dark gap at both short sides")],
    gap=0.9,
)
key(
    "key_ch",
    "Headphone key CH 1 to 4",
    ph(25.6, "width"),
    ph(10.1, "depth"),
    LIGHT["orange"],
    [("M4", "plan"), ("TP", "lit"), ("B12", "off")],
)
key("key_back", "BACK key", ph(13.0, "width"), ph(7.7, "depth"), LIGHT["white"], [("M4", "plan"), ("B11", "off"), ("PP", "side")])
P.part(
    "pad",
    "Performance pad",
    "pad",
    dict(
        w=photo(30.2, "B14", "straight-on photo and TP; the artwork has 29.9", 0.3),
        d=photo(30.1, "B14", "straight-on photo and TP", 0.3),
        h=photo(1.5, "PP+AB1+B7", "upper edge matched on solved pictures: 1.0 to 2.0", 0.5),
    ),
    dims=dict(
        opening_w=photo(30.8, "B14", "narrow dark line round it", 0.3),
        opening_d=photo(30.7, "B14", "narrow dark line round it", 0.3),
        corner_r=photo(1.6, "B14", "corners", 0.4),
        top_bevel=est(0.6, "soft edge", 0.3),
    ),
    profile=dict(
        what="flat rubber pad with a soft edge",
        c="photo",
        src="B14",
        tol=0.4,
        solids=[dict(inset=[[0, -1.6], [0, 0.8], [0.2, 1.3], [0.6, 1.5]], w=30.2, d=30.1, r=1.6, colour="#e8edf3", glow=0.15)],
    ),
    look=dict(type="performance_pad", style="pad_rgb", photo_color="#e8edf3", light="#2aa7ff"),
    light=dict(colour="#2aa7ff", where="whole pad, any colour"),
    material="translucent white rubber",
    colour="#e8edf3",
    finish="matt; milky white when off",
    motion=dict(kind="press", axis="z", travel_mm=est(0.6, "firm rubber pad", 0.4)),
    refs=[("M4", "plan"), ("B14", "eight pads off"), ("LIT", "lit in several colours"), ("B7", "from behind")],
    build=["Rounded pad, 1.6 mm corners, soft edge.", "Slightly brighter in the middle when lit."],
)
P.part(
    "round_dish",
    "Dish of the SLIP and DECK keys",
    "ring",
    dict(dia=photo(13.6, "TP", "outer edge", 0.4), h=est(2.0, "as deep as the plate", 0.8)),
    dims=dict(opening_dia=photo(13.6, "TP", "outer edge", 0.4)),
    profile=dict(
        kind="revolve",
        rz=[[3.8, 0], [6.8, 0], [6.8, 2.0], [6.4, 2.0], [4.0, 0.35], [3.8, 0.35]],
        c="est",
        src="TP",
        tol=0.8,
        base="0 = 2 mm under the panel",
    ),
    look=dict(type="ring"),
    material="ABS plastic",
    colour="#1c1d1f",
    finish="satin black",
    refs=[("M4", "plan"), ("AB1", "dish with the key at an angle"), ("B1", "off")],
    build=["Cone-shaped dish, let into the plate."],
    unknown=["depth"],
)
P.part(
    "key_round",
    "SLIP / DECK key",
    "button",
    dict(dia=photo(7.0, "B6", "body", 0.3), h=photo(1.2, "B6+AB1", "upper edge on solved pictures", 0.5)),
    dims=dict(ring_w=photo(1.0, "TP", "light ring", 0.3), top_print_dia=photo(4.9, "TP", "dark disc", 0.3)),
    profile=dict(
        what="short light tube with a dark disc in its end; starts at the bottom of the dish",
        c="photo",
        src="B6",
        tol=0.5,
        solids=[
            dict(cyl=[7.0, 2.8], at=[0, 0, -1.6], bevel=0.3, colour=LIGHT["amber"], glow=0.4),
            dict(cyl=[4.9, 0.04], at=[0, 0, 1.2], colour="#19191b"),
        ],
    ),
    look=dict(type="button", style="round", light=LIGHT["amber"], cap_color="#1a1a1c"),
    light=dict(colour=LIGHT["amber"], where="body and ring"),
    material="translucent plastic",
    colour=LIGHT["amber"],
    finish="satin",
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "short click key", 0.3)),
    refs=[("M4", "plan"), ("AB1", "body and dish"), ("B6", "off, light grey")],
    build=["Short tube 7 mm wide, dark disc inside the ring."],
)


def knob(id, name, kind, top_d, foot_d, height, skirt, flutes, mark, mark_len, src, refs, style, count_note, **kw):
    t, f, hh, k = top_d / 2, foot_d / 2, height, skirt / 2
    rz = [[0, 0], [k, 0], [k, 0.3], [f + 0.35, 1.0], [f, 1.05], [t + 0.25, hh - 0.6], [t, hh - 0.25], [t - 0.3, hh], [0, hh]]
    cuts = [
        dict(
            cyl=[1.3, hh],
            at=[round((f + 0.3) * math.sin(a), 3), round((f + 0.3) * math.cos(a), 3), 1.05],
            axis=[round(-(f - t) / hh * math.sin(a), 4), round(-(f - t) / hh * math.cos(a), 4), 1],
            cut=True,
        )
        for a in (2 * math.pi * (i + 0.5) / flutes for i in range(flutes))
    ]
    marks = (
        []
        if not mark
        else [dict(box=[1.2, mark_len, 0.08], at=[0, -(t - 0.2 - mark_len / 2), hh - 0.02], colour=mark)]
        + (
            []
            if not kw.get("side_mark")
            else [
                dict(
                    side=[[-(f + 0.12), 1.2], [-(f - 0.8), 1.2], [-(t - 0.5), hh - 0.1], [-(t + 0.28), hh - 0.5]],
                    w=1.2,
                    colour=mark,
                )
            ]
        )
    )
    P.part(
        id,
        name,
        kind,
        dict(
            dia=photo(skirt, src, "dark skirt in the panel", 0.4),
            h=photo(height, src, "flat top matched on solved pictures", 0.5),
            top_dia=photo(top_d, src, "flat top", 0.4),
        ),
        dims=dict(
            opening_dia=photo(skirt + 0.2, src, "edge of the dark skirt", 0.4),
            body_dia_foot=photo(foot_d, src, "body above the skirt", 0.4),
            flute_count=drw(flutes, "M4", count_note, 0),
            flute_dia=est(1.3, "fine grooves", 0.4),
            **(
                dict(mark_w=photo(1.2, src, "line", 0.3), mark_len=photo(mark_len, src, "line on the flat top", 0.5))
                if mark
                else {}
            ),
        ),
        profile=dict(
            what="turned body on a flat skirt that lies level with the panel, fine flutes",
            c="photo",
            src=src,
            tol=0.5,
            solids=[dict(rz=rz)] + cuts + [dict(cyl=[top_d - 0.8, 0.02], at=[0, 0, hh], colour="#3b3c3e")] + marks,
        ),
        look=dict(
            type="encoder" if kind == "encoder" else "knob", style=style, cap_color="#1b1b1d", body_color="#111112", ribs=flutes
        ),
        material="plastic",
        colour="#121213",
        finish="satin black, flat top slightly lighter",
        refs=refs,
        motion=dict(
            kind="rotate",
            axis="z",
            range_deg=None if kind == "encoder" else drw(300, "M4", "end marks at 210 and 150 degrees", 4),
        ),
        mount="push fit on a 6 mm shaft (est)",
        build=["Revolve the outline, skirt included.", f"Cut {flutes} fine flutes.", "Small bevel round the flat top."]
        + (["Add the line on the top" + (" and down the side." if kw.get("side_mark") else ".")] if mark else []),
        detail=kw.get("detail", []),
        unknown=["shaft bore"],
    )


SMALL = "B1+B6+B7+AB1"
knob(
    "knob_small",
    "Mixer knob (GAIN, HIGH, LOW, MASTER, CUE VOL, CUE MIX)",
    "knob",
    10.2,
    11.7,
    16.3,
    15.7,
    16,
    "#f2f4f5",
    3.2,
    SMALL,
    [
        ("M4", "plan, 16 flutes"),
        ("B1", "from the front"),
        ("B7", "from behind: the white line runs all the way down"),
        ("AB2", "side"),
    ],
    "pointer fluted",
    "ring of dark notches in the plan view: 16 steps",
    side_mark=True,
    detail=["The white line starts at the edge of the flat top and runs down the side to the skirt."],
)
knob(
    "knob_filter",
    "FILTER knob",
    "knob",
    15.0,
    16.3,
    12.6,
    20.0,
    24,
    "#6fd0ff",
    3.2,
    SMALL,
    [("M4", "plan, 24 flutes"), ("B1", "from the front"), ("B7", "from behind"), ("PP", "side")],
    "pointer fluted",
    "ring of dark notches in the plan view: 24 steps",
    detail=["Light blue line on the flat top only."],
)
knob(
    "knob_xcoder",
    "XCODER encoder",
    "encoder",
    15.0,
    16.3,
    12.4,
    20.4,
    24,
    "#2a2b2d",
    3.6,
    SMALL,
    [("M4", "plan, 24 flutes"), ("AB2", "side"), ("B7", "from behind"), ("B6", "from the front")],
    "encoder_small fluted",
    "ring of dark notches in the plan view: 24 steps",
    detail=[
        "Same body as the FILTER knob; only a dark notch on the top, no coloured line.",
        "Push function is stated in the manual.",
    ],
)
P.part(
    "knob_browse",
    "Browse encoder",
    "encoder",
    dict(
        dia=photo(25.3, SMALL, "foot", 0.4),
        h=photo(10.8, "B7+AB1", "flat top on solved pictures", 0.6),
        top_dia=photo(24.2, SMALL, "flat top", 0.4),
    ),
    dims=dict(
        opening_dia=photo(26.3, "TP+B1", "edge of the opening", 0.4), notch_w=photo(3.2, "B1", "bright cut in the edge", 0.6)
    ),
    profile=dict(
        what="low smooth knob, spun top with a bright bevel",
        c="photo",
        src="B1",
        tol=0.5,
        solids=[
            dict(
                rz=[[0, -1.5], [12.65, -1.5], [12.65, 0.4], [12.25, 10.0], [12.1, 10.4], [11.7, 10.8], [0, 10.8]],
                colour="#1c1c1e",
            ),
            dict(cyl=[23.2, 0.05], at=[0, 0, 10.8], colour="#77787a", metal=True),
            dict(box=[3.2, 0.7, 0.5], at=[3.0, 11.4, 10.45], colour="#e6e8ea", metal=True),
        ],
    ),
    look=dict(type="encoder", style="encoder_large smooth metal_top", cap_color="#6a6b6d", body_color="#161618"),
    material="plastic with a metal top",
    colour="#4b4c4e",
    finish="gloss black side, spun dark grey metal top with fan highlights",
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.6, "usual tact travel", 0.4)),
    refs=[
        ("M4", "plan"),
        ("B11", "real knob: dark spun top"),
        ("B1", "from the front"),
        ("B7", "from behind"),
        ("AB1", "maker picture shows it brighter"),
    ],
    build=["Revolve the outline.", "Spun top disc, small bright cut in its edge."],
    unknown=["detents per turn"],
    detail=["The maker pictures show a silver knob; the real unit is black with a dark grey spun top."],
)


def cap(id, name, turn, type_, same=None):
    """slider cap: long side x (turn=False) or y (turn=True)"""
    long, deep, high = 21.9, 10.1, 16.6
    wide_ = [
        [-long / 2, 1.2],
        [long / 2, 1.2],
        [long / 2 - 0.05, 3.0],
        [10.15, 15.4],
        [9.6, 16.1],
        [-9.6, 16.1],
        [-10.15, 15.4],
        [-long / 2 + 0.05, 3.0],
    ]
    side_ = [[-deep / 2, 1.2], [deep / 2, 1.2], [2.95, 15.2], [2.2, 16.1], [-2.2, 16.1], [-2.95, 15.2]]
    line_ = [
        [-long / 2 - 0.08, 1.6],
        [long / 2 + 0.08, 1.6],
        [long / 2 + 0.03, 3.0],
        [10.25, 15.6],
        [9.7, 16.5],
        [-9.7, 16.5],
        [-10.25, 15.6],
        [-long / 2 - 0.03, 3.0],
    ]
    A = dict(turn=90) if turn else {}
    body = dict(pts=wide_, d=deep, within=dict(side=side_, w=long + 1, **A), **A)
    size = dict(
        w=drw(22.2, "M4", "artwork; 21.6 to 22.5 on solved pictures", 0.4),
        d=drw(10.1, "M4", "foot, artwork", 0.4),
        h=photo(16.6, "PP+AB1+B6", "crest on solved pictures 16.0 to 17.2; the front view gives 16.3", 0.5),
        color="#17181a",
        finish="satin",
        line=True,
        line_color="#f4f6f7",
    )
    if turn:
        size["w"], size["d"] = size["d"], size["w"]
    P.part(
        id,
        name,
        "fader_cap",
        dict(cap=size),
        look=dict(type=type_),
        dims=dict(
            top_len=photo(20.0, "PP+B1", "crest", 0.4),
            top_deep=photo(5.6, "B7", "over both shoulders", 0.4),
            line_w=photo(1.1, "B7", "white line", 0.25),
            foot_above_panel=photo(1.2, "B7", "gap over the panel", 0.6),
            stem_w=photo(1.4, "B7", "bright metal stem under the cap", 0.4),
        ),
        profile=dict(
            what="wedge-shaped cap; a white rib runs over the crest and down both ends",
            c="photo",
            src="B7",
            tol=0.5,
            solids=[
                body,
                dict(pts=line_, d=1.1, colour="#f4f6f7", **A),
                dict(box=[2.4, 1.2, 3.6] if turn else [1.4, 2.4, 3.6], at=[0, 0, -2.0], colour="#b9bcc0", metal=True),
            ],
        ),
        material="plastic",
        colour="#17181a",
        finish="satin black, white line",
        motion=dict(
            kind="slide",
            travel_mm=(
                photo(45, "B12", "slot length less the stem room; the review says 4.5 cm", 1.5)
                if type_ != "channel_fader_fx"
                else None
            ),
        ),
        same_as=same,
        refs=[("M4", "plan"), ("B12", "straight on"), ("PP", "side with the sunk mark"), ("B7", "from behind"), ("AB2", "end")],
        build=[
            "Wedge: long side leans in from 21.9 to 20.3 mm, deep side from 10.1 to 5.9 mm.",
            "Rounded shoulders, white rib 1.1 mm wide over the crest and down both ends.",
            "Leave the sunk maker mark on the front face out (blank).",
        ],
        detail=["The front face carries the sunk maker mark: leave it blank.", "It rides on a bright metal stem."],
    )


cap("cap_channel", "Channel fader cap", False, "channel_fader")
cap("cap_fx", "FX fader cap", False, "channel_fader", "cap_channel")
cap("cap_cross", "Crossfader cap", True, "crossfader", "cap_channel")
PSIDE = [
    [-8.9, -0.8],
    [8.9, -0.8],
    [8.9, 1.2],
    [7.4, 1.9],
    [5.4, 3.2],
    [3.9, 5.0],
    [3.1, 7.0],
    [3.0, 8.2],
    [3.4, 9.2],
    [2.4, 9.9],
    [1.0, 10.6],
    [-1.0, 10.6],
    [-2.4, 9.9],
    [-3.4, 9.2],
    [-3.0, 8.2],
    [-3.1, 7.0],
    [-3.9, 5.0],
    [-5.4, 3.2],
    [-7.4, 1.9],
    [-8.9, 1.2],
]
P.part(
    "cap_pitch",
    "Pitch fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=photo(17.2, "PP+B1", "17.05 at the line, 17.2 at the foot", 0.3),
            d=photo(17.8, "B1+AB2", "front foot 8.9 mm from the line; the artwork has 18.5", 0.5),
            h=photo(10.7, "PP+B1+AB1", "crest on solved pictures", 0.4),
            color="#1a1b1d",
            finish="satin",
            line=True,
            line_color="#f4f6f7",
        )
    ),
    look=dict(type="pitch_fader"),
    dims=dict(line_w=photo(0.9, "B1", "white line", 0.25)),
    profile=dict(
        what="cap seen from its end: narrow crest, both sides hollow, wide foot that dips 0.8 mm into the tray",
        c="photo",
        src="AB1",
        tol=0.7,
        solids=[
            dict(side=PSIDE, w=17.2),
            dict(box=[17.05, 0.9, 0.12], at=[0, 0, 10.58], colour="#f4f6f7"),
            dict(box=[1.4, 3.0, 3.4], at=[0, 0, -3.0], colour="#b9bcc0", metal=True),
        ],
    ),
    material="plastic",
    colour="#1a1b1d",
    finish="satin black, white line",
    motion=dict(kind="slide", travel_mm=drw(60, "M4", "printed scale; the maker states 50, a review 60", 10)),
    refs=[("M4", "plan"), ("AB1", "end outline"), ("B1", "front"), ("B7", "from behind"), ("AB2", "saddle")],
    build=["Pull the end outline along the width.", "White line on the crest."],
    unknown=["the lower outline is read by eye from two angled pictures"],
)
P.part(
    "pitch_tray",
    "Sunk tray under the pitch fader",
    "fader_slot",
    dict(
        w=photo(19.7, "TP", "straight-on picture", 0.4),
        d=photo(81.9, "TP", "straight-on picture", 0.5),
        h=est(0.8, "thin floor", 0.4),
    ),
    dims=dict(
        opening_w=photo(19.7, "TP", "edge", 0.4),
        opening_d=photo(81.9, "TP", "edge", 0.5),
        floor_below_panel=est(1.2, "narrow shadow along its left and upper edge", 0.6),
        slot_w=T["Lpslot"].w,
        slot_len=T["Lpslot"].h,
    ),
    profile=dict(
        what="flat floor with the slot",
        c="photo",
        src="TP",
        tol=0.5,
        solids=[dict(box=[19.6, 81.8, 0.8]), dict(box=[2.4, 69.5, 3], at=[0, 0.25, -1], cut=True)],
    ),
    look=dict(type="plate"),
    material="ABS plastic",
    colour="#17181a",
    finish="satin black",
    refs=[("TP", "sunk tray"), ("B1", "shadow edges"), ("AB2", "tray at an angle")],
    build=["Flat floor 1.2 mm under the panel, slot 2.4 mm wide in it."],
    unknown=["depth"],
)
P.part(
    "pitch_led",
    "Centre light of the pitch fader",
    "led",
    dict(
        w=drw(5.6, "M4", "red field", 0.4),
        d=drw(2.2, "M4", "red field", 0.3),
        h=est(0.4, "a flat lens that stands a little proud", 0.3),
    ),
    look=dict(type="led"),
    light=dict(colour="#ff2a3a", where="whole lens"),
    material="translucent plastic",
    colour="#e0485a",
    finish="satin",
    refs=[("M4", "plan"), ("AB2", "red lens"), ("TP", "place")],
    build=["Small rounded lens."],
)
P.part(
    "eq_switch_frame",
    "Frame of the EQ MODE switch",
    "bezel",
    dict(w=photo(20.2, "B12", "outer edge", 0.5), d=photo(13.1, "B12", "outer edge", 0.5), h=est(1.8, "sunk frame", 0.7)),
    dims=dict(
        opening_w=photo(20.2, "B12", "outer edge", 0.5),
        opening_d=photo(13.1, "B12", "outer edge", 0.5),
        window_w=photo(14.6, "B1", "inner edge of the slope", 0.6),
        slot_w=photo(7.2, "B1", "dark slot", 0.5),
        slot_d=photo(6.3, "B1", "dark slot", 0.5),
    ),
    profile=dict(
        what="sunk frame with sloping sides",
        c="photo",
        src="B12",
        tol=0.6,
        solids=[
            dict(inset=[[0, 0], [0, 1.8]], w=20.1, d=13.0, r=0.6),
            dict(inset=[[4.4, 0.7], [1.4, 1.5], [1.4, 3.0]], w=20.1, d=13.0, r=0.6, cut=True),
            dict(box=[7.2, 6.3, 4], at=[0.2, 0, -1], cut=True),
        ],
    ),
    look=dict(type="plate"),
    material="ABS plastic",
    colour="#17181a",
    finish="satin black",
    refs=[("M4", "plan"), ("B12", "straight on"), ("AB1", "sloping sides"), ("B1", "slot")],
    build=["Rounded frame let into the panel.", "Sides slope down to the slot."],
    unknown=["depth"],
)
P.part(
    "eq_switch",
    "EQ MODE slide switch",
    "switch",
    dict(
        w=photo(4.4, "B1", "grip", 0.4), d=photo(6.1, "B1", "grip", 0.4), h=est(0.2, "its top is about level with the panel", 0.6)
    ),
    dims=dict(line_w=photo(0.9, "B1", "white line", 0.2), line_len=photo(4.4, "B1", "white line", 0.4)),
    profile=dict(
        what="small block with a white line",
        c="photo",
        src="B1",
        tol=0.5,
        solids=[
            dict(box=[4.4, 6.1, 2.4], r=0.4, bevel=0.3, at=[0, 0, -2.2]),
            dict(box=[0.9, 4.4, 0.04], at=[0, 0, 0.2], colour="#f4f6f7"),
        ],
    ),
    look=dict(type="switch", style="slide_switch", positions=2),
    material="plastic",
    colour="#1c1d1f",
    finish="satin black",
    motion=dict(kind="slide", axis="x", travel_mm=photo(2.0, "TP+B1", "left in the maker picture, right in the real photo", 0.6)),
    refs=[("M4", "plan"), ("B12", "right position"), ("TP", "left position")],
    build=["Small block with a raised white line."],
)

# jog wheel
SC = 24
rim = [
    [60.0, 0.0],
    [65.25, 0.0],
    [65.25, 1.0],
    [60.95, 13.2],
    [60.3, 13.7],
    [56.6, 14.0],
    [55.5, 14.0],
    [55.3, 12.6],
    [54.0, 12.6],
    [54.0, 11.6],
    [60.0, 0.0],
]
tl = math.radians(19.4)
scoops = [
    dict(
        cyl=[60, 30],
        at=[
            round((63.1 + 27.9 + 12 * math.sin(tl) - 0) * math.sin(a), 3),
            round((63.1 + 27.9 + 12 * math.sin(tl)) * math.cos(a), 3),
            round(7 - 12 * math.cos(tl), 3),
        ],
        axis=[round(-math.sin(tl) * math.sin(a), 4), round(-math.sin(tl) * math.cos(a), 4), round(math.cos(tl), 4)],
        cut=True,
    )
    for a in (2 * math.pi * i / SC for i in range(SC))
]
P.part(
    "jog_ring",
    "Bevelled ring round the jog wheel",
    "ring",
    dict(dia=drw(141.0, "M4", "outer edge; the photo gives 140.8", 0.4), h=est(2.0, "as deep as the plate", 1.0)),
    dims=dict(opening_dia=drw(141.0, "M4", "outer edge", 0.4), inner_dia=drw(131.6, "M4", "fine bright line", 0.6)),
    profile=dict(
        kind="revolve",
        rz=[[64.0, 0], [70.45, 0], [70.45, 2.0], [69.9, 2.0], [66.0, 0.5], [64.0, 0.5], [64.0, 0]],
        c="est",
        src="M4",
        tol=1.0,
        base="0 = 2 mm under the panel",
    ),
    look=dict(type="ring"),
    material="ABS plastic",
    colour="#1a1b1d",
    finish="satin black",
    refs=[("M4", "dark ring"), ("TP", "bevel catches the light"), ("B1", "real photo")],
    build=["Ring whose upper side slopes down to the wheel."],
    unknown=["depth"],
)
P.part(
    "jog_rim",
    "Jog wheel, scalloped body",
    "jog",
    dict(
        dia=drw(130.5, "M4", "foot, rear view; the review says 13 cm", 0.5),
        top_dia=drw(121.6, "M4", "upper edge, rear view", 0.6),
        h=drw(14.0, "M4", "rear view 13.9", 0.5),
    ),
    dims=dict(
        scoop_count=drw(24, "M4", "counted all round in the plan view", 0),
        first_scoop_deg=drw(0, "M4", "one scoop faces the rear", 2),
        scoop_depth=est(1.1, "seen as shallow facets with a curved lower edge", 0.5),
        side_lean_deg=drw(19.4, "M4", "rear view", 1.5),
        gap_under_rim=est(0.8, "dark line under the wheel", 0.5),
    ),
    profile=dict(
        what="turned cone-shaped rim with 24 shallow scoops; heights from the panel",
        c="drw",
        src="M4",
        tol=0.6,
        solids=[dict(rz=rim)] + scoops + [dict(cyl=[108, 11.4], at=[0, 0, 0], colour="#101011")],
    ),
    look=dict(
        type="jog_wheel",
        style="jog_large scalloped metal",
        top_finish="metal",
        top_color="#c9cbcd",
        rim_color="#121214",
        hub_color="#0b0b0c",
        scallops=24,
    ),
    material="plastic",
    colour="#121214",
    finish="gloss black side, satin on top",
    motion=dict(kind="rotate", axis="z", range_deg=None, touch_press_mm=est(0.0, "touch sensitive plate, does not move", 0.3)),
    refs=[
        ("M4", "plan and rear view"),
        ("BA", "scoops from behind"),
        ("B7", "real wheel from behind"),
        ("AB1", "angled"),
        ("B1", "from the front"),
    ],
    build=["Revolve the rim.", "Cut 24 shallow scoops along the slope.", "Drop the metal plate in, 0.2 mm under the edge."],
    unknown=["exact depth of a scoop"],
    detail=["The scoops are flat-looking facets that end in a soft curve just above the foot; between them stand narrow ridges."],
)
P.part(
    "jog_plate",
    "Jog wheel, metal plate",
    "jog",
    dict(
        dia=photo(109.8, "PP+AB1+AB2+B1", "edge on solved pictures 109.8; artwork 110.3", 0.4),
        h=est(1.2, "sheet let into the rim", 0.5),
    ),
    dims=dict(hub_print_dia=drw(53.8, "M4", "black disc", 0.4)),
    profile=dict(
        what="flat plate, black printed disc in the middle",
        c="photo",
        src="B1",
        tol=0.4,
        solids=[dict(cyl=[109.8, 1.2], bevel=0.25), dict(cyl=[53.8, 0.03], at=[0, 0, 1.2], colour="#141517")],
    ),
    look=dict(type="jog_plate"),
    material="aluminium",
    colour="#c9cbcd",
    finish="spun metal, fine circular lines, bright fan highlights",
    refs=[("M4", "plan"), ("B10", "real plate"), ("B7", "at a low angle"), ("TP", "straight on")],
    build=["Flat disc with a radial anisotropic finish.", "Black printed disc 53.8 mm; leave the grey maker sign on it out."],
    unknown=["thickness"],
    detail=["The black disc carries a grey maker sign (an open ring with a dot): leave it blank."],
)

# rear pieces
bx = lambda v, w, tol=0.8: photo(v, "BA", w + ", scaled between the two ends of the socket box", tol)
P.part(
    "power_button",
    "Power button",
    "button",
    dict(dia=bx(10.0, "cap", 0.4), protrude=est(2.5, "seen from above it stands a little out", 1.5)),
    look=dict(type="button", style="round", cap_color="#1c1d1f"),
    dims=dict(top_bevel=est(0.6, "soft edge", 0.3)),
    material="plastic",
    colour="#1c1d1f",
    finish="satin black, slightly domed",
    motion=dict(kind="press, latching", axis="y", travel_mm=est(2.5, "latching switch", 1)),
    refs=[("BA", "straight on"), ("B7", "from above"), ("M4", "place")],
    build=["Round cap with a soft edge."],
)
P.part(
    "dc_jack",
    "DC socket",
    "socket",
    dict(w=bx(8.8, "black housing", 0.4), hgt=bx(11.2, "black housing", 0.5), protrude=est(0.3, "level with the wall", 0.4)),
    dims=dict(hole_dia=bx(5.6, "round hole", 0.4), pin_dia=est(2.1, "usual 5.5 / 2.1 mm plug", 0.4)),
    profile=dict(
        what="square black housing with a round hole and a pin",
        c="photo",
        src="BA",
        tol=0.4,
        solids=[
            dict(box=[8.8, 11.2, 0.6], r=0.3, colour="#0e0e0f"),
            dict(cyl=[5.6, 0.05], at=[0, -1.3, 0.58], colour="#020202"),
            dict(cyl=[2.1, 0.12], at=[0, -1.3, 0.58], colour="#c9ccd0", metal=True),
        ],
    ),
    look=dict(type="socket", style="dc_barrel"),
    material="plastic, metal pin",
    colour="#0e0e0f",
    finish="satin",
    standard="dc-barrel-5.5x2.1-panel",
    refs=[("BA", "straight on"), ("B7", "from above"), ("M4", "place")],
    build=["Black square, hole in its upper half, metal pin."],
)
P.part(
    "cord_clamp",
    "Cord clamp",
    "other",
    dict(w=bx(9.8, "bracket", 0.4), hgt=bx(17.1, "bracket", 0.6), protrude=est(4.0, "a loop for the cord", 2.0)),
    profile=dict(
        what="flat bracket with a round upper end, bent out over the cord",
        c="photo",
        src="BA",
        tol=0.8,
        solids=[
            dict(pts=[[-4.9, 0], [4.9, 0], [4.9, 1.6], [-4.9, 1.6]], d=8.0, at=[0, 0, 0]),
            dict(cyl=[9.8, 1.6], at=[0, -4.0, 0]),
            dict(box=[9.8, 5.0, 1.4], at=[0, 5.6, 1.6], bevel=0.4),
        ],
    ),
    look=dict(type="socket", style="clamp"),
    material="translucent plastic",
    colour="#b9c2bf",
    finish="satin, slightly see-through",
    refs=[("BA", "straight on"), ("B7", "from above"), ("M4", "place")],
    build=["Bracket with a round upper end.", "Bent foot, screw in the round end."],
    unknown=["shape seen from the side"],
)
P.part(
    "clamp_screw",
    "Screw of the cord clamp",
    "screw",
    dict(dia=bx(7.0, "head", 0.4), h=est(2.2, "usual pan head", 0.5)),
    look=dict(type="screw"),
    material="steel",
    colour="#c4c7ca",
    finish="bright",
    refs=[("BA", "cross head"), ("B7", "from above")],
    build=["Pan head with a cross recess."],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=bx(12.0, "metal shell", 0.4), hgt=bx(11.0, "metal shell", 0.4), protrude=est(0.4, "level with the wall", 0.4)),
    profile=dict(
        what="metal shell, orange insert",
        c="photo",
        src="BA",
        tol=0.4,
        solids=[
            dict(box=[12.0, 11.0, 0.5], r=0.4, colour="#c9ccd0", metal=True),
            dict(
                xy=[[-4.3, 3.9], [4.3, 3.9], [4.3, -2.2], [2.8, -3.9], [-2.8, -3.9], [-4.3, -2.2]],
                h=0.05,
                at=[0, 0, 0.5],
                colour="#5a2a08",
            ),
            dict(box=[5.6, 3.2, 0.1], at=[0, 0, 0.5], colour="#ff9a2a"),
        ],
    ),
    look=dict(type="socket", style="usb_b"),
    material="nickel shell, orange plastic insert",
    colour="#c9ccd0",
    finish="bright metal",
    standard="usb-b-receptacle",
    refs=[("BA", "orange insert"), ("B7", "from above"), ("M4", "place")],
    build=["Metal shell with small spring tabs, orange tongue, two cut upper corners."],
)
P.part(
    "jack_635",
    "6.35 mm jack",
    "socket",
    dict(dia=bx(9.9, "metal ring", 0.4), protrude=photo(0.8, "B7", "end of the ring on a solved picture", 0.6)),
    dims=dict(hole_dia=bx(6.6, "dark hole", 0.4), ring_dia=bx(9.9, "metal ring", 0.4)),
    profile=dict(
        what="metal ring with a dark hole",
        c="photo",
        src="BA",
        tol=0.4,
        solids=[
            dict(rz=[[3.3, 0], [4.95, 0], [4.95, 0.5], [4.6, 0.8], [3.3, 0.8], [3.3, 0]], colour="#c9ccd0", metal=True),
            dict(cyl=[6.6, 0.1], colour="#050506"),
        ],
    ),
    look=dict(type="socket", style="jack_6_35"),
    material="nickel bush",
    colour="#c9ccd0",
    finish="bright metal",
    standard="jack-6.35-panel",
    refs=[("BA", "two at the rear"), ("B16", "phones jack close up"), ("FR", "two in front"), ("M4", "place")],
    build=["Metal ring, dark hole; in front a thin dark gap 1 mm wide lies round it."],
)
P.part(
    "jack_35",
    "3.5 mm jack",
    "socket",
    dict(dia=photo(6.3, "FR", "black bush", 0.4), protrude=est(0.6, "stands a little out", 0.5)),
    dims=dict(hole_dia=photo(3.6, "FR", "hole", 0.3)),
    profile=dict(
        what="black bush with a hole",
        c="photo",
        src="FR",
        tol=0.4,
        solids=[
            dict(rz=[[1.8, 0], [3.15, 0], [3.15, 0.4], [2.9, 0.6], [1.8, 0.6], [1.8, 0]], colour="#1b1c1e"),
            dict(cyl=[3.6, 0.1], colour="#030303"),
        ],
    ),
    look=dict(type="socket", style="jack_3_5 black"),
    material="black plastic bush",
    colour="#1b1c1e",
    finish="satin",
    standard="jack-3.5-panel",
    refs=[("B16", "close up"), ("FR", "place"), ("M4", "place")],
    build=["Black bush with a 3.6 mm hole."],
)
P.part(
    "rca",
    "RCA socket",
    "socket",
    dict(dia=bx(8.2, "barrel", 0.3), protrude=photo(4.5, "B7", "front end on a solved picture", 1.0)),
    dims=dict(
        insert_dia=bx(6.4, "coloured ring", 0.4),
        hole_dia=bx(3.2, "dark hole", 0.4),
        foot_dia=est(9.6, "black bush behind the barrel", 0.8),
    ),
    profile=dict(
        what="metal barrel with a coloured insert",
        c="photo",
        src="B7",
        tol=0.8,
        solids=[
            dict(cyl=[9.6, 1.0], colour="#101011"),
            dict(rz=[[3.2, 0], [4.1, 0], [4.1, 4.3], [3.9, 4.5], [3.2, 4.5], [3.2, 0]], colour="#c9ccd0", metal=True),
            dict(cyl=[6.4, 4.3]),
            dict(cyl=[3.2, 0.05], at=[0, 0, 4.3], colour="#050505"),
        ],
    ),
    look=dict(type="socket", style="rca_white"),
    material="nickel barrel, plastic insert",
    colour="#eceef0",
    finish="bright metal",
    standard="rca-panel-jack",
    refs=[("BA", "red and white"), ("B7", "from above"), ("M4", "place")],
    build=["Barrel 8.2 mm wide, coloured insert (red R, white L), dark hole."],
)
P.part(
    "lock_slot",
    "Lock slot",
    "socket",
    dict(w=bx(3.1, "slot", 0.3), hgt=bx(7.3, "slot", 0.4), protrude=est(0.05, "a hole in the wall", 0.1)),
    look=dict(type="socket", style="kensington"),
    material="hole in the wall",
    colour="#030303",
    finish="dark",
    standard="kensington-slot",
    refs=[("BA", "slot above the lock sign"), ("B7", "from above")],
    build=["Cut an upright slot with round corners."],
)
P.part(
    "front_panel_phones",
    "Glossy panel of the headphone recess",
    "panel",
    dict(
        w=photo(69.0, "FR", "glossy field", 1.0), hgt=photo(19.2, "FR", "glossy field", 0.8), protrude=est(0.8, "thin plate", 0.4)
    ),
    look=dict(type="plate"),
    material="acrylic or gloss film",
    colour="#0c0d0f",
    finish="high gloss black",
    refs=[("B16", "close up, protective film still on"), ("FR", "straight on"), ("M4", "place")],
    build=["Flat glossy plate; print in grey, jacks through it."],
)
P.part(
    "front_panel_mic",
    "Glossy panel of the microphone recess",
    "panel",
    dict(
        w=photo(69.0, "FR", "glossy field", 1.0), hgt=photo(19.2, "FR", "glossy field", 0.8), protrude=est(0.8, "thin plate", 0.4)
    ),
    look=dict(type="plate"),
    material="acrylic or gloss film",
    colour="#0c0d0f",
    finish="high gloss black",
    same_as="front_panel_phones",
    refs=[("FR", "straight on"), ("M4", "place"), ("CONN", "both recesses")],
    build=["Flat glossy plate; print in grey, jack and knob through it."],
)
P.part(
    "mic_knob",
    "Microphone level knob",
    "knob",
    dict(
        dia=photo(9.5, "FR", "cap", 0.6),
        protrude=est(9.0, "ends about level with the lip above it", 3.0),
        top_dia=photo(8.2, "FR", "flat end", 0.6),
    ),
    dims=dict(mark_w=photo(1.0, "FR", "white line", 0.2)),
    profile=dict(
        what="small round knob with a white line",
        c="photo",
        src="FR",
        tol=0.8,
        solids=[
            dict(rz=[[0, 0], [4.75, 0], [4.75, 1.0], [4.3, 8.4], [3.9, 9.0], [0, 9.0]]),
            dict(box=[1.0, 3.6, 0.08], at=[0, -2.2, 9.0], colour="#eef0f2"),
        ],
    ),
    look=dict(type="knob", style="pointer", cap_color="#2a2b2d", body_color="#141416"),
    material="plastic",
    colour="#1d1e20",
    finish="satin black",
    motion=dict(kind="rotate", axis="y", range_deg=est(300, "0 and 10 at the lower left and right", 15)),
    refs=[("FR", "straight on"), ("VDJF", "front panel"), ("CONN", "place")],
    build=["Small turned knob, white line."],
    unknown=["how far it stands out"],
)

# ---- places: decks -----------------------------------------------------------------------------------------------------------------
GREY, WHITE, SLATE = "#7e868c", "#eceff1", "#6b7a84"
LAMP = dict(LIGHT)


def words(k, color=WHITE, on=None, grow=None, face_w=None, text=None, **kw):
    q = TXT[k]["px"]
    if grow:
        q = [q[0], q[1] + grow[0], q[2], q[3] + grow[1]]
    P.text(text or TXT[k]["text"], R4(*q), "M4", color=color, **({"on": on} if on else {}), **kw)


def field(px0, py0, px1, py1, pitch, skip=(), rings=(), dot=0.42):
    """dotted field: a grid of small light dots; skip = boxes left free for words, rings = (x, y, r) left free"""
    x0, y0, x1, y1 = R4(px0, py0, px1, py1)
    nx, ny = int(round((x1 - x0) / pitch)), int(round((y1 - y0) / pitch))
    pts = [[round(x0 + i * (x1 - x0) / nx, 2), round(y0 + j * (y1 - y0) / ny, 2)] for i in range(nx + 1) for j in range(ny + 1)]
    boxes = [R4(*b) for b in skip]
    pts = [
        p
        for p in pts
        if not any(b[0] - 0.5 < p[0] < b[2] + 0.5 and b[1] - 0.5 < p[1] < b[3] + 0.5 for b in boxes)
        and not any(math.hypot(p[0] - a, p[1] - b) < r for a, b, r in rings)
    ]
    P.print("printed_dots", [x0, y0, x1, y1], "M4", points=pts, dot_mm=dot, color="#8b9399")


def frame(px, color=GREY, line=0.35, **kw):
    P.print("printed_frame", R4(*px), "M4", color=color, line_mm=line, **kw)


def lines(L, color=GREY, w=0.4):
    L = [R4(*q) for q in L]
    P.print(
        "printed_lines",
        [min(q[0] for q in L), min(q[1] for q in L), max(q[2] for q in L), max(q[3] for q in L)],
        "M4",
        points=L,
        line_mm=w,
        color=color,
    )


for s, b, c, sec, deck in (("L", 0, 0, "deck_left", "3"), ("R", 1071, 1709, "deck_right", "4")):
    J = at_(133.44 if s == "L" else 459.70, 86.52)
    P.place("jog_ring", f"{sec}.jog_ring", *at_(133.6 if s == "L" else 460.05, 86.55), H - 2.0)
    P.put("jog_rim", f"{sec}.jog", J, sec, f"Jog wheel, {'left' if s == 'L' else 'right'} deck", manual_ref="jog wheel")
    P.place("jog_plate", f"{sec}.jog_plate", J[0], J[1], Z(12.6), parent=f"{sec}.jog")
    x = T[s + "pslot"].x
    P.place("pitch_tray", f"{sec}.pitch_tray", x, drw(86.5, "M4", "middle of the slot and the tray", 0.4), H - 2.0)
    P.put(
        "cap_pitch",
        f"{sec}.pitch",
        (x, T[s + "pcap"].y),
        sec,
        "Pitch fader",
        slot=dict(x=T[s + "pslot"].x, y0=T[s + "pslot"].y0, y1=T[s + "pslot"].y1, w=T[s + "pslot"].w),
        in_part=f"{sec}.pitch_tray",
    )
    P.put(
        "pitch_led",
        f"{sec}.pitch_led",
        at_(X(165), Y(355)) if s == "L" else at_(X(1782), Y(355)),
        sec,
        "Pitch centre light",
    )
    for k, id, nm, ch in (
        ("pb_l", "bend_minus", "Pitch bend slower", "k_lt"),
        ("pb_r", "bend_plus", "Pitch bend faster", "k_gt"),
    ):
        P.put(
            "key_bend",
            f"{sec}.{id}",
            T[s + k],
            sec,
            nm,
            cap_text=TXT[s + ch]["text"],
            sublabel=TXT[s + ("range_m" if ch == "k_lt" else "range_p")]["text"],
        )
        words(s + ch, LIGHT["lime"], on=f"{sec}.{id}")
    P.put(
        "key_shift",
        f"{sec}.shift",
        (T[s + "shift"].x, photo(166.9, "TP", "middle of the key on the straight picture; the artwork has 166.3", 0.4)),
        sec,
        "Shift",
        label="SHIFT",
    )
    P.text("SHIFT", [X(76.5 + c), Y(609.8), X(116 + c), Y(620.2)], "TP", color=LIGHT["white"], on=f"{sec}.shift")
    P.put("knob_xcoder", f"{sec}.xcoder", T[s + "xc"], sec, "XCODER encoder", label="XCODER")
    P.put("key_mode", f"{sec}.xcoder_mode", T[s + "mode"], sec, "XCODER mode", cap_text="MODE", sublabel="FX MODE")
    words(s + "k_mode", LIGHT["blue"], on=f"{sec}.xcoder_mode")
    P.put("key_sync", f"{sec}.sync", T[s + "sync"], sec, "Sync / Master", label="SYNC")
    words(s + "k_sync", LIGHT["yellow"], on=f"{sec}.sync")
    P.put("key_cue", f"{sec}.cue", T[s + "cue"], sec, "Cue / Start", label="CUE")
    words(s + "k_cue", LIGHT["orange"], on=f"{sec}.cue")
    P.put("key_play", f"{sec}.play", T[s + "play"], sec, "Play / Pause, Stutter", label="PLAY/PAUSE")
    words(s + "k_play", LIGHT["green"], on=f"{sec}.play")
    words(s + "k_pause", LIGHT["green"], on=f"{sec}.play")
    for k, id, q, col, w in (
        ("k_master", "sync", (66.5, 856, 115, 866.5), "yellow", "MASTER"),
        ("k_start", "cue", (67.5, 922.5, 116, 934.5), "orange", "START"),
        ("k_stut", "play", (67.5, 1038.5, 116, 1050), "green", "STUTTER"),
    ):
        P.print("printed_line", [X(q[0] + c), Y(q[1]), X(q[2] + c), Y(q[3])], "M4", color=LIGHT[col], on=f"{sec}.{id}")
        r = TXT[s + k]["px"]
        P.text(
            w,
            [X(r[0] if w != "STUTTER" else 70.5 + c), Y(q[1] + 2.0), X(r[2] if w != "STUTTER" else 109.5 + c), Y(q[3] - 2.0)],
            "M4",
            color="#19191b",
            on=f"{sec}.{id}",
        )
    P.print(
        "printed_icon",
        [X(69.5 + c), Y(925), X(78 + c), Y(932)],
        "M4",
        icon="back to start",
        on=f"{sec}.cue",
        color="#19191b",
        outlines=[
            [[X(69.7 + c), Y(925)], [X(71 + c), Y(925)], [X(71 + c), Y(932)], [X(69.7 + c), Y(932)]],
            [[X(77.6 + c), Y(925)], [X(72.3 + c), Y(928.5)], [X(77.6 + c), Y(932)]],
        ],
    )
    for k, id, nm, lab in (
        ("slip", "slip", "Slip / jog mode", "SLIP"),
        ("deck", "deck_select", f"Deck {deck} select", f"DECK {deck}"),
    ):
        P.place("round_dish", f"{sec}.{id}_dish", T[s + k].x, T[s + k].y, H - 2.0)
        P.put("key_round", f"{sec}.{id}", T[s + k], sec, nm, label=lab, **(dict(sublabel="JOG MODE") if id == "slip" else {}))
        words(s + k)
    names = [TXT[s + f"fx{i}"]["text"] for i in (1, 2, 3, 4)]
    for i in (1, 2, 3, 4):
        sl = T[s + f"fxslot{i}"]
        P.put(
            "cap_fx",
            f"{sec}.fx_fader_{i}",
            T[s + f"fxcap{i}"],
            sec,
            f"FX fader: {names[i - 1]}",
            label=names[i - 1],
            slot=dict(x=sl.x, y0=sl.y0, y1=sl.y1, w=sl.w),
        )
        P.put("key_mode", f"{sec}.fx_on_{i}", T[s + f"on{i}"], sec, f"{names[i - 1]} on", label="ON")
        words(s + f"k_on{i}", LIGHT["blue"], on=f"{sec}.fx_on_{i}")
        words(s + f"fx{i}")
    for k, id, nm, w in (("padmode", "pad_mode", "Pad mode", "PAD MODE"), ("param", "param", "Pad parameter", "PARAM")):
        P.put("key_pad_mode", f"{sec}.{id}", T[s + k], sec, nm, cap_text=w)
        words(s + "k_" + k, LIGHT["orange"], on=f"{sec}.{id}")
    sq = lambda a, y0, y1: [[X(a + b), Y(y0)], [X(a + 9.5 + b), Y(y0)], [X(a + 9.5 + b), Y(y1)], [X(a + b), Y(y1)]]
    P.print(
        "printed_icon",
        R4(216 + b, 866, 226 + b, 876),
        "M4",
        icon="filled square",
        on=f"{sec}.pad_mode",
        color=LIGHT["orange"],
        outlines=[sq(216, 866, 876)],
    )
    P.print(
        "printed_icon",
        R4(578 + b, 866, 588 + b, 876),
        "M4",
        icon="two bars",
        on=f"{sec}.param",
        color=LIGHT["orange"],
        outlines=[sq(578, 866, 869.6), sq(578, 872.4, 876)],
    )
    for i in range(1, 9):
        P.put("pad", f"{sec}.pad_{i}", T[s + f"pad{i}"], sec, f"Pad {i}", label=TXT[s + f"pad{i}"]["text"])
        words(s + f"pad{i}", "#a9b0b5")
    words(s + "pb")
    words(s + "xcoder")
    for k, y0, y1 in (("range_m", 587.7, 594.2), ("range_p", 587.7, 594.2), ("fxmode", 814.8, 821.8)):
        q = TXT[s + k]["px"]
        P.text(TXT[s + k]["text"], R4(q[0], y0, q[2], y1), "M4", color=GREY)
    words(s + "jogmode", GREY)
    words(s + "feu")
    words(s + "pads")
    frame((59 + c, 585, 108.5 + c, 596.5))
    frame((130 + c, 585, 180 + c, 596.5))
    frame((73 + c, 812.5, 166.5 + c, 823))
    frame((229 + b, 592, 287 + b, 602.5))
    frame((205 + b, 612.8, 672 + b, 820))
    frame((205 + b, 838.5, 672 + b, 1141.5))
    lines([(318.3 + b, 613, 318.3 + b, 820), (438.8 + b, 613, 438.8 + b, 820), (559.2 + b, 613, 559.2 + b, 820)], w=0.35)
    lines([(205 + b, 606, 355 + b, 606), (522.5 + b, 606, 672 + b, 606)], WHITE, 0.9)
    lines([(321 + b, 871.5, 347.5 + b, 871.5), (529.5 + b, 871.5, 556 + b, 871.5)], WHITE, 0.6)
    for i in range(4):
        x0 = 257.8 + 120.45 * i + b
        lines([(x0 + a, 627 + 10.8 * k, x0 + z, 627 + 10.8 * k) for k in range(10) for a, z in ((-46, -4), (4.5, 47))], w=0.35)
    lines([(119.7 + c, 764, 119.7 + c, 777)], w=0.35)
    t = lambda k: TXT[s + k]["px"]
    field(59.8 + c, 518.5, 174.5 + c, 539.5, 1.0, [t("pb")])
    field(71.5 + c, 738, 168 + c, 759, 1.0, [t("xcoder")])
    for i in range(4):
        x0 = 206.5 + 120.45 * i + b
        field(x0, 738, x0 + 110.5, 759, 1.0, [t(f"fx{i + 1}")])
    field(590.5 + b, 520, 648 + b, 594, 1.0, [t("deck")], rings=[(float(T[s + "deck"].x), float(T[s + "deck"].y), 7.3)])
    m = 1 if s == "L" else -1
    X0 = 119.5 if s == "L" else 1828.7
    ys = [256.3 + 19.72 * k for k in range(11)]
    lines([(X0 - 53.5 if s == "L" else X0 + 37, y, X0 - 36.8 if s == "L" else X0 + 53.7, y) for y in ys], w=0.35)
    lines(
        [(X0 + 36.5 if s == "L" else X0 - 54, y, X0 + 53.7 if s == "L" else X0 - 36.7, y) for k, y in enumerate(ys) if k != 5],
        w=0.35,
    )
    xs = X0 + m * 60.7
    lines([(xs - 4.3, 256.3, xs + 4.3, 256.3), (xs - 4.3, 453.5, xs + 4.3, 453.5), (xs, 449.2, xs, 457.8)], w=0.75)
    # SKIP arcs beside the wheel, toward the screen
    cxy = [float(J[0]), float(J[1])]
    a0, a1 = (34.5, 64.8) if s == "L" else (-64.8, -34.5)
    mid = (a0 + a1) / 2
    P.print(
        "printed_arc",
        None,
        "M4",
        centre=cxy,
        r_outer=75.6,
        arcs=[
            dict(a0=a0, a1=mid - 5.6, w0=0.5, w1=0.5),
            dict(a0=mid - 5.6, a1=mid + 5.6, w0=2.7, w1=2.7),
            dict(a0=mid + 5.6, a1=a1, w0=0.5, w1=0.5),
        ],
        color="#9aa1a6",
    )
    P.print(
        "printed_arc_text",
        None,
        "M4",
        text="SKIP",
        centre=cxy,
        r_mm=73.4,
        from_deg=mid - 3.9,
        to_deg=mid + 3.9,
        size_mm=1.7,
        color="#19191a",
    )
P.brand(R4(50, 113, 194, 139), "M4", "maker logo with its frame, 43.6 x 7.6 mm")
P.brand(R4(1753, 109, 1904, 143), "M4", "product name sign TOUCH with three bars, 45.7 x 9.9 mm")
P.brand(R4(598, 96, 661, 131), "M4", "7 TOUCHSCREEN sign, grey")
P.brand(R4(938, 977, 1012, 999), "M4", "software maker logo in a frame")
P.brand([133.44 - 26.9, 86.52 - 26.9, 133.44 + 26.9, 86.52 + 26.9], "M4", "maker sign on the black disc of the left wheel")
P.brand([459.7 - 26.9, 86.52 - 26.9, 459.7 + 26.9, 86.52 + 26.9], "M4", "maker sign on the black disc of the right wheel")

# ---- places: mixer ------------------------------------------------------------------------------------------------------------------
strip = [[X(686.5), Y(391.8)], [X(1262.5), Y(391.8)], [X(1262.5), Y(453)], [296.86 + 17.0, Y(453)]]
strip += [
    [round(296.86 + 17.0 * math.cos(a), 2), round(116.3 + 17.0 * math.sin(a), 2)] for a in (math.pi * k / 24 for k in range(25))
] + [[296.86 - 17.0, Y(453)], [X(686.5), Y(453)]]
P.print(
    "printed_icon",
    [X(686.5), Y(391.8), X(1262.5), 133.3],
    "M4",
    icon="slate-grey field with a half round under the browse knob",
    outline=strip,
    color=SLATE,
)
P.print(
    "printed_arc_text",
    None,
    "M4",
    text="BROWSE",
    centre=[296.86, 116.3],
    r_mm=14.2,
    from_deg=240,
    to_deg=200,
    size_mm=1.7,
    color="#1b1c1e",
    reads="from outside",
)
P.print(
    "printed_arc_text",
    None,
    "M4",
    text="ENTER",
    centre=[296.86, 116.3],
    r_mm=14.2,
    from_deg=150,
    to_deg=122,
    size_mm=1.7,
    color="#1b1c1e",
    reads="from outside",
)
P.put("knob_browse", "browser.browse", T["browse"], "browser", "Browse, push to enter", label="BROWSE", sublabel="ENTER")
P.put("key_back", "browser.back", T["back"], "browser", "Back", cap_text="BACK")
words("back", LIGHT["white"], on="browser.back")
DOT = lambda c, r=9.7: P.print(
    "printed_dots",
    None,
    "M4",
    centre=[float(c.x), float(c.y)],
    r_mm=r,
    angles_deg=[-150 + 30 * i for i in range(11)],
    dot_mm=0.95,
    color=WHITE,
)


def ends(a, b, c1="min", c2="max"):
    for k, w in ((a, c1), (b, c2)):
        q = TXT[k]["px"]
        P.text(w, R4(q[0], q[3] - 6.6, q[2], q[3]), "M4", color=WHITE)


for n, top_l in ((3, "artist"), (1, "title"), (2, "bpm"), (4, "key")):
    sec = f"channel_{n}"
    px = {3: 748.3, 1: 861.3, 2: 1087.5, 4: 1200.7}[n]
    P.put(
        "key_load",
        f"browser.load_{n}",
        T[f"load_{n}"],
        "browser",
        f"Load to deck {n}",
        cap_text=f"LOAD {n}",
        sublabel=TXT[top_l]["text"],
    )
    words(f"load_{n}", LIGHT["lime"], on=f"browser.load_{n}")
    words(top_l, "#1b1c1e")
    frame((px - 39, 397.8, px + 38, 408.2), "#1b1c1e", 0.3)
    for k, nm, lab in (("gain", "Gain", "GAIN"), ("high", "High", "HIGH"), ("low", "Low / Mid", "LOW")):
        P.put(
            "knob_small",
            f"{sec}.{k}",
            T[f"{k}_{n}"],
            sec,
            f"{nm}, channel {n}",
            label=lab,
            **(dict(sublabel="[MID]") if k == "low" else {}),
        )
        DOT(T[f"{k}_{n}"])
        words(f"{k}_{n}")
    words(f"mid_{n}", "#b9bfc4")
    P.put("knob_filter", f"{sec}.filter", T[f"filter_{n}"], sec, f"Filter / Low, channel {n}", label="FILTER", sublabel="[LOW]")
    words(f"filter_{n}")
    words(f"flow_{n}", "#b9bfc4")
    P.print(
        "printed_arc",
        None,
        "M4",
        centre=[float(T[f"filter_{n}"].x), float(T[f"filter_{n}"].y)],
        r_outer=11.25,
        arcs=[dict(a0=-150, a1=0, w0=0.55, w1=0.55), dict(a0=0, a1=150, w0=0.55, w1=0.55)],
        color=WHITE,
    )
    words(f"lpf_{n}")
    words(f"hpf_{n}")
    for j in range(3):
        ends(f"min{j}_{n}", f"max{j}_{n}")
    P.put(
        "key_ch",
        f"{sec}.phones_cue",
        T[f"ch_{n}"],
        sec,
        f"Headphone cue, channel {n}; with shift: tap",
        cap_text=f"CH{n}",
        sublabel="TAP",
    )
    words(f"chk_{n}", LIGHT["orange"], on=f"{sec}.phones_cue")
    words(f"tap_{n}", GREY)
    frame((px - 17, 847.3, px + 16.5, 858.7))
    sl = T[f"slot_{n}"]
    P.put(
        "cap_channel",
        f"{sec}.fader",
        (T[f"cap_{n}"].x, T[f"cap_{n}"].y),
        sec,
        f"Channel fader {n}",
        sublabel="F.START",
        slot=dict(
            x=sl.x,
            y0=photo(255.0, "TP+B12", "slot 51.1 mm long on both straight pictures", 0.5),
            y1=photo(306.1, "TP+B12", "slot 51.1 mm long", 0.5),
            w=sl.w,
        ),
    )
    lines(
        [(px + a, 914.2 + 14.8 * i, px + z, 914.2 + 14.8 * i) for i in range(11) for a, z in ((-46.5, -4.2), (4.2, 46))], w=0.35
    )
    words(f"fstart_{n}", GREY)
    frame((px - 46.5, 1076.3, px + 46.5, 1086.8))
for s, xx, n0, n1 in (("a", 804.6, 3, 1), ("b", 1144.2, 2, 4)):
    for i in range(11):
        words(f"n{s}{i}")
    lines([(xx, 453, xx, 903)], SLATE, 0.45)
    lines([(xx - 14, 827, xx - 9.5, 827), (xx + 9.5, 827, xx + 14, 827)], SLATE, 0.45)
    r = 9.3
    P.print(
        "printed_icon",
        R4(xx - r, 827 - r, xx + r, 827 + r),
        "M4",
        icon="headphones in a disc",
        color=SLATE,
        outlines=[
            [
                [round(X(xx) + 2.85 * math.sin(a), 2), round(Y(827) - 2.85 * math.cos(a), 2)]
                for a in (2 * math.pi * k / 36 for k in range(36))
            ]
        ],
    )
    hx, hy = X(xx), Y(827)
    P.print(
        "printed_icon",
        [hx - 1.7, hy - 1.7, hx + 1.7, hy + 1.7],
        "M4",
        icon="headphones",
        color="#19191a",
        outlines=[
            [
                [round(hx + q * 1.6 * math.sin(a), 2), round(hy + 0.1 - q * 1.6 * math.cos(a), 2)]
                for q, A in ((1, range(-10, 11)), (0.7, range(10, -11, -1)))
                for a in (math.radians(9 * k) for k in A)
            ],
            [[hx - 1.7, hy], [hx - 0.8, hy], [hx - 0.8, hy + 1.6], [hx - 1.7, hy + 1.6]],
            [[hx + 0.8, hy], [hx + 1.7, hy], [hx + 1.7, hy + 1.6], [hx + 0.8, hy + 1.6]],
        ],
    )
for pxs, ks in (((692, 916), (3, 1)), ((1033, 1257), (2, 4))):
    field(
        pxs[0],
        699,
        pxs[1],
        787,
        1.297,
        [TXT[f"{k}_{n}"]["px"] for n in ks for k in ("filter", "flow", "lpf", "hpf", "min2", "max2")],
        rings=[(float(T[f"filter_{n}"].x), float(T[f"filter_{n}"].y), 11.4) for n in ks],
        dot=0.45,
    )
field(919, 556, 1030, 574, 1.297, [TXT["master"]["px"]], dot=0.45)
lines([(917.8, 556, 917.8, 845), (1030.7, 556, 1030.7, 845)], w=0.35)
for k, nm, lab in (
    ("master", "Master volume", "MASTER"),
    ("cuevol", "Headphone volume", "CUE VOL"),
    ("cuemix", "Headphone mix", "CUE MIX"),
):
    P.put("knob_small", f"master.{k}", T[k], "master", nm, label=lab)
    DOT(T[k])
    words(k)
ends("cmin0", "cmax0")
ends("cmin1", "cmax1")
ends("cue_s", "mst_s", "cue", "mst")
words("eqmode")
frame((925.5, 836.3, 1024.5, 846.8), WHITE, 0.3)
EX, EY = photo(297.05, "B12+B1", "middle of the frame", 0.5), photo(245.4, "B12+B1", "middle of the frame", 0.6)
P.place("eq_switch_frame", "master.eq_mode_frame", EX, EY, H - 1.8)
P.put(
    "eq_switch",
    "master.eq_mode",
    (photo(298.1, "B1", "right position, as on the real photo", 0.5), EY),
    "master",
    "EQ mode: 3-band or filter EQ",
    label="EQ MODE",
    in_part="master.eq_mode_frame",
)
words("b3")
words("feq")
CY = photo(328.5, "B12", "slot", 0.4)
P.put(
    "cap_cross",
    "master.crossfader",
    (drw(296.85, "M4", "middle", 0.3), CY),
    "master",
    "Crossfader",
    slot=dict(
        y=CY, x0=photo(271.4, "B12", "slot end", 0.6), x1=photo(322.6, "B12", "slot end", 0.6), w=photo(2.3, "B12", "slot", 0.3)
    ),
)
lines([(900.4, 1109, 900.4, 1187), (1048, 1109, 1048, 1187)], SLATE, 0.35)
lines([(937.3, 1118.5, 937.3, 1178), (1011.5, 1118.5, 1011.5, 1178)], SLATE, 0.35)
for x in (210.3, 383.1):
    P.print(
        "printed_lines",
        [x, 96.8, x, 354.9],
        "M4",
        points=[[x, 96.8, x, 354.9]],
        line_mm=0.3,
        color="#060607",
        note="seam between the fields, not print",
    )

# ---- rear ------------------------------------------------------------------------------------------------------------------------------
rx = lambda px: 297 + ((395 - px / 10) - 296.6) * 1.0235  # column of the flattened rear photo -> x
rz = lambda row: ZT(-37.6 + (837 - row) * 0.10235)


def rear(part, id, px, row, name, **kw):
    P.put(
        part,
        id,
        (
            photo(round(rx(px), 2), "BA", "scaled between the ends of the socket box; B7 agrees within 0.6", 0.8),
            photo(rz(row), "BA", "scaled from the foot of the case", 0.7),
        ),
        "rear",
        name,
        face="rear",
        face_y=float(WALLY),
        **kw,
    )


rear("power_button", "rear.power", 448, 681, "Power", label="POWER")
rear("dc_jack", "rear.dc_in", 612, 683, "DC in 12 V 3 A", label="12V 3A")
rear("usb_b", "rear.usb", 900, 681, "USB", label="USB")
rear("jack_635", "rear.master2_r", 1073, 671, "Master out 2, right, 6.35 mm", label="R")
rear("jack_635", "rear.master2_l", 1229, 671, "Master out 2, left, 6.35 mm", label="L")
rear("rca", "rear.master1_r", 1370, 671, "Master out 1, right, RCA", label="R", style="rca_red")
rear("rca", "rear.master1_l", 1508, 671, "Master out 1, left, RCA", label="L")
rear("lock_slot", "rear.lock", 1654, 669, "Lock slot")
xc = photo(round(rx(751), 2), "BA", "scaled between the ends of the socket box", 0.8)
P.place("cord_clamp", "cord_clamp", xc, WALLY, photo(rz(709.5), "BA", "middle of the bracket", 0.7), face="rear", parent="case")
P.place("clamp_screw", "clamp_screw", xc, WALLY - 1.6, photo(rz(687), "BA", "screw", 0.7), face="rear", parent="cord_clamp")


def rt(w, a, r0, b, r1, **kw):
    x0, x1 = sorted((rx(a), rx(b)))
    P.text(w, [round(x0, 2), rz(r1), round(x1, 2), rz(r0)], "BA", face="rear", color=WHITE, level=-float(WALLY), **kw)


for q in (
    ("POWER", 264, 677, 382, 697),
    ("ON", 516, 647, 548, 660),
    ("OFF", 512, 685, 552, 698),
    ("12V", 543, 764, 588, 782),
    ("3A", 649, 764, 682, 782),
    ("USB", 871, 763, 938, 782),
    ("R", 1067, 739, 1081, 752),
    ("L", 1224, 739, 1237, 752),
    ("MASTER OUT 2", 1031, 765, 1273, 785),
    ("R", 1360, 739, 1375, 752),
    ("L", 1497, 739, 1510, 752),
    ("MASTER OUT 1", 1317, 765, 1553, 785),
):
    rt(*q)


def ri(icon, a, r0, b, r1, **kw):
    x0, x1 = sorted((rx(a), rx(b)))
    P.print(
        "printed_icon",
        [round(x0, 2), rz(r1), round(x1, 2), rz(r0)],
        "BA",
        face="rear",
        icon=icon,
        color=WHITE,
        level=-float(WALLY),
        **kw,
    )


ro = lambda *q: [[round(rx(a), 2), rz(b)] for a, b in q]
ri(
    "button pressed: a low block on a line",
    512,
    665,
    552,
    677,
    outlines=[ro((512, 674), (552, 674), (552, 677), (512, 677)), ro((520, 667), (544, 667), (544, 672), (520, 672))],
)
ri(
    "button out: a high block on a line",
    512,
    701,
    552,
    726,
    outlines=[ro((512, 722), (552, 722), (552, 725.5), (512, 725.5)), ro((520, 702), (544, 702), (544, 720), (520, 720))],
)
disc = lambda a, b, r: [
    [round(rx(a) + r * math.sin(t), 2), round(rz(b) + r * math.cos(t), 2)] for t in (2 * math.pi * k / 24 for k in range(24))
]
ri(
    "centre positive sign: minus, ring with dot, plus",
    421,
    759,
    533,
    786,
    outlines=[
        disc(435, 772, 1.35),
        disc(481, 772, 1.2),
        disc(519, 772, 1.35),
        ro((449, 771), (505, 771), (505, 773.5), (449, 773.5)),
    ],
)
ri(
    "direct current sign: a line over three dashes",
    590,
    768,
    646,
    777,
    outlines=[ro((590, 768), (646, 768), (646, 770.5), (590, 770.5))]
    + [ro((a, 774), (a + 15, 774), (a + 15, 776.5), (a, 776.5)) for a in (590, 610.5, 631)],
)
ri(
    "padlock (draw a plain one)",
    1634,
    733,
    1670,
    777,
    outlines=[
        ro((1634, 750), (1670, 750), (1670, 777), (1634, 777)),
        ro(
            (1640, 750),
            (1640, 738),
            (1646, 733),
            (1658, 733),
            (1664, 738),
            (1664, 750),
            (1659, 750),
            (1659, 740),
            (1645, 740),
            (1645, 750),
        ),
    ],
)

# ---- front -----------------------------------------------------------------------------------------------------------------------------
P.place(
    "front_panel_phones",
    "front_panel_phones",
    photo(128.1, "FR", "middle", 1.0),
    FY - 0.75,
    photo(ZT(-25.3), "FR", "middle", 0.8),
    face="front",
    parent="case",
)
P.place(
    "front_panel_mic",
    "front_panel_mic",
    photo(465.9, "FR", "middle", 1.0),
    FY - 0.75,
    photo(ZT(-25.3), "FR", "middle", 0.8),
    face="front",
    parent="case",
)
fp = lambda x, how: (
    photo(x, "FR+M4", how, 1.0),
    photo(ZT(-24.3), "FR+M4", "24.2 mm below the panel in the artwork, 24.4 on the photo", 0.5),
)
P.put(
    "jack_635",
    "front.phones_635",
    fp(118.7, "photo 119.3, artwork 118.0"),
    "front",
    "Phones 6.35 mm",
    face="front",
    face_y=float(FY),
)
P.put(
    "jack_35",
    "front.phones_35",
    fp(137.0, "photo 137.7, artwork 136.2"),
    "front",
    "Phones 3.5 mm",
    face="front",
    face_y=float(FY),
)
P.put(
    "jack_635",
    "front.mic",
    fp(457.8, "photo 457.4, artwork 458.1"),
    "front",
    "Microphone 6.35 mm",
    face="front",
    face_y=float(FY),
)
P.put(
    "mic_knob",
    "front.mic_level",
    fp(474.6, "photo 475.1, artwork 474.5"),
    "front",
    "Microphone level",
    face="front",
    face_y=float(FY),
)
FL = lambda L: P.print(
    "printed_lines",
    [L[0][0], ZT(L[0][1]) - 0.2, L[-1][2], ZT(L[0][1]) + 0.2],
    "FR",
    face="front",
    level=round(float(FY) - DD, 2),
    color="#8b9399",
    line_mm=0.4,
    points=[[a, ZT(b), c, ZT(d)] for a, b, c, d in L],
)
FL([[107.6, -24.3, 113.2, -24.3], [124.2, -24.3, 133.2, -24.3]])
FL([[446.0, -24.3, 452.3, -24.3], [463.2, -24.3, 468.6, -24.3]])
hx, hz = 104.0, ZT(-24.6)
P.print(
    "printed_icon",
    [101.0, ZT(-27.6), 107.0, ZT(-21.6)],
    "FR",
    face="front",
    level=round(float(FY) - DD, 2),
    color="#8b9399",
    icon="headphones",
    outlines=[
        [
            [round(hx + q * 3.0 * math.sin(a), 2), round(hz + q * 3.0 * math.cos(a), 2)]
            for q, A in ((1, range(-11, 12)), (0.78, range(11, -12, -1)))
            for a in (math.radians(9 * k) for k in A)
        ],
        [[hx - 3.0, hz - 0.3], [hx - 1.6, hz - 0.3], [hx - 1.3, hz - 2.9], [hx - 2.5, hz - 2.9]],
        [[hx + 1.6, hz - 0.3], [hx + 3.0, hz - 0.3], [hx + 2.5, hz - 2.9], [hx + 1.3, hz - 2.9]],
    ],
)
mx = 443.9
P.print(
    "printed_icon",
    [442.7, ZT(-27.2), 445.1, ZT(-21.5)],
    "FR",
    face="front",
    level=round(float(FY) - DD, 2),
    color="#8b9399",
    icon="microphone",
    outlines=[
        [
            [round(mx + 1.2 * math.sin(t), 2), round(ZT(-22.7) + 1.2 * math.cos(t), 2)]
            for t in (2 * math.pi * k / 20 for k in range(20))
        ],
        [[mx - 0.75, ZT(-23.6)], [mx + 0.75, ZT(-23.6)], [mx + 0.55, ZT(-27.2)], [mx - 0.55, ZT(-27.2)]],
    ],
)
P.text("0", [468.6, ZT(-33.0), 470.0, ZT(-31.3)], "FR", face="front", level=round(float(FY) - DD, 2), color="#a9b0b5")
P.text("10", [476.7, ZT(-33.0), 478.9, ZT(-31.3)], "FR", face="front", level=round(float(FY) - DD, 2), color="#a9b0b5")
P.print(
    "printed_dots",
    [470.2, ZT(-30.9), 477.6, ZT(-30.0)],
    "FR",
    face="front",
    level=round(float(FY) - DD, 2),
    color="#a9b0b5",
    dot_mm=0.9,
    points=[[470.7, ZT(-30.4)], [477.1, ZT(-30.4)]],
)
P.brand([143.2, ZT(-32.8), 159.2, ZT(-29.0)], "FR", "product name sign TOUCH", face="front")

# ---- proof and words ---------------------------------------------------------------------------------------------------------------------
if os.path.exists(f"{RAW}/work/flat.json"):
    P.flat_file("TP", "work/flat.json", note="the picture shows other cap positions, and its screen is pasted in 1.6 % too large")
LENS = {  # focal length px, centre x, centre y, k1, width, height of the original picture
    "pp": (3530.351896, 1045.098887, 618.464545, 0.2264806277, 2048, 970),
    "ab1": (1720.251399, 1012.858520, 602.997119, -0.0607242527, 2048, 1369),
    "ab2": (1529.045897, 1018.071093, 618.047172, -0.0996399660, 2048, 1484),
    "b1": (1735.586129, 1110.331489, 399.915178, -0.1537315951, 2032, 1219),
    "b6": (3364.249130, 969.743166, 658.089203, 0.0780562696, 2032, 1219),
    "b7": (3719.590814, 988.236650, 692.311068, 0.2130239703, 2032, 1219),
}


def recipe(k):
    f, u0, v0, k1, w, h = LENS[k]
    return (
        f"THIS CAMERA FITS ONLY THE LENS-CORRECTED PICTURE undist-{k}.jpg (shared raw folder, corrected/), NOT THE ORIGINAL AT THE URL. Make it from the original ({w} x {h} px, do not scale it): "
        f"for each pixel (u, v) of a new {w} x {h} picture take the original at x = u + (u - cx) * k1 * r2, y = v + (v - cy) * k1 * r2, with r2 = ((u - cx)^2 + (v - cy)^2) / f^2, "
        f"f = {f:.6f} px, cx = {u0:.6f}, cy = {v0:.6f}, k1 = {k1:.10f} (the only lens coefficient; k2, k3 and tangential terms are 0); pixel centres at whole numbers counted from 0, cubic interpolation, "
        "the nearest edge pixel repeated outside the original, saved as JPEG quality 95. No padding, no scaling, no homography: the frame stays the same, and focal_px and centre_px of this camera are f and the centre above. "
        "The formula runs from corrected to original pixels, so nothing has to be inverted. The lens values come from a joint solve of all pictures; position and turn were solved again without the test marks."
    )


CORNERS = dict(  # Blender render against the corrected picture at the four corners of the case, mm across the line of sight
    pp="rear left 0.5, rear right 0.8 (1.8 along the panel), front left 0.3, front right about 1.0 (soft edge on a shadow)",
    ab1="rear left 0.3, rear right 0.8, front left 1.0 (1.9 along the panel), front right 0.2",
    ab2="rear left 0.7, rear right 1.2, front left 0.3, front right 0.9",
    b1="rear left 0.6, rear right 0.4, front left 2.1, front right 1.7",
    b6="rear left 0.7, rear right 0.5, front left 0.5, front right 2.8",
    b7="rear left 1.4, rear right 1.3, front left 3.6, front right 3.4",
)
for k in LENS:
    if os.path.exists(f"{RAW}/work/cam-{k}.json"):
        P.camera_file(
            k.upper(),
            f"work/cam-{k}.json",
            note=recipe(k)
            + " Gap at the corners of the case, which lie outside the solving marks (mm across the view): "
            + CORNERS[k]
            + ". Do not measure near a corner with it.",
        )
P.brief = dict(
    summary="Wide black four-channel DJ controller with a fixed, raised 7 inch touchscreen between two silver jog wheels; it leans 19.9 degrees toward the player and hangs 21.5 mm over the rear edge.",
    start_from="Before you lay a render over a picture with a camera of references.json, correct the original with the recipe in that camera's note: all six cameras fit only the lens-corrected picture. No measured sibling. The jog wheel, keys and faders are its own shapes; RCA, jack and USB sockets are standard parts.",
    new_shapes=[
        "Case with all four walls leaning in 22 mm under a vertical lip.",
        "Screen housing that stands on the top and overhangs the rear, with three screw recesses.",
        "Jog rim with 24 shallow facets in gloss black round a bright spun plate.",
        "Wedge fader caps with a white rib that runs over the crest and down both ends.",
        "Pitch cap with both sides hollowed.",
        "Flat framed keys: light body, dark printed face.",
    ],
    look=[
        "Off, all keys are dark with dull grey frames; pads are milky white.",
        "Lit: lime (pitch bend, LOAD), white (SHIFT, BACK), blue (MODE, ON), yellow (SYNC), orange (CUE, PAD MODE, PARAM, CH), green (PLAY/PAUSE), amber rings (SLIP, DECK), pads in any colour.",
    ],
)
P.play = [
    "PLAY/PAUSE: starts and stops the deck; with SHIFT: stutter.",
    "CUE: goes to the cue point; with SHIFT: start of the track.",
    "SYNC: matches the tempo; with SHIFT: makes the deck master.",
    "Pads: eight functions for each deck, chosen by PAD MODE and a pad: hot cue, roll, slicer, sampler, cue loop, saved loop, beat jump, key cue.",
    "Fader effects unit: four small faders set the depth of the effect, the ON key under each switches it.",
    "XCODER: encoder with push for loops; MODE changes what it does.",
    "DECK 3 / DECK 4: turns the left deck from 1 to 3, the right from 2 to 4.",
    "Touchscreen: shows and works the software; waveforms, effects, browser.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
