"""Akai Professional AMX (mixing surface for Serato DJ) packet. Run it from the packet folder:
     /home/user/envs/measure/bin/python tools/packet.py            (needs the private raw folder; see sources.json)
x, y and plan sizes come from the vector drawing on page 4 of the maker's guide; heights from three maker pictures with solved cameras and
from the maker's straight picture of the right end; screws, sticker, underside, colours and finish from photos of real units."""

import math, os, sys, json

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "akai-amx"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
sin, cos = lambda a: math.sin(math.radians(a)), lambda a: math.cos(math.radians(a))
r2 = lambda L: [[round(float(v), 2) for v in q] for q in L]
flip = lambda L: [[-a, b] for a, b in L[::-1]]

# ---- 1. sources ----------------------------------------------------------------------------------------------------------
G = "manual/AMX-User-Guide-v1.1.pdf_bab6bf4a33cd533bfcffe010e172abba.pdf"
P.source("G3", G, page=3, title="User guide p.3: what is in the box, how it is connected")
P.source(
    "G4",
    G,
    page=4,
    title="User guide p.4: top view drawing (vector), with the names of the controls on p.4 to 6",
    tag="drw",
    tol=0.15,
)
P.source("G23", G, page=23, title="User guide p.23: technical specifications")
P.source("QUICK", "manual/120539_1_1565975354.pdf", title="Short guide in several languages, the same drawing")
P.source("SERATO", url="https://serato.com/dj/hardware/akai-amx", title="Page of the software partner", kind="page")
for key, f, title, tag, tol in (
    (
        "FLAT",
        "sera_akai-pro-amx-top-down-flat-xl.jpg",
        "Maker picture straight from above, 1800 px (early lettering: RECORD for PANEL)",
        "photo",
        0.4,
    ),
    (
        "FLAT_P",
        "audiofanzine_akai-professional-amx-219615.png",
        "Maker picture straight from above, production lettering, 1200 px",
        "photo",
        0.5,
    ),
    ("FRONT", "djworx_akai-AMX-front.jpg", "Maker press picture, front from above, 2000 px", "photo", 0.4),
    ("REAR", "djworx_akai-AMX-rear.jpg", "Maker press picture, rear from above, 2000 px", "photo", 0.4),
    ("ANGLE", "djworx_akai-AMX-angle.jpg", "Maker press picture, three-quarter view, 2000 px", "photo", 0.5),
    ("END", "digitaldjtips_Side-AMX.jpg", "Maker picture, straight view of the right end, 1114 px", "photo", 0.3),
    (
        "REAL",
        "bonedo_01_AKAI_AMX_AFX.jpg",
        "Magazine photo of the test unit, switched off, beside its sister unit, 3681 px",
        "photo",
        0.5,
    ),
    ("REAL_F", "bonedo_02_AKAI_AMX_Frontpanel-2048x1205.jpg", "Magazine photo, front wall, 2048 px", "photo", 0.5),
    ("REAL_R", "bonedo_03_AKAI_AMX_Backpanel-2048x1205.jpg", "Magazine photo, rear wall, 2048 px", "photo", 0.5),
    ("UNDER", "bonedo_04_AKAI_AMX_Unterseite-2048x1205.jpg", "Magazine photo, whole underside, 2048 px", "photo", 0.7),
    ("BOX", "bonedo_05_AKAI_AMX_Lieferumfang-2048x1205.jpg", "Magazine photo, the box and everything in it", None, None),
    ("REAL_T", "bonedo_06_AKAI_AMX_Draufsicht-2048x1205.jpg", "Magazine photo from above, switched off", None, None),
    (
        "CORNER",
        "bonedo_07_AKAI_AMX-1039813-2048x1205.jpg",
        "Magazine photo, front right corner very close: caps, screws, sticker, lock slot, headphone socket",
        "photo",
        0.5,
    ),
    ("KNOBS", "bonedo_08_AKAI_AMX-2048x1205.jpg", "Magazine photo, knobs and keys close, switched off", "photo", 0.5),
    ("TOUCH", "bonedo_20_AKAI_AMX_Touch_EQ-2048x1205.jpg", "Magazine photo, rear right corner close, TOUCH lit", None, None),
    (
        "METERS",
        "bonedo_21_AKAI_AMX_LED-Ketten-2048x1204.jpg",
        "Magazine photo, level meters, wells and crossfader close",
        "photo",
        0.5,
    ),
    ("LIT_F", "djworx_amx-closeup1.jpg", "Review photo, lit unit from the front left, close", None, None),
    ("LIT_K", "djworx_amx-closeup2.jpg", "Review photo, lit keys and browse knob, close", None, None),
    ("LIT_R", "djworx_amx-closeup3.jpg", "Review photo, sockets and browse knob from the rear, close", None, None),
    ("LIT_M", "djworx_amx-title.jpg", "Review photo, lit front half from above", None, None),
    ("USED", "craigslist_00I0I_cyHvK3gVSWM_0jt0t2_600x450.jpg", "Used unit from above", None, None),
):
    P.source(key, f, title=title, **({"tag": tag, "tol": tol} if tag else {}))

T4 = lambda v, how, tol=0.15: drw(v, "G4", how, tol)
E = lambda v, how, tol=0.3: photo(v, "END", how, tol)
C = lambda v, how, tol=0.5: photo(v, "FRONT+REAR+ANGLE", how, tol)  # read with the three solved cameras
TOPJ = (
    {q["id"]: q for q in json.load(open(f"{P.raw}/work/top.json"))["features"]}
    if os.path.exists(f"{P.raw}/work/top.json")
    else {}
)

# ---- 2. body -------------------------------------------------------------------------------------------------------------
W = pub(133, "G23", "5.2 in / 13.3 cm; this is the case itself and sets the scale of the drawing")
D = T4(252.0, "case without the sockets and the knob at the front", 0.3)
FOOT = E(3.3, "desk to the flat underside: the feet show 2.9 below their raised seats, the seats are 0.4 high")
H = photo(
    30.0,
    "END+FRONT+REAR+ANGLE",
    "desk to top face: 29.8 on the end picture; the published 48 mm minus 18.0 of the EQ knobs gives 30.0, which is used",
    0.3,
)
h = float(H)
ft = float(FOOT)
JOINT, LOWTOP, BAND = (
    H - E(17.2, "top face to the lower edge of the black half"),
    H - E(18.05, "top face to the upper edge of the red half"),
    H - E(20.95, "top face to the bend of the red half"),
)
jt, lt, bl = float(JOINT), float(LOWTOP), float(BAND)
CH_H, CH_W = E(2.05, "height of the bevel round the top", 0.2), T4(2.1, "width of the bevel round the top")
CR = T4(7.7, "plan corner, from the arcs of the outer line", 0.4)
FEET = [("rear_left", 16.6, 17.0), ("rear_right", 116.4, 17.0), ("front_left", 16.6, 235.2), ("front_right", 116.4, 235.2)]
SCREWS = [(51.0, 22.0), (82.2, 22.0), (33.6, 112.5), (99.6, 112.5), (38.9, 223.9), (93.6, 223.9)]
P.identity = dict(
    brand="Akai Professional",
    model="AMX",
    maker="inMusic Brands",
    category="mixer",
    decks=2,
    mixer_channels=2,
    year_released=tp(2014, "ANGLE", "date of the news and review pages that carry the pictures"),
    status="no longer made: gone from the maker's site, sold used",
    colours=["black over red"],
    made_for="the DJ program of the software partner",
    sister_unit="akai-afx",
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=CR,
    published=dict(
        width_mm=W,
        depth_mm=pub(274, "G23", "10.8 in / 27.4 cm; with the ground screw at the rear and the curve knob at the front"),
        height_mm=pub(48, "G23", "1.9 in / 4.8 cm; desk to the top of the EQ knobs"),
        weight_kg=pub(0.8, "G23", "1.76 lb"),
    ),
    measured=dict(
        flat_underside_above_desk_mm=FOOT,
        red_half_top_edge_above_desk_mm=LOWTOP,
        black_half_lower_edge_above_desk_mm=JOINT,
        eq_knob_top_above_desk_mm=H + 18.0,
        browse_knob_top_above_desk_mm=H + 18.8,
        top_bevel_height_mm=CH_H,
        top_bevel_width_mm=CH_W,
    ),
    feet=dict(
        count=4,
        dia_mm=11.6,
        centres_mm=[[x, y] for _, x, y in FEET],
        note="read on the photo from below with a solved camera, +-0.7 mm",
    ),
    engine=dict(
        body_color="#1a1a1c",
        face_color="#1a1a1c",
        top_color="#1b1b1d",
        legend_color="#e9eaec",
        legend_dim_color="#17181a",
        top_roughness=0.6,
        top_metalness=0.0,
        lower_case_color="#dd1a1f",
        edge_round_mm=2.05,
    ),
)
P.materials = [
    dict(
        part="upper half",
        material="ABS (est)",
        finish="matt black, very fine even grain",
        color="#1b1b1d",
        src="CORNER",
        note="colour judged by eye",
    ),
    dict(part="lower half", material="ABS (est)", finish="satin red, coloured through", color="#dd1a1f", src="CORNER"),
    dict(
        part="lit keys",
        material="translucent plastic (est), black printed top",
        finish="satin; grey rim when off",
        color="#7d8389",
        src="KNOBS",
    ),
]
P.specs = dict(
    power="over USB, no other supply",
    knobs="1 browse encoder that is touched and pressed, 8 touch knobs of 270 degrees, 2 endless gain knobs, 3 knobs of 270 degrees",
    faders="2 channel faders, 1 crossfader",
    audio="2 stereo inputs phono/line, 1 stereo output, headphones",
    weight_kg=0.8,
    in_the_box="AMX, USB cable, software card, user guide, safety booklet",
)
P.io = [
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="RCA stereo output", count=1),
    dict(panel="rear", what="RCA stereo input, phono or line", count=2),
    dict(panel="rear", what="ground terminal", count=1),
    dict(panel="front", what="3.5 mm headphone socket", count=1),
    dict(panel="right", what="security lock slot", count=1),
]
P.check(
    "whole height: sole of the feet to the top of the EQ knobs on the end picture, with the scale fitted to knobs, feet and case ends",
    E(29.8 + 17.9, "tools/helpers/side3.py", 0.4),
    48,
    "G23",
    1,
)
P.check(
    "whole depth: case 252.0 and curve knob 10.6 as drawn + ground screw 10.0 as pictured", 252.0 + 10.59 + 10.0, 274, "G23", 1
)
P.check(
    "whole depth of the drawing alone, its ground screw turned in (8.04)",
    T4(270.63, "end of the ground screw to end of the curve knob"),
    274,
    "G23",
    1.5,
)
P.check(
    "width of the case on the maker picture from above, scale from the printed words; its walls lie 2 to 17 mm deeper than the print, so it reads a little small",
    photo(131.3, "FLAT", "outer edges on 33 rows, spread 0.4 (tools/helpers/indep.py)", 0.8),
    133,
    "G23",
    1.5,
)

# ---- 3. pieces -----------------------------------------------------------------------------------------------------------
WHITE, BLACK, RED, FACE, HOLE, DARK = "#e9eaec", "#0c0c0d", "#dd1a1f", "#1b1b1d", "#050505", "#151516"


def bodies(id, solids, assumed=(), c="drw", src="G4", tol=0.3, **k):
    f = P.parts[id]["profile"] = P.parts[id]["profile"] or dict(kind="solids", c=c, src=src, tol=tol)
    f.update(solids=solids, **k)
    if assumed:
        f["assumed"] = list(assumed)


cx, cy = lambda x: round(float(x) - 66.5, 3), lambda y: round(float(y) - 126, 3)
U, EM = lambda v: photo(v, "UNDER", "photo from below with a solved camera", 0.7), lambda how, v, tol: est(v, how, tol)

P.part(
    "lower_case",
    "Lower half of the case, red",
    "chassis",
    dict(w=W, d=D, h=LOWTOP - FOOT),
    dims=dict(
        band_h=E(2.9, "upright red band under the joint"),
        slope_run=E(8.1, "from the band to the flat underside"),
        slope_rise=E(5.65, "from the band to the flat underside"),
        corner_r=CR,
        lip_inset=E(1.1, "dark rim seen in the joint, this far inside the band"),
        joint_gap=E(0.85, "dark line between both halves"),
        foot_seat_dia=E(15.4, "raised round seat of a foot", 0.5),
        foot_seat_h=E(0.4, "raised round seat of a foot", 0.2),
        screw_well_dia=photo(8.9, "UNDER", "6 round wells", 0.7),
        screw_well_depth=est(8, "dark wells", 4),
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour=RED,
    finish="satin, coloured through",
    detail=[
        "From the side: a red band 2.9 mm high, then the case turns in to the flat underside in a flat slope (8.1 mm in, 5.7 mm down).",
        "The flat underside carries four feet on low round seats, six screw wells and two labels. No vents, no handle.",
        "Between both halves runs a dark line 0.85 mm high; at the ends one sees the rim that locates the halves 1.1 mm further in.",
        "The sister unit AFX has the same kind of case.",
    ],
    refs=[
        ("END", "band, slope, underside and feet from the side"),
        ("UNDER", "the whole underside"),
        ("CORNER", "band at the front right corner"),
        ("REAR", "band and slope at the rear"),
    ],
    build=[
        "Rounded rectangle 133 x 252 mm, corner radius 7.7, from z 9.05 to 11.95.",
        "Slope in to the flat underside at z 3.3, 8.1 mm further in.",
        "Rim 1.1 mm further inside, up into the upper half.",
        "Four raised seats, six screw wells.",
    ],
    unknown=["wall thickness", "ribs and posts inside", "depth of the screw wells"],
)
bodies(
    "lower_case",
    [
        dict(inset=r2([[8.1, ft], [0, bl], [0, lt]]), w=133, d=252, r=7.7),
        dict(inset=r2([[1.1, lt - 0.1], [1.1, jt + 0.1]]), w=133, d=252, r=7.7),
    ]
    + [dict(cyl=[15.4, 0.5], at=[cx(x), cy(y), round(ft - 0.4, 2)]) for _, x, y in FEET]
    + [dict(cyl=[8.9, 9.0], at=[cx(x), cy(y), round(ft - 1, 2)], cut=True) for x, y in SCREWS],
    ["depth of the screw wells 8"],
    c="photo",
    src="END+UNDER",
    what="heights from the desk, x and y from the middle of the unit: the case, the rim in the joint, the seats of the feet, then six wells cut from below",
)

P.part(
    "upper_walls",
    "Upper half of the case, black: four walls and the bevel round the top",
    "chassis",
    dict(w=W, d=D, h=H - JOINT),
    dims=dict(
        corner_r=CR,
        bevel_h=CH_H,
        bevel_w=CH_W,
        wall_thickness=est(2.0, "usual wall of a moulded case", 0.7),
        rear_opening_w=photo(117.3, "REAR", "opening for the socket panel", 0.5),
        rear_opening_h=photo(14.4, "REAR", "opening for the socket panel; it is open to the joint", 0.5),
        lock_slot_w=E(3.0, "opening, along the wall"),
        lock_slot_h=E(6.85, "opening, upright"),
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#1a1a1c",
    finish="matt black, very fine even grain",
    detail=[
        "One moulding with top_cover: the line where both bodies meet, at the inner edge of the bevel, must not show.",
        "A flat bevel, 2.1 mm wide and 2.05 mm high, runs all round.",
        "The front wall carries two groups of large white lettering: maker name at the left, partner name at the right (leave both blank).",
        "The left wall is plain; the right wall has only the lock slot.",
    ],
    refs=[
        ("G4", "plan with the line of the bevel"),
        ("END", "right end wall"),
        ("FRONT", "front wall"),
        ("REAR", "rear wall"),
        ("CORNER", "front right corner, grain and gloss"),
    ],
    build=[
        "Rounded rectangle 133 x 252 mm, corner radius 7.7, from the joint up.",
        "Bevel the upper edge.",
        "Open below; hollow with 2 mm walls.",
        "Cut the opening of the socket panel in the rear wall and the lock slot in the right wall.",
    ],
    unknown=["wall thickness", "ribs and screw posts inside"],
)
bodies(
    "upper_walls",
    [
        dict(inset=r2([[0, jt], [0, h - 2.05], [2.1, h]]), w=133, d=252, r=7.7),
        dict(box=[128.8, 247.8, 40], r=5.6, at=[0, 0, round(jt - 1, 2)], cut=True),
        dict(box=[117.3, 8, 15.4], at=[cx(66.1), -126, round(jt - 1, 2)], cut=True),
        dict(box=[3.0, 6.85, 8], r=1.0, at=[63, cy(176.8), round(h - 9.6, 2)], axis=[1, 0, 0], cut=True),
        dict(cyl=[7.6, 9], at=[cx(117.6), 122, round(h - 9.3, 2)], axis=[0, 1, 0], cut=True),
    ],
    ["wall thickness 2.1"],
    c="photo",
    src="END+REAR",
    what="heights from the desk, x and y from the middle of the unit: the walls with their bevel, hollowed; then the openings of the socket panel, the lock slot and the headphone socket",
)

COVER = 2.2
P.part(
    "top_cover",
    "Top face of the upper case (flat part, one moulding with upper_walls)",
    "plate",
    dict(
        w=T4(128.8, "inside the bevel"),
        d=T4(247.8, "inside the bevel"),
        h=est(COVER, "as thick as the fader wells are deep, so that their sides are complete", 0.7),
        corner_r=T4(5.6, "inner line of the bevel", 0.4),
    ),
    dims=dict(),
    look=dict(type="plate"),
    material="ABS (est)",
    colour=FACE,
    finish="matt black, very fine even grain; white and red silk-screen print",
    detail=[
        "One opening for each knob, key, switch, meter, fader well and for the crossfader plate.",
        "Beside each fader well three pairs of fine lines are moulded into the face, black on black (y 163.5, 172.6 and 208.6).",
    ],
    refs=[
        ("G4", "outline, openings and print"),
        ("FLAT", "straight on"),
        ("CORNER", "grain and gloss close up"),
        ("KNOBS", "print close up"),
    ],
    build=[
        "Flat plate, flush with the inner edge of the bevel and joined with the walls.",
        "Cut one opening per control from assembly.json.",
        "Print the white and red lettering.",
    ],
    unknown=["thickness"],
)
bodies("top_cover", [dict(box=[128.8, 247.8, COVER], r=5.6, at=[0, 0, 0])], ["thickness 2.2"])

P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=E(11.6, "widest at its seat", 0.4), h=FOOT),
    dims=dict(sole_dia=E(9.1, "flat sole", 0.4), seen_h=E(2.9, "below the raised seat")),
    profile=dict(
        kind="turned",
        what="heights from the desk; the root sits in the seat",
        rz=[[0, 0], [4.55, 0], [4.95, 0.25], [5.8, 2.9], [5.8, 3.3], [0, 3.3]],
        c="photo",
        src="END",
        tol=0.3,
    ),
    look=dict(type="foot"),
    material="rubber (est)",
    colour="#121213",
    finish="matt black",
    detail=["A short cone with a flat sole. No screw is visible in it."],
    refs=[("END", "two feet from the side"), ("UNDER", "all four feet from below")],
    build=["Revolve the profile.", "Place it in the raised seats of the lower half."],
    unknown=["how it is fixed"],
)
P.part(
    "case_screw",
    "Case screw in its well",
    "screw",
    dict(dia=est(5.0, "only dark wells of 8.9 mm are seen", 1.0), h=est(2.0, "usual pan head", 0.6)),
    dims=dict(well_dia=photo(8.9, "UNDER", "round wells", 0.7)),
    look=dict(type="screw"),
    material="black steel (est)",
    colour="#17171a",
    finish="black",
    detail=["Six of them hold both halves together. Their heads lie deep in the wells and are hardly seen."],
    refs=[("UNDER", "all six wells"), ("END", "the underside from the side, no screw stands out")],
    build=["Pan head with a cross recess at the bottom of its well."],
    unknown=["head size", "length", "kind of recess"],
)
bodies(
    "case_screw",
    [
        dict(rz=[[0, 0], [2.5, 0], [2.5, 1.2], [1.9, 1.8], [0, 2.0]]),
        dict(box=[0.9, 2.9, 2], r=0.3, at=[0, 0, 1.0], cut=True),
        dict(box=[2.9, 0.9, 2], r=0.3, at=[0, 0, 1.0], cut=True),
    ],
    ["every number: only the wells are seen"],
    c="est",
    src=None,
)


def label(id, name, w, d, r, colour, finish, detail, src="UNDER", tol=0.8, th=0.1, refs=None):
    P.part(
        id,
        name,
        "label",
        dict(
            w=photo(w, src, "read with a solved picture", tol),
            d=photo(d, src, "read with a solved picture", tol),
            h=est(th, "thin foil", 0.05),
        ),
        dims=dict(corner_r=est(r, "judged by eye", 0.6)),
        look=dict(type="label"),
        material="printed foil (est)",
        colour=colour,
        finish=finish,
        detail=detail,
        refs=refs or [("UNDER", "the only photo that shows it"), ("G23", "the maker's own data, no picture of the label")],
        build=["Flat label with small round corners. Leave maker, partner and approval marks and serial numbers blank."],
    )


label(
    "label_barcode",
    "Bar code and serial number label",
    71,
    15.3,
    0.8,
    "#e9e9e6",
    "white, black print",
    ["White label with a bar code over its whole width. Use a made-up bar pattern."],
)
label(
    "label_caution",
    "Maker and caution label",
    76,
    50.7,
    0.8,
    "#b4b9bd",
    "silver-grey foil, dark print",
    ["Silver-grey foil with two warning triangles at the top, fine print and approval marks. Leave the marks blank."],
)
label(
    "sticker",
    "Black sticker of the crossfader maker, front right corner",
    10.1,
    24.1,
    1.6,
    "#121213",
    "satin black foil",
    ["Stands on the face between the headphone sign and the right bevel. The mark on it is a brand: leave it blank."],
    src="FLAT",
    tol=0.5,
    refs=[("CORNER", "very close"), ("FLAT", "place and size"), ("REAL", "at an angle")],
)


# --- knobs: plan radii from the drawing, heights from the solved pictures
def strip(line, w, colour=WHITE):
    """white pointer lying on the rear side of a turned piece: line = [[radius, height], ...] from the middle outwards and down"""
    out = [[-r - (0.05 if i else 0), z + 0.05] for i, (r, z) in enumerate(line)]
    inn = [[-max(r - 0.5, 0) - (0 if i else 0.01), z - 0.4] for i, (r, z) in enumerate(line)]
    return dict(side=r2(out + inn[::-1]), w=w, colour=colour)


def knob(
    id,
    name,
    kind,
    rz,
    foot,
    top,
    height,
    opening,
    flutes,
    look,
    motion,
    refs,
    detail,
    cap=None,
    pointer=None,
    shoulder=None,
    ring=None,
    skirt=None,
    dims=None,
    tol=0.3,
    **k,
):
    n, cd, first, path, _ = flutes
    P.part(
        id,
        name,
        kind,
        dict(dia=T4(2 * foot, "foot of the knob"), h=height, top_dia=T4(2 * top, "upper edge of the grip")),
        dims={
            **dict(
                opening_dia=T4(2 * opening, "opening in the top face"),
                groove_count=T4(
                    n,
                    (
                        "counted on the drawing; the middle one toward the rear is filled by the pointer"
                        if pointer
                        else "counted on the drawing"
                    ),
                    0,
                ),
                groove_depth=T4(flutes[4], "rib radius minus groove radius at the top", 0.15),
            ),
            **(
                {
                    "skirt_line_h": C(ring, "line between the upright foot and the bevel", 0.5),
                    "shoulder_h": C(shoulder, "foot of the fluted grip", 0.5),
                }
                if ring
                else {}
            ),
            **(dims or {}),
        },
        profile=dict(
            kind="revolve",
            what="height over the top face; what is below 0 stands in the opening",
            rz=rz,
            c="drw",
            src="G4+FRONT+REAR",
            tol=tol,
        ),
        look=look,
        material="plastic (est), rubber-like grip" if kind != "x" else None,
        colour="#161618",
        finish="satin black, soft sheen on the ribs",
        motion=motion,
        mount="push fit on a shaft (est)",
        detail=detail,
        refs=refs,
        build=["Revolve the profile.", f"Cut {n} upright grooves along profile.grooves."]
        + (["Lay the metal disc into the top."] if cap else [])
        + (["White pointer on the top and down the rear side."] if pointer else []),
        unknown=["shaft", "underside"],
        **k,
    )
    S = [dict(rz=rz)] + [
        dict(path=r2([r * sin(first + 360 / n * i), -r * cos(first + 360 / n * i), z] for r, z in path), dia=cd, cut=True)
        for i in range(n)
        if not (pointer and i == 0)
    ]
    if cap:
        S.append(dict(cyl=[cap[0], 0.12], at=[0, 0, round(float(height) - cap[1], 2)], colour=cap[2], metal=True))
    if pointer:
        S.append(strip(pointer[0], pointer[1]))
    bodies(
        id,
        S,
        ["reaches 1.5 below the top face"],
        src="G4+FRONT+REAR",
        tol=tol,
        grooves=dict(count=n if not pointer else n - 1, first_deg=first, cutter_dia=cd, middle_line_radius_height=r2(path)),
    )


SILVER = "#c9cbcd"
TURN = lambda deg, how, src="G23": dict(kind="rotate", axis="z", range_deg=pub(deg, src, how, 0))
BR = [
    [0, -1.5],
    [9.77, -1.5],
    [9.77, 0.4],
    [9.65, 4.2],
    [8.33, 6.1],
    [7.36, 17.9],
    [7.1, 18.5],
    [6.6, 18.8],
    [5.95, 18.8],
    [5.6, 18.55],
    [0, 18.55],
]
knob(
    "browse_knob",
    "Browse knob: turn, press and touch",
    "encoder",
    BR,
    9.77,
    7.36,
    C(18.8, "top edge: 19.3 from three cameras, 18.7 on the end picture", 0.4),
    10.69,
    (18, 1.7, 1, [[8.95, 6.0], [8.79, 7.0], [7.81, 18.0], [7.7, 19.5]], 0.37),
    dict(type="knob", style="metal_top", cap_color=SILVER, body_color="#161618"),
    dict(
        kind="rotate, press and touch",
        axis="z",
        range_deg=pub(360, "G23", "endless", 0),
        travel_mm=est(0.5, "usual push encoder", 0.3),
    ),
    [("G4", "plan with 18 ribs"), ("REAR", "side outline, large"), ("LIT_K", "close up"), ("REAL", "natural look")],
    [
        "The largest knob. Its brushed metal disc shines like a fan. No pointer.",
        "The skirt is upright, then a bevel leads to the fluted grip.",
    ],
    cap=(10.94, 0.31, SILVER),
    ring=4.2,
    shoulder=6.1,
    tol=0.4,
)
GA = [
    [0, -1.5],
    [6.01, -1.5],
    [6.01, 0.3],
    [5.92, 2.3],
    [5.04, 5.2],
    [4.71, 16.0],
    [4.5, 16.6],
    [3.96, 16.9],
    [3.6, 16.9],
    [3.45, 16.7],
    [0, 16.7],
]
knob(
    "gain_knob",
    "Gain / pitch knob, endless",
    "encoder",
    GA,
    6.01,
    4.71,
    C(16.9, "top edge", 0.3),
    6.87,
    (11, 1.05, 19, [[5.33, 5.0], [5.25, 6.0], [4.83, 16.2], [4.75, 17.5]], 0.38),
    dict(type="knob", style="no_pointer", cap_color="#2a2a2c", body_color="#161618"),
    TURN(360, "endless"),
    [("G4", "plan"), ("REAR", "side outline, large"), ("KNOBS", "top disc close up"), ("TOUCH", "close up")],
    ["The top holds a black disc with fine rings that shine. No pointer."],
    cap=(6.8, 0.21, "#2b2b2d"),
    ring=2.3,
    shoulder=5.2,
)
EQ = [
    [0, -1.5],
    [6.73, -1.5],
    [6.73, 0.3],
    [6.62, 2.75],
    [5.8, 4.9],
    [5.2, 17.0],
    [4.95, 17.7],
    [4.43, 18.0],
    [3.9, 18.0],
    [3.7, 17.75],
    [0, 17.75],
]
knob(
    "eq_knob",
    "EQ knob (treble, mid, bass), with touch",
    "knob",
    EQ,
    6.73,
    5.2,
    C(18.0, "top edge: three cameras 18.0, end picture 17.9; fits the published 48 mm", 0.3),
    7.57,
    (13, 1.15, 0, [[6.25, 4.7], [6.15, 6.0], [5.37, 17.2], [5.3, 18.6]], 0.4),
    dict(type="knob", style="pointer", cap_color=SILVER, body_color="#161618", pointer_color=WHITE),
    TURN(270, "touch knob"),
    [("G4", "plan"), ("KNOBS", "four of them very close"), ("REAR", "side outline"), ("REAL", "natural look")],
    [
        "Brushed metal disc in the top; it touches the white pointer.",
        "The pointer starts at the disc, runs over the edge and down the side to the skirt.",
        "The drawing and the first press pictures show the line running on to the middle; photos of real units show it ending at the disc.",
    ],
    cap=(7.4, 0.26, SILVER),
    pointer=([[3.75, 18.0], [4.43, 18.0], [4.95, 17.7], [5.2, 17.0], [5.8, 4.9], [6.2, 3.8]], 1.0),
    ring=2.75,
    shoulder=4.9,
    dims=dict(pointer_w=T4(1.0, "white line"), disc_dia=T4(7.4, "metal disc, between both drawn lines of 7.26 and 7.6")),
)
FI = [[0, -1.5], [9.02, -1.5], [9.02, 0.4], [8.77, 14.9], [8.45, 15.8], [7.56, 16.3], [6.75, 16.3], [6.5, 16.05], [0, 16.05]]
knob(
    "filter_knob",
    "Filter knob, with touch",
    "knob",
    FI,
    9.02,
    8.77,
    C(16.3, "top edge", 0.3),
    9.82,
    (11, 2.5, 0, [[9.55, 1.5], [9.45, 5.0], [9.34, 15.2], [9.2, 17.0]], 0.65),
    dict(type="knob", style="pointer", cap_color=SILVER, body_color="#161618", pointer_color=WHITE),
    TURN(270, "touch knob"),
    [("G4", "plan"), ("KNOBS", "very close"), ("FRONT", "side outline, large"), ("REAL", "natural look")],
    [
        "A plain thick grip without a skirt, with wide shallow grooves.",
        "Large brushed metal disc in the top; the white pointer starts at the disc and runs over the edge and down the side.",
    ],
    cap=(12.78, 0.26, SILVER),
    pointer=([[6.55, 16.3], [7.56, 16.3], [8.45, 15.8], [8.77, 14.9], [9.0, 1.5]], 1.5),
    dims=dict(pointer_w=T4(1.5, "white line"), disc_dia=T4(12.78, "metal disc")),
)
CU = [[0, -1.5], [6.01, -1.5], [6.01, 0.3], [5.92, 2.3], [5.04, 5.0], [4.71, 15.7], [4.45, 16.4], [3.96, 16.65], [0, 16.65]]
knob(
    "cue_knob",
    "Cue mix, cue gain and master knob",
    "knob",
    CU,
    6.01,
    4.71,
    C(16.65, "top edge", 0.3),
    6.93,
    (11, 1.05, 0, [[5.33, 4.8], [5.25, 6.0], [4.83, 15.9], [4.75, 17.2]], 0.38),
    dict(type="knob", style="pointer", cap_color="#1c1c1e", body_color="#161618", pointer_color=WHITE),
    TURN(270, "plain knob"),
    [("G4", "plan"), ("KNOBS", "three of them very close"), ("FRONT", "side outline, large"), ("REAL", "natural look")],
    ["Black flat top, no metal.", "A white line runs from the middle of the top over the edge and down the side to the foot."],
    pointer=([[0, 16.65], [3.96, 16.65], [4.45, 16.4], [4.71, 15.7], [5.04, 5.0], [5.92, 2.3], [6.01, 0.3]], 0.76),
    ring=2.3,
    shoulder=5.0,
    dims=dict(pointer_w=T4(0.76, "white line")),
)


# --- keys
def tile(id, name, light, states, refs, detail, same=None):
    P.part(
        id,
        name,
        "button",
        dict(
            w=T4(17.53, "foot of the key"),
            d=T4(7.52, "foot of the key"),
            h=photo(2.1, "END+REAR", "flat top above the top face; 2.0 to 2.2 on the end picture", 0.4),
            corner_r=T4(1.0, "foot"),
        ),
        dims=dict(
            opening_w=T4(18.45, "opening in the top face"),
            opening_d=T4(8.43, "opening in the top face"),
            opening_corner_r=T4(1.45, "opening"),
            top_w=T4(16.13, "flat top"),
            top_d=T4(6.11, "flat top"),
            print_w=T4(15.83, "black printed field"),
            print_d=T4(5.81, "black printed field"),
            edge_r=T4(0.7, "round upper edge, seen as the ring round the flat top"),
        ),
        look=dict(type="button", style="rect", cap_color="#7d8389", light=light, hole=dict(w=18.45, d=8.43)),
        material="translucent plastic (est), black print",
        colour="#7d8389 rim off, #17181a field",
        finish="satin rim, flat black field with open letters",
        light=dict(colour=light, where="rim, side walls and letters", states=states, source="LIT_K"),
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "soft key, not measured", 0.4)),
        detail=detail,
        refs=refs,
        build=[
            "Rounded box with the foot size.",
            "Round the upper edge by 0.7 mm.",
            "Black field with open letters on the flat top.",
        ],
        unknown=["switch under it", "shape below the cover"],
        **({"same_as": same} if same else {}),
    )
    bodies(
        id,
        [
            dict(inset=[[0, -1.5], [0, 1.0], [0.1, 1.5], [0.33, 1.9], [0.7, 2.1]], w=17.53, d=7.52, r=1.0),
            dict(box=[15.83, 5.81, 0.03], r=0.2, at=[0, 0, 2.09], colour="#17181a"),
        ],
        ["reaches 1.5 below the top face"],
        src="G4+END",
    )


OFF = "Off, the rim is a dull blue-grey and the letters are grey on black."
tile(
    "key_load",
    "LOAD key",
    "#2a7bff",
    ["blue", "off"],
    [("G4", "plan"), ("LIT_K", "lit blue, very close"), ("KNOBS", "off, very close"), ("REAR", "height")],
    [OFF, "Lit, rim and letters glow blue."],
)
tile(
    "key_deck",
    "SYNC, CUE and PLAY key",
    "#ff9a1a",
    ["amber", "off"],
    [("G4", "plan"), ("LIT_K", "lit amber, very close"), ("KNOBS", "off, very close"), ("END", "height")],
    [OFF, "Lit, rim and letters glow amber."],
    "key_load",
)


def round_key(id, name, colour, hh, how, disc, light, states, refs, detail, same=None, plain_=False):
    P.part(
        id,
        name,
        "button",
        dict(dia=T4(8.02, "foot of the key"), h=photo(hh, "END+REAR+ANGLE", how, 0.5), top_dia=T4(7.01, "flat top")),
        dims=dict(
            opening_dia=T4(8.81, "opening in the top face"), **({} if plain_ else dict(disc_dia=T4(disc, "black printed field")))
        ),
        look=dict(type="button", style="round", cap_color=colour, hole_dia=8.81, **({"light": light} if light else {})),
        material="plastic (est)" if plain_ else "translucent plastic (est), black print",
        colour=colour if plain_ else f"{colour} rim off, #17181a field",
        finish="satin black, soft edge" if plain_ else "satin rim, flat black field",
        light=None if plain_ else dict(colour=light, where="rim and side wall", states=states, source="FLAT_P"),
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "soft key, not measured", 0.4)),
        detail=detail,
        refs=refs,
        build=["Turned cap with a round upper edge of 0.5 mm."] + ([] if plain_ else ["Black field on the flat top."]),
        unknown=["switch under it"],
        **({"same_as": same} if same else {}),
    )
    bodies(
        id,
        [dict(rz=r2([[0, -1.5], [4.01, -1.5], [4.01, hh - 0.5], [3.86, hh - 0.15], [3.5, hh], [0, hh]]))]
        + ([] if plain_ else [dict(cyl=[disc, 0.03], at=[0, 0, round(hh - 0.01, 2)], colour="#17181a")]),
        ["reaches 1.5 below the top face"],
        src="G4+END",
    )


round_key(
    "key_panel",
    "PANEL key, round",
    "#7d8389",
    1.7,
    "TOUCH, the same key, reads 1.7 on the end picture",
    6.81,
    "#ff2a35",
    ["red", "off"],
    [("G4", "plan"), ("KNOBS", "off, very close"), ("REAR", "lit red"), ("FLAT_P", "lit red, from above")],
    ["Black field without a sign. Early press pictures print RECORD over it; every sold unit seen here says PANEL."],
)
round_key(
    "key_touch",
    "TOUCH key, round",
    "#7d8389",
    1.7,
    "top edge on the end picture",
    6.81,
    "#3f6dff",
    ["blue", "off"],
    [("G4", "plan"), ("TOUCH", "lit blue, close"), ("END", "height"), ("REAR", "lit blue")],
    ["Black field without a sign."],
    "key_panel",
)
round_key(
    "key_pfl",
    "Headphone key, round",
    "#7d8389",
    1.7,
    "taken as PANEL and TOUCH; the front picture reads 1.0 to 1.7",
    6.81,
    "#ff9a1a",
    ["amber", "off"],
    [("G4", "plan and sign"), ("KNOBS", "both off, close"), ("FRONT", "lit amber"), ("LIT_M", "lit amber, from above")],
    ["The black field carries a headphone sign that lights with the rim."],
    "key_panel",
)
round_key(
    "key_black",
    "SEARCH and SHIFT key, round, black",
    "#1a1a1c",
    1.5,
    "judged against PANEL beside it",
    0,
    None,
    [],
    [
        ("G4", "plan"),
        ("KNOBS", "SEARCH 1 and SHIFT, close"),
        ("LIT_K", "SEARCH 2 and SHIFT, close"),
        ("REAR", "both SEARCH keys, height"),
    ],
    ["Plain black, not lit. SEARCH carries a white 1 or 2, SHIFT is blank."],
    plain_=True,
)


def slide(id, name, w, d, off, detail, refs):
    P.part(
        id,
        name,
        "switch",
        dict(
            w=T4(w, "opening"),
            d=T4(d, "opening"),
            h=est(1.6, "the metal button stands a little over the face; its side can be seen on the close photos", 0.7),
        ),
        dims=dict(
            opening_w=T4(w, "opening"),
            opening_d=T4(d, "opening"),
            opening_corner_r=T4(2.85, "round ends"),
            button_dia=photo(4.7, "FRONT", "metal button; 4.6 is drawn", 0.3),
            step=T4(2.9, "opening length minus its width", 0.5),
        ),
        look=dict(type="switch", style="slide", positions=2),
        material="metal button (est), black well",
        colour="#c4c5c6",
        finish="turned metal, light",
        motion=dict(
            kind="slide", axis="y" if d > w else "x", positions=2, travel_mm=T4(2.9, "opening length minus its width", 0.5)
        ),
        detail=detail,
        refs=refs,
        build=["Oval opening with round ends, dark inside.", "Round metal button with a small bevel."],
        unknown=["height of the button", "depth of the well"],
    )
    bodies(
        id,
        [
            dict(box=[w - 0.1, d - 0.1, 0.4], r=2.79, at=[0, 0, -2.6], colour=HOLE),
            dict(
                rz=[[0, -2.4], [2.35, -2.4], [2.35, 1.3], [2.05, 1.6], [0, 1.6]],
                at=[off[0], off[1], 0],
                colour="#c4c5c6",
                metal=True,
            ),
        ],
        ["height 1.6", "depth of the well 2.2"],
        src="G4+FRONT",
    )


slide(
    "switch_line",
    "LINE / PHONO switch",
    5.7,
    8.6,
    (0, -1.45),
    ["Drawn on LINE, the rear place."],
    [("G4", "opening"), ("KNOBS", "close"), ("TOUCH", "close"), ("FLAT", "from above")],
)
slide(
    "switch_reverse",
    "XFADE REV switch",
    8.61,
    6.1,
    (1.45, 0),
    ["Drawn on ON, the right place, as in the press pictures."],
    [("G4", "opening"), ("FRONT", "close"), ("CORNER", "very close"), ("METERS", "very close")],
)

# --- faders
P.part(
    "fader_well",
    "Channel fader well (part of the top moulding)",
    "plate",
    dict(w=T4(21.55, "well"), d=T4(64.53, "well"), h=est(3.4, "floor 1.2 under a well of 2.2", 0.8)),
    dims=dict(
        opening_w=T4(21.55, "well"),
        opening_d=T4(64.53, "well"),
        well_depth=C(2.2, "floor below the top face: 2.0 on the end picture's shadow line, 2.4 on the front picture", 0.5),
        ramp_l=T4(2.68, "slope at both ends"),
        slot_w=T4(2.5, "slot"),
        slot_y0=T4(159.95, "rear end of the slot"),
        slot_y1=T4(
            212.05, "front end of the slot, hidden by the cap in the drawing; taken as far from the middle as the rear end", 0.6
        ),
    ),
    look=dict(type="plate"),
    material="part of the upper case",
    colour="#171719",
    finish="as the top face",
    detail=[
        "A flat sunk field; both short ends rise in a slope, the long sides are upright.",
        "Listed by itself only for the build: in the real unit there is no joint.",
    ],
    refs=[("G4", "plan with the slopes"), ("CORNER", "right well, very close"), ("METERS", "both wells"), ("FLAT", "from above")],
    build=["Floor 2.2 mm below the top face with a slot.", "Slopes 2.7 mm long at the rear and front."],
    unknown=["thickness of the floor"],
)
bodies(
    "fader_well",
    [
        dict(box=[21.5, 64.48, 1.2], at=[0, 0, 0]),
        dict(side=[[-32.24, 1.1], [-32.24, 3.36], [-29.59, 1.2], [-29.59, 1.1]], w=21.5),
        dict(side=[[32.24, 1.1], [29.59, 1.1], [29.59, 1.2], [32.24, 3.36]], w=21.5),
        dict(box=[2.5, 52.1, 6], at=[0, 0, -2], cut=True),
        dict(box=[8, 58, 0.3], at=[0, 0, -0.3], colour=HOLE),
    ],
    ["thickness of the floor 1.2", "dark strip under the slot"],
)
CAPX = r2([[-9.52, 0.3], [-9.52, 1.6], [-9.25, 2.4], [-8.55, 11.6], [-8.35, 12.7], [-7.87, 13.35], [-7.4, 13.5]])
P.part(
    "fader_cap",
    "Channel fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=T4(19.05, "foot"),
            d=T4(13.03, "foot"),
            h=C(13.5, "top above the top face: 13.3 to 13.7 on the front picture, 14.0 on the end picture", 0.5),
            color="#171719",
            line=True,
            line_color=WHITE,
        )
    ),
    dims=dict(
        top_w=T4(15.79, "flat top"),
        top_d=T4(7.0, "flat top"),
        upper_d=T4(8.97, "under the round edge"),
        underside=C(0.3, "lower edge above the top face; it hovers over the floor of the well", 0.5),
        line_w=T4(1.0, "white line"),
    ),
    look=dict(type="channel_fader"),
    material="plastic (est)",
    colour="#171719",
    finish="satin black, white line",
    motion=dict(kind="slide", axis="y", travel_mm=T4(45.1, "first to last moulded line beside the well", 0.4)),
    detail=[
        "Front and rear are hollow curves: narrow at the top, wide at the foot.",
        "A white line runs across the top and down both ends to the foot.",
        "Drawn at the lower end of its way, the right one near the upper end, as in the press pictures.",
    ],
    refs=[
        ("G4", "plan"),
        ("CORNER", "very close"),
        ("REAL", "both caps"),
        ("END", "side outline of both caps"),
        ("FRONT", "front face"),
    ],
    build=[
        "Body that both outlines share (front and side).",
        "Round the upper edges.",
        "White line over the top and both ends.",
        "Metal stem into the slot.",
    ],
    unknown=["stem"],
)
CAPY = r2(
    [
        [-6.52, 0.3],
        [-6.52, 1.5],
        [-6.2, 2.3],
        [-5.5, 4.0],
        [-5.0, 6.2],
        [-4.7, 8.6],
        [-4.52, 11.4],
        [-4.45, 12.6],
        [-4.1, 13.25],
        [-3.5, 13.5],
    ]
)
SHELL = [dict(side=CAPY + flip(CAPY), w=24)]
bodies(
    "fader_cap",
    [
        dict(pts=CAPX + flip(CAPX), d=16, within=SHELL),
        dict(
            pts=r2(
                [[a - 0.04 if a < 0 else a, b + 0.04] for a, b in CAPX[1:]]
                + [[-a + 0.04, b + 0.04] for a, b in CAPX[:0:-1]]
                + [[8.6, 1.6], [7.5, 12.5], [-7.5, 12.5], [-8.6, 1.6]]
            ),
            d=1.0,
            colour=WHITE,
        ),
        dict(box=[1.2, 5.0, 4.5], at=[0, 0, -4.0], colour="#9a9b9d", metal=True),
    ],
    ["the curve between foot and top edge is judged by eye from the end picture", "stem 1.2 x 5"],
    src="G4+END+FRONT",
    tol=0.5,
    base="top face",
)
P.part(
    "crossfader_plate",
    "Crossfader plate",
    "plate",
    dict(
        w=T4(92.2, "plate, inner line"),
        d=T4(21.55, "plate, inner line"),
        h=est(2.0, "only its face is seen", 0.7),
        corner_r=T4(3.0, "plate"),
    ),
    dims=dict(
        opening_w=T4(92.65, "outer line"),
        opening_d=T4(22.0, "outer line"),
        opening_corner_r=T4(3.2, "outer line"),
        slot_w=T4(56.12, "slot"),
        slot_d=T4(3.41, "slot"),
        inner_slot_d=T4(2.0, "second line in the slot"),
        gap=T4(0.22, "dark line all round"),
    ),
    look=dict(type="plate"),
    material="black metal or plastic (est)",
    colour="#1a1a1c",
    finish="matt black, white print",
    detail=[
        "Flush with the top face, set off by a fine dark line. It can be taken off to change the crossfader.",
        "Four black countersunk screws hold it; the guide's drawing leaves them out.",
    ],
    refs=[
        ("G4", "outline, slot and two lines"),
        ("CORNER", "very close with two screws"),
        ("METERS", "very close with the slot"),
        ("FLAT", "all four screws"),
    ],
    build=[
        "Rounded plate in an opening 0.22 mm larger on every side.",
        "Slot 56.1 x 3.4 mm.",
        "Four countersunk holes.",
        "White lines beside the slot.",
    ],
    unknown=["thickness", "material"],
)
PS = [26.1, 34.3, 98.7, 107.2]
bodies(
    "crossfader_plate",
    [dict(box=[92.2, 21.55, 2.0], r=3.0), dict(box=[56.12, 3.41, 6], r=0.3, at=[0, 0, -2], cut=True)]
    + [dict(rz=[[0, -1], [1.7, -1], [1.7, 0.4], [3.3, 1.75], [3.3, 3], [0, 3]], at=[cx(x), -0.2, 0], cut=True) for x in PS]
    + [dict(box=[60, 8, 0.3], at=[0, 0, -0.4], colour=HOLE)],
    ["thickness 2.0", "dark strip under the slot"],
)
P.part(
    "plate_screw",
    "Countersunk screw of the crossfader plate",
    "screw",
    dict(dia=photo(6.2, "FLAT+CORNER", "flat head; with its dark rim 6.7", 0.5), h=est(1.6, "usual height of such a head", 0.4)),
    dims=dict(
        socket_w=photo(2.2, "CORNER", "recess with several points", 0.4),
        countersink_dia=photo(6.7, "FLAT", "dark rim round the head", 0.4),
    ),
    look=dict(type="screw"),
    material="black steel (est)",
    colour="#1c1c1e",
    finish="satin black",
    detail=["Flat head, level with the plate. The recess looks like a small star or hexagon."],
    refs=[("CORNER", "two screws very close"), ("METERS", "two screws very close"), ("FLAT", "all four")],
    build=["Cone head with a six-sided recess 1 mm deep."],
    unknown=["thread", "exact shape of the recess"],
)
bodies(
    "plate_screw",
    [
        dict(rz=[[0, 0], [1.5, 0], [3.1, 1.4], [3.1, 1.6], [0, 1.6]]),
        dict(xy=r2([[1.27 * cos(60 * i), 1.27 * sin(60 * i)] for i in range(6)]), h=2, at=[0, 0, 0.6], cut=True),
        dict(cyl=[2.6, 0.1], at=[0, 0, 0.55], colour=HOLE),
    ],
    ["recess 1.0 deep, taken as a hexagon", "cone"],
    c="photo",
    src="CORNER+FLAT",
    tol=0.4,
)
XX = [[-4.55, 1.4], [-4.5, 2.0], [-3.35, 14.9], [-3.1, 15.6], [-2.6, 16.0]]
XY = [[-10.02, 1.4], [-10.0, 2.0], [-9.62, 14.9], [-9.45, 15.6], [-9.0, 16.0]]
P.part(
    "crossfader_cap",
    "Crossfader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=T4(9.1, "foot, from left to right"),
            d=T4(20.04, "foot, from rear to front"),
            h=C(16.0, "top above the plate; 15.9 to 16.2 on front and end picture", 0.4),
            color="#171719",
            line=True,
            line_color="#c4202c",
        )
    ),
    dims=dict(
        top_w=T4(6.4, "top"),
        top_d=T4(18.8, "top"),
        underside=C(1.4, "gap between cap and plate: 1.3 on the front picture, 2.3 on the end picture", 0.6),
        groove_w=T4(2.0, "groove at both ends of the top"),
        groove_l=T4(4.54, "groove at both ends of the top"),
        red_w=T4(1.0, "red line in the grooves"),
    ),
    look=dict(type="crossfader", shape="blade"),
    material="plastic (est)",
    colour="#171719",
    finish="satin black, red inlay",
    motion=dict(
        kind="slide",
        axis="x",
        travel_mm=est(45, "as the channel faders; the slot is 56.1 long and the cap 9.1 wide, so 45 to 47 fit", 2),
    ),
    detail=[
        "A tall narrow blade, thinner at the top, its long side pointing to the player.",
        "A groove runs down the middle of the front and rear face and 4.5 mm into the top at both ends; a red line lies in it.",
    ],
    refs=[
        ("G4", "plan"),
        ("FRONT", "front face, large"),
        ("REAL", "at an angle"),
        ("METERS", "very close from above"),
        ("CORNER", "side face"),
    ],
    build=[
        "Body that both outlines share.",
        "Cut the grooves and lay a red strip 1 mm wide into them.",
        "Metal stem into the slot.",
    ],
    unknown=["depth of the grooves", "stem"],
)
RSTR = lambda s: dict(
    side=r2(
        [[s * 9.4, 1.6], [s * 9.03, 14.4], [s * 9.03, 15.0], [s * 5.5, 15.4], [s * 5.5, 14.0], [s * 8.2, 13.6], [s * 8.4, 1.6]]
    ),
    w=1.0,
    colour="#c4202c",
)
bodies(
    "crossfader_cap",
    [dict(pts=r2(XX + flip(XX)), d=24, within=[dict(side=r2(XY + flip(XY)), w=14)])]
    + [dict(box=[2.0, 4.54, 3], r=0.9, at=[0, s * 7.2, 15.2], cut=True) for s in (-1, 1)]
    + [dict(box=[1.3, 1.6, 20], at=[0, s * 10.0, 0], cut=True) for s in (-1, 1)]
    + [RSTR(-1), RSTR(1), dict(box=[4.0, 1.2, 5.5], at=[0, 0, -4.0], colour="#9a9b9d", metal=True)],
    ["grooves about 0.8 deep", "stem 4 x 1.2"],
    src="G4+FRONT",
    tol=0.4,
    base="crossfader plate",
)

# --- meters
LEDS = ["#ff2f3a", "#ffc23a", "#35d04a", "#35d04a", "#35d04a"]
P.part(
    "meter",
    "Level meter: recess with five windows",
    "led",
    dict(w=T4(5.86, "recess"), d=T4(36.88, "recess"), h=est(2.2, "body of the recess", 0.7)),
    dims=dict(
        opening_w=T4(5.86, "recess"),
        opening_d=T4(36.88, "recess"),
        floor_w=T4(3.66, "flat floor"),
        floor_d=T4(34.67, "flat floor"),
        depth=est(1.1, "the bevel is 1.1 wide all round; taken as 45 degrees", 0.5),
        window_w=T4(2.12, "window"),
        window_d=T4(5.08, "window"),
        pitch=T4(7.01, "window to window"),
    ),
    look=dict(type="led_meter", style="led_meter", orientation="vertical"),
    material="part of the upper case, translucent windows",
    colour="#141415 recess, #5d6670 windows off",
    finish="matt black; windows dull blue-grey when off",
    light=dict(colours=LEDS, where="each window", states=["on", "off"], source="LIT_M"),
    detail=[
        "From the rear: one red, one yellow, three green windows. Two single meters for the channels, a pair for the master.",
        "The review unit shows yellow-green where the press pictures show green.",
    ],
    refs=[("G4", "recess and windows"), ("METERS", "very close, partly lit"), ("LIT_M", "all lit"), ("FRONT", "at an angle")],
    build=["Recess with a bevel all round.", "Five flat windows level with its floor."],
    unknown=["depth of the recess"],
)
bodies(
    "meter",
    [dict(box=[5.82, 36.84, 2.2]), dict(inset=[[1.1, 1.1], [0, 2.2], [0, 3.0]], w=5.83, d=36.85, r=0.1, cut=True)]
    + [dict(box=[2.12, 5.08, 0.3], at=[0, round(-14.025 + 7.0125 * i, 2), 0.85], colour=c, glow=0.9) for i, c in enumerate(LEDS)],
    ["depth 1.1"],
)

# --- rear and front wall
std = lambda v, id, how, tol=0.2: Num(v, "pub", "std:" + id, tol, how)
P.part(
    "socket_panel",
    "Black panel behind the rear sockets",
    "panel",
    dict(
        w=photo(116.9, "REAR", "fine line all round", 0.5),
        hgt=photo(14.2, "REAR", "from the fine line under the bevel to the joint", 0.5),
        protrude=est(-0.2, "looks level or a little sunk", 0.3),
    ),
    look=dict(type="panel"),
    material="black plastic (est)",
    colour="#131314",
    finish="smooth satin black",
    detail=[
        "A separate flat strip let into the rear wall; it carries every socket. It has no lettering: the words are printed on the top face."
    ],
    refs=[("REAR", "large"), ("REAL_R", "real unit"), ("LIT_R", "close")],
    build=["Flat strip in the opening of the rear wall with one hole per socket."],
    unknown=["thickness"],
)
bodies(
    "socket_panel",
    [
        dict(
            xy=[[-58.45, -7.1], [58.45, -7.1], [58.45, 7.1], [-58.45, 7.1]],
            holes=[[[41.0, -6.45], [55.2, -6.45], [55.2, 6.05], [41.0, 6.05]]],
            h=1.6,
            at=[0, 0, -1.8],
        )
    ],
    [
        "thickness 1.6",
        "0.2 behind the wall",
        "opening for the USB socket: as large as the black rim round its shell (local x is seen from the rear: 66.1 - 18.0)",
    ],
    c="photo",
    src="REAR",
    tol=0.5,
)
KY, USBB, MINI, KEN = "rca_jack_pcb_single_kycon_klpx", "usb_b_receptacle", "jack_3_5_plain_samesky_sj1_353", "kensington_slot"
GOLD = "#c9a04a"
for id, name, c in (("rca_red", "RCA socket, red (right)", "#cf2029"), ("rca_white", "RCA socket, white (left)", "#ecece9")):
    P.part(
        id,
        name,
        "socket",
        dict(dia=T4(8.32, "barrel; 8.15 on the rear picture"), protrude=T4(7.11, "front rim behind the rear wall")),
        dims=dict(
            insert_dia=photo(5.6, "REAR", "coloured plastic", 0.3),
            hole_dia=photo(3.1, "REAR", "hole for the pin", 0.3),
            collar_dia=T4(8.62, "line at the wall"),
        ),
        look=dict(type="socket", style=id),
        material="gold-plated barrel, coloured plastic insert",
        colour=c,
        finish="bright gold",
        detail=["The front rim is round; a black gap runs round the barrel at the panel."],
        refs=[("G4", "plan of all six"), ("REAR", "large"), ("REAL_R", "real unit"), ("LIT_R", "close")],
        build=["Gold barrel with a round front rim, coloured insert with a hole."],
        standard=KY,
        **({"same_as": "rca_red"} if id == "rca_white" else {}),
    )
    bodies(
        id,
        [
            dict(rz=[[1.55, -2], [2.8, -2], [2.8, 6.8], [2.4, 7.0], [1.55, 6.6], [1.55, -2]], colour=c),
            dict(
                rz=[
                    [2.8, -2],
                    [4.31, -2],
                    [4.31, 0.3],
                    [4.16, 0.4],
                    [4.16, 6.3],
                    [4.0, 6.85],
                    [3.6, 7.11],
                    [3.1, 7.05],
                    [2.8, 6.8],
                    [2.8, -2],
                ],
                colour=GOLD,
                metal=True,
            ),
            dict(cyl=[3.2, 0.5], at=[0, 0, -1.9], colour=HOLE),
        ],
        ["depth of the hole"],
        src="G4+REAR",
        base="face of the rear wall",
    )


def knurl(n, r, z0, z1, c):
    return [
        dict(
            box=[0.45, 0.5, round(z1 - z0, 2)],
            at=[round(r * sin(360 * i / n), 3), round(-r * cos(360 * i / n), 3), z0],
            turn=round(360 * i / n, 1),
            colour=c,
            metal=True,
        )
        for i in range(n)
    ]


P.part(
    "ground",
    "Ground terminal",
    "terminal",
    dict(
        dia=photo(8.5, "REAR", "black knurled ring at the panel", 0.4),
        protrude=photo(
            10.0,
            "FLAT+ANGLE",
            "flat end behind the wall as pictured, a little turned out: 10.2 and 9.9 against the sockets beside it; the drawing shows it turned in, 8.04; the published depth would give 11.4",
            0.8,
        ),
    ),
    dims=dict(
        screw_dia=photo(8.0, "REAR", "knurled steel screw head", 0.3),
        head_l=photo(3.9, "FLAT+ANGLE", "knurled steel screw head: 4.0 and 3.7", 0.5),
        neck_dia=photo(6.4, "REAR", "bright neck", 0.4),
        ring_l=T4(3.03, "black ring", 0.5),
        knurls=est(40, "fine knurl, not counted", 10),
    ),
    look=dict(type="terminal", style="gnd"),
    material="steel screw, black ring (est)",
    colour="#a9a7a2",
    finish="dull turned end face, knurled edge",
    motion=dict(kind="screw", axis="y"),
    detail=[
        "A black knurled ring at the panel, a bright neck, then a steel screw head with a fine knurl and a flat end.",
        "The unit photographed from below has a small round hole in the middle of that end.",
        "The drawing shows a head of 5.5 mm; every picture shows 8 mm.",
    ],
    refs=[("REAR", "large"), ("REAL_R", "real unit"), ("UNDER", "from below"), ("LIT_R", "close"), ("G4", "place")],
    build=["Turned ring, neck and head with a fine knurl."],
    unknown=["thread"],
)
bodies(
    "ground",
    [
        dict(rz=[[0, -1.5], [4.0, -1.5], [4.0, 3.03], [0, 3.03]], colour="#141415"),
        dict(rz=[[0, 3], [3.2, 3], [3.2, 6.1], [3.75, 6.1], [3.75, 9.7], [3.5, 10.0], [0, 10.0]], colour="#b3b1ac", metal=True),
    ]
    + knurl(40, 4.0, 0.1, 2.9, "#1a1a1b")
    + knurl(40, 3.75, 6.2, 9.7, "#8d8b87"),
    ["number of knurls"],
    c="photo",
    src="REAR+FLAT",
    tol=0.6,
    base="face of the rear wall",
)
P.part(
    "usb_b",
    "USB socket, type B",
    "socket",
    dict(
        w=photo(12.9, "REAR", "metal shell; 13.5 at its upper flange, 12.3 below", 0.6),
        hgt=photo(11.2, "REAR", "metal shell", 0.5),
        protrude=photo(0.2, "REAR", "level with the wall; drawn 0.4 behind it", 0.4),
    ),
    dims=dict(
        recess_w=photo(14.2, "REAR", "black rim round the shell; drawn 13.2", 0.6),
        recess_h=photo(12.5, "REAR", "black rim round the shell", 0.5),
        hole_w=std(8.45, USBB, "USB 2.0 standard; 9.6 with its bevel on the picture", 0.1),
        hole_h=std(7.78, USBB, "USB 2.0 standard; 8.4 with its bevel on the picture", 0.1),
    ),
    look=dict(type="socket", style="usb_b"),
    material="steel shell, orange plastic inside",
    colour="#c9c8c4",
    finish="plated shell, bright orange inside",
    detail=["The plastic inside is bright orange, the tongue too.", "The two upper corners of the mouth are cut."],
    refs=[("REAR", "large"), ("REAL_R", "real unit"), ("G4", "place")],
    build=["Metal shell level with the panel, D-shaped mouth, orange tongue."],
    standard=USBB,
)
bodies(
    "usb_b",
    [
        dict(
            xy=[[-7.1, -6.25], [7.1, -6.25], [7.1, 6.25], [-7.1, 6.25]],
            holes=[[[-6.5, -5.65], [6.5, -5.65], [6.5, 5.65], [-6.5, 5.65]]],
            h=0.3,
            at=[0, 0, -0.15],
            colour="#0d0d0e",
        ),
        dict(
            xy=[[-6.45, -5.6], [6.45, -5.6], [6.45, 5.6], [-6.45, 5.6]],
            holes=[[[-4.6, 4.1], [-4.6, -2.3], [-2.9, -4.1], [2.9, -4.1], [4.6, -2.3], [4.6, 4.1]]],
            h=9.2,
            at=[0, 0, -9],
            colour="#c9c8c4",
            metal=True,
        ),
        dict(box=[12.6, 10.9, 0.4], at=[0, 0, -9.2], colour="#b84a12"),
        dict(box=[5.8, 3.1, 8.2], at=[0, -0.8, -8.9], colour="#f58220"),
    ],
    ["depth of the mouth"],
    c="photo",
    src="REAR",
    tol=0.5,
    base="face of the rear wall; y down",
)
P.part(
    "jack_mini",
    "3.5 mm headphone socket",
    "socket",
    dict(
        dia=photo(7.3, "G4+FRONT", "ring: lines of 6.6 and 7.5 in the drawing, 7.1 to 7.9 on the front picture", 0.5),
        protrude=photo(0.2, "CORNER", "about level with the wall", 0.3),
    ),
    dims=dict(hole_dia=std(3.6, MINI, "plug 3.5 mm; 4.0 with its bevel on the front picture", 0.15)),
    look=dict(type="socket", style="jack_3_5"),
    material="black plastic (est)",
    colour="#19191b",
    finish="satin black",
    detail=["A black ring in a round opening of the front wall. Its sign is printed on the top face."],
    refs=[("CORNER", "very close"), ("FRONT", "large"), ("REAL_F", "real unit")],
    build=["Black ring with a dark hole, level with the wall."],
    standard=MINI,
)
bodies(
    "jack_mini",
    [
        dict(rz=[[1.8, -6], [3.65, -6], [3.65, 0], [3.5, 0.2], [2.3, 0.2], [1.8, -0.4], [1.8, -6]], colour="#19191b"),
        dict(cyl=[3.8, 0.5], at=[0, 0, -6.2], colour=HOLE),
    ],
    ["depth"],
    c="photo",
    src="FRONT+CORNER",
    tol=0.4,
    base="face of the front wall",
)
P.part(
    "curve_knob",
    "XFADE CURVE knob on the front wall",
    "knob",
    dict(
        dia=T4(10.52, "knob"), protrude=T4(10.59, "flat end before the front wall"), top_dia=T4(8.52, "flat end inside the bevel")
    ),
    dims=dict(
        bevel=T4(1.0, "bevel at the front"),
        pointer_w=T4(1.0, "white line"),
        pointer_l=photo(3.7, "FRONT", "white line on the end face, over the bevel", 0.5),
        knurls=est(60, "fine upright knurl, not counted", 20),
    ),
    look=dict(type="knob", style="pointer", cap_color="#1c1c1e", body_color="#161618", pointer_color=WHITE),
    material="plastic (est)",
    colour="#1a1a1c",
    finish="satin black, finely knurled side",
    motion=dict(
        kind="rotate",
        axis="y",
        range_deg=pub(270, "G23", "one of the three plain knobs is not named by the guide's table; taken as the others", 30),
    ),
    detail=[
        "A plain round knob with a very fine knurl and a bevelled front.",
        "The white line starts at the edge and ends before the middle.",
    ],
    refs=[("FRONT", "large"), ("REAL_F", "real unit, close"), ("G4", "plan"), ("END", "side outline")],
    build=["Turned knob with a bevel of 1 mm and a fine knurl.", "White line on the end face."],
    unknown=["shaft"],
)
bodies(
    "curve_knob",
    [dict(rz=[[0, 0.3], [5.0, 0.3], [5.0, 9.4], [4.26, 10.59], [0, 10.59]], colour="#1a1a1c")]
    + knurl(60, 5.03, 0.5, 9.4, "#161618")
    + [dict(box=[1.0, 3.5, 0.06], at=[0, -2.5, 10.57], colour=WHITE), dict(cyl=[3.0, 1.5], at=[0, 0, -1.0], colour="#101011")],
    ["number of knurls", "gap of 0.3 to the wall"],
    src="G4+FRONT",
    base="face of the front wall",
)
for s in P.parts["curve_knob"]["profile"]["solids"][1:61]:
    s.pop("metal", None)
P.part(
    "lock_slot",
    "Security lock slot",
    "socket",
    dict(w=E(3.0, "opening, along the wall"), hgt=E(6.85, "opening, upright"), protrude=est(0.02, "an opening", 0.1)),
    dims=dict(slot_w=std(7.0, KEN, "standard opening", 0.3), slot_h=std(3.0, KEN, "standard opening", 0.3)),
    look=dict(type="socket", style="kensington"),
    material="opening in the upper half",
    colour=HOLE,
    finish="dark opening",
    detail=["The usual slot, standing upright, with round corners. No sign beside it."],
    refs=[("END", "place and size"), ("CORNER", "real unit, close")],
    build=["Slot 3.0 x 6.9 mm with round corners in the right wall."],
    standard=KEN,
)
bodies(
    "lock_slot",
    [dict(box=[3.0, 6.85, 0.3], r=1.0, at=[0, 0, -2.5], colour=HOLE)],
    ["dark floor 2.5 behind the wall"],
    c="photo",
    src="END",
    tol=0.3,
    base="face of the right wall",
)

# ---- 4. places -----------------------------------------------------------------------------------------------------------
M = lambda v, tol=0.15: T4(v, "middle", tol)
P.place("lower_case", "case.lower", W / 2, D / 2, 0)
P.place("upper_walls", "case.upper", W / 2, D / 2, 0)
P.place("top_cover", "case.top", W / 2, D / 2, H - COVER)
for n, x, y in FEET:
    P.place("foot", f"foot.{n}", U(x), U(y), 0)
for i, (x, y) in enumerate(SCREWS, 1):
    P.place("case_screw", f"bottom.screw_{i}", U(x), U(y), FOOT + est(7.0, "deep in its well", 3.0), face="bottom")
P.place("label_barcode", "bottom.label_barcode", U(66.0), U(95.1), FOOT, face="bottom")
P.place("label_caution", "bottom.label_caution", U(66.6), U(149.1), FOOT, face="bottom")
P.place("sticker", "top.sticker", photo(125.0, "FLAT", "middle", 0.5), photo(236.0, "FLAT", "middle", 0.5), H)
SID = (("1", 22.41, "channel_1", 51.45, 43.45, 43.95), ("2", 110.55, "channel_2", 81.5, 89.52, 89.05))
P.put(
    "browse_knob",
    "browse",
    (M(66.50), M(27.67)),
    "browser",
    "Browse: turn to scroll, push to open, touch to see the library",
    label="BROWSE",
    manual_ref="1",
)
P.put(
    "key_panel",
    "panel",
    (M(16.40), M(23.16)),
    "browser",
    "Panel: shows and hides the windows of the program",
    label="PANEL",
    light="#ff2a35",
    manual_ref="p5",
)
P.put(
    "key_touch",
    "touch",
    (M(116.63), M(23.16)),
    "browser",
    "Touch: switches the touch function of the knobs",
    label="TOUCH",
    light="#3f6dff",
    manual_ref="p5",
)
P.put(
    "key_black",
    "shift",
    (M(66.50), M(47.21)),
    "browser",
    "Shift: second function of other controls",
    sublabel="SHIFT",
    manual_ref="p5",
)
for n, kx, ch, tx, lx, px in SID:
    P.put(
        "key_black",
        f"{ch}.search",
        (M(38.44 if n == "1" else 94.54), M(23.16)),
        ch,
        f"Search, deck {n}",
        label="SEARCH",
        sublabel="DVS",
        cap_label=n,
        manual_ref="p5",
    )
    P.put(
        "key_load",
        f"{ch}.load",
        (M(lx), M(37.69)),
        ch,
        f"Load the chosen track into deck {n}",
        cap_label=f"LOAD {n}",
        light="#2a7bff",
        manual_ref="p5",
    )
    P.put(
        "gain_knob",
        f"{ch}.gain",
        (M(kx), M(37.69)),
        ch,
        f"Gain, channel {n}; with shift: pitch",
        label="PITCH",
        sublabel="GAIN",
        manual_ref="p5",
    )
    P.put(
        "switch_line",
        f"{ch}.line_phono",
        (M(9.33 if n == "1" else 123.70), M(39.43)),
        ch,
        f"Line or phono, input {n}",
        label="LINE",
        sublabel="PHONO",
        manual_ref="p5",
    )
    for k, y, name in (("treble", 60.74, "TREBLE"), ("mid", 83.79, "MID"), ("bass", 106.83, "BASS")):
        P.put("eq_knob", f"{ch}.{k}", (M(kx), M(y)), ch, f"{name.capitalize()}, channel {n}", sublabel=name, manual_ref="p5")
    P.put("filter_knob", f"{ch}.filter", (M(kx), M(131.88)), ch, f"Filter, channel {n}", sublabel="FILTER", manual_ref="p5")
    for k, y, name, cap in (
        ("sync", 60.71, "Sync, with shift: sync off", "SYNC"),
        ("cue", 83.76, "Cue, with shift: back to the start", "CUE"),
        ("play", 106.80, "Play / pause, with shift: stutter", None),
    ):
        P.put(
            "key_deck",
            f"{ch}.{k}",
            (M(tx), M(y)),
            ch,
            f"{name}, deck {n}",
            light="#ff9a1a",
            manual_ref="p5",
            **(
                {"cap_label": cap}
                if cap
                else {"function": "play / pause", "note": "the sign on the cap is the printed icon play / pause"}
            ),
        )
    P.put(
        "key_pfl",
        f"{ch}.pfl",
        (M(px), M(159.49)),
        ch,
        f"Headphone cue, channel {n}",
        cap_icon="headphones",
        sublabel=n,
        light="#ff9a1a",
        manual_ref="p5",
    )
    P.place("fader_well", f"{ch}.well", M(kx), M(186.0), H - 3.4)
    P.put(
        "fader_cap",
        f"{ch}.fader",
        (M(kx), photo(203.0 if n == "1" else 171.0, "FRONT+END", "where it stands on the pictures; it moves", 1.5)),
        ch,
        f"Channel fader {n}",
        slot=dict(x=kx, y0=159.95, y1=212.05, w=2.5),
        travel_mm=45,
        manual_ref="p5",
    )
    P.put(
        "meter",
        f"{ch}.meter",
        (M(px), M(193.54)),
        ch,
        f"Level, channel {n}",
        leds=dict(count=5, pitch=7.01, y0=179.79, w=2.12, d=5.08, shape="rect", columns=[px], colors=LEDS, lit=5),
        manual_ref="p5",
    )
for k, x in (("left", 62.49), ("right", 70.51)):
    P.put(
        "meter",
        f"master.meter_{k}",
        (M(x), M(193.54)),
        "master",
        f"Master level, {k}",
        leds=dict(count=5, pitch=7.01, y0=179.79, w=2.12, d=5.08, shape="rect", columns=[x], colors=LEDS, lit=5),
        manual_ref="p5",
    )
P.put(
    "cue_knob",
    "master.cue_mix",
    (M(51.47), M(134.89)),
    "master",
    "Cue mix: cue or master in the headphones",
    sublabel="CUE MIX",
    manual_ref="p5",
)
P.put(
    "cue_knob",
    "master.cue_gain",
    (M(81.53), M(134.89)),
    "master",
    "Cue gain: headphone level",
    sublabel="CUE GAIN",
    manual_ref="p5",
)
P.put("cue_knob", "master.level", (M(66.50), M(159.49)), "master", "Master level", sublabel="MASTER", manual_ref="p5")
P.put(
    "switch_reverse",
    "crossfader.reverse",
    (M(66.50), M(217.9)),
    "crossfader",
    "Crossfader reverse",
    label="XFADE REV",
    manual_ref="p6",
)
P.place("crossfader_plate", "crossfader.plate", M(66.50), M(237.60), H - 2.0)
for i, x in enumerate(PS, 1):
    P.place(
        "plate_screw",
        f"crossfader.screw_{i}",
        photo(x, "FLAT+ANGLE", "middle of the head", 0.4),
        photo(237.4, "FLAT+ANGLE", "middle of the head", 0.4),
        H - 1.7,
        face="top",
    )
P.put(
    "crossfader_cap",
    "crossfader",
    (M(66.50), M(237.60)),
    "crossfader",
    "Crossfader",
    slot=dict(y=237.6, x0=38.44, x1=94.56, w=3.41),
    travel_mm=45,
    manual_ref="p6",
)
AX = H - photo(8.6, "END+REAR", "axis of the sockets below the top face: 8.57 on the end picture, 8.5 on the rear picture", 0.4)
P.place(
    "socket_panel",
    "rear.panel",
    photo(66.1, "REAR", "middle", 0.5),
    0,
    H - photo(10.1, "REAR", "middle below the top face", 0.5),
    face="rear",
)
for k, x, part, name in (
    ("out_left", 31.93, "rca_white", "Output, left"),
    ("out_right", 47.0, "rca_red", "Output, right"),
    ("in1_left", 73.05, "rca_white", "Input 1, left"),
    ("in1_right", 88.05, "rca_red", "Input 1, right"),
    ("in2_left", 103.1, "rca_white", "Input 2, left"),
    ("in2_right", 118.1, "rca_red", "Input 2, right"),
):
    P.put(part, f"rear.{k}", (T4(x, "axis"), AX), "rear", f"{name}, RCA", face="rear", manual_ref="p6")
P.put(
    "ground",
    "rear.ground",
    (
        T4(59.99, "axis"),
        H
        - photo(
            9.5,
            "REAR",
            "axis below the top face, from the middle of the end face: 9.2 to 9.8, depending on how far the screw is turned out",
            0.7,
        ),
    ),
    "rear",
    "Ground for turntables",
    face="rear",
    manual_ref="p6",
)
P.put(
    "usb_b",
    "rear.usb",
    (
        photo(18.0, "G4+REAR", "middle: drawn 18.4, rear picture 17.7", 0.4),
        H - photo(9.9, "REAR", "middle below the top face", 0.4),
    ),
    "rear",
    "USB to the computer, also the power supply",
    face="rear",
    manual_ref="p6",
)
P.put(
    "curve_knob",
    "front.curve",
    (
        T4(14.4, "axis; the front picture reads 13.7 to 14.0", 0.5),
        H - photo(9.4, "FRONT+END", "axis below the top face: 9.0 to 9.3 on the front picture, 10.2 on the end picture", 0.8),
    ),
    "front",
    "Crossfader curve",
    face="front",
    manual_ref="p6",
)
P.put(
    "jack_mini",
    "front.phones",
    (T4(117.6, "axis; the front picture reads 118.3", 0.5), H - photo(9.3, "FRONT", "axis below the top face", 0.5)),
    "front",
    "Headphones, 3.5 mm",
    face="front",
    manual_ref="p6",
)
P.put(
    "lock_slot",
    "right.lock",
    (E(176.8, "middle, from the rear edge", 0.4), H - E(9.6, "middle below the top face")),
    "right",
    "Security lock slot",
    face="right",
    manual_ref="p6",
)

# ---- 5. printing ---------------------------------------------------------------------------------------------------------
REDP = "#c8323a"
t = lambda s, *b, **k: P.text(s, list(b), "G4", color=k.pop("color", WHITE), **k)
for a in (
    ("USB", 15.90, 3.51, 20.41, 5.23),
    ("OUTPUT", 34.27, 3.50, 43.45, 5.23),
    ("INPUT", 92.50, 3.52, 99.11, 5.21),
    ("BROWSE", 59.35, 12.98, 73.54, 15.46),
    ("PANEL", 12.01, 15.62, 21.03, 17.74),
    ("SEARCH", 32.11, 15.62, 44.14, 17.84),
    ("SEARCH", 88.67, 15.62, 100.70, 17.84),
    ("TOUCH", 110.86, 15.26, 121.02, 17.49),
    ("LINE", 6.88, 31.68, 11.70, 33.33),
    ("LINE", 121.47, 31.68, 126.28, 33.33),
    ("PHONO", 6.88, 45.67, 15.05, 47.40),
    ("PHONO", 118.11, 45.67, 126.27, 47.40),
    ("GAIN", 18.86, 45.82, 25.84, 48.04),
    ("GAIN", 107.04, 45.82, 114.02, 48.04),
    ("TREBLE", 16.69, 70.25, 28.0, 72.37),
    ("TREBLE", 104.88, 70.25, 116.19, 72.37),
    ("MID", 19.74, 93.30, 24.95, 95.42),
    ("MID", 107.92, 93.30, 113.14, 95.42),
    ("BASS", 18.51, 116.29, 26.18, 118.51),
    ("BASS", 106.69, 116.29, 114.37, 118.51),
    ("FILTER", 16.60, 144.24, 28.09, 146.83),
    ("FILTER", 104.79, 144.24, 116.28, 146.83),
    ("CUE MIX", 45.53, 144.61, 57.74, 146.83),
    ("CUE GAIN", 75.0, 144.61, 88.96, 146.83),
    ("MASTER", 60.81, 168.13, 72.86, 170.35),
    ("OFF", 60.07, 221.36, 64.40, 223.09),
    ("ON", 69.53, 221.36, 72.72, 223.09),
    ("XFADE REV", 60.11, 223.93, 72.89, 225.58),
    ("XFADE", 9.03, 243.05, 18.57, 245.17),
    ("CURVE", 8.93, 245.83, 18.79, 248.05),
):
    t(*a)
for a in (
    ("PITCH", 19.09, 28.03, 26.29, 30.03),
    ("PITCH", 106.78, 28.03, 113.99, 30.03),
    ("DVS", 35.34, 28.30, 40.75, 30.52),
    ("DVS", 91.91, 28.30, 97.31, 30.52),
    ("SHIFT", 62.39, 52.69, 70.61, 54.91),
    ("SYNC", 62.48, 58.21, 70.35, 60.44),
    ("OFF", 63.63, 61.52, 69.19, 63.74),
    ("STTR", 62.65, 105.60, 70.13, 107.82),
):
    t(*a, color=REDP)
P.print(
    "printed_icon",
    [63.31, 82.21, 69.91, 85.25],
    "G4",
    icon="back to the start: bar and two triangles",
    outlines=[
        [[63.31, 82.21], [64.1, 82.21], [64.1, 85.25], [63.31, 85.25]],
        [[67.01, 85.25], [64.04, 83.73], [67.01, 82.21]],
        [[69.91, 85.25], [66.94, 83.73], [69.91, 82.21]],
    ],
    color=REDP,
)
for s, x, y in (
    ("1", 80.48, 4.37),
    ("2", 110.97, 4.37),
    ("1", 9.17, 50.57),
    ("2", 123.97, 50.57),
    ("1", 44.04, 169.75),
    ("2", 89.14, 169.75),
):
    b = 3.0 if y > 160 else 1.5 if y < 10 else 1.75
    k = b / 3.0
    P.print(
        "printed_frame",
        [round(x - b, 2), round(y - b, 2), round(x + b, 2), round(y + b, 2)],
        "G4",
        line_mm=round(0.42 * k + 0.02, 2),
        corner_r=round(1.0 * k, 2),
        color=WHITE,
    )
    t(
        s,
        round(x - (0.6 if s == "1" else 0.95) * k * 1.1, 2),
        round(y - 1.88 * k, 2),
        round(x + (0.45 if s == "1" else 0.95) * k * 1.1, 2),
        round(y + 1.88 * k, 2),
    )
for x0, x1 in ((83.2, 91.2), (100.4, 108.3)):
    P.print(
        "printed_line",
        [x0, 4.22, x1, 4.50],
        "FLAT",
        color=WHITE,
        note="line between INPUT and its numbers; read on the picture, +-0.5",
    )
if TOPJ:
    ol = lambda i: r2(TOPJ[i]["pts"])

    def icon(name, ids, **k):
        B = [TOPJ[i] for i in ids]
        P.print(
            "printed_icon",
            [min(q["x0"] for q in B), min(q["y0"] for q in B), max(q["x1"] for q in B), max(q["y1"] for q in B)],
            "G4",
            icon=name,
            outlines=[ol(i) for i in ids],
            color=k.pop("color", WHITE),
            **k,
        )

    icon("ground sign", ["F374", "F372", "F373"])
    icon("headphones", ["F126"])
    for i in ("F8599",):
        icon("headphones, open letters in the black field", [i], level=1.73, color="#9aa0a6")
        P.print(
            "printed_icon",
            [86.88, 157.47, 91.21, 161.5],
            "G4",
            icon="headphones, open letters in the black field",
            outlines=[r2([a + 45.1, b] for a, b in TOPJ[i]["pts"])],
            level=1.73,
            color="#9aa0a6",
        )
    for a in (45, 55, 65, 75, 206, 216, 226, 236):
        P.print(
            "printed_icon",
            [TOPJ[f"F{a}"][k] for k in ("x0", "y0", "x1", "y1")],
            "G4",
            icon="middle mark of the knob",
            outlines=[ol(f"F{a}")],
            color=WHITE,
        )
    for a in (46, 56, 66, 76, 85, 94, 207, 217, 227, 237):
        for f, word, q in ((a, "MIN", (a + 2, a + 4)), (a + 1, "MAX", (a + 5, a + 8))):
            B = [TOPJ[f"F{i}"] for i in range(q[0], q[1] + 1)]
            P.print(
                "printed_icon",
                [TOPJ[f"F{f}"][k] for k in ("x0", "y0", "x1", "y1")],
                "G4",
                icon=f"{word} mark of the knob",
                outlines=[ol(f"F{f}")],
                color=WHITE,
            )
            t(word, min(b["x0"] for b in B), min(b["y0"] for b in B), max(b["x1"] for b in B), max(b["y1"] for b in B))
    icon("MIN mark of MASTER", ["F398"])
    icon("MAX mark of MASTER", ["F399"])
    for i, x, w in (("F370", 38.44, 1.44), ("F371", 94.54, 2.38)):
        P.print(
            "printed_icon",
            [TOPJ[i][k] for k in ("x0", "y0", "x1", "y1")],
            "G4",
            icon="figure on the SEARCH key",
            outlines=[ol(i)],
            level=1.52,
            color=WHITE,
        )
for x in (43.45, 89.52):
    t(
        "LOAD 1" if x < 60 else "LOAD 2",
        round(x - 5.9, 2),
        36.25,
        round(x + 5.9, 2),
        39.1,
        level=2.13,
        color="#9aa0a6",
        note="size read on the picture from above, +-0.4",
    )
for x in (51.45, 81.5):
    t("SYNC", round(x - 5.24, 2), 59.27, round(x + 5.24, 2), 62.15, level=2.13, color="#9aa0a6")
    t("CUE", round(x - 3.95, 2), 82.3, round(x + 3.95, 2), 85.2, level=2.13, color="#9aa0a6")
    P.print(
        "printed_icon",
        [round(x - 3.24, 2), 105.03, round(x + 3.4, 2), 108.54],
        "G4",
        icon="play / pause",
        outlines=[
            r2([[x - 3.24, 108.54], [x - 3.24, 105.03], [x - 0.1, 106.79]]),
            r2([[x + 0.77, 105.03], [x + 1.67, 105.03], [x + 1.67, 108.54], [x + 0.77, 108.54]]),
            r2([[x + 2.5, 105.03], [x + 3.4, 105.03], [x + 3.4, 108.54], [x + 2.5, 108.54]]),
        ],
        level=2.13,
        color="#9aa0a6",
    )
for x in (45.14, 87.91):
    for y0, y1 in ((228.11, 235.92), (239.26, 247.06)):
        P.print("printed_line", [x - 0.26, y0, x + 0.27, y1], "G4", color=WHITE, level=0.02)
for y0, y1 in ((228.11, 235.92), (239.26, 247.06)):
    P.print(
        "printed_line",
        [65.9, y0, 67.1, y1],
        "FRONT",
        color=WHITE,
        level=0.02,
        note="thick middle line, hidden by the cap in the drawing; seen on real units; width +-0.2",
    )
for x0 in (33.16, 96.55):
    P.print(
        "printed_lines",
        [x0, 163.11, round(x0 + 3.25, 2), 208.9],
        "G4",
        points=[[x0, y, round(x0 + 3.25, 2), y] for y in (163.46, 172.58, 208.55)],
        line_mm=0.7,
        color="#0f0f10",
        note="moulded lines, black on black",
    )
P.brand([47.56, 113.91, 84.84, 125.55], "G4", "maker logo and lettering in the middle of the face")
P.brand([36.10, 218.25, 57.14, 223.09], "G4", "model name")
P.brand([75.83, 218.08, 96.87, 223.09], "G4", "name of the software partner")
P.brand([120.6, 224.6, 129.4, 247.4], "FLAT", "mark of the crossfader maker on the black sticker")
P.brand([25.4, 14.7, 57.0, 25.6], "FRONT", "maker logo and lettering on the front wall, white", face="front")
P.brand([77.1, 16.2, 109.4, 24.5], "FRONT", "name of the software partner on the front wall, white", face="front")

# ---- 6. proof and words --------------------------------------------------------------------------------------------------
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("FLAT", "work/flat.json")
for k, f in (("ANGLE", "cam-angle"), ("FRONT", "cam-front"), ("REAR", "cam-rear")):
    if os.path.exists(f"{P.raw}/work/{f}.json"):
        P.camera_file(k, f"work/{f}.json")
P.gaps = [
    "Against the printed words the case reads 131.3 to 131.7 mm wide on two maker pictures and about 1 mm shorter than drawn on the end picture; the published 133 mm and the drawing were kept.",
    "Depth with sockets and knob adds up to 272.6 mm here, 274 mm are published: the ground screw can be turned further out, the rest is not explained.",
    "No picture of the inside was found, no service manual, no exploded view and no spare part shop that lists this unit: wall thickness, ribs, boards and shafts are not known.",
    "No picture of the plain left end was found; the front, rear and three-quarter views show that wall without anything on it.",
    "The depth of the case (252 mm) is read from the maker's drawing at the scale of the published width; the maker publishes only the depth with sockets and knob (274 mm). The old list says 132 x 251 x 48.",
    "The guide draws only the top view. Every height comes from pictures: +-0.3 mm for the knobs and the case, +-0.5 mm for keys and fader caps, +-0.8 mm for the curve knob at the front.",
    "Heights of the SEARCH, SHIFT and headphone keys and of the three slide switches are judged against their neighbours, not measured.",
    "Depth of the fader wells (2.2) is +-0.5; depth of the meter recesses (1.1) is taken from the width of their bevel.",
    "The curve between top edge and foot of the channel fader caps is judged by eye.",
    "Head size and depth of the six case screws, the four screws of the crossfader plate (thread, shape of the recess) and the thickness of that plate are estimates.",
    "The straight end picture and the straight picture from above were retouched by the maker: the crossfader cap stands 6 mm too far to the rear in the first, and the knob tops of the second do not fit one camera. Only pieces that agree with the drawing were read there.",
    "Colours were read by eye from photos, not from a colour sample.",
    "The maker's product page is gone; the page of the software partner, reviews and shops carry its pictures.",
]
P.brief = dict(
    summary="A small two-channel DJ mixing surface: a flat black case with a bevel round the top on a red lower half that slopes in, fluted black knobs with brushed metal tops, grey-rimmed keys that glow blue and amber, two channel faders in sunk wells and a crossfader with a tall blade-like cap.",
    start_from="akai-fire (same maker: black over red case, rubber feet, grey keys) and its sister unit akai-afx (same kind of case, knobs and keys).",
    new_shapes=[
        "Fluted knob with an upright skirt, a bevel and a metal disc, in three sizes.",
        "Thick filter knob with 11 wide grooves.",
        "Crossfader cap: a blade with a red line in a groove.",
        "Channel fader cap with hollow front and rear and a white line over top and ends.",
        "Ground terminal with a black ring, a neck and a knurled steel head.",
    ],
)
P.play = [
    "BROWSE: turn to scroll, push to go into a folder. LOAD 1 / LOAD 2: load the track.",
    "SYNC, CUE, PLAY/PAUSE for each deck; with SHIFT: sync off, back to the start, stutter.",
    "GAIN: level of the channel, with SHIFT the pitch. TREBLE, MID, BASS, FILTER: 270 degrees, they also feel a finger when TOUCH is on.",
    "Headphone keys send a channel to the headphones; CUE MIX and CUE GAIN set mix and level.",
    "XFADE REV swaps the sides of the crossfader, XFADE CURVE on the front wall sets its curve.",
    "LINE / PHONO switches match the inputs at the rear.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
