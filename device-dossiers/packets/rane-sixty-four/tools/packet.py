"""RANE SIXTY-FOUR, 4 channel mixer (2013). The packet describes the later edition: DECK 1 to DECK 4, PHONES, a large maker logo in the middle of the front and on both ends.
Run:  /home/user/envs/measure/bin/python tools/packet.py      (needs the private folder raw/rane-sixty-four)
Places on the top come from the maker's vector drawing (manual p.42), checked on the maker's 2,974 x 3,650 px photo; sockets come from the rear drawing (manual p.7), checked on the 2,400 px rear photo.
Heights come from the maker's photos through solved cameras (0.06 to 0.30 mm on marks that were left out of the solving)."""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "rane-sixty-four"
RAW = os.environ.get("RAW", f"/home/user/raw/{ID}")
P = Packet(ID, raw=RAW, kit=KIT)

# ---- sources ---------------------------------------------------------------------------------------------------------------
MAN, DAT = "manual/sixtyfour_manual_dj.pdf", "manual/sixtyfourdata.pdf"
P.source("M42", MAN, page=42, title="Manual p.42: top view with the rear sockets from above, vector drawing", tag="drw", tol=0.15)
P.source("M7", MAN, page=7, title="Manual p.7: rear view, vector drawing", tag="drw", tol=0.3)
for k, f, n, t in (
    ("SPEC", MAN, 43, "Manual p.43: specifications"),
    ("SPEC4", DAT, 4, "Data sheet p.4: specifications"),
    ("M11", MAN, 11, "Manual p.11: what the sockets are"),
    ("M12", MAN, 12, "Manual p.12: source selectors"),
    ("M13", MAN, 13, "Manual p.13: deck channels, headphones"),
    ("M14", MAN, 14, "Manual p.14: software controls"),
    ("M15", MAN, 15, "Manual p.15: triggers and layers"),
    ("M16", MAN, 16, "Manual p.16: microphones, main mix"),
    ("M17", MAN, 17, "Manual p.17: FlexFX loop"),
    ("M19", MAN, 19, "Manual p.19: what the display shows"),
    ("M40", MAN, 40, "Manual p.40: the crossfader taken out"),
):
    P.source(k, f, page=n, title=t)
for k, f, t in (
    ("TOP", "datasheet_p1_top.png", "Data sheet p.1: maker photo from straight above, 2,974 x 3,650 px, 9.5 px per mm"),
    ("REAR", "datasheet_p1_rear.png", "Data sheet p.1: maker photo of the rear, 2,400 px, 7.4 px per mm"),
    ("ANGLE", "sera_rane-64-top-down-angle-xl.jpg", "Serato: maker photo from the front and above (first edition)"),
    ("FLAT", "sera_rane-64-top-down-flat-xl.jpg", "Serato: maker photo from straight above (first edition)"),
    (
        "LEFT",
        "bigcommerce_sixtyfour_right__01441.1774125273.jpg",
        "Maker photo from the front left: left end with slots, holes and logo",
    ),
    (
        "RIGHT",
        "bigcommerce_sixtyfour_left__83927.1774125273.jpg",
        "Maker photo from the front right: right end with slots, holes and logo",
    ),
    (
        "REARANGLE",
        "bigcommerce_sixtyfour_chassis_angled__00573.1774125273.jpg",
        "Maker photo from behind and the right: sockets from the side",
    ),
    ("FRONTM", "djworx_sixtyfour_centered.jpg", "Maker photo from the front and above, 2,048 px"),
    ("TEASER", "bonedo_Rane_Sixty_Four_1_Teaser.jpg", "bonedo review: real unit from the front left, 3,610 px"),
    ("FRONT", "bonedo_Rane_Sixty_Four_6_Frontal-2048x1204.jpg", "bonedo review: real unit, whole front wall"),
    ("BACK", "bonedo_Rane_Sixty_Four_7_Backpanel-2048x1205.jpg", "bonedo review: real unit, whole rear wall"),
    ("EQ", "bonedo_Rane_Sixty_Four_9_Equalizermatrix-2048x1205.jpg", "bonedo review: real unit from straight above, lights off"),
    (
        "SHAFT",
        "bonedo_Rane_Sixty_Four_16_Standardcap_Plastikstifte-2048x1205.jpg",
        "bonedo review: two knobs pulled off, shafts and nuts",
    ),
    ("CONT1", "bonedo_Rane_Sixty_Four_11_Line-Fadercurve-2048x1205.jpg", "bonedo review: fader contour lever close up"),
    ("CONT2", "bonedo_Rane_Sixty_Four_11a_CF-Kontur-2048x1205.jpg", "bonedo review: crossfader contour lever close up"),
    ("CAPS", "bonedo_Rane_Sixty_Four_32_Phones_mitCF_Curve-2048x1205.jpg", "bonedo review: fader caps and slots close up"),
    ("LOWKNOB", "bonedo_Rane_Sixty_Four_20_Filter-2048x1205.jpg", "bonedo review: knobs at a flat angle"),
    ("OLED", "bonedo_RAne_64_SDJ_MIDI_Clock-2048x1205.jpg", "bonedo review: lit display and keys in the dark"),
    ("OLED2", "bonedo_Rane_Sixty_Four_43_Effektparameter-2048x1205.jpg", "bonedo review: lit display with its bar"),
    ("DJ2", "djworx_Rane-sixty-four_2.jpg", "DJWORX review: display in its frame close up"),
    ("DJ3", "djworx_Rane-sixty-four_3.jpg", "DJWORX review: rear, half with mains inlet, main, booth and session sockets"),
    ("DJ4", "djworx_Rane-sixty-four_4.jpg", "DJWORX review: SOURCE knobs and lights close up"),
    ("DJ5", "djworx_Rane-sixty-four_5.jpg", "DJWORX review: rear, half with mic, analog, aux and loop sockets"),
    ("DJ8", "djworx_Rane-sixty-four_8.jpg", "DJWORX review: left strip, joystick and fader caps close up"),
    ("DJ9", "djworx_Rane-sixty-four_9.jpg", "DJWORX review: effect section close up"),
    ("DJ10", "djworx_Rane-sixty-four_10.jpg", "DJWORX review: mic section with lit meters close up"),
    ("DJ13", "djworx_Rane-sixty-four_13.jpg", "DJWORX review: headphone socket in the top panel close up"),
    ("DJ14", "djworx_Rane-sixty-four_14.jpg", "DJWORX review: contour lever, key and knob close up"),
    ("DJ15", "djworx_Rane-sixty-four_15.jpg", "DJWORX review: front right corner, bracket flange and gaps"),
    ("DJ17", "djworx_Rane-sixty-four_17.jpg", "DJWORX review: fader caps from the front"),
    ("DJ23", "djworx_Rane-sixty-four_23.jpg", "DJWORX review: in use from above, every key in its colour"),
    ("DJ26", "djworx_Rane-sixty-four_26.jpg", "DJWORX review: flat view over filter knobs and crossfader switches"),
    (
        "LEFTREAL",
        "long-mcquade_xl_eef15fc58d6d7dcda89feb448814a220.webp",
        "Long & McQuade: real unit, left end straight from the side",
    ),
    ("BOTTOM", "imageflux_b6b8e6a0d4c55c6155065667881fa936.jpg", "Second-hand unit from below"),
    ("FLANGE", "imageflux_f77cd639cec1da52de2813b2984ab1d7.jpg", "Second-hand unit: bracket flange in the front wall"),
    ("FRONTU", "imageflux_e35bc38dc138eb1c8918810201b16e1f.jpg", "Second-hand unit: front wall straight"),
):
    P.source(k, f, title=t)
for n, t in ((38, "top view"), (39, "side view")):
    P.source(
        f"S{n}",
        url=f"https://cdn.inmusicbrands.com/rane/pdf/sixtytwo_manual_dj.pdf",
        page=n,
        title=f"SIXTY-TWO manual p.{n}: {t}, vector drawing with the same knobs",
        kind="manual",
        tag="drw",
        tol=0.15,
    )
P.source(
    "M57",
    url="https://cdn.inmusicbrands.com/rane/pdf/ttm57mk2_manual.pdf",
    page=31,
    title="TTM57mkII manual p.31: side and front drawing with the same fader cap",
    kind="manual",
    tag="drw",
    tol=0.2,
)
P.source(
    "P22034-R",
    "bigcommerce_22034-R__41365.1693425965.webp",
    title="Spare part picture: carrier of the magnetic fader with its blade",
)
SHOP = json.load(open(f"{RAW}/work/spares.json"))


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


for n in SHOP:
    SP(n)
T, RR = P.drawing("work/top.json", "M42"), P.drawing("work/rear0.json", "M7")
d42 = lambda v, what="", tol=0.15: drw(v, "M42", what, tol)
r7 = lambda v, what="", tol=0.3: drw(v, "M7", what, tol)
top = lambda v, what="", tol=0.2: photo(v, "TOP", what, tol)
rear = lambda v, what="", tol=0.25: photo(v, "REAR", what, tol)
ang = lambda v, what="", tol=0.4: photo(v, "ANGLE", what, tol)
endp = lambda v, what="", tol=0.4: photo(v, "LEFT+RIGHT", what, tol)
R2 = lambda v: round(float(v), 3) + 0.0
RAWF = json.load(open(f"{RAW}/work/top.json"))["features"]
FEAT = {q["id"]: q for q in RAWF}

# ---- body ------------------------------------------------------------------------------------------------------------------
W, D = d42(299.72, "outline of the top panel; the drawing itself says 11.8 in"), d42(
    362.45, "outline of the top panel; published 14.3 in = 363.2 with the ground posts not counted"
)
FOOT = drw(
    6.35, "M7", "foot 1/4 in as in the side drawings of the sister units; the rear photo of this one gives 5.9 +- 0.6", 0.5
)
CASE = drw(79.375, "M7", "case 3 1/8 in high", 0.2)
Z0 = 6.35
ZC = Z0 + 79.375
ZS = ZC + 1.905
H = drw(87.88, "M7", "desk to the printed face: foot 6.35, case 79.38, steel 1.905 (0.075 in), film 0.25", 0.5)
Y0, Y1, YF, SHEET = 0.51, 361.19, 362.41, 1.219
CX, CY, CYC = 149.86, 181.225, 180.85
P.identity = dict(
    brand="RANE",
    model="SIXTY-FOUR",
    maker="Rane Corporation (now part of inMusic)",
    category="mixer",
    decks=0,
    mixer_channels=4,
    year_released=pub(2013, "SPEC", "manual and data sheet of 2013"),
    status="discontinued",
    naming='Show as "in the style of a 4-channel club mixer"; never as the maker\'s product.',
    colours=["black"],
    editions=[
        "First edition (Serato's pictures, DJ TechTools): PGM 1 to PGM 4 instead of DECK, HEADPHONES printed beside the front sockets, a small maker logo at the right end of the front wall, plain ends.",
        "Later edition (manual, data sheet, bonedo, DJWORX, the shops): DECK 3 / 1 and DECK 2 / 4, PHONES, a large maker logo in the middle of the front wall and on both ends. This packet is the later one; panels, places and sockets are the same on both.",
    ],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=top(0.5, "corner of the steel panel", 0.3),
    wall_y=dict(rear=Y0, front=Y1),
    published=dict(
        width_mm=pub(305, "SPEC", "12 in, rounded up by the maker; its drawing says 11.8 in = 299.72"),
        depth_mm=pub(364, "SPEC", "14.3 in"),
        height_mm=pub(102, "SPEC", "4 in, rounded"),
        weight_kg=pub(5.2, "SPEC", "11.3 lb"),
    ),
    measured=dict(
        case_width_mm=drw(299.72, "M7", "level with the panel; the rear photo gives 299.9", 0.3),
        case_depth_mm=photo(360.68, "REAR+LEFT+RIGHT", "rear wall y 0.51 to front wall y 361.19", 0.4),
        case_height_mm=CASE,
        case_top_above_desk_mm=drw(85.725, "M7", "underside of the top panel", 0.5),
        overall_height_mm=rear(105.2, "desk to the knob pointers", 0.5),
        depth_with_sockets_mm=pub(379.0, "M42", "the drawing lets the ground posts stand out 0.65 in = 16.5 mm behind the panel"),
        overhang=dict(
            rear=photo(0.51, "REAR", "panel over the rear wall", 0.3),
            front=endp(1.26, "panel over the front wall; the bracket flange fills it in the middle", 0.3),
            left=0,
            right=0,
        ),
    ),
    feet=dict(
        count=4,
        dia_mm=12.7,
        centres_mm=[[38.1, 38.1], [261.62, 38.1], [38.1, 324.35], [261.62, 324.35]],
        note="1 1/2 in from every side of the case",
    ),
    engine=dict(
        body_color="#1c1d1f",
        face_color="#1c1d1f",
        top_color="#4d4e52",
        legend_color="#e6e8e8",
        legend_dim_color="#9fa1a4",
        top_roughness=0.6,
        top_metalness=0.0,
    ),
    seams=[
        dict(
            x0=98.10,
            x1=99.26,
            y0=232.30,
            y1=362.45,
            what="joint left of the fader panel: rim of the panel, 0.4 mm gap, rim of the fader panel",
        ),
        dict(x0=228.04, x1=229.18, y0=232.30, y1=362.45, what="joint right of the fader panel"),
        dict(x0=98.10, x1=229.18, y0=232.30, y1=233.29, what="joint behind the fader panel"),
    ],
)
P.materials = [
    dict(
        part="printed films",
        material="plastic film, printed from behind (est)",
        finish="matt, fine sparkling grain; dark fields and words in white, grey, green, orange and red",
        color="#4d4e52",
        src="CONT1",
    ),
    dict(part="dark fields", material="print", finish="same surface, no step", color="#232021", src="M42"),
    dict(
        part="top panel, fader panel",
        material="0.075 in electro-galvanised steel, painted",
        finish="fine black texture paint; seen as a thin rim round the films and in the screw holes",
        color="#1b1b1d",
        src="DJ15",
    ),
    dict(
        part="chassis, front, bracket",
        material="0.048 in electro-galvanised steel, painted",
        finish="fine black texture paint, dull; white printing",
        color="#1c1d1f",
        src="DJ3",
    ),
]
P.specs = dict(
    power="100 to 240 V AC, 50/60 Hz, inlet with switch; 12 WATTS is printed on the real unit, 15 W in the manual",
    audio="32 bit floating point, 48 kHz",
    weight_kg=5.2,
    usb="two USB 2.0 ports, each 12 in / 10 out",
    software="Serato DJ",
    crossfader="magnetic, no contact",
)
P.io = [
    dict(panel="rear", what="MAIN OUT, XLR male", count=2),
    dict(panel="rear", what="BOOTH OUT, 1/4 in TRS", count=2),
    dict(panel="rear", what="SESSION OUT and IN, RCA", count=4),
    dict(panel="rear", what="S/PDIF SESSION OUT and IN, RCA", count=2),
    dict(panel="rear", what="AUX in, RCA", count=2),
    dict(panel="rear", what="ANALOG INPUTS 1 to 4, RCA", count=8),
    dict(panel="rear", what="phono ground posts", count=2),
    dict(panel="rear", what="PH / CD switches", count=4),
    dict(panel="rear", what="FLEXFX LOOP send and return, 1/4 in TS", count=4),
    dict(panel="rear", what="MIC INPUTS, XLR and 1/4 in combination", count=2),
    dict(panel="rear", what="phantom power switch and MIC / LINE switch", count=2),
    dict(panel="rear", what="USB type B", count=2),
    dict(panel="rear", what="power inlet with switch", count=1),
    dict(panel="front", what="PHONES 3.5 mm", count=1),
    dict(panel="front", what="PHONES 1/4 in", count=1),
    dict(panel="top", what="PHONES 1/4 in", count=1),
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


rel = lambda pts, cx, cy: [[R2(x - cx), R2(y - cy)] for x, y in pts]
box4 = lambda pts: [min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)]
CROSS = lambda s, w, z, h: [dict(box=[s, w, h], at=[0, 0, z - h], cut=True), dict(box=[w, s, h], at=[0, 0, z - h], cut=True)]

# places of the controls, by the shape numbers of the drawing
XL, XR, CH = 18.09, 281.63, {3: 114.00, 1: 147.01, 2: 180.03, 4: 213.05}
KEYS = {
    i: "key"
    for i in "F779 F780 F784 F785 F786 F787 F788 F808 F809 F796 F797 F798 F799 F800 F781 F782 F827 F828 F832 F833 F834 F835 F836 F837 F839 F840 F841 F829 F830 F838 F831 F876 F875 F853 F852 F868 F866 F807 F867".split()
}
PADS = "F791 F792 F793 F794 F795 F802 F803 F804 F805 F806 F812 F811".split()
LEDS = [f"F{i}" for i in range(908, 976)]
SCREW_AT = [
    (5.59, 81.28),
    (67.01, 108.48),
    (5.59, 195.58),
    (32.46, 162.12),
    (267.28, 162.12),
    (32.46, 26.57),
    (35.56, 6.30),
    (149.86, 6.30),
    (264.16, 6.30),
    (267.28, 26.57),
    (5.59, 309.87),
    (91.39, 315.11),
    (237.18, 315.11),
    (285.44, 315.11),
    (294.13, 309.87),
    (294.13, 195.58),
    (294.13, 81.28),
    (102.06, 203.09),
    (163.53, 203.09),
    (102.06, 226.56),
    (224.97, 203.09),
    (224.97, 226.56),
    (19.25, 305.45),
    (44.45, 355.16),
    (255.27, 355.16),
]
SCREW_FADER = [(104.34, 355.19), (222.96, 355.19), (131.55, 238.25), (196.19, 238.25)]
WINDOWS, FADERS, CONTOURS, XFADER = (
    "F877 F878 F879 F880".split(),
    {c: (x, 271.65) for c, x in CH.items()},
    {"fader": (67.01, 308.5), "cross": (263.85, 308.5)},
    (163.53, 335.17),
)
rect_of = lambda q, r: rrect(q["x0"], q["y0"], q["x1"], q["y1"], r)
ROUND = [q for q in RAWF if q["kind"] == "circle" and q["fill"] == "#0a0203" and 8 < q["w"] < 12 and q["id"] not in ("F1247",)]


def main_holes(film):
    """openings of the top panel (film=True: of its film)"""
    q = (
        [rect_of(FEAT[i], 1.48) for i in KEYS]
        + [rect_of(FEAT[i], 1.48) for i in PADS]
        + [circle(FEAT[i]["x"], FEAT[i]["y"], 4.06, 20) for i in LEDS]
        + [circle(r["x"], r["y"], r["w"], 28) for r in ROUND]
        + [circle(18.09, 339.19, 10.54, 28)]
    )
    q += [
        (
            rrect(x - 13.59, y - 1.905, x + 13.59, y + 1.905, 1.85)
            if film
            else rrect(x - 13.46, y - 1.778, x + 13.46, y + 1.778, 1.72)
        )
        for x, y in CONTOURS.values()
    ]
    q += [rect_of(FEAT[i], 0.3) for i in WINDOWS] + [rrect(43.77, 138.30, 90.25, 170.05, 2.17)]
    return q + [circle(x, y, 7.11 if film else 5.92, 24) for x, y in SCREW_AT]


def fader_holes(film):
    a, b = (1.842, 27.56) if film else (1.587, 27.305)
    q = [rrect(x - a, y - b, x + a, y + b, a - 0.05) for x, y in FADERS.values()]
    a, b = (26.16, 2.03) if film else (25.907, 1.778)
    return (
        q
        + [rrect(XFADER[0] - a, XFADER[1] - b, XFADER[0] + a, XFADER[1] + b, b - 0.05)]
        + [circle(x, y, 6.60 if film else 5.92, 24) for x, y in SCREW_FADER]
    )


def ushape(x0, y0, x1, y1, r, nx0, nx1, ny):
    """the top panel: a rounded rectangle with a square notch in the front edge"""
    return (
        arc(x1 - r, y0 + r, r, -90, 0, 4)
        + arc(x1 - r, y1 - r, r, 0, 90, 4)
        + [[nx1, y1], [nx1, ny], [nx0, ny], [nx0, y1]]
        + arc(x0 + r, y1 - r, r, 90, 180, 4)
        + arc(x0 + r, y0 + r, r, 180, 270, 4)
    )


# ---- case ------------------------------------------------------------------------------------------------------------------
SH = lambda n: pub(1.219, "P" + n, "0.048 in in the part name")
hw, zt, t, ro = 149.86, 79.375, SHEET, 1.9
U = (
    arc(-hw + ro, ro, ro, 180, 270, 6)
    + arc(hw - ro, ro, ro, 270, 360, 6)
    + [[hw, zt], [hw - t, zt]]
    + arc(hw - ro, ro, ro - t, 360, 270, 4)
    + arc(-hw + ro, ro, ro - t, 270, 180, 4)
    + [[-hw + t, zt], [-hw, zt]]
)
VENT = [[R2(a), R2(b)] for a, b in rrect(-12.7, -0.76, 12.7, 0.76, 0.755, 6)]
VENT_Y, VENT_Z = 269.76, [41.40 + 5.08 * i for i in range(6)]
END_HOLES = [(51.31, 15.24), (180.85, 64.78), (310.39, 15.24)]
FLOOR = [(x, 269.0) for x in (50.0, 58.0, 66.0, 74.0, 82.0, 90.0, 210.0, 218.0, 226.0, 234.0, 242.0, 250.0)]
low = lambda v, what="", tol=1.5: photo(v, "BOTTOM", what, tol)
P.part(
    "chassis",
    "Chassis: folded steel tray, bottom and both ends",
    "chassis",
    dict(
        w=drw(299.72, "M7", "level with the top panel; the rear photo gives 299.9", 0.3),
        d=photo(360.68, "REAR+LEFT+RIGHT", "outside of the rear wall to outside of the front plate", 0.4),
        h=CASE,
    ),
    dims=dict(
        sheet=SH("21519"),
        long_corner_r=rear(1.9, "outside of the two long folds seen from behind", 0.5),
        vent_w=endp(25.4, "slots with round ends, along the depth", 0.3),
        vent_h=endp(1.52, "height of a slot", 0.2),
        vent_count=endp(6, "in each end", 0),
        vent_pitch=endp(5.08, "upwards", 0.1),
        vent_first_z=endp(41.40, "middle of the lowest slot above the case bottom", 0.4),
        vent_y=endp(269.76, "middle of the slots from the rear edge of the panel", 0.4),
        thread_hole_dia=endp(3.6, "three threaded holes in each end, for rack ears or a bracket", 0.5),
        thread_hole_1_y=endp(51.31, "from the rear edge of the panel"),
        thread_hole_1_z=endp(15.24, "above the case bottom"),
        thread_hole_2_y=endp(180.85, "half way along the case"),
        thread_hole_2_z=endp(64.78, "above the case bottom"),
        thread_hole_3_y=endp(310.39, "from the rear edge of the panel"),
        thread_hole_3_z=endp(15.24, "above the case bottom"),
        floor_slot_count=low(12, "two groups of six in the bottom, near the front", 0),
        floor_slot_len=low(22, "along the depth", 2),
        floor_slot_w=est(2.0, "the picture from below is too coarse for it", 0.6),
        floor_slot_pitch=low(8.0, "across"),
    ),
    look=dict(type="chassis"),
    profile=dict(
        kind="solids",
        c="photo",
        src="LEFT+RIGHT+M7",
        tol=0.4,
        base="case bottom, 6.35 above the desk; x and y from the middle of the case (149.86, 180.85)",
        solids=[dict(pts=U, d=360.68)]
        + [dict(pts=VENT, d=8, turn=90, at=[s * 149.2, R2(VENT_Y - CYC), R2(z)], cut=True) for s in (-1, 1) for z in VENT_Z]
        + [
            dict(cyl=[3.6, 8], at=[s * 149.2 - 4, R2(y - CYC), z], axis=[1, 0, 0], cut=True)
            for s in (-1, 1)
            for y, z in END_HOLES
        ]
        + [dict(box=[2.0, 22, 6], r=0.95, at=[R2(x - CX), R2(y - CYC), -3], cut=True) for x, y in FLOOR],
    ),
    material="steel 1.22 mm, electro-galvanised, painted",
    colour="#1c1d1f",
    finish="fine black texture paint, dull",
    detail=[
        "One sheet folded to a tray: the two long lower edges are round folds; the rear wall (described as its own shape) belongs to the same sheet and is folded up between the ends.",
        "Six slots with round ends, one over the other, in each end, near the front.",
        "Three small threaded holes in each end with a bright metal rim: the paint stops at the thread.",
        "Two groups of six slots in the bottom under the fader panel.",
        "The ends stand level with the edge of the top panel: there is no overhang left and right.",
    ],
    refs=[
        ("LEFT", "left end: slots, threaded holes, logo"),
        ("RIGHT", "right end: the same"),
        ("LEFTREAL", "left end of a real unit straight from the side"),
        ("TEASER", "left end of a real unit, 3,610 px"),
        ("M7", "case height and width"),
        ("BOTTOM", "underside with feet, slots and labels"),
        ("P21519", "sheet 0.048 in in the part name"),
    ],
    build=[
        "Pull the U outline (bottom and two ends, sheet 1.22, fold radius 1.9 outside) along the depth of 360.68.",
        "Cut six slots and three holes through each end and twelve slots through the bottom.",
        "Set the rear wall between the ends, 0.3 mm joint left and right, its outside at y 0.51.",
        "Set the front plate between the ends at the front, its outside at y 361.19.",
    ],
    unknown=["screws and the exact slots of the bottom: seen on one coarse picture", "inside flanges that carry the top panel"],
)
P.place("chassis", "chassis", CX, CYC, FOOT, note="x and y are the middle of the case; z is the case bottom")

# rear wall: own x runs to the right as one looks at the wall from behind, own y down
RX, RZ = lambda x: 149.86 - x, lambda z: zt / 2 - z
RCAS = (
    [(x, z) for x in (154.711, 140.716, 122.707) for z in (60.367, 46.371)]
    + [(x, z) for x in (98.298, 84.302, 69.875, 55.88) for z in (27.686, 13.665)]
    + [(196.977, 14.554), (181.737, 14.554)]
)
JACKS = [
    ("booth.right", 242.697, 47.244),
    ("booth.left", 224.409, 47.244),
    ("loop.return_right", 164.211, 14.555),
    ("loop.return_left", 147.701, 14.555),
    ("loop.send_right", 131.191, 14.555),
    ("loop.send_left", 114.681, 14.555),
]
XLRS, COMBOS, POSTS = (
    [("main.right", 201.803, 53.137), ("main.left", 176.911, 53.137)],
    [("mic1.input", 32.893, 55.652), ("mic2.input", 32.893, 22.961)],
    [(69.93, 60.4), (98.36, 60.4)],
)
USBS, SLIDES, INLET = (
    [("usb.b", 245.24, 13.61), ("usb.a", 217.30, 13.61)],
    [
        ("input4.switch", 103.93, 44.65, 5.71),
        ("input2.switch", 87.93, 44.65, 5.71),
        ("input1.switch", 71.93, 44.65, 5.71),
        ("input3.switch", 56.05, 44.65, 5.71),
        ("mic1.phantom", 11.24, 44.64, 5.08),
        ("mic2.line", 11.24, 11.93, 5.08),
    ],
    (275.666, 19.939),
)
USBLED = [("usb.b_light", 235.26, 10.05), ("usb.a_light", 207.13, 9.97)]
wallbox = lambda x, z, w, h, r: rrect(RX(x) - w / 2, RZ(z) - h / 2, RX(x) + w / 2, RZ(z) + h / 2, r, 3)
REARH = (
    [circle(RX(x), RZ(z), 11.1, 28) for x, z in RCAS]
    + [circle(RX(x), RZ(z), 11.3, 28) for _, x, z in JACKS]
    + [circle(RX(x), RZ(z), 22.1, 40) for _, x, z in XLRS]
    + [circle(RX(x), RZ(z), 23.6, 40) for _, x, z in COMBOS]
    + [circle(RX(x), RZ(z), 5.0, 20) for x, z in POSTS]
)
REARH += (
    [wallbox(x, z, 12.70, 11.18, 0.5) for _, x, z in USBS]
    + [wallbox(x, z, w, 2.54, 0.4) for _, x, z, w in SLIDES]
    + [wallbox(*INLET, 36.6, 29.4, 1.0)]
    + [circle(RX(x), RZ(z), 2.80, 16) for _, x, z in USBLED]
)
P.part(
    "rear_wall",
    "Rear wall of the chassis (same sheet as the tray, folded up)",
    "panel",
    dict(w=rear(297.3, "dark joint about 1.2 mm from each side", 0.4), hgt=CASE, protrude=SH("21519")),
    dims=dict(
        rca_hole_dia=r7(11.1),
        jack_hole_dia=est(11.3, "thread 10.9 plus play, hidden by the nut", 0.4),
        xlr_hole_dia=r7(22.1),
        combo_hole_dia=est(23.6, "hidden behind the black ring of 24.1", 0.4),
        usb_hole_w=r7(12.70),
        usb_hole_h=r7(11.18),
        ph_cd_slot_w=r7(5.71),
        mic_slot_w=r7(5.08),
        slide_slot_h=r7(2.54),
        usb_light_hole_dia=r7(2.80),
        inlet_hole_w=est(36.6, "the frame of 39.8 covers it", 1.0),
        inlet_hole_h=est(29.4, "the frame of 32.7 covers it", 1.0),
        joint_w=rear(0.5, "dark joint to each end", 0.3),
    ),
    look=dict(type="plate"),
    profile=dict(
        kind="outline_xy",
        c="drw",
        src="M7",
        tol=0.3,
        base="inside of the wall, y 1.73; x to the right and y down as one looks at the wall from behind",
        xy=rrect(-148.65, -zt / 2, 148.65, zt / 2, 0.4, 2),
        holes=REARH,
    ),
    material="steel 1.22 mm, electro-galvanised, painted",
    colour="#1c1d1f",
    finish="fine black texture paint; white printing",
    detail=[
        "Folded up from the bottom, so its lower edge is a round fold and its two upright edges show as thin dark joints 1.2 mm from the sides.",
        "All words, lines and signs on it are white silk screen print.",
    ],
    refs=[
        ("REAR", "whole wall straight from behind"),
        ("M7", "places and sizes of all openings"),
        ("DJ3", "left half close up"),
        ("DJ5", "right half close up"),
        ("BACK", "whole wall of a real unit"),
    ],
    build=[
        "Flat plate with all openings.",
        "Its outside lies at y 0.51: half a millimetre in front of the rear edge of the top panel.",
        "Print the words, then set the sockets.",
    ],
    unknown=["the two holes behind the combo sockets and the inlet are hidden by their frames"],
)
P.place(
    "rear_wall",
    "rear_wall",
    CX,
    Y0 + SHEET,
    R2(Z0 + zt / 2),
    face="rear",
    note="x, y, z = middle of its inside; its outside is y 0.51",
)

# front plate and bracket flange: own x to the right and own y down as one looks at the front
fr = lambda v, what="", tol=0.3: photo(v, "LEFT+FRONTM", what, tol)
FX0, FX1, FZ0, FZ1 = 1.8, 298.1, 1.96, 79.2
FCX, FCZ = (FX0 + FX1) / 2, (FZ0 + FZ1) / 2
FX, FZ = lambda x: R2(x - FCX), lambda z: R2(FCZ - z)
notch = lambda x: [[FX(x - 0.6), FZ(FZ1)], [FX(x - 0.6), FZ(73.7)], [FX(x + 0.6), FZ(73.7)], [FX(x + 0.6), FZ(FZ1)]]
FRONTXY = [[FX(FX0), FZ(FZ1)]] + notch(95.0) + notch(233.4) + [[FX(FX1), FZ(FZ1)], [FX(FX1), FZ(FZ0)], [FX(FX0), FZ(FZ0)]]
P.part(
    "front_plate",
    "Front plate",
    "plate",
    dict(
        w=fr(296.3, "between the two ends, small dark gap left and right", 0.5),
        hgt=fr(77.2, "its lower edge lies 2 mm over the case bottom", 0.6),
        protrude=SH("21961"),
    ),
    dims=dict(
        notch_w=fr(1.2, "two dark slits beside the bracket flange", 0.4),
        notch_deep=fr(5.5, "from the upper edge", 0.8),
        notch_1_x=fr(95.0),
        notch_2_x=fr(233.4),
        mini_jack_hole_dia=fr(7.0, "hole round the 3.5 mm socket"),
        jack_hole_dia=est(9.8, "thread 9.5 plus play, hidden by the nut", 0.4),
    ),
    look=dict(type="plate"),
    profile=dict(
        kind="outline_xy",
        c="photo",
        src="LEFT+FRONTM",
        tol=0.4,
        base="back of the plate, y 359.97; x right and y down as one looks at the front",
        xy=FRONTXY,
        holes=[circle(FX(24.3), FZ(38.65), 7.0, 24), circle(FX(18.1), FZ(23.1), 9.8, 28)],
    ),
    material="steel 1.22 mm, electro-galvanised, painted",
    colour="#1c1d1f",
    finish="fine black texture paint; white printing",
    detail=[
        "Stands between the ends of the tray, its face 1.26 mm behind the front edge of the top panel.",
        "The flange of the fader bracket lies on it in the middle.",
    ],
    refs=[
        ("FRONTM", "whole front wall"),
        ("FRONTU", "whole front wall straight"),
        ("LEFT", "sockets and screws"),
        ("FRONT", "whole front wall of a real unit"),
        ("P21961", "sheet 0.048 in in the part name"),
    ],
    build=[
        "Flat plate with two slits at the upper edge.",
        "Two holes for the sockets at the left end.",
        "Its face lies at y 361.19.",
    ],
    unknown=["how it is fixed to the tray"],
)
P.place(
    "front_plate",
    "front_plate",
    FCX,
    Y1 - SHEET,
    R2(Z0 + FCZ),
    face="front",
    note="x, y, z = middle of its back; its face is y 361.19",
)
BX0, BX1, BZ0, BZ1 = 96.1, 233.5, 45.9, 79.3
P.part(
    "bracket_flange",
    "Flange of the fader bracket, on the front plate",
    "plate",
    dict(
        w=fr(137.4, "x 96.1 to 233.5", 0.4),
        hgt=fr(33.4, "from 45.9 above the case bottom up to the top panel", 0.4),
        protrude=SH("21960"),
    ),
    dims=dict(corner_r=fr(2.0, "two lower corners", 0.6), screw_1_x=fr(100.8), screw_2_x=fr(228.75), screw_above_desk=fr(57.7)),
    look=dict(type="plate"),
    profile=dict(
        kind="outline_xy",
        c="photo",
        src="LEFT+RIGHT+FRONTM",
        tol=0.4,
        base="back of the flange, on the face of the front plate",
        xy=[[-68.7, -16.7], [68.7, -16.7]] + arc(66.7, 14.7, 2, 0, 90, 5) + arc(-66.7, 14.7, 2, 90, 180, 5),
        holes=[circle(R2(100.8 - 164.8), 5.1 - 0.35, 5.92, 24), circle(R2(228.75 - 164.8), 5.1 - 0.35, 5.92, 24)],
    ),
    material="steel 1.22 mm, electro-galvanised, painted",
    colour="#1c1d1f",
    finish="fine black texture paint",
    detail=[
        "The visible part of the bracket that carries the five faders: it comes down in front of the front plate.",
        "Its face is level with the front edge of the top panel.",
        "Two countersunk screws hold it; without them the fader panel comes out upward with all faders.",
    ],
    refs=[
        ("FLANGE", "flange, corner and screw close up"),
        ("DJ15", "right end of the flange and the gaps to the panels"),
        ("FRONTM", "whole flange"),
        ("P21960", "sheet 0.048 in in the part name"),
    ],
    build=["Plate with two round lower corners and two countersunk holes, laid on the front plate."],
    unknown=["the bracket behind it is hidden: only its material and thickness are known"],
)
P.place(
    "bracket_flange",
    "bracket_flange",
    164.8,
    Y1,
    R2(Z0 + 62.6),
    face="front",
    note="x, y, z = middle of its back; its face is y 362.41",
)

# ---- top: two steel panels and their two films -----------------------------------------------------------------------------------
NX0, NX1, NY = 98.61, 228.69, 232.81
P.part(
    "panel_top",
    "Top panel (steel)",
    "plate",
    dict(w=W, d=D, h=pub(1.905, "P21244", "0.075 in in the part name")),
    dims=dict(
        corner_r=top(0.5, "outer corners", 0.3),
        notch_x0=d42(98.61, "film edge plus the 0.5 mm rim", 0.3),
        notch_x1=d42(228.69, "film edge plus the 0.5 mm rim", 0.3),
        notch_y0=d42(232.81, "the notch for the fader panel is open to the front", 0.3),
        rim_w=d42(0.51, "black rim seen round the film"),
        screw_hole_dia=d42(5.92, "countersunk, the heads lie level"),
    ),
    look=dict(type="plate"),
    profile=dict(
        kind="outline_xy",
        c="drw",
        src="M42",
        tol=0.15,
        base="underside, 85.73 above the desk; x and y from the middle of the panel",
        xy=rel(ushape(0, 0, 299.72, 362.45, 0.5, NX0, NX1, NY), CX, CY),
        holes=[rel(q, CX, CY) for q in main_holes(False)],
    ),
    material="steel 1.905 mm, electro-galvanised, painted",
    colour="#1b1b1d",
    finish="fine black texture paint; seen as a 0.5 mm rim round the film and as black rings round the screws",
    detail=[
        "A U: the notch in its front half takes the fader panel.",
        "Level with the case left and right; 0.5 mm over the rear wall and 1.26 mm over the front plate.",
        "Openings for keys, knobs and lights as in the film; only the screw holes are smaller than those of the film.",
    ],
    refs=[
        ("M42", "outline and openings"),
        ("TOP", "rim, joints and screws"),
        ("DJ15", "edge of the panel and the joint to the fader panel"),
        ("P21244", "sheet 0.075 in in the part name"),
    ],
    build=["Plate with a square notch, all openings cut.", "Twenty-five countersunk holes."],
    unknown=["small radius of the laser-cut edges"],
)
P.place(
    "panel_top",
    "panel_top",
    CX,
    CY,
    drw(85.725, "M7", "underside, on the case", 0.5),
    note="x and y are the middle of the whole panel",
)
FPX, FPY = 163.652, 297.683
P.part(
    "panel_fader",
    "Fader panel (steel)",
    "plate",
    dict(
        w=d42(129.28, "x 99.01 to 228.29"),
        d=d42(129.54, "y 232.91 to 362.45"),
        h=pub(1.905, "P21246", "0.075 in in the part name"),
    ),
    dims=dict(
        corner_r=est(0.5, "as the top panel", 0.3),
        gap_left=d42(0.40, "to the top panel", 0.2),
        gap_right=d42(0.40, "to the top panel", 0.2),
        gap_rear=d42(0.10, "to the top panel", 0.2),
        channel_slot_w=d42(3.175, "slot in the steel"),
        channel_slot_len=d42(54.61, "slot in the steel"),
        crossfader_slot_w=d42(3.556, "slot in the steel"),
        crossfader_slot_len=d42(51.81, "slot in the steel"),
    ),
    look=dict(type="plate"),
    profile=dict(
        kind="outline_xy",
        c="drw",
        src="M42",
        tol=0.15,
        base="underside, 85.73 above the desk; x and y from its own middle",
        xy=rrect(-64.64, -64.77, 64.64, 64.77, 0.5, 3),
        holes=[rel(q, FPX, FPY) for q in fader_holes(False)],
    ),
    material="steel 1.905 mm, electro-galvanised, painted",
    colour="#1b1b1d",
    finish="fine black texture paint; only the rim is seen",
    detail=[
        "Lies in the notch of the top panel, its face level with it.",
        "Held by four countersunk screws from above and by the bracket flange in front.",
    ],
    refs=[
        ("M42", "outline and slots"),
        ("DJ15", "its front right corner and the joints"),
        ("CAPS", "slots close up"),
        ("P21246", "sheet 0.075 in in the part name"),
    ],
    build=["Plate with five slots and four countersunk holes."],
)
P.place("panel_fader", "panel_fader", FPX, FPY, drw(85.725, "M7", "underside, level with the top panel", 0.5))
FILM = drw(0.25, "M7", "rest of the panel height over the 1.905 mm steel; the drawing shows the panel 2.54 in all", 0.15)
P.part(
    "overlay_top",
    "Printed film of the top panel (top cover, carries the printing)",
    "plate",
    dict(w=d42(298.70, "x 0.51 to 299.21"), d=d42(361.44, "y 0.51 to 361.94"), h=FILM),
    dims=dict(
        corner_r=d42(0.76, "outer corners"),
        notch_x0=d42(98.10),
        notch_x1=d42(229.18),
        notch_y0=d42(232.30),
        screw_hole_dia=d42(7.11, "wider than the head, so a black ring is seen"),
    ),
    look=dict(type="plate"),
    profile=dict(
        kind="outline_xy",
        c="drw",
        src="M42",
        tol=0.15,
        base="underside, on the steel, 87.63 above the desk; x and y from the middle of the film",
        xy=rel(ushape(0.509, 0.506, 299.21, 361.943, 0.76, 98.096, 229.182, 232.304), CX, 181.224),
        holes=[rel(q, CX, 181.224) for q in main_holes(True)],
    ),
    material="plastic film printed from behind (est)",
    colour="#4d4e52",
    finish="matt with a fine sparkling grain",
    detail=[
        "The printing covers it all: mid grey ground, dark fields for the deck strips and the main column, thin pale joints between them.",
        "The openings of keys, knobs and lights go through film and steel in one size; only the 25 screw holes are wider than the steel.",
        "The film stops 0.5 mm inside the edge of the panel.",
    ],
    refs=[
        ("M42", "fields, words, scales and openings"),
        ("TOP", "colours"),
        ("EQ", "real unit, lights off"),
        ("CONT1", "grain close up"),
        ("P21970", "OVERLAY TOP SIXTY-FOUR"),
    ],
    build=[
        "Thin film with the notch, on the top panel.",
        "Print fields first, then lines, dots, signs and words.",
        "Cut every opening through.",
    ],
    unknown=["film material and its true thickness"],
)
P.place(
    "overlay_top",
    "overlay_top",
    CX,
    181.224,
    drw(87.63, "M7", "on the steel", 0.5),
    note="x and y are the middle of the whole film",
)
P.part(
    "overlay_fader",
    "Printed film of the fader panel (cover, carries its printing)",
    "plate",
    dict(w=d42(128.78, "x 99.26 to 228.04"), d=d42(128.52, "y 233.29 to 361.82"), h=FILM),
    dims=dict(
        corner_r=d42(0.76, "corners", 0.3),
        channel_slot_w=d42(3.683, "slot in the film"),
        channel_slot_len=d42(55.12, "slot in the film"),
        crossfader_slot_w=d42(4.063, "slot in the film"),
        crossfader_slot_len=d42(52.32, "slot in the film"),
        screw_hole_dia=d42(6.60, "wider than the head"),
    ),
    look=dict(type="plate"),
    profile=dict(
        kind="outline_xy",
        c="drw",
        src="M42",
        tol=0.15,
        base="underside, on the steel; x and y from its own middle",
        xy=rrect(-64.39, -64.26, 64.39, 64.26, 0.76, 3),
        holes=[rel(q, 163.651, 297.555) for q in fader_holes(True)],
    ),
    material="plastic film printed from behind (est)",
    colour="#232021",
    finish="matt with a fine sparkling grain",
    refs=[
        ("M42", "scales, words and slots"),
        ("CAPS", "film, slots and scales close up"),
        ("DJ8", "film at a flat angle"),
        ("P21531", "OVERLAY FADER SIXTY-FOUR"),
    ],
    build=["Thin film on the fader panel.", "Print the lines and numbers.", "Cut the five slots and four screw holes."],
    unknown=["film material and its true thickness"],
)
P.place("overlay_fader", "overlay_fader", 163.651, 297.555, drw(87.63, "M7", "on the steel", 0.5))

# ---- feet, screws ----------------------------------------------------------------------------------------------------------
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=rear(12.7, "both rear feet"), h=FOOT),
    dims=dict(
        edge_r=photo(1.6, "P17540", "round lower edge, spare part picture scaled by the 12.7 mm", 0.4),
        recess_dia=photo(6.4, "P17540", "spare part picture", 0.6),
        hole_dia=photo(3.1, "P17540", "spare part picture", 0.5),
        recess_h=est(3.2, "the depth can not be read on the picture", 1.2),
    ),
    look=dict(type="foot"),
    profile=dict(
        kind="revolve",
        c="photo",
        src="REAR+P17540",
        tol=0.5,
        base="the desk",
        rz=[[1.55, 3.2], [3.2, 3.2], [3.2, 0], [4.75, 0], [5.88, 0.47], [6.35, 1.6], [6.35, 6.35], [1.55, 6.35], [1.55, 3.2]],
    ),
    material="rubber",
    colour="#111112",
    finish="matt black",
    detail=["A ring with a round recess towards the desk; one screw goes through the middle into the case bottom."],
    refs=[
        ("REAR", "two rear feet from behind"),
        ("BOTTOM", "all four from below"),
        ("P17540", "the foot on its own"),
        ("LEFTREAL", "two feet from the side"),
    ],
    build=["Turn the outline."],
)
for i, (x, y) in enumerate(((38.1, 38.1), (261.62, 38.1), (38.1, 324.35), (261.62, 324.35)), 1):
    P.place(
        "foot",
        f"foot_{i}",
        photo(x, "REAR+BOTTOM", "1 1/2 in from the side", 0.8),
        photo(y, "BOTTOM", "1 1/2 in from the rear and front wall", 1.5),
        0,
    )
P.part(
    "panel_screw",
    "Panel screw, M3 x 5 flat head",
    "screw",
    dict(dia=d42(5.92, "head"), h=pub(5.0, "P20259", "M3 x 5 mm in the part name")),
    dims=dict(
        opening_dia=d42(7.11, "hole in the film of the top panel; 6.60 in the film of the fader panel"),
        thread_dia=pub(3.0, "P20259", "M3"),
        head_h=est(1.65, "usual flat head M3 (ISO 7046), undercut", 0.3),
        cross_w=d42(2.71, "cross recess", 0.3),
    ),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M42",
        tol=0.2,
        base="tip of the thread",
        solids=[dict(rz=[[0, 0], [1.3, 0], [1.5, 0.3], [1.5, 3.5], [2.9, 4.75], [2.96, 5.0], [0, 5.0]])]
        + CROSS(2.9, 0.75, 5.0, 1.3),
    ),
    material="steel, black zinc",
    colour="#232325",
    finish="satin black metal, cross recess",
    detail=["The head lies level with the steel; the wider hole of the film leaves a black painted ring round it."],
    refs=[
        ("M42", "29 heads"),
        ("CONT2", "heads in their film holes close up"),
        ("DJ13", "one head close up"),
        ("P20259", "SCREW M M3x5mm PFH UC BZ: flat head, undercut, black zinc"),
    ],
    build=["Turn the screw, cut the cross.", "Its top lies 87.6 above the desk, level with the steel."],
)
STOP = ang(87.55, "top of the head, about level with the steel", 0.3)
for i, (x, y) in enumerate(SCREW_AT, 1):
    P.place("panel_screw", f"panel_screw_{i}", d42(x), d42(y), STOP - 5.0, face="top", rot=(17 * i) % 90)
P.part(
    "fader_panel_screw",
    "Screw of the fader panel (the same M3 x 5 flat head, smaller film hole)",
    "screw",
    dict(dia=d42(5.92, "head"), h=pub(5.0, "P20259", "M3 x 5 mm in the part name")),
    dims=dict(
        opening_dia=d42(6.60, "hole in the film of the fader panel"),
        thread_dia=pub(3.0, "P20259", "M3"),
        cross_w=d42(2.71, "cross recess", 0.3),
    ),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M42",
        tol=0.2,
        base="tip of the thread",
        solids=[dict(rz=[[0, 0], [1.3, 0], [1.5, 0.3], [1.5, 3.5], [2.9, 4.75], [2.96, 5.0], [0, 5.0]])]
        + CROSS(2.9, 0.75, 5.0, 1.3),
    ),
    material="steel, black zinc",
    colour="#232325",
    finish="satin black metal, cross recess",
    refs=[("M42", "four heads"), ("CAPS", "heads close up"), ("P20259", "SCREW M M3x5mm PFH UC BZ")],
    build=["The panel screw again."],
)
for i, (x, y) in enumerate(SCREW_FADER, 1):
    P.place("fader_panel_screw", f"fader_panel_screw_{i}", d42(x), d42(y), STOP - 5.0, face="top", rot=(29 * i) % 90)
for i, x in ((1, 100.8), (2, 228.75)):
    P.place(
        "fader_panel_screw",
        f"flange_screw_{i}",
        fr(x, "screw of the bracket flange"),
        YF - 5.0,
        fr(57.7, "above the desk"),
        face="front",
        rot=35 * i,
    )

# ---- knobs -----------------------------------------------------------------------------------------------------------------
GRIP, PTR = "#131315", json.load(open(f"{RAW}/work/pointers.json"))
UP = 0.5  # knobs of this unit stand half a millimetre higher over the panel than in the side drawing of the Sixty-Two


def knob(id, name, number, core, corename, skirt, grip, fin, dia, gd, src, extra=()):
    g = lambda z: next(a[0] + (b[0] - a[0]) * (z - a[1]) / (b[1] - a[1]) for a, b in zip(grip, grip[1:]) if a[1] <= z <= b[1])
    lift = lambda L: [[a, R2(b + UP)] for a, b in L]
    disc = [[grip[-1][0], grip[-1][1]], [3.06, grip[-1][1]], [2.6, R2(grip[-1][1] + 0.27)], [0, R2(grip[-1][1] + 0.49)]]
    rib = lambda a: dict(
        pts=lift(
            [
                [R2(g(7.1) - 0.5), 7.1],
                [R2(g(7.1) + 0.1), 7.1],
                [R2(g(8) + 0.2), 7.7],
                [R2(g(12) + 0.2), 12],
                [R2(g(14) + 0.2), 14.3],
                [R2(g(14.7) + 0.1), 14.9],
                [R2(g(14.7) - 0.6), 15.1],
            ]
        ),
        d=0.84,
        turn=R2(a),
        colour=GRIP,
    )
    FIN = lift(
        [
            [-0.35, 15.6],
            [-0.35, 16.5],
            [-0.75, 17.0],
            [R2(-fin + 0.95), 17.0],
            [R2(-fin + 0.35), 16.75],
            [R2(-fin + 0.06), 16.1],
            [-fin, 15.2],
            [-fin, 4.5],
            [R2(-fin + 0.8), 4.37],
            [-4.2, 4.37],
            [-4.2, 15.2],
        ]
    )
    INLAY = lift(
        [
            [-3.2, 15.6],
            [-3.2, 16.0],
            [R2(-grip[-2][0] + 0.1), 15.75],
            [R2(-g(14) - 0.25), 14.4],
            [R2(-g(8) - 0.25), 8],
            [R2(-g(6.6) - 0.2), 5.2],
            [R2(-g(6.6) + 0.6), 4.9],
            [-3.6, 4.9],
        ]
    )
    s, gr, di = lift(skirt), lift(grip), lift(disc)
    P.part(
        id,
        name,
        "knob",
        dict(
            dia=dia,
            skirt_dia=dia,
            h=rear(17.5, "top of the pointer; 17.3 to 17.5 on this unit, 17.04 in the drawing of the Sixty-Two", 0.3),
            top_dia=drw(6.12, "S38", "coloured disc", 0.2),
        ),
        dims=dict(
            opening_dia=d42(10.54, "hole in the panel"),
            h_without_pointer=rear(di[-1][1], "middle of the disc", 0.3),
            skirt_top=rear(gr[0][1], "where the soft grip starts", 0.3),
            grip_dia_bottom=gd,
            grip_dia_at_14=rear(2 * g(13.5) + 0.4, "over the ribs, seen from behind", 0.3),
            ribs=photo(16, "P" + number, "22.5 degrees apart; the pointer takes the place of one", 0),
            rib_w=drw(0.84, "S39", "", 0.15),
            rib_h=photo(0.2, "P" + number, "above the grip", 0.1),
            pointer_inlay_w=drw(1.73, "S39", "", 0.15),
            pointer_ridge_w=drw(0.89, "S39", "narrow ridge on the inlay", 0.15),
            pointer_ridge_front=top(fin, "how far the ridge stands out from the axis", 0.3),
            pointer_foot=rear(4.37 + UP, "rounded end on the skirt", 0.3),
            gap_under_skirt=rear(0.6, "dark gap between skirt and panel", 0.2),
        ),
        look=dict(
            type="knob", style="fluted soft grip on a coloured core", cap_color=core, body_color=GRIP, line_color=core, ribs=16
        ),
        profile=dict(
            kind="solids",
            c="photo",
            src=src,
            tol=0.25,
            base="panel surface; the pointer points to the rear at rotation 0",
            solids=[
                dict(rz=[[0, s[0][1]]] + s + [[0, s[-1][1]]], colour=core),
                dict(rz=[[0, gr[0][1]]] + gr + [[0, gr[-1][1]]], colour=GRIP),
            ]
            + [rib(22.5 * i) for i in range(16) if i != 12]
            + [
                dict(rz=[[0, R2(di[0][1] - 0.5)], [di[0][0], R2(di[0][1] - 0.5)]] + di, colour=core),
                dict(pts=INLAY, d=1.73, turn=90, colour=core),
                dict(pts=FIN, d=0.89, turn=90, colour=core),
            ],
        ),
        material="ABS core with a soft rubber-like grip",
        colour=GRIP,
        finish=f"grip matt soft-touch black, core satin {corename}",
        detail=[
            f"One {corename} core shows in three places: the flared skirt, the round disc on top and the pointer.",
            "The pointer is a 1.73 mm wide inlay in the grip with a 0.89 mm wide ridge on it: it starts in the middle of the disc, crosses the top half a millimetre above it, goes over the edge and straight down to the skirt.",
            "15 slim ribs round the grip end below its top edge in small round tips.",
        ]
        + list(extra),
        motion=dict(kind="rotate", axis="z", range_deg=d42(300, "from the number 0 at 210 to 10 at 150 degrees", 6)),
        mount="push fit on the 6 mm split shaft of the pot; the nut and washer of the pot lie on the panel under it",
        refs=[
            ("REAR", "outline from behind, read through the solved camera"),
            ("TOP", "colours, disc and pointer from above"),
            ("LOWKNOB", "skirts, ribs and pointers at a flat angle"),
            ("P" + number, "the knob on its own"),
        ],
        build=[
            "Turn skirt and disc in the core colour, turn the grip.",
            "Set 15 ribs at 22.5 degrees, leave the place of the pointer free.",
            "Set inlay and ridge of the pointer.",
            "Rotate the whole knob round z.",
        ],
        unknown=["wall thickness inside"],
        maker_part=number,
    )


knob(
    "knob_small",
    "Knob, small grip, mid grey core",
    "20160",
    "#77797d",
    "mid grey",
    [[6.92, 0.1], [7.36, 0.68], [7.04, 2.0], [6.67, 3.35], [6.19, 4.8], [5.55, 6.36]],
    [[5.55, 6.36], [5.35, 8.0], [5.3, 10.0], [5.25, 12.0], [5.2, 14.0], [4.95, 14.85], [4.2, 15.6], [3.5, 15.98]],
    6.3,
    top(14.76, "skirt from above"),
    top(11.14, "grip bottom from above"),
    "REAR+TOP",
)
knob(
    "knob_medium",
    "Knob, medium grip, light grey core",
    "20161",
    "#c9cbce",
    "light grey",
    [[6.95, 0.2], [7.27, 0.63], [7.5, 1.18], [7.41, 2.29], [7.23, 3.39], [6.97, 4.5], [6.68, 5.61], [6.35, 6.4]],
    [[6.35, 6.4], [6.0, 7.3], [5.88, 8.4], [5.84, 9.5], [5.84, 13.4], [5.76, 14.4], [5.4, 15.0], [4.6, 15.6], [3.54, 15.95]],
    6.75,
    top(14.94, "skirt from above"),
    top(12.64, "grip bottom from above"),
    "REAR",
)
knob(
    "knob_large",
    "Knob, large grip, blue core (FILTER, DEPTH)",
    "20162",
    "#1f6fe0",
    "blue",
    [[7.05, 0.1], [7.5, 0.6], [7.48, 1.5], [7.4, 3.4], [7.22, 4.8], [6.84, 6.35]],
    [[6.84, 6.35], [6.6, 8.0], [6.5, 10.0], [6.42, 13.0], [6.3, 14.5], [6.1, 15.2], [5.5, 15.75], [3.6, 16.0]],
    7.0,
    top(15.04, "skirt from above"),
    top(13.68, "grip bottom from above"),
    "REAR+TOP",
)
NUM10, TWO = dict(numbers=["0", "2", "4", "6", "8", "10"], r_mm=9.4), lambda a, b: dict(ends=[a, b], dots=8, r_mm=9.6)
DECKS = [(3, 114.00), (1, 147.01), (2, 180.03), (4, 213.05)]
ROWS = [
    ("mic1.level", 51.77, 40.54, "medium", "mic 1", "Mic 1 level", "LEVEL", NUM10),
    ("mic2.level", 82.25, 40.54, "medium", "mic 2", "Mic 2 level", "LEVEL", NUM10),
    ("mic1.pan", 51.77, 63.40, "small", "mic 1", "Mic 1 pan", "PAN", TWO("LEFT", "RIGHT")),
    ("mic2.pan", 82.25, 63.40, "small", "mic 2", "Mic 2 pan", "PAN", TWO("LEFT", "RIGHT")),
    ("mic1.tone", 51.77, 86.26, "small", "mic 1", "Mic 1 tone", "TONE", TWO("LOW", "HIGH")),
    ("mic2.tone", 82.25, 86.26, "small", "mic 2", "Mic 2 tone", "TONE", TWO("LOW", "HIGH")),
    ("fx.level", 82.25, 222.78, "medium", "flexfx", "FlexFX level", "LEVEL", TWO("MIN", "MAX")),
    ("fx.depth", 82.25, 248.18, "large", "flexfx", "FlexFX depth", "DEPTH", TWO("MIN", "MAX")),
    ("main.level", 246.07, 23.26, "medium", "main mix", "Main level", "LEVEL", NUM10),
    ("main.balance", 246.07, 121.81, "small", "main mix", "Main balance", "BALANCE", TWO("LEFT", "RIGHT")),
    ("main.booth", 246.07, 147.22, "medium", "main mix", "Booth level", "BOOTH", NUM10),
    ("main.session_out", 246.07, 177.03, "small", "main mix", "Session out level", "SESSION OUT", NUM10),
    ("main.session_in", 246.07, 202.46, "small", "main mix", "Session in level", "SESSION IN", NUM10),
    ("phones.pan", 246.07, 250.08, "small", "phones", "Phones pan, cue to main", "PAN", TWO("CUE", "MAIN")),
    ("phones.level", 246.07, 275.48, "medium", "phones", "Phones level", "PHONES", NUM10),
]
for c, x in DECKS:
    ROWS += (
        [(f"ch{c}.level", x, 50.70, "medium", f"deck {c}", f"Deck {c} level", "LEVEL", NUM10)]
        + [
            (f"ch{c}.{k}", x, y, "small", f"deck {c}", f"Deck {c} {k}", k.upper(), TWO("OFF", "+6"))
            for k, y in (("high", 76.10), ("mid", 101.50), ("low", 126.89))
        ]
        + [(f"ch{c}.filter", x, 157.37, "large", f"deck {c}", f"Deck {c} filter", "FILTER", TWO("LOW", "HIGH"))]
    )
for id, x, y, s, sec, nm, lab, sc in ROWS:
    P.put(
        "knob_" + s,
        id,
        (d42(x, "hole of the knob"), d42(y, "hole of the knob")),
        sec,
        nm,
        label=lab,
        scale=sc,
        rot_deg=PTR.get(id, 0),
        manual_ref={"mic": "p.16", "mai": "p.16", "fle": "p.17", "pho": "p.13"}.get(sec[:3], "p.13"),
    )

P.part(
    "pot_nut",
    "Nut and washer of a pot, on the panel under each knob",
    "other",
    dict(
        w=est(10.0, "across the corners: 9 mm nut with reduced corners", 0.4),
        d=pub(9.0, "P20673", "NUT HEX 9mm REDUCED CORNERS"),
        h=est(2.5, "washer 0.51 and a nut of the usual 2 mm", 0.5),
    ),
    dims=dict(
        washer_dia=pub(14.0, "P20191", "0.551 in in the part name"),
        washer_hole=pub(9.07, "P20191", "0.357 in in the part name"),
        washer_h=pub(0.51, "P20191", "0.02 in in the part name"),
    ),
    look=dict(type="nut"),
    profile=dict(
        kind="solids",
        c="pub",
        src="P20673+P20191",
        tol=0.5,
        base="panel surface",
        solids=[
            dict(xy=circle(0, 0, 14.0, 36), holes=[circle(0, 0, 9.07, 28)], h=0.51, colour="#b4b2ab", metal=True),
            dict(
                xy=[
                    [4.95, 0.4],
                    [4.95, -0.4],
                    [2.82, -4.1],
                    [2.12, -4.5],
                    [-2.12, -4.5],
                    [-2.82, -4.1],
                    [-4.95, -0.4],
                    [-4.95, 0.4],
                    [-2.82, 4.1],
                    [-2.12, 4.5],
                    [2.12, 4.5],
                    [2.82, 4.1],
                ],
                holes=[circle(0, 0, 7.0, 24)],
                h=2.0,
                at=[0, 0, 0.51],
                colour="#c2c0b9",
                metal=True,
            ),
            dict(cyl=[6.0, 13.0], colour="#1a1a1b"),
        ],
    ),
    material="nickel-plated steel; black plastic shaft",
    colour="#c2c0b9",
    finish="bright nickel",
    detail=[
        "Hidden while the knob is on: only seen when a knob is pulled off.",
        "The shaft of the pot is black plastic with a slit.",
        "The upper edge of the shaft stays inside the knob.",
    ],
    refs=[
        ("SHAFT", "two shafts with their nuts and washers"),
        ("P20673", "NUT HEX 9mm REDUCED CORNERS"),
        ("P20191", "WASHER FLAT 0.551 x 0.357 x 0.02in"),
    ],
    build=["Washer, nut and shaft on the panel, the knob goes over them."],
    unknown=["height of nut and shaft: only seen from above"],
)
for id, x, y, *_ in ROWS + [(f"ch{c}.source", x, 23.26) for c, x in DECKS]:
    P.place("pot_nut", id + ".nut", d42(x), d42(y), H)


# ---- SOURCE selectors, encoders, joystick --------------------------------------------------------------------------------------
def lens(k, e, n=10):
    R = (7.0**2 + (k - e) ** 2) / (2 * (k - e))
    dy = math.degrees(math.asin(7.0 / R))
    a = [
        [R2(-(R - k) + R * math.cos(math.radians(q))), R2(R * math.sin(math.radians(q)))]
        for q in [-dy + 2 * dy * i / n for i in range(n + 1)]
    ]
    return a + [[-x, -y] for x, y in a]


DOME = [[0, 4.4], [7.35, 4.4], [7.3, 12.4], [7.15, 12.94], [6.8, 13.47], [5.9, 14.0], [4.8, 14.53], [3.34, 15.06], [0, 15.4]]
P.part(
    "knob_source",
    "SOURCE knob, black, oval grip",
    "knob",
    dict(dia=rear(14.6, "base from behind"), h=rear(15.4, "top of the grip", 0.3)),
    dims=dict(
        opening_dia=d42(10.54, "hole in the panel"),
        base_top=rear(5.4, "shoulder of the round base", 0.4),
        gap_under_base=rear(0.9, "dark gap to the panel", 0.3),
        grip_w=top(10.1, "oval grip across its middle", 0.5),
        grip_len=rear(13.0, "oval grip along the groove", 0.5),
        groove_len=top(7.2, "pointer groove from the middle to the front edge", 0.5),
        groove_w=top(0.95, "pointer groove", 0.2),
        groove_deep=est(0.4, "read from its shadow", 0.2),
    ),
    look=dict(
        type="rotary_switch", style="oval grip with a groove as pointer", cap_color="#121214", body_color="#121214", positions=4
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR+TOP",
        tol=0.4,
        base="panel surface; the groove points to the rear at rotation 0",
        solids=[dict(rz=[[0, 0.9], [6.8, 0.9], [7.27, 1.5], [7.2, 3.2], [7.13, 4.6], [6.95, 5.1], [0, 5.1]])]
        + [
            dict(xy=lens(k, e), h=R2(b - a), at=[0, 0, a], within=dict(rz=DOME))
            for a, b, k, e in (
                (4.9, 5.4, 6.8, 5.0),
                (5.4, 6.0, 6.2, 3.6),
                (6.0, 7.0, 5.7, 2.9),
                (7.0, 8.2, 5.35, 2.5),
                (8.2, 15.8, 5.05, 2.3),
            )
        ]
        + [dict(box=[0.95, 7.4, 3.0], at=[0, -3.7, 14.65], cut=True)],
    ),
    material="ABS",
    colour="#121214",
    finish="satin black, no printing",
    detail=[
        "Round base, oval grip across it: the flanks are scooped down to the base left and right, the ends run flush with the base.",
        "The top is a gentle dome, highest in the middle.",
        "The pointer is a groove, not a white line.",
        "The later parts list names a knurled knob with a white line (22924) for this place; no picture of a unit shows it.",
    ],
    motion=dict(kind="rotate", axis="z", steps_deg=[-45, -15, 15, 45], note="four positions, switch 19910 1P4P"),
    mount="push fit on the shaft of the rotary switch",
    refs=[
        ("DJ4", "two of them close up"),
        ("TOP", "all four from above"),
        ("REAR", "height and base from behind"),
        ("P19563", "the knob on its own"),
        ("P19910", "the four-position switch under it"),
    ],
    build=[
        "Turn the base.",
        "Pull the oval up, cut it with the dome, blend the flanks into the base.",
        "Cut the groove from the middle to the front edge.",
    ],
    maker_part="19563",
)
for c, x in DECKS:
    P.put(
        "knob_source",
        f"ch{c}.source",
        (d42(x), d42(23.26)),
        f"deck {c}",
        f"Deck {c} source, 4 positions",
        label=f"PH/CD {c}",
        positions=[f"USB {c}A", f"PH/CD {c}", "AUX", f"USB {c}B"],
        rot_deg=-45,
        manual_ref="p.12",
    )
ENC = [
    [5.1, 0.82],
    [5.72, 1.35],
    [5.64, 2.17],
    [5.48, 3.04],
    [5.39, 3.91],
    [5.3, 4.77],
    [5.05, 5.64],
    [4.96, 6.51],
    [4.93, 8.2],
    [4.91, 10.0],
    [4.86, 11.7],
    [4.8, 13.45],
    [4.75, 14.31],
    [4.7, 15.3],
    [4.2, 16.05],
    [3.5, 16.45],
    [3.08, 16.45],
]
erib = lambda a: dict(
    pts=[[4.2, 5.2], [5.05, 5.2], [5.2, 5.9], [5.13, 8.2], [5.06, 11.7], [4.95, 14.6], [4.85, 15.4], [4.2, 15.7]],
    d=0.74,
    turn=R2(a),
    colour="#141416",
)
P.part(
    "encoder_knob",
    "Encoder knob, 11 mm, no pointer",
    "encoder",
    dict(dia=rear(11.44, "widest place of the foot", 0.25), h=rear(17.2, "middle of the disc", 0.3)),
    dims=dict(
        opening_dia=d42(8.76, "hole in the panel"),
        top_dia=drw(6.16, "S38", "dark grey disc", 0.2),
        grip_dia_at_10=rear(10.22, "over the ribs", 0.25),
        foot_top=rear(5.6, "where the ribs start", 0.4),
        ribs=photo(16, "P20163", "22.5 degrees apart", 0),
        rib_w=drw(0.74, "S39", "", 0.15),
        gap_under=rear(0.82, "dark gap to the panel", 0.3),
    ),
    look=dict(type="encoder", style="fluted soft grip, no pointer", cap_color="#2f3033", body_color="#141416", ribs=16),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR",
        tol=0.25,
        base="panel surface",
        solids=[dict(rz=[[0, 0.82]] + ENC + [[0, 16.45]], colour="#141416")]
        + [erib(22.5 * i) for i in range(16)]
        + [dict(rz=[[0, 16.0], [3.08, 16.0], [3.08, 16.45], [2.6, 16.9], [0, 17.2]], colour="#2f3033")],
    ),
    material="ABS core with a soft rubber-like grip",
    colour="#141416",
    finish="matt soft-touch black, dark grey disc on top",
    detail=[
        "Slimmer than the pot knobs and without any pointer: it turns without end and can be pushed.",
        "16 slim ribs from the foot to the rounded top edge.",
    ],
    motion=dict(kind="rotate", axis="z", endless=True, press_mm=est(0.5, "usual for an encoder with push switch", 0.3)),
    mount="push fit on the D shaft of the encoder 18569 (20 steps a turn, with push switch)",
    refs=[
        ("REAR", "outline from behind"),
        ("DJ8", "LOOP encoder close up"),
        ("TOP", "all five from above"),
        ("P20163", "the knob on its own"),
        ("P18569", "encoder under it, 20 positions, with push"),
    ],
    build=["Turn the outline, set 16 ribs, put the grey disc in."],
    maker_part="20163",
)
for id, x, y, sec, nm, lab in (
    ("left.scroll", 18.09, 55.78, "deck 3 / 1 strip", "Left scroll and load", "SCROLL / LOAD"),
    ("left.loop_size", 18.09, 85.62, "deck 3 / 1 strip", "Left loop length", "LOOP"),
    ("right.scroll", 281.63, 55.78, "deck 2 / 4 strip", "Right scroll and load", "SCROLL / LOAD"),
    ("right.loop_size", 281.63, 85.62, "deck 2 / 4 strip", "Right loop length", "LOOP"),
    ("fx.time", 51.77, 222.78, "flexfx", "Effect time", "TIME"),
):
    P.put("encoder_knob", id, (d42(x), d42(y)), sec, nm, label=lab, manual_ref="p.14, p.17")
P.part(
    "joystick",
    "Joystick cap (BEAT)",
    "other",
    dict(dia=rear(7.36, "widest place, h 11.85"), h=rear(13.3, "top edge")),
    dims=dict(
        opening_dia=d42(11.43, "F843"),
        waist_dia=rear(4.86, "just over the panel"),
        widest_h=rear(11.85),
        dish_deep=est(0.6, "hollow top, read from its shade", 0.3),
        below_panel=est(4.0, "goes down through the foam washer", 1.5),
    ),
    look=dict(type="joystick", cap_color="#101012"),
    profile=dict(
        kind="revolve",
        c="photo",
        src="REAR",
        tol=0.2,
        base="panel surface",
        rz=[
            [0, -4],
            [2.43, -4],
            [2.43, 0],
            [2.44, 2.6],
            [2.52, 3.25],
            [2.65, 4.57],
            [2.78, 5.9],
            [2.95, 7.22],
            [3.15, 8.54],
            [3.34, 9.87],
            [3.55, 11.19],
            [3.68, 11.85],
            [3.63, 12.5],
            [3.25, 13.18],
            [2.95, 13.3],
            [2.6, 13.1],
            [1.6, 12.75],
            [0, 12.7],
        ],
    ),
    material="ABS",
    colour="#101012",
    finish="satin black",
    detail=[
        "Slim waist, opens upward to a round head with a hollow top.",
        "Tilts to four sides, turns and can be pushed: it steps through the beat multiplier.",
    ],
    motion=dict(kind="tilt", max_deg=est(12, "usual for this type of switch, limited by the hole", 4), returns=True),
    mount="push fit on the brass stick of the encoder and switch 15527",
    refs=[
        ("DJ8", "joystick close up"),
        ("REAR", "outline from behind"),
        ("TOP", "head, hole and foam from above"),
        ("P19637", "the cap on its own"),
        ("P15527", "the joystick switch under it"),
    ],
    build=["Turn the outline.", "Tilts round a point below the panel."],
)
P.put(
    "joystick",
    "fx.beat",
    (d42(51.77, "F843"), d42(248.18, "F843")),
    "flexfx",
    "Beat multiplier joystick",
    label="BEAT",
    sublabel="NUDGE",
    manual_ref="p.17, p.19",
)
P.part(
    "foam_washer",
    "Foam washer under the joystick",
    "other",
    dict(dia=pub(25.4, "P8957", "1 in outside in the part name"), h=est(3.0, "thickness is not in the name", 1.5)),
    dims=dict(hole_dia=pub(3.81, "P8957", "0.15 in inside in the part name")),
    look=dict(type="label"),
    profile=dict(
        kind="revolve",
        c="pub",
        src="P8957",
        tol=0.5,
        base="its underside",
        rz=[[1.905, 0], [12.7, 0], [12.7, 3.0], [1.905, 3.0], [1.905, 0]],
    ),
    material="open-cell foam",
    colour="#1c1c1d",
    finish="coarse black foam",
    detail=["Closes the 11.4 mm hole round the joystick from below; seen as black foam in the hole."],
    refs=[("P8957", "WASHER FOAM 0.15in ID - 1in OD"), ("DJ8", "foam seen in the hole round the joystick")],
    build=["Flat ring under the panel, the joystick goes through it."],
)
P.place(
    "foam_washer", "foam_washer", d42(51.77), d42(248.18), est(82.7, "pressed against the underside of the panel at 85.73", 0.8)
)

# ---- keys ------------------------------------------------------------------------------------------------------------------
KEYH = ang(1.8, "top of the key OVER the panel surface: 1.81 to 1.88 on four pictures", 0.3)
MILK, GREEN, RED, ORANGE, AMBER, BLUE = "#c3c9cc", "#2ee04a", "#ff3040", "#ff8a1f", "#ffb02e", "#1f5bff"


def key(id, name, number, hinge, w, d, od, what):
    P.part(
        id,
        name,
        "button",
        dict(w=pub(w, "P" + number, "in the part name"), d=pub(d, "P" + number, "in the part name"), h=KEYH),
        dims=dict(
            opening_w=d42(13.106, "opening in film and steel"),
            opening_d=d42(od, "opening in film and steel"),
            opening_corner_r=d42(1.48, "opening"),
            corner_r=d42(0.6, "drawn key top"),
            top_w=d42(R2(w - 0.75), "flat top without the rounded edge"),
            top_d=d42(R2(d - 0.85), "flat top without the rounded edge"),
            hollow=est(0.25, "the top is slightly hollow along its length, read from its reflection", 0.15),
            flange_w=est(13.6, "wider foot under the panel; it is what glows in the gap", 0.8),
            flange_d=est(R2(d + 2.2), "the same across", 0.8),
        ),
        look=dict(type="button", style="translucent", cap_color=MILK),
        profile=dict(
            kind="solids",
            c="photo",
            src="ANGLE+M42",
            tol=0.3,
            base="panel surface; the key goes on below it",
            solids=[
                dict(inset=[[0, 0], [0, 4.55], [0.08, 4.75], [0.24, 4.91], [0.44, 4.98]], w=w, d=d, r=0.6, at=[0, 0, -3.18]),
                dict(cyl=[132, d + 4], at=[0, -(d + 4) / 2, R2(1.8 - 0.25 + 66)], axis=[0, 1, 0], cut=True),
                dict(box=[13.6, R2(d + 2.2), 1.0], r=0.6, at=[0, 0, -3.9], colour="#b4bbc1"),
            ],
        ),
        light=dict(colour="by key, see the control"),
        material="translucent plastic",
        colour=MILK,
        finish="satin, milky white; looks light grey when it is not lit",
        detail=[
            f"A hollow milky box on a wider foot with a hinge arm ({hinge}); foot and arm lie under the panel.",
            "It stands about 1.8 mm over the panel; its top edge is a small round and its top is very slightly hollow from left to right.",
            "0.84 mm of gap on all four sides. When the key is lit the foot fills this gap with a strong ring in the key colour; two notches at the rear corners stay dark.",
            "Lit: the face is nearly white in the middle and full of colour only at the edge.",
        ]
        + what,
        motion=dict(kind="press", travel_mm=est(0.8, "usual for a small dome key", 0.4)),
        mount="hinged on the circuit board over a push switch 20193",
        refs=[
            ("M42", "openings and key tops"),
            ("DJ2", "lit keys close up"),
            ("CONT1", "keys not lit"),
            ("DJ23", "every key in its colour"),
            ("P" + number, "the clear key on its own"),
            ("P" + hinge, "the key with its hinge"),
        ],
        build=[
            "Box with small round corners and a slightly rounded top edge, its top 1.8 mm over the panel.",
            "Take a very flat cylinder out of the top, then set the wider foot below.",
            "Lit look: face almost white, foot in the full colour of the control.",
        ],
        unknown=["shape of the hinge arm is only seen on the spare part picture"],
        maker_part=f"{number}, {hinge}",
    )


key("key", "Milky key 0.45 x 0.25 in, lit from below", "21006", "21699", 11.43, 6.35, 8.026, [])
key(
    "key_square",
    "Milky key 0.45 x 0.45 in, lit from below",
    "21007",
    "21700",
    11.43,
    11.43,
    13.106,
    ["The square ones are the triggers 1 to 8, BANK, TAP and ON."],
)


def press(part, f, id, sec, nm, lab, c, ref, sub=None):
    P.put(
        part,
        id,
        (T[f].x, T[f].y),
        sec,
        nm,
        label=lab,
        light=c,
        light_src="DJ23",
        manual_ref=ref,
        **({} if sub is None else dict(sublabel=sub)),
    )


for side, sec, deck, f in (
    ("left", "deck 3 / 1 strip", "DECK 3 / 1", "F779 F780 F784 F785 F786 F787 F788".split()),
    ("right", "deck 2 / 4 strip", "DECK 2 / 4", "F808 F809 F796 F797 F798 F799 F800".split()),
):
    for i, k, nm, lab, c in zip(
        f,
        ("deck", "tab", "loop", "roll", "slip", "sync", "layer"),
        ("deck choice", "tab", "loop", "loop roll", "slip", "sync", "layer"),
        (deck, "TAB", "LOOP", "ROLL", "SLIP", "SYNC", "LAYER"),
        (GREEN, GREEN, GREEN, GREEN, GREEN, RED, AMBER),
    ):
        press(
            "key", i, f"{side}.{k}", sec, f"{side.capitalize()} {nm}", lab, c, "p.14, p.15", "SYNC OFF" if k == "sync" else None
        )
for side, sec, f in (
    ("left", "deck 3 / 1 strip", "F791 F792 F793 F794 F795".split()),
    ("right", "deck 2 / 4 strip", "F802 F803 F804 F805 F806".split()),
):
    f = sorted(f, key=lambda i: T[i].y)
    press("key_square", f[0], f"{side}.bank", sec, f"{side.capitalize()} bank", "BANK", ORANGE, "p.15")
    for n, i in enumerate(f[1:], 1):
        press(
            "key_square",
            i,
            f"{side}.trigger_{n}",
            sec,
            f"{side.capitalize()} trigger {n} / {n + 4}",
            str(n),
            GREEN,
            "p.15",
            str(n + 4),
        )
for i, id, sec, nm, lab, c, ref in (
    ("F781", "mic1.on", "mic 1", "Mic 1 on", "ON", GREEN, "p.16"),
    ("F782", "mic2.on", "mic 2", "Mic 2 on", "ON", GREEN, "p.16"),
    ("F827", "mic1.flexfx", "mic 1", "Mic 1 to FlexFX", "FLEXFX", BLUE, "p.16"),
    ("F828", "mic2.flexfx", "mic 2", "Mic 2 to FlexFX", "FLEXFX", BLUE, "p.16"),
    ("F832", "fx.ext_insert", "flexfx", "External insert on", "EXT. INSERT", RED, "p.17"),
    ("F833", "fx.usb_a_insert", "flexfx", "USB A insert on", "A INSERT", RED, "p.17"),
    ("F834", "fx.usb_b_insert", "flexfx", "USB B insert on", "B INSERT", RED, "p.17"),
    ("F835", "fx.filter", "flexfx", "Filter effect", "FILTER", BLUE, "p.18"),
    ("F836", "fx.flanger", "flexfx", "Flanger effect", "FLANGER", BLUE, "p.18"),
    ("F837", "fx.phaser", "flexfx", "Phaser effect", "PHASER", BLUE, "p.18"),
    ("F839", "fx.echo", "flexfx", "Echo effect", "ECHO", BLUE, "p.19"),
    ("F840", "fx.robot", "flexfx", "Robot effect", "ROBOT", BLUE, "p.19"),
    ("F841", "fx.reverb", "flexfx", "Reverb effect", "REVERB", BLUE, "p.19"),
    ("F829", "fx.shift", "flexfx", "Shift", "SHIFT", BLUE, "p.14"),
    ("F830", "fx.cue", "flexfx", "Cue FlexFX", "CUE", AMBER, "p.17"),
    ("F807", "main.midi", "main mix", "Non program MIDI", "NON PGM MIDI", GREEN, "p.14"),
    ("F867", "phones.split_cue", "phones", "Split cue", "SPLIT CUE", RED, "p.13"),
):
    press("key", i, id, sec, nm, lab, c, ref, "START / STOP" if id == "fx.shift" else None)
for c, a, b in ((3, "F838", "F831"), (1, "F876", "F875"), (2, "F853", "F852"), (4, "F868", "F866")):
    press("key", a, f"ch{c}.flexfx", f"deck {c}", f"Deck {c} to FlexFX", "FLEXFX", BLUE, "p.13")
    press("key", b, f"ch{c}.cue", f"deck {c}", f"Cue deck {c}", "CUE", AMBER, "p.13")
press("key_square", "F812", "fx.tap", "flexfx", "Tap tempo", "TAP", RED, "p.17")
press("key_square", "F811", "fx.on", "flexfx", "FlexFX on", "ON", GREEN, "p.17")

# ---- faders ----------------------------------------------------------------------------------------------------------------
WIDE = [
    [-11.05, 1.9],
    [11.05, 1.9],
    [10.4, 13.8],
    [10.1, 14.7],
    [9.5, 15.3],
    [8.8, 15.5],
    [-8.8, 15.5],
    [-9.5, 15.3],
    [-10.1, 14.7],
    [-10.4, 13.8],
]
NH = [
    [5.75, 1.9],
    [5.45, 3.0],
    [5.17, 4.4],
    [4.78, 7.4],
    [4.36, 10.5],
    [4.09, 12.5],
    [3.93, 13.55],
    [3.78, 14.36],
    [3.33, 15.07],
    [2.8, 15.48],
]
NARROW = [[a, b] for a, b in NH] + [[-a, b] for a, b in NH[::-1]]
CAP = dict(
    w=d42(22.1, "the white marks of the drawn caps end 22.1 apart; RANE's drawing of the TTM57mkII gives the same", 0.3),
    d=photo(11.6, "TOP+REAR", "base width: 10.9 to 11.8 on the pictures", 0.5),
    h=rear(15.5, "top of the cap: 15.3 to 15.7 here, 15.88 in the drawing of the TTM57mkII", 0.3),
    color="#1b1c1f",
    finish="satin",
    line=True,
    line_color="#f2f4f2",
)
P.part(
    "fader_cap",
    "Fader cap (four channel faders and the crossfader)",
    "fader_cap",
    dict(cap=CAP),
    dims=dict(
        base_above_panel=rear(1.85, "lower edge", 0.3),
        top_l=rear(19.9, "upper edge along the line", 0.4),
        top_w=rear(7.0, "upper edge across the line", 0.5),
        plan_corner_r=top(2.0, "upright edges", 0.5),
        line_l=d42(17.5, "white line on top, round ends"),
        line_w=top(1.45, "white line on top; drawn 0.7", 0.3),
        end_line_w=rear(1.45, "white line down both narrow ends", 0.3),
        end_line_top=drw(11.0, "M57", "it stops here, 4.9 mm under the top", 0.4),
        blade_w=photo(7.5, "P22034-R", "blade of the carrier under the cap, along the slot", 0.5),
    ),
    look=dict(type="channel_fader"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR+TOP+M42",
        tol=0.3,
        base="panel surface; long side along x, the slot runs along y",
        solids=[
            dict(pts=WIDE, d=14, within=[dict(pts=NARROW, d=26, turn=90), dict(box=[22.1, 11.6, 20], r=2.0)], round=0.35),
            dict(box=[17.5, 1.45, 0.12], r=0.72, at=[0, 0, 15.42], colour="#f2f4f2"),
        ]
        + [
            dict(
                pts=[[R2(s * a), b] for a, b in ((11.1, 1.95), (10.62, 11.0), (10.25, 11.0), (10.6, 1.95))],
                d=1.45,
                colour="#f2f4f2",
            )
            for s in (1, -1)
        ]
        + [dict(box=[1.3, 1.55, 9.0], at=[0, s * 2.975, -6.6], colour="#9b9c98", metal=True) for s in (1, -1)],
    ),
    material="ABS",
    colour="#1b1c1f",
    finish="satin black, white printed lines",
    detail=[
        "A long saddle: both long sides fall away steeply, the top edges are round.",
        "White line with round ends along the top; a second white line runs down the middle of both narrow ends to the lower edge.",
        "It rides 1.9 mm above the panel on the blade of the fader carrier that is seen in the slot.",
        "A brown strip lies deep in the slots of the channel faders.",
    ],
    motion=dict(
        kind="slide",
        axis="along the slot",
        travel_mm=est(45, "usual for this fader; the slot is 54.6 mm and the blade 7.5 mm long", 1.5),
    ),
    mount="pushed on the blade of the fader carrier",
    refs=[
        ("CAPS", "caps, lines and slots close up"),
        ("TOP", "five caps from above"),
        ("REAR", "crossfader cap from behind, outlines through the solved camera"),
        ("DJ17", "caps from the front"),
        ("M57", "the same cap in RANE's own drawing of the TTM57mkII"),
        ("P20930", "the cap on its own"),
        ("M40", "the crossfader under it"),
    ],
    build=[
        "Take the body that the wide outline (x) and the narrow outline (y) share, round the upright edges.",
        "Lay the white line on the top and one on both narrow ends.",
        "Two legs of the blade go down into the slot.",
        "Turn it by 90 degrees for the crossfader.",
    ],
    unknown=["hollow inside"],
    maker_part="20930",
)
CAPY = {3: 293.6, 1: 294.38, 2: 293.6, 4: 293.97}
for c, x in DECKS:
    P.put(
        "fader_cap",
        f"ch{c}.fader",
        (d42(x), top(CAPY[c], "as on the maker photo, any place in the slot is right", 1.0)),
        "faders",
        f"Deck {c} fader",
        label=f"DECK {c}",
        slot=dict(x=x, y0=244.09, y1=299.21, w=3.683, r=1.8),
        scale=dict(
            x0=x - 12.7,
            x1=x + 12.7,
            y0=249.52,
            y1=293.97,
            ticks=11,
            major_every=10,
            line_mm=0.35,
            major_line_mm=0.35,
            color="#9fa1a4",
            numbers=[str(i) for i in range(10, -1, -1)],
        ),
        manual_ref="p.13",
    )
P.put(
    "fader_cap",
    "crossfader",
    (top(144.6, "as on the maker photo, any place in the slot is right", 1.0), d42(335.17)),
    "faders",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=335.17, x0=137.37, x1=189.69, w=4.063, r=2.0),
    scale=dict(
        x0=144.48,
        x1=182.57,
        y0=322.47,
        y1=347.87,
        ticks=11,
        major_every=10,
        line_mm=0.35,
        major_line_mm=0.35,
        color="#9fa1a4",
        ends=["A", "B"],
    ),
    manual_ref="p.13",
)

P.part(
    "contour_lever",
    "Contour lever: bare lever of a 20 mm slide pot, no cap",
    "lever",
    dict(
        cap=dict(
            w=top(2.3, "across the slot"),
            d=top(5.3, "along the slot", 0.25),
            h=ang(1.0, "top over the panel: 1.2 on the angled maker photo, about level on the close-ups", 0.8),
            color="#17181a",
            finish="satin",
        )
    ),
    dims=dict(
        notch_w=photo(1.45, "CONT2", "notch in the middle that splits it into two teeth", 0.3),
        notch_deep=est(2.0, "the notch goes down into the slot", 0.8),
        rib_from_middle=top(3.8, "two light ribs deep in the slot", 0.3),
        travel=pub(20, "P19595", "20 mm in the part name"),
    ),
    look=dict(type="channel_fader", cap_color="#17181a"),
    profile=dict(
        kind="solids",
        c="photo",
        src="ANGLE+TOP+CONT2",
        tol=0.5,
        base="panel surface; along the slot is y",
        solids=[
            dict(
                pts=[
                    [-2.65, -8],
                    [2.65, -8],
                    [2.65, 0.8],
                    [2.5, 1.0],
                    [0.85, 1.0],
                    [0.73, 0.8],
                    [0.73, -1.0],
                    [-0.73, -1.0],
                    [-0.73, 0.8],
                    [-0.85, 1.0],
                    [-2.5, 1.0],
                    [-2.65, 0.8],
                ],
                d=2.3,
                turn=90,
            )
        ]
        + [dict(box=[2.2, 0.7, 0.4], at=[0, s * 3.85, -5.2], colour="#6d6a66") for s in (1, -1)],
    ),
    material="plastic lever of the slide pot",
    colour="#17181a",
    finish="satin black",
    detail=[
        "There is no cap: the bare lever of the slide pot stands in the slot, its top only just over the panel.",
        "A notch splits it into two teeth.",
        "Two narrow light ribs left and right of it lie deep in the slot.",
    ],
    motion=dict(kind="slide", axis="along the slot", travel_mm=pub(20, "P19595", "20 mm in the part name")),
    refs=[
        ("CONT2", "crossfader contour close up"),
        ("CONT1", "fader contour close up"),
        ("DJ14", "crossfader contour close up"),
        ("TOP", "both from above"),
        ("P19595", "POT 20kB SLD DUAL 20mm 5x5 VERT"),
    ],
    build=["Pull the outline across the slot.", "The slot is 27.18 x 3.81 with round ends and black inside."],
    maker_part="19595",
)
for id, k, nm, lab in (
    ("fader.contour", "fader", "Fader contour", "FADER CONTOUR"),
    ("crossfader.contour", "cross", "Crossfader contour", "CROSSFADER CONTOUR"),
):
    x, y = CONTOURS[k]
    P.put(
        "contour_lever",
        id,
        (d42(x), d42(y)),
        "faders",
        nm,
        label=lab,
        orientation="horizontal",
        slot=dict(y=y, x0=R2(x - 13.59), x1=R2(x + 13.59), w=3.81, r=1.86),
        manual_ref="p.13",
    )
P.part(
    "assign_switch",
    "Crossfader assign switch: lever in a square window",
    "switch",
    dict(
        w=top(5.3, "black lever block along the window", 0.3),
        d=top(3.5, "fills the window across", 0.3),
        h=ang(0.1, "its top is level with the panel, +- 0.3", 0.4),
    ),
    dims=dict(
        opening_w=d42(7.87, "window in film and steel"),
        opening_d=d42(3.81, "window in film and steel"),
        crest_w=top(2.4, "ribbed crest in the middle", 0.4),
        step=d42(1.52, "from place to place"),
        base_deep=est(1.6, "light base left and right of the lever, read from its shade", 0.8),
    ),
    look=dict(type="switch", style="slide, 3 places", cap_color="#17181a"),
    profile=dict(
        kind="solids",
        c="photo",
        src="TOP+DJ26",
        tol=0.4,
        base="panel surface; the lever slides along x",
        solids=[
            dict(box=[12.0, 5.0, 1.0], at=[0, 0, -2.6], colour="#c9c9c4"),
            dict(box=[5.3, 3.5, 1.4], at=[0, 0, -1.7], bevel=0.15, colour="#17181a"),
        ]
        + [dict(box=[0.45, 3.3, 0.5], at=[R2(a), 0, -0.4], colour="#1f2022") for a in (-0.95, -0.32, 0.32, 0.95)],
    ),
    material="plastic",
    colour="#17181a",
    finish="satin black lever on a light base",
    detail=[
        "Three places: A left, POST in the middle, B right.",
        "The lever carries a crest of fine cross ribs in its middle; the light base of the switch is seen left and right of it.",
        "Its top is level with the panel: a finger tip moves it.",
    ],
    motion=dict(kind="slide", axis="x", travel_mm=d42(3.04, "A to B", 0.3), positions=3),
    refs=[
        ("TOP", "all four from above"),
        ("DJ26", "flat view over all four"),
        ("M13", "the maker's picture of the channel strips"),
        ("P19306", "SWITCH SLIDE 1P3T VERT"),
    ],
    build=["Light base plate 1.6 mm deep behind the window.", "Black block with four fine ribs, moved by 1.52 mm for A or B."],
    unknown=["part 19306 has no picture of its own"],
    maker_part="19306",
)
for c, x in DECKS:
    P.put(
        "assign_switch",
        f"ch{c}.assign",
        (d42(x), d42(180.23)),
        f"deck {c}",
        f"Deck {c} crossfader assign",
        label="CROSSFADER",
        positions=["A", "POST", "B"],
        manual_ref="p.13",
    )

# ---- lights ----------------------------------------------------------------------------------------------------------------
LEDZ = top(-0.7, "its face lies UNDER the panel surface (minus)", 0.5)
P.part(
    "led_lens",
    "Level light: 3 mm light pipe in a black holder",
    "lens",
    dict(dia=pub(3.0, "P19939", "3 mm in the part name"), h=LEDZ),
    dims=dict(
        opening_dia=d42(4.06, "F912 to F975"),
        holder_below=est(2.5, "the black bar that holds the pipes lies against the panel from below", 0.6),
        per_strip=pub(8, "P19939", "8 positions on one strip", 0),
        strip_pitch=d42(5.08, "from light to light"),
    ),
    look=dict(type="led", style="clear round lens in a black ring"),
    profile=dict(
        kind="solids",
        c="photo",
        src="TOP",
        tol=0.3,
        base="panel surface",
        solids=[
            dict(cyl=[4.9, 1.5], at=[0, 0, -4.0], colour="#0b0b0c"),
            dict(cyl=[3.0, 1.9], at=[0, 0, -2.6], bevel=0.1, colour="#5b5f63"),
        ],
    ),
    light=dict(colour="red, amber or green, see the meter"),
    material="clear acrylic in a black holder",
    colour="#5b5f63",
    finish="clear, looks dark grey when it is off",
    detail=[
        "Eight of them are one moulded strip behind the panel: 8 pipes in a black bar with a foam gasket (18615).",
        "Each pipe ends just under the panel surface in a 4.06 mm hole: a dark ring of half a millimetre is left round it.",
    ],
    refs=[
        ("DJ10", "two columns lit, close up"),
        ("TOP", "all sixty-four from above"),
        ("DJ4", "lights at a flat angle"),
        ("M42", "holes 4.06"),
        ("P19939", "LITEPIPE LED RND 3mm BLK/CLEAR 8 POS"),
    ],
    build=["Clear rod in the middle of the hole, black below it."],
    maker_part="19939",
)
for id, sec, nm, x in (
    ("mic1.meter", "mic 1", "Mic 1 level", 64.21),
    ("mic2.meter", "mic 2", "Mic 2 level", 69.80),
    ("ch3.meter", "deck 3", "Deck 3 level", 127.97),
    ("ch1.meter", "deck 1", "Deck 1 level", 160.98),
    ("ch2.meter", "deck 2", "Deck 2 level", 194.00),
    ("ch4.meter", "deck 4", "Deck 4 level", 227.02),
    ("main.meter_l", "main mix", "Main level, left", 240.49),
    ("main.meter_r", "main mix", "Main level, right", 251.66),
):
    made = []
    for i in range(8):
        P.place(
            "led_lens", f"{id}.light_{i + 1}", d42(x, "column"), d42(46.12 + 5.08 * i, "light 1 is the rear one"), H, face="top"
        )
        made.append(f"{id}.light_{i + 1}")
    P.control_of(
        made,
        id,
        (d42(x), d42(63.90)),
        sec,
        nm,
        "led_meter",
        w=3.0,
        d=38.56,
        h=LEDZ,
        inside=True,
        leds=dict(
            count=8,
            pitch=5.08,
            y0=46.12,
            columns=[x],
            dia=3.0,
            colors=["#ff2a1f", "#ffae2b", "#ffae2b", "#3ddc3a", "#3ddc3a", "#3ddc3a", "#3ddc3a", "#3ddc3a"],
            shape="round",
            note="from the rear: 1 red, 2 amber, 5 green",
        ),
        manual_ref="p.13, p.16",
    )
P.part(
    "control_led",
    "CONTROL light: single 3 mm light pipe",
    "led",
    dict(dia=pub(3.0, "P18170", "3 x 6 mm in the part name"), h=LEDZ),
    dims=dict(opening_dia=d42(4.06, "F908 to F911"), rod_len=pub(6.0, "P18170", "3 x 6 mm in the part name")),
    look=dict(type="led", style="clear round lens in a black ring", cap_color="#5b5f63"),
    profile=dict(
        kind="solids",
        c="photo",
        src="TOP",
        tol=0.3,
        base="panel surface",
        solids=[
            dict(cyl=[4.9, 2.0], at=[0, 0, -4.6], colour="#0b0b0c"),
            dict(cyl=[3.0, 6.0], at=[0, 0, -6.7], bevel=0.1, colour="#5b5f63"),
        ],
    ),
    light=dict(colour="#59e01c"),
    material="clear acrylic in a black base",
    colour="#5b5f63",
    finish="clear, bright green when lit",
    detail=["Shows which deck the strip beside it steers: 3 or 1 on the left, 2 or 4 on the right."],
    refs=[
        ("DJ4", "two of them close up"),
        ("TOP", "all four from above"),
        ("P18170", "LITEPIPE LED RND 3x6mm CLEAR 1 POS"),
        ("P18171", "LITEPIPE LED BASE 1 POS"),
        ("M14", "what it shows"),
    ],
    build=["Clear rod in the middle of the hole, black below it."],
    maker_part="18170, 18171",
)
for c, x in ((3, 104.90), (1, 137.92), (2, 170.94), (4, 203.96)):
    P.put(
        "control_led",
        f"ch{c}.control",
        (d42(x), d42(34.03)),
        f"deck {c}",
        f"Deck {c} is controlled",
        label="CONTROL",
        light="#59e01c",
        manual_ref="p.14",
    )

# ---- display ---------------------------------------------------------------------------------------------------------------
P.part(
    "display_lens",
    "Display lens: black ABS frame with a clear acrylic window, snapped in",
    "display",
    dict(
        w=top(44.8, "frame as seen; the drawing has 44.45", 0.3),
        d=top(30.4, "frame as seen; the drawing has 29.64", 0.4),
        h=top(0.4, "about level with the panel, 0 to 0.5 over it", 0.4),
    ),
    dims=dict(
        opening_w=d42(46.48, "opening in film and steel"),
        opening_d=d42(31.75, "opening in film and steel"),
        opening_corner_r=d42(2.17),
        corner_r=top(1.5, "frame", 0.3),
        window_w=top(36.6, "clear window", 0.3),
        window_d=top(19.5, "clear window", 0.3),
        window_corner_r=top(1.2, "clear window", 0.3),
        window_from_rear_edge=top(3.8, "the window lies nearer to the rear edge of the frame", 0.4),
        lens_thickness=est(2.5, "V825 is the plastic, its thickness is not in the name", 1.0),
    ),
    look=dict(
        type="display",
        style="black frame, clear window, OLED under it",
        screen_w=36.6,
        screen_d=19.5,
        text_color="#e9f29a",
        lines=["LP FILTER HI", "BPM:120 *  4:1", "2000 ms"],
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="TOP+DJ2",
        tol=0.4,
        base="panel surface",
        solids=[
            dict(
                xy=rrect(-22.4, -15.2, 22.4, 15.2, 1.5),
                holes=[rrect(-18.05, -11.4, 18.55, 8.1, 1.2)],
                h=2.4,
                at=[0, 0, -2.0],
                colour="#141415",
            ),
            dict(box=[36.6, 19.5, 2.2], r=1.2, at=[0.25, -1.65, -2.0], colour="#060607"),
        ],
    ),
    light=dict(colour="#e9f29a"),
    material="acrylic window in an ABS frame",
    colour="#141415",
    finish="frame satin black, window glossy",
    detail=[
        "The frame lies in its opening with a dark gap of about 0.7 mm all round.",
        "The window is printed black round the lit field; a fine light line shows its bevelled edge.",
        "Under it lies a 1.54 in OLED: pale yellow letters on black, three lines and a bar.",
    ],
    refs=[
        ("DJ2", "display close up"),
        ("OLED", "lit in the dark"),
        ("OLED2", "lit with its bar"),
        ("TOP", "from above"),
        ("M19", "what it shows"),
        ("P19723", "LENS ACRYLIC V825 CLEAR / BASE ABS BLK (1.54in OLED) SNAP IN"),
    ],
    build=["Black frame with a clear window.", "Black screen 2 mm under it with the letters."],
    unknown=["thickness of the acrylic"],
    maker_part="19723",
)
P.put(
    "display_lens",
    "fx.display",
    (top(67.2, "middle of the frame", 0.3), top(154.0, "middle of the frame", 0.3)),
    "flexfx",
    "Effect display",
    manual_ref="p.17, p.19",
)
P.part(
    "oled",
    "OLED module 1.54 in under the lens",
    "display",
    dict(
        w=pub(34.99, "P19176", "1.54 in across the corners and two to one: 35.0 x 17.5 of light", 0.3),
        d=pub(17.50, "P19176", "the same", 0.3),
        h=est(1.5, "usual thickness of such a glass", 0.5),
    ),
    look=dict(type="label"),
    profile=dict(
        kind="solids",
        c="pub",
        src="P19176",
        tol=0.5,
        base="its underside",
        solids=[dict(box=[34.99, 17.5, 1.5], colour="#070708")],
    ),
    material="glass",
    colour="#070708",
    finish="black glass, pale yellow light",
    refs=[("P19176", "LED SCREEN DISPLAY 1.54 in"), ("OLED", "lit in the dark"), ("DJ2", "close up")],
    build=["Black glass under the window; draw the letters on it."],
    unknown=["outline of the glass round the lit field"],
    maker_part="19176",
)
P.place(
    "oled",
    "oled",
    top(67.25, "middle of the lit field", 0.4),
    top(152.15, "middle of the lit field", 0.4),
    est(83.6, "under the lens", 1.0),
)

# ---- headphone socket in the top panel -------------------------------------------------------------------------------------
P.part(
    "phones_top",
    "Headphone socket 1/4 in in the top panel",
    "socket",
    dict(dia=ang(9.5, "threaded nose", 0.3), h=ang(4.0, "nose over the panel", 0.3)),
    dims=dict(opening_dia=d42(10.54, "F905"), hole_dia=ang(6.4, "hole", 0.3), nose_dia_drawn=d42(9.78, "F1246")),
    look=dict(type="socket", style="jack_6.35"),
    profile=dict(
        kind="solids",
        c="photo",
        src="ANGLE+DJ13",
        tol=0.3,
        base="panel surface",
        solids=[
            dict(
                rz=[[3.2, -4], [4.75, -4], [4.75, 3.6], [4.35, 4.0], [3.5, 4.0], [3.2, 3.6], [3.2, -4]],
                colour="#c9cbcd",
                metal=True,
            ),
            dict(cyl=[6.4, 0.5], at=[0, 0, -3.5], colour="#030303"),
        ],
    ),
    material="nickel-plated brass",
    colour="#c9cbcd",
    finish="bright nickel",
    detail=["The same socket as in the front wall, standing upright in the panel."],
    refs=[
        ("DJ13", "socket and nut close up"),
        ("TOP", "from above"),
        ("ANGLE", "height"),
        ("P19705", "JACK 1/4in PHONE ST NS TH RA CVR"),
    ],
    build=["Turn the thread tube, black inside."],
    maker_part="19705",
)
P.put(
    "phones_top",
    "phones.jack_top",
    (d42(18.09, "F905"), d42(339.19, "F905")),
    "phones",
    "Headphones 1/4 in, on top",
    label="PHONES",
    manual_ref="p.13",
)
HEX = lambda af, a0=0: [
    [R2(af / math.sqrt(3) * math.cos(math.radians(a0 + 60 * i))), R2(af / math.sqrt(3) * math.sin(math.radians(a0 + 60 * i)))]
    for i in range(6)
]
P.part(
    "nut_38",
    "Decor nut 3/8 in of the headphone sockets",
    "other",
    dict(w=ang(14.66, "across the corners", 0.3), d=ang(12.7, "across the flats", 0.3), h=ang(2.3, "height", 0.3)),
    dims=dict(hole_dia=ang(9.6, "thread", 0.3)),
    look=dict(type="nut"),
    profile=dict(
        kind="solids",
        c="photo",
        src="ANGLE+DJ13",
        tol=0.3,
        base="panel or wall",
        solids=[dict(xy=HEX(12.7), holes=[circle(0, 0, 9.6, 30)], h=2.3, colour="#c9cbcd", metal=True)],
    ),
    material="nickel-plated brass",
    colour="#c9cbcd",
    finish="bright nickel, small bevel on the corners",
    refs=[("DJ13", "nut of the upper socket close up"), ("LEFT", "nut of the front socket"), ("P681", "NUT HEX 3/8in DECOR")],
    build=["Hexagon with a hole, corners bevelled."],
    maker_part="681",
)
P.place("nut_38", "phones.jack_top.nut", d42(18.09), d42(339.19), H)


# ---- rear wall: sockets (own x runs to the right as one looks at the wall, own y down) ---------------------------------------------
def rp(id, part, sec, nm, x, z, lab=None, sub=None, ref="p.11", **kw):
    P.put(
        part,
        id,
        (r7(x), r7(R2(z + Z0), "above the desk; +6.35 foot")),
        sec,
        nm,
        face="rear",
        face_y=Y0,
        manual_ref=ref,
        **({} if lab is None else dict(label=lab)),
        **({} if sub is None else dict(sublabel=sub)),
        **kw,
    )


RO = photo(6.4, "REARANGLE+M42", "front edge of the barrel; drawn 6.63, photos 5.2 to 6.4", 0.7)
for id, nm, c, cn in (
    ("rca_white", "RCA socket, gold, white insert (left)", "#eeeeea", "white"),
    ("rca_red", "RCA socket, gold, red insert (right)", "#bf2a22", "red"),
    ("rca_orange", "RCA socket, gold, orange insert (S/PDIF)", "#e8741c", "orange"),
):
    P.part(
        id,
        nm,
        "socket",
        dict(dia=rear(8.1, "barrel; drawn 8.3"), protrude=RO),
        dims=dict(
            wall_hole_dia=r7(11.1),
            shield_ring_dia=r7(10.49, "bright ring in the wall hole"),
            insert_dia=r7(6.1, "plastic insert"),
            hole_dia=r7(3.43, "pin hole"),
        ),
        look=dict(type="socket", style="rca", insert_color=c),
        profile=dict(
            kind="solids",
            c="photo",
            src="REAR+M7",
            tol=0.4,
            base="face of the rear wall",
            solids=[
                dict(
                    rz=[[4.05, -0.6], [5.25, -0.6], [5.25, 0.3], [4.9, 0.5], [4.05, 0.5], [4.05, -0.6]],
                    colour="#b9bbbd",
                    metal=True,
                )
            ]
            + [
                dict(
                    box=[1.0, 2.0, 2.0],
                    at=[R2(5.1 * math.sin(math.radians(a))), R2(5.1 * math.cos(math.radians(a))), -0.4],
                    turn=-a,
                    cut=True,
                )
                for a in (45, 135, 225, 315)
            ]
            + [
                dict(rz=[[3.1, 0], [4.05, 0], [4.05, 6.0], [3.75, 6.4], [3.1, 6.2], [3.1, 0]], colour="#c9a55c", metal=True),
                dict(rz=[[1.715, 0], [3.1, 0], [3.1, 5.4], [2.8, 5.7], [1.95, 5.7], [1.715, 5.4], [1.715, 0]], colour=c),
                dict(cyl=[3.43, 0.4], at=[0, 0, 2.0], colour="#030303"),
            ],
        ),
        material="gold-plated brass, plastic insert",
        colour="#c9a55c",
        finish="bright gold, satin insert",
        detail=[
            (
                "Four sockets stand on one nickel shield plate: it shows as a bright ring in every wall hole, with small notches."
                if cn != "orange"
                else "A single socket: only the two S/PDIF sockets carry orange inserts."
            ),
            f"The insert is {cn}; it ends half a millimetre inside the barrel.",
        ],
        refs=[
            ("REAR", "all fourteen from behind"),
            ("DJ5" if cn != "orange" else "DJ3", "close up"),
            ("M7", "places and sizes"),
            (
                "P12058" if cn != "orange" else "P19307",
                "the socket on its own" if cn != "orange" else "JACK RCA 1sta GOLD RA ORG",
            ),
            ("M11", "what they are"),
        ],
        build=["Turn shield ring and barrel, cut the small notches.", "Put the insert in, leave the pin hole black."],
        maker_part="12058" if cn != "orange" else "19307",
    )
for x, zz, sec, a, nm, lab in (
    (154.711, (60.367, 46.371), "session", "session.out", "Session out", "OUT"),
    (140.716, (60.367, 46.371), "session", "session.in", "Session in", "IN"),
    (122.707, (60.367, 46.371), "aux", "aux.in", "Aux in", "IN"),
    (98.298, (27.686, 13.665), "analog inputs", "input4", "Analog input 4", "4"),
    (84.302, (27.686, 13.665), "analog inputs", "input2", "Analog input 2", "2"),
    (69.875, (27.686, 13.665), "analog inputs", "input1", "Analog input 1", "1"),
    (55.88, (27.686, 13.665), "analog inputs", "input3", "Analog input 3", "3"),
):
    for s, z, p in (("left", zz[0], "rca_white"), ("right", zz[1], "rca_red")):
        rp(f"{a}_{s}", p, sec, f"{nm}, {s}", x, z, s[0].upper(), lab)
rp("spdif.out", "rca_orange", "s/pdif session", "S/PDIF session out", 196.977, 14.554, "OUT", "SESSION")
rp("spdif.in", "rca_orange", "s/pdif session", "S/PDIF session in", 181.737, 14.554, "IN", "SESSION")
P.part(
    "jack_quarter",
    "1/4 in socket, black plastic with a threaded nose",
    "socket",
    dict(dia=rear(10.9, "nose; drawn 10.8"), protrude=photo(7.3, "REARANGLE+M42", "drawn 6.63, photo 7.9", 0.8)),
    dims=dict(hole_dia=rear(6.7, "black hole"), depth_inside=est(30, "usual for a 1/4 in jack", 4)),
    look=dict(type="socket", style="jack_6.35"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR+REARANGLE",
        tol=0.5,
        base="face of the rear wall",
        solids=[
            dict(rz=[[3.35, -1], [5.45, -1], [5.45, 6.6], [4.9, 7.3], [4.1, 7.3], [3.35, 6.6], [3.35, -1]], colour="#161618"),
            dict(cyl=[6.7, 0.6], at=[0, 0, 1.0], colour="#030303"),
        ],
    ),
    material="black plastic",
    colour="#161618",
    finish="satin black, turned thread, round edge at the mouth",
    refs=[
        ("REAR", "six sockets"),
        ("DJ3", "booth and loop sockets close up"),
        ("M7", "places"),
        ("P7473", "the jack on its own"),
        ("M11", "what they are"),
    ],
    build=["Turn the nose, close the hole with black inside.", "Cut a fine thread or show it as rings."],
    maker_part="7473",
)
P.part(
    "jack_nut",
    "Decor hex nut of the 1/4 in sockets",
    "other",
    dict(w=r7(15.7, "across the corners"), hgt=r7(13.9, "across the flats"), protrude=drw(1.4, "M42", "height", 0.4)),
    dims=dict(hole_dia=est(11.0, "thread", 0.3), hidden_dia=est(16.0, "nothing is seen behind it", 1.0)),
    look=dict(type="nut"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M7+M42",
        tol=0.3,
        base="face of the rear wall",
        solids=[dict(xy=HEX(13.9), holes=[circle(0, 0, 11.0, 30)], h=1.4, colour="#cfd1d3", metal=True)],
    ),
    material="nickel-plated brass",
    colour="#cfd1d3",
    finish="bright nickel, thin bevel on both faces",
    detail=["Every nut stands at its own angle."],
    refs=[("REAR", "six nuts"), ("DJ3", "nuts close up"), ("M7", "sizes"), ("P3088", "the nut on its own")],
    build=["Hexagon with a hole, thin bevel."],
    maker_part="3088",
)
for k, (id, x, z) in enumerate(JACKS):
    sec, nm, lab = (
        ("booth out", "Booth out, " + id.split(".")[1], "LEFT" if "left" in id else "RIGHT")
        if id.startswith("booth")
        else ("flexfx loop", "FlexFX loop " + id.split(".")[1].replace("_", ", "), "LEFT" if "left" in id else "RIGHT")
    )
    rp(id, "jack_quarter", sec, nm, x, z, lab, None if id.startswith("booth") else ("RETURN" if "return" in id else "SEND"))
    P.place("jack_nut", id + ".nut", r7(x), Y0, r7(R2(z + Z0)), face="rear", rot=(11 * k) % 60)
P.part(
    "xlr_male",
    "MAIN OUT socket: XLR male, round, black",
    "socket",
    dict(dia=r7(22.1, "round front"), protrude=photo(1.6, "REARANGLE", "collar over the wall", 0.8)),
    dims=dict(
        ring_dia=r7(18.1, "inner ring"),
        bore_dia=r7(16.51, "hole for the plug"),
        pin_dia=est(2.4, "usual XLR pin", 0.2),
        pin_circle_dia=est(8.6, "read from the rear photo", 0.6),
    ),
    look=dict(type="socket", style="xlr_male"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M7",
        tol=0.4,
        base="face of the rear wall",
        solids=[
            dict(
                rz=[[8.255, -1], [11.05, -1], [11.05, 1.1], [10.6, 1.6], [9.05, 1.6], [8.255, 1.0], [8.255, -1]], colour="#121213"
            ),
            dict(cyl=[16.51, 0.4], at=[0, 0, -12], colour="#0a0a0b"),
        ]
        + [
            dict(cyl=[2.4, 11.0], at=[R2(a), R2(b), -11.8], bevel=0.6, colour="#d3b063", metal=True)
            for a, b in ((-3.75, -2.0), (3.75, -2.0), (0, 3.9))
        ],
    ),
    material="black plastic with gold-plated pins",
    colour="#121213",
    finish="satin black, bright gold pins",
    refs=[("REAR", "both sockets"), ("DJ3", "close up"), ("M7", "circles"), ("M11", "balanced XLR, pin 2 hot")],
    build=["Round collar, deep black bore, three gold pins."],
    standard="XLR 3 pin male",
    unknown=["maker part number: not in the shop list"],
)
for id, x, z in XLRS:
    rp(id, "xlr_male", "main out", "Main out, " + id.split(".")[1], x, z, "LEFT" if "left" in id else "RIGHT", "MAIN OUT")
P.part(
    "mic_combo",
    "MIC input: XLR and 1/4 in combination socket",
    "socket",
    dict(dia=r7(24.13, "black ring"), protrude=photo(5.3, "REARANGLE+M42", "front of the ring", 0.8)),
    dims=dict(
        opening_dia=r7(19.81, "opening of the ring"),
        inner_dia=r7(14.3, "inner face with the 1/4 in hole"),
        tab_w=rear(11.1, "metal PUSH tab", 0.4),
        tab_h=rear(8.9, "metal PUSH tab with its neck", 0.6),
        tab_above_middle=rear(13.4, "middle of the tab over the middle of the socket", 0.5),
        tab_out=photo(8.2, "REARANGLE", "how far it stands out", 1.5),
    ),
    look=dict(type="socket", style="xlr_combo"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR+REARANGLE+M7",
        tol=0.6,
        base="face of the rear wall",
        solids=[
            dict(rz=[[9.9, 0], [11.9, 0], [11.73, 4.7], [11.2, 5.3], [9.9, 5.3], [9.9, 0]], colour="#111112"),
            dict(cyl=[19.81, 0.5], colour="#060606"),
            dict(cyl=[14.3, 1.6], at=[0, 0, 0.5], colour="#161617"),
            dict(cyl=[6.5, 0.2], at=[0, 0, 2.05], colour="#020202"),
        ]
        + [dict(cyl=[2.6, 0.15], at=[R2(a), R2(b), 2.08], colour="#020202") for a, b in ((-5.0, -2.2), (5.0, -2.2), (0, 5.4))]
        + [
            dict(box=[4.8, 5.0, 1.2], at=[0, -11.0, 5.3], colour="#a7a49c", metal=True),
            dict(box=[11.1, 6.4, 1.2], at=[0, -14.4, 6.6], bevel=0.3, colour="#b3b0a8", metal=True),
        ],
    ),
    material="black plastic with a steel lever",
    colour="#111112",
    finish="satin black, bright steel tab with the word PUSH",
    detail=["The steel tab over the ring opens the lock of the XLR plug.", "Three XLR holes round the 1/4 in hole."],
    refs=[
        ("REAR", "both sockets"),
        ("DJ5", "both close up"),
        ("M7", "places and circles"),
        ("REARANGLE", "ring and tab from the side"),
        ("M11", "combination TRS / XLR jacks"),
    ],
    build=["Ring, sunk black face with three pin holes and the jack hole.", "Steel tab on a neck above it."],
    unknown=["pin places are the standard ones of such a socket, not measured"],
)
for id, x, z in COMBOS:
    rp(id, "mic_combo", "mic inputs", f"Mic {id[3]} input, XLR or 1/4 in", x, z, f"MIC {id[3]}")
P.part(
    "ground_post",
    "Phono ground post",
    "terminal",
    dict(
        dia=photo(12.0, "REAR+P19208", "knurled nut; drawn 11.2", 0.5),
        protrude=pub(
            16.5, "M42", "the drawing says .65 in (1.6 cm) projection for posts; 17 to 19 on photos with the nut opened"
        ),
    ),
    dims=dict(
        hub_dia=drw(9.8, "M42", "knurled hub at the wall", 0.4),
        hub_len=drw(4.5, "M42", "", 0.4),
        neck_dia=drw(9.19, "M42", "smooth neck", 0.3),
        nut_len=drw(5.7, "M42", "", 0.4),
        face_dia=rear(10.2, "flat front", 0.4),
    ),
    look=dict(type="terminal", style="knurled thumb nut"),
    profile=dict(
        kind="revolve",
        c="photo",
        src="REAR+M42+P19208",
        tol=0.4,
        base="face of the rear wall",
        rz=[[0, 0], [4.9, 0], [4.9, 4.5], [4.6, 4.9], [4.6, 10.6], [5.6, 10.9], [6.0, 11.3], [6.0, 16.1], [5.1, 16.5], [0, 16.5]],
    ),
    material="nickel-plated brass",
    colour="#b9b6ae",
    finish="nickel, fine knurl on hub and nut, flat satin front",
    detail=[
        "Three bodies from the side: knurled hub at the wall, smooth neck, wide knurled nut.",
        "The nut turns: a ground wire goes under it.",
    ],
    refs=[
        ("REAR", "both posts"),
        ("DJ5", "both close up"),
        ("P19208", "nut, hub and screw on their own"),
        ("M42", "both from above, with their length"),
    ],
    build=["Turn the outline.", "Knurl hub and nut finely."],
    unknown=["number of ridges of the knurl"],
    maker_part="19208",
)
for i, (x, z) in enumerate(POSTS, 1):
    rp(f"ground.{i}", "ground_post", "phono grounds", f"Phono ground {i}", x, z, None, "PHONO GROUNDS" if i == 2 else None)
for id, w, lv, off, nm, travel in (
    ("slide_wide", 5.71, 2.22, 1.07, "PH / CD slide switch in the rear wall", 2.1),
    ("slide_mic", 5.08, 2.22, -1.02, "Slide switch of the mic inputs in the rear wall", 2.0),
):
    P.part(
        id,
        nm,
        "switch",
        dict(
            w=r7(w, "slot in the wall"),
            hgt=r7(2.54, "slot in the wall"),
            protrude=est(0.3, "the white lever ends about level with the wall", 0.6),
        ),
        dims=dict(lever_w=r7(lv, "white lever"), lever_h=r7(1.94, "white lever"), travel=r7(travel, "end to end", 0.4)),
        look=dict(type="switch", style="slide", cap_color="#e4e3dc"),
        profile=dict(
            kind="solids",
            c="drw",
            src="M7+REAR",
            tol=0.3,
            base="face of the rear wall",
            solids=[
                dict(box=[w, 2.54, 0.04], colour="#040404"),
                dict(box=[lv, 1.94, 0.3], at=[-off, 0, 0], bevel=0.1, colour="#e4e3dc"),
            ],
        ),
        material="plastic lever behind a slot in the steel wall",
        colour="#e4e3dc",
        finish="matt off-white",
        detail=["Two positions; a pen tip moves it."],
        motion=dict(kind="slide", axis="left and right", travel_mm=r7(travel, "end to end", 0.4)),
        refs=[("REAR", "all six switches"), ("DJ5", "close up"), ("M7", "places and sizes"), ("M11", "what they switch")],
        build=["Black slot, white lever block at one end."],
        unknown=["maker part number"],
    )
for id, x, z, w in SLIDES:
    ph = w > 5.5
    rp(
        id,
        "slide_wide" if ph else "slide_mic",
        "analog inputs" if ph else "mic inputs",
        f"Input {id[5]}: PH / CD" if ph else ("Mic 1 phantom power: OFF / +48" if "phantom" in id else "Mic 2: MIC / LINE"),
        x,
        z,
        "PH - CD" if ph else ("OFF - +48" if "phantom" in id else "MIC - LINE"),
    )
P.part(
    "power_inlet",
    "Power inlet with rocker switch, lying on its side",
    "socket",
    dict(
        w=r7(39.81, "black frame", 0.3),
        hgt=r7(32.69, "black frame", 0.3),
        protrude=photo(2.3, "REARANGLE", "frame over the wall", 0.5),
    ),
    dims=dict(
        frame_r=r7(1.52, "corners"),
        well_w=rear(14.5, "switch well"),
        well_h=rear(28.8, "switch well"),
        rocker_w=r7(12.43, "rocker"),
        rocker_h=r7(25.9, "rocker"),
        inlet_w=r7(16.12, "opening for the plug"),
        inlet_h=r7(23.88, "opening for the plug"),
        inlet_cut=r7(5.1, "two cut corners on the side of the switch", 0.4),
        switch_to_inlet=r7(18.57, "middle to middle"),
    ),
    look=dict(type="socket", style="iec_c14 with rocker"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M7+REAR",
        tol=0.3,
        base="face of the rear wall",
        solids=[
            dict(
                xy=rrect(-19.905, -16.345, 19.905, 16.345, 1.52),
                holes=[
                    rrect(-17.27, -14.4, -2.77, 14.4, 0.8),
                    [[0.49, -6.84], [5.59, -11.94], [16.61, -11.94], [16.61, 11.94], [5.59, 11.94], [0.49, 6.84]],
                ],
                h=2.3,
            ),
            dict(box=[14.5, 28.8, 0.3], at=[-10.02, 0, -0.4], colour="#060606"),
            dict(box=[16.2, 23.9, 0.3], at=[8.55, 0, -9.0], colour="#050505"),
            dict(
                side=[[-12.95, -0.2], [12.95, -0.2], [12.95, 1.4], [0, 0.5], [-12.95, 2.9]],
                w=12.43,
                at=[-10.02, 0, 0],
                colour="#111112",
            ),
        ]
        + [
            dict(box=[2.0, 4.0, 7.5], at=[a, b, -8.8], turn=90, colour="#d8d8d6", metal=True)
            for a, b in ((4.74, 0), (10.26, -6.93), (10.26, 6.9))
        ],
    ),
    material="black plastic",
    colour="#1a1a1c",
    finish="satin black; white O and I on the rocker",
    detail=[
        "Lies on its side: the switch is on the left as one looks at the wall from behind, the mouth for the plug on the right.",
        "O stands at the lower end of the rocker, I at the upper end.",
        "The two cut corners of the mouth and the earth pin are on the side of the switch.",
    ],
    refs=[
        ("REAR", "frame, rocker, pins"),
        ("DJ3", "close up"),
        ("M7", "sizes"),
        ("P19071", "PLUG IEC PWR 250V 10A PNL SWITCH .050thk"),
    ],
    build=["Frame with two openings.", "Rocker in the left one, three flat pins in the right one."],
    standard="IEC 60320 C14 inlet",
    maker_part="19071",
)
rp("power.inlet", "power_inlet", "power", "Power inlet and switch", *INLET, None, "100-240V~ 50/60 Hz 12 WATTS")
P.part(
    "usb_b",
    "USB type B socket, orange inside",
    "socket",
    dict(
        w=r7(12.0, "plated shell in its opening of 12.70", 0.4),
        hgt=r7(10.6, "plated shell in its opening of 11.18", 0.4),
        protrude=est(0.3, "the shell ends about level with the wall", 0.5),
    ),
    dims=dict(
        wall_opening_w=r7(12.70),
        wall_opening_h=r7(11.18),
        opening_w=est(8.45, "USB type B standard mouth", 0.2),
        opening_h=est(7.78, "USB type B standard mouth", 0.2),
        tongue_w=est(5.6, "USB type B standard", 0.2),
        tongue_h=est(3.18, "USB type B standard", 0.2),
    ),
    look=dict(type="socket", style="usb_b"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M7+REAR",
        tol=0.4,
        base="face of the rear wall",
        solids=[
            dict(
                xy=rrect(-6.0, -5.3, 6.0, 5.3, 0.4, 2),
                holes=[[[-4.22, 3.89], [4.22, 3.89], [4.22, -2.26], [2.59, -3.89], [-2.59, -3.89], [-4.22, -2.26]]],
                h=1.2,
                at=[0, 0, -0.9],
                colour="#b9bbbd",
                metal=True,
            ),
            dict(box=[8.45, 7.78, 0.2], at=[0, 0, -6.0], colour="#c4571a"),
            dict(box=[5.6, 3.18, 5.6], at=[0, 0, -6.0], colour="#e8741c"),
        ],
    ),
    material="plated steel shell, orange plastic inside",
    colour="#b9bbbd",
    finish="bright shell, satin orange plastic",
    refs=[("REAR", "both sockets"), ("DJ3", "close up"), ("M7", "places"), ("P17448-R", "JACK USB 4P RA ORG SHIELD CASE")],
    build=["Shell with the usual type B opening, two upper corners cut.", "Orange floor and tongue."],
    standard="USB type B",
    maker_part="17448-R",
)
for id, x, z in USBS:
    rp(id, "usb_b", "usb", f"USB {id[4].upper()}", x, z, f"USB {id[4].upper()}")
P.part(
    "usb_led",
    "USB light",
    "led",
    dict(dia=r7(2.8, "hole and lens"), protrude=est(0.2, "light pipe about level with the wall", 0.4)),
    look=dict(type="lamp"),
    profile=dict(
        kind="revolve", c="drw", src="M7", tol=0.3, base="face of the rear wall", rz=[[0, 0], [1.4, 0], [1.3, 0.15], [0, 0.2]]
    ),
    light=dict(colour="#2f6bff"),
    material="clear plastic",
    colour="#c9ced6",
    finish="clear, blue when a computer is connected",
    refs=[("M7", "places"), ("REAR", "beside both USB sockets")],
    build=["Clear disc in its hole."],
)
for id, x, z in USBLED:
    rp(id, "usb_led", "usb", f"USB {id[4].upper()} light", x, z, light="#2f6bff")
P.part(
    "wall_screw",
    "Pan head screw in the rear wall",
    "screw",
    dict(dia=rear(5.0, "head", 0.4), h=est(9.6, "head 1.7 and a thread of 5/16 in", 0.8)),
    dims=dict(head_h=est(1.7, "usual for this pan head", 0.3), cross_w=r7(2.53, "cross")),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR+M7",
        tol=0.4,
        base="tip of the thread, 7.94 inside the wall",
        solids=[
            dict(rz=[[0, 0], [1.0, 0.6], [1.45, 1.6], [1.45, 7.94], [2.5, 7.94], [2.5, 8.7], [2.1, 9.35], [1.2, 9.6], [0, 9.64]])
        ]
        + CROSS(2.53, 0.7, 9.7, 1.2),
    ),
    material="steel, black zinc",
    colour="#141416",
    finish="satin black, cross recess",
    refs=[("M7", "fifteen screws"), ("REAR", "all from behind"), ("DJ5", "close up")],
    build=["Turn the head, cut the cross."],
    unknown=["screw type and length"],
)
for i, (x, z, w) in enumerate(
    (
        (211.71, 63.04, "main out"),
        (191.90, 43.23, "main out"),
        (186.82, 63.04, "main out"),
        (167.00, 43.23, "main out"),
        (147.70, 53.14, "session sockets"),
        (115.70, 53.14, "aux sockets"),
        (62.87, 20.65, "analog inputs"),
        (91.29, 20.65, "analog inputs"),
        (189.97, 21.44, "S/PDIF out"),
        (174.73, 21.44, "S/PDIF in"),
        (228.47, 14.28, "USB"),
        (42.88, 67.16, "mic 1"),
        (22.91, 44.15, "mic 1"),
        (42.88, 34.47, "mic 2"),
        (22.91, 11.46, "mic 2"),
    ),
    1,
):
    P.place("wall_screw", f"rear_screw_{i}", r7(x, w), Y0 + 7.94, r7(R2(z + Z0), w), face="rear", rot=(23 * i) % 90, note=w)

# ---- front wall ------------------------------------------------------------------------------------------------------------
P.part(
    "phones_quarter",
    "Headphones socket 1/4 in in the front wall",
    "socket",
    dict(dia=fr(9.5, "threaded nose", 0.3), protrude=fr(4.2, "nose over the front plate", 0.4)),
    dims=dict(hole_dia=fr(6.4, "hole", 0.3)),
    look=dict(type="socket", style="jack_6.35"),
    profile=dict(
        kind="solids",
        c="photo",
        src="LEFT+ANGLE",
        tol=0.4,
        base="face of the front plate",
        solids=[
            dict(
                rz=[[3.2, -4], [4.75, -4], [4.75, 3.8], [4.35, 4.2], [3.5, 4.2], [3.2, 3.8], [3.2, -4]],
                colour="#c9cbcd",
                metal=True,
            ),
            dict(cyl=[6.4, 0.5], at=[0, 0, -3.5], colour="#030303"),
        ],
    ),
    material="nickel-plated brass",
    colour="#c9cbcd",
    finish="bright nickel",
    refs=[
        ("LEFT", "socket at the left end of the front"),
        ("FRONTU", "front of a used unit"),
        ("FRONT", "front of a real unit"),
        ("P19705", "JACK 1/4in PHONE ST NS TH RA CVR"),
    ],
    build=["Turn the thread tube, black inside."],
    maker_part="19705",
)
P.put(
    "phones_quarter",
    "phones.jack_quarter",
    (fr(18.1, "", 0.4), fr(29.45, "above the desk", 0.4)),
    "phones",
    "Headphones 1/4 in",
    face="front",
    face_y=Y1,
    label="PHONES",
    manual_ref="p.13",
)
P.place("nut_38", "phones.jack_quarter.nut", fr(18.1, "", 0.4), Y1, fr(29.45, "", 0.4), face="front", rot=12)
P.part(
    "phones_mini",
    "Headphones socket 3.5 mm",
    "socket",
    dict(dia=ang(6.0, "nickel nose", 0.3), protrude=fr(2.2, "nose over the front plate", 0.8)),
    dims=dict(hole_dia=ang(3.6, "hole", 0.3), wall_hole_dia=ang(7.0, "dark gap round the nose", 0.4)),
    look=dict(type="socket", style="jack_3.5"),
    profile=dict(
        kind="solids",
        c="photo",
        src="LEFT+ANGLE",
        tol=0.5,
        base="face of the front plate",
        solids=[
            dict(rz=[[1.8, -4], [3.0, -4], [3.0, 1.9], [2.7, 2.2], [1.8, 2.2], [1.8, -4]], colour="#c4c6c8", metal=True),
            dict(cyl=[3.6, 0.3], at=[0, 0, -3.5], colour="#030303"),
        ],
    ),
    material="nickel-plated brass",
    colour="#c4c6c8",
    finish="bright nickel",
    detail=["No nut in front of the wall: the nose stands in a hole of 7 mm."],
    refs=[
        ("LEFT", "socket at the left end of the front"),
        ("FRONTU", "front of a used unit"),
        ("ANGLE", "nose and hole"),
        ("P16924", "JACK 3.5mm PHONE ST NS NT RA SHIELD"),
    ],
    build=["Turn the nose, black inside."],
    maker_part="16924",
)
P.put(
    "phones_mini",
    "phones.jack_mini",
    (fr(24.3, "", 0.4), fr(45.0, "above the desk", 0.4)),
    "phones",
    "Headphones 3.5 mm",
    face="front",
    face_y=Y1,
    label="PHONES",
    manual_ref="p.13",
)
P.part(
    "front_screw",
    "Screw in the front wall beside the headphone sockets",
    "screw",
    dict(dia=fr(5.0, "head", 0.6), h=est(9.6, "as the screws of the rear wall", 1.0)),
    dims=dict(cross_w=est(2.5, "as the screws of the rear wall", 0.4)),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        c="photo",
        src="LEFT",
        tol=0.5,
        base="tip of the thread, 7.94 inside the wall",
        solids=[
            dict(rz=[[0, 0], [1.0, 0.6], [1.45, 1.6], [1.45, 7.94], [2.5, 7.94], [2.5, 8.7], [2.1, 9.35], [1.2, 9.6], [0, 9.64]])
        ]
        + CROSS(2.53, 0.7, 9.7, 1.2),
    ),
    material="steel, black zinc",
    colour="#141416",
    finish="satin black, cross recess",
    refs=[("LEFT", "both screws"), ("FRONT", "both on a real unit"), ("FRONTU", "front of a used unit")],
    build=["Turn the head, cut the cross."],
    unknown=["screw type and length"],
)
for i, (x, z) in enumerate(((24.44, 54.68), (24.09, 16.10)), 1):
    P.place("front_screw", f"front_screw_{i}", fr(x), Y1 - 7.94, fr(z, "above the desk"), face="front", rot=31 * i)

# ---- labels on the underside -------------------------------------------------------------------------------------------------
LABELS = [
    (
        "label_ground",
        "Label: ground lift and text",
        102,
        204,
        2,
        28,
        "white print on black (est)",
        "#d9d9d6",
        "1.125 x 4 in, 21229 in the parts list",
    ),
    ("label_text", "Label: notes", 111, 200, 28, 54, "print", "#d9d9d6", ""),
    ("label_ul", "Label: UL caution", 113, 197, 55, 77, "print", "#d9d9d6", "3.25 x 0.875 in, 21994 in the parts list"),
    ("label_marks", "Label: approval marks", 123, 189, 78, 92, "print", "#d9d9d6", ""),
    ("label_small", "Label: one line", 138, 177, 92, 105, "print", "#d9d9d6", ""),
    ("label_serial", "Label: serial number with bar code", 121, 185, 105, 140, "print", "#ececea", ""),
    ("label_date", "Label: below the serial number", 121, 162, 140, 160, "print", "#ececea", ""),
]
for id, nm, x0, x1, y0, y1, fin, c, how in LABELS:
    P.part(
        id,
        nm,
        "label",
        dict(
            w=low(x1 - x0, how or "read on the picture from below", 2),
            d=low(y1 - y0, how or "read on the picture from below", 2),
            h=est(0.1, "printed foil", 0.05),
        ),
        look=dict(type="label"),
        material="printed foil",
        colour=c,
        finish=fin,
        refs=[("BOTTOM", "the labels of a used unit"), ("SPEC", "power data")],
        build=["Flat foil on the bottom; leave signs, maker name and serial number blank."],
        unknown=["its words: the picture is too coarse"],
    )
    P.place(id, id, low((x0 + x1) / 2), low((y0 + y1) / 2), Z0, face="bottom")

# ---- printing on the top -----------------------------------------------------------------------------------------------------
WHITE, GREY, GREENP, ORANGEP, REDP = "#e8eaea", "#9fa1a4", "#00ac5b", "#f68b1e", "#ed1c24"
INK = {"#ffffff": WHITE, "#9fa1a4": GREY, "#00ac5b": GREENP, "#f68b1e": ORANGEP, "#ed1c24": REDP}
ZONES = json.load(open(f"{RAW}/work/zones.json"))
FIELD = {
    "433": "deck 1 strip",
    "434": "deck 2 strip",
    "435": "deck 4 strip with the main column and the right strip",
    "436": "deck 3 strip with the mic and effect columns and the left strip",
}
for k, what in FIELD.items():
    pts = simplify([[float(a), float(b)] for a, b in ZONES[k][1][0]], 0.02)
    pts = [[R2(a), R2(b)] for a, b in pts]
    P.print(
        "printed_icon",
        box4(pts),
        "M42",
        icon="dark field: " + what,
        outline=pts,
        color="#232021",
        color_src="M42",
        what="dark printed field; the paler ground shows between the fields as joints 1.27 mm wide",
    )
P.print(
    "printed_fill",
    [99.263, 233.294, 228.039, 361.816],
    "M42",
    color="#232021",
    corner_r=0.76,
    what="the film of the fader panel is dark all over",
)
for r, w in (
    ([98.10, 232.30, 99.26, 362.45], "joint left of the fader panel"),
    ([228.04, 232.30, 229.18, 362.45], "joint right of the fader panel"),
    ([98.10, 232.30, 229.18, 233.29], "joint behind the fader panel"),
):
    P.print("recess", r, "M42", corner_r=0, what=w + ": steel rims with a gap of 0.4 mm")
for q in json.load(open(f"{RAW}/work/top-words.json")):
    if q["y0"] < 0:
        continue  # a note of the drawing, not on the unit
    if q["text"] == "SIXTY-FOUR":
        P.print(
            "printed_text",
            [q["x0"], q["y0"], q["x1"], q["y1"]],
            "M42",
            text=q["text"],
            size_mm=R2(q["cap_mm"]),
            text_size=R2(q["size"]),
            color=WHITE,
            what="model name beside the maker logo; leave it out or use a neutral name",
        )
        continue
    P.print(
        "printed_text",
        [q["x0"], q["y0"], q["x1"], q["y1"]],
        "M42",
        text=q["text"],
        size_mm=R2(q["cap_mm"]),
        text_size=R2(q["size"]),
        color=INK.get(q["color"], WHITE),
        font="bold condensed sans (drawn in Trade Gothic Bold Condensed 20)",
    )


def sign(ids, icon, color, what=None):
    out = [[[R2(a), R2(b)] for a, b in FEAT[i]["pts"]] for i in ids]
    P.print(
        "printed_icon",
        box4([p for o in out for p in o]),
        "M42",
        icon=icon,
        outlines=out,
        color=color,
        **({} if what is None else dict(what=what)),
    )


for i in "F444 F445 F446 F447 F448 F449".split():
    sign([i], "usb trident", GREENP)
for i in "F430 F431 F432 F433 F434 F435".split():
    sign([i], "usb trident", ORANGEP)
for a, b, c in [(f"F{n}", f"F{n + 1}", GREY) for n in range(739, 766, 2)] + [("F772", "F773", WHITE)]:
    q = FEAT[a]
    sign([b], "head of a small arrow that points away from the player", c)
    P.print(
        "printed_line",
        [q["x0"], q["y0"], q["x1"], q["y1"]],
        "M42",
        points=q["pts"],
        line_mm=0.51,
        color=c,
        what="shaft of the arrow",
    )
sign(["F563"], "star with eight points round the joystick", GREY)
for ids, c in (("F436 F437 F438 F439 F440 F441 F442 F443", ORANGEP), ("F450 F451 F452 F453 F454 F455 F456 F457", REDP)):
    for i in ids.split():
        q = FEAT[i]
        P.print(
            "printed_line",
            [q["x0"], q["y0"], q["x1"], q["y1"]],
            "M42",
            points=q["pts"],
            line_mm=0.51,
            color=c,
            what="bracket of the four trigger keys in the colour of the BANK key",
        )
for i in ("F1241", "F1242"):
    q = FEAT[i]
    P.print(
        "printed_line",
        [q["x0"], q["y0"], q["x1"], q["y1"]],
        "M42",
        points=q["pts"],
        line_mm=0.35,
        color=WHITE,
        what="line beside the headphone socket",
    )
marks = [q for q in RAWF if q["kind"] == "line" and q["stroke"] == "#9fa1a4" and q["w"] < 0.05 and abs(q["h"] - 2.54) < 0.05]
P.print(
    "printed_lines",
    [min(q["x0"] for q in marks), min(q["y0"] for q in marks), max(q["x1"] for q in marks), max(q["y1"] for q in marks)],
    "M42",
    points=[[q["x0"], q["y0"], q["x1"], q["y1"]] for q in marks],
    line_mm=0.35,
    color=GREY,
    what="12 o'clock marks of the knobs",
)
dots = [[q["x"], q["y"]] for q in RAWF if q["kind"] == "circle" and q["fill"] == "#9fa1a4" and abs(q["w"] - 0.76) < 0.03]
P.print(
    "printed_dots",
    [min(p[0] for p in dots), min(p[1] for p in dots), max(p[0] for p in dots), max(p[1] for p in dots)],
    "M42",
    points=dots,
    dot_mm=0.76,
    color=GREY,
    what="dots of all knob scales",
)
lines = [
    q
    for q in RAWF
    if q["kind"] == "line"
    and q["stroke"] == "#9fa1a4"
    and q["y"] > 240
    and (abs(q["w"] - 25.4) < 0.05 or abs(q["h"] - 25.4) < 0.05)
]
P.print(
    "printed_lines",
    [min(q["x0"] for q in lines), min(q["y0"] for q in lines), max(q["x1"] for q in lines), max(q["y1"] for q in lines)],
    "M42",
    points=[[q["x0"], q["y0"], q["x1"], q["y1"]] for q in lines],
    line_mm=0.35,
    color=GREY,
    what="eleven lines at each channel fader and at the crossfader",
)
for x in (130.51, 163.52, 196.54):
    for n in range(11):
        w = 1.05 if n < 10 else 1.9
        y = 293.97 - 4.445 * n
        P.print(
            "printed_text",
            [R2(x - w / 2), R2(y - 0.76), R2(x + w / 2), R2(y + 0.76)],
            "M42",
            text=str(n),
            size_mm=1.52,
            text_size=2.12,
            color=GREY,
            what="fader scale between two channels",
        )
for t_, x in (("A", 130.51), ("B", 196.54)):
    P.print(
        "printed_text",
        [x - 1.1, 333.65, x + 1.1, 336.70],
        "M42",
        text=t_,
        size_mm=3.05,
        text_size=4.26,
        color=WHITE,
        what="side of the crossfader",
    )
P.brand([51.80, 330.81, 82.22, 338.05], "M42", "partner logo zone")
P.brand([235.91, 331.55, 256.23, 338.79], "M42", "maker logo zone")

# ---- printing on the rear and the front ----------------------------------------------------------------------------------------
RW, RF = "#e3e5e3", {q["id"]: q for q in json.load(open(f"{RAW}/work/rear0.json"))["features"]}
up = lambda z: R2(z + Z0)
for q in json.load(open(f"{RAW}/work/rear-words.json")):
    w = q["text"]
    if w == "RANE CORPORATION":
        P.brand(
            [q["x0"], up(q["z0"]), q["x1"], up(q["z1"])],
            "M7",
            "small print with the maker name; the real unit has MADE IN U.S.A. and the name here",
            face="rear",
        )
        continue
    kw = (
        dict(what="model name; leave it out or use a neutral name")
        if w == "SIXTY-FOUR"
        else dict(what="the drawing says 15 WATTS, the real unit 12 WATTS") if "WATTS" in w else {}
    )
    P.print(
        "printed_text",
        [q["x0"], up(q["z0"]), q["x1"], up(q["z1"])],
        "M7",
        face="rear",
        text="100-240V~ 50/60 Hz 12 WATTS" if "WATTS" in w else w,
        size_mm=R2(q["cap_mm"]),
        text_size=R2(q["size"]),
        color=RW,
        **kw,
    )
for i in "F7 F8 F9 F10 F11 F12 F13 F14 F15 F16 F21 F22".split():
    q = RF[i]
    P.print(
        "printed_line",
        [q["x0"], up(q["y0"]), q["x1"], up(q["y1"])],
        "M7",
        face="rear",
        points=[[R2(a), up(b)] for a, b in q["pts"]],
        line_mm=0.35,
        color=RW,
        what="line between two groups",
    )
for i in "F17 F18 F19 F20 F62 F63 F69 F70 F76 F77 F83 F84 F90 F91 F97 F98".split():
    q = RF[i]
    pts = simplify([[float(a), float(b)] for a, b in q["pts"]], 0.03)
    P.print(
        "printed_line",
        [q["x0"], up(q["y0"]), q["x1"], up(q["y1"])],
        "M7",
        face="rear",
        points=[[R2(a), up(b)] for a, b in pts],
        line_mm=0.35,
        color=RW,
        what="line from a switch or socket to its word",
    )
P.brand([258.0, up(62.9), 294.0, up(75.9)], "M7", "maker logo zone", face="rear")
P.brand(
    [206.5, up(28.2), 253.8, up(36.6)],
    "M7",
    "approval marks (crossed bin, CSA, CE, C-tick) and small text: leave blank",
    face="rear",
)
P.print(
    "printed_text", [12.92, 59.07, 25.03, 61.67], "LEFT", face="front", text="PHONES", size_mm=2.6, text_size=3.63, color=WHITE
)
P.brand([145.47, 31.58, 183.73, 45.57], "LEFT+FRONTM", "maker logo zone", face="front")
P.brand(
    [109.1, 23.3, 234.2, 68.3],
    "LEFT",
    "large maker logo in white; on the unit at Long & McQuade it is 6 percent smaller",
    face="left",
)
P.brand([109.1, 23.3, 234.2, 68.3], "RIGHT", "large maker logo in white", face="right")

# ---- checks ----------------------------------------------------------------------------------------------------------------
P.check("drawn width of the panel against the label in the drawing, 11.8 in", FEAT["F765"]["x"] * 0 + 299.72, 299.72, "M42", 0.5)
P.check("drawn depth of the panel against the published 14.3 in", 362.45, 363.22, "SPEC", 0.5)
P.check("published depth in mm against the drawn depth", 362.45, 364, "SPEC", 0.6)
P.check("desk to the knob pointers against the published height 4 in", 105.2, 102, "SPEC", 4.0)
P.check("ground posts over the rear edge: drawing against its own label .65 in", 14.97 + 0.51, 16.5, "M42", 8.0)
P.check("case width: rear photo (solved camera) against the drawing", 299.92, 299.72, "REAR", 0.5)
P.check("mains inlet frame: rear photo against the drawing", 39.5, 39.81, "REAR", 1.0)
P.check("middle of the fader panel: top photo against the drawing", 163.60, 163.65, "TOP", 0.3)


# ---- each piece on its own: the spare part shop's pictures (numbers and names are RANE's) --------------------------------------
def spare(parts, n, shows):
    P.spare(parts, n, SHOP[n]["picture"], SHOP[n]["page"], shows)


for parts, n, shows in (
    (["rca_white", "rca_red"], "12058", "block of four gold sockets"),
    ("ground_post", "19208", "nut, hub and screw"),
    ("power_inlet", "19071", "inlet with rocker switch"),
    ("usb_b", "17448-R", "socket with its orange inside"),
    ("jack_quarter", "7473", "black jack with its thread"),
    ("jack_nut", "3088", "the bright hex nut"),
    ("foot", "17540", "the foot"),
    (["panel_screw", "fader_panel_screw"], "20259", "the flat head screw"),
    ("knob_medium", "20161", "light grey core, medium grip"),
    ("knob_small", "20160", "mid grey core, small grip"),
    ("knob_large", "20162", "blue core, large grip"),
    ("encoder_knob", "20163", "the slim knob without a pointer"),
    ("encoder_knob", "18569", "encoder with push switch under it"),
    ("knob_source", "19563", "oval knob"),
    ("joystick", "19637", "the cap"),
    ("joystick", "15527", "the joystick switch with its brass stick"),
    ("foam_washer", "8957", "the foam ring"),
    ("fader_cap", "20930", "the cap"),
    ("fader_cap", "21278", "circuit board of a channel fader"),
    ("fader_cap", "17380", "end block of the crossfader"),
    ("fader_cap", "17375", "screw that holds the crossfader"),
    ("fader_cap", "17376", "screw of the crossfader board"),
    ("key", "21699", "white key with its hinge arm"),
    ("key", "21006", "the clear key"),
    ("key_square", "21007", "the square clear key"),
    (["key", "key_square"], "20193", "the push switch under a key"),
    ("contour_lever", "19595", "the slide pot with its black lever"),
    ("oled", "19176", "the display module"),
):
    spare(parts, n, shows)

P.gaps = [
    "The underside is known from one coarse picture (1,280 px) of a used unit: feet, two groups of six slots and the places of the labels to about 2 mm; screws, the exact slots and the words of the labels are not readable.",
    "No picture of the inside of a whole unit was found; the parts shop shows switches, encoder, joystick, slide pot, display and fader board on their own, the manual shows the crossfader (p.40).",
    "Not found: maker drawing of the front wall, of the ends or of the bottom, and any 3D file. The front, both ends and the bracket flange are measured on photos through solved cameras (0.15 to 0.3 mm).",
    "Height of the contour levers over the panel: 1.2 mm on one photo, about level on two others.",
    "Two editions exist, see identity.editions; the packet is the later one.",
    "Light pipes: how deep their faces lie under the panel is known to half a millimetre only.",
    "Pictures were looked for at the maker, Serato, bonedo, DJWORX, DJ TechTools, Digital DJ Tips, Long & McQuade, Guitar Center, Hard Off, Yahoo Auctions, VirtualDJ and the parts shops; Juno, Resident Advisor, zZounds, Adorama, Reverb, Sweetwater, Equipboard, Thomann and ProSound turned the tool away.",
]
P.brief = dict(
    summary="Four-channel club mixer: a flat dark panel, 300 x 362 mm, over a black folded steel case of the same width, 37 soft knobs in three sizes, four oval selectors, five slim encoders, a joystick, 51 lit milky keys, 68 round lights, a small yellow display, four channel faders and a crossfader in a panel of their own.",
    start_from="RANE SIXTY-TWO, SIXTY-ONE and TTM57mkII packets: same knobs (20160, 20161, 20162, 20163, 19563), same keys (21006, 21007), same fader cap (20930), same joystick (19637), same light pipes and rear sockets.",
    new_shapes=[
        "U-shaped top panel with a fader panel of its own let into the front half: 0.4 mm gap, black steel rims, two printed films.",
        "Bracket flange with two screws in front of the front wall, two slits beside it.",
        "Both ends: six slots over one another and three small threaded holes.",
        "Keys that stand 1.8 mm over the panel with a very slightly hollow top.",
        "Crossfader assign switches: ribbed black lever in a small square window over a light base.",
        "Headphone socket with a hex nut in the top panel.",
        "Mains inlet that lies on its side.",
        "Black display frame with a clear window.",
    ],
)
P.play = [
    "SOURCE: USB A, phono or CD, AUX or USB B per deck; the CONTROL light under it shows which deck the strip beside it steers.",
    "LEVEL, HIGH, MID, LOW, FILTER per deck; the small switch sends the deck to side A, to both (POST) or to side B of the crossfader.",
    "FLEXFX keys send mic 1, mic 2 or a deck to the effect loop; six blue keys choose the effect, TIME, the BEAT joystick and DEPTH shape it, ON switches the loop, TAP sets the tempo.",
    "Left and right strip: SCROLL / LOAD and LOOP encoders turn and push; LOOP, ROLL, SLIP, SYNC; BANK changes the four square keys from 1 to 4 (orange) to 5 to 8 (red); LAYER chooses what they do.",
    "CUE keys choose what the phones hear, PAN fades from cue to main, SPLIT CUE puts cue left and main right.",
    "FADER CONTOUR and CROSSFADER CONTOUR change the curves from a soft fade to a hard cut.",
    "MAIN, BOOTH and SESSION OUT have their own levels; BALANCE works on all three.",
]
if os.path.exists(f"{RAW}/work/flat.json"):
    P.flat_file("TOP", "work/flat.json")
for k, f in (
    ("TOP", "top"),
    ("REAR", "rear"),
    ("FLAT", "flat"),
    ("ANGLE", "angle"),
    ("LEFT", "end-left"),
    ("RIGHT", "end-right"),
    ("TEASER", "real-left"),
    ("REARANGLE", "rear-angle"),
):
    if os.path.exists(f"{RAW}/work/cam-{f}.json"):
        P.camera_file(k, f"work/cam-{f}.json")
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
