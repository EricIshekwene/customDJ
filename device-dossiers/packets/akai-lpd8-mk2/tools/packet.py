"""Akai Professional LPD8 MK2 packet. Run it from the packet folder:
     /home/user/envs/measure/bin/python tools/packet.py            (needs the private raw folder; see sources.json)
x, y and plan sizes: vector top view on page 4 of the maker's guide, set on the outline that the maker's straight top photo shows.
Heights: the maker's straight rear and left end pictures, both cameras and all heights fitted together (the end picture is stretched
upright by 1.088, found in the same fit). Underside: photo of a used unit laid flat. Helpers: tools/helpers/."""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "akai-lpd8-mk2"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
sin, cos = lambda a: math.sin(math.radians(a)), lambda a: math.cos(math.radians(a))
r2 = lambda L: [[round(float(v), 2) for v in q] for q in L]
flip = lambda L: [[-a, b] for a, b in L[::-1]]

# ---- 1. sources ----------------------------------------------------------------------------------------------------------
G = "manual/84054-LPD8MK2UserGuide.pdf"
P.source(
    "G4",
    G,
    page=4,
    title="User guide v1.2 p.4: top view drawing with numbers, and what the controls 1 to 4 do",
    tag="drw",
    tol=0.15,
)
P.source("G5", G, page=5, title="User guide v1.2 p.5: what the keys 5 to 7 do, programs")
P.source("G18", G, page=18, title="User guide v1.2 p.18: technical specifications")
P.source(
    "FAQ",
    url="https://support.akaipro.com/en/support/solutions/articles/69000812405-akai-pro-lpd8-mk2-frequently-asked-questions",
    title="Maker support page: size in inches, differences from the first LPD8, what is in the box",
    kind="page",
)
P.source("MAKER", url="https://www.akaipro.com/lpd8-mk2", title="Maker product page", kind="page")
EN = "energyson_lpd8-mk2"
P.source(
    "TOP",
    "builder_assets_47c5d023e7b3451a86ac03602c65dce8_7e8f18773e7d44a9ab06e00f923a76fa.jpg",
    title="Maker picture, straight-on top view, 2000 px",
    tag="photo",
    tol=0.2,
)
P.source("HERO_L", "gearnews_akai-lpd8-angle.jpg", title="Maker press picture, three-quarter view from the front left, 1540 px")
P.source("HERO_R", EN + "_1c7814.png", title="Maker picture, three-quarter view from the front right, 1200 px")
P.source("REAR", EN + "_911b3a.png", title="Maker picture, straight rear view, 1200 px", tag="photo", tol=0.2)
P.source(
    "END_L",
    EN + "_94422d.png",
    title="Maker picture, straight view of the left end, 1200 px (stretched upright by 1.088)",
    tag="photo",
    tol=0.3,
)
P.source("SCENE", EN + "_613d5e.png", title="Maker scene picture, pads in use, USB plug in the left end")
A_, B_ = "imageflux_IMG_20261128_", "imageflux_IMG_20251223_"
P.source("U_TOP", A_ + "172125.jpg", title="Used unit A switched off, from above, 1280 px", tag="photo", tol=0.3)
P.source("U_FRONT", A_ + "172141.jpg", title="Used unit A, front wall, 1280 px")
P.source("U_REAR", A_ + "172200.jpg", title="Used unit A, rear wall, 1280 px")
P.source("U_RIGHT", A_ + "172152.jpg", title="Used unit A, right end and knobs close up, 1280 px")
P.source("U_LEFT", A_ + "172208.jpg", title="Used unit A, left end, keys and pads close up, 1280 px")
P.source("UNDER", A_ + "172221.jpg", title="Used unit A, underside straight from below, 1280 px", tag="photo", tol=0.5)
P.source("UNDER_B", B_ + "164736.jpg", title="Used unit B, underside and rear wall, 1280 px")
P.source("B_TOP", B_ + "164713.jpg", title="Used unit B switched off, from above, 1280 px", tag="photo", tol=0.3)
P.source("B_KNOBS", B_ + "164719_1.jpg", title="Used unit B, eight knobs close up, 1280 px")
P.source("B_PADS", B_ + "164723.jpg", title="Used unit B, eight pads close up, 1280 px")
P.source("B_KEYS", B_ + "164726.jpg", title="Used unit B, four keys and left end close up, 1280 px")

T4 = lambda v, how, tol=0.15: drw(v, "G4", how, tol)
FIT = "both straight pictures fitted together"
Z = lambda v, how, tol=0.2: photo(v, "REAR+END_L", how + "; " + FIT, tol)
RV = lambda v, how, tol=0.2: photo(v, "REAR", how, tol)
EL = lambda v, how, tol=0.3: photo(v, "END_L", how, tol)
TP = lambda v, how, tol=0.2: photo(v, "TOP", how, tol)
U = lambda v, how="underside laid flat on the outline", tol=0.5: photo(v, "UNDER", how, tol)

# ---- 2. body -------------------------------------------------------------------------------------------------------------
W = pub(306, "G18", "the drawing is scaled to it; the top photo then reads 306.05")
D = TP(
    79.8,
    "end cheeks, 79.85 at the left and 79.6 at the right; the angled pictures give 80.1. Published 81 (3.2 in), the drawing shows 81.2, so the maker's own photos are about 1 mm less deep",
    0.4,
)
FOOT, CH0, CH1 = Z(2.4, "desk to the underside"), Z(2.45, "lower edge of the end cheeks"), Z(23.3, "upper edge of the end cheeks")
H = Z(22.2, "desk to the top face")
f, h, W_, D_ = 2.4, 22.2, 306.0, 79.8
cx, cy = lambda x: round(float(x) - W_ / 2, 3), lambda y: round(float(y) - D_ / 2, 3)
CY0, CY1 = TP(1.18, "rear wall of the cover"), TP(78.68, "front wall of the cover")
KNOB_H = photo(
    10.7, "REAR+HERO_L", "top face to knob top: 10.7 on the rear picture, 10.5 on the cap middles of the front left picture", 0.3
)
FEET = [
    ("rear_right", 289.6, 11.5),
    ("front_right", 289.6, 67.8),
    ("rear_middle", 153.6, 10.6),
    ("front_middle", 153.6, 67.2),
    ("rear_left", 11.7, 11.6),
    ("front_left", 11.7, 67.8),
]
SCREWS = [(298.7, 7.2), (196.4, 7.1), (110.5, 7.1), (24.9, 7.1), (298.7, 72.1), (196.4, 72.2), (110.5, 72.2), (21.0, 72.3)]
P.identity = dict(
    brand="Akai Professional",
    model="LPD8 MK2",
    maker="inMusic Brands",
    category="pad-controller",
    decks=0,
    mixer_channels=0,
    year_released=tp(2022, "HERO_L", "date in the address of the news page that carries the press pictures"),
    status="product page of the maker open in December 2026",
    colours=["black with red ends and red underside"],
    not_to_be_mixed_up_with="the first LPD8 (mini USB, orange pad lights) and the LPD8 Wireless",
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=T4(0.55, "plan corner of the end cheeks"),
    published=dict(
        width_mm=W,
        depth_mm=pub(81, "G18", "3.2 in"),
        height_mm=pub(34, "G18", "printed as 34 mm beside 1.3 in, which is 33.0 mm"),
        weight_kg=pub(0.39, "G18", "0.86 lb"),
    ),
    measured=dict(
        cheek_top_above_desk_mm=CH1,
        cheek_bottom_above_desk_mm=CH0,
        knob_top_above_desk_mm=H + KNOB_H,
        pad_top_above_desk_mm=H + Z(3.75, "pads"),
        cover_rear_wall_y_mm=CY0,
        cover_front_wall_y_mm=CY1,
        cover_bend_radius_mm=T4(2.0, "second line of the drawing, 2.07 inside the wall"),
    ),
    feet=dict(count=6, dia_mm=13.2, centres_mm=[[x, y] for _, x, y in FEET], note="read on the photo from below, +-0.5 mm"),
    engine=dict(
        body_color="#e0261f",
        face_color="#232627",
        top_color="#26292a",
        legend_color="#eef0f0",
        legend_dim_color="#d94b4f",
        top_roughness=0.6,
        top_metalness=0.0,
        cheeks=dict(thickness_mm=3.05, color="#e0261f"),
    ),
)
P.materials = [
    dict(
        part="cover",
        material="sheet metal, powder coated (est: bent edges, small bend radius, open lips below)",
        finish="matt black with a fine grain",
        color="#26292a",
        src="B_KNOBS",
        note="render reads #303435, used unit under bright light #525c5f",
    ),
    dict(
        part="lower case with both ends",
        material="ABS (est)",
        finish="satin red, coloured through, fine grain; smooth floor in the end recess",
        color="#e0261f",
        src="END_L",
        note="render reads #fb2a28, used units #c94547 to #e04b56",
    ),
    dict(
        part="pads",
        material="black rubber on a translucent base (maker: co-molded rubber tops)",
        finish="matt black, soft",
        color="#1f2324",
        src="B_PADS",
    ),
    dict(
        part="light border of pads and keys",
        material="translucent plastic or silicone (est)",
        finish="satin blue-grey when off",
        color="#b4c2cc",
        src="B_KEYS",
    ),
]
P.specs = dict(
    power="over USB, 5 V 0.5 A on the label",
    pads="8, velocity and pressure sensitive, each with its own light in any colour",
    knobs="8 knobs of 270 degrees",
    keys="4",
    programs=4,
    weight_kg=0.39,
    in_the_box="LPD8 mk2, USB cable, software card, user guide, safety and warranty booklet",
)
P.io = [dict(panel="left", what="USB type B", count=1)]
P.check(
    "width of the unit on the top photo, scaled by the printed dots of the drawing",
    photo(306.05, "TOP", "outer edges", 0.2),
    306,
    "G18",
    0.5,
)
P.check("depth of the drawing, scaled by its width", T4(81.2, "end cheeks, lines of the drawing"), 81, "G18", 0.5)
P.check("depth of the unit on the maker's photos", D, 81, "G18", 2.0)
P.check("height, desk to knob top, against 1.3 in", H + KNOB_H, 33.02, "G18", 1.5)
P.check("height, desk to knob top, against 34 mm", H + KNOB_H, 34, "G18", 3.5)

# ---- 3. pieces -----------------------------------------------------------------------------------------------------------
RED, BLACK, FACE, GREY, WHITE = "#e0261f", "#232627", "#26292a", "#b4c2cc", "#eef0f0"


def bodies(id, solids, assumed=(), c="drw", src="G4", tol=0.2, **k):
    P.parts[id]["profile"] = q = dict(kind="solids", c=c, src=src, tol=tol, solids=solids, **k)
    if assumed:
        q["assumed"] = list(assumed)


P.part(
    "lower_case",
    "Lower case: base plate and both end cheeks, one red moulding",
    "chassis",
    dict(w=W, d=D, h=CH1 - CH0),
    dims=dict(
        cheek_w=T4(3.05, "plan; the photos read 2.7 to 3.1"),
        cheek_h=CH1 - CH0,
        cheek_corner_r=EL(3.0, "four round corners seen from the end"),
        cheek_edge_r=T4(0.5, "round outer edges"),
        base_y0=U(3.1, "where the lip of the cover ends"),
        base_y1=U(76.2, "where the lip of the cover ends"),
        base_thickness=est(2.0, "usual wall of a moulded case", 0.7),
        recess_y0=EL(4.3, "outer line of the bevel"),
        recess_y1=EL(75.6, "outer line of the bevel"),
        recess_z0=EL(5.1, "outer line of the bevel"),
        recess_z1=EL(20.7, "outer line of the bevel"),
        recess_bevel=EL(1.8, "width of the bevel"),
        recess_depth=est(1.0, "the bevel looks steeper than wide on both end photos; only its width can be read", 0.5),
        usb_cutout_w=EL(12.5, "opening in the left cheek"),
        usb_cutout_h=EL(11.3, "opening in the left cheek"),
        screw_well_dia=U(5.7, "eight round wells"),
        screw_well_depth=est(5, "the walls of the wells show about their own width", 2),
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour=RED,
    finish="satin, coloured through, fine grain; the floor of the end recess is smooth",
    detail=[
        "The red underside runs into both red end cheeks without a joint.",
        "The cheeks stand 1.1 mm higher than the black cover and about 1.2 mm in front of and behind it.",
        "Each cheek has a long sunk field with a bevel all round. A raised maker name stands in its middle (leave blank).",
        "Only the left cheek has the USB opening.",
        "The underside has no vents: six feet, eight screws and two labels in shallow beds.",
    ],
    refs=[
        ("END_L", "left end straight on"),
        ("UNDER", "underside"),
        ("U_RIGHT", "right end"),
        ("U_LEFT", "left end of a real unit"),
        ("UNDER_B", "corner between base and cheeks"),
        ("G4", "plan of the cheeks"),
    ],
    build=[
        "Two cheeks 3.05 x 79.8 x 20.85 mm, corner radius 3, outer edges rounded 0.5.",
        "Cut the long recess in each outer face: 71.3 x 15.6 mm, bevel 1.8 wide, floor 1 mm deep.",
        "Base plate between them, flush with their lower edge, from y 3.1 to 76.2.",
        "USB opening in the left cheek, eight screw wells, two label beds.",
    ],
    unknown=["wall thickness", "ribs and screw posts inside", "depth of the recess"],
)
C0, C1 = 2.45, 23.3
zc, hh, hd = (C0 + C1) / 2, (C1 - C0) / 2, 39.9
arc = lambda a, b, r, s, e, n=6: [[a + r * cos(s + (e - s) * i / n), b + r * sin(s + (e - s) * i / n)] for i in range(n + 1)]
CHEEK = lambda k=0: r2(
    arc(hd - 3, C0 + 3, 3 - k, -90, 0)
    + arc(hd - 3, C1 - 3, 3 - k, 0, 90)
    + arc(-hd + 3, C1 - 3, 3 - k, 90, 180)
    + arc(-hd + 3, C0 + 3, 3 - k, 180, 270)
)
RC = lambda side: dict(
    inset=[[1.8, 0], [0, 1.0], [0, 3.0]],
    w=71.3,
    d=15.6,
    r=0.3,
    at=[side * (153 - 1.0), cy(39.95), 12.9],
    axis=[side, 0, 0],
    cut=True,
)
bodies(
    "lower_case",
    [
        dict(pts=CHEEK(), d=3.05, turn=90, at=[-151.475, 0, 0], round=0.45),
        dict(pts=CHEEK(), d=3.05, turn=90, at=[151.475, 0, 0], round=0.45),
        dict(box=[300.4, 73.1, 2.0], at=[0, cy(39.65), 2.45]),
        RC(-1),
        RC(1),
        dict(box=[11.3, 12.5, 8], r=0.3, at=[-155, cy(12.55), 12.65], axis=[1, 0, 0], cut=True),
    ]
    + [dict(cyl=[5.7, 3], at=[cx(x), cy(y), 1.5], cut=True) for x, y in SCREWS],
    ["base thickness 2.0", "recess depth 1.0"],
    c="photo",
    src="END_L+UNDER",
    tol=0.4,
    what="heights from the desk, x and y from the middle of the unit: two cheeks, base plate, recesses, USB opening, wells",
)

P.part(
    "cover_walls",
    "Cover, bent sheet: front and rear wall with their lips",
    "chassis",
    dict(w=T4(299.9, "between the end cheeks"), d=CY1 - CY0, h=H - FOOT),
    dims=dict(
        bend_r=T4(2.0, "bend between top face and wall"),
        lip_from_wall=U(1.9, "lip under the unit, wall to its free edge"),
        sheet=est(1.0, "usual sheet for a small case; no cut edge can be measured", 0.3),
        lower_bend_r=est(1.0, "a narrow bright line on the underside photos", 0.4),
    ),
    look=dict(type="chassis"),
    material="sheet metal, powder coated (est)",
    colour=BLACK,
    finish="matt black, fine grain",
    detail=[
        "One bent sheet with top_cover: the line between both pieces must not show.",
        "Both walls stand upright and turn in under the case as narrow lips that hold the red base.",
        "The front wall is blank. The rear wall carries the maker name, the model name and one line of red print near the right end of the unit.",
    ],
    refs=[
        ("REAR", "rear wall straight on"),
        ("U_FRONT", "front wall"),
        ("U_REAR", "rear wall of a real unit"),
        ("UNDER", "lips from below"),
        ("UNDER_B", "lower bend and lip"),
        ("G4", "plan"),
    ],
    build=["Pull the outline in profile.solids along 299.9 mm.", "Join it with top_cover."],
    unknown=["sheet thickness", "how it is fixed"],
)
RW = (
    [[3.1, f], [2.2, f], [1.6, f + 0.15], [1.27, f + 0.5], [1.18, f + 1.0], [1.18, h - 2.0]]
    + [[3.18 - 2 * cos(a), h - 2 + 2 * sin(a)] for a in (22.5, 45, 67.5, 90)]
    + [[3.18, h - 1.0]]
    + [[3.18 - cos(a), h - 2 + sin(a)] for a in (67.5, 45, 22.5, 0)]
    + [[2.18, f + 1.2], [2.4, f + 1.0], [3.1, f + 1.0]]
)
ym = 39.93
RW = [[y - ym, z] for y, z in RW]
bodies(
    "cover_walls",
    [dict(side=r2(RW), w=299.9), dict(side=r2(flip(RW)), w=299.9)],
    ["sheet 1.0"],
    c="photo",
    src="TOP+REAR",
    what="heights from the desk, y from the middle of the cover",
)

P.part(
    "top_cover",
    "Cover: the flat top face (one bent sheet with cover_walls)",
    "plate",
    dict(
        w=T4(299.9, "between the end cheeks"), d=TP(73.5, "between both bends"), h=est(1.0, "usual sheet for a small case", 0.3)
    ),
    look=dict(type="plate"),
    material="sheet metal, powder coated (est)",
    colour=FACE,
    finish="matt black, fine grain; white and red print",
    detail=[
        "One opening for each pad, key and knob, nothing else: no screw is seen from above.",
        "The keys, pads and knobs come up through plain openings with a gap of 0.1 to 0.6 mm.",
    ],
    refs=[
        ("G4", "outline and openings"),
        ("TOP", "straight on"),
        ("B_KNOBS", "grain and gloss"),
        ("B_KEYS", "edges of the openings"),
    ],
    build=["Flat plate, joined with cover_walls.", "Cut one opening per control from assembly.json.", "Print the lettering."],
    unknown=["thickness"],
)

P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=U(13.2, "black disc seen from below", 0.4), h=FOOT),
    dims=dict(
        side_dia=RV(11.1, "where it leaves the case, seen from the side; the end picture reads 11.0", 0.4),
        low_dia=RV(10.4, "near the desk", 0.4),
        sole_dia=U(9.4, "inner ring on the sole", 0.6),
        seat_dia=U(13.6, "red rim round the disc", 0.5),
    ),
    profile=dict(
        kind="turned",
        what="heights from the desk",
        c="photo",
        src="UNDER+REAR+END_L",
        tol=0.4,
        base="desk",
        rz=[[0, 0], [4.7, 0], [5.0, 0.25], [5.3, 0.8], [5.55, 1.9], [6.1, 2.2], [6.6, 2.4], [0, 2.4]],
    ),
    look=dict(type="foot"),
    material="rubber (est)",
    colour="#101113",
    finish="satin black, shiny when new",
    detail=[
        "A low round button: a flange 13.2 mm wide lies flush in a seat of the base, the middle stands 2.4 mm out.",
        "Six feet: a pair near each end and a pair in the middle.",
        "On the maker's rear picture the foot near the left end stands about 6 mm further in than on both used units; the used units are followed. Its left end picture also puts both feet about 1.5 mm nearer to the middle of the depth than the used unit does.",
    ],
    refs=[("UNDER", "all six from below"), ("UNDER_B", "shape at an angle"), ("REAR", "side outline"), ("END_L", "side outline")],
    build=["Revolve the profile.", "Place six."],
    unknown=["depth of the seat", "whether it is glued"],
)
P.part(
    "case_screw",
    "Case screw",
    "screw",
    dict(dia=U(4.4, "black head in the well", 0.8), h=est(1.8, "only the head is seen", 0.6)),
    dims=dict(well_dia=U(5.7, "well"), recess_w=est(2.4, "cross recess, about half the head", 0.6)),
    look=dict(type="screw"),
    material="black steel (est)",
    colour="#15161a",
    finish="black, slightly shiny",
    detail=[
        "Eight screws with a cross recess, sunk in round wells, four along each long side. The row is not symmetric: the last screw at the left end stands at x 24.9 in the rear row and x 21.0 in the front row."
    ],
    refs=[("UNDER", "all eight"), ("UNDER_B", "all eight")],
    build=["Pan head with a cross recess, sunk in the well."],
    unknown=["thread", "length", "kind of cross recess"],
)
bodies(
    "case_screw",
    [
        dict(rz=[[0, 0], [2.2, 0], [2.2, 0.9], [1.7, 1.5], [0, 1.8]]),
        dict(box=[0.6, 2.4, 2], at=[0, 0, 1.0], cut=True),
        dict(box=[2.4, 0.6, 2], at=[0, 0, 1.0], cut=True),
    ],
    ["height and recess"],
    c="est",
    src=None,
    tol=0.8,
)


def label(id, name, w, d, colour, finish, detail, r):
    P.part(
        id,
        name,
        "label",
        dict(w=U(w, "label laid flat", 0.6), d=U(d, "label laid flat", 0.5), h=est(0.1, "thin foil", 0.05)),
        dims=dict(corner_r=U(r, "corner", 0.4)),
        look=dict(type="label"),
        material="printed foil (est)",
        colour=colour,
        finish=finish,
        detail=detail,
        refs=[("UNDER", "straight from below"), ("UNDER_B", "the same on unit B")],
        build=["Flat label. Neutral text blocks only: no maker mark, no approval marks, no real serial number."],
    )


label(
    "label_barcode",
    "Bar code and serial number label",
    70.6,
    15.4,
    "#f2f2f0",
    "white, black print",
    ["White, with a bar code of about 60 x 7.6 mm and one line of figures below. Use a made-up pattern."],
    1.0,
)
label(
    "label_info",
    "Maker and approval label",
    116.4,
    30.8,
    "#ea3a24",
    "orange-red, white print",
    [
        "A little more orange than the case. White fine print in two columns under a white line. Leave maker name, model name and approval marks blank."
    ],
    0.3,
)

# pads and keys
P.part(
    "pad",
    "Pad",
    "pad",
    dict(w=T4(27.7, "pad"), d=T4(27.73, "pad"), h=Z(3.75, "flat top over the top face"), corner_r=T4(1.55, "corner")),
    dims=dict(
        opening_w=T4(28.12, "opening in the cover"),
        opening_d=T4(28.25, "opening in the cover"),
        opening_corner_r=T4(1.7, "opening"),
        border_h=Z(1.85, "upper edge of the light border over the top face"),
        rubber_h=Z(1.9, "black rubber top"),
        top_w=T4(26.7, "inner line: flat top"),
        pitch_x=T4(34.49, "centre to centre"),
        pitch_y=T4(34.59, "centre to centre"),
    ),
    look=dict(type="performance_pad", style="pad_rgb", photo_color="#1f2324", hole=dict(w=28.12, d=28.25)),
    material="black rubber on a translucent base",
    colour="#1f2324 top, #b4c2cc border off",
    finish="matt soft black; satin border",
    light=dict(
        colour="RGB",
        where="only the translucent base: a bright line all round the black top, wider at the sides you look at",
        source="HERO_L",
        off="blue-grey #b4c2cc",
    ),
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "firm pressure pad, not measured", 0.4)),
    detail=[
        "Square, flat and level, with softly rounded upper edges. No print on it.",
        "Two layers: the translucent base shows 1.85 mm above the cover, the black rubber top is 1.9 mm thick.",
        "The black top never lights.",
    ],
    refs=[
        ("G4", "plan with three outlines"),
        ("REAR", "heights of both layers"),
        ("B_PADS", "eight pads off, close"),
        ("U_LEFT", "both layers from the end"),
        ("HERO_L", "lit"),
    ],
    build=[
        "Translucent base 27.7 mm square up to 1.85 mm.",
        "Black top 27.3 mm square, 1.9 mm thick, upper edge rounded 0.4.",
        "Light in the base.",
    ],
    unknown=["shape below the cover"],
)
bodies(
    "pad",
    [
        dict(box=[27.7, 27.73, 3.85], r=1.55, at=[0, 0, -2.0], colour=GREY),
        dict(inset=[[0, 0], [0, 1.45], [0.1, 1.72], [0.3, 1.9]], w=27.3, d=27.3, r=1.4, at=[0, 0, 1.85], colour="#1f2324"),
    ],
    ["reaches 2.0 below the top face", "black top 0.2 mm inside the base on every side"],
    src="G4+REAR",
)
KEYDIM = dict(
    opening_w=T4(10.98, "opening in the cover"),
    opening_d=T4(11.05, "opening in the cover"),
    opening_corner_r=T4(1.0, "opening"),
    top_w=T4(9.7, "inner line"),
    pitch_x=T4(14.98, "centre to centre"),
    pitch_y=T4(15.03, "centre to centre"),
)
KEYH = Z(2.2, "flat top over the top face")
P.part(
    "key_lit",
    "Key with a light frame (NOTE, PROG CHNG, CC)",
    "button",
    dict(w=T4(10.78, "key"), d=T4(10.81, "key"), h=KEYH, corner_r=T4(0.9, "corner")),
    dims=dict(KEYDIM, centre_w=TP(8.4, "black square"), frame_w=TP(1.2, "light frame seen from above")),
    look=dict(type="button", style="framed", cap_color="#191d1c", light="#ff2f45", hole=dict(w=10.98, d=11.05)),
    material="translucent cap with a black field (est)",
    colour="#b4c2cc frame off, #191d1c field",
    finish="satin frame, matt black field",
    light=dict(
        colour="#ff2f45",
        where="only the frame round the black square",
        states=["red", "off"],
        source="HERO_L",
        off="blue-grey #b4c2cc",
    ),
    motion=dict(kind="press", axis="z", travel_mm=est(0.4, "short click of a tact switch", 0.3)),
    detail=[
        "A flat square cap; a black square 8.4 mm wide leaves a frame that lights red when the mode is on.",
        "The outer edges of the frame are round.",
    ],
    refs=[
        ("B_KEYS", "three keys off, very close"),
        ("G4", "plan"),
        ("TOP", "NOTE lit, two off"),
        ("HERO_L", "NOTE lit"),
        ("REAR", "height"),
    ],
    build=["Rounded cap 10.78 mm square, upper edge rounded 0.5.", "Black field 8.4 mm square on top."],
    unknown=["whether the black field is printed or let in"],
)
CAP = [[0, 0], [0, 3.6], [0.12, 3.95], [0.5, 4.2]]
bodies(
    "key_lit",
    [
        dict(inset=CAP, w=10.78, d=10.81, r=0.9, at=[0, 0, -2.0], colour=GREY),
        dict(box=[8.4, 8.4, 0.05], r=0.2, at=[0, 0, 2.18], colour="#191d1c"),
    ],
    ["reaches 2.0 below the top face"],
    src="G4+REAR+TOP",
)
P.part(
    "key_black",
    "PROGRAM key, all black",
    "button",
    dict(w=T4(10.78, "key"), d=T4(10.81, "key"), h=KEYH, corner_r=T4(0.9, "corner")),
    dims=KEYDIM,
    look=dict(type="button", style="rubber unlit", cap_color="#1a1d1e", hole=dict(w=10.98, d=11.05)),
    material="black rubber or soft plastic (est)",
    colour="#1a1d1e",
    finish="matt soft black, as the pads",
    motion=dict(kind="press", axis="z", travel_mm=est(0.4, "short click of a tact switch", 0.3)),
    detail=["The same size as the other three, but black all over and without a light. Its upper edges are softly rounded."],
    refs=[("B_KEYS", "very close"), ("U_LEFT", "from the end"), ("G4", "plan"), ("REAR", "height")],
    build=["Rounded cap, upper edge rounded 0.5."],
    unknown=["switch under it"],
)
bodies(
    "key_black", [dict(inset=CAP, w=10.78, d=10.81, r=0.9, at=[0, 0, -2.0])], ["reaches 2.0 below the top face"], src="G4+REAR"
)

# knob
KRZ = [
    [0, -0.8],
    [8.05, -0.8],
    [8.05, 0.3],
    [7.98, 0.9],
    [7.65, 2.7],
    [7.4, 4.2],
    [7.17, 5.6],
    [6.88, 8.6],
    [6.75, 10.0],
    [6.6, 10.5],
    [6.35, 10.6],
    [0, 10.6],
]
GR = [[8.45, 2.2], [8.1, 2.9], [7.8, 4.2], [7.5, 5.6], [7.15, 8.6], [7.0, 10.2], [6.98, 11.2]]
P.part(
    "knob",
    "Knob",
    "knob",
    dict(
        dia=RV(16.1, "skirt at the cover, mean of eight edges; the drawing shows 16.1 to 16.2"),
        h=KNOB_H,
        top_dia=T4(12.2, "flat cap; 12.6 on unit A"),
    ),
    dims=dict(
        opening_dia=T4(17.2, "opening in the cover"),
        grip_dia_top=RV(13.5, "over the ribs near the top", 0.3),
        pointer_w=T4(0.99, "white line"),
        pointer_from_r=T4(-0.5, "starts just past the middle"),
        pointer_to_r=T4(6.35, "ends at the edge of the cap"),
        groove_count=T4(14, "counted on the drawing: one every 24 degrees, none at the pointer", 0),
        groove_cutter_dia=T4(1.45, "round grooves in the plan"),
        groove_middle_r=T4(7.0, "at the top"),
    ),
    profile=None,
    look=dict(type="knob", style="pointer", cap_color="#1b1c1e", body_color="#111213"),
    material="black plastic; cap of spun metal or metal-look foil (est)",
    colour="#111213 body, #1b1c1e cap, #f2f3f3 pointer",
    finish="satin black body; the cap is dark and glossy with fine rings that shine like a fan, its edge is a thin bright line",
    motion=dict(kind="rotate", axis="z", range_deg=pub(270, "G18", "(8) 270 degree knobs")),
    mount="push fit on a shaft (est)",
    detail=[
        "A slender cone: 16.1 mm at the cover, 13.5 mm at the top, with a soft flare at the foot.",
        "14 round grooves run from the top down and fade out about 2.5 mm above the cover; the place of the 15th, at the pointer, is left out.",
        "The upper rim between the grooves catches the light like a row of small teeth.",
        "The white pointer runs from the middle to the edge of the cap.",
    ],
    refs=[
        ("G4", "plan with grooves and pointer"),
        ("REAR", "side outline of eight knobs"),
        ("B_KNOBS", "eight knobs off, close"),
        ("U_RIGHT", "side view, close"),
        ("HERO_L", "cap and rim"),
    ],
    build=[
        "Revolve the profile.",
        "Cut 14 grooves with a round cutter along profile.grooves.",
        "Dark spun cap 12.2 mm on top with a thin bright edge.",
        "White pointer 1.0 x 6.9 mm.",
    ],
    unknown=["shaft", "underside"],
)
bodies(
    "knob",
    [dict(rz=KRZ)]
    + [dict(path=r2([r * sin(24 * n), -r * cos(24 * n), z] for r, z in GR), dia=1.45, cut=True) for n in range(1, 15)]
    + [
        dict(cyl=[12.4, 0.06], at=[0, 0, 10.58], colour="#8c8f92", metal=True),
        dict(cyl=[12.1, 0.08], at=[0, 0, 10.59], colour="#1b1c1e", metal=True),
        dict(box=[0.99, 6.85, 0.06], r=0.3, at=[0, -2.93, 10.65], colour="#f2f3f3"),
    ],
    ["foot reaches 0.8 below the top face"],
    c="photo",
    src="REAR+G4",
    tol=0.25,
    what="height over the top face",
    rz=KRZ,
    grooves=dict(middle_line_radius_height=GR, count=14, step_deg=24, first_deg=24, cutter_dia=1.45),
)

# USB
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=EL(11.8, "metal frame"),
        hgt=EL(10.4, "metal frame"),
        recess=est(0.6, "its frame looks level with the floor of the recess", 0.5),
    ),
    dims=dict(
        cutout_w=EL(12.5, "opening in the cheek"),
        cutout_h=EL(11.3, "opening in the cheek"),
        mouth_w=EL(8.9, "opening for the plug", 0.4),
        mouth_h=EL(8.0, "opening for the plug", 0.5),
        tongue_w=EL(5.3, "black tongue", 0.4),
        tongue_h=EL(2.6, "black tongue", 0.4),
    ),
    look=dict(type="socket", style="usb_b"),
    standard="usb-b-receptacle",
    material="metal shell, black plastic inside",
    colour="#c3c5c8 shell, #0f0f10 inside",
    finish="bright metal frame, black mouth",
    detail=[
        "The plug opening has its two upper corners cut at 45 degrees; the tongue stands in its middle.",
        "It is a full-size socket. The first LPD8 has a mini USB socket instead.",
        "The drawing in the guide still shows a plug or socket edge at the rear wall near the left end; no photo of the MK2 has anything there.",
    ],
    refs=[("END_L", "straight on"), ("U_LEFT", "real unit"), ("HERO_L", "at an angle"), ("SCENE", "with the plug in it")],
    build=["Metal frame, black insert, mouth with cut upper corners, tongue."],
    unknown=["how deep it lies"],
)
MOUTH = [[-4.45, 4.0], [-4.45, -2.4], [-2.85, -4.0], [2.85, -4.0], [4.45, -2.4], [4.45, 4.0]]
bodies(
    "usb_b",
    [
        dict(box=[11.8, 10.4, 0.4], r=0.3, at=[0, 0, -1.4], colour="#c3c5c8", metal=True),
        dict(box=[11.7, 10.3, 9.0], r=0.3, at=[0, 0, -10.4], colour="#0f0f10"),
        dict(xy=MOUTH, h=9.0, at=[0, 0, -9.9], cut=True),
        dict(box=[5.3, 2.6, 8.0], r=0.2, at=[0, 0, -10.0], colour="#0f0f10"),
    ],
    ["depth of the mouth 8.9", "frame level with the recess floor"],
    c="photo",
    src="END_L",
    tol=0.4,
)

# ---- 4. places -----------------------------------------------------------------------------------------------------------
P.place("lower_case", "case.lower", W / 2, D / 2, 0)
P.place("cover_walls", "case.cover_walls", W / 2, TP(ym, "middle of the cover"), 0)
P.place("top_cover", "case.top", W / 2, TP(ym, "middle of the cover"), H - 1.0)
for n, x, y in FEET:
    P.place("foot", f"foot.{n}", U(x), U(y), 0)
for i, (x, y) in enumerate(SCREWS, 1):
    P.place("case_screw", f"bottom.screw_{i}", U(x), U(y), FOOT + est(2.6, "sunk in its well", 1.5), face="bottom")
P.place("label_barcode", "bottom.label_barcode", U(240.5), U(32.3), FOOT, face="bottom")
P.place("label_info", "bottom.label_info", U(138.2), U(32.4), FOOT, face="bottom")
PX, PY = [58.72, 93.15, 127.68, 162.17], [56.88, 22.29]
for r in range(2):
    for c in range(4):
        n = r * 4 + c + 1
        P.put(
            "pad",
            f"pad.{n}",
            (T4(PX[c], "middle of the opening"), T4(PY[r], "middle of the opening")),
            "pads",
            f"Pad {n}" + (f", with PROGRAM held: program {n}" if n < 5 else ""),
            label=f"PAD {n}",
            manual_ref="2",
        )
for k, x, y, part, word, name, ref in (
    ("program", 14.17, 49.35, "key_black", "PROGRAM", "Program: hold and press pad 1 to 4", "4"),
    ("note", 29.15, 49.35, "key_lit", "NOTE", "Pads send notes", "5"),
    ("prog_chng", 14.17, 64.38, "key_lit", "PROG CHNG", "Pads send program changes", "6"),
    ("cc", 29.15, 64.38, "key_lit", "CC", "Pads send control changes", "7"),
):
    P.put(
        part,
        f"key.{k}",
        (T4(x, "middle of the opening"), T4(y, "middle of the opening")),
        "keys",
        name,
        label=word,
        manual_ref=ref,
    )
KX, KY = [197.03, 225.96, 255.00, 284.01], [22.25, 56.84]
for i in range(8):
    P.put(
        "knob",
        f"knob.k{i + 1}",
        (T4(KX[i % 4], "middle of the opening"), T4(KY[i // 4], "middle of the opening")),
        "knobs",
        f"Knob K{i + 1}",
        label=f"K{i + 1}",
        manual_ref="3",
    )
P.put(
    "usb_b",
    "left.usb",
    (EL(12.5, "middle of the frame"), EL(12.4, "middle of the frame")),
    "left",
    "USB to the computer, also the power supply",
    face="left",
    manual_ref="1",
)

# ---- 5. printing ---------------------------------------------------------------------------------------------------------
REDP = "#dc4a4e"
t = lambda s, *b, **k: P.text(s, list(b), "G4", color=k.pop("color", WHITE), **k)
for n, x in enumerate((45.51, 80.01, 114.50, 148.93)):
    t(f"PAD {n + 5}", x, 5.47, x + 6.16, 7.12)
    t(f"PAD {n + 1}", x, 40.10, x + 6.16, 41.73)
for n, (a, b) in enumerate(((64.5, 72.29), (98.85, 107.0), (133.42, 141.56), (167.63, 175.85)), 1):
    t(f"PROG {n}", a, 40.10, b, 41.73, color=REDP)
for s, *b in (("NOTE", 25.90, 41.24, 32.12, 42.87), ("PROG CHNG", 7.47, 56.38, 20.93, 58.02), ("CC", 27.73, 56.38, 30.78, 58.02)):
    t(s, *b)
t(
    "PROGRAM",
    8.25,
    41.24,
    19.87,
    42.87,
    color=REDP,
    note="its first letters lie under a number in the drawing, their place is read on the top photo",
)
t("LAPTOP PAD CONTROLLER", 7.83, 25.70, 38.57, 27.44, color=REDP)
for i in range(8):
    x, y = (187.39, 216.79, 246.18, 275.65)[i % 4], (11.65, 46.77)[i // 4]
    t(f"K{i + 1}", x, y, x + 2.85, y + 1.79)
DOT = lambda x, y: [round(x, 2), round(y, 2)]
note = "as on both production units, 6.87 mm to the left and right of the knob middle (camera solved on the other print, 16 dots on two photos); the maker's render and the drawing show them at 5.45 mm"
for name, dx, dia in (("small", -6.87, 0.73), ("large", 6.87, 1.22)):
    L = [DOT(x + dx, y + 9.40) for y in KY for x in KX]
    P.print(
        "printed_dots",
        [
            min(p[0] for p in L) - dia / 2,
            min(p[1] for p in L) - dia / 2,
            max(p[0] for p in L) + dia / 2,
            max(p[1] for p in L) + dia / 2,
        ],
        "U_TOP+B_TOP",
        points=L,
        dot_mm=dia,
        color=WHITE,
        note=f"{name} dots, ends of the knob travel; " + note,
    )
P.brand([7.76, 7.18, 38.64, 15.78], "G4", "maker logo and lettering, white")
P.brand([7.83, 18.48, 38.64, 24.81], "G4", "model name in the maker's own letters: red double lines, the 8 solid white")
P.brand([253.7, 6.4, 298.4, 19.0], "REAR", "maker logo and lettering on the rear wall, white", face="rear")
P.brand([206.5, 10.1, 249.2, 18.6], "REAR", "model name on the rear wall: red double lines, the 8 solid white", face="rear")
P.text("LAPTOP PAD CONTROLLER", [206.7, 6.3, 249.1, 8.8], "REAR", face="rear", color=REDP)
P.brand([27.4, 9.4, 52.5, 16.5], "END_L", "raised maker name in the recess, red on red", face="left")
P.brand(
    [27.4, 9.4, 52.5, 16.5], "U_RIGHT", "raised maker name in the recess, red on red; size taken from the left end", face="right"
)

# ---- 6. proof and words ----------------------------------------------------------------------------------------------------
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("TOP", "work/flat.json")
for k, n in (("HERO_L", "cam-hero-l"), ("HERO_R", "cam-hero-r"), ("U_TOP", "cam-used-a"), ("B_TOP", "cam-used-b")):
    if os.path.exists(f"{P.raw}/work/{n}.json"):
        P.camera_file(k, f"work/{n}.json")
P.gaps = [
    "Depth: the maker prints 81 mm (3.2 in) and the drawing shows 81.2, but the maker's top photo shows 79.7 and the angled ones 80.1 with the printing at its drawn scale. The case is given as 79.8; everything on the top face keeps its drawn distances.",
    "Height: 32.9 mm measured from desk to knob top. The maker prints 1.3 in (33.0 mm) and 34 mm side by side; no part of the pictures gives 34.",
    "The maker's picture of the left end is stretched upright by 1.088 against its width; heights from it are corrected by that factor, found in a common fit with the rear picture.",
    "Inside: no teardown, service manual, exploded view or inside picture was found (looked at: maker, user guide, FAQ, shops, magazines, second-hand listings). Sheet thickness, wall thickness, ribs, boards and switches are not known.",
    "Depth of the recess in both ends, of the screw wells and of the USB socket behind its opening: estimated, no picture shows them from the side.",
    "The kit has no spare part page for this unit, and no single spare part was found.",
    "The USB cable and the papers in the box were seen on photos but not measured.",
    "Colours were read as patches on renders and on phone photos with different light; the values given are a judged middle.",
]
P.brief = dict(
    summary="A flat black pad controller, 306 x 80 x 33 mm, between two bright red ends: four small keys at the left, eight square black pads with a glowing border in the middle, eight slender knobs at the right.",
    start_from="Akai Fire packet for the USB socket and the way of the drawing; everything else is new.",
    new_shapes=[
        "Bent sheet cover with lips under the case",
        "Red base and end cheeks in one moulding with a bevelled recess in each end",
        "Two-layer pad: translucent base under a black rubber top",
        "Knob with 14 round grooves and a spun cap",
    ],
)
P.play = [
    "PAD 1 to 8: play notes; the border lights in the chosen colour.",
    "K1 to K8: turn 270 degrees.",
    "PROGRAM held + PAD 1 to 4: load program 1 to 4.",
    "NOTE, PROG CHNG, CC: one of the three is on and lights red; it chooses what the pads send.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
