"""Akai Professional Force packet.
Run: python3 tools/packet.py [out folder]   (needs the private raw folder, see sources.json)
Order: vec.py read (three guide pages) -> tools/fix_scale.py (the page is squeezed: makes circles round) -> tools/read_keys.py (key outlines)
-> this file -> tools/edges.py solve <packet> <raw> tools/pictures.json <name> for the cameras -> this file once more.
Two levels: P.slope gives the line of the top; every control also names the height it stands on in stands_at_z. x = 0 left, y = 0 rear edge, z = 0 desk.
The shapes (profile.solids) are put together by tools/shapes.py from the numbers in this file."""

import os, sys

KIT = os.environ.get("MEASURE_KIT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../tools/kit")
sys.path.insert(0, KIT)
from kit import *
import shapes as S

RAW = os.environ.get("RAW") or os.path.join(os.environ.get("RAW_ROOT", "raw"), "akai-force")
P = Packet("akai-force", raw=RAW, kit=KIT)
M = "manual/Force_-_User_Guide_-_v3.0.5.pdf"
for key, page, title, kw in (
    ("G9", 9, "User guide v3.0.5 p.9: top view drawing", dict(tag="drw", tol=0.2)),
    ("G13", 13, "User guide v3.0.5 p.13: rear view drawing and what each socket does", dict(tag="drw", tol=0.15)),
    ("G14", 14, "User guide v3.0.5 p.14: front view drawing and what each part does", dict(tag="drw", tol=0.15)),
    ("G10", 10, "User guide v3.0.5 p.10: what the controls do (1 to 22)", {}),
    ("G11", 11, "User guide v3.0.5 p.11: what the controls do (23 to 34)", {}),
    ("G310", 310, "User guide v3.0.5 p.310: SATA drive panel in the bottom panel", {}),
    ("G312", 312, "User guide v3.0.5 p.312: specifications", {}),
):
    P.source(key, M, page=page, title=title, **kw)
for key, file, title in (
    ("TOP", "shopify_AkaiPro_Force.gif", "Maker render, straight top view, 1818 px"),
    ("HIGH", "shopify_AkaiPro-img-ForceCS1AT.jpg", "Maker render, high front view, 1920 px"),
    ("HERO", "AKAI-FORCE_1574753132791.jpg", "Maker render, three-quarter view from the front left, 1024 px"),
    ("REAR", "shopify_AkaiPro-img-ForceTC3.jpg", "Maker render, straight rear view, 1280 px"),
    ("TOP1K", "AKAI-FORCE_1574753132790.jpg", "Maker render, straight top view, 1024 px"),
    ("REAR1K", "AKAI-FORCE_1574753132792.jpg", "Maker render, straight rear view, 1024 px"),
    (
        "USE",
        "shopify_maxresdefault_334a2912-2f6f-4dc6-a12f-8ef5fa7ba436.jpg",
        "Real unit in use, photo from the front right, 1280 px",
    ),
    ("SHOP", "static-thomann_457360.jpg", "Shop photo of a real unit, lit, from the front right, 400 px"),
    ("CASE", "thomann_13932466.jpg", "Shop photo of a real unit, switched off, in a flight case, 3000 px"),
    ("LEFT", "thomann_13932471.jpg", "Shop photo of a real unit, front left corner close up, 3000 px"),
    ("RIGHT", "thomann_13932476.jpg", "Shop photo of a real unit, front right corner close up, 3000 px"),
    ("BACK", "thomann_13932481.jpg", "Shop photo of a real unit, rear edge from above, 3000 px"),
    ("FOAM", "thomann_13932461.jpg", "Shop photo of the empty flight case: holes for the four feet, 3000 px"),
    ("UNDER", "shopify_20251124_112644.jpg", "Real unit: whole underside and front wall, 3000 x 4000"),
    ("LABELS", "shopify_20251124_112647.jpg", "Real unit: labels and drive panel of the underside, 3000 x 4000"),
    ("BAY", "shopify_20251124_112753.jpg", "Real unit: drive bay open, whole width of the underside, 3000 x 4000"),
    ("BAY2", "shopify_20251124_112749.jpg", "Real unit: drive bay open, seen from one side, 3000 x 4000"),
    ("UNDER_B", "ebayimg_s-l1600_4fa84f.jpg", "Another real unit: whole underside, 1080 px"),
    ("REAL_L", "shopify_20251124_112627.jpg", "Real unit: left half from above, 3000 x 4000"),
    ("REAL_R", "shopify_20251124_112628.jpg", "Real unit: right half from above, 3000 x 4000"),
    ("REAL_UR", "shopify_20251124_112629.jpg", "Real unit: upper right part, 3000 x 4000"),
    ("REAL_UL", "shopify_20251124_112630.jpg", "Real unit: upper left part, 3000 x 4000"),
    ("REAL_K", "shopify_20251124_112631.jpg", "Real unit: small displays and touch knobs close up, 3000 x 4000"),
    ("REAL_ALL", "shopify_20251124_112447.jpg", "Real unit from the front and above, 3000 x 4000"),
    ("FRONT", "reverb_bmbuxq4pv0qurkgdry7a.jpg", "Real unit: SD slot, headphone socket and the two front knobs, 400 px"),
    ("SKIN", "reverb_zok5gikeudmnogekyoxu.jpg", "Real unit under a white skin: bars of the left wall, 400 px"),
    ("REARVIEW", "reverb_gajvcguadinhpntvjurj.jpg", "Real unit: rear wall, 400 px"),
):
    P.source(key, file, title=title)
for key, file, title in (
    ("REVIEW_PAGE", None, None),
    ("SIDE_R", "bonedo_14_Akai-Force-1024x614.jpg", "Review photo of a real unit: right side, straight, 1024 px"),
    ("SIDE_L", "bonedo_13_Akai-Force-1024x614.jpg", "Review photo of a real unit: left side, straight, 1024 px"),
    ("RV_REAR", "bonedo_15_Akai-Force-1024x614.jpg", "Review photo of a real unit: rear, straight, 1024 px"),
    ("RV_CV", "bonedo_16_Akai-Force-1024x614.jpg", "Review photo of a real unit: outputs, CV, MIDI and input 2 close up"),
    (
        "RV_LINK",
        "bonedo_17_Akai-Force-1024x614.jpg",
        "Review photo of a real unit: USB, LINK, power input and cable hook close up",
    ),
    (
        "RV_FRONT",
        "bonedo_18_Akai-Force-1024x614.jpg",
        "Review photo of a real unit: SD slot, headphone socket and front knobs close up",
    ),
    ("RV_FACE", "bonedo_19_Akai-Force-1024x614.jpg", "Review photo of a real unit: front, straight, 1024 px"),
    ("RV_BAY", "bonedo_22_Akai-Force-1024x614.jpg", "Review photo of a real unit: whole underside with the drive bay"),
    (
        "RV_NEAR",
        "bonedo_29_Akai-Force-1024x614.jpg",
        "Review photo of a real unit: touch knobs, display strip and cursor keys close up",
    ),
    ("RV_XF", "bonedo_40_Akai-Force-1024x614.jpg", "Review photo of a real unit: crossfader and four keys close up"),
    ("RV_KNOBS", "bonedo_Akai-Force_TEST_Encoder-1024x614.jpg", "Review photo of a real unit: small displays and touch knobs"),
    ("RV_SCREEN", "bonedo_Akai-Force_TEST_Screen1-1024x614.jpg", "Review photo of a real unit: screen, lit"),
    ("RV_PADS", "bonedo_12_Akai-Force-1024x614.jpg", "Review photo of a real unit: pads lit, straight from above"),
    ("SP_DIAL", "bigcommerce_1APT15106214__81604.1793375967.webp", "Spare part 1APT15106214: the data dial cap alone"),
    ("SP_KNOB", "bigcommerce_1APT15106213__97786.1712184103.jpg", "Spare part 1APT15106213: the touch knob cap alone"),
    (
        "SP_LINE",
        "bigcommerce_1ATWPT1510624601__09272.1518552146.jpg",
        "Spare part 1ATWPT1510624601: the same cap with a white pointer rib alone",
    ),
    ("SP_POWER", "bigcommerce_1APT1510611001__94155.1689608160.png", "Spare part 1APT1510611001: the power button alone"),
    ("SP_DC", "bigcommerce_AK-MPC-PWRINPT__54469.1720548997.webp", "Spare part: the power input socket alone"),
    (
        "PCB_MAIN",
        "bigcommerce_1AAL9-79-075206__44549.1608600592.jpg",
        "Spare part 1AAL9-79-075206: computer board with the USB, LINK and power sockets",
    ),
    (
        "PCB_REAR",
        "bigcommerce_1ATWPC20A02001_2__76923.1709323412.png",
        "Spare part 1ATWPC20A02001: rear socket board and front socket board, straight from above",
    ),
    ("PCB_REAR2", "bigcommerce_1ATWPC20A02001__47735.1709323413.webp", "The same boards at an angle"),
    (
        "PCB_TOP",
        "bigcommerce_TWPC17A01201__89628.1678984405.png",
        "Spare part 1ATWPC17A01201: top board with the knob shafts, the crossfader and the display strip",
    ),
    (
        "FSR",
        "bigcommerce_OTFSRADA2__35902.1749578162.png",
        "Spare part 1AOTFSRADA2: pressure sensor sheet under the pads and track keys",
    ),
    ("YA_UNDER", "yimg_i-img1200x800-17968182111649dxj8h834.jpg", "Used unit: whole underside, straight, 1200 px"),
    ("YA_UNDER2", "yimg_i-img1200x800-17968182105373rupb0n1214.jpg", "Used unit: underside at an angle, 1200 px"),
    ("YA_FRONT", "yimg_i-img1200x800-17968182105394j44hwg33.jpg", "Used unit: front right corner, 1200 px"),
    ("YA_REAR", "yimg_i-img1200x800-179681821082153sn7nt16164.jpg", "Used unit: rear right corner from above, 1200 px"),
    ("YA_REAR2", "yimg_i-img1200x800-17968182108266srwtkp35.jpg", "Used unit: rear left corner from above, 1200 px"),
    (
        "YB_REAR",
        "yimg_i-img1200x900-17888252609942lguuik11634.jpg",
        "Another used unit: USB, LINK, power and cable hook, nearly level, 1200 px",
    ),
    (
        "YB_REAR2",
        "yimg_i-img1200x900-17888252727329giv55l35.jpg",
        "Another used unit: outputs, CV, MIDI and inputs, nearly level, 1200 px",
    ),
    ("YB_XF", "yimg_i-img900x1200-17888252426049ni0u2j34.jpg", "Another used unit: data dial, crossfader and badge, 1200 px"),
    ("YB_KEYS", "yimg_i-img900x1200-17888252307229g0saz632378.jpg", "Another used unit: lit keys of the screen deck, 1200 px"),
    ("YB_LOW", "yimg_i-img900x1200-17888252176194rb6a4n89380.jpg", "Another used unit: lit keys of the pad field deck, 1200 px"),
):
    if file:
        P.source(key, file, title=title)
P.source(
    "REVIEW",
    url="https://www.bonedo.de/artikel/akai-force-test/",
    title="Bonedo review of a real unit: words and photos of every side",
    kind="page",
)
P.source(
    "SHOP_PARTS",
    url="https://www.mpcstuff.com/akai-force-spare-parts-and-accessories/",
    title="Spare part shop: list of single pieces for this unit with part numbers",
    kind="page",
)
T, F, R = P.drawing("work/top.json", "G9"), P.drawing("work/front.json", "G14"), P.drawing("work/rear.json", "G13")
KEYS = json.load(open(f"{RAW}/work/keys.json"))
g9 = lambda v, how, tol=0.2: drw(v, "G9", how, tol)
g13 = lambda v, how, tol=0.15: drw(v, "G13", how, tol)
g14 = lambda v, how, tol=0.15: drw(v, "G14", how, tol)

# ---- levels --------------------------------------------------------------------------------------------------------------
W = pub(350.0, "G312", "width of the body; the three drawings are scaled with it")
D = g9(375.03, "rear corner posts to the front wall, at the bottom edge")
FOOT = g13(5.40, "bottom line of the body above the desk line")
LOW = g14(39.40, "line of the pad field deck")
H = g13(53.40, "top line of the body")
SY0, SZ0, SY1, SZ1 = (
    g9(146.30, "line at the top of the slope"),
    g14(52.49, "line at the top of the slope"),
    g9(163.72, "line at the foot of the slope"),
    g14(40.30, "line at the foot of the slope"),
)
SLOPE = drw(35.0, "G9+G14", "atan((52.49 - 40.30) / (163.72 - 146.30))", 0.3)
P.slope(
    [(0.0, H), (143.44, H), (SY0, SZ0), (SY1, SZ1), (166.59, LOW), (D, LOW)],
    "G9+G14+G13",
    note="upper deck, 35 degree slope with 5 mm roundings above and below, pad field deck",
    tol=0.3,
)
YP = photo(
    2.75,
    "BACK",
    "rear edge of the case to the face of the socket panel: 2.0 and 3.05 by two camera fits on the shop photo, 3.1 from the dark side wall of the opening; 2.74 if the gain knobs stand as far out of their wall as the same knobs do at the front",
    0.4,
)
slope_z = lambda y: SZ0 - (y - SY0) * math.tan(math.radians(35))


arc = S.arc
SIDE = [
    [round(a, 2), round(b, 2)]
    for a, b in arc(1.5, 6.9, 1.5, 270, 180)
    + arc(3.38, 50.4, 3, 180, 90)
    + arc(143.44, 48.4, 5, 90, 55)
    + arc(166.59, 44.4, 5, 235, 270)
    + arc(371.78, 36.42, 2.98, 90, 0)
    + arc(373.53, 6.9, 1.5, 0, -90)
]

TW, TL = 52 * math.tan(math.radians(0.5)), math.sin(math.radians(35))
n35 = [0, round(math.sin(math.radians(35)), 4), round(math.cos(math.radians(35)), 4)]


def case_edges():
    """rounded outer edges of the case: middle line of the rounding from a to b, its radius, and the outward directions of the two faces it joins"""
    L = []
    for nm, x, n in (("left", 1.88, [-1, 0, 0]), ("right", 348.12, [1, 0, 0])):
        L += [
            dict(id=f"upper_{nm}", a=[x, 8, 51.9], b=[x, 140, 51.9], n1=n, n2=[0, 0, 1], r=1.5),
            dict(
                id=f"lower_{nm}",
                a=[x - (0.12 if x < 9 else -0.12), 172, 37.9],
                b=[x - (0.12 if x < 9 else -0.12), 368, 37.9],
                n1=n,
                n2=[0, 0, 1],
                r=1.5,
            ),
            dict(
                id=f"slope_{nm}",
                a=[x, 147.5, round(slope_z(147.5) - 1.5 / math.cos(math.radians(35)), 2)],
                b=[x, 162.5, round(slope_z(162.5) - 1.5 / math.cos(math.radians(35)), 2)],
                n1=n,
                n2=n35,
                r=1.5,
            ),
            dict(
                id=f"front_corner_{nm}",
                a=[x - (0.3 if x < 9 else -0.3), 373.4, 8],
                b=[x - (0.15 if x < 9 else -0.15), 373.2, 35],
                n1=n,
                n2=[0, 1, 0],
                r=1.5,
            ),
            dict(id=f"rear_corner_{nm}", a=[x - (0.3 if x < 9 else -0.3), 1.6, 8], b=[x, 1.9, 49], n1=n, n2=[0, -1, 0], r=1.5),
            dict(
                id=f"bottom_{nm}",
                a=[x - (0.38 if x < 9 else -0.38), 8, 6.9],
                b=[x - (0.38 if x < 9 else -0.38), 367, 6.9],
                n1=n,
                n2=[0, 0, -1],
                r=1.5,
            ),
        ]
    return L + [
        dict(id="rear_top", a=[8, 3.38, 50.4], b=[342, 3.38, 50.4], n1=[0, -1, 0], n2=[0, 0, 1], r=3),
        dict(id="front_top", a=[8, 371.78, 36.42], b=[342, 371.78, 36.42], n1=[0, 1, 0], n2=[0, 0, 1], r=3),
        dict(id="front_bottom", a=[8, 373.53, 6.9], b=[342, 373.53, 6.9], n1=[0, 1, 0], n2=[0, 0, -1], r=1.5),
        dict(id="rear_bottom", a=[12, 1.5, 6.9], b=[338, 1.5, 6.9], n1=[0, -1, 0], n2=[0, 0, -1], r=1.5),
    ]


P.identity = dict(
    brand="Akai Professional",
    model="Force",
    maker="inMusic Brands",
    category="pad-controller",
    kind="standalone clip launcher, sampler and sequencer with an 8 x 8 pad field and a touch screen",
    year_released=tp(2019, "REVIEW", "review dated February 2019"),
    status="sold as current model on the maker page when read (December 2026)",
    naming='Show as "in the style of an 8 x 8 standalone clip launcher"; never as the maker\'s product.',
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=g9(1.5, "corner arcs of the outline"),
    published=dict(
        width_mm=pub(350, "G312"),
        depth_mm=pub(
            389,
            "G312",
            "counts knobs and sockets, the case alone is 375.0. Two readings fit: front knob tips as drawn to the nuts of the 6.35 mm sockets (389.0), or front knob tips as photographed to the thumb screw of the cable hook (389.1)",
        ),
        height_mm=pub(72.5, "G312", "desk to the top of the data dial; the case alone is 53.4"),
        weight_kg=pub(3.87, "G312"),
    ),
    measured=dict(
        levels="two decks: the rear one with the screen is 14.0 higher than the pad field; a 35 degree slope with the display strip joins them",
        upper_deck_above_desk_mm=H,
        lower_deck_above_desk_mm=LOW,
        step_mm=H - LOW,
        slope_deg=SLOPE,
        slope_rounding_starts_y=g9(143.44, "line at the end of the upper deck"),
        slope_flat_from_y_z=[SY0, SZ0],
        slope_flat_to_y_z=[SY1, SZ1],
        lower_deck_starts_y=g9(166.59, "line at the start of the lower deck"),
        slope_edge_radius_mm=drw(5.0, "G9+G14", "tangent points of both roundings", 0.3),
        body_bottom_above_desk_mm=FOOT,
        wall_draft_deg=drw(0.5, "G13+G14", "side lines lean in", 0.1),
        top_width_upper_deck_mm=g13(349.24, "side lines at the upper deck"),
        top_width_lower_deck_mm=g14(349.48, "side lines at the pad field deck"),
        rear_top_edge_radius_mm=g13(3.0, "tangent lines z 50.4 and y 3.38"),
        front_top_edge_radius_mm=g14(3.0, "tangent lines z 36.42 and y 371.78"),
        side_top_edge_radius_mm=g13(1.5, "corner arcs"),
        bottom_edge_radius_mm=g13(1.5, "corner arcs"),
        overall_height_mm=g13(72.55, "top line of the data dial"),
        overall_depth_mm=photo(
            389.1, "HIGH+HERO+RIGHT+TOP", "front knob tips y 381.4 to the thumb screw of the cable hook y -7.62", 0.8
        ),
        overall_depth_as_drawn_mm=g9(
            395.11,
            "front knob tips y 386.44 to the tips of the rear gain knobs y -8.67; both knobs are drawn longer than any picture shows them",
        ),
    ),
    feet=dict(count=4, diameter_mm=20.0),
    engine=dict(
        body_color="#212123",
        face_color="#212123",
        top_color="#232325",
        legend_color="#d6d6d6",
        legend_dim_color="#9a9a9a",
        top_roughness=0.62,
        top_metalness=0.0,
        profile_yz=SIDE,
        edge_round_mm=1.5,
        case_edges=case_edges(),
    ),
)

# ---- case pieces -----------------------------------------------------------------------------------------------------------
BLACK, SATIN = "#232325", "fine matt texture, no gloss"
NEUTRAL = "black plastic (review: matt black plastic case)"  # colours below: read on shop photos of a real unit, brought down to a plain matt black
u644 = lambda v, how, tol=0.4: photo(v, "UNDER", how, tol)
ubay = lambda v, how, tol=0.4: photo(v, "BAY+BAY2", how, tol)
ulab = lambda v, how, tol=0.4: photo(v, "LABELS+UNDER", how, tol)
four = lambda v, how, tol=0.4: photo(v, "UNDER+BAY+BAY2+LABELS", how, tol)
P.part(
    "case",
    "Case: walls, two decks and the slope between them",
    "chassis",
    dict(w=W, d=D, h=H - FOOT),
    dims=dict(
        lower_deck_above_desk=LOW,
        upper_deck_above_desk=H,
        step=H - LOW,
        slope_deg=SLOPE,
        slope_edge_radius=drw(5.0, "G9+G14", "tangent points", 0.3),
        corner_radius_in_plan=g9(1.5, "corner arcs"),
        rear_top_edge_radius=g13(3.0, "tangent lines"),
        front_top_edge_radius=g14(3.0, "tangent lines"),
        side_top_edge_radius=g13(1.5, "corner arcs"),
        bottom_edge_radius=g13(1.5, "corner arcs"),
        wall_draft_deg=drw(0.5, "G13+G14", "side lines", 0.1),
        screen_opening_w=g9(176.72, "x 86.65 to 263.37"),
        screen_opening_d=g9(111.49, "y 21.75 to 133.24"),
        screen_opening_corner_r=g9(1.31, "corner arcs"),
        strip_opening_w=g9(276.25, "x 36.88 to 313.13"),
        strip_opening_d_in_plan=g9(17.41, "y 146.31 to 163.72, the whole flat part of the slope"),
        rear_opening_w=g13(333.3, "x 8.35 to 341.65 at the top, 0.3 wider on each side at the bottom"),
        rear_opening_z1=g13(
            49.41,
            "upper line; at the bottom the opening is not closed by the case: the tray runs through between the corner posts",
        ),
        rear_opening_corner_r=g13(2.0, "corner arcs"),
        rear_opening_depth=YP,
        side_wall_thickness=u644(
            2.06, "dark gap between the tray and the rim of the case at x 2.06 and 347.9, seen from below", 0.4
        ),
        front_wall_thickness=u644(1.75, "the same gap at y 373.3", 0.4),
        deck_thickness=est(2.0, "taken as thick as the walls; no picture of the inside", 0.7),
        rear_post_w=u644(7.9, "the post seen from below: inner end runs from (7.6, 1.0) to (8.7, 3.9)", 0.5),
    ),
    look=dict(type="chassis"),
    material=NEUTRAL,
    colour=BLACK,
    finish=SATIN,
    detail=[
        "Two decks: the screen deck (z 53.40, y 0 to 143) and the pad field deck (z 39.40, y 167 to 375).",
        "Between them a flat 35 degree slope, rounded with 5 mm above and below. The display strip fills its flat part.",
        "The front wall is plain apart from the SD slot, the headphone socket and two knobs.",
        "Both side walls carry a band of slanted ventilation bars (pieces side_vent_left and side_vent_right, moulded in one with the wall).",
        "The rear wall is a large opening between two corner posts under an overhanging roof; the socket panel of the steel tray stands back in it.",
        "From below the case is an open box: its rim, about 2 mm wide, runs round the steel tray at the same level.",
    ],
    refs=[
        ("G9", "plan of both decks"),
        ("G13", "rear outline"),
        ("G14", "front outline, both deck lines"),
        ("HERO", "side, slope and front wall"),
        ("SHOP", "real unit from the right"),
        ("LEFT", "front left corner of a real unit"),
        ("UNDER", "rim round the tray, corner posts"),
        ("SKIN", "left wall of a real unit"),
    ],
    build=[
        "Extrude the side outline (body.engine.profile_yz) across 350 mm, lean the two side walls in by 0.5 degrees, round the outer edges 1.5 mm; the front and rear top edges are 3 mm and part of the outline.",
        "Hollow it out from below, walls 2 mm.",
        "Cut the rear opening, the two side fields, the screen, the display strip, every key, pad and knob, the slider slot, the dish of the data dial and the holes of the front wall: all of them are in profile.solids.",
    ],
    unknown=["ribs and posts inside, how the case is split into mouldings"],
)
TS = ubay(1.2, "cut edge of the sheet at the opening of the drive bay: 1.2 to 1.3 at five places", 0.25)  # steel sheet
PD, RD = four(1.5, "floor of the screw pockets: 1.4 to 1.7 inside the plate", 0.4), ubay(
    1.6, "shelf round the drive bay: 1.3 to 1.9 inside the plate", 0.4
)
P.part(
    "tray",
    "Steel tray: bottom plate, bent up at the rear into the socket panel",
    "panel",
    dict(
        w=u644(345.7, "gap lines at x 2.06 and 347.9", 0.5),
        d=u644(370.4, "face of the socket panel y 2.75 to the gap line at y 373.3", 0.6),
        h=g13(43.8, "z 5.40 to the top of the panel, just under the roof line 49.41", 0.4),
    ),
    dims=dict(
        sheet_thickness=TS,
        bend_radius_outside=photo(
            2.4,
            "UNDER+G13",
            "the drawn line at z 7.80 is the end of the bend, 2.4 above the plate; the photo from below fits the same radius",
            0.4,
        ),
        socket_panel_w=g13(333.3, "x 8.35 to 341.65"),
        socket_panel_set_back=YP,
        socket_panel_corner_r=g13(2.0, "corner arcs"),
        second_line_inset=g13(0.55, "a second line runs inside the first one"),
        rear_tongue_w=u644(5.0, "strip of the plate at each rear corner, x 2.2 to 7.2, wrapped by the corner post", 0.5),
        rear_tongue_from_y=u644(2.1, "its rear end", 0.5),
        pocket_floor_w=four(7.5, "round end of radius 3.77", 0.3),
        pocket_w_outside=four(9.7, "with its rounding", 0.4),
        pocket_depth=PD,
        front_corner_pocket_to_x=four(12.8, "inner side of the pocket in the front corners", 0.5),
        front_corner_pocket_from_y=four(363.0, "rear side of the same", 0.5),
        front_corner_pocket_r=four(4.5, "its one round corner", 0.8),
        dish_floor_dia=four(8.5, "four round dishes, floor ring", 0.3),
        dish_dia_outside=four(12.0, "with its rounding", 0.5),
        dish_depth=four(1.35, "floor inside the plate", 0.4),
        dish_hole_dia=four(5.4, "hole in the floor", 0.5),
        dish_rear_x=four(65.1, "from the middle: x 109.9 and 240.1", 0.4),
        dish_rear_y=four(167.3, "middle", 0.4),
        dish_front_x=four(98.2, "from the middle: x 76.8 and 273.2", 0.4),
        dish_front_y=four(304.7, "middle", 0.4),
        recess_w=four(94.4, "recess for the drive panel, x 127.8 to 222.2", 0.4),
        recess_d=four(128.5, "y 177.5 to 306.0", 0.5),
        recess_corner_r=four(6.5, "corners", 0.8),
        recess_depth=RD,
        recess_wall_run=ubay(1.3, "its wall slopes", 0.4),
        shelf_opening_w=ubay(74.65, "x 137.6 to 212.25", 0.4),
        shelf_opening_d=ubay(112.9, "y 187.5 to 300.4", 0.4),
        shelf_opening_corner_r=ubay(5.5, "corners", 0.8),
        shelf_notch_w=ubay(44.75, "wider opening at its rear side, x 157.75 to 202.5", 0.4),
        shelf_notch_from_y=ubay(181.9, "its rear edge", 0.4),
        shelf_thread_dia=ubay(2.7, "four threaded holes, M3", 0.3),
        shelf_thread_x=ubay(41.6, "from the middle: x 133.6 and 216.8", 0.3),
        shelf_thread_y_rear=ubay(195.5, "middle", 0.3),
        shelf_thread_y_front=ubay(288.2, "middle", 0.3),
    ),
    look=dict(type="panel"),
    material="steel sheet, powder coated",
    colour="#212123",
    finish="black, fine matt texture with a broad soft sheen",
    printed=["White and light grey print on the socket panel (see rear_panel.prints)."],
    detail=[
        "One sheet: no gap shows between the bottom plate and the socket panel, and the drawn line at z 7.8 is the end of the bend.",
        "Nine pan head screws stand in shallow pressed pockets that are open to the edge: four at each side, one in the middle of the front. A forum post on opening the unit counts the same four on each side.",
        "Four deeper screws sit in round pressed dishes round the drive bay.",
        "In the middle a sunk shelf with the opening of the drive bay; the drive panel lies on it with its face level with the plate.",
        "The socket panel is also held by five black cross-head screws that the guide does not draw; the maker render and the shop photo show them.",
        "The same numbers were laid on a photo of a second unit (UNDER_B): 25 marks, half of them within 0.35 mm, the worst 1.0.",
        "The shop unit has a scratch at x 107, y 10 to 30 and chipped paint round the recess: do not copy them.",
    ],
    refs=[
        ("UNDER", "whole underside"),
        ("UNDER_B", "whole underside of another unit"),
        ("BAY", "recess, shelf and opening"),
        ("LABELS", "recess, dishes and labels close up"),
        ("G13", "socket panel with all its holes"),
        ("REAR", "socket panel straight on, with the screws"),
        ("BACK", "socket panel of a real unit from above"),
        ("G310", "names the bottom panel and the drive panel"),
    ],
    build=[
        "Flat sheet 1.2 mm: bottom plate at z 5.40, bent up at the rear with an outer radius of 2.4 mm into the socket panel, whose face lies at y 2.75.",
        "Press the pockets, dishes and the recess inwards; their walls slope and their edges are soft.",
        "Cut the shelf opening, the holes of all sockets, the 23 slanted vent slots and the lock slot.",
        "Print from the rear_panel prints list.",
    ],
    unknown=["stand-offs and folds on its inner side", "how the case is screwed to it from inside"],
)
VENT = [[2.4, 9.55], [2.4, 50.5], [143.9, 50.5], [164.0, 36.45], [372.0, 36.45], [372.0, 9.55]]
RUNS = {
    -1: ((6.2, 11.2), (23.9, 28.8)),
    0: ((8.7, 11.2), (23.8, 58.7)),
    1: ((39.0, 46.2), (79.2, 88.7)),
    2: ((69.1, 76.4), (109.3, 118.8)),
    3: ((99.2, 136.8),),
    4: ((129.2, 136.8), (152.0, 176.9)),
    5: ((179.5, 206.9),),
    6: ((209.6, 236.8),),
    7: ((239.8, 244.7), (257.2, 267.0)),
    8: ((270.0, 297.1),),
    9: ((299.9, 327.1),),
    10: ((330.1, 357.0),),
    11: ((360.3, 362.6),),
}
SLOTS = [
    [round(29.6 + 30 * k + 2.457 * n, 2), round(30.8 - 1.721 * n, 2)]
    for k, R_ in RUNS.items()
    for a, b in R_
    for n in range(round((a - 29.6 - 30 * k) / 2.457), round((b - 29.6 - 30 * k) / 2.457) + 1)
]
hero = lambda v, how, tol: photo(v, "HERO", how, tol)
vent = hero
VENT_H = 2.95  # bar faces above the back of the piece: 0.95 ramp and 2.0 wall
for f, side in (("left", 1), ("right", -1)):
    P.part(
        f"side_vent_{f}",
        f"Ventilation field in the {f} wall",
        "grille",
        dict(
            w=hero(369.6, "y 2.4 to 372.0 on the left wall laid flat", 0.7),
            hgt=hero(40.95, "z 9.55 to 50.5 on the left wall laid flat", 0.7),
            h=est(VENT_H, "ramps 0.95 deep in a wall of 2.0, the thickness of the side wall", 0.7),
            recess=hero(1.2, "its lower band lies 1.22, its rear edge 1.14 behind the wall face", 0.3),
        ),
        dims=dict(
            lower_edge_above_case_underside=hero(4.15, "z 9.55 against 5.40", 0.5),
            upper_edge_below_screen_deck=hero(2.9, "z 50.5 against 53.4", 0.5),
            upper_edge_below_pad_deck=hero(2.95, "z 36.45 against 39.4", 0.5),
            slope_deg=hero(35.0, "its upper edge follows the slope of the case", 1),
            bar_angle_deg=hero(35.0, "read 35.5 to 35.75; falls toward the front", 1),
            bar_repeat_along_y=hero(30.0, "29.96 fitted over twelve bars", 0.1),
            bar_repeat_square_to_bars=hero(17.2, "30.0 x sin 35", 0.1),
            bar_face_w=hero(7.3, "square to the bar", 0.6),
            first_step_edge_y_at_z25=hero(29.1, "upper edge of the bar below channel 0, further ones every 30.0", 1.5),
            ramp_depth_at_step=hero(
                0.95, "the ramp starts level with the bar above it and sinks to the step at the bar below it", 0.3
            ),
            slot_w=hero(1.4, "round ends", 0.2),
            slot_pitch_along_ramp=hero(3.0, "2.457 along y, 1.721 down", 0.05),
            slot_len=hero(8.4, "along the ramp, square to the bars", 1.5),
            slot_starts_above_step=hero(0.8, "square to the bar; it ends 0.7 short of the bar above", 1),
            slot_centre_0_y=hero(29.6, "first full slot of channel 0", 1),
            slot_centre_0_z=hero(30.8, "first full slot of channel 0", 1),
            slots_open=hero(len(SLOTS), "counted on the left wall; the frame cuts off a few more", 6),
        ),
        profile=dict(
            kind="solids",
            what="seen from outside the wall: first the bars and ramps (a saw-tooth outline pulled along the bars, cut to the outline of the field), then one cutter that holds every slot (the outlines in holes stand beside the first one)",
            solids=S.louvre(VENT, 187.2, 30.02, (35.0, 29.1, 30.0, 7.3, 0.95), SLOTS, (1.4, 8.4), VENT_H, side),
            base="2.95 behind the face of the bars",
            c="photo",
            src="HERO",
            tol=0.7,
        ),
        look=dict(type="vent", style="slanted louvre bars with short slots"),
        material="moulded in one with the black plastic case (est)",
        colour="#1d1d1f",
        finish="same matt texture as the case; the slots look black",
        detail=[
            "The whole field lies 1.2 mm behind the wall, inside a frame that runs about 3 mm under the deck edges and along the slope.",
            "Flat bars run down toward the front at 35 degrees, one every 30.0 mm. Below each bar a ramp sinks from the level of the bar to 0.95 mm deeper and ends in a step at the next bar.",
            "Short slots with round ends are cut in the ramps, square to the bars, 3.0 mm apart.",
            "Slot rule for channel k (0 to 11) and slot n: y = 29.6 + 30 k + 2.457 n, z = 30.8 - 1.721 n. body.engine.side_fields lists the open ones: [y, z] of their middle on the unit.",
            "Four upright bands have no slots, because posts stand behind them: y 13 to 22.5, 138.5 to 150.5, 246 to 256 and from 364 on. The maker name stands in a plain field at y 52 to 101.",
            "Read on the left wall. The right wall shows the same field at the same y, mirrored (photo of a real unit, 1.3 mm for each pixel: shape seen, sizes not checked).",
        ],
        refs=[
            ("HERO", "left wall at an angle"),
            ("SHOP", "right wall of a real unit"),
            ("SKIN", "left wall of a real unit: bars white, ramps black"),
            ("SIDE_R", "slots close up"),
            ("HIGH", "left and right edge from above"),
        ],
        build=[
            "Sink the outline 1.2 mm into the wall.",
            "Lay a saw-tooth relief in it: bar 7.3 mm wide and level, then a ramp that falls 0.95 mm to the next step; repeat every 17.2 mm square to the bars.",
            "Cut the listed slots 1.4 x 8.4 mm through the ramps, turned 35 degrees from upright.",
        ],
        unknown=["depth of the ramps from a second view"]
        + (["this wall at more than 1.3 mm for each pixel"] if f == "right" else []),
    )
DT = est(1.3, "its face is level with the plate and it lies on the shelf 1.6 deep, felt between them", 0.4)
P.part(
    "drive_panel",
    "SATA drive panel in the bottom",
    "panel",
    dict(
        w=four(92.2, "x 129.0 to 221.2", 0.4), d=four(125.2, "y 179.9 to 305.15", 0.5), h=DT, corner_r=four(5.25, "corners", 0.6)
    ),
    dims=dict(
        edge_round=ulab(0.8, "the flat part ends 0.7 to 1.1 inside the edge", 0.3),
        face_above_plate=ulab(0.1, "its screws read z 5.5 to 5.8 against 5.40 of the plate: level", 0.4),
        screw_x=ulab(41.6, "from the middle: x 133.5 and 216.7", 0.3),
        screw_y_rear=ulab(195.4, "middle", 0.3),
        screw_y_front=ulab(288.4, "middle", 0.3),
        countersink_dia=ulab(5.5, "round the four panel screws", 0.3),
        drive_hole_spacing_x=ulab(61.0, "x 144.67 and 205.67", 0.4),
        drive_hole_spacing_y=ulab(76.9, "y 211.6 and 288.4; on the second unit 76.3", 0.5),
        drive_hole_dia=ulab(3.8, "hole in the floor of the four dishes", 0.3),
        drive_dish_floor_dia=ulab(7.5, "floor ring", 0.3),
        drive_dish_depth=ulab(2.07, "floor inside the face of the panel", 0.3),
        drive_dish_dia_outside=ulab(10.4, "with its rounding", 0.6),
    ),
    look=dict(type="panel"),
    material="steel sheet, powder coated",
    colour="#212123",
    finish="black, fine matt texture",
    detail=[
        "Removable; four countersunk cross-head screws hold it.",
        "A 2.5 inch drive hangs on its inner side: four more screws go in from outside through the pressed dishes. Without a drive the dishes are open holes (UNDER_B).",
    ],
    refs=[
        ("LABELS", "panel close up"),
        ("BAY2", "panel taken off, with the drive on it"),
        ("UNDER_B", "panel of another unit, dishes empty"),
        ("G310", "place, screws and the drive"),
        ("RV_BAY", "drive in the bay"),
    ],
    build=[
        "Thin plate with 5 mm corners and a softly rounded edge, face level with the bottom plate, a gap of 1.1 to 1.6 mm all round.",
        "Four countersunk screws near the corners, four pressed dishes 2.1 mm deep with a 3.8 mm hole.",
    ],
    profile=dict(
        kind="solids",
        what="height 0 is its outer face, which looks down",
        solids=S.r2(
            [dict(inset=[[0.8, 0], [0.24, 0.24], [0, 0.8], [0, 1.3]], w=92.2, d=125.2, r=5.25)]
            + [dict(cyl=[10.8, 4], at=[x, y, -1], cut=True) for x in (-30.43, 30.57) for y in (-30.9, 45.9)]
            + [
                dict(rz=[[1.6, 2], [1.6, 1.15], [2.75, 0], [2.75, -0.5]], at=[x, y, 0], cut=True)
                for x in (-41.6, 41.6)
                for y in (-47.1, 45.9)
            ]
            + [dict(S.dish(1.9, 3.75, 5.2, 5.4, 2.07, 1.2), at=[x, y, 0]) for x in (-30.43, 30.57) for y in (-30.9, 45.9)]
        ),
        c="photo",
        src="LABELS+UNDER+BAY",
        tol=0.4,
    ),
)
P.part(
    "felt_strip",
    "Felt strip under the drive panel",
    "strip",
    dict(
        w=ubay(5.25, "x 130.9 to 136.1 and 213.8 to 219.1", 0.4),
        d=ubay(80.0, "y 202 to 282", 0.8),
        h=est(0.3, "thin; only its outline shows", 0.2),
    ),
    look=dict(type="strip"),
    material="felt, glued on the shelf",
    colour="#3a3a3d",
    finish="rough, a little lighter than the paint",
    refs=[("BAY", "both strips"), ("BAY2", "the strip at x 216")],
    build=["Thin rectangle on the shelf of the tray, hidden while the drive panel is closed."],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=g13(20.0, "x 15.0 to 35.0", 0.1), h=FOOT),
    dims=dict(
        disc_h=g13(4.2, "z 1.2 to 5.4", 0.1),
        disc_edge_r=g13(1.0, "corner arcs", 0.1),
        hole_dia=photo(
            7.8, "UNDER+LABELS+G13", "hole in the middle, radius 3.9 on the photo, 7.81 between two lines of the drawing", 0.3
        ),
        hole_floor_z=u644(3.6, "its screw head ends at z 2.3 +- 0.6 and is taken 1.3 high", 0.8),
        tread_h=g13(1.2, "z 0 to 1.2", 0.1),
        tread_inner_r=u644(5.0, "four curved treads", 0.3),
        tread_outer_r=u644(8.1, "the drawing shows 7.71", 0.4),
        tread_span_deg=u644(60, "read 57 to 64", 4),
        spacing_x=g13(300.0, "x 25.0 and 325.0 in both elevations", 0.1),
        spacing_y=u644(320.5, "y 27.5 and 348.0", 0.7),
    ),
    profile=dict(
        kind="solids",
        what="the disc with its hole, then the four treads as seen from above",
        solids=S.foot([[9.0, 1.2], [9.7, 1.5], [10.0, 2.2]], 3.9, 3.6, 5.4, (5.0, 8.1, 60, 1.2, 45)),
        base="desk",
        c="photo",
        src="UNDER+G13",
        tol=0.3,
    ),
    look=dict(type="foot"),
    material="rubber",
    colour="#111112",
    finish="matt",
    detail=[
        "A 20 mm disc with a hole in the middle; a cross-head screw at the bottom of the hole holds it.",
        "Round the hole stand four curved treads with round ends, 60 degrees long, 90 degrees apart; the unit stands on them.",
        "Each foot is turned by chance: on the photo the treads of three feet stand at 45 degrees, those of the fourth at about 68.",
    ],
    refs=[
        ("UNDER", "all four from below"),
        ("UNDER_B", "all four of another unit"),
        ("G13", "two feet, side view"),
        ("G14", "the same two feet from the front"),
        ("FOAM", "four round holes for the feet"),
    ],
    build=["Revolve the disc.", "Add the four treads."],
)
P.part(
    "screw_edge",
    "Pan head screw in the pockets of the bottom plate",
    "screw",
    dict(
        dia=four(6.1, "heads read 6.0 to 6.2", 0.2),
        h=four(
            1.4,
            "its top is about level with the plate (middle of the cross at z 5.9, taken 0.4 deep), the pocket is 1.5 deep",
            0.5,
        ),
    ),
    dims=dict(cross_arm=four(3.4, "length of the cross", 0.4), cross_w=four(0.9, "width of an arm", 0.3)),
    profile=dict(
        kind="solids",
        solids=S.pan_screw(6.1, 1.4, 3.4, 0.8, 0.9),
        base="floor of its pocket",
        c="photo",
        src="UNDER+BAY",
        tol=0.4,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#1a1a1b",
    finish="black, slightly glossy",
    refs=[
        ("UNDER", "nine screws round the edge"),
        ("UNDER_B", "the same nine on another unit"),
        ("BAY", "side and front screws"),
    ],
    build=["Pan head with a cross recess, 1.4 mm high."],
)
P.part(
    "screw_dish",
    "Deep screw in the round dishes of the bottom plate",
    "screw",
    dict(dia=four(4.2, "bright head in the hole, 3.7 to 4.6", 0.6), h=est(1.2, "usual for a head of this size", 0.5)),
    profile=dict(
        kind="solids",
        solids=S.pan_screw(4.2, 1.2, 2.4, 0.7, 0.8),
        base="its seat inside the unit",
        c="photo",
        src="BAY+LABELS",
        tol=0.6,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#8d8e90",
    finish="bright",
    detail=[
        "It lies deep in the unit: the shift between two photos puts its top at z 8.4 at the two rear dishes and about 10.4 at the two front ones."
    ],
    unknown=["the shape of its recess is not readable"],
    refs=[("BAY", "front pair"), ("LABELS", "rear pair"), ("UNDER", "all four")],
    build=["Small pan head, seen through the 5.4 mm hole of its dish."],
)
P.part(
    "screw_foot",
    "Screw of a foot",
    "screw",
    dict(
        dia=u644(4.35, "heads read 4.3 to 4.4", 0.3), h=est(1.3, "usual for a head of this size; its top reads z 2.3 +- 0.6", 0.5)
    ),
    profile=dict(
        kind="solids",
        solids=S.pan_screw(4.35, 1.3, 2.6, 0.7, 0.8),
        base="floor of the hole in the foot",
        c="photo",
        src="UNDER",
        tol=0.4,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#1a1a1b",
    finish="black, slightly glossy",
    refs=[("UNDER", "one in each foot"), ("UNDER_B", "the same on another unit")],
    build=["Pan head with a cross recess at the bottom of the 7.8 mm hole."],
)
P.part(
    "screw_drive_panel",
    "Countersunk screw of the drive panel",
    "screw",
    dict(dia=ulab(5.0, "heads read 4.9 to 5.1", 0.2), h=est(1.4, "head of a countersunk M3 screw", 0.4)),
    profile=dict(
        kind="solids",
        solids=S.flat_screw(5.0, 2.9, 0.75, 0.9),
        base="the face of the panel; the head goes in from it",
        c="photo",
        src="LABELS",
        tol=0.3,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#232325",
    finish="black, worn to bright steel at the edges of the cross on the used unit",
    refs=[("LABELS", "four screws close up"), ("UNDER_B", "the same four, black, on another unit")],
    build=["Flat head with a cross recess, level with the panel."],
)
P.part(
    "screw_panel",
    "Rear panel screw",
    "screw",
    dict(
        dia=photo(
            6.0,
            "REAR",
            "five heads read 6.1 to 6.3 across with their dark outline; the combo screws, drawn 6.0, read the same",
            0.3,
        ),
        h=est(2.0, "usual pan head of this size", 0.5),
    ),
    profile=dict(
        kind="solids",
        solids=S.pan_screw(6.0, 2.0, 3.4, 0.8, 1.1),
        base="face of the socket panel",
        c="photo",
        src="REAR",
        tol=0.4,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#1a1a1b",
    finish="black, slightly glossy",
    refs=[("REAR", "five screws straight on"), ("BACK", "screws on the real unit")],
    build=["Pan head with a cross recess."],
)
P.part(
    "screw_combo",
    "Screw of the combo sockets",
    "screw",
    dict(dia=g13(6.0, "F5207", 0.1), h=est(2.0, "usual pan head of this size", 0.5)),
    dims=dict(flat_dia=g13(5.0, "F5186", 0.1), cross_arm_w=g13(0.8, "arms of the cross in the drawing", 0.2)),
    profile=dict(
        kind="solids", solids=S.pan_screw(6.0, 2.0, 3.4, 0.8, 1.1), base="face of the socket panel", c="drw", src="G13", tol=0.2
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#1a1a1b",
    finish="black, slightly glossy",
    refs=[("G13", "four screws beside the two combo sockets"), ("REAR", "the same four")],
    build=["Pan head 6.0 wide with a cross recess."],
)
LABW = "Printed words only; never copy the marks, addresses or the number under the bar code."
P.part(
    "label_serial",
    "Bar code sticker",
    "label",
    dict(
        w=ulab(70.8, "x 140.9 to 211.7", 0.4),
        d=ulab(16.4, "y 101.6 to 118.0", 0.4),
        h=est(0.1, "usual film", 0.05),
        corner_r=ulab(1.0, "corners", 0.4),
    ),
    look=dict(type="label"),
    material="paper or film sticker",
    colour="#f2f2ee",
    finish="white, black bars",
    printed=[
        "Bar code over the whole width with a line of figures below it (serial number: leave it out or draw a made-up one)."
    ],
    detail=[LABW],
    refs=[("LABELS", "close up"), ("UNDER", "its place"), ("UNDER_B", "on another unit")],
    build=["White film with round corners, a made-up row of bars."],
)
P.part(
    "label_rating",
    "Rating label",
    "label",
    dict(w=ulab(74.9, "x 136.0 to 210.9", 0.4), d=ulab(50.2, "y 118.0 to 168.2", 0.4), h=est(0.1, "usual film", 0.05)),
    dims=dict(capital_h=ulab(2.0, "large lines such as WARNING", 0.3)),
    look=dict(type="label"),
    material="film sticker, white print",
    colour="#19191a",
    finish="black, a little glossier than the paint",
    printed=[
        "Upper left: a box with the word CAUTION between two warning triangles.",
        "Lines that begin with WARNING and AVIS (electric shock, rain and moisture), then the lines of FCC part 15.",
        "Upper right: address lines of the maker; below them a column of approval marks (CE, FCC, UKCA on the newer unit, RCM, crossed-out bin).",
        "Last line: MADE IN TAIWAN at the left, CAN ICES-003 (B) / NMB-003 (B) at the right.",
    ],
    detail=[LABW],
    refs=[("LABELS", "readable close up"), ("UNDER_B", "older edition on another unit")],
    build=["Black film; white text blocks in the same places with your own words."],
)
P.part(
    "label_radio",
    "Small radio label",
    "label",
    dict(w=ulab(20.0, "x 115.7 to 135.7", 0.4), d=ulab(15.5, "y 118.3 to 133.8", 0.4), h=est(0.1, "usual film", 0.05)),
    look=dict(type="label"),
    material="film sticker, white print",
    colour="#2a2a2c",
    finish="black",
    printed=[
        "Round radio mark at the upper left, below it the lines FCC ID: Y4O-FORCE and IC: 11218A-FORCE and some smaller ones."
    ],
    detail=[LABW],
    refs=[("LABELS", "close up"), ("UNDER_B", "on another unit")],
    build=["Black film with a few white lines."],
)
# ---- screen and display strip -----------------------------------------------------------------------------------------------
AMBER, GREEN, RED, CYAN, WHITE = "#f3c653", "#2fd47e", "#ef3b4d", "#2fb6d6", "#d9d9d9"
P.part(
    "screen_glass",
    "Touch screen glass",
    "lens",
    dict(w=g9(175.61, "x 87.20 to 262.81"), d=g9(110.38, "y 22.31 to 132.69"), corner_r=g9(1.0, "corner arcs")),
    dims=dict(
        opening_w=g9(176.72, "x 86.65 to 263.37"),
        opening_d=g9(111.49, "y 21.75 to 133.24"),
        opening_corner_r=g9(1.31, "corner arcs"),
        gap_all_round=g9(0.55, "opening line to glass line", 0.1),
        window_w=g9(151.55, "x 99.23 to 250.78"),
        window_d=g9(95.01, "y 29.99 to 125.00"),
        picture_x0=photo(100.0, "BACK+SHOP", "grey area when off, lit area when on; both corrected for its depth", 0.7),
        picture_x1=photo(250.2, "BACK+SHOP", "same", 0.7),
        picture_y0=photo(29.6, "BACK+SHOP", "same", 0.7),
        picture_y1=photo(122.8, "BACK+SHOP", "same", 0.7),
        picture_below_face=photo(
            1.2, "BACK+SHOP", "its edges shift by 1.2 to 3.5 mm between the two photos: 1.04, 1.44 and 1.32 mm deep", 0.5
        ),
        diagonal_published=pub(176, "G312", "6.9 inch"),
        active_w_published=pub(150, "G312"),
        active_d_published=pub(93, "G312"),
        glass_thickness=est(1.1, "usual cover glass of a touch panel", 0.5),
    ),
    look=dict(type="display", style="lcd", accent="#29c4e8", corner_r=1.0, cap_color="#0a0a0b", flush=True),
    material="glass, black print behind the border",
    colour="#0a0a0b",
    finish="gloss, mirrors the room",
    detail=[
        "Lies flush in the screen deck: no line of it rises above z 53.40 in the front or rear elevation.",
        "Off, the picture area is a dark blue grey (#464453 in the shop photo, where the room shines on it), the border nearly black.",
        "On two photos of a real unit the picture is 150 x 93 mm and starts at the rear edge of the drawn window; the last 2 mm of the window at the front stay dark.",
    ],
    light=dict(colour="own picture", where="active area"),
    profile=dict(
        kind="solids",
        what="height 0 is its face, level with the deck: the glass lies below it; the second body marks the picture area",
        solids=[
            dict(box=[175.61, 110.38, 1.1], r=1.0, at=[0, 0, -1.1], colour="#0a0a0b"),
            dict(box=[150, 93, 0.04], at=[0.1, -1.3, -0.03], colour="#23272e"),
        ],
        c="drw",
        src="G9",
        tol=0.2,
    ),
    refs=[
        ("G9", "three nested outlines"),
        ("TOP", "straight on, lit"),
        ("BACK", "real unit, off: grey blue panel in a black border"),
        ("CASE", "real unit, off"),
        ("RV_SCREEN", "real unit, lit"),
    ],
    build=[
        "Flat plate, corners 1.0 mm, set in the opening with a 0.55 mm gap.",
        "Black border 12.0 mm at the sides, 7.7 mm at the rear and front.",
        "Show your own picture on the active area, never the maker's screens.",
    ],
)
P.part(
    "lcd",
    "Colour display behind the glass",
    "display",
    dict(
        w=pub(150, "G312", "read 150.2 on two photos of a real unit"),
        d=pub(93, "G312", "read 93.2 on two photos of a real unit"),
        h=est(3, "usual thickness of such a panel; hidden", 1.5),
    ),
    look=dict(type="display"),
    material="LCD, LED backlight",
    colour="#23272e",
    finish="dark blue grey when off",
    detail=[
        "The guide gives 150 x 93 mm and 6.9 inch; the drawing shows a window of 151.6 x 95.0 in the black border: a little larger than the picture."
    ],
    light=dict(colour="own picture", where="whole face"),
    refs=[("G312", "size"), ("G9", "window"), ("TOP", "lit"), ("SHOP", "lit, real unit"), ("BACK", "off, real unit")],
    build=["Emissive plane 1.2 mm under the face of the glass."],
)
ST = "G9+G14"
P.part(
    "strip_glass",
    "Window strip over the eight small displays",
    "lens",
    dict(
        w=g9(275.05, "x 37.48 to 312.52"),
        d=drw(20.0, ST, "length along the slope: 16.39 in plan, 11.47 in height", 0.3),
        h=g9(1.0, "the line of its rear edge lies 0.57 behind its top edge in plan", 0.2),
    ),
    dims=dict(
        depth_in_plan=g9(16.39, "y 146.92 to 163.31"),
        z_top_edge=g14(52.11, "F271"),
        z_bottom_edge=g14(40.64, "F282"),
        opening_w=g9(276.25, "x 36.88 to 313.13"),
        opening_d=drw(21.25, ST, "along the slope: the whole flat part", 0.3),
        gap=g9(0.6, "opening line to plate line", 0.1),
        corner_r=est(0.3, "drawn with sharp corners", 0.3),
    ),
    look=dict(type="display", style="glass strip, no picture of its own", color="#0d0d0e", flush=True),
    material="clear plastic, printed black from behind (est)",
    colour="#0d0d0e",
    finish="gloss, mirrors like the screen",
    detail=["One plate across all eight knobs, set flush in the slope (its face is within 0.05 mm of the slope plane)."],
    profile=dict(
        kind="solids",
        what="height 0 is its face, level with the slope; the plate lies below it",
        solids=[dict(box=[275.05, 20.0, 1.0], r=0.3, at=[0, 0, -1.0])],
        c="drw",
        src=ST,
        tol=0.3,
    ),
    refs=[
        ("G9", "plan"),
        ("G14", "front elevation, upper and lower edge"),
        ("HIGH", "plate and eight windows"),
        ("SHOP", "real unit"),
        ("RV_NEAR", "left end close up, real unit"),
    ],
    build=["Plate 275.05 x 20.0 x 1.0, tilted 35 degrees with the slope.", "Black, with eight clear windows."],
)
P.part(
    "mini_display",
    "Small display above a touch knob",
    "display",
    dict(
        w=g9(23.39, "one of eight rectangles, x 48.59 to 71.98", 0.4),
        d=photo(8.1, "HIGH+HERO", "6.65 deep in plan in two camera fits, turned onto the 35 degree slope", 0.3),
    ),
    look=dict(type="display", style="oled", accent="#dfe6ee", flush=True),
    dims=dict(
        depth_in_plan=photo(6.65, "HIGH+HERO", "y 151.1 to 157.7 in two camera fits", 0.2),
        pitch=g9(32.80, "x 48.59 to 278.22 in seven steps"),
    ),
    material="OLED behind the strip (est: white on black in every picture)",
    colour="#2a2c30",
    finish="slightly lighter than the strip when off",
    light=dict(colour="#e8edf2", where="characters and bars"),
    detail=[
        "Shows the name and value of its knob.",
        "The guide draws the window 8.0 deep in plan (y 151.82 to 159.82) as if it were not tilted; both renders show it 6.65 deep and 1.4 further to the rear.",
    ],
    profile=dict(
        kind="solids",
        what="height 0 is the face of the strip; a thin plate just in it marks the window",
        solids=[dict(box=[23.39, 8.1, 0.3], at=[0, 0, -0.28], r=0.2, colour="#2a2c30")],
        c="photo",
        src="HIGH+HERO",
        tol=0.4,
    ),
    refs=[
        ("G9", "eight windows"),
        ("TOP", "eight lit displays"),
        ("HIGH", "eight windows without a picture"),
        ("SHOP", "real unit"),
        ("RV_KNOBS", "close up"),
        ("RV_NEAR", "four lit displays, real unit"),
    ],
    build=["Dark grey rectangle just behind the strip, same tilt.", "White text and a thin bar when lit."],
)

# ---- keys and pads ---------------------------------------------------------------------------------------------------------
UP = g14(55.90, "top line of the keys on the screen deck") - H  # 2.50
DN = g14(41.45, "top line of the keys and pads on the pad field deck") - LOW  # 2.05
OFF = "Switched off, the lettering is only just visible: dark blue grey on the black key (three shop photos of a real unit). The colours come from the light alone."
WHITE_OFF = "#e9e9ec"
KEYB = "#232325"
KEYE = 0.2  # round top edge of keys and pads as drawn
SOFT = dict(
    top_edge_round_seen=photo(
        0.45,
        "RIGHT+LEFT",
        "on two sharp photos of a real unit the far top edge reads 2.05 to 2.2 and the near one 1.55 to 1.7 high: the edge is rounder than the 0.2 of the drawing",
        0.2,
    )
)


def kd(n, i, j):
    return KEYS[n][("opening", "body", "top")[i]][j]


def key(
    id,
    name,
    one,
    h,
    colour,
    finish,
    refs,
    look,
    material,
    detail=(),
    build=(),
    light=None,
    dims=None,
    kind="button",
    unknown=(),
    top_z="G14",
    travel=0.5,
    profile=None,
    **kw,
):
    P.part(
        id,
        name,
        kind,
        dict(
            w=g9(kd(one, 1, 0), "middle of three outlines", 0.1),
            d=g9(kd(one, 1, 1), "middle of three outlines", 0.1),
            h=h,
            corner_r=g9(1.0, "corner arcs", 0.1),
        ),
        dims=dict(
            dict(
                opening_w=g9(kd(one, 0, 0), "outer of three outlines", 0.1),
                opening_d=g9(kd(one, 0, 1), "outer of three outlines", 0.1),
                opening_corner_r=g9(1.5, "corner arcs", 0.1),
                gap_all_round=g9(0.5, "opening to body", 0.1),
                top_face_w=g9(kd(one, 2, 0), "inner of three outlines", 0.1),
                top_face_d=g9(kd(one, 2, 1), "inner of three outlines", 0.1),
                top_edge_round=g14(0.2, "corner arcs of the elevation", 0.05),
            ),
            **(dims or {}),
        ),
        profile=profile
        or dict(kind="inset", inset=S.edge(float(h), KEYE), base="the deck it stands on", c="drw", src="G9+G14", tol=0.1),
        look=look,
        material=material,
        colour=colour,
        finish=finish,
        light=light,
        detail=list(detail),
        refs=refs,
        unknown=list(unknown),
        motion=dict(kind="press", axis="z", travel_mm=est(travel, "usual for this kind of key", 0.3)),
        build=["Box with upright walls, corners 1.0 mm, top edge rounded 0.2 mm.", "Opening in the deck 0.5 mm larger all round."]
        + list(build),
        **kw,
    )


def arrow(rect, x, y):
    """the lit arrow of a cursor key as a thin raised plate; rect on the unit, x and y the middle of its key. It points left or up"""
    a, b, c, d = rect[0] - x, rect[1] - y, rect[2] - x, rect[3] - y
    return [[c, b], [c, d], [a, (b + d) / 2]] if d - b > c - a else [[a, d], [c, d], [(a + c) / 2, b]]


RUB, KF = (
    "rubberised plastic, matt black (review), lettering lit from below",
    "rubber-like matt, light shines only through the lettering",
)
KLOOK = dict(type="button", style="rubber lit_legend", cap_color=KEYB)
LIT = lambda what: dict(colour="by key: see light in the dossier", where=what)
key(
    "key_upper",
    "Key on the screen deck",
    "play",
    UP,
    KEYB,
    KF,
    [
        ("G9", "16 keys in plan"),
        ("G14", "side view, 2.5 mm high"),
        ("HERO", "left block at an angle"),
        ("BACK", "real unit, off"),
        ("RV_XF", "four of them close up"),
        ("REAL_UL", "left block of a real unit"),
    ],
    KLOOK,
    RUB,
    [OFF, "Lettering at the top left corner of the key."],
    light=LIT("lettering"),
)
SIDEKEY = [[0, 0], [10.96, 0], [14.22, 15.33], [10.96, 30.67], [0, 30.67]]
UPH = float(UP)
P.part(
    "key_cursor_side",
    "Cursor key, left and right",
    "button",
    dict(
        w=g9(14.22, "x 34.65 to 48.87", 0.15), d=g9(30.67, "y 102.17 to 132.84", 0.15), h=UP, corner_r=g9(1.0, "corner arcs", 0.1)
    ),
    dims=dict(
        straight_side_w=g9(10.96, "x 34.65 to 45.61", 0.15),
        point_y_from_rear=g9(15.33, "the inner side comes to a point at mid length", 0.15),
        opening_grown_by=g9(
            0.49, "opening x 34.17 to 49.23, y 101.68 to 133.33: the outline of the key moved out all round", 0.1
        ),
        opening_corner_r=g9(1.59, "corner arcs", 0.1),
        fold_line_x_from_outer_side=g9(10.89, "line at x 45.54", 0.15),
        drop_of_the_inner_tip=g14(1.04, "F585 falls 0.69 over two thirds of the way", 0.3),
        arrow_w=g9(2.90, "F478", 0.1),
        arrow_d=g9(5.00, "F478", 0.1),
        top_edge_round=g14(0.2, "corner arcs", 0.05),
    ),
    profile=dict(
        kind="solids",
        what="plan of the left key; its inner triangle falls toward the point; the thin plate is the lit arrow",
        solids=S.cut_plan(SIDEKEY, UPH, KEYE, 1.0, (10.89 - 7.11, 7.11, 1.04, "x"))
        + [dict(xy=S.r2(arrow(T["F478"].rect, 41.76, 117.50)), h=0.03, at=[0, 0, UPH], colour=AMBER, glow=0.6)],
        c="drw",
        src="G9+G14",
        tol=0.15,
    ),
    look=dict(KLOOK, cap_icon="arrow_left", shape="five-sided", outline_xy=SIDEKEY),
    material=RUB,
    colour=KEYB,
    finish=KF,
    light=LIT("arrow"),
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "usual for this kind of key", 0.3)),
    detail=[
        OFF,
        "The right key is the same piece turned by 180 degrees.",
        "The triangle at the inner side slopes down toward the centre of the cross.",
    ],
    refs=[
        ("G9", "plan with fold lines and arrows"),
        ("G14", "inner slopes seen between the keys"),
        ("HERO", "cross at an angle"),
        ("BACK", "real unit"),
        ("RV_NEAR", "cross close up, real unit"),
    ],
    build=[
        "Extrude the five-sided outline.",
        "Tilt the inner triangle down from the fold line to the tip.",
        "Round all top edges 0.2 mm.",
        "Opening follows the outline with a 0.5 mm gap.",
    ],
)
MIDKEY = [[0, 0], [18.70, 0], [15.65, 14.33], [3.05, 14.33]]
P.part(
    "key_cursor_mid",
    "Cursor key, up and down",
    "button",
    dict(
        w=g9(18.70, "x 47.64 to 66.34", 0.15), d=g9(14.33, "y 102.17 to 116.50", 0.15), h=UP, corner_r=g9(1.0, "corner arcs", 0.1)
    ),
    dims=dict(
        inner_side_w=g9(12.60, "x 50.69 to 63.29", 0.15),
        opening_grown_by=g9(
            0.46, "opening x 47.18 to 66.80, y 101.68 to 116.86: the outline of the key moved out all round", 0.1
        ),
        opening_corner_r=g9(1.5, "corner arcs", 0.3),
        fold_line_from_outer_side=g9(10.82, "line at y 112.99", 0.15),
        drop_of_the_inner_side=est(1.1, "same slope as on the side keys; its own edge is hidden in the elevations", 0.5),
        arrow_w=g9(5.00, "F476", 0.1),
        arrow_d=g9(2.90, "F476", 0.1),
        top_edge_round=g14(0.2, "corner arcs", 0.05),
    ),
    profile=dict(
        kind="solids",
        what="plan of the up key; its inner strip falls toward the middle of the cross; the thin plate is the lit arrow",
        solids=S.cut_plan(MIDKEY, UPH, KEYE, 1.0, (10.82 - 7.165, 7.165, 1.1, "y"))
        + [dict(xy=S.r2(arrow(T["F476"].rect, 56.99, 109.33)), h=0.03, at=[0, 0, UPH], colour=AMBER, glow=0.6)],
        c="drw",
        src="G9+G14",
        tol=0.15,
    ),
    look=dict(KLOOK, cap_icon="arrow_up", shape="trapezoid", outline_xy=MIDKEY),
    material=RUB,
    colour=KEYB,
    finish=KF,
    light=LIT("arrow"),
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "usual for this kind of key", 0.3)),
    detail=[
        OFF,
        "The down key is the same piece turned by 180 degrees.",
        "The inner strip slopes down toward the centre of the cross.",
    ],
    refs=[
        ("G9", "plan with fold lines and arrows"),
        ("HERO", "cross at an angle"),
        ("BACK", "real unit"),
        ("RV_NEAR", "cross close up, real unit"),
    ],
    build=["Extrude the four-sided outline.", "Tilt the inner strip down from the fold line.", "Round all top edges 0.2 mm."],
)
LOWREF = [("G9", "plan"), ("G14", "side view, 2.05 mm high"), ("HERO", "left column at an angle")]
key(
    "key_tall",
    "Tall key at the sides of the pad field",
    "knobs",
    DN,
    KEYB,
    KF,
    LOWREF + [("RIGHT", "LAUNCH keys of a real unit"), ("RV_NEAR", "KNOBS and LAUNCH close up")],
    KLOOK,
    RUB,
    [OFF, "KNOBS and the eight LAUNCH keys carry one lit word; LAUNCH, NOTE and STEP SEQ also a white printed CONFIG."],
    light=LIT("lettering; CONFIG is white print and does not light"),
    dims=SOFT,
)
key(
    "key_low",
    "Low key of the left column",
    "select",
    DN,
    KEYB,
    KF,
    LOWREF + [("LEFT", "real unit, with the light bars between the keys"), ("REAL_L", "whole left column of a real unit")],
    KLOOK,
    RUB,
    [OFF, "Four of them belong together twice; short grey bars in the gaps join them."],
    light=LIT("lettering"),
    dims=SOFT,
)
key(
    "key_mid",
    "ARP and TAP TEMPO key",
    "arp",
    DN,
    KEYB,
    KF,
    LOWREF + [("LEFT", "real unit")],
    KLOOK,
    RUB,
    [OFF],
    light=LIT("lettering; CONFIG is white print"),
    dims=SOFT,
)
key(
    "key_side",
    "MASTER and STOP ALL key",
    "master",
    DN,
    KEYB,
    KF,
    LOWREF + [("RIGHT", "real unit")],
    KLOOK,
    RUB,
    [OFF],
    light=LIT("lettering"),
    dims=SOFT,
)
PADREF = [
    ("G9", "64 pads in plan"),
    ("G14", "side view, 2.05 mm high"),
    ("CASE", "real unit, off: opal white pads"),
    ("SHOP", "real unit, lit"),
    ("TOP", "lit in many colours"),
    ("RV_PADS", "real unit in the dark, straight from above"),
]
PADLOOK = dict(type="performance_pad", style="pad_rgb", cap_color=WHITE_OFF, photo_color="#35d8f0")
PADTXT = [
    "Off, every pad is plain opal white, lighter than anything else on the unit.",
    "Lit, the colour is strongest in the middle and fades toward the edges (hero render, shop photo).",
    "No print on the pads.",
]
key(
    "pad",
    "Pad",
    "pad_1_1",
    DN,
    WHITE_OFF,
    "opal, satin",
    PADREF,
    PADLOOK,
    "translucent rubber or silicone (est)",
    PADTXT,
    kind="pad",
    light=dict(colour="any (RGB)", where="whole pad, soft spot in the middle"),
    travel=0.4,
)
CUT = dict(
    cut_leg_w=g9(5.58, "sides of the cut, sharp corner to sharp corner", 0.15),
    cut_leg_d=g9(3.91, "sides of the cut, sharp corner to sharp corner", 0.15),
    cut_angle_deg=g9(35.0, "the same angle as the slope of the case", 0.5),
    opening_cut_leg_w=g9(5.93, "same on the opening", 0.15),
    opening_cut_leg_d=g9(4.14, "same on the opening", 0.15),
)
PADA = [[0, 0], [29.4, 0], [29.4, 10.69], [23.82, 14.6], [0, 14.6]]
PADB = [[0, 0], [29.4, 0], [29.4, 14.6], [5.58, 14.6], [0, 10.69]]
for id, where, pts, hand in (
    ("pad_corner_a", "row 4 column 4 and, turned by 180 degrees, row 5 column 5", PADA, "cut at the front right"),
    ("pad_corner_b", "row 4 column 5 and, turned by 180 degrees, row 5 column 4", PADB, "cut at the front left"),
):
    key(
        id,
        f"Centre pad, {hand}",
        "pad_4_4",
        DN,
        WHITE_OFF,
        "opal, satin",
        PADREF[:1] + [("TOP", "four pads round the centre"), ("LEFT", "real unit, off")] + PADREF[2:4],
        dict(PADLOOK, outline_xy=pts),
        "translucent rubber or silicone (est)",
        PADTXT + [f"Used at {where}.", "The four cut corners leave a black diamond in the middle of the field."],
        ["Cut one corner straight, ends rounded."],
        kind="pad",
        light=dict(colour="any (RGB)", where="whole pad"),
        dims=CUT,
        travel=0.4,
        profile=dict(
            kind="solids",
            what="plan of the body",
            solids=[dict(q, glow=0.35) for q in S.cut_plan(pts, float(DN), KEYE, 1.0)],
            c="drw",
            src="G9+G14",
            tol=0.15,
        ),
    )
key(
    "key_track",
    "Track select key",
    "track_1",
    DN,
    WHITE_OFF,
    "opal, satin; black number",
    [
        ("G9", "eight keys with numbers"),
        ("G14", "side view"),
        ("LEFT", "real unit, off"),
        ("TOP", "lit"),
        ("RV_PADS", "real unit, lit"),
    ],
    dict(type="button", style="rect lit_full", cap_color=WHITE_OFF),
    "translucent rubber or silicone (est)",
    [
        "Looks like a low pad: opal white when off, lit all over in the colour of its track.",
        "The number 1 to 8 in its middle is black print, 2.8 mm high.",
    ],
    light=dict(colour="any (RGB)", where="whole key"),
    travel=0.4,
)
AW, AD, AOFF = kd("assign_1", 1, 0), kd("assign_1", 1, 1), "#b9b8bf"
key(
    "key_assign",
    "Track assign key",
    "assign_1",
    DN,
    "#232325",
    "black printed face in a translucent key",
    [
        ("G9", "window and light bar"),
        ("G14", "side view"),
        ("LEFT", "real unit, off: light grey frame and bar"),
        ("SHOP", "real unit, lit amber"),
        ("TOP", "lit red"),
        ("RV_PADS", "real unit, bars lit green"),
    ],
    dict(type="button", style="framed", cap_color="#232325"),
    "translucent rubber or silicone, black print on top (est)",
    [
        "The black window leaves a frame about 0.6 to 0.8 mm wide round the edge and a bar in the middle; frame, side walls and bar light up together.",
        "Off, frame and bar are light grey (#b9b8bf).",
    ],
    light=dict(colour="red, amber, green, cyan by mode", where="frame, side walls and middle bar"),
    travel=0.4,
    profile=dict(
        kind="solids",
        what="light body, on it the black print and the bar that is left free in it",
        solids=[
            dict(inset=S.edge(float(DN), KEYE), w=AW, d=AD, r=1.0, colour=AOFF),
            dict(box=[27.81, 7.04, 0.03], r=1.07, at=[0, 0, float(DN) - 0.01], colour="#19191b"),
            dict(box=[21.43, 1.52, 0.03], r=0.2, at=[0, 0, float(DN)], colour=AOFF),
        ],
        c="drw",
        src="G9+G14",
        tol=0.1,
    ),
    dims=dict(
        window_w=g9(27.81, "F217", 0.1),
        window_d=g9(7.04, "F217", 0.1),
        window_corner_r=g9(1.07, "F217", 0.1),
        bar_w=g9(21.43, "F216", 0.1),
        bar_d=g9(1.52, "F216", 0.1),
    ),
)

# ---- knobs and crossfader ---------------------------------------------------------------------------------------------------
CAPP = [
    [8.99, 0],
    [8.94, 1.48],
    [8.82, 1.78],
    [8.47, 2.36],
    [8.08, 3.06],
    [7.76, 3.76],
    [7.52, 4.46],
    [7.32, 5.16],
    [7.15, 5.86],
    [6.99, 6.56],
    [6.85, 7.26],
    [6.72, 7.96],
    [6.60, 8.66],
    [6.50, 9.36],
    [6.40, 10.06],
    [6.32, 10.76],
    [6.26, 11.46],
    [6.20, 12.16],
    [6.15, 12.86],
    [6.10, 13.56],
    [6.05, 14.26],
    [5.95, 14.56],
    [5.07, 15.65],
    [0, 15.65],
]
DIALP = [
    [14.0, 0.15],
    [13.85, 0.96],
    [13.68, 1.96],
    [13.49, 2.96],
    [13.32, 3.96],
    [13.08, 4.96],
    [12.92, 5.96],
    [12.77, 6.96],
    [12.63, 7.96],
    [12.51, 8.96],
    [12.40, 9.96],
    [12.30, 10.96],
    [12.21, 11.96],
    [12.13, 12.96],
    [12.06, 13.96],
    [11.99, 14.96],
    [11.94, 15.96],
    [11.87, 17.44],
    [10.59, 19.15],
    [0, 19.15],
]
KNH = dict(
    opening_dia=g9(18.49, "F2170", 0.1),
    opening_chamfer_dia=g9(19.50, "F2129", 0.1),
    top_dia=g14(10.14, "top line", 0.1),
    waist_dia_at_top_edge=g14(11.90, "below the top chamfer", 0.1),
    collar_h=g13(1.48, "straight part at the bottom", 0.1),
    top_chamfer_w=g14(0.88, "r 5.95 to 5.07", 0.1),
    top_chamfer_h=g14(1.09, "z 54.30 to 55.39", 0.1),
    flute_count=g9(18, "counted, 20 degrees apart", 0),
    flute_w_at_top=g9(0.72, "6.8 degrees at r 6.05", 0.1),
    flute_floor_r_at_top=g9(5.73, "inner end of the groove line", 0.1),
    flute_bottom_r=g9(7.97, "the groove ends in a point", 0.1),
    flute_z0_above_cap_bottom=g14(3.24, "z 42.98", 0.15),
    flute_z1_above_cap_bottom=g14(14.84, "z 54.58", 0.15),
)
SPUN = "satin black side, spun top with fine circles that shine in rays"
CAPB, CAPT = "#161617", "#4a4a4c"
base0 = lambda P_: ([[0, P_[0][1]]] if P_[0][0] > 0.1 else []) + P_
TOUCHP = [[r, round(z + 0.34, 2)] for r, z in CAPP]
P.part(
    "knob_touch",
    "Touch knob",
    "encoder",
    dict(
        dia=g9(18.0, "F9189", 0.1),
        h=g14(
            55.39,
            "F2694, top line; at an angle the eight read 15.4 (HIGH), 15.9 (HERO) and 16.2 (SHOP, real unit) above their deck",
        )
        - LOW,
        top_dia=g14(10.14, "top line", 0.1),
        skirt_dia=g9(18.0, "F9189", 0.1),
    ),
    dims=dict(
        KNH,
        cap_bottom_above_deck=drw(0.34, "G13+G14", "the same cap stands 15.65 over its deck on MASTER VOL and 15.99 here", 0.1),
    ),
    profile=dict(
        kind="solids",
        what="turned cap, 18 V grooves, spun top; the turned outline alone is look.profile_rz",
        solids=S.r2(
            [dict(rz=base0(TOUCHP), colour=CAPB)]
            + S.v_grooves(10, 20, 18, 7.97, 3.58, 5.73, 15.18, 0.72, 0.32)
            + [dict(cyl=[10.1, 0.05], at=[0, 0, 15.96], colour=CAPT, metal=True)]
        ),
        base="pad field deck",
        c="drw",
        src="G14+G13",
        tol=0.1,
        note="above z 2.1 read on this knob; below it hidden by the pads in the front view and taken from the same cap on MASTER VOL",
    ),
    look=dict(
        type="encoder", style="fluted no_pointer spun_top", cap_color="#1b1b1c", body_color="#161617", ribs=18, profile_rz=TOUCHP
    ),
    material="hard plastic cap on a metal shaft (review)",
    colour="#161617",
    finish=SPUN,
    detail=[
        "Trumpet shape: a short straight collar, then a hollow curve up to a nearly straight waist.",
        "18 V-shaped grooves, wide at the top edge and running out in a point near the collar.",
        "No pointer: it turns without end and feels touch.",
        "It stands in a round hole with a 0.5 mm chamfer.",
        "It has no light of its own: the colours on its side in dark photos are the pads in front of it.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=pub(360, "G312", "endless")),
    mount="pushed on a metal shaft (review)",
    refs=[
        ("G14", "side view of all eight"),
        ("G9", "plan with grooves"),
        ("HERO", "row at an angle"),
        ("LEFT", "real unit"),
        ("RV_KNOBS", "close up"),
        ("RV_NEAR", "grooves and spun tops close up"),
        ("SIDE_R", "outline from the side, real unit"),
    ],
    build=[
        "Revolve the profile.",
        "Cut 18 V grooves, the first at 10 degrees from the x axis.",
        "Radial shine on the top: anisotropic roughness.",
    ],
)
POINTER = [
    [0, 15.15],
    [0, 16.15],
    [5.30, 16.15],
    [6.43, 14.75],
    [6.52, 14.2],
    [6.60, 12.9],
    [6.72, 11.4],
    [6.88, 9.9],
    [7.10, 8.4],
    [7.38, 6.9],
    [7.78, 5.4],
    [8.05, 4.6],
    [8.40, 3.75],
    [8.73, 3.1],
    [8.73, 2.2],
    [7.6, 2.2],
    [5.2, 13.8],
]
P.part(
    "knob_master",
    "Master volume knob",
    "knob",
    dict(
        dia=g9(18.0, "F1442", 0.1),
        h=g13(
            69.05, "top line; at an angle it reads 15.6 above its deck (HERO), and the outline lies on the straight rear picture"
        )
        - H,
        top_dia=g13(10.18, "top line", 0.1),
        skirt_dia=g9(18.0, "F1442", 0.1),
    ),
    dims=dict(
        KNH,
        opening_dia=g9(18.54, "F1867", 0.1),
        opening_chamfer_dia=g9(19.57, "F1795", 0.1),
        flute_count=g9(17, "counted; the pointer takes the place of the 18th", 0),
        pointer_w=g9(1.0, "rounded inner end of radius 0.5", 0.1),
        pointer_len=g9(5.1, "on the flat top: from the middle to the edge", 0.2),
        pointer_rises_above_cap=g13(0.5, "z 69.55 against 69.05", 0.1),
        pointer_reaches_r=g9(8.73, "F1458", 0.1),
    ),
    profile=dict(
        kind="solids",
        what="turned cap, 17 V grooves, spun top and the white rib, drawn at MIN; the turned outline alone is look.profile_rz",
        solids=S.r2(
            [dict(rz=base0(CAPP), colour=CAPB)]
            + S.v_grooves(0, 20, 18, 7.97, 3.24, 5.73, 14.84, 0.72, 0.32, skip=(6,))
            + [
                dict(cyl=[10.1, 0.05], at=[0, 0, 15.62], colour=CAPT, metal=True),
                dict(pts=POINTER, d=1.0, turn=120, colour="#ececec"),
            ]
        ),
        base="screen deck",
        c="drw",
        src="G13+G9",
        tol=0.1,
    ),
    look=dict(
        type="knob", style="knob_pointer fluted spun_top", cap_color="#1b1b1c", body_color="#161617", ribs=18, profile_rz=CAPP
    ),
    material="hard plastic cap on a metal shaft (review)",
    colour="#161617, white pointer",
    finish=SPUN,
    detail=[
        "The same cap as the touch knobs plus a white pointer rib.",
        "The rib starts at the middle of the top, runs over the edge and down the side to the collar.",
        "The guide draws it at MIN (lower left).",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=pub(270, "G312")),
    mount="pushed on a metal shaft (review)",
    refs=[
        ("G13", "side view"),
        ("G9", "plan with pointer"),
        ("TOP", "straight on"),
        ("BACK", "real unit"),
        ("REAL_UL", "real unit from above"),
        ("SIDE_L", "outline from the side, real unit"),
    ],
    build=[
        "Revolve the profile.",
        "Cut 17 V grooves, 20 degrees apart, the first at 0 degrees from the x axis; the place at 120 degrees belongs to the pointer.",
        "Add the white rib, 1.0 mm wide, 0.5 mm proud.",
    ],
)
P.part(
    "dial",
    "Data dial",
    "encoder",
    dict(
        dia=g13(28.0, "lower edge", 0.1),
        h=g13(
            72.55,
            "top line; at an angle it reads 18.6 (HERO) and 19.5 (HIGH) above its deck, and the outline lies on the straight rear picture",
        )
        - H,
        top_dia=g13(21.18, "top line", 0.1),
        ring_dia=g9(39.47, "F1796", 0.1),
    ),
    dims=dict(
        bottom_above_deck=g13(0.15, "z 53.55", 0.1),
        edge_dia_below_chamfer=g13(23.74, "z 70.84", 0.1),
        top_chamfer_w=g13(1.28, "r 11.87 to 10.59", 0.1),
        top_chamfer_h=g13(1.71, "z 70.84 to 72.55", 0.1),
        dish_outer_dia=g9(39.47, "F1796: rim of the round dish in the deck; reads 39.2 on two renders", 0.3),
        dish_floor_dia=g9(30.86, "F1821: inner circle of the dish", 0.1),
        opening_dia=g9(30.86, "F1821", 0.1),
        dish_depth=photo(
            1.5,
            "HIGH+BACK",
            "laid flat at deck height the inner rim lies 1.2 to 1.9 off its place on the render, 0.6 to 2.2 on the shop photo",
            0.5,
        ),
        flute_count=g9(15, "counted, 24 degrees apart", 0),
        flute_w=g9(2.49, "12 degrees at r 11.86", 0.1),
        flute_floor_r_at_top=g9(11.12, "deepest point at the top edge", 0.1),
        flute_outer_r=g9(13.35, "lower end", 0.1),
        flute_z0_above_deck=g13(3.32, "z 56.72", 0.15),
        flute_z1_above_deck=g13(18.44, "z 71.84", 0.15),
    ),
    profile=dict(
        kind="solids",
        what="turned cap, 15 round flutes, spun top; the turned outline alone is look.profile_rz",
        solids=S.r2(
            [dict(rz=base0(DIALP), colour=CAPB)]
            + S.round_flutes(356, 24, 15, 13.35, 3.32, 11.12, 18.44, 2.49, 0.74)
            + [dict(cyl=[21.1, 0.05], at=[0, 0, 19.12], colour=CAPT, metal=True)]
        ),
        base="screen deck",
        c="drw",
        src="G13+G9",
        tol=0.1,
    ),
    look=dict(
        type="encoder",
        style="large fluted no_pointer spun_top",
        cap_color="#1b1b1c",
        body_color="#161617",
        ribs=15,
        profile_rz=DIALP,
    ),
    material="hard plastic (est)",
    colour="#161617",
    finish=SPUN,
    detail=[
        "15 round finger flutes, each a soft oval from near the bottom up to the top chamfer.",
        "It stands over a dished ring in the deck.",
    ],
    motion=dict(
        kind="rotate and push",
        axis="z",
        range_deg=pub(360, "G312", "endless"),
        push_mm=est(0.5, "usual for an encoder with a push switch", 0.3),
    ),
    refs=[
        ("G13", "side view"),
        ("G9", "plan with 15 flutes and the dish"),
        ("HERO", "dial and dish at an angle"),
        ("BACK", "real unit"),
        ("SIDE_R", "outline from the side, real unit"),
        ("REAL_UR", "real unit from above"),
    ],
    build=[
        "Revolve the profile.",
        "Cut 15 flutes: cylinders of about 2.5 mm chord, 24 degrees apart, one at 356 degrees from the x axis.",
        "Cut the dish into the deck: a cone from 39.5 mm at the surface to 30.9 mm at its floor, 1.5 mm deep.",
    ],
    unknown=["what lies under the dial inside the dish"],
)
XO = [
    [-4.5, 2.05],
    [-3.18, 15.25],
    [-2.9, 16.15],
    [-2.3, 16.8],
    [-1.2, 17.05],
    [1.2, 17.05],
    [2.3, 16.8],
    [2.9, 16.15],
    [3.18, 15.25],
    [4.5, 2.05],
]
XE = [[-10.0, 2.05], [-9.7, 16.6], [-9.3, 17.05], [9.3, 17.05], [9.7, 16.6], [10.0, 2.05]]
P.part(
    "xfader_cap",
    "Crossfader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=g9(20.0, "long side: y 114.94 to 134.95 on the unit", 0.1),
            d=g9(9.0, "x 278.02 to 287.02 on the unit", 0.1),
            h=g14(
                70.45, "F357; the white line 0.5 below the top, drawn at 16.55 above the deck, reads 16.4 (HIGH) and 15.9 (HERO)"
            )
            - H,
            color="#121213",
            finish="satin",
            line=True,
            line_color="#f2f2f2",
            shape="fin",
        )
    ),
    dims=dict(
        bottom_above_deck=g14(2.05, "z 55.45", 0.1),
        width_below_the_top=g14(6.36, "at z 68.65", 0.1),
        top_edge_r=g14(1.9, "arcs from z 68.65 to 70.45", 0.2),
        groove_w=g9(1.0, "x 282.02 to 283.02", 0.1),
        groove_rim_w=g9(2.0, "x 281.52 to 283.52", 0.1),
        groove_len_from_each_end=g9(5.17, "y 114.94 to 120.11", 0.2),
        groove_depth_in_the_top=g14(0.5, "z 69.95 against 70.45", 0.1),
        stem_w=g14(4.0, "F265 to F266", 0.1),
        stem_d=g9(1.2, "y 124.4 to 125.6", 0.1),
        stem_top_above_deck=g14(9.3, "z 62.70", 0.1),
        travel=g14(45.0, "cap centre at A 282.5, bare stem drawn at B 327.5", 0.2),
    ),
    profile=dict(
        kind="solids",
        what="own x runs along the long side of the cap (the unit turns it by 90 degrees): the body that both outlines share, the white line over top and ends, the stem below",
        solids=S.fader_cap(XE, XO, 20.0, 9.0, 1.0, (4.0, 1.2, 2.05)),
        base="screen deck",
        c="drw",
        src="G14+G9",
        tol=0.1,
    ),
    look=dict(type="crossfader", orientation="horizontal", outline_xz=XO),
    material="plastic",
    colour="#121213, white middle line",
    finish="satin",
    detail=[
        "A slim fin: 9.0 mm wide at the bottom, 6.4 mm under the rounded top, ends nearly upright.",
        "White line over the top and down both ends.",
        "The guide shows it at the A end and the bare stem at the B end.",
    ],
    motion=dict(kind="slide", axis="x", travel_mm=g14(45.0, "cap at A to stem at B", 0.2)),
    refs=[
        ("G14", "front view and stem"),
        ("G9", "plan"),
        ("HIGH", "front at an angle"),
        ("CASE", "real unit"),
        ("RV_XF", "close up"),
        ("SIDE_R", "long side, real unit"),
    ],
    build=[
        "Extrude the front outline 20.0 mm along the depth.",
        "Bevel the ends slightly.",
        "Cut the 1.0 mm groove and fill it white.",
    ],
)
# ---- rear and front pieces ---------------------------------------------------------------------------------------------------
# YP (face of the socket panel) is set above, next to the case. Pieces on a wall: own x to the right and own y down as seen from outside, height out of the wall
STEEL, BLUE, SOCK, HOLE = "#b9bcc0", "#1c86d8", "#141415", "#040405"
out9 = lambda y, how: YP - g9(y, f"top view: reaches y {y}; {how}", 0.1)
reach = lambda y: g9(-y, "top view: beyond the rear edge of the case", 0.1)
HEX = [
    [-6.85 * math.tan(math.radians(30)), -6.85],
    [6.85 * math.tan(math.radians(30)), -6.85],
    [6.85 / math.cos(math.radians(30)), 0],
    [6.85 * math.tan(math.radians(30)), 6.85],
    [-6.85 * math.tan(math.radians(30)), 6.85],
    [-6.85 / math.cos(math.radians(30)), 0],
]
NOTCH = [
    dict(
        box=[3.0, 1.2, 12],
        turn=60 * k,
        at=[round(6.85 * math.sin(math.radians(60 * k)), 3), round(-6.85 * math.cos(math.radians(60 * k)), 3), 1.0],
        cut=True,
    )
    for k in range(6)
]
P.part(
    "jack_635",
    "6.35 mm output socket with ring nut",
    "socket",
    dict(
        dia=g13(15.3, "F458, washer", 0.1),
        hole_dia=g13(6.5, "F1271", 0.1),
        protrude=photo(
            7.21,
            "BACK+G9",
            "panel at y 2.75 to the tip of the bush drawn at y -4.46; the shop photo reads about 3.6, the top render 5.3 beyond the rear edge",
            0.9,
        ),
    ),
    look=dict(type="socket", style="jack_6_35 hex black"),
    dims=dict(
        washer_dia=g13(15.5, "F460", 0.1),
        nut_width_across_corners=g9(15.17, "x 271.94 to 287.11 from above", 0.1),
        nut_width_across_flats=g13(13.70, "z 13.85 to 27.55", 0.1),
        nut_corner_r=g13(1.0, "corner arcs", 0.1),
        nut_protrude=photo(
            5.27, "BACK+G9", "panel at y 2.75 to the front of the nut drawn at y -2.52; the shop photo reads about 1.7", 0.9
        ),
        nut_notches=g13(6, "one in the middle of each flat", 0),
        nut_notch_w=g13(3.0, "x 278.0 to 281.0, at the outside", 0.05),
        nut_notch_w_inside=g13(2.4, "at its floor", 0.05),
        nut_notch_depth=g13(0.6, "side of the nut to the floor of the notch", 0.05),
        nut_collar_dia=g13(12.4, "thin round wall at the floor of the notches, its inner line is 11.7", 0.1),
        bush_dia=photo(
            10.6,
            "RV_CV+G13",
            "on the photo of a real unit the bush is 1.63 times as wide as its hole; F439 of the drawing is 10.6",
            0.3,
        ),
        bush_face_dia=g13(9.0, "F1273: the bevel of its face begins here", 0.1),
        bush_inner_edge_dia=g13(7.5, "F1269", 0.1),
        pitch=g13(17.0, "x 279.5, 296.5, 313.5, 330.5", 0.05),
    ),
    profile=dict(
        kind="solids",
        what="washer, six-sided nut with a notch in each flat, bush, dark bottom of the hole",
        solids=S.r2(
            [
                S.ring([[5.9, 0], [7.75, 0], [7.75, 0.8], [5.9, 0.8]]),
                dict(xy=S.fillet(HEX, 1.0), holes=[S.circle(11.7)], h=4.47, at=[0, 0, 0.8]),
            ]
            + NOTCH
            + [
                S.ring([[5.85, 0.8], [6.2, 0.8], [6.2, 5.1], [5.85, 5.1]]),
                S.ring([[3.25, -8], [5.3, -8], [5.3, 6.1], [4.5, 7.0], [3.75, 7.21], [3.25, 6.4]]),
                dict(cyl=[6.6, 0.5], at=[0, 0, -8], colour=HOLE),
            ]
        ),
        base="face of the socket panel",
        c="drw",
        src="G13+G9+RV_CV",
        tol=0.3,
    ),
    material="black plastic nut and bush, metal contacts",
    colour="#141415",
    finish="satin black",
    standard="jack_6_35_thread_rean_nrj6hf",
    detail=[
        "On the real unit the bush fills the nut: 10.6 mm wide, its face falls off in two soft bevels to the outside and one to the hole. The guide draws it only 7.5 mm wide from above: not used.",
        "A dark gap of about half a millimetre stays between bush and nut.",
    ],
    refs=[
        ("G13", "four sockets"),
        ("G9", "nut and bush from above"),
        ("REAR", "straight on"),
        ("BACK", "real unit"),
        ("RV_CV", "close up, real unit"),
    ],
    build=[
        "Round washer 15.5 mm, on it a six-sided nut whose face stands 5.3 mm out of the socket panel, with a 3 mm notch in the middle of each flat; behind the notches a thin round wall 12.4 mm wide.",
        "Bush 10.6 mm wide, 7.2 mm out of the socket panel, hole 6.5 mm, its face bevelled from 9.0 mm outward and from 7.5 mm inward.",
    ],
)
P.part(
    "jack_35",
    "3.5 mm socket (MIDI, CV/GATE)",
    "socket",
    dict(
        dia=g13(7.5, "F3748", 0.1),
        hole_dia=g13(3.6, "F1476", 0.05),
        protrude=est(0.3, "its nose does not rise above the panel line in the top view", 0.3),
    ),
    look=dict(type="socket", style="jack_3_5 black"),
    dims=dict(
        panel_hole_dia=g13(7.5, "F3748", 0.1),
        nose_dia=g13(7.0, "F1475", 0.1),
        nose_edge_dia=g13(6.6, "F1474", 0.1),
        funnel_dia=g13(5.1, "F1473", 0.1),
        pitch=g13(12.0, "x 243.5, 255.5, 267.5 and 287.5 to 323.5", 0.05),
    ),
    profile=dict(
        kind="solids",
        what="nose with a funnel and a hole; dark bottom",
        solids=S.r2(
            [
                S.ring([[1.8, -8], [3.5, -8], [3.5, 0], [3.3, 0.3], [2.55, 0.3], [1.8, -0.7]]),
                dict(cyl=[3.8, 0.5], at=[0, 0, -8], colour=HOLE),
            ]
        ),
        base="face of the socket panel",
        c="drw",
        src="G13",
        tol=0.3,
    ),
    material="black plastic",
    colour="#101011",
    finish="satin black",
    standard="jack_3_5_plain_samesky_sj1_353",
    refs=[
        ("G13", "seven sockets, five circles each"),
        ("REAR", "straight on"),
        ("BACK", "real unit"),
        ("RV_CV", "CV/GATE sockets close up"),
    ],
    build=["Nose 7.0 mm in a 7.5 mm hole, level with the panel.", "Funnel 5.1 mm down to the 3.6 mm hole."],
)
P.part(
    "combo",
    "XLR and 6.35 mm combo socket",
    "socket",
    dict(dia=g13(24.2, "F3771, panel hole", 0.1), protrude=out9(-3.32, "front of the collar")),
    look=dict(type="socket", style="combo"),
    dims=dict(
        collar_dia=g13(23.4, "F1058", 0.1),
        collar_edge_bevel=g9(1.0, "corner of the collar in the top view", 0.1),
        mouth_dia=g13(19.3, "inside of the collar", 0.2),
        insert_dia=g13(15.7, "F1065", 0.1),
        insert_edge_dia=g13(14.7, "F1053", 0.1),
        jack_hole_dia=g13(6.6, "middle opening, F1035", 0.2),
        pin_hole_dia=g13(3.6, "F1051", 0.1),
        pin_circle_r=g13(5.0, "pin holes left and right of the middle", 0.2),
        key_w=g13(7.49, "F1055, latch window at the top", 0.2),
        insert_below_collar=est(1.5, "on the close-up its face lies a little behind the collar", 1),
    ),
    profile=dict(
        kind="solids",
        what="collar, black floor, insert with the jack hole and three pin holes that open into it, latch window at the top",
        solids=S.r2(
            [
                S.ring([[9.65, -12], [11.7, -12], [11.7, 5.07], [10.7, 6.07], [9.65, 6.07]]),
                dict(box=[7.49, 4.5, 6], at=[0, -10.4, 3.2], cut=True),
                dict(cyl=[19.4, 1], at=[0, 0, -12], colour=HOLE),
                dict(inset=[[0, -12], [0, 4.07], [0.5, 4.57]], w=15.7, d=15.7, r=7.849, colour="#1d1d1f"),
                dict(cyl=[6.6, 30], at=[0, 0, -11], cut=True),
            ]
            + [dict(cyl=[3.6, 30], at=[x, y, -11], cut=True) for x, y in ((-5, 0), (5, 0), (0, 5))]
        ),
        base="face of the socket panel",
        c="drw",
        src="G13+G9",
        tol=0.3,
    ),
    material="black plastic",
    colour="#141415",
    finish="satin black",
    standard="combo_neutrik_ncj6fi_ncj10fi",
    detail=[
        "The three pin holes (left, right, bottom) run into the jack hole; a gold contact shows in the right one on the close-up."
    ],
    refs=[
        ("G13", "two sockets"),
        ("G9", "collar from above"),
        ("REAR", "straight on"),
        ("BACK", "real unit"),
        ("RV_CV", "close up, real unit"),
    ],
    build=[
        "Collar 23.4 mm, 6.1 mm out of the socket panel, 1 mm bevel.",
        "Recessed round insert 15.7 mm with the jack hole and three pin holes (left, right, bottom).",
        "One screw at its upper left and one at its lower right, seen from behind.",
    ],
    unknown=["depth of the insert"],
)
P.part(
    "knob_side",
    "Gain, headphone and cue knob",
    "knob",
    dict(
        dia=g9(10.5, "x 133.75 to 144.25; fits all six pictures", 0.1),
        protrude=photo(
            7.8,
            "BACK+TOP",
            "rear gain knobs: tip at y -4.75 on a photo of a real unit and at y -5.4 on the straight top render, out of the panel at y 2.75",
            0.8,
        ),
    ),
    look=dict(
        type="knob",
        style="smooth knurled pointer",
        body_color="#141415",
        cap_color="#1a1a1b",
        profile_rz=[[5.25, 0], [5.25, 6.85], [4.25, 7.8], [0, 7.8]],
    ),
    dims=dict(
        hole_dia=g13(11.5, "F3762; 11.6 on the front", 0.1),
        face_dia=g13(8.5, "F4160", 0.1),
        edge_bevel_w=g9(1.0, "corner in the top view", 0.1),
        edge_bevel_len=g9(0.95, "y -7.72 to -8.67", 0.1),
        pointer_w=g13(1.0, "F4521 to F4523", 0.05),
        pointer_len=g14(3.22, "z 19.40 to 22.62, from r 1.0 to the edge of the face", 0.05),
        pointer_groove=g9(0.95, "notch in the top view", 0.1),
        knurl_teeth=g14(120, "teeth counted, 3 degrees apart", 0),
        knurl_depth=g14(0.05, "zigzag of the outline", 0.02),
        front_protrude=photo(
            6.4,
            "HIGH+HERO+RIGHT+TOP",
            "front knobs out of the front wall: 6.4, 5.7 to 6.0, 5.5 to 6.2 (real unit) and 7.2 on four pictures",
            0.7,
        ),
        drawn_protrude=g9(
            11.41,
            "the guide draws the front knobs from y 375.03 to 386.44 and the rear ones just as far out of their panel; no picture shows them that long",
            0.1,
        ),
    ),
    profile=dict(
        kind="solids",
        what="turned cap and its white bar, which points up (away from the desk) at rotation 0",
        solids=S.r2(
            [
                dict(rz=[[0, 0], [5.25, 0], [5.25, 6.85], [4.25, 7.8], [0, 7.8]], colour="#141415"),
                dict(
                    pts=[[1.0, 7.7], [1.0, 7.83], [4.27, 7.83], [5.28, 6.87], [5.28, 6.0], [5.1, 6.0], [5.1, 6.8], [4.2, 7.7]],
                    d=1.0,
                    turn=-90,
                    colour="#ececec",
                ),
            ]
        ),
        base="the wall it stands on: the socket panel, or 1.4 mm inside the front wall",
        c="photo",
        src="BACK+TOP+G9",
        tol=0.8,
        note="diameter and bevel from the drawing, length from the pictures",
    ),
    material="plastic",
    colour="#141415, white pointer",
    finish="satin, fine straight knurl all round",
    motion=dict(kind="rotate", axis="y", range_deg=pub(270, "G312")),
    detail=[
        "On the pictures the white bar runs on over the bevel to the side of the knob.",
        "The same knob four times: the two at the front show about 1.4 mm less of themselves than the two at the rear, so they are placed that much deeper.",
        "The bevel is glossier than the face and the side.",
    ],
    unknown=[
        "whether the knobs can be pushed in or pulled out (the guide draws them 3.6 to 5 mm longer than any picture shows; three reviews say nothing about it)"
    ],
    refs=[
        ("G9", "side view, knurl"),
        ("G13", "face with pointer"),
        ("REAR", "straight on"),
        ("RIGHT", "the two at the front of a real unit"),
        ("BACK", "the two at the rear"),
        ("HIGH", "the two at the front"),
        ("RV_FRONT", "the two at the front close up"),
        ("RV_CV", "one at the rear close up"),
    ],
    build=[
        "Cylinder 10.5 mm with fine knurl and a 1 mm bevel at the face, 7.8 mm out of the socket panel, 6.4 mm out of the front wall.",
        "White bar 1.0 mm wide from 1.0 mm beside the middle to the edge and on over the bevel.",
        "It leaves a 0.5 mm gap in its 11.5 mm hole.",
    ],
)
P.part(
    "switch_slide",
    "Slide switch (LINE/INST, +48V)",
    "switch",
    dict(w=g13(5.5, "F3746, opening", 0.05), hgt=g13(4.0, "F3746, opening", 0.05), protrude=out9(-1.66, "tips of the ribs")),
    look=dict(type="switch", style="slide", orientation="horizontal", cap_color="#1a1a1b"),
    dims=dict(
        slider_w=photo(2.9, "REAR", "ribbed block in all three switches", 0.3),
        ribbed_zone_w=g13(4.5, "the guide draws the ribs over 4.5 mm, x 152.25 to 156.75", 0.1),
        slider_h=g13(3.0, "z 17.7 to 20.7", 0.05),
        rib_pitch=g13(0.6, "lines of the ribbed top", 0.05),
    ),
    profile=dict(
        kind="solids",
        what="dark floor and the slider at the left end of its opening (seen from outside); turned by 180 degrees it stands at the right end",
        solids=S.r2(
            [
                dict(box=[6.4, 4.8, 0.5], at=[0, 0, -3], colour=HOLE),
                dict(box=[2.9, 3.0, 6.81], at=[-1.2, 0, -2.4], r=0.15, colour="#1a1a1b"),
            ]
            + [dict(box=[0.28, 3.4, 0.6], at=[-1.2 + (k - 1.5) * 0.6, 0, 4.1], cut=True) for k in range(4)]
        ),
        base="face of the socket panel",
        c="photo",
        src="REAR+G13",
        tol=0.4,
    ),
    material="plastic",
    colour="#1a1a1b",
    finish="satin",
    detail=[
        "The render shows a ribbed block 2.9 mm wide that stands at one end of the 5.5 mm opening: at INST on input 1, at LINE on input 2, at ON on the +48V switch. The guide draws it wider and in the middle."
    ],
    motion=dict(
        kind="slide",
        axis="x",
        travel_mm=photo(2.3, "REAR", "opening 5.5 less the block, less a gap of 0.1 to 0.2 at each end", 0.4),
    ),
    standard="slide_switch_small",
    refs=[
        ("G13", "three switches"),
        ("REAR", "straight on"),
        ("BACK", "real unit"),
        ("RV_CV", "two of them close up, real unit"),
    ],
    build=[
        "Opening 5.5 x 4.0 mm, ribbed slider 2.9 x 3.0 mm at one end of it; its ribs reach 1.7 mm beyond the rear edge of the case."
    ],
)
port = lambda x, y, w, h, x2=0: dict(box=[w, h, 9], r=0.4, at=[x, y, -7], cut=True)
P.part(
    "usb_a",
    "Double USB type A socket",
    "socket",
    dict(
        w=g13(15.5, "F3753 to F3750", 0.1),
        hgt=g13(16.62, "z 14.26 to 30.88", 0.1),
        protrude=est(0.0, "nothing of it shows in the top view", 0.3),
    ),
    look=dict(type="socket", style="usb_a blue double"),
    dims=dict(
        panel_opening_corner_r=g13(1.55, "corner arcs", 0.1),
        shell_w=g13(13.1, "x 108.0 to 121.1", 0.1),
        port_w=g13(11.3, "x 108.91 to 120.21", 0.2),
        upper_port_z=g13(27.2, "middle of the upper port", 0.3),
        lower_port_z=g13(18.7, "middle of the lower port", 0.3),
        port_pitch=g13(8.5, "z 18.70 to 27.20", 0.05),
        port_h=g13(4.05, "z 25.45 to 29.50", 0.1),
        tongue_w=g13(10.3, "inner lines", 0.1),
        tongue_h=g13(1.28, "z 27.20 to 28.48, in the upper half of the port", 0.1),
    ),
    profile=dict(
        kind="solids",
        what="shell with two ports, a blue tongue in the upper half of each, dark bottom",
        solids=S.r2(
            [
                dict(box=[13.1, 15.4, 9], r=0.8, at=[0, 0, -9], colour=STEEL, metal=True),
                port(0, -4.90, 11.3, 4.05),
                port(0, 3.57, 11.3, 4.05),
                dict(box=[11.2, 14.8, 0.4], at=[0, 0, -7.2], colour=HOLE),
                dict(box=[10.3, 1.28, 5.5], at=[0, -5.27, -6.5], colour=BLUE),
                dict(box=[10.3, 1.28, 5.5], at=[0, 3.23, -6.5], colour=BLUE),
            ]
        ),
        base="face of the socket panel",
        c="drw",
        src="G13",
        tol=0.3,
    ),
    material="steel shell, blue tongue",
    colour="#b9bcc0 shell, #1c86d8 tongue",
    finish="bright metal",
    standard="usb_a_stacked",
    refs=[
        ("G13", "two ports one above the other"),
        ("REAR", "straight on, blue tongues"),
        ("BACK", "real unit"),
        ("RV_LINK", "close up, real unit"),
    ],
    build=["Rounded opening 15.5 x 16.6 mm.", "Two shells one above the other with blue tongues."],
)
UB = [[-4.22, 5.11], [4.22, 5.11], [4.22, -1.19], [3.3, -2.14], [3.3, -5.64], [-3.3, -5.64], [-3.3, -2.14], [-4.22, -1.19]]
P.part(
    "usb_b",
    "USB type B socket (USB 3 form)",
    "socket",
    dict(w=g13(13.0, "F3759", 0.1), hgt=g13(13.32, "F3759", 0.1), protrude=est(0.0, "nothing of it shows in the top view", 0.3)),
    look=dict(type="socket", style="usb_b blue"),
    dims=dict(
        panel_opening_corner_r=g13(1.1, "corner arcs", 0.1),
        shell_w=g13(12.0, "outer line", 0.1),
        shell_h=g13(12.4, "outer line", 0.1),
        mouth_w=g13(8.44, "lower square part", 0.2),
        upper_part_w=g13(6.6, "x 91.93 to 98.53, narrow part on top", 0.1),
        upper_part_h=g13(2.6, "z 24.10 to 26.70", 0.1),
        tongue_w=g13(5.6, "x 92.43 to 98.03", 0.1),
        tongue_h=g13(3.2, "z 18.20 to 21.40", 0.1),
        upper_tongue_h=g13(1.5, "z 24.6 to 26.1", 0.1),
    ),
    profile=dict(
        kind="solids",
        what="shell with a mouth that is square below and narrow on top, a blue tongue in each part",
        solids=S.r2(
            [
                dict(box=[12.0, 12.4, 9], r=0.5, at=[0, 0, -9], colour=STEEL, metal=True),
                dict(xy=UB, h=10, at=[0, 0, -7], cut=True),
                dict(xy=UB, h=0.4, at=[0, 0, -7.2], colour="#0d3f6b"),
                dict(box=[5.6, 3.2, 5.5], at=[0, 1.26, -6.8], colour=BLUE),
                dict(box=[5.6, 1.5, 5.5], at=[0, -4.29, -6.8], colour=BLUE),
            ]
        ),
        base="face of the socket panel",
        c="drw",
        src="G13",
        tol=0.3,
    ),
    material="steel shell, blue tongue",
    colour="#b9bcc0 shell, #1c86d8 tongue",
    finish="bright metal",
    standard="usb_b_receptacle",
    detail=["It has the extra narrow part above the square one that a USB 3 type B socket has."],
    refs=[("G13", "outline"), ("REAR", "straight on, blue"), ("BACK", "real unit"), ("RV_LINK", "close up, real unit")],
    build=["Rounded opening, steel shell with a square lower and a narrow upper part, blue tongues."],
)
P.part(
    "rj45",
    "LINK network socket",
    "socket",
    dict(
        w=g13(16.74, "F3756", 0.1),
        hgt=g13(14.5, "z 13.83 to 28.33", 0.1),
        protrude=est(0.0, "nothing of it shows in the top view", 0.3),
    ),
    look=dict(type="socket", style="rj45"),
    dims=dict(
        mouth_w=g13(12.5, "F1639", 0.2),
        mouth_top_z=g13(25.2, "F1639", 0.1),
        mouth_bottom_z=g13(18.3, "shoulder above the lamps", 0.3),
        contacts=g13(10, "contact lines counted in the drawing", 0),
        contact_pitch=g13(1.02, "F1782 to F1790", 0.02),
        led_w=g13(3.07, "x 60.94 to 64.01", 0.1),
        led_h=g13(1.9, "z 15.55 to 17.45", 0.1),
        latch_w=g13(6.25, "F1791", 0.1),
        latch_z=g13(16.7, "lower end of the latch opening", 0.3),
    ),
    profile=dict(
        kind="solids",
        what="steel frame, black insert, mouth with the latch part below, two lamps, ten gold contacts",
        solids=S.r2(
            [
                dict(box=[16.3, 14.1, 9], r=0.4, at=[0, 0, -9], colour="#b0aca4", metal=True),
                dict(box=[14.9, 12.9, 10], at=[0, 0.1, -8.5], cut=True),
                dict(box=[14.9, 12.9, 8.2], at=[0, 0.1, -8.5], colour="#101011"),
                dict(
                    xy=[
                        [-6.25, -4.12],
                        [6.25, -4.12],
                        [6.25, 2.78],
                        [3.15, 2.78],
                        [3.15, 4.38],
                        [-3.15, 4.38],
                        [-3.15, 2.78],
                        [-6.25, 2.78],
                    ],
                    h=12,
                    at=[0, 0, -8],
                    cut=True,
                ),
                dict(box=[12.4, 7.0, 0.3], at=[0, -0.6, -8.2], colour=HOLE),
            ]
            + [
                dict(box=[3.07, 1.9, 4], at=[x, 4.58, -3.9], r=0.3, colour=c, glow=0.5)
                for x, c in ((-5.355, "#3fae5a"), (5.35, "#d9a01c"))
            ]
            + [dict(box=[0.4, 2.6, 0.3], at=[1.02 * (k - 4.5), -2.8, -4.5], colour="#b08d3a") for k in range(10)]
        ),
        base="face of the socket panel",
        c="drw",
        src="G13",
        tol=0.3,
    ),
    material="steel shell, black insert",
    colour="#b0aca4 shell",
    finish="bright metal",
    light=dict(colour="green on the left, amber on the right, seen from behind", where="two small lamps in the lower corners"),
    standard="rj45_jack_bare",
    refs=[
        ("G13", "contacts, latch and lamps"),
        ("REAR", "straight on, both lamps lit"),
        ("BACK", "real unit"),
        ("RV_LINK", "close up"),
    ],
    build=["Steel frame 16.7 x 14.5 mm, latch side down.", "Two lamps in the lower corners."],
)
P.part(
    "dc",
    "Power input 19 V",
    "socket",
    dict(w=g13(9.4, "F3772", 0.1), hgt=g13(11.4, "F3772", 0.1), protrude=est(0.0, "nothing of it shows in the top view", 0.3)),
    look=dict(type="socket", style="dc"),
    dims=dict(
        hole_dia=g13(6.3, "F2536", 0.05),
        hole_z=g13(20.70, "F2536", 0.05),
        pin_dia=g13(2.0, "F2537", 0.05),
        corner_r=g13(0.7, "corner arcs", 0.1),
    ),
    profile=dict(
        kind="solids",
        what="block, round hole above its middle, metal pin, dark bottom",
        solids=S.r2(
            [
                dict(box=[9.3, 11.3, 9], r=0.7, at=[0, 0, -9]),
                dict(cyl=[6.3, 10], at=[0, -1.0, -8], cut=True),
                dict(cyl=[6.2, 0.3], at=[0, -1.0, -8.1], colour=HOLE),
                dict(rz=[[0, 0], [1.0, 0], [1.0, 5.6], [0.6, 6.0], [0, 6.0]], at=[0, -1.0, -8], colour="#c9c6bf", metal=True),
            ]
        ),
        base="face of the socket panel",
        c="drw",
        src="G13",
        tol=0.3,
    ),
    material="black plastic, metal pin",
    colour="#0f0f10",
    finish="satin black",
    standard="dc_jack_pcb_5_5x2_1",
    refs=[("G13", "block, hole and pin"), ("REAR", "straight on"), ("RV_LINK", "close up, real unit")],
    build=["Black block 9.4 x 11.4 mm level with the panel, round hole 6.3 mm, pin 2.0 mm."],
)
HOOKT = photo(0.8, "RV_LINK", "cut edge at the lower end reads 0.6 to 0.9", 0.3)
HOOKC = [
    [-9.175, 3.21],
    [2.6, 3.21],
    [3.25, 3.35],
    [3.8, 3.85],
    [4.27, 4.55],
    [5.0, 5.16],
    [5.85, 5.42],
    [6.58, 5.46],
    [7.3, 5.36],
    [8.05, 5.02],
    [8.7, 4.4],
    [9.05, 3.7],
    [9.175, 2.88],
]
HOOKI = [
    [8.38, 2.88],
    [8.25, 3.45],
    [7.85, 4.05],
    [7.3, 4.45],
    [6.58, 4.66],
    [5.8, 4.6],
    [5.2, 4.25],
    [4.72, 3.7],
    [4.25, 3.05],
    [3.6, 2.56],
    [2.7, 2.41],
    [-9.175, 2.41],
]
P.part(
    "cable_hook",
    "Restraint for the power cable",
    "other",
    dict(w=g13(9.10, "F3828", 0.05), hgt=g13(18.35, "z 29.32 to 47.67", 0.05), protrude=out9(-2.71, "its outermost line")),
    dims=dict(
        top_radius=g13(4.55, "F3828, half round top", 0.05),
        sheet=HOOKT,
        flat_face_out=out9(-0.46, "line of the flat part from above"),
        channel_from_z=g13(34.49, "line where the channel begins; the bend above it starts at 35.48", 0.05),
        channel_crest_z=g13(31.92, "line at its outermost point", 0.05),
        channel_radius=g13(2.58, "half of z 34.49 to 29.32", 0.1),
        post_dia=g9(7.0, "x 36.54 to 43.53, between panel, strip and screw", 0.1),
    ),
    look=dict(type="label", style="metal hook"),
    profile=dict(
        kind="solids",
        what="strip seen from the side, [down from its middle, out of the panel]: flat, then a half round channel at its lower end; round top; the post behind it carries the thumb screw",
        solids=S.r2(
            [
                dict(
                    pts=HOOKC + HOOKI,
                    d=9.1,
                    turn=90,
                    within=dict(xy=S.arc(0, -4.625, 4.55, 180, 360, 12) + [[4.55, 10], [-4.55, 10]], h=12, at=[0, 0, -2]),
                ),
                dict(cyl=[7.0, 4.36], at=[0, -2.7, 0], colour="#8f8d8a", metal=True),
            ]
        ),
        base="face of the socket panel",
        c="drw",
        src="G9+G13+RV_LINK",
        tol=0.4,
    ),
    material="metal strip",
    colour="#17171a",
    finish="black, smooth, glossy",
    detail=[
        "The upper half is flat; below the screw the strip swells outward into a half round channel 5.2 mm wide that clamps the cable against the panel.",
        "The screw is bright metal, the strip black; a small number is stamped in the flat part of the real one.",
    ],
    refs=[
        ("G13", "front view with bends"),
        ("G9", "from above"),
        ("REAR", "straight on"),
        ("BACK", "real unit"),
        ("RV_LINK", "close up, real unit"),
    ],
    build=[
        "Flat strip 0.8 mm thick with a half round top, 2.4 mm in front of the panel on a 7 mm post.",
        "At its lower end a half round channel of 2.6 mm radius, open to the panel.",
    ],
    unknown=["its thickness better than 0.3 mm"],
)
P.part(
    "hook_screw",
    "Knurled thumb screw of the restraint",
    "screw",
    dict(dia=g9(8.05, "x 36.0 to 44.1", 0.1), h=g9(6.0, "y -7.62 to -1.61", 0.1)),
    dims=dict(
        face_dia=g13(7.0, "inner circle", 0.1),
        bevel=g9(0.5, "corner in the top view", 0.1),
        ribs=g13(40, "teeth counted, 9 degrees apart", 0),
    ),
    profile=dict(
        kind="solids",
        what="toothed ring outline pulled up, bevelled",
        solids=S.r2(
            [
                dict(
                    xy=[
                        [
                            (4.03 if k % 2 else 3.72) * math.cos(math.pi * k / 40),
                            (4.03 if k % 2 else 3.72) * math.sin(math.pi * k / 40),
                        ]
                        for k in range(80)
                    ],
                    h=6.0,
                    within=dict(rz=[[0, 0], [4.03, 0], [4.03, 5.5], [3.53, 6.0], [0, 6.0]]),
                )
            ]
        ),
        base="its own lower face",
        c="drw",
        src="G9+G13",
        tol=0.1,
    ),
    look=dict(type="screw", style="knurled thumb screw"),
    material="nickel plated metal",
    colour="#a9a7a4",
    finish="bright, straight knurl, fine turned circles on its face",
    refs=[
        ("G9", "side view"),
        ("G13", "face"),
        ("REAR", "straight on"),
        ("BACK", "real unit"),
        ("RV_LINK", "close up, real unit"),
    ],
    build=["Cylinder with a straight knurl and a small bevel."],
)
P.part(
    "power_button",
    "Power button",
    "button",
    dict(dia=g13(9.24, "F4965", 0.05), hole_dia=g13(10.0, "F3758", 0.05), protrude=out9(-3.02, "its face")),
    look=dict(
        type="button",
        style="round_icon grey",
        cap_icon="power",
        cap_color="#a9a9ac",
        profile_rz=[[4.62, 0], [4.56, 5.27], [4.0, 5.77], [0, 5.77]],
    ),
    dims=dict(
        face_dia=g13(8.0, "F4962", 0.05), edge_bevel=g9(0.5, "corner in the top view", 0.05), icon_dia=g13(4.8, "power sign", 0.3)
    ),
    profile=dict(
        kind="solids",
        what="turned cap and a thin power sign: open ring and bar",
        solids=S.r2(
            [
                dict(rz=[[0, -1], [4.62, -1], [4.62, 0], [4.56, 5.27], [4.0, 5.77], [0, 5.77]]),
                dict(
                    xy=S.arc(0, 0, 2.4, -50, 230, 24) + S.arc(0, 0, 2.0, 230, -50, 24), h=0.03, at=[0, 0, 5.76], colour="#6e6e72"
                ),
                dict(box=[0.4, 2.0, 0.03], at=[0, -1.8, 5.76], colour="#6e6e72"),
            ]
        ),
        base="socket panel face",
        c="drw",
        src="G9+G13",
        tol=0.2,
    ),
    material="plastic",
    colour="#a9a9ac",
    finish="mid grey, satin, its face a little brighter than its side; sign in a darker line",
    detail=[
        "A latching button: on the photo of a real unit that is switched off it stands about 1 mm further out than drawn.",
        "On the review photos its face is nearly white with the sign in grey.",
    ],
    motion=dict(kind="press", axis="y", travel_mm=est(1.5, "usual for a latching power button", 0.7)),
    refs=[
        ("G13", "circles and sign"),
        ("G9", "side view"),
        ("REAR", "straight on"),
        ("BACK", "real unit"),
        ("RV_LINK", "close up, real unit"),
    ],
    build=["Low cylinder with a 0.5 mm bevel in a 10 mm hole.", "Power sign engraved or printed."],
)
P.part(
    "lock_slot",
    "Security lock slot",
    "socket",
    dict(
        w=g13(7.0, "x 147.5 to 154.5", 0.05),
        hgt=g13(3.0, "z 34.40 to 37.40", 0.05),
        recess=est(1.5, "depth of the dish round it, read by eye on the render", 1),
    ),
    look=dict(type="socket", style="kensington"),
    dims=dict(
        dish_w=g13(11.93, "x 145.03 to 156.96", 0.05),
        dish_h=g13(7.93, "z 31.94 to 39.87", 0.05),
        dish_floor_w=g13(9.27, "x 146.36 to 155.63", 0.1),
        dish_floor_h=g13(5.27, "z 33.27 to 38.54", 0.1),
    ),
    profile=dict(
        kind="solids",
        what="an oblong dish pressed into the panel, with the slot in its floor and a dark sheet behind it",
        solids=S.r2(
            [
                dict(inset=[[0, -2.6], [0, 0]], w=12.3, d=8.3, r=4.149),
                dict(inset=[[1.33, -1.5], [1.1, -1.1], [0.35, -0.25], [0, 0.02]], w=11.93, d=7.93, r=3.964, cut=True),
                dict(xy=S.slot(7.0, 3.0), h=6, at=[0, 0, -4], cut=True),
                dict(box=[9, 5, 0.3], at=[0, 0, -3.2], colour=HOLE),
            ]
        ),
        base="face of the socket panel",
        c="drw",
        src="G13",
        tol=0.4,
    ),
    material="pressed in the steel panel",
    colour="#212123",
    finish="like the panel; the slot is dark",
    standard="kensington_slot",
    refs=[("G13", "slot in its dish"), ("REAR", "straight on"), ("BACK", "real unit"), ("RV_REAR", "real unit")],
    build=["Oblong dish with a rounded edge, slot 7 x 3 mm with round ends in its floor."],
)
P.part(
    "rear_vent",
    "Black sheet behind the ventilation slots of the socket panel",
    "grille",
    dict(w=g13(93.2, "x 29.1 to 122.3", 0.1), hgt=g13(12.0, "z 34.4 to 46.4", 0.05), h=est(0.5, "only a dark background", 0.3)),
    dims=dict(
        slot_count=g13(23, "counted; the end ones are cut off upright", 0),
        slot_w=g13(1.94, "measured level", 0.03),
        slot_pitch=g13(4.25, "measured level", 0.01),
        slot_lean_deg=g13(30.0, "from upright; the top lies nearer to the sockets", 0.2),
        first_slot_x_at_bottom=g13(25.74, "middle of the first slot at z 34.4", 0.05),
        behind_panel=est(6.0, "far enough to look open", 3),
    ),
    look=dict(type="vent", style="slanted slots"),
    profile=dict(
        kind="solids",
        what="the slots themselves are cut in the tray",
        solids=[dict(box=[97, 15, 0.5], at=[0, 0, 0], colour=HOLE)],
        c="est",
        src="G13",
        tol=1,
    ),
    material="stands for the dark inside",
    colour="#050505",
    finish="dark, parts of the inside show through on the real unit",
    refs=[("G13", "23 slots"), ("REAR", "straight on"), ("BACK", "real unit"), ("RV_LINK", "close up, real unit")],
    build=[
        "The tray has 23 slanted slots 1.94 mm wide, 4.25 mm apart, leaning 30 degrees, clipped at x 29.1 and 122.3.",
        "Seen from behind the slots lean to the left going up.",
        "Put this black sheet about 6 mm behind them.",
    ],
)
P.part(
    "sd_slot",
    "SD card slot",
    "socket",
    dict(
        w=g14(25.1, "F446 to F447", 0.05),
        hgt=g14(3.21, "z 11.79 to 15.00", 0.05),
        recess=est(1.0, "the card sits just inside the wall", 0.7),
    ),
    look=dict(type="socket", style="sd"),
    dims=dict(
        scoop_w=g14(12.24, "F434", 0.05),
        scoop_z0=g14(9.12, "F434", 0.05),
        scoop_z1=g14(17.61, "F435", 0.05),
        scoop_r=g14(4.2, "corner arcs", 0.1),
        card_line_w=g14(22.4, "F408", 0.1),
    ),
    profile=dict(
        kind="solids",
        what="black card guide behind the wall; slot and scoop are cut in the case",
        solids=S.r2(
            [
                dict(box=[27, 10, 1], at=[0, 0, -2.6], colour="#0a0a0b"),
                dict(box=[25.0, 3.1, 14], at=[0, 0, -16], cut=True),
                dict(box=[25.6, 3.8, 0.3], at=[0, 0, -8], colour=HOLE),
            ]
        ),
        base="face of the front wall",
        c="drw",
        src="G14",
        tol=0.5,
    ),
    material="opening in the front wall",
    colour="#070707",
    finish="dark",
    standard="sd_card_slot",
    refs=[
        ("G14", "slot with a rounded finger scoop above and below"),
        ("HIGH", "front view"),
        ("RIGHT", "real unit"),
        ("RV_FRONT", "close up"),
    ],
    build=["Slot 25.1 x 3.2 mm.", "Rounded scoop 12.2 mm wide in the middle, reaching 2.7 mm above and below the slot."],
)
P.part(
    "phones_jack",
    "6.35 mm headphone socket",
    "socket",
    dict(
        dia=g14(9.2, "F385", 0.05), hole_dia=g14(6.5, "F387", 0.05), protrude=est(0.0, "nothing of it shows in the top view", 0.3)
    ),
    look=dict(type="socket", style="jack_6_35 metal"),
    dims=dict(wall_hole_dia=g14(10.3, "F451", 0.05), ring_inner_dia=g14(8.8, "F386", 0.05)),
    profile=dict(
        kind="solids",
        what="ring level with the wall, dark bottom",
        solids=S.r2(
            [
                S.ring([[3.25, -9], [4.6, -9], [4.6, -0.2], [4.4, 0], [3.7, 0], [3.25, -0.6]]),
                dict(cyl=[6.6, 0.4], at=[0, 0, -9], colour=HOLE),
            ]
        ),
        base="face of the front wall",
        c="drw",
        src="G14",
        tol=0.3,
    ),
    material="metal ring, black hole",
    colour="#cfc9bd",
    finish="bright ring",
    standard="jack_6_35_nut_neutrik_nmj2hc_s",
    detail=["Page 312 of the guide calls it 3.5 mm; page 14, the drawing and every picture show the large 6.35 mm size."],
    refs=[("G14", "four circles"), ("RIGHT", "real unit"), ("SHOP", "real unit"), ("RV_FRONT", "close up")],
    build=["Hole 10.3 mm in the wall, bright ring 9.2 mm outside and about 6.5 mm inside, level with the wall."],
)
# ---- placement: case ---------------------------------------------------------------------------------------------------------
XC, YC = float(W) / 2, float(D) / 2
P.place(
    "case",
    "body",
    W / 2,
    D / 2,
    0,
    note="its outline counts from the desk, so its origin lies at z 0; the lowest point is at 5.40",
)
P.place(
    "tray",
    "body.tray",
    W / 2,
    D / 2,
    FOOT,
    parent="body",
    note="the outer face of its bottom plate lies level with the rim of the case",
)
P.place(
    "drive_panel",
    "body.drive_panel",
    four(175.1, "middle of its outline", 0.3),
    four(242.52, "middle of its outline", 0.4),
    FOOT,
    parent="body.tray",
    note="height 0 is its outer face, which looks down; it lies level with the bottom plate",
)
for n, x in (("left", 133.5), ("right", 216.45)):
    P.place(
        "felt_strip",
        f"body.felt_{n}",
        ubay(x, "middle of the strip", 0.4),
        ubay(242.0, "middle of the strip", 0.5),
        6.7,
        parent="body.tray",
        note="between the shelf of the tray and the drive panel, hidden while the panel is closed",
    )
SIDEY = ((17.4, "1"), (143.6, "2"), (249.8, "3"), (367.8, "4"))
EDGE = [(x, y, f"{w}_{n}") for w, x in (("left", 7.5), ("right", 342.5)) for y, n in SIDEY] + [(175.2, 367.75, "front")]
for x, y, n in EDGE:
    P.place(
        "screw_edge",
        f"body.tray_screw_{n}",
        four(x, "middle of the head", 0.3),
        four(y, "middle of the head", 0.4),
        6.9,
        parent="body.tray",
        face="bottom",
        note="seat: the floor of its pocket, 1.5 inside the plate",
    )
DISH = [
    (109.9, 167.3, 9.6, "rear_left"),
    (240.1, 167.3, 9.6, "rear_right"),
    (76.8, 304.7, 11.6, "front_left"),
    (273.2, 304.7, 11.6, "front_right"),
]
for x, y, z, n in DISH:
    P.place(
        "screw_dish",
        f"body.dish_screw_{n}",
        four(x, "middle of the dish", 0.3),
        four(y, "middle of the dish", 0.4),
        ubay(z, "its top reads 8.4 (rear pair) and 10.4 (front pair) by the shift between two photos", 0.8),
        parent="body.tray",
        face="bottom",
        note="seat of its head; it points down, out of the unit",
    )
FEET = [(x, y, f"{a}_{b}") for x, b in ((25.0, "left"), (325.0, "right")) for y, a in ((27.5, "rear"), (348.0, "front"))]
for x, y, n in FEET:
    P.place(
        "foot",
        f"foot_{n}",
        g13(x, "middle of the foot in both elevations", 0.1),
        four(y, "middle of the foot", 0.5),
        0,
        parent="body.tray",
    )
    P.place(
        "screw_foot",
        f"foot_{n}.screw",
        g13(x, "middle of the foot", 0.3),
        four(y, "middle of the foot", 0.5),
        3.6,
        parent=f"foot_{n}",
        face="bottom",
        note="seat: the floor of the hole in the foot",
    )
for x, y, n in (
    (133.5, 195.4, "rear_left"),
    (216.7, 195.4, "rear_right"),
    (133.5, 288.4, "front_left"),
    (216.7, 288.4, "front_right"),
):
    P.place(
        "screw_drive_panel",
        f"body.drive_panel.screw_{n}",
        ulab(x, "middle of the head", 0.3),
        ulab(y, "middle of the head", 0.3),
        FOOT,
        parent="body.drive_panel",
        face="bottom",
        note="level with the face of the panel",
    )
for part, x, y, n in (
    ("label_serial", 176.3, 109.8, "serial"),
    ("label_rating", 173.45, 143.1, "rating"),
    ("label_radio", 125.7, 126.05, "radio"),
):
    P.place(
        part,
        f"body.label_{n}",
        ulab(x, "middle of the label", 0.4),
        ulab(y, "middle of the label", 0.4),
        5.3,
        parent="body.tray",
        note="stuck on the outer face of the bottom plate; its print looks down",
    )
TX = math.cos(math.radians(0.5)), math.sin(math.radians(0.5))
for f, x, s in (("left", 4.35, -1), ("right", 345.65, 1)):
    P.place(
        f"side_vent_{f}",
        f"body.vent_{f}",
        x,
        vent(187.2, "middle of the field", 0.5),
        vent(30.02, "middle of the field", 0.5),
        parent="body",
        axis=(s * TX[0], 0, TX[1]),
        note="x, y, z is the middle of its back; its height points out of the wall and leans with it by 0.5 degrees; the wall is cut open behind it",
    )
P.place(
    "rear_vent",
    "body.rear_vent",
    g13(75.7, "middle of the slot field", 0.1),
    YP + 6,
    g13(40.4, "middle of the slot field", 0.05),
    parent="body.tray",
    face="rear",
    note="only a dark background 6 mm behind the slots of the tray",
)
for i, (x, z) in enumerate(((24.2, 40.1), (132.9, 39.6), (203.2, 39.6), (277.5, 38.8), (333.5, 39.1))):
    P.place(
        "screw_panel",
        f"rear.panel_screw_{i + 1}",
        photo(x, "REAR", "middle of the head", 0.5),
        YP,
        photo(z, "REAR", "middle of the head; the BACK photo of a real unit reads up to 0.8 higher", 0.8),
        parent="body.tray",
        note="axis along y, head on the outside; x and z are its axis",
        face="rear",
    )

# ---- placement: screen deck ----------------------------------------------------------------------------------------------------


def at(n):
    return g9(KEYS[n]["x"], "middle of the key outlines", 0.1), g9(KEYS[n]["y"], "middle of the key outlines", 0.1)


def word(b, text, file=T, m=0.25):
    """box of the letters of one printed word: [text, x0, y0, x1, y1, letter height]"""
    q = file.box(b[0] - m, b[1] - m, b[2] + m, b[3] + m)
    return [text] + [round(float(v), 2) for v in q.rect] + [round(float(q.h), 2)]


PAPER = "#d6d6d6"


def keyword(part, words, col, mid):
    """the words of a key as print on its top face, in the colour they have when lit; the word CONFIG is white print and never lit"""
    if min(max(abs(x0 + x1 - 2 * mid[0]), abs(y0 + y1 - 2 * mid[1])) for _, x0, y0, x1, y1, _ in words) > 11.9:
        w, d = (float(P.parts[part]["dims"][k]) / 2 for k in ("top_face_w", "top_face_d"))
        P.print(
            "key_face",
            [mid[0] - w, mid[1] - d, mid[0] + w, mid[1] + d],
            "G9",
            text=" ".join(q[0] for q in words),
            level=round(float(P.parts[part]["size"]["h"]) + 0.02, 2),
            note="only the top face of the key, nothing to draw: its word stands off the middle, at the place given by the printed_text entry",
        )
    for t, x0, y0, x1, y1, size in words:
        dead = t == "CONFIG"
        P.print(
            "printed_text",
            [x0, y0, x1, y1],
            "G9",
            text=t,
            size_mm=size,
            level=round(float(P.parts[part]["size"]["h"]) + 0.02, 2),
            color=PAPER if dead else col,
            note=(
                "white print, does not light"
                if dead
                else "lit from below through the key; off it is hardly visible (#3a3a46 on the black key)"
            ),
        )


up = dict(stands_at_z=float(H))
for part, id, n, sec, name, col, words, ref in (
    ("key_upper", "transport.play", "play", "transport", "Play", GREEN, [((11.84, 52.84, 18.95, 54.96), "PLAY")], 4),
    ("key_upper", "transport.stop", "stop", "transport", "Stop", AMBER, [((35.84, 52.84, 43.28, 55.06), "STOP")], 5),
    ("key_upper", "transport.rec", "rec", "transport", "Record", RED, [((60.35, 52.84, 66.03, 55.06), "REC")], 6),
    ("key_upper", "edit.undo", "undo", "transport", "Undo", AMBER, [((11.84, 69.85, 19.96, 72.07), "UNDO")], 7),
    ("key_upper", "edit.load", "load", "transport", "Load", AMBER, [((35.84, 69.85, 43.35, 72.07), "LOAD")], 8),
    ("key_upper", "edit.save", "save", "transport", "Save", AMBER, [((60.35, 69.86, 67.54, 72.07), "SAVE")], 9),
    ("key_upper", "view.matrix", "matrix", "view", "Matrix view", AMBER, [((11.84, 86.92, 22.69, 89.07), "MATRIX")], 10),
    ("key_upper", "view.clip", "clip", "view", "Clip view", AMBER, [((35.84, 86.89, 41.97, 89.10), "CLIP")], 11),
    ("key_upper", "view.mixer", "mixer", "view", "Mixer view", AMBER, [((60.35, 86.94, 69.05, 89.05), "MIXER")], 12),
    ("key_upper", "view.navigate", "navigate", "view", "Navigate", AMBER, [((11.84, 103.92, 25.51, 106.14), "NAVIGATE")], 13),
    ("key_upper", "view.shift", "shift", "view", "Shift", RED, [((11.85, 121.08, 20.03, 123.29), "SHIFT")], 15),
    ("key_upper", "view.menu", "menu", "view", "Menu", AMBER, [((60.35, 24.82, 68.43, 26.99), "MENU")], 2),
    ("key_upper", "data.minus", "minus", "data", "Value down", AMBER, [((284.13, 70.54, 287.10, 71.22), "-")], 17),
    ("key_upper", "data.plus", "plus", "data", "Value up", AMBER, [((308.26, 69.32, 311.41, 72.44), "+")], 17),
    (
        "key_upper",
        "crossfader.assign_a",
        "assign_a",
        "crossfader",
        "Assign tracks to side A",
        AMBER,
        [((283.93, 86.83, 294.42, 89.05), "ASSIGN"), ((288.51, 90.71, 290.64, 92.93), "A")],
        18,
    ),
    (
        "key_upper",
        "crossfader.assign_b",
        "assign_b",
        "crossfader",
        "Assign tracks to side B",
        RED,
        [((308.15, 86.80, 318.63, 89.02), "ASSIGN"), ((312.73, 90.69, 314.57, 92.91), "B")],
        18,
    ),
):
    L = [word(b, w) for b, w in words]
    keyword(part, L, col, at(n))
    P.put(part, id, at(n), sec, name, light=col, cap_text=" ".join(w for _, w in words), legend=L, manual_ref=ref, **up)
CX = 56.99
for id, part, x, y, rot, name, f in (
    ("left", "key_cursor_side", 41.76, 117.50, 0, "Cursor left", "F478"),
    ("right", "key_cursor_side", 2 * CX - 41.76, 117.50, 180, "Cursor right", "F479"),
    ("up", "key_cursor_mid", CX, 109.33, 0, "Cursor up", "F476"),
    ("down", "key_cursor_mid", CX, 125.67, 180, "Cursor down", "F477"),
):
    P.put(
        part,
        f"cursor.{id}",
        (g9(x, "middle of the body outline", 0.1), g9(y, "middle of the body outline", 0.1)),
        "cursor",
        name,
        light=AMBER,
        cap_icon=f"arrow_{id}",
        rot_deg=rot,
        legend=[[f"arrow {id}"] + [round(float(v), 2) for v in T[f].rect] + [round(float(T[f].h), 2)]],
        manual_ref=14,
        **up,
    )
P.put(
    "knob_master",
    "master.volume",
    (g9(20.99, "F1867", 0.1), g9(29.99, "F1867", 0.1)),
    "master",
    "Master volume",
    label="MASTER VOL",
    angle_deg=-150,
    scale=dict(min="MIN", max="MAX", ticks_deg_from_x_axis=[120, 60]),
    manual_ref=3,
    **up,
)
P.put(
    "dial",
    "data.dial",
    (g9(305.03, "F1821", 0.1), g9(38.99, "F1821", 0.1)),
    "data",
    "Data dial, press to enter",
    manual_ref=16,
    **up,
)
P.put(
    "screen_glass",
    "screen.glass",
    (g9(175.0, "middle of the glass outline", 0.1), g9(77.5, "middle of the glass outline", 0.1)),
    "screen",
    "Touch screen",
    screen=dict(x=175.1, y=76.2, w=150.0, d=93.0),
    window=dict(x=175.0, y=77.5, w=151.55, d=95.01),
    manual_ref=1,
    **up,
)
P.place(
    "lcd",
    "screen.lcd",
    photo(175.1, "BACK+SHOP", "middle of the picture on two photos of a real unit", 0.7),
    photo(76.2, "BACK+SHOP", "middle of the picture on two photos of a real unit", 0.7),
    photo(
        float(H) - 4.2,
        "BACK+SHOP",
        "its picture plane reads 1.2 under the face of the glass; the panel itself is taken 3 thick",
        1.5,
    ),
    parent="screen.glass",
)
P.put(
    "xfader_cap",
    "crossfader.fader",
    (g9(282.52, "drawn at the A end", 0.1), g9(124.95, "middle of the cap", 0.1)),
    "crossfader",
    "Crossfader, drawn at the A end",
    slot=dict(y=125.0, x0=g9(276.52, "F1758", 0.1), x1=g9(333.5, "end line", 0.1), w=g9(3.0, "y 123.51 to 126.51", 0.05)),
    orientation="horizontal",
    cap=dict(
        w=9.0,
        d=20.0,
        h=P.parts["xfader_cap"]["size"]["cap"]["h"],
        color="#1b1b1c",
        finish="satin",
        line="white",
        line_color="#f2f2f2",
        shape="slim fin",
    ),
    side_labels=["A", "B"],
    centre_position=g9(305.0, "middle of the travel", 0.2),
    manual_ref=19,
    **up,
)

# ---- placement: slope ------------------------------------------------------------------------------------------------------------
P.put(
    "strip_glass",
    "strip.glass",
    (g9(175.0, "middle of the plate", 0.1), g9(155.12, "middle of the plate in plan", 0.1)),
    "strip",
    "Window strip of the small displays",
    stands_at_z=round(slope_z(155.12), 2),
)
KX = [60.19, 93.0, 125.8, 158.6, 191.41, 224.21, 257.02, 289.82]
for i, x in enumerate(KX):
    P.put(
        "mini_display",
        f"strip.display_{i + 1}",
        (
            g9(48.59 + 32.804 * i + 11.695, "middle of the window", 0.3),
            photo(154.40, "HIGH+HERO", "middle of the window in plan, two camera fits", 0.3),
        ),
        "strip",
        f"Display of touch knob {i + 1}",
        stands_at_z=round(slope_z(154.40), 2),
        manual_ref=20,
    )

# ---- placement: pad field deck ---------------------------------------------------------------------------------------------------
dn = dict(stands_at_z=float(LOW))
for i, x in enumerate(KX):
    P.put(
        "knob_touch",
        f"knobs.knob_{i + 1}",
        (g9(x, "middle of the circles", 0.1), g9(182.72, "middle of the circles", 0.1)),
        "knobs",
        f"Touch knob {i + 1}",
        manual_ref=20,
        **dn,
    )
CFG = "CONFIG"
for part, id, n, sec, name, col, words, ref in (
    ("key_tall", "mode.knobs", "knobs", "mode", "Knob page", AMBER, [((14.23, 178.40, 24.04, 180.62), "KNOBS")], 21),
    (
        "key_tall",
        "mode.launch",
        "launch_mode",
        "mode",
        "Launch mode",
        AMBER,
        [((14.23, 200.32, 25.77, 202.54), "LAUNCH"), ((14.23, 208.96, 24.86, 211.18), CFG)],
        24,
    ),
    (
        "key_tall",
        "mode.note",
        "note",
        "mode",
        "Note mode",
        AMBER,
        [((14.23, 218.17, 21.68, 220.39), "NOTE"), ((14.23, 226.98, 24.86, 229.20), CFG)],
        25,
    ),
    (
        "key_tall",
        "mode.step_seq",
        "step_seq",
        "mode",
        "Step sequencer mode",
        AMBER,
        [((14.23, 236.02, 27.89, 238.38), "STEP SEQ"), ((14.23, 245.18, 24.86, 247.40), CFG)],
        26,
    ),
    ("key_low", "edit.select", "select", "edit", "Select", AMBER, [((14.23, 254.41, 25.00, 256.63), "SELECT")], 27),
    ("key_low", "edit.edit", "edit", "edit", "Edit", AMBER, [((14.23, 264.68, 20.31, 266.79), "EDIT")], 27),
    ("key_low", "edit.copy", "copy", "edit", "Copy", AMBER, [((14.23, 275.31, 22.18, 277.53), "COPY")], 27),
    ("key_low", "edit.delete", "delete", "edit", "Delete", AMBER, [((14.23, 285.51, 24.72, 287.63), "DELETE")], 27),
    (
        "key_mid",
        "mode.arp",
        "arp",
        "mode",
        "Arpeggiator",
        AMBER,
        [((14.23, 297.51, 20.14, 299.63), "ARP"), ((14.23, 303.05, 25.31, 305.27), CFG)],
        28,
    ),
    ("key_mid", "mode.tap_tempo", "tap_tempo", "mode", "Tap tempo", AMBER, [((14.23, 311.16, 30.37, 313.38), "TAP TEMPO")], 29),
    ("key_low", "assign.mute", "mute", "assign", "Assign keys mute", AMBER, [((14.23, 325.77, 21.99, 327.93), "MUTE")], 32),
    ("key_low", "assign.solo", "solo", "assign", "Assign keys solo", CYAN, [((14.23, 335.83, 21.93, 338.05), "SOLO")], 32),
    ("key_low", "assign.rec_arm", "rec_arm", "assign", "Assign keys arm", RED, [((14.23, 346.30, 27.22, 348.52), "REC ARM")], 32),
    (
        "key_low",
        "assign.clip_stop",
        "clip_stop",
        "assign",
        "Assign keys stop clips",
        GREEN,
        [((14.23, 356.58, 28.68, 358.79), "CLIP STOP")],
        32,
    ),
    ("key_side", "track.master", "master", "track", "Master track", AMBER, [((314.17, 344.46, 325.80, 346.67), "MASTER")], 31),
    (
        "key_side",
        "track.stop_all",
        "stop_all",
        "track",
        "Stop all clips",
        RED,
        [((314.17, 356.93, 321.61, 359.14), "STOP"), ((314.17, 360.03, 319.45, 362.14), "ALL")],
        34,
    ),
):
    L = [word(b, w) for b, w in words]
    keyword(part, L, col, at(n))
    P.put(part, id, at(n), sec, name, light=col, cap_text=" ".join(w for _, w in words), legend=L, manual_ref=ref, **dn)
for i, y in enumerate((200.19, 218.17, 236.15, 254.13, 272.11, 290.09, 308.07, 326.06)):
    L = [word((314.17, y, 325.71, y + 2.22), "LAUNCH")]
    keyword("key_tall", L, GREEN, at(f"scene_{i + 1}"))
    P.put(
        "key_tall",
        f"launch.scene_{i + 1}",
        at(f"scene_{i + 1}"),
        "launch",
        f"Launch scene {i + 1}",
        light=GREEN,
        cap_text="LAUNCH",
        legend=L,
        manual_ref=23,
        **dn,
    )
CORNER = {(4, 4): ("pad_corner_a", 0), (5, 5): ("pad_corner_a", 180), (4, 5): ("pad_corner_b", 0), (5, 4): ("pad_corner_b", 180)}
for r in range(1, 9):
    for c in range(1, 9):
        part, rot = CORNER.get((r, c), ("pad", None))
        P.put(
            part,
            f"pads.r{r}c{c}",
            at(f"pad_{r}_{c}"),
            "pads",
            f"Pad, row {r} from the rear, column {c}",
            **(dict(rot_deg=rot) if rot is not None else {}),
            manual_ref=22,
            **dn,
        )
DIG = (
    (59.22, 60.40),
    (91.72, 93.62),
    (124.57, 126.51),
    (157.43, 159.39),
    (190.31, 192.24),
    (223.18, 225.10),
    (256.07, 257.95),
    (288.90, 290.85),
)
for i in range(8):
    L = [word((DIG[i][0], 345.82, DIG[i][1], 348.67), str(i + 1))]
    P.print(
        "printed_text",
        L[0][1:5],
        "G9",
        text=str(i + 1),
        size_mm=L[0][5],
        level=round(float(DN) + 0.02, 2),
        color="#17171a",
        note="black print on the opal key",
    )
    P.put(
        "key_track",
        f"track.select_{i + 1}",
        at(f"track_{i + 1}"),
        "track",
        f"Select track {i + 1}",
        cap_text=str(i + 1),
        light="#ffffff",
        legend=L,
        manual_ref=30,
        **dn,
    )
    P.put(
        "key_assign",
        f"track.assign_{i + 1}",
        at(f"assign_{i + 1}"),
        "track",
        f"Assign track {i + 1}",
        light=RED,
        manual_ref=33,
        **dn,
    )

# ---- placement: rear wall (x as on the top, z from the desk; the socket panel lies back in its opening: face_y) ---------------------
g13xz = lambda x, z, how="middle of its circles", tol=0.05: (g13(x, how, tol), g13(z, how, tol))
back = dict(face="rear", face_y=float(YP))
P.put("power_button", "rear.power", g13xz(27.5, 19.60), "rear", "Power button", label="POWER", manual_ref="rear 1", **back)
P.put(
    "dc",
    "rear.dc",
    g13xz(40.05, 19.70, "middle of the block"),
    "rear",
    "Power input",
    label="19V 3.42A",
    polarity="centre pin positive",
    manual_ref="rear 2",
    **back,
)
P.put(
    "cable_hook",
    "rear.cable_hook",
    g13xz(40.05, 38.50, "middle of the strip"),
    "rear",
    "Restraint for the power cable",
    manual_ref="rear 3",
    **back,
)
P.place(
    "hook_screw",
    "rear.hook_screw",
    g13(40.05, "middle of its circles", 0.05),
    g9(-1.61, "its lower face", 0.1),
    g13(41.2, "middle of its circles", 0.1),
    parent="rear.cable_hook",
    note="axis along y, points to the rear; x and z are its axis, y is its lower face",
    face="rear",
)
P.put(
    "rj45",
    "rear.link",
    g13xz(57.12, 21.08, "middle of the frame"),
    "rear",
    "Network socket",
    label="LINK",
    manual_ref="rear 4",
    **back,
)
P.put(
    "usb_b",
    "rear.usb_b",
    g13xz(95.23, 21.07, "middle of the opening"),
    "rear",
    "USB to a computer",
    label="USB",
    manual_ref="rear 5",
    **back,
)
P.put(
    "usb_a",
    "rear.usb_a",
    g13xz(114.56, 22.57, "middle of the opening"),
    "rear",
    "Two USB sockets for keyboards and drives",
    labels=["1 (upper)", "2 (lower)"],
    manual_ref="rear 6",
    **back,
)
P.put(
    "lock_slot", "rear.lock", g13xz(151.0, 35.90, "middle of the slot"), "rear", "Security lock slot", manual_ref="rear 7", **back
)
for i, (x, xs, xg) in enumerate(((177.0, 154.5, 139.0), (219.0, 238.5, 255.5))):
    n = i + 1
    P.put("combo", f"rear.input_{n}", g13xz(x, 29.20), "rear", f"Input {n}, XLR or 6.35 mm", label="INPUT", number=str(n), **back)
    P.put(
        "switch_slide",
        f"rear.line_inst_{n}",
        g13xz(xs, 19.20, "middle of the opening"),
        "rear",
        f"Line or instrument, input {n}",
        labels=["INST", "LINE"],
        labels_seen_from_behind=["LINE", "INST"],
        **(dict(rot_deg=180) if n == 1 else {}),
        **back,
    )
    P.put(
        "knob_side",
        f"rear.gain_{n}",
        g13xz(xg, 20.70),
        "rear",
        f"Gain, input {n}",
        label="GAIN",
        scale=dict(left_seen_from_behind="MIN", right_seen_from_behind="MAX"),
        pointer_deg_from_up=0,
        **back,
    )
    for dx, z, w in ((10.0, 40.70, "upper"), (-10.0, 17.70, "lower")):
        P.place(
            "screw_combo",
            f"rear.input_{n}_screw_{w}",
            g13(x + dx, "middle of the screw", 0.05),
            YP,
            g13(z, "middle of the screw", 0.05),
            parent="body.tray",
            note="axis along y, head on the outside; x and z are its axis",
            face="rear",
        )
P.put(
    "switch_slide",
    "rear.phantom",
    g13xz(196.5, 19.20, "middle of the opening"),
    "rear",
    "48 V phantom power",
    label="+48V",
    labels=["OFF", "ON"],
    labels_seen_from_behind=["ON", "OFF"],
    **back,
)
for x, n, lab in ((279.5, "master_l", "L"), (296.5, "master_r", "R"), (313.5, "out_3", "3"), (330.5, "out_4", "4")):
    P.put(
        "jack_635",
        f"rear.{n}",
        g13xz(x, 20.70),
        "rear",
        f"Output {lab}, 6.35 mm",
        label=lab,
        group="MASTER" if lab in "LR" else "OUTPUT",
        **back,
    )
SMALL = (
    (243.5, "midi_thru", "THRU", "MIDI"),
    (255.5, "midi_in", "IN", "MIDI"),
    (267.5, "midi_out", "OUT", "MIDI"),
    (287.5, "cv_1", "1", "CV/GATE"),
    (299.5, "cv_2", "2", "CV/GATE"),
    (311.5, "cv_3", "3", "CV/GATE"),
    (323.5, "cv_4", "4", "CV/GATE"),
)
for x, n, lab, w in SMALL:
    P.put("jack_35", f"rear.{n}", g13xz(x, 39.20), "rear", f"{w} {lab}, 3.5 mm", label=lab, group=w, **back)

# ---- placement: front wall ------------------------------------------------------------------------------------------------------------
g14xz = lambda x, z, how="middle of its circles", tol=0.05: (g14(x, how, tol), g14(z, how, tol))
P.put(
    "sd_slot",
    "front.sd",
    g14xz(264.2, 13.40, "middle of the slot"),
    "front",
    "SD card slot",
    face="front",
    label="SD CARD",
    manual_ref="front 1",
)
P.put(
    "phones_jack", "front.phones", g14xz(290.0, 18.39), "front", "Headphones", face="front", label="PHONES", manual_ref="front 2"
)
FRONTK = dict(
    face_y=373.63,
    visible_mm=photo(6.4, "HIGH+HERO+RIGHT+TOP", "length that shows in front of the wall", 0.7),
    note="starts 1.4 mm inside the front wall, so 6.4 of its 7.8 mm show",
)
P.put(
    "knob_side",
    "front.phones_level",
    g14xz(310.7, 18.39),
    "front",
    "Headphone level",
    face="front",
    label="PHONES",
    scale=dict(min="MIN", max="MAX"),
    manual_ref="front 3",
    **FRONTK,
)
P.put(
    "knob_side",
    "front.cue_mix",
    g14xz(330.7, 18.39),
    "front",
    "Cue mix",
    face="front",
    label="CUE MIX",
    scale=dict(min="3/4", max="MASTER"),
    manual_ref="front 4",
    **FRONTK,
)

# ---- the shapes of the case and the tray: every opening is taken from the pieces placed above ---------------------------------------------
val = lambda q: float(q["v"] if isinstance(q, dict) else q)
KNOBHOLE = lambda a, b: [[0, -4], [a / 2, -4], [a / 2, -0.5], [b / 2, 0], [b / 2, 3], [0, 3]]


def deck_holes(low):
    """outlines of the key, pad and slider openings of one deck, from the middle of the case"""
    L = []
    for it in P.items:
        if it.get("face") != "top" or (float(it["b"]) > 165) != low:
            continue
        d, x, y, rot = P.parts[it["part"]]["dims"], float(it["a"]) - XC, float(it["b"]) - YC, it["kw"].get("rot_deg") or 0
        own = P.parts[it["part"]]["look"].get("outline_xy")
        if it["kw"].get("slot"):
            q = it["kw"]["slot"]
            L.append(
                S.rect(
                    float(q["x1"]) - float(q["x0"]),
                    float(q["w"]),
                    0.4,
                    (float(q["x0"]) + float(q["x1"])) / 2 - XC,
                    float(q["y"]) - YC,
                )
            )
        elif own:
            L.append(S.turned(S.fillet(S.grown(S.centred(own), 0.49), 1.5), rot, x, y))
        elif "opening_w" in d and it["part"].startswith(("key", "pad")):
            L.append(S.rect(val(d["opening_w"]), val(d["opening_d"]), val(d["opening_corner_r"]), x, y))
    return L


on_slope = [0, round((SY0 + SY1) / 2, 3) - YC, round((SZ0 + SZ1) / 2, 3)]
hi_, lo_ = float(H), float(LOW)
CASE_CUTS = [
    dict(
        pts=[[-166.95, -1], [166.95, -1]] + S.arc(164.65, 47.41, 2, 0, 90) + S.arc(-164.65, 47.41, 2, 90, 180),
        d=12,
        at=[0, -YC, 0],
        cut=True,
    )
]
CASE_CUTS += [dict(box=[5.3, 4.0, 3.0], at=[s * (XC - 4.7), 3.9 - YC, 4.0], cut=True) for s in (-1, 1)]
CASE_CUTS += [dict(pts=[[y - YC, z] for y, z in VENT], d=12, turn=90, at=[s * XC, 0, 0], cut=True) for s in (-1, 1)]
CASE_CUTS += [
    dict(box=[176.72, 111.49, 20], r=1.31, at=[0, 77.495 - YC, hi_ - 10], cut=True),
    dict(box=[276.25, 21.25, 8], at=[on_slope[0], on_slope[1] - 5 * n35[1], on_slope[2] - 5 * n35[2]], axis=n35, cut=True),
]
CASE_CUTS += [S.together(deck_holes(False), 16, at=[0, 0, hi_ - 9.4]), S.together(deck_holes(True), 15, at=[0, 0, lo_ - 9.4])]
CASE_CUTS += [
    dict(rz=KNOBHOLE(18.54, 19.57), at=[20.99 - XC, 29.99 - YC, hi_], cut=True),
    dict(rz=[[0, -1.5], [15.43, -1.5], [19.735, 0], [19.735, 1], [0, 1]], at=[305.03 - XC, 38.99 - YC, hi_], cut=True),
] + [dict(rz=KNOBHOLE(18.49, 19.50), at=[x - XC, 182.72 - YC, lo_], cut=True) for x in KX]
CASE_CUTS += [
    dict(cyl=[dia, 8], at=[x - XC, YC - 5, 18.39], axis=[0, 1, 0], cut=True)
    for x, dia in ((290.0, 10.3), (310.7, 11.6), (330.7, 11.6))
]
CASE_CUTS += [
    dict(box=[25.1, 3.21, 8], at=[264.2 - XC, YC - 5, 13.395], axis=[0, 1, 0], cut=True),
    dict(box=[12.24, 8.49, 3], r=4.2, at=[264.2 - XC, YC - 1.0, 13.365], axis=[0, 1, 0], cut=True),
]
INNER = [[4.5, -1], [4.5, 51.4], [144.37, 51.4], [164.36, 37.4], [373.3, 37.4], [373.3, -1]]
P.parts["case"]["profile"] = dict(
    kind="solids",
    what="x, y from the middle of the unit, height from the desk: the side outline pulled across the width and leaned in at both ends, the hollow, then every opening",
    solids=S.shell(SIDE, (INNER, 345.88), float(W), float(D), 0.5, 1.5, CASE_CUTS),
    base="desk",
    c="drw",
    src="G9+G13+G14",
    tol=0.2,
    assumed=["walls and decks 2 mm thick, no ribs"],
)

zt = lambda z: z - float(FOOT)
WY = float(YP) - YC + 0.6  # middle of the sheet of the socket panel
through = lambda P_, x=0, z=float(FOOT): dict(
    pts=[[x - (XC if x else 0) + u, zt(z) + v] for u, v in P_], d=12, at=[0, WY, 0], cut=True
)
TRAY = [
    dict(
        pts=[[-166.3, zt(7.8)], [166.3, zt(7.8)]] + S.arc(164.3, zt(47.2), 2, 0, 90) + S.arc(-164.3, zt(47.2), 2, 90, 180),
        d=1.2,
        at=[0, WY, 0],
    )
]
TRAY += [
    through(S.circle(dia), x, z)
    for dia, x, z in [(10.0, 27.5, 19.6), (24.2, 177.0, 29.2), (24.2, 219.0, 29.2), (11.5, 139.0, 20.7), (11.5, 255.5, 20.7)]
    + [(7.5, q[0], 39.2) for q in SMALL]
    + [(11.0, x, 20.7) for x in (279.5, 296.5, 313.5, 330.5)]
]
TRAY += [
    through(S.rect(w, h, r), x, z)
    for w, h, r, x, z in (
        (9.4, 11.4, 0.7, 40.05, 19.7),
        (16.74, 14.5, 0.5, 57.12, 21.08),
        (13.0, 13.32, 1.1, 95.23, 21.06),
        (15.5, 16.62, 1.55, 114.56, 22.57),
        (11.93, 7.93, 3.95, 151.0, 35.9),
        (5.5, 4.0, 0.1, 154.5, 19.2),
        (5.5, 4.0, 0.1, 238.5, 19.2),
        (5.5, 4.0, 0.1, 196.5, 19.2),
    )
]
TRAY += [
    through(
        [
            [u - XC, v - float(FOOT)]
            for u, v in S.clip([[b - 0.97, 34.4], [b + 0.97, 34.4], [b + 7.9, 46.4], [b + 5.96, 46.4]], 29.1, 122.3)
        ]
    )
    for b in [25.74 + 4.25 * k for k in range(23)]
]
OPENB = ubay  # the drive bay
plug = lambda P_, h, holes=(): dict(xy=P_, h=h, **(dict(holes=list(holes)) if holes else {}))
SX0, SX1, SY9 = 2.16 - XC, 347.84 - XC, 373.2 - YC  # edges of the bottom plate
for x, y, n in EDGE[:3] + EDGE[4:7]:  # pockets that are open to the left or right edge
    s, cx, cy = (-1 if x < XC else 1), x - XC, y - YC
    TRAY += [
        plug(
            [[SX0 if s < 0 else SX1, cy + 6.05]]
            + S.arc(cx, cy, 6.05, 90, 90 + 180 * s, 8)
            + [[SX0 if s < 0 else SX1, cy - 6.05]],
            2.7,
        ),
        dict(inset=[[0, -0.01], [0, 0], [1.1, 1.5]], w=30, d=9.7, r=4.84, at=[cx + s * (15 - 4.85), cy, 0], cut=True),
    ]
cx, cy = EDGE[8][0] - XC, EDGE[8][1] - YC
TRAY += [
    plug([[cx - 6.05, SY9]] + S.arc(cx, cy, 6.05, 180, 360, 8) + [[cx + 6.05, SY9]], 2.7),
    dict(inset=[[0, -0.01], [0, 0], [1.1, 1.5]], w=9.7, d=30, r=4.84, at=[cx, cy + 15 - 4.85, 0], cut=True),
]
for s in (-1, 1):  # the two pockets in the front corners
    e, i_, f_ = s * (XC - 2.16), s * (XC - 14.0), 361.8 - YC
    TRAY += [
        plug(
            [[e, SY9], [e, f_]]
            + [
                [i_ + s * (5.7 - 5.7 * math.sin(math.radians(t))), f_ + 5.7 - 5.7 * math.cos(math.radians(t))]
                for t in range(0, 91, 15)
            ]
            + [[i_, SY9]],
            2.7,
        ),
        dict(inset=[[0, -0.01], [0, 0], [1.1, 1.5]], w=40, d=40, r=4.5, at=[s * (XC - 12.8 + 20), 363.0 - YC + 20, 0], cut=True),
    ]
RC = [(127.8 + 222.2) / 2 - XC, (177.5 + 306.0) / 2 - YC]
BAYO = S.fillet(
    [
        [a - XC, b - YC]
        for a, b in (
            (137.6, 187.5),
            (157.75, 187.5),
            (157.75, 181.9),
            (202.5, 181.9),
            (202.5, 187.5),
            (212.25, 187.5),
            (212.25, 300.4),
            (137.6, 300.4),
        )
    ],
    [5.5, 1, 1, 1, 1, 5.5, 5.5, 5.5],
)
TRAY += [
    plug(
        S.rect(96.8, 130.9, 7.7, *RC),
        2.8,
        [BAYO] + [S.circle(2.7, x - XC, y - YC, 16) for x in (133.6, 216.8) for y in (195.5, 288.2)],
    ),
    dict(inset=[[0, -0.01], [0, 0], [1.3, 1.6]], w=94.4, d=128.5, r=6.5, at=[*RC, 0], cut=True),
]
TRAY += [dict(pts=S.arc(5.15 - YC, zt(7.8), 2.4, 180, 270) + S.arc(5.15 - YC, zt(7.8), 1.2, 270, 180), d=332.6, turn=90)]
RIM = [[-(XC - 7.2), 5.15 - YC], [-(XC - 7.2), 2.1 - YC], [-(XC - 2.2), 2.1 - YC]]
LEFT = [q for x, y, n in EDGE[:3] for q in S.u_notch("left", (x - XC, y - YC), 6.05, SX0)[::-1]]
CORN = lambda s: [
    [s * (XC - 14.0) + s * (5.7 - 5.7 * math.sin(math.radians(t))), 361.8 - YC + 5.7 - 5.7 * math.cos(math.radians(t))]
    for t in range(0, 91, 15)
]
OUT = (
    RIM
    + LEFT
    + [[SX0, 361.8 - YC]]
    + CORN(-1)
    + [[-(XC - 14.0), SY9]]
    + S.u_notch("front", (cx, cy), 6.05, SY9)[::-1]
    + [[XC - 14.0, SY9]]
    + CORN(1)[::-1]
    + [[SX1, 361.8 - YC]]
    + [q for x, y, n in EDGE[4:7][::-1] for q in S.u_notch("right", (x - XC, y - YC), 6.05, SX1)[::-1]]
    + [[-a, b] for a, b in RIM[::-1]]
)
TRAY += [plug(OUT, 1.2, [S.rect(96.8, 130.9, 7.7, *RC)] + [S.circle(14.0, x - XC, y - YC, 36) for x, y, _, _ in DISH])] + [
    dict(S.dish(2.7, 4.25, 6.0, 7.0, 1.35, 1.2), at=[x - XC, y - YC, 0]) for x, y, _, _ in DISH
]
P.parts["tray"]["profile"] = dict(
    kind="solids",
    what="x, y from the middle of the unit, height 0 is the outer face of the bottom plate. In this order: socket panel and its openings, a thick block at each screw pocket and the pocket cut into it, the same for the recess of the drive panel, the bend, the plate, four pressed dishes",
    solids=S.r2(TRAY),
    base="outer face of the bottom plate, z 5.40",
    c="photo",
    src="G13+UNDER+BAY+LABELS",
    tol=0.4,
    assumed=["holes behind the 6.35 mm sockets 11 mm"],
)
P.bodyd["engine"]["side_fields"] = [
    dict(
        face=f,
        outline_yz=VENT,
        bars=dict(angle_deg=35.0, step_edge_y_at_z25=29.1, repeat_y=30.0, face_w=7.3, ramp_mm=0.95),
        recess=1.2,
        slots_yz=SLOTS,
        slot_turn_deg=35.0,
    )
    for f in ("left", "right")
]
# ---- printing on the top --------------------------------------------------------------------------------------------------------------
PW = dict(color="#d6d6d6")


def say(file, t, x0, z0, x1, z1, face="top", **k):
    P.text(t, file.box(x0 - 0.25, z0 - 0.25, x1 + 0.25, z1 + 0.25), face=face, **dict(PW, **k))


def ticks(file, src, face, cx, cz, *boxes, **k):
    for b in boxes:
        P.print(
            "printed_line",
            file.box(b[0] - 0.1, b[1] - 0.1, b[2] + 0.1, b[3] + 0.1).rect,
            src,
            face=face,
            line_mm=0.8,
            centre=[cx, cz],
            note="short radial tick that points at the middle of the knob",
            **dict(PW, **k),
        )


for t, *b in (
    ("MASTER VOL", 11.88, 15.04, 30.12, 17.28),
    ("MIN", 12.00, 42.43, 17.01, 44.57),
    ("MAX", 24.31, 42.40, 30.69, 44.54),
    ("CLEAR", 287.54, 100.08, 296.92, 102.30),
    ("CLEAR", 312.30, 100.08, 321.68, 102.30),
    ("A", 271.60, 123.62, 274.31, 126.44),
    ("B", 336.27, 123.62, 338.61, 126.44),
):
    say(T, t, *b, level=0.02)
ticks(T, "G9", "top", 20.99, 29.99, (14.71, 37.66, 16.68, 40.65), (24.86, 37.04, 27.47, 40.51), level=0.02)
for x in (305.06,):
    for y in (113.99, 136.02):
        P.print(
            "printed_dots",
            [x - 0.7, y - 0.7, x + 0.7, y + 0.7],
            "G9",
            points=[[x, y]],
            dot_mm=1.4,
            note="marks the middle of the crossfader travel",
            level=0.02,
            **PW,
        )
P.print("printed_line", T["F52"].rect, "G9", line_mm=0.8, note="joins NAVIGATE to the cursor keys", level=0.02, **PW)
for t, *b in (
    ("NONE", 56.56, 352.25, 64.05, 354.45),
    ("8 BARS", 88.82, 352.25, 98.46, 354.45),
    ("4 BARS", 121.21, 352.25, 130.87, 354.45),
    ("2 BARS", 153.85, 352.25, 163.50, 354.45),
    ("1 BAR", 187.44, 352.25, 195.14, 354.45),
    ("1/4", 222.15, 352.25, 226.38, 354.45),
    ("1/8", 254.94, 352.25, 259.18, 354.45),
    ("1/16", 286.98, 352.25, 292.74, 354.45),
    ("QUANTIZE", 53.29, 365.11, 67.33, 367.46),
    ("LENGTH", 88.12, 365.11, 99.15, 367.46),
    ("DOUBLE", 120.30, 365.11, 131.78, 367.46),
    ("CLEAR AUTOMATION", 144.18, 365.11, 173.03, 367.46),
    ("METRONOME", 181.50, 365.11, 200.68, 367.46),
    ("TC", 222.75, 365.11, 226.39, 367.46),
    ("OCT-", 253.35, 365.11, 261.15, 367.46),
    ("OCT+", 286.29, 365.11, 294.82, 367.46),
):
    say(T, t, *b, level=0.02)
for f in ("F46", "F47", "F48", "F49", "F50", "F51"):
    P.print(
        "printed_box",
        T[f].rect,
        "G9",
        note="light grey bar in the gap between two keys that belong together; on a real unit it fills the strip between the two openings and reads 23.7 +- 0.3 long (x 13.2 to 36.9) against 22.6 drawn",
        level=0.02,
        color="#c9c8cf",
    )
for f in ("F34", "F35", "F36", "F41", "F42", "F43", "F44", "F45"):
    P.print("printed_line", T[f].rect, "G9", line_mm=0.8, note="joins CLIP STOP and the eight assign keys", level=0.02, **PW)
P.brand([151.0, 5.6, 199.0, 19.7], "G9", "maker logo behind the screen", level=0.02)
P.brand(
    [314.0, 171.0, 335.0, 188.0],
    "BACK+YB_XF",
    "framed white badge with the mark of a partner, above the first LAUNCH key",
    level=0.02,
)

# ---- printing on the front --------------------------------------------------------------------------------------------------------------
for t, *b in (
    ("SD CARD", 257.14, 26.15, 271.29, 28.62),
    ("PHONES", 304.52, 26.15, 317.26, 28.60),
    ("CUE MIX", 324.52, 26.15, 337.42, 28.60),
    ("MIN", 304.97, 9.38, 308.27, 10.85),
    ("MAX", 312.62, 9.38, 316.82, 10.85),
    ("3/4", 324.85, 9.38, 327.80, 10.85),
    ("MASTER", 330.94, 9.38, 338.89, 10.85),
):
    say(F, t, *b, face="front")
P.print(
    "printed_icon",
    F.box(262.2, 19.1, 266.6, 24.7).rect,
    "G14",
    face="front",
    icon="sd card: an upright card with a cut corner",
    **PW,
)
P.print(
    "printed_line", F["F10"].rect, "G14", face="front", line_mm=0.8, note="joins the headphone socket and its level knob", **PW
)
ticks(F, "G14", "front", 310.7, 18.39, (306.79, 11.82, 308.34, 14.26), (313.00, 11.82, 314.73, 14.11))
ticks(F, "G14", "front", 330.7, 18.39, (326.84, 11.82, 328.39, 14.26), (333.06, 11.82, 334.78, 14.11))
P.brand([12.8, 14.2, 98.2, 28.3], "G14", "model name on the front wall", face="front")

# ---- printing on the rear ---------------------------------------------------------------------------------------------------------------
DARK, FIELD = "#161617", "#c9c9cb"
for t, *b in (
    ("POWER", 22.09, 9.98, 32.41, 12.18),
    ("19V", 44.15, 26.78, 47.30, 28.21),
    ("3.42A", 32.17, 26.78, 37.22, 28.21),
    ("LINK", 53.87, 28.89, 60.33, 31.09),
    ("USB", 92.43, 28.84, 98.02, 31.04),
    ("1", 125.21, 25.10, 126.19, 27.41),
    ("2", 124.92, 16.94, 126.48, 19.25),
    ("MAX", 132.83, 11.62, 137.04, 13.03),
    ("MIN", 141.38, 11.62, 144.68, 13.03),
    ("MAX", 249.34, 11.62, 253.54, 13.03),
    ("MIN", 257.89, 11.62, 261.19, 13.03),
    ("INST", 146.26, 18.43, 150.34, 19.91),
    ("LINE", 158.41, 18.43, 162.37, 19.91),
    ("OFF", 188.93, 18.43, 192.52, 19.91),
    ("ON", 200.71, 18.43, 203.38, 19.91),
    ("INST", 230.43, 18.43, 234.50, 19.91),
    ("LINE", 242.57, 18.43, 246.53, 19.91),
    ("+48V", 194.33, 22.74, 199.67, 24.46),
    ("THRU", 245.94, 42.3, 251.97, 44.5),
    ("IN", 258.75, 42.3, 260.92, 44.5),
    ("OUT", 269.47, 42.3, 274.55, 44.5),
    ("1", 291.47, 42.3, 292.38, 44.5),
    ("2", 303.29, 42.3, 304.76, 44.5),
    ("3", 315.38, 42.3, 316.87, 44.5),
    ("4", 327.47, 42.3, 328.98, 44.5),
    ("MIDI", 252.09, 45.60, 257.99, 47.81),
    ("CV/GATE", 298.82, 45.60, 311.55, 47.81),
    ("L", 286.22, 26.3, 287.68, 28.6),
    ("R", 302.42, 26.3, 304.23, 28.6),
    ("3", 320.09, 26.3, 321.57, 28.6),
    ("4", 337.16, 26.3, 338.66, 28.6),
    ("OUTPUT", 299.54, 30.75, 310.83, 32.95),
    ("INPUT", 193.55, 27.82, 201.84, 30.02),
    ("GAIN", 135.93, 28.16, 141.97, 30.12),
    ("GAIN", 252.43, 28.16, 258.48, 30.12),
    ("MASTER", 282.35, 9.41, 292.88, 11.42),
):
    say(R, t, *b, face="rear")
for f, x0, x1 in (("F5", 133.47, 165.78), ("F6", 230.81, 260.78), ("F4", 188.65, 207.24)):
    P.print(
        "printed_box",
        R[f].rect,
        "G13",
        face="rear",
        color=FIELD,
        corner_r=0.5,
        note=(
            "light field behind the word GAIN; it runs from the knob to the combo socket"
            if f != "F4"
            else "two light pieces left and right of the word INPUT, which stands in white on the bare panel"
        ),
        **(dict(pieces=[[188.65, 191.8], [203.6, 207.24]]) if f == "F4" else {}),
    )
for t, b in (("1", (174.98, 42.70, 178.98, 46.70)), ("2", (216.75, 42.70, 220.75, 46.70))):
    P.print("printed_box", b, "G13", face="rear", text=t, text_color=DARK, color=FIELD, size_mm=3.0)
P.print(
    "printed_box",
    R["F24"].rect,
    "G13",
    face="rear",
    color=FIELD,
    note="light field behind the sockets L and R; the words L and R in it are dark",
)
P.print(
    "printed_box",
    R["F117"].rect,
    "G13",
    face="rear",
    color=DARK,
    note="dark label in the light field, carries the word MASTER in white",
)
for f in ("F18", "F19", "F20", "F21", "F22", "F23"):
    P.print("printed_line", R[f].rect, "G13", face="rear", line_mm=0.5, note="line at both sides of the group name", **PW)
P.print(
    "printed_icon",
    R.box(149.4, 41.6, 152.6, 45.9).rect,
    "G13",
    face="rear",
    icon="padlock (draw a plain one, the drawing has a trade sign in it)",
    **PW,
)
P.print(
    "printed_icon",
    R.box(35.1, 10.0, 44.9, 13.3).rect,
    "G13",
    face="rear",
    icon="polarity sign: minus in a diamond, round contact, plus in a diamond; centre positive",
    **PW,
)
P.print(
    "printed_icon",
    [37.65, 26.85, 43.13, 28.15],
    "G13",
    face="rear",
    icon="direct current sign: a line 0.4 thick over three dashes 1.46 long and 0.35 thick, 2.01 apart",
    **PW,
)
P.brand([66.6, 14.7, 87.5, 28.2], "G13", "maker logo and model name between USB and LINK", face="rear")


# ---- the two side walls ------------------------------------------------------------------------------------------------------------------
for f, k in (("left", "HERO"), ("right", "SHOP")):
    P.brand([52, 20, 101, 37], k, "maker name in the plain field of the ventilation area", face=f)

# ---- materials, sockets, checks ---------------------------------------------------------------------------------------------------------
P.materials = [
    dict(
        where="case, both decks, walls",
        material=NEUTRAL,
        colour=BLACK,
        roughness=est(0.62, "soft sheen in the shop photos", 0.1),
        metalness=0,
        src="BACK, CASE, REVIEW",
    ),
    dict(
        where="keys with lettering",
        material=RUB,
        colour=KEYB,
        roughness=est(0.75, "no highlight in the shop photos", 0.1),
        metalness=0,
        src="BACK, CASE, REVIEW",
    ),
    dict(
        where="pads and track keys",
        material="opal translucent rubber or silicone (est)",
        colour=WHITE_OFF,
        roughness=est(0.5, "soft highlight", 0.1),
        metalness=0,
        subsurface="yes: light spreads inside",
        src="CASE, LEFT",
    ),
    dict(
        where="knob caps",
        material="hard plastic (review)",
        colour="#161617",
        roughness=est(0.4, "narrow highlights", 0.1),
        metalness=0,
        src="HERO, BACK, REVIEW",
    ),
    dict(
        where="knob tops",
        material="spun plastic or thin metal inlay (not visible which)",
        colour="#4a4a4c",
        roughness=est(0.3, "bright rays", 0.1),
        metalness=est(0.6, "bright rays", 0.3),
        src="BACK, LEFT",
    ),
    dict(
        where="track assign keys, bars between keys (off)",
        material="translucent plastic",
        colour="#b9b8bf",
        roughness=est(0.5, "soft highlight", 0.1),
        metalness=0,
        src="LEFT, RIGHT",
    ),
    dict(
        where="screen glass",
        material="glass",
        colour="#0a0a0b",
        roughness=est(0.08, "mirrors the room", 0.05),
        metalness=0,
        src="BACK, CASE",
    ),
    dict(
        where="USB, LINK shells, thumb screw, headphone ring",
        material="bright metal",
        colour="#b9bcc0",
        roughness=est(0.3, "sharp highlights", 0.1),
        metalness=1,
        src="REAR, BACK",
    ),
]
P.specs = dict(
    display=pub(6.9, "G312", "inch, 176 mm across"),
    display_mm="150 x 93",
    ram_gb=pub(2, "G312"),
    storage_gb=pub(16, "G312"),
    pads=pub(64, "G312", "velocity and pressure, RGB"),
    function_buttons=pub(56, "G312", "the four cursor keys are not in this number"),
    touch_knobs=pub(8, "G312", "360 degrees"),
    push_encoder=pub(1, "G312"),
    knobs_270=pub(5, "G312", "master, two gain, headphone level, cue mix"),
    weight_kg=pub(3.87, "G312"),
    power="19 V 3.42 A, centre pin positive",
    battery="none",
)
P.io = [
    dict(n=2, what="combo input, XLR or 6.35 mm, with LINE/INST switch and gain knob, one shared +48V switch", where="rear"),
    dict(n=4, what="6.35 mm output: L and R (master), 3 and 4", where="rear"),
    dict(n=1, what="6.35 mm headphone output", where="front"),
    dict(n=3, what="3.5 mm MIDI: IN, OUT, THRU", where="rear"),
    dict(n=4, what="3.5 mm CV/GATE output", where="rear"),
    dict(n=2, what="USB type A", where="rear"),
    dict(n=1, what="USB type B", where="rear"),
    dict(n=1, what="network socket, marked LINK", where="rear"),
    dict(n=1, what="SD card slot", where="front"),
    dict(n=1, what="power input 19 V", where="rear"),
]
P.check("Height: desk to the top of the data dial", 72.55, 72.5, "G13 drawing against G312")
P.check(
    "Depth on the pictures: front knob tips to the thumb screw of the cable hook",
    375.03 + 6.4 + 7.62,
    389,
    "HIGH, HERO, RIGHT, TOP and G9 against G312",
)
P.check("Depth as drawn: front knob tips to the nuts of the 6.35 mm sockets", 386.44 + 2.52, 389, "G9 drawing against G312")
P.check("Screen: width of the lit window against the published picture", 151.55, 150, "G9 drawing against G312", tol_pct=1.5)
P.check("Screen: diagonal of the lit window", math.hypot(151.55, 95.01), 176, "G9 drawing against G312", tol_pct=1.9)
P.check(
    "Function keys counted in the placement list, without the four cursor keys",
    sum(
        1 for i in P.items if i["part"] in ("key_upper", "key_tall", "key_low", "key_mid", "key_side", "key_track", "key_assign")
    ),
    56,
    "G9 drawing against G312",
    tol_pct=0,
)
P.check(
    "Pads counted in the placement list",
    sum(1 for i in P.items if i["part"].startswith("pad")),
    64,
    "G9 drawing against G312",
    tol_pct=0,
)

# ---- single pieces on sale ---------------------------------------------------------------------------------------------------------------------
SHOP_, PIC_ = "https://www.mpcstuff.com/", "https://cdn11.bigcommerce.com/s-dl6a9h3u/images/stencil/1280x1280/products/"
P.spare(
    "dial",
    "1APT15106214",
    PIC_ + "1597/5558/1APT15106214__81604.1793375967.jpg?c=2",
    SHOP_ + "rotary-knob-akai-1apt15106214/",
    "the cap of the data dial alone, at an angle: 15 flutes, spun top, sharp chamfer. The shop names MPC Live, One, Key 61, Key 37 and Force as units that carry it",
)
P.spare(
    "knob_touch",
    "1APT15106213",
    PIC_ + "1760/5559/1APT15106213__97786.1712184103.jpg?c=2",
    SHOP_ + "rotary-knob-akai-1apt15106213/",
    "the cap of the touch knobs alone, at an angle: 18 grooves that run out above the collar. The shop names Force, Fire, MPC Live, One, X, Touch and Key 61",
)
P.spare(
    "knob_master",
    "1ATWPT1510624601",
    PIC_ + "1882/3178/1ATWPT1510624601__09272.1518552146.jpg?c=2",
    SHOP_ + "knob-black-with-white-line-akai-mpc-x-live-ii-top-right-controls/",
    "the same cap with the white rib, alone: the rib starts at the middle of the top, bends at the edge and ends at the collar. The shop lists it among the pieces for the Force",
    of="MPC X and Live II",
)
P.spare(
    "power_button",
    "1APT1510611001",
    PIC_ + "519/5580/1APT1510611001__94155.1689608160.png?c=2",
    SHOP_ + "button-power-akai-1apt1510611001/",
    "the button alone: satin silver face with a raised power sign and a bright bevel, darker glossy side",
)
P.spare(
    "dc",
    "AK-MPC-PWRINPT",
    PIC_ + "4429/5738/AK-MPC-PWRINPT__54469.1720548997.png?c=2",
    SHOP_ + "akai-mpc-live-mpc-x-live-ii-one-force-power-adapter-input-jack/",
    "the socket alone: black block with a round hole above its middle, gold pin (the number is the shop's own)",
)
for ids, key, shows in (
    (
        ("jack_635", "jack_35", "combo", "switch_slide", "knob_side", "sd_slot", "phones_jack"),
        "PCB_REAR",
        "the bodies of these sockets, switches and knob shafts on their board, straight from above",
    ),
    (
        ("usb_a", "usb_b", "rj45", "dc", "power_button"),
        "PCB_MAIN",
        "the sockets and the power switch on the computer board, seen from outside",
    ),
    (
        ("knob_touch", "knob_master", "dial", "xfader_cap", "strip_glass", "mini_display"),
        "PCB_TOP",
        "the shafts, the crossfader and the frame of the display strip without the case",
    ),
    (
        ("pad", "pad_corner_a", "pad_corner_b", "key_track", "key_assign"),
        "FSR",
        "the sensor sheet below them: 8 x 8 pads and two rows of eight keys",
    ),
):
    for id in ids:
        P.parts[id]["references"].append(P.ref((key, shows)))

# ---- gaps, brief, what the controls do ------------------------------------------------------------------------------------------------------
P.gaps = [
    "Cursor keys: only their boxes overlap (by 1.2 mm at the corners). The real outlines (five-sided and four-sided, look.outline_xy) stay 2.0 mm apart.",
    "Inside: the circuit boards are seen on five spare part photos, but no photo of an opened case was found, nor a service manual or exploded view. Ribs and posts, the thickness of walls and decks, the height of hidden pieces and how the case is split are estimates or not known.",
    "Underside: read on four photos of one used unit and laid on photos of two other units. Depths of pockets, dishes and the drive bay are +-0.4 to 0.8 mm; nothing shows them in section.",
    "Labels on the underside: size, place and what they say in short. Their print is not copied; the serial number is left out on purpose.",
    "Keys with lettering: height 2.05 (pad field) and 2.50 mm (screen deck) come from the drawing. On the angled pictures their soft dark edges read 1.4 to 2.2 and 2.35 to 2.45, so they confirm it only roughly. Pads and light keys read 1.9 to 2.1 against 2.05 drawn.",
    "Knobs, dial and crossfader cap were tested on angled pictures too: touch knobs 15.4 to 16.2 against 15.99 drawn, master knob 15.6 against 15.65, dial 18.6 to 19.5 against 19.15, white line of the crossfader cap 15.9 to 16.4 against 16.55. The drawing is used.",
    "Depth of the dish round the data dial (1.5 +-0.5) and of the ramps in the side walls come from angled pictures; no picture shows them in section.",
    "Set-back of the socket panel (2.75 +-0.4) comes from shop photos from above; everything on it shifts with this number.",
    "Side knobs (gain, headphones, cue mix): the guide draws them 11.4 mm out of their wall, but every picture shows them shorter (front 6.4 +-0.7, rear 7.8 +-0.8). The pictures are used. Whether they can be pushed in is not known.",
    "Print inside the screens is not measured: show your own picture there.",
    "A framed white badge (21 x 17 mm, x 314 to 335, y 171 to 188, above the first LAUNCH key) is on four real units and on one maker render, but not in the guide. It carries a partner's mark, so its place is only marked as a blank zone.",
    "Spare parts: the shop page also lists a slider cap (1APT1510627701) and a drive screw, both without a picture. They are not used as references.",
    'A successor ("Force G2", silver) was reported by a news site in November 2026 and is not confirmed by the maker: do not mix its pictures with this unit.',
]
P.brief = dict(
    summary="Black standalone unit on TWO LEVELS. The rear deck with the 6.9 inch touch screen lies 53.40 mm above the desk, the pad field in front of it 14.0 mm lower (39.40 mm), and a flat 35 degree slope with eight small displays joins them. "
    "The line of the top is body.top_profile; x and y are always seen from straight above, z in assembly.json is where a piece stands and tilt_deg how it leans, stands_at_z in the dossier names the same height. "
    "The side outline of the case is pulled across the 350 mm; the sockets stand on a steel tray 2.75 mm behind the rear edge, and the same sheet is the bottom. Everything is matt black except the opal white pads and track keys, the light grey frames of the assign keys, the screen and the sockets; the lettering of the keys shows only when lit.",
    start_from="The MPC One (akai-mpc-one) carries the same touch knob and data dial (same part numbers, and its own guide drawing gives the same sizes to 0.1 mm), a power button, cable hook, side knob and sockets of the same kind: compare before you model a piece twice. No other measured device has a stepped case or an 8 x 8 pad field. djs-1000 is near in materials (black desktop unit, large touch screen, lit rubber keys). Sockets: standard-parts.json, names in standard_part.",
    new_shapes=[
        "Stepped case: two decks joined by a flat 35 degree slope with 5 mm roundings above and below; from below it is an open box round a steel tray.",
        "Side walls with a sunk field of slanted louvre bars and short slots on each side (side_vent).",
        "Trumpet-shaped knob with 18 V grooves and a spun top (eight touch knobs, master knob with a white rib).",
        "Data dial with 15 round finger flutes that stands over a dished ring.",
        "Cross of four cursor keys: five-sided left and right, four-sided up and down, their inner ends slope down to the middle.",
        "Four centre pads with one corner cut at 35 degrees, so that a black diamond stays in the middle of the field.",
        "One long glass strip on the slope with eight tilted displays behind it.",
        "Rear wall as an opening: the roof hangs over the socket panel; a bent metal strip with a knurled thumb screw holds the power cable.",
        "Crossfader cap as a slim fin with a white line.",
        "Steel tray with pressed screw pockets, dishes and a sunk drive panel.",
    ],
)
P.play = [
    "Screen: tap clips, controls and menu entries; spread or pinch two fingers to zoom.",
    "MENU: list of all pages. MATRIX, CLIP, MIXER, NAVIGATE open their page; with SHIFT: track edit (CLIP), pad mixer (MIXER), XYFX (NAVIGATE).",
    "PLAY, STOP, REC: transport. STOP twice silences everything. SHIFT + PLAY starts at the playhead, SHIFT + STOP returns to the start, SHIFT + REC records the arrangement.",
    "UNDO (with SHIFT: redo). LOAD: browser. SAVE: save page.",
    "Cursor keys: move the view of the pads by one row or column, with SHIFT by eight.",
    "Data dial: scroll and set values, press to enter, SHIFT for fine steps. - and +: one step down or up.",
    "ASSIGN A or B held together with a track assign key: puts that track on one side of the crossfader. SHIFT + ASSIGN: clears it (CLEAR is printed below).",
    "Crossfader: mixes between the clips of side A and side B.",
    "Eight touch knobs: pan, sends or a free parameter; the display above each shows its name and value. KNOBS: next bank, held: choice of banks.",
    "64 pads: start clips, play notes and drums, set steps. They feel how hard they are hit and pressed.",
    "LAUNCH, NOTE, STEP SEQ: what the pads do; held: only for that moment; with SHIFT: the CONFIG page.",
    "LAUNCH 1 to 8 beside the pads: start one whole row.",
    "SELECT, EDIT, COPY, DELETE: hold one and tap a pad or a track key.",
    "ARP: arpeggiator on or off (SHIFT: CONFIG). TAP TEMPO: tap the beat (SHIFT: tempo page).",
    "Track keys 1 to 8: choose a track. MASTER: master and return channels. SHIFT + key: start grid as printed below them (NONE, 8 BARS to 1/16).",
    "MUTE, SOLO, REC ARM, CLIP STOP: what the eight assign keys below the track keys do. SHIFT + assign key: the word printed below it (QUANTIZE, LENGTH, DOUBLE, CLEAR AUTOMATION, METRONOME, TC, OCT-, OCT+).",
    "STOP ALL: every clip stops at its end.",
    "MASTER VOL: level of the outputs L and R.",
    "Front: SD card, headphones, their level, CUE MIX (balance between the master and outputs 3/4).",
    "Rear: POWER, 19 V input, LINK (network), USB to a computer, two USB sockets for drives, inputs 1 and 2 with GAIN and LINE/INST, +48V for both, MIDI in, out, thru, four CV/GATE outputs, outputs L, R, 3, 4, lock slot.",
]

# ---- cameras (tools/edges.py solve; setups in tools/pictures.json) ----------------------------------------------------------------------------
for k, f, note in (
    ("HIGH", "high", None),
    ("HERO", "hero", "its left edge bends by up to 0.9 px: positions near x 0 are 0.3 to 0.6 mm less sure"),
    ("TOP", "top", None),
    ("REAR", "rear", "straight on: its height above the desk and its distance are only loosely fixed"),
    ("BACK", "back", "real unit; the end of a long picture with few sharp edges"),
    ("SHOP", "shop", "real unit, small picture"),
    ("LEFT", "left", "real unit, a part cut out of a larger photo: its centre is free, its focal length is held"),
    ("RIGHT", "right", "real unit, a part cut out of a larger photo: its centre is free"),
):
    P.camera_file(k, f"work/cam-{f}.json", note=note)
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
