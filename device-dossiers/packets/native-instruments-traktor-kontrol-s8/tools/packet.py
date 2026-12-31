"""Native Instruments Traktor Kontrol S8 (2014) packet. Run:  python3 packet.py [out folder]   (needs the private raw folder; see sources.json)

Size: the manual of 2014 states 58.5 x 37.6 x 4.2 cm (case only); the manual of 2017 and the shops state 58.5 x 38.7 x 6.6 cm. The second depth counts the
barrels of the phono sockets behind the rear wall (7.4 mm) and the curve knob in front of the front wall (3.1 mm): 376 + 7.4 + 3.1 = 386.5. The top
artwork of the manual is 585 : 376, so no edge is cut off. Places come from the maker's artwork (top, front, rear); heights, fader scales, slots, level
windows, seams, sockets and the underside come from solved photos, because the artwork is flat or wrong there.
Heights: h and every profile count from the plate the piece stands on, z from the desk. The mixer plates lie 0.4 mm lower than the deck plates.
"""

import os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "native-instruments-traktor-kontrol-s8"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
M17, M14 = "traktor_kontrol_s8_manual_english.pdf", "TRAKTOR_KONTROL_S8_Manual_English_2014_10.pdf"
# ---- 1. sources ------------------------------------------------------------------------------------------------------------
P.source(
    "TOP",
    M17,
    page=181,
    title="Manual 2017 p.181: the maker's artwork of the whole top, straight on, together with the larger artwork of its parts on the pages before",
    tag="drw",
    tol=0.15,
)
P.source(
    "REAR_D", M17, page=233, title="Manual 2017 p.233 to 240: the maker's artwork of the rear, straight on", tag="drw", tol=0.2
)
P.source("FRONT_D", M14, page=156, title="Manual 2014 p.156: the maker's artwork of the front, straight on", tag="drw", tol=0.2)


def words(key, file, page, title):
    P.source(key, url=next(q["url"] for q in P.saved if q["file"].endswith(file)) + f"#page={page}", title=title, kind="page")


words("SPEC14", M14, 265, "Manual 2014 p.262 to 265: sockets, power, case size 58.5 x 37.6 x 4.2 cm, weight")
words("SPEC17", M17, 305, "Manual 2017 p.302 to 305: sockets, power, size 58.5 x 38.7 x 6.6 cm, weight")
words("SCREEN", M17, 194, "Manual 2017 p.194: the displays measure 4.3 inch")
P.source(
    "SHOP", url="https://www.adorama.com/ni22792.html", title="Adorama product page: 58.5 x 38.7 x 6.6 cm, 5 kg", kind="page"
)
B = "bonedo_%s_Native_Instruments_Traktor_Kontrol_S8%s.jpg"
for key, file, title, tol in (
    ("B01", B % ("01", "_34"), "Photo of the whole top from above, lights off (3,885 px)", 0.3),
    ("B02", B % ("02", ""), "Photo of the whole unit from front left", 0.4),
    ("B03", B % ("03", "_16"), "Photo of the whole front from slightly above (3,332 px)", 0.4),
    ("B04", B % ("04", "_22"), "Photo of the whole rear from slightly above (4,196 px)", 0.3),
    ("B05", B % ("05", ""), "Photo of the left deck and part of the fader panel from above (4,247 px)", 0.1),
    ("B06", B % ("06", ""), "Photo of eight lit pads and the touch strip (4,176 px)", 0.1),
    ("B16A", B % ("16a", "_27"), "Photo of the mixer knobs, close (4,272 px)", 0.15),
    ("B16B", B % ("16b", "_17"), "Photo of the screwed fader panel at an angle (4,120 px)", 0.15),
    ("B16C", B % ("16c", "_18"), "Photo of the crossfader cap, very close (3,969 px)", 0.1),
    ("B17", "bonedo_17_NI_Kontrol_S8.jpg", "Photo of the upper mixer: gain knobs, round keys, MIC keys (3,579 px)", 0.1),
    ("B20", B % ("20", ""), "Photo of the display glass with its keys (4,069 px)", 0.15),
    ("B21", B % ("21", ""), "Photo of the display glass at an angle, BROWSE knob, BACK key (4,015 px)", 0.15),
    (
        "B091",
        "bonedo_091_Native_Instruments_Traktor_Kontrol_S8-2048x1205.jpg",
        "Photo of the right display with its eight keys, signs clearly visible (2,048 px)",
        0.2,
    ),
    ("B25", B % ("25", ""), "Photo of the display and the BROWSE knob (4,009 px)", 0.15),
    ("B31", "bonedo_31_NI_Kontrol_S8.jpg", "Photo of the pads, mode keys, dotted field and LOOP square (2,977 px)", 0.15),
    (
        "FU",
        "futurecdn_37b16d5170b38d91a69dff2b15505859.jpg",
        "The maker's press picture of the whole unit from front right, lit (1,600 px)",
        0.4,
    ),
    (
        "FR",
        "futurecdn_141d5cfa3e8f6a8f06d9df0cae35c652.jpg",
        "The maker's press picture of the whole rear at an angle (1,600 px)",
        0.5,
    ),
    (
        "LIT",
        "pcdn_NI_Traktor_Kontrol_S8_TOP_For_Sale.jpg",
        "The maker's picture of the whole top straight on, all lights on (1,400 px)",
        0.5,
    ),
    ("FB", "digitaldjtips_Traktor-Front-and-Back.jpg", "The maker's front and rear straight on in one picture (1,204 px)", 0.6),
    ("DJ7", "djworx_traktor-kontrol-s8-7.jpg", "Photo of the middle of the front: curve knob and switches (2,048 px)", 0.3),
    ("DJ10", "djworx_traktor-kontrol-s8-10.jpg", "Photo of the crossfader, close (2,048 px)", 0.4),
    ("DJ17", "djworx_traktor-kontrol-s8-17.jpg", "Photo of a display and its keys, close (2,048 px)", 0.4),
    ("DJ22", "djworx_traktor-kontrol-s8-22.jpg", "Photo of a FILTER knob, close (2,048 px)", 0.4),
    ("DJ25", "djworx_traktor-kontrol-s8-25.jpg", "Photo of the two headphone sockets, close (2,048 px)", 0.2),
    ("DJ27", "djworx_traktor-kontrol-s8-27.jpg", "Photo of the inputs on the rear, close (2,048 px)", 0.1),
    ("DJ28", "djworx_traktor-kontrol-s8-28.jpg", "Photo of MIDI, USB, power and switch on the rear, close (2,048 px)", 0.15),
    ("DJ30", "djworx_traktor-kontrol-s8-30.jpg", "Photo of the front left corner with the end panel, lit (2,048 px)", 0.5),
    ("DJ43", "djworx_traktor-kontrol-s8-43.jpg", "Photo over the lit unit from the side (2,048 px)", 0.5),
    ("YTOP", "2cx6k7.jpg", "Used unit: whole top with all lights off (1,200 px)", 0.8),
    ("YBOT", "2kcrhh.jpg", "Used unit: the whole underside, almost straight on (1,200 px)", 0.5),
    ("YLEFT", "8qxf60.jpg", "Used unit: left end (1,200 px)", 0.5),
    ("YRIGHT", "4h1yz1.jpg", "Used unit: right end (1,200 px)", 0.5),
    ("YREAR", "0xz8v6.jpg", "Used unit: whole rear (1,200 px)", 0.6),
    ("YFRONT", "8bdf9iu.jpg", "Used unit: whole front (1,200 px)", 0.6),
):
    P.source(key, file, title=title, tag="photo", tol=tol)
T, F, Q = P.drawing("work/top.json", "TOP"), P.drawing("work/front.json", "FRONT_D"), P.drawing("work/rear.json", "REAR_D")
art = lambda v, how, tol=0.15, src="TOP": drw(v, src, how, tol)
WORDS = {
    n: json.load(open(f"{P.raw}/work/{n}-text.json")) for n in ("top", "front", "rear")
}  # bounds of every printed word on the artwork

# ---- 2. body ---------------------------------------------------------------------------------------------------------------
W, D = pub(585, "SPEC14", "58.5 cm"), pub(
    376, "SPEC14", "37.6 cm; the top artwork has the same proportion, 1.5558 against 1.5559"
)
CASE = drw(42.05, "FRONT_D", "case without feet on the front artwork; the manual states 42 mm", 0.2)
FOOT = drw(2.95, "REAR_D", "desk to the lowest face of the case, mean of the front (2.9) and rear (3.0) artwork", 0.2)
H = FOOT + CASE  # 45.0: header, front strip and deck plates
LOW = photo(
    0.4, "B16B", "the mixer and fader plates lie this much lower than the deck plates (0.2 to 0.65 on three photos)", 0.25
)
HM = H - LOW  # level of the mixer and fader plates
DX = 353.6  # right deck = left deck moved by this (mean of 24 pairs on the artwork, +-0.05)
CX, CY = 292.5, 188.0  # middle of the case; the outlines of the case pieces count from here
P.identity = dict(
    brand="Native Instruments",
    model="Traktor Kontrol S8",
    maker="Native Instruments GmbH",
    category="controller",
    decks=4,
    mixer_channels=4,
    year_released=pub(2014, "SPEC14", "the first manual is dated 10/2014"),
    status="discontinued",
    naming='Show as "in the style of a four-channel DJ controller without jog wheels"; never as the maker\'s product.',
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=photo(0.3, "B05", "the corners look sharp from above", 0.3),
    published=dict(
        width_mm=pub(585, "SPEC14"),
        depth_mm=pub(376, "SPEC14", "case"),
        depth_over_sockets_mm=pub(387, "SPEC17", "with the phono sockets and the curve knob"),
        case_height_mm=pub(42, "SPEC14", 'the manual says "42 cm" by mistake'),
        height_mm=pub(66, "SPEC17", "desk to the top of the tallest knobs"),
        weight_kg=pub(5.0, "SPEC14"),
    ),
    measured=dict(case_height_without_feet_mm=CASE, body_bottom_above_desk_mm=FOOT, mixer_plates_below_top_face_mm=LOW),
    feet=dict(count=6, w=54.7, d=40.5, note="two rows of three flat rubber feet, each with a brass insert in the middle"),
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
        dict(
            id="deck_left",
            x=[0.2, 189.35],
            finish="three plates: effects (brushed black), display (gloss black), deck (brushed black)",
        ),
        dict(id="mixer", x=[190.5, 394.5], finish="two plates: mixer and, held by six screws, the fader panel; brushed black"),
        dict(id="deck_right", x=[395.65, 584.8], finish="as deck_left"),
    ],
)
P.materials = [
    dict(
        part="top plates",
        material="aluminium, brushed and black (est)",
        finish="fine hairlines from left to right",
        color="#1d1d1e",
        src="B05",
    ),
    dict(part="case", material="sheet metal, powder coated (est)", finish="fine matt", color="#1b1b1c", src="B03"),
    dict(
        part="display panel",
        material="clear plastic or glass, printed black from behind",
        finish="high gloss",
        color="#050506",
        src="B20",
    ),
    dict(
        part="keys and pads",
        material="frosted translucent plastic",
        finish="satin, milky white with the lights off",
        color="#dfe3e4",
        src="YTOP",
    ),
]
P.specs = dict(
    power=pub(15, "SPEC14", "power supply 15 V DC, 2.66 A"),
    audio="24 bit, 48 kHz",
    displays=pub(4.3, "SCREEN", "inch, two colour displays"),
    weight_kg=pub(5.0, "SPEC14"),
    temperature="+5 to +35 degrees C",
    software="Traktor",
)
P.io = [
    dict(panel="rear", what="MAIN OUT, RCA pair", count=1),
    dict(panel="rear", what="MAIN OUT, XLR male, balanced", count=2),
    dict(panel="rear", what="BOOTH OUT, 6.35 mm TRS", count=2),
    dict(panel="rear", what="INPUT D, B, A, C, RCA pairs with a LINE/PHONO switch each", count=4),
    dict(panel="rear", what="GND screw", count=1),
    dict(panel="rear", what="MIC 1, 6.35 mm TRS", count=1),
    dict(panel="rear", what="MIC 2, XLR and 6.35 mm combo", count=1),
    dict(panel="rear", what="security slot", count=1),
    dict(panel="rear", what="MIDI IN and MIDI OUT, 5-pin DIN", count=2),
    dict(panel="rear", what="USB 2.0 type B", count=1),
    dict(panel="rear", what="DC 15 V 2.66 A", count=1),
    dict(panel="rear", what="power button", count=1),
    dict(panel="front", what="PHONES 3.5 mm", count=1),
    dict(panel="front", what="PHONES 6.35 mm", count=1),
]
P.check("width to depth of the whole top on the artwork", 1.5558, 585 / 376, "TOP", 0.3)
P.check("width to depth of the whole top on a straight photo", 1.5560, 585 / 376, "B01", 0.3)
P.check("height of the case on the front artwork", 42.05, 42, "FRONT_D", 0.5)
P.check("depth with the phono sockets (7.4) and the curve knob (3.1): stated 38.7 cm", 386.5, 387, "DJ27", 0.5)
P.check("desk to the top of the effect knobs: feet 2.95 + case 42.05 + knob 20.7", 65.7, 66, "B16A", 1)
P.check("picture area of the display (4.3 inch panel, standard-parts lcd_4_3_480x272)", 95.4, 95.04, "B20", 1)
P.check("barrels of the phono sockets (standard-parts: 8.3 mm)", 8.3, 8.3, "DJ27", 3)

# ---- 3. shapes used by several pieces -----------------------------------------------------------------------------------------
rnd = lambda v, n=2: round(float(v), n)


def turned_strip(line, w, lift=0.03, colour="#ecebe8"):
    """a thin printed line w wide that runs over a turned body along [[radius, height], ...], at 12 o'clock"""
    out = []
    for (r0, z0), (r1, z1) in zip(line, line[1:]):
        L = math.hypot(r1 - r0, z1 - z0)
        nr, nz = (z0 - z1) / -L, (r0 - r1) / L  # outward direction of this stretch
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


def soft_key(h, fillet=0.5, foot=-1.0):
    return [[0, foot]] + cap_edge(h, fillet)  # rounded box with a rounded top edge, for profile=dict(inset=...)


MILK, BLACKTOP, INK, WHITE, ORANGE, TEAL, GREY = "#dfe3e4", "#101011", "#141415", "#dddcda", "#e27a30", "#1fa5cb", "#8d9399"

# ---- 4. case ---------------------------------------------------------------------------------------------------------------------
JOINT = photo(10.3, "DJ28", "dark line between the upper shell and the bottom pan, z 10.1 to 10.5 on four sides", 0.3)
SKIN = est(1.5, "usual sheet thickness of such a case; no picture shows the cut edge", 0.5)
HEAD, FRONTS = photo(13.5, "B01", "the seam behind the plates is 0.65 wide, middle at y 13.85", 0.15), photo(
    362.65, "B05", "the seam in front of the plates is 0.5 wide, middle at y 362.4", 0.15
)
rear = lambda x, z, how="middle", tol=0.2, src="REAR_D", c=drw: (c(x, src, how, tol), c(z, src, how, tol))
RCA = dict(
    main_r=(518.9, 18.15),
    main_l=(501.8, 18.15),
    d_r=(371.85, 18.0),
    d_l=(354.5, 18.0),
    b_r=(330.9, 18.0),
    b_l=(313.8, 18.0),
    a_r=(271.85, 18.0),
    a_l=(254.5, 18.0),
    c_r=(230.4, 18.0),
    c_l=(213.4, 18.0),
)
LNPH = dict(d=363.2, b=322.15, a=263.1, c=221.96)
XFS = dict(c=214.62, a=253.82, b=331.55, d=370.78)
bore = lambda x, z, dia, y=-CY, deep=4: dict(
    cyl=[dia, deep + 2], at=[rnd(x - CX), rnd(y + (deep if y < 0 else -deep)), rnd(z)], axis=[0, -1 if y < 0 else 1, 0], cut=True
)


def slot_(x, z, w, h, r, y=-CY, deep=4):
    return dict(
        box=[rnd(w), rnd(h), deep + 2],
        r=r,
        at=[rnd(x - CX), rnd(y + (deep if y < 0 else -deep)), rnd(z)],
        axis=[0, -1 if y < 0 else 1, 0],
        cut=True,
    )


REAR_HOLES = (
    [bore(x, z, 13.0) for x, z in RCA.values()]
    + [
        bore(472.85, 23.9, 22.3),
        bore(440.8, 23.9, 22.3),
        bore(413.05, 18, 11.25),
        bore(393.0, 18, 11.25),
        bore(160.7, 18, 11.25),
        bore(185.4, 26.4, 25.0),
        bore(114.15, 21.35, 17.3),
        bore(84.4, 21.35, 17.3),
        bore(17.6, 21.6, 17.4),
    ]
    + [slot_(x, 35.2, 12.1, 6.6, 3.2) for x in LNPH.values()]
    + [slot_(56.2, 21.85, 12.0, 11.7, 0.6), slot_(36.2, 21.7, 10.2, 12.2, 0.5), slot_(138.95, 21.15, 7.9, 4.1, 1.2)]
)
FRONT_HOLES = [slot_(x, 21.0, 11.0, 6.05, 3.0, CY) for x in XFS.values()] + [
    bore(292.65, 22.3, 14.9, CY),
    bore(513.0, 18.4, 10.8, CY),
    bore(543.0, 22.1, 10.0, CY),
]
h_, hd, fr = float(H), rnd(float(HEAD) - CY), rnd(float(FRONTS) - CY)
fold = lambda s, r=1.3: [
    [s * CY, h_ - r],
    [s * (CY - 0.1 * r), h_ - 0.62 * r],
    [s * (CY - 0.3 * r), h_ - 0.3 * r],
    [s * (CY - 0.62 * r), h_ - 0.1 * r],
    [s * (CY - r), h_],
]
SH_REAR = [[-CY, 10.45]] + fold(-1) + [[hd, h_], [hd, h_ - 1.5], [1.5 - CY, h_ - 1.5], [1.5 - CY, 10.45]]
SH_FRONT = [[CY - 1.5, 10.45], [CY - 1.5, h_ - 1.5], [fr, h_ - 1.5], [fr, h_]] + fold(1)[::-1] + [[CY, 10.45]]
P.part(
    "upper_shell",
    "Upper shell: rear wall with the header strip, front wall with the front strip",
    "chassis",
    dict(w=W, d=D, h=H - JOINT),
    look=dict(type="chassis"),
    dims=dict(
        header_strip_d=HEAD,
        front_strip_d=D - FRONTS,
        wall=SKIN,
        top_fold_radius=photo(1.3, "DJ30", "round edge where the front wall turns into the strip", 0.3),
        rear_hole_rca=photo(13.0, "DJ27", "dark ring round every phono socket", 0.15),
        rear_hole_xlr=photo(22.3, "B04", "both XLR openings", 0.3),
        rear_hole_trs=drw(11.25, "REAR_D", "three sockets", 0.2),
        rear_hole_combo=photo(25.0, "B04", "opening round the combo socket", 0.4),
        rear_hole_din=photo(17.3, "DJ28", "both MIDI openings", 0.15),
        front_hole_knob=photo(14.9, "DJ7", "opening round the curve knob", 0.3),
    ),
    profile=dict(
        kind="folded sheet",
        what="cross section [y from the middle, z above the desk], pulled along the width; then every opening of the rear and front wall",
        solids=[dict(pts=SH_REAR, d=584.9, turn=90), dict(pts=SH_FRONT, d=584.9, turn=90)] + REAR_HOLES + FRONT_HOLES,
        c="photo",
        src="B01+DJ30+DJ27+B04",
        tol=0.3,
        base="the desk",
    ),
    material="sheet metal (est)",
    colour="#1b1b1c",
    finish="fine matt powder coat",
    detail=[
        "The header strip (13.5 mm) and the front strip (13.3 mm) are one piece with the walls; both reach from end to end.",
        "The two brushed deck plates and the mixer plates lie between them.",
        "Openings in the walls are listed as cuts in the profile.",
    ],
    refs=[
        ("REAR_D", "rear wall with every opening"),
        ("FRONT_D", "front wall with every opening"),
        ("DJ30", "round top edge, joint with the end frame and the bottom pan"),
        ("B04", "rear wall"),
    ],
    build=[
        "Pull the two cross sections along the width.",
        "Cut the openings of the rear and the front wall.",
        "Round the outer top edges with 1.3 mm.",
    ],
    unknown=["sheet thickness", "ribs and posts inside"],
)
P.part(
    "bottom_case",
    "Bottom pan",
    "chassis",
    dict(w=pub(585, "SPEC14"), d=pub(376, "SPEC14"), h=JOINT - FOOT - 0.1),
    look=dict(type="chassis"),
    dims=dict(
        chamfer_d=photo(6.1, "YLEFT", "slanted edge at the front and the rear", 0.4),
        chamfer_h=photo(6.0, "YLEFT", "slanted edge", 0.4),
        wall=SKIN,
    ),
    profile=dict(
        kind="side",
        side=[[6.1, 2.95], [0, 8.9], [0, 10.2], [376, 10.2], [376, 8.9], [369.9, 2.95]],
        c="photo",
        src="YLEFT+YRIGHT+DJ30",
        tol=0.4,
        base="the desk",
    ),
    material="sheet metal (est)",
    colour="#19191a",
    finish="fine matt powder coat",
    detail=[
        "Front and rear edges are slanted by 45 degrees; the ends are upright.",
        "Sixteen dark screw holes, four small bright screws, a rating label, a round sticker and an embossed maker logo (leave blank) on the underside.",
    ],
    refs=[("YBOT", "whole underside"), ("YLEFT", "slanted edges seen from the end"), ("DJ30", "front left corner")],
    build=["Pull the outline along the width.", "Set feet, screws and label on the underside."],
    unknown=["ribs inside"],
)
FRAME_OUT = [[-188, 10.3 - 8.9 + 7.5], [-188, 0], [188, 0]]


def end_xy(points):
    return [
        [rnd(y - CY), rnd(45 - z)] for y, z in points
    ]  # seen from the end: right = toward the player, down = down; 0 = top face


RIM = photo(3.3, "YLEFT", "visible width of the rim round the end panel", 0.5)
OUT = end_xy(
    [
        (6.1, 3.0),
        (0.05, 8.9),
        (0.05, 44.2),
        (0.9, 44.95),
        (13.9, 44.95),
        (13.9, 43.45),
        (362.4, 43.45),
        (362.4, 44.95),
        (375.1, 44.95),
        (375.95, 44.2),
        (375.95, 8.9),
        (369.9, 3.0),
    ]
)
IN = end_xy([(7.0, 6.5), (3.3, 10.2), (3.3, 41.4), (372.7, 41.4), (372.7, 10.2), (369.0, 6.5)])
P.part(
    "end_frame",
    "Frame at the end of the case",
    "panel",
    dict(w=D, d=CASE, h=est(2.0, "the joint with the front wall is seen, the thickness is not", 1)),
    look=dict(type="panel"),
    dims=dict(
        rim=RIM, step_under_the_plates=photo(1.5, "DJ30", "from the top of the deck plate to the edge of the frame under it", 0.4)
    ),
    profile=dict(
        kind="plan",
        xy=OUT,
        holes=[IN],
        c="photo",
        src="YLEFT+YRIGHT+DJ30",
        tol=0.5,
        base="inner side of the frame; x right, y down from the top face, seen from the end",
    ),
    material="plastic or sheet metal (est)",
    colour="#1a1a1b",
    finish="fine matt",
    detail=[
        "A narrow rim all round the end; its joint with the front wall is a fine light line at the corner.",
        "Where the deck plates lie its edge is about 1.5 mm lower, so that a dark gap of 0.3 to 0.4 mm shows under the plate.",
    ],
    refs=[("DJ30", "front left corner, joints"), ("YLEFT", "whole left end"), ("YRIGHT", "whole right end")],
    build=["Flat outline with one large opening, 2 mm thick."],
    unknown=["thickness"],
)
P.part(
    "end_panel",
    "Panel inside the end frame",
    "panel",
    dict(
        w=photo(368.7, "YLEFT", "opening of the frame less a gap of 0.35 on each side", 0.6),
        d=photo(34.2, "YLEFT", "opening of the frame less the gap", 0.6),
        h=est(1.6, "lies a little deeper than the rim", 0.8),
    ),
    look=dict(type="panel"),
    dims=dict(
        gap=photo(0.35, "DJ30", "dark line round the panel", 0.2), below_rim=photo(0.4, "DJ30", "shadow at the upper edge", 0.3)
    ),
    profile=dict(
        kind="plan",
        xy=[[rnd(x * 0.99812), rnd(y + (0.35 if y < 10 else -0.35))] for x, y in IN],
        c="photo",
        src="YLEFT+YRIGHT+DJ30",
        tol=0.5,
        base="inner side of the panel",
    ),
    material="plastic (est)",
    colour="#171718",
    finish="fine matt",
    detail=["Slanted lower corners follow the case.", "The maker logo is sunk into the middle (35 x 24 mm): leave it blank."],
    refs=[("YLEFT", "left end panel"), ("YRIGHT", "right end panel"), ("DJ30", "gap round the panel")],
    build=["Flat outline, set 0.4 mm behind the rim."],
    unknown=["how it is fixed"],
)
RIBX, RIBY = [-102.7, 102.7], [60.45 - 188.2, 139.95 - 188.2]
P.part(
    "inner_frame",
    "Inner frame under the plates, its ribs show between them",
    "panel",
    dict(
        w=est(581, "fills the case between the ends", 3),
        d=est(347.9, "fills the case between the two strips", 1),
        h=est(3.2, "depth of the ribs is hidden", 2),
    ),
    look=dict(type="panel"),
    dims=dict(
        rib_w_long=photo(0.5, "B05", "rib beside the deck plate, x 189.55 to 190.05", 0.15),
        rib_w_cross=photo(0.9, "B20", "ribs behind and in front of the display panel", 0.2),
        gap=photo(0.25, "B05", "dark gap on each side of a rib", 0.1),
    ),
    profile=dict(
        kind="tray with ribs",
        solids=[dict(box=[581, 347.9, 1.5])]
        + [dict(box=[0.5, 347.9, 3.2], at=[rnd(x), 0, 0]) for x in (189.8 - CX, 395.2 - CX)]
        + [dict(box=[189.2, 0.9, 3.2], at=[rnd(sx), rnd(y), 0]) for y in RIBY for sx in (94.8 - CX, 490.2 - CX)],
        c="photo",
        src="B05+B20+B25",
        tol=0.3,
        base="underside of the tray",
    ),
    material="black plastic (est)",
    colour="#0c0c0d",
    finish="matt",
    detail=["Only the thin ribs between the plates are visible: two long ones beside the mixer, two short ones on each deck."],
    refs=[
        ("B05", "rib between deck and fader panel"),
        ("B20", "rib behind the display panel"),
        ("B25", "rib in front of the display panel"),
    ],
    build=["A dark tray 1.3 mm under the plates.", "Ribs 0.5 and 0.9 mm wide up to just under the level of the plates."],
    unknown=["everything under the plates"],
)
PLATE = est(1.2, "the edge at the end of the deck plate looks about 0.8 to 1.4 mm thick", 0.4)


def plate(id, name, x0, x1, y0, y1, colour, finish, material, refs, detail, src="B01+B05", tol=0.2, **k):
    P.part(
        id,
        name,
        "plate",
        dict(
            w=photo(x1 - x0, src, f"x {x0:g} to {x1:g}", tol),
            d=photo(y1 - y0, src, f"y {y0:g} to {y1:g}", tol),
            h=PLATE,
            corner_r=est(0.2, "corners look sharp", 0.2),
        ),
        look=dict(type="plate"),
        material=material,
        colour=colour,
        finish=finish,
        detail=detail,
        refs=refs,
        build=[
            "Flat plate.",
            "Cut one opening for every control that stands on it (assembly.json gives place and size).",
            "Print the labels.",
        ],
        unknown=["thickness", "how it is fixed"],
        **k,
    )


ALU, HAIR = "aluminium (est)", "brushed from left to right, black, half gloss"
plate(
    "plate_fx",
    "Effect plate behind the display",
    0.2,
    189.35,
    14.2,
    59.75,
    "#1d1d1e",
    HAIR,
    ALU,
    [("TOP", "plan"), ("B01", "seams"), ("B20", "seam in front of it"), ("LIT", "brushed look")],
    ["Four knobs, four long keys, FX SELECT."],
)
plate(
    "plate_display",
    "Display panel",
    0.2,
    189.35,
    61.1,
    139.3,
    "#050506",
    "high gloss",
    "clear plastic or glass, printed black from behind",
    [("B20", "gloss, keys and picture"), ("B21", "depth of the picture"), ("TOP", "plan"), ("DJ17", "close picture")],
    [
        "One gloss panel over the full width of the deck.",
        "The print lies on its back, about 0.85 mm (0.7 to 1.0) under the surface, the picture of the display about 1.5 mm.",
    ],
    src="B20+B25",
    dims=dict(print_below_surface=photo(0.85, "B20", "shift of the words between two photos", 0.15)),
)
plate(
    "plate_deck",
    "Deck plate",
    0.2,
    189.35,
    140.5,
    362.15,
    "#1d1d1e",
    HAIR,
    ALU,
    [("TOP", "plan"), ("B05", "left deck from above"), ("DJ30", "edge at the end of the case")],
    ["Knobs, keys, four faders, pads, touch strip and the LOOP square."],
)
plate(
    "plate_mixer",
    "Mixer plate",
    190.5,
    394.5,
    14.2,
    240.15,
    "#1d1d1e",
    HAIR,
    ALU,
    [("TOP", "plan"), ("B01", "whole mixer"), ("B17", "upper mixer")],
    ["Everything of the mixer except the faders."],
)
plate(
    "plate_fader",
    "Fader plate of the mixer, held by six screws",
    190.5,
    394.5,
    240.65,
    362.15,
    "#1d1d1e",
    HAIR,
    ALU,
    [("TOP", "plan"), ("B16B", "whole panel with its screws"), ("B05", "seams and screws")],
    [
        "Six visible black cross-head screws: it can be taken off by itself to change the faders.",
        "Four channel faders and the crossfader.",
    ],
    dims=dict(seam=photo(0.45, "B01", "dark line toward the mixer plate", 0.1)),
)


def crosshead(dia, proud, colour, metal=False):
    r = dia / 2
    return [
        dict(
            rz=[[0, -1], [r - 0.8, -1], [r, -0.15], [r, proud * 0.55], [r - 0.55, proud], [0, proud]],
            colour=colour,
            **(dict(metal=True) if metal else {}),
        )
    ] + [dict(box=[0.8, 2.6, 2], at=[0, 0, proud - 0.9], turn=a, cut=True) for a in (45, 135)]


P.part(
    "screw_fader",
    "Screw of the fader plate",
    "screw",
    dict(dia=photo(5.4, "B05", "six screws", 0.15), h=photo(0.3, "B16B", "stands a little proud", 0.2)),
    look=dict(type="screw"),
    dims=dict(cross_w=photo(0.8, "B05", "arm of the cross", 0.2), cross_len=photo(2.6, "B05", "over both arms", 0.3)),
    profile=dict(
        kind="turned head with a cross",
        solids=crosshead(5.4, 0.3, "#161617"),
        c="photo",
        src="B05+B16B",
        tol=0.2,
        base="face of the fader plate",
    ),
    material="steel, black",
    colour="#161617",
    finish="satin black",
    refs=[("B05", "screws from above"), ("B16B", "screws at an angle"), ("TOP", "six places")],
    build=["Low countersunk head with a cross."],
    unknown=["thread"],
)
P.part(
    "screw_socket",
    "Screw beside an XLR or combo socket",
    "screw",
    dict(dia=photo(4.9, "B04", "six screws", 0.3), h=photo(1.0, "B04", "low round head", 0.4)),
    look=dict(type="screw"),
    dims=dict(cross_w=photo(0.8, "B04", "arm of the cross", 0.2), cross_len=photo(2.8, "B04", "over both arms", 0.4)),
    profile=dict(
        kind="turned head with a cross", solids=crosshead(4.9, 1.0, "#131314"), c="photo", src="B04", tol=0.3, base="rear wall"
    ),
    material="steel, black",
    colour="#131314",
    finish="satin black",
    refs=[("B04", "two screws beside each socket"), ("YREAR", "the same"), ("REAR_D", "sockets")],
    build=["Low round head with a cross."],
    unknown=["thread"],
)
P.part(
    "screw_bottom",
    "Screw hole of the underside",
    "screw",
    dict(dia=photo(6.6, "YBOT", "sixteen dark holes", 0.5), h=est(0.05, "sunk screw, drawn as a dark disc", 0.1)),
    look=dict(type="screw"),
    dims=dict(sunk=est(1.0, "the heads lie below the surface", 1)),
    profile=dict(
        kind="dark hole",
        solids=[dict(cyl=[6.6, 0.05], colour="#060607")],
        c="photo",
        src="YBOT",
        tol=0.5,
        base="underside of the pan",
    ),
    material="steel, black",
    colour="#060607",
    finish="dark hole",
    refs=[("YBOT", "sixteen holes"), ("YLEFT", "case")],
    build=["Cut a hole 6.6 mm wide and set a black screw 1 mm deep."],
    unknown=["head shape"],
)
P.part(
    "screw_silver",
    "Small bright screw of the underside",
    "screw",
    dict(dia=photo(5.8, "YBOT", "four screws", 0.5), h=est(0.6, "low head", 0.4)),
    look=dict(type="screw"),
    profile=dict(
        kind="turned head with a cross",
        solids=crosshead(5.8, 0.6, "#b9babc", True),
        c="photo",
        src="YBOT",
        tol=0.5,
        base="underside of the pan",
    ),
    material="steel",
    colour="#b9babc",
    finish="bright",
    refs=[("YBOT", "four screws near the rear"), ("YREAR", "rear")],
    build=["Low head with a cross."],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(
        w=photo(54.7, "YBOT", "six alike; 54.7 on the front and rear artwork too", 0.3),
        d=photo(40.5, "YBOT", "six alike", 0.5),
        h=FOOT,
        corner_r=photo(1.0, "YBOT", "small round corners", 0.6),
    ),
    look=dict(type="foot"),
    dims=dict(
        insert_dia=photo(7.5, "YBOT", "brass insert in the middle", 0.5),
        recess_dia=photo(14, "YBOT", "dark ring round the insert", 1),
    ),
    profile=dict(
        kind="block with an insert",
        solids=[
            dict(inset=[[0.4, 0], [0, 0.4], [0, 2.95]], w=54.7, d=40.5, r=1.0, colour="#0e0e0f"),
            dict(cyl=[14, 1.4], at=[0, 0, -0.1], cut=True),
            dict(rz=[[2.2, 0.9], [3.75, 0.9], [3.75, 1.6], [2.2, 1.6], [2.2, 0.9]], colour="#a98c4a", metal=True),
        ],
        c="photo",
        src="YBOT",
        tol=0.5,
        base="the desk",
    ),
    material="rubber (est)",
    colour="#0e0e0f",
    finish="matt",
    detail=["A brass threaded insert sits in a round hole in the middle, for a stand."],
    refs=[("YBOT", "six feet"), ("FRONT_D", "three feet from the front"), ("REAR_D", "three feet from the rear")],
    build=["Flat block with small round corners.", "Round hole with a brass ring."],
    unknown=["depth of the insert"],
)
P.part(
    "rating_label",
    "Rating label",
    "label",
    dict(
        w=photo(96.7, "YBOT", "x 246.2 to 342.9", 0.6), d=photo(46.7, "YBOT", "y 249.4 to 296.1", 0.6), h=est(0.1, "sticker", 0.1)
    ),
    look=dict(type="label"),
    material="film",
    colour="#1a1a1b",
    finish="satin, light print (leave our own text)",
    refs=[("YBOT", "middle of the underside"), ("YREAR", "same unit")],
    build=["Flat sticker."],
)
P.part(
    "sticker_round",
    "Round sticker",
    "label",
    dict(dia=photo(18.2, "YBOT", "round sticker", 0.6), h=est(0.1, "sticker", 0.1)),
    look=dict(type="label"),
    material="paper or film",
    colour="#c9c9c4",
    finish="satin",
    refs=[("YBOT", "right of the logo zone"), ("YREAR", "same unit")],
    build=["Flat round sticker."],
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
            est(300, "the printed ring is open for 48 degrees at the bottom and the pointer turns inside it", 12)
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
            collar_h=photo(rz[1][1] - rz[0][1], src, "upright edge of the collar", 0.2),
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
                        line[-2][0] - pointer[1],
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


SMALL = [[7.78, 1.5], [7.78, 3.65], [5.93, 5.1], [5.2, 20.0], [4.35, 20.7]]
knob(
    "knob_small",
    "Small rotary knob (effects, HI, MID, LOW, MAIN, BOOTH, CUE MIX, CUE VOL)",
    SMALL,
    12,
    0.9,
    0.35,
    (1.27, 0.8),
    "B16A+B17",
    [
        ("B16A", "three small knobs, close"),
        ("B17", "effect of the light on the grooves"),
        ("TOP", "plan with pointer"),
        ("DJ43", "side"),
    ],
    [
        "A thin collar floats 1.5 mm above the plate; the grip above it tapers a little and has 12 grooves.",
        "White pointer line from 0.8 mm beside the middle over the edge and down to the collar.",
    ],
)
knob(
    "encoder_perf",
    "Touch-sensitive performance knob (endless)",
    SMALL,
    12,
    0.9,
    0.35,
    None,
    "B20+B16A",
    [("B21", "four knobs in front of the display"), ("TOP", "plan"), ("B05", "from above"), ("DJ43", "side")],
    ["The same body as knob_small without a pointer; flat top.", "It feels when it is touched (manual)."],
    kind="encoder",
    style="endless",
    same_as="knob_small",
)
knob(
    "knob_gain",
    "GAIN knob",
    [[6.7, 1.6], [6.7, 3.65], [4.88, 5.25], [4.36, 16.6], [3.3, 17.26]],
    10,
    0.9,
    0.35,
    (1.27, 0.85),
    "B17",
    [("B17", "four gain knobs, close"), ("TOP", "plan"), ("B01", "from above")],
    ["A smaller sister of knob_small with 10 grooves."],
)
WIDE = [[9.8, 1.6], [9.8, 3.75], [7.95, 5.3], [7.5, 14.75], [6.6, 15.6]]
knob(
    "knob_filter",
    "FILTER knob",
    WIDE,
    16,
    1.0,
    0.4,
    (1.55, 2.6),
    "B16A",
    [("B16A", "FILTER knob, close"), ("DJ22", "FILTER knob, very close"), ("TOP", "plan")],
    ["Flat top, 16 grooves, white pointer from 2.6 mm beside the middle."],
)
DISH = [[6.0, 15.6], [5.2, 15.3], [3.5, 14.9]]
knob(
    "encoder_browse",
    "Push encoder knob with a dished top (BROWSE, LOOP, TEMPO)",
    WIDE,
    16,
    1.0,
    0.4,
    None,
    "B16A+B20",
    [("B20", "BROWSE knob, close"), ("B16A", "TEMPO knob"), ("B31", "LOOP knob"), ("TOP", "plan")],
    ["The same body as knob_filter without a pointer; the top is dished by about 0.7 mm."],
    kind="encoder",
    style="endless",
    press=True,
    dish=DISH,
    same_as="knob_filter",
)

# ---- 6. keys, pads, windows --------------------------------------------------------------------------------------------------------------
GAP = photo(0.45, "B05", "dark gap round the keys, 0.4 to 0.5", 0.1)


def key(
    id,
    name,
    w,
    d,
    h,
    r,
    src,
    light,
    refs,
    kind="button",
    type="button",
    style="rect",
    black=None,
    blackr=0.6,
    colour=MILK,
    travel=0.5,
    fillet=0.5,
    tol=0.2,
    material="frosted translucent plastic",
    finish="satin, milky white with the light off",
    detail=(),
    where="the whole key glows",
    **k,
):
    solids = [dict(inset=soft_key(h, fillet), w=w, d=d, r=r)] + (
        [dict(box=[black[0], black[1], 0.06], r=blackr, at=[0, 0, rnd(h - 0.02)], colour=BLACKTOP)] if black else []
    )
    P.part(
        id,
        name,
        kind,
        dict(
            w=photo(w, src, "plan", tol),
            d=photo(d, src, "plan", tol),
            h=photo(h, src, "top above the plate", 0.2),
            corner_r=photo(r, src, "corner seen from above", 0.2),
        ),
        look=dict(type=type, style=style, light=light, hole=dict(w=rnd(w + 0.9), d=rnd(d + 0.9))),
        dims=dict(
            opening_w=photo(w + 0.9, src, "key and gap", 0.2),
            opening_d=photo(d + 0.9, src, "key and gap", 0.2),
            opening_corner_r=est(r + 0.4, "follows the key", 0.3),
            top_edge_round=photo(fillet, src, "round top edge", 0.15),
            gap=GAP,
            **(
                dict(
                    black_w=photo(black[0], src, "black print on the top", 0.3),
                    black_d=photo(black[1], src, "black print on the top", 0.3),
                )
                if black
                else {}
            ),
            **k.pop("dims", {}),
        ),
        profile=dict(kind="rounded box", solids=solids, c="photo", src=src, tol=tol, base="face of the plate"),
        material=material,
        colour=colour,
        finish=finish,
        light=dict(lit=light, where=where),
        motion=dict(kind="press", axis="z", travel_mm=est(travel, "short stroke of a switch under the key", 0.3)),
        detail=list(detail),
        refs=refs,
        build=k.pop(
            "build",
            ["Rounded box with a round top edge.", "Cut the opening in the plate 0.45 mm wider on every side."]
            + (["Print the black field on the top; the milky rim and the letters let the light through."] if black else []),
        ),
        **k,
    )


key(
    "key_fx",
    "Long key (FX 1 to 4 behind, ON 1 to 4 in front of the faders)",
    23.3,
    8.4,
    2.8,
    1.25,
    "B05+B20",
    "#f5b81e bright, #9c6b3a dim",
    [("B20", "keys behind the display"), ("B05", "ON keys"), ("LIT", "both light levels"), ("TOP", "plan")],
)
key(
    "key_cue",
    "Mixer CUE key",
    23.3,
    8.4,
    2.8,
    1.25,
    "B16A+B05",
    "#22b9e8 bright, #3b6ea3 dim",
    [("B16A", "CUE key, close"), ("LIT", "both light levels"), ("TOP", "plan")],
    same_as="key_fx",
)
key(
    "key_mode",
    "Long key with a black top (FX SELECT, BACK, CAPTURE, EDIT, HOTCUE, LOOP, FREEZE, REMIX)",
    23.6,
    8.3,
    2.7,
    1.05,
    "B05+B31",
    "#2f8fe6 blue, #f5b81e or #ffffff",
    [("B31", "four keys, lit"), ("B05", "four keys, off"), ("LIT", "colours"), ("TOP", "plan")],
    style="framed",
    black=(21.4, 6.2),
    where="the rim and the letters glow",
)
key(
    "key_mode_tall",
    "Tall key with a black top (FLUX, DECK)",
    23.2,
    14.4,
    2.8,
    1.2,
    "B05+DJ30",
    "#2f8fe6 blue, #ff3b30 red, #f5b81e",
    [("B05", "both keys"), ("DJ30", "both keys, lit, at an angle"), ("LIT", "colours"), ("TOP", "plan")],
    style="framed",
    black=(21.3, 12.5),
    where="the rim and the letters glow",
)
key(
    "key_transport",
    "Transport key (SYNC, CUE, PLAY)",
    23.2,
    14.4,
    2.8,
    1.4,
    "B05+B06",
    "#1fd01a green, #2f7fd6 blue",
    [("B05", "three keys, off"), ("DJ30", "three keys, lit"), ("LIT", "colours"), ("TOP", "plan")],
)
key(
    "key_shift",
    "SHIFT key",
    23.2,
    14.4,
    2.8,
    1.4,
    "B05+B06",
    "#ffffff",
    [("B05", "milky key with a black field"), ("DJ30", "lit"), ("TOP", "plan")],
    black=(13.45, 7.8),
    blackr=0.3,
    same_as="key_transport",
)
key(
    "key_square",
    "Small square key (effect assign, FILTER on, S, Q)",
    8.4,
    8.45,
    2.7,
    1.3,
    "B17+B16A",
    "#f5b81e bright, #9c6b3a dim; S and Q #17b4e6",
    [("B17", "effect assign, S and Q keys"), ("B16A", "FILTER key"), ("LIT", "colours"), ("TOP", "plan")],
)
key(
    "key_mic",
    "MIC key (1, 2)",
    8.4,
    8.45,
    2.7,
    1.3,
    "B17",
    "#35e07a green",
    [("B17", "both keys lit green, close"), ("LIT", "off"), ("TOP", "plan")],
    style="framed",
    black=(6.5, 6.55),
    blackr=0.4,
    where="the rim and the figure glow",
    same_as="key_square",
)
key(
    "key_display",
    "Key beside the display",
    6.0,
    6.15,
    2.2,
    0.7,
    "B20+B091",
    "#f4eeea bright, #8f9fbf dim",
    [
        ("B091", "eight keys with their signs and the gap round them"),
        ("B20", "left column, signs very close"),
        ("B21", "keys at an angle"),
        ("DJ17", "keys, close"),
        ("TOP", "eight places"),
    ],
    colour="#1b1b1c",
    material="black plastic with a translucent sign",
    finish="satin black, fine matt grain",
    where="only the sign on the top glows",
    fillet=0.4,
    tol=0.2,
    dims=dict(
        sign_line_w=photo(0.5, "B20", "square frame", 0.08),
        sign_square=photo(3.55, "B20+B091", "outer edge of the square frame", 0.1),
        sign_gear_dia=photo(4.2, "B20", "over the teeth; hole 1.86, body 2.95, eight teeth 0.65 wide", 0.1),
        sign_triangle=photo(2.85, "B20", "upright side; 2.2 from side to tip", 0.1),
        sign_behind_middle=photo(0.35, "B20+B091", "the sign sits this much nearer to the rear edge of the key", 0.2),
    ),
    build=[
        "Rounded box with a round top edge.",
        "Cut the opening in the display panel 0.45 mm wider on every side; a fine light edge shows round it.",
        "Set the translucent sign flush into the top: gear, square frame, square frame, triangle to the left on the left column; two squares one over the other, square frame, square frame, triangle to the right on the right column.",
    ],
)
key(
    "pad",
    "Pad",
    24.5,
    24.3,
    2.8,
    1.5,
    "B06+B05",
    "#2f8fe6 and any colour",
    [("B06", "eight lit pads from above"), ("B31", "pads at an angle"), ("B05", "off"), ("TOP", "plan")],
    kind="pad",
    type="performance_pad",
    travel=0.6,
    material="translucent rubber (est)",
    finish="matt, milky white with the light off",
    where="the whole pad glows, brighter in the middle",
)
P.part(
    "key_round",
    "Round key beside GAIN (deck type)",
    "button",
    dict(dia=photo(8.5, "B17", "plan", 0.2), h=photo(3.0, "B17", "top above the plate", 0.2)),
    look=dict(type="button", style="round", light="#5fe08a green, #ff8a8a red"),
    dims=dict(
        opening_dia=photo(9.5, "B17", "dark gap round the key", 0.3), top_edge_round=photo(0.6, "B17", "round top edge", 0.15)
    ),
    profile=dict(
        kind="revolve",
        rz=[[0, -1], [4.25, -1]] + [[rnd(4.25 - i), z] for i, z in cap_edge(3.0, 0.6)] + [[0, 3.0]],
        c="photo",
        src="B17",
        tol=0.2,
        base="face of the plate",
    ),
    material="frosted translucent plastic",
    colour=MILK,
    finish="satin, milky white with the light off",
    light=dict(lit="#5fe08a green, #ff8a8a red, orange", where="the whole key glows round the printed sign"),
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "short stroke", 0.3)),
    detail=["The black round sign on its top is a logo of the maker: leave it blank or draw a plain ring."],
    refs=[("B17", "four keys, close"), ("TOP", "plan"), ("LIT", "lit")],
    build=["Turned button with a round top edge."],
)
P.part(
    "display",
    "Display, 4.3 inch",
    "display",
    dict(
        w=photo(95.4, "B20+B21+B25", "picture area on three photos", 0.4),
        d=photo(54.4, "B20+B21+B25", "picture area on three photos", 0.4),
        h=est(0.4, "thin sheet for the picture", 0.3),
    ),
    look=dict(type="display", style="lcd"),
    dims=dict(
        opening_w=photo(95.4, "B20", "clear window in the black print", 0.4),
        opening_d=photo(54.4, "B20", "clear window in the black print", 0.4),
        picture_below_surface=photo(1.5, "B21", "apparent depth under the clear panel", 0.4),
    ),
    material="LCD",
    colour="#1a2024",
    finish="behind the gloss panel",
    light=dict(where="picture area", note="show our own generic picture, never the maker's screen"),
    refs=[("B20", "display on"), ("B25", "display on"), ("DJ17", "close picture"), ("SCREEN", "size in words")],
    build=["Emissive picture 1.5 mm under the surface of the clear panel.", "Lay a clear window flush with the panel over it."],
    standard="lcd_4_3_480x272",
)
P.part(
    "display_window",
    "Clear part of the display panel over the picture",
    "lens",
    dict(w=photo(95.4, "B20", "as the picture", 0.4), d=photo(54.4, "B20", "as the picture", 0.4), h=PLATE),
    look=dict(type="lens"),
    profile=dict(
        kind="clear slab",
        solids=[dict(box=[95.4, 54.4, 1.2], colour="#20262a", alpha=0.12)],
        c="photo",
        src="B20",
        tol=0.4,
        base="underside of the panel",
    ),
    material="clear plastic or glass, one piece with plate_display",
    colour="#20262a",
    finish="high gloss, clear",
    refs=[("B20", "reflections"), ("B21", "at an angle")],
    build=["Clear slab, flush with the display panel (in truth one piece with it)."],
)
SX = lambda v: rnd(v - 116.05)
P.part(
    "strip_window",
    "Touch strip: gloss frame with 25 lights",
    "lens",
    dict(
        w=art(123.17, "outline", 0.15),
        d=art(21.44, "outline", 0.15),
        h=est(2.0, "depth is hidden", 1),
        corner_r=photo(1.4, "B06", "corner", 0.3),
    ),
    look=dict(type="led_meter", style="gloss window"),
    dims=dict(
        opening_w=photo(123.5, "B06", "dark line round the frame", 0.2),
        opening_d=photo(21.8, "B06", "dark line round the frame", 0.2),
        opening_corner_r=photo(1.6, "B06", "corner", 0.3),
        leds_below_window_top=est(0.02, "the lights shine through the gloss face", 0.1),
        led_w=photo(2.05, "B06", "lit window", 0.1),
        led_d=photo(1.1, "B06", "lit window", 0.1),
        led_pitch=photo(4.79, "B06", "25 lights", 0.02),
        led_count=photo(25, "B06", "counted", 0),
        tray_w=photo(118.4, "B06", "upper edge of the sunk tray, x 57.0 to 175.4", 0.15),
        tray_d=photo(14.7, "B06", "y 313.2 to 327.9", 0.15),
        tray_depth=photo(0.8, "B06", "floor under the face", 0.3),
        tray_wall_run=photo(0.95, "B06", "width of the slanted walls", 0.15),
    ),
    profile=dict(
        kind="slab with a sunk tray",
        solids=[
            dict(inset=[[0, 0], [0, 1.9], [0.1, 2.0]], w=123.17, d=21.44, r=1.4),
            dict(inset=[[0.95, 0], [0, 0.81]], w=118.4, d=14.7, r=0.8, at=[SX(116.2), rnd(320.55 - 318.35), 1.2], cut=True),
        ],
        c="photo",
        src="B06",
        tol=0.2,
        base="2 mm under the face of the plate",
    ),
    material="black gloss plastic",
    colour="#060607",
    finish="high gloss",
    light=dict(lit="#2f8fe6 blue, one #ff5a4d or #f5b81e for the play position", count=25),
    refs=[("B06", "strip and lights from above, close"), ("DJ30", "lit row at an angle"), ("TOP", "plan"), ("LIT", "lit row")],
    build=[
        "Gloss slab flush with the plate.",
        "Cut the tray with slanted walls.",
        "25 small lit windows in a row behind the tray.",
    ],
)
P.part(
    "touch_strip",
    "Touch strip surface",
    "strip",
    dict(
        w=photo(116.5, "B06", "floor of the tray, x 57.9 to 174.4", 0.2),
        d=photo(12.7, "B06", "y 314.3 to 327.0", 0.2),
        h=est(0.05, "skin on the floor of the tray", 0.05),
    ),
    look=dict(type="touch_strip"),
    dims=dict(below_plate=photo(0.8, "B06", "floor under the face of the plate", 0.3)),
    material="plastic",
    colour="#19191a",
    finish="fine grain, matt",
    refs=[("B06", "grain of the floor, close"), ("B05", "from above"), ("TOP", "plan")],
    build=["Flat matt skin with a fine grain on the floor of the tray."],
)
P.part(
    "loop_window",
    "LOOP square with a light ring",
    "lens",
    dict(
        w=photo(32.7, "B31+B05", "gloss insert", 0.2),
        d=photo(32.7, "B31+B05", "gloss insert", 0.2),
        h=est(2.0, "depth is hidden", 1),
        corner_r=photo(0.7, "B31", "corner", 0.3),
    ),
    look=dict(type="lamp", style="ring", light="#2f8fe6"),
    dims=dict(
        opening_w=photo(33.7, "B31", "opening in the plate", 0.2),
        opening_d=photo(33.45, "B31", "opening in the plate", 0.2),
        opening_corner_r=photo(0.9, "B31", "corner", 0.3),
        ring_r_in=photo(10.45, "B31", "light ring", 0.15),
        ring_r_out=photo(11.85, "B31", "light ring", 0.15),
        ring_below_face=photo(1.0, "B31", "seen under the gloss face", 0.7),
    ),
    profile=dict(
        kind="gloss insert with a ring",
        solids=[
            dict(inset=[[0, 0], [0, 1.9], [0.1, 2.0]], w=32.7, d=32.7, r=0.7),
            dict(rz=[[10.45, 1.99], [11.85, 1.99], [11.85, 2.02], [10.45, 2.02], [10.45, 1.99]], colour="#2f8fe6", glow=0.8),
        ],
        c="photo",
        src="B31+B05",
        tol=0.2,
        base="2 mm under the face of the plate",
    ),
    material="black gloss plastic",
    colour="#060607",
    finish="high gloss",
    light=dict(lit="#2f8fe6 blue", where="a ring round the LOOP knob; parts of it can be lit alone"),
    refs=[("B31", "square with the lit ring, close"), ("LIT", "both squares"), ("TOP", "plan"), ("B05", "off")],
    build=["Gloss square in the plate with a dark gap of 0.5 mm.", "A light ring shines through from about 1 mm below."],
    unknown=["number of lights in the ring"],
)
P.part(
    "meter_lens",
    "Channel level window",
    "lens",
    dict(
        w=photo(4.05, "B16A+B17", "four windows; the artwork draws them wider", 0.15),
        d=photo(71.9, "B01+B16A", "y 86.8 to 158.65", 0.3),
        h=est(1.0, "depth is hidden", 0.6),
        corner_r=photo(0.9, "B16A", "corner", 0.2),
    ),
    look=dict(type="led_meter", style="gloss window"),
    dims=dict(
        opening_w=photo(4.15, "B16A", "as the window", 0.15),
        opening_d=photo(72.0, "B16A", "as the window", 0.3),
        opening_corner_r=photo(0.95, "B16A", "corner", 0.2),
        leds_below_window_top=est(0.02, "drawn close under the face; in truth about 1.1 mm below it", 0.1),
        window_below_plate=photo(0.3, "B17", "the window lies a little deeper", 0.2),
        led_w=photo(1.55, "B16A", "lit field", 0.3),
        led_d=photo(5.3, "B16A", "lit field", 0.4),
        led_pitch=photo(6.49, "B16A+B01", "11 lights", 0.03),
        led_count=photo(11, "B16A", "counted", 0),
    ),
    profile=dict(
        kind="rounded window",
        inset=[[0, 0], [0, 0.95], [0.05, 1.0]],
        w=4.05,
        d=71.9,
        r=0.9,
        c="photo",
        src="B16A+B17",
        tol=0.2,
        base="1.3 mm under the plate",
    ),
    material="dark clear plastic",
    colour="#0a0b0d",
    finish="gloss",
    light=dict(lit="#2aa6e0 blue from below (7), #f08c28 orange (2), #ff3b30 red (2) on top", count=11),
    refs=[("B16A", "lit window, close"), ("B17", "upper ends"), ("B01", "four windows, off"), ("LIT", "lit")],
    build=["Dark window 0.3 mm under the plate.", "11 lit fields behind it."],
)
P.part(
    "meter_main",
    "Main level window",
    "lens",
    dict(
        w=photo(4.2, "B17", "two windows", 0.15),
        d=photo(37.9, "B17", "y 20.4 to 58.3", 0.2),
        h=est(1.0, "depth is hidden", 0.6),
        corner_r=photo(0.9, "B17", "corner", 0.2),
    ),
    look=dict(type="led_meter", style="gloss window"),
    dims=dict(
        opening_w=photo(4.3, "B17", "as the window", 0.15),
        opening_d=photo(38.0, "B17", "as the window", 0.2),
        opening_corner_r=photo(0.95, "B17", "corner", 0.2),
        leds_below_window_top=est(0.02, "drawn close under the face; in truth about 0.5 mm below it", 0.1),
        window_below_plate=photo(0.3, "B17", "the window lies a little deeper", 0.2),
        led_w=photo(1.55, "B17", "lit field", 0.3),
        led_d=photo(3.1, "B17", "lit field", 0.3),
        led_pitch=photo(5.57, "B17", "seven lights", 0.05),
        led_count=photo(7, "B17", "counted", 0),
    ),
    profile=dict(
        kind="rounded window",
        inset=[[0, 0], [0, 0.95], [0.05, 1.0]],
        w=4.2,
        d=37.9,
        r=0.9,
        c="photo",
        src="B17",
        tol=0.2,
        base="1.3 mm under the plate",
    ),
    material="dark clear plastic",
    colour="#0a0b0d",
    finish="gloss",
    light=dict(lit="#2aa6e0 blue from below, #f08c28 orange on top", count=7),
    refs=[("B17", "both windows, close"), ("LIT", "lit"), ("TOP", "plan")],
    build=["Dark window 0.3 mm under the plate.", "Seven lit fields behind it."],
    same_as="meter_lens",
)


# ---- 7. faders ---------------------------------------------------------------------------------------------------------------------------
def fader(low, top, L=19.7, th=5.3, tb=8.8, r=1.45, lw=1.27):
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
    stem = [dict(box=[1.2, 5.0, rnd(low + 6)], at=[0, 0, -5], colour="#8f7a45", metal=True)]
    return (
        stem
        + [dict(pts=pts, d=L, turn=90, round=0.45), dict(box=[L - 0.3, lw, 0.05], at=[0, 0, rnd(top - 0.02)], colour="#ecebe8")]
        + ends
    )


def cap(id, name, low, top, src, travel, refs, cross=False, **k):
    P.part(
        id,
        name,
        "fader_cap",
        dict(
            cap=dict(
                w=photo(19.7, src, "length, across the slot", 0.2),
                d=photo(8.8, src, "thickness at the foot, along the slot", 0.3),
                h=photo(top, src, "top above the plate", 0.2),
                color="#1b1b1c",
                line=True,
                line_color="#ecebe8",
            )
        ),
        look=dict(type="crossfader" if cross else "channel_fader"),
        dims=dict(
            thickness_top=photo(5.3, src, "just under the round edge", 0.4),
            underside=photo(low, src, "gap between cap and plate", 0.3),
            top_edge_round=photo(1.45, src, "long edges of the top", 0.3),
            corner_round=photo(0.45, src, "other edges", 0.2),
            line_width=photo(1.27, src, "white line over the top and down both ends", 0.04),
        ),
        profile=dict(
            kind="tapered bar",
            solids=fader(low, top),
            c="photo",
            src=src,
            tol=0.3,
            base="face of the plate; x = length, y = along the slot",
        ),
        material="plastic",
        colour="#1b1b1c",
        finish="matt black, white line",
        detail=[
            "The white line runs along the middle of the top and down both ends.",
            "All 13 caps of the unit are the same moulding; only the height differs a little.",
        ],
        motion=dict(kind="slide", axis="x" if cross else "y", travel_mm=travel),
        refs=refs,
        build=[
            "Pull the tapered section along the length and round the edges.",
            "White line over the top and down both ends.",
            "Thin metal stem into the slot.",
        ],
        unknown=["stem under the cap"],
        **k,
    )


cap(
    "fader_cap",
    "Channel fader cap (mixer)",
    1.2,
    15.8,
    "B16B+B16C",
    photo(45.4, "B05", "first to last bar of the scale", 0.2),
    [("B16B", "caps at an angle"), ("B05", "cap from above"), ("B16C", "the same cap, very close"), ("TOP", "plan")],
)
cap(
    "volume_cap",
    "Volume fader cap (deck)",
    1.2,
    15.8,
    "B31+B05",
    photo(30.3, "B05", "first to last bar of the scale", 0.2),
    [("B31", "four caps at an angle"), ("B05", "four caps from above"), ("DJ30", "at an angle"), ("TOP", "plan")],
    same_as="fader_cap",
)
cap(
    "cross_cap",
    "Crossfader cap",
    0.9,
    16.0,
    "B16C",
    photo(42.4, "B16C+B05", "first to last bar of the scale", 0.2),
    [("B16C", "very close"), ("DJ10", "close"), ("TOP", "plan")],
    True,
    same_as="fader_cap",
)

# ---- 8. sockets and front ------------------------------------------------------------------------------------------------------------------
std = lambda v, id, how, tol=0.2: Num(v, "pub", "std:" + id, tol, how)
KY, NC3, NCJ, DIN, DCJ, USB, MINI = (
    "rca_jack_pcb_single_kycon_klpx",
    "xlr_male_pcb_neutrik_a",
    "combo_neutrik_ncj6fa",
    "din_5_pcb_lumberg_0105_05",
    "dc_jack_pcb_5_5x2_1",
    "usb_b_receptacle",
    "jack_3_5_plain_samesky_sj1_353",
)
NICKEL, HOLE = "#c9cacc", "#050506"
for id, name, c in (("rca_red", "RCA socket, red (right)", "#c4202a"), ("rca_white", "RCA socket, white (left)", "#e8e8e4")):
    P.part(
        id,
        name,
        "socket",
        dict(
            dia=photo(8.3, "DJ27", "barrel; its front rim measures 8.0", 0.15),
            protrude=photo(7.4, "DJ27", "front rim in front of the wall", 0.5),
        ),
        look=dict(type="socket", style=id),
        dims=dict(
            recess_dia=photo(13.0, "DJ27", "opening in the wall", 0.15),
            hole_dia=std(3.3, KY, "bore of a usual socket"),
            front_edge_round=std(1.25, KY, "usual front edge", 0.3),
            insert_dia=std(5.8, KY, "flat front of the coloured insert", 0.6),
            pitch=drw(17.1, "REAR_D", "right to left socket: 17.35 on A and D, 17.05 on B, C and MAIN", 0.15),
        ),
        profile=dict(
            kind="turned",
            solids=[
                dict(rz=[[1.65, 1], [3.3, 1], [3.3, 7.0], [1.65, 7.0], [1.65, 1]], colour=c),
                dict(
                    rz=[[3.3, -3], [4.15, -3], [4.15, 6.4], [4.0, 7.1], [3.7, 7.4], [3.3, 7.4], [3.3, -3]],
                    colour=NICKEL,
                    metal=True,
                ),
                dict(cyl=[3.3, 1], at=[0, 0, 0], colour=HOLE),
                dict(cyl=[13.2, 0.5], at=[0, 0, -3.2], colour="#101011"),
                dict(rz=[[4.2, -2.9], [5.6, -2.9], [5.6, -2.3], [4.2, -2.3], [4.2, -2.9]], colour="#1b1b1c"),
            ],
            c="photo",
            src="DJ27",
            tol=0.4,
            base="face of the rear wall",
        ),
        material="nickel-plated barrel, coloured plastic insert",
        colour=c,
        finish="bright nickel",
        detail=[
            "It stands in a round opening of the wall; the body behind it is black.",
            "The MAIN pair sits about 1 mm deeper (6.3 mm in front of the wall).",
        ],
        refs=[("DJ27", "eight sockets, close"), ("B04", "MAIN pair"), ("REAR_D", "ten places")],
        build=["Black base inside the opening, metal barrel, coloured insert with a hole."],
        standard="rca_jack_pcb_single_kycon_klpx",
        **(dict(same_as="rca_red") if id == "rca_white" else {}),
    )
PIN = lambda x, z: dict(cyl=[2.0, 8.4], at=[x, -z, -9.4], colour="#c8a24a", metal=True)
P.part(
    "xlr_male",
    "XLR socket, male",
    "socket",
    dict(dia=photo(21.9, "B04", "round front ring, 21.6 to 22.0", 0.3), protrude=photo(0.3, "B04", "nearly flush", 0.4)),
    look=dict(type="socket", style="xlr_male"),
    dims=dict(
        well_dia=photo(16.4, "B04", "dark well", 0.3),
        pin_dia=photo(2.0, "B04", "three pins", 0.3),
        pin_spacing=photo(8.0, "B04", "the two upper pins", 0.3),
        pin_low=photo(3.9, "B04", "the third pin below them", 0.3),
        key_w=photo(1.9, "B04", "square lug under the third pin", 0.3),
        well_depth=est(9.5, "usual depth down to the insulator", 2),
    ),
    profile=dict(
        kind="ring, well, pins",
        solids=[
            dict(rz=[[8.2, -10], [10.95, -10], [10.95, 0.0], [10.65, 0.3], [8.6, 0.3], [8.2, 0.0], [8.2, -10]], colour="#2a2b2c"),
            dict(cyl=[16.6, 0.5], at=[0, 0, -10], colour="#0b0b0c"),
            PIN(-4.0, 0.9),
            PIN(4.0, 0.9),
            PIN(0, -3.0),
            dict(box=[1.9, 1.9, 8.0], at=[0, 5.8, -9.4], colour="#b9b9b4", metal=True),
        ],
        c="photo",
        src="B04",
        tol=0.4,
        base="face of the rear wall",
    ),
    material="black plastic, gold-plated pins",
    colour="#2a2b2c",
    finish="satin",
    detail=[
        "Two pins above, one below, a square lug under it.",
        "Two black cross-head screws hold it, upper left and lower right as you look at the rear.",
    ],
    refs=[("B04", "both sockets, close"), ("REAR_D", "both places"), ("YREAR", "both sockets")],
    build=["Ring flush with the wall, dark well, three gold pins, square lug."],
    standard="xlr_male_pcb_neutrik_a",
    unknown=["maker of the socket"],
)
P.part(
    "jack_trs",
    "6.35 mm jack socket",
    "socket",
    dict(dia=photo(8.05, "DJ25+B04", "bright ring, outside", 0.2), protrude=photo(0.3, "DJ25", "flush with the wall", 0.4)),
    look=dict(type="socket", style="jack_6_35"),
    dims=dict(
        recess_dia=drw(11.25, "REAR_D", "opening in the wall", 0.2), hole_dia=photo(6.6, "DJ25", "inside of the ring", 0.3)
    ),
    profile=dict(
        kind="turned",
        solids=[
            dict(
                rz=[[3.3, -4], [4.03, -4], [4.03, 0.1], [3.8, 0.3], [3.5, 0.3], [3.3, 0.1], [3.3, -4]],
                colour="#cfd0d2",
                metal=True,
            ),
            dict(cyl=[6.7, 0.5], at=[0, 0, -4.3], colour=HOLE),
            dict(rz=[[4.05, -3], [5.7, -3], [5.7, -2], [4.05, -2], [4.05, -3]], colour="#101011"),
        ],
        c="photo",
        src="DJ25+B04",
        tol=0.3,
        base="face of the wall",
    ),
    material="metal ring in black plastic",
    colour="#cfd0d2",
    finish="satin metal",
    refs=[("DJ25", "headphone socket, close"), ("B04", "BOOTH and MIC 1"), ("REAR_D", "three places"), ("FRONT_D", "PHONES")],
    build=["Bright ring with a dark hole inside a round opening."],
    standard="jack_6_35_nut_neutrik_nmj2hc_s",
)
arm = lambda a: dict(
    box=[2.0, 5.6, 6],
    r=0.9,
    at=[rnd(2.6 * math.sin(math.radians(a))), rnd(-2.6 * math.cos(math.radians(a))), -4.2],
    turn=a,
    cut=True,
)
P.part(
    "combo_mic",
    "XLR and 6.35 mm combo socket (MIC 2)",
    "socket",
    dict(dia=photo(24.0, "B04", "round front", 0.5), protrude=photo(0.3, "B04", "nearly flush", 0.5)),
    look=dict(type="socket", style="combo"),
    dims=dict(
        insert_dia=photo(15.7, "B04", "round insert", 0.3),
        ring_dia=photo(20.0, "B04", "outside of the dark ring", 0.5),
        hole_dia=photo(6.4, "B04", "jack hole in the middle", 0.4),
        latch_w=drw(6.17, "REAR_D", "latch above the insert", 0.2),
        latch_h=drw(2.43, "REAR_D", "latch above the insert", 0.2),
    ),
    profile=dict(
        kind="turned with openings",
        solids=[
            dict(rz=[[9.9, -8], [12.3, -8], [12.3, -1.4], [12.0, 0.3], [10.6, 0.3], [9.9, -1.2], [9.9, -8]], colour="#1c1d1e"),
            dict(cyl=[20, 0.5], at=[0, 0, -8], colour="#070708"),
            dict(cyl=[15.7, 7.2], at=[0, 0, -7.6], colour="#2b2c2d"),
            dict(cyl=[6.4, 6], at=[0, 0, -4.2], cut=True),
            arm(90),
            arm(270),
            arm(180),
            dict(cyl=[6.3, 0.3], at=[0, 0, -4.3], colour=HOLE),
            dict(box=[2.6, 0.8, 0.3], at=[0, -9.4, -1.5], colour="#a9a9a6", metal=True),
        ],
        c="photo",
        src="B04",
        tol=0.5,
        base="face of the rear wall",
    ),
    material="black plastic",
    colour="#1c1d1e",
    finish="satin",
    detail=[
        "Jack hole in the middle with three XLR openings: left, right and below.",
        "Two black screws: upper left and lower right as you look at the rear.",
    ],
    refs=[("B04", "close enough to count the openings"), ("REAR_D", "place and latch"), ("YREAR", "rear")],
    build=["Round front with a dark ring and a round insert.", "Cut the jack hole and three openings."],
    standard="combo_neutrik_ncj6fa",
    unknown=["maker of the socket"],
)


def din_slots():
    return [
        dict(
            box=[1.0, 3.4, 5],
            r=0.45,
            at=[rnd(3.55 * math.sin(math.radians(a))), rnd(-3.55 * math.cos(math.radians(a))), -4.5],
            turn=rnd(180 + 0.69 * (a - 180), 1),
            cut=True,
        )
        for a in (90, 135, 180, 225, 270)
    ]


P.part(
    "din_midi",
    "MIDI socket, 5-pin DIN",
    "socket",
    dict(dia=photo(13.6, "DJ28", "outer edge of the dark ring", 0.2), protrude=est(0.1, "the socket lies behind the wall", 0.2)),
    look=dict(type="socket", style="din"),
    dims=dict(
        recess_dia=photo(17.3, "DJ28", "opening in the wall", 0.15),
        insert_dia=photo(11.9, "DJ28", "round insert; standard part 11.6", 0.3),
        key_w=photo(2.2, "DJ28", "notch at the top", 0.3),
        key_d=photo(2.6, "DJ28", "notch at the top", 0.3),
        pin_circle_dia=std(7.0, DIN, "five openings, 45 degrees apart; the photo agrees", 0.3),
        slot_len=photo(3.4, "DJ28", "each opening", 0.3),
        face_below_wall=photo(2.5, "DJ28", "the insert appears 1.1 mm higher than its opening, seen from above", 1),
    ),
    profile=dict(
        kind="turned with openings",
        solids=[
            dict(rz=[[6.8, -3], [8.9, -3], [8.9, -2.5], [6.8, -2.5], [6.8, -3]], colour="#1a1a1b"),
            dict(rz=[[6.8, -8], [7.2, -8], [7.2, -2.5], [6.8, -2.5], [6.8, -8]], colour="#0a0a0b"),
            dict(cyl=[14, 0.5], at=[0, 0, -8.4], colour=HOLE),
            dict(cyl=[11.9, 5.5], at=[0, 0, -8], colour="#262728"),
        ]
        + din_slots()
        + [dict(box=[2.2, 2.6, 5], at=[0, -5.2, -4.6], cut=True)],
        c="photo",
        src="DJ28",
        tol=0.4,
        base="face of the rear wall",
    ),
    material="black plastic, plated contacts",
    colour="#262728",
    finish="satin",
    refs=[("DJ28", "both sockets, close"), ("REAR_D", "both places"), ("B04", "rear")],
    build=[
        "Round opening in the wall, the socket lies about 2.5 mm behind it.",
        "Insert with five long openings and a notch at the top.",
    ],
    standard=DIN,
)
P.part(
    "usb_b",
    "USB socket, type B",
    "socket",
    dict(
        w=photo(12.0, "DJ28", "metal shell in its opening, x 50.2 to 62.2", 0.3),
        hgt=photo(11.7, "DJ28", "z 16.0 to 27.7", 0.3),
        protrude=photo(0.2, "DJ28", "nearly flush", 0.4),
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
                xy=[[-5.95, -5.8], [5.95, -5.8], [5.95, 5.8], [-5.95, 5.8]],
                holes=[[[-4.22, 3.9], [-4.22, -2.26], [-2.6, -3.88], [2.6, -3.88], [4.22, -2.26], [4.22, 3.9]]],
                h=9.2,
                at=[0, 0, -9],
                colour="#b9babc",
                metal=True,
            ),
            dict(box=[11.6, 11.4, 0.4], at=[0, 0, -9.2], colour="#c76a1a"),
            dict(box=[5.6, 3.18, 8.4], at=[0, -0.8, -8.9], colour="#e07a22"),
        ],
        c="pub",
        src="std:" + USB,
        tol=0.2,
        base="face of the rear wall",
    ),
    material="steel shell, orange plastic inside",
    colour="#b9babc",
    finish="plated",
    refs=[("DJ28", "socket with the orange inside, close"), ("REAR_D", "place"), ("B04", "rear")],
    build=["Metal shell flush with the wall, D-shaped hole, orange tongue."],
    standard=USB,
)
P.part(
    "dc_jack",
    "Power socket",
    "socket",
    dict(
        w=photo(8.9, "DJ28", "black block", 0.3),
        hgt=photo(11.1, "DJ28", "black block", 0.3),
        protrude=est(0.1, "just inside its opening", 0.3),
    ),
    look=dict(type="socket", style="dc"),
    dims=dict(
        bore_dia=photo(6.25, "DJ28", "round bore", 0.2),
        pin_dia=std(2.0, DCJ, "usual pin", 0.2),
        bore_above_middle=photo(0.85, "DJ28", "the bore sits above the middle of the block", 0.3),
    ),
    profile=dict(
        kind="block with a bore",
        solids=[
            dict(box=[8.9, 11.1, 9], at=[0, 0, -9]),
            dict(cyl=[6.25, 10], at=[0, -0.85, -8.2], cut=True),
            dict(cyl=[2.0, 7.4], at=[0, -0.85, -8.4], colour="#b9babc", metal=True),
        ],
        c="photo",
        src="DJ28",
        tol=0.3,
        base="face of the rear wall",
    ),
    material="black plastic",
    colour="#0f0f10",
    finish="satin",
    refs=[("DJ28", "block, bore and pin, close"), ("REAR_D", "place"), ("B04", "rear")],
    build=["Black block with a round bore and a metal pin."],
    standard=DCJ,
)
P.part(
    "power_button",
    "Power button",
    "switch",
    dict(
        dia=photo(11.75, "DJ28", "cap, 11.5 to 12", 0.3), protrude=photo(0.8, "DJ28", "in front of the wall when it is off", 0.5)
    ),
    look=dict(type="switch", style="push_round"),
    dims=dict(recess_dia=photo(17.4, "DJ28", "opening in the wall, 17 to 18", 0.5)),
    profile=dict(
        kind="turned",
        solids=[
            dict(rz=[[0, -5], [5.87, -5], [5.87, 0.3], [5.4, 0.8], [0, 0.8]], colour="#2a2a2b"),
            dict(rz=[[6.2, -3], [8.9, -3], [8.9, -2.6], [6.2, -2.6], [6.2, -3]], colour="#0c0c0d"),
        ],
        c="photo",
        src="DJ28",
        tol=0.4,
        base="face of the rear wall",
    ),
    material="plastic",
    colour="#2a2a2b",
    finish="satin black",
    motion=dict(kind="press", axis="y", travel_mm=est(3, "latching push switch", 1.5)),
    refs=[("DJ28", "button, close"), ("REAR_D", "place"), ("B04", "rear")],
    build=["Round cap in a round opening."],
)
P.part(
    "kensington",
    "Security slot",
    "socket",
    dict(
        w=photo(7.6, "DJ28", "slot, x 135 to 142.9 with its round edge", 0.4),
        hgt=photo(3.9, "DJ28", "z 19.1 to 23.2 with its round edge", 0.4),
        protrude=est(0.05, "opening in the wall", 0.1),
    ),
    look=dict(type="socket", style="kensington"),
    dims=dict(
        slot_w=std(7.0, "kensington_slot", "standard opening", 0.3), slot_h=std(3.0, "kensington_slot", "standard opening", 0.3)
    ),
    profile=dict(
        kind="dark opening",
        solids=[dict(box=[7.6, 3.9, 0.3], r=1.1, at=[0, 0, -2.5], colour="#030304")],
        c="photo",
        src="DJ28",
        tol=0.4,
        base="face of the rear wall",
    ),
    material="opening in the case",
    colour="#030304",
    finish="dark",
    refs=[("DJ28", "slot, close"), ("REAR_D", "slot and lock sign")],
    build=["Cut the slot with a small round edge."],
    standard="kensington_slot",
)


def knurl(n, r, z0, z1):
    return [
        dict(
            box=[0.35, 0.5, rnd(z1 - z0)],
            at=[rnd(r * math.sin(2 * math.pi * i / n)), rnd(-r * math.cos(2 * math.pi * i / n)), z0],
            turn=rnd(360 * i / n),
            cut=True,
        )
        for i in range(n)
    ]


P.part(
    "gnd_screw",
    "Ground screw",
    "terminal",
    dict(dia=photo(10.4, "DJ27", "knurled edge", 0.3), protrude=photo(3.6, "DJ27", "front face before the wall", 0.5)),
    look=dict(type="terminal", style="gnd"),
    dims=dict(front_dia=photo(9.57, "DJ27", "flat front", 0.15), knurls=est(36, "fine knurl, not counted", 12)),
    profile=dict(
        kind="turned with a knurl",
        solids=[dict(rz=[[0, 0], [2.5, 0], [2.5, 0.6], [5.0, 0.6], [5.2, 0.9], [5.2, 3.2], [4.78, 3.6], [0, 3.6]])]
        + knurl(36, 5.25, 0.9, 3.2),
        c="photo",
        src="DJ27",
        tol=0.3,
        base="face of the rear wall",
    ),
    material="steel, nickel plated",
    colour="#b5b6b8",
    finish="metal",
    refs=[("DJ27", "screw, close"), ("REAR_D", "place"), ("B04", "rear")],
    build=["Turned head with a knurled edge."],
    unknown=["thread"],
)


def slide(shift, w, h, dia, proud, colour, metal=False):
    return [
        dict(box=[w, h, 0.4], r=rnd(h / 2 - 0.05), at=[0, 0, -2.4], colour="#060607"),
        dict(
            rz=[[0, -2.2], [dia / 2, -2.2], [dia / 2, proud - 0.5], [dia / 2 - 0.5, proud], [0, proud]],
            at=[shift, 0, 0],
            colour=colour,
            **(dict(metal=True) if metal else {}),
        ),
    ]


P.part(
    "switch_lnph",
    "LINE / PHONO switch",
    "switch",
    dict(
        w=photo(12.1, "DJ27", "opening", 0.3),
        hgt=photo(6.6, "DJ27", "opening", 0.3),
        protrude=photo(0.8, "DJ27", "slider before the wall", 0.5),
    ),
    look=dict(type="switch", style="slide"),
    dims=dict(
        slider_dia=photo(4.93, "DJ27", "round slider", 0.1),
        slider_from_middle=photo(2.4, "DJ27", "toward LN in the photo; the other end is PH", 0.3),
    ),
    profile=dict(
        kind="opening with a round slider",
        solids=slide(-2.4, 12.0, 6.5, 4.93, 0.8, "#b9babc", True),
        c="photo",
        src="DJ27",
        tol=0.4,
        base="face of the rear wall",
    ),
    material="turned metal slider (est)",
    colour="#b9babc",
    finish="satin metal",
    motion=dict(kind="slide", axis="x", travel_mm=photo(4.8, "DJ27", "twice the distance from the middle", 0.5)),
    refs=[("DJ27", "four switches, close"), ("REAR_D", "four places"), ("B04", "rear")],
    build=["Pill-shaped opening with a round metal slider."],
)
P.part(
    "xf_switch",
    "Crossfader switch (left, THRU, right)",
    "switch",
    dict(
        w=photo(11.0, "DJ7+B03", "opening; the artwork draws 11.37", 0.4),
        hgt=photo(6.05, "DJ7+B03", "opening", 0.2),
        protrude=photo(1.1, "DJ7", "slider before the wall", 0.7),
    ),
    look=dict(type="switch", style="slide"),
    dims=dict(slider_dia=photo(5.0, "DJ7", "round slider", 0.2), step=photo(1.8, "DJ7", "left and right of the middle", 0.3)),
    profile=dict(
        kind="opening with a round slider",
        solids=slide(0, 10.9, 5.95, 5.0, 1.1, "#e4e4e2"),
        c="photo",
        src="DJ7+B03",
        tol=0.4,
        base="face of the front wall",
    ),
    material="plastic slider",
    colour="#e4e4e2",
    finish="white, satin",
    motion=dict(kind="slide", axis="x", positions=3, travel_mm=photo(3.6, "DJ7", "two steps of 1.8", 0.5)),
    refs=[("DJ7", "switches A and B, close"), ("FRONT_D", "four places"), ("B03", "whole front")],
    build=["Pill-shaped opening with a round white slider."],
)
P.part(
    "front_knob",
    "XF CURVE knob",
    "knob",
    dict(
        dia=drw(12.4, "FRONT_D", "knob", 0.2),
        protrude=photo(3.1, "DJ7", "before the wall", 0.8),
        top_dia=photo(10.5, "DJ7", "flat front, 10.1 to 10.8", 0.4),
    ),
    look=dict(type="knob", style="pointer", cap_color="#1c1c1d"),
    dims=dict(
        recess_dia=photo(14.9, "DJ7", "opening in the wall", 0.3),
        pointer_w=drw(1.2, "FRONT_D", "white line", 0.1),
        pointer_len=drw(5.0, "FRONT_D", "white line on the front; 6.6 with the edge", 0.3),
    ),
    profile=dict(
        kind="turned",
        solids=[dict(rz=[[0, -5], [6.2, -5], [6.2, 0.9], [5.25, 3.1], [0, 3.1]])]
        + turned_strip([[6.2, 0.9], [5.25, 3.1], [0.2, 3.1]], 1.2)
        + [dict(rz=[[6.5, -3], [7.7, -3], [7.7, -2.6], [6.5, -2.6], [6.5, -3]], colour="#0c0c0d")],
        c="photo",
        src="DJ7+FRONT_D",
        tol=0.4,
        base="face of the front wall",
    ),
    material="plastic",
    colour="#1c1c1d",
    finish="matt black, white pointer",
    motion=dict(kind="rotate", axis="y", range_deg=est(300, "usual range", 20)),
    refs=[("DJ7", "knob, close"), ("FRONT_D", "place and pointer"), ("B03", "whole front")],
    build=["Low turned knob in a round opening, white line on its front."],
    unknown=["depth of the part inside the wall"],
)
P.part(
    "jack_mini",
    "3.5 mm headphone socket",
    "socket",
    dict(dia=std(6.0, MINI, "nose; about 6 on the photo", 0.3), protrude=est(0.1, "flush", 0.3)),
    look=dict(type="socket", style="jack_3_5"),
    dims=dict(
        recess_dia=photo(10.8, "DJ25", "opening in the wall", 0.2),
        ring_dia=photo(4.6, "DJ25", "bright ring round the hole, 4.4 to 4.9", 0.3),
        hole_dia=photo(3.6, "DJ25", "hole, 3.5 to 3.9", 0.2),
    ),
    profile=dict(
        kind="turned",
        solids=[
            dict(rz=[[2.35, -3], [3.0, -3], [3.0, 0.0], [2.9, 0.1], [2.35, 0.1], [2.35, -3]], colour="#1a1a1b"),
            dict(rz=[[1.8, -3], [2.35, -3], [2.35, 0.0], [1.8, 0.0], [1.8, -3]], colour="#cfd0d2", metal=True),
            dict(cyl=[3.7, 0.4], at=[0, 0, -3.3], colour=HOLE),
            dict(rz=[[3.0, -2.6], [5.5, -2.6], [5.5, -2.2], [3.0, -2.2], [3.0, -2.6]], colour="#101011"),
        ],
        c="photo",
        src="DJ25",
        tol=0.3,
        base="face of the front wall",
    ),
    material="metal ring in black plastic",
    colour="#1a1a1b",
    finish="satin",
    refs=[("DJ25", "socket, close"), ("FRONT_D", "place"), ("B03", "whole front")],
    build=["Black nose with a bright ring and a dark hole inside a round opening."],
    standard=MINI,
)


# ---- 9. places: case ------------------------------------------------------------------------------------------------------------------------
P.place("upper_shell", "case", W / 2, D / 2, est(0, "the outline counts from the desk", 0))
P.place("bottom_case", "bottom", W / 2, D / 2, est(0, "the outline counts from the desk", 0), parent="case")
for side, a in (("left", 1), ("right", -1)):
    e = lambda v: photo(v if a > 0 else 585 - v, "DJ30", "inner side of the end pieces, 2 mm behind the outer face", 0.8)
    P.place("end_frame", f"end_frame_{side}", e(2.0), art(188.0, "middle of the depth"), H, face=side, parent="case")
    P.place("end_panel", f"end_panel_{side}", e(2.0), art(188.0, "middle of the depth"), H, face=side, parent="case")
P.place(
    "inner_frame",
    "inner_frame",
    W / 2,
    photo(188.2, "B05", "between the two strips", 0.3),
    est(41.5, "the ribs end just under the level of the plates", 0.5),
    parent="case",
)
mid = lambda a, b, how, src="B01+B05": photo((a + b) / 2, src, how, 0.15)
for side, x0, x1 in (("left", 0.2, 189.35), ("right", 395.65, 584.8)):
    X = mid(x0, x1, f"edges at x {x0:g} and {x1:g}")
    P.place("plate_fx", f"plate_fx_{side}", X, mid(14.2, 59.75, "edges at y 14.2 and 59.75"), H - PLATE, parent="case")
    P.place(
        "plate_display",
        f"plate_display_{side}",
        X,
        mid(61.1, 139.3, "edges at y 61.1 and 139.3", "B20+B25"),
        H - PLATE,
        parent="case",
    )
    P.place("plate_deck", f"plate_deck_{side}", X, mid(140.5, 362.15, "edges at y 140.5 and 362.15"), H - PLATE, parent="case")
P.place(
    "plate_mixer",
    "plate_mixer",
    mid(190.5, 394.5, "edges at x 190.5 and 394.5"),
    mid(14.2, 240.15, "edges at y 14.2 and 240.15"),
    HM - PLATE,
    parent="case",
)
P.place(
    "plate_fader",
    "plate_fader",
    mid(190.5, 394.5, "edges at x 190.5 and 394.5"),
    mid(240.65, 362.15, "edges at y 240.65 and 362.15"),
    HM - PLATE,
    parent="case",
)
for i in range(1, 7):
    P.place("screw_fader", f"fader_plate_screw_{i}", T[f"m_screw{i}"].x, T[f"m_screw{i}"].y, HM, face="top", parent="plate_fader")
under = lambda x, y, tol=0.6: (
    photo(x, "YBOT", "middle, on the flattened photo of the underside", tol),
    photo(y, "YBOT", "middle", tol),
)
for r, y in (("rear", 58.75), ("front", 337.45)):
    for c, x in (("left", 47.55), ("middle", 292.75), ("right", 537.65)):
        P.place("foot", f"foot_{r}_{c}", *under(x, y, 0.4), 0, parent="bottom")
for i, q in enumerate(
    (
        (573.2, 13.4),
        (137.0, 14.4),
        (356.2, 24.2),
        (228.8, 24.1),
        (26.8, 29.9),
        (436.0, 30.1),
        (46.1, 33.6),
        (12.1, 187.6),
        (573.4, 188.7),
        (358.3, 204.3),
        (226.9, 204.1),
        (436.6, 204.5),
        (14.1, 366.6),
        (178.4, 367.2),
        (406.9, 367.7),
        (571.4, 368.0),
    )
):
    y = q[1]
    P.place(
        "screw_bottom", f"bottom_screw_{i + 1}", *under(*q), FOOT if 6.3 < y < 369.7 else FOOT, face="bottom", parent="bottom"
    )
for i, q in enumerate(((342.5, 18.4), (242.1, 18.2), (533.3, 22.8), (113.6, 30.2))):
    P.place("screw_silver", f"bottom_bright_screw_{i + 1}", *under(*q), FOOT, face="bottom", parent="bottom")
P.place("rating_label", "rating_label", *under(294.55, 272.75), FOOT, face="bottom", parent="bottom")
P.place("sticker_round", "sticker_round", *under(147.1, 203.0), FOOT, face="bottom", parent="bottom")

# ---- 10. places: decks -------------------------------------------------------------------------------------------------------------------------
KNX, KEX = (66.05, 99.05, 132.1, 165.05), (66.15, 99.2, 132.2, 165.25)  # columns of the knobs and of the keys, left deck
VOL_Y = dict(
    L=(221.0, 210.0, 217.5, 222.5), R=(219.0, 206.0, 222.5, 209.0)
)  # where the caps stand in the maker's press picture (FU)
at = lambda x, y, how="middle; mean of the same column and row on the artwork", tol=0.1, src="TOP": (
    drw(x, src, how, tol),
    drw(y, src, how, tol),
)
GLASS = H - 1.5 - 0.4
for s, n, dx, kx in (("deck_left", "L", 0.0, 27.1), ("deck_right", "R", DX, 557.8)):
    fx = ("DRY/WET", "parameter 1", "parameter 2", "parameter 3")
    for i in range(4):
        P.put("knob_small", f"{s}.fx_knob_{i + 1}", at(KNX[i] + dx, 29.92), s, f"Effect knob {i + 1} ({fx[i]})")
        P.put("key_fx", f"{s}.fx_key_{i + 1}", at(KEX[i] + dx, 48.97), s, f"Effect key {i + 1}")
        P.put("encoder_perf", f"{s}.perf_knob_{i + 1}", at(KNX[i] + dx, 154.0), s, f"Performance knob {i + 1}")
        P.put("key_fx", f"{s}.on_{i + 1}", at(KEX[i] + dx, 173.05), s, f"ON key {i + 1}", cap_text="ON")
        P.put(
            "volume_cap",
            f"{s}.volume_{i + 1}",
            (
                drw(KNX[i] + dx, "TOP", "slot", 0.1),
                photo(VOL_Y[n][i], "FU", "where the cap stands in the press picture; it moves", 2),
            ),
            s,
            f"Volume fader {i + 1}",
            slot=dict(x=rnd(KNX[i] + dx), y0=191.0, y1=228.1, w=3.1),
        )
        for r, y in ((1, 252.57), (2, 285.53)):
            P.put(
                "pad",
                f"{s}.pad_{i + 1 + 4 * (r - 1)}",
                at((66.2, 99.16, 132.15, 165.12)[i] + dx, y),
                s,
                f"Pad {i + 1 + 4 * (r - 1)}",
            )
        t = ("SHIFT", "SYNC", "CUE", "PLAY")[i]
        P.put(
            "key_shift" if i == 0 else "key_transport",
            f"{s}.{t.lower()}",
            at(KEX[i] + dx, 345.62),
            s,
            t,
            cap_text=t,
            light=("#ffffff", "#1fd01a", "#2f7fd6", "#1fd01a")[i],
        )
        for side, x in (("left", (53.99, 408.1)[n == "R"]), ("right", (177.12, 530.93)[n == "R"])):
            signs = dict(
                L=dict(left=("gear", "square", "square", "arrow left"), right=("two squares", "square", "square", "arrow right")),
                R=dict(left=("gear", "square", "square", "arrow left"), right=("two squares", "square", "square", "arrow right")),
            )[n][side][i]
            P.put(
                "key_display",
                f"{s}.display_{side}_{i + 1}",
                at(x, (77.95, 93.6, 109.25, 125.0)[i], tol=0.3),
                s,
                f"Display key {side} {i + 1} ({signs})",
                cap_icon=signs,
            )
    P.put("key_mode", f"{s}.fx_select", at(kx, 48.97), s, "FX SELECT", cap_text="FX SELECT", light="#f5b81e")
    P.put("key_mode", f"{s}.back", at(kx, 124.0), s, "BACK", cap_text="BACK", light="#f5b81e")
    P.put("encoder_browse", f"{s}.browse", at(kx - 0.1 if n == "L" else kx + 0.1, 95.45), s, "BROWSE", label="BROWSE")
    P.put(
        "display",
        f"{s}.display",
        (
            photo(115.5 + dx, "B20+B21+B25", "middle of the picture", 0.3),
            photo(101.25, "B20+B21+B25", "middle of the picture", 0.3),
        ),
        s,
        "Display",
        z_base=GLASS,
    )
    P.place(
        "display_window",
        f"{s}.display_window",
        photo(115.5 + dx, "B20", "as the picture", 0.3),
        photo(101.25, "B20", "as the picture", 0.3),
        H - PLATE,
        parent=f"plate_display_{s[5:]}",
    )
    for k, y, c in (
        ("capture", 154.0, "#f5b81e"),
        ("edit", 173.05, "#f5b81e"),
        ("hotcue", 244.52, "#2f8fe6"),
        ("loop_mode", 260.62, "#2f8fe6"),
        ("freeze", 277.46, "#2f8fe6"),
        ("remix", 293.57, "#ffffff"),
    ):
        P.put(
            "key_mode", f"{s}.{k}", at(kx, y), s, k.replace("_mode", "").upper(), cap_text=k.replace("_mode", "").upper(), light=c
        )
    P.put("key_mode_tall", f"{s}.flux", at(kx, 317.98), s, "FLUX", cap_text="FLUX", light="#ff3b30")
    P.put("key_mode_tall", f"{s}.deck", at(kx, 345.67), s, "DECK", cap_text="DECK", light="#2f8fe6")
    lx = 27.08 if n == "L" else 557.9
    P.put("loop_window", f"{s}.loop_light", at(lx, 209.25), s, "Light ring of the LOOP knob", z_base=H - 2.0)
    P.put("encoder_browse", f"{s}.loop", at(lx, 209.25), s, "LOOP")
    P.put(
        "strip_window",
        f"{s}.strip_window",
        at(116.05 + dx - (0.3 if n == "R" else 0), 318.35),
        s,
        "Lights of the touch strip",
        z_base=H - 2.0,
        leds=dict(
            count=1, pitch=1, y0=310.2, columns=[rnd(58.6 + dx + 4.79 * i) for i in range(25)], w=2.05, d=1.1, colors=["#2f8fe6"]
        ),
    )
    P.put(
        "touch_strip",
        f"{s}.touch_strip",
        (photo(116.15 + dx, "B06", "middle of the tray", 0.2), photo(320.65, "B06", "middle of the tray", 0.2)),
        s,
        "Touch strip",
        z_base=H - 0.8,
    )
# ---- 11. places: mixer -------------------------------------------------------------------------------------------------------------------------
COL = dict(C=214.35, A=253.37, B=331.46, D=370.47)
m = "mixer"
MZ = dict(z_base=HM)
FADER_Y = dict(C=263.5, A=300.5, B=274.0, D=291.0)
for c, x in COL.items():
    k = c.lower()
    P.put("knob_gain", f"mixer.gain_{k}", at(x, 29.88), m, f"GAIN, channel {c}", label="GAIN", **MZ)
    P.put("key_round", f"mixer.deck_type_{k}", at(x, 48.85), m, f"Deck type, channel {c}", **MZ)
    l, r = dict(C=(207.07, 221.85), A=(245.98, 260.93), B=(324.14, 338.91), D=(363.12, 377.94))[c]
    P.put("key_square", f"mixer.fx_left_{k}", at(l, 68.52), m, f"Effect unit 1 to channel {c}", cap_text="◄", **MZ)
    P.put("key_square", f"mixer.fx_right_{k}", at(r, 68.52), m, f"Effect unit 2 to channel {c}", cap_text="►", **MZ)
    for e, y in (("hi", 92.88), ("mid", 122.92), ("low", 152.84)):
        P.put("knob_small", f"mixer.{e}_{k}", at(x, y), m, f"{e.upper()}, channel {c}", label=e.upper(), **MZ)
    P.put("knob_filter", f"mixer.filter_{k}", at(x, 185.95), m, f"FILTER, channel {c}", label="FILTER", **MZ)
    P.put(
        "key_square",
        f"mixer.filter_on_{k}",
        at(dict(C=206.64, A=245.85, B=338.92, D=377.94)[c], 207.02),
        m,
        f"Filter on, channel {c}",
        **MZ,
    )
    P.put("key_cue", f"mixer.cue_{k}", at(x, 228.2), m, f"CUE, channel {c}", cap_text="CUE", light="#22b9e8", **MZ)
    mx = dict(C=199.35, A=238.45, B=346.45, D=385.55)[c]
    P.put(
        "meter_lens",
        f"mixer.level_{k}",
        (photo(mx, "B16A+B17+B01", "middle of the window", 0.15), photo(122.7, "B01+B16A", "middle of the window", 0.2)),
        m,
        f"Level, channel {c}",
        z_base=HM - 1.3,
        leds=dict(
            count=11,
            pitch=6.49,
            y0=90.25,
            columns=[mx],
            w=1.55,
            d=5.3,
            colors=["#ff3b30"] * 2 + ["#f08c28"] * 2 + ["#2aa6e0"] * 7,
        ),
    )
    P.put(
        "fader_cap",
        f"mixer.fader_{k}",
        (drw(x, "TOP", "slot", 0.1), photo(FADER_Y[c], "FU", "where the cap stands in the press picture; it moves", 2)),
        m,
        f"Channel fader {c}",
        label=c,
        slot=dict(x=x, y0=254.45, y1=306.2, w=3.0),
        **MZ,
    )
for k, y, n in (
    ("main", 29.62, "MAIN"),
    ("booth", 107.89, "BOOTH"),
    ("cue_mix", 171.17, "CUE MIX"),
    ("cue_vol", 201.02, "CUE VOL"),
):
    P.put("knob_small", f"mixer.{k}", at(292.42, y), m, n, label=n, **MZ)
P.put("encoder_browse", "mixer.tempo", at(292.42, 137.94), m, "TEMPO", label="TEMPO", **MZ)
for k, x, y, n, part, c in (
    ("mic_1", 285.11, 48.91, "1", "key_mic", "#35e07a"),
    ("mic_2", 299.89, 48.91, "2", "key_mic", "#35e07a"),
    ("snap", 285.11, 68.57, "S", "key_square", "#17b4e6"),
    ("quantize", 299.89, 68.57, "Q", "key_square", "#17b4e6"),
):
    P.put(
        part,
        f"mixer.{k}",
        at(x, y),
        m,
        dict(mic_1="MIC 1", mic_2="MIC 2", snap="S (snap)", quantize="Q (quantize)")[k],
        cap_text=n,
        light=c,
        **MZ,
    )
for k, x in (("left", 271.0), ("right", 313.5)):
    P.put(
        "meter_main",
        f"mixer.main_level_{k}",
        (photo(x, "B17", "middle of the window", 0.1), photo(39.35, "B17", "middle of the window", 0.1)),
        m,
        f"Main level {k}",
        z_base=HM - 1.3,
        leds=dict(count=7, pitch=5.57, y0=23.0, columns=[x], w=1.55, d=3.1, colors=["#f08c28"] + ["#2aa6e0"] * 6),
    )
P.put(
    "cross_cap",
    "mixer.crossfader",
    (photo(292.6, "B16C", "middle of the scale; it moves", 0.1), photo(335.7, "B16C", "middle of the slot", 0.1)),
    m,
    "Crossfader",
    orientation="horizontal",
    slot=dict(y=335.75, x0=268.6, x1=316.8, w=3.05),
    **MZ,
)
# ---- 12. places: rear and front ------------------------------------------------------------------------------------------------------------------
for k, (x, z) in RCA.items():
    n = dict(main="MAIN OUT", d="INPUT D", b="INPUT B", a="INPUT A", c="INPUT C")[k[:-2]]
    red = k.endswith("r")
    P.put(
        "rca_red" if red else "rca_white",
        f"rear.{k}",
        rear(x, z, "middle of the socket; the photos agree"),
        "rear",
        f'{n} {"right" if red else "left"}, RCA',
        face="rear",
        **(dict(face_y=1.1) if n == "MAIN OUT" else {}),
    )
P.put("xlr_male", "rear.xlr_r", rear(472.85, 23.9), "rear", "MAIN OUT right, XLR", face="rear", label="MAIN OUT")
P.put("xlr_male", "rear.xlr_l", rear(440.8, 23.9), "rear", "MAIN OUT left, XLR", face="rear")
P.put("jack_trs", "rear.booth_r", rear(413.05, 18.0), "rear", "BOOTH OUT right", face="rear", label="BOOTH OUT")
P.put("jack_trs", "rear.booth_l", rear(393.0, 18.0), "rear", "BOOTH OUT left", face="rear")
P.put("jack_trs", "rear.mic_1", rear(160.7, 18.0), "rear", "MIC 1", face="rear", label="1")
P.put("combo_mic", "rear.mic_2", rear(185.4, 26.45), "rear", "MIC 2, XLR and 6.35 mm", face="rear", label="2")
for k, x in LNPH.items():
    P.put("switch_lnph", f"rear.ln_ph_{k}", rear(x, 35.2), "rear", f"LINE / PHONO, input {k.upper()}", face="rear")
P.put("gnd_screw", "rear.gnd", rear(292.8, 19.15), "rear", "GND", face="rear", label="GND")
P.put("kensington", "rear.lock", rear(138.95, 21.15, src="DJ28", c=photo), "rear", "Security slot", face="rear")
P.put("din_midi", "rear.midi_in", rear(114.15, 21.35, src="DJ28", c=photo), "rear", "MIDI IN", face="rear", label="IN")
P.put("din_midi", "rear.midi_out", rear(84.4, 21.35, src="DJ28", c=photo), "rear", "MIDI OUT", face="rear", label="OUT")
P.put("usb_b", "rear.usb", rear(56.2, 21.85, src="DJ28", c=photo), "rear", "USB", face="rear", label="USB")
P.put("dc_jack", "rear.dc", rear(36.2, 21.7, src="DJ28", c=photo), "rear", "Power supply 15 V", face="rear", label="POWER")
P.put("power_button", "rear.power", rear(17.6, 21.6, src="DJ28", c=photo), "rear", "ON / OFF", face="rear", label="ON / OFF")
for i, (x, z) in enumerate(((482.9, 34.3), (463.0, 14.1), (451.1, 34.4), (431.4, 14.4), (195.8, 37.9), (175.8, 13.9))):
    P.place(
        "screw_socket",
        f"rear_screw_{i + 1}",
        photo(x, "B04", "middle of the head", 0.3),
        0,
        photo(z, "B04", "middle of the head", 0.3),
        face="rear",
        parent="case",
    )
for k, x in XFS.items():
    P.put(
        "xf_switch",
        f"front.xf_{k}",
        (F[f"sw_{k.upper()}"].x, drw(21.0, "FRONT_D", "middle", 0.2)),
        "front",
        f"Crossfader side of channel {k.upper()}",
        face="front",
        label=k.upper(),
    )
P.put(
    "front_knob",
    "front.xf_curve",
    (drw(292.65, "FRONT_D", "middle", 0.15), drw(22.3, "FRONT_D", "middle", 0.2)),
    "front",
    "XF CURVE",
    face="front",
    label="XF CURVE",
)
P.put(
    "jack_mini",
    "front.phones_mini",
    (drw(513.0, "FRONT_D", "middle", 0.15), drw(18.4, "FRONT_D", "middle", 0.2)),
    "front",
    "PHONES 3.5 mm",
    face="front",
    label="MINI",
)
P.put(
    "jack_trs",
    "front.phones",
    (drw(543.0, "FRONT_D", "middle", 0.15), drw(22.1, "FRONT_D", "middle", 0.2)),
    "front",
    "PHONES 6.35 mm",
    face="front",
    label="PHONES",
)


# ---- 13. printing on the top ---------------------------------------------------------------------------------------------------------------------
def say(t, x0, y0, x1, y1, src="TOP", color=WHITE, **k):
    P.print(
        "printed_text",
        [rnd(x0), rnd(y0), rnd(x1), rnd(y1)],
        src,
        text=t,
        size_mm=rnd(abs(y1 - y0)),
        text_size=rnd(abs(y1 - y0) / 0.716),
        color=color,
        **k,
    )


def word(t, id, face="top", src="TOP", color=WHITE, dx=0.0, **k):
    r = WORDS[face][id]["rect"]
    say(t, r[0] + dx, r[1], r[2] + dx, r[3], src, color, **(dict(face=face) if face != "top" else {}), **k)


def middle(t, x, y0, y1, wide, src="TOP", color=WHITE, **k):
    say(t, x - wide / 2, y0, x + wide / 2, y1, src, color, **k)


def line(x0, y0, x1, y1, w, src="TOP", color=WHITE, **k):
    P.print(
        "printed_line",
        [
            rnd(min(x0, x1) - (w / 2 if x0 == x1 else 0)),
            rnd(min(y0, y1) - (w / 2 if y0 == y1 else 0)),
            rnd(max(x0, x1) + (w / 2 if x0 == x1 else 0)),
            rnd(max(y0, y1) + (w / 2 if y0 == y1 else 0)),
        ],
        src,
        points=[[rnd(x0), rnd(y0)], [rnd(x1), rnd(y1)]],
        color=color,
        line_mm=w,
        **k,
    )


def ring(x, y, outer, w, color, arcs, src="TOP", **k):
    r = outer / 2
    P.print(
        "printed_arc",
        [rnd(x - r), rnd(y - r), rnd(x + r), rnd(y + r)],
        src,
        centre=[rnd(x), rnd(y)],
        r_outer=rnd(r),
        w_centre=w,
        w_ends=w,
        color=color,
        arcs=arcs,
        note="ring round the knob; degrees from the rear edge, clockwise",
        **k,
    )


SPLIT, OPEN, FULL = [dict(a0=4.5, a1=156), dict(a0=-156, a1=-4.5)], [dict(a0=-156, a1=156)], [dict(a0=0, a1=360)]
KL, KT = 2.7, 2.8  # heights of the key tops
for n, dx, kx in (("l", 0.0, 27.1), ("r", DX, 557.8)):
    s = "deck_left" if n == "l" else "deck_right"
    for x in KNX:
        ring(x + dx, 29.92, 17.7, 0.5, ORANGE, SPLIT)
        ring(x + dx, 154.0, 17.6, 0.5, WHITE, FULL)
    ring(kx, 95.45, 22.55, 0.5, WHITE, FULL)
    say("FX", kx - 3.3, 26.75, kx + 3.3, 32.75, color=ORANGE)
    say("BROWSE", kx - 6.95, 74.4, kx + 6.95, 77.6)
    for t, k, y, wide in (
        ("FX SELECT", "fx_select", 48.97, 15.95),
        ("BACK", "back", 124.0, 7.95),
        ("CAPTURE", "capture", 154.0, 13.75),
        ("EDIT", "edit", 173.05, 6.65),
        ("HOTCUE", "hotcue", 244.52, 11.9),
        ("LOOP", "loop_mode", 260.62, 7.9),
        ("FREEZE", "freeze", 277.46, 11.4),
        ("REMIX", "remix", 293.57, 9.55),
        ("FLUX", "flux", 317.98, 7.3),
        ("DECK", "deck", 345.67, 7.9),
    ):
        middle(t, kx, y - 1.45, y + 1.45, wide, color="#e6e9ea", on=f"{s}.{k}")
    for i, x in enumerate(KEX):
        middle("ON", x - 0.3 + dx, 171.6, 174.55, 3.95, color=INK, on=f"{s}.on_{i + 1}")
    for t, x0, x1, c in (
        ("SHIFT", 62.15, 70.75, "#e6e9ea"),
        ("SYNC", 95.57, 103.44, INK),
        ("CUE", 129.51, 135.5, INK),
        ("PLAY", 161.91, 169.1, INK),
    ):
        say(t, x0 + dx, 344.33, x1 + dx, 347.25, color=c, on=f"{s}.{t.lower()}")
    for t, x0, x1, y, a, b in (
        ("VOLUME", 110.3, 121.19, 184.12, 108.51, 122.96),
        ("PERFORMANCE", 105.51, 125.85, 233.84, 103.55, 127.84),
        ("TRANSPORT", 107.9, 123.7, 333.67, 106.0, 125.47),
    ):
        say(t, x0 + dx, y - 1.3, x1 + dx, y + 1.32)
        line(54.72 + dx, y, a + dx, y, 0.53, "B05")
        line(b + dx, y, 176.82 + dx, y, 0.53, "B05")
    for i, x in enumerate(KNX):  # scale of the volume faders
        x += dx
        for q in (-1, 1):
            P.print(
                "printed_lines",
                [rnd(min(x + q * 2.69, x + q * 11.6)), 193.97, rnd(max(x + q * 2.69, x + q * 11.6)), 224.25],
                "B05",
                points=[
                    [rnd(x + q * 11.6), 193.97, rnd(x + q * 2.3), 193.97],
                    [rnd(x + q * 11.6), 224.25, rnd(x + q * 2.3), 224.25],
                ],
                line_mm=0.79,
                color=WHITE,
                note="end bars of the scale",
            )
            P.print(
                "printed_lines",
                [rnd(min(x + q * 7.1, x + q * 11.6)), 197.68, rnd(max(x + q * 7.1, x + q * 11.6)), 220.48],
                "B05",
                points=[
                    [rnd(x + q * 7.1), y, rnd(x + q * 11.6), y]
                    for y in (197.68, 200.95, 204.17, 207.46, 210.68, 213.98, 217.18, 220.48)
                ],
                line_mm=0.39,
                color=WHITE,
                note="marks of the scale",
            )
            line(x + q * 2.69, 193.97, x + q * 2.69, 224.25, 0.38, "B05", note="line beside the slot")
    # dotted field round the key column: rows 1.1025 apart, every second row moved by half a step
    KEYS = [(154.0, 9.6), (173.05, 9.6), (244.52, 9.6), (260.62, 9.6), (277.46, 9.6), (293.57, 9.6)]
    pts = []
    for r in range(145):
        y = 144.45 + 1.1025 * r
        for c in range(r % 2, 31, 2):
            x = 10.45 + 1.1075 * c + (kx - 27.05)
            if any(abs(y - ky) < kd / 2 + 0.75 and abs(x - kx) < 13.2 for ky, kd in KEYS) or (
                abs(y - 209.25) < 17.6 and abs(x - kx) < 17.7
            ):
                continue
            pts.append([rnd(x), rnd(y)])
    P.print(
        "printed_dots",
        [rnd(10.1 + kx - 27.05), 144.1, rnd(44.0 + kx - 27.05), 303.55],
        "B05+B31+B06",
        points=pts,
        dot_mm=0.62,
        color=GREY,
        note="field of small grey dots round the keys CAPTURE to REMIX",
    )
# signs on the keys beside the displays, read on B20 (left column) and B091 (right column); they sit 0.35 behind the middle of the key
SIGN = "#8f9fbf"


def gear(r_tip=2.1, r_body=1.47, r_hole=0.93, w=0.65, n=8):
    out = []
    for i in range(n):
        a = 2 * math.pi * i / n
        b = math.asin(w / 2 / r_body)
        t = math.asin(w / 2 / r_tip)
        f = 2 * math.pi / n
        out += [(r_body, a - b), (r_tip, a - t), (r_tip, a + t), (r_body, a + b)] + [
            (r_body, a + b + (f - 2 * b) * j / 4) for j in range(1, 4)
        ]
    hole = [(r_hole, -2 * math.pi * i / 36) for i in range(37)]
    return [
        (r * math.cos(a), r * math.sin(a)) for r, a in out + [out[0]] + hole
    ]  # one line: round the outside, in to the hole and back round it


def frame(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def soft(x0, y0, x1, y1, r, n=4):
    return [
        (cx + r * math.cos(math.radians(a + 90 * i / n)), cy + r * math.sin(math.radians(a + 90 * i / n)))
        for cx, cy, a in ((x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180), (x1 - r, y0 + r, 270))
        for i in range(n + 1)
    ]


def sign(what, key, x, y, shapes, wide, tall, **k):
    P.print(
        "printed_icon",
        [rnd(x - wide / 2), rnd(y - tall / 2), rnd(x + wide / 2), rnd(y + tall / 2)],
        k.pop("src", "B20"),
        icon=what,
        outlines=[[[rnd(x + a, 3), rnd(y + b, 3)] for a, b in q] for q in shapes],
        color=k.pop("color", SIGN),
        on=key,
        **k,
    )


for s, dx in (("deck_left", 0.0), ("deck_right", DX)):
    for side, x in (("left", 53.99 if dx == 0 else 408.1), ("right", 177.12 if dx == 0 else 530.93)):
        y = [v - 0.35 for v in (77.95, 93.6, 109.25, 125.0)]
        x -= 0.1
        q = 1.525
        key_ = lambda i: f"{s}.display_{side}_{i}"
        if side == "left":
            sign("gear", key_(1), x, y[0], [gear()], 4.2, 4.2)
            sign("triangle to the left", key_(4), x, y[3], [[(-1.1, 0), (1.1, -1.42), (1.1, 1.42)]], 2.2, 2.85)
        else:
            sign(
                "two squares: the frame behind",
                key_(1),
                x,
                y[0],
                [[(-1.67, -1.71), (0.49, -1.71), (0.49, -0.6), (-0.6, -0.6), (-0.6, 0.45), (-1.67, 0.45)]],
                3.72,
                3.8,
                line_mm=0.38,
                src="B091",
            )
            sign(
                "two squares: the filled one in front",
                key_(1),
                x,
                y[0],
                [soft(-0.62, -0.62, 1.86, 1.9, 0.3)],
                3.72,
                3.8,
                src="B091",
            )
            sign("triangle to the right", key_(4), x, y[3], [[(1.1, 0), (-1.1, -1.42), (-1.1, 1.42)]], 2.2, 2.85, src="B091")
        for i in (2, 3):
            sign("square frame", key_(i), x, y[i - 1], [frame(-q, -q, q, q)], 3.55, 3.55, line_mm=0.5)
for c, (l, r) in dict(
    C=(207.07, 221.85), A=(245.98, 260.93), B=(324.14, 338.91), D=(363.12, 377.94)
).items():  # dark arrows on the effect assign keys
    sign(
        "triangle to the left",
        f"mixer.fx_left_{c.lower()}",
        l + 0.05,
        68.3,
        [[(-1.07, 0), (1.07, -1.45), (1.07, 1.45)]],
        2.15,
        2.9,
        src="B17",
        color=INK,
    )
    sign(
        "triangle to the right",
        f"mixer.fx_right_{c.lower()}",
        r + 0.05,
        68.3,
        [[(1.07, 0), (-1.07, -1.45), (-1.07, 1.45)]],
        2.15,
        2.9,
        src="B17",
        color=INK,
    )
for c, x in COL.items():
    k = c.lower()
    L = dict(C=(197.5, 201.0), A=(236.4, 240.2), B=(344.76, 348.26), D=(383.9, 387.4))[c]
    say(c, L[0], 26.8, L[1], 32.8, "B17")
    ring(x, 29.88, 15.65, 0.5, WHITE, SPLIT, "B17")
    middle("GAIN", x + 0.13, 39.36, 41.89, 6.25)
    middle("FX", x, 76.0, 78.57, 3.1)
    for e, y, wide in (("HI", 92.88, 2.75), ("MID", 122.92, 5.15), ("LOW", 152.84, 5.65)):
        ring(x, y, 17.73, 0.5, WHITE, SPLIT)
        middle(e, x + 0.05, y + 12.03, y + 14.6, wide)
        line(x - 5.9, y + 9.98, x - 4.05, y + 9.98, 0.5, note="minus sign")
        line(x + 4.45, y + 9.98, x + 5.6, y + 9.98, 0.5, note="plus sign")
        line(x + 5.0, y + 9.15, x + 5.0, y + 10.82, 0.5, note="plus sign")
    ring(x, 185.95, 21.83, 0.57, ORANGE, SPLIT, "B16A")
    say("LPF", x - 7.5, 197.08, x - 4.2, 198.81, color=ORANGE)
    say("HPF", x + 4.18, 197.08, x + 7.83, 198.81, color=ORANGE)
    f = dict(C=(215.93, 225.01), A=(254.92, 263.93), B=(321.02, 330.14), D=(360.04, 369.17))[c]
    say("FILTER", f[0], 205.7, f[1], 208.32, color=ORANGE)
    middle("CUE", x - 0.05 + (0 if c in "CBD" else 0.03), 226.62, 229.7, 5.9, color=INK, on=f"mixer.cue_{k}")
    middle(c, x + 0.15, 245.25, 247.8, 1.55)
    line(x - 11.25, 246.55, x - 2.3, 246.55, 0.55, "B05")
    line(x + 2.9, 246.55, x + 11.85, 246.55, 0.55, "B05")
    for q in (-1, 1):  # scale of the channel faders
        P.print(
            "printed_lines",
            [rnd(min(x + q * 2.3, x + q * 11.6)), 257.6, rnd(max(x + q * 2.3, x + q * 11.6)), 302.97],
            "B05",
            points=[[rnd(x + q * 11.6), 257.6, rnd(x + q * 2.3), 257.6], [rnd(x + q * 11.6), 302.97, rnd(x + q * 2.3), 302.97]],
            line_mm=0.79,
            color=WHITE,
            note="end bars of the scale",
        )
        P.print(
            "printed_lines",
            [rnd(min(x + q * 7.1, x + q * 11.6)), 260.95, rnd(max(x + q * 7.1, x + q * 11.6)), 299.85],
            "B05",
            points=[
                [rnd(x + q * 7.1), y, rnd(x + q * 11.6), y]
                for y in (260.95, 264.03, 267.31, 270.52, 273.82, 277.04, 280.33, 283.56, 286.85, 290.07, 293.35, 296.6, 299.85)
            ],
            line_mm=0.39,
            color=WHITE,
            note="marks of the scale",
        )
        line(x + q * 2.69, 257.6, x + q * 2.69, 302.97, 0.38, "B05", note="line beside the slot")
    x0 = dict(C=202.4, A=241.4, B=585 - 265.6 - 0.1, D=585 - 226.8 - 0.1)[c]  # dotted field round the deck type key
    pts = [[rnd(x0 + 1.1075 * i), rnd(44.2 + 1.1025 * r)] for r in range(9) for i in range(r % 2, 23, 2)]
    pts = [q for q in pts if math.hypot(q[0] - x, q[1] - 48.85) > 5.3]
    P.print(
        "printed_dots",
        [rnd(x0 - 0.35), 43.85, rnd(x0 + 24.75), 53.4],
        "B17",
        points=pts,
        dot_mm=0.62,
        color=GREY,
        note="field of small grey dots round the deck type key",
    )
for k, y, d, a in (
    ("main", 29.62, 17.61, OPEN),
    ("booth", 107.89, 17.61, OPEN),
    ("tempo", 137.94, 21.7, FULL),
    ("cue_mix", 171.17, 17.61, SPLIT),
    ("cue_vol", 201.02, 17.61, OPEN),
):
    ring(292.42, y, d, 0.5, TEAL, a)
for t, id in (("MAIN", "m_MAIN"), ("BOOTH", "m_BOOTH"), ("TEMPO", "m_TEMPO"), ("CUE MIX", "m_CUEMIX"), ("CUE VOL", "m_CUEVOL")):
    word(t, id, color=TEAL)
word("MIC", "m_MIC")
word("GLOBAL", "m_GLOBAL")
for t, k, x, c, wide in (
    ("1", "mic_1", 285.11, "#e6e9ea", 0.8),
    ("2", "mic_2", 299.95, "#e6e9ea", 1.45),
    ("S", "snap", 285.05, INK, 1.7),
    ("Q", "quantize", 300.0, INK, 1.95),
):
    y = 49.02 if t in "12" else 68.4
    middle(t, x, y - 1.45, y + 1.5, wide, color=c, on=f"mixer.{k}")
for x in (234.05, 350.95):
    line(x, 21.7, x, 232.7, 0.55, "B17+B01", note="line between two channels")
for x in (274.53, 310.5):
    for a, b in ((98.8, 151.9), (162.5, 214.7)):
        line(x, a, x, b, 0.55, color=TEAL, note="line beside the middle knobs")
XT = [rnd(292.6 + 2.6475 * i) for i in range(-8, 9)]  # scale of the crossfader
for q in (-1, 1):
    y = 335.7
    P.print(
        "printed_lines",
        [XT[0], rnd(min(y + q * 2.3, y + q * 11.6)), XT[-1], rnd(max(y + q * 2.3, y + q * 11.6))],
        "B16C+B05",
        points=[[x, rnd(y + q * 2.3), x, rnd(y + q * 11.6)] for x in (XT[0], XT[-1])],
        line_mm=0.81,
        color=WHITE,
        note="end bars of the scale",
    )
    P.print(
        "printed_lines",
        [XT[1], rnd(min(y + q * 2.71, y + q * 7.0)), XT[-2], rnd(max(y + q * 2.71, y + q * 7.0))],
        "B16C+B05",
        points=[[x, rnd(y + q * 2.71), x, rnd(y + q * (11.6 if i == 7 else 7.0))] for i, x in enumerate(XT[1:-1])],
        line_mm=0.37,
        color=WHITE,
        note="marks of the scale, the middle one is longer",
    )
    line(XT[0], y + q * 2.71, XT[-1], y + q * 2.71, 0.41, "B16C", note="line beside the slot")
say("◄", 258.8, 334.5, 261.6, 337.3, "B16C", color=GREY)
say("►", 323.2, 334.5, 326.0, 337.3, "B16C", color=GREY)
P.brand([6.4, 3.6, 95.6, 11.0], "TOP", "maker logo and product name")
P.brand([568.5, 3.6, 579.0, 11.25], "TOP", "maker logo")
for c, x in COL.items():
    P.brand([rnd(x - 3.7), 45.15, rnd(x + 3.7), 52.55], "B17", "round maker logo on the key", on=f"mixer.deck_type_{c.lower()}")
# ---- 14. printing on the front, the rear and the ends ---------------------------------------------------------------------------------------------------
fr_ = lambda t, id, color=WHITE: word(t, id, "front", "FRONT_D", color)
for t, id in (("C", "t_C"), ("A", "t_A"), ("XF CURVE", "t_XF"), ("B", "t_B"), ("D", "t_D"), ("PHONES", "t_PHONES")):
    fr_(t, id)
for c in "CABD":
    fr_("THRU", f"t_thru_{c}", "#8f9092")
    fr_("◄", f"a_l_{c}", "#8f9092")
    fr_("►", f"a_r_{c}", "#8f9092")
fr_("MINI", "t_MINI", "#8f9092")
for a, b in ((203.6, 264.15), (277.12, 308.24), (321.15, 381.58), (508.93, 549.47)):
    line(a, 32.2, b, 32.2, 0.3, "FRONT_D", face="front")
P.print(
    "printed_lines",
    [279.9, 20.6, 283.8, 22.7],
    "FRONT_D",
    face="front",
    points=[[279.9, 22.6], [281.0, 22.4], [281.85, 21.4], [282.7, 20.8], [283.8, 20.65]],
    line_mm=0.35,
    color=WHITE,
    note="sign for a smooth curve",
)
P.print(
    "printed_lines",
    [302.4, 20.6, 305.8, 22.7],
    "FRONT_D",
    face="front",
    points=[[302.45, 20.7], [302.45, 22.6], [305.75, 22.6], [305.75, 20.7]],
    line_mm=0.35,
    color=WHITE,
    note="sign for a sharp curve",
)
P.brand([7.3, 14.3, 172.6, 39.2], "FRONT_D", "software logo", face="front")
RT = dict(
    t_MAIN_OUT="MAIN OUT",
    t_mR="R",
    t_mL="L",
    t_xR="R",
    t_xL="L",
    t_BOOTH_OUT="BOOTH OUT",
    t_bR="R",
    t_bL="L",
    t_INPUT_DB="INPUT",
    t_LN_D="LN",
    t_PH_D="PH",
    t_LN_B="LN",
    t_PH_B="PH",
    t_dR="R",
    t_dL="L",
    t_D="D",
    t_iR="R",
    t_iL="L",
    t_B="B",
    t_GND="GND",
    t_INPUT_AC="INPUT",
    t_LN_A="LN",
    t_PH_A="PH",
    t_LN_C="LN",
    t_PH_C="PH",
    t_aR="R",
    t_aL="L",
    t_A="A",
    t_cR="R",
    t_cL="L",
    t_C="C",
    t_MIC="MIC",
    t_2="2",
    t_1="1",
    t_MIDI="MIDI",
    t_IN="IN",
    t_OUT="OUT",
    t_POWER="POWER",
    t_ONOFF="ON / OFF",
)
for id, t in RT.items():
    word(t, id, "rear", "REAR_D")
say("USB", 54.0, 39.05, 58.4, 41.65, "REAR_D", face="rear")
say("15V ⎓ 2.66A", 27.8, 34.0, 44.9, 36.5, "DJ28", face="rear")
for a, b in (
    (427.2, 468.6),
    (484.3, 525.94),
    (387.68, 394.65),
    (411.4, 418.31),
    (307.39, 337.91),
    (348.2, 378.0),
    (207.08, 237.79),
    (247.5, 278.4),
    (155.3, 173.8),
    (180.2, 198.5),
    (75.84, 95.87),
    (103.02, 123.11),
    (49.43, 52.93),
    (59.4, 62.27),
    (8.54, 21.14),
    (32.28, 44.87),
):
    line(a, 40.35, b, 40.35, 0.45, "REAR_D", face="rear")
P.print("printed_icon", [137.8, 26.8, 140.3, 30.0], "DJ28", face="rear", icon="padlock (draw a plain one)", color=WHITE)
P.print("printed_icon", [53.0, 34.0, 58.5, 36.2], "DJ28", face="rear", icon="USB trident (draw a plain one)", color=WHITE)
P.brand([539.5, 13.6, 575.5, 39.5], "REAR_D", "maker logo", face="rear")
for side, src in (("left", "YLEFT"), ("right", "YRIGHT")):
    P.brand([170.3, 11.4, 205.7, 35.4], src, "maker logo sunk into the end panel", face=side)

# ---- 15. words --------------------------------------------------------------------------------------------------------------------------------------
P.gaps = [
    "Inside pictures: looked for in the reviews, the auction and the shops; none found. Sheet thickness, posts and fixing of the plates are estimates.",
    "Service manual and exploded view: none is public for this unit; no spare part shop lists single pieces with sizes.",
    "Volume caps and display pictures in the maker's press picture seem to be put in by hand (they miss the solved camera by 1 to 3 mm), so caps and displays were measured on real photos only.",
    "www.audiotechnology.com has large press pictures of the whole top and rear behind a bot check: left alone, links kept in images.json.",
    "The number of lights in the LOOP ring was not found.",
    "The text on the rating label can be read only in part; use our own words.",
]
P.brief = dict(
    summary="Black four-channel controller without jog wheels: two decks, each with a colour display in a gloss panel, four touch knobs, four short faders, eight pads and a touch strip; a mixer between them whose fader plate is held by six visible screws.",
    start_from="The Traktor Kontrol S5 packet (same maker, same knobs, pads, display and touch strip) and the shared sockets.",
    new_shapes=[
        "Knobs with a thin floating collar and a grooved, slightly tapered grip.",
        "Milky keys with a black printed top and a light rim.",
        "Touch strip: gloss frame with a sunk tray and 25 lights.",
        "LOOP square with a light ring round the knob.",
        "End frames with a separate panel and slanted lower corners.",
        "Dotted print fields round the key columns.",
    ],
)
P.play = [
    "FX knobs 1 to 4 and the keys in front of them: effect amount and parameters; FX SELECT chooses the effects.",
    "BROWSE: turn to scroll, push to load; BACK returns.",
    "Display keys: four on each side of the display, their use changes with the page.",
    "Performance knobs (touch-sensitive) with ON keys and volume faders: remix slots, stems or effects of the deck.",
    "LOOP: turn for the length, push to set; the ring shows it.",
    "HOTCUE, LOOP, FREEZE, REMIX: what the eight pads do.",
    "Touch strip: search, scratch and pitch bend; its lights show the place in the track.",
    "FLUX: the track goes on silently; DECK: switches between deck A and C or B and D.",
    "SHIFT, SYNC, CUE, PLAY: transport of the deck.",
    "Mixer: GAIN, deck type key, effect assign keys, HI, MID, LOW, FILTER with its key, CUE and a fader for each channel; the order is C, A, B, D.",
    "Middle: MAIN level, MIC 1 and 2, S (snap), Q (quantize), BOOTH, TEMPO, CUE MIX, CUE VOL.",
    "Front: crossfader side of every channel (left, THRU, right), XF CURVE, headphones.",
    "Rear: LN / PH switches choose line or phono for every input.",
]
for key, path, note in (
    ("B01", "cam-01", "whole unit from above"),
    ("FU", "cam-fu", "whole unit from front right; caps and display pictures in it seem to be put in by hand"),
    ("B02", "cam-02", "whole unit from front left"),
    ("B03", "cam-03", "front"),
    ("B04", "cam-04", "rear"),
    ("DJ27", "cam-dj27", "inputs on the rear, close"),
    ("DJ28", "cam-dj28", "MIDI to power switch on the rear, close"),
    ("DJ7", "cam-dj7", "middle of the front, close"),
    ("B05", "cam-05", "left deck"),
    ("B16A", "cam-16a", "mixer knobs, close"),
    ("B16B", "cam-16b", "fader plate at an angle"),
    ("B17", "cam-17", "upper mixer, close"),
    ("B20", "cam-20", "left display, close"),
):
    if os.path.exists(f"{P.raw}/work/{path}.json"):
        P.camera_file(
            key, f"work/{path}.json", note=note + "; " + json.load(open(f"{P.raw}/work/{path}.json")).get("how", "")[-330:]
        )
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("LIT", "work/flat.json")
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
