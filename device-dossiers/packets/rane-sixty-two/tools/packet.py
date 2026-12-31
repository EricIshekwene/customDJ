"""RANE Sixty-Two packet. Run from the packet folder: /home/user/envs/measure/bin/python tools/packet.py
Needs the private raw folder /home/user/raw/rane-sixty-two (see sources.json): the drawings turned into mm and the letter boxes of the printing.
"""

import json, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "rane-sixty-two"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
sin = lambda a: math.sin(math.radians(a))
cos = lambda a: math.cos(math.radians(a))

# ---- 1. sources ------------------------------------------------------------------------------------------------------------
DJ, SL, DATA = "manual/sixtytwo_manual_dj.pdf", "manual/sixtytwomanual250.pdf", "manual/sixtytwo_data.pdf"
P.source(
    "TOP",
    DJ,
    page=38,
    title="Owner's manual (Serato DJ edition) p.38: top view with dimensions, vector drawing, 0.6595 mm per pt",
    tag="drw",
    tol=0.15,
)
P.source(
    "SIDE",
    DJ,
    page=39,
    title="Owner's manual p.39: right end with dimensions, vector drawing, 0.6610 mm per pt",
    tag="drw",
    tol=0.2,
)
P.source(
    "REAR_D", SL, page=7, title="Operator's manual 2.5.0 p.7: rear view, clean line drawing, 0.7526 mm per pt", tag="drw", tol=0.2
)
P.source(
    "REAR_L", DJ, page=7, title="Owner's manual p.7: rear view with cables, printing of the later edition", tag="drw", tol=0.2
)
P.source("OVER", DJ, page=10, title="Owner's manual p.10: top view with the rear and front parts")
P.source("PARTS_FX", DJ, page=36, title="Owner's manual p.36 and 37: how the magnetic faders come out")
P.source("SPEC", DATA, page=4, title="Data sheet p.4: specifications")
P.source(
    "TOPPH",
    "photo/pdf_data_top.png",
    title="Data sheet p.1: real unit straight from above, keys lit, Serato DJ edition",
    tag="photo",
    tol=0.3,
)
P.source(
    "REARPH",
    "photo/pdf_data_rear.png",
    title="Data sheet p.1: real unit straight from behind, Serato DJ edition",
    tag="photo",
    tol=0.4,
)
P.source(
    "FADERPH",
    "photo/pdf_fader_inside.png",
    title="Owner's manual p.37: photo of the magnetic fader assembly",
    tag="photo",
    tol=0.8,
)
P.source("ZDATA", "manual/sixtytwozdata.pdf", page=1, title="Data sheet of the Z-Trip edition")
P.source(
    "ZTOP",
    "photo/pdf_z_top.png",
    title="Z-Trip edition data sheet p.1: straight from above, rear sockets and front knobs in view",
    tag="photo",
    tol=0.4,
)
P.source("ZREAR", "photo/pdf_z_rear.png", title="Z-Trip edition data sheet p.1: straight from behind", tag="photo", tol=0.4)
P.source(
    "SFLAT",
    "photo/sera_rane-62-top-down-flat-xl.jpg",
    title="Serato hardware page: straight from above, early edition, keys off",
    tag="photo",
    tol=0.4,
)
P.source(
    "SANGLE",
    "photo/sera_rane-62-top-down-angle-xl.jpg",
    title="Serato hardware page: three-quarter from the front, early edition, keys off",
    tag="photo",
    tol=0.4,
)
P.source(
    "SREAR",
    "photo/sera_rane-62-reverse-xl.jpg",
    title="Serato hardware page: straight from behind, early edition",
    tag="photo",
    tol=0.4,
)
P.source(
    "FRONTPH",
    "photo/googleapis_Frontpanel_RANE62_07-2048x1205.jpg",
    title="bonedo test: whole front wall and top from the front, early edition",
    tag="photo",
    tol=0.3,
)
P.source(
    "TEASER",
    "photo/bonedo_Teaser_n_RANE62_09.jpg",
    title="bonedo test: left end and front wall in one picture, early edition",
    tag="photo",
    tol=0.4,
)
P.source(
    "FRONTLATE", "photo/gumtree_used2_front.jpg", title="used unit, late edition: front wall with DECK 1 / CROSSFADER / DECK 2"
)
P.source(
    "FRONT", "photo/virtualdj_front_small.png", title="VirtualDJ hardware guide: front wall straight on", tag="photo", tol=0.5
)
P.source("VDJFX", "photo/virtualdj_Effects_small.png", title="VirtualDJ hardware guide: FlexFX field close up")
P.source("VDJFADER", "photo/virtualdj_VolumeFaders_small.png", title="VirtualDJ hardware guide: fader panel close up")
SHOP = {  # RANE part number: (picture, page, what it shows)
    "19208": ("ground-post-nut-hub-screw-assy-rane", "ground post: knurled nut, hub and screw"),
    "19705": ("jack-1-4in-phone-st-ns-th-ra-cvr-rane-19705", "1/4 in jack (no picture on the page)"),
    "16924": ("jack-3-5mm-phone-st-ns-nt-ra-shield-rane", "3.5 mm jack (no picture on the page)"),
    "19071": ("plug-iec-pwr-250v-10a-pnl-switch-050thk-rane", "mains inlet and rocker switch in one black block"),
    "12058": ("rca-jack-rane-mixer", "RCA block with four sockets"),
    "17540": ("rubber-foot-stand-rane-part", "rubber foot"),
    "20259": ("screw-m-m3x5mm-pfh-uc-bz-rane-20259", "black M3 x 5 mm countersunk screw"),
    "20930": ("fader-slide-knob-rane", "fader cap: line on the top, long line on the end"),
    "20066": ("fader-knob-lg-pgm1-2-and-cross-fader", "fader cap: line on the top, short tick on the end"),
    "19637": ("knob-joystick-blk", "joystick knob, waisted, dished top"),
    "7473": ("jack-larger-1-4-inch-headphone-rane", "1/4 in jack with threaded nose"),
    "3088": ("nut-decor-larger-jacks-rane", "decorative hex nut of the 1/4 in jacks"),
    "17448-R": ("jack-usb-4p-ra-org-shield-case-rane", "USB B socket, orange insert, metal shell"),
    "21699": ("button-push-hinge-0-25x0-45in-pp-rane", "small key with its hinge arm"),
    "21006": ("push-button-clear-0-25x0-45in-rectangle-rane", "small clear key"),
    "21007": ("push-button-clear-0-45x0-45in-square-type-rane-mixer", "square clear key"),
    "20163": ("knob-rty-11mm-d-blk-w-dark-gray-cap-soft", "encoder knob"),
    "20162": ("knob-rty-14mm-d-blk-w-blu-cap-line-soft-lrg", "blue knob, largest grip"),
    "20161": ("knob-rty-14mm-d-blk-w-light-gray-cap-line-soft-med", "light grey knob, middle grip"),
    "20160": ("knob-rty-14mm-d-blk-w-mid-gray-cap-line-soft-sm", "mid grey knob, slim grip"),
    "19563": ("knob-rty-14mm-d-blk-w-line-obround", "source selector knob"),
    "19176": ("led-screen-display-1-54-in-lcd-rane-62-others", "display module, also shown built in and lit"),
    "20641-A": ("crossfader-pcb-assy-rane-sixty-series-fader", "magnetic fader assembly"),
    "21659-R": ("decorative-lexan-sticker-for-top-plate-rane-62-mixer", "lower overlay, black, on its own"),
    "20196": ("overlay-decor-upper-sixty-two-top-panel-part-1-rane", "upper overlay, printed, on its own (early edition)"),
    "20199": ("paint-decor-lower-sixty-two-0-036in-eg-top-panel-part-4-rane", "lower decor plate, black steel, on its own"),
}
SHOPPIC = json.load(open(f"{P.raw}/work/shop-pictures.json"))  # number: picture link found on the part's page


def shop(piece, no, what=None):
    page, shows = SHOP[no]
    if SHOPPIC.get(no):
        P.spare(piece, no, SHOPPIC[no], f"https://instrumentalparts.com/{page}/", what or shows)


def title(no, words):
    key = "P" + no.replace("-", "")
    if key not in P.src:
        P.source(key, url=f"https://instrumentalparts.com/{PAGES[no]}/", title=f'RANE part {no}: "{words}"', kind="page")
    return key


PAGES = {
    "20197": "paint-top-sixty-two-0-048in-eg-top-panel-part-2-rane",
    "20198": "paint-decor-upper-sixty-two-0-036in-eg-top-panel-part-3-rane",
    "20199": "paint-decor-lower-sixty-two-0-036in-eg-top-panel-part-4-rane",
    "20200": "paint-front-sixty-two-0-036in-eg-rane",
    "20203": "paint-chassis-sixty-two-0-048in-eg-rane",
    "21006": "push-button-clear-0-25x0-45in-rectangle-rane",
    "21007": "push-button-clear-0-45x0-45in-square-type-rane-mixer",
    "20259": "screw-m-m3x5mm-pfh-uc-bz-rane-20259",
    "19723": "lens-acrylic-v825-clear-base-abs-blk-1-54in-oled-snap-in-rane",
    "19939": "litepipe-led-rnd-3mm-blk-clear-8-pos-rane",
    "21885": "overlay-decor-upper-sixty-two-rane",
    "19176": "led-screen-display-1-54-in-lcd-rane-62-others",
    "20192": "switch-slide-1p1t-ns-28v-0-1a-ra-rane",
    "681": "nut-hex-3-8in-decor-rane",
    "16924": "jack-3-5mm-phone-st-ns-nt-ra-shield-rane",
    "19705": "jack-1-4in-phone-st-ns-th-ra-cvr-rane-19705",
    "20201": "assy-silk-sixty-two-front-bottom-chassis",
    "20193": "push-button-tact-switch-rane",
}
T20197, T20198, T20199, T20200, T20203 = (
    title("20197", "PAINT TOP SIXTY-TWO 0.048in EG TOP PANEL PART 2"),
    title("20198", "PAINT DECOR UPPER SIXTY-TWO 0.036in EG TOP PANEL PART 3"),
    title("20199", "PAINT DECOR LOWER SIXTY-TWO 0.036in EG TOP PANEL PART 4"),
    title("20200", "PAINT FRONT SIXTY-TWO 0.036in EG"),
    title("20203", "PAINT CHASSIS SIXTY-TWO 0.048in EG"),
)
T21006, T21007, T20259, T19723 = (
    title("21006", "PUSH BUTTON CLEAR (0.25x0.45in, Rectangle)"),
    title("21007", "PUSH BUTTON CLEAR (0.45x0.45in, Square Type)"),
    title("20259", "SCREW M M3X5mm PFH UC BZ"),
    title("19723", "LENS ACRYLIC V825 CLEAR/BASE ABS BLK (1.54in OLED) SNAP IN"),
)
T19939, T20192, T681, T16924, T19705, T21885 = (
    title("19939", "LITEPIPE LED RND 3mm BLK/CLEAR 8 POS"),
    title("20192", "SWITCH SLIDE 1P1T NS 28V 0.1A RA"),
    title("681", "NUT HEX 3/8in DECOR"),
    title("16924", "JACK 3.5mm PHONE ST NS NT RA SHIELD"),
    title("19705", "JACK 1/4in PHONE ST NS TH RA CVR"),
    title("21885", "OVERLAY DECOR UPPER SIXTY-TWO"),
)
T, S, R, L7 = (
    P.drawing("work/top.json", "TOP"),
    P.drawing("work/side.json", "SIDE"),
    P.drawing("work/rear250.json", "REAR_D"),
    P.drawing("work/rear.json", "REAR_L"),
)
WORDS = json.load(open(f"{P.raw}/work/top-words.json"))

# ---- 2. body ----------------------------------------------------------------------------------------------------------------
W, D = pub(266.7, "TOP", "printed on the drawing: 10.5 in (26.7 cm)", 0.3), T["F514"].h
H, FOOT = S["F2179"].z1, S["F2189"].h  # H: desk to the printed top face
BACK = drw(
    0.51,
    "SIDE+TOP",
    "the top plate stands over the rear wall; every knob centre differs by this much between the two drawings",
    0.15,
)
P.identity = dict(
    brand="RANE",
    model="Sixty-Two",
    maker="Rane Corporation, Mukilteo WA (later inMusic)",
    category="mixer",
    decks=2,
    mixer_channels=2,
    year_released=pub(2012, "SPEC", "first operator's manual"),
    status="discontinued",
    naming='Show as "in the style of a 2 channel battle mixer"; never as the maker\'s product.',
    colours=["black"],
    edition="Serato DJ edition (DECK 1 / DECK 2, SHIFT keys)",
    variants=[
        "Early Scratch Live edition of 2012: same metal and pieces; the overlay says PGM 1 / PGM 2, BARS and DELETE and has no grey shift words; no SHIFT word above the lowest key of each strip.",
        "Sixty-Two Z (Z-Trip edition): printed artwork over the whole top, knobs 20425 (purple core) and 20426 (yellow core) in place of 20161 and 20162. See the last gap line.",
    ],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=T["F514"].r,
    published=dict(
        width_mm=pub(266.7, "SPEC", "10.5 in"),
        depth_mm=pub(361.95, "SPEC", "14.25 in"),
        height_mm=pub(101.6, "SPEC", "4 in, rounded; the drawing says 4.2 in from the feet to the fader caps"),
        weight_kg=pub(4.3, "SPEC"),
    ),
    measured=dict(
        chassis_height_mm=S["F2178"].h,
        chassis_depth_mm=S["F2178"].w,
        top_stack_mm=S["F2179"].h,
        top_overhang_rear_mm=BACK,
        overall_height_mm=S["F2192"].z1,
        front_knobs_projection_mm=drw(17.0, "SIDE", "front knob pointer to the front wall", 0.3),
        rear_posts_projection_mm=drw(15.46, "SIDE", "ground posts to the rear wall", 0.3),
    ),
    feet=dict(count=4, dia_mm=S["F2189"].w),
    engine=dict(
        body_color="#161617",
        face_color="#161617",
        top_color="#1c1c1e",
        legend_color="#f2f2f2",
        legend_dim_color="#9fa1a4",
        top_roughness=0.62,
        top_metalness=0.0,
        body_roughness=0.55,
    ),
)
P.materials = [
    dict(
        part="chassis, top, front and decor plates",
        material="steel sheet, zinc coated (EG)",
        finish="black powder paint, fine texture",
        color="#161617",
        src="P20203",
    ),
    dict(
        part="overlays",
        material="polycarbonate film (Lexan)",
        finish="matt, very fine texture",
        color="#1c1c1e black fields, #434345 grey frame",
        src="TOPPH",
    ),
    dict(part="keys", material="clear polycarbonate or polypropylene", finish="satin, milky", color="#e6e8ea", src="SANGLE"),
]
P.specs = dict(
    power="100-240 V AC, 50/60 Hz, 15 W, inlet with switch",
    weight_kg=4.3,
    size_in="10.5 x 14.25 x 4",
    display="1.54 in OLED, yellow-green dots on black",
    faders="three magnetic non-contact faders",
    usb="two USB 2.0 type B ports",
    inside_parts=[
        "20320 / 20206 key and knob boards (middle, top)",
        "20317-R bottom board with the rear sockets",
        "20319 front board",
        "20193 and 20194 tact switches under the keys",
        "18572-R and 12836 pots, 14 mm D shaft",
        "18569 push encoders",
        "19910 four-way rotary switches behind SOURCE",
        "15527 joystick encoder behind BEAT",
        "22034-R fader carrier, 17380 end block, 17376 and 17375 fader screws",
    ],
)
P.io = [
    dict(panel="rear", what="MAIN OUT, XLR male", count=2),
    dict(panel="rear", what="BOOTH OUT, 1/4 in TRS", count=2),
    dict(panel="rear", what="FLEXFX LOOP return and send, 1/4 in TRS", count=4),
    dict(panel="rear", what="SESSION OUT and IN, RCA", count=4),
    dict(panel="rear", what="ANALOG INPUTS 1 to 4, RCA", count=8),
    dict(panel="rear", what="PHONO GROUNDS, posts", count=2),
    dict(panel="rear", what="PH - CD slide switches", count=4),
    dict(panel="rear", what="MIC INPUT, XLR and 1/4 in combo", count=1),
    dict(panel="rear", what="MIC - LINE slide switch", count=1),
    dict(panel="rear", what="USB A and USB B, type B", count=2),
    dict(panel="rear", what="mains inlet with rocker switch", count=1),
    dict(panel="front", what="headphones 3.5 mm and 1/4 in", count=2),
    dict(panel="front", what="contour knobs", count=3),
    dict(panel="front", what="REVERSE slide switches", count=3),
]
P.check("width on the top drawing (its depth scales it)", T["F514"].w, 266.7, "TOP", 0.5)
P.check("depth of the top plate", T["F514"].h, 360.68, "TOP", 0.5)
P.check("height of the case, feet to top face without the feet, plus plates", S["F2178"].h + S["F2179"].h, 82.55, "SIDE", 1.0)
P.check("desk to the fader cap tops, printed 4.2 in", S["F2192"].z1, 106.68, "SIDE", 1.0)
P.check("rear wall width on the rear drawing", R["F0"].w, 266.7, "REAR_D", 0.3)
P.check("chassis height: rear drawing against the side drawing", R["F0"].h, S["F2178"].h, "REAR_D", 0.3)

# ---- 3. case pieces ---------------------------------------------------------------------------------------------------------
CX, CY = 133.35, float(D) / 2
STEEL, STEEL2 = tp(1.219, T20203, "0.048 in", 0.05), tp(0.914, T20198, "0.036 in", 0.05)
ZTOP, ZDECOR = S["F2179"].z0, S["F2179"].z0 + STEEL  # underside of the steel top, underside of the decor plates
FILM = S["F2179"].h - STEEL - STEEL2  # what is left of the 2.54 mm stack


def arc(cx, cy, r, a0, a1, n=6):
    return [
        [round(cx + r * cos(a0 + (a1 - a0) * i / n), 3), round(cy + r * sin(a0 + (a1 - a0) * i / n), 3)] for i in range(n + 1)
    ]


RB = photo(1.9, "SREAR+REARPH", "round fold between the side walls and the bottom", 0.4)
w2, hc, r = float(W) / 2, float(S["F2178"].h), float(RB)
OUT = [[-w2, hc]] + [[-w2, r]] + arc(-w2 + r, r, r, 180, 270)[1:] + arc(w2 - r, r, r, 270, 360) + [[w2, hc]]
DC = float(S["F2178"].w)
inner = [round(float(W) - 2 * 1.219, 2), round(DC, 2), 90]
YC = float(BACK) + DC / 2  # middle of the chassis seen from above
VENT = [S[f"F{i}"] for i in range(2183, 2189)]
EAR = [S["F2180"], S["F2181"], S["F2182"]]
cuts = [dict(box=inner, at=[0, 1.219, 1.219], cut=True)]
cuts += [
    dict(box=[4, float(v.w), float(v.h)], r=0.7, at=[w2, float(v.x) - YC, float(v.z0) - float(FOOT)], cut=True) for v in VENT
]
cuts += [dict(cyl=[2.54, 300], at=[-150, float(e.x) - YC, float(e.z) - float(FOOT)], axis=[1, 0, 0], cut=True) for e in EAR]
P.part(
    "chassis",
    "Chassis: bottom, rear and both side walls folded from one sheet",
    "chassis",
    dict(w=W, d=S["F2178"].w, h=S["F2178"].h),
    dims=dict(
        sheet=STEEL,
        bottom_fold_r=RB,
        vent_count=drw(6, "SIDE", "slots counted on the right end", 0),
        vent_w=VENT[0].w,
        vent_h=VENT[0].h,
        vent_pitch=VENT[1].z - VENT[0].z,
        vent_first_z=VENT[0].z,
        vent_y=VENT[0].x,
        ear_hole_dia=EAR[0].w,
    ),
    profile=dict(
        kind="solids",
        what="tray open at the top and the front, z from its own underside",
        solids=[dict(pts=[[round(a, 3), round(b, 3)] for a, b in OUT], d=DC)] + cuts,
        c="drw",
        src="SIDE+REAR_D",
        tol=0.2,
    ),
    look=dict(type="chassis"),
    material="steel sheet 0.048 in",
    colour="#161617",
    finish="black powder paint, fine texture",
    maker_part="20203",
    detail=[
        "The rear corners are open folds: seen from behind each side wall shows its 1 mm edge beside the rear wall, with a dark line between, and a small open notch at the bottom.",
        "Right end: six ventilation slots in a column, and three small threaded holes for the optional battle bridge ears (three screws on each side).",
    ],
    refs=[
        ("SIDE", "right end with slots, holes and feet"),
        ("REARPH", "rear wall and folded corners"),
        ("SREAR", "rear wall, corners and bottom fold"),
    ],
    build=[
        "Extrude the front outline over the depth.",
        "Hollow it to 1.22 mm walls, open at the top and front.",
        "Cut the six slots and three holes.",
        "Cut the holes of the sockets from the rear list.",
        "Leave a 0.5 mm dark seam in the two rear corners.",
    ],
    unknown=[
        "the left end was seen on no picture: it carries the three ear holes (the ears need them); whether it has the slots too is not known",
        "bottom plate: vents, screws and labels",
    ],
)
PL = lambda i, eps=0.03: [[round(x - CX, 3), round(y - CY, 3)] for x, y in simplify(T[i].pts, eps)]
SLOTS = [("slot_1", T["F563"]), ("slot_2", T["F564"]), ("slot_x", T["F562"])]
P.part(
    "front_panel",
    "Front panel",
    "plate",
    dict(
        w=est(264.0, "fills the front between the two side walls, whose edges show beside it", 0.6),
        d=tp(0.914, T20200, "0.036 in", 0.05),
        h=est(77.9, "from the bottom sheet to the top plates", 0.8),
    ),
    look=dict(type="plate"),
    material="steel sheet 0.036 in",
    colour="#161617",
    finish="black powder paint, fine texture",
    maker_part="20200, 21870",
    detail=["Sits between the side walls: a dark line shows along both ends and along the bottom edge."],
    refs=[("FRONT", "the whole front wall"), ("SANGLE", "front wall from above")],
    build=["Flat plate.", "Holes for three pot shafts, three slide switches, two jacks and two screws."],
    unknown=["how it is folded at its edges"],
)

KEYS_S = "F1153 F1154 F1167 F1168 F1169 F1170 F1171 F1172 F1156 F1157 F1155 F1173 F1174 F1158 F1159 F1160 F1161 F1162 F1163 F1164 F1166 F1175 F1176 F1165 F1177 F1178 F1179 F1180 F553 F554 F555 F1181 F1182".split()
KEYS_Q = "F1263 F1275 F1264 F1265 F1266 F1267 F1268 F1269 F1270 F1271 F1272 F1273 F1274".split()
ROUND = [
    f
    for f in T.F.values()
    if f["kind"] == "circle"
    and f["how"] == "f"
    and f["fill"] == "#0a0203"
    and f["w"] > 4
    and abs(f["w"] - 6.35) > 0.1
    and 0 < f["y"] < 361
]
SCREWS = [f for f in T.F.values() if f["kind"] == "circle" and f["how"] == "fs" and abs(f["w"] - 5.92) < 0.05]


def rr(x, y, w, d, rad, n=4):
    a, b = w / 2 - rad, d / 2 - rad
    return [
        [round(x + p - CX, 3), round(y + q - CY, 3)]
        for p, q in arc(a, b, rad, 0, 90, n)
        + arc(-a, b, rad, 90, 180, n)
        + arc(-a, -b, rad, 180, 270, n)
        + arc(a, -b, rad, 270, 360, n)
    ]


def ring(x, y, dia, n=24):
    return [[round(x - CX + dia / 2 * cos(360 * i / n), 3), round(y - CY + dia / 2 * sin(360 * i / n), 3)] for i in range(n)]


HOLES = [(f["x"], f["y"], ring(f["x"], f["y"], f["w"])) for f in ROUND] + [
    (f["x"], f["y"], ring(f["x"], f["y"], 6.35)) for f in SCREWS
]
HOLES += [
    (float(T[k].x), float(T[k].y), rr(float(T[k].x), float(T[k].y), float(T[k].w), float(T[k].h), float(T[k].r)))
    for k in KEYS_S + KEYS_Q
] + [(float(q.x), float(q.y), rr(float(q.x), float(q.y), float(q.w), float(q.h), 1.9, 6)) for _, q in SLOTS]
OPEN_D = T["F1276"]
HOLES.append((float(OPEN_D.x), float(OPEN_D.y), rr(float(OPEN_D.x), float(OPEN_D.y), float(OPEN_D.w), float(OPEN_D.h), 1.5)))
upper = lambda x, y: y < 198 or (y < 260.5 and (x < 39 or x > 227.8))
UP, LOW = [h for x, y, h in HOLES if upper(x, y)], [h for x, y, h in HOLES if not upper(x, y)]
P.part(
    "top_cover",
    "Steel top cover (top panel part 2)",
    "plate",
    dict(w=W, d=D, h=tp(1.219, T20197, "0.048 in", 0.05)),
    dims=dict(corner_r=T["F514"].r),
    look=dict(type="plate"),
    material="steel sheet 0.048 in",
    colour="#1a1a1b",
    finish="black powder paint, fine texture",
    maker_part="20197",
    detail=[
        "The two decor plates lie on it. It shows only as a thin edge all round and as the floor of the gap between the decor plates."
    ],
    refs=[("TOP", "outline"), ("SREAR", "the layers of the top seen from behind"), (T20197, "sheet thickness")],
    build=["Flat sheet, corners 0.5 mm.", "Cut every opening from assembly.json."],
    unknown=["its folded edges, if any"],
)
GAP = drw(0.76, "TOP", "between the outlines F515 and F516", 0.1)
P.part(
    "decor_upper",
    "Upper decor plate (top panel part 3)",
    "plate",
    dict(w=T["F515"].w, d=T["F515"].h, h=STEEL2),
    dims=dict(
        gap_to_lower_plate=GAP,
        leg_width=drw(38.6, "TOP", "F515: the two legs beside the fader panel", 0.15),
        leg_corner_r=drw(4.1, "TOP", "F515", 0.2),
        notch_y=drw(197.87, "TOP", "F515: front edge between the legs", 0.15),
    ),
    profile=dict(kind="xy", xy=PL("F515"), holes=UP, base="on the steel top", c="drw", src="TOP", tol=0.15),
    look=dict(type="plate"),
    material="steel sheet 0.036 in",
    colour="#1a1a1b",
    finish="black paint",
    maker_part="20198",
    refs=[("TOP", "outline F515"), ("TOPPH", "the seam between the plates"), (T20198, "sheet thickness")],
    build=["Extrude the outline.", "Cut the openings."],
)
P.part(
    "decor_lower",
    "Lower decor plate, the fader panel (top panel part 4)",
    "plate",
    dict(w=T["F516"].w, d=T["F516"].h, h=tp(0.914, T20199, "0.036 in", 0.05)),
    dims=dict(
        tongue_x0=drw(39.62, "TOP", "F516", 0.15),
        tongue_x1=drw(227.07, "TOP", "F516", 0.15),
        shoulder_y=drw(260.86, "TOP", "F516", 0.15),
        shoulder_corner_r=drw(4.8, "TOP", "F516", 0.2),
    ),
    profile=dict(kind="xy", xy=PL("F516"), holes=LOW, base="on the steel top", c="drw", src="TOP", tol=0.15),
    look=dict(type="plate"),
    material="steel sheet 0.036 in",
    colour="#1a1a1b",
    finish="black paint",
    maker_part="20199",
    detail=["It is held by six screws and comes off to reach the three faders."],
    refs=[("TOP", "outline F516"), ("TOPPH", "the seam round the panel"), ("PARTS_FX", "taking the fader panel off")],
    build=["Extrude the outline.", "Cut three slots, three key openings and six screw holes."],
)
shop("decor_lower", "20199")
P.part(
    "overlay_upper",
    "Upper overlay, printed film (top panel part 1)",
    "plate",
    dict(w=T["F784"].w, d=T["F784"].h, h=FILM),
    dims=dict(set_back=T["F784"].x0 - T["F515"].x0),
    profile=dict(kind="xy", xy=PL("F784"), holes=UP, base="on the upper decor plate", c="drw", src="TOP", tol=0.15),
    look=dict(type="plate"),
    material="polycarbonate film with adhesive",
    colour="#434345",
    finish="matt, very fine texture",
    maker_part="21885 (Serato DJ edition), 20196 (early edition)",
    detail=[
        "Its ground colour is dark grey; nine black fields with round corners are printed on it, so a grey frame is left between them.",
        "It is 0.5 mm smaller all round than the steel under it, which shows as a fine dark line.",
    ],
    refs=[("TOP", "outline F784 and fields"), ("TOPPH", "real colours"), (T21885, "part")],
    build=["Extrude the outline by the film thickness.", "Same openings as the plate.", "Print from the list panels_and_prints."],
)
shop("overlay_upper", "20196")
P.part(
    "overlay_lower",
    "Lower overlay, printed film (top panel part 5)",
    "plate",
    dict(w=T["F517"].w, d=T["F517"].h, h=FILM),
    dims=dict(set_back=T["F517"].x0 - T["F516"].x0),
    profile=dict(kind="xy", xy=PL("F517"), holes=LOW, base="on the lower decor plate", c="drw", src="TOP", tol=0.15),
    look=dict(type="plate"),
    material="polycarbonate film with adhesive",
    colour="#1c1c1e",
    finish="matt, very fine texture",
    maker_part="21659-R, 20440",
    refs=[("TOP", "outline F517"), ("TOPPH", "real surface")],
    build=["Extrude the outline by the film thickness.", "Same openings as the plate."],
)
shop("overlay_lower", "21659-R")
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=S["F2189"].w, h=FOOT),
    dims=dict(edge_r=drw(0.9, "SIDE", "F2189 corner radius", 0.2)),
    profile=dict(
        kind="revolve",
        rz=[[0, 0], [5.45, 0], [6.1, 0.26], [6.35, 0.9], [6.35, 6.35], [0, 6.35]],
        base="desk",
        c="drw",
        src="SIDE",
        tol=0.2,
    ),
    look=dict(type="foot"),
    material="rubber",
    colour="#0d0d0d",
    finish="matt",
    refs=[("SIDE", "width, height and place along the depth"), ("SREAR", "the rear feet from behind")],
    build=["Revolve the profile."],
    unknown=["screw or push fit"],
)
shop("foot", "17540")
P.part(
    "screw_top",
    "Black countersunk screw M3 x 5 of the top",
    "screw",
    dict(dia=T["F749"].w, h=est(1.7, "usual head height of an M3 countersunk screw with an undercut head", 0.3)),
    dims=dict(
        hole_dia=T["F559"].w,
        cross_span=T["F750"].w,
        thread=tp(3, T20259, "M3 x 5 mm", 0.05),
        length=tp(5, T20259, "M3 x 5 mm", 0.1),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [1.5, 0], [2.96, 1.55], [2.96, 1.7], [0, 1.7]]),
            dict(box=[2.7, 0.62, 1.0], at=[0, 0, 0.9], cut=True),
            dict(box=[0.62, 2.7, 1.0], at=[0, 0, 0.9], cut=True),
        ],
        base="underside of the head",
        c="drw",
        src="TOP",
        tol=0.2,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#202022",
    finish="black zinc",
    refs=[("TOP", "fourteen heads"), ("TOPPH", "heads and crosses")],
    build=["Cone and rim.", "Cut the cross."],
)
shop("screw_top", "20259")

# ---- 4. knobs, keys, caps on the top ----------------------------------------------------------------------------------------
GRIP = "#131315"


def ribs(rz, n, z0, z1, w, rise):
    """n raised ribs that follow the leaning side of the grip between two heights; the first stands beside the pointer"""

    def rad(z):
        for (a, u), (b, v) in zip(rz, rz[1:]):
            if u <= z <= v and v > u:
                return a + (b - a) * (z - u) / (v - u)
        return rz[-1][0]

    out, r0, r1 = [], rad(z0), rad(z1)
    lean = math.atan2(r0 - r1, z1 - z0)
    for i in range(n):
        a = 360 / n * i
        out.append(
            dict(
                box=[w, 2 * rise, round((z1 - z0) / math.cos(lean), 2)],
                r=0.12,
                at=[round(r0 * sin(a), 3), round(-r0 * cos(a), 3), z0],
                axis=[round(-math.sin(lean) * sin(a), 4), round(math.sin(lean) * cos(a), 4), round(math.cos(lean), 4)],
                colour=GRIP,
            )
        )
    return out


def knob(
    id,
    name,
    skirt,
    grip,
    disc,
    core,
    dia,
    hole,
    plan,
    no,
    words,
    pointer,
    refs,
    h=17.04,
    ribz=(7.1, 15.1),
    detail=(),
    tol=0.2,
    plan_tag="drw",
    src="SIDE",
    **kw,
):
    solids = [dict(rz=skirt, colour=core), dict(rz=grip, colour=GRIP), dict(rz=disc, colour=core)] + ribs(
        grip[:-1], 16, *ribz, 0.82, 0.25
    )
    if pointer:
        solids.append(dict(pts=pointer, d=1.05, turn=-90, colour=core))
    P.part(
        id,
        name,
        "knob",
        dict(dia=dia, h=drw(h, src, "top of the pointer above the panel", tol)),
        dims=dict(
            opening_dia=hole,
            plan_dia=plan,
            grip_dia_bottom=drw(2 * grip[1][0], src, "grip above the skirt", tol),
            grip_dia_top=drw(2 * grip[-2][0], src, "grip below its round top edge", tol),
            disc_dia=drw(2 * disc[1][0], src, "coloured disc", tol),
            grip_z0=drw(grip[0][1], src, "grip starts", tol),
            cap_top_z=drw(disc[-1][1], src, "middle of the disc", tol),
            rib_count=drw(16, "TOP+SIDE", "counted, 22.5 degrees apart", 0),
            rib_w=drw(0.82, "SIDE", "one rib", 0.1),
            rib_rise=photo(0.25, "TOPPH", "the ribs stand out of the grip", 0.15),
            pointer_w_root=drw(1.1, "TOP", "pointer at its inner end", 0.1),
            pointer_w_tip=drw(0.58, "TOP", "pointer at its outer end", 0.1),
            pointer_len=drw(6.4, "TOP", "radius 0.32 to 6.74", 0.15),
        ),
        profile=dict(
            kind="solids",
            solids=solids,
            rz=skirt[1:-1] + grip[1:-2] + [disc[1]] + disc[2:],
            outlines=dict(
                skirt=skirt,
                grip=grip,
                disc=disc,
                what="[radius, height] of the three visible bodies; the pointer ridge is [distance from the middle, height]",
                pointer=pointer,
            ),
            base="top face",
            c="drw",
            src=src,
            tol=tol,
        ),
        look=dict(type="knob", style="knob_pointer rubber", cap_color=core, body_color=GRIP, ribs=16),
        material="plastic core, soft-touch grip",
        colour=f"{core} core, {GRIP} grip",
        finish="core satin, grip matt soft-touch",
        motion=dict(kind="rotate", axis="z", range_deg=drw(300, "TOP", "scale from 0 to 10 or OFF to +6", 5)),
        mount="push fit on a 6 mm D shaft",
        detail=[
            "One coloured core shows in three places: the flared skirt, the pointer and the round disc on top; the black grip sits round it.",
            "The pointer is a sharp ridge: it starts at the middle of the disc, runs over the edge and down the side to the skirt.",
        ]
        + list(detail),
        refs=refs + [("TOP", "plan"), ("TOPPH", "colours")],
        build=["Revolve skirt, grip and disc.", "Add 16 ribs on the grip.", "Add the pointer ridge."],
        unknown=["shaft bore"],
        **kw,
    )
    shop(id, no, words)


PTR = [[0.32, 15.9], [0.32, 16.95], [2.6, 17.04], [5.55, 16.2], [6.05, 15.5], [6.74, 5.0], [6.5, 4.36], [5.2, 4.36], [4.9, 15.9]]
knob(
    "knob_level",
    "Knob with light grey core (LEVEL, MAIN, BOOTH)",
    [[0, 0], [6.92, 0], [7.4, 0.63], [7.25, 1.95], [7.0, 3.4], [6.65, 5.0], [6.26, 6.3], [0, 6.3]],
    [[0, 6.28], [6.26, 6.28], [5.97, 8.6], [5.40, 15.08], [4.4, 15.75], [3.54, 15.93], [0, 15.93]],
    [[0, 15.9], [3.06, 15.9], [2.6, 16.2], [0, 16.42]],
    "#c3c5c8",
    S["F647"].w,
    T["F1238"].w,
    T["F3397"].w,
    "20161",
    None,
    PTR,
    [("SIDE", "side outline F628, F629"), ("SANGLE", "seven of them")],
)
knob(
    "knob_eq",
    "Knob with mid grey core (EQ, PAN, SESSION, front)",
    [[0, 0], [6.92, 0.04], [7.33, 0.68], [7.04, 2.0], [6.67, 3.35], [6.19, 4.8], [5.53, 6.36], [0, 6.36]],
    [[0, 6.34], [5.53, 6.34], [5.31, 8.3], [4.70, 15.37], [4.1, 15.8], [3.5, 15.98], [0, 15.98]],
    [[0, 15.95], [3.0, 15.95], [2.5, 16.25], [0, 16.47]],
    "#6f7175",
    S["F589"].w,
    T["F1239"].w,
    T["F3271"].w,
    "20160",
    None,
    PTR,
    [("SIDE", "side outline F597, F600"), ("SANGLE", "EQ and PAN knobs")],
    ribz=(7.16, 15.3),
)
knob(
    "knob_filter",
    "Knob with blue core (FILTER, DEPTH)",
    [[0, 0], [7.0, 0.04], [7.5, 0.65], [7.38, 2.0], [7.2, 3.6], [6.95, 5.2], [6.78, 6.3], [0, 6.3]],
    [[0, 6.28], [6.78, 6.28], [6.5, 8.6], [5.95, 14.9], [4.9, 15.75], [3.6, 15.98], [0, 15.98]],
    [[0, 15.95], [3.17, 15.95], [2.7, 16.25], [0, 16.47]],
    "#1d62d8",
    T["F3451"].w,
    T["F1253"].w,
    T["F3452"].w,
    "20162",
    None,
    [[a if a < 5 else a + 0.15, b] for a, b in PTR],
    [("SANGLE", "four of them"), ("TOPPH", "from above")],
    detail=["No side drawing exists for this one: its heights are those of the light grey knob, checked on the angled photo."],
    tol=0.4,
)
ENC = [[0, 0], [5.3, 0.04], [5.78, 0.67], [5.45, 4.2], [4.70, 15.10], [4.1, 15.6], [3.51, 15.77], [0, 15.77]]
P.part(
    "encoder",
    "Encoder knob, no pointer",
    "encoder",
    dict(dia=S["F2649"].w, h=S["F2927"].h),
    dims=dict(
        opening_dia=T["F1231"].w,
        plan_dia=T["F3214"].w,
        disc_dia=drw(6.16, "SIDE", "dark grey disc", 0.2),
        top_dia=drw(9.4, "SIDE", "below the round top edge", 0.2),
        rib_count=drw(16, "SIDE", "counted, 22.5 degrees apart", 0),
        rib_z0=drw(4.5, "SIDE", "ribs start", 0.2),
        rib_z1=drw(15.1, "SIDE", "ribs end", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(rz=ENC, colour="#141416"), dict(rz=[[0, 15.7], [3.08, 15.7], [2.6, 16.1], [0, 16.40]], colour="#2f3033")]
        + ribs(ENC[:-1], 16, 4.5, 15.0, 0.74, 0.2),
        rz_outline=ENC,
        base="top face",
        c="drw",
        src="SIDE",
        tol=0.2,
    ),
    look=dict(type="encoder", style="encoder_small fluted", cap_color="#2f3033", body_color="#141416", ribs=16),
    material="plastic, soft-touch",
    colour="#141416 body, #2f3033 disc",
    finish="matt soft-touch",
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.5, "usual travel of a push encoder", 0.3)),
    refs=[("SIDE", "side outline F2649"), ("TOP", "plan"), ("TOPPH", "five of them")],
    build=["Revolve the outline.", "Add 16 ribs.", "Dark grey disc on top."],
    unknown=["shaft bore"],
)
shop("encoder", "20163")
# source selector: shape read off photos, the manual still draws an older knob
SRC_H = photo(15.6, "SREAR+REARPH", "top of the blade above the panel, from both rear photos", 0.5)
P.part(
    "knob_source",
    "Source selector knob, obround blade with a groove",
    "knob",
    dict(dia=photo(14.7, "TOPPH", "round base", 0.4), h=SRC_H),
    dims=dict(
        opening_dia=T["F1237"].w,
        blade_w=photo(7.6, "SREAR", "the blade seen from its end", 0.6),
        base_h=photo(6.0, "SREAR", "round base up to the scoop", 0.6),
        groove_w=photo(0.9, "TOPPH", "pointer groove", 0.2),
        groove_len=photo(6.6, "TOPPH", "from near the middle over the edge", 0.5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [7.2, 0], [7.35, 0.3], [7.1, 15.6], [0, 15.6]]),
            dict(box=[6, 20, 12], r=0.5, at=[7.1, 0, 6.0], cut=True),
            dict(box=[6, 20, 12], r=0.5, at=[-7.1, 0, 6.0], cut=True),
            dict(box=[0.9, 6.8, 1.2], at=[0, -4.2, 14.9], cut=True),
        ],
        base="top face",
        c="photo",
        src="SREAR",
        tol=0.5,
    ),
    look=dict(type="rotary_switch", style="pointer smooth", cap_color="#121214", body_color="#121214"),
    material="plastic",
    colour="#121214",
    finish="satin",
    motion=dict(
        kind="rotate", axis="z", positions=drw(4, "TOP", "A, 1, 2, B", 0), step_deg=est(30, "four places on the printed arc", 5)
    ),
    refs=[("TOPPH", "both from above"), ("SREAR", "both from behind"), ("SANGLE", "at an angle")],
    build=[
        "Round base.",
        "Blade across the middle, round flanks scooped out on both sides.",
        "Groove on the pointing half of the top.",
    ],
    unknown=["exact curve of the scoops"],
)
shop("knob_source", "19563")
P.part(
    "joystick",
    "BEAT joystick knob, waisted",
    "knob",
    dict(dia=T["F3195"].w, h=photo(12.0, "SREAR", "top above the panel", 1.0)),
    dims=dict(
        opening_dia=T["F1251"].w,
        top_dia=T["F3195"].w,
        neck_dia=photo(4.4, "P19637" if "P19637" in P.src else "TOPPH", "the lower part, from the part picture", 0.5),
        dish_dia=T["F3196"].w,
    ),
    profile=dict(
        kind="revolve",
        rz=[[0, 0], [2.2, 0], [2.2, 5.5], [2.45, 8.0], [3.1, 10.2], [3.69, 11.6], [3.5, 12.0], [2.6, 11.7], [0, 11.5]],
        base="top face",
        c="photo",
        src="SREAR",
        tol=1,
    ),
    look=dict(type="joystick"),
    material="plastic",
    colour="#111113",
    finish="satin",
    motion=dict(kind="tilt in four directions, turn and push", axis="z", tilt_deg=est(8, "usual for this kind of switch", 3)),
    refs=[("TOP", "plan"), ("TOPPH", "from above"), ("SANGLE", "at an angle")],
    build=["Revolve the outline.", "Shallow dish on top."],
    unknown=["exact outline of the neck"],
)
shop("joystick", "19637")
KEY_H = photo(2.0, "SANGLE", "top above the panel on the solved angled photo", 0.5)


def key(id, name, openw, w, d, no, extra, title_src):
    solids = [
        dict(inset=[[0, 0], [0, float(KEY_H) - 0.35], [0.35, float(KEY_H)]], w=float(w), d=float(d), r=0.9, colour="#e6e8ea")
    ]
    P.part(
        id,
        name,
        "button",
        dict(w=w, d=d, h=KEY_H, corner_r=drw(0.9, "TOP", "outermost line of the key", 0.2)),
        dims=dict(
            opening_w=openw.w,
            opening_d=openw.h,
            opening_corner_r=openw.r,
            top_bevel=est(0.35, "soft light edge on the photos", 0.15),
        ),
        profile=dict(kind="solids", solids=solids, base="top face", c="photo", src="SANGLE", tol=0.5),
        look=dict(type="button", style="rect lit_full", cap_color="#e6e8ea", hole=dict(w=plain(openw.w), d=plain(openw.h))),
        light=dict(
            colour="own colour for each key, see the control list",
            where="the whole key; the middle is almost white, the rim takes the colour",
            off="milky white #e6e8ea",
        ),
        material="clear plastic, milky",
        colour="#e6e8ea",
        finish="satin",
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch under the key", 0.3)),
        detail=["Unlit it is milky white, never black. A dark gap of 0.7 mm runs round it."] + extra,
        refs=[("TOP", "opening and key"), ("SANGLE", "keys off"), ("TOPPH", "keys lit"), (title_src, "size in the part name")],
        build=["Rounded box with a small top bevel.", "Cut the opening."],
        unknown=["guide ribs and hinge under the panel"],
    )


key(
    "key_small",
    "Small key",
    T["F1153"],
    tp(11.43, T21006, "0.45 in", 0.15),
    tp(6.35, T21006, "0.25 in", 0.15),
    "21006",
    ["Later spare: 21699, the same key on a hinge arm."],
    T21006,
)
shop("key_small", "21006")
shop("key_small", "21699")
key(
    "key_square",
    "Square key",
    T["F1263"],
    tp(11.43, T21007, "0.45 in", 0.15),
    tp(11.43, T21007, "0.45 in", 0.15),
    "21007",
    ["Later spare: 21700, the same key on a hinge arm."],
    T21007,
)
shop("key_square", "21007")
CAP = S["F2192"]
CAPN = S["F985"]
CW = simplify([[round(p[0] - 333.91, 2), round(p[1] - float(H), 2)] for p in CAP.pts], 0.05)
CN = simplify([[round(p[0] - 292.6, 2), round(p[1] - float(H), 2)] for p in CAPN.pts], 0.05)
P.part(
    "fader_cap",
    "Fader cap, the same on all three faders",
    "fader_cap",
    dict(cap=dict(w=CAP.w, d=CAPN.w, h=CAP.z1 - H, color="#202022", finish="satin", line=True, line_color="#f4f4f4")),
    dims=dict(
        base_above_panel=CAP.z0 - H,
        top_w=drw(18.96, "SIDE", "F2192 below its top corners", 0.2),
        top_d=drw(9.8, "SIDE", "F985 below its top corners", 0.2),
        top_edge_r=drw(1.15, "SIDE", "F2192", 0.2),
        plan_w=T["F3462"].w,
        plan_d=T["F3462"].h,
        line_w=T["F3463"].w,
        line_d=T["F3463"].line if False else drw(0.7, "TOP", "white line", 0.1),
        end_line_h=photo(8.4, "TOPPH", "white line up the end of the cap", 0.8),
        stem_w=S["F984"].w,
    ),
    profile=dict(kind="two outlines", wide=CW, narrow=CN, base="top face", c="drw", src="SIDE", tol=0.2),
    look=dict(type="channel_fader"),
    material="plastic",
    colour="#202022",
    finish="satin black",
    motion=dict(kind="slide", travel_mm=drw(38.1, "TOP", "first to last scale line", 0.3)),
    detail=[
        "Block that leans in on all four sides, all top edges round.",
        "White line in a round-ended groove along the top; a second white line stands on the end face, from its foot to 60 % of the height.",
    ],
    refs=[
        ("SIDE", "both side outlines, F2192 and F985"),
        ("TOPPH", "both channel faders and the crossfader from above"),
        ("VDJFADER", "close up"),
    ],
    build=["Body that both outlines share.", "Round the top edges 1.1 mm.", "White line on the top and on both ends."],
    unknown=["whether both ends carry the line"],
)
shop("fader_cap", "20930")
shop("fader_cap", "20066", "the other cap sold for this unit, short tick on the end")
P.part(
    "fader_lever",
    "Fader lever seen in the slot",
    "other",
    dict(
        w=est(3.2, "fills the slot of 3.81 mm with some play", 0.3),
        d=drw(7.62, "SIDE", "F984: stem under the cap", 0.3),
        h=est(12, "from the fader under the panel into the cap", 3),
    ),
    look=dict(type="label"),
    material="metal and plastic",
    colour="#8c8468",
    finish="bare",
    refs=[("SIDE", "stem under the cap, F984"), ("TOPPH", "pale piece in the slot of deck 1"), ("FADERPH", "fader assembly")],
    build=["Plain block from below the panel up into the cap."],
    unknown=["true outline"],
)
shop("fader_lever", "20641-A")
METER = [T[f"F{i}"] for i in (1184,)]
P.part(
    "meter_pipe",
    "Light pipe with eight round lenses (one meter column)",
    "lens",
    dict(
        w=T["F1184"].w,
        d=drw(39.85, "TOP", "first to last lens", 0.15),
        h=est(0.2, "the lenses end level with the panel or just below", 0.4),
    ),
    dims=dict(
        lens_dia=T["F2967"].w,
        hole_dia=T["F1184"].w,
        pitch=drw(5.08, "TOP", "34.80 to 39.88", 0.05),
        count=tp(8, T19939, "8 POS", 0),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(cyl=[4.04, 1.6], at=[0, round((i - 3.5) * 5.08, 2), -1.5], bevel=0.4, colour="#3b3b3a") for i in range(8)],
        base="top face",
        c="drw",
        src="TOP",
        tol=0.2,
    ),
    look=dict(type="led_meter", style="round"),
    light=dict(colour="see the control list", count=8, off="dark grey, almost clear"),
    material="clear plastic pipes in a black holder",
    colour="#3b3b3a",
    finish="gloss",
    refs=[("TOP", "forty round holes"), ("TOPPH", "five columns, unlit"), (T19939, "part name")],
    build=["Eight short cylinders in eight holes."],
    unknown=["colours of the eight steps when lit"],
)
P.part(
    "display_bezel",
    "Display bezel, black frame with clear window",
    "display",
    dict(w=T["F1276"].w, d=T["F1276"].h, h=photo(1.0, "SANGLE", "frame above the panel", 0.5)),
    dims=dict(
        opening_w=OPEN_D.w,
        opening_d=OPEN_D.h,
        frame_w=T["F3138"].w,
        frame_d=T["F3138"].h,
        window_w=T["F3139"].w,
        window_d=T["F3139"].h,
        window_y_offset=T["F3139"].y - T["F3138"].y,
        window_depth=est(1.0, "the window lies below the frame", 0.5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, -2], [0, 0.6], [0.5, 1.0]], w=46.5, d=31.8, r=1.5, colour="#1f2023"),
            dict(box=[36.83, 19.55, 3], r=0.4, at=[0, -1.66, -0.2], cut=True),
            dict(box=[36.83, 19.55, 0.3], at=[0, -1.66, -0.4], colour="#14151f"),
        ],
        base="top face",
        c="drw",
        src="TOP",
        tol=0.3,
    ),
    look=dict(type="display", style="oled"),
    material="ABS frame, acrylic window",
    colour="#1f2023",
    finish="satin frame, gloss window",
    maker_part="19723",
    refs=[("TOP", "opening, frame and window"), ("TOPPH", "lit display"), ("SANGLE", "frame at an angle"), (T19723, "part name")],
    build=["Rounded frame.", "Window let in below its face.", "Four lines of dot letters, yellow-green, as an emissive picture."],
    unknown=["depth of the window under the frame"],
)
shop("display_bezel", "19176", "the display module behind the window; the second picture shows it lit in a unit")


# ---- 5. rear and front pieces ---------------------------------------------------------------------------------------------------
def hexa(af, turn=0):
    return [
        [round(af / 2 / cos(30) * cos(60 * i + 30 + turn), 3), round(af / 2 / cos(30) * sin(60 * i + 30 + turn), 3)]
        for i in range(6)
    ]


FY = float(BACK)
P.part(
    "xlr_male",
    "XLR output socket, male",
    "socket",
    dict(dia=R["F155"].w, protrude=drw(1.51, "TOP", "F436: ring in front of the wall", 0.3)),
    look=dict(type="socket", style="xlr_male black"),
    dims=dict(
        ring_dia_inner=R["F156"].w,
        well_dia=R["F157"].w,
        pin_dia=R["F159"].w,
        pin_circle_dia=drw(8.6, "REAR_D", "F159 to F160", 0.2),
        well_depth=est(11, "pins of an XLR stand in a 11 mm well", 2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[8.25, -11], [9.9, -11], [9.9, 1.2], [9.6, 1.51], [9.06, 1.51], [8.25, 0.6], [8.25, -11]], colour="#141416"),
            dict(cyl=[16.4, 0.6], at=[0, 0, -11], colour="#0c0c0d"),
        ]
        + [dict(cyl=[2.38, 9], at=[x, y, -10.5], colour="#c9a45a", metal=True) for x, y in ((-4.3, 0), (4.3, 0), (0, 4.19))],
        base="rear wall",
        c="drw",
        src="REAR_D",
        tol=0.3,
    ),
    material="plastic shell, gold-plated pins",
    colour="#141416",
    finish="satin black, gold pins",
    standard="xlr_male_pcb_neutrik_b",
    refs=[("REAR_D", "rings and pins"), ("REARPH", "both sockets"), ("SREAR", "both sockets close up")],
    build=[
        "Ring in front of the wall.",
        "Well 11 mm deep.",
        "Three pins, the lower one in the middle, and a key rib at the top.",
    ],
    unknown=["depth of the well"],
)
P.part(
    "combo",
    "XLR and 1/4 in combination socket, MIC INPUT",
    "socket",
    dict(dia=drw(22.0, "REARPH", "black ring", 0.5), protrude=drw(2.0, "REARPH", "estimated from the two rear photos", 0.6)),
    look=dict(type="socket", style="combo"),
    dims=dict(
        drawn_ring_dia=R["F1"].w,
        inner_ring_dia=R["F268"].w,
        face_dia=R["F269"].w,
        jack_hole_dia=est(6.6, "standard 1/4 in hole", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[8.6, -10], [11.0, -10], [11.0, 1.4], [10.5, 2.0], [9.2, 2.0], [8.6, 1.2], [8.6, -10]], colour="#141416"),
            dict(cyl=[17.2, 6], at=[0, 0, -9.5], colour="#1a1a1c"),
            dict(cyl=[6.6, 1], at=[0, 0, -3.6], colour="#050505"),
            dict(inset=[[0, 0], [0, 1.0], [0.4, 1.5]], w=9.4, d=6.0, r=2.9, at=[0, -13.2, 1.0], colour="#a9abae", metal=True),
        ],
        base="rear wall",
        c="photo",
        src="REARPH",
        tol=0.5,
    ),
    material="plastic, nickel release tab",
    colour="#141416",
    finish="satin black, bright tab",
    standard="combo_neutrik_ncj6fi_ncj10fi",
    refs=[("REAR_D", "circle and tab"), ("REARPH", "socket with its PUSH tab"), ("SREAR", "close up")],
    build=["Black ring.", "Face with the jack hole and three slots.", "Oval metal PUSH tab over the top edge."],
    unknown=["depth of the face"],
)
P.part(
    "jack_rear",
    "1/4 in jack socket",
    "socket",
    dict(dia=R["F49"].w, protrude=drw(7.36, "TOP", "F428: nose in front of the rear wall", 0.3)),
    look=dict(type="socket", style="jack_6_35 black"),
    dims=dict(nose_dia=drw(9.78, "REAR_D", "F50", 0.15), hole_dia=R["F52"].w, bore_edge_dia=R["F51"].w),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[3.3, -9], [4.89, -9], [4.89, 6.9], [4.5, 7.36], [3.76, 7.36], [3.3, 6.8], [3.3, -9]], colour="#19191b"),
            dict(cyl=[6.4, 0.5], at=[0, 0, -8.8], colour="#050505"),
        ],
        base="rear wall",
        c="drw",
        src="REAR_D+TOP",
        tol=0.3,
    ),
    material="black plastic, threaded",
    colour="#19191b",
    finish="satin black",
    maker_part="19705",
    standard="jack_6_35_enclosed_switchcraft_hidjax",
    refs=[("REAR_D", "five circles"), ("REARPH", "six of them"), (T19705, "part name")],
    build=["Threaded nose with a 6.6 mm bore.", "The nut is its own piece."],
    unknown=["inside of the bore"],
)
P.part(
    "jack_nut",
    "Hex nut of the 1/4 in jacks",
    "socket",
    dict(dia=drw(15.11, "REAR_D", "F43 corner to corner", 0.2), protrude=S["F1202"].w),
    look=dict(type="socket", style="hex"),
    dims=dict(across_flats=drw(13.09, "REAR_D", "F43", 0.2), bore=drw(9.78, "REAR_D", "F50", 0.2)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=hexa(13.09), h=1.51, holes=[[[round(4.92 * cos(15 * i), 3), round(4.92 * sin(15 * i), 3)] for i in range(24)]]
            )
        ],
        base="wall",
        c="drw",
        src="REAR_D+SIDE",
        tol=0.2,
    ),
    material="steel or brass, nickel plated",
    colour="#b4b6b8",
    finish="bright nickel",
    maker_part="681",
    refs=[
        ("REAR_D", "hexagon F43"),
        ("REARPH", "six nuts"),
        ("SREAR", "nuts close up, some with a point up, some with a flat up"),
        (T681, "part name: 3/8 in thread"),
    ],
    build=["Hexagon with a thin bevel.", "Every nut stands at its own angle."],
)
shop("jack_nut", "3088")
RC = [("#e9e9e9", "#f3f3f1"), ("#c4201f", "#d03a30")]


def rca(x, y, c):
    return [
        dict(
            rz=[[4.15, 0], [5.55, 0], [5.55, 0.5], [5.24, 0.9], [4.15, 0.9], [4.15, 0]],
            at=[x, y, 0],
            colour="#c8a85c",
            metal=True,
        ),
        dict(
            rz=[[3.2, -1], [4.15, -1], [4.15, 6.2], [3.9, 6.55], [3.4, 6.55], [3.2, 6.2], [3.2, -1]],
            at=[x, y, 0],
            colour="#c8a85c",
            metal=True,
        ),
        dict(rz=[[1.71, 0], [3.2, 0], [3.2, 5.6], [1.71, 5.6], [1.71, 0]], at=[x, y, 0], colour=c),
    ]


P.part(
    "rca_block",
    "RCA block with four sockets",
    "socket",
    dict(
        w=drw(25.09, "REAR_D", "two sockets 13.99 apart plus one ring", 0.2),
        hgt=drw(25.13, "REAR_D", "two sockets 14.03 apart plus one ring", 0.2),
        protrude=drw(7.36, "TOP+SIDE", "barrels in front of the rear wall", 0.4),
    ),
    look=dict(type="socket", style="rca_red rca_white"),
    dims=dict(
        pitch_x=drw(13.99, "REAR_D", "F213 to F229", 0.1),
        pitch_z=drw(14.03, "REAR_D", "F213 to F205", 0.1),
        ring_dia=R["F213"].w,
        barrel_dia=R["F215"].w,
        insert_dia=R["F216"].w,
        pin_hole_dia=R["F218"].w,
    ),
    profile=dict(
        kind="solids",
        solids=[
            q
            for x, y, c in ((-7, -7.015, "#ecece9"), (7, -7.015, "#ecece9"), (-7, 7.015, "#c22a22"), (7, 7.015, "#c22a22"))
            for q in rca(x, y, c)
        ],
        base="rear wall",
        c="drw",
        src="REAR_D",
        tol=0.3,
    ),
    material="gold-plated barrels, plastic inserts",
    colour="#c8a85c barrels, white upper row, red lower row",
    finish="gold",
    standard="rca_jack_pcb_2x2_switchcraft_pjras2x2s01",
    detail=[
        "Upper row white (L), lower row red (R).",
        "Each ring has three small notches seen from behind.",
        "One black screw in the middle holds the block.",
    ],
    refs=[("REAR_D", "circles"), ("REARPH", "three blocks"), ("SREAR", "three blocks close up")],
    build=["Four sockets on a 14 mm grid: flange ring, barrel, coloured insert, dark hole."],
    unknown=["exact projection of the barrels"],
)
shop("rca_block", "12058")
P.part(
    "ground_post",
    "Phono ground post with knurled nut",
    "socket",
    dict(dia=S["F990"].z1 - S["F990"].z0, protrude=drw(15.24, "SIDE", "F987 to the rear wall", 0.3)),
    look=dict(type="terminal", style="ground"),
    dims=dict(
        knob_dia=drw(11.18, "SIDE", "F990", 0.2),
        hub_dia=drw(9.14, "SIDE", "F991", 0.2),
        knob_z0=drw(9.5, "SIDE", "from the wall", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [4.89, 0],
                    [4.89, 4.68],
                    [4.57, 5.26],
                    [4.57, 8.97],
                    [5.55, 9.56],
                    [5.59, 9.7],
                    [5.59, 14.6],
                    [5.0, 15.24],
                    [0, 15.24],
                ],
                colour="#b9b3a8",
                metal=True,
            )
        ],
        base="rear wall",
        c="drw",
        src="SIDE+TOP",
        tol=0.3,
    ),
    material="nickel-plated brass",
    colour="#b9b3a8",
    finish="bright, knurled rim",
    standard="ground_terminal_knurled_din464_m4",
    refs=[
        ("SIDE", "side outline F987 to F991"),
        ("TOP", "both from above"),
        ("REARPH", "both from behind"),
        ("ZTOP", "both from above, real"),
    ],
    build=["Revolve the outline.", "Fine straight knurl on the wide nut."],
    unknown=["pitch of the knurl"],
)
shop("ground_post", "19208")
P.part(
    "inlet",
    "Mains inlet with rocker switch",
    "socket",
    dict(w=R["F2"].w, hgt=R["F2"].h, protrude=S["F1207"].w + 0),
    look=dict(type="socket", style="iec switch"),
    dims=dict(
        inlet_w=R["F11"].w,
        inlet_h=R["F11"].h,
        inlet_z=R["F11"].z,
        rocker_w=R["F7"].w,
        rocker_h=R["F7"].h,
        rocker_z=R["F7"].z,
        corner_r=R["F2"].r,
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, 0], [0, 1.9], [0.6, 2.54]], w=30.48, d=36.58, r=1.4, colour="#151517"),
            dict(box=[22.26, 14.81, 20], r=3.2, at=[0, 7.86, -12], cut=True),
            dict(box=[25.8, 13.05, 3], at=[0, -9.2, 0.8], cut=True),
            dict(box=[24.15, 11.41, 1.6], bevel=0.5, at=[0, -9.2, 0.4], colour="#222326"),
            dict(box=[22.2, 14.7, 0.5], at=[0, 7.86, -11.8], colour="#0b0b0c"),
        ]
        + [
            dict(box=[1.19, 3.5, 10], at=[x, y, -11.3], colour="#c9cbcd", metal=True)
            for x, y in ((-6.45, 9.42), (6.45, 9.42), (0, 5.93))
        ],
        base="rear wall",
        c="drw",
        src="REAR_D",
        tol=0.3,
    ),
    material="black plastic, plated pins",
    colour="#151517",
    finish="satin",
    standard="iec_c14_snap_in",
    refs=[("REAR_D", "frame, inlet, rocker"), ("REARPH", "the whole block"), ("SREAR", "close up")],
    build=["Frame in front of the wall.", "Rocker above with 0 and I in relief.", "C14 mouth below with three flat pins."],
    unknown=["tilt of the rocker"],
)
shop("inlet", "19071")
P.part(
    "usb_b",
    "USB type B socket, orange insert",
    "socket",
    dict(w=R["F282"].w, hgt=R["F282"].h, recess=est(0.3, "the shell ends level with the wall", 0.5)),
    look=dict(type="socket", style="usb_b orange"),
    dims=dict(
        opening_w=R["F183"].w,
        opening_h=R["F183"].h,
        mouth_w=R["F283"].w,
        mouth_h=R["F283"].h,
        tongue_w=R["F284"].w,
        tongue_h=R["F284"].h,
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[11.43, 10.05, 9], at=[0, 0, -9.2], colour="#a9abae", metal=True),
            dict(box=[8.71, 7.59, 9], r=1.6, at=[0, 0, -8.7], cut=True),
            dict(box=[8.6, 7.5, 0.5], at=[0, 0, -8.6], colour="#c2560f"),
            dict(box=[4.88, 2.9, 7.5], at=[0, 0.4, -8.5], colour="#e2701a"),
        ],
        base="rear wall",
        c="drw",
        src="REAR_D",
        tol=0.2,
    ),
    material="steel shell, orange plastic",
    colour="#a9abae shell, #e2701a insert",
    finish="plated",
    refs=[("REAR_D", "opening, shell, mouth, tongue"), ("REARPH", "both ports"), ("SREAR", "both ports close up")],
    build=["Dark opening 12.7 x 11.2 mm.", "Shell and orange insert with its tongue."],
    unknown=["depth"],
)
shop("usb_b", "17448-R")
P.part(
    "usb_led",
    "USB lamp, round light pipe",
    "led",
    dict(dia=R["F186"].w, protrude=photo(0.8, "REARPH", "dome in front of the wall", 0.4)),
    look=dict(type="led"),
    profile=dict(
        kind="revolve",
        rz=[[0, 0], [1.78, 0], [1.78, 0.2], [1.3, 0.6], [0, 0.8]],
        base="rear wall",
        c="drw",
        src="REAR_D",
        tol=0.3,
    ),
    light=dict(colour="not seen lit", off="clear, greyish"),
    material="clear plastic",
    colour="#c9ccd2",
    finish="gloss",
    refs=[("REAR_D", "circle beside each USB port"), ("REARPH", "both, unlit"), ("SREAR", "both, unlit")],
    build=["Small clear dome."],
    unknown=["colour when lit"],
)
P.part(
    "slide_switch",
    "Slide switch, white handle in a black slot",
    "switch",
    dict(
        w=R["F254"].w,
        hgt=R["F254"].h,
        d=R["F254"].h,
        h=drw(1.94, "TOP", "handle in front of the wall", 0.2),
        protrude=drw(1.94, "TOP", "handle in front of the wall", 0.2),
    ),
    look=dict(type="switch", style="slide"),
    dims=dict(
        slot_w=R["F254"].w,
        slot_h=R["F254"].h,
        handle_w=R["F255"].w,
        handle_h=R["F255"].h,
        travel=drw(2.0, "REAR_D", "slot length less the handle and play", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[5.08, 2.54, 0.12], at=[0, 0, 0], colour="#050505"),
            dict(box=[2.22, 1.94, 1.94], bevel=0.15, at=[1.02, 0, 0], colour="#eceef0"),
        ],
        base="wall",
        c="drw",
        src="REAR_D+TOP",
        tol=0.2,
    ),
    material="plastic",
    colour="#eceef0 handle, #050505 slot",
    finish="satin",
    refs=[("REAR_D", "slot and handle"), ("REARPH", "five on the rear"), ("FRONT", "three on the front"), (T20192, "part name")],
    build=["Dark slot.", "White handle at one end."],
)
P.part(
    "screw_wall",
    "Black pan head screw of the rear and front wall",
    "screw",
    dict(dia=R["F87"].w, h=est(1.9, "usual head height for this head width", 0.4)),
    dims=dict(cross_span=R["F88"].w),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [2.54, 0], [2.54, 0.7], [2.1, 1.45], [1.2, 1.85], [0, 1.9]]),
            dict(box=[2.53, 0.6, 1.2], at=[0, 0, 1.0], cut=True),
            dict(box=[0.6, 2.53, 1.2], at=[0, 0, 1.0], cut=True),
        ],
        base="wall",
        c="drw",
        src="REAR_D",
        tol=0.2,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#1b1b1d",
    finish="black",
    refs=[("REAR_D", "eleven on the rear"), ("REARPH", "eleven on the rear"), ("FRONT", "two on the front")],
    build=["Low dome with a cross."],
    standard="screw_pan_phillips_iso7045",
)
P.part(
    "phones_big",
    "1/4 in headphone jack",
    "socket",
    dict(dia=S["F1201"].z1 - S["F1201"].z0, protrude=drw(6.86, "SIDE", "F1201 to the front wall", 0.3)),
    look=dict(type="socket", style="jack_6_35"),
    dims=dict(hole_dia=est(6.6, "standard 1/4 in hole", 0.3)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[[3.3, -9], [4.89, -9], [4.89, 6.4], [4.5, 6.86], [3.76, 6.86], [3.3, 6.3], [3.3, -9]],
                colour="#b4b6b8",
                metal=True,
            ),
            dict(cyl=[6.4, 0.5], at=[0, 0, -8.8], colour="#050505"),
        ],
        base="front wall",
        c="drw",
        src="SIDE",
        tol=0.3,
    ),
    material="metal nose",
    colour="#b4b6b8",
    finish="bright nickel",
    standard="jack_6_35_enclosed_switchcraft_hidjax",
    refs=[("SIDE", "F1201"), ("FRONT", "straight on"), ("SANGLE", "from above")],
    build=["Threaded nose with a 6.6 mm bore.", "Hex nut round it."],
    unknown=["inside of the bore"],
)
shop("phones_big", "7473")
P.part(
    "phones_small",
    "3.5 mm headphone jack with ring nut",
    "socket",
    dict(dia=T["F471"].w, protrude=T["F471"].h),
    look=dict(type="socket", style="jack_3_5"),
    dims=dict(hole_dia=est(3.6, "standard 3.5 mm hole", 0.2)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[1.8, -6], [2.54, -6], [2.54, 2.2], [2.2, 2.54], [1.8, 2.54], [1.8, -6]], colour="#b4b6b8", metal=True),
            dict(cyl=[3.6, 0.4], at=[0, 0, -5.8], colour="#050505"),
        ],
        base="front wall",
        c="drw",
        src="TOP",
        tol=0.3,
    ),
    material="metal nose",
    colour="#b4b6b8",
    finish="bright nickel",
    maker_part="16924",
    refs=[("TOP", "F471 from above"), ("FRONT", "straight on"), (T16924, "part name")],
    build=["Short round nose with a 3.6 mm hole."],
    unknown=["whether the nut is round or notched"],
)

# ---- 6. places ------------------------------------------------------------------------------------------------------------------
P.place(
    "chassis", "case", float(W) / 2, drw(YC, "SIDE", "middle of the chassis; the top stands 0.51 over the rear wall", 0.15), FOOT
)
P.place(
    "front_panel",
    "front_plate",
    float(W) / 2,
    drw(float(D) - 0.457, "SIDE", "its face is the front edge", 0.2),
    FOOT + 1.22,
    parent="case",
)
P.place("top_cover", "top_steel", T["F514"].x, T["F514"].y, ZTOP, parent="case")
for a, b, z in (
    ("decor_upper", "plate_upper", ZDECOR),
    ("decor_lower", "plate_lower", ZDECOR),
    ("overlay_upper", "film_upper", ZDECOR + STEEL2),
    ("overlay_lower", "film_lower", ZDECOR + STEEL2),
):
    P.place(a, b, CX, drw(CY, "TOP", "middle of the whole top: the outline counts from there", 0.1), z, parent="top_steel")
for i, x in enumerate(
    (photo(15.4, "SREAR+REARPH", "left foot from behind", 0.8), photo(251.3, "SREAR+REARPH", "right foot from behind", 0.8))
):
    for j, f in enumerate(("F2190", "F2189")):
        P.place("foot", f"foot_{i}{j}", x, S[f].x, 0, parent="case")
for i, f in enumerate(sorted(SCREWS, key=lambda f: (f["y"], f["x"]))):
    P.place("screw_top", f"screw_top_{i + 1}", T[f["id"]].x, T[f["id"]].y, H - 1.75, parent="top_steel", face="top")
Z0 = dict(z_base=round(float(H), 2))
G, O, B_, RD, AM = "#33d047", "#ff9a2e", "#1c53ff", "#ff4a4a", "#ffd9a0"


def K(part, f, id, sec, name, light, **kw):
    P.put(part, id, T[f], sec, name, light=light, **kw)


for s, x, a, b, c in (
    ("deck_left", 19.05, ("F1153", "F1169", "F1171", "F1173", "F1175", "F1177", "F1179"), G, 1),
    ("deck_right", 247.65, ("F1168", "F1170", "F1172", "F1174", "F1176", "F1178", "F1180"), G, 2),
):
    K("key_small", a[0], f"{s}.sp6_assign", s, f"SP-6 ASSIGN, deck {c}", G if c == 1 else O, label="SP-6 ASSIGN")
    K("key_small", a[1], f"{s}.back", s, f"BACK, deck {c}", G, label="BACK")
    K("key_small", a[2], f"{s}.loops", s, f"LOOPS, AUTO or MANUAL, deck {c}", G, label="LOOPS")
    K("key_small", a[3], f"{s}.loop_in", s, f"LOOP / IN, shift SYNC, deck {c}", G, label="IN")
    K("key_small", a[4], f"{s}.roll_out", s, f"ROLL / OUT, shift SYNC OFF, deck {c}", G, label="OUT")
    K("key_small", a[5], f"{s}.save_loop", s, f"SAVE / LOOP, shift SLIP, deck {c}", G, label="LOOP")
    K("key_small", a[6], f"{s}.shift", s, f"SHIFT, deck {c}", RD, label="SHIFT")
P.put("encoder", "deck_left.scroll", T["F3214"], "deck_left", "SCROLL, push LOAD, deck 1", label="SCROLL")
P.put("encoder", "deck_left.select", T["F3220"], "deck_left", "BEATS / SELECT, deck 1", label="SELECT")
P.put("encoder", "deck_right.scroll", T["F3232"], "deck_right", "SCROLL, push LOAD, deck 2", label="SCROLL")
P.put("encoder", "deck_right.select", T["F3238"], "deck_right", "BEATS / SELECT, deck 2", label="SELECT")
K("key_small", "F1154", "mic.on", "mic", "MIC ON, shift BYPASS", G, label="ON")
K("key_small", "F1167", "mic.over", "mic", "MIC OVER, shift CLEAN FEED", O, label="OVER")
K("key_small", "F1155", "mic.flexfx", "mic", "MIC to FlexFX", B_, label="FLEXFX")


def N(part, f, id, sec, name, label):
    P.put(part, id, T[f], sec, name, label=label, rot_deg=0)


N("knob_level", "F3406", "mic.level", "mic", "MIC LEVEL", "LEVEL")
N("knob_eq", "F3244", "mic.high", "mic", "MIC HIGH", "HIGH")
N("knob_eq", "F3352", "mic.low", "mic", "MIC LOW", "LOW")
for n, src_, lev, pan, hi, mid, lo, fil, fx in (
    (1, "F3204", "F3397", "F3253", "F3271", "F3280", "F3289", "F3451", "F1156"),
    (2, "F3212", "F3388", "F3262", "F3298", "F3307", "F3343", "F3424", "F1157"),
):
    P.put("knob_source", f"deck{n}.source", T[src_], f"deck{n}", f"SOURCE, deck {n}", label="SOURCE", rot_deg=0)
    N("knob_level", lev, f"deck{n}.level", f"deck{n}", f"LEVEL, deck {n}", "LEVEL")
    N("knob_eq", pan, f"deck{n}.pan", f"deck{n}", f"PAN, deck {n}", "PAN")
    N("knob_eq", hi, f"deck{n}.high", f"deck{n}", f"HIGH, deck {n}", "HIGH")
    N("knob_eq", mid, f"deck{n}.mid", f"deck{n}", f"MID, deck {n}", "MID")
    N("knob_eq", lo, f"deck{n}.low", f"deck{n}", f"LOW, deck {n}", "LOW")
    N("knob_filter", fil, f"deck{n}.filter", f"deck{n}", f"FILTER, deck {n}", "FILTER")
    K("key_small", fx, f"deck{n}.flexfx", f"deck{n}", f"Deck {n} to FlexFX", B_, label="FLEXFX")
N("knob_level", "F3379", "mix.main", "mix", "MAIN level", "MAIN")
N("knob_eq", "F3316", "mix.session_out", "mix", "SESSION OUT level", "SESSION OUT")
N("knob_eq", "F3325", "mix.session_in", "mix", "SESSION IN level", "SESSION IN")
N("knob_level", "F3370", "mix.booth", "mix", "BOOTH level", "BOOTH")
for f, id, name, l, c in (
    ("F1158", "usb_insert", "USB INSERT", "INSERT", RD),
    ("F1159", "filter", "FILTER effect", "FILTER", B_),
    ("F1160", "flanger", "FLANGER effect", "FLANGER", B_),
    ("F1161", "phaser", "PHASER effect", "PHASER", B_),
    ("F1162", "echo", "ECHO effect", "ECHO", B_),
    ("F1163", "robot", "ROBOT effect", "ROBOT", B_),
    ("F1164", "reverb", "REVERB effect", "REVERB", B_),
    ("F1166", "ext_insert", "EXT. INSERT", "EXT. INSERT", RD),
    ("F1165", "cue", "FlexFX CUE", "CUE", O),
):
    K("key_small", f, f"fx.{id}", "fx", name, c, label=l)
K("key_square", "F1263", "fx.tap", "fx", "TAP, shift START / STOP", O, label="TAP")
K("key_square", "F1275", "fx.on", "fx", "FlexFX ON", G, label="ON")
P.put("encoder", "fx.time", T["F3226"], "fx", "TIME, shift BPM", label="TIME")
P.put("joystick", "fx.beat", T["F3195"], "fx", "BEAT joystick, shift NUDGE", label="BEAT")
N("knob_filter", "F3433", "fx.depth", "fx", "DEPTH", "DEPTH")
P.put(
    "display_bezel",
    "fx.display",
    T["F1276"],
    "fx",
    "FlexFX display",
    screen=dict(x=133.35, y=145.66, w=36.83, d=19.55),
    accent="#b6e61d",
)
for i, f in enumerate("F1264 F1265 F1266 F1267 F1268 F1269 F1270 F1271 F1272 F1273 F1274".split()):
    up_, dn = "1 2 3 4 5 CUES 1 2 3 4 5".split()[i], "A B 1 2 3 SAMPLES 4 5 6 C D".split()[i]
    K(
        "key_square",
        f,
        f"cues.key_{i + 1}",
        "cues",
        f"cue {up_} / sample {dn}" if i != 5 else "CUES / SAMPLES switch",
        O if i == 5 else G,
        label=up_,
        sublabel=dn,
    )
K("key_small", "F553", "faders.cue_1", "faders", "Headphone CUE, deck 1", AM, label="CUE", sublabel="DECK 1")
K("key_small", "F554", "faders.cue_aux", "faders", "Headphone CUE, USB AUX", AM, label="CUE", sublabel="USB AUX")
K("key_small", "F555", "faders.cue_2", "faders", "Headphone CUE, deck 2", AM, label="CUE", sublabel="DECK 2")
N("knob_level", "F3415", "aux.level", "aux", "USB AUX LEVEL", "LEVEL")
N("knob_filter", "F3442", "aux.filter", "aux", "USB AUX FILTER", "FILTER")
K("key_small", "F1181", "aux.flexfx", "aux", "USB AUX to FlexFX", B_, label="FLEXFX")
N("knob_level", "F3361", "phones.level", "phones", "PHONES LEVEL", "LEVEL")
N("knob_eq", "F3334", "phones.pan", "phones", "PHONES PAN, CUE to MAIN", "PAN")
K("key_small", "F1182", "phones.split_cue", "phones", "SPLIT CUE", O, label="SPLIT CUE")
LED = lambda x: dict(count=8, pitch=5.08, y0=34.8, columns=[x], dia=round(float(T["F2967"].w), 2), shape="round")
for id, x, name in (
    ("mic.meter", 65.28, "MIC meter"),
    ("deck1.meter", 101.6, "Deck 1 meter"),
    ("deck2.meter", 164.87, "Deck 2 meter"),
    ("mix.meter_left", 197.25, "Main meter, left"),
    ("mix.meter_right", 202.59, "Main meter, right"),
):
    P.put(
        "meter_pipe",
        id,
        (drw(x, "TOP", "column of holes", 0.1), drw(52.58, "TOP", "middle of the column", 0.1)),
        id.split(".")[0],
        name,
        leds=LED(x),
    )
FAD = dict(
    fad1=photo(252.0, "SANGLE", "where it stands on the angled photo", 2),
    fad2=photo(252.0, "SANGLE", "where it stands on the angled photo", 2),
    x=photo(143.0, "SANGLE", "where it stands on the angled photo", 2),
)
SL = lambda f: dict(x=T[f].x, y0=T[f].y0, y1=T[f].y1, w=T[f].w)
P.put("fader_cap", "faders.deck_1", (T["F563"].x, FAD["fad1"]), "faders", "Channel fader, deck 1", slot=SL("F563"))
P.put("fader_cap", "faders.deck_2", (T["F564"].x, FAD["fad2"]), "faders", "Channel fader, deck 2", slot=SL("F564"))
P.put(
    "fader_cap",
    "faders.crossfader",
    (FAD["x"], T["F562"].y),
    "faders",
    "Crossfader",
    slot=dict(y=T["F562"].y, x0=T["F562"].x0, x1=T["F562"].x1, w=T["F562"].h),
    orientation="horizontal",
    type="crossfader",
)
P.place("fader_lever", "lever_1", T["F563"].x, FAD["fad1"], H - 7, parent="plate_lower")
P.place("fader_lever", "lever_2", T["F564"].x, FAD["fad2"], H - 7, parent="plate_lower")
P.place("fader_lever", "lever_x", FAD["x"], T["F562"].y, H - 7, rot=90, parent="plate_lower")
RY = dict(face="rear", face_y=round(FY, 2))
P.put("inlet", "rear.mains", R["F2"], "rear", "Mains inlet and power switch", **RY)
P.put("xlr_male", "rear.main_right", R["F155"], "rear", "MAIN OUT RIGHT", label="RIGHT", **RY)
P.put("xlr_male", "rear.main_left", R["F169"], "rear", "MAIN OUT LEFT", label="LEFT", **RY)
for f, g, id, name, l in (
    ("F28", "F23", "booth_right", "BOOTH OUT RIGHT", "RIGHT"),
    ("F38", "F33", "booth_left", "BOOTH OUT LEFT", "LEFT"),
    ("F48", "F43", "return_right", "FLEXFX LOOP RETURN RIGHT", "RIGHT"),
    ("F58", "F53", "return_left", "FLEXFX LOOP RETURN LEFT", "LEFT"),
    ("F68", "F63", "send_right", "FLEXFX LOOP SEND RIGHT", "RIGHT"),
    ("F78", "F73", "send_left", "FLEXFX LOOP SEND LEFT", "LEFT"),
):
    P.put("jack_rear", f"rear.{id}", R[f], "rear", name, label=l, **RY)
    P.place("jack_nut", f"nut_{id}", R[g].x, BACK, R[g].z, face="rear", rot=0 if "booth" in id else 30, parent="case")
mid = lambda a, b: (R[a].x + R[b].x) / 2
mz = lambda a, b: (R[a].z + R[b].z) / 2
for id, a, b, c, d_, name in (
    ("session", "F113", "F97", "F113", "F105", "SESSION OUT and IN, L over R"),
    ("inputs_3_4", "F213", "F229", "F213", "F205", "ANALOG INPUTS 4 and 3, L over R"),
    ("inputs_1_2", "F131", "F147", "F131", "F123", "ANALOG INPUTS 2 and 1, L over R"),
):
    P.put("rca_block", f"rear.{id}", (mid(a, b), mz(c, d_)), "rear", name, **RY)
P.put("ground_post", "rear.ground_1", R["F154"], "rear", "PHONO GROUND", **RY)
P.put("ground_post", "rear.ground_2", R["F237"], "rear", "PHONO GROUND", **RY)
for f, id, name, l, pos in (
    ("F246", "select_4", "INPUT SELECT 4", "PH - CD", 1),
    ("F238", "select_3", "INPUT SELECT 3", "PH - CD", 1),
    ("F195", "select_2", "INPUT SELECT 2", "PH - CD", 1),
    ("F187", "select_1", "INPUT SELECT 1", "PH - CD", 1),
    ("F254", "mic_line", "MIC or LINE level", "MIC - LINE", 0),
):
    P.put("slide_switch", f"rear.{id}", R[f], "rear", name, label=l, position=pos, rot_deg=0, **RY)
P.put("usb_b", "rear.usb_b", R["F183"], "rear", "USB B", label="USB B", **RY)
P.put("usb_b", "rear.usb_a", R["F184"], "rear", "USB A", label="USB A", **RY)
P.put("usb_led", "rear.led_usb_b", R["F186"], "rear", "USB B lamp", **RY)
P.put("usb_led", "rear.led_usb_a", R["F185"], "rear", "USB A lamp", **RY)
P.put("combo", "rear.mic", R["F1"], "rear", "MIC INPUT", label="MIC INPUT", **RY)
for i, f in enumerate("F165 F167 F179 F181 F87 F83 F203 F121 F85 F262 F264".split()):
    P.place("screw_wall", f"screw_rear_{i + 1}", R[f].x, BACK, R[f].z, face="rear", rot=45, parent="case")
FYF = dict(face="front", face_y=round(float(D), 2))
ZK, ZJ = S["F290"].z, S["F1201"].z
FRX = lambda f, dx=2.3: photo(
    round(float(T[f].x) + dx, 2),
    "FRONTPH+TEASER",
    "the plan drawing puts all front parts 2.3 mm too far left; two solved photos agree",
    0.3,
)
FX = {k: (FRX(f), ZK) for k, f in (("contour_1", "F475"), ("contour_x", "F489"), ("contour_2", "F503"))}
for k, n, l in (
    ("contour_1", "CONTOUR, deck 1", "DECK 1"),
    ("contour_x", "CONTOUR, crossfader", "CROSSFADER"),
    ("contour_2", "CONTOUR, deck 2", "DECK 2"),
):
    P.put("knob_eq", f"front.{k}", FX[k], "front", n, label=l, rot_deg=0, protrude=17.04, **FYF)
ZSW = photo(20.5, "FRONT", "slide handles on the front picture", 0.6)
for k, f, n in (
    ("reverse_1", "F460", "REVERSE, deck 1"),
    ("reverse_x", "F463", "REVERSE, crossfader"),
    ("reverse_2", "F466", "REVERSE, deck 2"),
):
    P.put("slide_switch", f"front.{k}", (T[f].x + 1.02, ZSW), "front", n, label="REVERSE", position=0, rot_deg=180, **FYF)
P.put(
    "phones_small",
    "front.phones_3_5",
    (T["F471"].x, photo(23.5, "FRONT", "small jack on the front picture", 0.6)),
    "front",
    "HEADPHONES 3.5 mm",
    **FYF,
)
P.put("phones_big", "front.phones_1_4", (T["F469"].x, ZJ), "front", "HEADPHONES 1/4 in", **FYF)
P.place("jack_nut", "nut_phones", T["F470"].x, D, ZJ, face="front", rot=15, parent="front_plate")
for i, x in enumerate((38.6, 197.5)):
    P.place(
        "screw_wall",
        f"screw_front_{i + 1}",
        photo(x, "FRONT", "black screw on the front picture", 0.7),
        D,
        photo(23.4, "FRONT", "black screw on the front picture", 0.7),
        face="front",
        rot=45,
        parent="front_plate",
    )

# ---- 7. printing ------------------------------------------------------------------------------------------------------------------
INK = 0.02  # the ink lies on the film: mm above the top face


def say(face, w, color, src, **kw):
    P.print(
        "printed_text",
        [w["x0"], w["y0"], w["x1"], w["y1"]],
        src,
        face=face,
        text=w["text"],
        size_mm=round(w["y1"] - w["y0"], 2),
        color=color,
        **kw,
    )


SOFT = {"#ffffff": "#f2f2f2", "#9fa1a4": "#9a9c9f", "#00ac5b": "#20b25a", "#f68b1e": "#f07c22"}
BLUE = "#1a66d4"
FIELDS = [("F789", 1.34), ("F790", 1.34), ("F785", 2.56), ("F788", 2.56), ("F786", 2.56), ("F787", 2.56)]
for f, q in FIELDS:
    P.print("printed_fill", T[f].rect, "TOP", color="#1c1c1e", corner_r=q, level=0.01, note="black field on the grey film")
P.print(
    "printed_fill",
    [T["F791"].x0, T["F791"].y0, 38.6, T["F791"].y1],
    "TOP",
    color="#1c1c1e",
    corner_r=2.5,
    level=0.01,
    outline=[[round(float(a), 2), round(float(b), 2)] for a, b in simplify(T["F791"].pts, 0.1)],
    note="AUX field; its true outline follows the seam",
)
P.print(
    "printed_fill",
    [228.1, T["F792"].y0, T["F792"].x1, T["F792"].y1],
    "TOP",
    color="#1c1c1e",
    corner_r=2.5,
    level=0.01,
    outline=[[round(float(a), 2), round(float(b), 2)] for a, b in simplify(T["F792"].pts, 0.1)],
    note="PHONES field; its true outline follows the seam",
)
for f in ("F1096", "F1097", "F1098"):
    P.print(
        "printed_fill",
        T[f].rect,
        "TOP",
        color=BLUE,
        corner_r=0.3,
        level=0.015,
        note="blue bar; its two rear corners are round, 2.6 mm",
    )
for f in ("F1092", "F1093", "F1094", "F1095"):
    P.print("printed_frame", T[f].rect, "TOP", color=BLUE, line_mm=0.53, corner_r=2.56, level=INK)
for i in range(10):
    x = 56.77 + 17.016 * i
    P.print(
        "printed_line",
        [round(x - 0.15, 2), 168.4, round(x + 0.15, 2), 173.48],
        "TOPPH",
        color="#1b1d24",
        points=[[round(x, 2), 168.5], [round(x, 2), 173.4]],
        line_mm=0.3,
        level=INK,
        note="dark line between two cue numbers",
    )
for f in T.F.values():
    if (
        f["how"] == "s"
        and f["kind"] in ("line", "open")
        and f["stroke"] in SOFT
        and 0 < f["x"] < 266
        and 0 < f["y"] < 361
        and max(f["w"], f["h"]) > 1.2
    ):
        x0, x1, y0, y1 = f["x0"], f["x1"], f["y0"], f["y1"]
        c = SOFT[f["stroke"]]
        if f["line"] and 0.32 < f["line"] < 0.36 and max(f["w"], f["h"]) > 20:  # fader scale: the slot cuts every line in two
            for a, b in (((x0, x0 + 8.6), (x1 - 8.6, x1)) if f["w"] > 5 else ((y0, y0 + 10.6), (y1 - 10.6, y1))):
                P.print(
                    "printed_line",
                    [round(a, 2), y0, round(b, 2), y1] if f["w"] > 5 else [x0, round(a, 2), x1, round(b, 2)],
                    "TOP",
                    color=c,
                    points=[[round(a, 2), y0], [round(b, 2), y0]] if f["w"] > 5 else [[x0, round(a, 2)], [x0, round(b, 2)]],
                    line_mm=f["line"],
                    level=INK,
                    note="fader scale",
                )
        elif f["line"] and f["line"] > 0.7:
            continue  # the white line of the drawn fader caps
        else:
            P.print(
                "printed_line",
                [x0, y0, x1, y1],
                "TOP",
                color=c,
                points=[[round(u, 2), round(v, 2)] for u, v in simplify(f["pts"], 0.05)],
                line_mm=f["line"],
                level=INK,
            )
DOTS = [f for f in T.F.values() if f["kind"] == "circle" and f["fill"] == "#9fa1a4" and f["w"] < 1]
KN = [f for f in T.F.values() if f["how"] == "clip" and f["kind"] == "circle" and 14.6 < f["w"] < 15.1]
near = collections_dots = {}
for q in DOTS:
    k = min(KN, key=lambda n: (n["x"] - q["x"]) ** 2 + (n["y"] - q["y"]) ** 2)
    near.setdefault(k["id"], []).append([round(q["x"], 2), round(q["y"], 2)])
for k, pts in near.items():
    P.print(
        "printed_dots",
        [min(p[0] for p in pts) - 0.4, min(p[1] for p in pts) - 0.4, max(p[0] for p in pts) + 0.4, max(p[1] for p in pts) + 0.4],
        "TOP",
        color="#9a9c9f",
        points=pts,
        dot_mm=round(DOTS[0]["w"], 2),
        level=INK,
        note="knob scale",
    )
for f in T.F.values():
    if f["how"] == "f" and f["kind"] == "shape" and f["fill"] in ("#9fa1a4", "#ffffff") and 0 < f["y"] < 300:
        if abs(f["w"] - 1.76) < 0.03:
            P.print(
                "printed_text",
                [f["x0"], f["y0"], f["x1"], f["y1"]],
                "TOP",
                text="\u25b2",
                size_mm=f["h"],
                color=SOFT[f["fill"]],
                level=INK,
                note="head of the small shift arrow; its stem is a line",
            )
        if abs(f["w"] - 2.75) < 0.03:
            P.print(
                "printed_text",
                [f["x0"], f["y0"], f["x1"], f["y1"]],
                "TOP",
                text="\u25b6",
                size_mm=f["h"],
                color=SOFT[f["fill"]],
                level=INK,
                note="play triangle before a sample number",
            )


def usb(x, y, color, face="top", src="TOP", s=1.0, flip=1):
    """the USB fork: a dot, a line with an arrow head, a branch up to a small dot, a branch down to a small square; 6.35 x 2.95 mm"""
    q = lambda u, v: [round(x + u * s, 2), round(y + v * s * flip, 2)]
    kw = dict(level=INK) if face == "top" else {}
    r = [
        min(q(-3.18, -1.48)[0], q(3.18, 0)[0]),
        min(q(0, -1.48)[1], q(0, 1.48)[1]),
        max(q(-3.18, 0)[0], q(3.18, 0)[0]),
        max(q(0, -1.48)[1], q(0, 1.48)[1]),
    ]
    for pts in ([[-2.7, 0], [2.4, 0]], [[-1.2, 0], [-0.6, -1.0], [0.3, -1.0]], [[-0.6, 0], [0, 1.0], [0.9, 1.0]]):
        P.print(
            "printed_line",
            r,
            src,
            face=face,
            color=color,
            points=[q(*p) for p in pts],
            line_mm=round(0.3 * s, 2),
            note="USB sign",
            **kw,
        )
    P.print(
        "printed_dots", r, src, face=face, color=color, points=[q(-2.65, 0)], dot_mm=round(1.05 * s, 2), note="USB sign", **kw
    )
    P.print(
        "printed_dots",
        r,
        src,
        face=face,
        color=color,
        points=[q(0.55, -1.0), q(1.2, 1.0)],
        dot_mm=round(0.85 * s, 2),
        note="USB sign; the lower one is a square",
        **kw,
    )
    P.print(
        "printed_text",
        [
            q(2.2, 0)[0],
            q(0, -0.55)[1] if flip > 0 else q(0, 0.55)[1],
            q(3.18, 0)[0],
            q(0, 0.55)[1] if flip > 0 else q(0, -0.55)[1],
        ],
        src,
        face=face,
        color=color,
        text="\u25b6",
        size_mm=round(1.1 * s, 2),
        note="USB sign, arrow head",
        **kw,
    )


for f, c in (
    ("F1111", "#20b25a"),
    ("F1112", "#20b25a"),
    ("F1099", "#f07c22"),
    ("F1100", "#f07c22"),
    ("F1123", "#f2f2f2"),
    ("F1124", "#f2f2f2"),
):
    usb(float(T[f].x), float(T[f].y), c)
RAYS = T["F981"]
P.print(
    "printed_lines",
    RAYS.rect,
    "TOP",
    color="#9a9c9f",
    points=None,
    level=INK,
    note="eight thin rays round the BEAT joystick, from radius 5.1 to 7.0, wider at the inner end",
    centre=[RAYS.x, RAYS.y],
)
for i in range(8):
    a = 45 * i
    P.print(
        "printed_line",
        RAYS.rect,
        "TOP",
        color="#9a9c9f",
        points=[
            [round(74.92 + 5.0 * sin(a), 2), round(147.32 - 5.0 * cos(a), 2)],
            [round(74.92 + 6.98 * sin(a), 2), round(147.32 - 6.98 * cos(a), 2)],
        ],
        line_mm=0.45,
        level=INK,
        note="ray round the joystick",
    )
P.prints["top"] = [q for q in P.prints["top"] if not (q["kind"] == "printed_lines" and q.get("points") is None)]
for w in WORDS:
    if w["x0"] < 0 or w["x1"] > 266.7 or w["y0"] < 0 or w["y1"] > 361:
        continue
    say("top", w, SOFT.get(w["color"], w["color"]), "TOP", level=INK)
P.brand([32.28, 326.9, 64.24, 334.5], "TOP", "software partner logo, white")
P.brand([192.96, 326.89, 214.34, 334.51], "TOP", "maker logo, white")
P.print(
    "printed_text",
    [218.13, 328.15, 243.91, 333.25],
    "TOP",
    text="SIXTY-TWO",
    size_mm=5.0,
    color="#f2f2f2",
    level=INK,
    note="model name",
)
RW = json.load(open(f"{P.raw}/work/rear-words.json"))
RW2 = [w for w in json.load(open(f"{P.raw}/work/rear250-words.json")) if w["text"] in ("L", "R")]
for w in RW:
    if 0 < w["x0"] < 266:
        say(
            "rear",
            dict(
                w,
                text=(
                    " ".join(w["text"].replace("-", " - ").split())
                    if w["text"].startswith(("PH", "MIC"))
                    else " ".join(w["text"].split())
                ),
            ),
            "#eceff0",
            "REAR_L",
        )
for w in RW2:
    say("rear", w, "#eceff0", "REAR_D")

# front wall: ink boxes read on the solved front photo (0.07 mm per mark on the top, 0.2 px per mm), x set to the true knob pitch of 50.8 mm
FX_ = lambda x: round(129.1 + (x - 129.0) * 1.006, 2)


def fsay(text, x0, z0, x1, z1, **kw):
    P.print(
        "printed_text",
        [FX_(x0), z0, FX_(x1), z1],
        "FRONTPH",
        face="front",
        text=text,
        size_mm=round(z1 - z0, 2),
        color="#eceff0",
        **kw,
    )


def fmid(text, x, z0, z1, w, **kw):
    P.print(
        "printed_text",
        [round(x - w / 2, 2), z0, round(x + w / 2, 2), z1],
        "FRONTPH+FRONTLATE",
        face="front",
        text=text,
        size_mm=round(z1 - z0, 2),
        color="#eceff0",
        **kw,
    )


KX = [round(float(q[0]), 2) for q in (FX["contour_1"], FX["contour_x"], FX["contour_2"])]
fsay("CONTOUR CONTROLS", 116.2, 44.78, 141.9, 47.68)
fmid("DECK 1", KX[0], 39.36, 42.3, 9.85, note="early edition: PGM 1")
fsay("CROSSFADER", 120.85, 39.25, 137.12, 42.12)
fmid("DECK 2", KX[2], 39.18, 42.1, 10.28, note="early edition: PGM 2")
for i, (a, b, c, d, e, g) in enumerate(
    (
        (56.65, 65.8, 19.75, 69.15, 83.0, 17.0),
        (107.2, 116.3, 19.6, 119.65, 133.5, 16.8),
        (157.8, 166.95, 19.5, 170.25, 184.2, 16.7),
    )
):
    fsay("REVERSE", a, c, b, round(c + 2.6, 2))
    fsay("SLOW", d, g, d + 5.7, round(g + 2.45, 2))
    fsay("FAST", e, g, e + 4.8, round(g + 2.45, 2))
    P.print(
        "printed_dots",
        [round(KX[i] - 9.9, 2), 22.4, round(KX[i] + 9.9, 2), 37.5],
        "FRONTPH",
        face="front",
        color="#c9ccce",
        points=[[round(KX[i] + 9.4 * sin(30 * k), 2), round(27.55 + 9.4 * cos(30 * k), 2)] for k in range(-4, 5)],
        dot_mm=0.85,
        note="nine dots, 30 degrees apart",
    )
fsay("HEADPHONES", 213.85, 44.5, 230.75, 47.43)


def bracket(pts, note):
    P.print(
        "printed_line",
        [min(q[0] for q in pts), min(q[1] for q in pts), max(q[0] for q in pts), max(q[1] for q in pts)],
        "FRONTPH",
        face="front",
        color="#b9bcbf",
        points=pts,
        line_mm=0.4,
        note=note,
    )


bow = lambda cx, cz, r, a0, a1: [
    [round(cx + r * cos(a0 + (a1 - a0) * i / 6), 2), round(cz + r * sin(a0 + (a1 - a0) * i / 6), 2)] for i in range(7)
]
bracket(
    [[KX[0], 43.7]] + bow(KX[0] + 2.6, 43.95, 2.6, 180, 90) + [[FX_(114.75), 46.55]], "bracket over the contour knobs, left half"
)
bracket(
    [[FX_(143.2), 46.45]] + bow(KX[2] - 2.6, 43.85, 2.6, 90, 0) + [[KX[2], 43.6]], "bracket over the contour knobs, right half"
)
bracket(
    [[FX_(208.95), 28.55]] + bow(FX_(208.95) + 2.6, 43.65, 2.6, 180, 90) + [[FX_(212.75), 46.25]],
    "bracket over the headphone sockets, left half",
)
bracket(
    [[FX_(231.85), 46.2]]
    + bow(FX_(235.75) - 2.6, 43.6, 2.6, 90, 0)
    + bow(FX_(235.75) - 2.6, 32.2, 2.6, 0, -90)
    + [[FX_(232.95), 29.6]],
    "bracket over the headphone sockets, right half",
)
P.brand([FX_(19.05), 41.58, FX_(48.27), 52.28], "FRONTPH", "maker logo, white, both editions", face="front")

# ---- 8. proof and words ---------------------------------------------------------------------------------------------------------
if os.path.exists(f"{P.raw}/work/flat-data.json"):
    P.flat_file(
        "TOPPH",
        "work/flat-data.json",
        note="the drawn layout laid straight over the data sheet photo; the moved ones are caps and tall knobs",
    )
for k, f in (
    ("SANGLE", "angle"),
    ("TOPPH", "data-top"),
    ("FRONTPH", "front"),
    ("REARPH", "rear"),
    ("ZTOP", "ztop"),
    ("SREAR", "rear-early"),
):
    if os.path.exists(f"{P.raw}/work/cam-{f}.json"):
        P.camera_file(k, f"work/cam-{f}.json")
P.gaps = ["bottom, left, right: not yet searched"]
P.brief = dict(
    summary="Black steel battle mixer, 10.5 inches wide, with a grey-framed black control field, white keys that light in colour, and an empty black fader panel in front.",
    start_from="rane-seventy-two-mkii for the words of the style; every size comes from this packet.",
    new_shapes=[
        "Knob whose coloured core shows as skirt, pointer and top disc under a black ribbed grip",
        "Two decor plates that interlock like a tongue and two legs",
        "Obround source knob",
        "Joystick knob with a waist",
    ],
)
P.play = ["SOURCE: picks USB A, PH/CD 1, PH/CD 2 or USB B for the deck."]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
