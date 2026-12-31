"""RANE TTM 57SL, 2 channel battle mixer (2006). The packet describes the later overlay: red frame round the soft-control field, eleven-line fader scales.
Run:  /home/user/envs/measure/bin/python tools/packet.py      (needs the private folder raw/rane-ttm57sl)
Places on the top come from the maker's vector drawing (data sheet p.2), checked on four photos through solved cameras (0.06 to 0.11 mm on words left out).
Heights come from the dimensioned side drawing and the maker's studio photos, the rear wall from two photos of two units that agree within 0.3 mm.
Every reading was made from the case bottom; FOOT is added here, so that all heights of the packet count from the desk."""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "rane-ttm57sl"
RAW = os.environ.get("RAW", f"/home/user/raw/{ID}")
P = Packet(ID, raw=RAW, kit=KIT)

# ---- sources ---------------------------------------------------------------------------------------------------------------
DAT, MAN, OLD = "manual/ttm57sldat.pdf", "manual/ttm57slmanual250.pdf", "manual/3557-TTM57SLDataSheet.pdf"
for k, n, t, tol in (
    ("TOP", 2, "Data sheet p.2: top view, vector drawing, later overlay", 0.15),
    ("SIDE", 2, "Data sheet p.2: left side, vector drawing with dimensions in inches", 0.2),
    ("FRONT", 2, "Data sheet p.2: front, vector drawing with dimensions in inches", 0.2),
):
    P.source(k, DAT, page=n, title=t, tag="drw", tol=tol)
P.source("SPEC", DAT, page=2, title="Data sheet p.2: dimensions and weight")
P.source("SPEC4", DAT, page=4, title="Data sheet p.4: specifications")
for n, t in (
    (3, "what is in the box: package of 4 rubber feet"),
    (6, "overview with the top drawing of the later overlay"),
    (7, "inputs, outputs, LINE / PHONO switches, USB light"),
    (8, "program controls, kill lights, contour, reverse, meter"),
    (9, "phones, FlexFX loop, mic, output levels"),
    (38, "what the soft controls P1, P2, J1, J2 and B1 to B6 do"),
    (48, "the magnetic faders"),
    (49, "faceplate off: screws and steps"),
):
    P.source(f"M{n}", MAN, page=n, title=f"Manual 2.5.0 p.{n}: {t}")
P.source(
    "O1",
    OLD,
    page=1,
    title="Preliminary data sheet, February 2006, p.1: top of the first edition, vector drawing",
    tag="drw",
    tol=0.2,
)
P.source(
    "O4", OLD, page=4, title="Preliminary data sheet, February 2006, p.4: front and rear, vector drawing", tag="drw", tol=1.3
)
for k, f, t in (
    ("HERO", "photo/ttm57sl_hero.png", "Data sheet p.1: maker studio photo at an angle from the front (later overlay)"),
    ("REAR", "photo/ttm57sl_rear.png", "Data sheet p.1: maker studio photo of the rear"),
    ("BARE", "photo/ttm57sl_bare_panel.png", "Manual p.49: photo with the faceplate off"),
    ("FADOUT", "photo/ttm57sl_fader_out.png", "Manual p.49: photo of a fader taken out"),
    ("B_TOP", "bonedo_Rane_TTM57SL__front.jpg", "Test report: real unit from straight above (first edition), 7 px per mm"),
    (
        "B_REAR",
        "googleapis_Rane_TTM57SL__back-2048x1229.jpg",
        "Test report: rear of the real unit, standing on its four rubber feet",
    ),
    ("B_LOW", "googleapis_Rane_TTM57SL__Image_1-2048x1229.jpg", "Test report: low view over the front edge, 14 px per mm"),
    ("B_FADER", "googleapis_Rane_TTM57SL__Fader-2048x1229.jpg", "Test report: lower plate from above, 8.5 px per mm"),
    ("B_KEYS", "bonedo_Rane_TTM57SL__Buttons-2048x1229.jpg", "Test report: close-up of keys and joysticks"),
    ("B_EQ", "googleapis_Rane_TTM57SL__EQ.jpg", "Test report: close-up of the EQ knobs"),
    ("B_CAPS", "googleapis_Rane_TTM57SL__Image_3-2048x1229.jpg", "Test report: fader caps from the side with their steel handle"),
    (
        "ANGLE",
        "long-mcquade_xl_ttm57slo.jpg",
        "Shop: maker studio photo of an early unit from above the front left corner; the left end and its vents",
    ),
    (
        "A_FRONT",
        "audiofanzine_rane-ttm-57sl-6789223.jpg",
        "Used unit: front wall with foot switch jack, headphone jacks and screw",
    ),
    ("A_TOP", "audiofanzine_rane-ttm-57sl-6806835.png", "Used unit of the later overlay from above: red frame, fader scales"),
    ("L_FRONT", "long-mcquade_xl_ttm57slfp.webp", "Shop: straight front picture of the maker"),
    ("OPEN", "djworx_rane-ttm-57sl-12.jpg", "Review 2006: opened unit from above, slots in the bottom"),
    ("BARE2", "djworx_rane-ttm-57sl-11.jpg", "Review 2006: faceplate off"),
    ("SELECT", "djworx_rane-ttm-57sl-15.jpg", "Review 2006: INPUT selector close up"),
    ("SKULL", "djworx_rane-ttm-57sl-07.jpg", "Review 2006: kill light lit"),
    (
        "LEFT",
        "marktplaats_033a1080-5029-4278-848c-1c99df2042ac.jpg",
        "Used unit from behind left: the left end with all six vents",
    ),
    ("USED", "marktplaats_611d7ff5-6a86-43a1-a277-93449f8dbc78.jpg", "Used unit from behind"),
):
    P.source(k, f, title=t)
SHOP = json.load(open(f"{RAW}/work/spares57.json"))


def SP(n):
    """RANE's own part title (it often holds a size) as a source: P<number>"""
    if "P" + n not in P.src:
        P.source(
            "P" + n,
            url=SHOP[n]["page"],
            title="Part title: " + SHOP[n]["title"].replace(" - Rane", "").replace(" - RANE", ""),
            kind="page",
        )
    return "P" + n


for (
    n
) in "15843 19989 19137 18785 18796 16478 11949 15715 11952 19373 15836 15837 15838 15353 13305 12770 13448 12773 20066 15642 15527 15640 15839 18738 18739 18758 16471 16166 11552 12061 17794 9676 4734 9685 19208 13526 14287 13671 2968 7473 3088 11353 16184 20641-A 17375".split():
    SP(n)
T, FF = P.drawing("work/top.json", "TOP"), P.drawing("work/front.json", "FRONT")
RAWTOP = json.load(open(f"{RAW}/work/top.json"))
WORDS_REAR = json.load(open(f"{RAW}/work/words-rear.json"))
top = lambda v, what="", tol=0.15: drw(v, "TOP", what, tol)
side = lambda v, what="", tol=0.2: drw(v, "SIDE", what, tol)
front = lambda v, what="", tol=0.2: drw(v, "FRONT", what, tol)
hero = lambda v, what="", tol=0.3: photo(v, "HERO", what, tol)
rear = lambda v, what="", tol=0.2: photo(v, "REAR+B_REAR", what, tol)
bare = lambda v, what="", tol=0.4: photo(v, "BARE", what, tol)
low = lambda v, what="", tol=0.2: photo(v, "B_LOW", what, tol)
pic = lambda v, src, what="", tol=0.3: photo(v, src, what, tol)
R2 = lambda v: round(float(v), 3) + 0.0

# ---- body ------------------------------------------------------------------------------------------------------------------
W, D = pub(254.0, "SPEC", "10 in"), pub(337.82, "SPEC", "13.3 in")
FOOT = pic(5.9, "B_REAR", "rubber pads of the used unit, read by the distances of the rear sockets", 0.6)
H = side(78.74, "label 3.1 in: case bottom to the top face") + FOOT
CX, CY, X0, X1, Y0, Y1 = 127.0, 168.91, 12.7, 241.3, 6.35, 331.47
Z = lambda v: FOOT + v  # a height over the case bottom, turned into a height over the desk
UP = 1.61  # the lower faceplate stands so much over the upper film
P.identity = dict(
    brand="RANE",
    model="TTM 57SL",
    maker="Rane Corporation (now part of inMusic)",
    category="mixer",
    decks=0,
    mixer_channels=2,
    year_released=pub(2006, "O1", "preliminary data sheet of February 2006"),
    status="discontinued",
    naming='Show as "in the style of a 2-channel battle mixer"; never as the maker\'s product.',
    colours=["black"],
    editions=[
        "MEASURED HERE: the later overlay. A red frame runs round the soft-control field (P1, P2, J1, J2, B1 to B6), the faders have eleven scale lines each, logos and model name stand in the lower plate. Data sheet p.2, both maker studio photos and the manual 2.5.0 show it.",
        "First edition (2006): no red frame, hour-glass figures with three ticks beside the faders, partner logos beside DECK and GROUP, a large maker logo at the lower left; the rear also says MADE IN U.S.A. The test report, the used units and the 2006 review show it. Metal, holes, knobs, caps and keys are the same.",
        "Pre-series unit of the maker's first studio photo and of the February 2006 data sheet: wider keys (8.68 in holes of 10.29 mm). No sold unit shows them.",
        "Rear sockets: gold RCA barrels, a pale DIP switch and flat ground posts on the maker photo; pale nickel RCA barrels, a light blue DIP switch and domed posts on the used units.",
    ],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=pic(0.7, "B_TOP", "corner of the panel from above", 0.3),
    wall_y=dict(rear=Y0, front=Y1),
    published=dict(
        width_mm=pub(254.0, "SPEC", "10 in, front panel"),
        depth_mm=pub(337.82, "SPEC", "13.3 in, front panel"),
        height_mm=pub(76.2, "SPEC", "coffin depth 3 in (7.7 cm): case only, without panel, knobs and feet"),
        weight_kg=pub(3.8, "SPEC", "8.5 lb"),
    ),
    measured=dict(
        case_width_mm=front(228.6, "label 9 in"),
        case_depth_mm=side(325.12, "label 12.8 in"),
        case_bottom_above_desk_mm=FOOT,
        overall_height_mm=side(99.06, "case bottom to the flat knob tops: 3.1 in and 0.8 in") + FOOT,
        projection_over_panel_mm=side(20.32, "label .8 in"),
        front_jacks_over_wall_mm=side(7.62, "label .3 in, from the front wall"),
        overhang=dict(
            left=front(12.7, "end of the case to the edge of the panel"),
            right=front(12.7, "the same"),
            rear=side(6.35, "rear wall to the rear edge of the panel"),
            front=side(6.35, "front wall to the front edge of the panel"),
            note="the top panel stands over the steel case on all four sides; it hangs in a coffin by its four side notches",
        ),
        panel_stack=dict(
            sheet=pub(1.905, "P19137", "0.075 in in the part name"),
            film=side(0.35, "rest up to the 3.1 in label", 0.15),
            gap_under_lower_plate=low(0.85, "dark gap between the steel panel and the lower plate, seen from the front", 0.2),
            lower_plate=low(0.9, "edge of the lower plate from the front", 0.1),
            lower_film=low(0.3, "edge of its film from the front", 0.15),
            lower_plate_over_upper_film=pic(
                UP,
                "HERO+REAR+B_REAR",
                "surface of the lower plate: 80.24, 80.35 and 80.53 over the case bottom in three solved photos",
                0.2,
            ),
        ),
    ),
    feet=dict(
        count=4,
        dia_mm=12.7,
        centres_mm=[[26.45, 26.6], [226.25, 26.6], [26.45, 311.2], [226.25, 311.2]],
        note="square pads that come loose in the box (manual p.3); the used unit of the test report stands on them, the maker photos and other used units show none. Rear pair measured, front pair taken as its mirror image",
    ),
    engine=dict(
        body_color="#1b1c1e",
        face_color="#1b1c1e",
        top_color="#231f20",
        legend_color="#ffffff",
        legend_dim_color="#b1b7bc",
        top_roughness=0.6,
        top_metalness=0.0,
    ),
    seams=[
        dict(y0=176.99, y1=177.75, what="end of the upper film; the lower plate stands 1.6 mm higher from here to the front edge")
    ],
)
P.materials = [
    dict(
        part="upper film and film of the lower plate",
        material="Lexan film, printed from below",
        finish="matt, fine grain; black with two grey fields, white and light grey printing",
        color="#231f20",
        src="TOP",
    ),
    dict(part="grey fields", material="print", finish="same texture, no step", color="#4d4d4f", src="TOP"),
    dict(
        part="top panel",
        material="0.075 in electro-galvanised steel, painted",
        finish="black texture paint, coarse grain",
        color="#1c1b1b",
        src="BARE",
    ),
    dict(
        part="chassis",
        material="0.048 in electro-galvanised steel, painted",
        finish="black fine texture paint",
        color="#1b1c1e",
        src="B_LOW",
    ),
    dict(
        part="rear wall",
        material="0.036 in electro-galvanised steel, painted",
        finish="black fine texture paint, white printing",
        color="#1b1c1e",
        src="REAR",
    ),
]
P.specs = dict(
    power="100 to 240 V AC, 50/60 Hz, 20 W, inlet with switch",
    audio="24 bit inside, 44.1 kHz",
    weight_kg=3.8,
    usb="USB 1.1, 8 channels of 16 bit / 44.1 kHz",
    faders="three magnetic no-contact faders",
    in_the_box="four loose rubber feet, power cord, USB cable, control records and CDs",
)
P.io = [
    dict(panel="rear", what="MAIN balanced, XLR male", count=2),
    dict(panel="rear", what="BOOTH balanced, 1/4 in TRS", count=2),
    dict(panel="rear", what="AUX OUT, RCA", count=2),
    dict(panel="rear", what="AUX IN, RCA", count=2),
    dict(panel="rear", what="PGM inputs 1 to 4, RCA", count=8),
    dict(panel="rear", what="FlexFX RETURN and SEND, 1/4 in TS", count=4),
    dict(panel="rear", what="MIC balanced, 1/4 in TRS", count=1),
    dict(panel="rear", what="LINE / PHONO switch, four levers", count=1),
    dict(panel="rear", what="phono ground posts", count=2),
    dict(panel="rear", what="USB type B with blue light", count=1),
    dict(panel="rear", what="power inlet with switch", count=1),
    dict(panel="front", what="FOOT SWITCH 1/4 in", count=1),
    dict(panel="front", what="HEADPHONES 1/4 in", count=1),
    dict(panel="front", what="HEADPHONES 3.5 mm", count=1),
]


# ---- shapes ----------------------------------------------------------------------------------------------------------------
def arc(cx, cy, r, a0, a1, n=8):
    return [
        [R2(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n))), R2(cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)))]
        for i in range(n + 1)
    ]


def rrect(x0, y0, x1, y1, r, n=5):
    return (
        arc(x1 - r, y0 + r, r, -90, 0, n)
        + arc(x1 - r, y1 - r, r, 0, 90, n)
        + arc(x0 + r, y1 - r, r, 90, 180, n)
        + arc(x0 + r, y0 + r, r, 180, 270, n)
    )


def circle(cx, cy, dia, n=32):
    return arc(cx, cy, dia / 2, 0, 360 - 360 / n, n - 1)


def slotted(x0, y0, x1, y1, r, slots):
    """a plate outline with round-ended notches open to both ends: slots = [(y0, y1, end of the left one, end of the right one)]"""
    right, left = [], []
    for a, b, xl, xr in slots:
        q = (b - a) / 2
        right += (
            [[x1, a]]
            + [
                [R2(xr + q - q * math.sin(math.radians(t))), R2((a + b) / 2 - q * math.cos(math.radians(t)))]
                for t in range(0, 181, 15)
            ]
            + [[x1, b]]
        )
    for a, b, xl, xr in slots[::-1]:
        q = (b - a) / 2
        left += (
            [[x0, b]]
            + [
                [R2(xl - q + q * math.sin(math.radians(t))), R2((a + b) / 2 + q * math.cos(math.radians(t)))]
                for t in range(0, 181, 15)
            ]
            + [[x0, a]]
        )
    return (
        arc(x1 - r, y0 + r, r, -90, 0, 4)
        + right
        + arc(x1 - r, y1 - r, r, 0, 90, 4)
        + arc(x0 + r, y1 - r, r, 90, 180, 4)
        + left
        + arc(x0 + r, y0 + r, r, 180, 270, 4)
    )


rel = lambda pts, cx, cy: [[R2(x - cx), R2(y - cy)] for x, y in pts]
CROSS = lambda s, w, z, h: [dict(box=[s, w, h], at=[0, 0, z - h], cut=True), dict(box=[w, s, h], at=[0, 0, z - h], cut=True)]
hexagon = lambda af, a=0: [
    [R2(af / math.sqrt(3) * math.cos(math.radians(60 * i + a))), R2(af / math.sqrt(3) * math.sin(math.radians(60 * i + a)))]
    for i in range(6)
]
POTS = "F194 F195 F196 F197 F198 F199 F200 F201 F205 F209 F206 F207 F208 F210 F211 F212 F204 F248".split()
INPUTS = "F202 F203".split()
ENC = "F247 F250".split()
JOY = "F251 F252".split()
KEYS = "F225 F226 F227 F249 F228 F229 F230 F242 F243 F244 F231 F241 F232 F236 F237 F238 F239 F240 F245 F233 F234 F235".split()
SLIDE, FADERS, LARGE = "F253 F254 F256 F255".split(), "F258 F257 F260".split(), "F218 F215 F217 F216".split()
SMALL = [
    (57.15, 11.53),
    (196.85, 11.53),
    (18.29, 89.41),
    (235.71, 89.41),
    (18.29, 198.63),
    (235.71, 198.63),
    (18.29, 312.92),
    (235.71, 312.92),
]
FIELDS = [(k, T[k].x, T[k].y) for k in POTS + INPUTS + ENC + JOY + KEYS + LARGE + ["F246"]]


def holes(y0, y1, small=6.68):
    """the round holes and slots between two lines, as outlines in plan"""
    q = [circle(x, y, 8.63 if k in KEYS else R2(T[k].w)) for k, x, y in FIELDS if y0 < y < y1] + [
        circle(x, y, small) for x, y in SMALL if y0 < y < y1
    ]
    return q + [rrect(T[k].x0, T[k].y0, T[k].x1, T[k].y1, 2.1) for k in SLIDE + FADERS if y0 < T[k].y < y1]


NOTCH = [(35.175, 41.525, 7.34, 246.66), (290.445, 296.795, 7.34, 246.66)]
NOTCH_UP = [(34.29, 42.42, 8.23, 245.77)]
NOTCH_LOW = [(287.09, 300.30, 10.77, 243.23)]
NOTCH_PLATE = [(288.1, 299.3, 9.75, 244.25)]

# ---- case ------------------------------------------------------------------------------------------------------------------
SH, hw, zt = pub(1.22, "P15843", "0.048 in in the part name"), 114.3, 75.4
U = (
    arc(-hw + 2, 2, 2, 180, 270, 6)
    + arc(hw - 2, 2, 2, 270, 360, 6)
    + [[hw, zt], [hw - 9, zt], [hw - 9, zt - 1.22], [hw - 1.22, zt - 1.22]]
    + arc(hw - 2, 2, 0.78, 360, 270, 4)
    + arc(-hw + 2, 2, 0.78, 270, 180, 4)
    + [[-hw + 1.22, zt - 1.22], [-hw + 9, zt - 1.22], [-hw + 9, zt], [-hw, zt]]
)
VENT, SLOT = rrect(-12.5, -0.7, 12.5, 0.7, 0.69, 6), rrect(-0.8, -12.7, 0.8, 12.7, 0.79, 5)
BOTTOM = [61.1, 68.7, 76.3, 84.0, 91.6, 99.2, 151.3, 159.0, 166.6, 174.2, 181.8, 189.4]
P.part(
    "chassis",
    "Chassis: folded steel tray with bottom, both ends and front wall",
    "chassis",
    dict(w=front(228.6, "label 9 in"), d=side(325.12, "label 12.8 in"), h=side(76.2, "label 3.0 in")),
    dims=dict(
        sheet=SH,
        long_corner_r=rear(2.0, "outside of the long lower folds seen from behind", 0.5),
        front_lower_corner_r=pic(0.4, "ANGLE", "lower front edge looks sharp", 0.4),
        ends_top=rear(75.4, "the folded top of the end walls stands 1.0 to 1.1 under the panel; light shines through there", 0.3),
        flange_w=est(9.0, "inward flange at the top of the ends: seen from behind as a thick edge, its width is hidden", 4),
        front_joint_w=pic(0.5, "ANGLE", "dark joint between front wall and end wall, narrower toward the bottom", 0.3),
        vent_w=pic(25.0, "ANGLE", "left end; the SIXTY-ONE drawing shows 25.4", 0.4),
        vent_h=pic(1.4, "ANGLE", "left end", 0.2),
        vent_count=pic(6, "LEFT", "counted"),
        vent_pitch=pic(5.0, "ANGLE", "two lowest: 4.9; the SIXTY-ONE drawing has 5.08", 0.15),
        vent_first_z=pic(42.05, "ANGLE", "middle of the lowest one above the case bottom", 0.3),
        vent_y=pic(242.0, "ANGLE", "middle of all six from the rear edge of the panel", 0.3),
        bottom_slot_l=pic(25.4, "OPEN", "long slots in the bottom", 0.8),
        bottom_slot_w=pic(1.6, "OPEN+BARE", "width", 0.4),
        bottom_slot_pitch=pic(7.62, "OPEN+BARE", "0.3 in", 0.1),
        bottom_slot_y=pic(242.5, "OPEN+BARE", "middle", 1.0),
        bottom_slots=pic(12, "OPEN", "two groups of six; the two at the far left are hidden by a cable"),
    ),
    look=dict(type="chassis"),
    profile=dict(
        kind="solids",
        c="drw",
        src="FRONT",
        tol=0.3,
        base="case bottom, 5.9 above the desk on its pads; x and y from the middle of the panel",
        solids=[dict(pts=U, d=325.12), dict(box=[225.2, 1.22, 76.2], at=[0, 161.95, 0])]
        + [dict(pts=VENT, d=6, turn=90, at=[-113.7, 73.09, R2(42.05 + 5.0 * i)], cut=True) for i in range(6)]
        + [dict(xy=SLOT, h=4, at=[R2(x - 127), 73.6, -1.5], cut=True) for x in BOTTOM],
    ),
    material="steel 1.22 mm, electro-galvanised, painted",
    colour="#1b1c1e",
    finish="fine black texture paint, dull",
    detail=[
        "One sheet folded to a tray: round folds along the two long lower edges, the front wall is folded up between the end walls and leaves a thin dark joint at both front corners (the bright line beside it is the cut edge of the end wall).",
        "Six long vents with round ends, one over the other, in the left end; the right end looks plain on the only picture that shows it (at a grazing angle).",
        "Two groups of six long slots in the front half of the bottom, under the faders.",
        "The panel stands 12.7 mm over it left and right and 6.35 mm at the front and the rear.",
    ],
    refs=[
        ("FRONT", "front with width and height labels"),
        ("SIDE", "left side with depth and height labels"),
        ("ANGLE", "front wall, left end, joint and vents"),
        ("LEFT", "left end with all six vents"),
        ("OPEN", "inside from above: bottom slots"),
        ("BARE", "bottom slots through the openings of the panel"),
        ("B_REAR", "end walls and folds from behind"),
        ("P15843", "sheet 0.048 in in the part name"),
    ],
    build=[
        "Pull the U outline (bottom, two ends, top flanges; sheet 1.22) along the depth of 325.12.",
        "Set the front wall between the end walls, joint about 0.5 mm left and right.",
        "Cut six vents through the left end and twelve slots through the bottom.",
        "The rear stays open for the rear plate.",
        "Openings behind the front sockets are hidden by the sockets.",
    ],
    unknown=[
        "rear half of the bottom (hidden by circuit boards on the only picture of the inside)",
        "labels on the bottom",
        "true width of the top flanges",
    ],
)
P.place("chassis", "chassis", CX, CY, FOOT, note="x and y are the middle of the panel; z is the case bottom")
RCA = [
    (122.67, "aux.out", "Aux out", "aux"),
    (108.68, "aux.in", "Aux in", "aux"),
    (94.69, "input.4", "Input 4", "pgm 2"),
    (80.70, "input.3", "Input 3", "pgm 2"),
    (66.71, "input.2", "Input 2", "pgm 1"),
    (52.72, "input.1", "Input 1", "pgm 1"),
]
JACK = [
    (110.68, 18.85, "booth.right", "Booth out, right", "booth", "RIGHT", 36),
    (93.05, 18.85, "booth.left", "Booth out, left", "booth", "LEFT", 22),
    (75.58, 18.85, "flexfx.return_right", "FlexFX return, right", "flexfx loop", "RIGHT", -2),
    (58.05, 18.85, "flexfx.return_left", "FlexFX return, left", "flexfx loop", "LEFT", 55),
    (40.58, 18.85, "flexfx.send_right", "FlexFX send, right", "flexfx loop", "RIGHT", 2),
    (23.05, 18.85, "flexfx.send_left", "FlexFX send, left", "flexfx loop", "LEFT", 12),
    (23.25, 55.45, "mic.input", "Mic input, balanced", "mic", "MIC", 51),
]
ZM = 38.6
own = lambda x, z: (R2(127 - x), R2(ZM - z))  # the rear plate's own axes: x to the right as one looks at it, y down
RH = (
    [circle(*own(x, z), 11.1) for x, *_ in RCA for z in (55.43, 41.44)]
    + [circle(*own(x, z), 11.6) for x, z, *_ in JACK]
    + [circle(*own(x, 25.1), 21.4, 40) for x in (162.93, 138.27)]
    + [circle(*own(x, 48.75), 7) for x in (173.5, 148.95)]
    + [circle(*own(201.0, 14.9), 3.6, 20)]
)
for x, z, a, b, r in ((221.2, 35.35, 27.6, 34.4, 1.0), (191.25, 18.6, 12.7, 11.4, 0.3), (38.75, 56.75, 13.2, 11.2, 0.3)):
    u, v = own(x, z)
    RH.append(rrect(u - a / 2, v - b / 2, u + a / 2, v + b / 2, r, 3))
P.part(
    "rear_plate",
    "Rear plate with all sockets",
    "plate",
    dict(
        w=rear(226.2, "between the end walls", 0.4),
        hgt=rear(75.2, "from the cut edge of the bottom sheet up to the panel", 0.6),
        protrude=pub(0.91, "P19989", "0.036 in in the part name"),
    ),
    dims=dict(
        middle_above_case_bottom=rear(ZM, "middle of its height", 0.4),
        joint_w=rear(0.4, "thin dark joint to each end wall, closed below about 6 mm", 0.2),
        rca_hole_dia=pic(11.1, "O4", "hole round each RCA socket", 0.2),
        dip_hole_w=pic(13.2, "O4", "opening for the LINE / PHONO switch", 0.3),
        dip_hole_h=pic(11.2, "O4", "opening for the LINE / PHONO switch", 0.3),
        light_hole_dia=rear(3.6, "hole of the USB light", 0.3),
    ),
    look=dict(type="plate"),
    profile=dict(
        kind="outline_xy",
        c="photo",
        src="REAR+B_REAR",
        tol=0.3,
        base="back of the plate; x right and y down as you look at the rear",
        xy=rrect(-113.1, -37.6, 113.1, 37.6, 0.4, 2),
        holes=RH,
    ),
    material="steel 0.91 mm, electro-galvanised, painted",
    colour="#1b1c1e",
    finish="fine black texture paint; white printing",
    detail=[
        "A plate of its own (RANE calls it I/O), its face level with the ends of the case; the cut edge of the bottom sheet shows as a line under it.",
        "Holes behind the 1/4 in, XLR, ground, USB and mains sockets are covered by the sockets; their size is taken from what covers them.",
    ],
    refs=[
        ("REAR", "maker photo"),
        ("B_REAR", "used unit"),
        ("USED", "second used unit"),
        ("O4", "vector drawing of 2006: hole sizes; its places are shifted by 1.3 mm, do not use them"),
        ("P19989", "sheet 0.036 in in the part name"),
    ],
    build=["Flat plate between the end walls.", "Cut the holes.", "Print the words and brackets."],
)
P.place(
    "rear_plate",
    "rear_plate",
    CX,
    Y0 + 0.91,
    Z(ZM),
    face="rear",
    note="x, y, z = middle of its back; its face is level with the rear edges of the case",
)

# ---- panel, films, lower faceplate -----------------------------------------------------------------------------------------
OPENINGS = [
    rrect(51.97, 220.2, 95.2, 273.3, 0.5, 2),
    rrect(148.05, 220.2, 190.7, 273.3, 0.5, 2),
    rrect(100.4, 286.05, 153.5, 329.3, 0.5, 2),
    rrect(91.2, 196.8, 148.05, 211.9, 0.5, 2),
]
METAL = (
    [q for q in holes(0, 177.4)]
    + [circle(x, y, 8.63) for k, x, y in FIELDS if y > 177.4]
    + [rrect(T[k].x0, T[k].y0, T[k].x1, T[k].y1, 2.1) for k in ("F254", "F256", "F255")]
    + OPENINGS
    + [circle(x, y, 3.4, 16) for x in (113.41, 139.83) for y in [217.98 + 5.08 * i for i in range(10)]]
)
P.part(
    "panel",
    "Top panel (steel, carries everything)",
    "plate",
    dict(w=W, d=D, h=pub(1.905, "P19137", "0.075 in in the part name")),
    dims=dict(
        corner_r=pic(0.7, "B_TOP", "corner from above", 0.3),
        notch_w=top(6.35, "mounting notch, open to the side", 0.1),
        notch_depth=top(7.34, "from the edge to the round end", 0.1),
        notch_1_y=top(38.35, "middle"),
        notch_2_y=top(293.62, "middle"),
        fader_opening_w=bare(43.2, "opening under each channel fader", 0.3),
        fader_opening_d=bare(53.1, "opening under each channel fader", 0.3),
        crossfader_opening_w=bare(53.1, "", 0.3),
        crossfader_opening_d=bare(43.25, "", 0.3),
        cable_opening_w=bare(56.85, "opening behind the meter", 0.3),
        cable_opening_d=bare(15.1, "opening behind the meter", 0.3),
    ),
    look=dict(type="plate"),
    profile=dict(
        kind="outline_xy",
        c="drw",
        src="TOP",
        tol=0.15,
        base="underside, 76.49 above the case bottom; x and y from the middle of the panel",
        xy=rel(slotted(0, 0, 254, 337.82, 0.7, NOTCH), CX, CY),
        holes=[rel(q, CX, CY) for q in METAL],
    ),
    material="steel 1.905 mm, electro-galvanised, painted",
    colour="#1c1b1b",
    finish="black texture paint, coarse grain; seen as the outer rim, in the notches and in the gap under the lower plate",
    detail=[
        "Four mounting notches, 6.35 wide with a round end, open to the sides.",
        "Under the lower faceplate it has four large openings: one for each fader and one for a cable.",
        "Four threaded inserts carry the lower faceplate 0.85 mm above it.",
    ],
    refs=[
        ("TOP", "outline and notches"),
        ("SIDE", "panel over the case with labels"),
        ("BARE", "the painted panel with the faceplate off"),
        ("BARE2", "the same on a unit of 2006"),
        ("B_LOW", "its front edge"),
        ("P19137", "sheet 0.075 in in the part name"),
    ],
    build=["Rounded plate with four open notches.", "Cut the holes of the controls and the four large openings."],
    unknown=["holes in its rear half are hidden under the film: taken like the holes in the film", "holes under the lights"],
)
P.place("panel", "panel", CX, CY, Z(side(76.485, "underside", 0.25)))
P.part(
    "film_upper_cover",
    "Upper printed film (top cover, carries the printing)",
    "plate",
    dict(w=T["F2"].w, d=T["F2"].h, h=side(0.35, "rest up to the 3.1 in label", 0.15)),
    dims=dict(
        corner_r=top(1.0, "F2", 0.3),
        notch_w=top(8.13, "wider than the notch of the panel"),
        notch_depth=top(8.23, "from the edge of the panel to the round end"),
        rim=top(0.89, "steel seen round the film"),
    ),
    look=dict(type="plate"),
    profile=dict(
        kind="outline_xy",
        c="drw",
        src="TOP",
        tol=0.15,
        base="underside, 78.39 above the case bottom; x and y from its own middle",
        xy=rel(slotted(0.89, 0.89, 253.11, 176.99, 1.0, NOTCH_UP), 127.0, 88.94),
        holes=[rel(q, 127.0, 88.94) for q in holes(0, 177.4)],
    ),
    material="Lexan film with printing",
    colour="#231f20",
    finish="matt, fine grain; black, two grey fields, a red frame, white and light grey printing",
    detail=[
        "Glued on the painted panel; 0.89 mm of steel stays free round it.",
        "The lights shine through round windows in the film; the film has no holes there.",
        "The numbers 1 to 4 at the INPUT knobs can be lit from behind.",
    ],
    refs=[
        ("TOP", "printing and openings"),
        ("HERO", "the later film on the maker photo"),
        ("A_TOP", "the later film on a used unit"),
        ("B_TOP", "the same metal with the first film"),
        ("P18785", "part title OVERLAY TOP"),
    ],
    build=[
        "Thin film with two notches.",
        "Cut every opening right through, not the light windows.",
        "Print the grey fields first, then the red frame, dots and words.",
    ],
)
P.place("film_upper_cover", "film_upper_cover", 127.0, 88.94, Z(side(78.39, "on the panel", 0.25)))
LP = (0.95, 177.55, 253.05, 336.95)
LC = (127.0, 257.25)
P.part(
    "faceplate_lower",
    "Lower faceplate over the faders (steel)",
    "plate",
    dict(
        w=pic(252.1, "ANGLE", "its rim seen outside the film", 0.5),
        d=pic(159.4, "ANGLE", "its rim seen outside the film", 0.6),
        h=low(0.91, "its front edge", 0.1),
    ),
    dims=dict(
        corner_r=pic(0.6, "ANGLE", "corner", 0.3),
        notch_w=pic(11.2, "ANGLE+B_TOP", "wide cut round the mounting notch", 0.4),
        notch_depth=pic(9.75, "ANGLE+B_TOP", "from the edge of the panel to its round end", 0.4),
        rim=pic(0.95, "ANGLE", "steel seen round its film", 0.3),
        gap_below=low(0.85, "dark gap over the panel", 0.2),
    ),
    look=dict(type="plate"),
    profile=dict(
        kind="outline_xy",
        c="photo",
        src="ANGLE+TOP",
        tol=0.4,
        base="underside, 79.15 above the case bottom; x and y from its own middle",
        xy=rel(slotted(*LP, 0.6, NOTCH_PLATE), *LC),
        holes=[rel(q, *LC) for q in holes(177.4, 338, 5.9)],
    ),
    material="steel 0.91 mm, painted",
    colour="#1c1b1b",
    finish="black texture paint, seen as a rim and in the wide side notches",
    detail=[
        "Held by four small countersunk screws (4-40) on four inserts, so a dark gap of 0.85 mm runs round it.",
        "It comes off to reach the faders (manual p.49).",
    ],
    refs=[
        ("B_LOW", "front edge: plate, gap and panel"),
        ("ANGLE", "rim, corner and side notch"),
        ("TOP", "openings"),
        ("M49", "how it comes off"),
        ("P18796", "part title OVERLAY DECOR"),
    ],
    build=["Plate with two wide side notches and the openings of its film.", "Leave 0.85 mm of air under it."],
    unknown=["the shop lists it (16479) without a picture"],
)
P.place("faceplate_lower", "faceplate_lower", *LC, Z(low(79.15, "gap 0.85 over the metal", 0.25)))
P.part(
    "film_lower_cover",
    "Printed film of the lower faceplate (top cover, carries the printing)",
    "plate",
    dict(w=T["F1"].w, d=T["F1"].h, h=low(0.3, "its front edge", 0.15)),
    dims=dict(
        corner_r=top(1.0, "F1", 0.3),
        notch_w=top(13.21, "wide cut round the mounting notch"),
        notch_depth=top(10.77, "from the edge of the panel to the round end"),
    ),
    look=dict(type="plate"),
    profile=dict(
        kind="outline_xy",
        c="drw",
        src="TOP",
        tol=0.15,
        base="underside, 80.05 above the case bottom; x and y from its own middle",
        xy=rel(slotted(1.88, 177.75, 252.12, 335.94, 1.0, NOTCH_LOW), 127.0, 256.84),
        holes=[rel(q, 127.0, 256.84) for q in holes(177.4, 338)],
    ),
    material="Lexan film with printing",
    colour="#231f20",
    finish="matt, fine grain; black with one large grey field, white and light grey printing",
    detail=[
        "Its surface stands 1.6 mm over the upper film.",
        "The twenty meter lights and the four key lights shine through round windows.",
        "The drawing shades a strip along its left and right side; no photo shows such a strip.",
    ],
    refs=[
        ("TOP", "printing and openings"),
        ("HERO", "maker photo"),
        ("B_FADER", "the same plate with the first film"),
        ("P16478", "the film on its own"),
    ],
    build=["Thin film with two wide notches on the lower faceplate.", "Print the grey field first."],
)
P.place(
    "film_lower_cover", "film_lower_cover", 127.0, 256.84, Z(pic(80.05, "HERO+REAR", "surface 80.35 in three solved photos", 0.2))
)
P.part(
    "insert",
    "Threaded insert that carries the lower faceplate",
    "other",
    dict(dia=bare(6.0, "round head", 0.3), h=low(0.76, "fills the gap up to the plate", 0.2)),
    dims=dict(thread_dia=pub(2.84, "M49", "4-40 screws"), hole_dia=bare(2.9, "hole", 0.4)),
    look=dict(type="nut"),
    profile=dict(
        kind="revolve",
        c="photo",
        src="BARE",
        tol=0.3,
        base="top of the steel panel",
        rz=[[1.45, -1.9], [2.4, -1.9], [2.4, 0], [3.0, 0], [3.0, 0.76], [1.45, 0.76], [1.45, -1.9]],
    ),
    material="zinc-plated steel",
    colour="#8f8f8c",
    finish="dull zinc",
    refs=[("BARE", "four inserts beside the faders"), ("BARE2", "the same on another unit")],
    build=["Pressed nut with a flat round head; the screw goes into it."],
)
for i, (x, y) in enumerate(((18.25, 198.9), (235.75, 199.0), (18.25, 313.4), (235.75, 313.4)), 1):
    P.place("insert", f"insert_{i}", bare(x, "middle"), bare(y, "middle"), Z(side(78.39, "on the panel", 0.25)))
P.part(
    "hidden_screw",
    "Black countersunk screw under the lower faceplate",
    "screw",
    dict(dia=bare(5.7, "head", 0.3), h=est(8, "length is hidden", 2)),
    dims=dict(cross_w=bare(3.2, "cross", 0.4)),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        c="photo",
        src="BARE",
        tol=0.4,
        base="tip of the thread",
        solids=[dict(rz=[[0, 0], [1.4, 0], [1.4, 6.3], [2.85, 7.75], [2.85, 8], [0, 8]])] + CROSS(3.2, 0.8, 8.0, 1.3),
    ),
    material="steel, black",
    colour="#17181a",
    finish="satin black, cross recess",
    detail=["Two of them hold the panel on the front flange of the case; the lower faceplate covers them."],
    refs=[("BARE", "both heads near the front edge"), ("OPEN", "their nuts on the front flange")],
    build=["Turn the head with a 90 degree cone, cut the cross."],
    unknown=["length"],
)
for i, (x, y) in enumerate(((79.65, 326.4), (182.05, 326.3)), 1):
    P.place("hidden_screw", f"hidden_screw_{i}", bare(x, "middle"), bare(y, "middle"), Z(78.39 - 8.0), face="top", rot=45)
P.part(
    "small_screw",
    "Small black countersunk screw",
    "screw",
    dict(
        dia=pic(5.4, "B_FADER", "head from above", 0.2), h=pic(6.0, "P4734", "whole length by the head on the shop picture", 0.6)
    ),
    dims=dict(
        opening_dia=top(6.68, "hole in the film"),
        countersink_dia=top(5.92, "dark ring round the head"),
        thread_dia=pub(2.84, "M49", "4-40"),
        cone_deg=pic(90, "P4734", "flat head", 8),
        cross_w=pic(3.0, "B_FADER", "cross from tip to tip", 0.3),
    ),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        c="photo",
        src="B_FADER",
        tol=0.3,
        base="tip of the thread",
        solids=[dict(rz=[[0, 0], [1.2, 0], [1.42, 0.3], [1.42, 4.5], [2.7, 5.8], [2.7, 6.0], [0, 6.0]])]
        + CROSS(3.0, 0.75, 6.0, 1.2),
    ),
    material="steel, black zinc",
    colour="#1b1b1d",
    finish="black, slightly glossy, cross recess",
    refs=[
        ("TOP", "eight heads"),
        ("B_FADER", "heads of the lower four from above"),
        ("B_TOP", "all eight"),
        ("P4734", "title: SCREW SMALL BLACK (DECOR PLATE)"),
    ],
    build=[
        "Turn the screw, cut the cross.",
        "The four at the front hold the lower faceplate, the four at the rear sit in the panel.",
    ],
)
for i, (x, y) in enumerate(SMALL, 1):
    P.place(
        "small_screw",
        f"small_screw_{i}",
        top(x, "head"),
        top(y, "head"),
        Z(pic(78.39 if y < 177 else 80.0, "HERO+B_TOP", "head level with the steel, under the face of the film", 0.3)) - 6.0,
        face="top",
        rot=[12, 40, 25, 63, 78, 33, 20, 0][i - 1],
    )
P.part(
    "large_screw",
    "Large black countersunk screw (panel to case)",
    "screw",
    dict(dia=top(7.29, "head", 0.15), h=pic(7.1, "P9676", "whole length by the head on the shop picture", 0.8)),
    dims=dict(
        opening_dia=T["F218"].w,
        cross_w=pic(4.1, "B_TOP", "cross from tip to tip", 0.3),
        thread_dia=pic(3.8, "P9676", "by the head on the shop picture", 0.3),
        thread_pitch=pic(0.83, "P9676", "by the head on the shop picture", 0.08),
    ),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOP",
        tol=0.2,
        base="tip of the thread",
        solids=[dict(rz=[[0, 0], [1.5, 0], [1.9, 0.4], [1.9, 5.0], [3.645, 6.75], [3.645, 7.1], [0, 7.1]])]
        + CROSS(4.1, 1.0, 7.1, 1.6),
    ),
    material="steel, black zinc or oxide",
    colour="#121213",
    finish="satin black, cross recess",
    refs=[("TOP", "four heads"), ("B_TOP", "all four from above"), ("P9676", "title: SCREW LARGE BLACK (CHASSIS PLATE)")],
    build=["Turn the screw, cut the cross."],
    maker_part=None,
)
for i, k in enumerate(LARGE, 1):
    P.place(
        "large_screw",
        f"large_screw_{i}",
        T[k].x,
        T[k].y,
        Z(hero(78.39, "head level with the steel, 0.35 under the film", 0.3)) - 7.1,
        face="top",
        rot=[8, 52, 30, 15][i - 1],
    )
P.part(
    "foot",
    "Rubber foot, square stick-on pad",
    "foot",
    dict(w=pic(12.7, "B_REAR", "upper side at the case", 0.8), d=pic(12.7, "P9685", "square on the shop picture", 0.8), h=FOOT),
    dims=dict(lower_w=pic(7.5, "B_REAR", "side on the desk", 0.8)),
    look=dict(type="foot"),
    profile=dict(
        kind="solids",
        c="photo",
        src="B_REAR",
        tol=0.6,
        base="the desk",
        solids=[dict(inset=[[2.6, 0], [2.4, 0.25], [0, 5.9]], w=12.7, d=12.7, r=0.4)],
    ),
    material="rubber with glue",
    colour="#17171a",
    finish="matt black",
    detail=[
        "Four on one sheet, loose in the box; the owner sticks them on. A mixer that hangs in a coffin has none.",
        "Narrow side on the desk.",
    ],
    refs=[("B_REAR", "two pads under the used unit"), ("P9685", "four pads on their sheet"), ("M3", "package of 4 rubber feet")],
    build=["Cut-off pyramid, narrow side down."],
)
for i, (x, y) in enumerate(((26.45, 26.6), (226.25, 26.6), (26.45, 311.2), (226.25, 311.2)), 1):
    P.place(
        "foot",
        f"foot_{i}",
        pic(x, "B_REAR", "seen from behind", 1.0),
        (
            pic(y, "B_REAR", "seen from behind through the solved camera", 3)
            if y < 100
            else est(y, "front pair not seen in any picture: mirror image of the rear pair", 8)
        ),
        0,
        note="stuck on by the owner, comes loose in the box",
    )

# ---- knobs -----------------------------------------------------------------------------------------------------------------
BODY, LINE = "#17181a", "#f2f2f2"
F0 = 2.41  # foot of the knob over the film
SIDEWALL = [
    [5.97, 0],
    [5.53, 16.24],
    [5.47, 16.49],
    [5.26, 16.96],
    [5.12, 17.16],
    [4.76, 17.51],
    [4.33, 17.76],
    [4.09, 17.84],
    [3.59, 17.91],
]
wall = lambda z: next(
    a[0] + (b[0] - a[0]) * (z - a[1]) / (b[1] - a[1]) for a, b in zip(SIDEWALL, SIDEWALL[1:]) if a[1] <= z <= b[1]
)
up = lambda pts, h: [[R2(a), R2(b + h)] for a, b in pts]
NOSE = lambda o: [
    [-3.5, 0],
    [R2(-wall(0) - 0.95 - o), 0],
    [R2(-wall(8.8) - 0.95 - o), 8.8],
    [R2(-wall(9.7) - 0.75 - o), 9.7],
    [R2(-wall(10.4) - 0.1 - o), 10.45],
    [-3.5, 10.45],
]
KNOB = [
    dict(rz=[[0, F0], [5.97, F0]] + up(SIDEWALL[1:], F0) + [[0, R2(F0 + 17.91)]]),
    dict(pts=up(NOSE(0), F0), d=2.4, turn=90, round=0.25),
    dict(
        pts=up(
            [[-3.5, 0.1], [R2(-wall(0) - 1.0), 0.1], [R2(-wall(8.8) - 1.0), 8.8], [R2(-wall(9.8) - 0.75), 9.8], [-3.5, 9.8]], F0
        ),
        d=0.95,
        turn=90,
        colour=LINE,
    ),
    dict(box=[0.8, 2.85, 0.1], r=0.35, at=[0, -2.43, R2(F0 + 17.86)], colour=LINE),
]
P.part(
    "knob",
    "Pointer knob, black, white line",
    "knob",
    dict(
        dia=side(11.94, "foot of the knob", 0.1),
        skirt_dia=side(11.94, "foot of the knob", 0.1),
        h=side(20.32, "flat top over the panel, label .8 in"),
        top_dia=side(11.11, "just under the rounded edge", 0.1),
    ),
    dims=dict(
        opening_dia=top(8.0, "hole in the film; 10.41 at the two INPUT knobs", 0.1),
        foot_above_panel=side(F0, "air under the knob; a used unit has 2.6", 0.3),
        knob_length=side(17.91, "the knob itself", 0.1),
        flat_top_dia=side(7.14, "flat of the top", 0.15),
        edge_r=side(1.95, "rounded top edge", 0.2),
        nose_w=pic(2.4, "B_EQ", "narrow nose along the wall", 0.2),
        nose_out=side(0.95, "how far the nose stands out of the wall", 0.15),
        nose_top_above_foot=side(10.4, "the nose ends here in a scooped slope", 0.3),
        side_line_w=pic(0.95, "B_EQ", "white line on the nose", 0.15),
        top_line_w=pic(0.8, "B_EQ+TOP", "white line on the top", 0.1),
        top_line_l=top(2.85, "white line on the top", 0.15),
        top_line_from_axis=top(1.0, "its inner end", 0.15),
    ),
    look=dict(type="knob", style="pointer", cap_color=BODY, body_color=BODY, line_color=LINE),
    profile=dict(
        kind="solids",
        c="drw",
        src="SIDE",
        tol=0.15,
        base="face of the film; the pointer points to the rear at rotation 0",
        solids=KNOB,
    ),
    material="ABS with a soft-touch skin, metal insert",
    colour=BODY,
    finish="satin black, no flutes; white line on the top and on the nose",
    detail=[
        "Smooth barrel that gets slightly narrower to the top, rounded edge, flat top.",
        "A narrow nose runs up the wall to 10.4 mm and ends in a scooped slope; the white side line lies on it. A second short white line lies on the top.",
        "It does not touch the panel: 2.4 mm of air, the nickel bush and shaft of the pot show under it.",
        "In the maker's two studio photos the pot knobs are pushed right down (0.2 mm over the panel, the left GAIN 1.2). The dimensioned drawing and the used unit show 2.4 to 2.6: use that.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=top(300, "from 0 at 210 to 10 at 150 degrees, dots of the scale", 6)),
    mount="push fit on the 6 mm D shaft of the pot",
    refs=[
        ("SIDE", "outline and height with the label .8 in"),
        ("TOP", "plan with nose and line"),
        ("B_EQ", "both lines and the nose close up"),
        ("REAR", "outline from behind through the solved camera"),
        ("B_REAR", "air under the knob on a used unit"),
        ("P13305", "the knob on its own"),
    ],
    build=["Turn the barrel.", "Add the nose with its scooped end and the two white lines.", "Rotate the whole knob round z."],
    unknown=["wall thickness inside"],
)
P.part(
    "pot_neck",
    "Shaft and bush of the pot under a knob",
    "other",
    dict(dia=pic(6.35, "B_EQ+SIDE", "nickel part seen under the knob", 0.3), h=side(F0, "up to the foot of the knob", 0.3)),
    dims=dict(
        thread_dia=pic(6.0, "B_REAR", "as seen from behind", 0.35),
        shaft_dia=est(6.0, "usual shaft for a push fit knob of this kind", 0.2),
    ),
    look=dict(type="nut"),
    profile=dict(
        kind="solids",
        c="photo",
        src="B_EQ",
        tol=0.35,
        base="face of the film",
        solids=[dict(cyl=[6.35, 4.9], at=[0, 0, -2.5]), dict(cyl=[6.0, 3.0], at=[0, 0, 2.3])],
    ),
    material="nickel-plated brass and steel",
    colour="#b9bab8",
    finish="nickel, threaded",
    detail=[
        "Threaded bush of a 20 kOhm double pot; the 6 mm shaft with a flat goes on up into the knob.",
        "Pots with a middle click (18738) under the tone and pan knobs, without (18739) under the level knobs.",
    ],
    refs=[
        ("B_EQ", "nickel bush under the knobs"),
        ("B_LOW", "the same from the front"),
        ("P18739", "the pot on its own"),
        ("P18738", "the pot with a middle click"),
    ],
    build=["Short nickel cylinder with a thread in the hole of the film."],
)
P.part(
    "selector_spacer",
    "Black spacer under the INPUT knob",
    "other",
    dict(dia=hero(7.9, "black ring under the knob", 0.5), h=pub(2.0, "P19373", "2 mm in the part name")),
    dims=dict(shaft_dia=pic(6.1, "B_REAR", "black plastic shaft", 0.3)),
    look=dict(type="nut"),
    profile=dict(
        kind="solids",
        c="photo",
        src="HERO",
        tol=0.4,
        base="face of the film",
        solids=[dict(cyl=[7.9, 2.0], colour="#101011"), dict(cyl=[6.1, 5.5], at=[0, 0, -2.5], colour="#0d0d0e")],
    ),
    material="PVC",
    colour="#101011",
    finish="satin black",
    detail=[
        "Only on the later units; on the first edition the INPUT knob sits 0.9 mm over the panel without it.",
        "The selector has a black plastic shaft.",
    ],
    refs=[
        ("HERO", "under both INPUT knobs"),
        ("P19373", "title: KNOB SPACER PVC 2mm"),
        ("P15640", "the rotary switch with its black shaft"),
        ("SELECT", "first edition, without spacer"),
    ],
    build=["Ring on the panel, black shaft through it."],
)
NUM, EQS, MICS, PANS = (
    dict(numbers=["0", "2", "4", "6", "8", "10"], r_mm=8.4, dots=6),
    dict(ends=["OFF", "+6"], dots=10, centre_mark=True, r_mm=8.4),
    dict(ends=["-12", "+12"], dots=10, centre_mark=True, r_mm=8.4),
    dict(ends=["L", "R"], dots=10, centre_mark=True, r_mm=8.4),
)
for k, id, sec, nm, lab, sc, det in (
    ("F197", "mic.aux_in", "aux and mic", "Aux in level", "AUX IN", NUM, 0),
    ("F196", "mic.high", "aux and mic", "Mic high", "MIC HIGH", MICS, 1),
    ("F195", "mic.low", "aux and mic", "Mic low", "MIC LOW", MICS, 1),
    ("F194", "mic.level", "aux and mic", "Mic level", "MIC LEVEL", NUM, 0),
    ("F205", "pgm1.gain", "pgm 1", "PGM 1 gain", "GAIN", NUM, 0),
    ("F206", "pgm1.high", "pgm 1", "PGM 1 high", "HIGH", EQS, 1),
    ("F207", "pgm1.mid", "pgm 1", "PGM 1 mid", "MID", EQS, 1),
    ("F208", "pgm1.low", "pgm 1", "PGM 1 low", "LOW", EQS, 1),
    ("F204", "pgm1.pan", "pgm 1", "PGM 1 pan", "PAN", PANS, 1),
    ("F209", "pgm2.gain", "pgm 2", "PGM 2 gain", "GAIN", NUM, 0),
    ("F210", "pgm2.high", "pgm 2", "PGM 2 high", "HIGH", EQS, 1),
    ("F211", "pgm2.mid", "pgm 2", "PGM 2 mid", "MID", EQS, 1),
    ("F212", "pgm2.low", "pgm 2", "PGM 2 low", "LOW", EQS, 1),
    ("F248", "pgm2.pan", "pgm 2", "PGM 2 pan", "PAN", PANS, 1),
    ("F201", "out.main", "output levels", "Main level", "MAIN", NUM, 0),
    ("F200", "out.booth", "output levels", "Booth level", "BOOTH", NUM, 0),
    ("F199", "out.aux", "output levels", "Aux out level", "AUX OUT", NUM, 0),
    ("F198", "out.phones", "output levels", "Phones level", "PHONES", NUM, 0),
):
    P.put("knob", id, T[k], sec, nm, label=lab, scale=sc, detent=bool(det), manual_ref="p.8, p.9")
    P.place("pot_neck", id + ".pot", T[k].x, T[k].y, H)
for k, id, sec, nm, pos in (
    ("F202", "pgm1.input", "pgm 1", "PGM 1 input, 4 positions", ["A1", "A2", "D1", "D2"]),
    ("F203", "pgm2.input", "pgm 2", "PGM 2 input, 4 positions", ["A3", "A4", "D1", "D2"]),
):
    P.put(
        "knob",
        id,
        T[k],
        sec,
        nm,
        type="rotary_switch",
        label="INPUT",
        positions=pos,
        steps_deg=[-90, -60, -30, 0],
        opening_note="hole 10.41",
        manual_ref="p.8",
    )
    P.place("selector_spacer", id + ".spacer", T[k].x, T[k].y, H)
ENCODER = [[5.08, 1.1], [4.73, 13.56], [4.7, 14.4], [4.45, 14.75], [3.95, 15.07], [3.05, 15.07]]
P.part(
    "encoder_knob",
    "Small plain knob of P1 and P2",
    "encoder",
    dict(
        dia=pic(10.16, "P13448", "foot; RANE SIXTY-EIGHT side drawing of the same part", 0.3),
        h=pic(15.07, "REAR", "top over the panel", 0.4),
        top_dia=pic(9.4, "P13448", "under the rounded edge", 0.3),
    ),
    dims=dict(
        opening_dia=T["F247"].w,
        foot_above_panel=pic(1.1, "P13448", "from the RANE SIXTY-EIGHT rear photo", 0.4),
        knob_length=pic(13.97, "P13448", "RANE SIXTY-EIGHT side drawing", 0.2),
        flat_top_dia=pic(6.1, "P13448", "RANE SIXTY-EIGHT side drawing", 0.3),
    ),
    look=dict(type="encoder", cap_color="#121214", body_color="#121214"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR",
        tol=0.4,
        base="face of the film",
        solids=[
            dict(rz=[[0, 1.1]] + ENCODER + [[0, 15.07]], colour="#121214"),
            dict(cyl=[6.6, 3.7], at=[0, 0, -2.5], colour="#9a9b98", metal=True),
        ],
    ),
    material="ABS with a soft-touch skin",
    colour="#121214",
    finish="satin black, no line, no flutes",
    detail=["Plain cylinder with a rounded top edge.", "Turns without end and can be pushed."],
    motion=dict(kind="rotate", axis="z", endless=True, push_mm=est(0.6, "usual for a push encoder", 0.3)),
    mount="push fit on the 6 mm shaft of the encoder 15839",
    refs=[
        ("TOP", "both knobs"),
        ("HERO", "both knobs from the front"),
        ("B_KEYS", "P1 close up"),
        ("P13448", "the knob on its own"),
        ("P15839", "the encoder under it"),
        ("M38", "what they do"),
    ],
    build=["Turn the outline."],
)
P.put("encoder_knob", "soft.p1", T["F247"], "soft controls", "Soft control P1, turn and push", label="P1", manual_ref="p.38")
P.put("encoder_knob", "soft.p2", T["F250"], "soft controls", "Soft control P2, turn and push", label="P2", manual_ref="p.38")

# ---- joysticks, toggle -----------------------------------------------------------------------------------------------------
STICK = [
    [0, -5.63],
    [6.57, -5.63],
    [6.89, -5.62],
    [7.06, -5.57],
    [7.26, -5.39],
    [7.34, -5.15],
    [7.33, -4.95],
    [7.26, -4.76],
    [6.73, -4.26],
    [5.87, -3.54],
    [5.16, -3.06],
    [3.8, -2.38],
    [2.42, -1.9],
    [2.24, -1.78],
    [2.12, -1.59],
    [2.09, 0.26],
    [3.07, 9.52],
    [3.05, 10.04],
    [2.97, 10.44],
    [2.66, 11.18],
    [2.44, 11.51],
    [1.88, 12.06],
    [1.2, 12.46],
    [0.82, 12.59],
    [0, 12.7],
]
P.part(
    "joystick",
    "Joystick knob with dust skirt (J1, J2)",
    "other",
    dict(dia=side(6.14, "round head", 0.1), h=side(12.7, "top over the panel")),
    dims=dict(
        opening_dia=T["F251"].w,
        neck_dia=side(4.18, "neck at the panel", 0.15),
        skirt_dia=side(14.69, "dome under the panel that closes the hole", 0.15),
        skirt_from_panel=side(1.9, "the dome starts so far under the face", 0.2),
    ),
    look=dict(type="joystick", cap_color="#0e0e10"),
    profile=dict(kind="revolve", c="drw", src="SIDE", tol=0.15, base="face of the film", rz=STICK),
    material="ABS",
    colour="#0e0e10",
    finish="black, half gloss",
    detail=[
        "Slim neck that widens to a round head; a dome shaped dust skirt under the panel closes the hole while the stick is tilted.",
        "Eight directions and a push.",
    ],
    motion=dict(
        kind="tilt",
        max_deg=est(12, "the neck reaches the edge of the 11.58 hole at about 18 degrees; usual switches stop earlier", 5),
        returns=True,
        push=True,
    ),
    mount="push fit on the stick of the joystick switch 15527",
    refs=[
        ("SIDE", "whole outline, also under the panel"),
        ("B_KEYS", "both sticks close up"),
        ("HERO", "both sticks from the front"),
        ("P15642", "the knob on its own"),
        ("P15527", "the switch under it"),
        ("M38", "what they do"),
    ],
    build=["Turn the outline in one piece.", "Tilts round a point about 5 mm under the panel."],
)
P.put("joystick", "soft.j1", T["F251"], "soft controls", "Joystick J1, 8 directions and push", label="J1", manual_ref="p.38")
P.put("joystick", "soft.j2", T["F252"], "soft controls", "Joystick J2, 8 directions and push", label="J2", manual_ref="p.38")
LEAN = 17.6
s_, c_ = math.sin(math.radians(LEAN)), math.cos(math.radians(LEAN))
P.part(
    "toggle",
    "MIC ON toggle switch",
    "switch",
    dict(
        dia=pic(4.5, "B_TOP", "edge of the bush", 0.2),
        h=pic(9.7, "HERO+B_TOP", "top of the lever, by its shift between two photos", 0.8),
    ),
    dims=dict(
        opening_dia=T["F246"].w,
        bush_dia=pic(4.5, "B_TOP", "bright edge of the bush", 0.2),
        lever_dia=hero(2.0, "lever", 0.25),
        lean_deg=pic(LEAN, "B_TOP+HERO", "tip 3.4 in front of the bush", 3),
    ),
    look=dict(type="switch", style="toggle", cap_color="#c9cacb"),
    profile=dict(
        kind="solids",
        c="photo",
        src="B_TOP+HERO",
        tol=0.4,
        base="face of the film; the lever leans to the front",
        solids=[
            dict(rz=[[1.55, -4], [2.25, -4], [2.25, -0.1], [2.1, 0.05], [1.7, 0.05], [1.55, -0.1], [1.55, -4]]),
            dict(
                rz=[[0, 0], [0.85, 0], [0.95, 6], [1.05, 10.6], [0.8, 11.4], [0, 11.65]],
                at=[0, 0, -1.4],
                axis=[0, R2(s_), R2(c_)],
            ),
        ],
    ),
    material="nickel or chrome-plated brass",
    colour="#c9cacb",
    finish="bright chrome",
    detail=[
        "The bush ends level with the film in a 5.59 mm hole: a dark ring of 0.5 mm stays round it. No nut is seen on any photo; the drawing shows one of 6.91 mm.",
        "Slim lever with a round tip.",
    ],
    motion=dict(kind="tilt", positions=2, max_deg=pic(LEAN, "B_TOP+HERO", "to the front or to the rear", 3)),
    refs=[
        ("B_TOP", "from above, lever to the front"),
        ("HERO", "from the front"),
        ("TOP", "place and hole"),
        ("P11552", "the switch on its own"),
    ],
    build=["Tube of the bush in the hole, lever out of its middle.", "Flips over the middle, front and rear."],
)
P.put("toggle", "mic.on", T["F246"], "aux and mic", "Mic on, toggle", label="MIC ON", manual_ref="p.9")

# ---- keys ------------------------------------------------------------------------------------------------------------------
KEYH = hero(1.85, "top over the upper film: shift of the keys on the solved maker photo; the side drawing has 1.27", 0.25)
P.part(
    "key",
    "Round key cap, black",
    "button",
    dict(dia=top(6.85, "cap from above; 6.9 to 7.1 on photos", 0.15), h=KEYH),
    dims=dict(
        opening_dia=top(8.63, "hole; 8.4 on a used unit; the hole of the left REVERSE is drawn 9.14", 0.15),
        dish_deep=est(0.35, "the second version of the cap has a hollow top, read from its shade", 0.2),
        cap_length=pic(14.0, "P18758", "whole cap by its diameter on the angled shop picture", 1.0),
    ),
    look=dict(type="button", style="round, no print", cap_color="#1c1d20"),
    profile=dict(
        kind="solids",
        c="photo",
        src="HERO",
        tol=0.25,
        base="face of the upper film; the cap goes on below it",
        solids=[dict(rz=[[0, -9], [3.42, -9], [3.42, 1.6], [3.3, 1.8], [3.15, 1.85], [2.4, 1.66], [1.2, 1.54], [0, 1.5]])],
    ),
    material="ABS",
    colour="#1c1d20",
    finish="satin black; a thin bright edge where the light catches the hollow top",
    detail=[
        "Hollow (dished) top on the second version, flat on the first; both fit.",
        "Not lit itself: a small light window stands beside each key.",
        "All 22 stand equally high over the case. CHANNEL SWAP and the three REVERSE keys lie in the raised lower plate, so only 0.25 mm of them is seen: the manual calls them slightly recessed.",
    ],
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "usual for the tact switch 16166 under it", 0.3)),
    mount="push fit on the stem of the tact switch 16166",
    refs=[
        ("TOP", "all 22"),
        ("HERO", "keys from the front"),
        ("B_KEYS", "keys B1 to B6 close up"),
        ("B_FADER", "the four keys of the lower plate"),
        ("P18758", "hollow cap on its own"),
        ("P16471", "flat cap"),
        ("P16166", "the switch under it"),
    ],
    build=["Turn the cap with its hollow top."],
)
for k, id, sec, nm, lab in (
    ("F225", "meter.mode", "meter", "Meter: stereo house", "METER"),
    ("F226", "cue.master", "phones", "Master cue", "MASTER CUE"),
    ("F227", "pgm1.flexfx", "pgm 1", "PGM 1 to FlexFX", "FlexFX"),
    ("F249", "pgm2.flexfx", "pgm 2", "PGM 2 to FlexFX", "FlexFX"),
    ("F228", "pgm1.kill_high", "pgm 1", "PGM 1 kill high", None),
    ("F229", "pgm1.kill_mid", "pgm 1", "PGM 1 kill mid", None),
    ("F230", "pgm1.kill_low", "pgm 1", "PGM 1 kill low", None),
    ("F242", "pgm2.kill_high", "pgm 2", "PGM 2 kill high", None),
    ("F243", "pgm2.kill_mid", "pgm 2", "PGM 2 kill mid", None),
    ("F244", "pgm2.kill_low", "pgm 2", "PGM 2 kill low", None),
    ("F231", "soft.deck", "soft controls", "Deck 1 / 2", "DECK"),
    ("F241", "soft.group", "soft controls", "Group", "GROUP"),
    ("F232", "soft.b1", "soft controls", "Soft key B1", "B1"),
    ("F236", "soft.b2", "soft controls", "Soft key B2", "B2"),
    ("F237", "soft.b3", "soft controls", "Soft key B3", "B3"),
    ("F238", "soft.b4", "soft controls", "Soft key B4", "B4"),
    ("F239", "soft.b5", "soft controls", "Soft key B5", "B5"),
    ("F240", "soft.b6", "soft controls", "Soft key B6", "B6"),
    ("F245", "fader.swap", "faders", "Channel swap", "CHANNEL SWAP"),
    ("F233", "fader.reverse_1", "faders", "Reverse fader 1", "REVERSE"),
    ("F234", "fader.reverse_x", "faders", "Reverse crossfader", "REVERSE"),
    ("F235", "fader.reverse_2", "faders", "Reverse fader 2", "REVERSE"),
):
    P.put("key", id, T[k], sec, nm, label=lab, manual_ref="p.8, p.9, p.38")

# ---- lights ----------------------------------------------------------------------------------------------------------------
GREEN, YELLOW, RED = "#33e05a", "#ffd028", "#ff2a1a"
for id, nm, off, on, num in (
    ("light_green", "Light window, green", "#8d9a95", GREEN, "15838"),
    ("light_yellow", "Light window, yellow", "#a59b85", YELLOW, "15836"),
    ("light_red", "Light window, red", "#8f8482", RED, "15837"),
):
    P.part(
        id,
        nm,
        "led",
        dict(dia=top(2.29, "window in the print", 0.1), h=est(0.02, "level with the film: it is the film itself", 0.05)),
        dims=dict(
            lamp_dia=est(3.0, "T1 lamp under the film: T1 in the part name is the usual 3 mm size", 0.2),
            lamp_spacer=pub(10.0, "P" + num, "10 mm spacer in the part name"),
        ),
        look=dict(type="led", style="round window"),
        profile=dict(
            kind="solids",
            c="drw",
            src="TOP",
            tol=0.1,
            base="face of the film",
            solids=[dict(cyl=[2.29, 0.04], at=[0, 0, 0], colour=off)],
        ),
        light=dict(colour=on, where="whole window"),
        material="clear spot in the printed film, 3 mm lamp below",
        colour=off,
        finish="matt like the film; grey with a faint tint when off",
        detail=["A round spot without print in the film, same texture, no step."],
        refs=[
            ("TOP", "places and colours"),
            ("B_KEYS", "windows close up, off"),
            ("BARE", "the lamps of the meter with the plate off"),
            ("P" + num, "title of the lamp"),
        ],
        build=["Print a round spot, let it glow in the lamp colour."],
    )
low_plate = lambda y: dict(z_base=H + UP, base_z=UP) if y > 177.4 else {}


def light(part, id, x, y, sec, nm, ref="p.8, p.38"):
    P.put(
        part,
        id,
        (top(x, "window"), top(y, "window")),
        sec,
        nm,
        light=dict(light_green=GREEN, light_yellow=YELLOW, light_red=RED, light_skull=RED)[part],
        manual_ref=ref,
        **low_plate(y),
    )


for q in (
    ("light_red", "mic.ol", 46.86, 124.71, "aux and mic", "Mic overload light"),
    ("light_green", "mic.on_light", 42.80, 136.40, "aux and mic", "Mic on light"),
    ("light_green", "pgm1.flexfx_light", 71.76, 77.98, "pgm 1", "PGM 1 FlexFX light"),
    ("light_green", "pgm2.flexfx_light", 181.48, 77.98, "pgm 2", "PGM 2 FlexFX light"),
    ("light_green", "soft.p1_light", 71.76, 123.19, "soft controls", "P1 light"),
    ("light_green", "soft.p2_light", 181.48, 123.19, "soft controls", "P2 light"),
    ("light_green", "soft.j1_light", 71.76, 171.70, "soft controls", "J1 light"),
    ("light_green", "soft.j2_light", 181.48, 171.70, "soft controls", "J2 light"),
    ("light_yellow", "soft.deck1_light", 99.70, 139.70, "soft controls", "Deck 1 light"),
    ("light_yellow", "soft.deck2_light", 116.97, 139.70, "soft controls", "Deck 2 light"),
    ("light_green", "meter.mode_light", 51.44, 169.16, "meter", "Stereo house light"),
    ("light_green", "cue.master_light", 202.06, 169.16, "phones", "Master cue light"),
    ("light_yellow", "fader.swap_light", 51.44, 186.94, "faders", "Channel swap light"),
    ("light_green", "fader.reverse_1_light", 92.84, 186.94, "faders", "Reverse fader 1 light"),
    ("light_green", "fader.reverse_x_light", 147.45, 186.94, "faders", "Reverse crossfader light"),
    ("light_green", "fader.reverse_2_light", 202.06, 186.94, "faders", "Reverse fader 2 light"),
):
    light(*q)
for i, k in enumerate(("F232", "F236", "F237", "F238", "F239", "F240"), 1):
    light("light_green", f"soft.b{i}_light", float(T[k].x), 159.76, "soft controls", f"B{i} light")
SK = [[R2(a), R2(b)] for a, b in rel(simplify([[p[0], p[1]] for p in T["F281"].pts], 0.02), T["F281"].x, T["F281"].y)]
P.part(
    "light_skull",
    "Kill light: window in the shape of a skull",
    "led",
    dict(w=T["F281"].w, d=T["F281"].h, h=est(0.02, "level with the film: it is the film itself", 0.05)),
    look=dict(type="led", style="skull"),
    profile=dict(
        kind="solids", c="drw", src="TOP", tol=0.1, base="face of the film", solids=[dict(xy=SK, h=0.04, colour="#8f8482")]
    ),
    light=dict(colour=RED, where="whole window with dark eyes"),
    material="clear spot in the printed film, red lamp below",
    colour="#8f8482",
    finish="matt like the film; grey when off, red when the band is cut",
    detail=["Eyes, nose and teeth are printed dark."],
    refs=[
        ("TOP", "outline"),
        ("SKULL", "lit, very close"),
        ("B_EQ", "off, close up"),
        ("M8", "the skull lights red and the band is off"),
        ("P15837", "title of the lamp"),
    ],
    build=["Use the outline, leave eyes, nose and teeth dark."],
)
for k, id, sec, nm in (
    ("F281", "pgm1.kill_high_light", "pgm 1", "PGM 1 high is cut"),
    ("F286", "pgm1.kill_mid_light", "pgm 1", "PGM 1 mid is cut"),
    ("F291", "pgm1.kill_low_light", "pgm 1", "PGM 1 low is cut"),
    ("F296", "pgm2.kill_high_light", "pgm 2", "PGM 2 high is cut"),
    ("F301", "pgm2.kill_mid_light", "pgm 2", "PGM 2 mid is cut"),
    ("F306", "pgm2.kill_low_light", "pgm 2", "PGM 2 low is cut"),
):
    P.put("light_skull", id, T[k], sec, nm, light=RED, manual_ref="p.8")
for id, x, nm in (("meter.left", 113.41, "Meter, left row"), ("meter.right", 139.83, "Meter, right row")):
    made = []
    for i in range(10):
        P.place(
            ("light_red", "light_yellow", "light_yellow")[i] if i < 3 else "light_green",
            f"{id}.light_{i + 1}",
            top(x, "row"),
            top(217.98 + 5.08 * i, "light 1 is the rear one"),
            H + UP,
            face="top",
        )
        made.append(f"{id}.light_{i + 1}")
    P.control_of(
        made,
        id,
        (top(x), top(240.84)),
        "meter",
        nm,
        "led_meter",
        w=2.29,
        d=48.01,
        h=0.02,
        inside=True,
        z_base=plain(H + UP),
        base_z=UP,
        leds=dict(
            count=10,
            pitch=5.08,
            y0=217.98,
            columns=[x],
            dia=2.29,
            colors=[RED, YELLOW, YELLOW] + [GREEN] * 7,
            shape="round",
            labels=["OL", "+8", "+4", "+2", "0", "-2", "-4", "-8", "-16", "-24"],
            note="from the rear: 1 red, 2 yellow, 7 green",
        ),
        manual_ref="p.8",
    )

# ---- faders and sliders ----------------------------------------------------------------------------------------------------
B0 = 3.17  # lower edge of the fader cap over the upper film (81.91 - 78.74)
NH = [[5.62, 0], [5.56, 1.03], [5.29, 4.84], [4.99, 8.64], [4.84, 10.17], [4.49, 12.45], [4.2, 13.1], [3.6, 13.65], [3.0, 13.97]]
WIDE = lambda o: up(
    [
        [-10.1 - o, 0],
        [10.1 + o, 0],
        [9.65 + o, 13.0],
        [9.45 + o, 13.65],
        [9.0 + o, 13.97 + o],
        [-9.0 - o, 13.97 + o],
        [-9.45 - o, 13.65],
        [-9.65 - o, 13.0],
    ],
    B0,
)
NARROW = up([[-a, b] for a, b in NH] + NH[::-1], B0)
CORE = up([[-0.69, 0.25], [0.69, 0.25], [1.03, 14.2], [-1.03, 14.2]], B0)
HANDLE = [dict(box=[1.22, 1.6, 9.5], at=[0, s * 3.01, -5.5], colour="#b4b2ab", metal=True) for s in (1, -1)]
P.part(
    "fader_cap",
    "Fader cap (two channel faders and the crossfader)",
    "fader_cap",
    dict(
        cap=dict(
            w=side(20.2, "lower edge, long side", 0.3),
            d=side(11.31, "lower edge, narrow side; 11.23 on the low photo", 0.15),
            h=side(17.14, "top of the cap over the upper film"),
            color="#141416",
            finish="satin",
            line=True,
            line_color=LINE,
        )
    ),
    dims=dict(
        cap_height=side(13.97, "the cap itself", 0.15),
        base_above_lower_plate=side(1.56, "air under the cap; 0.9 to 1.6 on photos", 0.4),
        top_l=hero(19.1, "top, long side", 0.3),
        top_w=low(6.0, "flat of the top across the line", 0.4),
        edge_r=low(1.8, "rounded long top edges", 0.3),
        line_w_top=low(2.05, "white line on the top and at the upper end of both narrow sides", 0.1),
        line_w_foot=low(1.37, "the same line at its lower end, 0.25 over the edge", 0.1),
        handle_w=side(7.62, "steel handle under the cap, along the slot", 0.2),
        handle_t=pub(1.22, "P11949", "0.048 in stainless steel in the part name"),
        handle_leg_w=low(1.6, "each of the two legs", 0.4),
    ),
    look=dict(type="channel_fader"),
    profile=dict(
        kind="solids",
        c="photo",
        src="B_LOW+SIDE",
        tol=0.2,
        base="face of the upper film; long side along x, the slot runs along y",
        solids=[
            dict(pts=WIDE(0), d=14, within=[dict(pts=NARROW, d=26, turn=90)], round=0.3),
            dict(pts=CORE, d=26, turn=90, colour=LINE, within=[dict(pts=WIDE(0.05), d=14)]),
        ]
        + HANDLE,
    ),
    material="ABS",
    colour="#141416",
    finish="satin black, fine grain; white line",
    detail=[
        "Saddle with steep sides: both long top edges are rounded, the narrow sides are flat.",
        "One white line goes over the top and down the middle of both narrow sides and gets narrower to the foot.",
        "The drawing shows small noses on both narrow sides and a line of 0.89 mm; no photo shows either. Trust the photos.",
        "It rides on a stainless steel handle with a window; its two legs are seen under the cap.",
    ],
    motion=dict(
        kind="slide",
        axis="along the slot",
        travel_mm=est(38.1, "first to last scale line; the slot is 46.48 and the handle 7.62 long, so 38.9 at most", 1.0),
    ),
    mount="pushed on the steel handle of the fader carrier",
    refs=[
        ("SIDE", "both outlines with heights"),
        ("B_LOW", "crossfader cap from its narrow side, channel caps from the long side"),
        ("B_CAPS", "caps and handle from the side"),
        ("HERO", "all three caps"),
        ("B_FADER", "from above"),
        ("P20066", "the cap on its own"),
        ("P20641-A", "the magnetic fader under it"),
        ("P11949", "title of the handle: 0.048 in stainless"),
    ],
    build=[
        "Take the body that the long outline (x) and the narrow outline (y) share.",
        "Run the white line over the top and down both narrow sides.",
        "Two legs of the handle go down into the slot.",
        "Turn it by 90 degrees for the crossfader.",
    ],
    unknown=["inside of the cap"],
)
LINES = dict(ticks=11, major_every=10, line_mm=0.35, major_line_mm=0.35, color="#b1b7bc")
for n, k, y in ((1, "F258", 254.5), (2, "F257", 254.5)):
    P.put(
        "fader_cap",
        f"fader.pgm{n}",
        (T[k].x, hero(y, "as on the maker photo, any place in the slot is right", 1.0)),
        "faders",
        f"PGM {n} fader",
        label=f"PGM {n}",
        slot=dict(x=T[k].x, y0=T[k].y0, y1=T[k].y1, w=T[k].w, r=2.1),
        scale=dict(x0=R2(T[k].x - 12.875), x1=R2(T[k].x + 12.875), y0=227.02, y1=265.12, **LINES),
        plate_rise=UP,
        manual_ref="p.8",
    )
P.put(
    "fader_cap",
    "fader.crossfader",
    (T["F260"].x, T["F260"].y),
    "faders",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=T["F260"].y, x0=T["F260"].x0, x1=T["F260"].x1, w=T["F260"].h, r=2.1),
    scale=dict(x0=107.57, x1=145.67, y0=293.755, y1=319.505, **LINES),
    plate_rise=UP,
    manual_ref="p.8",
)
C0 = 1.98
P.part(
    "cue_cap",
    "Small slide cap of the CUE slider",
    "fader_cap",
    dict(
        cap=dict(
            w=side(9.93, "lower edge along the travel", 0.2),
            d=side(12.7, "over both noses", 0.2),
            h=pic(14.0, "HERO+SIDE", "top over the film: foot 1.98 and height 12.02", 0.3),
            color="#1a1b1d",
            finish="satin",
            line=True,
            line_color=LINE,
        )
    ),
    dims=dict(
        body_d=side(9.86, "lower edge across the travel, without the noses", 0.2),
        cap_height=side(12.02, "the cap itself", 0.15),
        foot_above_panel=hero(C0, "air under the cap", 0.3),
        top_w=top(6.81, "top along the travel", 0.2),
        top_d=top(8.77, "top across the travel", 0.2),
        nose_w=pic(2.2, "P12773", "narrow nose at each end", 0.3),
        nose_top_above_foot=side(9.4, "the noses end here", 0.3),
        top_line_w=hero(0.85, "white line on the top", 0.1),
        top_line_l=top(5.9, "white line on the top", 0.3),
    ),
    look=dict(type="channel_fader"),
    profile=dict(
        kind="solids",
        c="drw",
        src="SIDE+TOP",
        tol=0.2,
        base="face of the film; the travel runs along x",
        solids=[
            dict(
                pts=up(
                    [
                        [-4.965, 0],
                        [4.965, 0],
                        [3.42, 11.3],
                        [3.2, 11.75],
                        [2.69, 12.02],
                        [-2.69, 12.02],
                        [-3.2, 11.75],
                        [-3.42, 11.3],
                    ],
                    C0,
                ),
                d=16,
                within=[
                    dict(
                        pts=up(
                            [
                                [-4.93, 0],
                                [4.93, 0],
                                [4.4, 11.3],
                                [4.2, 11.75],
                                [3.81, 12.02],
                                [-3.81, 12.02],
                                [-4.2, 11.75],
                                [-4.4, 11.3],
                            ],
                            C0,
                        ),
                        d=16,
                        turn=90,
                    )
                ],
            ),
            dict(
                pts=up([[-6.35, 0], [6.35, 0], [5.85, 8.6], [4.55, 9.4], [-4.55, 9.4], [-5.85, 8.6]], C0),
                d=2.2,
                turn=90,
                round=0.2,
            ),
            dict(
                pts=up([[-6.4, 0.1], [6.4, 0.1], [5.9, 8.6], [5.4, 9.0], [-5.4, 9.0], [-5.9, 8.6]], C0),
                d=0.75,
                turn=90,
                colour=LINE,
            ),
            dict(box=[0.85, 5.9, 0.1], r=0.4, at=[0, 0, R2(C0 + 11.97)], colour=LINE),
            dict(box=[4.0, 1.2, 6.5], at=[0, 0, -4.4], colour="#d9d8d2"),
        ],
    ),
    material="ABS",
    colour="#1a1b1d",
    finish="satin black, fine grain; white lines",
    detail=[
        "Four sloping sides; at the front and the rear a narrow nose stands out and carries a white line.",
        "A short white line lies on the top.",
        "Under it the white plastic lever of the slide pot is seen.",
    ],
    motion=dict(kind="slide", axis="along the slot", travel_mm=est(20, "the slot is 27.68 long", 2)),
    mount="pushed on the lever of the slide pot 12061",
    refs=[
        ("TOP", "plan"),
        ("SIDE", "outline and height"),
        ("HERO", "from the front"),
        ("P12773", "the cap on its own"),
        ("P12061", "the slide pot with its white lever"),
        ("P17794", "bracket of the slide pot"),
    ],
    build=["Take the body that both outlines share, add the noses and the lines."],
)
P.put(
    "cue_cap",
    "cue.pan",
    (T["F253"].x, T["F253"].y),
    "phones",
    "Cue pan, PGM 1 to PGM 2",
    type="channel_fader",
    slot=dict(y=T["F253"].y, x0=T["F253"].x0, x1=T["F253"].x1, w=T["F253"].h, r=2.1),
    scale=dict(ends=["PGM 1", "PGM 2"]),
    label="CUE",
    manual_ref="p.9",
)
P.part(
    "contour_lever",
    "Lever of a contour slider (no cap)",
    "lever",
    dict(
        cap=dict(
            w=hero(5.3, "along the slot; 5.1 on the used unit", 0.25),
            d=pic(2.2, "B_FADER", "across the slot", 0.2),
            h=hero(1.9, "its top stands about 0.3 over the lower plate", 0.4),
            color="#26262a",
            finish="satin",
        )
    ),
    dims=dict(
        mark_w=pic(1.3, "B_FADER", "white strip along the slot", 0.1),
        mark_d=pic(1.95, "B_FADER", "white strip across the slot", 0.15),
    ),
    look=dict(type="channel_fader", cap_color="#26262a"),
    profile=dict(
        kind="solids",
        c="photo",
        src="B_FADER+HERO",
        tol=0.3,
        base="face of the upper film; the slot runs along x",
        solids=[
            dict(box=[5.3, 2.2, 7.9], at=[0, 0, -6.0], bevel=0.1),
            dict(box=[1.3, 2.26, 7.94], at=[0, 0, -6.0], colour="#f4f4f2"),
        ],
    ),
    material="plastic lever of the slide pot",
    colour="#26262a",
    finish="dull black with a white strip",
    detail=[
        "The bare lever stands in the slot, about level with the lower plate.",
        "A white strip goes over its middle and down its front.",
    ],
    motion=dict(kind="slide", axis="along the slot", travel_mm=est(20, "the slot is 27.68 long, the lever 5.3", 2.5)),
    refs=[
        ("B_FADER", "levers from above"),
        ("HERO", "all three from the front, at the FAST end"),
        ("TOP", "slots"),
        ("M8", "SLOW to FAST"),
    ],
    build=["Small block with a white strip in the middle.", "The slot is black inside."],
)
for k, id, nm, lab, x in (
    ("F254", "fader.contour_1", "Fader 1 contour", "FADER 1 CONTOUR", 81.65),
    ("F256", "fader.contour_x", "Crossfade contour", "CROSSFADE CONTOUR", 136.3),
    ("F255", "fader.contour_2", "Fader 2 contour", "FADER 2 CONTOUR", 191.1),
):
    P.put(
        "contour_lever",
        id,
        (hero(x, "at FAST as on the maker photo, any place in the slot is right", 1.0), T[k].y),
        "faders",
        nm,
        label=lab,
        type="channel_fader",
        slot=dict(y=T[k].y, x0=T[k].x0, x1=T[k].x1, w=T[k].h, r=2.1),
        scale=dict(ends=["SLOW", "FAST"]),
        plate_rise=UP,
        manual_ref="p.8",
    )

# ---- rear wall: sockets (own x runs to the right as one looks at the wall, own y down) --------------------------------------
GOLD = "#c9a55c"
for id, nm, c in (
    ("rca_white", "RCA socket, white insert (left)", "#eeeeea"),
    ("rca_red", "RCA socket, red insert (right)", "#c1272d"),
):
    P.part(
        id,
        nm,
        "socket",
        dict(
            dia=rear(10.1, "bright ring on the wall", 0.2),
            protrude=side(6.89, "end of the barrel over the rear edge of the panel", 0.3),
        ),
        dims=dict(
            barrel_dia=pic(8.31, "O4", "barrel", 0.2),
            insert_dia=pic(6.1, "O4", "plastic insert", 0.2),
            hole_dia=rear(3.3, "pin hole", 0.2),
            notches=pic(3, "B_REAR", "small notches in the ring", 1),
        ),
        look=dict(type="socket", style="rca", insert_color=c),
        profile=dict(
            kind="solids",
            c="photo",
            src="REAR+B_REAR",
            tol=0.3,
            base="face of the rear wall",
            solids=[
                dict(
                    rz=[[4.15, -0.8], [5.05, -0.8], [5.05, 0.9], [4.75, 1.3], [4.15, 1.3], [4.15, -0.8]], colour=GOLD, metal=True
                )
            ]
            + [
                dict(
                    box=[1.0, 1.6, 2.6],
                    at=[R2(4.9 * math.sin(math.radians(a))), R2(4.9 * math.cos(math.radians(a))), -0.9],
                    turn=-a,
                    cut=True,
                )
                for a in (60, 180, 300)
            ]
            + [
                dict(rz=[[3.1, 0], [4.155, 0], [4.155, 6.5], [3.85, 6.89], [3.1, 6.7], [3.1, 0]], colour=GOLD, metal=True),
                dict(rz=[[1.65, 0], [3.1, 0], [3.1, 5.9], [2.7, 6.3], [1.9, 6.3], [1.65, 6.0], [1.65, 0]], colour=c),
                dict(cyl=[3.3, 0.3], at=[0, 0, 2.5], colour="#030303"),
            ],
        ),
        material="plated brass, plastic insert",
        colour=GOLD,
        finish="bright gold (maker photo) or pale nickel gold (used units); satin insert",
        detail=[
            "Four sockets are one block (quad RCA 13671): upper row left, lower row right, one screw in the middle.",
            "A bright ring with small notches lies round the barrel.",
        ],
        refs=[
            ("REAR", "twelve sockets, gold"),
            ("B_REAR", "twelve sockets, paler"),
            ("O4", "sizes in the vector drawing"),
            ("P13671", "the block of four on its own"),
            ("M7", "what they are"),
        ],
        build=["Turn ring, barrel and insert, leave the pin hole black."],
    )
for x, id, nm, sec in RCA:
    for s, z, p in (("left", 55.43, "rca_white"), ("right", 41.44, "rca_red")):
        P.put(
            p,
            f"{id}_{s}",
            (rear(x, "middle of the pin hole", 0.15), Z(rear(z, "middle of the pin hole", 0.15))),
            sec,
            f"{nm}, {s}",
            face="rear",
            face_y=Y0,
            label=dict(left="L", right="R")[s] if id != "input.1" else None,
            sublabel=id.split(".")[1].upper(),
            manual_ref="p.7",
        )
P.part(
    "jack_quarter",
    "1/4 in socket, black plastic nose",
    "socket",
    dict(
        dia=rear(10.9, "nose; the drawing has 11.94", 0.3),
        protrude=side(6.89, "end of the nose over the rear edge of the panel", 0.4),
    ),
    dims=dict(hole_dia=rear(6.6, "hole", 0.2), depth_inside=est(30, "usual for a 1/4 in jack", 4)),
    look=dict(type="socket", style="jack_6.35"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR+B_REAR",
        tol=0.3,
        base="face of the wall",
        solids=[
            dict(rz=[[3.3, -1], [5.45, -1], [5.45, 6.2], [4.95, 6.89], [4.1, 6.89], [3.3, 6.2], [3.3, -1]], colour="#161618"),
            dict(cyl=[6.7, 0.4], at=[0, 0, 1.5], colour="#030303"),
        ],
    ),
    material="black plastic",
    colour="#161618",
    finish="satin black, turned thread, round edge at the mouth",
    detail=[
        "The bright nut (its own piece) sits on its thread.",
        "The same jack is used seven times at the rear and twice at the front.",
    ],
    refs=[
        ("REAR", "seven at the rear"),
        ("B_REAR", "the same close up"),
        ("SIDE", "how far they stand out"),
        ("HERO", "two at the front"),
        ("P7473", "the jack on its own"),
    ],
    build=["Turn the nose, black inside."],
)
P.part(
    "jack_nut",
    "Bright hexagon nut of the 1/4 in sockets",
    "other",
    dict(
        w=rear(16.0, "across the corners", 0.3),
        hgt=rear(13.85, "across the flats", 0.2),
        protrude=pic(1.4, "P3088", "RANE SIXTY-FOUR drawing of the same nut; the side drawing here shows 2.54", 0.4),
    ),
    dims=dict(bore=pic(11.2, "P3088", "thread of the jack", 0.3)),
    look=dict(type="nut"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR+B_REAR",
        tol=0.3,
        base="face of the wall; two corners left and right at rotation 0",
        solids=[dict(xy=hexagon(13.85), holes=[circle(0, 0, 11.0, 30)], h=1.4)],
    ),
    material="nickel-plated brass",
    colour="#cfd1d3",
    finish="bright nickel, thin bevel",
    detail=["Every nut stands at its own angle."],
    refs=[
        ("REAR", "seven nuts"),
        ("B_REAR", "the same close up"),
        ("HERO", "two at the front"),
        ("P3088", "title: NUT DECOR (LARGER JACKS)"),
    ],
    build=["Hexagon with a round hole."],
)
for x, z, id, nm, sec, lab, a in JACK:
    P.put(
        "jack_quarter",
        id,
        (rear(x, "middle of the hole", 0.15), Z(rear(z, "middle of the hole", 0.15))),
        sec,
        nm,
        face="rear",
        face_y=Y0,
        label=lab,
        manual_ref="p.7, p.9",
    )
    P.place("jack_nut", id + ".nut", rear(x, "", 0.15), Y0, Z(rear(z, "", 0.15)), face="rear", rot=(30 + a) % 60)
P.part(
    "xlr_male",
    "XLR male socket",
    "socket",
    dict(dia=rear(22.0, "black ring", 0.3), protrude=est(1.5, "thin flange; no picture shows it from the side", 0.8)),
    dims=dict(
        opening_dia=rear(16.4, "opening", 0.3),
        pin_dia=rear(1.6, "gold pin; the standard says 2.4", 0.4),
        pin_circle_r=rear(4.07, "middle of the pins from the middle of the socket", 0.2),
        latch_w=rear(7.0, "nickel arc at the top", 1.0),
    ),
    look=dict(type="socket", style="xlr_male"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR+B_REAR",
        tol=0.4,
        base="face of the wall",
        solids=[
            dict(
                rz=[[8.2, -10], [10.7, -10], [10.7, 0], [11.0, 0], [11.0, 1.1], [10.6, 1.5], [8.7, 1.5], [8.2, 1.0], [8.2, -10]],
                colour="#121213",
            ),
            dict(cyl=[16.4, 0.5], at=[0, 0, -10], colour="#0a0a0b"),
        ]
        + [dict(cyl=[2.0, 9.0], at=[a, b, -9.6], colour="#d0a850", metal=True) for a, b in ((-4.1, 0), (4.05, 0.2), (0, 4.1))]
        + [
            dict(box=[7.0, 0.9, 0.4], at=[0, -7.6, 0.6], colour="#c4c6c8", metal=True),
            dict(box=[1.7, 1.2, 9], at=[0, 7.5, -9.6], colour="#8d8f90", metal=True),
        ],
    ),
    material="black plastic, gold-plated pins",
    colour="#121213",
    finish="satin black, gold pins",
    detail=[
        "Black ring with a bright latch arc at the top; three gold pins left, right and below; a bright key strip at the bottom.",
        "Two black screws hold it, at the upper right and the lower left.",
    ],
    refs=[("REAR", "both sockets"), ("B_REAR", "both sockets close up"), ("M7", "MAIN output, pin 2 hot")],
    build=["Ring with a deep black well.", "Three pins, latch arc, key."],
    standard="IEC 61076-2-103 (XLR 3), male",
)
for x, id, nm, lab in ((162.93, "main.right", "Main out, right", "RIGHT"), (138.27, "main.left", "Main out, left", "LEFT")):
    P.put(
        "xlr_male",
        id,
        (rear(x, "middle", 0.15), Z(rear(25.1, "middle", 0.15))),
        "main",
        nm,
        face="rear",
        face_y=Y0,
        label=lab,
        sublabel="MAIN",
        manual_ref="p.7",
    )
P.part(
    "ground_post",
    "Phono ground post",
    "terminal",
    dict(
        dia=rear(12.7, "thumb nut from behind; 12.3 on the used unit", 0.4), protrude=side(17.78, "end over the rear wall", 0.4)
    ),
    dims=dict(
        knurl_from_wall=side(0.1, "first knurled ring", 0.2),
        neck_dia=pic(9.19, "P19208", "RANE SIXTY-FOUR drawing of the same part", 0.3),
        hub_dia=pic(9.8, "P19208", "RANE SIXTY-FOUR drawing of the same part", 0.4),
    ),
    look=dict(type="terminal", style="knurled thumb nut"),
    profile=dict(
        kind="solids",
        c="drw",
        src="SIDE+REAR",
        tol=0.5,
        base="face of the rear wall",
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [4.9, 0],
                    [4.9, 4.6],
                    [4.6, 4.9],
                    [4.6, 11.2],
                    [5.9, 11.4],
                    [6.35, 11.8],
                    [6.35, 16.6],
                    [6.0, 17.2],
                    [5.0, 17.6],
                    [0, 17.78],
                ],
                colour="#b9b6ae",
                metal=True,
            )
        ],
    ),
    material="nickel-plated brass",
    colour="#b9b6ae",
    finish="bright nickel; coarse diamond knurl on hub and nut",
    detail=[
        "Hub at the wall, smooth neck, wide thumb nut; the nut turns, so the distance to the wall may differ.",
        "Flat turned face on the maker photo, a low dome on the used units.",
    ],
    refs=[
        ("REAR", "both posts, flat face"),
        ("B_REAR", "both posts, domed face"),
        ("SIDE", "how far they stand out"),
        ("P19208", "hub, nut and screw on their own"),
        ("M7", "phono ground"),
    ],
    build=["Turn the outline, knurl the hub and the nut."],
    unknown=["number of ridges"],
)
for i, x in ((1, 173.5), (2, 148.95)):
    P.put(
        "ground_post",
        f"ground.{i}",
        (rear(x, "middle", 0.2), Z(rear(48.75, "middle", 0.2))),
        "phono grounds",
        f"Phono ground {i}",
        face="rear",
        face_y=Y0,
        sublabel="PHONO GROUNDS" if i == 1 else None,
        manual_ref="p.7",
    )
P.part(
    "power_inlet",
    "Mains inlet with rocker switch",
    "socket",
    dict(w=rear(32.5, "black frame", 0.3), hgt=rear(39.4, "black frame", 0.3), protrude=side(2.54, "frame over the wall", 0.3)),
    dims=dict(
        frame_r=rear(1.5, "corners", 0.3),
        well_w=rear(29.3, "switch well", 0.3),
        well_h=rear(14.9, "switch well", 0.3),
        rocker_w=rear(25.0, "rocker, 24.1 and 25.9", 0.9),
        rocker_h=rear(12.0, "rocker, 11.5 and 12.4", 0.5),
        mouth_w=rear(24.8, "opening for the plug", 0.3),
        mouth_h=rear(17.8, "opening for the plug", 0.3),
        pin_pitch=rear(14.0, "two outer pins", 0.3),
    ),
    look=dict(type="socket", style="iec_c14 with rocker"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR+B_REAR",
        tol=0.3,
        base="face of the rear wall",
        solids=[
            dict(
                xy=rrect(-16.25, -19.7, 16.25, 19.7, 1.5),
                holes=[
                    rrect(-14.7, -17.65, 14.6, -2.75, 0.6),
                    [
                        [-12.5, 17.0],
                        [-11.5, 17.95],
                        [11.3, 17.95],
                        [12.3, 17.0],
                        [12.3, 5.0],
                        [7.4, 0.15],
                        [-7.6, 0.15],
                        [-12.5, 5.0],
                    ],
                ],
                h=2.54,
            ),
            dict(box=[29.3, 14.9, 0.3], at=[-0.05, -10.2, 0], colour="#070707"),
            dict(box=[24.8, 17.8, 0.3], at=[-0.1, 9.05, 0], colour="#050505"),
            dict(
                pts=[[-12.5, 0.3], [12.5, 0.3], [12.5, 1.1], [0, 2.0], [-12.5, 3.6]],
                d=12.0,
                at=[-0.05, -10.2, 0],
                colour="#111112",
            ),
        ]
        + [
            dict(box=[1.0, 4.0, 1.9], at=[a, b, 0.3], colour="#c9c8c2", metal=True)
            for a, b in ((-6.8, 10.15), (0.2, 6.15), (7.2, 10.15))
        ],
    ),
    material="black plastic",
    colour="#1a1a1c",
    finish="satin black; O and I on the rocker",
    detail=[
        "Rocker on top: O at the left and I at the right as one looks at it.",
        "Three-pin inlet below, its two upper corners cut, the earth pin in the middle stands higher.",
    ],
    refs=[
        ("REAR", "frame, rocker, pins"),
        ("B_REAR", "the same on a used unit"),
        ("SIDE", "how far it stands out"),
        ("P13526", "the part on its own"),
    ],
    build=["Frame with two openings.", "Tilted rocker in the upper one, three flat pins in the lower one."],
    standard="IEC 60320 C14 inlet",
)
P.put(
    "power_inlet",
    "power.inlet",
    (rear(221.2, "middle of the frame", 0.2), Z(rear(35.35, "middle of the frame", 0.2))),
    "power",
    "Mains inlet and switch",
    face="rear",
    face_y=Y0,
    sublabel="POWER",
    manual_ref="p.7",
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=rear(12.0, "plated shell", 0.3),
        hgt=rear(10.8, "plated shell", 0.3),
        protrude=est(0.3, "level with the wall: no picture shows it stand out", 0.4),
    ),
    dims=dict(
        opening_w=rear(8.7, "dark opening", 0.3), opening_h=std_h if (std_h := est(7.8, "usual for USB type B", 0.2)) else None
    ),
    look=dict(type="socket", style="usb_b"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR+B_REAR",
        tol=0.3,
        base="face of the rear wall",
        solids=[
            dict(
                xy=rrect(-6.0, -5.4, 6.0, 5.4, 0.3, 2),
                holes=[[[-4.35, 3.9], [4.35, 3.9], [4.35, -2.1], [2.7, -3.9], [-2.7, -3.9], [-4.35, -2.1]]],
                h=0.3,
                colour="#a9a79f",
                metal=True,
            ),
            dict(box=[8.7, 7.8, 0.05], colour="#060606"),
            dict(box=[5.6, 3.2, 0.25], at=[0, 0.1, 0], colour="#1c1c1e"),
        ],
    ),
    material="plated steel shell, black plastic inside",
    colour="#a9a79f",
    finish="dull nickel shell, black inside",
    refs=[("REAR", "the socket"), ("B_REAR", "the same close up"), ("P14287", "the part on its own"), ("M7", "USB")],
    build=["Shell with the usual type B opening, two upper corners cut.", "Black floor and tongue."],
    standard="USB type B",
)
P.put(
    "usb_b",
    "usb.port",
    (rear(191.25, "middle of the shell", 0.2), Z(rear(18.6, "middle of the shell", 0.2))),
    "usb",
    "USB",
    face="rear",
    face_y=Y0,
    label="USB",
    manual_ref="p.7",
)
P.part(
    "usb_light",
    "Blue USB light, 3 mm",
    "led",
    dict(dia=rear(3.0, "pale dome", 0.2), protrude=est(0.8, "low dome of a usual 3 mm lamp", 0.6)),
    look=dict(type="lamp"),
    profile=dict(
        kind="revolve",
        c="photo",
        src="REAR+B_REAR",
        tol=0.4,
        base="face of the rear wall",
        rz=[[0, 0], [1.5, 0], [1.42, 0.3], [1.05, 0.62], [0.5, 0.78], [0, 0.8]],
    ),
    light=dict(colour="#3f6bff", where="whole dome"),
    material="milky epoxy",
    colour="#cfd6de",
    finish="milky white dome when off",
    refs=[
        ("REAR", "beside the USB socket"),
        ("B_REAR", "the same close up"),
        ("M7", "blue indicator: connected to the computer"),
    ],
    build=["Small dome in a 3.6 mm hole."],
)
P.put(
    "usb_light",
    "usb.light",
    (rear(201.0, "middle", 0.2), Z(rear(14.9, "middle", 0.2))),
    "usb",
    "USB light",
    face="rear",
    face_y=Y0,
    light="#3f6bff",
    manual_ref="p.7",
)
DB = "#6fa9dc"
P.part(
    "dip_switch",
    "LINE / PHONO switch with four levers",
    "switch",
    dict(
        w=pic(12.2, "O4", "blue body", 0.3),
        hgt=pic(9.65, "O4", "blue body", 0.3),
        protrude=est(0.2, "the body stands about level with the wall", 0.6),
    ),
    dims=dict(
        hole_w=rear(12.9, "opening in the wall", 0.3),
        hole_h=rear(10.3, "opening in the wall", 0.5),
        lever_pitch=rear(2.5, "four white levers", 0.1),
        slot_w=pic(1.59, "O4", "slot of a lever", 0.2),
        slot_h=pic(4.01, "O4", "slot of a lever", 0.2),
        lever_h=pic(2.01, "O4", "white lever", 0.2),
    ),
    look=dict(type="switch", style="dip", cap_color="#f2f2ef", body_color=DB, positions=2),
    profile=dict(
        kind="solids",
        c="photo",
        src="B_REAR",
        tol=0.3,
        base="face of the rear wall; levers up = LINE",
        solids=[dict(box=[12.2, 9.65, 6.0], at=[0, 0, -5.8], colour=DB)]
        + [dict(box=[1.59, 4.01, 0.06], at=[R2(-3.85 + 2.5 * i), 0.1, 0.17], colour="#101418") for i in range(4)]
        + [dict(box=[1.52, 2.01, 0.9], at=[R2(-3.85 + 2.5 * i), -0.85, 0.17], bevel=0.1, colour="#f2f2ef") for i in range(4)],
    ),
    material="plastic",
    colour=DB,
    finish="satin light blue on the used units, pale on the maker photo; white levers, black small print",
    detail=[
        "It stands upside down: its print (1 to 4, an arrow, the maker) is seen turned by 180 degrees; its lever 4 is at the left as one looks at it.",
        "One lever for each PGM input; up is LINE, down is PHONO.",
    ],
    motion=dict(kind="slide", axis="up and down", travel_mm=pic(2.0, "O4", "slot minus lever", 0.3)),
    refs=[
        ("B_REAR", "close up, light blue"),
        ("REAR", "maker photo, pale"),
        ("USED", "second used unit, blue"),
        ("O4", "sizes"),
        ("P2968", "the part on its own"),
        ("M7", "up LINE, down PHONO"),
    ],
    build=["Blue block in the opening, four dark slots, four white levers."],
)
P.put(
    "dip_switch",
    "input.line_phono",
    (rear(38.75, "middle", 0.2), Z(rear(56.75, "middle", 0.2))),
    "inputs",
    "Line / phono for the inputs 4, 3, 2, 1",
    face="rear",
    face_y=Y0,
    label="LINE",
    sublabel="PHONO",
    levers_x=[42.6, 40.1, 37.6, 35.1],
    levers_for=["4", "3", "2", "1"],
    manual_ref="p.7",
)
P.part(
    "wall_screw",
    "Black pan head screw in the rear wall",
    "screw",
    dict(dia=rear(5.2, "head; 4.5 at the RCA blocks and the XLR sockets", 0.3), h=est(9.6, "head 1.7 and thread 5/16 in", 0.6)),
    dims=dict(
        small_head_dia=rear(4.55, "seven of the nine heads", 0.3),
        head_h=est(1.7, "usual for this pan head", 0.3),
        thread_dia=pub(2.9, "P11952", "M2.9 in the part name"),
        thread_len=pub(7.94, "P11952", "5/16 in in the part name"),
        cross_w=rear(2.7, "cross", 0.3),
    ),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR+B_REAR",
        tol=0.3,
        base="tip of the thread, 7.94 inside the wall",
        solids=[
            dict(rz=[[0, 0], [1.0, 0.6], [1.45, 1.6], [1.45, 7.94], [2.4, 7.94], [2.4, 8.6], [2.0, 9.3], [1.2, 9.58], [0, 9.64]])
        ]
        + CROSS(2.7, 0.7, 9.7, 1.2),
    ),
    material="steel, black zinc",
    colour="#1e1e20",
    finish="satin black, cross recess",
    refs=[("REAR", "nine screws"), ("B_REAR", "the same close up"), ("P11952", "title: SCREW STP M2.9x5/16in SPPH BZ")],
    build=["Turn the head, cut the cross."],
)
for i, (x, z, w) in enumerate(
    (
        (179.5, 19.1, "rear plate"),
        (122.4, 18.8, "rear plate"),
        (172.85, 35.0, "MAIN RIGHT socket"),
        (153.4, 15.3, "MAIN RIGHT socket"),
        (148.2, 34.9, "MAIN LEFT socket"),
        (128.6, 14.9, "MAIN LEFT socket"),
        (115.78, 48.34, "AUX sockets"),
        (87.9, 48.5, "PGM 2 sockets"),
        (59.83, 48.3, "PGM 1 sockets"),
    ),
    1,
):
    P.place(
        "wall_screw", f"rear_screw_{i}", rear(x, w, 0.2), Y0 + 7.94, Z(rear(z, w, 0.2)), face="rear", rot=(31 * i) % 90, note=w
    )

# ---- front wall ------------------------------------------------------------------------------------------------------------
for x, id, nm, lab, a in (
    (174.88, "front.foot_switch", "Foot switch 1/4 in", "FOOT SWITCH", 0),
    (200.28, "front.phones_quarter", "Headphones 1/4 in", "HEADPHONES", 0),
):
    P.put(
        "jack_quarter",
        id,
        (front(x, "middle of the hole"), Z(front(18.97, "middle of the hole"))),
        "front",
        nm,
        face="front",
        face_y=Y1,
        label=lab,
        protrude=side(7.62, "label .3 in, from the front wall", 0.2),
        manual_ref="p.9, p.55",
    )
    P.place("jack_nut", id + ".nut", front(x), Y1, Z(front(18.97)), face="front", rot=a)
P.part(
    "jack_mini",
    "3.5 mm headphones socket",
    "socket",
    dict(dia=front(5.99, "black nose", 0.2), protrude=hero(0.9, "low ring in front of the wall", 0.5)),
    dims=dict(hole_dia=front(3.61, "hole", 0.15), wall_hole_dia=est(7.0, "thin dark gap round it on the RANE SIXTY-FOUR", 0.5)),
    look=dict(type="socket", style="jack_3.5"),
    profile=dict(
        kind="solids",
        c="drw",
        src="FRONT",
        tol=0.3,
        base="face of the front wall",
        solids=[
            dict(rz=[[1.8, -1.2], [3.0, -1.2], [3.0, 0.6], [2.7, 0.9], [1.8, 0.9], [1.8, -1.2]], colour="#131314"),
            dict(cyl=[3.6, 0.3], at=[0, 0, -1.0], colour="#030303"),
        ],
    ),
    material="black plastic",
    colour="#131314",
    finish="satin black",
    refs=[
        ("FRONT", "place and size"),
        ("A_FRONT", "on a used unit"),
        ("HERO", "from the front"),
        ("P11353", "the jack on its own"),
        ("P16184", "the board with all three front jacks"),
    ],
    build=["Short black ring, black inside."],
)
P.put(
    "jack_mini",
    "front.phones_mini",
    (front(215.01, "middle"), Z(front(15.29, "middle"))),
    "front",
    "Headphones 3.5 mm",
    face="front",
    face_y=Y1,
    sublabel="HEADPHONES",
    manual_ref="p.9",
)
P.part(
    "front_screw",
    "Black countersunk screw between the front jacks",
    "screw",
    dict(dia=front(5.92, "head", 0.2), h=pic(6.0, "P4734", "same screw as on the panel", 0.8)),
    dims=dict(countersink_dia=front(6.68, "dark ring round the head", 0.2), cross_w=front(3.0, "cross", 0.4)),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        c="drw",
        src="FRONT",
        tol=0.3,
        base="tip of the thread",
        solids=[dict(rz=[[0, 0], [1.2, 0], [1.42, 0.3], [1.42, 4.5], [2.9, 5.85], [2.9, 6.0], [0, 6.0]])]
        + CROSS(3.0, 0.75, 6.0, 1.2),
    ),
    material="steel, black zinc",
    colour="#1b1b1d",
    finish="black, slightly glossy",
    refs=[("FRONT", "place"), ("A_FRONT", "on a used unit"), ("HERO", "from the front"), ("P4734", "title: SCREW SMALL BLACK")],
    build=["Flat head level with the wall; it holds the board of the front jacks."],
)
P.place("front_screw", "front_screw", front(187.83, "middle"), Y1 - 6.0, Z(front(18.72, "middle")), face="front", rot=20)

# ---- printing on the top ---------------------------------------------------------------------------------------------------
WHITE, GREY, FIELD, REDF = "#ffffff", "#b1b7bc", "#4d4d4f", "#bf301a"
lift = lambda y: dict(level=UP, plate="film_lower_cover") if y > 177.4 else dict(plate="film_upper_cover")
P.print(
    "printed_fill",
    T["F3"].rect,
    "TOP",
    color=FIELD,
    corner_r=15.3,
    plate="film_lower_cover",
    what="large grey field of the lower faceplate (1.61 above the upper film)",
)
PGM = json.load(open(f"{RAW}/work/fields.json"))["pts"]  # the two PGM fields, read from the paths of the same drawing
outline = lambda k: PGM[k] if k in PGM else [[R2(a), R2(b)] for a, b in simplify([[p[0], p[1]] for p in T[k].pts], 0.03)]
for k, w in (("F4", "grey field PGM 1"), ("F5", "grey field PGM 2"), ("F6", "grey field of the soft controls")):
    P.print("printed_icon", T[k].rect, "TOP", icon=w, outline=outline(k), color=FIELD, plate="film_upper_cover", what=w)
q6 = outline("F6")
P.print(
    "printed_path",
    T["F263"].rect,
    "TOP",
    points=q6 + q6[:1],
    line_mm=0.71,
    color=REDF,
    plate="film_upper_cover",
    what="red frame round the soft controls (only on the later edition)",
)
SCALE = {
    "+12",
    "-12",
    "OL",
    "10",
    "0",
    "R",
    "L",
    "+6",
    "OFF",
    "6",
    "4",
    "2",
    "8",
    "+8",
    "+4",
    "+2",
    "–4",
    "–2",
    "–8",
    "–16",
    "–24",
}
for q in RAWTOP["text"]:
    c, t = 0.716 * q["size_mm"], q["text"]
    grey = (t in SCALE and q["size_mm"] < 3) or (t in "AD" and abs(q["size_mm"] - 3.53) < 0.1) or t == "PERFORMANCE MIXER"
    P.print(
        "printed_text",
        [q["x"] - q["w"] / 2, q["y"] - c / 2, q["x"] + q["w"] / 2, q["y"] + c / 2],
        "TOP",
        text=t.replace("–", "-"),
        size_mm=R2(c),
        text_size=q["size_mm"],
        color=GREY if grey else WHITE,
        font="bold sans (drawn in Trade Gothic Bold No. 2)",
        **lift(q["y"]),
        **(dict(what="model name; leave it out or use a neutral name") if t in ("TTM 57SL", "PERFORMANCE MIXER") else {}),
    )
for t, k in (("2", "F525"), ("1", "F526"), ("3", "F527")):
    P.print(
        "printed_text",
        T[k].rect,
        "TOP",
        text=t,
        size_mm=T[k].h,
        text_size=R2(T[k].h / 0.716),
        color=WHITE,
        plate="film_upper_cover",
        what="number at the INPUT knob, can be lit from behind",
    )
P.print(
    "printed_text",
    [168.51, 27.81, 170.94, 30.36],
    "TOP",
    text="4",
    size_mm=2.55,
    text_size=3.56,
    color=WHITE,
    plate="film_upper_cover",
    what="number at the INPUT knob, can be lit from behind",
)
FE = RAWTOP["features"]
ticks = [q for q in FE if abs(q["h"] - 2.89) < 0.08 and q["w"] < 0.45 and q["y"] < 176]
for q in ticks:
    P.print(
        "printed_line",
        [q["x0"], q["y0"], q["x1"], q["y1"]],
        "TOP",
        points=[[q["x"], q["y0"]], [q["x"], q["y1"]]],
        line_mm=0.35,
        color=GREY,
        plate="film_upper_cover",
        what="12 o'clock mark of a knob",
    )
dots = [[q["x"], q["y"]] for q in FE if q["kind"] == "circle" and abs(q["w"] - 0.76) < 0.04 and q["y"] < 176]
P.print(
    "printed_dots",
    [min(p[0] for p in dots), min(p[1] for p in dots), max(p[0] for p in dots), max(p[1] for p in dots)],
    "TOP",
    points=dots,
    dot_mm=0.76,
    color=GREY,
    plate="film_upper_cover",
    what="dots of all knob scales",
)
bars = [q for q in FE if abs(q["w"] - 6.35) < 0.05 and q["h"] < 0.45 and 210 < q["y"] < 270]
P.print(
    "printed_lines",
    [116.8, 217.7, 136.45, 263.95],
    "TOP",
    points=[[q["x0"], q["y"], q["x1"], q["y"]] for q in bars],
    line_mm=0.35,
    color=GREY,
    **lift(240),
    what="lines between the meter numbers and the lights",
)
for k in ("F192", "F193"):
    P.print(
        "printed_line", T[k].rect, "TOP", points=[[T[k].x, T[k].y0], [T[k].x, T[k].y1]], line_mm=0.35, color=GREY, **lift(300)
    )
P.brand([26.9, 303.3, 90.2, 310.2], "TOP", "partner logo zone, left of the crossfader", level=UP)
P.brand([168.2, 303.4, 185.6, 310.0], "TOP", "maker logo zone, right of the crossfader", level=UP)

# ---- printing on the rear and the front ------------------------------------------------------------------------------------
RW, F_ = "#e6e8e8", float(FOOT)
BLANK = {"UL ring", "C (UL)", "US (UL)", "LISTED", "CE", "C-tick", "software logo", "WEEE bin", "WEEE bar", "maker logo"}
NAMES = {
    "tilde": "~",
    "PHONO GROUNDS line 2": "GROUNDS",
    "PHO of PHONO": "PHONO",
    "RIGHT (MAIN)": "RIGHT",
    "LEFT (MAIN)": "LEFT",
    "BALANCED (BOOTH)": "BALANCED",
    "BALANCED (MIC)": "BALANCED",
    "RIGHT (BOOTH)": "RIGHT",
    "LEFT (BOOTH)": "LEFT",
    "RIGHT (RETURN)": "RIGHT",
    "LEFT (RETURN)": "LEFT",
    "RIGHT (SEND)": "RIGHT",
    "LEFT (SEND)": "LEFT",
    "L aux": "L",
    "R aux": "R",
}
for t, (x0, z0, x1, z1) in WORDS_REAR.items():
    if t in BLANK or "bracket" in t:
        continue
    r = [x0, R2(z0 + F_), x1, R2(z1 + F_)]
    if "dash" in t:
        P.print(
            "printed_line",
            r,
            "REAR",
            face="rear",
            points=[[x0, R2((z0 + z1) / 2 + F_)], [x1, R2((z0 + z1) / 2 + F_)]],
            line_mm=0.5,
            color=RW,
        )
        continue
    if t == "PHO of PHONO":
        r = [153.6, r[1], 167.4, r[3]]
    w = NAMES.get(t) or (t[0] if t[:2] in ("L ", "R ") else t)
    P.print(
        "printed_text",
        r,
        "REAR",
        face="rear",
        text=w,
        size_mm=R2(z1 - z0),
        text_size=R2((z1 - z0) / 0.716),
        color=RW,
        **(dict(rot=90, what="reads upward") if t == "POWER" else {}),
        **(dict(what="model name; leave it out or use a neutral name") if t == "TTM 57SL" else {}),
        **(dict(what="two of its letters are hidden by a ground post on the photos") if t == "PHO of PHONO" else {}),
    )


def bracket(x0, x1, z0, z1, gaps, top_side):
    """a line with round corners round a group of sockets, open at the words"""
    r, e = 2.0, 1 if top_side else -1
    for a, b in gaps:
        zl, zf = (z1, z0) if top_side else (z0, z1)
        for x, s in ((x0, 1), (x1, -1)):
            end = a if s > 0 else b
            pts = (
                [[x, zf], [x, R2(zl - e * r)]]
                + [
                    [R2(x + s * r * (1 - math.cos(math.radians(t)))), R2(zl - e * r + e * r * math.sin(math.radians(t)))]
                    for t in (30, 60, 90)
                ]
                + [[end, zl]]
            )
            P.print(
                "printed_path",
                [min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)],
                "REAR",
                face="rear",
                points=pts,
                line_mm=0.55,
                color=RW,
            )


B = lambda n: [R2(v + (F_ if i % 2 else 0)) for i, v in enumerate(WORDS_REAR[n])]
for lft, rgt, up_ in (
    ("MAIN bracket right", "MAIN bracket left", False),
    ("BOOTH bracket ur", "BOOTH bracket ul", True),
    ("BOOTH bracket lr", "BOOTH bracket ll", False),
    ("FX bracket ur", "FX bracket ul", True),
    ("FX bracket lr", "FX bracket ll", False),
):
    a, b = B(lft), B(rgt)
    bracket(a[0], b[2], min(a[1], b[1]), max(a[3], b[3]), [(a[2], b[0])], up_)
for t in ("maker logo", "software logo"):
    x0, z0, x1, z1 = WORDS_REAR[t]
    P.brand([x0, R2(z0 + F_), x1, R2(z1 + F_)], "REAR", t + " zone", face="rear")
for w, r in (
    ("approval mark in a ring with small letters round it: leave blank", [180.24, 53.96, 196.38, 67.08]),
    ("approval marks: leave blank", [185.75, 39.05, 194.02, 50.53]),
    ("crossed bin with a bar below: leave blank", [167.95, 61.6, 175.64, 72.17]),
):
    P.brand([r[0], R2(r[1] + F_), r[2], R2(r[3] + F_)], "REAR", w, face="rear")
for w, x0, x1, z0, z1 in (("FOOT SWITCH", 163.45, 185.6, 5.7, 8.3), ("HEADPHONES", 193.96, 216.6, 5.4, 8.1)):
    P.print(
        "printed_text",
        [x0, R2(z0 + F_), x1, R2(z1 + F_)],
        "A_FRONT",
        face="front",
        text=w,
        size_mm=R2(z1 - z0),
        text_size=R2((z1 - z0) / 0.716),
        color=RW,
    )
P.brand([105.95, R2(52.49 + F_), 148.05, R2(67.52 + F_)], "FRONT", "maker logo zone", face="front")

# ---- checks ----------------------------------------------------------------------------------------------------------------
P.check("drawn width of the panel against the published width", T["F0"].w, 254.0, "SPEC", 0.5)
P.check("drawn depth of the panel against the published depth", T["F0"].h, 337.82, "SPEC", 0.5)
P.check("case height in the side drawing against its label 3.0 in", 76.20, 76.2, "SIDE", 0.5)
P.check("knob tops over the panel in the side drawing against the label .8 in", 98.42 - 78.10, 20.32, "SIDE", 0.5)
P.check("distance of the two outer RCA columns: maker photo against the photo of a used unit", 69.95, 69.92, "REAR", 0.5)
P.check("width of the fader cap at its foot: low photo of a used unit against the side drawing", 11.23, 11.31, "B_LOW", 1.5)
P.check("distance of the fader mounting screws on the bare panel: left against crossfader", 69.0, 69.0, "BARE", 0.6)


# ---- each piece on its own: the spare part shop's pictures (numbers and names are RANE's) --------------------------------------
def spare(parts, n, shows, k=0):
    P.spare(parts, n, SHOP[n]["pics"][k], SHOP[n]["page"], shows)


for q in (
    ("knob", "13305", "the knob with its white lines"),
    ("knob", "12770", "the same body without the metal insert"),
    ("pot_neck", "18739", "pot without click: threaded bush and shaft with a flat"),
    ("pot_neck", "18738", "pot with a middle click"),
    ("selector_spacer", "15640", "rotary switch with a black shaft that goes through the spacer"),
    ("encoder_knob", "13448", "the plain knob"),
    ("encoder_knob", "15839", "the encoder under it"),
    ("joystick", "15642", "the knob with its dome"),
    ("joystick", "15527", "the joystick switch with its brass stick"),
    ("toggle", "11552", "the toggle switch"),
    ("key", "18758", "cap with a hollow top"),
    ("key", "16471", "cap with a flat top"),
    ("key", "16166", "the tact switch under it"),
    ("fader_cap", "20066", "the cap"),
    ("fader_cap", "20641-A", "the whole magnetic fader: board, two rods, end blocks, carrier with its handle"),
    ("fader_cap", "17380", "end block of the fader"),
    ("fader_cap", "17375", "screw that holds the fader"),
    ("fader_cap", "17376", "screw of the fader board"),
    ("cue_cap", "12773", "the cap with its nose"),
    ("cue_cap", "12061", "the slide pot with its white lever"),
    ("cue_cap", "17794", "bracket of the slide pot"),
    ("small_screw", "4734", "the screw"),
    ("front_screw", "4734", "the screw"),
    ("large_screw", "9676", "the screw"),
    ("foot", "9685", "four pads on their sheet"),
    ("film_lower_cover", "16478", "the printed film of the lower plate"),
    (["rca_white", "rca_red"], "13671", "one block of four gold sockets"),
    ("jack_quarter", "7473", "the jack"),
    ("jack_nut", "3088", "the nut"),
    ("jack_mini", "11353", "the jack"),
    (["jack_quarter", "jack_mini"], "16184", "the board behind the front wall with its three jacks"),
    ("ground_post", "19208", "hub, nut and screw"),
    ("power_inlet", "13526", "inlet with rocker switch"),
    ("usb_b", "14287", "the socket"),
    ("dip_switch", "2968", "the switch block"),
    (["light_green", "light_yellow", "light_red"], "18719", "circuit board of the meter"),
):
    spare(*q)

P.gaps = [
    "Bottom: no picture from below was found. The two groups of six slots in its front half are read from a photo of the opened unit from above and through the openings of the bare panel; the rear half, screws, feet marks and labels are not known. A part title gives one label: ground, 1.125 x 4 in (15353).",
    "Right end: seen only at a grazing angle in one photo of the opened unit, no vents there; no picture straight on the left or the right end was found (the left one is known from two angled photos).",
    "Front pair of feet: not seen, taken as the mirror image of the rear pair; the feet come loose in the box and most units have none.",
    "Knob height: the maker's two studio photos show the pot knobs pushed down to 0.2 mm; drawing and used unit show 2.4 to 2.6, which is used here. Laid over those two photos the knobs therefore stand about 2.2 mm too high.",
    "Both films of the unit on the maker photo are glued a little off their drawn place (upper +0.3 / +0.9, lower -0.1 / +0.6 mm in x / y): the overlay shows this shift, the drawing is used.",
    "How far USB, DIP switch and XLR rings stand out of the rear wall is an estimate: no picture shows them from the side.",
    "The rear drawing of February 2006 is shifted against both photos (1.3 mm in x, 0.5 mm in height, lower row 1.2 mm): places come from the photos.",
    "The shop lists the panel, both plates and the rear plate (16476, 16477, 16479, 15651) without a picture.",
    "Two editions exist, see identity.editions; the packet is the later one.",
]
P.brief = dict(
    summary="Two-channel battle mixer: a black steel panel, 254 x 338 mm, that stands over a black steel case on all four sides and hangs in a coffin by four side notches; a raised faceplate over the faders, 20 pointer knobs, two plain knobs, two joysticks with round heads, 22 small round keys, 48 light windows, three magnetic faders.",
    start_from="RANE SIXTY-ONE packet of the same batch: same kind of case and overhang, same ground posts and fader unit.",
    new_shapes=[
        "Raised lower faceplate: 0.91 mm steel with a film, 0.85 mm of air under it, wide side notches, a rim of steel round the film.",
        "Pointer knob: smooth barrel with a narrow nose and two white lines, 2.4 mm of air under it with the nickel bush in sight.",
        "Joystick knob with a round head and a dome under the panel.",
        "Fader cap with one white line over the top and down both narrow sides, on a steel handle with two legs.",
        "Light windows that are part of the film: round spots and skulls, no lens.",
        "Rear plate of its own between the end walls; bracket lines round the socket groups.",
    ],
)
P.play = [
    "INPUT: picks analog 1 / 2 (PGM 2: 3 / 4) or digital 1 / 2; a number is lit from behind while it is the control source.",
    "GAIN, PAN, HIGH, MID, LOW per program; the key under each skull cuts that band and lights the skull red.",
    "FlexFX keys send a program to the outside effect loop.",
    "P1, P2 turn and push, J1, J2 tilt in eight directions and push, B1 to B6, DECK and GROUP: controls of the software.",
    "CUE slider fades the phones between PGM 1 and PGM 2 while MASTER CUE is off.",
    "METER switches the meter between both programs and the stereo mix.",
    "CHANNEL SWAP changes the faders over; REVERSE turns a fader round; CONTOUR sets its curve from slow to fast.",
    "MIC ON toggle opens the mic; MIC HIGH, LOW and LEVEL shape it.",
]
if os.path.exists(f"{RAW}/work/flat.json"):
    P.flat_file(
        "B_TOP", "work/flat.json", note="real unit of the first edition from straight above: metal, holes and knobs are the same"
    )
for k, f in (
    ("HERO", "hero"),
    ("REAR", "rear"),
    ("B_REAR", "photo-rear"),
    ("B_TOP", "photo-top"),
    ("B_FADER", "photo-faders"),
    ("B_KEYS", "photo-keys"),
    ("ANGLE", "photo-angle"),
    ("BARE", "bare"),
):
    if os.path.exists(f"{RAW}/work/desk-{f}.json"):
        P.camera_file(k, f"work/desk-{f}.json")
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
